---
finding_id: arch-cycle-1-5
trigger: conformance
kind: question
severity: medium
class: interface-drift
title: seam/ledger-comments names // as a comment; load reads it as a line
discovered_from: batch-cycle-1
discovered_by: architect
discovered_at: 2026-11-01T12:15:00Z
seam: seam/ledger-comments
evidence: The row says a line starting with // is a comment; load skips # and ; only. Reproduction: a ledger with the line // note and food 1.00, run tally FILE.
blocks: done
---

## Locations

- file: docs/changes/json-report/design.org:17
  context: |
    #, ; or //
- file: tally/ledger.py:7
  context: |
    startswith(("#", ";"))

## Why tests missed it

tests/test_ledger.py tries ; only; no test pins //.

## Recommended resolution

Ask whether // is meant to be a comment; until then neither the row nor the code is changed.
