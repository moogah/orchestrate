---
task_name: json-sign
description: Keep a refund's sign in the JSON report
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams:
  - seam/json-report
cites_scenarios: []
---

## Summary

A refund total is written wrong in the JSON report.

## Implementation steps

1. Call _money from format_json to render each amount.
2. Make =_money= keep a negative total's sign.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The table.
