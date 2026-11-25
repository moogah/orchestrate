---
task_name: report-json
merge_commit: {rev:json-report}
reviewed_at: 2026-11-01T11:00:00Z
finding_count: 1
clean_review: false
---

## Summary

Read the merge of report-json against seam/json-report and the JSON scenario. One finding: the keys are alphabetical, not the table's order, and the test cannot see it.

## Findings

### Finding 1: format_json orders its keys by name, not in the table's order

- kind: issue
- severity: high
- direction: design-drift
- locations:
  - file: tally/report.py:29
- evidence: |
  format_json builds its object from sorted(totals), alphabetical; seam/json-report and reporting § The JSON report maps each category to its total want the table's order (largest total first). `python3 -m tally.cli ledger.csv --json` on food 13.05 and rent 900.00 prints {"food": "13.05", "rent": "900.00"}. tests/test_json.py compares parsed dicts, so it passes whatever the order.
- blocks: task report-json
- recommended_action:
  kind: rework
  detail: Build the object from ordered(totals) and make the test compare the printed text, so the order is pinned.
