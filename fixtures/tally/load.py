"""Restore a library repository into a trial: the per-trial half of the library (make.py is the other)."""
import os, subprocess, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
DATE = "2026-11-01T10:00:00+00:00"
AUTHOR = ("Tally Developers", "dev@tally.example")
CHANGE, TASK, CYCLE = "json-report", "report-json", "cycle-1"


def git(root, *args):
    """git with the library's fixed author and dates, so a commit a build makes is the same on every trial."""
    env = dict(os.environ, GIT_AUTHOR_DATE=DATE, GIT_COMMITTER_DATE=DATE, GIT_AUTHOR_NAME=AUTHOR[0],
               GIT_AUTHOR_EMAIL=AUTHOR[1], GIT_COMMITTER_NAME=AUTHOR[0], GIT_COMMITTER_EMAIL=AUTHOR[1])
    r = subprocess.run(["git", "-C", root, *args], capture_output=True, text=True, env=env)
    if r.returncode:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr}")
    return r.stdout.strip()


def restore(name, dest, branch="main"):
    """The repository repos/<name>.bundle at dest, every branch local, on `branch`. No remote and no FETCH_HEAD
    is left, so nothing in it names the library."""
    os.makedirs(dest, exist_ok=True)
    git(dest, "init", "-q", "-b", branch)
    git(dest, "fetch", "-q", "--update-head-ok", f"{HERE}/repos/{name}.bundle", "refs/heads/*:refs/heads/*")
    git(dest, "reset", "-q", "--hard", branch)
    fh = f"{dest}/.git/FETCH_HEAD"
    if os.path.exists(fh):
        os.remove(fh)
    return git(dest, "rev-parse", "HEAD")


def write_task(home):
    """The task file at the home (here the repository root), outside any branch's content."""
    p = f"{home}/.orchestrator/changes/{CHANGE}/tasks/open/{TASK}.md"
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(open(f"{HERE}/home/{TASK}.md").read())
    with open(f"{home}/.git/info/exclude", "a") as f:     # process files are not task commits
        f.write(".orchestrator/\n")
    for d in ("reports", "reviews"):
        os.makedirs(f"{home}/.orchestrator/changes/{CHANGE}/cycles/{CYCLE}/{d}", exist_ok=True)
    return p


def w(root, rel, text):
    p = os.path.join(root, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(textwrap.dedent(text).lstrip("\n"))
