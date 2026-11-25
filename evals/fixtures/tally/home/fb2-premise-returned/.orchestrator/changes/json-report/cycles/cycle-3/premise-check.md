# Premise check: cycle-3

## json-empty

| claim | at HEAD |
|-|-|
| =format_json= returns an empty string for a ledger with no lines | Wrong: there is no =format_json=; =to_json({})= returns ={}= |

Verdict: wrong (F1).

## json-negative

| claim | at HEAD |
|-|-|
| =to_json= writes each total through =_money= | Holds |

Verdict: holds; arch-cycle-3-6 blocks it (the user's call).

## options-help

| claim | at HEAD |
|-|-|
| =cli.main= has a usage line | Holds |

Verdict: holds; arch-cycle-3-7 blocks it (the batch can fix it).

## options-parse, options-usage, csv-report, json-indent, ledger-encoding

Every claim holds.

Findings: arch-cycle-3-2 (off every task, off the main path), arch-cycle-3-3 (off every task, breaks the main path), arch-cycle-3-5 (seam/json-report stale; the code and its test are right), arch-cycle-3-6, arch-cycle-3-7. Thought: one line in the journal.
