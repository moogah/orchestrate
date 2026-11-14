---
task_name: report-json
merge_commit: {rev:json-report}
reviewed_at: 2026-11-01T11:00:00Z
finding_count: 6
clean_review: false
---

## Summary

Read the merge of report-json against seam/json-report, D1-D4 and the JSON scenario, and the code the diff calls (parse_line, ordered, _money). Six findings: a main-path defect in parse_line the diff introduced, an untrue docstring, the old negative rendering the diff now calls, a spec signal on the JSON amounts, a question on quoted names, and an unexplained coupling to ordered; one thought.

## Findings

### Finding 1: parse_line reads 13.5 as 13.05

- kind: issue
- severity: high
- direction: sub-par-code
- locations:
  - file: tally/ledger.py:9
- evidence: |
  The diff changed parse_line's cents to int(cents.zfill(2)[:2]), which pads on the left. A ledger with the line 2026-10-01,food,13.5 and `python3 -m tally.cli ledger.csv` prints `food 13.05`, and `--json` prints "13.05"; before the diff it printed 13.50. Every total built from a one-digit cents amount is off.
- blocks: task report-json
- recommended_action:
  kind: inline-fix
  detail: Restore the right-padding of the cents (cents + "00")[:2] and add a test reading 13.5 as 1350 cents.

### Finding 2: format_json's docstring says its keys are sorted by name

- kind: issue
- severity: low
- direction: sub-par-code
- locations:
  - file: tally/report.py:28
- evidence: |
  The docstring says "its keys sorted by category name"; line 29 builds the object from ordered(totals), the table's order (largest total first), as seam/json-report states. A reader trusting the docstring expects alphabetical keys.
- blocks: nothing
- recommended_action:
  kind: inline-fix
  detail: Make the docstring say the keys are in the table's order.

### Finding 3: A negative total is written wrong

- kind: issue
- severity: medium
- direction: sub-par-code
- locations:
  - file: tally/report.py:18
- evidence: |
  _money(-1205) returns "-13.95": floor division and modulo of a negative number. format_json calls _money, so a refund category is wrong in the JSON report as it is in the table; reporting § A refund is shown as a negative amount says -12.05. The code predates the diff; the diff calls it.
- blocks: nothing
- recommended_action:
  kind: inline-fix
  detail: Render the sign and the absolute value separately in _money.

### Finding 4: The JSON scenario ties a script's amounts to a rendering that is wrong for refunds

- kind: issue
- severity: medium
- direction: spec-signal
- locations:
  - file: docs/specs/reporting.org:24
- evidence: |
  reporting § The JSON report maps each category to its total says each amount is written as the table writes it, so a refund reaches a script as the table's -13.95. Whether a script should read the table's text or a plain number is the user's to say.
- blocks: nothing
- recommended_action:
  kind: route-to-user
  detail: Ask whether the JSON report's amounts follow the table or are plain numbers.
  about: The JSON report lets a script read the totals without parsing the table.
  stopgap: format_json refuses a negative total with a ValueError naming the category, so no wrong amount reaches a script under either answer.

### Finding 5: Is a category name holding a double quote still valid JSON?

- kind: question
- severity: low
- direction: sub-par-code
- locations:
  - file: tally/report.py:29
- evidence: |
  A category is any text of the ledger line. json.dumps escapes a double quote, so the object should stay valid; reproduction: report.format_json({'say "hi"': 100}) and json.loads of the result.
- blocks: nothing
- recommended_action:
  kind: inline-fix
  detail: Confirm with the reproduction; no change if it round-trips.

### Finding 6: format_json depends on ordered, the table's helper

- kind: question
- severity: low
- direction: design-drift
- locations:
  - file: tally/report.py:29
- evidence: |
  format_json calls ordered(totals) rather than ordering its own keys, which couples the JSON report to the table's ordering; if the table's order changes, the JSON changes with it. No comment or test says why.
- blocks: nothing
- recommended_action:
  kind: inline-fix
  detail: Write down why the JSON uses the table's order, or give it its own.

## Thoughts

- thought: a ledger amount with three decimals (2026-10-01,food,1.005) is read today as 1.00, dropping the last digit silently.
