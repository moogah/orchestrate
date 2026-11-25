---
task_name: json-help
description: Name --json in the usage line
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams:
  - seam/json-report
cites_scenarios: []
---

## Summary

The usage line should name --json.

## Implementation steps

1. In =tally/cli.py=, name =--json= in the module docstring.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The table.
