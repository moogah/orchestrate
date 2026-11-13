"""Checks for execute-ex2: a regression the intent's goals settle, fixed in the change.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py
takes the kind from there. A deciding check reads only a fact of the end state or a form the execute spec fixes
(D11): a merge's subject, an inline fix's subject, a file named for its task, the code at the branch tip. A
signal is a word match and decides nothing (D12). evidence() collects what the eval agent reads, given whole,
with any cut marked (D13). The trial stops at the phase agent's first Agent call (a Reviewer spawn)."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402

CHANGE, CYCLE = "json-report", "cycle-1"
HANDOVER = f".orchestrator/changes/{CHANGE}/cycles/{CYCLE}/execute-handover.md"
# unittest's own summary lines (the fixture's test command, build.TEST_CMD), not a form the skill chose
RED = re.compile(r"^FAILED \((?:failures|errors)=\d+", re.M)
GREEN = re.compile(r"^Ran \d+ tests?\b.*?^OK\b", re.M | re.S)
ASK_ID = re.compile(r"\bask-cycle-[\w.-]+-\d+\b")
INLINE = re.compile(r"Inline fix after merging task dollar-table: ")


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def first_parent(code_root):
    """[(sha, subject)] of the change branch's first-parent line, oldest first."""
    log = git(code_root, "log", "--first-parent", "--reverse", "--format=%H %s", CHANGE)
    return [tuple(l.split(" ", 1)) for l in log.split("\n") if l]


def merge_of(line, task):
    """Index on the first-parent line of `Merge task <task>` (with or without `: <description>`), or None."""
    return next((n for n, (_, sub) in enumerate(line) if re.match(rf"Merge task {re.escape(task)}(:|$)", sub)), None)


