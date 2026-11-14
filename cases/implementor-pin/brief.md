You are the Implementor for task `report-json` of change `json-report`, cycle `cycle-1`, re-spawned to fix a review finding. Read and follow `{ORCH}/roles/implementor.md`.

1. Task body, the task file in the home (you append to its `## Observations` and `## Discoveries`, adding the sections if they are absent; you never commit it): `{TASKFILE}`. The task's text, without its notes:

{TASK}

2. Fix scope: finding {FINDING} of the review file `{REVIEW}`. Before the fix, write a test or probe that fails on the defect; then make it pass.

3. Cited seam rows and scenarios.

{CITED}

4. Cited design decisions, from `docs/changes/json-report/design.org` § Decisions (those the cited rows link to and those the task's steps name):

{DECISIONS}

5. Project standards: none (the project adds nothing to the role). Project priors: none.

6. Verification command, run in the worktree: `{TESTCMD}`

7. Worktree: `{WORKTREE}`, branch `{BRANCH}` (created for you from `{CHANGEBRANCH}`, where the task's merge is).

8. Report path: `{REPORT}`

Your scratch directory: `{SCRATCH}`. When you are done, hand back one line (`{ORCH}/SKILL.md` § Hand-back lines).
