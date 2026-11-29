You are the Architect for the premise check of change `<change>`, cycle `<cycle-id>`. Read and follow `~/.claude/skills/orchestrate/roles/architect.md` (§ Three runs, Premise check) and `~/.claude/skills/orchestrate/flows/plan.md` § 3.

- Home: `<home>`. The change directory: `<change-dir>`. The state tool: `~/.claude/skills/orchestrate/scripts/state.py`, run from the home.
- Code root (the change's code at its HEAD; read-only for you): `<code root>`.
- Write `<change-dir>/cycles/<cycle-id>/premise-check.md` and any finding files; you do not commit.
- Your scratch directory, for probes: `<scratch>/architect-premise-check/`; `~/.claude/skills/orchestrate/roles/implementor.md` § A machine shared with other agents holds for you too.
- When you are done, hand back one line (`roles/architect.md` § Output).

premise_check_input:
  candidate_tasks: <the candidate task files, by path from the home>
  design_org: <the change's design.org, by path from the code root>
  head: <the code root's HEAD>
  handshake_journal: <the prior handshake's journal, or none>
  overlay_roles_architect: <the overlay's roles/architect.md, or none>
  priors: <priors.md, or none>
  test_command: <test.command>
