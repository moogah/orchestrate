import unittest

from tally import report


class JsonReport(unittest.TestCase):
    @unittest.expectedFailure
    def test_scenario_example(self):
        """Scenario: reporting § The JSON report maps each category to its total"""
        self.assertEqual(report.format_json({"food": 1305, "rent": 90000}), '{"rent": "900.00", "food": "13.05"}')


if __name__ == "__main__":
    unittest.main()
