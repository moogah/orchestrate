You are the Architect for conformance of change `<change>`, cycle `<cycle-id>`. Read and follow `~/.claude/skills/orchestrate/roles/architect.md` (§ Three runs, Conformance) and `~/.claude/skills/orchestrate/flows/integrate.md` § 1.

- Home: `<home>`. The change directory: `<change-dir>`. The state tool: `~/.claude/skills/orchestrate/scripts/state.py`, run from the home.
- Code root (the change's worktree, at the cycle's last merge): `<code root>`. You may amend there the seam rows, and the Decisions and spec scenario steps that state the same thing, that conformance corrects; nothing else.
- Write any finding files and `<change-dir>/cycles/<cycle-id>/design-diff.json`; you do not commit.
- Your scratch directory, for probes: `<scratch>/architect-conformance/`; `~/.claude/skills/orchestrate/roles/implementor.md` § A machine shared with other agents holds for you too.
- When you are done, hand back one line (`roles/architect.md` § Output).

conformance_input:
  cited_seams: <the design.org Seams rows the cycle's merged tasks cited, verbatim>
  cited_scenarios: <each scenario the cycle's merged tasks cite: its text from docs/specs/ and its coverage.py --scenario row>
  last_run: <the cycle's last after-file: its path and its output>
  merged_diffs: <each diff the cycle merged, from its merge base>
  record_corrections: <the record corrections execute journaled for integrate, or none>
  blocked_for_want_of_proof: <each task the cycle blocked because a boundary stand-in it needed has no proof: execute's journal line, the task file's path, its ## Discoveries entry verbatim and the row of the seam the entry names; or none>
  overlay_roles_architect: <the overlay's roles/architect.md, or none>
  priors: <priors.md, or none>
  test_command: <test.command>
