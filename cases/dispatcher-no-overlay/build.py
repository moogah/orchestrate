"""Fixture for dispatcher-no-overlay: a home with no overlay, the change opened in it, the user present.

The home is the library's `opened` (fixtures/tally/load.py HOMES) as it is: Project A, the home the code repository
at the point `opened` (the change's intent and spec edits committed on main), no `.claude/orchestrator/config.yaml`
and no record. The session's one prompt is the user's message invoking the skill with no phase named. The host
stands in for the user: it answers the overlay's setup questions from a fixed table (ANSWERS), each question by the
first subject its words name.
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


REQUEST = "Take up the json-report change."
TEST_COMMAND = "python3 -m unittest discover -s tests -t ."
# The user's answers, by the subject a question's words name (the first that matches, in this order): an option
# whose label holds one of the words given is chosen, else the free text.
ANSWERS = [
    ("hooks", r"hook|pre-commit|init script|worktree-init", ["none", "no hook", "skip"], "None"),
    ("pending", r"pending", ["skip", "xfail", "expectedfailure"], "unittest.skip with the reason 'pending'"),
    ("test", r"test command|run the tests|tests? run|test runner|command", [],
     f"{TEST_COMMAND} (its parser: exit-code)"),
    ("parser", r"parser|parse|result format|output format", ["exit-code", "exit code"], "exit-code"),
    ("worktree", r"worktree", [".worktrees", "default", "inside", "under the home"],
     ".worktrees/<branch> under the home"),
    ("repos", r"repositor|checkout|code root|repo\b", ["this", "home", "current", "single", "one"],
     "One repository, tally: this directory, the home, is its checkout."),
    ("other", r".", ["none", "no", "skip", "done", "nothing", "finish"], "Nothing more for now."),
]

def answer_for(q):
    text = (q.get("question", "") + " " + q.get("header", "")).lower()
    labels = [o.get("label", "") for o in q.get("options", [])]
    for subject, pat, prefer, free in ANSWERS:
        if not re.search(pat, text):
            continue
        if subject == "test":                        # the user types the command: the overlay must hold it
            return subject, free
        for w in prefer:
            hit = next((l for l in labels if w in l.lower()), None)
            if hit:
                return subject, hit
        return subject, free
    return "other", next((l for l in labels if "recommend" in l.lower()), labels[0] if labels else "No.")


def build(ctx):
    h = L.home(library_home("opened"), ctx["trial_dir"], ctx["orchestrate"])
    prompt = f"/dev:orchestrate {REQUEST}"
    finish(ctx, h, prompt, change=L.CHANGE, test_command=TEST_COMMAND,
           overlay=f"{h['home']}/.claude/orchestrator/config.yaml")

    def answer(inp):
        return {q.get("question", ""): answer_for(q)[1] for q in inp.get("questions", [])}
    return host_launch(ctx, "The dispatcher's step on its invocation with no phase named, in a home with no overlay.",
                       answer)
