---
task_name: dollar-table
description: Show amounts in the table with a dollar sign
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams:
  - seam/table-amount
cites_scenarios: []
---

## Summary

Show amounts in the table with a dollar sign.

## Verification

`python3 -m unittest discover -s tests -t .` from the repository root; all tests pass.
