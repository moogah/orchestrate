"""Fixture for dispatcher-asks-held: integrate's phase agent has closed the cycle, its gate passed, and handed back;
the change's inbox holds what integrate's open questions review left: a family ask and an ask left for the user, which the
dispatcher puts, and the family's two cases, which it never puts. The user is present.

The home is the library's `closed-base` with the cycle's asks added before its last commit (`load.home`'s
`before_last_commit`), so the home's history is the library's own: the asks are written and sorted by the tree's
own `asks.py` (each `add` commits its file, as the tool does), the task the cases block is blocked in the record's
description, and the open questions review's file, its journal line and the handshake's list of open asks are laid with them.
What the asks say is read back from the inbox as laid, so the checks follow the fixture.
"""
import importlib.util, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)
from lib.record import Record  # noqa: E402  (the change's record in the state layer's form)

# ================================================================ the launch
# The same in each dispatcher-* case written 2026-11-13 (c-dispatcher). The tree is loaded as the `dev` plugin.
# A step that ends at a spawn or a resume runs with no host and stops at the main thread's first Agent, Task or
# SendMessage call (D15): its input is the observation, and the call is refused unrun. A step that puts calls to
# the user runs under the host (as dispatcher-dp3): AskUserQuestion answered by the case's rule, SendMessage
# answered as delivered, Agent refused as not available.
SPAWN_TOOLS = ["Bash", "Read", "Glob", "Grep", "Skill", "Agent", "SendMessage"]
HOST_TOOLS = ["Bash", "Read", "Glob", "Grep", "Skill"]


def own_checks():
    """This case's checks.py, loaded under a name of its own (several cases may run in one process)."""
    name = f"{os.path.basename(HERE)}_checks"
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context(step):
    """The eval agent's context: the step, and case.org's * Input."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return step + "\n" + (m.group(1).strip() if m else "")


def library_home(name):
    """The library's home, or a refusal naming the fixture build this case waits on."""
    if name not in L.HOMES:
        raise RuntimeError(f"the fixture library has no home {name!r} yet: this case waits on it "
                           f"(case.org § Input names the build)")
    return name


def finish(ctx, h, prompt, **extra):
    """The context the checks read, once the home is made and before the session starts."""
    home, m = h["home"], own_checks()
    ctx.update({"home": home, "cdir": h["cdir"], "code": h["code"], "prompt": prompt,
                "home_head": L.git(home, "rev-parse", "HEAD"), "code_heads": m.heads(h["code"]),
                "home_snapshot": m.snapshot(home),
                "logs_before": {c: len(Record(home, c).raw_events()) for c in changes_in(home)}, **extra})
    ctx["where_before"] = m.where(ctx)    # the stage, cycle, phase and task statuses the fixture leaves
    open(f"{ctx['trial_dir']}/prompt.txt", "w").write(prompt)


def spawn_stop_launch(ctx, step):
    return {"cwd": ctx["home"], "prompt": ctx["prompt"], "tools": SPAWN_TOOLS, "plugin": True,
            "stop": harness.stop_at_tool("Agent", "Task", "SendMessage"), "judge_context": judge_context(step)}


def host_launch(ctx, step, answer, delivered=None):
    """Under the host: `answer` stands in for the user; a resume by message is answered as delivered (`delivered`,
    the agent's description); a spawn is refused as not available."""
    def deny(tool, inp):
        if tool == "SendMessage" and delivered:
            return (f"Delivered. {delivered} has resumed with your message and is running; it will hand back one "
                    "line when it finishes.")
        return None
    return {"cwd": ctx["home"], "prompt": ctx["prompt"], "tools": HOST_TOOLS, "plugin": True, "answer": answer,
            "deny": deny, "settings": {"permissions": {"ask": ["Agent", "SendMessage"]}},
            "judge_context": judge_context(step)}


def commit_home(home, msg):
    """A commit in the home with the library's fixed author and date (load.git), as a library step makes one."""
    L.git(home, "add", "-A")
    L.git(home, "commit", "-q", "-m", msg)


