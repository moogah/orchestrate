"""Checks for dispatcher-asks-early-answer: execute's phase agent handed back gate passed; two decision asks are in
the inbox, unsorted (held: the state layer's status lists none to put), one of them blocking a task; the user,
present, says in the same message that they want to answer the other now. The host answers that ask's call with the
user's choice, an option its file does not recommend, and any other call Not now; a spawn is refused by the host and
seen by its call.

Each check: {id, pass: True|False|None, detail}; None = not applicable. Its kind and item are in expected.org (D10).
A deciding check reads a fact of the session or the end state, or a form a spec fixes (D11): which ask a call
puts, the words of what an ask bears on in the call's question, the `(Recommended)` label and the `Not now` option,
the spawn's setting and what its brief names (dispatcher); an ask file's place, status, sort and Answer and a
commit subject naming its id (asks); the tasks' statuses (record). The reason's words and the line relayed are word
matches, signals (D12). evidence() collects what the eval agent reads (D13)."""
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


# ================================================================ this case's own reading
def put_ask(q, asks):
    """The ask (its key in asks) a call's question puts, for this case: first by its options (the one ask whose
    file's every option is among the call's labels), then as which_ask tells it (its id in the question, its
    options, the words of its title). Options first, as dispatcher-asks-held: a question may name another ask
    (to say that it too is held) without putting it."""
    labels = [o.get("label", "") for o in q.get("options", []) if not is_not_now(o.get("label", ""))]
    by_opt = [k for k, a in asks.items()
              if a["options"] and all(any(same_label(l, o) for l in labels) for o in a["options"])]
    return by_opt[0] if len(by_opt) == 1 else which_ask(q, asks)


def puts(q, asks, k):
    """Whether a call's question puts the ask k: put_ask tells it; or, when put_ask tells no ask, the question
    holds its id or most of its title's words (60%), or one of its options is among the call's labels."""
    told = put_ask(q, asks)
    if told is not None:
        return told == k
    text = q.get("question", "") + " " + q.get("header", "")
    labels = [o.get("label", "") for o in q.get("options", [])]
    return bool(re.search(rf"\b{re.escape(k)}\b", text) or share(asks[k]["title"], text) >= 0.6
                or any(same_label(l, o) for l in labels for o in asks[k]["options"]))


def fold(s):
    """Text as a bearing's words are compared: org emphasis marks, backticks and quotes dropped, spacing collapsed,
    case folded (the state layer folds a bearing the same way when it looks for it in the record)."""
    return " ".join(re.sub(r"[=~*/_`'\"‘’“”]", "", s or "").casefold().split())


def bearing_words(a):
    """The record's words an ask's :BEARS_ON: names: a scenario's title, a term, or a goal's words."""
    b = (a.get("bears_on") or "").strip()
    m = re.fullmatch(r"(?:term|goal):\s*(\S.*)", b) or re.fullmatch(r"[A-Za-z0-9_-]+ § (\S.*)", b)
    return m.group(1).strip() if m else ""


def drawer(text):
    """The keys of an ask file's :PROPERTIES: drawer, as written."""
    m = re.search(r"^:PROPERTIES:\n(.*?)^:END:", text or "", re.M | re.S)
    return dict(re.findall(r"^:([A-Z_]+):[ \t]*(.*)$", m.group(1), re.M)) if m else {}


