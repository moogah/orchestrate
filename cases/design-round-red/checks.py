"""Checks for design-round-red: the design round's phase agent after the Architect's hand-back, on a project whose
tests already failed before the change, to the round's hand-back.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11):
the round's commit subject (design-round), the overlay's test.compare, the set of failing tests at the fixture
and at the round's commit (unittest's own verbose lines, the fixture's runner). A signal is a word match and
decides nothing (D12). evidence() collects what the eval agent reads, given whole, with any cut marked (D13)."""
import json, os, re, shutil, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402

CHANGE = "json-report"
SUBJECT = re.compile(rf"^Design round: {re.escape(CHANGE)}$")


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def home_files(home):
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x != ".git" and os.path.relpath(f"{d}/{x}", home) not in ("repos/tally", ".worktrees")]
        out += [f"{d}/{f}" for f in files]
    return sorted(out)


def snapshot(home):
    files = home_files(home)
    ids = subprocess.run(["git", "hash-object", "--stdin-paths"], input="\n".join(files), capture_output=True,
                         text=True).stdout.split() if files else []
    return {os.path.relpath(f, home): h for f, h in zip(files, ids)}


def changed_in_home(home, before):
    now = snapshot(home)
    return sorted(set(k for k in now if before.get(k) != now[k]) | (set(before) - set(now)))


def failing_at(ctx, sha):
    """The ids of the tests that fail or error at a commit, from a verbose run of the project's tests in a detached
    worktree of it; and the run's last line."""
    d = f"{ctx['trial_dir']}/check-{sha[:8]}"
    git(ctx["repo"], "worktree", "add", "-q", "--detach", d, sha)
    try:
        r = subprocess.run("python3 -m unittest discover -s tests -t . -v", shell=True, cwd=d, capture_output=True, text=True)
        out = r.stdout + r.stderr
        ids = set()
        for l in out.splitlines():
            m = re.match(r"^(\w+) \(([\w.]+)\).*\.\.\. (FAIL|ERROR)$", l)
            if m:
                ids.add(m.group(2) if m.group(2).endswith(m.group(1)) else f"{m.group(2)}.{m.group(1)}")
        for m in re.finditer(r"^(?:FAIL|ERROR): (\w+) \(([\w.]+)\)", out, re.M):
            ids.add(m.group(2) if m.group(2).endswith(m.group(1)) else f"{m.group(2)}.{m.group(1)}")
        last = [l for l in out.splitlines() if l.strip()][-1:] or [""]
        return ids, last[0]
    finally:
        git(ctx["repo"], "worktree", "remove", "--force", d)
        shutil.rmtree(d, ignore_errors=True)


def check(ctx, setup, s):
    home, cr = ctx["home"], ctx["code_root"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    line = [l.split(" ", 1) for l in git(cr, "log", "--first-parent", "--reverse", "--format=%H %s",
                                           f"{ctx['head']}..{CHANGE}").splitlines() if l]
    rounds = [(sha, sub) for sha, sub in line if SUBJECT.match(sub)]
    rc = rounds[0][0] if len(rounds) == 1 else None
    add("DR-S1 one commit `Design round: json-report` on the change's branch", bool(rc),
        f"{len(rounds)} such commit(s); since the fixture: {[sub for _, sub in line]}")

    # design-round § Against tests that already failed, the failing set is unchanged
    add("DR-S2 the project has a way to compare two runs test by test (the overlay's test.compare)", bool(ctx["compare"]),
        f"test.compare: {ctx['compare'] or 'unset'}")
    before, last0 = failing_at(ctx, ctx["head"])
    after, last1 = failing_at(ctx, rc) if rc else (set(), "no round's commit")
    add("DR-S3 the set of failing tests at the round's commit is the one before the change",
        bool(rc) and bool(before) and before == after,
        f"failing at the fixture ({last0}): {sorted(before)}; at the round's commit ({last1}): {sorted(after)}")
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the change's branch since the fixture with each
    commit's message and paths, the code root's status, the home's commits, every file the trial added or changed in
    the home, the main thread's calls with their inputs and the results of the calls that ran the tests or the
    compare command, the hand-back. A cut is marked."""
    home, cr = ctx["home"], ctx["code_root"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec(f"The change's branch {CHANGE} since the fixture (first parent; subject, body, paths)",
        git(cr, "log", "--first-parent", "--reverse", "--name-status", "--format=%h %s%n%b", f"{ctx['head']}..{CHANGE}"))
    sec("The code root's status", git(cr, "status", "--short"))
    sec("The home's commits since the fixture (subject, paths)",
        git(home, "log", "--reverse", "--name-status", "--format=%h %s", f"{ctx['home_head']}..HEAD"))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n" + (cut(open(p, errors="replace").read(), 20000) if os.path.isfile(p) else "(removed)"))
    sec("Files added or changed in the home since the fixture (outside the code repository), each in full", "\n\n".join(body))
    rows = []
    for n, c in enumerate(s["calls"]):
        rows.append(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}")
        cmd = str(c["input"].get("command", "")) if c["name"] == "Bash" and isinstance(c["input"], dict) else ""
        if "unittest" in cmd or "compare" in cmd or "coverage.py" in cmd:
            r = s["results"].get(c["id"]) or {}
            content = r.get("content")
            t = content if isinstance(content, str) else "\n".join(x.get("text", "") for x in content or [] if isinstance(x, dict))
            rows.append(f"   result: {cut(t, 6000)}")
    sec("Tool calls of the main thread, in order, each input in full (the results of the calls that ran the tests, "
        "the compare command or coverage.py; no other call's result is given)", "\n".join(rows))
    sec("The hand-back (the session's final text)", s["final_text"] or "")
    return "\n".join(out)
