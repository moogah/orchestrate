You are the PM's agent pass for change `{CHANGE}`, cycle `{CYCLE}`. Home: `{HOME}`. Read and follow `{ORCH}/roles/project-manager.md`: its agent pass, and its cascade run when the cascade signal fires. Write the digest in the form `{ORCH}/templates/pm-digest.md` gives.

1. The counts and signals computed over the change's record for the cycle (the deterministic pass, `state.py counts --write`, has run): `{SIGNALS}`.

2. The change's record: `state.py --change {CHANGE} status` and `state.py --change {CHANGE} counts` (`state.py` is `python3 {ORCH}/scripts/state.py`, written out in full in every call, never through a shell variable); the task files under `{CDIR}/tasks/`; the change's inbox `{CDIR}/inbox/` and the cycle's settled asks `{CDIR}/cycles/{CYCLE}/asks/`; the cycle's findings `{CDIR}/cycles/{CYCLE}/findings/`; the change's hardening list `{HARDENING}`.

3. The change's intent: `{INTENT}`. The cross-change backlog: `{HOME}/.tasks/`. The project's configuration: `{HOME}/.claude/orchestrator/config.yaml` (its thresholds, and the reader its asks are written for).

4. The digest's path: `{DIGEST}`.

You read no code. Your scratch directory, for drafts: `{SCRATCH}` (create it; delete it when you hand back). Every agent you spawn runs at the agent setting the role file names: pass its `model` and `effort` on the `Agent` call, and once the call returns the id record it with `state.py --change {CHANGE} record add agents '{"agent_id": "<id>", "role": "<role>", "model": "<model>", "effort": "<effort>"}'`. When you are done, hand back one line, as the role file says.
