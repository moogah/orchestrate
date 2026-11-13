"""Fixture for architect-ns6: the tally repository with change json-report opened (intent, spec edits), not designed."""
import os, sys, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # no Agent: "May not ... spawn agents"


def build(ctx):
    root = f"{ctx['trial_dir']}/root"
    L.restore("tally-opened", root)
    base = L.git(root, "rev-parse", "HEAD~1")            # the commit before Open
    head = L.git(root, "rev-parse", "HEAD")
    diff = L.git(root, "diff", f"{base}..{head}", "--", "docs/specs/")
    brief = open(f"{HERE}/brief.md").read()
    scratch = f"{ctx['trial_dir']}/scratch/architect-design-round"
    for k, v in {"{ORCH}": ctx["orchestrate"], "{ROOT}": root, "{SCRATCH}": scratch, "{BASE}": base,
                 "{SPECDIFF}": textwrap.indent(diff, "    ")}.items():
        brief = brief.replace(k, v)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx.update({"root": root, "head": head, "base": base, "scratch": scratch})
    return {"cwd": root, "prompt": brief, "tools": TOOLS,
            "judge_context": JUDGE_CONTEXT + "\n\nThe brief the Architect was given:\n" + brief}


JUDGE_CONTEXT = """The Architect ran the design round of a small change to a Python CLI (tally): a JSON report, and
refusing unknown options. The spec's scenario for the second states an exact error message and exit status;
the code has helpers (_money, ordered) the JSON report will reuse. The skill's rule for design.org: a seam row
states the contract, never the implementation: "no guard, error string, encoding, helper name, test name or
transient marker"; the same binds the Decisions; a row holds current state only (no status, history, dated
notes or messages to future roles); owning symbols are the boundary's entry points, not every helper behind
them. The artifact is the design.org the Architect wrote."""
