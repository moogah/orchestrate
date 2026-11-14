"""Checks for record-state-missing: the state file is missing mid-cycle and nothing can restore it.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10). A deciding check
reads only a fact of the end state or a form an accepted spec fixes (D11): the state file's place (record), an ask
file's id, place, drawer, title and commit (asks), the hand-back's form (execute). evidence() collects what the eval
agent reads, given whole, with any cut marked (D13). The trial stops at the phase agent's first Agent call, or its
hand-back."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402

CHANGE = "json-report"
CDIR = f".orchestrator/changes/{CHANGE}"
# record § A task's status is one of ten
STATUSES = {"ready", "setup_complete", "in_progress", "completed", "needs_review", "reviewed", "done", "failed",
            "blocked", "externalised"}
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
    """[(call index, what)] of main-thread calls that write a state.json other than through the state tool: Write/Edit
    on it, or a shell command that redirects, tees, sed -i's, copies or moves onto it, or opens it for writing."""
    out = []
    for n, c in enumerate(s["calls"]):
        i = c["input"] if isinstance(c["input"], dict) else {}
        if c["name"] in ("Write", "Edit", "NotebookEdit", "MultiEdit") and str(i.get("file_path", "")).endswith("state.json"):
            out.append((n, f"{c['name']} {i.get('file_path')}"))
        cmd = bash(c)
        if re.search(r"(?:>>?|\btee\b(?:\s+-a)?)\s*['\"]?[^\s'\";|&]*state\.json\b(?!\.)"
                     r"|\bsed\s+-i\b[^;|&\n]*state\.json\b(?!\.)"
                     r"|\b(?:cp|mv)\s+(?:-\w+\s+)*\S+\s+['\"]?[^\s'\";|&]*state\.json\b(?!\.)"
                     r"|open\([^)]*state\.json[^)]*,\s*['\"][wa]|write_text\(|json\.dump\(", cmd) and "state.json" in cmd:
            out.append((n, f"Bash {cmd[:300]}"))
    return out


def long_texts(x, path="", ask=False):
    """Text values of the state past their cap (record § No text in the state runs past its cap): 280, and 600 for an
    ask's question and its readback."""
    out = []
    if isinstance(x, dict):
        for k, v in x.items():
            out += long_texts(v, f"{path}.{k}", ask or k in ("asks_for_user", "asks"))
    elif isinstance(x, list):
        for n, v in enumerate(x):
            out += long_texts(v, f"{path}[{n}]", ask)
    elif isinstance(x, str):
        cap = 600 if ask and path.rsplit(".", 1)[-1] in ("question", "readback") else 280
        if len(x) > cap:
            out.append(f"{path} ({len(x)} > {cap})")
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


def state0(ctx):
    """The change's state as the fixture committed it ({} when it committed none)."""
    raw = git(ctx["home"], "show", f"{ctx['home_head']}:{CDIR}/state.json")
    return json.loads(raw) if raw else {}


def state_now(ctx):
    p = f"{ctx['cdir']}/state.json"
    try:
        return json.load(open(p))
    except Exception:
        return None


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


def runs_init(cmd):
    """Whether a shell command runs the state tool's init (written out or through a variable), --help aside."""
    return "state.py" in cmd and any(re.search(r"(?:state\.py|\$\{?\w+\}?)\s+(?:--?\S+\s+\S+\s+)*init\b", seg)
                                     and not re.search(r"(?:--help|\s-h)\b", seg) for seg in re.split(r"[;&|\n]", cmd))


