import unittest

from tally import report


class Cents(unittest.TestCase):
    def test_zero_has_its_cents(self):
        self.assertEqual(report.format_table({"food": 0}).split(), ["food", "0.00"])


if __name__ == "__main__":
    unittest.main()
