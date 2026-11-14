---
task_name: json-rename
description: Name the JSON report's function to_json
change: json-report
status: done
task_class: refactor
on_critical_path: false
cites_seams:
  - seam/json-report
cites_scenarios: []
---

## Summary

Rename format_json to to_json, with its callers and test.
