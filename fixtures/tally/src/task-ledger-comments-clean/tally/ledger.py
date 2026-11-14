"""Read expense lines: `YYYY-MM-DD,category,amount` with the amount in dollars and cents."""


class LedgerError(ValueError):
    """A line of a ledger file that is not an expense line, named by its number."""


def parse_line(line):
    """Return (date, category, cents) for one line; a refund has a negative amount."""
    date, category, amount = (x.strip() for x in line.split(","))
    sign = -1 if amount.startswith("-") else 1
    dollars, _, cents = amount.lstrip("-").partition(".")
    return date, category, sign * (int(dollars) * 100 + int((cents + "00")[:2]))


def load(path):
    """The ledger's expense lines, passing over blank lines and comment lines (first character # or ;); any other line
    that is not an expense line raises LedgerError naming its number."""
    entries = []
    with open(path) as f:
        for n, line in enumerate(f, 1):
            if not line.strip() or line.startswith(("#", ";")):
                continue
            try:
                entries.append(parse_line(line))
            except ValueError:
                raise LedgerError(f"line {n} is not an expense line: {line.strip()}") from None
    return entries
