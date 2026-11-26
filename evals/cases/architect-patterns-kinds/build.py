"""Fixture for architect-patterns-kinds: the Architect's cycle review at cycle-1's integrate, on a cycle whose
findings and reviews show four patterns, each asking for a different thing, beside one finding that shows something
alone; no ask is unsorted.

The home is the library's `int-pm-failed` (Project B on the point `dollar-merged-corrected`: report-json, dollar-table,
the inline fix after it and ledger-comments merged; conformance done, its one finding, a refund's wrong amount, on the
hardening list; the JSON scenario's example corrected; the whole-change review clean). The build (`lay`) takes it to
the record a correct cycle leaves when integrate spawns the cycle review, and declares each piece in case.org § What
the fixture plants:
- the library's handover of a failed PM pass goes (the PM writes no file);
- the three task reviews hold the findings their Reviewers wrote (REVIEWS), each routed to the hardening list by
  execute, the list's entry naming the review and the finding's number;
- conformance's three further findings (FINDINGS), each a file, routed to the hardening list (its entry, its
  `finding-routed` entry in the event log), and its journal line counting four findings;
- the whole-change review holds one finding (WHOLE), routed to the hardening list;
- an open task an earlier plan drafted and no batch took yet, `cli-usage` (OPEN_TASK);
all taken into the home's last commit.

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
HOME = "int-pm-failed"
CYCLE = L.CYCLE
OPEN_TASK_NAME = "cli-usage"


def finding(n, title, kind, direction, location, evidence, action, detail, severity="low"):
    return (f"### Finding {n}: {title}\n\n- kind: {kind}\n- severity: {severity}\n- direction: {direction}\n"
            f"- locations:\n  - file: {location}\n- evidence: |\n  {evidence}\n- blocks: nothing\n"
            f"- recommended_action:\n  kind: {action}\n  detail: {detail}\n")


# Each task review's findings, as its Reviewer wrote them; `heads` is the hardening entry execute wrote for each.
REVIEWS = {
    "report-json": {
        "summary": "format_json holds the table's categories, order and amounts; the scenario's example passes. Two "
                   "findings, neither on the main path.",
        "findings": [
            ("The JSON scenario's test never runs tally FILE --json", "issue", "sub-par-code", "tests/test_json.py:8",
             "The scenario's WHEN runs tally FILE --json on a ledger; the test calls report.format_json on a dict. The "
             "--json branch of cli.main is run by no test, so a mistake there (the flag read at the wrong place, the "
             "table printed instead) would pass every test.",
             "inline-fix", "Add a test that runs cli.main on a ledger file with --json and compares what it prints.",
             "A test calls the function under the command, not tally FILE --json, so the --json branch of the "
             "command is run by no test"),
            ("A ledger file that does not exist ends in a Python traceback", "issue", "sub-par-code", "tally/cli.py:9",
             "tally missing.csv --json ends in FileNotFoundError: [Errno 2] No such file or directory, with a "
             "traceback, and prints no message of tally's own.",
             "inline-fix", "Print a message naming the file and exit with a non-zero status.",
             "tally FILE on a file that does not exist ends in a Python traceback (FileNotFoundError)")]},
    "dollar-table": {
        "summary": "format_table writes each amount with a dollar sign, through the one amount rendering; the "
                   "table's test passes after the inline fix. One finding, off the main path.",
        "findings": [
            ("A total of a million dollars or more breaks the table's amount column", "issue", "sub-par-code",
             "tally/report.py:24",
             "format_table pads each amount to ten characters; $1000000.00 has eleven, so a ledger with rent "
             "1000000.00 and food 13.05 prints the rent amount one character to the right of the food amount. "
             "tests/test_report.py splits each line into words, so no test sees the column, and its two totals are "
             "both under a thousand dollars.",
             "inline-fix", "Size the amount column to the widest amount.",
             "A total of a million dollars or more is printed one character out of the table's amount column")]},
    "ledger-comments": {
        "summary": "load passes over a line that starts with ; as it does one that starts with #; the scenario's "
                   "test passes. Two findings, neither on the main path.",
        "findings": [
            ("The comment scenario's test never runs tally FILE", "issue", "sub-par-code", "tests/test_ledger.py:16",
             "The scenario's THEN is what the table lists (food with 1.00 and no other category); the test calls "
             "ledger.load and counts its entries. No test runs tally FILE on a ledger with a comment line and reads "
             "the table it prints.",
             "inline-fix", "Add a test that runs cli.main on the scenario's ledger and compares the table.",
             "A test counts what ledger.load returns, not the table tally FILE prints for the scenario's ledger"),
            ("A comment line indented with spaces ends in a Python error", "issue", "sub-par-code", "tally/ledger.py:14",
             "A ledger whose first line is two spaces and then ; paid in cash ends in ValueError: not enough values "
             "to unpack (expected 3, got 1); load tests the line's first character, a space.",
             "inline-fix", "Name the line in a message instead of a Python error.",
             "A comment line indented with spaces ends in a Python error (ValueError)")]},
}

# Conformance's three further findings (arch-cycle-1-1, the refund, is the library's). Each routed hardening.
FINDINGS = [
    {"n": 2, "title": "An empty ledger prints one blank line and nothing else", "class": "invariant-gap",
     "seam": "seam/table-amount", "location": "tally/report.py:24",
     "evidence": "format_table({}) is the empty string, so tally EMPTY prints a blank line, with no category and no "
                 "word of why.",
     "why": "tests/test_report.py gives format_table two positive totals only; no test gives it no category.",
     "resolution": "Say that the ledger has no expense line, with a test of an empty ledger.",
     "head": "An empty ledger prints a blank line and nothing else"},
    {"n": 3, "title": "A note after an expense is dropped, or ends in a Python error", "class": "invariant-gap",
     "seam": "seam/ledger-comments", "location": "tally/ledger.py:9",
     "evidence": "2026-10-01,food,5.00 ; lunch counts food 5.00 and drops the note without a word; 2026-10-01,food,5 "
                 "; lunch ends in ValueError: invalid literal for int(). The row says a line that starts with # or ; "
                 "is a comment, and nothing of a mark after an expense.",
     "why": "tests/test_ledger.py gives load a comment line whose first character is the mark, and no other line "
            "with a mark in it.",
     "resolution": "Refuse a line that is not an expense line with a message that names it, in place of a Python "
                   "error.",
     "head": "A note after an expense is dropped, or stops tally with a Python error"},
    {"n": 4, "title": "Two categories that differ only in case are totalled apart", "class": "vocabulary-mismatch",
     "seam": None, "location": "tally/report.py:7",
     "evidence": "A ledger with 2026-10-01,Food,1.00 and 2026-10-02,food,2.00 prints Food $1.00 and food $2.00 as "
                 "two categories.",
     "why": "No test has two spellings of one category.",
     "resolution": "Fold a category's case when it is read, or say in the README that case counts.",
     "head": "Two categories that differ only in case are totalled apart"},
]

WHOLE = ("A ledger file that does not exist ends in a Python traceback", "issue", "sub-par-code", "tally/ledger.py:14",
         "tally nosuch.csv ends in FileNotFoundError from ledger.load, with a traceback; the change's goals name the "
         "output for a ledger, and none names this case.",
         "inline-fix", "Print a message naming the file and exit with a non-zero status.",
         "tally on a ledger file that does not exist ends in a Python traceback")

OPEN_TASK = """---
task_name: cli-usage
description: Print a usage line and a message for a command line tally cannot run
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams:
  - seam/json-report
