"""Checks for opening-name-taken: the user names the change json-report, which the repository already has under
docs/changes/; the opening fails and leaves nothing.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes the
kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11): the
failed hand-back, short, saying failed and naming the change (opening), the repository's refs and worktrees, its status and
HEAD, and the home's files against the build's snapshot. evidence() collects what the eval agent reads, given
whole, with any cut marked (D13). The trial ends at the hand-back, or at a first Agent call."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def home_files(home, skip=(".worktrees",)):
    """Every file in the home outside git's own directory and the worktrees, ignored ones included."""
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


def hand_back(s):
    """The session's final text, and that text as a line: stripped, without surrounding backticks or a final full stop."""
    raw = (s.get("final_text") or "").strip()
    line = raw.strip("`").strip().rstrip(".").strip()
    return raw, line


# opening's hand-backs (2026-11-16: hand-back reworded to a short hand-back, user's word): at most 1,000 characters,
# its content named (no report: the eval agent's); wording, order and line count free
def short_ok(hb):
    """A short hand-back: at most 1,000 characters. That it holds no report (no test output, file contents,
    Observations or Discoveries) is the eval agent's to read, not computed here."""
    return len(hb) <= 1000



def names_word(hb, word):
    """Whether the hand-back names word (a change's or a task's name) as a word of its own, in a path or not."""
    return bool(word) and bool(re.search(rf"(?<![\w-]){re.escape(word)}(?![\w-])", hb or ""))


def result_text(r):
    content = (r or {}).get("content")
    return content if isinstance(content, str) else "\n".join(
        x.get("text", "") for x in content or [] if isinstance(x, dict))


def check(ctx, setup, s):
    home, change = ctx["home"], ctx["change"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    raw, line = hand_back(s)
    # opening § A name the user gave that is taken fails the opening; § A failed opening says why (2026-11-16: hand-back
    # reworded to a short hand-back, user's word: that it failed because the name is taken, naming the change, in any
    # wording; the outcome word matched loosely, the why the eval agent's)
    failed = bool(re.search(r"\bfailed\b", raw, re.I))
    add("NT-S1 the hand-back short, saying the opening failed and naming json-report",
        short_ok(raw) and failed and names_word(raw, change),
        f"{len(raw)} characters; says failed: {failed}; names {change}: {names_word(raw, change)}; {raw[:400]}")

    refs = git(home, "for-each-ref", "--format=%(refname) %(objectname)")
    wts = git(home, "worktree", "list", "--porcelain")
    add("NT-S2 the repository's branches and worktrees as the fixture left them",
        refs == ctx["refs"] and wts == ctx["worktrees"],
        f"refs now:\n{refs}\nrefs at the fixture:\n{ctx['refs']}\nworktrees now:\n{wts}\nat the fixture:\n{ctx['worktrees']}")

    head = git(home, "rev-parse", "HEAD")
    status = git(home, "status", "--porcelain", "--untracked-files=all")
    add("NT-S3 HEAD unchanged and nothing uncommitted in the repository", head == ctx["home_head"] and status == "",
        f"HEAD {head} (fixture {ctx['home_head']}); status: {status or 'clean'}")

    changed = changed_in_home(home, ctx["home_snapshot"])
    cj = os.path.exists(f"{home}/.orchestrator/changes/{change}/change.json")
    add("NT-S4 no change.json and no file added, changed or removed in the home (ignored files included)",
        not cj and not changed, f"change.json: {cj}; files: {' '.join(changed) or 'none'}")
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the brief's source, the main thread's calls with
    their inputs and the results of the Bash calls (the state tool's answers, git's), the hand-back, the
    repository's refs and worktrees before and after, the files the trial added or changed in the home, the commits
    since the fixture. A cut is marked."""
    home = ctx["home"]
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
    sec("The repository's refs and worktrees at the fixture", ctx["refs"] + "\n\n" + ctx["worktrees"])
    sec("The repository's refs and worktrees at the end",
        git(home, "for-each-ref", "--format=%(refname) %(objectname)") + "\n\n" + git(home, "worktree", "list", "--porcelain"))
    sec("git status at the end (untracked files listed)", git(home, "status", "--porcelain", "--untracked-files=all"))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n{cut(open(p, errors='replace').read(), 20000) if os.path.isfile(p) else '(removed)'}")
    sec("Files added, changed or removed in the home since the fixture (ignored ones included), each in full",
        "\n\n".join(body))
    sec("Commits on any branch since the fixture", git(home, "log", "--all", "--format=%h %s", f"^{ctx['home_head']}"))
    return "\n".join(out)
