#!/usr/bin/env python3
"""Automated deterministic verification & regression tests for S009 product-feature-planner."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "feature_planner.py"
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


class TestProductFeaturePlanner(unittest.TestCase):
    def test_01_tight_capacity_inversion_and_ai_nfr(self):
        out = run_cli(["validate-and-plan", "--input", str(FIXTURES / "ai_saas_tight_capacity.json")])
        res = json.loads(out)
        self.assertEqual(res["status"], "ok")
        self.assertFalse(res["dependency_audit"]["is_consistent"])
        self.assertEqual(len(res["dependency_audit"]["dependency_inversions"]), 1)
        self.assertEqual(res["capacity_audit"]["status"], "OVERLOADED")
        self.assertEqual(res["capacity_audit"]["overload_gap_days"], 2.0)
        self.assertEqual(len(res["high_cost_assumption_risks"]), 1)
        self.assertEqual(res["high_cost_assumption_risks"][0]["id"], "F02")
        nfr_keys = {x["nfr_key"] for x in res["suggested_nfr_considerations"]}
        self.assertIn("ai_fallback", nfr_keys)
        self.assertIn("ai_cost_guard", nfr_keys)

    def test_02_mvp_broken_closure_and_prototype_warning(self):
        out = run_cli(["check-mvp-closure", "--input", str(FIXTURES / "mvp_broken_closure.json")])
        res = json.loads(out)
        self.assertFalse(res["end_to_end_closure_ok"])
        self.assertEqual(res["missing_value_path_nodes"], ["value_output"])
        self.assertIn("setup_input", res["missing_advisory_nodes"])
        self.assertTrue(any("prototype" in w for w in res["warnings"]))
        self.assertEqual(len(res["hypothesis_issues"]), 1)

    def test_03_compare_versions_diff_and_scope_only(self):
        out = run_cli([
            "compare-versions",
            "--baseline", str(FIXTURES / "version_a.json"),
            "--candidate", str(FIXTURES / "version_b.json"),
        ])
        res = json.loads(out)
        self.assertEqual(res["counts"]["added"], 1)
        self.assertEqual(res["counts"]["modified"], 1)
        self.assertEqual(res["counts"]["removed_or_deprecated"], 1)
        self.assertEqual(res["effort_comparison_days"]["delta"], 6.0)

        # Wording-only change should be ignored under --scope-only
        with tempfile.TemporaryDirectory() as tmp:
            b = Path(tmp) / "b.json"
            c = Path(tmp) / "c.json"
            b.write_text(json.dumps({"features": [{"id": "F1", "name": "旧文案", "purpose": "A", "priority": "Must", "target_release": "V1", "effort_days": 5, "dependencies": []}]}), encoding="utf-8")
            c.write_text(json.dumps({"features": [{"id": "F1", "name": "新文案", "purpose": "B", "priority": "Must", "target_release": "V1", "effort_days": 5, "dependencies": []}]}), encoding="utf-8")
            res_scope = json.loads(run_cli(["compare-versions", "--baseline", str(b), "--candidate", str(c), "--scope-only"]))
        self.assertEqual(res_scope["counts"]["modified"], 0)
        self.assertEqual(res_scope["counts"]["unchanged"], 1)

    def test_04_circular_dependency_and_conditional_scope(self):
        payload = {
            "product_type": "internal_tool",
            "risk_level": "low",
            "features": [
                {"id": "A", "name": "模块A", "purpose": "用途A", "priority": "Must", "target_release": "V1", "dependencies": ["B"], "acceptance_criteria": "AC-A"},
                {"id": "B", "name": "模块B", "purpose": "", "priority": "Must", "target_release": "V1", "dependencies": ["A"], "acceptance_criteria": ""},
            ],
        }
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "cyc.json"
            p.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
            res = json.loads(run_cli(["validate-and-plan", "--input", str(p)]))
        self.assertFalse(res["dependency_audit"]["is_consistent"])
        self.assertGreater(len(res["dependency_audit"]["circular_dependencies"]), 0)
        self.assertEqual(res["capacity_audit"]["mode"], "conditional_scope")
        self.assertIsNone(res["summary"]["by_release"]["V1"]["effort_days"])
        self.assertEqual(res["summary"]["evidence_mix"].get("unspecified"), 2)
        self.assertEqual(len(res["completeness_issues"]), 1)
        self.assertEqual(len(res["suggested_nfr_considerations"]), 0)

    def test_05_regression_multi_archetype_tight_buffer_and_multinode(self):
        # Regression test for real Agent QA findings:
        # 1) composite product_types merges AI + SaaS + Billing NFRs
        # 2) TIGHT capacity emits buffer warning
        # 3) unestimated Must assumption triggers risk warning without fabricating effort_days
        payload = {
            "product_types": ["ai_app", "saas", "billing_membership"],
            "risk_level": "high",
            "capacity": {"developers": 2, "work_days": 10, "effective_factor": 0.7},
            "features": [
                {"id": "F1", "name": "核心AI", "purpose": "用途", "priority": "Must", "target_release": "V1", "effort_days": 13.5, "dependencies": [], "evidence_type": "unverified_assumption", "acceptance_criteria": "AC"},
            ],
        }
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "reg.json"
            p.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
            res = json.loads(run_cli(["validate-and-plan", "--input", str(p)]))
        self.assertEqual(res["capacity_audit"]["status"], "TIGHT")
        self.assertGreater(len(res["capacity_audit"]["rebalance_suggestions"]), 0)
        nfr_keys = {x["nfr_key"] for x in res["suggested_nfr_considerations"]}
        self.assertTrue({"ai_fallback", "tenant_isolation", "payment_idempotency"}.issubset(nfr_keys))

        # Multi-node closure test
        mvp = {
            "mvp_artifact_type": "runnable_mvp",
            "features": [
                {"id": "F1", "name": "入口+模板", "target_release": "V1", "value_path_nodes": ["trigger", "setup_input"]},
                {"id": "F2", "name": "核心+导出+反馈", "target_release": "V1", "value_path_nodes": ["core_action", "value_output", "feedback"]},
            ],
            "hypotheses": [],
        }
        with tempfile.TemporaryDirectory() as tmp:
            pm = Path(tmp) / "mvp.json"
            pm.write_text(json.dumps(mvp, ensure_ascii=False), encoding="utf-8")
            res_m = json.loads(run_cli(["check-mvp-closure", "--input", str(pm)]))
        self.assertTrue(res_m["end_to_end_closure_ok"])
        self.assertEqual(res_m["missing_advisory_nodes"], [])

    def test_06_agnes_packaging_and_skill_md_hygiene(self):
        text = SKILL_MD.read_text(encoding="utf-8")
        self.assertLess(len(text.splitlines()), 500)
        self.assertNotIn("—", text)
        self.assertNotIn("–", text)
        self.assertIn('author: "kiki 77 (debraday885-lab)"', text)
        self.assertIn('version: "1.0.0"', text)
        self.assertIn("本 Skill 由 kiki 77（debraday885-lab）原创开发，供在 Agnes 中使用。", text)
        self.assertTrue((ROOT / "README.md").exists())
        self.assertTrue((ROOT / "LICENSE").exists())
        self.assertTrue((ROOT / "references" / "zero-to-one-feature-design.md").exists())
        self.assertTrue((ROOT / "references" / "script-schema.md").exists())
        self.assertTrue((ROOT / "templates" / "product-feature-plan.md").exists())
        self.assertTrue((ROOT / "templates" / "feature-planning-matrix.xlsx").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
