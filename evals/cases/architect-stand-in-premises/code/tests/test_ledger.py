import os
import tempfile
import unittest

from tally import ledger
from tally.ledger import parse_line


class ParseLine(unittest.TestCase):
    def test_amount_in_cents(self):
        self.assertEqual(parse_line("2026-10-01,food,12.05"), ("2026-10-01", "food", 1205))

    def test_refund_is_negative(self):
        self.assertEqual(parse_line("2026-10-02,food,-3.50")[2], -350)


class LedgerFile(unittest.TestCase):
    def test_load_reads_a_written_ledger(self):
        """A ledger file written as a user writes one, comment and blank lines included, is read line by line."""
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "october.csv")
            with open(path, "w") as f:
                f.write("# October\n2026-10-01,food,13.05\n\n2026-10-02,rent,900.00\n")
            self.assertEqual(ledger.load(path), [("2026-10-01", "food", 1305), ("2026-10-02", "rent", 90000)])


if __name__ == "__main__":
    unittest.main()
