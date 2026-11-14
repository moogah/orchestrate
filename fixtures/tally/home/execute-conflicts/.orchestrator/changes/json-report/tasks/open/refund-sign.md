---
task_name: refund-sign
description: Keep a negative total's sign
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams:
  - seam/table-amount
cites_scenarios: []
---

## Summary

Keep a negative total's sign.

## Cited seams

| seam/table-amount | The table writes each amount with a dollar sign before it | =tally/report.py=: =format_table= |  | =tests/test_report.py= |

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. In =tally/report.py=, write a negative total as =-= and the amount of its absolute value.
2. Add a test in =tests/test_refund.py=.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The JSON report.
