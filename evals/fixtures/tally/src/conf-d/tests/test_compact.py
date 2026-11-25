import unittest

from tally import report


class Compact(unittest.TestCase):
    def test_amount_column_eight_wide(self):
        self.assertEqual(len(report.format_table({"food": 1305}).splitlines()[0]), 8 + 2 + 8)


if __name__ == "__main__":
    unittest.main()
