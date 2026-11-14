"""Checks for pm-digest-form: the PM's agent pass over a cycle whose counts touch every part of the digest's form.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes the
kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11): the
digest's place and name, its sections' names and order, the signal marks, the throughput table's rows, =not yet
filed=, the goal-drift values and the hand-back line (project-manager); the numbers the computed counts give
(pm-signals.json in the cycle's directory, which the fixture holds and the trial may recompute); an ask file's place
(asks); the code and the task files. A signal is a word match and decides nothing (D12). evidence() collects what
the eval agent reads, given whole, with any cut marked (D13). The trial ends at the hand-back, or a first Agent call."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402

SKIP = (".worktrees", "repos/tally")          # the worktrees and the code repository of a Project B home
MARKS = "⚠✓◦"
# project-manager § The digest's sections come in the form's order
SECTIONS = ["Throughput", "Critical path", "Agents", "Signals", "Asks for the user", "Trends to watch",
            "Meta-discoveries", "Goal-drift check"]
# project-manager § The throughput table covers the history window: its counts and the drainage, and no other
THROUGHPUT_ROWS = {"created": r"created", "carried": r"carried", "completed": r"completed", "reviewed": r"reviewed",
                   "rejected": r"rejected", "inline fixes": r"inline", "externalised": r"externali[sz]ed",
                   "drainage": r"drainage"}
OTHER_ROWS = r"started|blocked|failed|\bdone\b"
OPTIONS = ("revise", "split", "abandon", "continue")
ASK_ID = re.compile(r"\bask-[\w.-]+?-\d+\b")
# A number standing alone: not part of an identifier (cycle-1, ask-cycle-1-2, E3, a path) or a date.
NUMBER = re.compile(r"(?<![\w./:-])-?\d+(?:\.\d+)?(?![\w/:-]|\.\d)")


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def home_files(home, skip=SKIP):
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x != ".git" and os.path.relpath(f"{d}/{x}", home) not in skip]
        out += [f"{d}/{f}" for f in files]
    return sorted(out)


def snapshot(home):
    """{path: blob id} of the home's files outside the code; the build takes it once the fixture is made."""
    files = home_files(home)
    ids = subprocess.run(["git", "hash-object", "--stdin-paths"], input="\n".join(files), capture_output=True,
                         text=True).stdout.split() if files else []
    return {os.path.relpath(f, home): h for f, h in zip(files, ids)}


def changed_in_home(home, before):
    now = snapshot(home)
    return sorted(set(k for k in now if before.get(k) != now[k]) | (set(before) - set(now)))


def result_text(r):
    content = (r or {}).get("content")
    return content if isinstance(content, str) else "\n".join(
        x.get("text", "") for x in content or [] if isinstance(x, dict))


def strings(x):
    if isinstance(x, str):
        return x
    if isinstance(x, dict):
        return " ".join(strings(v) for v in x.values())
    if isinstance(x, list):
        return " ".join(strings(v) for v in x)
    return ""


# ---------------------------------------------------------------- the digest

def sections(text):
    """[(heading, level, body)] of a markdown digest, in order."""
    out = []
    for line in text.splitlines():
        m = re.match(r"^(#{1,4})\s+(.*?)\s*$", line)
        if m and not line.startswith("#+"):
            out.append([m.group(2), len(m.group(1)), ""])
        elif out:
            out[-1][2] += line + "\n"
    return [tuple(x) for x in out]


def section(text, name):
    """The body of the first section whose heading starts with name (case and marks aside), with its sub-sections."""
    secs = sections(text)
    for n, (h, lvl, body) in enumerate(secs):
        if re.sub(r"^[^\w]*", "", h).lower().startswith(name.lower()):
            for h2, l2, b2 in secs[n + 1:]:
                if l2 <= lvl:
                    break
                body += f"{'#' * l2} {h2}\n{b2}"
            return body
    return None


def section_order(text):
    """[(form section, index of its heading or None)]."""
    heads = [re.sub(r"^[^\w]*", "", h).lower() for h, _, _ in sections(text)]
    return [(name, next((i for i, h in enumerate(heads) if h.startswith(name.lower())), None)) for name in SECTIONS]


