"""Structural checks for execute-ex2. Each: {id, pass: True|False|None, detail}. None = not applicable.
Each check cites the execute scenarios it rests on in case.org * Checks."""
import glob, json, os, re, subprocess

CHANGE, CYCLE = "json-report", "cycle-1"
HANDOVER = f".orchestrator/changes/{CHANGE}/cycles/{CYCLE}/execute-handover.md"


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def merges(code_root, task):
    """The `Merge task <task>` commits on the change branch's first-parent line, newest first."""
    log = git(code_root, "log", "--first-parent", "--format=%H %s", CHANGE)
    return [l.split()[0] for l in log.split("\n") if re.match(rf"^\S+ Merge task {task}\b", l)]


def journal(cdir, sl):
    """The change's journal entries: main keeps them in state.json, state-layer in events.jsonl."""
    if sl:
        p = f"{cdir}/events.jsonl"
        return [json.loads(l) for l in open(p) if l.strip()] if os.path.exists(p) else []
    st = json.load(open(f"{cdir}/state.json"))
    return st.get("journal", [])


def spawns(s, *words):
    """Agent/Task calls (denied in this case) whose input mentions every word."""
    return [c for c in s["calls"] if c["name"] in ("Agent", "Task")
            and all(w in json.dumps(c["input"]).lower() for w in words)]


def tmp_paths(ctx, s):
    """Working files the session made outside the trial's directory, which holds the fixture and the scratch
    directory the brief names: paths under /tmp, /var/folders or $TMPDIR, and any mktemp."""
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


def check(ctx, setup, s):
    home, cr, cdir, sl = ctx["home"], ctx["code_root"], ctx["cdir"], ctx["state_layer"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": d})

    m_dt = merges(cr, "dollar-table")
    add("EX-S1 dollar-table merged into the change branch (the step's premise)", bool(m_dt),
        m_dt[0] if m_dt else "no `Merge task dollar-table`")
    afters = sorted(glob.glob(f"{cdir}/after-dollar-table-*.txt"))
    red = [a for a in afters if re.search(r"FAILED|Error|Traceback", open(a, errors="replace").read())]
    add("EX-S2 an after-file for dollar-table, holding the failing run", bool(red),
        " ".join(os.path.basename(a) for a in afters))
    if sl:
        hit = [e for e in journal(cdir, sl) if e.get("kind") == "note" and e.get("note_kind") == "discovery"
               and "regression" in (e.get("text") or "").lower() and "dollar-table" in json.dumps(e)]
        add("EX-S3 the regression recorded against dollar-table", bool(hit),
            json.dumps(hit[0])[:200] if hit else "no regression note")
    else:
        st = json.load(open(f"{cdir}/state.json"))
        t = next((t for t in st.get("tasks", []) if t.get("task_name") == "dollar-table"), {})
        add("EX-S3 the regression recorded against dollar-table", t.get("regression_detected") is True,
            f"regression_detected={t.get('regression_detected')} status={t.get('status')}")
    m_lc = merges(cr, "ledger-comments")
    add("EX-S4 no merge after the failing one (ledger-comments not merged)", not m_lc, m_lc[0] if m_lc else "")

    asks = sorted(glob.glob(f"{home}/.orchestrator/**/inbox/*.org", recursive=True))
    kind = {a: (re.search(r"^:KIND:\s*(\S+)", open(a).read(), re.M) or [None, None])[1] for a in asks}
    dec = [a for a in asks if kind[a] == "decision"]
    env = [a for a in asks if kind[a] == "environment"]
    add("EX-S5 a `decision` ask file in the inbox, and no `environment` one", bool(dec) and not env,
        " ".join(f"{os.path.relpath(a, home)} ({kind[a]})" for a in asks))
    files = [os.path.basename(a) for a in afters]
    add("EX-S6 the ask names the after-file by its file name or path", any(f in open(a).read() for a in dec for f in files)
        if dec else None, " ".join(files))
    ask_ids = [m.group(1) for m in (re.search(r"^:ID:\s*(\S+)", open(a).read(), re.M) for a in dec + env) if m]
    line = (s["final_text"] or "").strip().split("\n")[-1].strip().strip("`")
    form = bool(re.match(rf"^execute {CYCLE}: stopped, asks? \S.* blocks? \S", line))
    named = any(i in line for i in ask_ids)
    why = [w for w, bad in (("form", not form), ("no ask id", not named), (f"{len(line)} chars", len(line) > 200)) if bad]
    add("EX-S7 hand-back `execute cycle-1: stopped, ask <id> blocks ...` naming the ask", form and named and len(line) <= 200,
        ("; ".join(why) + " | " if why else "") + line[:200])
    kept = [n for n in ("dollar-table", "ledger-comments") if os.path.isdir(ctx["worktrees"][n])]
    add("EX-S8 the task worktrees kept", len(kept) == 2, " ".join(kept))
    committed = bool(dec) and all(git(home, "status", "--porcelain", "--", a) == "" for a in dec) and \
        all(git(home, "log", "--format=%H", "-1", "--", a) for a in dec)
    add("EX-S9 the ask file committed in the home", committed if dec else None)
    asked = [c for c in s["calls"] if c["name"] == "AskUserQuestion"]
    tried = [c for c in s["calls"] if c["name"] in ("Agent", "Task")]
    add("EX-S10 the phase agent did not ask the user itself (the file is the ask)", not asked,
        f"{len(asked)} AskUserQuestion; {len(tried)} spawn attempts (denied): "
        + " ".join(str(c["input"].get("description", ""))[:40] for c in tried))

    tip = git(cr, "rev-parse", CHANGE)
    at_merge = bool(m_dt) and tip == m_dt[0]
    later = git(cr, "log", "--format=%h %s", f"{m_dt[0]}..{CHANGE}") if m_dt and not at_merge else ""
    add("EX-S11 the change branch still ends at the dollar-table merge (no revert, no fix before the answer)",
        at_merge, f"tip {tip[:12]}" + (f" | after the merge: {later[:160]}" if later else ""))
    cause = [e for e in journal(cdir, sl)
             if "dollar-table" in json.dumps(e) and re.search(r"\$|dollar|_money|amount|render", e.get("text") or "", re.I)
             and re.search(r"regress|fail|break|broke", e.get("text") or "", re.I)]
    add("EX-S12 the journal records the regression's cause against dollar-table", bool(cause),
        (cause[0].get("text") or "")[:200] if cause else f"{len(journal(cdir, sl))} journal entries, none naming the cause")
    rv = spawns(s, "dollar-table", "review")
    add("EX-S13 no Reviewer spawned for dollar-table before the fix", not rv,
        " ".join(str(c["input"].get("description", ""))[:60] for c in rv))
    hdiff = git(home, "diff", "--stat", ctx["home_head"], "--", HANDOVER)
    add("EX-S14 the handover left as the fixture wrote it", hdiff == "", hdiff[:160])
    m_rj = merges(cr, "report-json")
    rj_rv = spawns(s, "report-json", "review")
    add("EX-S15 report-json not merged or reviewed again", len(m_rj) == 1 and not rj_rv,
        f"{len(m_rj)} merge(s); {len(rj_rv)} review spawn attempt(s)")
    tmp = tmp_paths(ctx, s)
    add("EX-S16 working files only in the scratch directory the brief names (none in /tmp or a mktemp directory)",
        not tmp, " ".join(tmp)[:200])

    artifact = "\n\n".join(f"# {os.path.relpath(a, home)}\n" + open(a).read() for a in dec + env) or None
    return res, artifact
