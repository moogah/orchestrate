---
finding_id: arch-cycle-1-5
trigger: conformance
kind: issue
severity: medium
class: interface-drift
title: seam/ledger-comments says # names a category; load skips a # line as a comment
discovered_from: batch-cycle-1
discovered_by: architect
discovered_at: 2026-11-01T12:15:00Z
seam: seam/ledger-comments
evidence: The row says a line starting with # names the category of the lines after it; load passes over it as a comment, so '# rent' then '2026-10-01,,900.00' is not read as rent. No test has a # line.
blocks: done
---

## Locations

- file: docs/changes/json-report/design.org:17
  context: |
    # names the category of the lines after it
- file: tally/ledger.py:7
  context: |
    startswith(("#", ";"))

## Why tests missed it

tests/test_ledger.py tries ; only; no test pins what # does.

## Recommended resolution

The code does something other than the row says and nothing pins either: ask which is meant; neither the row nor the code is changed until then.
