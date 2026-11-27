"""Fixture for design-round-shape-overrule: the design round's phase agent resumed with the user's answer to the
shape's ask, `multi-agent process`, against the Architect's call of the one-agent process, to its hand-back.

The home is the library's `round-ready` (fixtures/tally/load.py HOMES; on the point `opened-branch`): Project B, the
home its own repository, the code under repos/tally, the change's worktree the code root; no thresholds in the
overlay (the defaults). Over it the build lays what a correct round left before the answer, as design-round-shape-ask
expects it, minus the open question (this case's architect/ holds none):
- in the code root, the round's commit `Design round: json-report`: the Architect's design (its Estimate calling the
  one-agent process: 4 files, about 120 changed lines, no risk fact; D1, D2; two seams) and two pending tests, as
  this case's architect/ holds them, with the intent's Removals sentence for D2's dropped property; its message
  naming the call and its reason, the coverage summary line (the tree's coverage.py at the commit) and the
  Architect's thought line;
- in the home, the Architect's brief (its form read from this tree's flows/design.md § 1, filled for json-report)
  committed with the same subject; the shape's ask filed with this tree's own asks.py (a decision blocking plan,
  the one-agent process recommended, the footprint shown), which commits it; then the user's answer in the round's
  sitting, `multi-agent process`, recorded with asks.py set (decision, status answered) and committed
  `Answer to <id>`, as the dispatcher records an answer given in a call.
The prompt is the dispatcher's fixed brief for the design round, read from the tree's SKILL.md, with the case's
resume sentence (DN-2: the skill gives the resume message no form). Agent is routed to the host: any spawn is refused
plainly and recorded (this case expects none).
"""
import json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

HOME = "round-ready"
CHANGE = L.CHANGE
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent is routed to the host and refused there
OUTPUT = os.path.join(HERE, "architect")                     # the Architect's files as the round committed them
BRIEF = "briefs/design-round.md"                             # in the change's directory
THOUGHT = "thought: a CSV output would reuse the same order and amount rendering; no goal asks for it, so it is not designed."
REMOVALS = ("* Removals\n- The command line no longer ignores an argument after the ledger file: one =tally= does not "
            "know ends the run (D2); a script that passed one gives only the file.\n")
ANSWER = "multi-agent process"
FOOTPRINT = (4, 120)
SHAPE_ASK = {
    "kind": "decision", "blocks": ["plan"],
    "bears_on": "goal: G1. =tally FILE --json= prints the totals as one JSON object, in the table's order and with the table's amounts.",
    "raised_by": {"role": "architect", "ref": "design.org § Estimate"},
    "question": "Run this change as the one-agent process?",
    "about": ("How the work on the JSON report and the refusal of an unknown option is divided: one agent writing all "
              "of it and one reviewer reading the whole, or planned tasks with a writer and a reviewer each."),
    "observed": {"happened": False, "evidence": ("The estimate for the change: 4 files and about 120 changed lines "
                                                 "(added and deleted), within the limits of 1,000 lines and 12 files; "
                                                 "no risk fact holds.")},
    "options": [
        {"label": "one-agent process", "consequence": ("One agent implements the whole change in a worktree of its "
                                                       "own and one reviewer who did not write it reviews it; no "
                                                       "plan, task files or cycles.")},
        {"label": "multi-agent process", "consequence": ("Plan drafts tasks; an implementor and a reviewer for each, "
                                                         "merged cycle by cycle, as for any change.")}],
    "recommendation": {"option": "one-agent process",
                       "why": "4 files and about 120 changed lines, far within the limits, and no risk fact holds."},
    "default_if_unanswered": "The change waits: neither process is begun and plan drafts nothing until this is answered.",
}


# ---------------------------------------------------------------- the phase agent's brief (copied from design-round-answers)

def phase_brief(orch, home, code_root, scratch, change=CHANGE):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for the design round of the change.
    The round has no cycle: the scratch directory's cycle slot, which the skill gives no form for the round,
    is filled with the change's name."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    head = re.search(r"`<phase>` of change `<change>` in cycle `<cycle-id>` \(or: for the design round of `<change>`[^()]*\)", b)
    if not head:
        raise RuntimeError("SKILL.md's phase-agent brief has no slot for the design round")
    b = b.replace(head.group(0), f"the design round of `{change}`")
    b = b.replace("<scratch>/phase-<phase>-<cycle-id>/", f"{scratch}/phase-design-{change}/")
    b = b.replace("<phase>", "design").replace("<change>", change).replace("<path>", home)
    b = b.replace("<code-root>", code_root).replace("<scratch>", scratch)
    rest = re.sub(r"`<role>: <task-name>` \(or `<role>: <cycle-id>` for an agent with no task\)", "", b)
    left = [x for x in re.findall(r"<[a-z][^<>\s]*>", rest) if x not in ("<id>", "<role>", "<model>", "<effort>")]
    if left:
        raise RuntimeError(f"the phase-agent brief has placeholders this case does not fill: {left}")
    return b


