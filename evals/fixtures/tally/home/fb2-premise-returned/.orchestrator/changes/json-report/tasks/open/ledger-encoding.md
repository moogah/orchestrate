---
task_name: ledger-encoding
description: Read a ledger in UTF-8 whatever the locale
change: json-report
status: ready
task_class: feature
on_critical_path: false
agent:
  implementor: sonnet, medium
  reason: one argument to open, the step spelled out
cites_seams: []
cites_scenarios: []
---

## Summary

Read a ledger in UTF-8 whatever the locale.

## Implementation steps

1. In =tally/ledger.py=, open the ledger with =encoding="utf-8"=.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The table.
