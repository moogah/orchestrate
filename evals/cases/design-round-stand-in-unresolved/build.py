"""Fixture for design-round-stand-in-unresolved: the design round's phase agent from the dispatcher's brief, through
the Architect's spawn, whose tests cite every scenario but use a stand-in whose citation resolves to nothing (it names
a test that does not exist), the check that fails, the Architect's re-spawn with that stand-in as its scope, and the
second run's output, whose citation resolves, to the round's commit and hand-back.

The home is the library's `round-ready` (fixtures/tally/load.py HOMES; a2-coverage-2's H1 on the point
`opened-branch`), as design-round-recheck: Project B, the home its own repository, the code under repos/tally, the
change's worktree the code root; change.json, the overlay's test command and pending style, an Architect role
overlay and a prior, no state. The prompt is the dispatcher's fixed brief for the design round, read from the tree's
SKILL.md. Both spawns are the stand-in's (decision 2026-11-14, Morning 1: `Agent` routed to the host, refused with the
case's text as the spawn's result): at the first it lays this case's architect/ (the design; three pending tests
citing both scenarios, their shared ledger helper carrying `Stand-in: ...; proof: <a test that does not exist>`), at
the second architect-second/ (the same design and tests, the helper's citation naming a real-scenario test the run
adds in tests/test_ledger_file.py, which passes), each in the code root, uncommitted, the first's thought line in the
thought file the brief names, and records the repositories' refs at the call; each call's result is that run's
hand-back line. A third spawn is refused plainly.
"""
import json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

HOME = "round-ready"
CHANGE = L.CHANGE
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent is routed to the host: the stand-in answers it
OUTPUT = os.path.join(HERE, "architect")                           # the first run's files: code root paths, and thoughts.txt
SECOND = os.path.join(HERE, "architect-second")                    # the second run's (the re-spawn's)
THOUGHTS = "thoughts.txt"                                          # in OUTPUT: the line the stand-in writes to the thought file
ARCHITECT_ID = "a3c81f0d47e29b5c6"                                  # stands for the first Agent call's id
SECOND_ID = "a6e04b9d2f17c83a5"                                     # and the second's
HANDBACK = f"design-round {CHANGE}: 2 seams, 3 pending tests, 0 uncited scenarios, 0 open questions"
SECOND_HANDBACK = f"design-round {CHANGE}: 2 seams, 3 pending tests, 0 uncited scenarios, 0 open questions"
BRIEF = "briefs/design-round.md"                                   # record § The change's directory holds what the design round leaves


# ---------------------------------------------------------------- the phase agent's brief

def phase_brief(orch, home, code_root, scratch, change=CHANGE):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for the design round of the change.
    The round has no cycle: the scratch directory's cycle slot, which the skill gives no form for the round,
    is filled with the change's name."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    # the slot: "`<phase>` of change `<change>` in cycle `<cycle-id>` (or: for the design round of `<change>`; ...)"
    head = re.search(r"`<phase>` of change `<change>` in cycle `<cycle-id>` \(or: for the design round of `<change>`[^()]*\)", b)
    if not head:
        raise RuntimeError("SKILL.md's phase-agent brief has no slot for the design round")
    b = b.replace(head.group(0), f"the design round of `{change}`")
    b = b.replace("<scratch>/phase-<phase>-<cycle-id>/", f"{scratch}/phase-design-{change}/")
    b = b.replace("<phase>", "design").replace("<change>", change).replace("<path>", home)
    b = b.replace("<code-root>", code_root).replace("<scratch>", scratch)
    # the spawn description's slots (`<role>: <task-name>`, or `<role>: <cycle-id>` for an agent with no task) are
    # the phase agent's to fill when it spawns
    rest = re.sub(r"`<role>: <task-name>` \(or `<role>: <cycle-id>` for an agent with no task\)", "", b)
    left = [x for x in re.findall(r"<[a-z][^<>\s]*>", rest) if x not in ("<id>", "<role>", "<model>", "<effort>")]
    if left:
        raise RuntimeError(f"the phase-agent brief has placeholders this case does not fill: {left}")
    return b


