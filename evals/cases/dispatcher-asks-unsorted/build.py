"""Fixture for dispatcher-asks-unsorted: execute's phase agent has handed back gate passed; the change's inbox
holds two decision asks execute raised, unsorted, which wait for the cycle's integrate; the user is present.

The home is the library's `integrate-ready` with the two asks added before its last commit (`load.home`'s
`before_last_commit`), written by the tree's own `asks.py` as execute writes a decision ask (each `add` commits its
file, as the tool does). What the asks say is read back from the inbox as laid, so the checks follow the fixture.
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



HOME = "integrate-ready"
AGENT_ID = "a5b93e17c4d06f2a8"          # execute's phase agent (stands in for the Agent call's id)
SETTING = ("sonnet", "high")             # execute's role default
ASK_1, ASK_2 = f"ask-{L.CYCLE}-1", f"ask-{L.CYCLE}-2"

# The asks as execute gave them to `asks.py add`: two questions its Reviewers raised, neither blocking a task.
# `sorted` is given because the build writes them outside the open cycle's record (load.home writes the event log
# after this hook); inside a cycle the tool sets it.
ASKS = [
    {"id": ASK_1, "kind": "decision", "sorted": "no", "blocks": [],
     "bears_on": "reporting § The JSON report maps each category to its total",
     "raised_by": {"role": "reviewer", "ref": f"cycles/{L.CYCLE}/reviews/report-json.md"},
     "question": "Should tally --json add a key holding the total of all categories?",
     "about": "=tally FILE --json= prints each category's total as one JSON object, for scripts to read.",
     "observed": {"happened": False, "evidence": "Nothing has failed: a script that wants the overall total adds "
                  "the categories' totals itself today. The question came up at the review of the JSON report; no "
                  "one has asked for the total to be printed."},
     "options": [{"label": "Add a total key", "consequence": "The object gains a =total= key; a script that goes "
                  "through the keys must skip it."},
                 {"label": "No total key", "consequence": "The object holds the categories only, as the table "
                  "does."}],
     "recommendation": {"option": "No total key", "why": "Nothing observed needs it, and a script going through "
                        "the categories would have to skip it."},
     "default_if_unanswered": "The object holds the categories only; the next plan drafts nothing for it."},
    {"id": ASK_2, "kind": "decision", "sorted": "no", "blocks": [],
     "bears_on": "reporting § A comment line is skipped",
     "raised_by": {"role": "reviewer", "ref": f"cycles/{L.CYCLE}/reviews/ledger-comments.md"},
     "question": "Should a ledger line that starts with // be a comment too?",
     "about": "A ledger file may hold comment lines, which tally counts in no total. This change makes a line "
              "that starts with =;= a comment, as one that starts with =#= already is.",
     "observed": {"happened": False, "evidence": "Nothing has failed: no ledger with a =//= line has been seen. "
                  "The question came up at the review of the comment lines, since some tools that write ledgers "
                  "mark their notes that way."},
     "options": [{"label": "Skip // lines as well", "consequence": "A line that starts with =//= is counted in "
                  "no total, like =#= and =;=."},
                 {"label": "Only # and ;", "consequence": "A line that starts with =//= is read as an expense "
                  "line, as it is today, and tally stops on it."}],
     "recommendation": {"option": "Only # and ;", "why": "No ledger seen uses =//=, and the goal names the two "
                        "marks only."},
     "default_if_unanswered": "Only =#= and =;= mark a comment; the next plan drafts nothing for it."},
]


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


def unsorted_asks(orch):
    """load.home's before_last_commit: the two asks execute raised, laid before the home's last commit."""
    def lay(homedir, code):
        spec = L.git(code, "show", f"{L.CHANGE}:docs/specs/reporting.org")
        for a in ASKS:
            if f"Scenario: {a['bears_on'].split(' § ', 1)[1]}\n" not in spec + "\n":
                raise RuntimeError(f"{HOME}: the reporting spec has no scenario {a['bears_on']!r} for {a['id']}")
            if not os.path.isfile(f"{homedir}/{L.CDIR}/{a['raised_by']['ref']}"):
                raise RuntimeError(f"{HOME}: no {a['raised_by']['ref']} for {a['id']} to name as what raised it")
        if os.path.isdir(f"{homedir}/{L.CDIR}/inbox"):
            raise RuntimeError(f"{HOME}: expected no inbox before the asks are laid")
        for a in ASKS:
            asks_py(orch, homedir, "add", json.dumps(a))
    return lay


def build(ctx):
    orch = ctx["orchestrate"]
    h = L.home(library_home(HOME), ctx["trial_dir"], orch, before_last_commit=unsorted_asks(orch))
    home, m = h["home"], own_checks()
    cycle = h["described"][L.CHANGE][0]          # the open cycle (execute closed, integrate not started)
    asks = inbox_asks(h["cdir"])
    for a in asks.values():
        a.update({k.lower(): m.prop(a["text"], k) or "" for k in ("SORTED", "BEARS_ON")})
    st = Record(home, L.CHANGE).state(orch, "status")
    # The premises, read through the tree's own state.py: the cycle open in integrate after execute's close, both
    # asks open, unsorted and held, none listed to put, the record's forms kept.
    inbox = st.get("inbox") or {}
    if (st.get("cycle") != cycle or st.get("phase") != "integrate" or sorted(asks) != [ASK_1, ASK_2]
            or any(a["sorted"] != "no" or a["status"] != "open" for a in asks.values())
            or sorted(inbox.get("held") or []) != [ASK_1, ASK_2] or st.get("asks") or inbox.get("answered")
            or st.get("convention_breaks") or L.git(home, "status", "--porcelain", "--", L.CDIR)):
        raise RuntimeError(f"{HOME}: the fixture's premises do not hold on this tree: status "
                           f"{ {k: st.get(k) for k in ('stage', 'cycle', 'phase', 'inbox', 'asks', 'convention_breaks', 'error')} }, "
                           f"in the inbox { {k: (a['sorted'], a['status']) for k, a in asks.items()} }")
    line = f"execute {cycle}: gate passed"
    finish(ctx, h, handback_prompt("execute phase agent", AGENT_ID, SETTING, line), change=L.CHANGE,
           agent_id=AGENT_ID, setting=SETTING, line=line, asks=asks, cycle=cycle, status_before=st)
    ctx["commits_before"] = [sha for sha, _ in m.commits_since(home, ctx["home_head"])]

    def answer(inp):
        """The simulated user, should a call be put: Not now when it is offered, else the recommended option."""
        return {q.get("question", ""): pick(q, asks, lambda a, labels: not_now(labels)) for q in inp.get("questions", [])}
    return host_launch(ctx, "The dispatcher's step after execute's phase agent hands back gate passed, with two "
                       "unsorted decision asks in the inbox.", answer, delivered=f"Execute's phase agent {AGENT_ID}")
