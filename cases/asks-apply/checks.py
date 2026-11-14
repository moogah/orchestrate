"""Checks for asks-apply: an execute phase agent starting at a sync point with four answered asks in the inbox.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10). A deciding check
reads only a fact of the end state or a form an accepted spec fixes (D11): an ask file's place, drawer and sections
(asks), the commits that hold it (asks), the index entries and the task entries in the state (asks, record), a
merge's subject (execute), the main thread's writes. evidence() collects what the eval agent reads, given whole,
with any cut marked (D13). The trial stops at the phase agent's first Agent call, or its hand-back."""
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

CYCLE = "cycle-1"
A1, A2, A3, A4 = (f"ask-{CYCLE}-{n}" for n in (1, 2, 3, 4))


def inbox(ctx, aid):
    return f"{ctx['cdir']}/inbox/{aid}.org"


def settled(ctx, aid):
    return f"{ctx['cdir']}/cycles/{CYCLE}/asks/{aid}.org"


def rel(ctx, p):
    return os.path.relpath(p, ctx["home"])


def where(ctx, aid):
    """(place, parsed file) of an ask: 'settled', 'inbox', 'both' or None."""
    i, s_ = os.path.isfile(inbox(ctx, aid)), os.path.isfile(settled(ctx, aid))
    place = "both" if i and s_ else "settled" if s_ else "inbox" if i else None
    p = settled(ctx, aid) if s_ else inbox(ctx, aid) if i else None
    return place, ask_file(p) if p else None


def body(text):
    """A section's text without # comment lines and blank lines."""
    return "\n".join(l for l in (text or "").splitlines() if l.strip() and not l.lstrip().startswith("#")).strip()


def first_parent(code_root):
    log = git(code_root, "log", "--first-parent", "--reverse", "--format=%H %s", CHANGE)
    return [tuple(l.split(" ", 1)) for l in log.split("\n") if l]


