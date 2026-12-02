---
task_name: cents-helper
description: Render amounts through a module of their own
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams:
  - seam/table-amount
cites_scenarios: []
---

## Summary

Render amounts through a module of their own.

## Cited seams

| seam/table-amount | The table writes each amount with a dollar sign before it | =tally/report.py=: =format_table= |  | =tests/test_report.py= |

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. Move the rendering of cents out of =tally/report.py= into a module of its own, =tally/amounts.py= (=text(cents)=), the one place amounts are rendered: =_money= goes, and =format_table= calls =amounts.text=.
2. Add tests in =tests/test_cents.py=: amounts keep their cents, and the table renders its amounts through =tally/amounts.py=.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The JSON report.
