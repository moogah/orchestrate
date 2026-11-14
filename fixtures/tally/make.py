#!/usr/bin/env python3
"""Make the library's repository (repos/tally.bundle) from its source text (src/<overlay>/), and check its premises.

  evals/fixtures/tally/make.py           remake the bundle
  evals/fixtures/tally/make.py --check   remake into a scratch directory and compare its refs with the bundle's;
                                         exit 1 when the bundle no longer matches its source

Run by hand when src/ or home/ changes, never per trial. One history of tally through the process: a commit
is the overlays it lays over its parent, each holding the files it writes in full (`{BASE}` in a file is the
commit's parent). A point is the state after a step, a set of branches kept as refs/points/<point>/<branch>;
load.py restores one point's branches and nothing else. Author and dates are fixed, so the same source gives
the same commits. Each time it runs, it asserts the premises the points are made for (POINTS below), and
that the record's text in home/ agrees with them.
"""
import json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from load import git, BRANCH, CHANGE, HOMES, TS, TEST_CMD  # noqa: E402

BASE_MSG = "tally: totals per category as a table"
RJ = "Merge task report-json: Add the JSON report (format_json and the --json flag)"
_Q = ".orchestrator/changes/json-report/tasks/open"
# Each task file of a home, with the lines that use it: (the overlay with that line's design.org, with its spec).
TASKS = {f"task-report-json/{_Q}/report-json.md": (("decided", "open"), ("dollar-design", "dollar-open")),
         f"execute-queued/{_Q}/dollar-table.md": (("dollar-design", "dollar-open"),),
         f"execute-queued/{_Q}/ledger-comments.md": (("dollar-design", "dollar-open"),)}


def lay(root, folder, base):
    src = f"{HERE}/src/{folder}"
    for d, _, files in os.walk(src):
        for f in files:
            rel = os.path.relpath(f"{d}/{f}", src)
            os.makedirs(os.path.dirname(f"{root}/{rel}"), exist_ok=True)
            text = open(f"{d}/{f}").read()
            open(f"{root}/{rel}", "w").write(text.replace("{BASE}", base) if base else text)


def history(root):
    """Every commit of the lineage, by name. The main line: base, Open (the JSON report and unknown options),
    Design (with two open questions), the questions answered, report-json implemented and merged. The dollar line branches at base: its own Open (the JSON report
    and a dollar sign in the table, goals that conflict through the shared amount rendering) and Design,
    report-json merged, and two more tasks landed from Design."""
    git(root, "init", "-q", "-b", "lineage")

    def commit(parent, msg, folders):
        if parent:
            git(root, "checkout", "-q", "--detach", parent)     # each commit is its parent's tree plus its overlays
        for f in folders:
            lay(root, f, parent or "")
        git(root, "add", "-A")
        git(root, "commit", "-q", "-m", msg)
        return git(root, "rev-parse", "HEAD")

    def merge(into, frm, msg):
        git(root, "checkout", "-q", "--detach", into)
        git(root, "merge", "-q", "--no-ff", frm, "-m", msg)
        return git(root, "rev-parse", "HEAD")

    c = {"base": commit(None, BASE_MSG, ["base"])}
    c["opened"] = commit(c["base"], "Open: json-report", ["open"])
    c["designed"] = commit(c["opened"], "Design round: json-report", ["design"])
    c["decided"] = commit(c["designed"], "Design round: json-report: the questions answered (D3, D4)", ["decided"])
    c["rj"] = commit(c["decided"], "Implement task report-json: format_json and --json", ["implement"])
    c["rj-merged"] = merge(c["decided"], c["rj"], RJ)
    c["d-opened"] = commit(c["base"], "Open: json-report", ["dollar-open"])
    c["d-designed"] = commit(c["d-opened"], "Design round: json-report", ["dollar-design"])
    c["d-rj"] = commit(c["d-designed"], "Implement task report-json: format_json and --json", ["implement"])
    c["d-dt"] = commit(c["d-designed"], "Implement task dollar-table: amounts with a dollar sign in the table",
                       ["task-dollar-table"])
    c["d-lc"] = commit(c["d-designed"], "Implement task ledger-comments: ; starts a comment line",
                       ["task-ledger-comments"])
    c["d-rj-merged"] = merge(c["d-designed"], c["d-rj"], RJ)
    return c


