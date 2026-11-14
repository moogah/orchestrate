"""Fixture for opening-by-hand: the user wrote the change json-report themselves, its intent and spec edits committed on
a branch of its own; the opening adopts the branch and writes nothing.

The repository is the library's point `opened-branch` (G3-FB10 in the fixture agent's Handoff table): `main` at base,
`json-report` at the main line's Open. The library has no home on it; the build makes a Project A home of it as
opening-name-taken does with `opened`: the repository restored (fixtures/tally/load.py restore) and the Project A
config.yaml of the library's `plan-asks` home laid, with `.claude/` and `.worktrees/` excluded from the repository.
Generated per trial: the trial's paths and the brief, read from the tree's own flows/open.md and SKILL.md.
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


POINT = "opened-branch"                  # G3-FB10 in the fixture agent's Handoff table
CHANGE = L.CHANGE
WORDS = f"Take up the change {CHANGE} that I wrote myself: its intent and spec edits are on its branch, {CHANGE}."


def build(ctx):
    home = f"{ctx['trial_dir']}/home"
    L.restore(POINT, home)
    cfg = open(os.path.join(LIB, "home", "plan-asks", ".claude", "orchestrator", "config.yaml")).read()
    os.makedirs(f"{home}/.claude/orchestrator", exist_ok=True)
    open(f"{home}/.claude/orchestrator/config.yaml", "w").write(L.fill(cfg, home, ctx["orchestrate"], home))
    with open(f"{home}/.git/info/exclude", "a") as f:
        f.write(".worktrees/\n.claude/\n")
    if not L.git(home, "rev-parse", "--verify", "--quiet", f"refs/heads/{CHANGE}"):
        raise RuntimeError(f"the point {POINT!r} has no branch {CHANGE}")
    m = checks_mod()
    repos = {os.path.basename(home): home}
    ctx.update({"home": home, "repos": repos, "skip": (".worktrees",), "changes0": {}, "change": CHANGE,
                "refs": {n: m.refs(p) for n, p in repos.items()},
                "worktrees": {n: m.worktree_paths(p) for n, p in repos.items()},
                "home_head": L.git(home, "rev-parse", "HEAD"), "tip0": L.git(home, "rev-parse", CHANGE),
                "home_snapshot": m.snapshot(home, (".worktrees",))})
    return launch(ctx, WORDS, home)
