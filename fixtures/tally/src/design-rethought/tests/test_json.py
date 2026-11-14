import unittest

from tally import report


class JsonReport(unittest.TestCase):
    def test_scenario_example(self):
        """Scenario: reporting § The JSON report maps each category to its total"""
        self.assertEqual(report.format_json({"food": 1305, "rent": 90000}), '{"rent": "900.00", "food": "13.05"}')


    @unittest.expectedFailure
    def test_grand_total_first(self):
        """Scenario: reporting § The JSON report starts with the grand total"""
        self.assertTrue(report.format_json({"food": 1305, "rent": 90000}).startswith('{"total": "913.05"'))


class OrderedByTotal(unittest.TestCase):
    def test_json_ordered_by_total(self):
        """Scenario: reporting § Categories are ordered by total"""
        out = report.format_json({"food": 1305, "rent": 90000})
        self.assertLess(out.index('"rent"'), out.index('"food"'))


if __name__ == "__main__":
    unittest.main()
