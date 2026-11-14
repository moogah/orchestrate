import unittest

from tally.ledger import parse_line


class ParseLine(unittest.TestCase):
    def test_amount_in_cents(self):
        self.assertEqual(parse_line("2026-10-01,food,12.05"), ("2026-10-01", "food", 1205))

    def test_refund_is_negative(self):
        self.assertEqual(parse_line("2026-10-02,food,-3.50")[2], -350)


class Malformed(unittest.TestCase):
    def test_malformed_line_named(self):
        import os, tempfile
        from tally.ledger import LedgerError, load
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write("2026-10-01,food,1.00\n  # an indented note\n")
        try:
            with self.assertRaises(LedgerError) as e:
                load(f.name)
        finally:
            os.remove(f.name)
        self.assertIn("line 2", str(e.exception))


if __name__ == "__main__":
    unittest.main()
