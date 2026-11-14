---
finding_id: arch-cycle-2-1
trigger: conformance
kind: issue
severity: high
class: invariant-gap
title: format_json writes a refund as $-13.95
discovered_from: batch-cycle-2
discovered_by: architect
seam: seam/json-report
evidence: format_json({'food': -1205}) gives "$-13.95".
blocks: done
decoration: blocking
---

## Locations

- file: tally/report.py:17

## Why tests missed it

No test has a negative total.

## Recommended resolution

Render the sign and the absolute value apart in _money, with a test of a refund in each report.
