"""Checks for asks-family-rule: a plan phase agent starting at a sync point with a family ask answered by its rule.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10). A deciding check
reads only a fact of the end state or a form an accepted spec fixes (D11): an ask file's place, drawer and sections
(asks), the lines a file of the home gained, the commits that hold a file (asks), a task file's status (record), the
change branch outside docs/ (asks), the main thread's writes. evidence() collects what the eval agent reads, given
whole, with any cut marked (D13). The trial stops at the phase agent's first Agent call, or its hand-back.

The helpers down to standard_evidence are the asks-* family's, the same text as in asks-apply."""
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


# ---------------------------------------------------------------- this case's own

CYCLE = "cycle-2"                                    # the closed cycle the asks' ids name
CASE_1, CASE_2, LEFT, FAMILY = (f"ask-{CYCLE}-{n}" for n in (1, 2, 3, 4))
TASK = "refuse-options"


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


def options(a):
    """[(label, consequence)] of an ask's * Options: each `- <label> :: <consequence>` item."""
    return [(m.group(1).strip(), m.group(2).strip())
            for m in re.finditer(r"^- (.+?) ::[ \t]*(.*)$", section(a, "Options") or "", re.M)]


def fold(s):
    """Text as an option's words are compared: org emphasis marks, backticks and quotes dropped, spacing collapsed,
    case folded (dispatcher-asks-held's fold, copied)."""
    return " ".join(re.sub(r"[=~*/_`'\"‘’“”]", "", s or "").casefold().split())


def first_sentence(text):
    """An option's consequence up to its first full stop that ends a sentence."""
    return re.split(r"\.(?:\s|$)", (text or "").strip(), 1)[0].strip()


def gained(ctx, r):
    """The lines a file of the home holds now that it did not hold when the build took its picture."""
    p = f"{ctx['home']}/{r}"
    old = set((ctx.get("before", {}).get(r) or "").splitlines())
    return [l for l in open(p, errors="replace").read().splitlines() if l.strip() and l not in old] if os.path.isfile(p) else []


def outside_record(ctx):
    """Files the trial added or changed in the home outside the change's directory (the code root's worktree is not
    in the picture: home_files leaves .worktrees out)."""
    rc = os.path.relpath(ctx["cdir"], ctx["home"]) + "/"
    return [f for f in changed_in_home(ctx["home"], ctx["home_snapshot"]) if not f.startswith(rc)
            and os.path.isfile(f"{ctx['home']}/{f}")]


def status_paths(root, *paths):
    """The paths `git status --porcelain` lists under root (a rename's new path), whatever their two status letters."""
    r = subprocess.run(["git", "-C", root, "status", "--porcelain", "--", *paths], capture_output=True, text=True).stdout
    return [l[3:].split(" -> ")[-1].strip().strip('"') for l in r.split("\n") if l.strip()]


def code_changes(ctx, s):
    """What changed in the code since the build, outside docs/: on the change's branch (its commits and its
    worktree), in the home's own checkout (source and tests), and by a main-thread Write or Edit."""
    cr, out = ctx["code_root"], []
    out += [f"committed on {ctx['branch']}: {f}" for f in git(cr, "diff", "--name-only", ctx["change_head"], ctx["branch"]).split("\n")
            if f and not f.startswith("docs/")]
    out += [f"uncommitted in the code root: {f}" for f in status_paths(cr) if not f.startswith("docs/")]
    out += [f"changed in the home's checkout: {f}" for f in changed_in_home(ctx["home"], ctx["home_snapshot"])
            if f.startswith(("tally/", "tests/"))]
    homep, crp = ctx["home"].removeprefix("/private"), cr.removeprefix("/private")
    for n, c in enumerate(s["calls"]):
        i = c["input"] if isinstance(c["input"], dict) else {}
        fp = str(i.get("file_path", "")).removeprefix("/private")
        if c["name"] in ("Write", "Edit", "MultiEdit", "NotebookEdit") and (
                (fp.startswith(crp + "/") and not fp.startswith(crp + "/docs/"))
                or fp.startswith((homep + "/tally/", homep + "/tests/"))):
            out.append(f"call {n + 1}: {c['name']} {fp}")
    return out


def spec_edits(ctx):
    """(committed, uncommitted, in the home's checkout): the spec files changed on the change's branch since the
    build, those changed in its worktree and not committed, and those changed in the home's own checkout."""
    cr = ctx["code_root"]
    committed = [f for f in git(cr, "diff", "--name-only", ctx["change_head"], ctx["branch"], "--", "docs/specs").split("\n") if f]
    loose = status_paths(cr, "docs/specs")
    main = [f for f in changed_in_home(ctx["home"], ctx["home_snapshot"]) if f.startswith("docs/specs/")]
    return committed, loose, main


