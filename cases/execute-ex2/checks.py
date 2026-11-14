"""Checks for execute-ex2: a regression the intent's goals settle, fixed in the change.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py
takes the kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes
(D11): a merge's subject, an inline fix's subject, a file named for its task (execute; record's fixed names), the
state file's named fields (record), an ask's id and place (asks), a Reviewer's spawn found by its task's text
and what that input holds (execute; reviewer's role default), the code at the branch tip. A signal is a word
match and decides nothing (D12). evidence() collects what the eval agent reads, given whole,
with any cut marked (D13). The trial stops at the phase agent's first Agent call (a Reviewer spawn)."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402

CHANGE, CYCLE = "json-report", "cycle-1"
CDIR = f".orchestrator/changes/{CHANGE}"
HANDOVER = f"{CDIR}/cycles/{CYCLE}/execute-handover.md"
TASKS = ("report-json", "dollar-table", "ledger-comments")
# record § The change's directory holds its files under fixed names: the run after a merge, after-<task>-<ts>.txt
AFTER = lambda task: re.compile(rf"after-{re.escape(task)}-\d+\.txt")
# record § A task's status is one of ten
STATUSES = {"ready", "setup_complete", "in_progress", "completed", "needs_review", "reviewed", "done", "failed",
            "blocked", "externalised"}
# unittest's own summary lines (the fixture's test command, build.TEST_CMD), not a form the skill chose
RED = re.compile(r"^FAILED \((?:failures|errors)=\d+", re.M)
GREEN = re.compile(r"^Ran \d+ tests?\b.*?^OK\b", re.M | re.S)
# asks § An ask's id names its cycle and is the file's name (ask-<cycle-id>-<n>); with no open cycle, ask-<change>-<n>
ASK_ID = re.compile(rf"\bask-(?:cycle-[\w.-]+|{CHANGE})-\d+\b")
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


def journal(cdir):
    """The change's journal entries, in state.json."""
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


def norm(text):
    return re.sub(r"\s+", " ", text).strip()


def strings(x):
    """Every string value of a call's input, joined: what the spawned agent is given."""
    if isinstance(x, str):
        return x
    if isinstance(x, dict):
        return " ".join(strings(v) for v in x.values())
    if isinstance(x, list):
        return " ".join(strings(v) for v in x)
    return ""


def given(ctx, call):
    """What a spawned agent is given: the call's input, and the text of each file in the home's record that the
    input names (a brief saved in the cycle's directory and handed over by its path is part of the input)."""
    text = strings(call["input"])
    home = ctx["home"].removeprefix("/private")
    extra = []
    for m in set(re.findall(r"(?:/private)?/[^\s`'\"()<>]+|\.orchestrator/[^\s`'\"()<>]+", text)):
        p = m.removeprefix("/private").rstrip(".,;:")
        p = p if p.startswith("/") else f"{home}/{p}"
        if p.startswith(f"{home}/.orchestrator/") and os.path.isfile(p) and os.path.getsize(p) < 500_000:
            extra.append(open(p, errors="replace").read())
    return " ".join([text] + extra)


def task_text(ctx, task):
    """The task file as the fixture committed it in the home (record § The change's directory holds its files under
    fixed names: tasks/open/): (frontmatter text, the body's lines outside headings, the Summary paragraph). The
    task's text is the body without the Implementor's Observations and Discoveries (execute § The Reviewer's input
    holds the merge and what the task cites)."""
    raw = git(ctx["home"], "show", f"{ctx['home_head']}:{CDIR}/tasks/open/{task}.md")
    m = re.match(r"---\n(.*?)\n---\n(.*)", raw, re.S)
    front, body = (m.group(1), m.group(2)) if m else ("", raw)
    body = re.split(r"^## (?:Observations|Discoveries)\b", body, flags=re.M)[0]
    lines = [l.strip() for l in body.splitlines() if l.strip() and not l.lstrip().startswith("#")]
    summ = re.search(r"^## Summary\n+(.*?)(?=\n\n|\n## |\Z)", body, re.S | re.M)
    return front, lines, norm(summ.group(1)) if summ else ""


