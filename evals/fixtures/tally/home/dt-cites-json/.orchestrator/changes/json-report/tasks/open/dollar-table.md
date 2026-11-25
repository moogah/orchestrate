---
task_name: dollar-table
description: Show amounts in the table with a dollar sign
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams:
  - seam/table-amount
cites_scenarios:
  - reporting § The JSON report maps each category to its total
---

## Summary

Show amounts in the table with a dollar sign.

## Cited seams

| seam/table-amount | The table writes each amount with a dollar sign before it | =tally/report.py=: =format_table= |  | =tests/test_report.py= |

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. In =tally/report.py=, write each amount of the table with a dollar sign before it, through the amount rendering the table and the JSON report share (D1).
2. Update the table's test in =tests/test_report.py=.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The order of the table's rows.
