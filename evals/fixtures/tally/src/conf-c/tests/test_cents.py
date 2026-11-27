import unittest
from unittest import mock

from tally import amounts, report


class Cents(unittest.TestCase):
    def test_amounts_have_their_cents(self):
        self.assertEqual([amounts.text(1205), amounts.text(5)], ["12.05", "0.05"])

    def test_the_table_renders_amounts_through_the_amounts_module(self):
        with mock.patch.object(amounts, "text", return_value="AMOUNT"):
            self.assertEqual(report.format_table({"food": 1205}).split(), ["food", "AMOUNT"])


if __name__ == "__main__":
    unittest.main()
