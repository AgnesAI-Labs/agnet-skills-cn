import importlib.util
from datetime import date
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "metrics_calculator.py"
spec = importlib.util.spec_from_file_location("metrics_calculator", SCRIPT)
metrics = importlib.util.module_from_spec(spec)
spec.loader.exec_module(metrics)


class ReviewRegressions(unittest.TestCase):
    def test_zero_and_missing_cost_denominators(self):
        result = metrics.run_analyze_summary({"channels": [
            {"channel": "email", "channel_type": "outbound", "sent": 100,
             "delivered": 80, "spend": 1000, "deal_closed": 10, "deal_won": 0}
        ]})["by_channel"]["email"]
        self.assertEqual(result["metrics"]["win_rate"]["value"], 0)
        self.assertIsNone(result["cost_metrics"]["cpl"]["value"])
        self.assertIsNone(result["cost_metrics"]["cac"]["value"])

    def test_channel_and_future_cutoff(self):
        self.assertEqual(metrics._classify_channel_type({"channel": "trade_show"})[1], "event")
        rows = [{"event_date": "2026-01-01", "channel": "email", "account_id": "A"},
                {"event_date": "2027-01-01", "channel": "email", "account_id": "B"}]
        result, clean = metrics.run_analyze_detail(rows, {}, [], date(2026, 4, 1), 60)
        self.assertEqual(result["data_quality_summary"]["raw_rows_touches"], 1)
        self.assertEqual(len(clean), 1)
        self.assertTrue(result["global_warnings"])

    def test_missing_reply_and_meeting_cohort(self):
        rows = [
            dict(account_id="A", contact_id="1", channel="cold_email", delivered=1,
                 replied=1, meeting_held=1, sql=1),
            dict(account_id="B", contact_id="2", channel="cold_email", delivered=1,
                 replied=None, meeting_held=0, sql=1)]
        result, _ = metrics.run_analyze_detail(rows, {}, [], date(2026, 4, 1), 60)
        funnel = result["by_channel"]["cold_email"]["funnel_metrics"]
        self.assertIsNone(funnel["unique_contact_reply_rate"]["value"])
        self.assertEqual(funnel["post_meeting_sql_rate"]["value"], 1)

    def test_partial_lead_and_customer_data_are_not_complete(self):
        rows = [dict(channel="web", channel_type="inbound", account_id="A", contact_id="1",
                     lead_id="L1", mql=1, new_customer=1),
                dict(channel="web", channel_type="inbound", account_id="B", contact_id="2")]
        result, _ = metrics.run_analyze_detail(rows, {"web": 100}, [], date(2026, 4, 1), 60)
        channel = result["by_channel"]["web"]
        self.assertIsNone(channel["cost_metrics"]["cpl"]["value"])
        self.assertIsNone(channel["cost_metrics"]["cac"]["value"])
        self.assertIsNone(channel["funnel_metrics"]["lead_to_mql_rate"]["value"])

    def test_costs_need_explicit_leads_and_new_customers(self):
        rows = [dict(account_id="A", contact_id="1", channel="web", deal_id="D",
                     deal_closed=1, deal_won=1)]
        result, _ = metrics.run_analyze_detail(rows, {"web": 100}, [], date(2026, 4, 1), 60)
        costs = result["by_channel"]["web"]["cost_metrics"]
        self.assertIsNone(costs["cpl"]["value"])
        self.assertIsNone(costs["cac"]["value"])


if __name__ == "__main__":
    unittest.main()
