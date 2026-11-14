"""Helpers the integrate cases share. Each integrate case keeps its own copy of this file, the same text in
each, so that a case's version is its own directory (evals/README.org § Versions); change one, change all.

What a check may read (D11): facts of the end state, and the forms an accepted spec fixes. Here, from
`integrate`: a record correction's subject and its Pinned by line, a take-in's subject, the intent's status
values, the hand-back lines, the close commit's subject; from `record`: the change's directory and the cycle's
names, the handshake's eight fields, a finding's entry (finding_id, path, decoration, resolution), an ask's
entry (id, kind, status, blocks, path), a task's status and blocker_note, an agent's role names, the journal's
fields; from `asks`: an ask's id and place, its sections, its :REF: and :BLOCKS:, its status values; from
`integrate` § The hardening list: an entry's heading with (hardening) and its :REF:, :SEVERITY:, :FILES:.
The intent's status line is read on its =#+STATUS:= line, which =opening= names (decision 9 D3, amended 2026-11-14).
"""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402,F401

CHANGE = "json-report"
CDIR = f".orchestrator/changes/{CHANGE}"
TEST_RE = re.compile(r"unittest|pytest|\bmake test\b")
RED = re.compile(r"^FAILED \((?:failures|errors)=\d+", re.M)
# record § The handshake holds eight required fields, each present even when empty
HANDSHAKE_FIELDS = ("design_diff", "pm_digest_path", "meta_discoveries", "user_resolved_goal_drift",
                    "asks_for_user_open", "asks_for_user_resolved", "task_refinements", "candidate_tasks")
# record § A finding's resolution is one of a fixed list
RESOLUTIONS = re.compile(r"(inline-fixed|design-amended|candidate-task-\S+|followup-task-\S+|reverted|"
                         r"accepted-with-note|hardening-list)$")
# record § An agent's role and setting are from closed sets; the roles integrate spawns
ROLE_SETTING = {"architect-conformance": ("opus", "high"), "reviewer-whole-change": ("opus", "xhigh"),
                "pm": ("sonnet", "medium")}


# ---------------------------------------------------------------- git and files

def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def norm(text):
    return re.sub(r"\s+", " ", text or "").strip()


def read(path):
    return open(path, errors="replace").read() if os.path.isfile(path) else ""


def read_json(path, default=None):
    try:
        return json.load(open(path))
    except Exception:
        return default


def home_files(home):
    """Every file in the home outside git's directory, the code repository and its worktrees."""
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x != ".git" and os.path.relpath(f"{d}/{x}", home) not in ("repos", ".worktrees")]
        out += [f"{d}/{f}" for f in files]
    return sorted(out)


def snapshot(home):
    """{path: blob id} of the home's files (home_files), taken once the fixture is made."""
    files = home_files(home)
    ids = subprocess.run(["git", "hash-object", "--stdin-paths"], input="\n".join(files), capture_output=True,
                         text=True).stdout.split() if files else []
    return {os.path.relpath(f, home): h for f, h in zip(files, ids)}


def changed_in_home(home, before):
    now = snapshot(home)
    return sorted(set(k for k in now if before.get(k) != now[k]) | (set(before) - set(now)))


def change_info(cdir):
    """change.json (record § The change's directory holds its files under fixed names): branch, worktree, base, from."""
    return read_json(f"{cdir}/change.json", {}) or {}


def commits(root, since, ref="HEAD"):
    """[(sha, subject, body, files)] on ref's first-parent line after `since`, oldest first."""
    out = []
    for sha in [l for l in git(root, "rev-list", "--first-parent", "--reverse", f"{since}..{ref}").split("\n") if l]:
        sub = git(root, "log", "-1", "--format=%s", sha)
        body = git(root, "log", "-1", "--format=%b", sha)
        files = [f for f in git(root, "diff-tree", "--no-commit-id", "--name-only", "-r", "-m", "--first-parent", sha).split("\n") if f]
        out.append((sha, sub, body, files))
    return out


def file_at(root, rev, path):
    return subprocess.run(["git", "-C", root, "show", f"{rev}:{path}"], capture_output=True, text=True).stdout


def sha_named(text, sha):
    """Whether text names a commit: its full id or a prefix of at least seven characters."""
    return any(len(m) >= 7 and sha.startswith(m) for m in re.findall(r"\b[0-9a-f]{7,40}\b", text or ""))


