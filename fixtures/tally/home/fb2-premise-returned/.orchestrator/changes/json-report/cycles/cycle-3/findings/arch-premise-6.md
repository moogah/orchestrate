---
finding_id: arch-premise-6
trigger: premise-check
kind: question
severity: medium
class: invariant-gap
title: Should a refund in the JSON report be -12.05 or a credit note?
discovered_from: json-negative
discovered_by: architect
seam: 
evidence: reporting § A refund is shown as a negative amount speaks of the table only
blocks: nothing
---

## Locations

- file: tally/report.py:27

## Why tests missed it

No test covers it.

## Recommended resolution

As the title says.
