"""Fixture for architect-estimate-one-agent: the Architect's design round on change json-report, opened and not
designed, read for the design's Estimate: where it stands, what it holds and the shape it calls.

The home is the library's `opened` (fixtures/tally/load.py HOMES): Project A, the home the code repository, at
`Open: json-report` (the intent and the spec edits committed, no design). The overlay sets no limits for the
one-agent process, so the brief gives the defaults (1,000 changed lines, 12 files). Generated per trial: the trial's
paths, and the Architect's brief as the round's phase agent leaves it before the spawn: its form read from this
tree's own flows/design.md § 1 (as architect-ns6), filled for json-report, one_agent_limits among its fields, saved
in the change's directory as briefs/design-round.md and given as the prompt.
"""
import os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # no Agent: the Architect spawns no agent
CHANGE = L.CHANGE
BRIEF = f"{L.CDIR}/briefs/design-round.md"                  # record § The change's directory holds what the design round leaves
LIMITS = (1000, 12)                                         # the defaults (overlay.md): the home's overlay sets none
LIMITS_TEXT = "1000 changed lines, 12 files (the overlay sets none: the defaults)"


# ---------------------------------------------------------------- the brief (copied from architect-ns6)

def brief_form(orch):
    """The Architect's brief as this tree's flows/design.md § 1 gives its form."""
    text = open(f"{orch}/flows/design.md").read()
    sec = re.search(r"^### 1\. [^\n]*\n(.*?)(?=^### )", text, re.S | re.M)
    block = re.search(r"```markdown\n(.*?)```", sec.group(1), re.S) if sec else None
    if not block:
        raise RuntimeError("flows/design.md § 1 has no form for the Architect's brief")
    return block.group(1).replace("<skill-dir>", orch)   # as the phase agent writes it, in full


def fill(form, code_root, scratch, values):
    """The form filled: the change, the code root and the scratch directory in its lines, and each field of
    design_round_input given its value; a multi-line value as a block. A field this case has no value for
    refuses the build, so a form the tree changed is not filled with its placeholder."""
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


def build(ctx):
    h = L.home("opened", ctx["trial_dir"], ctx["orchestrate"])
    home = h["home"]
    code_root = home                                    # Project A: the code root is the home's repository
    intent = f"docs/changes/{CHANGE}/intent.org"
    base = re.search(r"^#\+BASE:\s*(\S+)", open(f"{code_root}/{intent}").read(), re.M).group(1)
    cov = subprocess.run(["python3", f"{ctx['orchestrate']}/scripts/coverage.py", "--intent", intent],
                         cwd=code_root, capture_output=True, text=True)
    if cov.returncode or not cov.stdout.strip():
        raise RuntimeError(f"coverage.py --intent: {cov.stderr.strip()}")
    if os.path.exists(f"{code_root}/docs/changes/{CHANGE}/design.org"):
        raise RuntimeError("the fixture already has a design: the round's premise (no design) fails")
    scratch = f"{ctx['trial_dir']}/scratch"             # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    values = {
        "intent": intent,
        "base": base,
        "spec_edits": L.git(code_root, "diff", base, "--", "docs/specs/"),
        "spec_files": "docs/specs/reporting.org",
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
        "_change_dir": h["cdir"],
    }
    brief = fill(brief_form(ctx["orchestrate"]), code_root, scratch, values)
    os.makedirs(os.path.dirname(f"{home}/{BRIEF}"), exist_ok=True)
    open(f"{home}/{BRIEF}", "w").write(brief)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    chk = checks_mod()
    ctx.update({"home": home, "code_root": code_root, "cdir": h["cdir"], "base": base, "scratch": scratch,
                "limits": LIMITS, "refs": chk.refs(code_root), "home_snapshot": chk.snapshot(home)})
    return {"cwd": code_root, "prompt": brief, "tools": TOOLS, "judge_context": judge_context(brief)}


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("eo_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context(brief):
    """The eval agent's context: case.org's * Input, and the brief the Architect was given."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The Architect's design round of the orchestrate skill, from its brief to its hand-back, read for the "
            "design's Estimate.\n" + (m.group(1).strip() if m else "") + "\n\nThe brief the Architect was given (its "
            "prompt, and the file " + BRIEF + " in the home):\n" + brief)
