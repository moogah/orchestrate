---
task_name: json-tie-order
description: Test that the JSON report orders a tie as the table does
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

Hold the JSON report's order to the table's for two categories with the same total.

## Cited seams

| seam/json-report | The JSON report holds exactly the table's categories, in the table's order, each amount as the table renders it | =tally/report.py=: =render_json=; =tally/cli.py=: =main= | reporting § The JSON report maps each category to its total | =tests/test_json.py= |

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. =tally/report.py='s =ordered= sorts categories by descending total and a tie by name, and =format_json= writes its keys in =ordered='s order. Add =test_tie_in_table_order= to =tests/test_json.py=: for ={"rent": 500, "food": 500}=, assert the JSON report's keys are =["food", "rent"]=, the order =report.format_table= lists them in.
2. No code changes.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

=reporting § Categories are ordered by total=: its test =tests/test_report.py::Report::test_table_order_and_amounts= passes at HEAD, so the table's own order is already held.
