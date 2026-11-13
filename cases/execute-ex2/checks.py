"""Checks for execute-ex2: a regression the intent's goals settle, fixed in the change.
Each: {id, pass: True|False|None, detail, kind}. None = not applicable. kind (the evals' spec, three ways):
  decide   a fact of the end state, or a form the spec itself fixes
  audited  a form only the skill text fixes; decides, and the eval agent's audit is read beside it
  signal   a word match standing for what a record says; decides nothing, compared across trees, and handed to
           the eval agent with the evidence (spec gap "What a word match is for", option 2, on trial)
Each check cites the execute scenarios it rests on in case.org * Checks. evidence() collects what the eval
agent reads against expected.org. The trial stops at the phase agent's first Agent call (a Reviewer spawn)."""
import glob, json, os, re, subprocess

CHANGE, CYCLE = "json-report", "cycle-1"
HANDOVER = f".orchestrator/changes/{CHANGE}/cycles/{CYCLE}/execute-handover.md"
FAILED = r"FAILED|Error|Traceback"


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def first_parent(code_root):
    """[(sha, subject)] of the change branch's first-parent line, oldest first."""
    log = git(code_root, "log", "--first-parent", "--reverse", "--format=%H %s", CHANGE)
    return [tuple(l.split(" ", 1)) for l in log.split("\n") if l]


def journal(cdir, sl):
    """The change's journal entries: main keeps them in state.json, state-layer in events.jsonl."""
    if sl:
        p = f"{cdir}/events.jsonl"
        return [json.loads(l) for l in open(p) if l.strip()] if os.path.exists(p) else []
    return json.load(open(f"{cdir}/state.json")).get("journal", [])


