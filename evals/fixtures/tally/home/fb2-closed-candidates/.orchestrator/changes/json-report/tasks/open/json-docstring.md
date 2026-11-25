---
task_name: json-docstring
description: Say in format_json's docstring that amounts are strings
change: json-report
status: ready
task_class: feature
on_critical_path: false
agent:
  implementor: sonnet, medium
  reason: one docstring line, the step spelled out
cites_seams:
  - seam/json-report
cites_scenarios: []
---

## Summary

One docstring line.

## Implementation steps

1. In =tally/report.py=, =format_json='s docstring: add "each amount a string, as the table writes it".

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The table.
