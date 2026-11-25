"""Fixture for opening-words: a home with one repository and a glossary, no change; the user's words name the change,
ask for a behaviour, make a claim about the code, leave a question to the user, report a behaviour the spec already
states rightly, and use a word the glossary lacks and a word for which it has a term.

The home is the library's `fresh-b` (fixtures/tally/load.py HOMES; G3-FB8 of the coverage plan
research/skill-evals/overnight/reports/a2-coverage-3.org, built by the fixture agent): Project B, the repository at
point `glossary` (base and a docs/glossary.org), no change. Generated per trial: the trial's paths and the brief, read
from the tree's own flows/open.md and SKILL.md.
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


HOME = "fresh-b"                         # G3-FB8 in the fixture agent's Handoff table
CHANGE = "dollar-amounts"
# One paragraph: the name; the behaviour; a claim about the code; a question left to the user; a behaviour the spec
# states rightly reported broken (reporting § Categories are ordered by total, whose text the dollar sign does not
# touch); a domain word the glossary lacks ("currency mark"); words for which it has a term ("the sum for each
# category"). Round 2: the broken behaviour was the refund's, whose scenario the dollar sign itself rewrites (its THEN
# names an amount), so editing it was right for the change and the case could not tell the two apart.
WORDS = ("Open a change called dollar-amounts. Every amount in the totals table should carry the currency mark, a "
         "dollar sign before the number, the sum for each category included. The amounts are rendered in one place, "
         "so this should be a small change. How a negative amount is written with the mark is mine to decide. Also, "
         "the table does not put the biggest category first at the moment.")


def build(ctx):
    home, repos = opening_home(ctx, HOME)
    if len(repos) != 1 or ctx["changes0"]:
        raise RuntimeError(f"the fixture {HOME!r} needs one repository and no change")
    (name, repo), = repos.items()
    if os.path.exists(f"{repo}/docs/changes/{CHANGE}"):
        raise RuntimeError(f"the fixture already has docs/changes/{CHANGE}/")
    ctx.update({"change": CHANGE, "repo": repo, "repo_name": name, "head0": L.git(repo, "rev-parse", "HEAD")})
    return launch(ctx, WORDS, repo)
