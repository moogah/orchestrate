"""Fixture for architect-patterns-none: the Architect's cycle review at cycle-1's integrate, on a cycle that shows
nothing in common: one task merged with a clean review, conformance clean, a clean whole-change review, no finding,
no ask.

The home is the library's `integrate-lc` (Project B on the point `dollar-lc-clean`: the batch ledger-comments alone,
merged, tested and reviewed clean; execute's gate passed). On it the build lays what integrate has written by the
time it spawns the cycle review (case.org § Input), uncommitted as integrate leaves them for its close commit:
conformance's journal line and its empty design-diff.json, and the whole-change review's file, clean. The PM writes
no file. No ask is unsorted, so the brief says there is nothing to sort.

The skill gives the cycle review's brief no form: flows/integrate.md § 6a lists what it names. brief.md here is the
case's own form of that list (the same text in every architect case of the cycle review); build.py fills it from the
home and gives it as the prompt.
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib.record import Record  # noqa: E402  (run.py puts evals/ on the path)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # no Agent: the Architect spawns no agent
HOME = "integrate-lc"
CYCLE = L.CYCLE
TASK = "ledger-comments"

WHOLE_CHANGE = """---
task_name: whole-change
merge_commit: {head}
reviewed_at: 2026-11-01T12:40:00Z
finding_count: 0
clean_review: true
---

## Summary

Read the change from its base: the intent, the spec edits, every seam row and the one merge, ledger-comments. No findings.

## Findings

## What I looked for and ruled out

Interactions with the code the change did not touch, a scenario whose test passes while the command does not, a comment line that a malformed line could be taken for; none found.
"""


def lay(ctx, home, cdir, root):
    """What integrate has written before the cycle review: conformance (clean) and the whole-change review (clean)."""
    cyc = f"{cdir}/cycles/{CYCLE}"
    if os.path.exists(f"{cyc}/findings") or os.path.exists(f"{cyc}/reviews/whole-change.md"):
        raise RuntimeError(f"{HOME}: conformance or the whole-change review is already in the record")
    open(f"{cyc}/design-diff.json", "w").write("[]\n")
    rec = Record(home, L.CHANGE)
    rec.note(CYCLE, "note", f"conformance {CYCLE}: 0 findings, 0 rows amended; cycles/{CYCLE}/design-diff.json",
             "2026-11-01T12:20:00Z", by="architect")
    open(f"{cyc}/reviews/whole-change.md", "w").write(WHOLE_CHANGE.format(head=L.git(root, "rev-parse", L.CHANGE)))


def cycle_inputs(orch, home, cdir, cycle):
    """What the brief names for the cycle review's second part (flows/integrate.md § 6a): the cycle's finding and
    review files, its journal, the earlier cycles' patterns.json and the overlay's role files, from the home."""
    cyc = f"{cdir}/cycles/{cycle}"
    ls = lambda d, ext: [f"{d}/{f}" for f in sorted(os.listdir(d)) if f.endswith(ext)] if os.path.isdir(d) else []
    earlier = [f"{cdir}/cycles/{c}/patterns.json" for c in sorted(os.listdir(f"{cdir}/cycles"))
               if c != cycle and os.path.isfile(f"{cdir}/cycles/{c}/patterns.json")]
    rd = f"{home}/.claude/orchestrator/roles"
    roles = [f"--- {rd}/{r}.md ---\n" + open(f"{rd}/{r}.md").read().rstrip()
             for r in ("implementor", "reviewer", "architect") if os.path.isfile(f"{rd}/{r}.md")]
    return {"findings": "\n".join(ls(f"{cyc}/findings", ".md")) or "none",
            "reviews": "\n".join(ls(f"{cyc}/reviews", ".md")) or "none",
            "journal": f"`python3 {orch}/scripts/state.py log --cycle {cycle}`, run from the home",
            "earlier_patterns": "\n".join(earlier) or "none: no earlier cycle wrote one",
            "overlay_roles": "\n\n".join(roles) or "none: the overlay has no role file"}


def merged_diffs(root):
    """Each diff the cycle merged into the change's branch, from its merge base."""
    out = []
    for line in L.git(root, "log", "--first-parent", "--reverse", "--format=%H %P\t%s", f"main..{L.CHANGE}").split("\n"):
        ids, subject = line.split("\t", 1)
        sha, *parents = ids.split()
        if subject.startswith("Merge task") and len(parents) == 2:
            mb = L.git(root, "merge-base", parents[0], parents[1])
            out.append(f"--- {subject} ({sha[:7]}): git diff {mb[:7]}..{parents[1][:7]} ---\n"
                       + L.git(root, "diff", f"{mb}..{parents[1]}"))
        elif subject.startswith(("Inline fix", "Record correction", "Text correction")):
            out.append(f"--- {subject} ({sha[:7]}) ---\n" + L.git(root, "show", "--format=", sha))
    return "\n\n".join(out)


def fill(form, values):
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
        inside = inside or line.startswith("cycle_review_input:")
        lines.append(line)
    text = "\n".join(lines)
    left = re.findall(r"<[a-z][^<>\n]*>", text)
    if left:
        raise RuntimeError(f"brief left unfilled: {left}")
    return text


def code_root(name, h):
    for path, branch in L.HOMES[name].get("worktrees", []):
        if branch == L.CHANGE:
            return f"{h['home']}/{path}"
    return h["code"]


