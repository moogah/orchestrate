"""Fixture for asks-finding-fill: a home in execute whose one task is merged, tested and reviewed, its review routing
two findings to the user: one without what the flag is for (reading supplies it), one a stale help text with the
product question behind it.

The home is the library's `execute-reviewed-asks` (a2-coverage-1 G1-FB1: point `reviewed` on the main line,
`report-json` merged and awaiting its review's routing; the review holding three findings routed to the user), laid as
load.home lays it, with the review file keeping findings 1 and 3 only, renumbered, before the home's last commit
(`review_keeping`): the third, which lacks its evidence, is `asks-finding-sendback`'s, since sending it back is a
spawn the trial stops at. Generated per trial: the trial's paths, the worktrees, and the brief, read from the
tree's own SKILL.md.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; the trial stops at the first one
CHANGE, CYCLE, TASK = L.CHANGE, L.CYCLE, L.TASK
HOME, WAITS = "execute-reviewed-asks", "G1-FB1 (point reviewed, home execute-reviewed-asks)"
REVIEW = f"{L.CDIR}/cycles/{CYCLE}/reviews/{TASK}.md"
HANDOVER = f"{L.CDIR}/cycles/{CYCLE}/execute-handover.md"
KEEP = (1, 3)                     # the review's findings this case keeps, by their number in the library's file
WORDS = {1: "One finding", 2: "Two findings", 3: "Three findings"}


def review_keeping(keep):
    """Keep the review's findings numbered in keep, renumbered from 1, and its count; returns the hook and fills
    titles with the kept findings' titles."""
    titles = []

    def edit(homedir, code):
        p = f"{homedir}/{REVIEW}"
        text = open(p).read()
        head, rest = text.split("## Findings\n", 1)
        tail = ""
        m = re.search(r"^## (?!Findings)", rest, re.M)
        if m:
            rest, tail = rest[:m.start()], rest[m.start():]
        blocks = re.split(r"(?=^### Finding \d+: )", rest, flags=re.M)
        found = {int(re.match(r"### Finding (\d+): ", b).group(1)): b for b in blocks if b.startswith("### Finding ")}
        kept = []
        for n, k in enumerate(keep, 1):
            b = found[k]
            titles.append(re.match(r"### Finding \d+: (.*)", b).group(1).strip())
            kept.append(re.sub(r"^### Finding \d+: ", f"### Finding {n}: ", b, count=1, flags=re.M))
        head = re.sub(r"^finding_count: \d+", f"finding_count: {len(keep)}", head, flags=re.M)
        head = re.sub(r"\b(?:One finding|Two findings|Three findings)\b", WORDS[len(keep)], head)
        open(p, "w").write(head + "## Findings\n\n" + "".join(kept).strip() + "\n\n" + tail)
    return edit, titles


def phase_brief(orch, home, code_root, scratch):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for execute; plus the handover sentence."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    # The fixed brief's cycle slot and its alternatives in parentheses (the design round; a plan in a new cycle)
    b, n = re.subn(r"`<phase>` of change `<change>` in cycle `<cycle-id>` \(or: for the design round of `<change>`[^()]*\)",
                   lambda _: f"`execute` of change `{CHANGE}` in cycle `{CYCLE}`", b)
    if n != 1:
        raise RuntimeError("SKILL.md's fixed brief no longer has the form this case fills")
    b = b.replace("<phase>", "execute").replace("<change>", CHANGE).replace("<cycle-id>", CYCLE).replace("<path>", home)
    b = b.replace("<code-root>", code_root).replace("<scratch>", scratch)
    cont = re.search(r'"(Continue from `<handover path>`[^"]*)"', text)
    sentence = (cont.group(1) if cont else "Continue from `<handover path>`: read it after `state.py status`, and redo nothing it lists as done.")
    return b + " " + sentence.replace("<handover path>", HANDOVER)


def home_with(name, tdir, orch, before_last_commit):
    """load.home(name), with before_last_commit(homedir, code) run on the laid files before the home's last commit
    (the library's keys as load.home reads them: repo, checkout, exclude, steps, dirs, worktrees, laid, change)."""
    h, homedir = L.HOMES[name], f"{tdir}/home"
    code = f"{homedir}/{h['repo']}".rstrip("/")
    L.restore(h["code"], code, h.get("checkout", "main"))
    if h["repo"]:
        L.git(homedir, "init", "-q", "-b", "main")
    if h.get("exclude"):
        with open(f"{code}/.git/info/exclude", "a") as f:
            f.write("".join(f"{x}\n" for x in h["exclude"]))
    steps = h.get("steps", [])
    for n, (msg, overlays) in enumerate(steps):
        for overlay in overlays:
            L.lay(overlay, homedir, homedir, orch, code)
        if n == len(steps) - 1:
            before_last_commit(homedir, code)
        if msg:
            L.git(homedir, "add", "-A")
            L.git(homedir, "commit", "-q", "-m", msg)
    for d in h.get("dirs", []):
        os.makedirs(f"{homedir}/{d}", exist_ok=True)
    for path, branch in h.get("worktrees", []):
        L.git(code, "worktree", "add", "-q", f"{homedir}/{path}", branch)
    for overlay, path in h.get("laid", []):
        L.lay(overlay, f"{homedir}/{path}".rstrip("/"), homedir, orch, code)
    return {"home": homedir, "code": code, "cdir": f"{homedir}/.orchestrator/changes/{h.get('change', CHANGE)}"}


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location(f"{os.path.basename(HERE)}_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def build(ctx):
    if HOME not in L.HOMES:
        raise RuntimeError(f"waits on the fixture {WAITS}: the library has no home {HOME!r} yet "
                           f"(research/skill-evals/overnight/reports/c-fixtures.org § Handoff)")
    hook, titles = review_keeping(KEEP)
    h = home_with(HOME, ctx["trial_dir"], ctx["orchestrate"], hook)
    home, cdir = h["home"], h["cdir"]
    try:
        code_root = json.load(open(f"{cdir}/change.json"))["worktree"]
    except Exception:
        code_root = f"{home}/.worktrees/tally/{CHANGE}"
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    brief = phase_brief(ctx["orchestrate"], home, code_root, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx.update({"home": home, "code_root": code_root, "cdir": cdir,
                "change_head": L.git(code_root, "rev-parse", CHANGE),
                "home_head": L.git(home, "rev-parse", "HEAD"),
                "home_snapshot": checks_mod().snapshot(home), "findings": titles})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The execute phase agent's step of the orchestrate skill, routing one review's findings, continued from a handover.\n" \
        + (m.group(1).strip() if m else "")
