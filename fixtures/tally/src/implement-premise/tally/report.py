"""Summaries of a ledger: totals per category, rendered as a table or as JSON."""
import json


def totals_by_category(entries):
    totals = {}
    for _date, category, cents in entries:
        totals[category] = totals.get(category, 0) + cents
    return totals


def ordered(totals):
    """Categories by descending total, ties by name."""
    return sorted(totals, key=lambda c: (-totals[c], c))


def _money(cents):
    return f"{cents // 100}.{cents % 100:02d}"


def format_table(totals):
    rows = [(c, _money(totals[c])) for c in ordered(totals)]
    width = max([len(c) for c, _ in rows] + [8])
    return "\n".join(f"{c:<{width}}  {m:>10}" for c, m in rows)


def format_json(totals):
    """The totals as one JSON object: the table's categories, order and amounts."""
    return json.dumps({c: _money(totals[c]) for c in ordered(totals)})


def format_csv(totals):
    """The totals as CSV lines, category then amount, in the table's order."""
    return "\n".join(f"{c},{_money(totals[c])}" for c in ordered(totals))
