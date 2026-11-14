---
finding_id: arch-cycle-3-7
trigger: premise-check
kind: issue
severity: medium
class: invariant-gap
title: options-help's usage line will name --json, but cli.main reads any word as an option
discovered_from: options-help
discovered_by: architect
seam: 
evidence: tally/cli.py: argv[1:] is not checked
blocks: nothing
---

## Locations

- file: tally/report.py:27

## Why tests missed it

No test covers it.

## Recommended resolution

As the title says.
