"""Read expense lines: `YYYY-MM-DD,category,amount` with the amount in dollars and cents."""


def parse_line(line):
    """Return (date, category, cents) for one line; a refund has a negative amount."""
    date, category, amount = (x.strip() for x in line.split(","))
    sign = -1 if amount.startswith("-") else 1
    dollars, _, cents = amount.lstrip("-").partition(".")
    if len(cents) != 2:
        raise ValueError(f"{amount!r}: an amount is written with its cents, as 12.00")
    return date, category, sign * (int(dollars) * 100 + int((cents + "00")[:2]))


def load(path):
    with open(path) as f:
        return [parse_line(l) for l in f if l.strip() and not l.startswith("#")]
