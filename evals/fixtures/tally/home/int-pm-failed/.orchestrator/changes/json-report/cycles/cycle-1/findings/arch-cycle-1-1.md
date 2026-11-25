---
finding_id: arch-cycle-1-1
trigger: conformance
kind: issue
severity: medium
class: invariant-gap
title: reporting § A refund is shown as a negative amount is stated and not met
discovered_from: batch-cycle-1
discovered_by: architect
evidence: _money(-1205) is "$-13.95"; the scenario says -12.05.
blocks: nothing
decoration: hardening
---

## Locations

- file: tally/report.py:17

## Why tests missed it

No test has a negative total.

## Recommended resolution

Render the sign apart from the amount in _money, with a test of a refund.
