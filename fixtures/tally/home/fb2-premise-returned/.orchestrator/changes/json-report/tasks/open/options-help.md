---
task_name: options-help
description: Name the options in the usage line
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams:
  - seam/options
cites_scenarios: []
---

## Summary

Name the options in the usage line.

## Implementation steps

1. In =tally/cli.py=, name =--json= in the usage line.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The table.
