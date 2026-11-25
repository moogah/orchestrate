---
task_name: ledger-stream
description: Read a ledger as it grows
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams:
  - seam/ledger-comments
cites_scenarios: []
---

## Summary

Read the lines a ledger gains while tally runs.

## Cited seams

| seam/ledger-comments | A ledger line that starts with =#= or =;= is a comment and counts in no total | =tally/ledger.py=: =load= | reporting § A comment line is skipped | =tests/test_ledger.py= |

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. Add a test in =tests/test_stream.py=.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The table.
