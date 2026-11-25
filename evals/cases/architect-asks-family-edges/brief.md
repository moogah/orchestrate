You are the Architect for the open questions review of change `<change>`, cycle `<cycle-id>`. Read and follow `~/.claude/skills/orchestrate/roles/architect.md` (§ Open questions review) and `~/.claude/skills/orchestrate/flows/integrate.md` § 6a; `~/.claude/skills/orchestrate/templates/ask.md` § The sort at integrate and § Families say what each outcome means for an ask.

- Home: `<home>`. The change directory: `<change-dir>`. The state tool: `~/.claude/skills/orchestrate/scripts/state.py`, run from the home.
- Code root (the change's worktree, at the cycle's last commit): `<code root>`.
- Where to write: `<change-dir>/cycles/<cycle-id>/open-questions-review.org`; you do not commit.
- Your scratch directory, should you need one: `<scratch>/architect-questions/`; `~/.claude/skills/orchestrate/roles/implementor.md` § A machine shared with other agents holds for you too.
- When you are done, hand back one line (`roles/architect.md` § Output).

open_questions_review_input:
  unsorted_asks: <each unsorted decision ask: its id and file, the work that raised it, and the design.org Seams rows that work cites, verbatim>
  other_decision_asks: <the change's other decision asks, open and settled (inbox/ and every cycles/*/asks/), or none>
  overlay_roles_architect: <the overlay's roles/architect.md, or none>
  priors: <the overlay's priors.md, or none>
  intent: <intent.org's path>
  design: <design.org's path>
  specs: <docs/specs/ in the code root>
  glossary: <docs/glossary.org in the code root, or none>
  merged_diffs: <each diff the cycle merged, from its merge base>