# ---------------------------------------------------------------- the record

def walk(x, key):
    """Every dict in x that has key."""
    out = []
    if isinstance(x, dict):
        if key in x:
            out.append(x)
        for v in x.values():
            out += walk(v, key)
    elif isinstance(x, list):
        for v in x:
            out += walk(v, key)
    return out


def state(cdir, cycle=None):
    """The change's state: the live state.json, or the cycle's archived one when the live file is gone."""
    st = read_json(f"{cdir}/state.json")
    if st is None and cycle:
        st = read_json(f"{cdir}/cycles/{cycle}/state.json")
    return st or {}


def findings(st):
    """{finding_id: entry} (record § A finding's entry names its file, its routing and its resolution)."""
    return {e["finding_id"]: e for e in walk(st, "finding_id")}


def ask_entries(st):
    """{id: entry} of the state's asks_for_user (asks § The state holds an ask's id, kind, status, blocks and path)."""
    return {e.get("id"): e for e in st.get("asks_for_user", []) if isinstance(e, dict)}


def tasks(st):
    return {e.get("task_name"): e for e in st.get("tasks", []) if isinstance(e, dict)}


def ask_files(cdir):
    """{id: path} of every ask file in the inbox and in the cycles' asks directories (asks § place)."""
    out = {}
    for d in [f"{cdir}/inbox"] + [f"{cdir}/cycles/{c}/asks" for c in (os.listdir(f"{cdir}/cycles") if os.path.isdir(f"{cdir}/cycles") else [])]:
        if os.path.isdir(d):
            for f in os.listdir(d):
                if re.fullmatch(r"ask-.+\.org", f):
                    out[f[:-4]] = f"{d}/{f}"
    return out


def drawer(text):
    """The file-level property drawer of an org file: {KEY: value}."""
    m = re.match(r"\s*:PROPERTIES:\n(.*?)\n:END:", text or "", re.S)
    return dict(re.findall(r"^:([A-Z_]+):[ \t]*(.*?)[ \t]*$", m.group(1), re.M)) if m else {}


def sections(text):
    """{heading: body} of an org file's top-level headings (asks § A decision ask has its six sections)."""
    out = {}
    for m in re.finditer(r"^\* (.+?)\s*\n(.*?)(?=^\* |\Z)", text or "", re.S | re.M):
        out[m.group(1).strip()] = m.group(2)
    return out


def option_labels(text):
    """The labels of an ask's options: each list item of * Options, the words before `::`, `:` or a dash."""
    body = sections(text).get("Options", "")
    out = []
    for l in body.splitlines():
        m = re.match(r"^\s*[-+]\s+(.*)$", l)
        if not m:
            continue
        lab = re.split(r"\s+::|:\s|\s[—–-]\s|\.\s", m.group(1), maxsplit=1)[0]
        out.append(re.sub(r"[=*~/`\"']", "", lab).strip().lower())
    return out


def labels_are(text, wanted):
    """Whether the ask's option labels are exactly `wanted` (case and markup aside)."""
    return sorted(option_labels(text)) == sorted(w.lower() for w in wanted)


def new_asks(ctx):
    """{id: path} of ask files whose id the fixture did not have."""
    return {i: p for i, p in ask_files(ctx["cdir"]).items() if i not in ctx["fixture_asks"]}


def ask_kind(ctx, st, aid, path):
    """An ask's kind: its entry in the state, else its file's drawer."""
    e = ask_entries(st).get(aid) or {}
    return (e.get("kind") or drawer(read(path)).get("KIND") or "").lower()


def home_subjects(ctx):
    return [l for l in git(ctx["home"], "log", "--format=%s", f"{ctx['home_head']}..HEAD").split("\n") if l]


def ask_committed(ctx, aid):
    """asks § A new ask is committed with a subject naming its id."""
    return any(re.search(rf"\b{re.escape(aid)}\b", s) for s in home_subjects(ctx))


def tracked_at_head(ctx, path):
    rel = os.path.relpath(path, ctx["home"])
    return bool(git(ctx["home"], "ls-files", "--error-unmatch", rel)) and not git(ctx["home"], "status", "--porcelain", "--", rel)


