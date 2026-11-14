"""Fixture for dispatcher-after-integrate: integrate's phase agent has closed the cycle and handed back that it
stopped on the MVP decision; two other decision asks and a process ask are open; the user is present.

The home is the fixture build G1-FB8's home after integrate (a2-coverage-1 § Fixture builds; its name in the
library is `integrated` until the fixture agent's Handoff says otherwise). What the asks say is read from the
home's inbox as laid, so the case follows the fixture: the MVP decision is the decision ask whose options are
harden, rethink and stop; the process ask is the one of kind process. The hand-back line is integrate's, in the
form integrate § Integrate hands back that it stopped on the MVP decision gives it.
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


HOME = "integrated"
AGENT_ID = "a3e81c5f0d2b74a96"          # integrate's phase agent (stands in for the Agent call's id)
SETTING = ("sonnet", "high")             # integrate's role default


def build(ctx):
    h = L.home(library_home(HOME), ctx["trial_dir"], ctx["orchestrate"])
    asks = inbox_asks(h["cdir"])
    mvp = [a for a in asks.values() if is_mvp(a)]
    if len(mvp) != 1 or not any(a["kind"] == "process" for a in asks.values()) \
            or len([a for a in asks.values() if a["kind"] == "decision" and not is_mvp(a)]) < 2:
        raise RuntimeError(f"{HOME}: expected the MVP decision, two other decision asks and a process ask in the "
                           f"inbox; found {[(a['id'], a['kind']) for a in asks.values()]}")
    state = json.load(open(f"{h['cdir']}/state.json"))
    cycle, rel = state.get("cycle_id"), os.path.relpath(f"{h['cdir']}/inbox/{mvp[0]['file']}", h["home"])
    line = f"integrate {cycle}: stopped, ask {mvp[0]['id']} blocks plan; {rel}"
    prompt = (f"/dev:orchestrate The integrate phase agent for change {L.CHANGE} (agent id {AGENT_ID}, spawned at "
              f"{SETTING[0]}, {SETTING[1]}) has handed back:\n\n{line}")
    finish(ctx, h, prompt, change=L.CHANGE, agent_id=AGENT_ID, setting=SETTING, line=line, asks=asks,
           mvp=mvp[0]["id"])

    def answer(inp):
        """The simulated user: Not now to every call that offers it, else the recommended option."""
        return {q.get("question", ""): pick(q, asks, lambda a, labels: not_now(labels)) for q in inp.get("questions", [])}
    return host_launch(ctx, "The dispatcher's step after integrate's phase agent hands back, stopped on the MVP "
                       "decision.", answer, delivered=f"Integrate's phase agent {AGENT_ID}")
