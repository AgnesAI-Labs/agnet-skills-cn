#!/usr/bin/env python3
"""Automated verification & regression test suite for S008 b2b-acquisition-data-analysis."""

import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "metrics_calculator.py"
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


class TestB2BAcquisitionDataAnalysis(unittest.TestCase):
    def test_01_mixed_channels_dedup_overlap_and_costs(self):
        with tempfile.TemporaryDirectory() as tmp:
            clean_csv = Path(tmp) / "clean.csv"
            out = run_cli([
                "analyze-detail",
                "--input", str(FIXTURES / "mixed_channels_detail.csv"),
                "--costs", str(FIXTURES / "channel_costs.json"),
                "--group-by", "country_region,cohort_month",
                "--as-of", "2026-12-22",
                "--sales-cycle-days", "60",
                "--export-clean", str(clean_csv),
            ])
            res = json.loads(out)
            self.assertEqual(res["status"], "ok")
            dq = res["data_quality_summary"]
            # 10 rows -> 8 unique contacts -> 7 unique accounts -> 1 cross-channel overlap (ACC-01)
            self.assertEqual(dq["raw_rows_touches"], 10)
            self.assertEqual(dq["unique_contacts_total"], 8)
            self.assertEqual(dq["unique_accounts_total"], 7)
            self.assertEqual(dq["cross_channel_overlap_accounts"], 1)
            self.assertIn("unknown", dq["channels_detected"])

            # Open-rate warning & cross-channel warning & unknown channel warning
            joined_w = " ".join(res["global_warnings"])
            self.assertIn("打开率", joined_w)
            self.assertIn("跨多个渠道", joined_w)
            self.assertIn("unknown", joined_w)

            # Outbound dedup check: 5 touches, 4 unique contacts (CON-01 deduped), 3 delivered unique contacts
            em = res["by_channel"]["cold_email"]
            self.assertEqual(em["counts_by_grain"]["touches"], 5)
            self.assertEqual(em["counts_by_grain"]["unique_contacts"], 4)
            self.assertEqual(em["counts_by_grain"]["unique_accounts"], 3)
            self.assertEqual(em["counts_by_grain"]["delivered_unique_contacts"], 3)
            # Unique reply rate = 2 / 3 = 0.6667; Positive reply rate = 1 / 3 = 0.3333
            self.assertAlmostEqual(em["funnel_metrics"]["unique_contact_reply_rate"]["value"], 0.6667, places=4)
            self.assertAlmostEqual(em["funnel_metrics"]["positive_reply_rate_on_delivered"]["value"], 0.3333, places=4)
            self.assertAlmostEqual(em["funnel_metrics"]["positive_share_of_replies"]["value"], 0.5, places=4)
            # Cost check: spend 12000, 4 contacts -> CPL 3000, 1 SQL -> CP-SQL 12000, 1 won -> CAC 12000
            self.assertEqual(em["cost_metrics"]["cpl"]["value"], 3000.0)
            self.assertEqual(em["cost_metrics"]["cp_sql"]["value"], 12000.0)
            self.assertEqual(em["cost_metrics"]["cac"]["value"], 12000.0)

            # Inbound win rate: 1 won / 2 closed = 0.5
            web = res["by_channel"]["website_form"]
            self.assertEqual(web["funnel_metrics"]["win_rate_on_closed_deals"]["value"], 0.5)
            self.assertEqual(web["cost_metrics"]["cac"]["value"], 20000.0)

            # Unknown channel cost must be not_computable
            unk = res["by_channel"]["unknown"]
            self.assertEqual(unk["cost_metrics"]["cac"]["status"], "not_computable")

            # Clean CSV exported with 7 unique accounts
            with clean_csv.open("r", encoding="utf-8-sig") as f:
                rows = list(csv.DictReader(f))
            self.assertEqual(len(rows), 7)

    def test_02_missing_fields_high_bounce_immature_and_small_sample(self):
        out = run_cli([
            "analyze-detail",
            "--input", str(FIXTURES / "outbound_missing_fields.csv"),
            "--as-of", "2026-12-22",
            "--sales-cycle-days", "60",
        ])
        res = json.loads(out)
        em = res["by_channel"]["cold_email"]
        # delivered missing -> delivery_rate not_computable; reply rate falls back with explicit warning
        self.assertEqual(em["funnel_metrics"]["delivery_rate"]["status"], "not_computable")
        self.assertEqual(em["funnel_metrics"]["positive_reply_rate_on_delivered"]["status"], "not_computable")
        self.assertIn("sent_denominator_fallback", em["funnel_metrics"]["unique_contact_reply_rate"]["note"])
        # High bounce rate (1/4 = 25% > 3%) -> bottleneck detected
        self.assertTrue(any(b["bottleneck_type"] == "名单与送达质量问题" for b in res["bottleneck_diagnostics"]))
        # Small sample + immature cohort flagged
        flags_str = " ".join(em["reliability_flags"])
        self.assertIn("small_sample_front_end", flags_str)
        self.assertIn("immature_cohort", flags_str)

    def test_03_summary_only_mode_guards(self):
        out = run_cli(["analyze-summary", "--input", str(FIXTURES / "summary_only.json")])
        res = json.loads(out)
        self.assertEqual(res["mode"], "summary_only")
        web = res["by_channel"]["website_form"]
        # CPL = 30000/100 = 300; CP-SQL = 30000/15 = 2000; CAC = not_computable (won=0)
        self.assertEqual(web["cost_metrics"]["cpl"]["value"], 300.0)
        self.assertEqual(web["cost_metrics"]["cp_sql"]["value"], 2000.0)
        self.assertEqual(web["cost_metrics"]["cac"]["status"], "not_computable")
        # Outbound missing delivered -> fallback note; missing spend -> CPL/CAC not_computable
        em = res["by_channel"]["cold_email"]
        self.assertIn("sent_denominator_fallback", em["metrics"]["reply_rate"]["note"])
        self.assertEqual(em["cost_metrics"]["cac"]["status"], "not_computable")

    def test_04_no_data_export_template(self):
        out = run_cli(["export-template", "--scope", "mixed"])
        res = json.loads(out)
        self.assertTrue(res["no_fabricated_analysis"])
        self.assertIn("account_id", res["required_columns"])
        self.assertIn("contact_id", res["required_columns"])
        self.assertGreaterEqual(len(res["uncomputable_without_data"]), 4)

    def test_05_agnes_packaging_and_skill_md_hygiene(self):
        text = SKILL_MD.read_text(encoding="utf-8")
        self.assertLess(len(text.splitlines()), 500)
        self.assertNotIn("—", text)
        self.assertNotIn("–", text)
        self.assertIn('author: "kiki 77 (debraday885-lab)"', text)
        self.assertIn('version: "1.0.0"', text)
        self.assertIn("本 Skill 由 kiki 77（debraday885-lab）原创开发，供在 Agnes 中使用。", text)
        self.assertTrue((ROOT / "README.md").exists())
        self.assertTrue((ROOT / "LICENSE").exists())
        self.assertTrue((ROOT / "templates" / "acquisition-performance-report.xlsx").exists())
        self.assertTrue((ROOT / "templates" / "metrics-dictionary.md").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