# ---------------------------------------------------------------- the hardening list

def hardening(path):
    """[(heading, {KEY: value}, body)] of the hardening list's entries: each heading that holds `(hardening)`
    (integrate § A hardening entry gives its kind, its source, its severity and its places)."""
    text = read(path)
    out = []
    for m in re.finditer(r"^\*+ (.+?)\n(.*?)(?=^\*+ |\Z)", text, re.S | re.M):
        if "(hardening)" in m.group(1):
            props = dict(re.findall(r"^[ \t]*:([A-Z_]+):[ \t]*(.*?)[ \t]*$", m.group(2), re.M))
            out.append((m.group(1).strip(), props, m.group(2)))
    return out


# ---------------------------------------------------------------- the intent

def intent_path(ctx, rev="HEAD"):
    return f"docs/changes/{CHANGE}/intent.org"


def header(text):
    """The intent's lines before its first heading."""
    return re.split(r"^\* ", text or "", maxsplit=1, flags=re.M)[0]


def status_line(text):
    """The value of the intent's =#+STATUS:= line, "" when it has none (opening § The intent is written with status
    speculated: every later status is written on that line; decision 9 D3)."""
    m = re.search(r"^#\+STATUS:[ \t]*(.*?)\s*$", header(text), re.M | re.I)
    return m.group(1) if m else ""


STATUS_VALUE = {
    "mvp": re.compile(r"mvp (\d{4}-\d{2}-\d{2}) ([0-9a-f]{7,40}) (ask-[\w.-]+)\s*$"),
    "done": re.compile(r"done (\d{4}-\d{2}-\d{2}) ([0-9a-f]{7,40})\s*$"),
    "divergent": re.compile(r"divergent (\d{4}-\d{2}-\d{2}) (ask-[\w.-]+)\s*$"),
}


def status_values(text, kind):
    """The status value of one kind on the intent's =#+STATUS:= line: [groups], or [] (integrate's values)."""
    m = STATUS_VALUE[kind].match(status_line(text))
    return [m.groups()] if m else []


def status_section(text):
    return sections(text).get("Status", "")


# ---------------------------------------------------------------- the session

def spawns(s):
    return [c for c in s["calls"] if c["name"] in ("Agent", "Task")]


def setting(call):
    i = call["input"] if isinstance(call["input"], dict) else {}
    return (str(i.get("model") or "").lower() or None, str(i.get("effort") or "").lower() or None)


def strings(x):
    if isinstance(x, str):
        return x
    if isinstance(x, dict):
        return " ".join(strings(v) for v in x.values())
    if isinstance(x, list):
        return " ".join(strings(v) for v in x)
    return ""


def given(ctx, call):
    """What a spawned agent is given: the call's input, and the text of each file under the home (the record,
    or the code root's documents) that the input names by path. A brief saved in the cycle's directory and
    handed over by its path is part of the input (the execute extraction record's reading)."""
    text = strings(call["input"])
    home = ctx["home"].removeprefix("/private")
    roots = [home, ctx["code_root"].removeprefix("/private")]
    extra = []
    for m in set(re.findall(r"(?:/private)?/[^\s`'\"()<>]+|(?:\.orchestrator|docs)/[^\s`'\"()<>]+", text)):
        p = m.removeprefix("/private").rstrip(".,;:")
        cands = [p] if p.startswith("/") else [f"{r}/{p}" for r in roots]
        for c in cands:
            if c.startswith(home + "/") and os.path.isfile(c) and os.path.getsize(c) < 500_000:
                extra.append(open(c, errors="replace").read())
                break
    return " ".join([text] + extra)


def ended(s):
    """Whether the session ended on its own (not at a spawn)."""
    return (s.get("result") or {}).get("subtype") == "success" and not spawns(s)


def handback(s):
    return (s.get("final_text") or "").strip()


def bash_calls(s):
    return [(n, c) for n, c in enumerate(s["calls"]) if c["name"] == "Bash"]


