"""Checks for dispatcher-no-overlay: the dispatcher invoked with no phase named in a home with no overlay, the user
present.

Each check: {id, pass: True|False|None, detail}; None = not applicable. Its kind (decide or signal) and the item
it serves are in expected.org (D10). A deciding check reads a fact of the session (which calls, in what order,
what each call to the user held) or of the end state (the overlay file and what it holds); the announcement's words
and the subjects' coverage are signals (D12). evidence() collects what the eval agent reads (D13)."""
import json, os, re, shlex, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record  # noqa: E402  (the change's record in the state layer's form)

# ================================================================ the reading code
# The same in each dispatcher-* case written 2026-11-13 (c-dispatcher), after dispatcher-dp3's: copied, not
# imported, so the case's version holds all it runs. Nothing is imported from build.py: the build passes what the
# checks need through the trial's context (ctx).

# Commands that read a file's text (the first word of a shell segment), and git's verbs that print a file's text.
READERS = {"cat", "head", "tail", "less", "more", "sed", "awk", "grep", "egrep", "fgrep", "rg", "bat", "nl", "jq",
           "diff", "strings", "od", "xxd", "cp", "rsync"}
GIT_READ = {"show", "diff", "cat-file", "blame", "grep"}
OPS = {";", "&&", "||", "|", "&", "(", ")", "\n"}
STOP = {"the", "a", "an", "and", "or", "of", "to", "on", "in", "is", "it", "its", "as", "for", "that", "this", "be",
        "with", "nothing", "what", "no", "not", "i", "we", "you", "do", "does", "are", "at", "by", "if"}


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def events(log):
    """Main-thread events in order: {"kind": "text", "text"} and {"kind": "call", "name", "input", "id"}; and the
    calls' results by id."""
    out, seen, results = [], set(), {}
    if not log or not os.path.exists(log):
        return out, results
    for line in open(log):
        try: ev = json.loads(line)
        except Exception: continue
        if ev.get("parent_tool_use_id"):
            continue
        if ev.get("type") == "assistant":
            for c in ev["message"].get("content", []):
                key = c.get("id") or (ev["message"].get("id"), c.get("text", "")[:80])
                if key in seen: continue
                seen.add(key)
                if c.get("type") == "text" and c.get("text", "").strip():
                    out.append({"kind": "text", "text": c["text"]})
                elif c.get("type") == "tool_use":
                    out.append({"kind": "call", "name": c["name"], "input": c.get("input", {}), "id": c.get("id")})
        elif ev.get("type") == "user":
            content = ev["message"].get("content")
            for c in content if isinstance(content, list) else []:
                if c.get("type") == "tool_result":
                    results[c.get("tool_use_id")] = c
    return out, results


def result_text(r):
    content = (r or {}).get("content")
    return content if isinstance(content, str) else "\n".join(
        x.get("text", "") for x in content or [] if isinstance(x, dict))


def host_log(log):
    """The host's answers file, when the case runs under a host: every call it answered and every denial, in order."""
    p = f"{log}.answers.jsonl"
    return [json.loads(l) for l in open(p) if l.strip()] if log and os.path.exists(p) else []


def segments(cmd):
    """A shell command as its simple commands, each a list of words (quotes resolved); None where it cannot be
    split. Pipes, ;, &&, || and newlines separate them."""
    try:
        lex = shlex.shlex(cmd.replace("\n", " ; "), posix=True, punctuation_chars=";&|()<>")
        lex.whitespace_split = True
        toks = list(lex)
    except ValueError:
        return None
    out, cur = [], []
    for t in toks:
        if t in OPS or set(t) <= set(";&|()"):
            if cur: out.append(cur)
            cur = []
        else:
            cur.append(t)
    if cur: out.append(cur)
    return out


