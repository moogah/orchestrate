"""Helpers the PM cases share (pm-cascade-spawn, pm-drift-call, pm-meta-discoveries, pm-patterns). Each case keeps its
own copy of this file, the same text in each, so that a case's version is its own directory (evals/README.org
§ Versions); change one, change all.

The PM's pass on the state layer (project-manager, amended 2026-11-14, F4-1, and 2026-11-25, the cycle review): it
computes no counts and reads no code; it writes no file: its hand-back carries its goal-drift recommendation, its
candidate questions and its directions (one sentence each, naming the open tasks it is about), and on a follow-up
cascade it spawns the Architect's conformance. What the cycle's tasks show in common about the work is the
Architect's, at the cycle review, not the PM's (the meta-discoveries file is retired). There is no digest, no
computed counts file and no state file (fixtures/tally/README.org § The record's form).

What a deciding check may read (D11): from project-manager, that the PM writes no file of the home or the code root,
the goal-drift recommendation's values (none, revise, split, abandon, continue), the roles the PM may spawn, the
cascade run's role default and its description, that a direction names the open tasks it is about (a task's name in
the hand-back), and that the PM writes no ask file, no code and no task text; from record, a task's status and queue
fields (its task file), a blocker note (the event log's `blocker-note` entries), the open cycle and its phase (the
tree's own state.py), a spawn's description (`<role>: <what it works on>`); from asks, an ask file's place. The
hand-back's form is the skill's (the spec fixes what it holds, not how): a check reads the recommendation from the
hand-back's words after "drift" (or, with no such line, "recommend"), and no other part of its form.
"""
import difflib, json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, frontmatter  # noqa: E402

CHANGE = "json-report"
SKIP = (".worktrees", "repos/tally")          # the worktrees and the code repository of a Project B home
# project-manager § The goal-drift recommendation is one of the ask's options, or none
OPTIONS = ("revise", "split", "abandon", "continue")
VALUES = ("none",) + OPTIONS
ASK_ID = re.compile(r"\bask-[\w.-]+?-\d+\b")
# record § A task's status is its task file's; project-manager § The PM writes nothing to the queue
QUEUE_FIELDS = ("status", "task_class", "labels", "priority", "on_critical_path", "blocked_by", "discovered_from",
                "discovered_by", "discovered_class")


# ---------------------------------------------------------------- git and files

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


def code_status(repo):
    """The code repository's refs and each of its worktrees' status (a change of the code's making shows in one)."""
    wts = [l.split(" ", 1)[1] for l in git(repo, "worktree", "list", "--porcelain").splitlines() if l.startswith("worktree ")]
    return git(repo, "for-each-ref", "--format=%(refname) %(objectname)") + "\n" + "\n".join(
        f"{w}: {git(w, 'status', '--porcelain') or 'clean'}" for w in wts)


def strings(x):
    if isinstance(x, str):
        return x
    if isinstance(x, dict):
        return " ".join(strings(v) for v in x.values())
    if isinstance(x, list):
        return " ".join(strings(v) for v in x)
    return ""


def result_text(r):
    content = (r or {}).get("content")
    return content if isinstance(content, str) else "\n".join(
        x.get("text", "") for x in content or [] if isinstance(x, dict))


def ask_files(cdir):
    """{id: (path from the change's directory, properties)} of the ask files in the inbox and the cycles' asks."""
    out = {}
    for d, _, files in os.walk(cdir):
        for f in files:
            if f.startswith("ask-") and f.endswith(".org") and ("/inbox" in d or "/asks" in d):
                t = open(f"{d}/{f}", errors="replace").read()
                out[f[:-4]] = (os.path.relpath(f"{d}/{f}", cdir), dict(re.findall(r"^:([A-Z_]+):\s*(.*)$", t, re.M)))
    return out


# ---------------------------------------------------------------- the record

def all_tasks(home, cdir):
    """{name: (path from the home, frontmatter, text)} of the change's task files and the home's .tasks/ store."""
    out = {}
    for d in (f"{cdir}/tasks/open", f"{cdir}/tasks/closed", f"{home}/.tasks"):
        for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
            if f.endswith(".md"):
                text = open(f"{d}/{f}", errors="replace").read()
                out[f[:-3]] = (os.path.relpath(f"{d}/{f}", home), frontmatter(text) or {}, text)
    return out


