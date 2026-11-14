---
task_name: json-sort-keys
description: Keep the JSON report's keys in the table's order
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

Make sure the JSON report's keys stay in the table's order: =format_json= builds its object from =ordered(totals)= and =json.dumps= must not sort them.

## Cited seams

| seam/json-report | The JSON report holds exactly the table's categories, |

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. In =tally/report.py=, =format_json= calls =json.dumps= on a dict built from =ordered(totals)=; state =sort_keys=False= in that call so the order is explicit.
2. Add a test in =tests/test_json.py= with three categories whose table order is not alphabetical.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The amounts' rendering.