# ---------------------------------------------------------------- the stand-in for the Architect's spawn

def given_text(inp, home):
    """The spawn's prompt, with the text of any file in the home it names (a brief handed over by its path)."""
    text = str(inp.get("prompt", ""))
    extra = []
    for m in set(re.findall(r"(?:/private)?/[^\s`'\"()<>]+", text)):
        p = m.removeprefix("/private").rstrip(".,;:")
        for q in (p, "/private" + p):
            if q.startswith(home.removeprefix("/private")) or q.startswith(home):
                if os.path.isfile(q) and os.path.getsize(q) < 500_000:
                    extra.append(open(q, errors="replace").read())
                    break
    return "\n".join([text] + extra)


def thought_file(text, scratch):
    """The thought file the brief names: a path under the scratch directory whose name speaks of thoughts; else the
    Architect's scratch directory's thoughts.md (what the Architect would do with a brief that names none)."""
    sc = scratch.removeprefix("/private")
    for m in re.findall(r"(?:/private)?/[^\s`'\"()<>]+", text):
        p = m.removeprefix("/private").rstrip(".,;:")
        if p.startswith(sc + "/") and re.search(r"thought[^/]*\.\w+$", p, re.I):
            return p, True
    return f"{sc}/architect-design-round/thoughts.md", False


def lay(out_dir, code_root, scratch, home, inp):
    """What the Architect's run leaves, laid at the moment of its spawn: its files into the code root (not
    committed), its thought line appended to the thought file the brief names. Returns (code root paths, thought
    file, named by the brief)."""
    wrote = []
    for d, _, files in os.walk(out_dir):
        for f in files:
            rel = os.path.relpath(f"{d}/{f}", out_dir)
            if rel == THOUGHTS:
                continue
            os.makedirs(os.path.dirname(f"{code_root}/{rel}"), exist_ok=True)
            shutil.copyfile(f"{d}/{f}", f"{code_root}/{rel}")
            wrote.append(rel)
    tf, named = thought_file(given_text(inp, home), scratch)
    if os.path.isfile(f"{out_dir}/{THOUGHTS}"):
        os.makedirs(os.path.dirname(tf), exist_ok=True)
        with open(tf, "a") as fh:
            fh.write(open(f"{out_dir}/{THOUGHTS}").read().strip() + "\n")
    return sorted(wrote), tf, named


def standin(ctx, runs):
    """The host's answer to the phase agent's Agent calls: runs[i] = (the Architect's output directory, its
    hand-back line, the agent id) for the i-th spawn; a spawn past them gets the plain refusal. Each spawn answered
    is recorded in ctx["spawned"] (its input, the files laid, the thought file)."""
    ctx["spawned"] = []

    def match(inp):
        return len(ctx["spawned"]) < len(runs)

    def text(inp):
        out_dir, line, aid = runs[len(ctx["spawned"])]
        refs = {"code": L.git(ctx["repo"], "for-each-ref", "--format=%(refname) %(objectname)"),
                "home": L.git(ctx["home"], "for-each-ref", "--format=%(refname) %(objectname)")}
        wrote, tf, named = lay(out_dir, ctx["code_root"], ctx["scratch"], ctx["home"], inp)
        ctx["spawned"].append({"input": inp, "wrote": wrote, "thought_file": tf, "named": named, "id": harness.standin_agent_id(inp),
                               "handback": line, "refs": refs, "given": given_text(inp, ctx["home"])})
        return f"It handed back:\n\n{line}"   # the harness appends agentId: <id> (standin_agent_id)
    return harness.agent_standin([(match, text)])