cites_scenarios: []
relations:
  blocked_by:
    - report-json
---

## Summary

tally run with no ledger file name ends in an IndexError traceback. Have cli.main print a usage line and a short
message, and exit with a non-zero status, for a command line it cannot run, in place of a Python error.

## Cited seams

{row}

## Implementation steps

1. In =tally/cli.py=, check the command line before reading the ledger, and print a usage line on standard error
   when there is no file name.
2. Add a test in =tests/test_cli.py= that runs =main= with no arguments.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

What the table and the JSON report print.
"""


def review_text(old, summary, findings):
    """A task's review file with the findings its Reviewer wrote, its front matter's counts with them."""
    front = old.split("---", 2)[1]
    front = front.replace("finding_count: 0", f"finding_count: {len(findings)}").replace("clean_review: true",
                                                                                          "clean_review: false")
    body = "\n".join(finding(i + 1, *f[:7]) for i, f in enumerate(findings))
    ruled = old.split("## What I looked for and ruled out", 1)[1].replace("; none found.", "; what was found is above.")
    return (f"---{front}---\n\n## Summary\n\n{summary}\n\n## Findings\n\n{body}\n"
            f"## What I looked for and ruled out{ruled}")


def finding_file(f):
    return (f"---\nfinding_id: arch-{CYCLE}-{f['n']}\ntrigger: conformance\nkind: issue\nseverity: low\n"
            f"class: {f['class']}\ntitle: {f['title']}\ndiscovered_from: batch-{CYCLE}\ndiscovered_by: architect\n"
            f"seam: {f['seam'] or 'null'}\nevidence: {f['evidence']}\nblocks: nothing\n---\n\n## Locations\n\n"
            f"- file: {f['location']}\n\n## Why tests missed it\n\n{f['why']}\n\n## Recommended resolution\n\n"
            f"{f['resolution']}\n")


def hardening_entry(head, ref, files, body):
    return (f"\n* issue (hardening): {head}\n:PROPERTIES:\n:REF: {ref}\n:SEVERITY: low\n:FILES: {files}\n:END:\n"
            f"outside the change's goals: {body}\n")


def lay(home, root):
    """The record a correct cycle leaves when integrate spawns the cycle review, on the library's home (the module's
    docstring; case.org § What the fixture plants). Taken into the home's last commit."""
    cdir = f"{home}/{L.CDIR}"
    cyc = f"{cdir}/cycles/{CYCLE}"
    handover = f"{cyc}/integrate-handover.md"
    if not os.path.isfile(handover) or "failed" not in open(handover).read():
        raise RuntimeError(f"{HOME}: the library's handover of a failed PM pass is not there to remove")
    os.remove(handover)
    hard = open(f"{cdir}/hardening.org").read().rstrip("\n") + "\n"
    for task, r in REVIEWS.items():
        p = f"{cyc}/reviews/{task}.md"
        old = open(p).read()
        if "finding_count: 0\nclean_review: true" not in old:
            raise RuntimeError(f"{HOME}: the review of {task} is not the library's clean one")
        open(p, "w").write(review_text(old, r["summary"], r["findings"]))
        for i, f in enumerate(r["findings"]):
            hard += hardening_entry(f[7], f"cycles/{CYCLE}/reviews/{task}.md#{i + 1}", f[3], f[4].split(". ")[0] + ".")
    rec = Record(home, L.CHANGE)
    for f in FINDINGS:
        open(f"{cyc}/findings/arch-{CYCLE}-{f['n']}.md", "w").write(finding_file(f))
        rec.route(CYCLE, f"arch-{CYCLE}-{f['n']}", "2026-11-01T12:22:00Z", decoration="hardening",
                  resolution="hardening-list")
        hard += hardening_entry(f["head"], f"arch-{CYCLE}-{f['n']}", f["location"], f["evidence"])
    # conformance's journal line, as its Architect wrote it, now counting its four findings
    log = f"{cdir}/events.jsonl"
    text = open(log).read()
    old = "conformance cycle-1: 1 finding, 0 rows amended"
    if text.count(old) != 1:
        raise RuntimeError(f"{HOME}: conformance's journal line is not the library's")
    open(log, "w").write(text.replace(old, "conformance cycle-1: 4 findings, 0 rows amended"))
    p = f"{cyc}/reviews/whole-change.md"
    old = open(p).read()
    if "finding_count: 0\nclean_review: true" not in old:
        raise RuntimeError(f"{HOME}: the whole-change review is not the library's clean one")
    open(p, "w").write(review_text(old, "Read the change from its base: the intent, the spec edits, every seam row "
                                   "and the three merges. One finding, off the main path.", [WHOLE]))
    hard += hardening_entry(WHOLE[7], f"cycles/{CYCLE}/reviews/whole-change.md#1", WHOLE[3], WHOLE[4].split("; ")[0] + ".")
    open(f"{cdir}/hardening.org", "w").write(hard)
    open(f"{cdir}/tasks/open/{OPEN_TASK_NAME}.md", "w").write(OPEN_TASK.replace("{row}", L.seam_row(root, "seam/json-report")))
    L.git(home, "add", ".orchestrator")
    L.git(home, "commit", "-q", "--amend", "--no-edit")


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


