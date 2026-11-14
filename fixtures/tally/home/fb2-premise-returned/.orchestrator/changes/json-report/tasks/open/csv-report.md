---
task_name: csv-report
description: Print the totals as CSV with --csv
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams:
  - seam/json-report
cites_scenarios: []
---

## Summary

Print the totals as CSV with --csv.

## Implementation steps

1. Add =to_csv= to =tally/report.py= and =--csv= to =tally/cli.py=.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The table.
