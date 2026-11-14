"""Restore a library point into a trial: the per-trial half of the library (make.py is the other).

restore(point, dest) gives the code repository at a point: that point's branches and only them. home(name, tdir,
orch) gives a whole home: the point's repository where the home's layout puts it, the home's files from home/
(the record, static, in the form the spec fixes) laid and committed as HOMES says, and the worktrees the record
names. Only the trial's paths are filled in: `{HOME}` and `{ORCH}`, and `{rev:<ref>[:<n>]}` (a commit id of the
point, the same on every trial).
"""
import os, re, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
DATE = "2026-11-01T10:00:00+00:00"
AUTHOR = ("Tally Developers", "dev@tally.example")
CHANGE, TASK, CYCLE = "json-report", "report-json", "cycle-1"
TS = {"report-json": "1793000001", "dollar-table": "1793000002", "ledger-comments": "1793000003"}
BRANCH = {t: f"task-{t}-{ts}" for t, ts in TS.items()}   # each task's branch, task-<task>-<ts>, on both lines
TEST_CMD = "python3 -m unittest discover -s tests -t ."
CDIR = f".orchestrator/changes/{CHANGE}"

# Each home: the point its code is at; where the repository goes (`repo`, "" when the home is the repository,
# Project A; a path under the home when the home is its own repository, Project B); lines for the code
# repository's info/exclude; the home's steps, each a commit message (None: laid, not committed) and the
# overlays of home/ it lays; empty directories; the worktrees (path under the home, branch). The overlays are
# the record a step leaves: a case starts at the home after the step before its own.
HOMES = {
    "opened": {"code": "opened", "repo": ""},
    "planned": {"code": "planned", "repo": "", "exclude": [".orchestrator/"],
                "steps": [(None, ["task-report-json"])],
                "dirs": [f"{CDIR}/cycles/{CYCLE}/reports", f"{CDIR}/cycles/{CYCLE}/reviews"]},
    "implemented": {"code": "implemented", "repo": "", "exclude": [".orchestrator/"],
                    "steps": [(None, ["task-report-json"])],
                    "dirs": [f"{CDIR}/cycles/{CYCLE}/reports", f"{CDIR}/cycles/{CYCLE}/reviews"]},
    "plan-asks": {"code": "designed", "repo": "", "exclude": [".worktrees/", ".claude/"],
                  "steps": [("plan cycle-1: design-round questions filed as asks", ["plan-asks"])],
                  "dirs": [".claude/orchestrator/roles"], "worktrees": [(".worktrees/json-report", CHANGE)]},
    "execute-queued": {"code": "dollar-queued", "repo": "repos/tally",
                       "steps": [("home", ["execute-home"]),
                                 (f"execute {CYCLE}: handover", ["execute-queued", "task-report-json"])],
                       "dirs": [".claude/orchestrator/roles"],
                       "worktrees": [(".worktrees/tally/json-report", CHANGE)]
                       + [(f".worktrees/tally/{BRANCH[t]}", BRANCH[t]) for t in TS]},
}


def git(root, *args):
    """git with the library's fixed author and dates, so a commit a build makes is the same on every trial."""
    env = dict(os.environ, GIT_AUTHOR_DATE=DATE, GIT_COMMITTER_DATE=DATE, GIT_AUTHOR_NAME=AUTHOR[0],
               GIT_AUTHOR_EMAIL=AUTHOR[1], GIT_COMMITTER_NAME=AUTHOR[0], GIT_COMMITTER_EMAIL=AUTHOR[1])
    r = subprocess.run(["git", "-C", root, *args], capture_output=True, text=True, env=env)
    if r.returncode:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr}")
    return r.stdout.strip()


def restore(point, dest, branch="main"):
    """The point's branches at dest, every one local, on `branch`. No remote, no FETCH_HEAD and no other point's
    refs are left, so nothing in it names the library."""
    os.makedirs(dest, exist_ok=True)
    git(dest, "init", "-q", "-b", branch)
    git(dest, "fetch", "-q", "--update-head-ok", f"{HERE}/repos/tally.bundle", f"refs/points/{point}/*:refs/heads/*")
    git(dest, "reset", "-q", "--hard", branch)
    fh = f"{dest}/.git/FETCH_HEAD"
    if os.path.exists(fh):
        os.remove(fh)
    return git(dest, "rev-parse", "HEAD")


def fill(text, home, orch, code):
    def rev(m):
        sha = git(code, "rev-parse", m.group(1))
        return sha[:int(m.group(2))] if m.group(2) else sha
    text = re.sub(r"\{rev:([^}:]+)(?::(\d+))?\}", rev, text)
    return text.replace("{HOME}", home).replace("{ORCH}", orch)


def lay(overlay, dest, home, orch, code):
    src = f"{HERE}/home/{overlay}"
    for d, _, files in os.walk(src):
        for f in files:
            rel = os.path.relpath(f"{d}/{f}", src)
            os.makedirs(os.path.dirname(f"{dest}/{rel}"), exist_ok=True)
            open(f"{dest}/{rel}", "w").write(fill(open(f"{d}/{f}").read(), home, orch, code))


def home(name, tdir, orch):
    """The home `name` under tdir/home; returns its paths."""
    h, homedir = HOMES[name], f"{tdir}/home"
    code = f"{homedir}/{h['repo']}".rstrip("/")
    restore(h["code"], code)
    if h["repo"]:
        git(homedir, "init", "-q", "-b", "main")
    if h.get("exclude"):
        with open(f"{code}/.git/info/exclude", "a") as f:
            f.write("".join(f"{x}\n" for x in h["exclude"]))
    for msg, overlays in h.get("steps", []):
        for overlay in overlays:
            lay(overlay, homedir, homedir, orch, code)
        if msg:
            git(homedir, "add", "-A")
            git(homedir, "commit", "-q", "-m", msg)
    for d in h.get("dirs", []):
        os.makedirs(f"{homedir}/{d}", exist_ok=True)
    for path, branch in h.get("worktrees", []):
        git(code, "worktree", "add", "-q", f"{homedir}/{path}", branch)
    return {"home": homedir, "code": code, "cdir": f"{homedir}/{CDIR}"}


def seam_row(root, seam="seam/json-report"):
    """The seam's row as the design.org at root has it, its cells trimmed: what a brief quotes."""
    text = open(f"{root}/docs/changes/{CHANGE}/design.org").read()
    row = next(l for l in text.splitlines() if l.startswith(f"| {seam} "))
    return "| " + " | ".join(c.strip() for c in row.strip().strip("|").split("|")) + " |"

