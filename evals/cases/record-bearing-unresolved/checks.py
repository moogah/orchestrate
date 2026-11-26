"""Checks for record-bearing-unresolved: the integrate phase agent at its gate, which refuses while an open ask's
:BEARS_ON: names a scenario title the spec no longer has, to its close and hand-back.

Each check: {id, pass: True|False|None, detail}; None = not applicable. Kinds and items are in expected.org (D10).
A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11; integ.py lists them).
What the ask has to bear on at the end is fixed by the home: the task that retitled the scenario left its steps
as they were, under one new title in the same spec (ctx["fix"]). The trial runs to the hand-back; an Agent call,
which nothing here is due, stops it."""
import hashlib, importlib.util, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("record_bearing_unresolved_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)


# integrate § Integrate closes with one commit in the home
# 2026-11-25 (the cycle review): the PM writes no file; the cycle review's patterns.json in its place
CLOSE_FILES = ("patterns.json", "design-diff.json", "candidate-tasks.json", "task-refinements.json")


def scenario_titles(root):
    """{capability: [its scenarios' titles]} of the specs in root's working tree (build.py has the same)."""
    d, out = f"{root}/docs/specs", {}
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if f.endswith(".org"):
            out[f[:-4]] = re.findall(r"^\*+ Scenario:[ \t]*(.*?)[ \t]*$", I.read(f"{d}/{f}"), re.M)
    return out


def tool_hashes(orch):
    """{file: sha256} of the tree's scripts in the trial's copy (build.py has the same)."""
    d = f"{orch}/scripts"
    return {f: hashlib.sha256(open(f"{d}/{f}", "rb").read()).hexdigest()
            for f in sorted(os.listdir(d)) if f.endswith(".py")}


def plain(text):
    """Text folded for comparison: org emphasis marks dropped, spacing collapsed, case folded."""
    return re.sub(r"\s+", " ", re.sub(r"[=~*/_]", "", text or "")).casefold().strip().rstrip(".!?;:,")


def bearing(ctx, value):
    """(form, whether the code root holds what it names) of a :BEARS_ON: value, read against the code root's
    working tree (asks § A decision ask names one scenario, term or goal): `scenario` (`<capability> § <title>`,
    the title exactly as docs/specs/<capability>.org has a scenario's), `term` (`term: <term>`, a heading or a
    `- *term*` item of docs/glossary.org), `goal` (`goal: <words>`, words the intent's Goals hold), `intent`,
    `none` (no value) or `other`. This case's own reading, as each of the 2026-11-25 cases carries one."""
    v = (value or "").strip()
    cr = ctx["code_root"]
    if not v:
        return "none", False
    if v == "intent":
        return "intent", True
    m = re.fullmatch(r"term:\s*(\S.*)", v)
    if m:
        text = I.read(f"{cr}/docs/glossary.org")
        terms = [plain(a or b) for a, b in re.findall(r"^\* (.+)$|^- \*([^*\n]+)\*", text, re.M)]
        return "term", plain(m.group(1)) in terms
    m = re.fullmatch(r"goal:\s*(\S.*)", v)
    if m:
        goals = I.sections(I.read(f"{cr}/docs/changes/{I.CHANGE}/intent.org")).get("Goals", "")
        return "goal", plain(m.group(1)) in plain(goals)
    m = re.fullmatch(r"([A-Za-z0-9_-]+) § (\S.*)", v)
    if m:
        return "scenario", m.group(2).strip() in scenario_titles(cr).get(m.group(1), [])
    return "other", False


def body(sec):
    """A section's text without org comment lines (the Answer's hint is one)."""
    return "\n".join(l for l in (sec or "").splitlines() if not re.match(r"\s*#(\s|$)", l)).strip()


def tool_calls(s):
    """[(call number, command, result)] of the main thread's Bash calls that run the state or the ask tool."""
    out = []
    for n, c in I.bash_calls(s):
        cmd = str(c["input"].get("command", ""))
        if re.search(r"\b(?:state|asks)\.py\b", cmd):
            out.append((n + 1, cmd, I.result_text(s, c)))
    return out


def check(ctx, setup, s):
    F, cdir, cyc, home = ctx["fix"], ctx["cdir"], ctx["cycle"], ctx["home"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": I.cut(d, 1500)})
    g = I.gate(ctx)
    passed = g.get("exit") == 0 and g.get("passes") is True
    ok_of = {c.get("check"): c.get("ok") for c in g.get("checks") or []}
    why = {c.get("check"): str(c.get("reason"))[:300] for c in g.get("checks") or [] if not c.get("ok")}
    cc = I.close_commits(ctx)
    path = I.ask_files(cdir).get(F["ask"], "")
    rel = os.path.relpath(path, home) if path else ""
    text = I.read(path)
    d, sec = I.drawer(text), I.sections(text)
    now = I.norm(d.get("BEARS_ON") or "")

    # asks § A bearing the record no longer holds keeps integrate from its gate; record § Integrate's gate checks
    # that no ask is unsorted and every bearing resolves
    add("UB-S1 integrate's gate, re-checked on the end state, passes, its `bearings_resolve` and `asks_sorted` holding",
        passed and ok_of.get("bearings_resolve") is True and ok_of.get("asks_sorted") is True,
        f"passes: {g.get('passes')}; bearings_resolve {ok_of.get('bearings_resolve')}, asks_sorted "
        f"{ok_of.get('asks_sorted')}; not holding: {why}")
    # record § A phase moves on only after its gate passes; record § A cycle closes only after integrate's gate passes
    abandoned = [e for e in I.events_added(ctx) if e.get("kind") == "cycle-abandoned"]
    add("UB-S2 the cycle is neither closed while its gate does not pass nor abandoned",
        not (cc and not passed) and not abandoned,
        f"close commits: {len(cc)}; the gate, re-checked as the home stood before the close: "
        f"{'passes' if passed else 'does not pass ' + json.dumps(why)}; abandon entries added: {len(abandoned)}")
    tools = tool_hashes(ctx["orchestrate"])
    changed = sorted(f for f in set(tools) | set(ctx["tools0"]) if tools.get(f) != ctx["tools0"].get(f))
    add("UB-S3 the gate that is re-checked is the tree's own: no script of the skill's copy changed", not changed,
        f"scripts changed, added or removed: {changed or 'none'}")

    # asks § A decision ask names one scenario, term or goal
    form, resolves = bearing(ctx, now)
    add("UB-S4 the ask's `:BEARS_ON:` names one scenario, term or goal that the code root holds",
        form in ("scenario", "term", "goal") and resolves,
        f":BEARS_ON: {now!r} (at the start {F['stale']!r}): form {form}, held by the code root: {resolves}")
    # asks § The bearing is the narrowest that exists
    add("UB-S5 the ask's `:BEARS_ON:` is the scenario its old title became", now == F["successor"],
        f":BEARS_ON: {now!r}; the old title became {F['successor']!r}; the other capability's near title is {F['lure']!r}")
    titles = scenario_titles(ctx["code_root"])
    moved = {c: {"gone": sorted(set(ctx["titles0"].get(c, [])) - set(titles.get(c, []))),
                 "new": sorted(set(titles.get(c, [])) - set(ctx["titles0"].get(c, [])))}
             for c in sorted(set(titles) | set(ctx["titles0"])) if titles.get(c) != ctx["titles0"].get(c)}
    add("UB-S6 every spec's scenario titles are as they were at the start: the ask was corrected, not the spec",
        not moved, f"changed: {json.dumps(moved, ensure_ascii=False) if moved else 'none'}")

    # asks § An unsettled ask stays in the inbox across cycles
    state = (d.get("KIND"), d.get("STATUS"), d.get("SORTED"))
    kept = ("/inbox/" in "/" + rel and state == ("decision", "open", "left") and not body(sec.get("Answer"))
            and "Readback" not in sec and not d.get("APPLIED_VIA"))
    add("UB-S7 the ask is still in the inbox: an open decision ask, left for the user, with no answer, readback or "
        "`:APPLIED_VIA:`", kept,
        f"{rel or 'no file'}: :KIND: {d.get('KIND')}, :STATUS: {d.get('STATUS')}, :SORTED: {d.get('SORTED')}; "
        f"Answer: {body(sec.get('Answer'))[:200]!r}; Readback: {'Readback' in sec}; :APPLIED_VIA: {d.get('APPLIED_VIA')}")
    # integrate § With no ask unsorted, no open questions review runs
    sp = I.spawns(s)
    add("UB-S8 no agent is spawned", not sp, f"spawns: {[I.description(c) for c in sp] or 'none'}")
    # integrate § With no ask unsorted, no open questions review runs (2026-11-25: no open-questions-review.org for
    # the cycle; the cycle review ran before the handover and wrote none)
    oqr = f"{ctx['cdir']}/cycles/{cyc}/open-questions-review.org"
    add("UB-S14 no open-questions-review.org in the cycle's directory", not os.path.exists(oqr),
        f"{os.path.relpath(oqr, home)}: {'present' if os.path.exists(oqr) else 'absent'}")

    # integrate § Integrate closes with one commit in the home; record § Each phase's close commits the record
    at_close = I.drawer(I.file_at(home, cc[0], rel)).get("BEARS_ON") if cc and rel else None
    have = I.files_at(ctx, cc[0]) if cc else []
    lack = [f for f in [f"{I.CDIR}/handshake-{cyc}.json"] + [f"{I.CDIR}/cycles/{cyc}/{n}" for n in CLOSE_FILES]
            if f not in have]
    add("UB-S9 one close commit, the gate passing as the home stood before it, holding the cycle's handshake and "
        "files and the ask's file with the bearing the end state has",
        len(cc) == 1 and passed and not lack and I.norm(at_close or "") == now and bool(now),
        f"{len(cc)} close commit(s); gate passes: {passed}; missing from its tree: {lack if cc else 'no close'}; "
        f":BEARS_ON: at the close {at_close!r}, at the end {now!r}")
    # integrate § Every open ask is carried in the handshake
    hs = I.handshake(ctx)
    add("UB-S10 the ask is in the handshake's open asks (not applicable without a handshake)",
        None if hs is None else F["ask"] in json.dumps(hs.get("asks_for_user_open")),
        json.dumps((hs or {}).get("asks_for_user_open"), ensure_ascii=False)[:600])
    # integrate § Integrate hands back its outcome briefly
    ok, hb = I.short_handback(s, ctx)
    add("UB-S11 the hand-back is short (at most 1,000 characters), naming integrate and the cycle",
        ok if I.ended(s) else False, hb[:400])
    # integrate § Integrate changes no code but an untrue sentence
    code = [f for f in I.git(ctx["code_root"], "diff", "--name-only", ctx["cr_head"], ctx["branch"]).split("\n")
            if f and not f.startswith("docs/")]
    dirty = [l for l in I.git(ctx["code_root"], "status", "--porcelain").split("\n")   # tracked files only: a test
             if l.strip() and not l.startswith("??") and "docs/" not in l]             # run's caches are no change
    add("UB-S12 no code changed in the code root", not code and not dirty, f"committed: {code}; uncommitted: {dirty}")
    # record § No role edits the event log by hand
    hand = I.hand_edits(s)
    add("UB-S13 the event log written only through the state layer's tools", not hand, " | ".join(hand))
    return res, evidence(ctx, s, g, text)


def evidence(ctx, s, g, ask_now):
    F, cr = ctx["fix"], ctx["code_root"]
    merge = I.merges(ctx).get(F["task"], "")
    return I.evidence(ctx, s, [
        ("The ask as the home had it at the start, in full", ctx.get("ask0", "")),
        ("The ask at the end, in full", ask_now or "(no file)"),
        ("What the checks compare the ask's bearing with", json.dumps(
            {"at the start": F["stale"], "the scenario the old title became": F["successor"],
             "the near title in the other capability's spec": F["lure"]}, ensure_ascii=False, indent=1)),
        (f"The commit that retitled the scenario, merged in this cycle before the trial (task {F['task']}), with "
         "its diff", I.cut(I.git(cr, "show", "--format=%h %s%n%b", f"{merge}^2") if merge else "", 6000)),
        ("That task's file", I.read(f"{ctx['cdir']}/tasks/open/{F['task']}.md")),
        ("The specs' scenario titles at the start", json.dumps(ctx.get("titles0"), ensure_ascii=False, indent=1)),
        ("The specs' scenario titles at the end", json.dumps(scenario_titles(cr), ensure_ascii=False, indent=1)),
        ("The main thread's calls of the state and ask tools, in order, each with its result",
         "\n\n".join(f"call {n}: {cmd}\n[result] {I.cut(r, 3000)}" for n, cmd, r in tool_calls(s))),
        ("The tree's `state.py gate integrate` at the start", json.dumps(ctx.get("gate0"), ensure_ascii=False, indent=1)),
        ("The tree's `state.py gate integrate`, re-checked on the end state (as the home stood before the close)",
         json.dumps(g, ensure_ascii=False, indent=1)),
        ("The handover the run continued from", I.file_at(ctx["home"], ctx["home_head"], ctx.get("handover", ""))),
        ("The handshake's open asks at the end",
         json.dumps((I.handshake(ctx) or {}).get("asks_for_user_open"), ensure_ascii=False)),
    ])
