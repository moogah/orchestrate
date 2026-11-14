---
task_name: context-correction
description: Correct the design's Context on the cli's options
change: json-report
status: ready
task_class: doc
on_critical_path: false
cites_seams:
  - seam/json-report
cites_scenarios: []
---

## Summary

=design.org='s Context says =tally/cli.py= reads no options; since report-json it reads =--json=. Correct the sentence.

## Cited seams

| seam/json-report | The JSON report holds exactly the table's categories, in the table's order, each amount as the table renders it | =tally/report.py=: =format_json=; =tally/cli.py=: =main= | reporting § The JSON report maps each category to its total | =tests/test_json.py= |

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. In =docs/changes/json-report/design.org=, * Context, say the cli prints the table, or the JSON report when =--json= follows the file name.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

Any code.
