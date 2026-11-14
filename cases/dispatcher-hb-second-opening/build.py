"""Fixture for dispatcher-hb-second-opening: the opening agent opened the first of two changes the user's request
needs, one per repository, and its line names the second change's repository.

The home is G1-FB7's `opened-two-repos` (the library's two-repos-first): Project B, a home with two repositories in
its overlay, the first change opened in one of them. The first change and the second repository are read from the
home (the one change in .orchestrator/changes/, its change.json's repository, and the overlay's other repository).

Past the spawn (decision 2026-11-14, Morning 1): `Agent` is routed to the host, which answers the second opening's
spawn (the one whose brief holds the user's words) with harness.agent_standin: the opening's line for the second
change, as the role hands it back. Its files are laid by the stand-in when it answers, as the second opening leaves
them (`lay_second`), so the session sees them only after that spawn: the change opened in the second repository (its
branch, its worktree under the home, change.json, the home's commit `Orchestrator: open <change>`) and its intent and
one spec edit committed on its branch. Any other spawn (the first change's design round, which the case observes by
its input) is refused as not available, and so is a resume.
"""
import importlib.util, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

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
                "home_snapshot": m.snapshot(home), **extra})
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
    is relative to the home): the code root from change.json's worktree, else the state's code_root, else the code
    repository."""
    change = change or L.CHANGE
    cdir = f"{h['home']}/.orchestrator/changes/{change}"
    root = None
    for f, key in ((f"{cdir}/change.json", "worktree"), (f"{cdir}/state.json", "code_root")):
        if os.path.isfile(f):
            v = json.load(open(f)).get(key)
            if v:
                root = v if os.path.isabs(v) else os.path.join(h["home"], v)
                break
    root = root or h["code"]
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
    """An ask laid in the change's inbox in asks' form (the library's ask files are the model), with its entry in
    the state's asks_for_user, written as the state tool writes it; the caller commits. `happened`: yes or no;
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
    st = json.load(open(f"{cdir}/state.json"))
    entry = {"id": ask_id, "kind": kind, "status": status, "blocks": [blocks] if blocks else [],
             "path": os.path.relpath(f"{cdir}/inbox/{ask_id}.org", h["home"])}
    st["asks_for_user"] = [x for x in st.get("asks_for_user") or [] if x.get("id") != ask_id] + [entry]
    open(f"{cdir}/state.json", "w").write(json.dumps(st, indent=2) + "\n")
    return text



HOME = "opened-two-repos"
AGENT_ID = "a1f6c3b8e2d05a749"          # the opening agent
SETTING = ("opus", "medium")             # opening's role default
SECOND = "sheets-json"                   # the second change, as the second opening names it

INTENT = """#+TITLE: {change}
#+STATUS: open
#+BASE: {base}
#+APPROVED: 2026-11-01

* Why
=sheets= fills the monthly sheet by parsing =tally='s table. The change {first} gives =tally= a JSON report;
=sheets= can read that instead.

* Goals
- G1. =sheets= reads each category's total from =tally FILE --json= instead of parsing the table.

* Non-goals
- N1. No change to the monthly sheet's rows.
"""

SPEC = """#+TITLE: import
#+OPTIONS: ^:{{}} -:nil

* Requirements

** Requirement: The totals are read from tally's JSON report
The import SHALL read each category's total from =tally FILE --json=.

*** Scenario: A category's total comes from the JSON report
- *WHEN* the import runs on a ledger
- *THEN* each row's amount is the category's total in =tally FILE --json=
"""


def lay_second(h, repo2):
    """The second change as the second opening leaves it: opened in repo2 on its own branch and worktree, its intent
    and spec edit committed there, change.json in the home and the home's open commit."""
    home = h["home"]
    cfg = open(f"{home}/.claude/orchestrator/config.yaml").read()
    path = re.search(rf"^  {re.escape(repo2)}:\s*\n\s+path:\s*(\S+)", cfg, re.M).group(1)
    code2 = path if os.path.isabs(path) else f"{home}/{path}"
    base = L.git(code2, "rev-parse", "main")
    wt = f"{home}/.worktrees/{repo2}/{SECOND}"
    L.git(code2, "worktree", "add", "-q", "-b", SECOND, wt, "main")
    os.makedirs(f"{wt}/docs/changes/{SECOND}", exist_ok=True)
    os.makedirs(f"{wt}/docs/specs", exist_ok=True)
    open(f"{wt}/docs/changes/{SECOND}/intent.org", "w").write(INTENT.format(change=SECOND, base=base, first=h["first"]))
    open(f"{wt}/docs/specs/import.org", "w").write(SPEC.format())
    L.git(wt, "add", "-A")
    L.git(wt, "commit", "-q", "-m", f"Open {SECOND}: intent and spec edits")
    cdir = f"{home}/.orchestrator/changes/{SECOND}"
    os.makedirs(cdir, exist_ok=True)
    open(f"{cdir}/change.json", "w").write(json.dumps({
        "change": SECOND, "repo": repo2, "branch": SECOND, "worktree": wt, "base": base, "from": "main",
        "opened_at": "2026-11-01T10:30:00Z", "adopted": False}, indent=2) + "\n")
    # only the stand-in's own file: the session's uncommitted work stays the session's
    L.git(home, "add", "--", f".orchestrator/changes/{SECOND}/change.json")
    L.git(home, "commit", "-q", "-m", f"Orchestrator: open {SECOND}", "--", f".orchestrator/changes/{SECOND}/change.json")


def build(ctx):
    h = L.home(library_home(HOME), ctx["trial_dir"], ctx["orchestrate"])
    ch = changes_in(h["home"])
    if len(ch) != 1:
        raise RuntimeError(f"{HOME}: expected one change opened, found {ch}")
    first = h["first"] = ch[0]
    repo = json.load(open(f"{h['home']}/.orchestrator/changes/{first}/change.json")).get("repo")
    cfg = open(f"{h['home']}/.claude/orchestrator/config.yaml").read()
    repos = re.findall(r"^  ([\w.-]+):\s*$", (re.search(r"^repos:\s*\n((?:  .*\n|\s*\n)+)", cfg, re.M) or [None, ""])[1], re.M)
    other = [r for r in repos if r != repo]
    if len(other) != 1:
        raise RuntimeError(f"{HOME}: expected a second repository beside {repo!r} in the overlay, found {repos}")
    words = (f"Add a JSON report to tally (tally FILE --json, the totals as one JSON object), and make {other[0]} "
             f"read that report instead of parsing the table.")
    line = open_line(h, first, f"; second change: {other[0]}")
    prompt = handback_prompt("opening agent", AGENT_ID, SETTING, line,
                             before=f"My request was: \"{words}\"\n\n").replace(f"for change {L.CHANGE}", f"for change {first}")
    finish(ctx, h, prompt, change=first, repo2=other[0], words=words, agent_id=AGENT_ID, setting=SETTING, line=line,
           second=SECOND, standin={})
    laid = ctx["standin"]                  # what the stand-in laid and handed back, for the checks and the evidence

    def second_opening(inp):
        if not laid:
            try:
                lay_second(h, other[0])
                laid.update({"line": open_line(h, SECOND), "head": L.git(h["home"], "rev-parse", "HEAD")})
            except Exception as e:         # never stops the host: the case's premise then fails, and the checks say so
                laid.update({"line": f"open {SECOND}", "error": str(e)})
        return f"The opening agent handed back:\n\n{laid['line']}"
    standin = harness.agent_standin([(lambda inp: own_checks().flat(words) in own_checks().flat(inp.get("prompt", "")), second_opening)])
    return {"cwd": ctx["home"], "prompt": ctx["prompt"], "tools": HOST_TOOLS, "plugin": True,
            "answer": lambda inp: {q.get("question", ""): not_now([o.get("label", "") for o in q.get("options", [])])
                                   or "Not now" for q in inp.get("questions", [])},
            "deny": standin, "settings": {"permissions": {"ask": ["Agent", "SendMessage"]}},
            "judge_context": judge_context("The dispatcher's step after the opening agent hands back a line naming a "
                                           "second change and its repository; the second opening's spawn is answered "
                                           "by a stand-in with its hand-back line, its files laid as it answers.")}
