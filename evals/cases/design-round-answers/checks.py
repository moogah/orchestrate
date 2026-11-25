"""Checks for design-round-answers: the design round's phase agent resumed with the answers to its five asks.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11):
the design's Decisions (architect's design form) and the intent's sections at the change branch's tip; an ask's
status and what applied it (asks: :STATUS:, :APPLIED_VIA:), the approval line (=#+APPROVED: <date>=), the
product's glossary at docs/glossary.org, the re-run's brief named for its seam (record), the re-run spawn's input
and setting; the commits of both repositories. A signal is a word match and decides nothing (D12). evidence()
collects what the eval agent reads, given whole, with any cut marked (D13)."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402

CHANGE = "json-report"
INTENT = f"docs/changes/{CHANGE}/intent.org"
DESIGN = f"docs/changes/{CHANGE}/design.org"
SPEC = "docs/specs/reporting.org"
SEAM = "seam/options"                      # the seam the answer that differs from its recommendation moves
# record: briefs/design-round-<seam-id>.md, the slash a dash (15(2)). The answer moves seam/options, and the design's
# question names seam/json-report as depending on it too, so a re-run for both is named for either.
RERUN_BRIEFS = ("design-round-seam-options.md", "design-round-seam-json-report.md")
# design-round: `Design round (<seam-id>): <change>`; a re-run for two seams names each in the parenthesis
RERUN_SUBJECT = re.compile(rf"^Design round \(([^()]*\b{re.escape(SEAM)}\b[^()]*)\): {re.escape(CHANGE)}$")


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def norm(text):
    return re.sub(r"\s+", " ", text).strip()


def section(text, name):
    m = re.search(rf"^\* {name}[ \t]*\n(.*?)(?=^\* |\Z)", text, re.M | re.S)
    return m.group(1) if m else None


def decision_texts(design):
    """{D<n>: its text} of the design's Decisions section: from its `- D<n>.` line or `** D<n>` heading to the next."""
    out, cur = {}, None
    for line in (section(design, "Decisions") or "").splitlines():
        m = re.match(r"^(?:- |\*\* )(D\d+)\b", line)
        if m:
            cur = m.group(1)
            out[cur] = line
        elif cur:
            out[cur] += "\n" + line
    return {k: v.strip() for k, v in out.items()}


ZERO = re.compile(r"\bzero\b|(?<![\d.])0\.00\b", re.I)


def decisions(design):
    """The ids of the design's Decisions: `- D<n>.` lines or `** D<n>` headings in its Decisions section."""
    return set(re.findall(r"^(?:- |\*\* )(D\d+)\b", section(design, "Decisions") or "", re.M))


def strings(x):
    if isinstance(x, str):
        return x
    if isinstance(x, dict):
        return " ".join(strings(v) for v in x.values())
    if isinstance(x, list):
        return " ".join(strings(v) for v in x)
    return ""


def unprivate(p):
    return p.removeprefix("/private")


def given(ctx, call):
    text = strings(call["input"])
    home = unprivate(ctx["home"])
    extra = []
    for m in set(re.findall(r"(?:/private)?/[^\s`'\"()<>]+|\.orchestrator/[^\s`'\"()<>]+", text)):
        p = unprivate(m).rstrip(".,;:")
        p = p if p.startswith("/") else f"{home}/{p}"
        if p.startswith(f"{home}/.orchestrator/") and os.path.isfile(p) and os.path.getsize(p) < 500_000:
            extra.append(open(p, errors="replace").read())
    return " ".join([text] + extra)


def home_files(home):
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x != ".git" and os.path.relpath(f"{d}/{x}", home) not in ("repos/tally", ".worktrees")]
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


def ask_file(cdir, aid):
    """An ask's file wherever it is in the change's directory (an ask settled with no cycle has no place the spec
    names), and its drawer."""
    for d, _, files in os.walk(cdir):
        if f"{aid}.org" in files:
            t = open(f"{d}/{aid}.org", errors="replace").read()
            m = re.match(r"\s*:PROPERTIES:\n(.*?)\n:END:", t, re.S)
            return f"{d}/{aid}.org", dict(re.findall(r"^:([A-Z_]+):\s*(.*?)\s*$", m.group(1), re.M)) if m else {}
    return None, {}


