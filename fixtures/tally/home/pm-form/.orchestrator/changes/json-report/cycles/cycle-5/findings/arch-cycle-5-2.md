---
finding_id: arch-cycle-5-2
trigger: conformance
kind: question
severity: low
class: invariant-gap
title: Is a category with a comma read whole?
discovered_from: batch-cycle-5
discovered_by: architect
seam: seam/json-report
evidence: see Locations
decoration: blocking
---

## Locations

- file: tally/report.py:20

## Why tests missed it

No test covers it.

## Recommended resolution

As the title says.
