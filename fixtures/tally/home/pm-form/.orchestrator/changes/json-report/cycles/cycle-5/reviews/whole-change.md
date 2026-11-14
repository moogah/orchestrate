---
task_name: whole-change
merge_commit: {rev:json-report}
reviewed_at: 2026-11-05T11:50:00Z
finding_count: 1
clean_review: false
---

## Summary

Read the change from its base. One finding.

## Findings

### Finding 1: The usage message names no option

- kind: issue
- severity: low
- direction: sub-par-code
- locations:
  - file: tally/cli.py:1
- evidence: |
  The module docstring names [--json] only; an unknown option's message does not say which options exist.
- blocks: nothing
- recommended_action:
  kind: inline-fix
  detail: Name --json in the message.