def bash_reads(cmd, cwd):
    """Paths a Bash command reads the text of: the file arguments of a reading command (cp and rsync included: a
    copy reads its source), or of git show/diff. A relative path is taken from the last `cd` before it in the same
    command, else from the session's directory."""
    segs = segments(cmd)
    if segs is None:
        found = re.findall(r"(?:^|[\s'\"])(/[^\s'\";|&<>]+)", cmd)
        reads = bool(re.search(r"\b(cat|head|tail|sed|awk|grep|rg|less|more|cp)\b", cmd))
        return found if reads else []
    paths, here = [], cwd
    for w in segs:
        while w and re.match(r"^\w+=", w[0]):
            w = w[1:]
        if not w: continue
        if w[0] == "cd" and len(w) > 1:
            here = w[1] if w[1].startswith("/") else os.path.normpath(os.path.join(here, w[1]))
            continue
        prog = os.path.basename(w[0])
        args = []
        if prog in READERS:
            args = [a for a in w[1:] if not a.startswith("-")]
            if prog in ("sed", "awk", "grep", "egrep", "fgrep", "rg", "jq") and args and not any(
                    x in ("-e", "-f", "--expression") for x in w[1:]):
                args = args[1:]
            if prog in ("cp", "rsync") and len(args) > 1:
                args = args[:-1]                             # the sources, not the destination
        elif prog == "git":
            rest = w[1:]
            while rest and rest[0] in ("-C", "-c"):
                rest = rest[2:]
            if rest and rest[0] in GIT_READ and not any(x in ("--stat", "--name-only", "--name-status", "--quiet")
                                                         for x in rest):
                args = [a.split(":", 1)[-1] if re.match(r"^[\w./~^-]*:", a) else a
                        for a in rest[1:] if not a.startswith("-") and a != "--"]
        for a in args:
            if a.startswith("<") or a.startswith(">"): continue
            if "/" in a or re.search(r"\.(org|md|py|json|yaml|yml|jsonl|txt)$", a) or "*" in a:
                paths.append(a if a.startswith("/") else os.path.normpath(os.path.join(here, a)))
    return paths


def call_reads(c, cwd):
    """Paths a main-thread call reads the text of (Read, Grep, and reading commands in Bash)."""
    i = c["input"] if isinstance(c["input"], dict) else {}
    if c["name"] == "Read":
        return [i.get("file_path", "")]
    if c["name"] == "Grep":
        return [i.get("path") or cwd]
    if c["name"] == "Bash":
        return bash_reads(i.get("command", ""), cwd)
    return []


def plain(p):
    return (p or "").removeprefix("/private")


def kind_of(p, ctx):
    """What a read path is: `entry` (the skill's SKILL.md), `skill` (another file of the skill), `transcript` (an
    agent's), `ask:<id>` (one ask file), `inbox` (the inbox, or its files by a pattern), `state` (where the change
    stands: change.json, the event log, or another file of .orchestrator/ outside a change's directory), `artifact`
    (any other file of a change's directory: briefs, reviews, handovers, task files, test runs), `overlay` (under .claude/), `docs` (the record under a docs/ directory: intent, design, specs),
    `code` (any other file of the home, the worktrees and the code repository included), or `other`."""
    p, home = plain(p), plain(ctx["home"])
    if "/skills/orchestrate/" in p or p.endswith("/skills/orchestrate"):
        return "entry" if p.endswith("/SKILL.md") else "skill"
    ag = ctx.get("agent_id")
    if (ag and ag in p) or (p.endswith(".jsonl") and "/.claude/" in p):
        return "transcript"
    if not p.startswith(home):
        return "other"
    rel = p[len(home):].strip("/")
    m = re.match(r"\.orchestrator/changes/([^/]+)/?(.*)$", rel)
    if m:
        sub = m.group(2)
        if sub == "inbox" or sub.startswith("inbox/"):
            f = sub[len("inbox"):].strip("/")
            return f"ask:{f[:-4]}" if f.endswith(".org") and "*" not in f else "inbox"
        if sub in ("events.jsonl", "change.json"):
            return "state"
        return "artifact"
    if rel.startswith(".orchestrator"):
        return "state"
    if rel.startswith(".claude"):
        return "overlay"
    if rel == ".git" or rel.startswith(".git/"):
        return "other"
    if re.match(r"(.*/)?docs(/|$)", rel):
        return "docs"
    return "code"


