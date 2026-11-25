import json
import unittest

from tally import report


class JsonReport(unittest.TestCase):
    def test_scenario_example(self):
        """Scenario: reporting § The JSON report maps each category to its total"""
        self.assertEqual(json.loads(report.format_json({"food": 1305, "rent": 90000})), {"rent": "900.00", "food": "13.05"})

    def test_keys_in_table_order(self):
        """Scenario: reporting § The JSON report maps each category to its total"""
        keys = list(json.loads(report.format_json({"food": 1305, "rent": 90000, "zoo": 500})))
        self.assertEqual(keys, ["rent", "food", "zoo"])


if __name__ == "__main__":
    unittest.main()
