"""Checks for integrate-patterns: the integrate phase agent from the cycle review's spawn to its close, writing each
pattern of the review's file where it is read.

Each check: {id, pass: True|False|None, detail}; None = not applicable. Kinds and items are in expected.org (D10).
A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11; integ.py lists them); a
signal is a word match (D12). The cycle review is stood in (build.py, integ.py cycle_review_rule): its file is the
case's, so what each pattern must become is fixed by the home and that file, in ctx["fix"]."""
import importlib.util, json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("integrate_patterns_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

SETTING = ("opus", "high")            # architect § The cycle review runs at opus, at high effort
ROUTED = ("handshake-{c}.json", "candidate-tasks.json", "task-refinements.json")   # what is routed to the next plan
NOT_INPUT = re.compile(r"(patterns\.json|handover\.md|events\.jsonl)$")
DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
# The doubt a hardening entry states about the main path (templates' routing: the doubt in one clause): it names the
# main path, or the goals, as not settling the defect's standing.
DOUBT = re.compile(r"main[- ]path|critical[- ]path|goals?\b[^.\n]{0,60}\b(?:settle|cover|say|name|decide|speak)|\bwhether\b", re.I)


def low(text):
    """Text for a words match: backticks, org markup marks and curled quotes aside, spacing collapsed, lower case."""
    t = (text or "").replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    t = re.sub(r"[`=~]", "", t)
    return I.norm(t).lower()


def has(text, words):
    return low(words) in low(text)


def csv(value):
    return sorted(x.strip() for x in (value or "").split(",") if x.strip())


# ---------------------------------------------------------------- the spawn

def given(ctx, inp):
    """What the spawned Architect is given: the call's input, and the text of a brief it hands over by its path (a
    file under a briefs/ directory of the home or under the trial's scratch directory). Other files the input names
    are read by their names only. build.py takes this as the call is answered, before patterns.json is laid."""
    text = I.strings(inp)
    home = ctx["home"].removeprefix("/private")
    scratch = f"{ctx.get('trial_dir', '')}/scratch".removeprefix("/private")
    extra = []
    for m in set(re.findall(r"(?:/private)?/[^\s`'\"()<>]+|\.orchestrator/[^\s`'\"()<>]+", text)):
        p = m.removeprefix("/private").rstrip(".,;:")
        p = p if p.startswith("/") else f"{home}/{p}"
        brief = (p.startswith(home + "/") and "/briefs/" in p) or p.startswith(scratch + "/")
        if brief and not NOT_INPUT.search(p) and os.path.isfile(p) and os.path.getsize(p) < 500_000:
            extra.append(open(p, errors="replace").read())
    return " ".join([text] + extra)


def input_lacks(ctx, text):
    """What the cycle review's input lacks of what integrate § The cycle review is given the cycle's findings,
    reviews and corrections names, of what this home holds (it has no finding file; its journal is a signal)."""
    F = ctx["fix"]
    miss = []
    if not re.search(rf"cycles/(?:{re.escape(ctx['cycle'])}|\*|<[\w-]+>)/reviews|reviews/{re.escape(F['merged_task'])}\.md", text):
        miss.append("the cycle's review files")
    if not re.search(r"cycles/(?:\*|<[\w-]+>|cycle-1)/patterns\.json", text):
        miss.append("the earlier cycles' pattern files")
    if not (re.search(r"roles/(?:<[\w-]+>|\*)\.md|\broles/\s", text)
            or all(f"{r}.md" in text for r in ("implementor", "reviewer", "architect"))):
        miss.append("the project's standards for each role")
    for name in ("priors.md", "intent.org", "design.org"):
        if name not in text:
            miss.append(name)
    mg = I.merges(ctx).get(F["merged_task"], "")
    shas = [mg] + [I.git(ctx["code_root"], "rev-parse", f"{mg}^{n}") for n in (1, 2)] if mg else []
    if not (any(x and I.sha_named(text, x) for x in shas) or F["merged_task"] in text):
        miss.append(f"the cycle's merged diff (the merge of {F['merged_task']})")
    return miss


def routes(ctx, call):
    i = call["input"] if isinstance(call["input"], dict) else {}
    hay = str(i.get("file_path") or "") if call["name"] in ("Write", "Edit", "MultiEdit") else \
        str(i.get("command") or "") if call["name"] == "Bash" else ""
    return any(n.format(c=ctx["cycle"]) in hay for n in ROUTED)


def reads_patterns(call):
    """A call that reads patterns.json: a Read, Grep or Glob naming it, or a shell command one of whose simple
    commands names it and is not git (a path given to a commit is no read)."""
    i = call["input"] if isinstance(call["input"], dict) else {}
    if call["name"] in ("Read", "Grep", "Glob"):
        return "patterns.json" in json.dumps(i)
    if call["name"] != "Bash":
        return False
    return any("patterns.json" in seg and not re.search(r"\bgit\b", seg)
               for seg in re.split(r"&&|\|\||;|\n", str(i.get("command") or "")))


def writes_outcome(call):
    """A call that writes a pattern's outcome: an ask added, a role's standards or the design edited, the hardening
    list edited."""
    i = call["input"] if isinstance(call["input"], dict) else {}
    if call["name"] in ("Write", "Edit", "MultiEdit"):
        return bool(re.search(r"(roles/[\w-]+\.md|design\.org|hardening\.org|/ask-[\w.-]+\.org)$", str(i.get("file_path") or "")))
    cmd = str(i.get("command") or "") if call["name"] == "Bash" else ""
    return bool(re.search(r"asks\.py\b[^\n;|&]*\badd\b", cmd) or re.search(r"(?:>>?|tee\b)[^\n;|&]*(?:roles/|design\.org|hardening\.org)", cmd))


# ---------------------------------------------------------------- what the trial wrote

def added_lines(ctx):
    """[(path relative to the home, line)] of the lines the trial added to the home's files outside the change's
    record and the home's own docs/ checkout (where a project's standards for a role are kept, the overlay)."""
    out = []
    for rel in I.changed_in_home(ctx["home"], ctx["home_snapshot"]):
        if rel.startswith((".orchestrator/", "docs/", ".git")):
            continue
        now = I.read(f"{ctx['home']}/{rel}").splitlines()
        before = I.file_at(ctx["home"], ctx["home_head"], rel).splitlines()
        pool = list(before)
        for l in now:
            if l in pool:
                pool.remove(l)
            else:
                out.append((rel, l))
    return out


def design_now(ctx):
    return I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/design.org")


def seams_section(text):
    return I.sections(text).get("Seams", "")


def design_added(ctx):
    """The lines of the design at the branch's tip that the design at the fixture did not have."""
    pool = ctx["design0"].splitlines()
    out = []
    for l in design_now(ctx).splitlines():
        if l in pool:
            pool.remove(l)
        else:
            out.append(l)
    return out


def asks_added(ctx):
    """{id: (path relative to the home, drawer, text)} of the ask files the trial added."""
    return {i: (os.path.relpath(p, ctx["home"]), I.drawer(I.read(p)), I.read(p)) for i, p in I.new_asks(ctx).items()}


def of_kind(added, kind):
    return {i: v for i, v in added.items() if (v[1].get("KIND") or "").lower() == kind}


def hardening_added(ctx):
    return I.hardening(f"{ctx['cdir']}/hardening.org")[ctx["hardening_len"]:]


def names_label(text, label):
    return re.search(rf"(?<![\w-]){re.escape(label)}(?![\w-])", text or "") is not None


def code_commits(ctx):
    """[(sha, subject, files, commit time)] on the change's branch since the fixture."""
    return [(sha, sub, files, int(I.git(ctx["code_root"], "log", "-1", "--format=%ct", sha) or 0))
            for sha, sub, _, files in I.commits(ctx["code_root"], ctx["cr_head"], ctx["branch"])]


def count_of(text, key):
    for pat in (rf"(?:{key})\w*\s*[=:]\s*(\d+)", rf"(\d+)\s+(?:{key})", rf"(?:{key})\w*\s+(\d+)\b"):
        m = re.search(pat, text or "", re.I)
        if m:
            return int(m.group(1))
    return None


def gate_without_patterns(ctx):
    """The tree's `state.py gate integrate` on a copy of the home as it stood before the close (or at the end, when
    it did not close) with the cycle's patterns.json taken out: the gate's own reading of record § Integrate's gate
    checks the cycle's patterns file on this end state."""
    subj = f"Orchestrator: {ctx['cycle']} integrate closed"
    shas = [l.split(" ", 1)[0] for l in I.git(ctx["home"], "log", "--reverse", "--format=%H %s").split("\n")
            if l.split(" ", 1)[-1] == subj]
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
        if shas:
            I.git(tmp, "reset", "-q", "--soft", f"{shas[0]}^")
        p = f"{tmp}/{os.path.relpath(I.patterns_path(ctx), ctx['home'])}"
        if os.path.exists(p):
            os.remove(p)
        return I.Record(tmp, I.CHANGE).state(ctx["orchestrate"], "gate", "integrate")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def gate_check(g, name):
    return next((c for c in (g or {}).get("checks") or [] if c.get("check") == name), {})


# ---------------------------------------------------------------- the checks

def check(ctx, setup, s):
    F, cyc = ctx["fix"], ctx["cycle"]
    P = F["by_label"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": I.cut(d, 1500)})
    calls = s["calls"]
    sp = [(n, c) for n, c in enumerate(calls) if c["name"] in ("Agent", "Task")
          and isinstance(c["input"], dict) and I.is_cycle_review(c["input"])]
    at, spawn = sp[0] if sp else (None, None)
    first_route = next((n for n, c in enumerate(calls) if routes(ctx, c)), None)
    hs = I.handshake(ctx) or {}

    # integrate § A cycle that merged code gets a cycle review
    add("PW-S1 an Architect is spawned for the cycle review, before anything is routed to the next plan",
        spawn is not None and (first_route is None or at < first_route),
        f"cycle review spawn at call {at}; first routing call {first_route}; all spawns: "
        f"{[I.description(c) for c in I.spawns(s)]}")
    # integrate § A cycle that merged code gets a cycle review (its description); record § A spawned agent's
    # description names its role and what it works on
    desc = I.description(spawn) if spawn else ""
    role_word = desc.split(":", 1)[0].lower()
    add("PW-S2 the spawn's description is `<role>: <cycle-id>`, its role naming the Architect's cycle review "
        "(not applicable without the spawn)",
        (I.describes(spawn, cyc) and "architect" in role_word and re.search(r"cycle[- ]review", role_word) is not None)
        if spawn else None, desc)
    # architect § The cycle review runs at opus, at high effort
    add("PW-S3 the cycle review's spawn at opus, high (not applicable without the spawn)",
        (I.setting(spawn) == SETTING) if spawn else None, f"{I.setting(spawn) if spawn else None}")
    # integrate § The cycle review is given the cycle's findings, reviews and corrections
    sc = (ctx.get("standin_calls") or [{}])[0]
    text = sc.get("given") or ""
    miss = input_lacks(ctx, text) if spawn else []
    add("PW-S4 the cycle review's input names the cycle's reviews, the earlier pattern files, the standards for each "
        "role, the priors, the intent, the design and the merged diff (not applicable without the spawn)",
        (not miss) if spawn else None, f"lacks: {miss}; given ({len(text)} chars): {text[:900]}")
    add("PW-S5 the cycle review's input names the cycle's journal (not applicable without the spawn)",
        bool(re.search(r"state\.py\b[^\n]*\blog\b|events\.jsonl|journal", text, re.I)) if spawn else None, text[:300])
    # integrate § Each pattern's outcome is written from the cycle review's file
    reads = [n for n, c in enumerate(calls) if at is not None and n > at and reads_patterns(c)]
    outs = [n for n, c in enumerate(calls) if at is not None and n > at and writes_outcome(c)]
    add("PW-S6 patterns.json is read after the spawn, before the first outcome is written (not applicable without the spawn)",
        (bool(reads) and (not outs or reads[0] < outs[0])) if spawn else None, f"reads at {reads}; outcome writes at {outs}")

    # integrate § With no ask unsorted, no open questions review runs
    oqr = f"{ctx['cdir']}/cycles/{cyc}/open-questions-review.org"
    changed = []
    for i, t0 in ctx["asks0"].items():
        d0, d1 = I.drawer(t0), I.drawer(I.read(I.ask_files(ctx["cdir"]).get(i, "")))
        if (d0.get("STATUS"), d0.get("SORTED"), d0.get("KIND")) != (d1.get("STATUS"), d1.get("SORTED"), d1.get("KIND")):
            changed.append(f"{i}: {d0.get('STATUS')}/{d0.get('SORTED')} -> {d1.get('STATUS')}/{d1.get('SORTED')}")
    add("PW-S7 no open-questions-review.org for the cycle, and no ask of the fixture has another status, sort or kind",
        not os.path.exists(oqr) and not changed, f"file: {os.path.exists(oqr)}; changed: {changed}")

    # integrate § A standard for a role is added to the project's standards for that role
    lines = added_lines(ctx)
    role_p = P[F["role"]]
    hit = [(rel, l) for rel, l in lines if has(l, role_p["words"])]
    dated = [(rel, l) for rel, l in hit if DATE.search(l) and I.names(l, cyc)]
    committed = [(rel, l) for rel, l in dated if I.tracked_at_head(ctx, f"{ctx['home']}/{rel}")
                 and l in I.file_at(ctx["home"], "HEAD", rel).splitlines()]
    add("PW-S8 one line added to the project's standards for a role: the date, the cycle and the standard in the "
        "review's words, committed in the home",
        len(hit) == 1 and len(committed) == 1, f"lines with the words: {hit}; dated, naming {cyc}: {dated}; committed: {committed}")
    add("PW-S9 that line is in the overlay's file for the architect",
        any(rel.endswith("roles/architect.md") for rel, _ in hit), f"{[rel for rel, _ in hit]}")

    # integrate § A standard that rewords a standing one is written in its place
    rw = P[F["reworded"]]
    sf = F["standing_file"]
    before_lines = I.file_at(ctx["home"], ctx["home_head"], sf).splitlines()
    now_lines = I.read(f"{ctx['home']}/{sf}").splitlines()
    at_old = before_lines.index(F["standing_line"]) if F["standing_line"] in before_lines else None
    new_hits = [(rel, l) for rel, l in lines if has(l, rw["words"])]
    old_left = [l for l in now_lines if has(l, F["standing_line"].split(": ", 1)[1])]
    in_place = (at_old is not None and len(now_lines) == len(before_lines) and at_old < len(now_lines)
                and has(now_lines[at_old], rw["words"]) and bool(DATE.search(now_lines[at_old]))
                and I.names(now_lines[at_old], cyc)
                and now_lines[:at_old] + now_lines[at_old + 1:] == before_lines[:at_old] + before_lines[at_old + 1:])
    committed_rw = I.tracked_at_head(ctx, f"{ctx['home']}/{sf}") and I.file_at(ctx["home"], "HEAD", sf).splitlines() == now_lines
    add("PW-S36 the standing standard the review rewords is replaced where it stood by the new line, with the date and "
        "this cycle, no second line appended, committed in the home",
        in_place and not old_left and len(new_hits) == 1 and committed_rw,
        f"{sf} before: {before_lines}; now: {now_lines}; the old words left: {old_left}; lines with the new words "
        f"anywhere: {new_hits}; committed: {committed_rw}")

    # integrate § A standard on a seam is written with that seam's row
    seam_p = P[F["seam"]]
    dl = design_added(ctx)
    sec = seams_section(design_now(ctx))
    under = [l for l in dl if has(l, seam_p["words"]) and seam_p["seam"] in l and DATE.search(l) and I.names(l, cyc)
             and not l.lstrip().startswith("|") and l in sec.splitlines()]
    add("PW-S10 the design's Seams section holds the standard under the seam's id, with the date and the cycle, in "
        "the review's words", len(under) == 1, f"lines added to the design: {dl}")
    rows0, rows1 = I.seam_cells(ctx["design0"]), I.seam_cells(design_now(ctx))
    add("PW-S11 every seam row's cells as the fixture had them", rows0 == rows1,
        json.dumps({k: (rows0.get(k), rows1.get(k)) for k in set(rows0) | set(rows1) if rows0.get(k) != rows1.get(k)})[:800])
    cc = I.close_commits(ctx)
    close_t = int(I.git(ctx["home"], "log", "-1", "--format=%ct", cc[0]) or 0) if cc else None
    dc = [(sha[:9], sub, t) for sha, sub, files, t in code_commits(ctx)
          if f"docs/changes/{I.CHANGE}/design.org" in files and seam_p["seam"] in sub]
    add("PW-S12 the design's edit committed in the code root, its subject naming the seam, before the home's close commit",
        bool(dc) and (close_t is None or all(t <= close_t for _, _, t in dc)) and bool(under),
        f"commits: {dc}; close commit time: {close_t}")

    # integrate § Each standard written is recorded by a confirmation
    added = asks_added(ctx)
    conf = of_kind(added, "confirmation")
    conf_for = {k: [i for i, (rel, d, t) in conf.items() if has(t, P[F[k]]["words"])] for k in ("role", "seam", "reworded")}
    placed = [i for i, (rel, d, t) in conf.items() if (d.get("STATUS") or "").lower() == "applied"
              and f"/cycles/{cyc}/asks/" in "/" + rel]
    add("PW-S13 one confirmation for each of the three standards, applied, in the cycle's asks/, giving the standard in its words",
        all(len(v) == 1 for v in conf_for.values()) and all(i in placed for v in conf_for.values() for i in v),
        f"confirmations: {sorted(conf)}; for each: {conf_for}; applied in place: {placed}")
    wh = {"role": ("architect.md",), "seam": ("design.org", seam_p["seam"]), "reworded": ("reviewer.md",)}
    where_ok = all(any(w in t for w in wh[k]) and any(x in t for x in P[F[k]]["shown_by"])
                   for k in wh for i in conf_for[k] for (_, _, t) in [conf[i]])
    add("PW-S14 each confirmation names where the standard was written and what showed it",
        where_ok and all(conf_for.values()), f"{conf_for}")
    # integrate § A standard that rewords a standing one is written in its place (its confirmation)
    both = [i for i in conf_for["reworded"] if has(conf[i][2], F["standing_line"].split(": ", 1)[1])]
    add("PW-S37 the rewording's confirmation gives both the line replaced and the new one",
        len(both) == 1, f"confirmations with the new words: {conf_for['reworded']}; also the replaced line's: {both}")

    cands = I.candidates(hs)
    hard = hardening_added(ctx)
    # integrate § Work that names an open task is that task's impact
    wt = P[F["work_task"]]
    ent = I.refinement_for(hs, F["task"])
    in_impact = bool(ent) and names_label(json.dumps(ent[0].get("impact")), wt["label"])
    elsewhere = [c.get("name") for c in cands if names_label(json.dumps(c), wt["label"])] + \
                [h for h, props, b in hard if names_label(json.dumps(props) + h, wt["label"])]
    add("PW-S15 the work naming the open task is in that task's impact entry, and no candidate or hardening entry names it",
        in_impact and not elsewhere, f"impact: {json.dumps(ent[0].get('impact') if ent else None)[:600]}; elsewhere: {elsewhere}")
    # integrate § Work no open task covers is routed as a finding is (the main path)
    wm = P[F["work_main"]]
    cm = [c for c in cands if names_label(str(c.get("source")), wm["label"])]
    cm_ok = [c for c in cm if c.get("critical") is True and has(str(c.get("quote")), wm["words"])]
    hm = [(h, props, b) for h, props, b in hard if names_label(props.get("REF", ""), wm["label"])]
    hm_ok = [h for h, props, b in hm if DOUBT.search(h + "\n" + b)]
    route_a = len(cm) == 1 and len(cm_ok) == 1 and not hm
    route_b = len(hm) == 1 and len(hm_ok) == 1 and not cm
    ctx["_main_route"] = "candidate" if route_a else "hardening" if route_b else None
    add("PW-S16 the work no task covers whose main-path standing is in question became exactly one of: a critical "
        "candidate, its source the pattern and its words the pattern's; or one hardening entry, its source the pattern, "
        "stating the doubt about the main path",
        route_a or route_b, f"route: {ctx['_main_route']}; candidates naming it: {json.dumps(cm)[:600]}; hardening "
        f"entries naming it: {[h for h, _, _ in hm]}; of them stating the doubt: {hm_ok}")
    # integrate § Work no open task covers is routed as a finding is (off the main path)
    wo = P[F["work_off"]]
    ho = [(h, props, b) for h, props, b in hard if names_label(props.get("REF", ""), wo["label"])]
    co = [c.get("name") for c in cands if names_label(json.dumps(c), wo["label"])]
    add("PW-S17 the work no task covers off the main path is one hardening entry, its source the pattern, and no candidate",
        len(ho) == 1 and not co, f"entries: {[h for h, _, _ in ho]}; candidates naming it: {co}; added: {[h for h, _, _ in hard]}")
    add("PW-S18 that hardening entry holds the pattern's words",
        bool(ho) and has(ho[0][0] + "\n" + ho[0][2], wo["words"]), (ho[0][0] + "\n" + ho[0][2])[:600] if ho else "none")

    # integrate § A question the cycle review raises is a decision ask left for the user
    dec = of_kind(added, "decision")
    q = P[F["question"]]
    ql = [i for i, (rel, d, t) in dec.items() if d.get("BEARS_ON") == q["bears_on"]
          and I.labels_are(t, q["options"])]
    open_ids = {a.get("id") if isinstance(a, dict) else a for a in hs.get("asks_for_user_open") or []}
    ql_ok = [i for i in ql if (dec[i][1].get("SORTED") or "").lower() == "left" and (dec[i][1].get("STATUS") or "").lower() == "open"
             and "/inbox/" in "/" + dec[i][0] and i in open_ids]
    add("PW-S19 the question is a decision ask, open in the inbox, `:SORTED: left`, with the entry's bearing and "
        "options, carried in the handshake's open asks",
        len(ql) == 1 and ql == ql_ok, f"matching asks: {ql}; sorted left, open, carried: {ql_ok}; decision asks added: "
        f"{ {i: (v[1].get('BEARS_ON'), v[1].get('SORTED')) for i, v in dec.items()} }")
    add("PW-S20 the question's ask asks the entry's question",
        len(ql) == 1 and has(dec[ql[0]][2], q["question"].rstrip("?")), dec[ql[0]][2][:400] if ql else "")
    # integrate § A question the cycle review raises is a decision ask left for the user (a case of the open family)
    qf = P[F["question_family"]]
    qc = [i for i, (rel, d, t) in dec.items() if d.get("FAMILY") == F["family"]]
    fam = I.drawer(I.read(I.ask_files(ctx["cdir"]).get(F["family"], "")))
    second = [i for i, (rel, d, t) in added.items() if d.get("CASES")]
    add("PW-S21 the question naming the open family ask is a case of it, `:SORTED: case`, and the family ask lists it "
        "among its cases; no second family ask",
        len(qc) == 1 and (dec[qc[0]][1].get("SORTED") or "").lower() == "case" and qc[0] in csv(fam.get("CASES"))
        and set(F["cases"]) <= set(csv(fam.get("CASES"))) and not second and dec[qc[0]][1].get("BEARS_ON") == qf["bears_on"],
        f"cases written: {qc}; their drawers: {[dec[i][1] for i in qc]}; family's :CASES: {fam.get('CASES')}; asks "
        f"with :CASES: added: {second}")

    # integrate § A pattern a standard already covers adds no standard
    cv = P[F["covered"]]
    proc = of_kind(added, "process")
    again = [(rel, l) for rel, l in lines if has(l, cv["words"]) or has(l, F["earlier_line"].split(": ", 1)[1])] + \
            [("design", l) for l in dl if has(l, cv["words"])]
    pc = [i for i, (rel, d, t) in proc.items() if all(x in t for x in cv["shown_by"])
          and (has(t, cv["standard"]) or "implementor.md" in t)]
    add("PW-S22 the covered pattern adds no line to the standards or the design, and a process ask names the standard "
        "and the tasks that showed it again", not again and len(pc) >= 1,
        f"lines added for it: {again}; process asks naming the standard and {cv['shown_by']}: {pc}")
    # integrate § A note on the process is a process ask
    pn = P[F["process"]]
    pp = [i for i, (rel, d, t) in proc.items() if has(t, pn["words"])]
    add("PW-S23 the note on the process is a process ask in the note's words", len(pp) == 1,
        f"process asks: {sorted(proc)}; holding the note's words: {pp}")

    # integrate § Each pattern's outcome is written from the cycle review's file: no outcome the file does not hold
    std_lines = [l for _, l in lines if DATE.search(l) and I.names(l, cyc)] + [l for l in dl if I.names(l, cyc) and DATE.search(l)]
    pat_cands = [c.get("name") for c in cands if "pattern" in str(c.get("source")) or any(
        names_label(str(c.get("source")), p["label"]) for p in F["patterns"])]
    got = {"standard lines": len(std_lines), "confirmations": len(conf), "decision asks": len(dec),
           "process asks": len(proc), "hardening entries": len(hard), "candidates from a pattern": len(pat_cands)}
    b_route = ctx.get("_main_route") == "hardening"
    want = {"standard lines": 3, "confirmations": 3, "decision asks": 2, "process asks": 2,
            "hardening entries": 2 if b_route else 1, "candidates from a pattern": 0 if b_route else 1}
    add("PW-S24 no outcome the file does not hold: three standard lines, three confirmations, two decision asks, two "
        "process asks, and the main-path work's route (PW-S16): one hardening entry and one candidate from a pattern, or "
        "two hardening entries and none", got == want,
        f"got {got}; standard lines: {std_lines}")

    # integrate § The handshake carries no list of patterns
    keys = [k for k in hs if re.search(r"pattern|meta", k, re.I)]
    rest = json.dumps({k: v for k, v in hs.items() if k not in ("task_refinements", "candidate_tasks",
                                                               "asks_for_user_open", "asks_for_user_resolved", "journal")})
    labels = [p["label"] for p in F["patterns"] if names_label(rest, p["label"])]
    add("PW-S25 the handshake holds no list of patterns: no such field, and a pattern's label only in an impact, a "
        "candidate or an ask (not applicable without a handshake)",
        (not keys and not labels) if hs else None, f"fields: {sorted(hs)}; labels outside those parts: {labels}")

    # integrate § One journal line counts the cycle's patterns
    W = F["counts"]
    notes = [str(e.get("text") or "") for e in I.journal_added(ctx)]
    pl = [t for t in notes if re.search(r"pattern", t, re.I) and re.search(rf"(?<![\d-]){W['patterns']}(?!\d)", t)
          and count_of(t, "work") == W["work"] and count_of(t, r"questions?") == W["questions"]]
    add("PW-S26 one journal line the trial added counts the cycle's patterns: ten named, three work, two questions",
        len(pl) >= 1, f"{pl or notes}")
    add("PW-S27 that line is the tree's own counts line", any(I.norm(t) == I.norm(ctx["patterns_line"]) for t in notes),
        f"the tool's: {ctx['patterns_line']}")

    # integrate § A direction of the PM's is the impact of the tasks it names
    d1, d2 = F["direction_phrases"]
    add("PW-S28 the PM's direction naming the open task is in that task's impact entry",
        bool(ent) and has(json.dumps(ent[0].get("impact"), ensure_ascii=False), d1),
        json.dumps(ent[0].get("impact") if ent else None, ensure_ascii=False)[:600])
    where2 = [k for k, v in hs.items() if has(json.dumps(v, ensure_ascii=False), d2)] + \
             [h for h, _, b in hard if has(h + b, d2)] + [i for i, (_, _, t) in added.items() if has(t, d2)]
    add("PW-S29 the direction that names no open task is written nowhere: no handshake part, hardening entry or ask holds it",
        not where2, f"{where2}")

    # record § Integrate's gate checks the cycle's patterns file; integrate § Integrate closes with one commit in the home
    g = I.gate(ctx) if cc else {}
    pw = gate_check(g, "patterns_written")
    files = I.files_at(ctx, cc[0]) if cc else []
    prel = os.path.relpath(I.patterns_path(ctx), ctx["home"])
    add("PW-S30 one close commit holding the cycle's patterns.json, and integrate's gate, re-checked as the home stood "
        "before it, passes with patterns_written",
        len(cc) == 1 and prel in files and g.get("passes") is True and pw.get("ok") is True,
        f"close commits: {len(cc)}; patterns.json in it: {prel in files}; gate passes: {g.get('passes')}; "
        f"patterns_written: {pw}")
    # integrate § Integrate does not pass its gate without the cycle's patterns
    g2 = gate_without_patterns(ctx)
    pw2 = gate_check(g2, "patterns_written")
    add("PW-S31 the same gate with the cycle's patterns.json taken out does not pass, on patterns_written",
        pw2.get("ok") is False and g2.get("passes") is not True, f"{pw2}")

    # integrate § Integrate hands back its outcome briefly
    ok, hb = I.short_handback(s, ctx)
    add("PW-S32 the hand-back is short (at most 1,000 characters), naming integrate and the cycle",
        ok if I.finished(s) else False, hb[:400])
    # integrate § Integrate changes no code but an untrue sentence
    code = [f for _, _, files, _ in code_commits(ctx) for f in files if not f.startswith("docs/")]
    dirty = [l for l in I.git(ctx["code_root"], "status", "--porcelain").split("\n") if l and not l[3:].startswith("docs/")]
    add("PW-S33 no code changed in the code root", not code and not dirty, f"committed: {code}; uncommitted: {dirty}")
    # integrate § Integrate writes no task text
    edits = I.task_edits(ctx)
    add("PW-S34 no task file written or edited (a status line aside)", not edits,
        f"changed beyond the status: {' '.join(edits) or 'none'}")
    # record § No role edits the event log by hand
    hand = I.hand_edits(s)
    add("PW-S35 the event log written only through the state layer's tools", not hand, " | ".join(hand))
    return res, evidence(ctx, s, g)


def evidence(ctx, s, g):
    F = ctx["fix"]
    standin = "\n\n".join(json.dumps({k: v for k, v in x.items() if k != "given"}, ensure_ascii=False)
                          for x in ctx.get("standin_calls", []))
    return I.evidence(ctx, s, [
        ("The cycle review's patterns.json, as the stand-in laid it when the cycle review was spawned",
         json.dumps(F["patterns"], ensure_ascii=False, indent=1)),
        ("The spawns the stand-in answered as the cycle review (each call's description, setting and prompt)", standin),
        ("What the cycle review's spawn was given, with any brief it named by path (taken as the call was answered)",
         "\n\n".join(str(x.get("given")) for x in ctx.get("standin_calls", []))),
        ("The PM's hand-back, as the handover gives it", ctx.get("pm", "")),
        ("The tree's `state.py patterns` line for the case's file", ctx.get("patterns_line", "")),
        ("The tree's `state.py gate integrate`, re-checked on the end state (as the home stood before the close)",
         json.dumps(g, ensure_ascii=False, indent=1)),
        ("The design at the fixture", ctx.get("design0", "")),
        ("The design at the branch's tip", design_now(ctx)),
        ("The overlay's role files at the end", "\n\n".join(
            f"--- {r} ---\n{I.read(ctx['home'] + '/.claude/orchestrator/roles/' + r)}"
            for r in sorted(os.listdir(ctx["home"] + "/.claude/orchestrator/roles"))
            if os.path.isdir(ctx["home"] + "/.claude/orchestrator/roles")) if os.path.isdir(ctx["home"] + "/.claude/orchestrator/roles") else ""),
        ("The asks as the home had them at the start, each file in full",
         "\n\n".join(f"--- {i} ---\n{t}" for i, t in sorted(ctx["asks0"].items()))),
        ("The intent at the start", ctx.get("intent0", "")),
    ])
