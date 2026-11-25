---
task_name: options-parse
description: Read the words after the file as options
change: json-report
status: ready
task_class: feature
on_critical_path: true
cites_seams:
  - seam/options
cites_scenarios: []
---

## Summary

Read the words after the file as options.

## Implementation steps

1. In =tally/cli.py=, read each word after the file as an option.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The table.
