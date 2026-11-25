---
task_name: json-escape
description: Escape a category's quotes in the JSON report
change: json-report
status: ready
task_class: feature
on_critical_path: false
agent:
  implementor: opus, high
  reason: it failed once at the role default; the escaping has three cases to test
cites_seams:
  - seam/json-report
cites_scenarios: []
---

## Summary

Carried from cycle 2, where it failed.

## Implementation steps

1. Let =json.dumps= escape the category names; test a name with a double quote.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The table.
