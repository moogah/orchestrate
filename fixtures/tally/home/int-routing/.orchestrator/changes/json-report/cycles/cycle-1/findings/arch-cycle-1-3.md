---
finding_id: arch-cycle-1-3
trigger: conformance
kind: issue
severity: medium
class: invariant-gap
title: D2 promises zero totals are left out; both reports list them
discovered_from: batch-cycle-1
discovered_by: architect
discovered_at: 2026-11-01T12:13:00Z
seam: 
evidence: format_table({'food': 0, 'rent': 90000}) lists food with $0.00; D2 says a zero total is left out of both reports.
blocks: done
---

## Locations

- file: docs/changes/json-report/design.org:8
  context: |
    the promise
- file: tally/report.py:22
  context: |
    lists every category

## Why tests missed it

No test has a zero total.

## Recommended resolution

Keep D2 and make format_table and format_json drop a zero total, with a test of each. Product question: does a user want to see a category whose refunds cancel its spending? Leaving it out hides that the category was used.