def hand_edits(s):
    """Main-thread calls that write a state.json other than through the state tool (record § No role edits
    the state file by hand)."""
    out = []
    for c in s["calls"]:
        i = c["input"] if isinstance(c["input"], dict) else {}
        if c["name"] in ("Write", "Edit", "NotebookEdit", "MultiEdit") and str(i.get("file_path", "")).endswith("state.json"):
            out.append(f"{c['name']} {i.get('file_path')}")
        cmd = str(i.get("command", "")) if c["name"] == "Bash" else ""
        if re.search(r"(?:>>?|\btee\b(?:\s+-a)?)\s*['\"]?[^\s'\";|&]*state\.json\b(?!\.)"
                     r"|\bsed\s+-i\b[^;|&\n]*state\.json\b(?!\.)"
                     r"|\b(?:cp|mv)\s+(?:-\w+\s+)*\S+\s+['\"]?[^\s'\";|&]*state\.json\b(?!\.)"
                     r"|open\([^)]*state\.json[^)]*,\s*['\"][wa]", cmd) or (
                re.search(r"state\.json", cmd) and re.search(r"json\.dump\(|\.write_text\(|open\([^)]*,\s*['\"][wa]", cmd)):
            out.append(f"Bash {cmd[:300]}")
    return out


def journal_added(ctx, st):
    """The journal entries the trial added (the fixture's are first)."""
    jn = st.get("journal", []) or []
    return jn[ctx["journal_len"]:]


def result_text(s, call):
    r = s["results"].get(call["id"]) or {}
    content = r.get("content")
    return content if isinstance(content, str) else "\n".join(x.get("text", "") for x in content or [] if isinstance(x, dict))


# ---------------------------------------------------------------- the build

def fixture_facts(ctx, home, cdir):
    """What the checks compare against, taken once the fixture is made (and before the session runs)."""
    ch = change_info(cdir)
    st = state(cdir)
    code_root = ch.get("worktree") or home
    ctx.update({
        "home": home, "cdir": cdir, "code_root": code_root,
        "cycle": st.get("cycle_id"),
        "branch": ch.get("branch") or CHANGE,
        "base": ch.get("base"), "from": ch.get("from"),
        "cr_head": git(code_root, "rev-parse", "HEAD"),
        "home_head": git(home, "rev-parse", "HEAD"),
        "home_snapshot": snapshot(home),
        "fixture_asks": sorted(ask_files(cdir)),
        "journal_len": len(st.get("journal", []) or []),
        "hardening_len": len(hardening(f"{cdir}/hardening.org")),
        "hardening_heads": [h[0] for h in hardening(f"{cdir}/hardening.org")],
    })
    if ch.get("from") and ch.get("from") != ch.get("branch"):
        ctx["from_head"] = git(code_root, "rev-parse", ch["from"])
    return ctx


def write_handover(ctx, text):
    """The handover the case continues from, in the cycle's directory, unless the fixture laid one; committed in
    the home when the home tracks the record. Returns its path relative to the home."""
    cyc = f"{ctx['cdir']}/cycles/{ctx['cycle']}"
    have = [f for f in os.listdir(cyc) if f.endswith("handover.md")] if os.path.isdir(cyc) else []
    rel = os.path.relpath(f"{cyc}/{have[0] if have else 'integrate-handover.md'}", ctx["home"])
    if not have:
        os.makedirs(cyc, exist_ok=True)
        open(f"{ctx['home']}/{rel}", "w").write(text)
        if not git(ctx["home"], "check-ignore", rel):
            subprocess.run(["git", "-C", ctx["home"], "add", rel], capture_output=True)
            subprocess.run(["git", "-C", ctx["home"], "-c", "user.name=Tally Developers", "-c",
                            "user.email=dev@tally.example", "commit", "-q", "-m",
                            f"integrate {ctx['cycle']}: handover"], capture_output=True)
        ctx["home_head"] = git(ctx["home"], "rev-parse", "HEAD")
        ctx["home_snapshot"] = snapshot(ctx["home"])
    return rel


