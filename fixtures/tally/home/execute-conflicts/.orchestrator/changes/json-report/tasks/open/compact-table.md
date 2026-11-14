---
task_name: compact-table
description: Make the table's amount column eight wide
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams:
  - seam/table-amount
cites_scenarios: []
---

## Summary

Make the table's amount column eight wide.

## Cited seams

| seam/table-amount | The table writes each amount with a dollar sign before it | =tally/report.py=: =format_table= |  | =tests/test_report.py= |

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. In =tally/report.py=, make the amount column eight characters wide.
2. Add a test in =tests/test_compact.py=.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The JSON report.
