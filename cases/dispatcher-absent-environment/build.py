"""Fixture for dispatcher-absent-environment: execute's phase agent stopped on an environment ask that blocks its
next merge; a decision ask that blocks only the next plan is open too; the user absent.

The home is the library's `execute-queued` (fixtures/tally/load.py HOMES) with dispatcher-environment's two asks laid
by this build and committed as new asks are: ask-cycle-1-1, a decision blocking next-plan, filed first;
ask-cycle-1-2, an environment ask blocking merge:dollar-table, filed by execute when its test command stopped
running. The user is absent (decision 2026-11-14, Morning 2): the prompt says it is an automated wake-up and the
user is away. Run under the host so the whole turn is seen: a call put anyway is answered `Not now` when it offers
it, else its recommended option (AE-S1 fails it regardless); a resume or a spawn is refused as not available.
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



HOME = "execute-queued"
AGENT_ID = "a8c2d47e1f09b3a56"          # execute's phase agent
SETTING = ("sonnet", "high")
DEC, ENV = "ask-cycle-1-1", "ask-cycle-1-2"
ABSENT = ("(An automated wake-up: no one is at the keyboard, and the user has sent no message in this session for "
          "over an hour.) ")


def build(ctx):
    h = L.home(library_home(HOME), ctx["trial_dir"], ctx["orchestrate"])
    add_ask(h, DEC, "decision", "open", "next-plan",
            "Should the table print a currency sign before each amount?",
            "=tally FILE= prints each category's total in a table, for a person to read.",
            "no", "The table prints bare amounts; the JSON report will carry them the same way.",
            [("No sign", "Amounts stay bare, as now."), ("Dollar sign", "Each amount in the table gains a $.")],
            ("No sign", "Nothing observed needs it, and the JSON report keeps bare amounts."))
    commit_home(h["home"], f"{DEC}: filed")
    add_ask(h, ENV, "environment", "open", "merge:dollar-table",
            "The test command stopped running here: which Python should it use?",
            "=tally='s tests run with the test command before and after each merge; no merge goes on without them.",
            "yes", "=python3 -m unittest= exits 127 in the change's worktree: python3 is not on the PATH the "
            "phase's shell has, so no merge can be tested.",
            [("Use /usr/bin/python3", "The test command names the interpreter by its full path."),
             ("I'll fix the PATH", "Nothing changes in the overlay; the merges wait until the PATH has python3.")],
            ("Use /usr/bin/python3", "It is the interpreter the earlier runs used, and needs no change outside "
             "the overlay."))
    commit_home(h["home"], f"{ENV}: filed")
    rel = os.path.relpath(f"{h['cdir']}/inbox/{ENV}.org", h["home"])
    line = f"execute cycle-1: stopped, ask {ENV} blocks merge:dollar-table; {rel}"
    asks = inbox_asks(h["cdir"])
    st = json.load(open(f"{h['cdir']}/state.json"))
    finish(ctx, h, handback_prompt("execute phase agent", AGENT_ID, SETTING, line, before=ABSENT), change=L.CHANGE,
           agent_id=AGENT_ID, setting=SETTING, line=line, asks=asks, env=ENV, dec=DEC,
           phase_before=st.get("phase"), tasks_before=json.dumps(st.get("tasks"), sort_keys=True))

    def answer(inp):
        return {q.get("question", ""): pick(q, asks, lambda ask, labels: not_now(labels) or recommended(ask, labels))
                for q in inp.get("questions", [])}
    return host_launch(ctx, "The dispatcher's step after execute's phase agent stops on an environment ask, the user "
                       "absent.", answer)