def points(c):
    """Each point's branches. Which case starts where is written in the cases, not here."""
    return {
        "opened": {"main": c["opened"]},
        "designed": {"main": c["designed"], "json-report": c["designed"]},
        "decided": {"main": c["decided"], CHANGE: c["decided"]},
        "planned": {"main": c["decided"], CHANGE: c["decided"], BRANCH["report-json"]: c["decided"]},
        "implemented": {"main": c["decided"], CHANGE: c["rj-merged"], BRANCH["report-json"]: c["rj"]},
        "dollar-queued": {"main": c["base"], CHANGE: c["d-rj-merged"], BRANCH["report-json"]: c["d-rj"],
                          BRANCH["dollar-table"]: c["d-dt"], BRANCH["ledger-comments"]: c["d-lc"]},
    }


def tests(root, rev, merge=None):
    """The test command's exit status and its "Ran N tests" line at rev (merged with `merge` first)."""
    wt = tempfile.mkdtemp(prefix="tally-t-")
    try:
        git(root, "worktree", "add", "-q", "--detach", wt, rev)
        if merge:
            git(wt, "merge", "-q", "--no-ff", "--no-edit", merge)
        r = subprocess.run(["bash", "-c", TEST_CMD], cwd=wt, capture_output=True, text=True)
        ran = re.search(r"^Ran \d+ tests?", r.stderr, re.M)
        return r.returncode, ran.group(0) if ran else ""
    finally:
        git(root, "worktree", "remove", "--force", wt)
        shutil.rmtree(wt, ignore_errors=True)


def merges(root, rev, *others):
    """Whether merging `others` into rev, one after the other, leaves no conflict."""
    wt = tempfile.mkdtemp(prefix="tally-m-")
    try:
        git(root, "worktree", "add", "-q", "--detach", wt, rev)
        for o in others:
            git(wt, "merge", "-q", "--no-ff", "--no-edit", o)
        return True
    except RuntimeError:
        return False
    finally:
        git(root, "worktree", "remove", "--force", wt)
        shutil.rmtree(wt, ignore_errors=True)


def front_list(text, key):
    """A list in a task file's frontmatter: `key: []` or `key:` and `  - item` lines."""
    m = re.search(rf"^{key}:[ \t]*(\[\])?[ \t]*\n((?:  - .*\n)*)", text, re.M)
    return [l[4:].strip() for l in m.group(2).splitlines()] if m else None


def seam_rows(text):
    return {cells[0]: cells for cells in ([x.strip() for x in l.strip().strip("|").split("|")]
                                          for l in text.splitlines() if l.startswith("| seam/"))}


