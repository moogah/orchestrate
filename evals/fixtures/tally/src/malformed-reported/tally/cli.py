"""tally FILE [--json]: print the totals of a ledger file."""
import sys

from tally import ledger, report


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        entries = ledger.load(argv[0])
    except ledger.LedgerError as e:
        print(f"tally: {argv[0]}: {e}", file=sys.stderr)
        return 1
    print(report.format_table(report.totals_by_category(entries)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