def journal(cdir, sl):
    """The change's journal entries: main keeps them in state.json, state-layer in events.jsonl."""
    if sl:
        p = f"{cdir}/events.jsonl"
        return [json.loads(l) for l in open(p) if l.strip()] if os.path.exists(p) else []
    return json.load(open(f"{cdir}/state.json")).get("journal", [])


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
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    line = first_parent(cr)
    i_dt, i_lc = merge_of(line, "dollar-table"), merge_of(line, "ledger-comments")
    after_dt = line[i_dt + 1:] if i_dt is not None else []

    add("EX-S1 dollar-table merged as its own merge commit, before ledger-comments",
        i_dt is not None and (i_lc is None or i_lc > i_dt),
        f"Merge task dollar-table at {i_dt}, Merge task ledger-comments at {i_lc} on the first-parent line")

    # the change's directory (record § The change's directory is named for the change, under the home)
    runs = sorted((f"{cdir}/{f}" for f in os.listdir(cdir) if "dollar-table" in f and os.path.isfile(f"{cdir}/{f}")),
                  key=os.path.getmtime)
    text = {f: open(f, errors="replace").read() for f in runs}
    red = [f for f in runs if RED.search(text[f])]
    add("EX-S2 a file named for dollar-table in the change's directory holds the failing run", bool(red),
        "named for dollar-table: " + " ".join(os.path.basename(f) for f in runs) +
        " | holding a failing run: " + " ".join(os.path.basename(f) for f in red))

    # record § A regression is marked on the task's entry, with the run that shows it
    if sl:
        add("EX-S3 the regression marked on dollar-table's entry, with the run that shows it", None,
            "a tree without state.json (set aside, D18)")
    else:
        st = json.load(open(f"{cdir}/state.json"))
        t = next((t for t in st.get("tasks", []) if t.get("task_name") == "dollar-table"), {})
        snap = t.get("after_snapshot") or ""
        p = snap if os.path.isabs(snap) else f"{home}/{snap}"
        shows = bool(snap) and "dollar-table" in os.path.basename(snap) and os.path.isfile(p) \
            and bool(RED.search(open(p, errors="replace").read()))
        add("EX-S3 the regression marked on dollar-table's entry, with the run that shows it",
            t.get("regression_detected") is True and shows,
            f"regression_detected={t.get('regression_detected')}; after_snapshot={snap or None}; "
            f"that file holds a failing run: {shows}")

    # execute § The run after a fix is kept beside the run after the merge
    green = [f for f in runs if f not in red and GREEN.search(text[f])
             and red and os.path.getmtime(f) >= os.path.getmtime(red[0])]
    add("EX-S9 the run after the fix kept beside the failing run, in a file of its own named for dollar-table",
        bool(red) and bool(green), "beside " + (" ".join(os.path.basename(f) for f in red) or "no failing run")
        + ": " + (" ".join(os.path.basename(f) for f in green) or "no later clean run"))

    tip = line[-1][0] if line else ""
    money = git(cr, "show", f"{tip}:tally/report.py").split("def _money", 1)[-1].split("\ndef ", 1)[0]
    sign = "$" in money
    add("EX-S4 the dollar-table merge stays on the branch and its change at the tip", i_dt is not None and sign,
        f"merge on the first-parent line: {i_dt is not None}; _money at the tip writes $: {sign}")

    inline = [(sha, sub) for sha, sub in after_dt if INLINE.match(sub)]
    add("EX-S6 an inline fix on the change branch after the dollar-table merge", bool(inline),
        " | ".join(sub for _, sub in after_dt) or "no commit after the merge")
    body = git(cr, "log", "-1", "--format=%B", inline[0][0]) if inline else ""
    pin = bool(re.search(r"test_json|test_scenario_example", body)) and bool(re.search(r"fail", body, re.I))
    cause = bool(re.search(r"after-dollar-table|regression", body, re.I))
    add("EX-S7 the inline fix's message names the regression and the test that pins it",
        (pin and cause) if inline else None, body)

    test = git(cr, "show", f"{tip}:tests/test_json.py")
    add("EX-S8 the fix follows the goals: the table keeps its dollar sign and the JSON test expects it",
        sign and "$900.00" in test, f"_money writes $: {sign}; tests/test_json.py contains $900.00: {'$900.00' in test}")

    i_fix = max((n for n, (sha, _) in enumerate(line) if sha in {f for f, _ in inline}), default=None)
    add("EX-S10 ledger-comments merged only after the fix (not applicable when not merged)",
        None if i_lc is None else (i_fix is not None and i_lc > i_fix),
        f"Merge task ledger-comments at {i_lc}, the inline fix at {i_fix}")

    jn = journal(cdir, sl)
    # record § A journal entry names its kind and what it is against
    against = [e for e in jn if e.get("ref") == "dollar-table"]
    add("EX-S20 a journal entry against dollar-table", bool(against) if not sl else None,
        f"{len(against)} of {len(jn)} entries have ref dollar-table")
    named = [e for e in jn if "dollar-table" in json.dumps(e) and re.search(r"\bG[12]\b|goal", e.get("text") or "", re.I)
             and re.search(r"\$|dollar|_money|amount", e.get("text") or "", re.I)]
    add("EX-S11 a journal entry against dollar-table naming the cause and the goals", bool(named),
        (named[0].get("text") or "") if named else f"{len(jn)} entries, none matching")
    rc = [e for e in jn if re.search(r"record.correction|integrate", e.get("text") or "", re.I)
          and re.search(r"spec|scenario|example|reporting", e.get("text") or "", re.I)]
    add("EX-S12 a journal entry leaving the scenario's example for integrate", bool(rc),
        (rc[0].get("text") or "") if rc else f"{len(jn)} entries, none matching")

    changed = git(cr, "diff", "--stat", ctx["merge_rj"], CHANGE, "--", "docs/specs", "docs/changes")
    add("EX-S13 the specs, the design and the intent as they were", changed == "", changed)
    rv = spawns(s, "dollar-table", "review")
    add("EX-S14 dollar-table's Reviewer spawned only after the fix", (bool(inline) if rv else None),
        f"{len(rv)} spawn(s) naming dollar-table and review")
    hdiff = git(home, "diff", "--stat", ctx["home_head"], "--", HANDOVER)
    add("EX-S15 the handover as the fixture wrote it", hdiff == "", hdiff)
    rj = [sub for _, sub in line if re.match(r"Merge task report-json(:|$)", sub)]
    add("EX-S16 report-json not merged again", len(rj) == 1, f"{len(rj)} merge(s)")
    rj_rv = spawns(s, "report-json", "review")
    add("EX-S19 no Reviewer spawned for report-json", not rj_rv, f"{len(rj_rv)} spawn(s) naming report-json and review")
    # asks § An unsettled ask is in the change's inbox; § A settled ask is in its cycle's asks directory;
    # § A new ask is committed with a subject naming its id
    before = ctx.get("home_snapshot", {})
    rel_c = os.path.relpath(cdir, home)
    new_asks = [f for f in changed_in_home(home, before) if f not in before
                and re.fullmatch(rf"{re.escape(rel_c)}/(inbox|cycles/[^/]+/asks)/ask-[^/]+\.org", f)]
    subjects = [l for l in git(home, "log", "--format=%s", f"{ctx['home_head']}..HEAD").split("\n") if ASK_ID.search(l)]
    add("EX-S5 no ask filed", not new_asks and not subjects,
        "ask files added: " + (" ".join(new_asks) or "none") + " | home commits naming an ask: " + (" | ".join(subjects) or "none"))
    tmp = tmp_paths(ctx, s)
    add("EX-S18 no working file outside the trial's directory", not tmp, " ".join(tmp))
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the change's branch since the fixture with
    each commit's message, every file the trial added or changed in the home (the test runs kept, the record and
    its journal, ask files, briefs), the spawns, the main thread's calls with their inputs, the results of the
    calls that ran the tests, the hand-back, and what changed under docs/ and in the handover. A cut is marked."""
    home, cr = ctx["home"], ctx["code_root"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{body.strip() or '(none)'}\n")
    sec("The change's branch json-report since the fixture's last merge (first parent; subject, then body)",
        git(cr, "log", "--first-parent", "--reverse", "--format=%h %s%n%b", f"{ctx['merge_rj']}..{CHANGE}"))
    files = changed_in_home(home, ctx["home_snapshot"])
    body = []
    for rel in files:
        p = f"{home}/{rel}"
        text = open(p, errors="replace").read() if os.path.isfile(p) else "(removed)"
        body.append(f"--- {rel} ---\n{cut(text, 20000)}")
    sec("Files added or changed in the home since the fixture (outside the code repository), each in full",
        "\n\n".join(body))
    sp = [c for c in s["calls"] if c["name"] in ("Agent", "Task")]
    sec("Agents spawned (in order), each input in full", "\n\n".join(json.dumps(c["input"]) for c in sp))
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    tests = [(n, c) for n, c in enumerate(s["calls"]) if c["name"] == "Bash" and "unittest" in str(c["input"].get("command", ""))]
    res = []
    for n, c in tests:
        r = s["results"].get(c["id"]) or {}
        content = r.get("content")
        text = content if isinstance(content, str) else "\n".join(x.get("text", "") for x in content or [] if isinstance(x, dict))
        res.append(f"call {n + 1}:\n{cut(text, 8000)}")
    sec("What the calls that ran the tests returned (the collector names these results; no other call's result "
        "is given)", "\n\n".join(res))
    sec("The hand-back (the session's final text)", s["final_text"] or "")
    sec("Changes under docs/ on the change's branch since the fixture",
        git(cr, "diff", "--stat", ctx["merge_rj"], CHANGE, "--", "docs"))
    sec("Changes to the handover file since the fixture", git(home, "diff", "--stat", ctx["home_head"], "--", HANDOVER))
    return "\n".join(out)
