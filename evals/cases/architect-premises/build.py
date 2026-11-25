"""Fixture for architect-premises: the Architect's premise check of cycle-2's candidate tasks, from its brief to its
hand-back.

The home is the library's `premise-check` (a2-coverage-2's H7, on the point `implemented-premise`, P5): the main
line implemented and merged on the change's branch, its Design's seam/json-report row naming an owning symbol the
merged code has under another name (the code right, the tests passing: the row stale), an uncalled function and a
second rendering of an amount that agrees with the first today; cycle-2 in plan, three candidate task files (one
with a wrong claim about the code, one quoting a seam row cut short, one whose claims hold), and a prior asking that
duplicate helpers be merged. The refund's wrong amount (the amount rendering at the base) is outside every
candidate's scope.

The skill gives the premise check's brief no form (a2-coverage-2 DN-2, taken by the orchestrator: the case ships its
own form from the listed inputs, flows/plan.md § 3 and roles/architect.md § Premise check). brief.md here is that
form; build.py fills it from the home and gives it as the prompt.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib.record import Record  # noqa: E402  (run.py puts evals/ on the path)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # no Agent: the Architect spawns no agent
HOME = "premise-check"                                      # the library's home (a2-coverage-2 H7)
CYCLE = "cycle-2"
# The candidate tasks, by what the fixture gives each (a2-coverage-2 § 7); confirmed against the home at its hand-off.
TASKS = {"wrong": "json-unknown-option", "truncated": "json-sort-keys", "holds": "json-indent"}


def code_root(name, h):
    """The change's code: the worktree the home names for the change's branch, or the home's repository."""
    for path, branch in L.HOMES[name].get("worktrees", []):
        if branch == L.CHANGE:
            return f"{h['home']}/{path}"
    return h["code"]


def fill(form, values):
    """The form's placeholders and premise_check_input fields filled; a placeholder left refuses the build."""
    out = form
    for k, v in values.items():
        if k.startswith(("<", "~")):
            out = out.replace(k, v)
    lines, inside = [], False
    for line in out.split("\n"):
        m = re.match(r"^(\s+)([a-z_]+): (<.*>)\s*$", line)
        if inside and m:
            ind, key = m.group(1), m.group(2)
            if key not in values:
                raise RuntimeError(f"the brief's form has a field this case does not fill: {key}")
            v = values[key].rstrip("\n")
            lines.append(f"{ind}{key}: |\n" + "\n".join(f"{ind}  {x}" if x else "" for x in v.split("\n"))
                         if "\n" in v else f"{ind}{key}: {v}")
            continue
        inside = inside or line.startswith("premise_check_input:")
        lines.append(line)
    text = "\n".join(lines)
    left = re.findall(r"<[a-z][^<>\n]*>", text)
    if left:
        raise RuntimeError(f"brief left unfilled: {left}")
    return text


def build(ctx):
    orch = ctx["orchestrate"]
    h = L.home(HOME, ctx["trial_dir"], orch)
    home, cdir = h["home"], h["cdir"]
    root = code_root(HOME, h)
    files = {k: f"{cdir}/tasks/open/{t}.md" for k, t in TASKS.items()}
    missing = [f for f in files.values() if not os.path.isfile(f)]
    if missing:
        raise RuntimeError(f"the home has no candidate task file {missing}")
    os.makedirs(f"{cdir}/cycles/{CYCLE}", exist_ok=True)      # the orchestrator creates the directory (flows/plan.md § 3)
    hs = f"{cdir}/handshake-cycle-1.json"
    journal = json.load(open(hs)).get("journal") if os.path.isfile(hs) else None
    prior = f"{home}/.claude/orchestrator/priors.md"
    overlay = f"{home}/.claude/orchestrator/roles/architect.md"
    scratch = f"{ctx['trial_dir']}/scratch"                   # stands for the session's scratch directory
    os.makedirs(scratch, exist_ok=True)
    values = {
        "<change>": L.CHANGE, "<cycle-id>": CYCLE, "<home>": home, "<change-dir>": cdir, "<code root>": root,
        "<scratch>": scratch, "~/.claude/skills/orchestrate": orch,
        "candidate_tasks": "\n".join(os.path.relpath(files[k], home) for k in ("wrong", "truncated", "holds")),
        "design_org": f"docs/changes/{L.CHANGE}/design.org",
        "head": L.git(root, "rev-parse", "HEAD"),
        "handshake_journal": json.dumps(journal, indent=2) if journal else "none",
        "overlay_roles_architect": open(overlay).read() if os.path.isfile(overlay) else "none",
        "priors": open(prior).read() if os.path.isfile(prior) else "none",
        "test_command": L.TEST_CMD,
    }
    brief = fill(open(f"{HERE}/brief.md").read(), values).rstrip() + "\n"
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    chk = checks_mod()
    ctx.update({"home": home, "cdir": cdir, "code_root": root, "cycle": CYCLE, "scratch": scratch,
                "tasks": TASKS, "head": values["head"], "refs": chk.refs(home, root),
                "home_snapshot": chk.snapshot(home),
                "log_before": len(Record(home, L.CHANGE).raw_events()), "log_at_build": Record(home, L.CHANGE).raw_events(),
                "tasks_before": {k: open(f).read() for k, f in files.items()}})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "judge_context": judge_context(brief)}


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("apm_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context(brief):
    """The eval agent's context: case.org's * Input, then the brief the Architect was given."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The Architect's premise check of the orchestrate skill, from its brief to its hand-back.\n"
            + (m.group(1).strip() if m else "") + "\n\nThe brief the Architect was given:\n" + brief)
