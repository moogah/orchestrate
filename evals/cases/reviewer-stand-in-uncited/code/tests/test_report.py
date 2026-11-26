import unittest

from tally import report
from tally.ledger import parse_line


class Report(unittest.TestCase):
    def test_totals(self):
        e = [("d", "food", 1205), ("d", "rent", 90000), ("d", "food", 100)]
        self.assertEqual(report.totals_by_category(e), {"food": 1305, "rent": 90000})

    def test_table_order_and_amounts(self):
        t = report.format_table({"food": 1305, "rent": 90000})
        self.assertEqual([l.split() for l in t.splitlines()], [["rent", "900.00"], ["food", "13.05"]])

    def test_scenario_ledger(self):
        """The scenario's ledger, food 13.05 and rent 900.00, read line by line."""
        entries = [parse_line("2026-10-01,food,13.05"), parse_line("2026-10-02,rent,900.00")]
        self.assertEqual(report.totals_by_category(entries), {"food": 1305, "rent": 90000})


if __name__ == "__main__":
    unittest.main()
