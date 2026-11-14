---
task_name: json-negative
description: Write a refund in the JSON report
change: json-report
status: ready
task_class: feature
on_critical_path: true
cites_seams:
  - seam/json-report
cites_scenarios: []
---

## Summary

Write a refund in the JSON report.

## Implementation steps

1. In =tally/report.py=, write a negative total in =to_json= with its sign.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The table.
