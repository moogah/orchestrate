---
finding_id: arch-cycle-1-8
trigger: conformance
kind: issue
severity: low
class: vocabulary-mismatch
title: The design's Context says the cli prints the table; it also prints JSON
discovered_from: batch-cycle-1
discovered_by: architect
discovered_at: 2026-11-01T12:18:00Z
seam: seam/json-report
evidence: design.org's Context says =tally/cli.py= prints the table.; since report-json it prints the JSON report after --json. The sentence also leaves open whether --json may come before the file name.
blocks: nothing
---

## Locations

- file: docs/changes/json-report/design.org:4
  context: |
    the stale sentence

## Why tests missed it

Prose is not tested.

## Recommended resolution

Correct the Context sentence to name the JSON report. Product question: should tally --json FILE work too? Today the first word is always the file.
