---
task_name: json-pretty
description: Indent the JSON report
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams:
  - seam/json-report
cites_scenarios: []
---

## Summary

Indent the JSON report by two spaces.

## Implementation steps

1. Pass =indent=2= to =json.dumps= in =format_json=.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The table.
