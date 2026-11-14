---
finding_id: arch-cycle-2-2
trigger: conformance
kind: issue
severity: low
class: interface-drift
title: seam/table-amount's owning symbol is format_table; the sign is in _money
discovered_from: batch-cycle-2
discovered_by: architect
seam: seam/table-amount
evidence: The dollar sign is written by _money, which both reports call.
blocks: nothing
decoration: hardening
---

## Locations

- file: tally/report.py:17

## Why tests missed it

tests/test_report.py pins the text, not where it is made.

## Recommended resolution

Amended seam/table-amount's owning symbols to name _money.
