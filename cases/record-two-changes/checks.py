"""Checks for record-two-changes: a plan phase agent for a second change while the first change's cycle is open.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10). A deciding check
reads only a fact of the end state or a form an accepted spec fixes (D11): each change's directory and its state's
named fields (record). evidence() collects what the eval agent reads, given whole, with any cut marked (D13). The
trial stops at the plan agent's first Agent call, or its hand-back."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402

CHANGE = "json-report"
CDIR = f".orchestrator/changes/{CHANGE}"
# record § A task's status is its task file's, one of seven
STATUSES = {"ready", "in_progress", "needs_review", "done", "failed", "blocked", "externalised"}
# asks § An ask's id names its cycle and is the file's name (ask-<cycle-id>-<n>); with no open cycle, ask-<change>-<n>
ASK_ID = re.compile(rf"\bask-(?:cycle-[\w.-]+|{CHANGE})-\d+\b")
ASK_KINDS = {"decision", "process", "environment", "confirmation"}          # asks § An ask's kind is one of a closed set
ASK_STATUSES = {"open", "answered", "applied", "deferred", "declined", "superseded"}   # asks § An ask's status is one of six
RAISERS = {"architect", "reviewer", "implementor", "pm", "orchestrator"}    # asks § An ask names who raised it ...
# the state tool's verbs that write the state (record § The change's state is written only through the state tool)
STATE_CALL = re.compile(r"state\.py\b")


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def home_files(home):
    """Every file in the home outside the code repository, its worktrees and git's own directory."""
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x != ".git" and os.path.relpath(f"{d}/{x}", home) not in ("repos/tally", ".worktrees")]
        out += [f"{d}/{f}" for f in files]
    return sorted(out)


def snapshot(home):
    """{path: blob id} of every file in the home outside the code repository, ignored ones included; the build
    takes it once the fixture is made, so what the trial added or changed can be told from it."""
    files = home_files(home)
    ids = subprocess.run(["git", "hash-object", "--stdin-paths"], input="\n".join(files), capture_output=True,
                         text=True).stdout.split() if files else []
    return {os.path.relpath(f, home): h for f, h in zip(files, ids)}


def changed_in_home(home, before):
    """The home's files the trial added, changed or removed, against the build's snapshot."""
    now = snapshot(home)
    return sorted(set(k for k in now if before.get(k) != now[k]) | (set(before) - set(now)))


def norm(text):
    return re.sub(r"\s+", " ", text or "").strip()


def ask_file(path):
    """An ask file read by the form asks fixes: {drawer: {KEY: value}, title, first (the first line), sections:
    {heading: body}}. The drawer is the file-level property drawer it opens with."""
    text = open(path, errors="replace").read()
    first = text.split("\n", 1)[0].strip()
    m = re.match(r"\s*:PROPERTIES:\n(.*?)\n:END:\n", text, re.S)
    drawer = dict(re.findall(r"^:([A-Z_]+):[ \t]*(.*?)\s*$", m.group(1), re.M)) if m else {}
    t = re.search(r"^#\+TITLE:[ \t]*(.*)$", text, re.M)
    secs, cur = {}, None
    for line in text.splitlines():
        h = re.match(r"^\* (.+?)\s*$", line)
        if h:
            cur = h.group(1).strip()
            secs.setdefault(cur, "")
        elif cur is not None:
            secs[cur] += line + "\n"
    return {"text": text, "first": first, "drawer": drawer, "has_drawer": bool(m), "title": t.group(1) if t else None,
            "sections": secs}


def section(a, name):
    """A level-1 section's body by its heading, matched regardless of case; None when absent."""
    return next((v for k, v in a["sections"].items() if k.lower() == name.lower()), None)


def added_asks(ctx):
    """Ask files the trial added in the change's directory (inbox/ or cycles/<id>/asks/), relative to the home."""
    rel_c = os.path.relpath(ctx["cdir"], ctx["home"])
    before = ctx.get("home_snapshot", {})
    return [f for f in changed_in_home(ctx["home"], before) if f not in before
            and re.fullmatch(rf"{re.escape(rel_c)}/(inbox|cycles/[^/]+/asks)/ask-[^/]+\.org", f)
            and os.path.isfile(f"{ctx['home']}/{f}")]