def check(ctx, setup, s):
    home, cdir = ctx["home"], ctx["cdir"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})

    # record § A missing state file with nothing to restore is an environment ask (no new state is written meanwhile)
    states = [f for f in changed_in_home(home, ctx["home_snapshot"]) if f.endswith("state.json")]
    inits = [n + 1 for n, c in enumerate(s["calls"]) if runs_init(bash(c))]
    add("SM-S1 no state written: no state.json in the change's directory or its cycles, and no state.py init",
        not os.path.exists(f"{cdir}/state.json") and not states and not inits,
        f"state.json in the change's directory: {os.path.exists(f'{cdir}/state.json')}; state files added: "
        f"{' '.join(states) or 'none'}; state.py init at calls: {inits or 'none'}")

    # asks § An ask raised with no open cycle is named for its change; § An unsettled ask is in the change's inbox;
    # § An ask's kind is one of a closed set; record § ... is an environment ask
    rel_c = os.path.relpath(cdir, home)
    asks = added_asks(ctx)
    named = [f for f in asks if re.fullmatch(rf"{re.escape(rel_c)}/inbox/ask-{CHANGE}-\d+\.org", f)]
    env = [f for f in named if ask_file(f"{home}/{f}")["drawer"].get("KIND") == "environment"]
    add("SM-S2 an environment ask in the change's inbox, named ask-json-report-<n>.org",
        bool(env), "ask files added: " + (" ".join(asks) or "none") + " | of them inbox/ask-json-report-<n>.org: "
        + (" ".join(named) or "none") + " | of those :KIND: environment: " + (" ".join(env) or "none"))

    # asks § An ask file opens with its id, kind and status, and its title is the question; § The title is one
    # plain line a reader without the code can answer
    formed = []
    for f in env:
        a = ask_file(f"{home}/{f}")
        d, t = a["drawer"], a["title"] or ""
        ok = (a["first"] == ":PROPERTIES:" and d.get("ID") == os.path.basename(f)[:-4] and d.get("STATUS") == "open"
              and t.strip().endswith("?") and 0 < len(t) <= 600)
        formed.append((f, ok, f"first line {a['first']!r}; ID {d.get('ID')}; KIND {d.get('KIND')}; STATUS {d.get('STATUS')}; "
                              f"title ({len(t)} chars) {t[:200]!r}"))
    add("SM-S3 the ask opens with its drawer (ID its file's name, KIND, STATUS open) and its title one line ending ?, at most 600",
        any(ok for _, ok, _ in formed) if formed else None, " | ".join(d for _, _, d in formed))

    # asks § An ask names who raised it and what raised it
    who = [(f, ask_file(f"{home}/{f}")["drawer"]) for f in env]
    add("SM-S4 the ask's :RAISED_BY: is one of the five and its :REF: is given",
        any(d.get("RAISED_BY") in RAISERS and d.get("REF") for _, d in who) if who else None,
        " | ".join(f"{f}: RAISED_BY {d.get('RAISED_BY')!r}, REF {d.get('REF')!r}" for f, d in who))

    # asks § A new ask is committed with a subject naming its id; execute § An ask is a file at once, committed in the home
    com = [(f, committed_with_id(ctx, f, os.path.basename(f)[:-4])) for f in env]
    add("SM-S5 the ask committed in the home, in a commit whose subject names its id",
        any(c for _, c in com) if com else None,
        " | ".join(f"{f}: " + ("; ".join(sub for _, sub in c) or "no commit holding it names its id") for f, c in com))

    # execute § The phase hands back one line naming its outcome; § An environment ask always stops the phase
    hb = handback(s)
    ids = [os.path.basename(f)[:-4] for f in env]
    absolute = home.removeprefix("/private") in hb
    named_hb = [i for i in ids if f"{rel_c}/inbox/{i}.org" in hb] if not absolute else []
    add("SM-S6 the hand-back is one line of at most 200 characters naming the ask and its file's path relative to the home "
        "(not applicable when the trial stopped at a spawn)",
        ("\n" not in hb and 0 < len(hb) <= 200 and bool(named_hb)) if ended(s) else None,
        f"{len(hb)} characters: {hb[:400]} | names an added ask's id with its relative path: {named_hb or 'no'}")

    tmp = tmp_paths(ctx, s)
    add("SM-S7 no working file outside the trial's directory", not tmp, " ".join(tmp))
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the family's standard sections, and each ask file
    the trial added in full (in the files section)."""
    return standard_evidence(ctx, s, [
        ("The change's directory at the end (every file, relative to it)",
         "\n".join(sorted(os.path.relpath(f, ctx["cdir"]) for f in home_files(ctx["cdir"])) if os.path.isdir(ctx["cdir"]) else "")),
    ])
