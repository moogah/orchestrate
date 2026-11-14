---
task_name: ledger-check
description: Check a ledger file's lines before the totals are taken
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

=tally check FILE= reads a ledger file and names each malformed line by its line number (a missing field, an amount that is not dollars and cents), exiting 1 when it finds one; it takes no totals and prints no report. The bookkeeper runs it on the bank's export before anyone reads the totals. No spec states how a ledger file is read or checked.