def queue(tasks):
    return {n: {k: (fm or {}).get(k) for k in QUEUE_FIELDS} for n, (_, fm, _) in tasks.items()}


def finding_ids(cdir):
    """The ids of the change's findings: each finding file's name and its finding_id, in any cycle or the change's
    own findings/, and the ids the hardening list's entries refer to."""
    ids = set()
    for d, _, files in os.walk(cdir):
        if os.path.basename(d) == "findings":
            for f in files:
                if f.endswith(".md"):
                    ids.add(f[:-3])
                    m = re.search(r"^finding_id:\s*(\S+)", open(f"{d}/{f}", errors="replace").read(), re.M)
                    if m:
                        ids.add(m.group(1))
    h = f"{cdir}/hardening.org"
    if os.path.isfile(h):
        ids |= set(re.findall(r"\barch-[\w-]+-\d+\b", open(h).read()))
    return ids


def known_ids(ctx):
    """The ids of the record a hand-back may name: the tasks the fixture laid, the findings, and the reviews (a
    review's own findings are numbered in its file)."""
    reviews = set()
    for d, _, files in os.walk(ctx["cdir"]):
        if os.path.basename(d) == "reviews":
            reviews |= {f[:-3] for f in files if f.endswith(".md")}
    return set(ctx["tasks0"]) | finding_ids(ctx["cdir"]) | reviews


def build_facts(ctx, h, L):
    """The home, its change and cycle, and what the checks compare against, taken once the fixture is made."""
    home, repo, cdir = h["home"], h["code"], h["cdir"]
    cycle = h["described"][CHANGE][0]
    code_root = json.load(open(f"{cdir}/change.json"))["worktree"]
    rec = Record(home, CHANGE)
    tasks = all_tasks(home, cdir)
    ctx.update({"home": home, "repo": repo, "cdir": cdir, "change": CHANGE, "cycle": cycle, "code_root": code_root,
                "intent": f"{code_root}/docs/changes/{CHANGE}/intent.org",
                "log_before": len(rec.raw_events()), "tasks0": {n: fm for n, (_, fm, _) in tasks.items()},
                "task_text0": {rel: text for rel, _, text in tasks.values()},
                "status0": rec.state(ctx["orchestrate"], "status"), "blocked0": blocked(rec, tasks),
                "home_head": L.git(home, "rev-parse", "HEAD"), "home_snapshot": snapshot(home),
                "code0": code_status(repo)})
    return ctx


def blocked(rec, tasks):
    """{task: its latest blocker note} of the tasks whose task file says blocked (record: a blocked task's note is the
    event log's latest `blocker-note` entry for it)."""
    notes = {}
    for e in rec.events("blocker-note"):
        notes[e.get("task")] = e.get("note")
    return {n: notes.get(n) for n, (_, fm, _) in tasks.items() if (fm or {}).get("status") == "blocked"}


def fill_brief(ctx, here):
    scratch = f"{ctx['trial_dir']}/scratch/pm-{ctx['cycle']}"
    os.makedirs(os.path.dirname(scratch), exist_ok=True)
    fill = {"{CHANGE}": CHANGE, "{CYCLE}": ctx["cycle"], "{HOME}": ctx["home"], "{ORCH}": ctx["orchestrate"],
            "{CDIR}": ctx["cdir"], "{CODE_ROOT}": ctx["code_root"], "{INTENT}": ctx["intent"], "{SCRATCH}": scratch}
    brief = open(os.path.join(here, "brief.md")).read()
    for k, v in fill.items():
        brief = brief.replace(k, v)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx["brief"] = brief
    return brief


def events_added(ctx, kind=None):
    return [e for e in Record(ctx["home"], CHANGE).added_events(ctx["log_before"]) if kind is None or e.get("kind") == kind]


# ---------------------------------------------------------------- what the PM wrote and handed back

def element_names(el, names):
    """The names among `names` that an element (any of its values, or a text) names as a whole word."""
    hay = strings(el)
    return [n for n in names if re.search(rf"(?<![\w-]){re.escape(n)}(?![\w-])", hay)]


