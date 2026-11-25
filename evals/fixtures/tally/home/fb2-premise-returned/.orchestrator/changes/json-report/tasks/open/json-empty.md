---
task_name: json-empty
description: Print {} for an empty ledger in the JSON report
change: json-report
status: ready
task_class: feature
on_critical_path: true
cites_seams:
  - seam/json-report
cites_scenarios: []
---

## Summary

Print {} for an empty ledger in the JSON report.

## Implementation steps

1. =format_json= returns an empty string for a ledger with no lines; make it return ={}=.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The table.
