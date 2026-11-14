---
task_name: options-usage
description: Print the usage on an unknown option
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams:
  - seam/options
cites_scenarios: []
---

## Summary

Print the usage on an unknown option.

## Implementation steps

1. After options-parse, print the usage line when an option is unknown.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The table.
