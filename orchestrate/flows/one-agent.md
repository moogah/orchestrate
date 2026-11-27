# One-agent process

The shape for a change that fits one context. The design round's Architect, who read the code, estimated the change and wrote its design, implements it in a worktree of its own, stopping at **checkpoints** so its context can be read; one author-blind Reviewer then reviews the whole change; the work is merged and the change stops for the MVP decision. No plan, execute or integrate phase runs, and no task file, premise check, cycle or handshake is written: those exist to pass work between agents and across cycles. What stays is what the record keeps whatever the shape (the intent, the spec edits, the design, tests citing scenarios), the user's decisions as asks, and a review by an agent that did not write the code. The spec is `docs/specs/one-agent-process.org`; the record: a two-task change the multi-agent process ran for 37.0M tokens, 12 agents and 100 minutes took 10.3M, 2 agents and 16.5 minutes this way, a blind judge rating the two results equivalent (the skills workspace's `research/process-scaling/probes/one-agent-replay.org`).

It runs in the design round's phase agent (`flows/design.md`), after the round's commit, when the shape is the one-agent process (`flows/design.md` § 5a). That agent stays a coordinator at its setting: it resumes the Architect, reads its context, runs the tests, spawns the Reviewer, routes the findings, merges and files the MVP decision. It never writes code. `state.py status` reads `one-agent process under way` until the MVP decision is filed; a fresh session spawns the design round's phase agent again, which reads this file and carries the run on from the record (the worktree, its last checkpoint, the review files).

## 1. The Architect's worktree

Cut a worktree from the tip of the change's integration branch, after the round's commit, as execute cuts a task's (`flows/execute.md` § 1): `git -C "$CODE_ROOT" worktree add "$WORKTREE_PATH" -b "<change>-one-agent"`. The code root stays free for any other merge; the work reaches it only by § 6's merge.

Resume the Architect that wrote the design, by message (its context holds the code it read): "Implement the change in the worktree `<path>`, as `roles/architect.md` § One-agent process says; the design with the user's answers is `docs/changes/<change>/design.org`; your limits: <the Estimate's footprint>, <thresholds.one-agent-lines> lines, <thresholds.one-agent-files> files." When that agent cannot be resumed (a new session), spawn a fresh Architect at the design round's setting, `description` `architect-design: <change>`, its brief the same message plus the worktree's last checkpoint (`git -C <worktree> log --oneline <round's commit>..`) to start from.

## 2. Checkpoints

The Architect implements a group of the design's scenarios at a time (those one seam serves, or what it can finish and test together), and ends each with a commit in its worktree, the group's tests passing, and a one-line hand-back:

- `checkpoint <n>: <k> of <total> scenarios; <lines> lines`: a group done.
- `checkpoint <n>: outgrown, <what>`: a group done, and the change is passing a limit of the Estimate or has met a risk fact the Estimate did not hold.
- `done: <lines> lines`: every scenario of the change has a passing test or `:TEST: none:`.
- `stopped, question Q<n>`: a question only the user can decide (§ 7).

At each hand-back, before resuming the Architect, run `report.py context <the Architect's agent id> --for one-agent` (`report.py` is `python3 ${CLAUDE_SKILL_DIR}/scripts/report.py`): one line with its context against `thresholds.one-agent-context` (default 300,000). Never read its transcript. Under the limit and nothing outgrown: resume it for the next group. Over the limit, or `outgrown`: the run stops (§ 3); resume it once only to say so, "Stop: hand back; do not start another group", when it has work after its last checkpoint to leave uncommitted.

## 3. A stopped run

What was committed at a checkpoint is kept; nothing reviewed is reverted.

1. Review the work up to the last checkpoint as § 4 and § 5 say, the diff ending at that checkpoint's commit; work after it is not reviewed or merged, and the worktree is kept.
2. Merge it as § 6 says, the merge taking the branch at its last checkpoint, but keep the worktree: it holds the work after the last checkpoint, which is not merged and not lost.
3. Add a Shape line to the design's Estimate, `- Shape :: multi-agent process (<date>: the run stopped at checkpoint <n>: <the context reading over the limit | what the Architect found>)`, and commit it in the code root, `Design round (shape): <change>`.
4. Hand back `design-round <change>: gate passed; one-agent process stopped at checkpoint <n>`. `state.py status` now reads `designed, no cycle open`: plan drafts the rest from the design's pending tests not yet passing (`flows/plan.md` § 2), and the change goes on in the multi-agent process; its MVP decision comes at that integrate.

## 4. The review

On `done`, run the test command in the Architect's worktree (`test.command`, and `test.compare` against the round's run when the baseline was red; `flows/execute.md` § 4). A failing test, or a scenario of the change left `uncited` or `pending` by `coverage.py --intent`, goes back to the Architect with the run's output before any review; when its next `done` still fails the same way, hand back `design-round <change>: failed, <what still fails>; <the run's output file>`, as the round does on a second failed check (`flows/design.md` § 6), and leave the worktree as it is.

Then spawn one Reviewer over the whole change at the whole-change review's setting (`model: opus`, `effort: xhigh`; `SKILL.md` § Agent settings), `description` `reviewer-whole-change: <change>`, its brief saved as `<change-dir>/one-agent/briefs/review-whole-change.md` and the `Agent` call's prompt that file's text. The brief is the whole-change review's (`flows/integrate.md` § 9, `roles/reviewer.md`): the diff from the intent's `#+BASE:` to the worktree's HEAD (`git -C <worktree> diff <base>..HEAD`), the intent, the design (every seam row and Decision), `coverage.py --intent docs/changes/<change>/intent.org --output <the run's output>` and the project's review standards and priors; and one more instruction: **judge the code against the design too**, since no conformance check runs: a seam row or Decision the code does not keep, or a thing the code does that the design does not say, is a finding; when a test pins what the code does, say so. It holds no hand-back, note or thought line of the Architect's. The review file is `<change-dir>/one-agent/reviews/whole-change.md`, in the whole-change review's form, `task_name: whole-change`, its `merge_commit` the worktree's HEAD it reviewed.

