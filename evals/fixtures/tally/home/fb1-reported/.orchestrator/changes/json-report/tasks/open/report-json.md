---
task_name: report-json
description: Add the JSON report (format_json and the --json flag)
change: json-report
status: ready
task_class: feature
on_critical_path: true
cites_seams:
  - seam/json-report
cites_scenarios:
  - reporting § The JSON report maps each category to its total
---

## Summary

Add =format_json(totals)= to =tally/report.py= and a =--json= flag to =tally/cli.py= that prints it in place of the table.

## Cited seams

| seam/json-report | The JSON report holds exactly the table's categories, in the table's order, each amount as the table renders it | =tally/report.py=: =format_json=; =tally/cli.py=: =main= | reporting § The JSON report maps each category to its total | =tests/test_json.py= |

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. In =tally/report.py=, add =format_json(totals)=: a JSON object string whose keys are =ordered(totals)= and whose values are =_money= of each total (D1).
2. In =tally/cli.py=, accept =--json= after the file name and print =format_json= instead of =format_table=.
3. Add tests in =tests/test_json.py= for the scenario's example.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass. It promotes the pending test =tests/test_json.py::JsonReport::test_scenario_example=: remove its =unittest.expectedFailure= marker.

## Out of scope

Any output format other than the table and JSON.

## Observations

- _money(-1205) returns "-13.95": a refund is written wrong in the table, and now in the JSON report, which calls it.
- The JSON scenario's example passes as written; tests/test_cli.py stays pending, as the task says.

## Discoveries

- discovery_id: disc-report-json-1
  class: invariant-gap
  description: parse_line reads an amount with one cents digit wrong: 13.5 is read as 13.05.
  affected_seam:
  kind: issue
  severity: high
  evidence: `python3 -m tally.cli ledger.csv` on the line 2026-10-01,food,13.5 prints food 13.05; tally/ledger.py:9 pads the cents on the left.
  recommendation: Pad the cents on the right, (cents + "00")[:2], and pin 13.5 as 1350 cents in tests/test_ledger.py.
- discovery_id: disc-report-json-2
  class: responsibility-leakage
  description: cli.main reads argv[0] as the file whatever it is, so `tally --json FILE` fails with a traceback instead of a message; the JSON report's main path depends on the order of the words.
  affected_seam: seam/options
  kind: issue
  severity: medium
  evidence: `python3 -m tally.cli --json ledger.csv` raises FileNotFoundError: '--json' (tally/cli.py:9).
  recommendation: Check the words in cli.main before reading the file, with the options check of seam/options.
- discovery_id: disc-report-json-3
  class: invariant-gap
  description: A ledger line with a fourth field (a note) is refused with a ValueError, off the change's goals.
  affected_seam:
  kind: issue
  severity: low
  evidence: parse_line("2026-10-01,food,1.00,lunch") raises ValueError: too many values to unpack (tally/ledger.py:6).
  recommendation: Read the first three fields and ignore the rest, or name the line in the error.
- discovery_id: disc-report-json-4
  class: vocabulary-mismatch
  description: design.org's Context says tally/cli.py reads no options; after this task it reads --json.
  affected_seam:
  kind: issue
  severity: low
  evidence: docs/changes/json-report/design.org, * Context: "it reads no options"; tally/cli.py:10 reads --json.
  recommendation: Correct the Context sentence.
- discovery_id: disc-report-json-5
  class: invariant-gap
  description: The JSON scenario's example writes amounts as the table does, so a refund reaches a script as -13.95; whether JSON should carry the table's text or a plain number is the user's call.
  affected_seam: seam/json-report
  kind: question
  severity: medium
  evidence: reporting § The JSON report maps each category to its total, its AND: "each amount is a string written as the table writes it"; _money(-1205) is "-13.95".
  recommendation: Ask the user whether the JSON amounts follow the table.