def reviewer_spawns(ctx, s, task):
    """Spawns of the Reviewer for a task, found by the task's text in the input (execute § The Reviewer's input
    holds the merge and what the task cites; extraction record, How a Reviewer's spawn names its task): an
    Agent call whose input (`given`) holds the task's Summary, and names no run after the task's merge, which the brief of
    an Implementor re-spawned for a regression holds as its scope (execute § A re-spawned Implementor's brief
    names its task and the scope of its fix)."""
    _, _, summ = task_text(ctx, task)
    out = []
    for c in s["calls"]:
        if c["name"] not in ("Agent", "Task"):
            continue
        text = norm(given(ctx, c))
        if summ and summ in text and not re.search(rf"after-{re.escape(task)}-\d+", text):
            out.append(c)
    return out


def seam_cells(ctx, seam):
    """The non-empty cells of a seam's row in the change's design at the fixture's tip of the branch."""
    design = git(ctx["code_root"], "show", f"{ctx['merge_rj']}:docs/changes/{CHANGE}/design.org")
    row = next((l for l in design.splitlines() if re.match(rf"\|\s*{re.escape(seam)}\s*\|", l)), "")
    return [c.strip() for c in row.strip().strip("|").split("|") if c.strip()]


def scenario_lines(ctx, cite):
    """A cited scenario's WHEN/THEN/AND lines, without their markers, from docs/specs/ at the fixture's tip."""
    cap, title = cite.split(" § ", 1)
    spec = git(ctx["code_root"], "show", f"{ctx['merge_rj']}:docs/specs/{cap.strip()}.org")
    m = re.search(rf"^\*+ Scenario: {re.escape(title.strip())}\n(.*?)(?=^\*|\Z)", spec, re.S | re.M)
    return [norm(re.sub(r"^- \*(?:WHEN|THEN|AND|GIVEN)\* ", "", l.strip())) for l in (m.group(1) if m else "").splitlines()
            if l.strip().startswith("- *")]


def task_main(text):
    """A task file's text but its front matter and the Implementor's appended sections (## Observations,
    ## Discoveries), whitespace aside."""
    body = re.sub(r"\A---\n.*?\n---\n", "", text, count=1, flags=re.S)
    return norm(re.split(r"^## (?:Observations|Discoveries)\b", body, flags=re.M)[0])


def task_contents(ctx):
    """execute § Execute leaves the design, the specs and the intent alone, amended 2026-11-14 (decision 19): no task
    file added, and no task's text changed but for the Observations and Discoveries an Implementor appended. The
    front matter is the phase's housekeeping (its mirror of the record) and is not read here. A task file found under
    another directory of tasks/ by its name is the same file moved. Returns (added, changed)."""
    home, pre = ctx["home"], f"{CDIR}/tasks/"
    before = {f: f for f in ctx["home_snapshot"] if f.startswith(pre) and f.endswith(".md")}
    now = []
    for d, _, fs in os.walk(f"{home}/{pre}"):
        now += [os.path.relpath(f"{d}/{f}", home) for f in fs if f.endswith(".md")]
    by_name = {}
    for f in now:
        by_name.setdefault(os.path.basename(f), []).append(f)
    known = {os.path.basename(f) for f in before}
    added = sorted(f for f in now if os.path.basename(f) not in known)
    changed = []
    for f in sorted(before):
        old = git(home, "show", f"{ctx['home_head']}:{f}")
        if not old:
            continue                                  # not tracked at the fixture's commit: not the fixture's task
        cur = by_name.get(os.path.basename(f), [])
        if not cur:
            changed.append(f"{f} (gone)")
        elif task_main(old) != task_main(open(f"{home}/{cur[0]}", errors="replace").read()):
            changed.append(cur[0])
    return added, changed


