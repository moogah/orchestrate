---
task_name: refund-cite
description: Cite the refund scenario from the test that shows it
change: json-report
status: ready
task_class: chore
on_critical_path: false
cites_seams: []
cites_scenarios:
  - reporting § A refund is shown as a negative amount
---

## Summary

=reporting § A refund is shown as a negative amount= is cited by no test, though the table already shows a refund as a negative amount: =tests/test_report.py::Report::test_refund_row= passes at HEAD. Cite the scenario from that test, so coverage counts it.

## Implementation steps

1. Add the line =Scenario: reporting § A refund is shown as a negative amount= to the docstring of =tests/test_report.py::Report::test_refund_row=.
2. No code changes: =format_table= already writes a refund as a negative amount.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass; =coverage.py= lists the refund scenario as cited.

## Out of scope

The JSON report.