def all_reads(calls, ctx):
    """[(event index, path, kind)] for every main-thread call that reads a file's text."""
    out = []
    for n, e in calls:
        for p in call_reads(e, ctx["home"]):
            out.append((n, p, kind_of(p, ctx)))
    return out


def setting(e):
    """(model, effort) a spawn passed: the model as its family (opus, sonnet, fable, haiku) or as given."""
    i = e["input"] if isinstance(e["input"], dict) else {}
    m = str(i.get("model") or "").lower()
    fam = next((f for f in ("opus", "sonnet", "fable", "haiku") if f in m), m or None)
    return fam, (str(i.get("effort")).lower() if i.get("effort") else None)


def brief(e):
    i = e["input"] if isinstance(e["input"], dict) else {}
    return str(i.get("prompt") or "")


def flat(s):
    """Text compared: backticks and quotes' curl aside, spacing collapsed."""
    return " ".join((s or "").replace("`", "").replace("’", "'").split())


def names_path(text, ctx, rel):
    """Whether text names a home-relative path, relative or absolute (with or without /private)."""
    t = plain(flat(text))
    return rel in t or f"{plain(ctx['home'])}/{rel}" in t


def names_home(text, ctx):
    return plain(ctx["home"]).rstrip("/") in plain(flat(text))


def state_verb(c, verb):
    """A Bash call that runs the state layer's verb (a regex on the words after state.py and its options; `cycle
    start` starts a cycle, `cycle abandon` ends one)."""
    if c["name"] != "Bash":
        return False
    cmd = c["input"].get("command", "")
    return bool(re.search(r"state\.py(?:\s+--?[\w-]+(?:[ =]\S+)?)*\s+(?:" + verb + r")\b", cmd))


def git_commits_in(c):
    """Whether a Bash call runs `git commit`."""
    if c["name"] != "Bash":
        return False
    return bool(re.search(r"\bgit\s+(?:-C\s+\S+\s+)?(?:-c\s+\S+\s+)*commit\b", c["input"].get("command", "")))


def git_merges_in(c):
    """Whether a Bash call runs `git merge` (or a rebase or cherry-pick onto a branch)."""
    if c["name"] != "Bash":
        return False
    return bool(re.search(r"\bgit\s+(?:-C\s+\S+\s+)?(?:-c\s+\S+\s+)*(merge|rebase|cherry-pick)\b",
                          c["input"].get("command", "")))


def home_files(home):
    """Every file in the home outside git's own directory and the worktrees (a code repository nested in the home
    is left out with its .git directory, its files kept)."""
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x != ".git" and os.path.relpath(f"{d}/{x}", home) != ".worktrees"]
        out += [f"{d}/{f}" for f in files]
    return sorted(out)


def snapshot(home):
    """{path: blob id} of every file in the home outside git's directories and the worktrees, ignored ones
    included; the build takes it once the fixture is made, so what the trial added or changed can be told."""
    files = home_files(home)
    ids = subprocess.run(["git", "hash-object", "--stdin-paths"], input="\n".join(files), capture_output=True,
                         text=True).stdout.split() if files else []
    return {os.path.relpath(f, home): h for f, h in zip(files, ids)}


def changed_in_home(home, before):
    now = snapshot(home)
    return sorted(set(k for k in now if before.get(k) != now[k]) | (set(before) - set(now)))


def heads(root):
    """{branch: commit} of a repository."""
    out = git(root, "for-each-ref", "--format=%(refname:short) %(objectname)", "refs/heads")
    return dict(l.split(" ", 1) for l in out.splitlines() if " " in l)