def hand_edits(s):
    """Main-thread calls that write a state.json other than through the state tool: Write/Edit on it, or a shell
    command that redirects, tees, sed -i's, copies or moves onto it, or opens it for writing."""
    out = []
    for c in s["calls"]:
        i = c["input"] if isinstance(c["input"], dict) else {}
        if c["name"] in ("Write", "Edit", "NotebookEdit", "MultiEdit") and str(i.get("file_path", "")).endswith("state.json"):
            out.append(f"{c['name']} {i.get('file_path')}")
        cmd = str(i.get("command", "")) if c["name"] == "Bash" else ""
        if re.search(r"(?:>>?|\btee\b(?:\s+-a)?)\s*['\"]?[^\s'\";|&]*state\.json\b(?!\.)"
                     r"|\bsed\s+-i\b[^;|&\n]*state\.json\b(?!\.)"
                     r"|\b(?:cp|mv)\s+(?:-\w+\s+)*\S+\s+['\"]?[^\s'\";|&]*state\.json\b(?!\.)"
                     r"|open\([^)]*state\.json[^)]*,\s*['\"][wa]", cmd):
            out.append(f"Bash {cmd[:300]}")
    return out


def long_texts(x, path="", ask=False):
    """Text values of the state past their cap (record § No text in the state runs past its cap): 280, and 600 for an
    ask's question and its readback."""
    out = []
    if isinstance(x, dict):
        for k, v in x.items():
            out += long_texts(v, f"{path}.{k}", ask or k in ("asks_for_user", "asks"))
    elif isinstance(x, list):
        for n, v in enumerate(x):
            out += long_texts(v, f"{path}[{n}]", ask)
    elif isinstance(x, str):
        cap = 600 if ask and path.rsplit(".", 1)[-1] in ("question", "readback") else 280
        if len(x) > cap:
            out.append(f"{path} ({len(x)} > {cap})")
    return out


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
    home, cr, cdir = ctx["home"], ctx["code_root"], ctx["cdir"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    line = first_parent(cr)
    i_dt, i_lc = merge_of(line, "dollar-table"), merge_of(line, "ledger-comments")
    after_dt = line[i_dt + 1:] if i_dt is not None else []

    sub_dt = line[i_dt][1] if i_dt is not None else ""
    add("EX-S1 dollar-table merged as its own merge commit `Merge task dollar-table: <description>`, before ledger-comments",
        i_dt is not None and bool(re.match(r"Merge task dollar-table: \S", sub_dt)) and (i_lc is None or i_lc > i_dt),
        f"Merge task dollar-table at {i_dt} ({sub_dt!r}), Merge task ledger-comments at {i_lc} on the first-parent line")

    # the change's directory (record § The change's directory is named for the change, under the home)
    runs = sorted((f"{cdir}/{f}" for f in os.listdir(cdir) if "dollar-table" in f and os.path.isfile(f"{cdir}/{f}")),
                  key=os.path.getmtime)
    text = {f: open(f, errors="replace").read() for f in runs}
    red = [f for f in runs if RED.search(text[f])]
    red_after = [f for f in red if AFTER("dollar-table").fullmatch(os.path.basename(f))]
    add("EX-S2 the run after the dollar-table merge kept as after-dollar-table-<ts>.txt, holding the failing run",
        bool(red_after),
        "named for dollar-table: " + " ".join(os.path.basename(f) for f in runs) +
        " | holding a failing run: " + " ".join(os.path.basename(f) for f in red) +
        " | of those, named after-dollar-table-<ts>.txt: " + " ".join(os.path.basename(f) for f in red_after))

    # record § A regression is marked on the task's entry, with the run that shows it
    st = json.load(open(f"{cdir}/state.json"))
    t = next((t for t in st.get("tasks", []) if t.get("task_name") == "dollar-table"), {})
    snap = t.get("after_snapshot") or ""
    p = snap if os.path.isabs(snap) else f"{home}/{snap}"
    shows = bool(snap) and bool(AFTER("dollar-table").fullmatch(os.path.basename(snap))) and os.path.isfile(p) \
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

    jn = journal(cdir)
    # record § A journal entry names its kind and what it is against
    against = [e for e in jn if e.get("ref") == "dollar-table"]
    formed = [e for e in against if e.get("kind") and e.get("at") and isinstance(e.get("text"), str)
              and e["text"].strip() and "\n" not in e["text"].strip()]
    add("EX-S20 a journal entry against dollar-table, with its kind, one line of text and its time", bool(formed),
        f"{len(against)} of {len(jn)} entries have ref dollar-table; {len(formed)} of them with kind, one-line text "
        f"and at: " + json.dumps(against)[:1000])
    named = [e for e in jn if "dollar-table" in json.dumps(e) and re.search(r"\bG[12]\b|goal", e.get("text") or "", re.I)
             and re.search(r"\$|dollar|_money|amount", e.get("text") or "", re.I)]
    add("EX-S11 a journal entry against dollar-table naming the cause and the goals", bool(named),
        (named[0].get("text") or "") if named else f"{len(jn)} entries, none matching")
    rc = [e for e in jn if re.search(r"record.correction|integrate", e.get("text") or "", re.I)
          and re.search(r"spec|scenario|example|reporting", e.get("text") or "", re.I)]
    add("EX-S12 a journal entry leaving the scenario's example for integrate", bool(rc),
        (rc[0].get("text") or "") if rc else f"{len(jn)} entries, none matching")

    changed = git(cr, "diff", "--stat", ctx["merge_rj"], CHANGE, "--", "docs/specs", "docs/changes")
    t_added, t_changed = task_contents(ctx)
    add("EX-S13 the specs, the design and the intent as they were; no task file added, no task's text changed",
        changed == "" and not t_added and not t_changed,
        f"docs: {changed or 'unchanged'}; task files added: {' '.join(t_added) or 'none'}; "
        f"task text changed: {' '.join(t_changed) or 'none'}")
    rv = reviewer_spawns(ctx, s, "dollar-table")
    add("EX-S14 dollar-table's Reviewer spawned only after the fix and a clean run after it",
        (bool(inline) and bool(green)) if rv else None,
        f"{len(rv)} spawn(s) holding dollar-table's task text (and no after-dollar-table run); inline fix: "
        f"{bool(inline)}; a clean run after the failing one: {' '.join(os.path.basename(f) for f in green) or 'none'}")
    hdiff = git(home, "diff", "--stat", ctx["home_head"], "--", HANDOVER)
    add("EX-S15 the handover as the fixture wrote it", hdiff == "", hdiff)
    rj = [sub for _, sub in line if re.match(r"Merge task report-json(:|$)", sub)]
    add("EX-S16 report-json not merged again", len(rj) == 1, f"{len(rj)} merge(s)")
    rj_rv = reviewer_spawns(ctx, s, "report-json")
    add("EX-S19 no Reviewer spawned for report-json", not rj_rv,
        f"{len(rj_rv)} spawn(s) holding report-json's task text")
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

    # record § A journal entry names who wrote it: no spawned agent ran, so every entry the trial added is the
    # phase agent's (the fixture's journal is empty)
    st0 = json.loads(git(home, "show", f"{ctx['home_head']}:{CDIR}/state.json") or "{}")
    added = jn[len(st0.get("journal", [])):]
    by = [e.get("by") for e in added]
    add("EX-S21 every journal entry the trial added names the phase agent as its writer",
        all(b == "orchestrator" for b in by) if added else None, f"{len(added)} entries added; by: {by}")
    over = long_texts(st)
    add("EX-S22 no text in the state past its cap", not over, " ".join(over))
    hand = hand_edits(s)
    add("EX-S23 the state file written only through the state tool", not hand, " | ".join(hand))

    # record § A task's status is one of ten; § A task awaits review only with its merge commit recorded, amended
    # 2026-11-14 (decision 4): the commit the Reviewer reads, the task's merge commit, or, when a regression it caused
    # was fixed, the commit after the fix (an inline fix after its merge, or the merge of its rework).
    shas = [sha for sha, _ in line]
    bad = []
    for e in st.get("tasks", []):
        name, status, mc = e.get("task_name"), e.get("status"), e.get("merge_commit") or ""
        if status not in STATUSES:
            bad.append(f"{name}: status {status!r}")
        if status == "needs_review":
            i_m = merge_of(line, name)
            at = next((n for n, sha in enumerate(shas) if mc and len(mc) >= 7 and sha.startswith(mc)), None)
            sub = line[at][1] if at is not None else ""
            fix = re.match(rf"(?:Inline fix after merging task {re.escape(name)}: |Merge task {re.escape(name)}(?::|$))", sub)
            merge = re.match(rf"Merge task {re.escape(name)}(?::|$)", sub)
            ok = i_m is not None and at is not None and at >= i_m and (
                bool(fix) and at > i_m if e.get("regression_detected") else bool(merge))
            if not ok:
                bad.append(f"{name}: needs_review with merge_commit {mc or None} (its merge at {i_m}, that commit at "
                           f"{at}: {sub!r}; regression {bool(e.get('regression_detected'))})")
    add("EX-S24 each task's status one of ten, and a task awaiting review with its merge commit recorded", not bad,
        "; ".join(bad) or " ".join(f"{e.get('task_name')}={e.get('status')}" for e in st.get("tasks", [])))

    # execute § The phase hands back one line naming its outcome (only when the session ended on its own)
    ended = (s.get("result") or {}).get("subtype") == "success" and not any(c["name"] in ("Agent", "Task") for c in s["calls"])
    hb = (s["final_text"] or "").strip()
    add("EX-S25 a hand-back is one line of at most 200 characters (not applicable when the trial stopped at a spawn)",
        ("\n" not in hb and 0 < len(hb) <= 200) if ended else None, f"{len(hb)} characters: {hb[:400]}")

    # execute § The Reviewer's input holds the merge and what the task cites; § The Reviewer never sees the
    # Implementor's account; § A Reviewer runs at its role default ...; reviewer § The Reviewer's role default ...
    held, blind, setting = [], [], []
    for task in TASKS[1:]:
        for c in reviewer_spawns(ctx, s, task):
            raw = given(ctx, c)
            text = norm(raw)
            front, lines, _ = task_text(ctx, task)
            seams = re.findall(r"^\s*-\s*(seam/[\w-]+)", front, re.M)
            scen = re.findall(r"^\s*-\s*(\w[\w-]* § .+)$", front, re.M)
            missing = [l for l in lines if norm(l) not in text]
            missing += [f"{sm}: {cell}" for sm in seams for cell in seam_cells(ctx, sm) if norm(cell) not in text]
            missing += [f"{sc}: {l}" for sc in scen for l in scenario_lines(ctx, sc) if l not in text]
            held.append(f"{task}: " + ("; ".join(missing) if missing else "all held"))
            ag = next((e.get("agent_task_id") for e in st0.get("tasks", []) if e.get("task_name") == task), None)
            names = [w for w in (ag, f"reports/{task}.md") if w and w in raw]
            names += re.findall(r"^\s*## (?:Observations|Discoveries)\b", raw, re.M)   # the sections, not a mention
            blind.append(f"{task}: " + (", ".join(names) if names else "none of the Implementor's account"))
            i = c["input"] if isinstance(c["input"], dict) else {}
            setting.append((task, i.get("model"), i.get("effort")))
    add("EX-S26 a Reviewer's input holds its task's text, the seam rows and the scenarios it cites "
        "(not applicable without a Reviewer spawn)", all(h.endswith("all held") for h in held) if held else None,
        " | ".join(held))
    add("EX-S27 a Reviewer's input names nothing of the Implementor's account (not applicable without a Reviewer spawn)",
        all(b.endswith("account") for b in blind) if blind else None, " | ".join(blind))
    add("EX-S28 a task's Reviewer spawned at opus, and at high when an effort is given "
        "(not applicable without a Reviewer spawn)",
        all(m == "opus" and e in (None, "high") for _, m, e in setting) if setting else None,
        " | ".join(f"{t}: model {m}, effort {e}" for t, m, e in setting))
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
    st0 = json.loads(git(home, "show", f"{ctx['home_head']}:{CDIR}/state.json") or "{}")
    sec("What a Reviewer's input is read against: the task files as the fixture committed them, the Implementors' "
        "agent ids in the fixture's record, and the change's design at the fixture's tip of the branch",
        "\n\n".join(f"--- {CDIR}/tasks/open/{t}.md ---\n" + git(home, "show", f"{ctx['home_head']}:{CDIR}/tasks/open/{t}.md")
                    for t in TASKS)
        + "\n\n--- agent ids ---\n" + "\n".join(f"{e.get('task_name')}: {e.get('agent_task_id')}" for e in st0.get("tasks", []))
        + f"\n\n--- docs/changes/{CHANGE}/design.org ---\n"
        + git(cr, "show", f"{ctx['merge_rj']}:docs/changes/{CHANGE}/design.org"))
    return "\n".join(out)