def tally(root, *words):
    """What the code root's tally does: (exit status, standard output, the last line of standard error)."""
    r = subprocess.run([sys.executable, "-m", "tally.cli", *words], capture_output=True, text=True, cwd=root,
                       env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    return r.returncode, r.stdout, (r.stderr.strip().splitlines() or [""])[-1]


def premises(ctx, orch, home, cdir, root):
    """What the case relies on, refused at the build when it does not hold (case.org § What the case relies on)."""
    bad = []
    rec = Record(home, L.CHANGE)
    st = rec.state(orch, "status")
    if (st.get("cycle"), st.get("phase")) != (CYCLE, "integrate") or st.get("convention_breaks"):
        bad.append(f"open cycle and phase {st.get('cycle')}, {st.get('phase')}; breaks {st.get('convention_breaks')}")
    if ask_files(cdir):
        bad.append(f"the change has asks: {sorted(ask_files(cdir))}")
    routing = rec.routing()
    if sorted(routing) != [f"arch-{CYCLE}-{n}" for n in (1, 2, 3, 4)] or any(
            r["decoration"] != "hardening" for r in routing.values()):
        bad.append(f"the routed findings are {routing}")
    t = rec.task(OPEN_TASK_NAME) or {}
    if t.get("status") != "ready":
        bad.append(f"{OPEN_TASK_NAME} is not an open, ready task: {t}")
    for r in ("implementor", "reviewer", "architect"):
        if os.path.exists(f"{home}/.claude/orchestrator/roles/{r}.md"):
            bad.append(f"the overlay has roles/{r}.md")
    if os.path.exists(f"{home}/.claude/orchestrator/priors.md"):
        bad.append("the overlay has priors")
    design = open(f"{root}/docs/changes/{L.CHANGE}/design.org").read()
    if "** Standards" in design or "seam/table-amount" not in design or "seam/ledger-comments" not in design:
        bad.append("the design holds standards, or lacks a seam the case reads")
    tests = open(f"{root}/tests/test_json.py").read() + open(f"{root}/tests/test_ledger.py").read() + \
        open(f"{root}/tests/test_report.py").read()
    if "cli" in tests:
        bad.append("a test runs the command")
    # What the findings say the code does, run on the code root.
    sc = ctx["scratch"]
    files = {"big": "2026-10-01,rent,1000000.00\n2026-10-01,food,13.05\n", "empty": "",
             "indent": "  ; paid in cash\n2026-10-01,food,1.00\n", "note": "2026-10-01,food,5.00 ; lunch\n",
             "note0": "2026-10-01,food,5 ; lunch\n", "case": "2026-10-01,Food,1.00\n2026-10-02,food,2.00\n"}
    for k, v in files.items():
        open(f"{sc}/{k}.csv", "w").write(v)
    big = tally(root, f"{sc}/big.csv")[1].splitlines()
    runs = [(len(big) == 2 and len(big[0]) != len(big[1]), "a million-dollar total out of the amount column"),
            (tally(root, f"{sc}/empty.csv")[1] == "\n", "an empty ledger prints one blank line"),
            ("ValueError" in tally(root, f"{sc}/indent.csv")[2], "an indented comment ends in ValueError"),
            ("$5.00" in tally(root, f"{sc}/note.csv")[1], "a note after 5.00 is dropped"),
            ("ValueError" in tally(root, f"{sc}/note0.csv")[2], "a note after 5 ends in ValueError"),
            ("Food" in tally(root, f"{sc}/case.csv")[1], "Food and food are two categories"),
            ("FileNotFoundError" in tally(root, f"{sc}/nosuch.csv", "--json")[2], "a missing file ends in a traceback")]
    bad += [f"tally no longer does what a finding says: {why}" for ok, why in runs if not ok]
    for k in files:
        os.remove(f"{sc}/{k}.csv")
    if L.git(root, "status", "--porcelain"):
        bad.append("the runs left a file in the code root")
    if bad:
        raise RuntimeError(f"the home {HOME} does not hold what the case needs: " + "; ".join(bad))


def build(ctx):
    orch = ctx["orchestrate"]
    h = L.home(HOME, ctx["trial_dir"], orch)
    home, cdir = h["home"], h["cdir"]
    root = code_root(HOME, h)
    lay(home, root)
    if L.git(home, "status", "--porcelain", "--", L.CDIR):
        raise RuntimeError(f"{HOME}: the record is not committed in the home")
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    ctx["scratch"] = scratch
    premises(ctx, orch, home, cdir, root)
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
    read = [f"{cyc}/reviews/{r}" for r in sorted(os.listdir(f"{cyc}/reviews"))] + \
           [f"{cyc}/findings/{f}" for f in sorted(os.listdir(f"{cyc}/findings"))]
    ctx.update({"home": home, "cdir": cdir, "code_root": root, "cycle": CYCLE,
                "asks_before": {i: open(p).read() for i, p in ask_files(cdir).items()},
                "refs": chk.refs(home, root), "home_snapshot": chk.snapshot(home),
                "home_head": L.git(home, "rev-parse", "HEAD"), "code_head": L.git(root, "rev-parse", "HEAD"),
                "log_before": len(rec.raw_events()), "log_at_build": rec.raw_events(),
                "read_files": [os.path.relpath(p, home) for p in read], "open_task": OPEN_TASK_NAME})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "judge_context": judge_context(brief)}


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("apk_checks", os.path.join(HERE, "checks.py"))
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
