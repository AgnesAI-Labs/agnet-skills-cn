#!/usr/bin/env python3
"""Unit & regression tests for S014 ai-application-cost-calculator."""

import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
FIXTURES = ROOT / "tests" / "fixtures"
sys.path.insert(0, str(SCRIPTS))

import cost_calculator as cc
import export_cost_workbook as ecw


class TestCostCalculator(unittest.TestCase):
    def _load(self, name: str):
        return json.loads((FIXTURES / name).read_text(encoding="utf-8"))

    def test_01_hand_calculated_rag_budget_exact_parity(self):
        data = self._load("rag_enterprise_budget.json")
        res = cc.calculate_cost_model(data)
        self.assertEqual(res["status"], "ok")
        self.assertTrue(res["summary"]["totals_complete"])

        # Hand calculation:
        # base_tasks = 1000 * 50 = 50,000; attempt_mult = 1 + 0.1 = 1.1; effective_tasks = 55,000
        # V1: raw = 55,000 * 0.002 = 110; billable = 110 - 10 = 100; cost = 100 * 2.0 * 7.2 = 1440.0
        # V2: raw = 55,000 * 0.001 = 55; cost = 55 * 0.5 * 7.2 = 198.0
        # V3: raw = 55,000 * 0.0005 = 27.5; cost = 27.5 * 8.0 * 7.2 = 1584.0
        # V4: included_in_plan = True -> 0.0
        # variable_total = 1440 + 198 + 1584 = 3222.0
        # fixed_monthly = 1200.0; one_time = 5000.0; optional_ops = 1500.0
        # opex = 1200 + 3222 = 4422.0; year1_tco = 5000 + 12 * 4422 = 58064.0
        b = res["summary"]["buckets"]
        self.assertAlmostEqual(b["one_time"], 5000.0, places=4)
        self.assertAlmostEqual(b["fixed_monthly"], 1200.0, places=4)
        self.assertAlmostEqual(b["variable"], 3222.0, places=4)
        self.assertAlmostEqual(b["optional_ops"], 1500.0, places=4)
        self.assertAlmostEqual(res["summary"]["monthly_opex_excl_ops"], 4422.0, places=4)
        self.assertAlmostEqual(res["summary"]["year1_tco_excl_ops"], 58064.0, places=4)
        # successful_tasks = 50000 * 0.9 = 45000
        self.assertAlmostEqual(res["summary"]["cost_per_successful_task"], 4422.0 / 45000.0, places=6)
        self.assertAlmostEqual(res["summary"]["cost_per_mau"], 4.422, places=6)

        # GPU breakeven: api_var_per_task = 3222 / 50000 = 0.06444
        # (18000 - 1200) / (0.06444 - 0.01) = 16800 / 0.05444 = 308596.62
        gpu = res["local_gpu_comparison"]
        self.assertAlmostEqual(gpu["breakeven_monthly_tasks"], 16800.0 / (3222.0 / 50000.0 - 0.01), places=1)

    def test_02_missing_price_never_fakes_complete_total(self):
        data = self._load("missing_price_case.json")
        res = cc.calculate_cost_model(data)
        self.assertEqual(res["status"], "incomplete")
        self.assertFalse(res["summary"]["totals_complete"])
        self.assertEqual(len(res["incomplete_items"]), 1)
        self.assertIn("V2", res["incomplete_items"][0])
        self.assertAlmostEqual(res["summary"]["buckets"]["variable"], 500.0, places=4)

    def test_03_validation_errors_and_edge_cases(self):
        self.assertEqual(cc.calculate_cost_model(["bad"])["status"], "invalid")

        d = self._load("rag_enterprise_budget.json")
        d["usage"]["success_rate"] = 0
        self.assertEqual(cc.calculate_cost_model(d)["status"], "invalid")

        d2 = self._load("rag_enterprise_budget.json")
        d2["meta"]["fx_rates"] = {"CNY": 1.0}  # missing USD rate
        r2 = cc.calculate_cost_model(d2)
        self.assertEqual(r2["status"], "invalid")
        self.assertTrue(any("汇率" in e for e in r2["errors"]))

        d3 = self._load("rag_enterprise_budget.json")
        d3["line_items"].append(copy.deepcopy(d3["line_items"][0]))
        r3 = cc.calculate_cost_model(d3)
        self.assertEqual(r3["status"], "invalid")
        self.assertTrue(any("重复" in e for e in r3["errors"]))

        # Free quota exceeds raw usage -> billable clamped to 0
        d4 = self._load("missing_price_case.json")
        d4["line_items"] = [d4["line_items"][0]]
        d4["line_items"][0]["free_quota_per_month"] = 999999
        r4 = cc.calculate_cost_model(d4)
        self.assertEqual(r4["summary"]["buckets"]["variable"], 0.0)

        # Zero tasks -> no division-by-zero
        d5 = self._load("rag_enterprise_budget.json")
        d5["usage"]["monthly_active_users"] = 0
        r5 = cc.calculate_cost_model(d5)
        self.assertEqual(r5["status"], "ok")
        self.assertIsNone(r5["summary"]["cost_per_successful_task"])
        self.assertIsNone(r5["local_gpu_comparison"]["breakeven_monthly_tasks"])

    def test_04_excel_export_and_formula_injection_safety(self):
        data = self._load("rag_enterprise_budget.json")
        data["line_items"][0]["name"] = "=CMD|' /C calc'!A0"
        with tempfile.TemporaryDirectory() as td:
            out_p = Path(td) / "budget.xlsx"
            ecw.build_cost_workbook(data, out_p)
            self.assertTrue(out_p.exists())
            import openpyxl
            wb = openpyxl.load_workbook(out_p, data_only=False)
            self.assertEqual(wb.sheetnames, ["01_参数与假设", "02_模型与工具单价", "03_成本明细", "04_情景与敏感性", "05_价格来源与优化"])
            self.assertTrue(str(wb["02_模型与工具单价"]["B2"].value).startswith("'=CMD"))

    def test_05_agnes_packaging_and_skill_md_hygiene(self):
        skill_md = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn('version: "1.0.2"', skill_md)
        self.assertLess(len(skill_md.splitlines()), 500)
        self.assertNotIn("—", skill_md)
        self.assertNotIn("–", skill_md)
        self.assertIn("本 Skill 由 kiki 77（debraday885-lab）原创开发，供在 Agnes 中使用。采用 MIT License，许可证全文见本包 LICENSE。", skill_md)
        lic = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("Copyright (c) 2026 kiki 77 (debraday885-lab)", lic)
        self.assertTrue((ROOT / "README.md").exists())
        self.assertTrue((ROOT / "templates" / "ai-cost-model.xlsx").exists())
        self.assertTrue((ROOT / "scripts" / "verify_cost_workbook.py").exists())


if __name__ == "__main__":
    unittest.main()