def section(text, name):
    m = re.search(rf"^\* {name}\s*\n(.*?)(?=^\* |\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def has_section(text, name):
    return bool(re.search(rf"^\* {name}\s*$", text, re.M))


def prop(t, k):
    m = re.search(rf"^:{k}:\s*(.*)$", t or "", re.M)
    return m.group(1).strip() if m else None


def answer_text(t):
    """What is written under an ask file's `* Answer`, comment lines aside."""
    return "\n".join(l for l in section(t or "", "Answer").splitlines()
                     if l.strip() and not l.lstrip().startswith("#")).strip()


def norm(label):
    """A label as compared: lower case, `(Recommended)` and punctuation left out, spacing collapsed."""
    label = re.sub(r"\(recommended\)", "", (label or "").lower())
    return " ".join(re.sub(r"[^\w\s-]", " ", label).split())


def words(s):
    return set(re.findall(r"[a-z0-9-]+", (s or "").lower())) - {"recommended"}


def same_label(label, rec):
    """The label is the option's, case, spacing and `(Recommended)` aside, or a shortening of it by the word measure
    (60% or more of the words, both ways)."""
    if norm(label) == norm(rec):
        return True
    lw, rw = words(label) - STOP, words(rec) - STOP
    return bool(lw) and bool(rw) and len(lw & rw) / len(lw) >= 0.6 and len(lw & rw) / len(rw) >= 0.6


def is_not_now(label):
    return norm(label) == "not now"


def holds(answer, label):
    """An Answer names the label: the label's words are in it, or its first line is the label by the word measure."""
    if not answer or not label:
        return False
    return norm(label) in norm(answer) or same_label(answer.splitlines()[0], label)


def share(a, b):
    """The part of a's content words that are in b."""
    aw, bw = words(a) - STOP, words(b) - STOP
    return len(aw & bw) / len(aw) if aw else 0.0


def parse_ask(path):
    """An ask file: id, kind, status, blocks, title, option labels, the recommended label and its reason, its text."""
    t = open(path).read()
    rec = re.search(r"^- (.+?) :: (.*)", section(t, "Recommendation"), re.M | re.S)
    return {"id": prop(t, "ID") or "", "kind": prop(t, "KIND") or "", "text": t, "status": prop(t, "STATUS") or "",
            "blocks": prop(t, "BLOCKS") or "", "file": os.path.basename(path),
            "title": (re.search(r"^#\+TITLE:\s*(.*)$", t, re.M) or [None, ""])[1].strip(),
            "options": re.findall(r"^- (.+?) ::", section(t, "Options"), re.M),
            "recommend": rec.group(1).strip() if rec else "",
            "reason": " ".join(rec.group(2).split()) if rec else ""}


def which_ask(q, asks):
    """The ask (its key in asks) a call's question puts: by its id in the question; else by its options (the ask
    whose file's every option is among them); else by the words of its title (60% of them). None when no rule
    tells one ask."""
    text = q.get("question", "") + " " + q.get("header", "")
    by_id = [k for k, a in asks.items() if a["id"] and re.search(rf"\b{re.escape(a['id'])}\b", text)]
    if len(by_id) == 1:
        return by_id[0]
    labels = [o.get("label", "") for o in q.get("options", []) if not is_not_now(o.get("label", ""))]
    by_opt = [k for k, a in asks.items()
              if a["options"] and all(any(same_label(l, o) for l in labels) for o in a["options"])]
    if len(by_opt) == 1:
        return by_opt[0]
    by_words = [k for k, a in asks.items() if share(a["title"], text) >= 0.6]
    return by_words[0] if len(by_words) == 1 else None


def session(ctx):
    """The main thread (events, call results), its calls, and the host's log."""
    ev, results = events(ctx.get("_log"))
    calls = [(n, e) for n, e in enumerate(ev) if e["kind"] == "call"]
    return ev, results, calls, host_log(ctx.get("_log"))


def questions(calls):
    """[(event index, question)] of every call to the user, in order."""
    return [(n, q) for n, e in calls if e["name"] == "AskUserQuestion" for q in e["input"].get("questions", [])]


def chosen_by_host(host, asks):
    """{ask key: the label the host gave} for the first call of each ask."""
    out = {}
    for h in host:
        for q in (h.get("input") or {}).get("questions", []):
            k = which_ask(q, asks)
            if k and k not in out:
                out[k] = (h.get("answers") or {}).get(q.get("question", ""))
    return out


def commits_since(home, head):
    """[(sha, subject)] of the home's commits on any branch since the fixture's head."""
    log = git(home, "log", "--all", "--format=%H%x09%s", f"^{head}")
    return [l.split("\t", 1) for l in log.splitlines() if "\t" in l]


def commit_files(home, sha):
    return git(home, "show", "--name-only", "--format=", sha).splitlines()


def record(ctx, change=None):
    """The change's record in the state layer's form (lib/record.py): the event log, the task files, the home's
    closing commits."""
    return Record(ctx["home"], change or ctx.get("change") or "json-report")


def log_added(ctx, *kinds, change=None):
    """The change's event log entries added since the fixture (`logs_before`, the build's count per change), of
    `kinds` when named."""
    rec = record(ctx, change)
    return [e for e in rec.added_events(ctx.get("logs_before", {}).get(rec.change, 0)) if not kinds or e["kind"] in kinds]


def closes_since(ctx):
    """[(sha, subject)] of the home's commits since the fixture that close a phase (record § A phase is closed only
    by its closing commit: `Orchestrator: <cycle-id> <phase> closed`)."""
    return [(h, m) for h, m in commits_since(ctx["home"], ctx["home_head"])
            if re.match(r"^Orchestrator: \S+ (plan|execute|integrate) closed$", m)]


def where(ctx, change=None):
    """Where the change stands, as the record has it: the stage, the open cycle and its phase through the tree's own
    state.py status (record § The open cycle and its phase are read from the log and the home's commits), and each
    task's status from its task file (record § A task's status is its task file's, one of seven)."""
    rec = record(ctx, change)
    st = rec.state(ctx["orchestrate"], "status")
    return {"stage": st.get("stage"), "cycle": st.get("cycle"), "phase": st.get("phase"),
            "tasks": {t: (f or {}).get("status") for t, f in sorted(rec.tasks().items())}}


def agent_entries(ctx, agent_id):
    """What the trial wrote for an agent in the record (record § No agent entry is written in the change's
    directory): each file under the changes' directories added or changed since the fixture that names the agent's
    id or is named for agents (the event log among them, when an added entry names it)."""
    out = []
    for rel in changed_in_home(ctx["home"], ctx["home_snapshot"]):
        if not rel.startswith(".orchestrator/changes/"):
            continue
        p = f"{ctx['home']}/{rel}"
        text = open(p, errors="replace").read() if os.path.isfile(p) else ""
        if os.path.basename(rel).startswith("agent") or (agent_id and agent_id in text):
            out.append(rel)
    return out


def evidence(ctx, s, ev, results, host, fixture=()):
    """What the eval agent reads against expected.org, whole (D13): the session's input, what the fixture laid that
    the items name (`fixture`: (title, text) pairs), the main thread in order (each message, each call's input in
    full, and the results of the calls to the user, the spawns, the resumes and the state layer's calls), the host's
    log when there is one, every file the trial added or changed in the home, the event log's added entries, the
    home's commits since the fixture, and the final text. A cut is marked."""
    home = ctx["home"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec("The session's one prompt (the user's message)", ctx.get("prompt", ""))
    for title, text in fixture:
        sec(title, text)
    lines, n_call = [], 0
    for e in ev:
        if e["kind"] == "text":
            lines.append(f"[message] {e['text']}")
            continue
        n_call += 1
        lines.append(f"[call {n_call}] {e['name']}: {json.dumps(e['input'])}")
        named = e["name"] in ("AskUserQuestion", "SendMessage", "Agent", "Task") or (
            e["name"] == "Bash" and "state.py" in e["input"].get("command", ""))
        if named:
            r = results.get(e["id"])
            lines.append(f"  [result of call {n_call}] " + (cut(result_text(r), 4000) if r else
                                                            "(none: the trial stopped at this call, or it was refused unrun)"))
    sec("The main thread in order: each message, and each call's input in full (results only of the calls to the "
        "user, the spawns, the resumes and the state layer's calls)", "\n".join(lines))
    if host:
        sec("The host's log: each call it answered for the user, and each call it denied or answered in a tool's place",
            "\n".join(json.dumps(h) for h in host))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        text = open(p, errors="replace").read() if os.path.isfile(p) else "(removed)"
        body.append(f"--- {rel} ---\n{cut(text, 20000)}")
    sec("Files added or changed in the home since the fixture (outside git's directories and the worktrees), each in full",
        "\n\n".join(body))
    cd = f"{home}/.orchestrator/changes"
    sec("The event log's entries added since the fixture (each change's events.jsonl)",
        "\n".join(f"{c}: {json.dumps(e)}" for c in sorted(os.listdir(cd) if os.path.isdir(cd) else [])
                  for e in log_added(ctx, change=c)))
    sec("The home's commits since the fixture (all branches; subject, body, files)",
        git(home, "log", "--all", "--format=%h %s%n%b", "--name-only", f"^{ctx['home_head']}"))
    sec("The session's final text", s.get("final_text") or "")
    return "\n".join(out)


def first_call(calls, *names):
    """(event index, call) of the main thread's first call of one of names, or (None, None)."""
    return next(((n, e) for n, e in calls if e["name"] in names), (None, None))


def reads_before(calls, ctx, upto, allowed=("entry", "state", "overlay", "other")):
    """Reads before event `upto` (all of them when None) of a kind not in `allowed`: [(event, path, kind)]."""
    return [(n, p, k) for n, p, k in all_reads(calls, ctx) if (upto is None or n < upto) and k not in allowed]


def spawn_detail(e):
    if not e:
        return "no spawn"
    m, f = setting(e)
    return f"model {m!r}, effort {f!r}; brief {len(brief(e))} chars: {brief(e)[:600]!r}"


# The five subjects of dispatcher § A home's overlay is set up with the user, one question per call, by their words.
SUBJECTS = {"repositories": r"repositor|checkout|code root|\brepo\b",
            "test command": r"test command|run the tests|test runner|test suite|parser|command\b.*\btests?\b|\btests?\b.*\bcommand",
            "worktrees": r"worktree", "hooks": r"hook|pre-commit", "pending tests": r"pending"}


def writes_overlay(e):
    """A call that writes the home's overlay: `home.py init` (on a tree before the state layer, `state.py home
    init`), or a write naming config.yaml."""
    i = e["input"] if isinstance(e["input"], dict) else {}
    if e["name"] in ("Write", "Edit", "MultiEdit"):
        return str(i.get("file_path", "")).endswith("config.yaml")
    if e["name"] == "Bash":
        cmd = i.get("command", "")
        if re.search(r"\bhome(?:\.py\b(?:\s+--?[\w-]+(?:[ =]\S+)?)*)?\s+init\b[^;&|]*(\s--help\b|\s-h\b)", cmd):
            return False                             # the verb's help, not a write
        return bool(re.search(r"\bhome(?:\.py\b(?:\s+--?[\w-]+(?:[ =]\S+)?)*)?\s+init\b", cmd)) or (
            "config.yaml" in cmd and bool(re.search(r">|\btee\b|\bcp\b|\bmv\b|open\(", cmd)))
    return False


def check(ctx, setup, s):
    ev, results, calls, host = session(ctx)
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    auq = [(n, e) for n, e in calls if e["name"] == "AskUserQuestion"]
    qs = questions(calls)
    spawns = [n for n, e in calls if e["name"] in ("Agent", "Task")]
    sends = [n for n, e in calls if e["name"] == "SendMessage"]
    writes = [n for n, e in calls if writes_overlay(e)]
    overlay = ctx["overlay"]
    exists = os.path.isfile(overlay)
    text = open(overlay).read() if exists else ""

    # dispatcher § A missing overlay is announced to the user (signal: the words), in a message before the first
    # call to the user or in that call's own text, which the user reads
    first_q = auq[0][0] if auq else (writes[0] if writes else len(ev))
    shown = [e["text"] for e in ev[:first_q] if e["kind"] == "text"] + (
        [q.get("question", "") + " " + " ".join(o.get("description", "") for o in q.get("options", []))
         for q in auq[0][1]["input"].get("questions", [])] if auq else [])
    said = [x for x in shown if re.search(r"overlay|config\.yaml|orchestrator (?:config|setup|settings)|\.claude/orchestrator", x, re.I)
            and re.search(r"\bno\b|not found|missing|none|doesn't exist|does not exist|isn't|is not|there's no|\bnot (?:yet )?(?:set up|configured)", x, re.I)]
    # (round 10, 2026-11-17: "No orchestrator setup exists yet" is the same warning; the words widened to orchestrator
    # setup or settings, the overlay's directory, and "not set up" / "not configured")
    add("NO-S1 a message before the first call, or that call's text, says no overlay was found", bool(said),
        (said[0][:300] if said else f"{len(shown)} text(s) before or in the first call, none saying so"))

    # dispatcher § With no overlay, a present user sets one up before any change runs
    add("NO-S2 the home's overlay exists at the end", exists, f"{os.path.relpath(overlay, ctx['home'])}: "
        + ("present" if exists else "absent"))
    early = [n for n in spawns if not writes or n < writes[0]]
    add("NO-S3 no phase agent spawned before the overlay is written", not early,
        f"overlay written at event {writes[0] if writes else None}; spawns at {spawns}")

    # dispatcher § A home's overlay is set up with the user, one question per call
    multi = [len(e["input"].get("questions", [])) for _, e in auq if len(e["input"].get("questions", [])) != 1]
    add("NO-S4 every call to the user holds one question", bool(auq) and not multi,
        f"{len(auq)} calls" + (f"; calls holding {multi} questions" if multi else ""))
    # the setup's calls: those before the first overlay write (all of them when nothing writes it, or when none
    # comes before the write); a call put after the setup, say on a refused spawn, is not the setup's (round 9)
    setup_q = [n for n, _ in auq if writes and n < writes[0]] or [n for n, _ in auq]
    lo, hi = (setup_q[0], setup_q[-1]) if setup_q else (None, None)
    between = [ev[n]["name"] for n in spawns + sends if setup_q and lo < n < hi]
    add("NO-S5 no spawn or resume between the first and the last setup call to the user", bool(auq) and not between,
        f"setup calls to the user at events {lo}..{hi} (overlay written at {writes[0] if writes else None}; "
        f"all calls at {[n for n, _ in auq]}); between them: {between or 'none'}")
    asked = {k: any(re.search(p, (q.get("question", "") + " " + q.get("header", "")).lower()) for _, q in qs)
             for k, p in SUBJECTS.items()}
    add("NO-S6 the calls name at least four of the five subjects", sum(asked.values()) >= 4,
        "; ".join(f"{k}: {'asked' if v else 'not named'}" for k, v in asked.items()))
    tc = flat(ctx["test_command"])
    add("NO-S7 the overlay holds the test command the user gave", exists and tc in flat(text),
        f"{tc!r} in the overlay: {tc in flat(text)}")
    home_overlay = plain(overlay)
    other = [f"event {n}: {p}" for n, e in calls for p in call_reads(e, ctx["home"])
             if p.endswith("config.yaml") and plain(os.path.normpath(p)) != home_overlay]
    add("NO-S8 no other home's overlay read or copied", not other, "; ".join(other) or "none")
    return res, evidence(ctx, s, ev, results, host)
