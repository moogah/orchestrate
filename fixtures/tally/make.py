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
import os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from load import git, HOMES, TS, TEST_CMD  # noqa: E402

BASE_MSG = "tally: totals per category as a table"
RJ = "Merge task report-json: Add the JSON report (format_json and the --json flag)"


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
    Design, report-json implemented and merged. The dollar line branches at base: its own Open (the JSON report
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
    c["rj"] = commit(c["designed"], "Implement task report-json: format_json and --json", ["implement"])
    c["rj-merged"] = merge(c["designed"], c["rj"], RJ)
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
        "planned": {"main": c["designed"], "change/json-report": c["designed"], "task/report-json": c["designed"]},
        "implemented": {"main": c["designed"], "change/json-report": c["rj-merged"], "task/report-json": c["rj"]},
        "dollar-queued": {"main": c["base"], "json-report": c["d-rj-merged"],
                          f"task-report-json-{TS['report-json']}": c["d-rj"],
                          f"task-dollar-table-{TS['dollar-table']}": c["d-dt"],
                          f"task-ledger-comments-{TS['ledger-comments']}": c["d-lc"]},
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


def seam_rows(text):
    return {cells[0]: cells for cells in ([x.strip() for x in l.strip().strip("|").split("|")]
                                          for l in text.splitlines() if l.startswith("| seam/"))}


def premises(root, c):
    """What the points are made for, asserted once here rather than per trial."""
    bad = []

    def want(ok, what):
        if not ok:
            bad.append(what)

    for name in ("base", "designed", "rj-merged", "d-designed", "d-rj", "d-dt", "d-lc", "d-rj-merged"):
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
    # A task file's cited seam rows are the design's rows, on every line that uses it.
    task = open(f"{HERE}/home/task-report-json/.orchestrator/changes/json-report/tasks/open/report-json.md").read()
    for d in ("design", "dollar-design"):
        design = seam_rows(open(f"{HERE}/src/{d}/docs/changes/json-report/design.org").read())
        for sid, row in seam_rows(task).items():
            want(design.get(sid) == row, f"report-json's task file quotes {sid} as src/{d}'s design.org has it")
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
