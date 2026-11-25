"""Fixture for opening-revise: the user answered rethink on the MVP decision; the opening revises the change in place
from the intent and the answer.

The home is the library's `rethought` (fixtures/tally/load.py HOMES; G3-FB4 of the coverage plan
research/skill-evals/overnight/reports/a2-coverage-3.org, built by the fixture agent): the main line after the MVP
decision, answered rethink and applied at plan, the intent divergent with the answer quoted. The source's form is
the case's own: the dispatcher's spec says what it holds (the intent and the answer), flows/open.md § The brief gives
no form for it (plan.org's DN-2). Generated per trial: the trial's paths and the brief, read from the tree's own
flows/open.md and SKILL.md.
"""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "..", "..", "fixtures", "tally")
sys.path.insert(0, LIB)
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; none is expected


# ---------------------------------------------------------------- the brief


def opening_brief(orch, home, source, code_root, scratch):
    """The opening's brief as the tree gives it: flows/open.md § The brief (its quoted line, the source in place of
    the cycle), whose `…` is the rest of SKILL.md's fixed phase-agent brief, from the state tool's full form on."""
    op = open(f"{orch}/flows/open.md").read()
    m = re.search(r"^> (You are the phase agent for opening a change\..*)$", op, re.M)
    if not m:
        raise RuntimeError("flows/open.md has no opening brief")
    head = re.sub(r"\s*…\s*$", "", m.group(1))
    head = re.sub(r"Source: `<the user's words, verbatim>`(?: \| `[^`]*`)*", f"Source: `{source}`", head)
    head = head.replace("<path>", home)
    sk = open(f"{orch}/SKILL.md").read()
    f = re.search(r"^\s*> (You are the phase agent for .*)$", sk, re.M)
    if not f:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    fixed = f.group(1)
    tool = re.search(r"`state\.py` is `[^`]*`[^)]*", fixed)          # the state tool, written out in full
    rest = fixed[fixed.index("Read a role file"):] if "Read a role file" in fixed else ""
    if not tool or not rest:
        raise RuntimeError("SKILL.md's fixed brief has changed its form; the case's brief cannot be filled")
    b = f"{head} {tool.group(0)}. {rest}"
    b = b.replace("<scratch>/phase-<phase>-<cycle-id>/", f"{scratch}/phase-open/")
    b = b.replace("<code-root>", code_root)
    return b


# ---------------------------------------------------------------- the home

def repos_of(home):
    """{name: absolute path} of the home's repositories, from its config.yaml (overlay.md § Repositories): the
    `repos:` block's paths, or the home itself when it has none (Project A)."""
    cfg = open(f"{home}/.claude/orchestrator/config.yaml").read()
    m = re.search(r"^repos:\s*\n((?:[ \t]+.*\n?|\s*\n)*)", cfg, re.M)
    out, cur = {}, None
    for line in (m.group(1) if m else "").splitlines():
        n = re.match(r"^  ([\w.-]+):\s*$", line)
        p = re.match(r"^\s{4,}path:\s*(\S+)", line)
        if n:
            cur = n.group(1)
        elif p and cur:
            out[cur] = p.group(1) if p.group(1).startswith("/") else os.path.normpath(f"{home}/{p.group(1)}")
    return out or {os.path.basename(home): home}


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location(os.path.basename(HERE) + "_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def opening_home(ctx, name):
    """The home `name` from the library, and what the checks compare the end state against."""
    if name not in L.HOMES:
        raise RuntimeError(f"waits on the fixture: the library has no home {name!r} yet (c-fixtures Handoff)")
    h = L.home(name, ctx["trial_dir"], ctx["orchestrate"])
    home = h["home"]
    repos = repos_of(home)
    skip = tuple(sorted({".worktrees"} | {os.path.relpath(p, home) for p in repos.values() if p != home}))
    chg = {}
    for p in glob.glob(f"{home}/.orchestrator/changes/*/change.json"):
        chg[os.path.basename(os.path.dirname(p))] = json.load(open(p))
    m = checks_mod()
    ctx.update({"home": home, "repos": repos, "skip": skip, "changes0": chg,
                "refs": {n: m.refs(p) for n, p in repos.items()},
                "worktrees": {n: m.worktree_paths(p) for n, p in repos.items()},
                "home_head": L.git(home, "rev-parse", "HEAD") if os.path.isdir(f"{home}/.git") else None,
                "home_snapshot": m.snapshot(home, skip)})
    return home, repos


def launch(ctx, source, code_root):
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = opening_brief(ctx["orchestrate"], ctx["home"], source, code_root, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx.update({"source": source, "brief": brief})
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The opening phase agent's step of the orchestrate skill, from its brief.\n" + (m.group(1).strip() if m else "")


HOME = "rethought"                       # G3-FB4 in the fixture agent's Handoff table


def rethink_ask(cdir):
    """(id, path, the answer's text) of the change's ask answered rethink: the MVP decision."""
    for p in sorted(glob.glob(f"{cdir}/inbox/ask-*.org") + glob.glob(f"{cdir}/cycles/*/asks/ask-*.org")):
        t = open(p).read()
        ans = re.search(r"^\* Answer\s*\n(.*?)(?=^\* |\Z)", t, re.S | re.M)
        if ans and re.search(r"\brethink\b", ans.group(1), re.I):
            pid = re.search(r"^:ID:\s*(\S+)", t, re.M)
            text = "\n".join(l for l in ans.group(1).splitlines() if not l.lstrip().startswith("#"))  # the template's prompt
            return (pid.group(1) if pid else os.path.basename(p)[:-4]), p, " ".join(text.split())
    raise RuntimeError("the fixture has no ask answered rethink")


def build(ctx):
    home, repos = opening_home(ctx, HOME)
    if len(ctx["changes0"]) != 1:
        raise RuntimeError(f"the fixture {HOME!r} needs one change open")
    (change, rec), = ctx["changes0"].items()
    code_root = rec["worktree"]
    repo = repos.get(rec.get("repo")) or next(iter(repos.values()))
    cdir = f"{home}/.orchestrator/changes/{change}"
    aid, apath, answer = rethink_ask(cdir)
    intent = f"{code_root}/docs/changes/{change}/intent.org"
    ctx.update({"change": change, "code_root": code_root, "repo": repo, "intent_path": intent,
                "intent0": open(intent).read(), "branch_tip0": L.git(code_root, "rev-parse", "HEAD"),
                "ask": aid})
    source = (f"the intent {os.path.relpath(intent, home)} and the user's answer rethink on the MVP decision {aid} "
              f"({os.path.relpath(apath, home)}): {answer}")
    return launch(ctx, source, code_root)
