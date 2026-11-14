---
finding_id: arch-premise-5
trigger: premise-check
kind: issue
severity: low
class: invariant-gap
title: seam/json-report names format_json; the code and tests/test_json.py have to_json
discovered_from: batch-cycle-3
discovered_by: architect
seam: 
evidence: tally/report.py: def to_json; tests/test_json.py calls report.to_json
blocks: nothing
---

## Locations

- file: tally/report.py:27

## Why tests missed it

No test covers it.

## Recommended resolution

As the title says.
