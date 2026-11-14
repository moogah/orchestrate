---
task_name: table-align
description: Align the table's amounts on the decimal point
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams: []
cites_scenarios: []
---

## Summary

In =tally/report.py=, right-align =format_table='s amounts on the decimal point.

## Implementation steps

1. In =tally/report.py=, right-align =format_table='s amounts on the decimal point.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The JSON report.