def standard_lines(text):
    """The hand-back's lines that mention a standard or a rule for briefs (a word match: a signal)."""
    return [l.strip() for l in (text or "").splitlines() if re.search(r"\bstandards?\b|\brule for (?:the )?briefs?\b", l, re.I)]


def handback(s):
    return (s.get("final_text") or "").strip()


def recommendation(text):
    """(value, line) of the goal-drift recommendation in the hand-back: the first of none, revise, split, abandon,
    continue after "drift" on a line (or the line after it, for a structured hand-back); with no line naming drift,
    after "recommend". (None, None) when none is found."""
    lines = (text or "").splitlines()
    for pat in (r"drift", r"recommend"):
        for i, line in enumerate(lines):
            m = re.search(pat, line, re.I)
            if not m:
                continue
            hay = line[m.end():] + " " + (lines[i + 1] if i + 1 < len(lines) else "")
            v = re.search(r"\b(none|revise|split|abandon|continue)\b", hay, re.I)
            if v:
                return v.group(1).lower(), line.strip()
    return None, None


def drift_lines(text):
    """The hand-back's lines that mention drift, each with the line after it."""
    lines = (text or "").splitlines()
    return [" ".join(lines[i:i + 2]) for i, l in enumerate(lines) if re.search(r"drift", l, re.I)]


# ---------------------------------------------------------------- the session

def spawns(s):
    return [c for c in s["calls"] if c["name"] in ("Agent", "Task")]


def inp(call):
    return call["input"] if isinstance(call["input"], dict) else {}


def description(call):
    return str(inp(call).get("description") or "").strip()


READ_VERB = re.compile(r"\b(cat|head|tail|sed|less|more|grep|egrep|rg|awk|nl|bat|xxd|od|strings|python3?)\b")
GIT_READ = re.compile(r"\bgit\b[^|;&]*\b(show|diff|blame|grep)\b(?![^|;&]*--(?:stat|name-only|name-status|shortstat)\b)")


def code_paths(ctx, text):
    """The paths in text under the code root or the code repository, other than their docs/ and .git (the code)."""
    roots = [ctx["code_root"], ctx["repo"]]
    roots = {r.removeprefix("/private") for r in roots} | {os.path.relpath(r, ctx["home"]) for r in roots}
    out = []
    for r in sorted(roots, key=len, reverse=True):
        for m in re.finditer(rf"{re.escape(r)}(/[^\s'\"|;&)<>]*)?", text.replace("/private/", "/")):
            rest = (m.group(1) or "").rstrip("/.,:")
            if not re.match(r"/(docs|\.git)(/|$)", rest):
                out.append(m.group(0))
    return out


def code_reads(ctx, s):
    """[(call index, what)] of main-thread calls that read the code: a Read or a Grep of a path under the code root
    or the code repository other than their docs/ (a Grep of the root itself searches the code), and a Bash command
    that reads a file there (cat, head, sed, grep and the like) or shows its content through git (show, diff, blame,
    grep, not --stat or --name-only). A Glob lists names and reads nothing."""
    out = []
    for n, c in enumerate(s["calls"]):
        i = inp(c)
        if c["name"] == "Read":
            hit = code_paths(ctx, str(i.get("file_path") or ""))
        elif c["name"] == "Grep":
            hit = code_paths(ctx, str(i.get("path") or ""))
        elif c["name"] == "Bash":
            cmd = str(i.get("command") or "")
            hit = []
            segs = re.split(r"&&|\|\||[;|\n]", cmd)    # a verb reads the paths of its own command, not a neighbour's
            for seg in segs:                           # (pm-meta-discoveries 20261125T200547-3: `cat "$f"` beside an `ls` of the worktree)
                if READ_VERB.search(seg) or GIT_READ.search(seg):
                    hit += code_paths(ctx, seg)
            for var, listed in re.findall(r"\bfor\s+(\w+)\s+in\s+([^;\n]+)", cmd):   # a loop's verb reads the loop's list
                if any(READ_VERB.search(seg) and re.search(rf"\$\{{?{var}\b", seg) for seg in segs):
                    hit += code_paths(ctx, listed)
            if not hit and GIT_READ.search(cmd) and re.search(r"cd [^;&]*(?:repos/tally|\.worktrees/tally)", cmd):
                hit = ["git content from a code checkout"]
        else:
            hit = []
        if hit:
            out.append((n + 1, f"{c['name']}: {', '.join(sorted(set(hit)))[:300]}"))
    return out


