---
task_name: json-dollar-test
description: Make the JSON test expect the table's dollar amounts
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams:
  - seam/table-amount
cites_scenarios: []
---

## Summary

Show amounts in the table with a dollar sign.

## Cited seams

| seam/table-amount | The table writes each amount with a dollar sign before it | =tally/report.py=: =format_table= |  | =tests/test_report.py= |

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. In =tests/test_json.py=, expect ="$900.00"= and ="$13.05"=, as the table now writes them.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The order of the table's rows.
