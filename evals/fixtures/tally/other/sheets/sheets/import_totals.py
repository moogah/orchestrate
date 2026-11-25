"""Read tally's table (one category and its amount per line) into CSV rows for the monthly sheet."""
import sys


def rows(table):
    out = []
    for line in table.splitlines():
        if line.strip():
            category, amount = line.rsplit(None, 1)
            out.append((category.strip(), amount))
    return out


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    for category, amount in rows(open(argv[0]).read()):
        print(f"{category},{amount}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