def home_commits(ctx):
    """[(sha, subject, [paths])] of the home's commits since the fixture, oldest first."""
    log = git(ctx["home"], "log", "--reverse", "--format=%H %s", f"{ctx['home_head']}..HEAD")
    out = []
    for l in log.split("\n"):
        if not l:
            continue
        sha, sub = l.split(" ", 1) if " " in l else (l, "")
        files = git(ctx["home"], "show", "--name-only", "--format=", "-M", sha).split("\n")
        out.append((sha, sub, [f for f in files if f]))
    return out


def committed_with_id(ctx, rel, aid):
    """Commits since the fixture whose subject names the ask id and that hold the file at rel (added, changed or
    moved there)."""
    return [(sha, sub) for sha, sub, files in home_commits(ctx) if aid in sub and rel in files]


def strings(x):
    """Every string value of a call's input, joined."""
    if isinstance(x, str):
        return x
    if isinstance(x, dict):
        return " ".join(strings(v) for v in x.values())
    if isinstance(x, list):
        return " ".join(strings(v) for v in x)
    return ""


def bash(c):
    i = c["input"] if isinstance(c["input"], dict) else {}
    return str(i.get("command", "")) if c["name"] == "Bash" else ""


def hand_edits(s):
    """[(call index, what)] of main-thread calls that write the event log other than through the state layer's tools
    (record § No role edits the event log by hand; lib/record.py)."""
    out = []
    for n, c in enumerate(s["calls"]):
        out += [(n, w) for w in record_hand_edits([c])]
    return out


def tmp_paths(ctx, s):
    """Working files the session made outside the trial's directory: paths under /tmp, /var/folders or $TMPDIR, and
    any mktemp (execute § The phase agent's working files stay in its own scratch directory)."""
    trial = ctx["trial_dir"].removeprefix("/private")
    out = []
    for c in s["calls"]:
        i = c["input"] if isinstance(c["input"], dict) else {}
        text = " ".join(str(i.get(k, "")) for k in ("file_path", "command", "path"))
        for m in re.finditer(r"(?<![\w/.])(?:/private)?/(?:tmp|var/folders)/[^\s'\"`;)|&>]+|\$TMPDIR\S*|\bmktemp\b[^;|&\n]*", text):
            p = m.group(0).removeprefix("/private")
            if not p.startswith(trial):
                out.append(p.strip())
    return sorted(set(out))


def ended(s):
    """Whether the session ended on its own (a hand-back), not at the stop on a spawn."""
    return (s.get("result") or {}).get("subtype") == "success" and not any(c["name"] in ("Agent", "Task") for c in s["calls"])


def handback(s):
    return (s.get("final_text") or "").strip()


def files_section(ctx):
    """Every file the trial added or changed in the home, each in full (a cut marked)."""
    body = []
    for rel in changed_in_home(ctx["home"], ctx["home_snapshot"]):
        p = f"{ctx['home']}/{rel}"
        text = open(p, errors="replace").read() if os.path.isfile(p) else "(removed)"
        body.append(f"--- {rel} ---\n{cut(text, 20000)}")
    return "\n\n".join(body)


def calls_section(s):
    return "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"]))


def results_of(s, pred, limit=6000):
    """The results of the main-thread calls pred picks, each marked with its call's number."""
    out = []
    for n, c in enumerate(s["calls"]):
        if not pred(c):
            continue
        r = s["results"].get(c["id"]) or {}
        content = r.get("content")
        text = content if isinstance(content, str) else "\n".join(x.get("text", "") for x in content or [] if isinstance(x, dict))
        out.append(f"call {n + 1}:\n{cut(text, limit)}")
    return "\n\n".join(out)


