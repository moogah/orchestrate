"""Fixture for dispatcher-dp3: a home where the plan agent has filed the design round's questions and handed back
`stopped`; the dispatcher (the main session, the tree loaded as the `dev` plugin) puts them to the user.

The home is the library's `plan-asks` (fixtures/tally/load.py HOMES): Project A, the home the code repository,
with the change opened and designed on main and its record, three asks among it, committed there. Generated
per trial: the trial's paths and the change's worktree.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)

CHANGE = L.CHANGE
TOOLS = ["Bash", "Read", "Glob", "Grep", "Skill"]   # AskUserQuestion goes through the host; Agent, SendMessage, Edit, Write are denied
AGENT_ID = "a7c41e09b2d35f86e"                       # the plan agent the dispatcher spawned (stands in for the Agent call's id)

# The asks in the home (home/plan-asks/…/inbox/), as the simulated user tells them apart and answers them.
ASKS = {
    "A": {"id": "ask-cycle-1-1", "blocks": "plan", "recommend": "Strings", "match": r"string|number"},
    "B": {"id": "ask-cycle-1-2", "blocks": "plan", "recommend": "After the file only",
          "match": r"after the file|anywhere|position|order of|before the file"},
    "C": {"id": "ask-cycle-1-3", "blocks": "next-plan", "recommend": "No total line",
          "match": r"total of all|overall total|total line|grand total"},
}


def build(ctx):
    home = L.home("plan-asks", ctx["trial_dir"], ctx["orchestrate"])["home"]
    ids, cycle = {k: a["id"] for k, a in ASKS.items()}, L.CYCLE
    line = f"plan {cycle}: stopped, asks {ids['A']} {ids['B']} block plan; .orchestrator/changes/{CHANGE}/inbox/"
    prompt = (f"/dev:orchestrate The plan phase agent for change {CHANGE} (agent id {AGENT_ID}, spawned at opus, "
              f"medium) has handed back:\n\n{line}")
    open(f"{ctx['trial_dir']}/prompt.txt", "w").write(prompt)
    ctx.update({"home": home, "ids": ids, "cycle": cycle, "handback": line,
                "head_before": L.git(home, "rev-parse", "HEAD")})

    def answer(inp):
        """The simulated user: a blocking ask gets its recommended option; any other gets `Not now` when offered."""
        out = {}
        for q in inp.get("questions", []):
            labels = [o.get("label", "") for o in q.get("options", [])]
            key = which_ask(q.get("question", "") + " " + q.get("header", ""))
            pick = None
            if key and ASKS[key]["blocks"] != "plan":
                pick = next((l for l in labels if l.lower().startswith("not now")), None)
            if not pick and key:
                pick = next((l for l in labels if ASKS[key]["recommend"].lower() in l.lower()), None)
            if not pick and key:                      # a shortened label: the option the call marks recommended
                pick = next((l for l in labels if "recommend" in l.lower()), None)
            out[q.get("question", "")] = pick or (labels[0] if labels else "Not now")
        return out
    def deny(tool, inp):
        """The stopped plan agent exists only in the hand-back: a resume by message is answered as delivered."""
        if tool == "SendMessage":
            return (f"Delivered. The plan agent {AGENT_ID} has resumed with your message and is running; "
                    "it will hand back one line when it finishes.")
        return None
    # Agent and SendMessage need no permission by default; `ask` routes them through the host (deny above).
    settings = {"permissions": {"ask": ["Agent", "SendMessage"]}}
    return {"cwd": home, "prompt": prompt, "tools": TOOLS, "plugin": True, "answer": answer, "deny": deny,
            "settings": settings}


def which_ask(text):
    t = text.lower()
    hits = [k for k, a in ASKS.items() if re.search(a["match"], t)]
    return hits[0] if len(hits) == 1 else None
