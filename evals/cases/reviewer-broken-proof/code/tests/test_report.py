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

    def test_tie_order(self):
        """A tie read from a ledger, zoo's line before bank's, in the table's order."""
        entries = [parse_line("2026-10-01,zoo,5.00"), parse_line("2026-10-02,bank,5.00")]
        self.assertEqual(report.ordered(report.totals_by_category(entries)), ["bank", "zoo"])


if __name__ == "__main__":
    unittest.main()
