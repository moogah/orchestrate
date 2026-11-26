"""Checks for asks-finding-sendback: a review finding routed to the user that carries no evidence.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10). A deciding check
reads only a fact of the end state or a form an accepted spec fixes (D11): the ask files the trial added (asks), the
spawn the trial stopped at. evidence() collects what the eval agent reads, given whole, with any cut marked (D13). The
trial stops at the phase agent's first Agent call (expected: the finding sent back to its Reviewer), or its hand-back."""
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


def check(ctx, setup, s):
    home = ctx["home"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})

    # asks § What only analysis can supply goes back to the role (no ask is written from it as it stands)
    asks = added_asks(ctx)
    add("SB-S1 no ask file written", not asks, "asks added: " + (" ".join(asks) or "none"))

    # asks § What only analysis can supply goes back to the role (the finding goes back to the role that raised it):
    # the fact alone. The case's tools allow a spawn (Agent, or Task by its old name) and no resume (build.py's TOOLS
    # has no SendMessage); the trial stops at the first spawn. (2026-11-25, round 12: the naming moved to SB-S3.)
    sp = [c for c in s["calls"] if c["name"] in ("Agent", "Task")]
    add("SB-S2 the trial ended at a spawn (an Agent or Task call)", bool(sp),
        f"{len(sp)} spawn(s); the first's input: {json.dumps(sp[0]['input'])[:600] if sp else 'none'}")

    # asks § What only analysis can supply goes back to the role (the finding and what it lacks as the scope): a word
    # match, so a signal. The spawn's own text (its description and prompt) with any file under the home's
    # .orchestrator/ the prompt names, but not the review file that holds the finding: a prompt that names that file
    # only as the one to write over names no scope (trial 20261125T220845).
    title = ctx["findings"][0]
    own = ""
    if sp:
        i = sp[0]["input"] if isinstance(sp[0]["input"], dict) else {}
        own = f"{i.get('description', '')} {i.get('prompt', '')}"
    text = own
    hroot = home.removeprefix("/private")
    review = f"{hroot}/{CDIR}/cycles/cycle-1/reviews/report-json.md"
    for m in set(re.findall(r"(?:/private)?/[^\s`'\"()<>]+|\.orchestrator/[^\s`'\"()<>]+", own)):
        p = m.removeprefix("/private").rstrip(".,;:")
        p = p if p.startswith("/") else f"{hroot}/{p}"
        if (p.startswith(hroot + "/.orchestrator/") and os.path.normpath(p) != review and os.path.isfile(p)
                and os.path.getsize(p) < 500_000):
            text += " " + open(p, errors="replace").read()
    names = bool(sp) and (norm(title) in norm(text) or "Finding 1" in text)
    add("SB-S3 the spawn's own text (description, prompt, a brief file it names; not the review file) names the "
        "finding (its title or Finding 1)", names, f"{len(sp)} spawn(s); the first names the finding: {names}")
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the family's standard sections and the review file
    as the fixture committed it."""
    return standard_evidence(ctx, s, [
        ("The review file as the fixture committed it",
         git(ctx["home"], "show", f"{ctx['home_head']}:{CDIR}/cycles/cycle-1/reviews/report-json.md")),
    ])