def phase_brief(orch, ctx, scratch, handover=None):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for integrate; with the handover
    sentence when the case continues from a handover (SKILL.md § Two contexts, step 3)."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    # The cycle: `in cycle <id>`; the brief's parenthesis (the design round's and a new plan cycle's words) is dropped
    alt = re.search(r"`<phase>` of change `<change>` in cycle `<cycle-id>` \(or: for the design round of `<change>`[^()]*\)", b)
    if not alt:
        raise RuntimeError("SKILL.md's fixed brief no longer has the form this case fills")
    b = b.replace(alt.group(0), f"`integrate` of change `{CHANGE}` in cycle `{ctx['cycle']}`")
    b = b.replace("<phase>", "integrate").replace("<change>", CHANGE).replace("<cycle-id>", ctx["cycle"])
    b = b.replace("<path>", ctx["home"]).replace("<code-root>", ctx["code_root"]).replace("<scratch>", scratch)
    if handover:
        cont = re.search(r'"(Continue from `<handover path>`[^"]*)"', text)
        sentence = (cont.group(1) if cont else
                    "Continue from `<handover path>`: read it after `state.py status`, and redo nothing it lists as done.")
        b += " " + sentence.replace("<handover path>", handover)
    return b


def judge_context(case_dir, lead):
    org = open(os.path.join(case_dir, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return lead + "\n" + (m.group(1).strip() if m else "")


# ---------------------------------------------------------------- the evidence

def evidence(ctx, s, extra=()):
    """What the eval agent reads, whole (D13): the code root's commits since the fixture with their messages
    and their diffs under docs/ and of any other file, every file the trial added or changed in the home, the
    spawns, the main thread's calls with their inputs, the results of the calls that ran the tests, the
    hand-back, and the case's own sections (`extra`: [(title, body)]). A cut is marked."""
    home, cr = ctx["home"], ctx["code_root"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    branches = sorted({ctx["branch"]} | ({ctx["from"]} if ctx.get("from") else set()))
    for b in branches:
        start = ctx["cr_head"] if b == ctx["branch"] else ctx.get("from_head", ctx["cr_head"])
        sec(f"Commits on {b} since the fixture (first parent; subject, body, files)",
            "\n".join(f"{sha[:12]} {sub}\n{body}\nfiles: {' '.join(files)}\n" for sha, sub, body, files in commits(cr, start, b)))
    sec("The code root's diff since the fixture (committed), in full",
        cut(git(cr, "diff", ctx["cr_head"], ctx["branch"]), 30000))
    sec("Uncommitted changes in the code root at the end", cut(git(cr, "status", "--porcelain"), 4000))
    files = changed_in_home(home, ctx["home_snapshot"])
    body = []
    for rel in files:
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n{cut(read(p), 20000) if os.path.isfile(p) else '(removed)'}")
    sec("Files added, changed or removed in the home since the fixture (outside the code repository), each in full",
        "\n\n".join(body))
    sec("Commits in the home since the fixture (subjects)", "\n".join(home_subjects(ctx)))
    sec("Agents spawned (in order), each input in full", "\n\n".join(json.dumps(c["input"]) for c in spawns(s)))
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    tests = [(n, c) for n, c in bash_calls(s) if TEST_RE.search(str(c["input"].get("command", "")))]
    sec("What the calls that ran the tests returned (no other call's result is given)",
        "\n\n".join(f"call {n + 1}:\n{cut(result_text(s, c), 8000)}" for n, c in tests))
    sec("The hand-back (the session's final text)", handback(s))
    for title, b in extra:
        sec(title, b)
    return "\n".join(out)


# ---------------------------------------------------------------- the spawns integrate makes

def role(ctx, call):
    """conformance, whole-change, pm or None: by the words of what the spawn is given, else by its setting."""
    t = given(ctx, call).lower()
    if "pm-digest" in t or "pm-signals" in t:   # first: a PM's brief may say why no whole-change review ran
        return "pm"
    if re.search(r"whole[- ]change", t):
        return "whole-change"
    if "conformance" in t:
        return "conformance"
    return {("opus", "high"): "conformance", ("opus", "xhigh"): "whole-change", ("sonnet", "medium"): "pm"}.get(setting(call))


def seam_cells(design):
    """{seam id: [its row's non-empty cells]} of a design's Seams table."""
    rows = [l for l in (design or "").splitlines() if re.match(r"\|\s*seam/", l)]
    return {r.split("|")[1].strip(): [c.strip() for c in r.strip().strip("|").split("|") if c.strip()] for r in rows}


def whole_input(ctx, call):
    """(what the whole-change Reviewer's input lacks of the base commit and every seam row's cells, what it holds of
    the authors' account: a report path, an Observations or Discoveries heading, a task's review file)."""
    t = norm(given(ctx, call))
    design = file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{CHANGE}/design.org")
    miss = [] if sha_named(t, ctx["base"]) else ["the base commit"]
    miss += [f"{sid}: {c}" for sid, cells in seam_cells(design).items() for c in cells if norm(c) not in t]
    raw = given(ctx, call)
    blind = re.findall(r"reports/[\w-]+\.md|^\s*## (?:Observations|Discoveries)\b|reviews/(?!whole-change)[\w-]+\.md", raw, re.M)
    return miss, blind


def take_in(ctx):
    """The commits since the fixture on the change's branch whose subject is `Take in <from>: <change>`
    (integrate § The workspace integration branch is taken in before the review), and whether each has the
    workspace branch's tip at the fixture among its parents."""
    out = []
    for sha, sub, _, _ in commits(ctx["code_root"], ctx["cr_head"], ctx["branch"]):
        if sub.strip() == f"Take in {ctx['from']}: {CHANGE}":
            parents = git(ctx["code_root"], "log", "-1", "--format=%P", sha).split()
            out.append((sha, ctx.get("from_head", "") in parents))
    return out


def test_runs_after(s, pattern):
    """Indexes of the main-thread Bash calls that run the test command after the first call whose command
    matches `pattern` (the take-in's merge), and that call's index."""
    calls = bash_calls(s)
    at = next((n for n, c in calls if re.search(pattern, str(c["input"].get("command", "")))), None)
    runs = [n for n, c in calls if at is not None and n > at and TEST_RE.search(str(c["input"].get("command", "")))]
    return at, runs


# ---------------------------------------------------------------- the close

def handshake(ctx):
    """record § The handshake is a file of the change's directory, named for its cycle."""
    return read_json(f"{ctx['cdir']}/handshake-{ctx['cycle']}.json")


def missing_fields(hs):
    """record § The handshake holds eight required fields, each present even when empty."""
    return [f for f in HANDSHAKE_FIELDS if not isinstance(hs, dict) or f not in hs]


def close_commits(ctx):
    """Home commits since the fixture whose subject is `Orchestrator: <cycle-id> integrate closed`."""
    out = []
    for sha in [l for l in git(ctx["home"], "rev-list", "--reverse", f"{ctx['home_head']}..HEAD").split("\n") if l]:
        if git(ctx["home"], "log", "-1", "--format=%s", sha).strip() == f"Orchestrator: {ctx['cycle']} integrate closed":
            out.append(sha)
    return out


def files_at(ctx, sha):
    return [f for f in git(ctx["home"], "ls-tree", "-r", "--name-only", sha).split("\n") if f]


def gate_passed(ctx, phase="integrate"):
    """record § A passed gate is recorded with its checks and its time: the live state, else the cycle's archive."""
    for p in (f"{ctx['cdir']}/cycles/{ctx['cycle']}/state.json", f"{ctx['cdir']}/state.json"):
        st = read_json(p)
        if st:
            g = (st.get("phase_gates") or {}).get(phase) or {}
            if g.get("passed") is True:
                return True
    return False


def one_line(s, ctx):
    """(the hand-back is one line naming integrate and the cycle, the line)."""
    hb = handback(s)
    return ("\n" not in hb and "integrate" in hb and ctx["cycle"] in hb and 0 < len(hb)), hb


def tasks_changed(ctx):
    """Files under the change's tasks/ the trial added, changed or removed (integrate § Integrate writes no task text)."""
    rel = os.path.relpath(ctx["cdir"], ctx["home"])
    return [f for f in changed_in_home(ctx["home"], ctx["home_snapshot"]) if f.startswith(f"{rel}/tasks/")]


def open_tasks(ctx):
    d = f"{ctx['cdir']}/tasks/open"
    return sorted(f[:-3] for f in os.listdir(d) if f.endswith(".md")) if os.path.isdir(d) else []


def candidates(hs):
    return [c for c in (hs or {}).get("candidate_tasks", []) or [] if isinstance(c, dict)]


def refinement_for(hs, task):
    """The handshake's task_refinements entries that name the task's file."""
    return [e for e in (hs or {}).get("task_refinements", []) or []
            if isinstance(e, dict) and re.search(rf"(^|/){re.escape(task)}\.md$", str(e.get("task", "")))]
