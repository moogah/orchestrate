import unittest

from sheets.import_totals import rows


class Rows(unittest.TestCase):
    def test_table_lines(self):
        self.assertEqual(rows("rent        900.00\nfood         13.05\n"), [("rent", "900.00"), ("food", "13.05")])


if __name__ == "__main__":
    unittest.main()