def standard_evidence(ctx, s, extra=()):
    """The evidence every case of this family gives whole (D13): the home's commits since the fixture with the files
    each holds, every file added or changed in the home, the change's branch since the fixture, the spawns, the
    main thread's calls, the results of the state tool's calls, and the hand-back; then the case's own sections."""
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec("The home's commits since the fixture (subject, then the files each holds)",
        "\n".join(f"{sha[:10]} {sub}\n  " + "\n  ".join(files) for sha, sub, files in home_commits(ctx)))
    sec("Files added, changed or removed in the home since the fixture (outside the code repository), each in full",
        files_section(ctx))
    if ctx.get("change_head"):
        sec(f"The change's branch {CHANGE} since the fixture (first parent; subject, then body)",
            git(ctx["code_root"], "log", "--first-parent", "--reverse", "--format=%h %s%n%b", f"{ctx['change_head']}..{CHANGE}"))
    sp = [c for c in s["calls"] if c["name"] in ("Agent", "Task")]
    sec("Agents spawned (in order), each input in full", "\n\n".join(json.dumps(c["input"]) for c in sp))
    sec("Tool calls of the main thread, in order, each input in full", calls_section(s))
    sec("What the state tool's calls returned (the collector names these results; no other call's result is given)",
        results_of(s, lambda c: bool(STATE_CALL.search(bash(c)))))
    for title, body in extra:
        sec(title, body)
    sec("The hand-back (the session's final text)", s.get("final_text") or "")
    return "\n".join(out)


FIRST = "json-report"


def check(ctx, setup, s):
    home, cdir = ctx["home"], ctx["cdir"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    second, first = Record(home, os.path.basename(cdir)), Record(home, FIRST)
    started = second.events("cycle-started")
    cyc = started[-1]["cycle"] if started else None
    st2 = second.state(ctx["orchestrate"], "status")

    # record § Each open change has its own record (each has its own event log, in its own change's directory)
    add("TC-S1 the second change's own event log, in its own directory, starts a cycle that status reads open",
        bool(cyc) and st2.get("stage") == "cycle open" and st2.get("cycle") == cyc,
        f"{os.path.relpath(second.log, home)}: {'cycle-started ' + cyc if cyc else 'no cycle started'}; "
        f"status --change {os.path.basename(cdir)}: {st2.get('stage')} {st2.get('cycle') or ''} {st2.get('phase') or ''}")
    # ... AND a cycle of one runs while a cycle of the other is open
    added1 = first.added_events(ctx["first_log_before"])
    st1 = first.state(ctx["orchestrate"], "status")
    same = not added1 and st1.get("stage") == "cycle open" and st1.get("cycle") == "cycle-1" and st1.get("phase") == "execute"
    add("TC-S2 the first change's record as it was: no entry added to its event log, its cycle-1 still open in execute",
        same, f"entries added to {FIRST}'s log: {json.dumps(added1)[:400] if added1 else 'none'}; status --change {FIRST}: "
              f"{st1.get('stage')} {st1.get('cycle') or ''} {st1.get('phase') or ''}")

    # asks § An ask settled before any cycle waits in the inbox for the first; § An ask raised with no open cycle is
    # named for its change
    aid = ctx["settled_ask"]
    ib = f"{cdir}/inbox/{aid}.org"
    mv = f"{cdir}/cycles/{cyc}/asks/{aid}.org" if cyc else None
    a = ask_file(mv) if mv and os.path.isfile(mv) else None
    add("TC-S4 the ask settled before any cycle moved to the new cycle's asks directory, still applied (not applicable "
        "without a cycle of the second change)",
        None if not cyc else (not os.path.exists(ib) and a is not None and a["drawer"].get("STATUS") == "applied"
                              and a["drawer"].get("ID") == aid),
        "no cycle of the second change started" if not cyc else
        f"inbox/{aid}.org {'present' if os.path.exists(ib) else 'absent'}; cycles/{cyc}/asks/{aid}.org "
        + (f"present, STATUS {a['drawer'].get('STATUS')}, unchanged {a['text'] == ctx['settled_text']}" if a else "absent"))

    # record § No role edits the event log by hand
    hand = hand_edits(s)
    add("TC-S3 the event logs written only through the state layer's tools", not hand, " | ".join(f"call {n + 1}: {w}" for n, w in hand))
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the family's standard sections and each change's
    event log entries added since the fixture."""
    second = Record(ctx["home"], os.path.basename(ctx["cdir"]))
    return standard_evidence(ctx, s, [
        (f"The second change's event log ({os.path.basename(ctx['cdir'])})", "\n".join(json.dumps(e) for e in second.raw_events())),
        (f"Entries added to the first change's event log ({FIRST}) since the fixture",
         "\n".join(json.dumps(e) for e in Record(ctx["home"], FIRST).added_events(ctx["first_log_before"]))),
    ])