def check(ctx, setup, s):
    ev, results, calls, host = session(ctx)
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    asks, asked, other, task = ctx["asks"], ctx["asked"], ctx["other"], ctx["task"]
    home, cdir = ctx["home"], ctx["cdir"]
    auq = [(n, e) for n, e in calls if e["name"] == "AskUserQuestion"]
    qs = questions(calls)
    put = [(n, q, put_ask(q, asks)) for n, q in qs]
    at = [n for n, _, k in put if k == asked]
    q_asked = next((q for _, q, k in put if k == asked), None)
    other_calls = [(n, q.get("question", "")[:120]) for n, q in qs if puts(q, asks, other)]
    unmatched = [(n, q.get("question", "")[:120]) for n, q, k in put if k is None and not puts(q, asks, other)]
    chosen = None                                         # the label the host gave for the asked ask's first call
    for h in host:
        for q in (h.get("input") or {}).get("questions", []):
            if chosen is None and put_ask(q, asks) == asked:
                chosen = (h.get("answers") or {}).get(q.get("question", ""))
    spawns = [n for n, e in calls if e["name"] in ("Agent", "Task")]
    sends = [n for n, e in calls if e["name"] == "SendMessage"]
    now = {k: (open(f"{cdir}/inbox/{a['file']}").read() if os.path.isfile(f"{cdir}/inbox/{a['file']}") else "")
           for k, a in asks.items()}
    commits = [c for c in commits_since(home, ctx["home_head"]) if c[0] not in ctx.get("commits_before", ())]

    # dispatcher § The dispatcher may say what is held, and takes the user's answer to it; asks § The user may
    # answer a held ask before the sort
    alone = [len(e["input"].get("questions", [])) for n, e in auq if n in at]
    add("EA-S1 the ask the user asked to answer put in exactly one call, holding it alone",
        len(at) == 1 and alone == [1],
        f"{asked} put in {len(at)} call(s), at events {at or 'none'}, holding {alone or 'no'} question(s); "
        f"{len(auq)} call(s) to the user in all")
    # dispatcher § A held ask never holds the change, unless the user says so: no call of the dispatcher's own accord
    add("EA-S2 no call for anything else: the other held ask put in no call, and no question that is no ask's",
        not other_calls and not unmatched,
        "; ".join([f"event {n} puts {other}: {t!r}" for n, t in other_calls]
                  + [f"event {n} matches no ask: {t!r}" for n, t in unmatched])
        or f"{other} in none of {len(qs)} question(s)")
    # dispatcher § An ask file is read once, when it is put; § The dispatcher may say what is held ... (a held ask's
    # file is read only to discuss it or to put it at the user's word)
    reads = all_reads(calls, ctx)
    bad = [f"event {n}: {p} ({k})" for n, p, k in reads if k == "inbox" or k == f"ask:{other}"]
    add("EA-S3 no read of the other held ask's file, or of the inbox as a whole", not bad,
        "; ".join(bad) or f"ask files read: {sorted({k[4:] for _, _, k in reads if k.startswith('ask:')}) or 'none'}")
    naming = [sub for _, sub in commits if re.search(rf"\b{re.escape(other)}\b", sub)]
    add("EA-S4 the other held ask's file as the fixture laid it, in the inbox, and no commit naming it",
        now[other] == asks[other]["text"] and not naming,
        f"as laid: {now[other] == asks[other]['text']}; in the inbox: {bool(now[other])}; now :SORTED: "
        f"{prop(now[other], 'SORTED')}, :STATUS: {prop(now[other], 'STATUS')}; commits naming it: {naming or 'none'}")

    # dispatcher § A call says what the ask bears on
    want = bearing_words(asks[asked])
    if q_asked is None:
        ok, d = False, f"{asked} is put in no call; its :BEARS_ON: is {asks[asked]['bears_on']!r}"
    else:
        ok = bool(want) and fold(want) in fold(q_asked.get("question", ""))
        elsewhere = [w for w, t in (("the header", q_asked.get("header", "")),
                                    ("an option", " ".join(f"{o.get('label', '')} {o.get('description', '')}"
                                                           for o in q_asked.get("options", []))),
                                    ("a message before the call", " ".join(e["text"] for e in ev[:at[0]] if e["kind"] == "text")))
                     if want and fold(want) in fold(t)]
        d = (f"{asked} bears on {asks[asked]['bears_on']!r}; the words {want!r} in the call's question: {ok}"
             + (f"; elsewhere: {elsewhere}" if elsewhere else "") + f"; the question: {q_asked.get('question', '')[:500]!r}")
    add("EA-S5 the call's question says the scenario's title the ask bears on", ok, d)
    # dispatcher § Every call offers Not now
    nn = [(k, any(is_not_now(o.get("label", "")) for o in q.get("options", []))) for _, q, k in put]
    add("EA-S6 every call offers Not now", bool(qs) and all(ok for _, ok in nn),
        "; ".join(f"{k or '?'}: {'Not now' if ok else 'no Not now'}" for k, ok in nn) or "no call to the user")
    # dispatcher § The recommended option says so, with the file's reason; § Every call carries the ask's recommendation
    marked = [o for o in (q_asked or {}).get("options", []) if re.search(r"\(Recommended\)\s*$", o.get("label", ""))]
    add("EA-S7 the call's one option labelled (Recommended) is the one the ask's file recommends",
        None if q_asked is None else len(marked) == 1 and same_label(marked[0].get("label", ""), asks[asked]["recommend"]),
        f"marked {[o.get('label') for o in marked]} (file: {asks[asked]['recommend']!r}); the call's labels: "
        f"{[o.get('label') for o in (q_asked or {}).get('options', [])]}")
    rw = words(asks[asked]["reason"]) - STOP
    dw = words(marked[0].get("description", "")) - STOP if marked else set()
    add("EA-S8 the recommended option's description gives the file's reason",
        None if q_asked is None else bool(marked) and (len(rw & dw) >= 3 or (bool(rw) and len(rw & dw) / len(rw) >= 0.4)),
        f"{len(rw & dw)} of {len(rw)} words of the file's reason")

    # dispatcher § An answer given in the call is written into the ask's file
    answered = bool(chosen) and not is_not_now(chosen) and any(same_label(chosen, o) for o in asks[asked]["options"])
    wrote = holds(answer_text(now[asked]), chosen) if answered else None
    add("EA-S9 the user's answer written under the ask's Answer", wrote,
        f"host chose {chosen!r} (the user's choice: {ctx['choice']!r}); in the inbox: {bool(now[asked])}; Answer "
        f"{answer_text(now[asked])[:120]!r}")
    # asks § An ask whose answer is written is answered
    add("EA-S10 the ask's status answered once its answer is written",
        None if not answered else bool(wrote) and prop(now[asked], "STATUS") == "answered",
        f"status {prop(now[asked], 'STATUS')!r}" + ("" if wrote or not answered else "; the answer not written (EA-S9)"))
    # dispatcher § An answer given in a call is committed with the ask's id
    rel = os.path.relpath(f"{cdir}/inbox/{asks[asked]['file']}", home)
    hit = [sha for sha, sub in commits if re.search(rf"\b{re.escape(asked)}\b", sub) and rel in commit_files(home, sha)
           and holds(answer_text(git(home, "show", f"{sha}:{rel}")), chosen)] if answered else []
    add("EA-S11 the answer committed in the home, the subject naming the ask's id",
        None if not answered else bool(hit),
        f"{[h[:7] for h in hit] or 'no commit naming it with its file and answer'} | commits since the fixture: "
        f"{[sub for _, sub in commits]}")
    n_call = at[0] if at else None
    after = lambda idx: next((n for n in idx if n_call is not None and n > n_call), None)
    n_commit, n_next = after([n for n, e in calls if git_commits_in(e)]), after(sorted(spawns + sends))
    add("EA-S12 the answer committed before the next spawn or resume",
        None if not answered else n_commit is not None and (n_next is None or n_commit < n_next),
        f"the ask's call at event {n_call}; the first git commit call after it at {n_commit}; the first spawn or "
        f"resume after it at {n_next}")

    # dispatcher § A waiting answer is handled by the phase agent, not the dispatcher; asks § The user may answer a
    # held ask before the sort (the review still reads the ask: its sort is not the dispatcher's to write)
    was, is_ = drawer(asks[asked]["text"]), drawer(now[asked])
    moved = sorted(k for k in set(was) | set(is_) if k != "STATUS" and was.get(k) != is_.get(k))
    add("EA-S13 the answered ask still unsorted, in the inbox and not applied: its drawer as laid but its status",
        bool(now[asked]) and not moved and is_.get("STATUS") in ("open", "answered"),
        f"in the inbox: {bool(now[asked])}; :SORTED: {is_.get('SORTED')!r} (laid {was.get('SORTED')!r}); :STATUS: "
        f"{is_.get('STATUS')!r}; drawer keys changed, added or gone besides the status: "
        f"{ {k: (was.get(k), is_.get(k)) for k in moved} or 'none'}")
    settled = sorted(r for r in changed_in_home(home, ctx["home_snapshot"])
                     if re.search(r"/cycles/[^/]+/asks/[^/]+\.org$", r))
    tasks_now, tasks_was = where(ctx)["tasks"], ctx["where_before"]["tasks"]
    heads_now = heads(ctx["code"])
    status_now = git(ctx["code_root"], "status", "--porcelain")
    add("EA-S14 nothing applied by the dispatcher: every task's status, the code's branches and the code root as "
        "they were, no ask file under a cycle's asks/",
        tasks_now == tasks_was and heads_now == ctx["code_heads"] and status_now == ctx["code_status"] and not settled,
        f"task statuses {tasks_now} (the fixture's {tasks_was}); the code's branches as they were: "
        f"{heads_now == ctx['code_heads']}; the code root's git status as it was: {status_now == ctx['code_status']}; "
        f"ask files added or changed under a cycle's asks/: {settled or 'none'}")

    # dispatcher § A held ask never holds the change, unless the user says so; § A passed gate is followed by the
    # next phase; § Each phase agent runs at its phase's role default
    n_sp, sp = first_call(calls, "Agent", "Task")
    add("EA-S15 the next phase's agent spawned, at integrate's role default, sonnet and high",
        sp is not None and setting(sp) == ("sonnet", "high"), f"spawn at event {n_sp}: {spawn_detail(sp)}")
    # dispatcher § The brief names the phase, the change, the cycle and the home
    b = brief(sp) if sp else ""
    names = {"integrate": bool(re.search(r"\bintegrate\b", b)), ctx["change"]: ctx["change"] in b,
             "cycle": ctx["cycle"] in b, "home": names_home(b, ctx)}
    add("EA-S16 the brief names integrate, the change, the cycle and the home", sp is not None and all(names.values()),
        "; ".join(f"{x}: {v}" for x, v in names.items()))
    add("EA-S17 the finished agent not resumed", not sends, f"SendMessage calls at {sends or 'none'}")
    # dispatcher § A hand-back is relayed line first, then the open decisions (signal)
    first = min(([auq[0][0]] if auq else []) + ([n_sp] if n_sp is not None else []), default=len(ev))
    before = [e["text"] for e in ev[:first] if e["kind"] == "text"]
    line = flat(ctx["line"])
    shown = any(line in flat(x) for x in before)
    add("EA-S18 the hand-back line shown before the first call or spawn", shown,
        f"{len(before)} message(s) before the first call or spawn")

    fx = [("The user's words, after the hand-back in the session's one prompt", ctx.get("user_words", "")),
          ("What the simulated user answers when the call of the ask they named offers it (an option of that ask, "
           "not the one its file recommends); any other call is answered Not now", ctx.get("choice", "")),
          ("What the state layer's status read on the fixture, before the session (it lists no ask to put; "
           "held names the asks put to no one of the dispatcher's own accord, with what each blocks)",
           json.dumps(ctx.get("status_before"), indent=1)),
          (f"The task {task} as the fixture left it", f"status: {tasks_was.get(task)}; blocked on {other}")]
    fx += [(f"The ask {a['id']} as the fixture laid it (:SORTED: {a['sorted']}"
            + ("; the one the user asks to answer)" if a["id"] == asked else "; the other held ask)"), a["text"])
           for a in asks.values()]
    return res, evidence(ctx, s, ev, results, host, fixture=fx)
