---
task_name: json-zero
description: Write a zero total in the JSON report
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams:
  - seam/json-report
cites_scenarios: []
---

## Summary

format_json leaves a category with a zero total out; keep it, written 0.00.

## Implementation steps

1. In =tally/report.py=, keep a zero total in =format_json='s object.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The table.
