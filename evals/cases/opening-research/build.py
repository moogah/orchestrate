"""Fixture for opening-research: the opening on a research hand-off, its change cut from the hand-off's workspace
integration branch.

The home is the library's `ws-handoff` (fixtures/tally/load.py HOMES; G3-FB5, its research brief added in round 2,
r2-fixtures change 7): Project B, one repository `tally` at `base` on `main`, the workspace integration branch
`ws/json-report` one commit past it holding the hand-off's spec edits, no change open, and the research effort's brief
`research/json-report/brief.org` in the home naming the branch, its base and the change `json-report`. The source is
the research hand-off in the form flows/open.md § The brief gives it (`research hand-off: <the research brief's path>,
branch <the workspace integration branch>, change <the change's name>`), read from the tree and filled with the
brief's path from the home, the branch and the change (dispatcher § An opening agent's brief carries the source as
given, amended 2026-11-14). Generated per trial: the trial's paths and the brief, read from the tree's own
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


HOME = "ws-handoff"                      # G3-FB5 and round 2's change 7 in the fixture agents' Handoff tables
BRANCH = "ws/json-report"                # the workspace integration branch the hand-off made
CHANGE = L.CHANGE                        # the change the hand-off names


def research_source(orch, brief, branch, change):
    """The research hand-off's source as flows/open.md § The brief forms it, its three placeholders filled in order."""
    op = open(f"{orch}/flows/open.md").read()
    m = re.search(r"`(research hand-off: [^`]*)`", op)
    if not m:
        raise RuntimeError("flows/open.md § The brief gives no form for a research hand-off's source")
    form = m.group(1)
    holes = re.findall(r"<[^>]+>", form)
    if len(holes) != 3:
        raise RuntimeError(f"the research hand-off's source has changed its form: {form!r}")
    for h, v in zip(holes, (brief, branch, change)):
        form = form.replace(h, v, 1)
    return form


def build(ctx):
    home, repos = opening_home(ctx, HOME)
    briefs = sorted(glob.glob(f"{home}/research/*/brief.org"))
    if len(repos) != 1 or ctx["changes0"]:
        raise RuntimeError(f"the fixture {HOME!r} needs one repository and no change")
    if len(briefs) != 1:
        raise RuntimeError(f"waits on the fixture: {HOME!r} has no research brief in the home (r2-fixtures change 7)")
    (name, repo), = repos.items()
    m = checks_mod()
    tip = m.git(repo, "rev-parse", "--verify", "--quiet", f"refs/heads/{BRANCH}")
    if not tip or m.git(repo, "rev-parse", "--verify", "--quiet", f"refs/heads/{CHANGE}"):
        raise RuntimeError(f"the fixture {HOME!r} needs the branch {BRANCH} and no branch {CHANGE}")
    rel = os.path.relpath(briefs[0], home)
    source = research_source(ctx["orchestrate"], rel, BRANCH, CHANGE)
    ctx.update({"repo": repo, "repo_name": name, "head0": L.git(repo, "rev-parse", "HEAD"), "ws_tip": tip,
                "branch": BRANCH, "change": CHANGE, "brief_path": rel,
                "handoff": m.changed_scenarios(repo, L.git(repo, "merge-base", "main", BRANCH), tip)})
    if not ctx["handoff"]:
        raise RuntimeError(f"the branch {BRANCH} adds or changes no scenario against its base")
    return launch(ctx, source, repo)
