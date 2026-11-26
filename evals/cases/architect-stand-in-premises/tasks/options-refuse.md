---
task_name: options-refuse
description: Refuse an option tally does not know
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams:
  - seam/options
cites_scenarios:
  - reporting § An unknown option is refused
---

## Summary

Make =tally= refuse an option it does not know, as the options scenario states.

## Cited seams

| seam/options | An option =tally= does not know ends the run with the usage status and a message on standard error, and nothing on standard output | =tally/cli.py=: =main= | reporting § An unknown option is refused | =tests/test_cli.py= |

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. In =tally/cli.py=, =main= reads its first argument as the ledger file and today looks only for =--json= among the rest, ignoring any other word. Before the ledger is read, make it end the run with status 2 and =tally: unknown option <word>= on standard error for any word after the file but =--json=.
2. Promote the pending test =tests/test_cli.py::Options::test_unknown_option_refused= (it writes its ledger with =tests/support.py='s =ledger_file=): remove its =unittest.expectedFailure= marker.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass. It promotes =tests/test_cli.py::Options::test_unknown_option_refused=.

## Out of scope

Options other than =--json=; the order of the words.