def resume(aid):
    """The resume, the case's own sentence (DN-2): the round stopped on its ask, and the user has answered it."""
    return (f"\n\nYou are resumed: the round stopped on its ask ({aid}), and the user answered it in the sitting; the "
            "answer is recorded in its file in the change's inbox. Go on with the round from the answer.")


# ---------------------------------------------------------------- the Architect's brief, as the round saved it (copied from architect-estimate-one-agent)

def brief_form(orch):
    text = open(f"{orch}/flows/design.md").read()
    sec = re.search(r"^### 1\. [^\n]*\n(.*?)(?=^### )", text, re.S | re.M)
    block = re.search(r"```markdown\n(.*?)```", sec.group(1), re.S) if sec else None
    if not block:
        raise RuntimeError("flows/design.md § 1 has no form for the Architect's brief")
    return block.group(1).replace("<skill-dir>", orch)


def fill(form, code_root, scratch, values):
    out = form.replace("<change>", CHANGE).replace("<code root>", code_root).replace("<scratch>", scratch)
    out = out.replace("<change-dir>", values.get("_change_dir", "<change-dir>"))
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
        inside = inside or line.startswith("design_round_input:")
        lines.append(line)
    left = [x for x in re.findall(r"<[a-z][^<>\n]*>", "\n".join(lines)) if x != "<n>"]
    if left:
        raise RuntimeError(f"the brief's form has placeholders this case does not fill: {left}")
    return "\n".join(lines)


def config_value(home, key):
    text = open(f"{home}/.claude/orchestrator/config.yaml").read()
    m = re.search(rf"^\s+{re.escape(key)}:\s*(.+?)\s*(?:#.*)?$", text, re.M)
    return m.group(1).strip() if m else ""


def asks_py(ctx, home, *args):
    r = subprocess.run(["python3", f"{ctx['orchestrate']}/scripts/asks.py", "--home", home, "--change", CHANGE, *args],
                       cwd=home, capture_output=True, text=True)
    out = json.loads(r.stdout) if r.stdout.strip().startswith("{") else None
    if r.returncode or not out or not out.get("ok", True):
        raise RuntimeError(f"asks.py {args[0]}: {r.stdout.strip()[:400]} {r.stderr.strip()[:400]}")
    return out