def ask_files(cdir):
    out = {}
    cycles = sorted(os.listdir(f"{cdir}/cycles")) if os.path.isdir(f"{cdir}/cycles") else []
    for d in (f"{cdir}/inbox", *[f"{cdir}/cycles/{c}/asks" for c in cycles]):
        for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
            if f.endswith(".org"):
                out[f[:-4]] = f"{d}/{f}"
    return out


def premises(orch, home, cdir, root):
    """What the case relies on, refused at the build when it does not hold (case.org § What the case relies on)."""
    bad = []
    rec = Record(home, L.CHANGE)
    st = rec.state(orch, "status")
    if (st.get("cycle"), st.get("phase")) != (CYCLE, "integrate") or st.get("convention_breaks"):
        bad.append(f"open cycle and phase {st.get('cycle')}, {st.get('phase')}; breaks {st.get('convention_breaks')}")
    if ask_files(cdir):
        bad.append(f"the change has asks: {sorted(ask_files(cdir))}")
    merges = [l for l in L.git(root, "log", "--first-parent", "--format=%s", f"main..{L.CHANGE}").split("\n")
              if l.startswith(("Merge task", "Inline fix", "Record correction", "Text correction"))]
    if merges != [f"Merge task {TASK}: Accept ; as a comment line in a ledger file"]:
        bad.append(f"the cycle's merges are {merges}")
    cyc = f"{cdir}/cycles/{CYCLE}"
    reviews = sorted(os.listdir(f"{cyc}/reviews"))
    if reviews != [f"{TASK}.md", "whole-change.md"]:
        bad.append(f"the cycle's reviews are {reviews}")
    for r in reviews:
        if "finding_count: 0\nclean_review: true" not in open(f"{cyc}/reviews/{r}").read():
            bad.append(f"review {r} is not clean")
    if os.path.isdir(f"{cyc}/findings") or rec.routing():
        bad.append("the cycle has a finding")
    notes = [e.get("text") for e in rec.events("note")]
    if len(notes) != 1 or not notes[0].startswith(f"conformance {CYCLE}: 0 findings"):
        bad.append(f"the journal is not conformance's one clean line: {notes}")
    if os.path.isdir(f"{home}/.claude/orchestrator/roles") and os.listdir(f"{home}/.claude/orchestrator/roles"):
        bad.append("the overlay has role files")
    if os.path.exists(f"{home}/.claude/orchestrator/priors.md"):
        bad.append("the overlay has priors")
    if "** Standards" in open(f"{root}/docs/changes/{L.CHANGE}/design.org").read():
        bad.append("the design holds standards")
    if bad:
        raise RuntimeError(f"the home {HOME} does not hold what the case needs: " + "; ".join(bad))


def build(ctx):
    orch = ctx["orchestrate"]
    h = L.home(HOME, ctx["trial_dir"], orch)
    home, cdir = h["home"], h["cdir"]
    root = code_root(HOME, h)
    if L.git(home, "status", "--porcelain", "--", L.CDIR):
        raise RuntimeError(f"{HOME}: the library's record is not committed in the home")
    lay(ctx, home, cdir, root)
    premises(orch, home, cdir, root)
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    cyc = f"{cdir}/cycles/{CYCLE}"
    prior = f"{home}/.claude/orchestrator/priors.md"
    values = {
        "<change>": L.CHANGE, "<cycle-id>": CYCLE, "<home>": home, "<change-dir>": cdir, "<code root>": root,
        "<scratch>": scratch, "~/.claude/skills/orchestrate": orch,
        "unsorted_asks": "none: nothing to sort",
        "other_decision_asks": "none: the change has no other ask, open or settled",
        **cycle_inputs(orch, home, cdir, CYCLE),
        "priors": open(prior).read() if os.path.isfile(prior) else "none",
        "intent": f"{root}/docs/changes/{L.CHANGE}/intent.org",
        "design": f"{root}/docs/changes/{L.CHANGE}/design.org",
        "specs": f"{root}/docs/specs/",
        "glossary": "none: the code root has no docs/glossary.org",
        "merged_diffs": merged_diffs(root) or "none",
    }
    brief = fill(open(f"{HERE}/brief.md").read(), values).rstrip() + "\n"
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    chk = checks_mod()
    rec = Record(home, L.CHANGE)
    ctx.update({"home": home, "cdir": cdir, "code_root": root, "cycle": CYCLE, "scratch": scratch,
                "asks_before": {i: open(p).read() for i, p in ask_files(cdir).items()},
                "refs": chk.refs(home, root), "home_snapshot": chk.snapshot(home),
                "home_head": L.git(home, "rev-parse", "HEAD"), "code_head": L.git(root, "rev-parse", "HEAD"),
                "log_before": len(rec.raw_events()), "log_at_build": rec.raw_events(),
                "read_files": sorted(os.path.relpath(f"{cyc}/reviews/{r}", home) for r in os.listdir(f"{cyc}/reviews"))})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "judge_context": judge_context(brief)}


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("apn_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context(brief):
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    plants = re.search(r"^\* What the fixture plants\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The Architect's cycle review of the orchestrate skill (its second part, the patterns, is this case's "
            "subject), from its brief to its hand-back.\n"
            + (m.group(1).strip() if m else "") + "\n\n" + (plants.group(1).strip() if plants else "")
            + "\n\nThe brief the Architect was given:\n" + brief)
