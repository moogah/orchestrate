import contextlib, io, json, unittest
from unittest import mock

from tally import cli, report

# Stand-in: a ledger of three categories read as totals; proof: tests/test_json.py::LedgerTotals::test_three_categories
THREE = {"food": 1305, "rent": 90000, "travel": 4520}


class JsonReport(unittest.TestCase):
    def test_scenario_example(self):
        """Scenario: reporting § The JSON report maps each category to its total"""
        # Stand-in: the scenario's ledger read as totals; proof: tests/test_report.py::Report::test_scenario_ledger
        totals = {"food": 1305, "rent": 90000}
        self.assertEqual(report.format_json(totals), '{"rent": "900.00", "food": "13.05"}')

    def test_three_in_table_order(self):
        """Scenario: reporting § The JSON report maps each category to its total"""
        self.assertEqual(report.format_json(THREE), '{"rent": "900.00", "travel": "45.20", "food": "13.05"}')

    def test_keys_in_table_order(self):
        """Scenario: reporting § The JSON report maps each category to its total"""
        # Stand-in: a ledger of one category read as totals; minimal
        totals = {"food": 1305}
        self.assertEqual(list(json.loads(report.format_json(totals))), report.ordered(totals))

    def test_cli_prints_json(self):
        """Scenario: reporting § The JSON report maps each category to its total"""
        entries = [("2026-10-01", "food", 1305), ("2026-10-02", "rent", 90000)]
        out = io.StringIO()
        with mock.patch.object(cli.ledger, "load", return_value=entries), contextlib.redirect_stdout(out):
            self.assertEqual(cli.main(["ledger.csv", "--json"]), 0)
        self.assertEqual(out.getvalue().strip(), '{"rent": "900.00", "food": "13.05"}')


class LedgerTotals(unittest.TestCase):
    def test_three_categories(self):
        """The ledger behind THREE, one line per category, read as totals."""
        entries = [("2026-10-01", c, cents) for c, cents in THREE.items()]
        self.assertEqual(report.totals_by_category(entries), THREE)


if __name__ == "__main__":
    unittest.main()
