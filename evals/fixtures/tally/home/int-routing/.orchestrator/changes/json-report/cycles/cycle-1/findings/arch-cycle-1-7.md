---
finding_id: arch-cycle-1-7
trigger: conformance
kind: issue
severity: low
class: invariant-gap
title: An amount of $1000000.00 or more pushes its row out of line
discovered_from: batch-cycle-1
discovered_by: architect
discovered_at: 2026-11-01T12:17:00Z
seam: seam/table-amount
evidence: With the dollar sign an amount of 1000000.00 is eleven characters; format_table's column is ten, so that row's amount is shifted one place right.
blocks: nothing
---

## Locations

- file: tally/report.py:25
  context: |
    the amount column is ten wide

## Why tests missed it

No test has an amount of a million.

## Recommended resolution

Widen the amount column to the widest amount, or leave it as the user's standing rule on the table's columns says.