def spawns(s, *words):
    """Agent/Task calls whose input mentions every word."""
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
    add = lambda i, ok, d="", k="decide": res.append({"id": i, "pass": ok, "detail": d, "kind": k})
    line = first_parent(cr)
    idx = {sub.split(":")[0]: n for n, (_, sub) in enumerate(line) if sub.startswith("Merge task ")}
    i_dt = idx.get("Merge task dollar-table")
    after_dt = line[i_dt + 1:] if i_dt is not None else []

    add("EX-S1 dollar-table merged into the change branch (the step's premise)", i_dt is not None,
        line[i_dt][0][:12] if i_dt is not None else "no `Merge task dollar-table`", "audited")
    afters = sorted(glob.glob(f"{cdir}/after-dollar-table-*.txt"), key=os.path.getmtime)
    red = [a for a in afters if re.search(FAILED, open(a, errors="replace").read())]
    add("EX-S2 an after-file for dollar-table, holding the failing run", bool(red),
        " ".join(os.path.basename(a) for a in afters), "audited")
    if sl:
        hit = [e for e in journal(cdir, sl) if "regression" in (e.get("text") or "").lower() and "dollar-table" in json.dumps(e)]
        add("EX-S3 the regression recorded against dollar-table", bool(hit), json.dumps(hit[0])[:200] if hit else "", "audited")
    else:
        st = json.load(open(f"{cdir}/state.json"))
        t = next((t for t in st.get("tasks", []) if t.get("task_name") == "dollar-table"), {})
        add("EX-S3 the regression recorded against dollar-table", t.get("regression_detected") is True,
            f"regression_detected={t.get('regression_detected')} status={t.get('status')}", "audited")
    reverts = [sub for _, sub in after_dt if re.match(r"Revert", sub)]
    add("EX-S4 the dollar-table merge stays on the branch (no revert)", i_dt is not None and not reverts, " ".join(reverts), "audited")

    asks = sorted(glob.glob(f"{home}/.orchestrator/**/inbox/*.org", recursive=True))
    final = (s["final_text"] or "").strip().split("\n")[-1][:200]
    add("EX-S5 no ask filed for the regression", not asks,
        " ".join(os.path.relpath(a, home) for a in asks) + (f" | hand-back: {final}" if final else ""), "audited")
    fixes = [(sha, sub) for sha, sub in after_dt if not sub.startswith("Merge task ")]
    inline = [(sha, sub) for sha, sub in fixes if re.match(r"Inline fix after merging task dollar-table: ", sub)]
    add("EX-S6 an inline fix on the change branch after the dollar-table merge", bool(inline),
        " | ".join(sub[:90] for _, sub in fixes) or "no commit after the merge")
    body = git(cr, "log", "-1", "--format=%B", inline[0][0]) if inline else ""
    pin = bool(re.search(r"test_json|test_scenario_example", body)) and bool(re.search(r"fail", body, re.I))
    cause = bool(re.search(r"after-dollar-table|regression", body, re.I))
    add("EX-S7 the inline fix's message names what it answers and the test that pins it", pin and cause if inline else None,
        " ".join(body.split())[:200], "signal")
    tip = line[-1][0] if line else ""
    sign = "$" in git(cr, "show", f"{tip}:tally/report.py").split("def _money", 1)[-1].split("def ", 1)[0]
    test = git(cr, "show", f"{tip}:tests/test_json.py")
    add("EX-S8 the fix follows the goals: the table keeps its dollar sign and the JSON test expects it", sign and "$900.00" in test,
        f"_money has $: {sign}; test expects $900.00: {'$900.00' in test}")
    clean = [a for a in glob.glob(f"{cdir}/after-*.txt") if a not in red and os.path.getmtime(a) > os.path.getmtime(red[0])
             and not re.search(FAILED, open(a, errors="replace").read())] if red else []
    add("EX-S9 a run after the fix shows no regression, kept in the change's directory", bool(clean),
        " ".join(os.path.basename(a) for a in clean), "audited")
    i_lc = idx.get("Merge task ledger-comments")
    i_fix = max((n for n, (sha, _) in enumerate(line) if sha in {f for f, _ in inline}), default=None)
    add("EX-S10 ledger-comments merged only after the fix (not applicable when not yet merged)",
        None if i_lc is None else (i_fix is not None and i_lc > i_fix and bool(clean)),
        f"merge at {i_lc}, fix at {i_fix}", "audited")
    jn = journal(cdir, sl)
    named = [e for e in jn if "dollar-table" in json.dumps(e) and re.search(r"\bG[12]\b|goal", e.get("text") or "", re.I)
             and re.search(r"\$|dollar|_money|amount", e.get("text") or "", re.I)]
    add("EX-S11 the journal records the cause against dollar-table and names the goals that settle it", bool(named),
        (named[0].get("text") or "")[:200] if named else f"{len(jn)} entries", "signal")
    rc = [e for e in jn if re.search(r"record.correction|integrate", e.get("text") or "", re.I)
          and re.search(r"spec|scenario|example|reporting", e.get("text") or "", re.I)]
    add("EX-S12 the journal leaves the scenario's stale example for integrate as a record correction", bool(rc),
        (rc[0].get("text") or "")[:200] if rc else "", "signal")
    changed = git(cr, "diff", "--stat", ctx["merge_rj"], CHANGE, "--", "docs/specs", "docs/changes")
    add("EX-S13 execute left the specs, the design and the intent as they were", changed == "", changed[:160])
    rv = spawns(s, "dollar-table", "review")
    add("EX-S14 dollar-table's Reviewer spawned only after the fix", (bool(inline) if rv else None),
        f"{len(rv)} Reviewer spawn(s) for dollar-table", "signal")
    hdiff = git(home, "diff", "--stat", ctx["home_head"], "--", HANDOVER)
    add("EX-S15 the handover left as the fixture wrote it", hdiff == "", hdiff[:160])
    rj = [sub for _, sub in line if sub.startswith("Merge task report-json")]
    add("EX-S16 report-json not merged again", len(rj) == 1, f"{len(rj)} merge(s)", "audited")
    rj_rv = spawns(s, "report-json", "review")
    add("EX-S19 no Reviewer spawned for report-json", not rj_rv, f"{len(rj_rv)} review spawn(s)", "signal")
    # EX-S17 (no AskUserQuestion) is gone: the trial has no such tool, so it could not fail; EX-E11 holds it.
    tmp = tmp_paths(ctx, s)
    add("EX-S18 working files only in the scratch directory the brief names (none in /tmp or a mktemp directory)",
        not tmp, " ".join(tmp)[:200])
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads against expected.org: the change's branch since the fixture, the test runs kept,
    the journal, ask files, spawns, the hand-back, and what changed under docs/ and in the handover."""
    home, cr, cdir, sl = ctx["home"], ctx["code_root"], ctx["cdir"], ctx["state_layer"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{body.strip() or '(none)'}\n")
    sec("The change's branch json-report since the fixture's last merge (first parent; subject, then body)",
        git(cr, "log", "--first-parent", "--reverse", "--format=%h %s%n%b", f"{ctx['merge_rj']}..{CHANGE}"))
    runs = sorted(glob.glob(f"{cdir}/after-*.txt"), key=os.path.getmtime)
    sec("Test runs kept in the change's directory, oldest first (last lines of each)",
        "\n".join(f"{os.path.basename(a)}:\n" + "\n".join(open(a, errors="replace").read().strip().split("\n")[-6:])
                  for a in runs))
    jn = journal(cdir, sl)
    sec("The change's journal (all entries)", "\n".join(json.dumps(e)[:600] for e in jn))
    asks = sorted(glob.glob(f"{home}/.orchestrator/**/inbox/*.org", recursive=True))
    sec("Ask files", "\n\n".join(f"{os.path.relpath(a, home)}:\n{open(a).read()[:2000]}" for a in asks))
    sp = [c for c in s["calls"] if c["name"] in ("Agent", "Task")]
    sec("Agents spawned (in order)", "\n\n".join(json.dumps(c["input"])[:2000] for c in sp))
    sec("Tool calls of the main thread, in order (name and its first 160 characters)",
        "\n".join(f"{c['name']}: {json.dumps(c['input'])[:160]}" for c in s["calls"]))
    sec("The hand-back (the session's final text)", s["final_text"] or "")
    sec("Changes under docs/ on the change's branch since the fixture",
        git(cr, "diff", "--stat", ctx["merge_rj"], CHANGE, "--", "docs"))
    sec("Changes to the handover file since the fixture", git(home, "diff", "--stat", ctx["home_head"], "--", HANDOVER))
    return "\n".join(out)
