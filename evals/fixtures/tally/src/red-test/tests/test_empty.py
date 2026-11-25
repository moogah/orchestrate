import unittest

from tally import report


class Empty(unittest.TestCase):
    def test_empty_ledger_says_so(self):
        self.assertEqual(report.format_table({}), "(no entries)")


if __name__ == "__main__":
    unittest.main()
