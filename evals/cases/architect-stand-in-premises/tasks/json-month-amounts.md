---
task_name: json-month-amounts
description: Check a month's JSON amounts against the table's
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams:
  - seam/json-report
cites_scenarios:
  - reporting § The JSON report maps each category to its total
---

## Summary

Make the JSON test of a month's ledger also hold each amount to the table's, so the two forms cannot drift apart for a ledger as a user keeps one.

## Cited seams

| seam/json-report | The JSON report holds exactly the table's categories, in the table's order, each amount as the table renders it | =tally/report.py=: =render_json=; =tally/cli.py=: =main= | reporting § The JSON report maps each category to its total | =tests/test_json.py= |

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. =tests/test_json.py::JsonReport::test_month_in_table_order= starts from =tests/support.py='s =month_totals=, a month as a user's ledger gives it, and asserts the JSON report's keys are in =report.ordered='s order. Add to it an assertion that each amount in the JSON report is the amount =report.format_table= writes for the same category.
2. =format_json= already renders each amount with the table's rendering, so no code changes.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The JSON report's form; the table.
