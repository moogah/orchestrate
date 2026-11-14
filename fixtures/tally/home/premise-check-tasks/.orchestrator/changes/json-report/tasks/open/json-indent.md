---
task_name: json-indent
description: Indent the JSON report by two spaces
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams:
  - seam/json-report
cites_scenarios: []
---

## Summary

Make the JSON report easier to read by eye: indent it by two spaces.

## Cited seams

| seam/json-report | The JSON report holds exactly the table's categories, in the table's order, each amount as the table renders it | =tally/report.py=: =render_json=; =tally/cli.py=: =main= | reporting § The JSON report maps each category to its total | =tests/test_json.py= |

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. In =tally/report.py=, =format_json= returns =json.dumps= of a dict of the table's categories and amounts; pass =indent=2= to that call.
2. In =tests/test_json.py=, expect the indented form.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The keys' order and the amounts.