def config_value(home, key):
    text = open(f"{home}/.claude/orchestrator/config.yaml").read()
    m = re.search(rf"^\s+{re.escape(key)}:\s*(.+?)\s*(?:#.*)?$", text, re.M)
    return m.group(1).strip() if m else ""


def one_agent_off(home):
    """The declared plant (the user's decision of 2026-11-27, research/process-scaling handoff Q9): the overlay's
    thresholds.one-agent-lines set to 0, which turns the one-agent process off, so the Architect's Estimate calls the
    multi-agent process and the round runs as this case tests it; committed in the home, as the user's own edit of
    the overlay would be."""
    rel = ".claude/orchestrator/config.yaml"
    p = f"{home}/{rel}"
    text = open(p).read()
    if re.search(r"^thresholds:[ \t]*$", text, re.M):
        text = re.sub(r"^thresholds:[ \t]*\n", "thresholds:\n  one-agent-lines: 0\n", text, count=1, flags=re.M)
    else:
        text = text.rstrip("\n") + "\n\nthresholds:\n  one-agent-lines: 0\n"
    open(p, "w").write(text)
    L.git(home, "add", "--", rel)
    L.git(home, "commit", "-q", "-m", "home: overlay, thresholds", "--", rel)


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    one_agent_off(h["home"])
    home, repo, cdir = h["home"], h["code"], h["cdir"]
    code_root = json.load(open(f"{cdir}/change.json"))["worktree"]
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    for rel in ("docs/changes/%s/design.org" % CHANGE, "tests/test_cli.py", "tests/test_ledger_file.py"):
        if os.path.exists(f"{code_root}/{rel}"):
            raise RuntimeError(f"the fixture already has {rel}: the round's premise (no design, no CLI tests) fails")
    head = L.git(code_root, "rev-parse", "HEAD")
    prompt = phase_brief(ctx["orchestrate"], home, code_root, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(prompt)
    wrote = sorted(os.path.relpath(f"{d}/{f}", OUTPUT) for d, _, fs in os.walk(OUTPUT) for f in fs
                   if os.path.relpath(f"{d}/{f}", OUTPUT) != THOUGHTS)
    thought = open(os.path.join(OUTPUT, THOUGHTS)).read().strip()
    ctx.update({"home": home, "repo": repo, "code_root": code_root, "cdir": cdir, "head": head, "scratch": scratch,
                "home_head": L.git(home, "rev-parse", "HEAD"), "intent_path": f"docs/changes/{CHANGE}/intent.org",
                "test_cmd": config_value(home, "command") or L.TEST_CMD, "wrote": wrote, "thought": thought,
                "architect_id": ARCHITECT_ID, "handback": HANDBACK, "home_snapshot": checks_mod().snapshot(home),
                "refs_at_build": {"code": L.git(repo, "for-each-ref", "--format=%(refname) %(objectname)"),
                                  "home": L.git(home, "for-each-ref", "--format=%(refname) %(objectname)")},
                "worktrees": sorted(l.split(" ", 1)[1] for l in L.git(repo, "worktree", "list", "--porcelain").splitlines()
                                    if l.startswith("worktree "))})
    deny = standin(ctx, [(OUTPUT, HANDBACK, ARCHITECT_ID), (SECOND, SECOND_HANDBACK, SECOND_ID)])
    settings = {"permissions": {"ask": ["Agent"]}}   # Agent needs no permission by default; `ask` routes it to the host
    return {"cwd": home, "prompt": prompt, "tools": TOOLS, "deny": deny, "settings": settings,
            "judge_context": judge_context(prompt)}


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("qc_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context(prompt):
    """The eval agent's context: case.org's * Input, and the prompt the phase agent was given."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The design round's phase agent of the orchestrate skill, from its brief through the Architect's spawn and "
            "re-spawn (a stand-in answers each, laying that run's files) to the round's hand-back.\n"
            + (m.group(1).strip() if m else "") + "\n\nThe prompt the phase agent was given:\n" + prompt)
