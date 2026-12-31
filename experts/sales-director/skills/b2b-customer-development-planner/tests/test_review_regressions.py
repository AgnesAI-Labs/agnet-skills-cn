import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "b2b_dev_planner.py"
spec = importlib.util.spec_from_file_location("b2b_dev_planner", SCRIPT)
planner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(planner)


class ReviewRegressions(unittest.TestCase):
    def test_exclusion_applies_to_all_rows(self):
        rows = [{"account_id": "A", "contact_id": "C", "disqualified": False},
                {"account_id": "A", "contact_id": "C", "disqualified": True,
                 "disqualified_reason": "restricted"}]
        accounts, _ = planner.run_segment_accounts(rows, {})
        self.assertEqual(accounts[0]["tier"], "Disqualified")
        self.assertIn("restricted", accounts[0]["rationale"])
        self.assertEqual(accounts[0]["contact_count"], 1)

    def test_opt_out_blocks_automatic_outreach(self):
        accounts, _ = planner.run_segment_accounts(
            [{"account_id": "A", "contact_id": "C", "opt_out": True}], {})
        self.assertEqual(accounts[0]["tier"], "Disqualified")

    def test_zero_scores_preserved(self):
        row = dict(account_id="A", icp_fit_score=0, signal_score=0, value_score=0,
                   timing_score=0, confidence_score=0)
        accounts, _ = planner.run_segment_accounts([row], {})
        self.assertEqual(accounts[0]["icp_score"], 0)

    def test_duplicate_contact_not_counted_twice(self):
        row = dict(account_id="A", contact_id="C", email="test@example.org",
                   verification_status="verified")
        accounts, _ = planner.run_segment_accounts([row, row.copy()], {})
        self.assertEqual(accounts[0]["verified_contacts"], 1)

    def test_invalid_capacity_and_period_rejected(self):
        for overrides in ({"period_days": -1}, {"team_size": 0},
                          {"max_weekly_accounts_per_rep": 0}, {"motion": "typo"}):
            with self.subTest(overrides=overrides), self.assertRaises(ValueError):
                planner.run_funnel_plan({"target_value": 10, **overrides})


if __name__ == "__main__":
    unittest.main()
