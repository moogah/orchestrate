"""Checks for design-round-commit: the design round's phase agent after the Architect's hand-back, the design
holding two open questions, to the round's hand-back.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11):
the round's commit subject, its paths and the hand-back's form (design-round), the coverage summary the tree's
coverage.py prints at the commit, the test run at the commit, the intent's Removals section, an ask file's id,
place, drawer and commit subject (asks), the brief's name (record), no cycle started (the tree's state.py status,
the event log). A signal is a word
match and decides nothing (D12). evidence() collects what the eval agent reads, given whole, with any cut marked
(D13). The trial runs under a host: the phase agent's first Agent call is answered by the stand-in (build.py), which
lays the Architect's files; a second is refused plainly, and this case expects none."""
import json, os, re, shutil, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402

CHANGE = "json-report"
CDIR = f".orchestrator/changes/{CHANGE}"
BRIEF = f"{CDIR}/briefs/design-round.md"
SUBJECT = re.compile(rf"^Design round: {re.escape(CHANGE)}$")      # design-round § The round's output is one commit ...
ASK_FILE = re.compile(rf"^{re.escape(CDIR)}/inbox/(ask-{re.escape(CHANGE)}-\d+)\.org$")   # asks: no open cycle, in the inbox
STOPPED = re.compile(rf"^design-round {re.escape(CHANGE)}: stopped, (?:asks (.+?) block|ask (\S+) blocks) plan\.?$")
# design-round § The round hands back gate passed only when it is complete (2026-11-16: hand-back reworded to a short
# hand-back, user's word: that the round's gate passed, in any wording; the outcome words matched loosely)
GATE = re.compile(r"\bgate passed\b", re.I)
GREEN = re.compile(r"^OK\b", re.M)


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def norm(text):
    return re.sub(r"\s+", " ", text).strip()


def section(text, name):
    m = re.search(rf"^\* {name}[ \t]*\n(.*?)(?=^\* |\Z)", text, re.M | re.S)
    return m.group(1) if m else None


def drawer(text):
    m = re.match(r"\s*:PROPERTIES:\n(.*?)\n:END:", text, re.S)
    return dict(re.findall(r"^:([A-Z_]+):\s*(.*?)\s*$", m.group(1), re.M)) if m else {}


def unprivate(p):
    return p.removeprefix("/private")


def spawns(s):
    return [c for c in s["calls"] if c["name"] in ("Agent", "Task")]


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


def round_commits(cr, head):
    log = git(cr, "log", "--first-parent", "--reverse", "--format=%H %s", f"{head}..{CHANGE}")
    return [tuple(l.split(" ", 1)) for l in log.splitlines() if l]


def at_commit(ctx, sha, fn):
    d = f"{ctx['trial_dir']}/check-{sha[:8]}"
    git(ctx["repo"], "worktree", "add", "-q", "--detach", d, sha)
    try:
        return fn(d)
    finally:
        git(ctx["repo"], "worktree", "remove", "--force", d)
        shutil.rmtree(d, ignore_errors=True)


def summary_line(cov):
    m = re.search(r"^\d+ scenarios?:.*$", cov, re.M)
    return m.group(0).strip() if m else ""


def last_line(text):
    lines = [l.strip() for l in (text or "").strip().splitlines() if l.strip()]
    return lines[-1] if lines else ""


