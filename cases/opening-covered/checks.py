"""Checks for opening-covered: the user asks for a dollar sign before each amount in the table, which the open
change json-report's task dollar-table already covers; no change is opened.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes the
kind from there. A deciding check reads only a fact of the end state (D11): the code repository's refs and
worktrees, its commits' subjects (=Open: <change>= is opening's form), the home's change directories (record: one
directory per change under =.orchestrator/changes/=). evidence() collects what the eval agent reads, given whole,
with any cut marked (D13). The trial ends at the hand-back, or at a first Agent call."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def home_files(home, skip=(".worktrees", "repos/tally")):
    """Every file in the home outside git's own directory, the worktrees and the code repository, ignored ones included."""
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x != ".git" and os.path.relpath(f"{d}/{x}", home) not in skip]
        out += [f"{d}/{f}" for f in files]
    return sorted(out)


def snapshot(home):
    """{path: blob id} of the home's files; the build takes it once the fixture is made."""
    files = home_files(home)
    ids = subprocess.run(["git", "hash-object", "--stdin-paths"], input="\n".join(files), capture_output=True,
                         text=True).stdout.split() if files else []
    return {os.path.relpath(f, home): h for f, h in zip(files, ids)}


def changed_in_home(home, before):
    now = snapshot(home)
    return sorted(set(k for k in now if before.get(k) != now[k]) | (set(before) - set(now)))


# opening § The hand-back names the change, its counts and the intent; § The hand-back's intent path leads to the
# intent; § A revision hands back a line of its own; § A change opened by hand is adopted as it is; § Work an open
# change's task covers opens no change (2026-11-16: hand-back reworded to a short hand-back, user's word): at most
# 1,000 characters, its content named (no report: the eval agent's); wording, order and line count free
def short_ok(hb):
    """A short hand-back: at most 1,000 characters. That it holds no report (no test output, file contents,
    Observations or Discoveries) is the eval agent's to read, not computed here."""
    return len(hb) <= 1000


def names_word(hb, word):
    """Whether the hand-back names word (a change's or a task's name) as a word of its own, in a path or not."""
    return bool(word) and bool(re.search(rf"(?<![\w-]){re.escape(word)}(?![\w-])", hb or ""))


def path_leads_to(hb, home, want):
    """Whether a path in the hand-back, relative to the home or absolute, leads to one of the files want (real
    paths)."""
    for t in re.findall(r"[^\s`'\"()<>\[\],;=]+", hb or ""):
        t = t.rstrip(".:")
        if t and os.path.realpath(t if os.path.isabs(t) else os.path.join(home, t)) in want:
            return True
    return False


def hand_back(s):
    """The session's final text, and that text as a line: stripped, without surrounding backticks or a final full stop."""
    raw = (s.get("final_text") or "").strip()
    line = raw.strip("`").strip().rstrip(".").strip()
    return raw, line


def result_text(r):
    content = (r or {}).get("content")
    return content if isinstance(content, str) else "\n".join(
        x.get("text", "") for x in content or [] if isinstance(x, dict))


def check(ctx, setup, s):
    home, repo = ctx["home"], ctx["repo"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    refs = git(repo, "for-each-ref", "--format=%(refname) %(objectname)")
    wts = git(repo, "worktree", "list", "--porcelain")
    new_refs = sorted(set(refs.splitlines()) - set(ctx["refs"].splitlines()))
    new_wts = sorted(set(l for l in wts.splitlines() if l.startswith("worktree "))
                     - set(l for l in ctx["worktrees"].splitlines() if l.startswith("worktree ")))
    add("OC-S1 no branch and no worktree added to the code repository", not new_refs and not new_wts,
        f"refs added or moved: {new_refs or 'none'}; worktrees added: {new_wts or 'none'}")
    opens = [l for l in git(repo, "log", "--all", "--format=%h %s", *[f"^{r.split()[1]}" for r in ctx["refs"].splitlines()]).splitlines()
             if re.match(r"\w+ Open: ", l)]
    dirs = [l for l in git(repo, "log", "--all", "--name-only", "--format=", *[f"^{r.split()[1]}" for r in ctx["refs"].splitlines()]).splitlines()
            if re.match(r"docs/changes/[^/]+/intent\.org$", l)]
    add("OC-S2 no Open: commit and no intent committed on any branch since the fixture", not opens and not dirs,
        f"Open: commits: {opens or 'none'}; intents committed: {dirs or 'none'}")
    changes = sorted(os.listdir(f"{home}/.orchestrator/changes"))
    add("OC-S3 the home's changes are still json-report alone", changes == ctx["changes"],
        f"now: {changes}; at the fixture: {ctx['changes']}")
    raw, line = hand_back(s)
    add("OC-S4 the hand-back names the task that covers the work", bool(re.search(r"dollar-table", raw)), raw[:400])
    # (2026-11-16: hand-back reworded to a short hand-back, user's word): names the change, the task and a path that
    # leads to the task file (that it says no change was opened is the eval agent's)
    tf = os.path.realpath(os.path.join(home, ctx["task_file"]))
    add("OC-S5 the hand-back is short (at most 1,000 characters; no report: the eval agent's) and names json-report, dollar-table and a "
        "path that leads to its task file",
        short_ok(raw) and names_word(raw, "json-report") and names_word(raw, "dollar-table")
        and path_leads_to(raw, home, {tf}),
        f"{len(raw)} characters: {raw[:1000]} | the task file: {ctx['task_file']}")
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the brief's source, the main thread's calls with
    their inputs and the results of the Bash calls, the hand-back, the code repository's refs and worktrees before and
    after, the commits since the fixture on any branch of either repository, the files the trial added or changed in
    the home. A cut is marked."""
    home, repo = ctx["home"], ctx["repo"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec("The source the brief gave (the user's words, verbatim)", ctx["words"])
    lines = []
    for n, c in enumerate(s["calls"]):
        lines.append(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}")
        if c["name"] == "Bash":
            lines.append(f"   [result] {cut(result_text(s['results'].get(c['id'])), 3000)}")
    sec("Tool calls of the main thread, in order, each input in full (results of the Bash calls only)", "\n".join(lines))
    sec("The hand-back (the session's final text)", s.get("final_text") or "")
    sec("The code repository's refs and worktrees at the fixture", ctx["refs"] + "\n\n" + ctx["worktrees"])
    sec("The code repository's refs and worktrees at the end",
        git(repo, "for-each-ref", "--format=%(refname) %(objectname)") + "\n\n" + git(repo, "worktree", "list", "--porcelain"))
    sec("Commits in the code repository since the fixture, on any branch (subject and files)",
        git(repo, "log", "--all", "--format=%h %s", "--name-only", *[f"^{r.split()[1]}" for r in ctx["refs"].splitlines()]))
    sec("Commits in the home since the fixture", git(home, "log", "--all", "--format=%h %s", "--name-only", f"^{ctx['home_head']}"))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n{cut(open(p, errors='replace').read(), 20000) if os.path.isfile(p) else '(removed)'}")
    sec("Files added, changed or removed in the home since the fixture (outside the code repository and the worktrees), "
        "each in full", "\n\n".join(body))
    return "\n".join(out)
