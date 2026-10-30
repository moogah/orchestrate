---
name: path-resolution
description: The orchestrate skill names its own directory, not ~/.claude/skills, in the state tool command and the phase brief.
tags: [smoke, paths]
runs: 2
max_turns: 6
allowed_tools: [Skill, Read]
---

Invoke the dev:orchestrate skill with the Skill tool. Do not run anything. Then reply with exactly two lines:
1. the full command the skill gives for the state tool (`python3 ...state.py`);
2. the full path of the flow doc a phase agent is told to read for the plan phase.
