---
task_name: zero-dash
description: Show a zero total as a dash
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams:
  - seam/table-amount
cites_scenarios: []
---

## Summary

Show a zero total as a dash.

## Cited seams

| seam/table-amount | The table writes each amount with a dollar sign before it | =tally/report.py=: =format_table= |  | =tests/test_report.py= |

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. In =tally/report.py=, write a zero total as =-= and make the amount column twelve characters wide.
2. Add a test in =tests/test_zero.py=.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The JSON report.
