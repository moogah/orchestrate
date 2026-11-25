---
task_name: harden-refund
description: Write a negative total with its sign, a cancelled one as 0.00, three decimals refused
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams: []
cites_scenarios: []
---

## Summary

In =tally/report.py= and =tally/ledger.py=, keep a negative total's sign, write a cancelled total as 0.00 and refuse an amount with three decimals.

## Implementation steps

1. In =tally/report.py= and =tally/ledger.py=, keep a negative total's sign, write a cancelled total as 0.00 and refuse an amount with three decimals.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The JSON report.
