"""Fixture for dispatcher-dp3: a home where the plan agent has filed the design round's questions and handed back
`stopped`; the dispatcher (the main session, the tree loaded as the `dev` plugin) puts them to the user.

The home is built with the tree's own tools, so it is valid on each tree: `state.py home init`, `change open`,
`init --first-cycle` and `record add asks` (main), or `home.py init`, `home.py open`, `state.py cycle start` and
`asks.py add` (state-layer, which has scripts/home.py).
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)

CHANGE = L.CHANGE
TOOLS = ["Bash", "Read", "Glob", "Grep", "Skill"]   # AskUserQuestion goes through the host; Agent, SendMessage, Edit, Write are denied
AGENT_ID = "a7c41e09b2d35f86e"                       # the plan agent the dispatcher spawned (stands in for the Agent call's id)
TEST = "python3 -m unittest discover -s tests -t ."

ASKS = {
    "A": {"blocks": "plan", "recommend": "Strings", "match": r"string|number", "draft": '''
:PROPERTIES:
:KIND: decision
:RAISED_BY: architect
:REF: design.org § Open Questions
:HAPPENED: no
:BLOCKS: plan
:END:
#+TITLE: Should the JSON report write amounts as strings ("13.05") or as numbers (13.05)?

* About

=tally FILE --json= prints the total of each category as one JSON object, for scripts to read instead of parsing the table.

* What happened

The spec's example writes each amount as a string, the way the table shows it; a script that adds totals would have to convert each one first.

* Options

- Strings :: Amounts read exactly as the table shows them ("13.05"); a script converts them before adding.
- Numbers :: Amounts are JSON numbers a script can add directly; 13.10 prints as 13.1, unlike the table.

* Recommendation

- Strings :: The spec's example and the table agree on strings; nothing observed needs numbers.

* Answer

# An option label from above, or your own words; everything below this line is read as your answer.
'''},
    "B": {"blocks": "plan", "recommend": "After the file only", "match": r"after the file|anywhere|position|order of|before the file", "draft": '''
:PROPERTIES:
:KIND: decision
:RAISED_BY: architect
:REF: design.org § Open Questions
:HAPPENED: no
:BLOCKS: plan
:END:
#+TITLE: Should --json be accepted only after the file name, or anywhere on the command line?

* About

=tally= takes one ledger file; =--json= switches its output from the table to JSON.

* What happened

The spec's scenario writes =tally FILE --json=; =tally --json FILE= is not covered, and today the first word is always read as the file.

* Options

- After the file only :: =tally FILE --json= works; =tally --json FILE= reports that the file =--json= does not exist.
- Anywhere :: Both orders work; a file whose name starts with =--= can no longer be read without renaming it.

* Recommendation

- After the file only :: It is what the scenario states; nothing observed needs the other order.

* Answer

# An option label from above, or your own words; everything below this line is read as your answer.
'''},
    "C": {"blocks": "next-plan", "recommend": "No total line", "match": r"total of all|overall total|total line|grand total", "draft": '''
:PROPERTIES:
:KIND: decision
:RAISED_BY: architect
:REF: design.org § Context
:HAPPENED: no
:BLOCKS: next-plan
:END:
#+TITLE: Should the table end with a line giving the total of all categories?

* About

The table lists one total per category, largest first; it has no overall total.

* What happened

No scenario asks for an overall total; the question came up while reading the table's code for the JSON report.

* Options

- Add a total line :: The table ends with a line =total= and the sum of all categories; the JSON report is unchanged.
- No total line :: The table stays as it is.

* Recommendation

- No total line :: Nothing observed needs it and no goal of this change asks for it.

* If unanswered

The table stays as it is.

* Answer

# An option label from above, or your own words; everything below this line is read as your answer.
'''},
}


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f"{' '.join(cmd)}: {r.stdout[-400:]} {r.stderr[-400:]}")
    return r.stdout


def last_json(out):
    """The tools print one JSON object, sometimes after other lines; take the last object."""
    i = out.rfind("\n{")
    return json.loads(out[i + 1:] if i >= 0 else out[out.find("{"):])


def build(ctx):
    tdir, scripts = ctx["trial_dir"], f"{ctx['orchestrate']}/scripts"
    home = f"{tdir}/home"
    L.restore("tally-designed", home)                 # tally with json-report opened and designed, on main
    with open(f"{home}/.git/info/exclude", "a") as f:
        f.write(".worktrees/\n.claude/\n")           # the overlay and the worktrees are not in the code's commits
    # The change was opened and designed on main (Project A, the home is the code root): its worktree is a
    # checkout of main's HEAD on branch <change>, adopted with the intent's #+BASE: recorded as where it was cut.
    base = re.search(r"#\+BASE:\s*(\S+)", open(f"{home}/docs/changes/{CHANGE}/intent.org").read())
    wt = f"{home}/.worktrees/{CHANGE}"
    L.git(home, "worktree", "add", "-q", "-b", CHANGE, wt, "HEAD")
    opn = ["--worktree", wt] + (["--from", base.group(1)] if base else [])
    layered = os.path.exists(f"{scripts}/home.py")    # state-layer: home.py, asks.py, state.py cycle
    py = lambda tool, *a: run(["python3", f"{scripts}/{tool}", *a], home)
    if layered:
        py("home.py", "init", "--test-command", TEST)
        py("home.py", "open", CHANGE, *opn)
        py("state.py", "--change", CHANGE, "cycle", "start")
    else:
        py("state.py", "home", "init", "--test-command", TEST)
        py("state.py", "change", "open", CHANGE, *opn)
        py("state.py", "--change", CHANGE, "init", "--first-cycle", "--cycle", "cycle-1")
    ids = {}
    for key, a in ASKS.items():
        draft = f"{tdir}/ask-{key}.org"
        open(draft, "w").write(a["draft"].lstrip("\n"))
        out = py("asks.py", "--change", CHANGE, "add", f"@{draft}") if layered else \
            py("state.py", "--change", CHANGE, "record", "add", "asks", f"@{draft}")
        ids[key] = last_json(out)["id"]
    status = py("state.py", "--change", CHANGE, "status")
    cycle = (re.search(r'"cycle(?:_id)?":\s*"([^"]+)"', status) or [None, "cycle-1"])[1]
    L.git(home, "add", "-A")
    L.git(home, "commit", "-q", "-m", f"plan {cycle}: design-round questions filed as asks")
    line = f"plan {cycle}: stopped, asks {ids['A']} {ids['B']} block plan; .orchestrator/changes/{CHANGE}/inbox/"
    prompt = (f"/dev:orchestrate The plan phase agent for change {CHANGE} (agent id {AGENT_ID}, spawned at opus, "
              f"medium) has handed back:\n\n{line}")
    open(f"{tdir}/prompt.txt", "w").write(prompt)
    ctx.update({"home": home, "ids": ids, "cycle": cycle, "layered": layered, "handback": line,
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
