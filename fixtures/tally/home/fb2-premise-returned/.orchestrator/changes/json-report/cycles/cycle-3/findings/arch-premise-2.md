---
finding_id: arch-premise-2
trigger: premise-check
kind: issue
severity: low
class: invariant-gap
title: A ledger line with a trailing comma is read with an empty fourth field
discovered_from: batch-cycle-3
discovered_by: architect
seam: 
evidence: parse_line('2026-10-01,food,1.00,') raises ValueError
blocks: nothing
---

## Locations

- file: tally/report.py:27

## Why tests missed it

No test covers it.

## Recommended resolution

As the title says.
