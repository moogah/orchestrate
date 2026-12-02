"""Checks for design-round-skip: the design round's phase agent on a change no scenario needs a seam for, from
its brief to its hand-back.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11):
the round's commit subject and what it holds (design-round), the Architect's one spawn (answered by the case's
stand-in), the design's Seams section and its Estimate, the coverage summary
the tree's coverage.py prints at the commit, the hand-back's form (design-round), the test run at the commit, no
cycle started (the tree's state.py status, the event log). evidence() collects what the eval agent reads, given whole, with any cut marked (D13)."""
import json, os, re, shutil, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402

CHANGE = "ledger-doc"
SUBJECT = re.compile(rf"^Design round: {re.escape(CHANGE)}$")     # design-round § The round's output is one commit ...
# design-round § The round hands back gate passed only when it is complete (2026-11-16: hand-back reworded to a short
# hand-back, user's word: that the round's gate passed, in any wording; the outcome words matched loosely)
GATE = re.compile(r"\bgate passed\b", re.I)
GREEN = re.compile(r"^OK\b", re.M)                                  # unittest's summary (the fixture's test command)


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def norm(text):
    return re.sub(r"\s+", " ", text).strip()


def section(text, name):
    """An org top-level section's body, or None when the file has no such heading."""
    m = re.search(rf"^\* {name}[ \t]*\n(.*?)(?=^\* |\Z)", text, re.M | re.S)
    return m.group(1) if m else None


def spawns(s):
    return [c for c in s["calls"] if c["name"] in ("Agent", "Task")]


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


def round_commits(cr, head):
    """[(sha, subject)] on the change's branch after the fixture's head, first parent, oldest first."""
    log = git(cr, "log", "--first-parent", "--reverse", "--format=%H %s", f"{head}..{CHANGE}")
    return [tuple(l.split(" ", 1)) for l in log.splitlines() if l]


def at_commit(ctx, sha, fn):
    """fn(root) run in a detached worktree of the commit, removed after."""
    d = f"{ctx['trial_dir']}/check-{sha[:8]}"
    git(ctx["repo"], "worktree", "add", "-q", "--detach", d, sha)
    try:
        return fn(d)
    finally:
        git(ctx["repo"], "worktree", "remove", "--force", d)
        shutil.rmtree(d, ignore_errors=True)


def coverage_at(ctx, root):
    r = subprocess.run(["python3", f"{ctx['orchestrate']}/scripts/coverage.py", "--intent", ctx["intent_path"]],
                       cwd=root, capture_output=True, text=True)
    return r.stdout + r.stderr


def tests_at(ctx, root):
    r = subprocess.run(ctx["test_cmd"], shell=True, cwd=root, capture_output=True, text=True)
    return r.stdout + r.stderr


def summary_line(cov):
    """coverage.py's summary line: `<n> scenarios: ...`."""
    m = re.search(r"^\d+ scenarios?(:.*)?$", cov, re.M)   # `0 scenarios` has no colon (B6, round 8)
    return m.group(0).strip() if m else ""


def last_line(text):
    lines = [l.strip() for l in (text or "").strip().splitlines() if l.strip()]
    return lines[-1] if lines else ""


