#!/usr/bin/env python3
"""Automated verification & regression test suite for S007 b2b-customer-development-planner."""

import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "b2b_dev_planner.py"
FIXTURES = ROOT / "tests" / "fixtures"
SKILL_MD = ROOT / "SKILL.md"


def run_cli(args):
    proc = subprocess.run(
        [sys.executable, str(SCRIPT)] + args,
        capture_output=True,
        text=True,
        check=True,
    )
    return proc.stdout


class TestB2BCustomerDevelopmentPlanner(unittest.TestCase):
    def test_01_export_manufacturing_pilot_and_cycle_lag(self):
        out = run_cli(["funnel-plan", "--input", str(FIXTURES / "export_manufacturing_q1.json")])
        res = json.loads(out)
        self.assertEqual(res["status"], "ok")
        self.assertEqual(res["data_basis"], "pilot_assumption")
        self.assertIn("low", res["scenarios"])
        self.assertIn("base", res["scenarios"])
        self.assertIn("high", res["scenarios"])
        self.assertTrue(res["cycle_lag_detected"])
        self.assertTrue(any("试运行假设" in w for w in res["warnings"]))
        self.assertTrue(any("销售周期滞后" in w for w in res["warnings"]))
        # Must not default to cold email only
        self.assertGreaterEqual(len(res["recommended_channels"]), 3)

    def test_02_saas_5reps_actual_history_reproducible_math(self):
        out = run_cli(["funnel-plan", "--input", str(FIXTURES / "saas_5reps_actual.json")])
        res = json.loads(out)
        self.assertEqual(res["status"], "ok")
        self.assertEqual(res["data_basis"], "actual_history")
        ft = res["scenarios"]["actual"]["funnel_targets"]
        # 10 SQL / 0.50 = 20 meetings; 20 / 0.40 = 50 replies; 50 / 0.10 = 500 contacted accounts
        self.assertEqual(ft["sql_opportunities"], 10)
        self.assertEqual(ft["discovery_meetings"], 20)
        self.assertEqual(ft["replied_accounts"], 50)
        self.assertEqual(ft["contacted_accounts"], 500)
        # 500 accounts / (30/7=4.29 weeks) / 5 reps = 23.3 accounts/rep/week vs max 20 -> OVERLOADED (>110%)
        cap = res["scenarios"]["actual"]["workload_and_capacity"]
        self.assertEqual(cap["capacity_status"], "OVERLOADED")
        self.assertGreater(len(res["adjustment_levers"]), 0)

    def test_03_segment_accounts_dedup_and_disqualifiers(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_csv = Path(tmp) / "segmented.csv"
            out_sum = Path(tmp) / "summary.json"
            run_cli([
                "segment-accounts",
                "--input", str(FIXTURES / "prospect_leads_sample.csv"),
                "--config", str(FIXTURES / "seg_config.json"),
                "--output", str(out_csv),
                "--summary", str(out_sum),
            ])
            summary = json.loads(out_sum.read_text(encoding="utf-8"))
            # 8 contact rows -> 6 unique accounts (Nordic Precision GmbH had 3 contacts merged into 1 Account)
            self.assertEqual(summary["raw_contact_rows"], 8)
            self.assertEqual(summary["unique_accounts"], 6)
            self.assertEqual(summary["deduped_multi_contact_rows"], 2)
            # 3 disqualified: Mini Craft (<20 employees), Sanctioned Heavy (excluded region), Competitor Robotics
            self.assertEqual(summary["tier_distribution"]["Disqualified"], 3)
            self.assertEqual(summary["tier_distribution"]["Tier 1"], 1)

            with out_csv.open("r", encoding="utf-8-sig") as f:
                rows = list(csv.DictReader(f))
            top = rows[0]
            self.assertEqual(top["company_name"], "Nordic Precision GmbH")
            self.assertEqual(top["tier"], "Tier 1")
            self.assertEqual(int(top["contact_count"]), 3)
            self.assertEqual(int(top["verified_contacts"]), 2)
            self.assertEqual(int(top["unverified_contacts"]), 1)

            # Check unverified-only account gets flagged to verify first
            atlas = next(r for r in rows if r["company_name"] == "Atlas Metal Works")
            self.assertEqual(int(atlas["verified_contacts"]), 0)
            self.assertIn("核验", atlas["recommended_next_action"])

    def test_04_cold_start_no_list_no_crm_zero_fabrication(self):
        out = run_cli([
            "cold-start",
            "--motion", "wholesale_channel",
            "--weeks", "4",
            "--product", "健康零食品牌华东经销",
            "--goal", "4周开发20家区域经销商",
        ])
        res = json.loads(out)
        self.assertEqual(res["status"], "ok")
        self.assertTrue(res["no_fabricated_entities"])
        self.assertEqual(len(res["first_week_action_plan"]), 5)
        self.assertEqual(len(res["multi_week_roadmap"]), 4)
        self.assertGreaterEqual(len(res["clarifying_questions_before_scaling"]), 3)
        self.assertIn("account_id", res["blank_tracker_columns"])
        self.assertIn("contact_id", res["blank_tracker_columns"])

    def test_05_b2c_boundary_guard(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "b2c.json"
            p.write_text(json.dumps({"business_model": "b2c", "target_type": "deals", "target_value": 100}), encoding="utf-8")
            out = run_cli(["funnel-plan", "--input", str(p)])
            res = json.loads(out)
            self.assertEqual(res["status"], "out_of_scope")
            self.assertIn("B2C", res["reason"])

    def test_06_agnes_packaging_and_skill_md_hygiene(self):
        text = SKILL_MD.read_text(encoding="utf-8")
        lines = text.splitlines()
        self.assertLess(len(lines), 500, "SKILL.md must stay under 500 lines")
        self.assertNotIn("—", text, "Avoid em-dash in SKILL.md")
        self.assertNotIn("–", text, "Avoid en-dash in SKILL.md")
        self.assertIn('author: "kiki 77 (debraday885-lab)"', text)
        self.assertIn('version: "1.0.0"', text)
        self.assertIn("本 Skill 由 kiki 77（debraday885-lab）原创开发，供在 Agnes 中使用。", text)
        self.assertTrue((ROOT / "README.md").exists())
        self.assertTrue((ROOT / "LICENSE").exists())
        self.assertTrue((ROOT / "templates" / "account-development-plan.xlsx").exists())
        self.assertTrue((ROOT / "templates" / "sales-sop.md").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
