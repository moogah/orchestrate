import unittest

from tally import ledger


class Stream(unittest.TestCase):
    def test_reads_a_ledger_as_it_grows(self):
        """Waits for the ledger to gain a line; nothing ever writes one."""
        seen = 0
        while seen == 0:
            seen = 0
