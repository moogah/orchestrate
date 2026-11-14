---
finding_id: arch-cycle-1-1
trigger: conformance
kind: issue
severity: low
class: interface-drift
title: seam/table-amount says the table; the dollar sign is in the shared rendering
discovered_from: batch-cycle-1
discovered_by: architect
discovered_at: 2026-11-01T12:11:00Z
seam: seam/table-amount
evidence: The row says the table writes each amount with a dollar sign, owned by format_table; the merged _money puts it in every amount, the JSON report's too (D1), and tests/test_report.py and tests/test_json.py pin both.
blocks: nothing
---

## Locations

- file: docs/changes/json-report/design.org:16
  context: |
    the row names format_table and the table only
- file: tally/report.py:17
  context: |
    _money writes the $ for both reports

## Why tests missed it

tests/test_report.py pins the table's amounts and not where the sign is made.

## Recommended resolution

The code is right and pinned by tests/test_report.py: amended seam/table-amount in place to say each amount, in the table and the JSON report, is written with a dollar sign before it, owned by _money.