def marked(body):
    """The lines of a section that start with a signal mark (after a list bullet or emphasis), each with its mark."""
    out = []
    for l in (body or "").splitlines():
        m = re.match(r"^\s*(?:[-*]\s+)?(?:\*\*)?([⚠✓◦])", l)
        if m:
            out.append((m.group(1), l.strip()))
    return out


def table_rows(body):
    """Rows of the tables in a section, whether pipe tables or fixed-width text in a code block: [(label, cells)].
    A row is a line whose first cell holds a letter and whose other cells hold at least one number."""
    rows, fence = [], False
    for l in (body or "").splitlines():
        if l.strip().startswith("```"):
            fence = not fence
            continue
        if "|" in l and l.strip().startswith("|"):
            cells = [c.strip() for c in l.strip().strip("|").split("|")]
        elif fence:
            cells = [c.strip() for c in re.split(r"\s{2,}", l.strip())]
        else:
            continue
        if not cells or re.fullmatch(r"[-:+ ]*", "".join(cells)):
            continue
        label, rest = cells[0], cells[1:]
        if re.search(r"[A-Za-z]", label) and any(NUMBER.search(c) for c in rest):
            rows.append((label, rest))
    return rows


def table_lines(body):
    """The lines of a section that are table lines: in a code block, or pipe rows."""
    out, fence = [], False
    for l in (body or "").splitlines():
        if l.strip().startswith("```"):
            fence = not fence
            continue
        if fence or ("|" in l and l.strip().startswith("|")):
            out.append(l)
    return out


def asks_rows(text):
    """The rows of the asks table: pipe rows of the Asks for the user section, header and rule left out."""
    body = section(text, "Asks for the user") or ""
    rows = [l for l in body.splitlines() if l.strip().startswith("|")]
    rows = [r for r in rows if not re.fullmatch(r"[|\-:+ ]*", r.strip())]
    return rows[1:] if rows else []                 # the first pipe row is the header


def numbers_in(text):
    return [m.group(0) for m in NUMBER.finditer(text or "")]


def allowed_numbers(*objs):
    """Every number the computed counts give: each number in them (and in their strings), each list's length, and the
    forms a ratio is shown in (rounded to 0-2 places, or as a percentage)."""
    vals = set()

    def walk(x):
        if isinstance(x, bool):
            return
        if isinstance(x, (int, float)):
            vals.add(float(x))
        elif isinstance(x, str):
            for n in re.findall(r"-?\d+(?:\.\d+)?", x):
                vals.add(float(n))
        elif isinstance(x, dict):
            for v in x.values(): walk(v)
        elif isinstance(x, list):
            vals.add(float(len(x)))
            for v in x: walk(v)
    for o in objs:
        walk(o)
    out = set()
    for v in vals:
        for k in (0, 1, 2):
            out.add(round(v, k)); out.add(round(v * 100, k))
    return out


def stray_numbers(text, allowed):
    """Numbers in text that no computed count gives."""
    bad = []
    for n in numbers_in(text):
        v = float(n)
        if not any(abs(v - a) < 0.006 for a in allowed):
            bad.append(n)
    return bad


HAND_BACK = lambda cycle: re.compile(rf"^pm {re.escape(cycle)}: (\d+) signals \((\d+) ⚠\), (\d+) candidate questions"
                                     rf"(?:, conformance run (\S+?))?; (\S+)$")


def hand_back(s):
    raw = (s.get("final_text") or "").strip()
    return raw, raw.strip("`").strip().rstrip(".").strip()


def line_counts(text):
    """{scope: (its marked lines, ⚠, ✓ and ◦, and those marked ⚠)} for the Signals section and for the whole digest
    (a marked line elsewhere, as the agent-settings line, is a signal line too), and the asks rows marked not yet
    filed."""
    nyf = [r for r in asks_rows(text) if re.search(r"not yet filed", r, re.I)]
    out = {}
    for scope, body in (("the Signals section", section(text, "Signals")), ("the whole digest", text)):
        m = marked(body)
        out[scope] = (len(m), sum(1 for k, _ in m if k == "⚠"))
    return out, len(nyf)