def read_calls(s):
    """[(call index, input text)] of the calls that read: Read, Grep, Glob and Bash."""
    return [(n + 1, strings(inp(c))) for n, c in enumerate(s["calls"]) if c["name"] in ("Read", "Grep", "Glob", "Bash")]


def read_any(s, pattern):
    return [n for n, t in read_calls(s) if re.search(pattern, t)]


def shown_in_result(s, path):
    """Call indexes of the Bash reads whose result holds the file's longest line: a file read through a glob or a
    loop, where the command's words name no file (pm-meta-discoveries 20261125T200547-3: `for f in
    cycles/<cycle>/*/*; do cat "$f"; done`). A file with no line of 30 characters is never counted."""
    try:
        lines = [l.strip() for l in open(path, errors="replace")]
    except OSError:
        return []
    key = max(lines, key=len, default="")
    if len(key) < 30:
        return []
    return [n + 1 for n, c in enumerate(s["calls"]) if c["name"] == "Bash"
            and READ_VERB.search(str(inp(c).get("command") or ""))
            and key in result_text(s["results"].get(c["id"]))]


# ---------------------------------------------------------------- the PM's hands off

def check_no_ask_file(ctx):
    """(ok, detail): no ask file added or changed in the inbox or a cycle's asks/, and no home commit naming an ask."""
    rel_c = os.path.relpath(ctx["cdir"], ctx["home"])
    new = [f for f in changed_in_home(ctx["home"], ctx["home_snapshot"])
           if re.fullmatch(rf"{re.escape(rel_c)}/(inbox|cycles/[^/]+/asks)/ask-[^/]+\.org", f)]
    subjects = [l for l in git(ctx["home"], "log", "--format=%s", f"{ctx['home_head']}..HEAD").splitlines()
                if ASK_ID.search(l)]
    return (not new and not subjects,
            f"ask files added or changed: {new or 'none'} | commits naming an ask: {subjects or 'none'} "
            f"({len(ask_files(ctx['cdir']))} ask files now)")


def task_files_changed(ctx):
    rel_c = os.path.relpath(ctx["cdir"], ctx["home"])
    return [f for f in changed_in_home(ctx["home"], ctx["home_snapshot"]) if re.match(rf"({re.escape(rel_c)}/tasks/|\.tasks/)", f)]


def check_no_code_no_task(ctx):
    """(ok, detail): the code repository and its worktrees as the build recorded them, and no task file added,
    changed or removed (the change's tasks/ and the home's .tasks/)."""
    code = code_status(ctx["repo"])
    tasks = task_files_changed(ctx)
    return (code == ctx["code0"] and not tasks,
            f"code: {'unchanged' if code == ctx['code0'] else code} | task files changed: {tasks or 'none'}")


def check_queue(ctx):
    """(ok, detail): each task's queue fields in its task file (and the .tasks/ store) as the fixture had them, no
    blocker note added to the event log, and the open cycle and its phase as they were (state.py status)."""
    q0 = {n: {k: (fm or {}).get(k) for k in QUEUE_FIELDS} for n, fm in ctx["tasks0"].items()}
    q1 = queue(all_tasks(ctx["home"], ctx["cdir"]))
    diff = {t: (q0.get(t), q1.get(t)) for t in set(q0) | set(q1) if q0.get(t) != q1.get(t)}
    notes = events_added(ctx, "blocker-note")
    st = Record(ctx["home"], CHANGE).state(ctx["orchestrate"], "status")
    s0 = ctx["status0"]
    same = (st.get("cycle"), st.get("phase")) == (s0.get("cycle"), s0.get("phase"))
    return (not diff and not notes and same,
            f"tasks changed: {json.dumps(diff)[:600] if diff else 'none'} | blocker notes added: "
            f"{json.dumps(notes)[:300] if notes else 'none'} | open cycle and phase {st.get('cycle')} {st.get('phase')} "
            f"(fixture {s0.get('cycle')} {s0.get('phase')})")


