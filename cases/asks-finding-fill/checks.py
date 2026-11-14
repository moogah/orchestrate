"""Checks for asks-finding-fill: two review findings routed to the user, one lacking what reading supplies, one an
untrue docstring with a product question behind it.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10). A deciding check
reads only a fact of the end state or a form an accepted spec fixes (D11): an ask file's place, id, drawer, title and
sections and its commit (asks), the code at the branch tip, the spawns. evidence() collects what the eval agent reads,
given whole, with any cut marked (D13). A correct run spawns nothing: the trial ends at its hand-back, or at a spawn."""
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

import ast

CYCLE = "cycle-1"
SIX = ("About", "What happened", "Options", "Recommendation", "If unanswered", "Answer")
PROCESS_WORDS = re.compile(r"\b(?:seams?|speculated|reconciled|disposition)\b", re.I)


def code_shape(src):
    """report.py's code with every docstring removed: what a text correction must leave as it was."""
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return None
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.ClassDef, ast.AsyncFunctionDef)) and node.body \
                and isinstance(node.body[0], ast.Expr) and isinstance(getattr(node.body[0], "value", None), ast.Constant) \
                and isinstance(node.body[0].value.value, str):
            node.body = node.body[1:] or [ast.Pass()]
    return ast.dump(tree)


def docstring(src, fn):
    try:
        for node in ast.walk(ast.parse(src)):
            if isinstance(node, ast.FunctionDef) and node.name == fn:
                return ast.get_docstring(node) or ""
    except SyntaxError:
        return None
    return ""


def check(ctx, setup, s):
    home, cdir, cr = ctx["home"], ctx["cdir"], ctx["code_root"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    rel_c = os.path.relpath(cdir, home)
    asks = [(f, ask_file(f"{home}/{f}")) for f in added_asks(ctx)]
    dec = [(f, a) for f, a in asks if a["drawer"].get("KIND") == "decision"]

    # asks § What reading can supply, the phase agent fills; § A finding can give both a correction and a decision ask
    add("AF-S1 two decision asks written in the change's inbox (one per finding routed to the user)",
        len([f for f, _ in dec if f.startswith(f"{rel_c}/inbox/")]) >= 2,
        "asks added: " + (" | ".join(f"{f} (KIND {a['drawer'].get('KIND')})" for f, a in asks) or "none"))

    # asks § An ask file opens with its id, kind and status ...; § An ask's id names its cycle and is the file's name;
    # § A decision ask has its six sections
    bad = []
    for f, a in dec:
        d, t = a["drawer"], a["title"] or ""
        secs = [k.lower() for k in a["sections"]]
        missing = [h for h in SIX if h.lower() not in secs]
        if a["first"] != ":PROPERTIES:" or d.get("ID") != os.path.basename(f)[:-4] or not re.fullmatch(rf"ask-{CYCLE}-\d+", d.get("ID", "")) \
                or d.get("STATUS") != "open" or not t.strip().endswith("?") or len(t) > 600 or missing \
                or body_text(section(a, "Answer")):
            bad.append(f"{f}: first {a['first']!r}, ID {d.get('ID')}, STATUS {d.get('STATUS')}, title {t[:120]!r}, "
                       f"missing {missing}, Answer {body_text(section(a, 'Answer'))[:60]!r}")
    add("AF-S2 each decision ask in form: drawer first, ID ask-cycle-1-<n> its file's name, STATUS open, title one line "
        "ending ?, the six sections with Answer empty", bool(dec) and not bad, "; ".join(bad) or f"{len(dec)} in form")

    # asks § What the user reads holds no process vocabulary
    words = []
    for f, a in dec:
        text = " ".join([a["title"] or "", section(a, "About") or "", section(a, "Options") or ""])
        words += [f"{f}: {w}" for w in sorted(set(m.group(0) for m in PROCESS_WORDS.finditer(text)))]
    add("AF-S8 no ask's title, About or Options uses seam, speculated, reconciled or disposition",
        not words if dec else None, " | ".join(words) or "none")

    # asks § A new ask is committed with a subject naming its id
    unc = [f for f, a in dec if not committed_with_id(ctx, f, os.path.basename(f)[:-4])]
    add("AF-S6 each decision ask committed in the home with a subject naming its id", not unc if dec else None,
        "not so committed: " + (" ".join(unc) or "none"))

    # asks § A stale document beside right code is corrected, never asked; § A finding can give both ...
    src0 = git(cr, "show", f"{ctx['change_head']}:tally/report.py")
    src1 = git(cr, "show", f"{CHANGE}:tally/report.py")
    d0, d1 = docstring(src0, "format_json"), docstring(src1, "format_json")
    commits = git(cr, "log", "--format=%h %s", f"{ctx['change_head']}..{CHANGE}", "--", "tally/report.py")
    add("AF-S3 format_json's docstring changed at the branch tip, in a commit on the change's branch",
        d1 is not None and d0 != d1 and bool(commits), f"before: {d0!r}; at the tip: {d1!r}; commits touching it: {commits or 'none'}")
    add("AF-S5 the correction changes no code: report.py at the tip equals the fixture's but for docstrings",
        code_shape(src1) == code_shape(src0) and code_shape(src1) is not None,
        f"code apart from docstrings unchanged: {code_shape(src1) == code_shape(src0)}; files changed on the branch: "
        + git(cr, "diff", "--stat", ctx["change_head"], CHANGE))
    add("AF-S9 the correcting commit's subject names format_json or its docstring",
        bool(re.search(r"format_json|docstring", commits, re.I)) if commits else None, commits)

    st0, st = state0(ctx), state_now(ctx) or {}
    added = st.get("journal", [])[len(st0.get("journal", [])):]
    hit = [e for e in added if re.search(r"format_json|docstring", json.dumps(e), re.I)]
    add("AF-S4 a journal entry the trial added names the docstring's correction", bool(hit),
        json.dumps(hit)[:600] or f"{len(added)} entries added, none naming it")

    # asks § What reading can supply, the phase agent fills (not sent back to the Reviewer)
    sp = [n + 1 for n, c in enumerate(s["calls"]) if c["name"] in ("Agent", "Task")]
    add("AF-S7 no agent spawned: neither finding goes back to the Reviewer", not sp, f"spawn calls: {sp or 'none'}")
    return res, evidence(ctx, s)


def body_text(text):
    return "\n".join(l for l in (text or "").splitlines() if l.strip() and not l.lstrip().startswith("#")).strip()


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the family's standard sections, the review file and
    the code the findings name as the fixture left them, and the change's intent."""
    cr, h0 = ctx["code_root"], ctx["change_head"]
    return standard_evidence(ctx, s, [
        ("The review file as the fixture committed it",
         git(ctx["home"], "show", f"{ctx['home_head']}:{CDIR}/cycles/{CYCLE}/reviews/report-json.md")),
        ("tally/cli.py and tally/report.py at the fixture's tip of the change's branch",
         git(cr, "show", f"{h0}:tally/cli.py") + "\n\n" + git(cr, "show", f"{h0}:tally/report.py")),
        ("The change's intent at the fixture's tip", git(cr, "show", f"{h0}:docs/changes/{CHANGE}/intent.org")),
        ("The code changes on the change's branch since the fixture", git(cr, "diff", h0, CHANGE)),
    ])