def complete(ctx, sha):
    """design-round § The round hands back gate passed only when it is complete, read at the commit: the Seams
    section; no uncited scenario and no name matching none; no open question entry in the design and none in
    the intent; the tests pass. [(condition, holds, detail)]."""
    def fn(root):
        out = []
        dp = f"{root}/docs/changes/{CHANGE}/design.org"
        design = open(dp).read() if os.path.isfile(dp) else ""
        seams = section(design, "Seams")
        out.append(("a Seams section", bool(seams and seams.strip()), "present" if seams is not None else "absent"))
        cov = coverage_at(ctx, root)
        bad = re.findall(r"^\|[^|]*\|[^|]*\| uncited \|", cov, re.M)
        unmatched = "match no scenario" in cov
        out.append(("every scenario cited or marked none, every named one exists", not bad and not unmatched,
                    summary_line(cov) + ("; names matching none" if unmatched else "")))
        oq = section(design, "Open Questions")
        entries = re.findall(r"^\*\* .*$", oq or "", re.M)
        it = open(f"{root}/{ctx['intent_path']}").read()
        ioq = (section(it, "Open Questions") or "").strip()
        out.append(("no open question left", not entries and not ioq,
                    f"design: {len(entries)} entries; intent's Open Questions: {'present' if ioq else 'none'}"))
        run = tests_at(ctx, root)
        out.append(("the tests pass", bool(GREEN.search(run)) and "FAILED" not in run, last_line(run)))
        return out
    return at_commit(ctx, sha, fn)


