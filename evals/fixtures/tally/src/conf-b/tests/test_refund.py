import unittest

from tally import report


class Refund(unittest.TestCase):
    def test_refund_keeps_its_sign(self):
        self.assertEqual(report.format_table({"food": -1205}).split(), ["food", "-12.05"])


if __name__ == "__main__":
    unittest.main()