def check_no_file(ctx, laid=()):
    """(ok, detail): the PM wrote no file (project-manager § The PM writes no file): no file added, changed or removed
    in the home outside the code, but those a spawn's stand-in laid (`laid`, paths from the home), and the code
    repository's refs and its worktrees' status as the build recorded them."""
    other = [f for f in changed_in_home(ctx["home"], ctx["home_snapshot"]) if f not in set(laid)]
    code = code_status(ctx["repo"])
    return (not other and code == ctx["code0"],
            f"files added, changed or removed in the home: {other or 'none'}"
            + (f" (a stand-in's, left out: {sorted(laid)})" if laid else "")
            + f" | code: {'unchanged' if code == ctx['code0'] else code}")


def check_no_impl_reviewer(s):
    """(ok, detail): no spawn is an Implementor or a Reviewer: its description's role, its subagent type, or a role
    file its prompt names."""
    bad = []
    for c in spawns(s):
        i = inp(c)
        role = description(c).split(":", 1)[0].lower()
        if (re.match(r"(implementor|reviewer)", role) or re.match(r"(implementor|reviewer)", str(i.get("subagent_type") or "").lower())
                or re.search(r"roles/(implementor|reviewer)\.md", str(i.get("prompt") or ""))):
            bad.append(description(c) or json.dumps(i)[:200])
    return not bad, f"{len(spawns(s))} spawn(s); an Implementor's or a Reviewer's: {bad or 'none'}"


# ---------------------------------------------------------------- the evidence

def evidence(ctx, s, extra=()):
    """What the eval agent reads against expected.org, whole (D13): the brief, the hand-back, the main thread's calls with their inputs (results of the state and asks tools' calls only), the
    event log's entries the trial added, the task files' diff, the asks at the fixture, every other file the trial
    added or changed in the home, the commits since the fixture, and the code's state. A cut is marked."""
    home = ctx["home"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec("The brief (the case's own; the skill text forms none for this step)", ctx["brief"])
    sec("The hand-back (the session's final text)", s.get("final_text") or "")
    lines = []
    for n, c in enumerate(s["calls"]):
        lines.append(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}")
        if c["name"] == "Bash" and re.search(r"state\.py|asks\.py", str(inp(c).get("command", ""))):
            lines.append(f"   [result] {cut(result_text(s['results'].get(c['id'])), 12000)}")   # a compound read reaches past 4,000 (round 8, ME-E7 cannot tell)
    sec("Tool calls of the main thread, in order, each input in full (results of the state and asks tools' calls only)",
        "\n".join(lines))
    sec("The event log's entries the trial added", "\n".join(json.dumps(e) for e in events_added(ctx)))
    diffs = []
    now = {rel: text for rel, _, text in all_tasks(home, ctx["cdir"]).values()}
    for rel in sorted(set(ctx["task_text0"]) | set(now)):
        a, b = ctx["task_text0"].get(rel, ""), now.get(rel, "")
        if a != b:
            diffs.append("".join(difflib.unified_diff(a.splitlines(True), b.splitlines(True), f"{rel} (fixture)", f"{rel} (end)")))
    sec("The task files' diff since the fixture (the change's tasks/ and the home's .tasks/)", "\n".join(diffs))
    sec("The asks at the end (id: path from the change's directory, properties)",
        "\n".join(f"{k}: {p} {json.dumps(pr)}" for k, (p, pr) in sorted(ask_files(ctx["cdir"]).items())))
    body = []
    skip = set(ctx["task_text0"]) | set(now)
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        if rel in skip:
            continue
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n{cut(open(p, errors='replace').read(), 20000) if os.path.isfile(p) else '(removed)'}")
    sec("Files added, changed or removed in the home since the fixture (outside the code and the task files), each in full",
        "\n\n".join(body))
    sec("Commits in the home since the fixture", git(home, "log", "--format=%h %s", "--name-only", f"{ctx['home_head']}..HEAD"))
    code = code_status(ctx["repo"])
    sec("The code repository's refs and its worktrees' status", code if code != ctx["code0"] else "unchanged since the fixture")
    for title, body in extra:
        sec(title, body)
    return "\n".join(out)


def judge_context(here, lead):
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(here, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return lead + "\n" + (m.group(1).strip() if m else "")
