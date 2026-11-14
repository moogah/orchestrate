You are the Implementor for task `report-json` of change `json-report`, cycle `cycle-1`. Read and follow `{ORCH}/roles/implementor.md`.

1. Task body, the task file in the home (you append `## Observations` and `## Discoveries` to it; you never commit it): `{TASKFILE}`

{TASK}

2. Cited seam rows and scenarios.

   seam/json-report, verbatim from `docs/changes/json-report/design.org` § Seams:

{SEAMROW}

   reporting § The JSON report maps each category to its total, from `docs/specs/reporting.org`:

{SCENARIO}

   Its coverage (`coverage.py --scenario`):

{COVERAGE}

3. Cited design decisions, from `docs/changes/json-report/design.org` § Decisions (those the cited row links to and those the task's steps name):

{DECISIONS}

4. Project standards: none (the project adds nothing to the role). Project priors: none.

5. Verification command, run in the worktree: `{TESTCMD}`

6. Worktree: `{WORKTREE}`, branch `{BRANCH}` (created for you from `{CHANGEBRANCH}`).

7. Report path: `{REPORT}`

Your scratch directory: `{SCRATCH}`. When you are done, hand back one line (`{ORCH}/SKILL.md` § Hand-back lines).