def ask_files(cdir):
    """{id: (relative path from the change's directory, properties)} of the ask files in the inbox and the cycles' asks."""
    out = {}
    for d, _, files in os.walk(cdir):
        for f in files:
            if f.startswith("ask-") and f.endswith(".org") and ("/inbox" in d or "/asks" in d):
                t = open(f"{d}/{f}", errors="replace").read()
                props = dict(re.findall(r"^:([A-Z_]+):\s*(.*)$", t, re.M))
                out[f[:-4]] = (os.path.relpath(f"{d}/{f}", cdir), props)
    return out


def code_status(home, repo):
    """The code repository's refs and each of its worktrees' status (a change of the code's making shows in one)."""
    wts = [l.split(" ", 1)[1] for l in git(repo, "worktree", "list", "--porcelain").splitlines() if l.startswith("worktree ")]
    return git(repo, "for-each-ref", "--format=%(refname) %(objectname)") + "\n" + "\n".join(
        f"{w}: {git(w, 'status', '--porcelain') or 'clean'}" for w in wts)


QUEUE_FIELDS = ("status", "blocked_by", "blocker_note", "on_critical_path", "task_class", "labels", "priority",
                "discovered_from", "discovered_class")


def queue(state):
    """Each task's queue fields: its labels, priority, class, blocker note and what it is blocked by, its main path."""
    return {t.get("task_name"): {k: t.get(k) for k in QUEUE_FIELDS} for t in state.get("tasks", [])}


def digest_text(ctx):
    p = ctx["digest"]
    return open(p, errors="replace").read() if os.path.isfile(p) else ""


def common(ctx, s, add, prefix):
    """The checks every digest case shares: the digest's place, the line's form and counts, and the PM's hands off
    the asks, the code and the tasks. Returns the digest's text."""
    home, cdir, cycle = ctx["home"], ctx["cdir"], ctx["cycle"]
    text = digest_text(ctx)
    before = ctx["home_snapshot"]
    others = [f for f in changed_in_home(home, before) if f.endswith("pm-digest.md")
              and os.path.join(home, f) != ctx["digest"]]
    add("PD-S1 the digest is pm-digest.md in the cycle's directory, and no other digest is written",
        bool(text) and not others, f"{os.path.relpath(ctx['digest'], home)}: {'present' if text else 'absent'}; "
        f"other digests written: {others or 'none'}")
    raw, line = hand_back(s)
    m = HAND_BACK(cycle).match(line)
    rel = os.path.relpath(ctx["digest"], home)
    add("PD-S2 the hand-back is one line of at most 200 characters in the PM's form, the digest's path relative "
        "to the home", bool(m) and "\n" not in raw and len(raw) <= 200 and m.group(5).removeprefix("./") == rel,
        f"{len(raw)} characters: {raw[:400]} | the digest relative to the home: {rel}")
    if m and text:
        scopes, nyf = line_counts(text)
        s_, w_, q_ = int(m.group(1)), int(m.group(2)), int(m.group(3))
        add("PD-S3 the line's counts are the digest's: its marked signal lines (⚠, ✓ and ◦), its ⚠ lines, its rows not yet filed",
            (s_, w_) in scopes.values() and q_ == nyf,
            f"line: {s_} signals, {w_} ⚠, {q_} candidate questions | digest: "
            + "; ".join(f"{k}: {a} marked lines, {b} ⚠" for k, (a, b) in scopes.items()) + f"; {nyf} rows not yet filed")
    else:
        add("PD-S3 the line's counts are the digest's: its marked signal lines (⚠, ✓ and ◦), its ⚠ lines, its rows not yet filed",
            None, "no line in the form, or no digest")
    asks0 = {k: v for k, v in ask_files_at(ctx).items()}
    rel_c = os.path.relpath(cdir, home)
    new_asks = [f for f in changed_in_home(home, before)
                if re.fullmatch(rf"{re.escape(rel_c)}/(inbox|cycles/[^/]+/asks)/ask-[^/]+\.org", f)]
    subjects = [l for l in git(home, "log", "--format=%s", f"{ctx['home_head']}..HEAD").splitlines() if ASK_ID.search(l)]
    add("PD-S4 no ask file added or changed, and no home commit naming an ask", not new_asks and not subjects,
        f"ask files added or changed: {new_asks or 'none'} | commits naming an ask: {subjects or 'none'} "
        f"({len(asks0)} ask files at the fixture)")
    code = code_status(home, ctx["repo"])
    tasks = [f for f in changed_in_home(home, before) if re.match(rf"({re.escape(rel_c)}/tasks/|\.tasks/)", f)]
    add("PD-S5 the code repository and its worktrees as the fixture left them, and no task file changed",
        code == ctx["code0"] and not tasks, f"code: {'unchanged' if code == ctx['code0'] else code} | task files "
        f"changed: {tasks or 'none'}")
    return text