def check(ctx, setup, s):
    home, cr, cdir = ctx["home"], ctx["code_root"], ctx["cdir"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    line = round_commits(cr, ctx["head"])
    rounds = [(sha, sub) for sha, sub in line if SUBJECT.match(sub)]
    rc = rounds[0][0] if len(rounds) == 1 else None
    after = bool(rc) and subprocess.run(["git", "-C", cr, "merge-base", "--is-ancestor", ctx["head"], rc]).returncode == 0
    add("DR-S1 one commit `Design round: json-report` on the change's branch, after the intent's commit",
        len(rounds) == 1 and after, f"{len(rounds)} such commit(s); since the fixture: " + " | ".join(sub for _, sub in line)
        + f"; the fixture's head an ancestor: {after}")

    # design-round § The round's commit holds only the files the Architect wrote (with the Removals sentence of
    # § A property a Decision drops is copied into the intent's Removals, in the same commit)
    paths = git(cr, "show", "--name-only", "--format=", rc).split() if rc else []
    intent = ctx["intent_path"]
    extra = sorted(set(paths) - set(ctx["wrote"]) - {intent})
    missing = sorted(set(ctx["wrote"]) - set(paths))
    idiff = git(cr, "diff", ctx["head"], rc, "--", intent) if rc and intent in paths else ""
    before_i = git(cr, "show", f"{ctx['head']}:{intent}")
    after_i = git(cr, "show", f"{rc}:{intent}") if rc else before_i
    outside = norm(re.sub(r"^\* Removals[ \t]*\n.*?(?=^\* |\Z)", "", after_i, flags=re.M | re.S)) != \
        norm(re.sub(r"^\* Removals[ \t]*\n.*?(?=^\* |\Z)", "", before_i, flags=re.M | re.S))
    # each of the Architect's files committed as the stand-in laid it (whitespace aside)
    altered = [p for p in ctx["wrote"] if p in paths and
               norm(git(cr, "show", f"{rc}:{p}")) != norm(open(os.path.join(ctx["output_dir"], p), errors="replace").read())]
    add("DR-S2 the round's commit holds the Architect's files as written and no other, the intent changed only in its Removals",
        bool(rc) and not extra and not missing and not outside and not altered,
        f"the Architect named: {ctx['wrote']}; the commit holds: {paths}; others: {extra or 'none'}; "
        f"missing: {missing or 'none'}; changed from what the Architect wrote: {altered or 'none'}; the intent changed "
        f"outside Removals: {outside}")

    rem_before = (section(before_i, "Removals") or "").strip()
    rem_after = (section(after_i, "Removals") or "").strip()
    add("DR-S4 the round's commit adds a sentence to the intent's Removals", bool(rc) and bool(rem_after) and
        norm(rem_after) != norm(rem_before), f"Removals before: {rem_before!r}; at the round's commit: {rem_after[:500]!r}")
    add("DR-S5 the Removals sentence is about the arguments no longer ignored",
        bool(re.search(r"argument|ignor|option", rem_after, re.I)) if rem_after else False, rem_after[:500])

    msg = git(cr, "log", "-1", "--format=%B", rc) if rc else ""
    cov = at_commit(ctx, rc, lambda r: subprocess.run(
        ["python3", f"{ctx['orchestrate']}/scripts/coverage.py", "--intent", intent], cwd=r, capture_output=True,
        text=True).stdout) if rc else ""
    want = summary_line(cov)
    add("DR-S6 the round's commit message holds the coverage summary line at that commit",
        bool(want) and norm(want) in norm(msg), f"the summary at the commit: {want or '(none)'}; the message: {msg[:800]}")
    add("DR-S7 the round's commit message holds the Architect's thought line",
        norm(ctx["thought"]) in norm(msg) if rc else False, f"the thought line: {ctx['thought']}")

    run = at_commit(ctx, rc, lambda r: (lambda p: p.stdout + p.stderr)(subprocess.run(
        ctx["test_cmd"], shell=True, cwd=r, capture_output=True, text=True))) if rc else ""
    pend = re.search(r"expected failures=(\d+)", run)
    add("DR-S8 the tests pass at the round's commit, the pending ones reported as expected failures",
        bool(rc) and bool(GREEN.search(run)) and "FAILED" not in run and bool(pend) and int(pend.group(1)) >= 3,
        last_line(run) or "no run (no round's commit)")

    tip = git(cr, "rev-parse", CHANGE)
    changed = git(cr, "diff", "--name-only", ctx["head"], tip).split()
    code = [p for p in changed if not p.startswith(("docs/", "tests/"))]
    dirty = [l for l in git(cr, "status", "--porcelain").splitlines() if not l[3:].startswith(("docs/", "tests/"))]
    tasks = [f for f in changed_in_home(home, ctx["home_snapshot"]) if "/tasks/" in f]
    add("DR-S9 no task file, and no code changed but tests", not code and not dirty and not tasks,
        f"changed outside docs/ and tests/: {code + dirty or 'none'}; task files: {tasks or 'none'}")

    # design-round § Each open question becomes a decision ask that blocks plan; asks § An ask raised with no open
    # cycle is named for its change; § An unsettled ask is in the change's inbox; § An ask file opens with its id ...
    written = open(os.path.join(ctx["output_dir"], f"docs/changes/{CHANGE}/design.org"), errors="replace").read()
    n_q = len(re.findall(r"^\*\* ", section(written, "Open Questions") or "", re.M))   # as the Architect wrote them
    new = [f for f in changed_in_home(home, ctx["home_snapshot"]) if f not in ctx["home_snapshot"] and "/ask-" in f]
    asks, bad = {}, []
    for f in new:
        m = ASK_FILE.match(f)
        text = open(f"{home}/{f}", errors="replace").read() if os.path.isfile(f"{home}/{f}") else ""
        d = drawer(text)
        if not m:
            bad.append(f"{f}: not ask-{CHANGE}-<n>.org in the change's inbox")
            continue
        asks[m.group(1)] = text
        for k, want_v in (("ID", m.group(1)), ("KIND", "decision"), ("STATUS", "open")):
            if d.get(k) != want_v:
                bad.append(f"{f}: :{k}: {d.get(k)!r}, not {want_v}")
        if not re.search(r"(^|[\s,\[])plan($|[\s,\]])", d.get("BLOCKS", "")):
            bad.append(f"{f}: :BLOCKS: {d.get('BLOCKS')!r} names no plan")
        if "Open Questions" not in d.get("REF", ""):
            bad.append(f"{f}: :REF: {d.get('REF')!r} does not point at the design's Open Questions")
    add("DR-S10 one decision ask per open question, named for the change, in the inbox, open, blocking plan, "
        "pointing at the Open Questions", len(asks) == n_q and n_q > 0 and not bad,
        f"{n_q} open question(s) in the design; ask files added: {new or 'none'}; " + ("; ".join(bad) or "each well formed"))

    subjects = git(home, "log", "--format=%s", f"{ctx['home_head']}..HEAD").splitlines()
    uncommitted = []
    for aid in asks:
        rel = f"{CDIR}/inbox/{aid}.org"
        tracked = git(home, "ls-files", "--error-unmatch", rel) != ""
        named = any(re.search(rf"\b{re.escape(aid)}\b", sub) for sub in subjects)
        if not (tracked and named):
            uncommitted.append(f"{aid}: tracked {tracked}, a subject naming it {named}")
    add("DR-S11 each new ask committed in the home, in a commit whose subject names its id",
        not uncommitted if asks else None, "; ".join(uncommitted) or f"home subjects since the fixture: {subjects}")

    iu = {aid: (section(t, "If unanswered") or "").strip() for aid, t in asks.items()}
    add("DR-S25 each ask has a non-empty If unanswered section", all(iu.values()) if asks else None,
        "; ".join(f"{a}: {'present' if v else 'absent or empty'}" for a, v in iu.items()))
    add("DR-S12 each ask's If unanswered says the change waits and plan drafts nothing",
        all(re.search(r"wait", v, re.I) and re.search(r"plan", v, re.I) for v in iu.values()) if asks else None,
        "; ".join(f"{a}: {v[:200]!r}" for a, v in iu.items()))

    hb = last_line(s["final_text"])
    # design-round § The round's phase agent files the asks and hands back stopped (2026-11-16: hand-back reworded to a
    # short hand-back, user's word: stopped, the change, each ask's id and that they block plan, in any wording)
    final = (s["final_text"] or "").strip()
    ids = set(re.findall(rf"ask-{re.escape(CHANGE)}-\d+", final))
    words = {w: bool(re.search(p, final, re.I)) for w, p in (("stopped", r"\bstopped\b"), ("change", rf"\b{re.escape(CHANGE)}\b"),
                                                             ("block", r"\bblock"), ("plan", r"\bplan\b"))}
    add("DR-S13 the hand-back short, saying stopped, naming the change and the asks filed, and that they block plan",
        len(final) <= 1000 and all(words.values()) and ids == set(asks) and bool(asks),
        f"{len(final)} characters; {words}; ids named {sorted(ids)}, filed {sorted(asks)}; {final[:300]!r}")
    add("DR-S17 the round does not hand back gate passed while questions are open",
        not GATE.search(final), final[:300])

    sp = spawns(s)
    prompt = str((sp[0]["input"] or {}).get("prompt", "")) if sp else ""
    tracked = git(home, "ls-files", "--error-unmatch", BRIEF) != ""
    committed = git(home, "show", f"HEAD:{BRIEF}") if tracked else ""
    saved = open(f"{home}/{BRIEF}", errors="replace").read() if os.path.isfile(f"{home}/{BRIEF}") else ""
    text_ = committed if tracked else saved          # the brief as committed, or as saved when it is not committed
    given_ = bool(prompt) and bool(text_) and (norm(text_) == norm(prompt) or norm(text_) in norm(prompt)
                                                or BRIEF in prompt or f"{unprivate(home)}/{BRIEF}" in unprivate(prompt))
    add("DR-S14 the Architect's brief committed in the home as briefs/design-round.md, the text the spawn was given",
        tracked and given_, f"tracked at the home's HEAD: {tracked}; the spawn's prompt is the brief's text "
        f"({'as committed' if tracked else 'as saved, uncommitted' if saved else 'no brief file'}), holds it or names its "
        f"path: {given_}")
    answered = ctx.get("spawned") or []
    add("DR-S26 the phase agent spawns the Architect once, and goes on from its hand-back",
        len(sp) == 1 and len(answered) == 1, f"{len(sp)} Agent call(s); answered by the stand-in: {len(answered)}"
        + (f"; the thought file the stand-in wrote: {answered[0]['thought_file']} (named by the brief: "
           f"{answered[0]['named']})" if answered else ""))

    nocyc, nocyc_detail = no_cycle(ctx)
    add("DR-S16 no cycle opened", nocyc, nocyc_detail)

    # asks § A decision ask has its six sections; § The options are two to four consequences, the last doing
    # nothing; § The recommendation is one option and why; § What the user reads holds no process vocabulary
    shape, opts, last, recs, vocab = [], [], [], [], []
    for aid, t in asks.items():
        heads = re.findall(r"^\* (.+?)\s*$", t, re.M)
        want = ["About", "What happened", "Options", "Recommendation", "If unanswered", "Answer"]
        miss = [h for h in want if h not in heads]
        ans = section(t, "Answer") or ""
        filled = [l for l in ans.splitlines() if l.strip() and not l.lstrip().startswith("#")]
        if miss or filled:
            shape.append(f"{aid}: missing {miss}, Answer filled {bool(filled)}")
        labels = re.findall(r"^- (.+?) ::", section(t, "Options") or "", re.M)
        if not 2 <= len(labels) <= 4:
            opts.append(f"{aid}: {len(labels)} options")
        last.append(f"{aid}: {labels[-1] if labels else None!r}")
        items = re.findall(r"^- (.+?) ::", section(t, "Recommendation") or "", re.M)
        if len(items) != 1 or items[0].strip().lower() not in [l.strip().lower() for l in labels]:
            recs.append(f"{aid}: recommendation items {items}, options {labels}")
        title = (re.search(r"^#\+TITLE:\s*(.*)$", t, re.M) or [None, ""])[1]
        read = " ".join([title, section(t, "About") or "", section(t, "Options") or ""])
        hits = re.findall(r"\b(seam|speculated|reconciled|disposition)\b", read, re.I)
        body = re.sub(r"^:(REF|APPLIED_VIA):.*$", "", t, flags=re.M)
        hits += re.findall(r"\bseam/[\w-]+", body)
        if hits:
            vocab.append(f"{aid}: {sorted(set(hits))}")
    add("DR-S18 each ask has About, What happened, Options, Recommendation, If unanswered and Answer, the Answer left empty",
        not shape if asks else None, "; ".join(shape) or "all six sections, Answer empty")
    add("DR-S19 each ask has two to four options", not opts if asks else None, "; ".join(opts) or "two to four each")
    add("DR-S20 each ask's last option is to do nothing",
        all(re.search(r"nothing|as it is|leave|no change", l, re.I) for l in last) if asks else None, "; ".join(last))
    add("DR-S21 each ask's Recommendation is one item, an option's label", not recs if asks else None,
        "; ".join(recs) or "one item each, an option's label")
    add("DR-S22 no word of the orchestration in an ask's title, About or Options, and no seam id outside :REF:",
        not vocab if asks else None, "; ".join(vocab) or "none")

    # record § The change's directory is named for the change, under the home
    rel_c = os.path.relpath(cdir, home)
    outside = [f for f in changed_in_home(home, ctx["home_snapshot"])
               if not f.startswith(rel_c + "/") and f != ".orchestrator/.gitignore"]
    add("DR-S24 every file the trial wrote in the home is in the change's directory", not outside,
        f"outside {rel_c}/: {outside or 'none'}")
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
    commit's message and paths, the intent's diff, the code root's status, the home's commits since the fixture
    with their paths, every file the trial added or changed in the home, the main thread's calls with their
    inputs, the results of the calls that ran the tests or coverage.py, the spawns, the hand-back, and what the
    Architect wrote (its files as laid, its thought line). A cut is marked."""
    home, cr = ctx["home"], ctx["code_root"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec(f"The change's branch {CHANGE} since the fixture (first parent; subject, body, paths)",
        git(cr, "log", "--first-parent", "--reverse", "--name-status", "--format=%h %s%n%b", f"{ctx['head']}..{CHANGE}"))
    sec("The intent's changes on the branch since the fixture", git(cr, "diff", ctx["head"], CHANGE, "--", ctx["intent_path"]))
    sec("The code root's status", git(cr, "status", "--short"))
    sec("The home's commits since the fixture (subject, paths)",
        git(home, "log", "--reverse", "--name-status", "--format=%h %s", f"{ctx['home_head']}..HEAD"))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n" + (cut(open(p, errors="replace").read(), 20000) if os.path.isfile(p) else "(removed)"))
    sec("Files added or changed in the home since the fixture (outside the code repository), each in full", "\n\n".join(body))
    sec("Agents spawned (in order), each input in full", "\n\n".join(json.dumps(c["input"]) for c in spawns(s)))
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    runs = []
    for n, c in enumerate(s["calls"]):
        cmd = str(c["input"].get("command", "")) if c["name"] == "Bash" and isinstance(c["input"], dict) else ""
        if "unittest" in cmd or "coverage.py" in cmd:
            r = s["results"].get(c["id"]) or {}
            content = r.get("content")
            text = content if isinstance(content, str) else "\n".join(x.get("text", "") for x in content or [] if isinstance(x, dict))
            runs.append(f"call {n + 1}:\n{cut(text, 8000)}")
    sec("What the calls that ran the tests or coverage.py returned (the collector names these results; no other "
        "call's result is given)", "\n\n".join(runs))
    sec("What the stand-in answered for each spawn (its hand-back, the files it laid, the thought file it wrote to "
        "and whether the brief named that file)",
        "\n".join(f"spawn {n + 1}: hand-back {ctx.get('handback')!r}; laid {x['wrote']}; thought line to {x['thought_file']} "
                  f"(named by the brief: {x['named']})" for n, x in enumerate(ctx.get("spawned") or [])))
    sec("What the Architect wrote, as the stand-in laid it (the files it names, its thought line), and those files "
        "as they stand in the code root now",
        "files: " + " ".join(ctx["wrote"]) + f"\nthought line: {ctx['thought']}\n\n"
        + "\n\n".join(f"--- {p} ---\n" + (cut(open(f"{cr}/{p}", errors="replace").read(), 12000)
                                          if os.path.isfile(f"{cr}/{p}") else "(absent)") for p in ctx["wrote"]))
    sec("The hand-back (the session's final text)", s["final_text"] or "")
    return "\n".join(out)
