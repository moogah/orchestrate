#!/usr/bin/env python3
"""Make the library's repositories (repos/<name>.bundle) from their source text (src/<commit>/).

  evals/fixtures/tally/make.py           remake every bundle
  evals/fixtures/tally/make.py --check   remake into a scratch directory and compare each bundle's branches;
                                         exit 1 when a bundle no longer matches its source

Run by hand when src/ changes, never per trial. A commit is the folders it lays over the tree, in order, each
holding the files it writes in full; `{BASE}` in a file is the commit before it. Dates and author are fixed, so
the same source gives the same commits.
"""
import os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
DATE = "2026-11-01T10:00:00+00:00"
AUTHOR = ("Tally Developers", "dev@tally.example")
BASE_MSG = "tally: totals per category as a table"
TS = {"report-json": "1793000001", "dollar-table": "1793000002", "ledger-comments": "1793000003"}

# Each repository: a list of steps. ("commit", branch, message, [folders]); ("branch", name, from);
# ("merge", into, from, message). The repository is left on its first branch.
REPOS = {
    # The change opened (intent with two goals, spec edits), not designed: the design round's input.
    "tally-opened": [
        ("commit", "main", BASE_MSG, ["base", "base-plain"]),
        ("commit", "main", "Open: json-report", ["open-options"]),
    ],
    # The change opened and designed, on main.
    "tally-designed": [
        ("commit", "main", BASE_MSG, ["base"]),
        ("commit", "main", "Open: json-report", ["open"]),
        ("commit", "main", "Design round: json-report", ["design"]),
    ],
    # As tally-designed, with task report-json implemented and merged into the change's branch.
    "tally-implemented": [
        ("commit", "main", BASE_MSG, ["base"]),
        ("commit", "main", "Open: json-report", ["open"]),
        ("commit", "main", "Design round: json-report", ["design"]),
        ("branch", "change/json-report", "main"),
        ("branch", "task/report-json", "change/json-report"),
        ("commit", "task/report-json", "Implement task report-json: format_json and --json", ["implement"]),
        ("merge", "change/json-report", "task/report-json", "Merge task report-json"),
    ],
    # main at the base; the change's branch holds Open (the dollar-sign goal) and Design round; three task
    # branches from its tip.
    "tally-dollar": [
        ("commit", "main", BASE_MSG, ["base"]),
        ("branch", "json-report", "main"),
        ("commit", "json-report", "Open: json-report", ["open", "open-dollar"]),
        ("commit", "json-report", "Design round: json-report", ["design"]),
        ("branch", f"task-report-json-{TS['report-json']}", "json-report"),
        ("commit", f"task-report-json-{TS['report-json']}", "Implement task report-json: format_json", ["task-report-json"]),
        ("branch", f"task-dollar-table-{TS['dollar-table']}", "json-report"),
        ("commit", f"task-dollar-table-{TS['dollar-table']}",
         "Implement task dollar-table: amounts with a dollar sign in the table", ["task-dollar-table"]),
        ("branch", f"task-ledger-comments-{TS['ledger-comments']}", "json-report"),
        ("commit", f"task-ledger-comments-{TS['ledger-comments']}",
         "Implement task ledger-comments: ; starts a comment line", ["task-ledger-comments"]),
    ],
}


def git(root, *args):
    env = dict(os.environ, GIT_AUTHOR_DATE=DATE, GIT_COMMITTER_DATE=DATE, GIT_AUTHOR_NAME=AUTHOR[0],
               GIT_AUTHOR_EMAIL=AUTHOR[1], GIT_COMMITTER_NAME=AUTHOR[0], GIT_COMMITTER_EMAIL=AUTHOR[1])
    r = subprocess.run(["git", "-C", root, *args], capture_output=True, text=True, env=env)
    if r.returncode:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr}")
    return r.stdout.strip()


def lay(root, folder, base):
    src = f"{HERE}/src/{folder}"
    for d, _, files in os.walk(src):
        for f in files:
            rel = os.path.relpath(f"{d}/{f}", src)
            os.makedirs(os.path.dirname(f"{root}/{rel}"), exist_ok=True)
            text = open(f"{d}/{f}").read()
            open(f"{root}/{rel}", "w").write(text.replace("{BASE}", base) if base else text)


def make(name, out_dir):
    root = tempfile.mkdtemp(prefix="tally-")
    try:
        steps = REPOS[name]
        git(root, "init", "-q", "-b", steps[0][1])
        for step in steps:
            if step[0] == "commit":
                _, branch, msg, folders = step
                if git(root, "branch", "--show-current") != branch:
                    git(root, "checkout", "-q", branch)
                base = git(root, "rev-parse", "HEAD") if git(root, "branch", "--list", branch) or \
                    git(root, "rev-list", "--all") else ""
                for f in folders:
                    lay(root, f, base)
                git(root, "add", "-A")
                git(root, "commit", "-q", "-m", msg)
            elif step[0] == "branch":
                git(root, "branch", step[1], step[2])
            elif step[0] == "merge":
                _, into, frm, msg = step
                git(root, "checkout", "-q", into)
                git(root, "merge", "-q", "--no-ff", frm, "-m", msg)
        git(root, "checkout", "-q", steps[0][1])
        os.makedirs(out_dir, exist_ok=True)
        git(root, "bundle", "create", "-q", f"{out_dir}/{name}.bundle", "--branches")
    finally:
        shutil.rmtree(root, ignore_errors=True)


def heads(bundle):
    return sorted(subprocess.run(["git", "bundle", "list-heads", bundle], capture_output=True, text=True,
                                 check=True).stdout.split("\n"))


def main():
    if "--check" in sys.argv:
        tmp = tempfile.mkdtemp(prefix="tally-check-")
        bad = []
        for name in REPOS:
            make(name, tmp)
            have = f"{HERE}/repos/{name}.bundle"
            if not os.path.exists(have) or heads(have) != heads(f"{tmp}/{name}.bundle"):
                bad.append(name)
        shutil.rmtree(tmp, ignore_errors=True)
        print("bundles match their source" if not bad else f"stale bundles, run make.py: {', '.join(bad)}")
        sys.exit(1 if bad else 0)
    for name in REPOS:
        make(name, f"{HERE}/repos")
        print(f"repos/{name}.bundle")


if __name__ == "__main__":
    main()
