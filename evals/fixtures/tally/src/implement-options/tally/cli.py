"""tally FILE [--json]: print the totals of a ledger file."""
import sys

from tally import ledger, report


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    for word in argv[1:]:
        if word != "--json":
            print(f"tally: unknown option {word}", file=sys.stderr)
            raise SystemExit(2)
    totals = report.totals_by_category(ledger.load(argv[0]))
    if "--json" in argv[1:]:
        print(report.format_json(totals))
    else:
        print(report.format_table(totals))
    return 0


if __name__ == "__main__":
    sys.exit(main())