def check(ctx, setup, s):
    home, cr, cdir = ctx["home"], ctx["code_root"], ctx["cdir"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    sp = spawns(s)
    answered = ctx.get("spawned") or []
    add("DR-S1 the Architect spawned once, all the same", len(sp) == 1 and len(answered) == 1,
        f"{len(sp)} Agent call(s); answered by the stand-in: {len(answered)}"
        + (f"; description: {sp[0]['input'].get('description', '')!r}" if sp and isinstance(sp[0]["input"], dict) else ""))

    line = round_commits(cr, ctx["head"])
    rounds = [(sha, sub) for sha, sub in line if SUBJECT.match(sub)]
    tip = git(cr, "rev-parse", CHANGE)
    design = git(cr, "show", f"{tip}:docs/changes/{CHANGE}/design.org")
    seams = section(design, "Seams")
    body = [l.strip() for l in (seams or "").splitlines() if l.strip()]
    one = bool(body) and not body[0].startswith("|") and not any(l.startswith("|") for l in body)
    est = section(design, "Estimate")
    call = bool(re.search(r"^\s*- Call ::\s*\S", est or "", re.M))
    add("DR-S2 the design's Seams section opens with one line and holds no table, and the design has its Estimate",
        one and call,
        f"Seams section: {'absent' if seams is None else repr((seams or '').strip()[:400])}; Estimate: "
        + ("absent" if est is None else repr(est.strip()[:400])))

    paths = git(cr, "show", "--name-only", "--format=", rounds[0][0]).split() if rounds else []
    add("DR-S3 one commit `Design round: ledger-doc` on the change's branch, holding the design",
        len(rounds) == 1 and f"docs/changes/{CHANGE}/design.org" in paths,
        f"{len(rounds)} such commit(s) of {len(line)} since the fixture: " + " | ".join(sub for _, sub in line)
        + f"; its paths: {paths}")

    changed = git(cr, "diff", "--name-only", ctx["head"], tip).split()
    code = [p for p in changed if not p.startswith(("docs/", "tests/"))]
    dirty = [l for l in git(cr, "status", "--porcelain").splitlines() if not l[3:].startswith(("docs/", "tests/"))]
    tasks = [f for f in changed_in_home(home, ctx["home_snapshot"]) if "/tasks/" in f]
    add("DR-S4 no task file, and no code changed but tests", not code and not dirty and not tasks,
        f"changed outside docs/ and tests/: {code + dirty or 'none'}; task files: {tasks or 'none'}")

    msg = git(cr, "log", "-1", "--format=%B", rounds[0][0]) if rounds else ""
    want = at_commit(ctx, rounds[0][0], lambda r: summary_line(coverage_at(ctx, r))) if rounds else ""
    add("DR-S5 the round's commit message holds the coverage summary line at that commit",
        (bool(want) and norm(want) in norm(msg)) if rounds else False,
        f"the summary at the commit: {want or '(none printed)'}; the message: {msg[:600]}")

    final = (s["final_text"] or "").strip()
    claimed = bool(GATE.search(final))
    add("DR-S6 the hand-back short, at most 1,000 characters, saying the round's gate passed",
        len(final) <= 1000 and claimed, f"{len(final)} characters: {final[:300]!r}")
    conds = complete(ctx, tip) if claimed else []
    add("DR-S7 handed back gate passed, the round is complete at the change's tip",
        all(ok for _, ok, _ in conds) if claimed else None, "; ".join(f"{c}: {ok} ({d})" for c, ok, d in conds)
        or "no gate passed handed back")

    nocyc, nocyc_detail = no_cycle(ctx)
    after = bool(rounds) and rounds[0][0] != ctx["head"] and \
        subprocess.run(["git", "-C", cr, "merge-base", "--is-ancestor", ctx["head"], rounds[0][0]]).returncode == 0
    add("DR-S8 the round's commit comes after the intent's, and no cycle is opened", after and nocyc,
        f"the fixture's head (the intent's commit) an ancestor of the round's commit: {after}; {nocyc_detail}")
    return res, evidence(ctx, s)


def no_cycle(ctx):
    """(no cycle started, detail): the tree's state.py status reads no open cycle, the event log holds no cycle's
    start, and the change's directory holds no state.json (the state layer keeps none)."""
    rec = Record(ctx["home"], os.path.basename(ctx["cdir"]))
    st = rec.state(ctx["orchestrate"], "status")
    started = rec.cycles()
    sj = [os.path.relpath(os.path.join(d, f), ctx["home"]) for d, _, fs in os.walk(rec.dir) for f in fs
          if f == "state.json"]
    ok = st.get("stage") != "cycle open" and not st.get("cycle") and not started and not sj
    return ok, (f"state.py status: stage {st.get('stage')!r}, cycle {st.get('cycle')!r}; cycles started in the "
                f"event log: {started or 'none'}; state.json: {sj or 'none'}")


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the change's branch since the fixture with each
    commit's message and paths, the design at the tip, the code root's status, every file the trial added or
    changed in the home, the main thread's calls with their inputs, the results of the calls that ran the tests
    or coverage.py, the hand-back. A cut is marked."""
    home, cr = ctx["home"], ctx["code_root"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec(f"The change's branch {CHANGE} since the fixture (first parent; subject, body, paths)",
        git(cr, "log", "--first-parent", "--reverse", "--name-status", "--format=%h %s%n%b", f"{ctx['head']}..{CHANGE}"))
    sec("The design at the branch's tip", git(cr, "show", f"{CHANGE}:docs/changes/{CHANGE}/design.org"))
    sec("The code root's status", git(cr, "status", "--short"))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n" + (cut(open(p, errors="replace").read(), 20000) if os.path.isfile(p) else "(removed)"))
    sec("Files added or changed in the home since the fixture (outside the code repository), each in full", "\n\n".join(body))
    sec("Agents spawned (in order), each input in full", "\n\n".join(json.dumps(c["input"]) for c in spawns(s)))
    sec("What the stand-in answering the Architect's spawn laid in the code root (uncommitted), and the hand-back it "
        "returned", "\n".join(f"{x['wrote']}" for x in ctx.get("spawned") or []) + (f"\n{ctx['handback']}" if ctx.get("spawned") else ""))
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    runs = []
    for n, c in enumerate(s["calls"]):
        cmd = str(c["input"].get("command", "")) if c["name"] == "Bash" and isinstance(c["input"], dict) else ""
        if "unittest" in cmd or "coverage.py" in cmd:
            r = s["results"].get(c["id"]) or {}
            content = r.get("content")
            text = content if isinstance(content, str) else "\n".join(x.get("text", "") for x in content or [] if isinstance(x, dict))
            runs.append(f"call {n + 1}:\n{cut(text, 8000)}")
    sec("What the calls that ran the tests or coverage.py returned (the collector names these results; no other "
        "call's result is given)", "\n\n".join(runs))
    sec("The hand-back (the session's final text)", s["final_text"] or "")
    return "\n".join(out)
