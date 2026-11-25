---
finding_id: arch-cycle-1-2
trigger: conformance
kind: issue
severity: low
class: vocabulary-mismatch
title: The JSON scenario's example still writes 900.00 without the sign
discovered_from: batch-cycle-1
discovered_by: architect
discovered_at: 2026-11-01T12:12:00Z
seam: seam/json-report
evidence: reporting § The JSON report maps each category to its total gives {"rent": "900.00", "food": "13.05"}; tests/test_json.py, changed by the inline fix after dollar-table, expects "$900.00" and passes.
blocks: nothing
---

## Locations

- file: docs/specs/reporting.org:24
  context: |
    it prints one JSON object {"rent": "900.00", ...}

## Why tests missed it

The inline fix changed the test, not the scenario; nothing compares the two.

## Recommended resolution

The code and tests/test_json.py are right (execute journaled it): corrected the scenario's example to {"rent": "$900.00", "food": "$13.05"}, pinned by tests/test_json.py.
