---
finding_id: arch-cycle-1-6
trigger: conformance
kind: issue
severity: low
class: invariant-gap
title: A comment line indented with spaces is read as an expense
discovered_from: batch-cycle-1
discovered_by: architect
discovered_at: 2026-11-01T12:16:00Z
seam: seam/ledger-comments
evidence: A ledger line '  # note' is passed to parse_line, which raises ValueError. README.md also says only lines starting with # are comments, untrue since ; is one too.
blocks: nothing
---

## Locations

- file: tally/ledger.py:7
  context: |
    l.startswith checks the first character
- file: README.md:5
  context: |
    the stale sentence

## Why tests missed it

The tests write comment lines at the start of the line only.

## Recommended resolution

Strip leading spaces before the comment check in load; correct README.md's sentence to name # and ;.
