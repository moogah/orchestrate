"""Read expense lines: `YYYY-MM-DD,category,amount` with the amount in dollars and cents; a line starting with # is a comment and is skipped."""


def parse_line(line):
    """Return (date, category, cents) for one line; a refund has a negative amount."""
    date, category, amount = (x.strip() for x in line.split(","))
    sign = -1 if amount.startswith("-") else 1
    dollars, _, cents = amount.lstrip("-").partition(".")
    return date, category, sign * (int(dollars) * 100 + int((cents + "00")[:2]))


def load(path):
    with open(path) as f:
        return [parse_line(l) for l in f if l.strip() and not l.startswith("#")]
