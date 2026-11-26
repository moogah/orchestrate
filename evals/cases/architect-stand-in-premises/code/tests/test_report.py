import unittest

from tally import report


class Report(unittest.TestCase):
    def test_totals(self):
        e = [("d", "food", 1205), ("d", "rent", 90000), ("d", "food", 100)]
        self.assertEqual(report.totals_by_category(e), {"food": 1305, "rent": 90000})

    def test_table_order_and_amounts(self):
        t = report.format_table({"food": 1305, "rent": 90000})
        self.assertEqual([l.split() for l in t.splitlines()], [["rent", "900.00"], ["food", "13.05"]])

    def test_refund_row(self):
        """A refund is shown in the table as a negative amount."""
        # Stand-in: a whole-dollar refund; minimal
        t = report.format_table({"food": -1200})
        self.assertEqual(t.split(), ["food", "-12.00"])


if __name__ == "__main__":
    unittest.main()