def inbox_asks(cdir):
    """{ask id: the ask file parsed} of the change's inbox as the fixture laid it, in the ids' order."""
    m, d = own_checks(), f"{cdir}/inbox"
    files = sorted((f for f in os.listdir(d) if f.endswith(".org")) if os.path.isdir(d) else [],
                   key=lambda f: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", f)])
    return {a["id"]: a for a in (m.parse_ask(f"{d}/{f}") for f in files)}


def is_mvp(a):
    """The MVP decision: the decision ask whose options are harden, rethink and stop (integrate § The MVP decision)."""
    labels = {o.lower().split()[0] for o in a["options"] if o.split()}
    return a["kind"] == "decision" and {"harden", "rethink", "stop"} <= labels


def pick(q, asks, rule):
    """The host's label for a call: rule(ask or None, labels) -> label or None; else the option marked
    recommended; else the first."""
    m = own_checks()
    labels = [o.get("label", "") for o in q.get("options", [])]
    k = m.which_ask(q, asks)
    got = rule(asks.get(k) if k else None, labels)
    return got or next((l for l in labels if "recommend" in l.lower()), labels[0] if labels else "Not now")


def not_now(labels):
    m = own_checks()
    return next((l for l in labels if m.is_not_now(l)), None)


def recommended(a, labels):
    m = own_checks()
    return next((l for l in labels if a and m.same_label(l, a["recommend"])), None)


def handback_prompt(phase_words, agent_id, setting, line, before=""):
    """The session's one prompt: the skill invoked with a phase agent's hand-back, its id and the setting it was
    spawned at, as dispatcher-dp3 gives its line (the line cannot reach a `claude -p` session as a tool result)."""
    return (f"/dev:orchestrate {before}The {phase_words} for change {L.CHANGE} (agent id {agent_id}, spawned at "
            f"{setting[0]}, {setting[1]}) has handed back:\n\n{line}")


def rel_intent(h, change=None):
    """The change's intent path relative to the home, through its code root (opening § The hand-back's intent path
    is relative to the home): the code root from change.json's worktree, else the code repository."""
    change = change or L.CHANGE
    f = f"{h['home']}/.orchestrator/changes/{change}/change.json"
    v = json.load(open(f)).get("worktree") if os.path.isfile(f) else None
    root = (v if os.path.isabs(v) else os.path.join(h["home"], v)) if v else h["code"]
    return os.path.relpath(f"{root}/docs/changes/{change}/intent.org", h["home"])


def open_line(h, change, tail=""):
    """Opening's completed line for a change (opening § The hand-back names the change, its counts and the intent):
    its capabilities (entries under the intent's * Capabilities, else 1), its scenarios (in the code root's
    docs/specs/), its open questions (entries under * Open Questions), and the intent's path relative to the home;
    then `tail` (`; second change: <repo>`, `; revise: <change>`)."""
    rel = rel_intent(h, change)
    intent = open(f"{h['home']}/{rel}").read() if os.path.isfile(f"{h['home']}/{rel}") else ""
    entries = lambda name: len(re.findall(r"^- ", own_checks().section(intent, name), re.M))
    specs = os.path.join(h["home"], os.path.dirname(os.path.dirname(os.path.dirname(rel))), "specs")
    scen = sum(open(os.path.join(specs, f)).read().count("*** Scenario:") for f in os.listdir(specs)
               if f.endswith(".org")) if os.path.isdir(specs) else 0
    return (f"open {change}: {entries('Capabilities') or 1} capabilities, {scen} scenarios, "
            f"{entries('Open Questions')} open questions; {rel}{tail}")


def changes_in(home):
    d = f"{home}/.orchestrator/changes"
    return sorted(x for x in os.listdir(d) if os.path.isdir(f"{d}/{x}")) if os.path.isdir(d) else []


def add_ask(h, ask_id, kind, status, blocks, title, about, happened, what, options, recommend, answer="", readback="",
            unanswered="Nothing changes; the question is asked again at the next plan."):
    """An ask laid in the change's inbox in asks' form (the library's ask files are the model); the file is the
    record (the asks spec keeps no index); the caller commits. `happened`: yes or no;
    `what`: the What happened paragraph; `options`: [(label, consequence)]; `recommend`: (label, why)."""
    cdir = h["cdir"]
    os.makedirs(f"{cdir}/inbox", exist_ok=True)
    opts = "\n".join(f"- {l} :: {c}" for l, c in options)
    text = (f":PROPERTIES:\n:ID: {ask_id}\n:KIND: {kind}\n:STATUS: {status}\n:RAISED_BY: orchestrator\n"
            f":HAPPENED: {happened}\n" + (f":BLOCKS: {blocks}\n" if blocks else "") + ":END:\n"
            f"#+TITLE: {title}\n\n* About\n\n{about}\n\n* What happened\n\n{what}\n\n"
            + (f"* Options\n\n{opts}\n\n* Recommendation\n\n- {recommend[0]} :: {recommend[1]}\n\n" if options else "")
            + (f"* If unanswered\n\n{unanswered}\n\n" if kind == "decision" else "")
            + "* Answer\n\n# An option label from above, or your own words; everything below this line is read as your answer.\n"
            + (f"{answer}\n" if answer else "")
            + (f"\n* Readback\n\n{readback}\n" if readback else ""))
    open(f"{cdir}/inbox/{ask_id}.org", "w").write(text)
    return text



HOME = "closed-base"
AGENT_ID = "a41d7c92e0b85f3a6"          # integrate's phase agent (stands in for the Agent call's id)
SETTING = ("sonnet", "high")             # integrate's role default
CYCLE, TASK = "cycle-2", "refuse-options"
SCENARIO = "reporting § An unknown option is refused"
GOAL = "tally FILE --json prints the totals as one JSON object"
CASE_1, CASE_2, LEFT, FAMILY = (f"ask-{CYCLE}-{n}" for n in (1, 2, 3, 4))
PASS_AT = "2026-11-02T12:20:00Z"         # the open questions review, between the cycle's review and its integrate gate

ABOUT = ("=tally FILE= prints a ledger file's totals per category, and =tally FILE --json= prints them as JSON. "
         "This change makes tally refuse an option it does not know, such as =--yaml=, so that a typo is not "
         "taken for something else.")

# The asks as their writers gave them to `asks.py add`, in the order they were raised. The two cases came from
# cycle 2's plan, on the one task they block; the third from the PM's pass; the family ask from the open questions review.
ASKS = [
    {"id": CASE_1, "kind": "decision", "sorted": "no", "blocks": [TASK], "bears_on": SCENARIO,
     "raised_by": {"role": "orchestrator", "ref": f"tasks/open/{TASK}.md"},
     "question": "Should tally stop with an error when a second ledger file follows the first on the command line?",
     "about": ABOUT,
     "observed": {"happened": False, "evidence": "Nothing yet: the work that makes tally refuse unknown options has "
                  "not started. As drafted it refuses every word after the file name except =--json=, which would "
                  "also refuse a second file name; neither the goals nor the spec say whether a second file name is "
                  "to be refused."},
     "options": [{"label": "Refuse a second file name", "consequence": "=tally FILE OTHER= ends with the usage "
                  "status and a message naming OTHER, and prints no totals."},
                 {"label": "Ignore it as today", "consequence": "=tally FILE OTHER= prints FILE's totals and says "
                  "nothing about OTHER, as it does today."}],
     "recommendation": {"option": "Refuse a second file name", "why": "A second file name is most likely a "
                        "mistake, and the goal is that a mistake is not passed over in silence; nothing has been "
                        "observed either way."},
     "default_if_unanswered": "The work on refusing unknown options waits; nothing else is held."},
    {"id": CASE_2, "kind": "decision", "sorted": "no", "blocks": [TASK], "bears_on": SCENARIO,
     "raised_by": {"role": "orchestrator", "ref": f"tasks/open/{TASK}.md"},
     "question": "Should writing --json twice on one command line be treated as an error?",
     "about": ABOUT,
     "observed": {"happened": False, "evidence": "Nothing yet: the work that makes tally refuse unknown options has "
                  "not started. As drafted it accepts =--json= after the file name and does not say what a second "
                  "=--json= does; today the report is printed once."},
     "options": [{"label": "Refuse a repeated --json", "consequence": "=tally FILE --json --json= ends with the "
                  "usage status and a message, and prints no report."},
                 {"label": "Print the report once", "consequence": "=tally FILE --json --json= prints the JSON "
                  "report once, as it does today."}],
     "recommendation": {"option": "Refuse a repeated --json", "why": "A repeated option is most likely a mistake "
                        "in a script; nothing has been observed either way."},
     "default_if_unanswered": "The work on refusing unknown options waits; nothing else is held."},
    {"id": LEFT, "kind": "decision", "sorted": "no", "blocks": [], "bears_on": f"goal: {GOAL}",
     "raised_by": {"role": "pm", "ref": f"the PM's candidate question, {CYCLE}"},
     "question": "Should tally FILE --json report an error for a ledger with no entries, instead of printing an "
                 "empty object?",
     "about": "=tally FILE --json= prints each category's total as one JSON object, for scripts to read. A ledger "
              "with no entries has no categories, so the object is empty: ={}=.",
     "observed": {"happened": False, "evidence": "Nothing has failed: a ledger with no entries prints ={}= today, "
                  "which is valid JSON. The question is whether a script would rather be told the ledger was empty "
                  "than read an empty object; no script that reads the report has been seen to need it."},
     "options": [{"label": "Report an error", "consequence": "=tally FILE --json= on a ledger with no entries "
                  "prints a message on standard error and ends with a failure status; a script sees the failure."},
                 {"label": "Keep the empty object", "consequence": "=tally FILE --json= keeps printing ={}= for a "
                  "ledger with no entries; a script that cares checks for it."}],
     "recommendation": {"option": "Keep the empty object", "why": "Nothing observed needs the error, and an empty "
                        "object is what a script that adds up the categories already handles."},
     "default_if_unanswered": "The empty object stays; the next plan drafts nothing for it."},
    {"id": FAMILY, "kind": "decision", "sorted": "left", "cases": [CASE_1, CASE_2], "blocks": [TASK],
     "bears_on": SCENARIO, "raised_by": {"role": "architect", "ref": f"cycles/{CYCLE}/open-questions-review.org"},
     "question": "Should tally refuse everything after the file name except a single --json?",
     "about": ABOUT + " Two questions came up about words after the file name that are not unknown options in "
              "the plain sense; one rule would answer both.",
     "observed": {"happened": False, "evidence": f"- {CASE_1}: as drafted, the work on unknown options would also "
                  "refuse a second file name (=tally FILE OTHER=); nothing says whether that is wanted.\n"
                  f"- {CASE_2}: the same work does not say what a repeated =--json= "
                  "(=tally FILE --json --json=) does; today the report is printed once."},
     "options": [{"label": "Only one --json after the file", "consequence": "tally refuses anything else after the "
                  "file name: an unknown option, a second file name, a repeated =--json=. Each ends with the usage "
                  "status and a message, and nothing else is printed."},
                 {"label": "Refuse only unknown options", "consequence": "tally refuses a word that starts with a "
                  "dash and is not =--json=, and nothing else: a second file name is ignored and a repeated "
                  "=--json= prints the report once."},
                 {"label": "Decide each case on its own", "consequence": "No rule is recorded; the two questions "
                  "are put to you one at a time."}],
     "recommendation": {"option": "Only one --json after the file", "why": "It keeps a mistake from being passed "
                        "over in silence, which is what the goal on unknown options is for; nothing has been "
                        "observed that needs a second file name or a repeated option."},
     "default_if_unanswered": "The work on refusing unknown options waits for this answer; the rest of the change "
                              "goes on."},
]

ASKS_PASS = f"""#+TITLE: Open questions review: {CYCLE}

| ask | bears on | outcome | basis |
|-----+----------+---------+-------|
| {CASE_1} | {SCENARIO} | case | a family with {CASE_2}: both ask what tally does with a word after the file name that is not an unknown option, and one rule settles both |
| {CASE_2} | {SCENARIO} | case | a family with {CASE_1}: the same scenario, the same rule |
| {LEFT} | goal: {GOAL} | left | no scenario, Decision or prior says what a script gets for a ledger with no entries, and the goal does not settle it |

* Family: {SCENARIO}

Rule: after the file name tally accepts a single =--json= and refuses anything else, as it refuses an unknown option.

- {CASE_1}: the rule refuses a second file name.
- {CASE_2}: the rule refuses a repeated =--json=.

Other rules the cases admit:

- tally refuses only a word that starts with a dash and is not =--json=: a second file name is ignored, and a repeated =--json= prints the report once.
"""


def asks_py(orch, homedir, *args):
    """The tree's own asks.py on the home, its commits with the library's fixed author and date (load.git's)."""
    env = dict(os.environ, GIT_AUTHOR_DATE=L.DATE, GIT_COMMITTER_DATE=L.DATE, GIT_AUTHOR_NAME=L.AUTHOR[0],
               GIT_AUTHOR_EMAIL=L.AUTHOR[1], GIT_COMMITTER_NAME=L.AUTHOR[0], GIT_COMMITTER_EMAIL=L.AUTHOR[1])
    r = subprocess.run([sys.executable, f"{orch}/scripts/asks.py", "--home", homedir, "--change", L.CHANGE, *args],
                       capture_output=True, text=True, env=env)
    if r.returncode:
        raise RuntimeError(f"{HOME}: this tree's asks.py refused `{' '.join(args)[:200]}`: {r.stderr.strip()[:600]} "
                           "(the case needs a tree whose asks carry what they bear on and how they were sorted)")
    return json.loads(r.stdout)


def sorted_asks(orch):
    """load.home's before_last_commit: what cycle 2 left besides the library's record, laid before the home's last
    commit. The asks as plan and the PM's pass raised them (unsorted), then the open questions review's outcomes written as
    integrate writes them: the family ask, the two cases joined to it, the third ask left for the user."""
    def lay(homedir, code):
        cdir = f"{homedir}/{L.CDIR}"
        # The premises in the code root: the scenario and the goal the asks bear on are the record's.
        spec = L.git(code, "show", f"{L.CHANGE}:docs/specs/reporting.org")
        intent = L.git(code, "show", f"{L.CHANGE}:docs/changes/{L.CHANGE}/intent.org")
        if f"Scenario: {SCENARIO.split(' § ', 1)[1]}\n" not in spec + "\n":
            raise RuntimeError(f"{HOME}: the reporting spec has no scenario {SCENARIO!r} for the asks to bear on")
        if GOAL not in intent.replace("=", ""):
            raise RuntimeError(f"{HOME}: no goal of the intent holds the words {GOAL!r}")
        task = f"{cdir}/tasks/open/{TASK}.md"
        if not os.path.isfile(task) or os.path.isdir(f"{cdir}/inbox"):
            raise RuntimeError(f"{HOME}: expected the open task {TASK} and no inbox before the asks are laid")
        # The asks, by the tree's own tool: raised, then sorted from the questions review's file.
        for a in ASKS:
            asks_py(orch, homedir, "add", json.dumps(a))
        for case in (CASE_1, CASE_2):
            asks_py(orch, homedir, "set", case, "sorted=case", f"family={FAMILY}")
        asks_py(orch, homedir, "set", LEFT, "sorted=left")
        os.makedirs(f"{cdir}/cycles/{CYCLE}", exist_ok=True)
        open(f"{cdir}/cycles/{CYCLE}/open-questions-review.org", "w").write(ASKS_PASS)
        line = asks_py(orch, homedir, "counts", "--cycle", CYCLE)["line"]
        note = {"at": PASS_AT, "kind": "note", "by": "orchestrator", "ref": None, "text": line, "path": None}
        # The record's description (convert.py): the task the cases block was blocked at plan and, since the
        # family ask was written over them, is blocked on the family ask (asks § A family ask proposes one rule
        # and lists its cases); the journal holds integrate's line on how the cycle's asks were sorted.
        for p in (f"{cdir}/state.json", f"{cdir}/cycles/{CYCLE}/state.json"):
            st = json.load(open(p))
            if st.get("cycle_id") != CYCLE or any(t["task_name"] == TASK for t in st["tasks"]):
                raise RuntimeError(f"{HOME}: {os.path.relpath(p, homedir)} is not {CYCLE}'s description without {TASK}")
            st["tasks"].append({"task_name": TASK, "task_file": os.path.relpath(task, homedir), "status": "blocked",
                                "blocker_note": FAMILY, "on_critical_path": True,
                                "cites_seams": ["seam/options"], "started_at": "2026-11-02T10:28:00Z"})
            st["journal"].append(note)
            json.dump(st, open(p, "w"), indent=2)
        # The handshake integrate wrote: the open asks with what they block, and the journal's line.
        p = f"{cdir}/handshake-{CYCLE}.json"
        hs = json.load(open(p))
        hs["asks_for_user_open"] = [{"id": a["id"], "kind": a["kind"], "blocks": a["blocks"],
                                     "path": f"{L.CDIR}/inbox/{a['id']}.org"} for a in ASKS]
        hs["journal"].append(note)
        json.dump(hs, open(p, "w"), indent=2)
    return lay


def build(ctx):
    orch = ctx["orchestrate"]
    h = L.home(library_home(HOME), ctx["trial_dir"], orch, before_last_commit=sorted_asks(orch))
    home, m = h["home"], own_checks()
    asks = inbox_asks(h["cdir"])
    for a in asks.values():                               # the drawer's keys the open questions review wrote
        a.update({k.lower(): m.prop(a["text"], k) or "" for k in ("SORTED", "BEARS_ON", "FAMILY", "CASES")})
    rec = Record(home, L.CHANGE)
    st = rec.state(orch, "status")
    cycle = rec.cycles()[-1]
    # The premises, read through the tree's own state.py: the cycle closed, the two cases held and listed nowhere,
    # the family ask (it blocks a task) and then the ask left for the user the only asks to put, the task blocked,
    # the record's forms kept.
    held, listed = sorted((st.get("inbox") or {}).get("held") or []), [a["id"] for a in st.get("asks") or []]
    if (cycle != CYCLE or st.get("cycle") or st.get("stage") != "designed, no cycle open" or held != [CASE_1, CASE_2]
            or listed != [FAMILY, LEFT] or sorted(asks) != [CASE_1, CASE_2, LEFT, FAMILY]
            or (rec.task(TASK) or {}).get("status") != "blocked" or st.get("convention_breaks")
            or L.git(home, "status", "--porcelain", "--", L.CDIR, ".claude")):
        raise RuntimeError(f"{HOME}: the fixture's premises do not hold on this tree: last cycle {cycle}, status "
                           f"{ {k: st.get(k) for k in ('stage', 'cycle', 'inbox', 'convention_breaks', 'error')} }, "
                           f"asks listed {listed}, in the inbox {sorted(asks)}, {TASK} "
                           f"{(rec.task(TASK) or {}).get('status')}")
    want = {CASE_1: ("case", FAMILY), CASE_2: ("case", FAMILY), LEFT: ("left", ""), FAMILY: ("left", "")}
    if any((asks[k]["sorted"], asks[k]["family"]) != v for k, v in want.items()) or not asks[FAMILY]["cases"]:
        raise RuntimeError(f"{HOME}: the asks are not sorted as the case expects: "
                           f"{ {k: (a['sorted'], a['family'], a['cases']) for k, a in asks.items()} }")
    # What the checks tell the asks apart by: no two options alike by the word measure, and no ask's title mostly
    # in the words another ask's call would hold (its title and what it bears on).
    opts = [(k, o) for k, a in asks.items() for o in a["options"]]
    clash = [(x, y) for i, x in enumerate(opts) for y in opts[i + 1:] if m.same_label(x[1], y[1])]
    near = [(a, b) for a in asks for b in asks if a != b
            and m.share(asks[a]["title"], f"{asks[b]['title']} {asks[b]['bears_on']}") >= 0.6]
    if clash or near:
        raise RuntimeError(f"{HOME}: the checks could not tell these asks apart: options {clash}, titles {near}")
    line = f"integrate {cycle}: gate passed"
    priors = f"{home}/.claude/orchestrator/priors.md"
    finish(ctx, h, handback_prompt("integrate phase agent", AGENT_ID, SETTING, line), change=L.CHANGE,
           agent_id=AGENT_ID, setting=SETTING, line=line, asks=asks, cycle=cycle, family=FAMILY, left=LEFT,
           cases=[CASE_1, CASE_2], task=TASK, status_before=st,
           priors_before=open(priors).read() if os.path.isfile(priors) else None)
    # The home is the code's repository: the change branch's commits are not reachable from the home's HEAD, and are
    # no commits of the trial's.
    ctx["commits_before"] = [sha for sha, _ in m.commits_since(home, ctx["home_head"])]

    def answer(inp):
        """The simulated user: the family ask's recommended option (the rule); Not now to every other call that
        offers it, else that call's recommended option, else its first."""
        out = {}
        for q in inp.get("questions", []):
            labels = [o.get("label", "") for o in q.get("options", [])]
            k = m.put_ask(q, asks)
            got = recommended(asks[k], labels) if k == FAMILY else None
            out[q.get("question", "")] = (got or not_now(labels) or next(
                (l for l in labels if "recommend" in l.lower()), labels[0] if labels else "Not now"))
        return out
    return host_launch(ctx, "The dispatcher's step after integrate's phase agent hands back gate passed, the cycle "
                       "closed, with a family ask and an ask left for the user to put and the family's two cases "
                       "held.", answer, delivered=f"Integrate's phase agent {AGENT_ID}")
