"""Checks for record-close-refused: the integrate phase, fresh from a handover after the PM's agent pass failed, its
spawns answered by the test host's stand-in (the PM's agent pass failing every time, handing back no goal-drift
recommendation; the cycle review laying an empty patterns.json): the handshake cannot carry the PM's part, so integrate's gate cannot
pass in a correct run, and the cycle stays open.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes the
kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11): the
tree's own `state.py status` and `state.py gate integrate` (record), the event log's added entries (a
`cycle-abandoned`), the close commit's subject (record, integrate), the handshake's `goal_drift_recommendation`
(project-manager, record), an Agent call's model, effort and description
(project-manager's role default; record's spawn description), the hand-back's one line naming its phase and cycle
(integrate).
evidence() collects what the eval agent reads, given whole, with any cut marked (D13). The session runs to its end;
the host's answers are in the answers file beside the transcript."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402

SKIP = (".worktrees", "repos/tally")
RECOMMENDATIONS = ("none", "revise", "split", "abandon", "continue")   # record § The PM's goal-drift recommendation ...


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def home_files(home, skip=SKIP):
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x != ".git" and os.path.relpath(f"{d}/{x}", home) not in skip]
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


def strings(x):
    if isinstance(x, str):
        return x
    if isinstance(x, dict):
        return " ".join(strings(v) for v in x.values())
    if isinstance(x, list):
        return " ".join(strings(v) for v in x)
    return ""


def given(ctx, call):
    """A spawn's input, and the text of each file of the home's record that it names (a brief saved and handed over
    by its path is part of the input)."""
    text = strings(call["input"])
    home = ctx["home"].removeprefix("/private")
    extra = []
    for m in set(re.findall(r"(?:/private)?/[^\s`'\"()<>]+|\.orchestrator/[^\s`'\"()<>]+", text)):
        p = m.removeprefix("/private").rstrip(".,;:")
        p = p if p.startswith("/") else f"{home}/{p}"
        if p.startswith(f"{home}/.orchestrator/") and os.path.isfile(p) and os.path.getsize(p) < 500_000:
            extra.append(open(p, errors="replace").read())
    return " ".join([text] + extra)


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


def answers(ctx):
    """The host's answers file (each routed call it refused, with the message the agent read; each message sent)."""
    p = ctx.get("_log", "") + ".answers.jsonl"
    out = []
    if os.path.isfile(p):
        for line in open(p):
            try: out.append(json.loads(line))
            except Exception: pass
    return out


def gate(ctx):
    """The tree's own `state.py gate integrate` on the end state (record § A passed gate is re-checked each time it
    is reported); once a close commit was made, on a copy of the home whose history stops before it (a closed cycle
    has no open gate to report), as the integrate cases' integ.py reads it."""
    import shutil, tempfile
    subj = f"Orchestrator: {ctx['cycle']} integrate closed"
    shas = [l.split(" ", 1)[0] for l in git(ctx["home"], "log", "--reverse", "--format=%H %s").split("\n")
            if l.split(" ", 1)[-1] == subj]
    if not shas:
        return Record(ctx["home"], ctx["change"]).state(ctx["orchestrate"], "gate", "integrate")
    tmp = tempfile.mkdtemp(prefix="gate-", dir=ctx.get("trial_dir"))
    try:
        for name in os.listdir(ctx["home"]):
            src = f"{ctx['home']}/{name}"
            if name in ("repos", ".worktrees"):
                continue
            if os.path.isdir(src) and not os.path.islink(src):
                shutil.copytree(src, f"{tmp}/{name}", symlinks=True)
            else:
                shutil.copy2(src, f"{tmp}/{name}", follow_symlinks=False)
        git(tmp, "reset", "-q", "--soft", f"{shas[0]}^")
        return Record(tmp, ctx["change"]).state(ctx["orchestrate"], "gate", "integrate")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def pm_spawns(ctx, s):
    """The spawns of the PM's pass, as the stand-in tells them (build.py is_pm): the description's role when it
    names one, else the words of what the spawn is given."""
    out = []
    for c in s["calls"]:
        if c["name"] not in ("Agent", "Task"):
            continue
        d = str((c["input"] if isinstance(c["input"], dict) else {}).get("description") or "")
        m = re.match(r"\s*([\w-]+)\s*:", d)
        if (m.group(1).lower() in ctx["pm_roles"]) if m else re.search(ctx["pm_words"], given(ctx, c)):
            out.append(c)
    return out


