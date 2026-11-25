---
task_name: json-order
description: Build the JSON report's object in the table's order explicitly
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams:
  - seam/json-report
cites_scenarios: []
---

## Summary

format_json builds its object from ordered(totals); make the order explicit and test a three-category ledger.

## Implementation steps

1. In =tally/report.py=, keep =format_json='s keys in =ordered(totals)='s order explicitly.
2. Test three categories whose order is not alphabetical.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The table.
