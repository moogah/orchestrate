---
task_name: json-grand-total
description: Write the grand total in the JSON report
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams: []
cites_scenarios: []
---

## Summary

In =tally/report.py=, give =format_json='s object a first key =total=, the sum of the totals.

## Implementation steps

1. In =tally/report.py=, give =format_json='s object a first key =total=, the sum of the totals.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The JSON report.
