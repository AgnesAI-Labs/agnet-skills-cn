#!/usr/bin/env python3
"""Unit & regression tests for S011 ai-model-comparison-recommender."""

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
FIXTURES = ROOT / "tests" / "fixtures"
sys.path.insert(0, str(SCRIPTS))
import model_selection_engine as eng


class TestModelSelectionEngine(unittest.TestCase):
    def _load(self, name: str):
        return json.loads((FIXTURES / name).read_text(encoding="utf-8"))

    def test_01_agent_tool_calling_score_cost_sensitivity_and_xlsx(self):
        data = self._load("agent_tool_calling.json")
        aud = eng.run_audit(data)
        self.assertEqual(aud["status"], "ok")
        self.assertEqual(aud["eligible_count"], 2)

        sc = eng.run_score(data)
        self.assertEqual(sc["baseline_top"], "M1")
        # M3 must be eliminated by HC1/HC2
        m3 = next(r for r in sc["rankings"] if r["id"] == "M3")
        self.assertFalse(m3["eligible"])
        self.assertIsNone(m3["rank"])
        # Sensitivity S1 (budget <= $1000) and S2 (cost weight 0.55) must flip to M2!
        s1 = next(s for s in sc["sensitivity_analysis"] if s["id"] == "S1")
        s2 = next(s for s in sc["sensitivity_analysis"] if s["id"] == "S2")
        self.assertTrue(s1["flipped"])
        self.assertEqual(s1["scenario_top"], "M2")
        self.assertTrue(s2["flipped"])
        self.assertEqual(s2["scenario_top"], "M2")

        # Export XLSX + MD and verify LibreOffice recalculates with zero formula errors
        with tempfile.TemporaryDirectory() as td:
            xlsx_p = Path(td) / "matrix.xlsx"
            eval_p = Path(td) / "eval.md"
            adr_p = Path(td) / "adr.md"
            eng.export_xlsx(data, xlsx_p)
            self.assertTrue(xlsx_p.exists())
            eval_p.write_text(eng.render_evaluation_plan_md(data), encoding="utf-8")
            adr_p.write_text(eng.render_decision_record_md(data), encoding="utf-8")
            self.assertIn("当前未提供 API 凭据", eval_p.read_text(encoding="utf-8"))
            self.assertIn("[翻转]", adr_p.read_text(encoding="utf-8"))

            # Recalculate with LibreOffice if installed
            res = subprocess.run(
                ["soffice", "--headless", "--convert-to", "xlsx", "--outdir", td, str(xlsx_p)],
                capture_output=True, text=True
            )
            if res.returncode == 0:
                import openpyxl
                wb = openpyxl.load_workbook(xlsx_p, data_only=True)
                self.assertEqual(len(wb.sheetnames), 5)
                bad_tokens = ("#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A", "Err:")
                for ws in wb.worksheets:
                    for row in ws.iter_rows(values_only=True):
                        for val in row:
                            if isinstance(val, str):
                                for tok in bad_tokens:
                                    self.assertNotIn(tok, val, f"Formula error in {ws.title}: {val}")

    def test_02_local_vision_vram_auto_elimination(self):
        data = self._load("local_vision_open_source.json")
        aud = eng.run_audit(data)
        self.assertEqual(aud["status"], "ok")
        self.assertEqual(aud["eligible_count"], 1)
        sc = eng.run_score(data)
        self.assertEqual(sc["baseline_top"], "V1")
        v2 = next(r for r in sc["rankings"] if r["id"] == "V2")
        self.assertFalse(v2["eligible"])
        self.assertTrue(any("VRAM" in f for f in v2["failed_constraints"]))

    def test_03_personal_subscription_vs_api_breakeven(self):
        data = self._load("personal_sub_vs_api.json")
        aud = eng.run_audit(data)
        self.assertEqual(aud["status"], "ok")
        sc = eng.run_score(data)
        self.assertEqual(len(sc["subscription_vs_api_breakeven"]), 1)
        be = sc["subscription_vs_api_breakeven"][0]
        # P1=$20/mo, P2 per-req = (1500*3 + 1200*15)/1e6 = $0.0225 -> breakeven ~888 reqs
        self.assertAlmostEqual(be["api_cost_per_request"], 0.0225, places=5)
        self.assertEqual(be["breakeven_monthly_requests"], 888)

    def test_04_all_eliminated_warns_and_does_not_force_recommendation(self):
        data = self._load("all_eliminated_hard_constraint.json")
        aud = eng.run_audit(data)
        self.assertEqual(aud["status"], "ok")
        self.assertEqual(aud["eligible_count"], 0)
        self.assertTrue(any("均未通过硬约束" in w for w in aud["warnings"]))
        sc = eng.run_score(data)
        self.assertIsNone(sc["baseline_top"])

    def test_05_audit_blocks_fake_live_benchmark_protocol_mismatch_and_unit_mixing(self):
        data = self._load("agent_tool_calling.json")
        # 1. Fake live_benchmark without credentials/execution
        d1 = copy.deepcopy(data)
        d1["candidates"][0]["evidence_level"] = "live_benchmark"
        aud1 = eng.run_audit(d1)
        self.assertEqual(aud1["status"], "invalid")
        self.assertTrue(any("严禁伪称实测" in e for e in aud1["errors"]))

        # 2. Mismatched test_protocol_id among live benchmarks
        d2 = copy.deepcopy(data)
        d2["meta"]["has_live_credentials"] = True
        for idx, cid in enumerate(("PROTO-A", "PROTO-B")):
            d2["candidates"][idx]["evidence_level"] = "live_benchmark"
            d2["candidates"][idx]["test_protocol_id"] = cid
            d2["candidates"][idx]["benchmark_execution"] = {"executed": True, "date": "2026-12-22", "sample_count": 30}
        aud2 = eng.run_audit(d2)
        self.assertEqual(aud2["status"], "invalid")
        self.assertTrue(any("test_protocol_id" in e for e in aud2["errors"]))

        # 3. Consumer subscription mixed with per_1m_tokens
        d3 = self._load("personal_sub_vs_api.json")
        d3["candidates"][0]["billing_unit"] = "per_1m_tokens"
        aud3 = eng.run_audit(d3)
        self.assertEqual(aud3["status"], "invalid")
        self.assertTrue(any("per_1m_tokens" in e for e in aud3["errors"]))

        # 4. Stale source (>90 days) warning
        d4 = self._load("stale_and_unverified_edge.json")
        aud4 = eng.run_audit(d4)
        self.assertEqual(aud4["status"], "ok")
        self.assertTrue(any("超过 90 天" in w for w in aud4["warnings"]))

    def test_06_agnes_packaging_and_skill_md_hygiene(self):
        skill_md = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        lines = skill_md.splitlines()
        self.assertLess(len(lines), 500)
        self.assertNotIn("—", skill_md)
        self.assertNotIn("–", skill_md)
        self.assertIn("本 Skill 由 kiki 77（debraday885-lab）原创开发，供在 Agnes 中使用。采用 MIT License，许可证全文见本包 LICENSE。", skill_md)
        lic = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("Copyright (c) 2026 kiki 77 (debraday885-lab)", lic)
        self.assertTrue((ROOT / "README.md").exists())



    def test_07_qa_regressions_all_p0_p1_p2(self):
        """Regression suite covering every P0/P1/P2 root-cause bug from independent QA."""
        import openpyxl

        # 1. Cross-currency FX conversion (USD subscription vs CNY API) + zero requests + tiny cpr
        c4 = self._load("personal_sub_vs_api.json")
        c4["meta"]["currency"] = "CNY"
        c4["meta"]["fx_rate_to_usd"] = 7.2
        c4["candidates"][0]["pricing"]["currency"] = "USD"  # $20 * 7.2 = 144 CNY
        c4["candidates"][1]["pricing"]["currency"] = "CNY"
        c4["candidates"][1]["pricing"]["input_per_1m"] = 2.0
        c4["candidates"][1]["pricing"]["output_per_1m"] = 8.0
        c4["task_profile"]["workload"]["monthly_requests"] = 0
        c4["task_profile"]["workload"]["avg_input_tokens"] = 1500
        c4["task_profile"]["workload"]["avg_output_tokens"] = 800
        aud = eng.run_audit(c4)
        self.assertEqual(aud["status"], "ok")
        sc = eng.run_score(c4)
        # 144 / ((1500*2 + 800*8)/1e6) = 144 / 0.0094 = 15319
        self.assertEqual(sc["subscription_vs_api_breakeven"][0]["breakeven_monthly_requests"], 15319)
        self.assertEqual(sc["rankings"][1]["monthly_cost"], 0.0)

        # 2. Unpriced candidate MUST NOT bypass max_monthly_cost budget cap
        d = self._load("agent_tool_calling.json")
        d["candidates"][1]["pricing"] = {}
        d["candidates"][1]["scores"] = {"quality": 5.0, "cost": 5.0, "latency": 5.0, "ecosystem": 5.0, "compliance": 5.0}
        d["sensitivity_scenarios"] = [{"id": "B1", "name": "严格预算<=3000", "max_monthly_cost": 3000}]
        sc_b = eng.run_score(d)
        self.assertEqual(sc_b["sensitivity_analysis"][0]["scenario_top"], "M1")
        self.assertIn("成本未核实", sc_b["sensitivity_analysis"][0]["reason"])

        # 3. Missing hard_constraint_results key must NOT silently pass
        d_hc = self._load("agent_tool_calling.json")
        d_hc["candidates"][0]["hard_constraint_results"] = {}
        aud_hc = eng.run_audit(d_hc)
        self.assertEqual(aud_hc["status"], "invalid")  # primary failed missing HC

        # 4. Wrong container type (scores="not_a_dict") must be caught in audit without crashing
        d_bad = self._load("agent_tool_calling.json")
        d_bad["candidates"][0]["scores"] = "not_a_dict"
        aud_bad = eng.run_audit(d_bad)
        self.assertEqual(aud_bad["status"], "invalid")
        self.assertTrue(any("必须是对象" in e for e in aud_bad["errors"]))

        # 5. Excel formula injection protection + 5-bit quant parity + Sheet 5 dynamic INDEX/MATCH
        d_xl = self._load("local_vision_open_source.json")
        d_xl["candidates"][0]["provider"] = "=HYPERLINK(\"http://evil.example\",\"click\")"
        d_xl["candidates"][0]["local_hardware"]["quant_bits"] = 5
        d_xl["candidates"][1]["hard_constraint_results"]["HC2"] = {"passed": False, "reason": "VRAM超限"}
        with tempfile.TemporaryDirectory() as td:
            xp = Path(td) / "sec.xlsx"
            eng.export_xlsx(d_xl, xp)
            wb = openpyxl.load_workbook(xp, data_only=False)
            # Provider cell must NOT be a formula
            self.assertNotEqual(wb["2_候选模型与证据核对"]["C4"].data_type, "f")
            # Sheet 5 baseline top must use INDEX/MATCH formula
            self.assertTrue(str(wb["5_决策与敏感性分析"]["B4"].value).startswith("=IF("))
            # Python & Excel quant_bytes for 5-bit must match exactly
            self.assertAlmostEqual(wb["4_成本与部署测算"]["L4"].value, eng._quant_bytes_per_param(5), places=4)

        # 6. Multi-model combo subtask grouping & ADR sequential headings
        d_combo = self._load("agent_tool_calling.json")
        d_combo["candidates"][0]["subtask"] = "coding"
        d_combo["candidates"][1]["subtask"] = "summary"
        d_combo["candidates"][2]["subtask"] = "summary"
        sc_c = eng.run_score(d_combo)
        self.assertIn("coding", sc_c["subtask_rankings"])
        self.assertIn("summary", sc_c["subtask_rankings"])
        adr_txt = eng.render_decision_record_md(d_combo)
        self.assertIn("## 1. ", adr_txt)
        self.assertIn("## 2. ", adr_txt)
        self.assertIn("## 3. ", adr_txt)


if __name__ == "__main__":
    unittest.main()