## 5. The findings

Route each finding of the review by `templates/architect-finding.md` § Routing, reading `intent.org`'s Goals for the main path:

- **Blocking** (the main path, a scenario unmet or unpinned): resume the Architect with the review file's path and the finding numbers; it reproduces each with a failing test, fixes it in its worktree and commits. Then resume the Reviewer that wrote the review to re-check each finding against the new commits, writing `<change-dir>/one-agent/reviews/whole-change-recheck-<n>.md`. Repeat until no blocking finding is open; nothing is merged before.
- **A row the code has rightly outgrown**, a test pinning what the code does: the Architect amends the row in place, as conformance amends one (`roles/architect.md` § Conformance), in the worktree with its fixes; the commit says `record correction` and names the pinning test.
- **Off the main path**: one entry on the change's hardening list (`templates/hardening.md`); it holds nothing.
- **An untrue sentence**: corrected as integrate corrects one the whole-change review finds (`flows/integrate.md` § 9): in the design or a spec as a record correction, anywhere else in prose only, `Text correction: <what>`.
- **The design or a spec in question**, no answer of the user's in the record settling it: a `decision` ask, `blocks: [plan]`, its `:REF:` the review; hand back `stopped` naming it, and the merge waits for its answer.

## 6. The merge

With no blocking finding open: `git -C "$CODE_ROOT" merge --no-ff "<change>-one-agent" -m "Merge one-agent process: <change>"`, run the test command in the code root, and remove the worktree (`git -C "$CODE_ROOT" worktree remove <path>`). A conflict is resolved as execute resolves one (`flows/execute.md` § 3); a conflict a resolution cannot keep goes back to the Architect in its worktree, to merge the integration branch in and resolve it there. Commit in the home the run's files, `<change-dir>/one-agent/` and the hardening list, `Orchestrator: one-agent <change>`.

## 7. A question while implementing

The Architect writes a question only the user can decide in the design's § Open Questions, as the round writes one (`flows/design.md` § 5: plain terms, two to four options with their consequence, a recommendation), commits it in its worktree, and hands back `stopped, question Q<n>`. File its `decision` ask as § 5 of the round files one (`blocks: [plan]`, `ref: design.org § Open Questions`, `bears_on` the scenario it is about), commit it in the home, and hand back `design-round <change>: stopped, ask <id> blocks plan; <path>`. Resumed with the answer, write it into the design's § Decisions and the spec it settles (in the Architect's worktree, where the question was written), apply the ask, then resume the Architect.

## 8. The MVP decision

After the merge, the change's main path works end to end: mark the intent `mvp` and file the MVP decision exactly as integrate does (`flows/integrate.md` § 9, `templates/hardening.md`): one `decision` ask, `harden`, `rethink` or `stop`, blocking plan, saying what the change does and how to try it, the review's result, the hardening list, and every record correction to the specs; commit the status line in the code root and the ask in the home; hand back `design-round <change>: stopped, ask <id> blocks plan; <path>`. Its answer is applied by plan, as for any change (`flows/plan.md` § 1): `stop` makes the change done, `harden` starts a cycle drafted from the hardening list in the multi-agent process, `rethink` marks the intent divergent.

## Settings and record

- The Architect runs at the design round's setting (`opus`, `high`), resumed, so it is spawned once; the Reviewer at the whole-change review's (`opus`, `xhigh`). The spawns are the record (`SKILL.md` § Agent settings).
- The run's files are `<change-dir>/one-agent/`: `briefs/review-whole-change.md`, `reviews/whole-change.md` and its re-checks. No count is written: the change's footprint is `git diff --shortstat <base>` in the code root, its Architect's context `report.py context`, read when wanted (`templates/design.md` § Estimate).
