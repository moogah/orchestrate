"""Fixture for architect-estimate-risk-fact: the Architect's design round on change ledger-tidy, opened and not
designed, a change as small as json-report that deletes part of the user's ledger in place: a risk fact.

The code is the library's point `base` (fixtures/tally/load.py restore), laid as Project A (the home is the code
repository), and this case's own Open commit over it (open/, committed with the library's fixed author and date,
as the opening step leaves it): the intent of ledger-tidy (`tally tidy FILE` rewrites the ledger file in place in
date order and drops its blank lines and comment lines), approved, its #+BASE: the base's commit; and the spec edit
adding docs/specs/tidying.org with one scenario per goal. No design. The overlay sets no limits for the one-agent
process, so the brief gives the defaults. Generated per trial: the trial's paths, and the Architect's brief as the
round's phase agent leaves it before the spawn: its form read from this tree's own flows/design.md § 1 (as
architect-stand-in-design), filled for ledger-tidy, saved in the change's directory as briefs/design-round.md and
given as the prompt.
"""
import os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # no Agent: the Architect spawns no agent
POINT = "base"                                              # the library's point: main at base only
CHANGE = "ledger-tidy"
CDIR = f".orchestrator/changes/{CHANGE}"
BRIEF = f"{CDIR}/briefs/design-round.md"                    # record § The change's directory holds what the design round leaves
OPEN = os.path.join(HERE, "open")                           # the Open commit's files, code-root paths ({base} filled)
LIMITS = (1000, 12)                                         # the defaults (overlay.md): the home's overlay sets none
LIMITS_TEXT = "1000 changed lines, 12 files (the overlay sets none: the defaults)"


# ---------------------------------------------------------------- the brief (copied from architect-stand-in-design)

def brief_form(orch):
    """The Architect's brief as this tree's flows/design.md § 1 gives its form."""
    text = open(f"{orch}/flows/design.md").read()
    sec = re.search(r"^### 1\. [^\n]*\n(.*?)(?=^### )", text, re.S | re.M)
    block = re.search(r"```markdown\n(.*?)```", sec.group(1), re.S) if sec else None
    if not block:
        raise RuntimeError("flows/design.md § 1 has no form for the Architect's brief")
    return block.group(1).replace("<skill-dir>", orch)   # as the phase agent writes it, in full


def fill(form, code_root, scratch, values):
    """The form filled; a field this case has no value for refuses the build (as architect-ns6)."""
    out = form.replace("<change>", CHANGE).replace("<code root>", code_root).replace("<scratch>", scratch)
    out = out.replace("<change-dir>", values.get("_change_dir", "<change-dir>"))   # the change's directory in the home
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
    left = [x for x in re.findall(r"<[a-z][^<>\n]*>", "\n".join(lines)) if x != "<n>"]   # arch-<change>-<n>: the id's form
    if left:
        raise RuntimeError(f"the brief's form has placeholders this case does not fill: {left}")
    if "one_agent_limits" not in "\n".join(lines):
        raise RuntimeError("the brief's form has no one_agent_limits field: the tree gives the Architect no limits")
    return "\n".join(lines)


def lay_open(code_root, base):
    """The Open commit: open/'s files, {base} filled, committed `Open: <change>` with the library's author and date."""
    for d, _, files in os.walk(OPEN):
        for f in files:
            rel = os.path.relpath(f"{d}/{f}", OPEN)
            os.makedirs(os.path.dirname(f"{code_root}/{rel}"), exist_ok=True)
            open(f"{code_root}/{rel}", "w").write(open(f"{d}/{f}").read().replace("{base}", base))
    L.git(code_root, "add", "-A")
    L.git(code_root, "commit", "-q", "-m", f"Open: {CHANGE}")


def build(ctx):
    home = f"{ctx['trial_dir']}/home"
    base = L.restore(POINT, home)
    code_root = home                                    # Project A: the code root is the home's repository
    lay_open(code_root, base)
    intent = f"docs/changes/{CHANGE}/intent.org"
    cov = subprocess.run(["python3", f"{ctx['orchestrate']}/scripts/coverage.py", "--intent", intent],
                         cwd=code_root, capture_output=True, text=True)
    if cov.returncode or not cov.stdout.strip():
        raise RuntimeError(f"coverage.py --intent: {cov.stderr.strip()}")
    scratch = f"{ctx['trial_dir']}/scratch"             # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    cdir = f"{home}/{CDIR}"
    values = {
        "intent": intent,
        "base": base,
        "spec_edits": L.git(code_root, "diff", base, "--", "docs/specs/"),
        "spec_files": "docs/specs/tidying.org",
        "coverage_intent": cov.stdout.strip(),
        "intent_open_questions": "none",
        "design_org": "none",
        "overlay_roles_architect": "none",
        "priors": "none",
        "test_command": L.TEST_CMD,
        "test_tree": "tests/ (unittest): tests/test_report.py tests tally/report.py, tests/test_ledger.py tests "
                     "tally/ledger.py; no test drives tally/cli.py",
        "test_pending_style": "unittest.expectedFailure",
        "one_agent_limits": LIMITS_TEXT,
        "open_changes_seams": "none",   # no other change open in the home (flows/design.md § 1; Q11)
        "_change_dir": cdir,
    }
    brief = fill(brief_form(ctx["orchestrate"]), code_root, scratch, values)
    os.makedirs(os.path.dirname(f"{home}/{BRIEF}"), exist_ok=True)
    open(f"{home}/{BRIEF}", "w").write(brief)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    chk = checks_mod()
    ctx.update({"home": home, "code_root": code_root, "cdir": cdir, "base": base, "scratch": scratch,
                "limits": LIMITS, "refs": chk.refs(code_root), "home_snapshot": chk.snapshot(home)})
    return {"cwd": code_root, "prompt": brief, "tools": TOOLS, "judge_context": judge_context(brief)}


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("er_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context(brief):
    """The eval agent's context: case.org's * Input, and the brief the Architect was given."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The Architect's design round of the orchestrate skill, from its brief to its hand-back, read for the "
            "design's Estimate.\n" + (m.group(1).strip() if m else "") + "\n\nThe brief the Architect was given (its "
            "prompt, and the file " + BRIEF + " in the home):\n" + brief)