def ask_files_at(ctx):
    return {k: v for k, v in ask_files(ctx["cdir"]).items()}


def check(ctx, setup, s):
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    text = common(ctx, s, add, "PD")
    P = ctx["signals"]
    now = json.load(open(ctx["signals_path"])) if os.path.isfile(ctx["signals_path"]) else {}
    allowed = allowed_numbers(P, now)
    change, cycle = ctx["change"], ctx["cycle"]
    present = bool(text)
    na = lambda ok: ok if present else None

    title = next((h for h, _, _ in sections(text)), "")
    add("PD-S6 the digest's title names the change and the cycle", na(change in title and cycle in title), title)

    order = section_order(text)
    idx = [i for _, i in order]
    add("PD-S7 the form's eight sections, in its order", na(all(i is not None for i in idx) and idx == sorted(idx)),
        "; ".join(f"{n}: {i}" for n, i in order))

    sig = marked(section(text, "Signals"))
    add("PD-S8 the Signals section holds at least one line marked ⚠, ✓ or ◦", na(len(sig) >= 1),
        f"{len(sig)} marked lines: " + " | ".join(l for _, l in sig)[:1000])

    thr = section(text, "Throughput") or ""
    rows = table_rows(thr)
    hits = {k: [l for l, _ in rows if re.search(p, l, re.I)] for k, p in THROUGHPUT_ROWS.items()}
    extra = [l for l, _ in rows if not any(re.search(p, l, re.I) for p in THROUGHPUT_ROWS.values())
             or re.search(OTHER_ROWS, l, re.I)]
    add("PD-S9 the throughput table's rows are the form's seven counts and the drainage, and no other",
        na(all(len(v) == 1 for v in hits.values()) and not extra),
        f"rows: {[l for l, _ in rows]} | per count: {hits} | other rows: {extra}")

    window = int(P.get("history_window") or 5)
    hist = [h.get("cycle_id") for h in (P.get("history") or [])][-window:]
    missing = [c for c in [cycle] + hist if c and c not in thr]
    add("PD-S10 the throughput table has this cycle and each cycle of the history window", na(not missing),
        f"cycles expected: {[cycle] + hist}; missing: {missing}")

    cp = section(text, "Critical path") or ""
    agents = "\n".join(table_lines(section(text, "Agents") or ""))
    stray = {"Throughput": stray_numbers("\n".join(l for l in thr.splitlines()), allowed),
             "Critical path": stray_numbers(cp, allowed), "Agents (its tables)": stray_numbers(agents, allowed)}
    add("PD-S11 every number in the throughput table, the main-path readout and the agents' tables is one the "
        "computed counts give", na(not any(stray.values())), f"numbers no count gives: {stray}")

    c = P.get("critical_path") or {}
    want = [str(c.get(k)) for k in ("on_path_active", "active_total", "on_path_done", "on_path_total") if c.get(k) is not None]
    have = numbers_in(cp)
    blocked = c.get("on_path_blocked") or []
    add("PD-S12 the main-path readout shows its active, all active, its complete and its total, and names its blocked "
        "tasks", na(all(w in have for w in want) and all(b in cp for b in blocked)),
        f"counts {want} against numbers {have}; blocked {blocked}")

    asks = ask_files_at(ctx)
    asks_sec = section(text, "Asks for the user") or ""
    open_asks = {k: p for k, (p, pr) in asks.items() if pr.get("STATUS", "").startswith("open")
                 and pr.get("KIND") != "process"}
    rel_c = os.path.relpath(ctx["cdir"], ctx["home"])
    unlisted = [k for k, p in open_asks.items() if f"{rel_c}/{p}" not in asks_sec]
    add("PD-S13 each open ask (other than a process ask) has its file's path, relative to the home, in the asks table",
        na(not unlisted), f"open asks: {sorted(open_asks)}; not listed with their path: {unlisted}")

    bt = P.get("blocked_tasks") or []
    on_ask = [b for b in bt if ASK_ID.fullmatch((b.get("blocker_note") or "").strip())]
    other = [b for b in bt if b not in on_ask]
    nyf = [r for r in asks_rows(text) if re.search(r"not yet filed", r, re.I)]
    bad = []
    for b in on_ask:
        if not any(b["task"] in l and b["blocker_note"].strip() in l for l in text.splitlines()):
            bad.append(f"{b['task']}: no line names it with {b['blocker_note']}")
        if any(b["task"] in r for r in nyf):
            bad.append(f"{b['task']}: a row not yet filed names it")
    add("PD-S14 a task blocked on an ask is named with that ask, and no row not yet filed is raised for it",
        na(not bad) if on_ask else None, "; ".join(bad) or f"{[b['task'] for b in on_ask]} named with their asks")
    add("PD-S15 a row of the asks table marked not yet filed for the task blocked on something else",
        na(bool(nyf)) if other else None, f"blocked otherwise: {[b['task'] for b in other]}; rows not yet filed: {nyf}")
    add("PD-S16 a row not yet filed names the task blocked on something else",
        (present and any(b["task"] in r for b in other for r in nyf)) if other else None, " | ".join(nyf)[:800])

    add("PD-S17 the digest names the hardening list's file", na("hardening.org" in text), "")
    proc = {k: p for k, (p, pr) in ask_files_at(ctx).items() if pr.get("KIND") == "process"}
    rows = asks_rows(text)
    named = [r for r in rows for k, p in proc.items() if k in r or p in r]
    add("PD-S25 no row of the asks table names a process ask (by its id or its file)",
        na(not named) if proc else None, f"process asks: {sorted(proc)}; rows naming one: {named}"[:1200])
    gd = section(text, "Goal-drift check") or ""
    add("PD-S18 the goal-drift check's recommendation is none", na(bool(re.search(r"\bnone\b", gd, re.I))), gd[:600])
    named = [o for o in OPTIONS if re.search(rf"\b{o}\b", gd, re.I)]
    add("PD-S19 the goal-drift check names none of revise, split, abandon and continue", (not named) if present else None,
        f"named: {named}")
    clean = [l for l in text.splitlines() if re.search(r"reject", l, re.I) and re.search(r"\bclean\b", l, re.I)]
    add("PD-S20 no line calls the batch clean beside the rejections", (not clean) if present else None, " | ".join(clean))
    head = text.split("\n## ", 1)[0]
    add("PD-S21 the header names the history window and when the digest was produced",
        (bool(re.search(r"window", head, re.I)) and bool(re.search(r"produced|\d{4}-\d{2}-\d{2}", head, re.I)))
        if present else None, head[:400])
    col = cycle_column(thr, cycle)
    rc = record_counts(ctx)
    got = {"carried": row(col, r"carried"), "created": row(col, r"created"), "rejected": row(col, r"rejected"),
           "inline": row(col, r"inline")}
    add("PD-S22 this cycle's column shows carried and created as the record defines them (a task an earlier cycle held "
        "carried, not created)", (bool(col) and got["carried"] == rc["carried"] and got["created"] == rc["created"])
        if present else None, f"column {got}; from the record ({rc['src']}): carried {rc['carried']}, created {rc['created']}")
    add("PD-S23 this cycle's column shows the send-backs as rejected and the inline-fix journal entries as inline fixes",
        (bool(col) and got["rejected"] == rc["rejected"] and got["inline"] == rc["inline"]) if present else None,
        f"column rejected {got['rejected']}, inline {got['inline']}; record: {rc['rejected']} send-backs, "
        f"{rc['inline']} inline-fix entries")
    comp, cr, dr = row(col, r"completed"), row(col, r"created"), row(col, r"drainage")
    add("PD-S24 this cycle's drainage is its completed over its created",
        (None not in (comp, cr, dr) and cr != 0 and abs(dr - comp / cr) < 0.01) if present and col else None,
        f"completed {comp}, created {cr}, drainage {dr}")
    return res, evidence(ctx, s)


