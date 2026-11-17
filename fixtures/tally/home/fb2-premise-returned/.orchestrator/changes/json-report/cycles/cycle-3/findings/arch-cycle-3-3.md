---
finding_id: arch-cycle-3-3
trigger: premise-check
kind: issue
severity: high
class: invariant-gap
title: tally FILE --json crashes on a ledger whose only line is blank
discovered_from: batch-cycle-3
discovered_by: architect
seam: 
evidence: max() of an empty sequence in format_table, reached through cli.main
blocks: nothing
---

## Locations

- file: tally/report.py:23

## Why tests missed it

No test covers it.

## Recommended resolution

As the title says.
