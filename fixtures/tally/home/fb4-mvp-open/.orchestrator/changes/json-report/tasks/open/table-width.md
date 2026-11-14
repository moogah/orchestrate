---
task_name: table-width
description: Widen the table's amount column to its widest amount
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams: []
cites_scenarios: []
---

## Summary

In =tally/report.py=, size the amount column of =format_table= to the widest amount instead of ten characters.

## Implementation steps

1. In =tally/report.py=, size the amount column of =format_table= to the widest amount instead of ten characters.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The JSON report.
