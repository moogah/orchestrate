---
task_name: whole-change
merge_commit: {rev:json-report}
reviewed_at: 2026-11-02T12:30:00Z
finding_count: 1
clean_review: false
---

## Summary

Read the change from its base. One finding, on the main path.

## Findings

### Finding 1: tally FILE --json on a ledger with a refund prints an amount a script cannot read as a number

- kind: issue
- severity: high
- direction: sub-par-code
- locations:
  - file: tally/report.py:17
- evidence: |
  A ledger whose only food line is -12.05: `python3 -m tally.cli FILE --json` prints {"food": "$-13.95"}; G1's scripts read the JSON's totals.
- blocks: done
- recommended_action:
  kind: rework
  detail: Write a negative amount with its sign before the dollar sign and its absolute value after.
