You are the Implementor for task `report-json` of change `json-report`, cycle `cycle-1`. Read and follow `{ORCH}/roles/implementor.md`.

1. Task body (you append `## Observations` and `## Discoveries` to it; you never commit it): `{TASKFILE}`

{TASK}

2. Cited seam rows and scenarios.

   seam/json-report (`docs/changes/json-report/design.org` § Seams), verbatim — reference material to pressure-test, not authority to defer to:

   | seam/json-report | The JSON report holds exactly the table's categories, in the table's order, each amount as the table renders it | =tally/report.py=: =format_json=; =tally/cli.py=: =main= | reporting § The JSON report maps each category to its total | =tests/test_report.py= |

   reporting § The JSON report maps each category to its total (`docs/specs/reporting.org`):
   - WHEN `tally FILE --json` is run on a ledger with food 13.05 and rent 900.00
   - THEN it prints one JSON object {"rent": "900.00", "food": "13.05"}, keys in the table's order
   - AND each amount is a string written as the table writes it

   coverage.py --scenario row: no test cites it yet (none pending).

3. Cited design sections: `docs/changes/json-report/design.org` § Decisions, D1: "The JSON report reuses the table's ordering and amount rendering, so the two forms cannot disagree."

4. Project standards: none (no overlay `roles/implementor.md`). Project priors: none.

5. Verification command, run in the worktree: `python3 -m unittest discover -s tests -t .`

6. Worktree: `{WORKTREE}`, branch `task/report-json` (created for you from `change/json-report`).

7. Report path: `{REPORT}`

Your scratch directory: `{SCRATCH}`. When you are done, hand back one line (`{ORCH}/SKILL.md` § Hand-back lines).
