# Premise check: cycle-3

## harden-refund

| claim | at HEAD |
|-|-|
| =_money= in =tally/report.py= writes every amount | Holds |
| =parse_line= in =tally/ledger.py= reads the cents | Holds |

Verdict: holds.

## table-width

| claim | at HEAD |
|-|-|
| =format_table='s amount column is ten characters | Holds |

Verdict: holds.
