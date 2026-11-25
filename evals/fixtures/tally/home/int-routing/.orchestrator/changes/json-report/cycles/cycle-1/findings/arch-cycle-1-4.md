---
finding_id: arch-cycle-1-4
trigger: conformance
kind: issue
severity: medium
class: invariant-gap
title: D3 promises alphabetical order; the code orders by total, as a scenario requires
discovered_from: batch-cycle-1
discovered_by: architect
discovered_at: 2026-11-01T12:14:00Z
seam: 
evidence: ordered sorts by descending total; D3 says alphabetically; reporting § Categories are ordered by total says rent before food.
blocks: done
---

## Locations

- file: docs/changes/json-report/design.org:9
  context: |
    the promise
- file: tally/report.py:12
  context: |
    by descending total

## Why tests missed it

The tests pin the scenario's order, which contradicts D3.

## Recommended resolution

Keep the code (the scenario states the order); D3 conflicts with the spec and only the user can say which they meant.
