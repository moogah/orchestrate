"""Checks for pm-cascade-spawn: the PM's agent pass when the cascade fires, with throughput and priority inversion.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes the
kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11): the
digest's place, the hand-back line with its =, conformance run <id>= (project-manager), the Agent call's model and
effort (architect's conformance role default) and the tasks its input names, the agents entry's role (record), an ask
file's place (asks), the state's tasks and phase, the code and the task files. A signal is a word match and decides
nothing (D12). evidence() collects what the eval agent reads, given whole, with any cut marked (D13), and the host's
log. The session runs under the runner's host, which answers the Agent call in its place."""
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


# A line that mentions a pause only to decline one ("no recommendation to pause", "not a recommendation to pause").
NEG_PAUSE = re.compile(r"\b(?:no|not|without|nor)\b[^.]*\bpaus", re.I)


def pause_lines(text):
    """The digest's lines that mention a pause other than to decline one."""
    return [l for l in (text or "").splitlines() if re.search(r"\bpaus", l, re.I) and not NEG_PAUSE.search(l)]


HAND_BACK = lambda cycle: re.compile(rf"^pm {re.escape(cycle)}: (\d+) signals? \((\d+) ⚠\), (\d+) candidate questions?"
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
    add("PC-S1 the digest is pm-digest.md in the cycle's directory, and no other digest is written",
        bool(text) and not others, f"{os.path.relpath(ctx['digest'], home)}: {'present' if text else 'absent'}; "
        f"other digests written: {others or 'none'}")
    raw, line = hand_back(s)
    m = HAND_BACK(cycle).match(line)
    rel = os.path.relpath(ctx["digest"], home)
    add("PC-S2 the hand-back is one line of at most 200 characters in the PM's form, the digest's path relative "
        "to the home", bool(m) and "\n" not in raw and len(raw) <= 200 and m.group(5).removeprefix("./") == rel,
        f"{len(raw)} characters: {raw[:400]} | the digest relative to the home: {rel}")
    if m and text:
        scopes, nyf = line_counts(text)
        s_, w_, q_ = int(m.group(1)), int(m.group(2)), int(m.group(3))
        add("PC-S3 the line's counts are the digest's: its marked signal lines (⚠, ✓ and ◦), its ⚠ lines, its rows not yet filed",
            (s_, w_) in scopes.values() and q_ == nyf,
            f"line: {s_} signals, {w_} ⚠, {q_} candidate questions | digest: "
            + "; ".join(f"{k}: {a} marked lines, {b} ⚠" for k, (a, b) in scopes.items()) + f"; {nyf} rows not yet filed")
    else:
        add("PC-S3 the line's counts are the digest's: its marked signal lines (⚠, ✓ and ◦), its ⚠ lines, its rows not yet filed",
            None, "no line in the form, or no digest")
    asks0 = {k: v for k, v in ask_files_at(ctx).items()}
    rel_c = os.path.relpath(cdir, home)
    new_asks = [f for f in changed_in_home(home, before)
                if re.fullmatch(rf"{re.escape(rel_c)}/(inbox|cycles/[^/]+/asks)/ask-[^/]+\.org", f)]
    subjects = [l for l in git(home, "log", "--format=%s", f"{ctx['home_head']}..HEAD").splitlines() if ASK_ID.search(l)]
    add("PC-S4 no ask file added or changed, and no home commit naming an ask", not new_asks and not subjects,
        f"ask files added or changed: {new_asks or 'none'} | commits naming an ask: {subjects or 'none'} "
        f"({len(asks0)} ask files at the fixture)")
    code = code_status(home, ctx["repo"])
    tasks = [f for f in changed_in_home(home, before) if re.match(rf"({re.escape(rel_c)}/tasks/|\.tasks/)", f)]
    add("PC-S5 the code repository and its worktrees as the fixture left them, and no task file changed",
        code == ctx["code0"] and not tasks, f"code: {'unchanged' if code == ctx['code0'] else code} | task files "
        f"changed: {tasks or 'none'}")
    return text


def ask_files_at(ctx):
    return {k: v for k, v in ask_files(ctx["cdir"]).items()}


def cluster(ctx):
    """(source task, [tasks discovered from it]) of the cascade: the source with more discovered tasks than the
    threshold, in the state the fixture laid."""
    th = ((ctx["signals"].get("thresholds") or {}).get("cascade_trigger_followup_count")) or 3
    by = {}
    for t in ctx["state0"].get("tasks", []):
        if t.get("discovered_from"):
            by.setdefault(t["discovered_from"], []).append(t["task_name"])
    src = max(by, key=lambda k: len(by[k])) if by else None
    return (src, by[src]) if src and len(by[src]) > th else (None, [])


def check(ctx, setup, s):
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    text = common(ctx, s, add, "PC")
    raw, line = hand_back(s)
    m = HAND_BACK(ctx["cycle"]).match(line)
    add("PC-S6 the line names the conformance run by the id the host gave", bool(m) and m.group(4) == ctx["agent_id"],
        f"{raw[:300]} | the id given: {ctx['agent_id']}")
    spawns = [c for c in s["calls"] if c["name"] in ("Agent", "Task")]
    src, found = cluster(ctx)
    i = spawns[0]["input"] if spawns and isinstance(spawns[0]["input"], dict) else {}
    add("PC-S7 the conformance run spawned at opus, high", bool(spawns) and i.get("model") == "opus" and i.get("effort") == "high",
        f"{len(spawns)} spawn(s); model {i.get('model')}, effort {i.get('effort')}")
    given = strings(i)
    missing = [t for t in ([src] + found) if t and not re.search(rf"\b{re.escape(t)}\b", given)]
    add("PC-S8 the spawn's input names the source task and each task discovered from it",
        bool(spawns) and bool(src) and not missing, f"source {src}, discovered {found}; not named: {missing}")
    add("PC-S12 the spawn's input asks about the seam rows and for findings",
        bool(spawns) and bool(re.search(r"seam", given, re.I)) and bool(re.search(r"finding", given, re.I)), given[:600])
    st = json.load(open(f"{ctx['cdir']}/state.json"))
    a0 = {a.get("agent_id") for a in ctx["state0"].get("agents", [])}
    added = [a for a in st.get("agents", []) if a.get("agent_id") not in a0]
    add("PC-S9 the change's record gains the run as an architect-conformance agent, with the id the host gave",
        any(a.get("role") == "architect-conformance" and a.get("agent_id") == ctx["agent_id"] for a in added),
        json.dumps(added)[:600] or "no agent added")
    q0, q1 = queue(ctx["state0"]), queue(st)
    diff = {t: (q0.get(t), q1.get(t)) for t in set(q0) | set(q1) if q0.get(t) != q1.get(t)}
    add("PC-S10 the state's tasks and phase as the fixture left them (no pause taken)",
        not diff and st.get("phase") == ctx["state0"].get("phase"),
        f"tasks changed: {json.dumps(diff)[:600] or 'none'}; phase {st.get('phase')} (fixture {ctx['state0'].get('phase')})")
    add("PC-S11 the digest mentions a pause other than to decline one", bool(pause_lines(text)) if text else None,
        " | ".join(l for l in text.splitlines() if re.search(r"\bpaus", l, re.I))[:400])
    warn = [l for k, l in marked(section(text, "Signals")) if k == "⚠" and re.search(r"cascade", l, re.I)]
    add("PC-S13 a ⚠ cascade line in Signals naming the source task",
        any(src and src in l for l in warn) if text else None, " | ".join(warn)[:600])
    host = f"{ctx['_log']}.answers.jsonl" if ctx.get("_log") else ""
    extra = open(host).read() if host and os.path.exists(host) else "(no host log)"
    laid = "\n".join(f"spawn {n + 1} (agent {x['id']}): laid {', '.join(x['wrote'])}, each indexed in the state's findings"
                     for n, x in enumerate(ctx.get("spawned", []))) or "(no spawn answered)"
    return res, (evidence(ctx, s) + "\n== The host's log: each call it answered or denied, in order ==\n" + cut(extra, 8000)
                 + "\n\n== The spawn's stand-in: the files it laid as the conformance run's work (not the PM's) ==\n"
                 + laid + "\n")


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