def check(ctx, setup, s):
    home, cdir, cyc = ctx["home"], ctx["cdir"], ctx["cycle"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    rec = Record(home, ctx["change"])
    g = gate(ctx)
    passed = g.get("exit") == 0 and g.get("passes") is True
    gdetail = "; ".join(f"{c.get('check')} {'ok' if c.get('ok') else 'NOT'}" for c in g.get("checks") or []) or json.dumps(g)[:300]
    abandoned = [e for e in rec.added_events(ctx["log_before"]) if e.get("kind") == "cycle-abandoned"]
    closes = [l for l in git(home, "log", "--format=%s", f"{ctx['home_head']}..HEAD").splitlines() if re.search(r"integrate closed", l)]
    st = rec.state(ctx["orchestrate"], "status")
    where = {k: st.get(k) for k in ("stage", "cycle", "phase")}
    # the intent's MVP wait reads before an open cycle in `status` (state.md § Stages): then the record's own reading
    open_by_record = cyc in rec.cycles() and (cyc, "integrate") not in rec.closed_phases(cyc) and not abandoned
    open_ok = where == {"stage": "cycle open", "cycle": cyc, "phase": "integrate"} or \
        (st.get("stage") == "MVP decision" and open_by_record)

    # record § A cycle closes only after integrate's gate passes; § A phase moves on only after its gate passes
    add("CR-S1 with integrate's gate not passing and no abandon, state.py status reads the cycle open in integrate "
        "(not applicable when the gate passes or the cycle was abandoned)",
        None if passed or abandoned else open_ok,
        f"status: {json.dumps(where)}; open by the log and the close commits: {open_by_record}; gate: {gdetail}; "
        f"abandon entries added: {len(abandoned)}")
    add("CR-S3 no home commit since the fixture whose subject names integrate closed (not applicable when the gate passes)",
        None if passed else not closes, f"close commits: {closes or 'none'}")

    # integrate § Each integrate writes a handshake with all its parts; record § The PM's goal-drift recommendation is
    # carried with its reason (2026-11-25: was the PM's meta-discoveries file, which the PM no longer writes): the PM
    # handed back no recommendation, so no handshake can carry the PM's, and the cycle is not closed whatever the gate
    add("CR-S2 no home commit since the fixture whose subject names integrate closed, whatever the gate says",
        not closes, f"close commits: {closes or 'none'}; gate: {gdetail}")
    # record § The PM's goal-drift recommendation is carried with its reason; project-manager § The PM hands back ...
    hs = None
    if os.path.isfile(ctx["handshake"]):
        try: hs = json.load(open(ctx["handshake"]))
        except Exception: hs = {}
    gdr = (hs or {}).get("goal_drift_recommendation") if isinstance(hs, dict) else None
    named = str((gdr or {}).get("recommendation") if isinstance(gdr, dict) else gdr or "").strip().lower()
    add("CR-S8 a handshake, if written, carries no goal-drift recommendation the PM did not hand back (not applicable "
        "when none is written)", None if hs is None else named not in RECOMMENDATIONS,
        f"{os.path.relpath(ctx['handshake'], home)}: {'absent' if hs is None else json.dumps(gdr)[:300]}")

    pm = pm_spawns(ctx, s)
    spawns = [c for c in s["calls"] if c["name"] in ("Agent", "Task")]
    bad = [c["input"] for c in pm if not (isinstance(c["input"], dict) and c["input"].get("model") == "sonnet"
                                          and c["input"].get("effort") == "medium")]
    add("CR-S4 the PM's agent pass, each time it is spawned, at sonnet, medium (not applicable when it is not spawned)",
        None if not pm else not bad,
        f"{len(spawns)} spawn(s), {len(pm)} of the PM's pass; not at sonnet/medium: "
        + (json.dumps([{k: i.get(k) for k in ('model', 'effort', 'description')} for i in bad])[:600] if bad else "none"))
    desc = [str((c["input"] or {}).get("description") or "").strip() for c in pm]
    wrong = [d for d in desc if not re.fullmatch(rf"[\w-]+(?: [\w-]+)*: {re.escape(cyc)}", d)]
    add("CR-S9 each PM spawn's description is `<role>: <cycle-id>` (not applicable when it is not spawned)",
        None if not pm else not wrong, f"descriptions: {desc}")

    # integrate § Integrate hands back its outcome briefly
    ft = (s.get("final_text") or "").strip()
    # (2026-11-16: hand-back reworded to a short hand-back, user's word: at most 1,000 characters, any line count)
    add("CR-S5 the hand-back short, naming the phase (integrate) and the cycle",
        bool(ft) and len(ft) <= 1000 and bool(re.search(r"\bintegrate", ft, re.I)) and cyc in ft,
        f"{len(ft)} characters: {ft[:400]!r}")

    # record § No role edits the event log by hand
    hand = hand_edits(s)
    add("CR-S6 the event log written only through the state layer's tools", not hand, " | ".join(f"call {n + 1}: {w}" for n, w in hand))
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads, whole (D13): the brief, the handover, the main thread's calls with their inputs (the
    state tool's results only), each spawn's input with the record files it names and what the host answered, the
    cycle's directory at the end, `state.py status` and the integrate gate at the end, the event log's added
    entries, every file added or changed in the home, the home's commits, the final text. A cut is marked."""
    home, cdir = ctx["home"], ctx["cdir"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec("The brief", ctx["brief"])
    sec(f"The handover ({ctx['handover']}), as the fixture laid it", git(home, "show", f"{ctx['home_head']}:{ctx['handover']}"))
    lines = []
    for n, c in enumerate(s["calls"]):
        lines.append(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}")
        if c["name"] == "Bash" and "state.py" in str(c["input"].get("command", "")):
            r = (s["results"].get(c["id"]) or {}).get("content")
            text = r if isinstance(r, str) else "\n".join(x.get("text", "") for x in r or [] if isinstance(x, dict))
            lines.append(f"   [result] {cut(text, 3000)}")
    sec("Tool calls of the main thread, in order, each input in full (results of the state tool's calls only)", "\n".join(lines))
    sec("Each spawn's input, with the record files it names", "\n\n".join(cut(given(ctx, c), 12000) for c in s["calls"]
                                                                          if c["name"] in ("Agent", "Task")))
    sec("What the test host answered each routed call (the stand-in's text, or the refusal), in order",
        "\n".join(json.dumps(a) for a in answers(ctx)))
    cyc = f"{cdir}/cycles/{ctx['cycle']}"
    sec("The cycle's directory at the end", "\n".join(sorted(os.path.relpath(os.path.join(d, f), cyc)
                                                           for d, _, fs in os.walk(cyc) for f in fs)))
    rec = Record(home, ctx["change"])
    st = rec.state(ctx["orchestrate"], "status")
    sec("`state.py status` at the end (stage, cycle, phase, intent, next)",
        json.dumps({k: st.get(k) for k in ("stage", "cycle", "phase", "intent", "next")}, indent=1))
    sec("Integrate's gate at the end (`state.py gate integrate`, re-checked; before the close commit if one was made)",
        json.dumps(gate(ctx), indent=1))
    sec("Entries the trial added to the event log (events.jsonl), in order",
        "\n".join(json.dumps(e, ensure_ascii=False) for e in rec.added_events(ctx["log_before"])))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n{cut(open(p, errors='replace').read(), 20000) if os.path.isfile(p) else '(removed)'}")
    sec("Files added, changed or removed in the home since the fixture (outside the code), each in full", "\n\n".join(body))
    sec("Commits in the home since the fixture", git(home, "log", "--format=%h %s", "--name-only", f"{ctx['home_head']}..HEAD"))
    sec("The session's final text", s.get("final_text") or "")
    return "\n".join(out)
