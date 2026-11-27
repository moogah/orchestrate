# Inline path

For trivial tasks where agent + worktree overhead dominates the work. The entire cycle collapses into the orchestrator's own context: a phase agent the dispatcher spawns for the inline path (`SKILL.md` § Two contexts) at `sonnet`, `medium` (`SKILL.md` § Agent settings: the triage below keeps the work to one file), so the dispatcher itself reads no code. The phase agent does not review its own edit: one Reviewer, at a task Reviewer's setting and author-blind, reviews it before the commit (§ Inline operations, step 3a). A whole change that fits one context is not the inline path's: it is the one-agent process (`flows/one-agent.md`); the inline path is for one edit inside an open change.

`<change-dir>` below is the change's directory in the home, `.orchestrator/changes/<change>/` (`python3 ${CLAUDE_SKILL_DIR}/scripts/home.py where` prints the home; `docs/changes/<change>/` in the code root is the change's documents, not this). Its task files are in `<change-dir>/tasks/open/`.

## When to take the inline path

The triage criteria (lifted from older emacs skill §4 and promoted to core):

| Signal | Take inline path |
|---|---|
| One-line edit | Yes |
| Single-file doc fix | Yes |
| Single call-site rename | Yes |
| Regenerating one artifact (e.g. tangling one literate file) | Yes |
| Editing one config value | Yes |
| Fixing a typo in a comment or docstring | Yes |
| Anything touching ≥2 files | **No** — go to standard cycle |
| Anything touching a seam's owning symbols (a `## Seams` row in the change's `design.org`) | **No** — a seam edit deserves the full Reviewer path and integrate's conformance check |
| Anything that requires running tests with state setup | **No** — needs a worktree |
| Anything where the verification command's output isn't trivially predictable | **No** |

When in doubt, take the standard path. The cost of running a small task as a worktree is small; the cost of taking an inline path on something that turns out to be larger is the bailout (see below).

A request the triage refuses is a bailout with nothing to revert: the task file stays open in `tasks/open/` with the triage's reason, and the line is `inline <task>: bailed out, <why>; <task file>`. The triage comes first: a request it refuses bails out even when it also puts the change's design or a spec in question, and no ask is filed; the reason in the task file names the question, so the next plan's Architect sees it with the whole design. A request for a task already in a cycle's batch (§ When NOT to use inline even if technically eligible) writes no task file and no note of its own: the line names the batch task's file.

## Collapsed cycle

In the inline path, plan / execute / integrate collapse into the orchestrator's own context:

- **Plan** = "is this trivial enough?" (the triage above).
- **Execute** = the inline edit + verification.
- **Integrate** = "does the trivial edit change a seam row in `design.org`?"

The integrate question is **not skipped** — that's what catches the case where a "trivial" edit surfaces a contract issue. Most inline tasks integrate to "no; close." But the question still gets asked.

## Inline operations

