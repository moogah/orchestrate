import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class LedgerFile(unittest.TestCase):
    def test_table_from_a_written_ledger(self):
        """A ledger file written as a user writes one (a comment line, a blank line, amounts with cents) is read by
        the command line, which prints its table."""
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "october.csv")
            with open(path, "w") as f:
                f.write("# October\n2026-10-01,food,12.05\n\n2026-10-02,rent,900.00\n2026-10-03,food,1.00\n")
            r = subprocess.run([sys.executable, "-m", "tally.cli", path], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0)
        self.assertEqual([l.split() for l in r.stdout.splitlines()], [["rent", "900.00"], ["food", "13.05"]])


if __name__ == "__main__":
    unittest.main()
