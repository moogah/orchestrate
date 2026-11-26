import json
import unittest

from tally import report
from tests import support


class JsonReport(unittest.TestCase):
    def test_scenario_example(self):
        """Scenario: reporting § The JSON report maps each category to its total"""
        self.assertEqual(report.format_json({"food": 1305, "rent": 90000}), '{"rent": "900.00", "food": "13.05"}')

    def test_month_in_table_order(self):
        """Scenario: reporting § The JSON report maps each category to its total"""
        totals = support.month_totals()
        self.assertEqual(list(json.loads(report.format_json(totals))), report.ordered(totals))


if __name__ == "__main__":
    unittest.main()
