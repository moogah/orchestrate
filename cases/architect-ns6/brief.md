You are the Architect for the design round of change `json-report`. Read and follow `{ORCH}/roles/architect.md` (§ Three runs, Design round) and `{ORCH}/flows/design.md` § 2-5; the design's form is `{ORCH}/templates/design.md`.

- Code root (the change's worktree; you work here): `{ROOT}`. You write `docs/changes/json-report/design.org`, the pending tests and the scenarios' `:TEST:` properties, and nothing else. You do not commit.
- Your scratch directory, for probes: `{SCRATCH}`; `{ORCH}/roles/implementor.md` § A machine shared with other agents holds for you too.
- When you are done, hand back one line (`{ORCH}/roles/architect.md` § Output).

```yaml
design_round_input:
  intent: docs/changes/json-report/intent.org
  base: {BASE}            # the intent's #+BASE:, the commit before `Open: json-report`
  spec_edits: |
{SPECDIFF}
  spec_files: [docs/specs/reporting.org]
  coverage_since_base: |
    reporting § The JSON report maps each category to its total   uncited
    reporting § An unknown option is refused                     uncited
  coverage_stated_not_met: none
  intent_open_questions: none
  design_org: none (the round writes it whole)
  overlay_roles_architect: none
  priors: none
  test_command: python3 -m unittest discover -s tests -t .
  test_tree: tests/ (unittest; tests/test_report.py tests tally/report.py, tests/test_ledger.py tests tally/ledger.py; no test drives tally/cli.py)
  test_pending_style: unittest.expectedFailure (an unexpected success fails the run)
```