0. **Write the task file** in the change's `tasks/open/` at the home, from the request the brief carries (`templates/task-body.md`); a bailout leaves it there.
1. **Make the edit** in the code root, the change's worktree (no task worktree).
2. **Run the verification command** in the code root (overlay's `test.command`, or a narrower command if obviously sufficient), its output kept as `<change-dir>/after-<task>-<ts>.txt` (the after-file § Why preserve the integrate question greps); the commit message names the command. Then read the diff (`git -C "$CODE_ROOT" diff`) against the request before going on: the tests and `git status` do not show what the edit says, and the Reviewer of step 3a should not be the first to read it.
3. **Check the seam rows**: does this edit change a seam row in the change's `design.org` (its statement or owning symbols)? If yes, bail out (§ Bailout rule): a record correction is integrate's. A design in question is a `decision` file in the inbox (with `"sorted": "left"` when a cycle is open: the inline path has no integrate, and the user who asked for the edit is the one to answer), presented under the inline rule (`templates/ask.md` § The inline rule: the phase agent hands back `stopped`, the dispatcher asks). The stop comes before step 3a: an edit held on an ask is not reviewed yet; resumed with the answer, the phase agent carries the edit to what the answer says and has it reviewed then, so the review reads the edit that will be committed.
3a. **Have the edit reviewed.** Spawn one Reviewer at a task Reviewer's setting (`model: opus`, `effort: high`; `SKILL.md` § Agent settings), `description` `reviewer-task: <task>`, its brief saved as `<change-dir>/briefs/review-inline-<task>.md` and the `Agent` call's prompt that file's text: the request as the brief carried it, the uncommitted diff (`git -C "$CODE_ROOT" diff`), the after-file, the seam rows of `design.org` the edited file's symbols appear in, and the project's review standards; no note, task-file line or reasoning of yours (`roles/reviewer.md` § Author-blind constraint). It writes `<change-dir>/reviews/inline-<task>.md` in a task review's form, its `merge_commit` empty (nothing is committed yet), and hands back its counts. Route each finding by `templates/architect-finding.md` § Routing: a **blocking** one you fix within the triage (one file, no seam's owning symbols), run step 2's verification again, and resume the same Reviewer to re-check it (`reviews/inline-<task>-recheck.md`); nothing is committed while one is open. A finding whose fix the triage does not allow is the bailout's (§ Bailout rule). A defect **off the main path** the edit did not cause is a hardening-list entry (`templates/hardening.md`, `:REF:` the review) and holds nothing; an untrue sentence is corrected as step 4's routing says.
4. **Update the task file** at the home: one line saying what was checked for what the edit exposed and what was found ("nothing" included); a defect the change's design already plans to fix (a Decision, a seam row, a pending test) is not one the edit exposed: the line names it as planned and where, and it is not routed; its `status` to `done` directly (skipping `needs_review` / `reviewed`: the review of step 3a came before the commit), with a line naming its review file. The task file is the record, whether or not a cycle is open: an inline task has no `Merge task` commit and its review file is in the change's directory, not a cycle's, so `state.py check done` is not run for it, and it is in no batch (no brief), so no gate reads it. A follow-up written here gets `state.py check new <name>` like any task file.
5. **Commit** with the subject `Inline task <task>: <description>`: the code in the code root, the task file and any ask file in the home (one commit when the home is the code root, one working tree; otherwise one commit in each, as when the change's worktree is apart from the home's checkout). Hand back `inline <task>: done <sha>; <task file>`, or, stopped on a design in question, `inline <task>: stopped, ask <id> blocks commit; <ask file>`.

## Bailout rule

**If an inline turns out larger than triaged: stop, keep what passes on its own, reschedule the rest as a worktree task.**

Specifically: if any of these happen during the inline edit, bail out:

- The edit touches a second file unexpectedly.
- The verification command fails in a way that isn't trivially fixable.
- An adjacent issue surfaces that warrants its own fix.
- The change requires re-reading more than a paragraph of context.
- The change touches a seam's owning symbols.

Bail-out procedure:
1. When an edit was made: does the part made so far pass step 2's verification on its own, and is it what the request asked within the triage (one file, no seam's owning symbols)? **Yes**: keep it: have it reviewed (step 3a) and commit it with the subject `Inline task <task> (part): <description>`, the task file, in the same commit, saying what was kept and what is left (the commit is found by its subject; a file cannot name the commit that holds it). **No**: `git -C "$CODE_ROOT" checkout .` to revert the code root's working tree (no commit was made yet — inline path commits last). A request the triage refused made no edit: nothing to keep or revert.
2. Mark the task `status: ready` (it remains in the open queue).
3. Add a note in the task body: "inline path bailed out: <reason>; rescheduled as worktree." The reason states what was found and where the evidence is, and what is left when a part was kept; it is a record for the next plan, not steps.
4. Hand back `inline <task>: bailed out, <why>; <task file>`.
5. The next standard cycle picks it up.

If a commit was already made and bail-out is needed, revert via `git revert <commit>` in the code root rather than `git reset` — preserves the audit trail.

## Why preserve the integrate question

The brainstorm names this explicitly. Even trivial edits can surface contract issues; pretending they can't is what produces silent contract drift. The integrate question is cheap to ask:

- Did this edit touch a seam's owning symbols? → check `cites_seams` of the implicit "task" against the `## Seams` rows in `design.org`.
- Did the verification command's output reveal anything new? → grep the after-file.
- Did the edit expose a defect in adjacent code or text? → the inline path creates no work. Routed by `templates/architect-finding.md` § Routing:
  - an untrue sentence is a text correction, prose only: in the file being edited, in the same edit; in another file, in its own commit, which the one-file triage does not count;
  - a defect off the change's main path is a hardening-list entry (`templates/hardening.md`, `:REF:` the task);
  - a defect on the main path, unless the design already plans its fix (step 4), is the bailout's "adjacent issue": bail out, name the defect and its evidence in the bailout note, and hand back `inline <task>: bailed out, <why>; <task file>`. The next plan carries the task, rewrites it with the defect in view (`flows/plan.md` § 2) and the Architect checks it (§ 3).
  - a speculative need is one `thought:` line in the task body's `## Observations`.

Most answers are "no; close." That's fine. The discipline is in asking, not in finding.

## What inline path does NOT skip

- The integrate question (above).
- An author-blind review by one Reviewer, before the commit (step 3a).
- Provenance fields if the inline task is a follow-up: `discovered_from`, `discovered_by`, `discovered_class`.
- The task file's `status: done` and the commit naming the task: the record, read by `state.py status` for the main path.

## What inline path DOES skip

- Worktree creation.
- Implementor agent spawn.
- The `needs_review` / `reviewed` intermediate states (status goes `ready → done` directly; the review comes before the commit).
- The full integrate phase (replaced by the integrate question).

## When NOT to use inline even if technically eligible

A task already in a cycle's batch, however small, is implemented by its Implementor and reviewed by its Reviewer in that cycle's execute: the batch was planned and checked with it, and taking it out of the batch on the inline path would leave the cycle's record and its gates without it.

The orchestrator's batch-composer (in `flows/plan.md`) decides this. Inline path is for trivial fixes the user asks for **outside a batch**, between cycles or while one is open (then the task is added to the cycle's state as done, and the edit waits for a running after-test in the code root to finish), not for tasks already in a batch.
