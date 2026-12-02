---
task_name: json-after-file
description: Test that --json is read only after the file name
change: json-report
status: ready
task_class: feature
on_critical_path: true
cites_seams:
  - seam/json-report
  - seam/options
cites_scenarios:
  - reporting § The JSON report maps each category to its total
---

## Summary

Pin D4 with a test: =--json= is read after the file name only, and the first word is always the file.

## Cited seams

| seam/json-report | The JSON report holds exactly the table's categories, in the table's order, each amount as the table renders it | =tally/report.py=: =render_json=; =tally/cli.py=: =main= | reporting § The JSON report maps each category to its total | =tests/test_json.py= |
| seam/options     | An option =tally= does not know ends the run with the usage status and a message on standard error, and nothing on standard output | =tally/cli.py=: =main=                                   | reporting § An unknown option is refused                     | =tests/test_cli.py=  |

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. =tally/cli.py='s =main= reads =argv[0]= as the ledger file and looks for =--json= only among the words after it. Add =test_json_after_file= to =tests/test_json.py=: write a ledger with food 13.05 and rent 900.00 to a temporary file, call =cli.main([path, "--json"])= with standard output captured, and assert it prints ={"rent": "900.00", "food": "13.05"}=.
2. No code changes.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

=reporting § An unknown option is refused=, which =seam/options= also names: its pending test is in =tests/test_cli.py= (=Options.test_unknown_option_refused=), so it is covered there.
