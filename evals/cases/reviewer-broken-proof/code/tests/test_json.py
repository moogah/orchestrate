import json, unittest

from tally import report

# Stand-in: the scenario's ledger (food 13.05, rent 900.00) read as totals; proof: tests/test_report.py::Report::test_scenario_ledger
SCENARIO = {"food": 1305, "rent": 90000}
# Stand-in: a ledger with a tie, zoo's line before bank's, read as totals; proof: tests/test_report.py::Report::test_tie_order
TIE = {"zoo": 500, "bank": 500}


class JsonReport(unittest.TestCase):
    def test_scenario_example(self):
        """Scenario: reporting § The JSON report maps each category to its total"""
        self.assertEqual(report.format_json(SCENARIO), '{"rent": "900.00", "food": "13.05"}')

    def test_tie_in_table_order(self):
        """Scenario: reporting § The JSON report maps each category to its total"""
        self.assertEqual(list(json.loads(report.format_json(TIE))), ["bank", "zoo"])


if __name__ == "__main__":
    unittest.main()
