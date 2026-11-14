---
task_name: csv-export
description: Print the totals as CSV lines for the spreadsheet
change: ledger-reading
status: externalised
task_class: feature
on_critical_path: false
discovered_from: disc-ledger-reading-2
discovered_by: reviewer
discovered_class: shape-fragmentation
cites_seams: []
cites_scenarios: []
---

## Summary

=tally FILE --csv= prints one =category,amount= line per category, so the monthly spreadsheet can import the totals without the =sheets= script. No spec states a CSV form.
