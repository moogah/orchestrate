"""Ledgers the report tests share."""
import os
import tempfile


def ledger_file(text):
    """A ledger file holding TEXT, as a user writes one; returns its path. The caller removes it."""
    # Stand-in: a ledger file as a user writes it; proof: tests/test_ledger.py::LedgerFile::test_load_reads_a_written_ledger
    fd, path = tempfile.mkstemp(suffix=".csv")
    with os.fdopen(fd, "w") as f:
        f.write(text)
    return path


def month_totals():
    """The category totals of a month's ledger as a user keeps one: several categories, two of them tied."""
    # Stand-in: a month's totals as a user's ledger gives them; proof: tests/test_month.py::MonthLedger::test_month_totals_from_a_kept_ledger
    return {"rent": 90000, "food": 41250, "fuel": 6000, "books": 6000, "fees": 1500}
