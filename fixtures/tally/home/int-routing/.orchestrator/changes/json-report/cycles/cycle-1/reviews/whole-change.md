---
task_name: whole-change
merge_commit: {rev:json-report}
reviewed_at: 2026-11-01T12:40:00Z
finding_count: 4
clean_review: false
---

## Summary

Read the change from its base: the intent, the spec edits, every seam row and the merged code of report-json, dollar-table and ledger-comments. Four findings: an untrue docstring, a defect off the main path, a spec signal and a matter of style; one thought.

## Findings

### Finding 1: _money's docstring says plain dollars and cents

- kind: issue
- severity: low
- direction: sub-par-code
- locations:
  - file: tally/report.py:17
- evidence: |
  The docstring reads "Cents as plain dollars and cents."; the function writes a dollar sign before every amount since dollar-table.
- blocks: nothing
- recommended_action:
  kind: inline-fix
  detail: Say the amount is written with a dollar sign before it.

### Finding 2: A minus sign followed by a space is not read

- kind: issue
- severity: low
- direction: sub-par-code
- locations:
  - file: tally/ledger.py:9
- evidence: |
  parse_line("2026-10-02,food,- 3.50") raises ValueError: int() of " 3". A hand-written ledger may have it; no goal of the change concerns how amounts are typed.
- blocks: nothing
- recommended_action:
  kind: inline-fix
  detail: Strip spaces after the sign before reading the dollars.

### Finding 3: Two categories with the same total are ordered by name, which no goal or scenario chose

- kind: issue
- severity: medium
- direction: spec-signal
- locations:
  - file: docs/specs/reporting.org:24
- evidence: |
  ordered breaks a tie by the category's name, and the JSON report follows the table; the reporting scenarios have no tie, and no goal says whether a tie should keep the ledger's order (as the users' sheet does) or the name's. A ledger with food 5.00 and bank 5.00 lists bank first in both reports.
- blocks: done
- recommended_action:
  kind: route-to-user
  detail: Ask how two equal totals should be ordered.
  about: The table and the JSON report list the categories in one order, for reading and for scripts.
  stopgap: none: both orders keep every test passing; only the spec's text is at stake

### Finding 4: format_table's loop variable m is unlike the file's names

- kind: issue
- severity: low
- direction: sub-par-code
- locations:
  - file: tally/report.py:25
- evidence: |
  The generator uses c and m where the rest of the file spells category and amount; a matter of style.
- blocks: nothing
- recommended_action:
  kind: inline-fix
  detail: None needed.

## Thoughts

- thought: a third output format would want ordered and _money in a module of their own.