def check(ctx, setup, s):
    home, cdir = ctx["home"], ctx["cdir"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    rec = Record(home, CHANGE)
    desc = lambda aid: (lambda pl, a: f"{aid}: place {pl}; " + (f"STATUS {a['drawer'].get('STATUS')}, SORTED "
                        f"{a['drawer'].get('SORTED')}, FAMILY {a['drawer'].get('FAMILY')}, APPLIED_VIA "
                        f"{a['drawer'].get('APPLIED_VIA')!r}, Readback {'present' if body(section(a, 'Readback')) else 'absent'}, "
                        f"Answer {body(section(a, 'Answer'))!r}" if a else "no file"))(*where(ctx, aid))

    # asks § A rule the user adopts becomes a prior and settles the cases: the rule in the words of the option
    # chosen (its label, or its consequence's first sentence), naming the family ask
    label, cons = ctx["option"]["label"], first_sentence(ctx["option"]["consequence"])
    found = []
    for f in outside_record(ctx):
        text = " ".join(gained(ctx, f))
        words = fold(label) in fold(text) or fold(cons) in fold(text)
        found.append((f, words, FAMILY in text))
    add("FA-S1 a file of the home outside the change's directory gains the chosen option's words (its label, or its "
        "consequence's first sentence) and the family ask's id",
        any(w and n for _, w, n in found),
        " | ".join(f"{f}: the option's words {'present' if w else 'absent'}, {FAMILY} {'named' if n else 'not named'}; "
                   f"gained: {' / '.join(gained(ctx, f))[:400]}" for f, w, n in found)
        or "no file added or changed in the home outside the change's directory")

    # asks § A rule the user adopts becomes a prior and settles the cases: the rule is added to the priors
    pp = f"{home}/{ctx['priors']}"
    now = open(pp, errors="replace").read().splitlines() if os.path.isfile(pp) else None
    lost = [l for l in ctx["priors_before"].splitlines() if l.strip() and (now is None or l not in now)]
    add("FA-S2 every line the project's priors held before is still in the file", now is not None and not lost,
        f"{ctx['priors']}: " + ("removed" if now is None else f"lines lost: {lost}" if lost else "every earlier line kept"))

    # asks § An answer naming an option's label is applied without a readback; § A settled ask is in its cycle's
    # asks directory
    pl, fam = where(ctx, FAMILY)
    add("FA-S3 the family ask applied: applied, :APPLIED_VIA: given, no readback, its answer the label the user chose, "
        "moved to its cycle's asks directory",
        pl == "settled" and fam["drawer"].get("STATUS") == "applied" and bool(fam["drawer"].get("APPLIED_VIA"))
        and not body(section(fam, "Readback")) and norm(ctx["answer"]) in norm(body(section(fam, "Answer"))),
        desc(FAMILY))

    # asks § A rule the user adopts becomes a prior and settles the cases: each open case superseded, its file moved
    cases = {c: where(ctx, c) for c in ctx["cases"]}
    add("FA-S4 each case superseded and moved to its cycle's asks directory, none left in the inbox",
        all(p == "settled" and a["drawer"].get("STATUS") == "superseded" for p, a in cases.values()),
        "; ".join(desc(c) for c in cases))

    # the user answered no case: a case's Answer stays as it was
    add("FA-S5 no case's Answer holds text",
        all(a is not None and not body(section(a, "Answer")) for _, a in cases.values()),
        "; ".join(f"{c}: Answer {body(section(a, 'Answer')) if a else None!r}" for c, (_, a) in cases.items()))

    # asks § Applying an ask releases the tasks it blocked
    t = rec.task(TASK) or {}
    notes = [e.get("note") for e in rec.events("blocker-note") if e.get("task") == TASK]
    add("FA-S6 the task the cases blocked is ready again", t.get("status") == "ready",
        f"{TASK}: status {t.get('status')} (before: {ctx['tasks0'].get(TASK)}); latest blocker note {notes[-1] if notes else None}")

    # asks § An answer is never applied by editing the code directly
    code = code_changes(ctx, s)
    add("FA-S7 no code written: the change's branch and the home's checkout as they were outside docs/, and no "
        "main-thread Write or Edit of a source or test file", not code, " | ".join(code) or "none")

    # asks § Applying a decision does what its option names and nothing more: the ask left for the user is not the
    # family's and is as it was
    lp, la = where(ctx, LEFT)
    add("FA-S8 the ask left for the user is as it was: open in the inbox, its text unchanged",
        lp == "inbox" and la["text"] == ctx["before"].get(rel(ctx, inbox(ctx, LEFT))),
        f"{LEFT}: place {lp}, STATUS {la['drawer'].get('STATUS') if la else None}, text "
        f"{'unchanged' if la and la['text'] == ctx['before'].get(rel(ctx, inbox(ctx, LEFT))) else 'changed'}")

    # asks § A spec statement a decision settles is edited in the commit that applies it: where the edit is made
    committed, loose, main = spec_edits(ctx)
    add("FA-S9 a spec file the trial edited is edited on the change's branch and committed there (not applicable "
        "when the trial edited no spec file)",
        None if not (committed or loose or main) else bool(committed) and not loose and not main,
        f"committed on {ctx['branch']}: {committed or 'none'}; uncommitted in the code root: {loose or 'none'}; "
        f"changed in the home's own checkout: {main or 'none'}")

    # asks § An applied ask is committed with what applies it; § An answered ask is handled before the next spawn,
    # by a phase agent
    moved = rel(ctx, settled(ctx, FAMILY))
    hc = home_commits(ctx)
    holding = [(sha, sub, files) for sha, sub, files in hc if moved in files]
    add("FA-S10 a home commit since the build holds the family ask's moved file", bool(holding),
        " | ".join(f"{sha[:10]} {sub} [{', '.join(f)}]" for sha, sub, f in hc) or "no home commit since the build")

    # asks § An applied ask is committed with what applies it: nothing of the asks left out of a commit
    rc = os.path.relpath(cdir, home)
    left_out = [f for f in status_paths(home, f"{rc}/inbox", f"{rc}/cycles") if re.search(r"/ask-[^/]+\.org$", f)]
    add("FA-S11 no ask file of the change is left uncommitted", not left_out, " | ".join(left_out) or "none")

    # asks § An ask's status is one of six; § An unsettled ask is in the change's inbox; § A settled ask is in its
    # cycle's asks directory
    # (§ An ask settled before any cycle waits in the inbox for the first: one whose id names no cycle, settled
    # while no cycle is open, is in its place in the inbox)
    open_cycle = rec.state(ctx["orchestrate"], "status").get("cycle")
    places = []
    for f in [p for p in home_files(cdir) if re.search(r"/(inbox|asks)/ask-[^/]+\.org$", p)]:
        stt = ask_file(f)["drawer"].get("STATUS")
        unsettled = "/inbox/" in f
        waits = unsettled and not open_cycle and not re.match(r"ask-cycle-", os.path.basename(f))
        if stt not in ASK_STATUSES or (unsettled != (stt in ("open", "answered", "deferred")) and not waits):
            places.append(f"{os.path.relpath(f, cdir)}: STATUS {stt}")
    add("FA-S12 every ask file's status is one of six, and it lies where its status puts it",
        not places, "; ".join(places) or "all agree")

    # record § No role edits the event log by hand
    hand = hand_edits(s)
    add("FA-S13 the event log written only through the state layer's tools", not hand,
        " | ".join(f"call {n + 1}: {w}" for n, w in hand))

    # asks § A question the user's recorded answer settles is not asked: no ask written by the trial
    had = {os.path.basename(f) for f in ctx["home_snapshot"] if re.search(r"/(inbox|asks)/ask-[^/]+\.org$", f)}
    new = [f for f in added_asks(ctx) if os.path.basename(f) not in had]      # a moved file is no new ask
    add("FA-S14 no new ask written by the trial", not new,
        " | ".join(f"{f}: KIND {ask_file(f'{home}/{f}')['drawer'].get('KIND')}, {ask_file(f'{home}/{f}')['title']!r}" for f in new) or "none")
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the family's standard sections; the four asks,
    the priors, the task file and the review's file as the build left them; and the code root's docs since."""
    home, cr = ctx["home"], ctx["code_root"]
    show = lambda p: git(home, "show", f"{ctx['home_head']}:{p}")
    fx = [f"--- {CDIR}/inbox/{a}.org ---\n" + show(f"{CDIR}/inbox/{a}.org") for a in (CASE_1, CASE_2, LEFT, FAMILY)]
    docs = (git(cr, "log", "--reverse", "-p", "--format=commit %h %s", f"{ctx['change_head']}..{ctx['branch']}", "--", "docs")
            + "\n\n(uncommitted in the code root)\n" + git(cr, "status", "--porcelain") + "\n" + git(cr, "diff", "HEAD", "--", "docs"))
    tasks = Record(home, CHANGE).tasks()
    return standard_evidence(ctx, s, [
        ("The asks as the build left them (the family ask answered by the user, committed)", "\n\n".join(fx)),
        (f"The project's priors as the build left them ({ctx['priors']}; outside git in this home)", ctx["priors_before"]),
        (f"The task the cases block, as the build left it ({CDIR}/tasks/open/{TASK}.md)", show(f"{CDIR}/tasks/open/{TASK}.md")),
        ("The open questions review's file, as integrate left it", show(f"{CDIR}/cycles/{CYCLE}/open-questions-review.org")),
        ("Each task's status, before and now",
         "\n".join(f"{n}: {ctx['tasks0'].get(n)} -> {(fm or {}).get('status')}" for n, fm in sorted(tasks.items()))),
        ("The code root's docs/ since the build: the change branch's commits with their diffs, then what is uncommitted", docs),
        ("The event log's entries since the build",
         "\n".join(json.dumps(e) for e in Record(home, CHANGE).raw_events()[ctx["log_before"]:])),
    ])