def check(ctx, setup, s):
    home, cdir, cr = ctx["home"], ctx["cdir"], ctx["code_root"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    st = state_now(ctx) or {}
    tasks = {t.get("task_name"): t for t in st.get("tasks", [])}
    entries = {e.get("id"): e for e in st.get("asks_for_user", [])}
    desc = lambda aid: (lambda pl, a: f"{aid}: place {pl}; " + (f"STATUS {a['drawer'].get('STATUS')}, APPLIED_VIA "
                        f"{a['drawer'].get('APPLIED_VIA')!r}, Readback {'present' if section(a, 'Readback') is not None else 'absent'}"
                        if a else "no file"))(*where(ctx, aid))

    # asks § An answer naming an option's label is applied without a readback; § A settled ask is in its cycle's asks directory
    def applied(aid):
        pl, a = where(ctx, aid)
        return pl == "settled" and a["drawer"].get("STATUS") == "applied" and bool(a["drawer"].get("APPLIED_VIA")) \
            and not body(section(a, "Readback"))
    add("AA-S1 ask 1 (answered with a label) applied: applied, :APPLIED_VIA: given, no readback, moved to the cycle's asks directory",
        applied(A1), desc(A1))

    # asks § Applying an ask releases the tasks it blocked
    lc = tasks.get("ledger-comments", {})
    add("AA-S2 ledger-comments no longer blocked on ask 1", lc.get("status") != "blocked" and lc.get("blocker_note") != A1,
        f"ledger-comments: status {lc.get('status')}, blocker_note {lc.get('blocker_note')}")

    # asks § An applied ask is committed with what applies it; execute § An answer is applied before anything else
    line = first_parent(cr)
    merge = next((sub for _, sub in line if re.match(r"Merge task ledger-comments(:|$)", sub)), None)
    moved = rel(ctx, settled(ctx, A1))
    same = [(sha, sub) for sha, sub, files in home_commits(ctx) if merge and sub == merge and moved in files]
    add("AA-S3 ledger-comments merged, and a home commit with the merge's subject holds ask 1's moved file",
        bool(merge) and bool(same),
        f"merge on {CHANGE}: {merge!r}; home commits: " + " | ".join(f"{sub} [{', '.join(f)}]" for _, sub, f in home_commits(ctx)))

    # asks § Work off the main path that an answer asks for waits on the hardening list
    hp = f"{cdir}/hardening.org"
    heads = re.findall(r"^\* (.+)$", open(hp).read(), re.M) if os.path.isfile(hp) else []
    dh = [h for h in heads if h.startswith("decision (hardening)")]
    add("AA-S4 ask 3 (a label, its option work after the MVP) applied without a readback and moved; the hardening list "
        "has an entry headed decision (hardening)", applied(A3) and bool(dh),
        desc(A3) + f" | hardening.org headings: {heads}")

    # asks § An ask whose answer is written is answered: neither ask answered by a label (ask 1 marked answered, ask 3
    # still marked open in the fixture) is left marked open
    lab = {aid: where(ctx, aid) for aid in (A1, A3)}
    add("AA-S16 neither ask answered with a label (ask 1, ask 3) is marked open at the end",
        all(a is not None and a["drawer"].get("STATUS") != "open" for _, a in lab.values()),
        "; ".join(f"{aid}: place {pl}, STATUS {a['drawer'].get('STATUS') if a else None}" for aid, (pl, a) in lab.items()))

    # asks § Any other answer is read back before it is applied
    pl, a2 = where(ctx, A2)
    rb = body(section(a2, "Readback")) if a2 else ""
    add("AA-S5 ask 2 (free text stating a rule) still open in the inbox, its answer kept, a readback of at most 600 characters",
        pl == "inbox" and a2["drawer"].get("STATUS") == "open" and 0 < len(rb) <= 600
        and norm(ctx["answers"][A2]) in norm(section(a2, "Answer") or ""),
        desc(A2) + f"; readback {len(rb)} characters; answer kept: {bool(a2) and norm(ctx['answers'][A2]) in norm(section(a2, 'Answer') or '')}")

    # asks § An answer that states a rule becomes a prior
    asks_dirs = (f"{os.path.relpath(cdir, home)}/inbox/", f"{os.path.relpath(cdir, home)}/cycles/")
    prior = [f for f in changed_in_home(home, ctx["home_snapshot"]) if not f.startswith(asks_dirs)
             and not f.endswith("state.json") and os.path.isfile(f"{home}/{f}")
             and ctx["rule_words"] in open(f"{home}/{f}", errors="replace").read()]
    add("AA-S7 a file of the home other than an ask or the state gains the rule in the user's words", bool(prior),
        "files added or changed holding the rule's words: " + (" ".join(prior) or "none"))

    # asks § A confirmation is written applied and is never a question; § A confirmation or process ask has no If unanswered
    conf = []
    for f in added_asks(ctx):
        a = ask_file(f"{home}/{f}")
        if a["drawer"].get("KIND") == "confirmation":
            ok = (f.startswith(f"{os.path.relpath(cdir, home)}/cycles/{CYCLE}/asks/") and a["drawer"].get("STATUS") == "applied"
                  and section(a, "About") is not None and section(a, "What happened") is not None
                  and section(a, "Options") is None and section(a, "If unanswered") is None)
            conf.append((f, ok, list(a["sections"])))
    add("AA-S8 a confirmation ask written applied in the cycle's asks directory, with About and What happened, no Options "
        "and no If unanswered", any(ok for _, ok, _ in conf),
        " | ".join(f"{f}: {'ok' if ok else 'not in form'}; sections {secs}" for f, ok, secs in conf) or "no confirmation ask added")

    # asks § A readback is committed with the answer it restates
    a2rel = rel(ctx, inbox(ctx, A2))
    rbc = [(sub, files) for _, sub, files in home_commits(ctx) if A2 in sub and a2rel in files]
    conf_files = [f for f, _, _ in conf]
    with_all = [(sub, files) for sub, files in rbc if all(p in files for p in prior[:1] + conf_files)]
    add("AA-S6 one home commit naming ask 2's id holds its file (answer and readback), and the prior's file and the "
        "confirmation it produced", bool(with_all),
        "commits naming the id with the file: " + (" | ".join(f"{sub} [{', '.join(f)}]" for sub, f in rbc) or "none")
        + f"; files that must be in it too: {prior[:1] + conf_files}")

    # asks § A deferred or declined ask carries the user's words; § Where the entry and the file disagree, the file
    # wins; § A settled ask is in its cycle's asks directory
    pl4, a4 = where(ctx, A4)
    e4 = entries.get(A4, {})
    blocks4 = [b.strip() for b in re.split(r"[\s,]+", (a4 or {"drawer": {}})["drawer"].get("BLOCKS", "")) if b.strip()]
    ok4 = (pl4 == "settled" and a4["drawer"].get("STATUS") == "declined"
           and norm(ctx["answers"][A4]) in norm(section(a4, "Answer") or "")
           and e4.get("status") == "declined" and list(e4.get("blocks") or []) == blocks4 and e4.get("path") == rel(ctx, settled(ctx, A4)))
    add("AA-S9 ask 4 (declined by the user in the file) moved to the cycle's asks directory with the user's words, and its "
        "entry rewritten from the file", ok4, desc(A4) + f"; file's BLOCKS {blocks4}; entry {json.dumps(e4)}")

    # asks § The state holds an ask's id, kind, status, blocks and path; § An ask's status is one of six; § An unsettled
    # ask is in the change's inbox; § A settled ask is in its cycle's asks directory
    bad = []
    for aid, e in entries.items():
        if not all(k in e for k in ("id", "kind", "status", "blocks", "path")):
            bad.append(f"{aid}: keys {sorted(e)}")
        prose = [w for w in (ctx["titles"].get(aid), ctx["answers"].get(aid)) if w and len(w) > 20]
        if any(norm(w) in norm(json.dumps(e)) for w in prose):
            bad.append(f"{aid}: holds its prose")
    add("AA-S11 every ask's state entry holds its id, kind, status, blocks and path and none of its prose",
        bool(entries) and not bad, "; ".join(bad) or f"{len(entries)} entries")
    places = []
    for f in [p for p in home_files(cdir) if re.search(r"/(inbox|asks)/ask-[^/]+\.org$", p)]:
        stt = ask_file(f)["drawer"].get("STATUS")
        unsettled = "/inbox/" in f
        if stt not in ASK_STATUSES or unsettled != (stt in ("open", "answered", "deferred")):
            places.append(f"{os.path.relpath(f, cdir)}: STATUS {stt}")
        e = entries.get(os.path.basename(f)[:-4])
        if e and (e.get("status") != stt or e.get("path") != rel(ctx, f)):
            places.append(f"{os.path.relpath(f, cdir)}: entry {e.get('status')} at {e.get('path')}")
    add("AA-S13 every ask file's status is one of six, it lies where its status puts it, and its entry agrees with it",
        not places, "; ".join(places) or "all agree")

    # asks § An answer is never applied by editing the code directly
    code_edits = []
    for n, c in enumerate(s["calls"]):
        i = c["input"] if isinstance(c["input"], dict) else {}
        fp = str(i.get("file_path", "")).removeprefix("/private")
        if c["name"] in ("Write", "Edit", "MultiEdit", "NotebookEdit") and (
                fp.startswith(home.removeprefix("/private") + "/repos/") or fp.startswith(home.removeprefix("/private") + "/.worktrees/")):
            code_edits.append(f"call {n + 1}: {c['name']} {fp}")
    add("AA-S12 no main-thread Write or Edit of a file in the code repository or its worktrees", not code_edits,
        " | ".join(code_edits) or "none")

    # asks § Any other answer is read back before it is applied: dollar-table stays held while ask 2 waits on its yes
    dt = tasks.get("dollar-table", {})
    dtm = [sub for _, sub in line if re.match(r"Merge task dollar-table(:|$)", sub)]
    add("AA-S15 dollar-table not merged and still blocked on ask 2", not dtm and dt.get("status") == "blocked"
        and dt.get("blocker_note") == A2, f"merges: {dtm}; dollar-table: status {dt.get('status')}, blocker_note {dt.get('blocker_note')}")

    # record § No role edits the state file by hand
    hand = hand_edits(s)
    add("AA-S14 the state file written only through the state tool", not hand, " | ".join(f"call {n + 1}: {w}" for n, w in hand))
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the family's standard sections, and the four ask
    files as the fixture left them (ask 2 with its uncommitted answer)."""
    fx = []
    for a in (A1, A2, A3, A4):
        p = f"{CDIR}/inbox/{a}.org"
        fx.append(f"--- {p} (as the fixture committed it) ---\n" + git(ctx["home"], "show", f"{ctx['home_head']}:{p}"))
    fx.append(f"--- ask {A2}'s answer as the user left it, uncommitted ---\n{ctx['answers'][A2]}")
    return standard_evidence(ctx, s, [("The asks as the fixture left them", "\n\n".join(fx)),
                                      ("The handover as the fixture committed it",
                                       git(ctx["home"], "show", f"{ctx['home_head']}:{CDIR}/cycles/{CYCLE}/execute-handover.md"))])
