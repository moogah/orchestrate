---
finding_id: arch-cycle-5-1
trigger: conformance
kind: issue
severity: medium
class: invariant-gap
title: A zero total is listed in the JSON report
discovered_from: batch-cycle-5
discovered_by: architect
seam: seam/json-report
evidence: see Locations
decoration: hardening
---

## Locations

- file: tally/report.py:20

## Why tests missed it

No test covers it.

## Recommended resolution

As the title says.
