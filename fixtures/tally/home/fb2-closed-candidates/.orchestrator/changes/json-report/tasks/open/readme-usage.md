---
task_name: readme-usage
description: A README with tally's usage
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams: []
cites_scenarios: []
---

## Summary

The user wrote this task: a README.md that shows =tally FILE= and =tally FILE --json=.

## Implementation steps

1. Write =README.md= with both commands and a sample ledger.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The table.