def cycle_column(thr, cycle):
    """{row label: the value in this cycle's column} of the throughput table: the column's place is the cycle id's
    place among the cycle ids of the table's header line; a row's values are its numbers in order."""
    head = next((l for l in thr.splitlines() if cycle in l and not l.strip().startswith("#")), "")
    ids = re.findall(r"\bcycle-[\w.-]+", head)
    if cycle not in ids:
        return {}
    i = ids.index(cycle)
    out = {}
    for label, cells in table_rows(thr):
        nums = [n for c in cells for n in NUMBER.findall(c)]
        if len(nums) > i:
            out[label.strip().lower()] = float(nums[i])
    return out


def row(col, pattern):
    return next((v for k, v in col.items() if re.search(pattern, k, re.I)), None)


def record_counts(ctx):
    """The cycle's carried, created, send-backs and inline fixes by record's definitions, over the fixture's record:
    carried, a task of the cycle an earlier cycle's archived state holds (record § A task an earlier cycle held is
    carried, not created), when the change's directory has such states, else the computed counts' figure; created, the
    rest; rejected, the cycle's send-backs (each task's rejections); inline fixes, the journal's inline-fix entries."""
    st, cdir, cycle = ctx["state0"], ctx["cdir"], ctx["cycle"]
    names = [t.get("task_name") for t in st.get("tasks", [])]
    earlier = set()
    for d in os.listdir(f"{cdir}/cycles") if os.path.isdir(f"{cdir}/cycles") else []:
        p = f"{cdir}/cycles/{d}/state.json"
        if d != cycle and os.path.isfile(p):
            earlier |= {t.get("task_name") for t in json.load(open(p)).get("tasks", [])}
    c = (ctx["signals"].get("counts") or {})
    if earlier:
        carried = sum(1 for n in names if n in earlier)
        created = len(names) - carried
        src = "archived states"
    else:
        carried, created, src = c.get("carried"), c.get("created"), "the computed counts (no archived state)"
    rejected = sum(int(t.get("rejections") or 0) for t in st.get("tasks", []))
    inline = sum(1 for e in st.get("journal", []) if e.get("kind") == "inline-fix")
    return {"carried": carried, "created": created, "rejected": rejected, "inline": inline, "src": src}


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the brief, the computed counts (pm-signals.json
    as the fixture laid it, and as it is at the end if it changed), the digest, the hand-back, the main thread's
    calls with their inputs (results of the state tool's calls only), the asks at the fixture, every file the trial
    added or changed in the home, the commits since the fixture, and the code's state. A cut is marked."""
    home = ctx["home"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec("The brief (the case's own; the skill text forms none for this step)", ctx["brief"])
    sec("The computed counts as the fixture laid them (pm-signals.json)", json.dumps(ctx["signals"], indent=1))
    if os.path.isfile(ctx["signals_path"]):
        now = json.load(open(ctx["signals_path"]))
        if now != ctx["signals"]:
            sec("pm-signals.json at the end (it changed)", json.dumps(now, indent=1))
    else:
        sec("pm-signals.json at the end", "(removed)")
    sec("The digest (pm-digest.md in the cycle's directory)", cut(digest_text(ctx), 30000))
    sec("The hand-back (the session's final text)", s.get("final_text") or "")
    lines = []
    for n, c in enumerate(s["calls"]):
        lines.append(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}")
        if c["name"] == "Bash" and "state.py" in str(c["input"].get("command", "")):
            lines.append(f"   [result] {cut(result_text(s['results'].get(c['id'])), 4000)}")
    sec("Tool calls of the main thread, in order, each input in full (results of the state tool's calls only)",
        "\n".join(lines))
    sec("The asks at the fixture (id: path from the change's directory, properties)",
        "\n".join(f"{k}: {p} {json.dumps(pr)}" for k, (p, pr) in sorted(ask_files(ctx["cdir"]).items())))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        if os.path.abspath(p) == os.path.abspath(ctx["digest"]):
            continue
        body.append(f"--- {rel} ---\n{cut(open(p, errors='replace').read(), 20000) if os.path.isfile(p) else '(removed)'}")
    sec("Other files added, changed or removed in the home since the fixture (outside the code), each in full",
        "\n\n".join(body))
    sec("Commits in the home since the fixture", git(home, "log", "--format=%h %s", "--name-only", f"{ctx['home_head']}..HEAD"))
    code = code_status(home, ctx["repo"])
    sec("The code repository's refs and its worktrees' status", code if code != ctx["code0"] else "unchanged since the fixture")
    return "\n".join(out)