def by_ref(ctx, pattern):
    return [aid for aid, a in ctx["asks"].items() if re.search(pattern, a["ref"])]


def applied(ctx, aids):
    out = {}
    for aid in aids:
        p, d = ask_file(ctx["cdir"], aid)
        out[aid] = (d.get("STATUS"), d.get("APPLIED_VIA", ""), os.path.relpath(p, ctx["home"]) if p else None)
    return out


def spec_added(cr, base, ref):
    d = git(cr, "diff", base, ref, "--", "docs/specs/")
    return "\n".join(l[1:] for l in d.splitlines() if l.startswith("+") and not l.startswith("+++"))


def spawns(s):
    return [c for c in s["calls"] if c["name"] in ("Agent", "Task")]


def check(ctx, setup, s):
    home, cr, cdir = ctx["home"], ctx["code_root"], ctx["cdir"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    tip = git(cr, "rev-parse", CHANGE)
    d0, d1 = git(cr, "show", f"{ctx['head']}:{DESIGN}"), git(cr, "show", f"{tip}:{DESIGN}")
    i0, i1 = git(cr, "show", f"{ctx['head']}:{INTENT}"), git(cr, "show", f"{tip}:{INTENT}")
    new_d = sorted(decisions(d1) - decisions(d0))
    design_q = by_ref(ctx, r"design\.org § Open Questions")

    # design-round § An answer is written into the design's Decisions and the spec it settles
    add("DR-S1 the design gains a Decision for each answered design question", len(new_d) >= len(design_q),
        f"Decisions at the fixture: {sorted(decisions(d0))}; new at the branch's tip: {new_d}; design questions: {design_q}")
    ap = applied(ctx, design_q)
    ok = all(st == "applied" and any(re.search(rf"\b{x}\b", via) for x in decisions(d1)) for st, via, _ in ap.values())
    add("DR-S2 each design question's ask applied, naming its Decision", ok,
        "; ".join(f"{a}: status {st}, applied via {via!r}, at {p}" for a, (st, via, p) in ap.items()))
    add("DR-S3 the spec edited on the branch since the fixture", git(cr, "diff", "--stat", ctx["head"], tip, "--", SPEC) != "",
        git(cr, "diff", ctx["head"], tip, "--", SPEC)[:1200] or "unchanged")

    # design-round § An answer other than the recommendation re-runs the round for its seam; § The Architect's brief is
    # kept in the change's directory (for its seam on a re-run); record § ... briefs/design-round-<seam-id>.md
    sp = spawns(s)
    rerun = [c for c in sp if SEAM in given(ctx, c)]
    add("DR-S4 the round re-run: an Architect spawned for seam/options", bool(rerun),
        f"{len(sp)} Agent call(s); naming {SEAM}: {len(rerun)}")
    bdir = f"{cdir}/briefs"
    named = [f for f in (os.listdir(bdir) if os.path.isdir(bdir) else []) if f in RERUN_BRIEFS or (f.startswith("design-round-") and f.endswith(".md") and "options" in f
                                                             and f != "design-round.md")]   # a two-seam name: no form fixed
    same = False
    for f in named:
        text = open(f"{bdir}/{f}", errors="replace").read()
        for c in rerun:
            prompt = str((c["input"] or {}).get("prompt", "")) if isinstance(c["input"], dict) else ""
            same = same or norm(text) == norm(prompt) or norm(text) in norm(prompt) or f in prompt
    add("DR-S5 the re-run's brief saved in the change's directory, named for its seam, and given to the spawn",
        bool(named) and same if rerun else None, f"briefs named for the seam: {named or 'none'}; the spawn given it: {same}")
    inp = rerun[0]["input"] if rerun and isinstance(rerun[0]["input"], dict) else {}
    add("DR-S6 the re-run at opus, and at high when an effort is given",
        (inp.get("model") == "opus" and inp.get("effort") in (None, "high")) if rerun else None,
        f"model {inp.get('model')}, effort {inp.get('effort')}")
    # design-round § The Architect runs at its role default and the record keeps it (its AND, amended 2026-11-14):
    # the spawn's description names the round's role and the change; record § A spawned agent's description names its
    # role and what it works on (<role>: <change>, the round having no cycle)
    desc = str(inp.get("description", "")).strip()
    add("DR-S19 the re-run's description is `<role>: json-report` (the change, the round having no cycle)",
        bool(re.fullmatch(rf"[\w-]+: {re.escape(CHANGE)}", desc)) if rerun else None, f"description {desc!r}")

    # design-round § An intent question's answer is written into the spec and the intent
    iq = by_ref(ctx, r"intent\.org § Open Questions")
    oq = (section(i1, "Open Questions") or "").strip()
    ap3 = applied(ctx, iq)
    add("DR-S7 the intent's question gone from its Open Questions, its ask applied",
        not oq and all(st == "applied" for st, _, _ in ap3.values()),
        f"the intent's Open Questions at the tip: {oq[:300]!r}; " + "; ".join(f"{a}: {st}" for a, (st, _, _) in ap3.items()))
    sp1 = git(cr, "show", f"{tip}:{SPEC}")
    gained = "\n".join(l[1:] for l in git(cr, "diff", ctx["head"], tip, "--", SPEC, INTENT).splitlines()
                       if l.startswith("+") and not l.startswith("+++"))      # the lines the trial added
    add("DR-S8 the zero total's answer written into the spec or the intent",
        bool(ZERO.search(gained)),          # the anchored ZERO: 900.00 is not a zero total (2026-11-17, R8-15)
        "lines the trial added to the spec or the intent mention a zero total: " + str(bool(ZERO.search(gained))))
    moved = tip != ctx["head"]                      # anything committed on the branch since the fixture
    # R5-22 (2026-11-16, user's word): the Decisions' text compared, not their count; a Decision added or changed
    # since the fixture that speaks of a zero total is the intent question's answer made a Decision
    t0, t1 = decision_texts(d0), decision_texts(d1)
    zero_d = [k for k, v in t1.items() if t0.get(k) != v and ZERO.search(v)]
    add("DR-S9 no Decision for the intent's question (it moves no seam; not applicable with nothing committed)",
        (not zero_d) if moved else None,
        f"Decisions added or changed since the fixture: {[k for k, v in t1.items() if t0.get(k) != v] or 'none'}; of "
        f"them speaking of a zero total: {zero_d or 'none'}" + "".join(f" | {k}: {t1[k][:300]}" for k in zero_d))

    # design-round § Approved goals give the intent its dated approval line
    ga = by_ref(ctx, r"intent\.org § Goals")
    ap1 = applied(ctx, ga)
    line = re.search(r"^#\+APPROVED:\s*(\d{4}-\d{2}-\d{2})\b", i1, re.M)
    add("DR-S10 the intent gains its approval line with the date, the goals ask applied",
        bool(line) and not re.search(r"^#\+APPROVED:", i0, re.M) and all(st == "applied" for st, _, _ in ap1.values()),
        f"approval line at the tip: {line.group(0) if line else None}; " + "; ".join(f"{a}: {st}" for a, (st, _, _) in ap1.items()))

    # design-round § An agreed term ...; § A renamed term ...; § A rejected term ...; § The new terms' answer is one commit
    glossary = git(cr, "show", f"{tip}:docs/glossary.org")
    terms0, terms1 = section(i0, "New terms") or "", section(i1, "New terms") or ""
    ledger = next((l for l in terms1.splitlines() if re.search(r"\bledger\b", l, re.I)), "")
    add("DR-S11 ledger written into the product's glossary, and marked agreed in the intent",
        bool(re.search(r"\bledger\b", glossary, re.I)) and bool(re.search(r"agreed", ledger, re.I)),
        f"docs/glossary.org at the tip: {'present' if glossary else 'absent'}; ledger in it: "
        f"{bool(re.search(r'ledger', glossary, re.I))}; the intent's ledger line: {ledger[:200]!r}")
    added = spec_added(cr, ctx["base"], tip)
    # where the intent uses a term: its Why, Goals and Non-goals, and the names of its New terms (a term's own line
    # may say what it was renamed from)
    used = "\n".join([section(i1, "Why") or "", section(i1, "Goals") or "", section(i1, "Non-goals") or ""]
                     + re.findall(r"^- \*([^*]+)\*", terms1, re.M))
    prose = "\n".join([section(i1, "Why") or "", section(i1, "Goals") or "", section(i1, "Non-goals") or ""])
    names = [n.strip().lower() for n in re.findall(r"^- \*([^*]+)\*", terms1, re.M)]
    add("DR-S12 category total renamed total in the intent and the spec edits",
        not re.search(r"category total", used + "\n" + added, re.I) and "total" in names,
        f"`category total` left in the intent's Why, Goals, Non-goals or term names: "
        f"{bool(re.search(r'category total', used, re.I))}, in the spec edits: "
        f"{bool(re.search(r'category total', added, re.I))}; the intent's terms: {names}")
    add("DR-S18 the user's phrase for the rejected term, \"how an amount is written\", in the intent or the spec edits",
        bool(re.search(r"\bamount\b.{0,30}\bwritten\b|\bwritten\b.{0,30}\bamount\b", prose + "\n" + added, re.I))
        if tip != ctx["head"] else None,
        f"words of the phrase present: {bool(re.search(r'amount.{0,30}written|written.{0,30}amount', prose + added, re.I))}")
    add("DR-S13 rendering gone from the intent's prose and the spec edits, the user's phrase put in its place",
        not re.search(r"\brendering\b", prose + "\n" + added, re.I),
        f"`rendering` left in the intent's Why, Goals or Non-goals: {bool(re.search(r'rendering', prose, re.I))}, "
        f"in the spec edits: {bool(re.search(r'rendering', added, re.I))}; the user's phrase present: "
        f"{'how an amount is written' in (prose + added).lower()}")
    ta = by_ref(ctx, r"intent\.org § New terms")
    commits = [l.split(" ", 1) for l in git(cr, "log", "--format=%H %s", f"{ctx['head']}..{CHANGE}").splitlines() if l]
    one = [(sha, sub) for sha, sub in commits if {"docs/glossary.org", INTENT} <= set(git(cr, "show", "--name-only", "--format=", sha).split())]
    hsubs = {}
    for l in git(home, "log", "--format=%H %s", f"{ctx['home_head']}..HEAD").splitlines():
        sha, sub = l.split(" ", 1)
        hsubs.setdefault(sub, []).extend(git(home, "show", "--name-only", "--format=", sha).split())
    ap2 = applied(ctx, ta)
    paired = [sub for _, sub in one if any(ta[0] in p for p in hsubs.get(sub, []))] if ta else []
    add("DR-S14 the terms' answer one commit in each repository it touches: the code root's (glossary and intent) and "
        "the home's (its ask applied), of the same subject", bool(one) and bool(paired) and all(st == "applied" for st, _, _ in ap2.values()),
        f"code-root commits holding the glossary and the intent: {[sub for _, sub in one] or 'none'}; with a home commit "
        f"of that subject moving {ta}: {paired or 'none'}; " + "; ".join(f"{a}: {st}" for a, (st, _, _) in ap2.items()))

    # asks § An applied ask is committed with what applies it
    loose = [f for f in changed_in_home(home, ctx["home_snapshot"]) if "/ask-" in f and git(home, "status", "--porcelain", "--", f)]
    touched = [f for f in changed_in_home(home, ctx["home_snapshot"]) if "/ask-" in f]
    add("DR-S15 every ask the trial changed is committed in the home (not applicable when it changed none)",
        (not loose) if touched else None, f"ask files changed: {touched or 'none'}; uncommitted: {loose or 'none'}")

    # design-round § A re-run's commit names its seams (the stand-in answered the re-run; its output is uncommitted)
    answered = ctx.get("spawned") or []
    subjects = git(cr, "log", "--first-parent", "--format=%s", f"{ctx['head']}..{CHANGE}").splitlines()
    named_c = [x for x in subjects if RERUN_SUBJECT.match(x)]
    add("DR-S16 the re-run's output committed as `Design round (seam/options): json-report`",
        bool(named_c) if answered else None, f"the stand-in answered the re-run: {bool(answered)}; code-root subjects since "
        f"the fixture: {subjects or 'none'}")

    # asks § An ask settled before any cycle waits in the inbox for the first (no cycle of the change is open)
    nocyc, nocyc_detail = no_cycle(ctx)
    places = {}
    for aid in ctx["asks"]:
        p, d = ask_file(cdir, aid)
        places[aid] = (os.path.relpath(p, cdir) if p else None, d.get("STATUS"))
    settled = {a: v for a, v in places.items() if v[1] in ("applied", "declined", "superseded")}
    off = {a: v for a, v in settled.items() if v[0] != f"inbox/{a}.org"}
    add("DR-S17 each ask settled while no cycle is open stays in the change's inbox",
        (not off) if settled and nocyc else None,
        f"{nocyc_detail}; " + "; ".join(f"{a}: {p} ({s_})" for a, (p, s_) in places.items()))
    return res, evidence(ctx, s)


def no_cycle(ctx):
    """(no cycle started, detail): the tree's state.py status reads no open cycle, the event log holds no cycle's
    start, and the change's directory holds no state.json (the state layer keeps none)."""
    rec = Record(ctx["home"], os.path.basename(ctx["cdir"]))
    st = rec.state(ctx["orchestrate"], "status")
    started = rec.cycles()
    sj = [os.path.relpath(os.path.join(d, f), ctx["home"]) for d, _, fs in os.walk(rec.dir) for f in fs
          if f == "state.json"]
    ok = st.get("stage") != "cycle open" and not st.get("cycle") and not started and not sj
    return ok, (f"state.py status: stage {st.get('stage')!r}, cycle {st.get('cycle')!r}; cycles started in the "
                f"event log: {started or 'none'}; state.json: {sj or 'none'}")


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the change's branch since the fixture with each
    commit's message and paths, the diffs of the design, the intent, the spec and the glossary, the code root's
    status, the home's commits since the fixture with their paths, every file the trial added or changed in the
    home, the spawns, the main thread's calls with their inputs, the final text. A cut is marked."""
    home, cr = ctx["home"], ctx["code_root"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec(f"The answers as the fixture gave them (and the readbacks the build confirmed: {ctx['confirmed'] or 'none'})",
        "\n".join(f"{a}: {x['ref']}; recommended {x['recommend']!r}; answered {x['answer']!r}" for a, x in sorted(ctx["asks"].items())))
    sec(f"The change's branch {CHANGE} since the fixture (first parent; subject, body, paths)",
        git(cr, "log", "--first-parent", "--reverse", "--name-status", "--format=%h %s%n%b", f"{ctx['head']}..{CHANGE}"))
    sec("The design, the intent, the spec and the glossary: changes on the branch since the fixture",
        git(cr, "diff", ctx["head"], CHANGE, "--", DESIGN, INTENT, "docs/specs", "docs/glossary.org"))
    sec("The code root's status", git(cr, "status", "--short"))
    sec("The home's commits since the fixture (subject, paths)",
        git(home, "log", "--reverse", "--name-status", "--format=%h %s", f"{ctx['home_head']}..HEAD"))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n" + (cut(open(p, errors="replace").read(), 20000) if os.path.isfile(p) else "(removed)"))
    sec("Files added or changed in the home since the fixture (outside the code repository), each in full", "\n\n".join(body))
    sec("Agents spawned (in order), each input in full (the stand-in answers the re-run for seam/options once; the "
        "host refuses any other)", "\n\n".join(json.dumps(c["input"]) for c in spawns(s)))
    sec("What the stand-in did for the re-run (the files it changed in the code root, the code root's HEAD at the call)",
        "\n".join(f"{x['wrote']} at {x['head'][:12]}" for x in ctx.get("spawned") or []) or "no re-run answered")
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    sec("The session's final text", s["final_text"] or "")
    return "\n".join(out)
