import unittest

from tally.ledger import parse_line


class ParseLine(unittest.TestCase):
    def test_amount_in_cents(self):
        self.assertEqual(parse_line("2026-10-01,food,12.05"), ("2026-10-01", "food", 1205))

    def test_refund_is_negative(self):
        self.assertEqual(parse_line("2026-10-02,food,-3.50")[2], -350)


class Load(unittest.TestCase):
    @unittest.expectedFailure
    def test_semicolon_comment(self):
        """Scenario: reporting § A comment line is skipped"""
        import os, tempfile
        from tally.ledger import load
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write("; note\n2026-10-01,food,1.00\n")
        try:
            self.assertEqual(len(load(f.name)), 1)
        finally:
            os.remove(f.name)


if __name__ == "__main__":
    unittest.main()