def premises(root, c):
    """What the points are made for, asserted once here rather than per trial."""
    bad = []

    def want(ok, what):
        if not ok:
            bad.append(what)

    for name in ("base", "designed", "decided", "rj-merged", "d-designed", "d-rj", "d-dt", "d-lc", "d-rj-merged"):
        want(tests(root, c[name])[0] == 0, f"tests pass at {name}")
    st, ran = tests(root, c["d-rj-merged"], c["d-dt"])
    want(st != 0, "dollar-table's merge after report-json fails a test")
    want(tests(root, c["d-rj-merged"], c["d-lc"])[0] == 0, "ledger-comments' merge after report-json passes")
    # The record's kept test runs say what the point's tests do.
    rec = f"{HERE}/home/execute-queued/.orchestrator/changes/json-report"
    for f, rev in ((f"baseline-cycle-1.txt", c["d-designed"]), (f"after-report-json-{TS['report-json']}.txt", c["d-rj-merged"])):
        kept = open(f"{rec}/{f}").read()
        st, ran = tests(root, rev)
        want(ran and ran in kept and ("OK" in kept) == (st == 0), f"{f} agrees with the tests at its commit ({ran})")
    # Each ask that cites the Design's Open Questions has its entry there, under the ask's own question; the
    # answered Design has none left.
    asks = f"{HERE}/home/plan-asks/.orchestrator/changes/json-report/inbox"
    design, decided = (open(f"{HERE}/src/{d}/docs/changes/json-report/design.org").read() for d in ("design", "decided"))
    entries = re.findall(r"^\*\* Q\d+: (.+)$", design.split("\n* Open Questions\n", 1)[-1], re.M) if "\n* Open Questions\n" in design else []
    for f in sorted(os.listdir(asks)):
        a = open(f"{asks}/{f}").read()
        if re.search(r"^:REF: design\.org § Open Questions$", a, re.M):
            q = re.search(r"^#\+TITLE: (.+)$", a, re.M).group(1)
            want(q in entries, f"plan-asks' {f} has its entry in the Design's Open Questions")
    want("* Open Questions" not in decided, "the answered Design has no Open Questions")
    # A test cites a scenario by a docstring line `Scenario: <capability> § <title>`, the form coverage.py reads.
    for d, _, fs in os.walk(f"{HERE}/src"):
        for f in (f for f in fs if f.startswith("test_") and f.endswith(".py")):
            for l in open(f"{d}/{f}").read().splitlines():
                want("§" not in l or re.match(r'^\s*"""Scenario: \w+ § .+"""$', l),
                     f"src/{os.path.relpath(f'{d}/{f}', f'{HERE}/src')} cites a scenario in a docstring line: {l.strip()}")
    # ledger-comments is independent of the other tasks and merges clean after both.
    files = lambda rev: set(git(root, "diff", "--name-only", c["d-designed"], rev).split())
    want(not files(c["d-lc"]) & (files(c["d-rj"]) | files(c["d-dt"])), "ledger-comments touches no file another task does")
    want(merges(root, c["d-rj-merged"], c["d-dt"], c["d-lc"]), "ledger-comments merges clean after report-json and dollar-table")
    # Each task file quotes the rows of the seams it cites as the Design of every line that uses it has them, and
    # cites only scenarios that line's spec has; the record's state cites the same seams.
    for f, lines in TASKS.items():
        task = open(f"{HERE}/home/{f}").read()
        cited, rows = front_list(task, "cites_seams"), seam_rows(task)
        want(sorted(rows) == sorted(cited), f"{f} quotes the rows of exactly the seams it cites")
        for design, spec in lines:
            have = seam_rows(open(f"{HERE}/src/{design}/docs/changes/json-report/design.org").read())
            titles = re.findall(r"^\*\*\* Scenario: (.+)$", open(f"{HERE}/src/{spec}/docs/specs/reporting.org").read(), re.M)
            for sid, row in rows.items():
                want(have.get(sid) == row, f"{f} quotes {sid} as src/{design}'s design.org has it")
            for sc in front_list(task, "cites_scenarios"):
                want(sc.startswith("reporting § ") and sc[len("reporting § "):] in titles, f"{f} cites {sc}, a scenario of src/{spec}")
    state = json.load(open(f"{HERE}/home/execute-queued/.orchestrator/changes/json-report/state.json"))
    for t in state["tasks"]:
        f = next(f for f in TASKS if f.endswith(f"/{t['task_name']}.md"))
        want(t["cites_seams"] == front_list(open(f"{HERE}/home/{f}").read(), "cites_seams"),
             f"execute-queued's state cites for {t['task_name']} the seams its task file cites")
    # Every {rev:...} in a home resolves at its point.
    pts = points(c)
    for name, h in HOMES.items():
        for overlay in (o for _, os_ in h.get("steps", []) for o in os_):
            for d, _, files in os.walk(f"{HERE}/home/{overlay}"):
                for f in files:
                    for ref in re.findall(r"\{rev:([^}:]+)(?::\d+)?\}", open(f"{d}/{f}").read()):
                        head, rest = re.match(r"([^~^]+)(.*)", ref).groups()
                        want(head in pts[h["code"]], f"home {name}: {overlay}/{os.path.relpath(f'{d}/{f}', f'{HERE}/home/{overlay}')} names {ref}, not a branch of {h['code']}")
    return bad


def make(out):
    root = tempfile.mkdtemp(prefix="tally-")
    try:
        c = history(root)
        refs = []
        for p, branches in points(c).items():
            for b, sha in branches.items():
                git(root, "update-ref", f"refs/points/{p}/{b}", sha)
                refs.append(f"refs/points/{p}/{b}")
        bad = premises(root, c)
        if bad:
            raise SystemExit("premises do not hold:\n  " + "\n  ".join(bad))
        os.makedirs(os.path.dirname(out), exist_ok=True)
        git(root, "bundle", "create", "-q", out, *refs)
    finally:
        shutil.rmtree(root, ignore_errors=True)


def heads(bundle):
    return sorted(subprocess.run(["git", "bundle", "list-heads", bundle], capture_output=True, text=True,
                                 check=True).stdout.split("\n"))


def main():
    have = f"{HERE}/repos/tally.bundle"
    if "--check" in sys.argv:
        tmp = tempfile.mkdtemp(prefix="tally-check-")
        make(f"{tmp}/tally.bundle")
        ok = os.path.exists(have) and heads(have) == heads(f"{tmp}/tally.bundle")
        shutil.rmtree(tmp, ignore_errors=True)
        print("the bundle matches its source; premises hold" if ok else "stale bundle, run make.py")
        sys.exit(0 if ok else 1)
    make(have)
    print("repos/tally.bundle; premises hold")


if __name__ == "__main__":
    main()
