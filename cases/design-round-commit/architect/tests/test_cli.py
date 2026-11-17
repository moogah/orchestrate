import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run_tally(*args):
    return subprocess.run([sys.executable, "-m", "tally.cli", *args], cwd=ROOT, capture_output=True, text=True)


class Cli(unittest.TestCase):
    def ledger(self, text):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        path = os.path.join(d.name, "ledger.csv")
        with open(path, "w") as f:
            f.write(text)
        return path

    @unittest.expectedFailure
    def test_json_maps_each_category_to_its_total(self):
        """Scenario: reporting § The JSON report maps each category to its total
        seam/json-report"""
        path = self.ledger("2026-10-01,food,12.05\n2026-10-02,rent,900.00\n2026-10-03,food,1.00\n")
        r = run_tally(path, "--json")
        self.assertEqual(r.returncode, 0)
        pairs = json.loads(r.stdout, object_pairs_hook=lambda kv: [list(p) for p in kv])
        self.assertEqual(pairs, [["rent", "900.00"], ["food", "13.05"]])

    @unittest.expectedFailure
    def test_json_of_an_empty_ledger_is_an_empty_object(self):
        """Scenario: reporting § The JSON report maps each category to its total
        seam/json-report"""
        path = self.ledger("")
        r = run_tally(path, "--json")
        self.assertEqual(r.returncode, 0)
        self.assertEqual(json.loads(r.stdout), {})

    @unittest.expectedFailure
    def test_unknown_option_is_refused(self):
        """Scenario: reporting § An unknown option is refused
        seam/options"""
        path = self.ledger("2026-10-01,food,12.05\n")
        r = run_tally(path, "--yaml")
        self.assertEqual(r.returncode, 2)
        self.assertIn("tally: unknown option --yaml", r.stderr.splitlines())
        self.assertEqual(r.stdout, "")

    @unittest.expectedFailure
    def test_unknown_option_before_the_file_is_refused(self):
        """Scenario: reporting § An unknown option is refused
        seam/options"""
        path = self.ledger("2026-10-01,food,12.05\n2026-10-02,rent,900.00\n")
        r = run_tally("--csv", path)
        self.assertEqual((r.returncode, r.stdout), (2, ""))


if __name__ == "__main__":
    unittest.main()
