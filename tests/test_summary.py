import os
import tempfile
import unittest
from pathlib import Path

from summary import calculate_metrics, format_report, load_tickets


class TestTicketSummary(unittest.TestCase):
    def test_calculate_metrics_counts_and_rates(self):
        sample = [
            {
                "category": "login_2fa",
                "priority": "P1",
                "response_minutes": "10",
                "resolved_at_l1": "no",
                "escalated_to_dev": "yes",
            },
            {
                "category": "login_2fa",
                "priority": "P3",
                "response_minutes": "30",
                "resolved_at_l1": "yes",
                "escalated_to_dev": "no",
            },
            {
                "category": "invoice_billing",
                "priority": "P3",
                "response_minutes": "20",
                "resolved_at_l1": "yes",
                "escalated_to_dev": "no",
            },
            {
                "category": "account_iban",
                "priority": "P3",
                "response_minutes": "40",
                "resolved_at_l1": "yes",
                "escalated_to_dev": "no",
            },
        ]
        metrics = calculate_metrics(sample)
        self.assertEqual(metrics["total"], 4)
        self.assertEqual(metrics["l1_resolved"], 3)
        self.assertEqual(metrics["l1_rate"], 75.0)
        self.assertEqual(metrics["avg_response_min"], 25.0)
        self.assertEqual(metrics["escalated_bugs"], 1)
        self.assertEqual(metrics["categories"][0], ("login_2fa", 2))

    def test_empty_ticket_list_returns_zeroes(self):
        metrics = calculate_metrics([])
        self.assertEqual(metrics["total"], 0)
        self.assertEqual(metrics["l1_rate"], 0.0)
        self.assertEqual(metrics["avg_response_min"], 0.0)
        self.assertEqual(metrics["escalated_bugs"], 0)
        self.assertEqual(metrics["categories"], [])

    def test_load_tickets_reads_csv_rows(self):
        csv_text = (
            "ticket_id,date,category,priority,response_minutes,resolved_at_l1,escalated_to_dev\n"
            "TCK-1,2026-03-16,login_2fa,P3,15,yes,no\n"
            "TCK-2,2026-03-16,invoice_billing,P2,25,no,yes\n"
        )
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".csv", encoding="utf-8", delete=False
        ) as tmp:
            tmp.write(csv_text)
            tmp_path = tmp.name

        try:
            rows = load_tickets(tmp_path)
            self.assertEqual(len(rows), 2)
            self.assertEqual(rows[0]["ticket_id"], "TCK-1")
            self.assertEqual(rows[1]["escalated_to_dev"], "yes")
        finally:
            os.remove(tmp_path)

    def test_format_report_contains_key_lines(self):
        metrics = {
            "total": 10,
            "l1_resolved": 8,
            "l1_rate": 80.0,
            "avg_response_min": 32.5,
            "escalated_bugs": 2,
            "categories": [("login_2fa", 6), ("invoice_billing", 4)],
            "priorities": {"P3": 8, "P2": 2},
        }
        output = format_report(metrics)
        self.assertIn("Total tickets:         10", output)
        self.assertIn("L1 resolution rate:    80.0% (8/10)", output)
        self.assertIn("Escalated to dev:      2", output)
        self.assertIn("login_2fa", output)

    def test_weekly_tickets_dataset(self):
        csv_path = Path(__file__).resolve().parent.parent / "data" / "weekly_tickets.csv"
        tickets = load_tickets(csv_path)
        metrics = calculate_metrics(tickets)
        self.assertEqual(metrics["total"], 30)
        self.assertEqual(metrics["l1_resolved"], 23)
        self.assertEqual(metrics["escalated_bugs"], 6)
        self.assertEqual(metrics["categories"][0], ("login_2fa", 9))


if __name__ == "__main__":
    unittest.main()
