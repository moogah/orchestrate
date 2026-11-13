---
task_name: ledger-comments
description: Accept ; as a comment line in a ledger file
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams:
  - seam/json-report
cites_scenarios:
  - reporting § The JSON report maps each category to its total
---

## Summary

Accept ; as a comment line in a ledger file.

## Verification

`python3 -m unittest discover -s tests -t .` from the repository root; all tests pass.
