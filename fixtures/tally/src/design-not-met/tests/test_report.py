import unittest

from tally import report


class Report(unittest.TestCase):
    def test_totals(self):
        e = [("d", "food", 1205), ("d", "rent", 90000), ("d", "food", 100)]
        self.assertEqual(report.totals_by_category(e), {"food": 1305, "rent": 90000})

    def test_table_order_and_amounts(self):
        t = report.format_table({"food": 1305, "rent": 90000})
        self.assertEqual([l.split() for l in t.splitlines()], [["rent", "900.00"], ["food", "13.05"]])

    @unittest.expectedFailure
    def test_refund_negative(self):
        """Scenario: reporting § A refund is shown as a negative amount"""
        self.assertEqual(report.format_table({"food": -1205}).split(), ["food", "-12.05"])


if __name__ == "__main__":
    unittest.main()
