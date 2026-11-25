---
task_name: harden-refund
description: Write a negative total with its sign
change: json-report
status: done
task_class: feature
on_critical_path: false
cites_seams: []
cites_scenarios: []
---

## Summary

In =tally/report.py=, make =_money= write a negative total's sign before its dollars and cents.

## Implementation steps

1. In =tally/report.py=, make =_money= write a negative total's sign before its dollars and cents.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The JSON report.
