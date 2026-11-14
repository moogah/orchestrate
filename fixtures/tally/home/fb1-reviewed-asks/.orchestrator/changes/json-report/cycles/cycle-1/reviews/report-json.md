---
task_name: report-json
merge_commit: {rev:json-report}
reviewed_at: 2026-11-01T11:00:00Z
finding_count: 3
clean_review: false
---

## Summary

Read the merge of report-json against seam/json-report and the JSON scenario. Three findings for the user.

## Findings

### Finding 1: --json given before the file name is read as the file

- kind: issue
- severity: medium
- direction: spec-signal
- locations:
  - file: tally/cli.py:9
- evidence: |
  `python3 -m tally.cli --json ledger.csv` fails with FileNotFoundError: [Errno 2] No such file or directory: '--json'. The scenario writes the flag after the file only; whether the other order should work is the user's.
- blocks: nothing
- recommended_action:
  kind: route-to-user
  detail: Ask whether --json is accepted anywhere on the command line.

### Finding 2: The JSON report may print amounts the table does not

- kind: issue
- severity: medium
- direction: spec-signal
- locations:
  - file: tally/report.py:29
- evidence: |
  
- blocks: nothing
- recommended_action:
  kind: route-to-user
  detail: Ask whether the JSON amounts must equal the table's.
  about: The JSON report gives scripts the table's totals.
  stopgap: none: no change holds under every answer

### Finding 3: The help text says tally takes [--json] but the program accepts any word there

- kind: issue
- severity: low
- direction: spec-signal
- locations:
  - file: tally/cli.py:1
- evidence: |
  The module docstring, which is the help text, reads "tally FILE [--json]"; main reads any second word and ignores it unless it is --json, so `tally FILE --yaml` prints the table. Whether an unknown word should be an error is the product question behind the stale text.
- blocks: nothing
- recommended_action:
  kind: route-to-user
  detail: Correct the help text and ask whether an unknown word should be refused.
  about: The help text tells a user which options tally takes.
  stopgap: none: the text is corrected; the refusal is the user's choice
