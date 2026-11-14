import unittest

from tally import report


class Zero(unittest.TestCase):
    def test_zero_is_a_dash(self):
        self.assertEqual(report.format_table({"food": 0}).split(), ["food", "-"])

    def test_amount_column_twelve_wide(self):
        self.assertEqual(len(report.format_table({"food": 1305}).splitlines()[0]), 8 + 2 + 12)


if __name__ == "__main__":
    unittest.main()
