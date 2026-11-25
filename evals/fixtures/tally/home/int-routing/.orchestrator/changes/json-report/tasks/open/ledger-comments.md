---
task_name: ledger-comments
description: Accept ; as a comment line in a ledger file
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams:
  - seam/ledger-comments
cites_scenarios:
  - reporting § A comment line is skipped
---

## Summary

Accept ; as a comment line in a ledger file, as # is accepted today.

## Cited seams

| seam/ledger-comments | A ledger line that starts with =;= is a comment and counts in no total; one that starts with =#= names the category of the lines after it | =tally/ledger.py=: =load= | reporting § A comment line is skipped | =tests/test_ledger.py= |

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. In =tally/ledger.py=, have =load= pass over a line that starts with =;= as it passes over one that starts with =#=.
2. Add a test in =tests/test_ledger.py= for the scenario's example.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

How a line that is not a comment is read.
