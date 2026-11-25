---
task_name: refuse-options
description: Refuse an option tally does not know
change: json-report
status: ready
task_class: feature
on_critical_path: true
cites_seams:
  - seam/options
cites_scenarios:
  - reporting § An unknown option is refused
---

## Summary

Make =tally= refuse an option it does not know (G2), checked before the ledger is read (D2).

## Cited seams

| seam/options | An option =tally= does not know ends the run with the usage status and a message on standard error, and nothing on standard output | =tally/cli.py=: =main= | reporting § An unknown option is refused | =tests/test_cli.py= |

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. In =tally/cli.py=, check the words after the file name before reading the ledger: any word but =--json= ends the run with status 2 and =tally: unknown option <word>= on standard error, nothing on standard output.
2. Promote the pending test =tests/test_cli.py::Options::test_unknown_option_refused=.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass. It promotes the pending test =tests/test_cli.py::Options::test_unknown_option_refused=: remove its =unittest.expectedFailure= marker.

## Out of scope

The JSON report; an option given before the file name.
