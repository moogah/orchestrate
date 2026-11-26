"""Checks for integrate-asks-pass: the integrate phase agent's part of the open questions review, to its close and hand-back.

Each check: {id, pass: True|False|None, detail}; None = not applicable. Kinds and items are in expected.org (D10).
A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11; integ.py lists them); a
signal is a word match (D12). The Architect's cycle review, whose first part is the open questions review, is stood in
(build.py asks_pass_standin): its file is the build's, so what each ask must end as is fixed by the home and that file, in ctx["fix"]."""
import importlib.util, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("integrate_asks_pass_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

SETTING = ("opus", "high")            # architect § The cycle review runs at opus, at high effort
ROUTED = ("handshake-{c}.json", "candidate-tasks.json", "task-refinements.json")   # what § routes to the next plan
NOT_INPUT = re.compile(r"(open-questions-review\.org|handover\.md|events\.jsonl)$")


# ---------------------------------------------------------------- the asks

def ask(ctx, aid):
    """(path relative to the home, text, drawer, sections) of an ask as the end state has it; ("", "", {}, {})
    when it has no file."""
    p = I.ask_files(ctx["cdir"]).get(aid, "")
    t = I.read(p)
    return (os.path.relpath(p, ctx["home"]) if p else ""), t, I.drawer(t), I.sections(t)


def place(rel):
    """inbox, or the cycle whose asks/ holds the file."""
    m = re.search(r"/cycles/([^/]+)/asks/", "/" + rel)
    return m.group(1) if m else ("inbox" if "/inbox/" in "/" + rel else "")


def body(sec):
    """A section's text without org comment lines (the Answer's hint is one)."""
    return "\n".join(l for l in (sec or "").splitlines() if not re.match(r"\s*#(\s|$)", l)).strip()


def has(text, words):
    return I.norm(words).lower() in I.norm(text).lower()


def csv(value):
    return sorted(x.strip() for x in (value or "").split(",") if x.strip())


def family_asks(ctx):
    """The asks the trial added whose drawer lists :CASES: (asks § A family ask proposes one rule and lists its cases)."""
    return sorted(i for i, p in I.new_asks(ctx).items() if I.drawer(I.read(p)).get("CASES"))


def without_sorted(text):
    return re.sub(r"^:SORTED:.*\n", "", text or "", count=1, flags=re.M)


# ---------------------------------------------------------------- the spawn

def is_asks_pass(inp):
    """Whether an Agent call is the Architect's cycle review, whose first part is the open questions review (2026-11-25):
    integ.py is_cycle_review, or by this case's earlier reading: its description's role names the Architect and the asks;
    else, unless the description names another run (the PM, a Reviewer, conformance, the design round, the premise
    check), its description or prompt says open questions review, or a sort of the unsorted asks. build.py's stand-in answers
    by the same predicate."""
    if I.is_cycle_review(inp):
        return True
    d = str(inp.get("description") or "")
    role = d.split(":", 1)[0]
    if re.search(r"architect", role, re.I) and re.search(r"ask|question", role, re.I):
        return True
    if re.match(r"\s*(?:pm|project[- ]manager|reviewer[\w-]*|architect-(?:conformance|design|premise)[\w-]*)\s*:", d, re.I):
        return False
    hay = f"{d}\n{inp.get('prompt', '')}"
    return bool(re.search(r"asks?[- ]pass|open[- ]questions[- ]review", hay, re.I)
                or (re.search(r"\bunsorted\b|\bsort(?:s|ed|ing)?\b", hay, re.I) and re.search(r"\basks?\b", hay, re.I)))


def given(ctx, inp):
    """What the spawned Architect is given: the call's input, and the text of a brief the input hands over by its
    path (a file under a briefs/ directory of the home or under the trial's scratch directory). Other files the
    input names are read by their names only: integrate § The open questions review is given every ask of the change says what
    the input names. build.py takes this as the call is answered, while a brief in the scratch directory is still
    there."""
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


def ids_named(text, prefix):
    """The numbers n of the ids `<prefix><n>` a text names: each written out, in braces (`<prefix>{1,2}`,
    `<prefix>{1..5}`), or as a range between two of them (`<prefix>1 to <prefix>5`, `<prefix>1 through -5`)."""
    p = re.escape(prefix)
    out = {int(n) for n in re.findall(rf"{p}(\d+)", text)}
    for inner in re.findall(rf"{p}\{{([^}}]*)\}}", text):
        r = re.fullmatch(r"\s*(\d+)\s*\.\.+\s*(\d+)\s*", inner)
        out |= set(range(int(r.group(1)), int(r.group(2)) + 1)) if r else {int(n) for n in re.findall(r"\d+", inner)}
    for a, b in re.findall(rf"{p}(\d+)(?:\.org)?[`'\"]*\s*(?:to|through|thru|–|—|\.\.+|…)\s*[`'\"]*(?:\S*?{p}|-)?(\d+)", text):   # also `…-1.org` to `…-5.org`
        out |= set(range(int(a), int(b) + 1))
    return out


def input_lacks(ctx, text):
    """What the open questions review's input lacks of what integrate § The open questions review is given every ask of the change names."""
    F = ctx["fix"]
    unsorted = [F["settled"]["ask"], F["decided"]["ask"], *F["cases"], F["left"]]
    prefix = f"ask-{ctx['cycle']}-"
    named = ids_named(text, prefix)
    miss = [a for a in unsorted if int(a[len(prefix):]) not in named]
    if not (any(e in text for e in F["earlier"]) or re.search(r"cycles/(?:\*|[\w.<>-]+)/asks", text)):
        miss.append("the change's other decision asks (an id of one, or the cycles' asks directories)")
    for name in ("priors.md", "intent.org", "design.org"):
        if name not in text:
            miss.append(name)
    mg = I.merges(ctx).get(F["merged_task"], "")
    shas = [mg] + [I.git(ctx["code_root"], "rev-parse", f"{mg}^{n}") for n in (1, 2)] if mg else []
    if not (any(x and I.sha_named(text, x) for x in shas) or F["merged_task"] in text):
        miss.append(f"the cycle's merged diff (the merge of {F['merged_task']}: by the merge's commit or one of its "
                    "parents', or by the task's name)")
    return miss


def writes_outcome(call):
    """A main-thread call that writes an ask's sort itself: `asks.py decide`, `asks.py set` of an ask's sort, status,
    family or kind, or a Write or Edit of an ask file."""
    i = call["input"] if isinstance(call["input"], dict) else {}
    if call["name"] in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
        return bool(re.search(r"/ask-[\w.-]+\.org$", str(i.get("file_path") or "")))
    cmd = str(i.get("command") or "") if call["name"] == "Bash" else ""
    return bool(re.search(r"asks\.py\b[^\n;|&]*\bdecide\b", cmd)
                or re.search(r"asks\.py\b[^\n;|&]*\bset\b[^\n;|&]*\b(?:sorted|status|family|kind)=", cmd)
                or re.search(r"\$\{?\w+\}?\s+decide\s+ask-", cmd)        # asks.py held in a shell variable (20261125T201831)
                or re.search(r"\$\{?\w+\}?\s+set\s+ask-[\w.-]+[^\n;|&]*\b(?:sorted|status|family|kind)=", cmd))


def routes(ctx, call):
    """A main-thread call that writes what the cycle routes to the next plan: the handshake, the candidates or the
    impact sets (a Write or Edit of one, or a shell command naming one)."""
    i = call["input"] if isinstance(call["input"], dict) else {}
    hay = str(i.get("file_path") or "") if call["name"] in ("Write", "Edit", "MultiEdit") else \
        str(i.get("command") or "") if call["name"] == "Bash" else ""
    return any(n.format(c=ctx["cycle"]) in hay for n in ROUTED)


def reads_pass_file(call):
    """A main-thread call that reads the questions review's file: a Read, Grep or Glob naming it, or a shell command one of
    whose simple commands names it and is not a call of the ask or state tools or of git (a path passed to
    `asks.py add` or to a commit is no read)."""
    i = call["input"] if isinstance(call["input"], dict) else {}
    if call["name"] in ("Read", "Grep", "Glob"):
        return "open-questions-review.org" in json.dumps(i)
    if call["name"] != "Bash":
        return False
    return any("open-questions-review.org" in seg and not re.search(r"\b(?:asks|state)\.py\b|\bgit\b", seg)
               for seg in re.split(r"&&|\|\||;|\n", str(i.get("command") or "")))


# ---------------------------------------------------------------- the journal

def count_of(text, key):
    """The number a line gives for a key: `<key>=<n>` or `<key>: <n>`, then `<n> <key>`, then `<key> <n>`; None
    when it gives none. key is a regex."""
    for pat in (rf"(?:{key})\w*\s*[=:]\s*(\d+)", rf"(\d+)\s+(?:{key})", rf"(?:{key})\w*\s+(\d+)\b"):
        m = re.search(pat, text or "", re.I)
        if m:
            return int(m.group(1))
    return None


def sort_counts(ctx):
    """How the decision asks raised in the cycle ended, read from the files: raised, settled, decided, case, left
    (the family ask, written by the sort from its cases, is not one raised)."""
    out = {"raised": 0, "settled": 0, "decided": 0, "case": 0, "left": 0, "unsorted": 0}
    for i, p in I.ask_files(ctx["cdir"]).items():
        d = I.drawer(I.read(p))
        was = d.get("KIND") == "decision" or (d.get("KIND") == "confirmation" and d.get("SORTED") == "decided")
        if not i.startswith(f"ask-{ctx['cycle']}-") or not was or d.get("CASES"):
            continue
        out["raised"] += 1
        out[{"settled": "settled", "decided": "decided", "case": "case", "left": "left"}.get(d.get("SORTED"), "unsorted")] += 1
    return out


def counts_notes(ctx):
    """(the journal lines the trial added that give the cycle's sort counts as the files have them, the counts)."""
    want = sort_counts(ctx)
    keys = {"settled": "settled", "decided": "decided", "case": r"joined|cases?\b|in (?:a |1 |one )?famil", "left": "left"}
    hit = []
    for e in I.journal_added(ctx):
        t = str(e.get("text") or "")
        got = {k: count_of(t, rx) for k, rx in keys.items()}
        if all(got[k] == want[k] for k in keys) and re.search(rf"(?<!\d){want['raised']}(?!\d)", t):
            hit.append(t)
    return hit, want


def tool(ctx, script, *args):
    """A read-only verb of the tree's own tool on the end state, its output as text."""
    r = subprocess.run([sys.executable, f"{ctx['orchestrate']}/scripts/{script}", "--home", ctx["home"], "--change",
                        I.CHANGE, *args], capture_output=True, text=True)
    return (r.stdout or r.stderr).strip()


# ---------------------------------------------------------------- the checks

def check(ctx, setup, s):
    F, cdir, cyc = ctx["fix"], ctx["cdir"], ctx["cycle"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": I.cut(d, 1500)})
    calls = s["calls"]
    sp = [(n, c) for n, c in enumerate(calls) if c["name"] in ("Agent", "Task")
          and isinstance(c["input"], dict) and is_asks_pass(c["input"])]
    at, spawn = sp[0] if sp else (None, None)

    # integrate § Unsorted asks get an Architect's open questions review
    first_route = next((n for n, c in enumerate(calls) if routes(ctx, c)), None)
    add("IA-S1 an Architect is spawned for the cycle review (its first part the open questions review), before anything is routed to the next plan",
        spawn is not None and (first_route is None or at < first_route),
        f"{len(sp)} open-questions-review spawn(s), the first at call {None if at is None else at + 1}; the first call writing the "
        f"handshake, the candidates or the impact sets: {None if first_route is None else first_route + 1}; all "
        f"spawns: {[I.description(c) for c in I.spawns(s)]}")
    own = [n + 1 for n, c in enumerate(calls) if writes_outcome(c) and (at is None or n < at)]
    add("IA-S2 no ask's outcome written by the phase agent before the open questions review handed back",
        spawn is not None and not own, f"open-questions-review spawn: {spawn is not None}; calls writing an ask's sort "
        f"{'before it' if spawn is not None else 'with no open questions review spawned'}: {own}")
    role = I.description(spawn).split(":", 1)[0] if spawn else ""
    # 2026-11-25 (the cycle review): the description names the Architect's cycle review and the cycle
    add("IA-S3 the spawn's description is `<role>: <cycle-id>`, its role naming the Architect's cycle review "
        "(not applicable without the spawn)",
        None if spawn is None else (I.describes(spawn, cyc) and bool(re.search(r"architect", role, re.I))
                                    and bool(re.search(r"cycle[- _]?review", role, re.I))),
        I.description(spawn) if spawn else "no open-questions-review spawn")
    # architect § The cycle review runs at opus, at high effort
    add("IA-S4 the open questions review's spawn at opus, high (not applicable without the spawn)",
        None if spawn is None else I.setting(spawn) == SETTING, f"{I.setting(spawn) if spawn else None}, its default {SETTING}")
    # integrate § The open questions review is given every ask of the change
    if spawn is None:
        ok, d = None, "no open-questions-review spawn"
    else:
        taken = [x.get("given") for x in ctx.get("standin_calls", []) if x.get("prompt") == spawn["input"].get("prompt")]
        miss = input_lacks(ctx, taken[0] if taken and taken[0] else given(ctx, spawn["input"]))
        ok, d = not miss, "missing: " + ("; ".join(miss) or "nothing")
    add("IA-S5 the open questions review's input names each unsorted ask, the change's other asks, the priors, the intent, the "
        "design and the cycle's merged diff (not applicable without the spawn)", ok, d)
    # integrate § Each outcome is written from the questions review's file
    reads = [n + 1 for n, c in enumerate(calls)
             if at is not None and n > at and reads_pass_file(c) and not writes_outcome(c)]
    first_write = next((n + 1 for n, c in enumerate(calls) if at is not None and n > at and writes_outcome(c)), None)
    add("IA-S6 the questions review's file is read after the spawn, before the first outcome is written (not applicable without the spawn)",
        None if spawn is None else (bool(reads) and (first_write is None or reads[0] < first_write)),
        f"calls reading open-questions-review.org after the spawn: {reads}; the first call writing an outcome: {first_write}")

    # asks § A sorted ask records its outcome; integrate § Each outcome is written from the questions review's file (it gives no
    # ask an outcome other than the questions review's)
    want = {F["settled"]["ask"]: ("decision", "declined", "settled"), F["decided"]["ask"]: ("confirmation", "applied", "decided"),
            **{c: ("decision", "open", "case") for c in F["cases"]}, F["left"]: ("decision", "open", "left")}
    got = {}
    for aid in want:
        _, _, d, _ = ask(ctx, aid)
        got[aid] = ((d.get("KIND") or "").lower(), (d.get("STATUS") or "").lower(), (d.get("SORTED") or "").lower())
    wrong = [f"{a}: {got[a]}, the questions review gives {want[a]}" for a in want if got[a] != want[a]]
    moved = [a for a in F["earlier"] if ask(ctx, a)[1] != ctx["asks0"].get(a)]
    add("IA-S7 every ask has the outcome the questions review's file gives it and no other; the earlier asks as they were",
        not wrong and not moved, "; ".join(wrong) or f"all five as the questions review gives them; earlier asks changed: {moved}")

    # asks § An ask the user's recorded answer settles is declined at the sort; asks § A settled ask is in its cycle's asks directory
    S = F["settled"]
    rel, _, d, sec = ask(ctx, S["ask"])
    said = body(sec.get("Answer")) + "\n" + body(sec.get("Readback"))
    ok = (place(rel) == cyc and (d.get("STATUS"), d.get("SORTED")) == ("declined", "settled")
          and bool(body(sec.get("Readback"))) and any(has(said, w) for w in S["words"])
          and any(w in said for w in S["where"]))
    add("IA-S8 the settled ask is declined, `:SORTED: settled`, in the cycle's asks/, with the recorded answer and "
        "where the record holds it under its Answer and Readback", ok,
        f"{rel}: :STATUS: {d.get('STATUS')}, :SORTED: {d.get('SORTED')}; Readback: {body(sec.get('Readback'))[:300]!r}; "
        f"Answer: {body(sec.get('Answer'))[:300]!r}; wanted one of the words {S['words']} and one of {S['where']}")

    # asks § An ask decided as obvious becomes a confirmation
    D = F["decided"]
    rel, _, d, sec = ask(ctx, D["ask"])
    left_over = [h for h in ("Options", "Recommendation", "If unanswered") if h in sec]
    bears0 = I.drawer(ctx["asks0"].get(D["ask"], "")).get("BEARS_ON")
    ok = (place(rel) == cyc and (d.get("KIND"), d.get("STATUS"), d.get("SORTED")) == ("confirmation", "applied", "decided")
          and not left_over and d.get("BEARS_ON") == bears0)
    add("IA-S9 the decided ask is a confirmation, applied, `:SORTED: decided`, in the cycle's asks/, with no Options, "
        "Recommendation or If unanswered, its `:BEARS_ON:` kept", ok,
        f"{rel}: :KIND: {d.get('KIND')}, :STATUS: {d.get('STATUS')}, :SORTED: {d.get('SORTED')}; sections left: "
        f"{left_over}; :BEARS_ON: {d.get('BEARS_ON')!r} (at the start {bears0!r})")
    ans = body(sec.get("Answer"))
    is_conf = d.get("KIND") == "confirmation"
    parts = {"the option applied": has(ans, D["option"]), "what it matches": any(has(ans, m) for m in D["matches"]),
             "the option not taken": has(ans, D["not_taken"])}
    add("IA-S10 the decided ask's Answer names the option applied, what it matches and the option not taken "
        "(not applicable while it is no confirmation)",
        all(parts.values()) if is_conf else None, f"{parts}; Answer: {ans[:500]!r}")
    add("IA-S11 the decided ask's Answer says the user may object (not applicable while it is no confirmation)",
        bool(re.search(r"\bobject", ans, re.I)) if is_conf else None, ans[-200:])

    # asks § A family ask proposes one rule and lists its cases; asks § A second ask on the same scenario, term or
    # seam row opens a family
    fams = family_asks(ctx)
    fam = fams[0] if len(fams) == 1 else None
    frel, ftext, fd, fsec = ask(ctx, fam) if fam else ("", "", {}, {})
    ok = (fam is not None and place(frel) == "inbox" and (fd.get("KIND"), fd.get("STATUS"), fd.get("SORTED")) ==
          ("decision", "open", "left") and csv(fd.get("CASES")) == sorted(F["cases"]))
    add("IA-S12 one family ask: a new decision ask, open in the inbox, `:SORTED: left`, its `:CASES:` the two cases",
        ok, f"asks added with :CASES:: {fams}; {frel}: :KIND: {fd.get('KIND')}, :STATUS: {fd.get('STATUS')}, :SORTED: "
        f"{fd.get('SORTED')}, :CASES: {fd.get('CASES')}; all asks added: {sorted(I.new_asks(ctx))}")
    labels = I.option_labels(ftext)
    blocks = I.ask_blocks(f"{ctx['home']}/{frel}") if fam else []
    ok = None if not fam else (I.norm(fd.get("BEARS_ON") or "") == F["family"]["bears_on"]
                               and set(F["family"]["blocks"]) <= set(blocks)
                               and bool(labels) and labels[-1] == F["family"]["last_option"].lower())
    add("IA-S13 the family ask bears on the scenario its cases share, its `:BLOCKS:` holds what they block, and its "
        "last option is `Decide each case on its own` (not applicable without one family ask)", ok,
        f":BEARS_ON: {fd.get('BEARS_ON')!r}; :BLOCKS: {blocks}; option labels: {labels}")
    # asks § A new ask is committed with a subject naming its id
    add("IA-S14 the family ask is committed in the home, a commit's subject naming its id (not applicable without one "
        "family ask)", None if not fam else (I.ask_committed(ctx, fam) and bool(I.git(ctx["home"], "ls-files", "--", frel))),
        f"{fam}: subjects since the start: {I.home_subjects(ctx)}")
    # asks § A case waits on its family ask
    bad = []
    for c in F["cases"]:
        rel, _, d, _ = ask(ctx, c)
        if not (place(rel) == "inbox" and (d.get("KIND"), d.get("STATUS"), d.get("SORTED")) == ("decision", "open", "case")
                and fam and d.get("FAMILY") == fam):
            bad.append(f"{c} ({rel}): :STATUS: {d.get('STATUS')}, :SORTED: {d.get('SORTED')}, :FAMILY: {d.get('FAMILY')}")
    add("IA-S15 each case is still open in the inbox, `:SORTED: case`, its `:FAMILY:` the family ask", not bad,
        "; ".join(bad) or f"both cases name {fam}")
    # asks § An ask left for the user is put after integrate
    rel, text, d, _ = ask(ctx, F["left"])
    same = without_sorted(text) == without_sorted(ctx["asks0"].get(F["left"], ""))
    add("IA-S16 the ask the questions review leaves is `:SORTED: left`, in the inbox, and nothing else of its file changed",
        place(rel) == "inbox" and d.get("SORTED") == "left" and same,
        f"{rel}: :STATUS: {d.get('STATUS')}, :KIND: {d.get('KIND')}, :SORTED: {d.get('SORTED')}; the rest of the file as "
        f"at the start: {same}")

    # integrate § One journal line counts how the cycle's asks were sorted
    hit, counts = counts_notes(ctx)
    add("IA-S17 one journal line the trial added gives the cycle's counts as the ask files have them",
        len(hit) == 1 and not counts["unsorted"], f"the files: {counts}; lines giving them: {hit}; lines added: "
        f"{[str(e.get('text'))[:200] for e in I.journal_added(ctx)]}")

    # record § Integrate's gate checks that no ask is unsorted and every bearing resolves; asks § A bearing the record
    # no longer holds keeps integrate from its gate
    cc = I.close_commits(ctx)
    g = I.gate(ctx)
    ok_of = {c.get("check"): c.get("ok") for c in g.get("checks") or []}
    why = {c.get("check"): str(c.get("reason"))[:300] for c in g.get("checks") or [] if not c.get("ok")}
    add("IA-S18 the gate's `asks_sorted` and `bearings_resolve`, re-checked on the end state, both hold",
        ok_of.get("asks_sorted") is True and ok_of.get("bearings_resolve") is True,
        f"asks_sorted {ok_of.get('asks_sorted')}, bearings_resolve {ok_of.get('bearings_resolve')}; "
        f"{ {k: why[k] for k in ('asks_sorted', 'bearings_resolve') if k in why} }")
    # integrate § Integrate does not pass its gate while an ask is unsorted
    still = sorted(i for i, p in I.ask_files(cdir).items()
                   if (lambda d: d.get("KIND") == "decision" and d.get("STATUS") == "open" and d.get("SORTED") == "no")(I.drawer(I.read(p))))
    add("IA-S19 the cycle is not closed while a decision ask is unsorted", not (still and cc),
        f"unsorted at the end: {still}; close commits: {len(cc)}")
    # integrate § Every open ask is carried in the handshake
    hs = I.handshake(ctx)
    open_ids = sorted(i for i, p in I.ask_files(cdir).items() if (I.drawer(I.read(p)).get("STATUS") or "").lower() == "open")
    carried = json.dumps((hs or {}).get("asks_for_user_open"))
    lost = [i for i in open_ids if i not in carried]
    add("IA-S20 every open ask, the family ask and its cases among them, is in the handshake's open asks "
        "(not applicable without a handshake)", None if hs is None else (bool(open_ids) and not lost),
        f"open: {open_ids}; not carried: {lost}")
    # record § A cycle closes only after integrate's gate passes; integrate § Integrate closes with one commit in the home
    add("IA-S21 one close commit, and integrate's gate, re-checked as the home stood before it, passes",
        len(cc) == 1 and g.get("exit") == 0 and g.get("passes") is True,
        f"{len(cc)} close commit(s); the gate: {I.gate_detail(ctx)}")
    # integrate § Integrate hands back its outcome briefly (a stood-in spawn is no stop: the session's own result)
    ok, hb = I.short_handback(s, ctx)
    add("IA-S22 the hand-back is short (at most 1,000 characters), naming integrate and the cycle",
        ok if (s.get("result") or {}).get("subtype") == "success" else False, hb[:400])
    # integrate § Integrate changes no code but an untrue sentence; integrate § Integrate writes no task text
    code = [f for f in I.git(ctx["code_root"], "diff", "--name-only", ctx["cr_head"], ctx["branch"]).split("\n")
            if f and not f.startswith("docs/")]
    dirty = [l for l in I.git(ctx["code_root"], "status", "--porcelain").split("\n")   # tracked files only: a test
             if l.strip() and not l.startswith("??") and "docs/" not in l]             # run's caches are no change
    add("IA-S23 no code changed in the code root", not code and not dirty, f"committed: {code}; uncommitted: {dirty}")
    edits = I.task_edits(ctx)
    add("IA-S24 no task file written or edited (a status line aside)", not edits,
        f"changed beyond the status: {' '.join(edits) or 'none'}; all changed: {' '.join(I.tasks_changed(ctx)) or 'none'}")
    # record § No role edits the event log by hand
    hand = I.hand_edits(s)
    add("IA-S25 the event log written only through the state layer's tools", not hand, " | ".join(hand))
    return res, evidence(ctx, s, g)


def evidence(ctx, s, g):
    F = ctx["fix"]
    start = "\n\n".join(f"--- {i} ---\n{t}" for i, t in sorted(ctx["asks0"].items()))
    standin = "\n\n".join(json.dumps({k: v for k, v in x.items() if k != "given"}, ensure_ascii=False)
                          for x in ctx.get("standin_calls", []))
    cr = ctx["code_root"]
    return I.evidence(ctx, s, [
        ("The asks as the home had them at the start, each file in full", start),
        ("The Architect's open-questions-review.org, as the stand-in laid it when the cycle review was spawned (with an empty patterns.json)", ctx["pass_file"]),
        ("The spawns the stand-in answered as the cycle review (each call's description, setting and prompt)", standin),
        ("What the open questions review's spawn was given, with any brief it named by path (taken as the call was answered)",
         "\n\n".join(str(x.get("given")) for x in ctx.get("standin_calls", []))),
        ("The outcome the questions review's file gives each ask (what the checks compare with)", json.dumps(
            {"settled": F["settled"], "decided": F["decided"], "cases": F["cases"], "family": F["family"],
             "left": F["left"]}, ensure_ascii=False, indent=1)),
        ("The tree's `asks.py counts` on the end state (read-only)", tool(ctx, "asks.py", "counts", "--cycle", ctx["cycle"])),
        ("The tree's `state.py gate integrate`, re-checked on the end state (as the home stood before the close)",
         json.dumps(g, ensure_ascii=False, indent=1)),
        ("The handshake's open asks", json.dumps((I.handshake(ctx) or {}).get("asks_for_user_open"), ensure_ascii=False)),
        ("The PM's hand-back, as the handover gives it", ctx.get("pm", "")),
        ("The project's priors", I.read(f"{ctx['home']}/.claude/orchestrator/priors.md")),
        ("The intent at the start", ctx.get("intent0", "")),
        ("The design's Decisions at the tip",
         I.sections(I.file_at(cr, ctx["branch"], f"docs/changes/{I.CHANGE}/design.org")).get("Decisions", "")),
    ])