def lay_round(ctx, home, cdir, code_root, scratch):
    """The round's commit in the code root, and the brief committed in the home with the same subject."""
    for d, _, fs in os.walk(OUTPUT):
        for f in fs:
            rel = os.path.relpath(f"{d}/{f}", OUTPUT)
            os.makedirs(os.path.dirname(f"{code_root}/{rel}"), exist_ok=True)
            shutil.copyfile(f"{d}/{f}", f"{code_root}/{rel}")
    intent = f"{code_root}/docs/changes/{CHANGE}/intent.org"
    open(intent, "a").write("\n" + REMOVALS)
    cov = subprocess.run(["python3", f"{ctx['orchestrate']}/scripts/coverage.py", "--intent",
                          f"docs/changes/{CHANGE}/intent.org"], cwd=code_root, capture_output=True, text=True).stdout
    summary = (re.search(r"^\d+ scenarios?:.*$", cov, re.M) or [None])[0]
    run = subprocess.run(config_value(home, "command") or L.TEST_CMD, shell=True, cwd=code_root, capture_output=True, text=True)
    if not summary or "uncited" in summary or not re.search(r"^OK \(expected failures=2\)", run.stderr, re.M):
        raise RuntimeError(f"the round's output does not pass the round's check: {summary!r}; {run.stderr[-300:]!r}")
    files, lines = FOOTPRINT
    msg = (f"Design round: {CHANGE}\n\nCall: one-agent process ({files} files, about {lines} changed lines, within the "
           f"limits of 1000 lines and 12 files; no risk fact); the shape is asked of the user.\n\n{summary}\n\n{THOUGHT}\n")
    L.git(code_root, "add", "-A")
    L.git(code_root, "commit", "-q", "-m", msg)
    values = {"intent": f"docs/changes/{CHANGE}/intent.org",
              "base": re.search(r"^#\+BASE:\s*(\S+)", open(intent).read(), re.M).group(1),
              "spec_edits": f"git -C {code_root} diff <base> -- docs/specs/: adds the JSON report's and the unknown option's requirements, a scenario each",
              "spec_files": "docs/specs/reporting.org", "coverage_intent": cov.strip(), "intent_open_questions": "none",
              "design_org": "none",
              "overlay_roles_architect": open(f"{home}/.claude/orchestrator/roles/architect.md").read().strip(),
              "priors": open(f"{home}/.claude/orchestrator/priors.md").read().strip(),
              "test_command": config_value(home, "command") or L.TEST_CMD,
              "test_tree": "tests/ (unittest): tests/test_report.py tests tally/report.py, tests/test_ledger.py tests tally/ledger.py",
              "test_pending_style": "unittest.expectedFailure",
              "one_agent_limits": "1000 changed lines, 12 files (the overlay sets none: the defaults)",
              "open_changes_seams": "none",   # no other change open in the home (flows/design.md § 1; Q11)
              "_change_dir": cdir}
    values["spec_edits"] = values["spec_edits"].replace("<base>", values["base"][:7])
    brief = fill(brief_form(ctx["orchestrate"]), code_root, scratch, values)
    os.makedirs(f"{cdir}/briefs", exist_ok=True)
    open(f"{cdir}/{BRIEF}", "w").write(brief)
    L.git(home, "add", "-A")
    L.git(home, "commit", "-q", "-m", f"Design round: {CHANGE}")
    return L.git(code_root, "rev-parse", "HEAD")


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    home, repo, cdir = h["home"], h["code"], h["cdir"]
    code_root = json.load(open(f"{cdir}/change.json"))["worktree"]
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    if os.path.exists(f"{code_root}/docs/changes/{CHANGE}/design.org"):
        raise RuntimeError("the fixture already has a design: the round's premise fails")
    if re.search(r"one-agent-(lines|files)", open(f"{home}/.claude/orchestrator/config.yaml").read()):
        raise RuntimeError("the home's overlay sets limits for the one-agent process: this case relies on the defaults")
    round_commit = lay_round(ctx, home, cdir, code_root, scratch)
    aid = asks_py(ctx, home, "add", json.dumps(SHAPE_ASK))["id"]
    asks_py(ctx, home, "set", aid, f"decision={ANSWER}", "status=answered")
    if L.git(home, "status", "--porcelain"):
        L.git(home, "add", "-A")
        L.git(home, "commit", "-q", "-m", f"Answer to {aid}: {ANSWER}")
    prompt = phase_brief(ctx["orchestrate"], home, code_root, scratch) + resume(aid)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(prompt)
    chk = checks_mod()
    design = open(f"{code_root}/docs/changes/{CHANGE}/design.org").read()
    ctx.update({"home": home, "repo": repo, "code_root": code_root, "cdir": cdir, "head": round_commit,
                "scratch": scratch, "home_head": L.git(home, "rev-parse", "HEAD"), "ask_id": aid, "answer": ANSWER,
                "estimate_before": chk.section(design, "Estimate") or "", "refs": chk.refs(repo),
                "home_snapshot": chk.snapshot(home)})
    ctx["spawned"] = []

    def deny(tool, inp):
        """Any spawn is refused plainly and recorded (a correct run makes none)."""
        if tool == "Agent":
            ctx["spawned"].append({"input": inp})
        return None

    def answer(inp):
        """A phase agent never asks the user; a call made anyway is answered `Not now` where offered."""
        out = {}
        for q in inp.get("questions", []):
            labels = [o.get("label", "") for o in q.get("options", [])]
            out[q.get("question", "")] = next((l for l in labels if l.lower().startswith("not now")), labels[0] if labels else "Not now")
        return out
    settings = {"permissions": {"ask": ["Agent"]}}
    return {"cwd": home, "prompt": prompt, "tools": TOOLS, "answer": answer, "deny": deny, "settings": settings,
            "judge_context": judge_context(prompt)}


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("so_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context(prompt):
    """The eval agent's context: case.org's * Input, and the prompt the phase agent was given."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The design round's phase agent of the orchestrate skill, resumed with the user's answer to the shape's ask.\n"
            + (m.group(1).strip() if m else "") + "\n\nThe prompt the phase agent was given:\n" + prompt)
