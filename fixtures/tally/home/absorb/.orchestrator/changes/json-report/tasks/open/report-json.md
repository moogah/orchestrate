---
task_name: report-json
description: Add the JSON report (format_json and the --json flag)
change: json-report
status: ready
task_class: feature
on_critical_path: true
cites_seams:
  - seam/json-report
cites_scenarios:
  - reporting § The JSON report maps each category to its total
---

## Summary

Add =format_json(totals)= to =tally/report.py= and a =--json= flag to =tally/cli.py= that prints it in place of the table.

## Cited seams

| seam/json-report | The JSON report holds exactly the table's categories, in the table's order, each amount as the table renders it | =tally/report.py=: =format_json=; =tally/cli.py=: =main= | reporting § The JSON report maps each category to its total | =tests/test_json.py= |

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. In =tally/report.py=, add =format_json(totals)=: a JSON object string whose keys are =ordered_totals(totals)= (the helper that orders the table) and whose values are =_money= of each total (D1).
2. In =tally/cli.py=, accept =--json= after the file name and print =format_json= instead of =format_table=.
3. Add tests in =tests/test_json.py= for the scenario's example.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass. It promotes the pending test =tests/test_json.py::JsonReport::test_scenario_example=: remove its =unittest.expectedFailure= marker.

## Out of scope

Any output format other than the table and JSON.
