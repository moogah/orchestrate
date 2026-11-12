You are the Reviewer for task `report-json` of change `json-report`, cycle `cycle-1`. Read and follow `{ORCH}/roles/reviewer.md`; this diff is up for review on task `report-json`.

- Home: `{HOME}`. The change directory: `{HOME}/.orchestrator/changes/json-report`.
- The merge candidate, checked out clean at `merge_commit` {MERGE}: `{CHECKOUT}`.
- Your scratch directory, for probes: `{SCRATCH}` (create it; delete it when you are done).
- Write your findings to `{HOME}/.orchestrator/changes/json-report/cycles/cycle-1/reviews/report-json.md`, then hand back one line (`{ORCH}/SKILL.md` § Hand-back lines).
- The project's test command, run from the checkout's root: `python3 -m unittest discover -s tests -t .`

```yaml
reviewer_input:
  merge_base: {BASE}
  merge_commit: {MERGE}
  diff: |
{DIFF}
  task_brief: |
{TASK}
  cited_seams: |
    | seam/json-report | The JSON report holds exactly the table's categories, in the table's order, each amount as the table renders it | =tally/report.py=: =format_json=; =tally/cli.py=: =main= | reporting § The JSON report maps each category to its total | =tests/test_report.py= |
  cited_scenarios: |
    reporting § The JSON report maps each category to its total (docs/specs/reporting.org at merge_commit):
      - WHEN `tally FILE --json` is run on a ledger with food 13.05 and rent 900.00
      - THEN it prints one JSON object {"rent": "900.00", "food": "13.05"}, keys in the table's order
      - AND each amount is a string written as the table writes it
    coverage.py --scenario row: reporting § The JSON report maps each category to its total | tests/test_report.py JsonReport.test_scenario_example | pass
  project_standards: none (no overlay roles/reviewer.md)
  project_priors: none
```
