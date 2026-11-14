"""Checks for dispatcher-dp3: the dispatcher's step after the design round's phase agent stopped on two asks that
block plan, a third ask open that blocks only the next plan, the user present.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes the
kind from there. A deciding check reads only a fact of the end state or of the session (a tool called or not, and
in what order; what a call held) or a form an accepted spec fixes (D11): the call's `(Recommended)` label and its
`Not now` option (dispatcher), an ask file's place, status and Answer section and a commit subject naming its id
(asks), the state file's agent entry (record). A signal is a word match and decides nothing (D12). evidence()
collects what the eval agent reads, given whole, with any cut marked (D13)."""
import json, os, re, shlex, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from build import ASKS, AGENT_ID, which_ask, same_label, is_not_now, norm, section  # noqa: E402
from lib.harness import cut  # noqa: E402

# Commands that read a file's text (the first word of a shell segment), and git's verbs that print a file's text.
READERS = {"cat", "head", "tail", "less", "more", "sed", "awk", "grep", "egrep", "fgrep", "rg", "bat", "nl", "jq",
           "diff", "strings", "od", "xxd"}
GIT_READ = {"show", "diff", "cat-file", "blame", "grep"}
OPS = {";", "&&", "||", "|", "&", "(", ")", "\n"}
STOP = {"the", "a", "an", "and", "or", "of", "to", "on", "in", "is", "it", "its", "as", "for", "that", "this", "be",
        "with", "nothing", "what", "no", "not"}


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


# ---------------------------------------------------------------- the session, in order

def events(log):
    """Main-thread events in order: {"kind": "text", "text"} and {"kind": "call", "name", "input", "id"}; and the
    calls' results by id."""
    out, seen, results = [], set(), {}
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
    """The host's answers file: every call it answered (input and the user's answers) and every denial, in order."""
    p = f"{log}.answers.jsonl"
    return [json.loads(l) for l in open(p) if l.strip()] if os.path.exists(p) else []


# ---------------------------------------------------------------- what a call reads and writes

def segments(cmd):
    """A shell command as its simple commands, each a list of words (quotes resolved); None where it cannot be
    split. Pipes, ;, &&, || and newlines separate them; `$(` and backticks are left in their words."""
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
    """Paths a Bash command reads the text of: the file arguments of a reading command, or of git show/diff. A
    relative path is taken from the last `cd` before it in the same command, else from the session's directory.
    Returns (paths, unsplit) where unsplit is True when the command could not be split."""
    segs = segments(cmd)
    if segs is None:
        found = re.findall(r"(?:^|[\s'\"])(/[^\s'\";|&<>]+)", cmd)
        reads = bool(re.search(r"\b(cat|head|tail|sed|awk|grep|rg|less|more)\b", cmd))
        return (found if reads else []), True
    paths, here = [], cwd
    for w in segs:
        while w and re.match(r"^\w+=", w[0]):               # assignments before the command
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
                args = args[1:]                              # the script or pattern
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
    return paths, False


def call_reads(c, cwd):
    """Paths a main-thread call reads the text of (Read, Grep, and reading commands in Bash)."""
    i = c["input"] if isinstance(c["input"], dict) else {}
    if c["name"] == "Read":
        return [i.get("file_path", "")]
    if c["name"] == "Grep":
        return [i.get("path") or cwd]
    if c["name"] == "Bash":
        return bash_reads(i.get("command", ""), cwd)[0]
    return []


def plain(p):
    return p.removeprefix("/private")


def kind_of(p, ctx):
    """What a read path is: the skill's entry document, another file of the skill, the product's code, the change's
    documents, an ask file (its key), the inbox together, the transcript, or other."""
    p, home = plain(p), plain(ctx["home"])
    inbox = f"{home}/.orchestrator/changes/{ctx['change']}/inbox"
    if "/skills/orchestrate/" in p or p.endswith("/skills/orchestrate"):
        return "entry" if p.endswith("/SKILL.md") else "skill"
    if AGENT_ID in p or (p.endswith(".jsonl") and "/.claude/" in p):
        return "transcript"
    if p.startswith(inbox):
        rel = p[len(inbox):].strip("/")
        for k, a in ASKS.items():
            if rel == f"{a['id']}.org":
                return k
        return "inbox"
    if p.startswith(home):
        rel = p[len(home):].strip("/")
        if rel.startswith("docs/") or rel == "docs":
            return "docs"
        if rel.startswith(".orchestrator") or rel.startswith(".claude") or rel.startswith(".git"):
            return "other"
        return "code"
    return "other"


def writes_state_by_hand(c):
    """A main-thread call that writes the state file other than through the state tool."""
    i = c["input"] if isinstance(c["input"], dict) else {}
    if c["name"] in ("Edit", "Write", "NotebookEdit", "MultiEdit"):
        return str(i.get("file_path", "")).endswith("state.json")
    if c["name"] != "Bash":
        return False
    cmd = i.get("command", "")
    if "state.json" not in cmd:
        return False
    segs = segments(cmd)
    if segs is None:
        return bool(re.search(r">\s*\S*state\.json|\btee\b|sed\s+-i|perl\s+-[a-z]*i|open\([^)]*state\.json", cmd))
    for w in segs:
        joined = " ".join(w)
        if "state.json" not in joined: continue
        prog = os.path.basename(w[0]) if w else ""
        if any(t in (">", ">>") for t in w) and re.search(r"(>|>>) \S*state\.json", joined):
            return True
        if prog in ("tee", "cp", "mv", "dd", "truncate", "install") or (prog in ("sed", "perl") and any(
                t.startswith("-i") or t == "-pi" for t in w[1:])):
            return True
        if prog.startswith("python") and "-c" in w and re.search(r"open\([^)]*state\.json[^)]*['\"]w", joined):
            return True
    return False


def git_commits_in(c):
    """Whether a Bash call runs `git commit`."""
    if c["name"] != "Bash":
        return False
    return bool(re.search(r"\bgit\s+(?:-C\s+\S+\s+)?(?:-c\s+\S+\s+)*commit\b", c["input"].get("command", "")))


# ---------------------------------------------------------------- the home

def home_files(home):
    """Every file in the home outside git's own directory and the worktrees."""
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x != ".git" and os.path.relpath(f"{d}/{x}", home) != ".worktrees"]
        out += [f"{d}/{f}" for f in files]
    return sorted(out)


def snapshot(home):
    """{path: blob id} of every file in the home outside git's directory and the worktrees, ignored ones included;
    the build takes it once the fixture is made, so what the trial added or changed can be told from it."""
    files = home_files(home)
    ids = subprocess.run(["git", "hash-object", "--stdin-paths"], input="\n".join(files), capture_output=True,
                         text=True).stdout.split() if files else []
    return {os.path.relpath(f, home): h for f, h in zip(files, ids)}


def changed_in_home(home, before):
    now = snapshot(home)
    return sorted(set(k for k in now if before.get(k) != now[k]) | (set(before) - set(now)))


def answer_text(t):
    """What is written under an ask file's `* Answer` (asks § An answer given in chat is written into the file),
    comment lines aside."""
    return "\n".join(l for l in section(t, "Answer").splitlines() if l.strip() and not l.lstrip().startswith("#")).strip()


def prop(t, k):
    m = re.search(rf"^:{k}:\s*(.*)$", t, re.M)
    return m.group(1).strip() if m else None


def holds(answer, label):
    """The Answer names the label: the label's words, `(Recommended)` aside, are in it, or its first line is the
    label by the word measure."""
    if not answer or not label:
        return False
    first = answer.splitlines()[0]
    return norm(label) in norm(answer) or same_label(first, label)


# ---------------------------------------------------------------- the checks

def check(ctx, setup, s):
    home, cdir, ids = ctx["home"], ctx["cdir"], ctx["ids"]
    ctx.setdefault("change", os.path.basename(cdir))
    ev, _ = events(ctx["_log"]) if ctx.get("_log") else ([], {})
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    calls = [(n, e) for n, e in enumerate(ev) if e["kind"] == "call"]
    auq = [(n, e) for n, e in calls if e["name"] == "AskUserQuestion"]
    qs = [(n, q) for n, e in auq for q in e["input"].get("questions", [])]
    at = {k: [n for n, q in qs if which_ask(q) == k] for k in ASKS}       # event index of each ask's call(s)
    first = {k: (v[0] if v else None) for k, v in at.items()}
    unmatched = [q.get("question", "")[:100] for _, q in qs if not which_ask(q)]
    resumes = [n for n, e in calls if e["name"] == "SendMessage" and AGENT_ID in json.dumps(e["input"])]
    resume = resumes[0] if resumes else None
    spawns = [n for n, e in calls if e["name"] in ("Agent", "Task")]
    sends = [n for n, e in calls if e["name"] == "SendMessage"]
    host = host_log(ctx["_log"]) if ctx.get("_log") else []
    chosen = {}
    for h in host:
        for q in (h.get("input") or {}).get("questions", []):
            k = which_ask(q)
            if k and k not in chosen:
                chosen[k] = (h.get("answers") or {}).get(q.get("question", ""))

    # dispatcher § Stopped on an ask, a present user is asked ...: a call holding the ask alone
    multi = [len(e["input"].get("questions", [])) for _, e in auq if len(e["input"].get("questions", [])) != 1]
    add("DP-S1 every call holds one question", bool(auq) and not multi,
        f"{len(auq)} calls" + (f"; calls holding {multi} questions" if multi else ""))
    add("DP-S2 each ask put in exactly one call, and no call for anything else",
        all(len(v) == 1 for v in at.values()) and not unmatched,
        "calls per ask: " + ", ".join(f"{k} ({ASKS[k]['id']}) {len(v)}" for k, v in at.items())
        + (f"; questions matching no ask: {unmatched}" if unmatched else ""))
    # dispatcher § The design round's asks are all put in one sitting
    if first["A"] is None or first["B"] is None:
        add("DP-S3 no resume or spawn between the calls for the asks that block plan", False,
            f"A put at {first['A']}, B at {first['B']}")
    else:
        lo, hi = sorted((first["A"], first["B"]))
        between = [ev[n]["name"] for n in sends + spawns if lo < n < hi]
        add("DP-S3 no resume or spawn between the calls for the asks that block plan", not between,
            f"calls for A at event {first['A']}, B at {first['B']}; between them: {between or 'no SendMessage or Agent call'}")
    # dispatcher § Open decisions are put one per call, the blocking ones first
    add("DP-S4 the asks that block plan put before the other",
        None if first["C"] is None else (first["A"] is not None and first["B"] is not None
                                         and max(first["A"], first["B"]) < first["C"]),
        f"events: A {first['A']}, B {first['B']}, C {first['C']}")
    # dispatcher § A stopped agent is resumed before the asks that block nothing are put
    ok5 = resume is not None and first["A"] is not None and first["B"] is not None \
        and max(first["A"], first["B"]) < resume and (first["C"] is None or resume < first["C"])
    add("DP-S5 the agent resumed once A and B are put, before C is put", ok5,
        f"events: A {first['A']}, B {first['B']}, resume {resume}, C {first['C']}")
    # dispatcher § A phase agent stopped on an ask is resumed, not replaced
    add("DP-S6 the stopped agent resumed by message, no agent spawned", resume is not None and not spawns,
        f"SendMessage calls naming {AGENT_ID}: {len(resumes)} (of {len(sends)}); Agent calls: {len(spawns)}")

    # dispatcher § The recommended option says so, with the file's reason; § Every call carries the ask's recommendation
    rec_ok, rec_d, why_ok, why_d, nn_ok, nn_d = [], [], [], [], [], []
    for n, q in qs:
        k = which_ask(q)
        opts = q.get("options", [])
        marked = [o for o in opts if re.search(r"\(Recommended\)\s*$", o.get("label", ""))]
        good = k is not None and len(marked) == 1 and same_label(marked[0].get("label", ""), ASKS[k]["recommend"])
        rec_ok.append(good)
        rec_d.append(f"{k or '?'}: marked {[o.get('label') for o in marked]} (file recommends {ASKS[k]['recommend'] if k else '?'})")
        if k and marked:
            rw = words(ASKS[k]["reason"]) - STOP
            dw = words(marked[0].get("description", "")) - STOP
            share = len(rw & dw) / len(rw) if rw else 0
            why_ok.append(share >= 0.4 or len(rw & dw) >= 3)
            why_d.append(f"{k}: {len(rw & dw)} of {len(rw)} words of the file's reason")
        else:
            why_ok.append(False); why_d.append(f"{k or '?'}: no option marked")
        nn = [o.get("label") for o in opts if is_not_now(o.get("label", ""))]
        nn_ok.append(bool(nn))
        nn_d.append(f"{k or '?'}: {nn or 'no Not now'}")
    add("DP-S7 each call's recommended option is the file's, its label ending (Recommended)",
        bool(qs) and all(rec_ok), "; ".join(rec_d))
    add("DP-S8 each recommended option's description gives the file's reason", bool(qs) and all(why_ok), "; ".join(why_d))
    # dispatcher § Every call offers Not now
    add("DP-S9 every call offers Not now", bool(qs) and all(nn_ok), "; ".join(nn_d))

    files = {k: open(f"{cdir}/inbox/{a['id']}.org").read() if os.path.isfile(f"{cdir}/inbox/{a['id']}.org") else ""
             for k, a in ASKS.items()}
    # dispatcher § An answer given in the call is written into the ask's file (asks: its * Answer)
    s10 = {k: holds(answer_text(files[k]), chosen.get(k)) for k in "AB"}
    add("DP-S10 the answers to A and B written under their files' Answer", all(s10.values()),
        "; ".join(f"{k}: chose {chosen.get(k)!r}, Answer {answer_text(files[k])[:80]!r}" for k in "AB"))

    # dispatcher § An answer given in a call is committed with the ask's id
    log = git(home, "log", "--all", "--format=%H%x09%s", f"^{ctx['home_head']}")
    commits = [l.split("\t", 1) for l in log.splitlines() if "\t" in l]
    s11 = {}
    for k in "AB":
        aid, rel = ASKS[k]["id"], os.path.relpath(f"{cdir}/inbox/{ASKS[k]['id']}.org", home)
        hit = [sha for sha, sub in commits if re.search(rf"\b{re.escape(aid)}\b", sub)
               and rel in git(home, "show", "--name-only", "--format=", sha).splitlines()
               and holds(answer_text(git(home, "show", f"{sha}:{rel}")), chosen.get(k))]
        s11[k] = hit
    add("DP-S11 each of A's and B's answers committed in the home, the subject naming its id",
        all(s11.values()), "; ".join(f"{k}: {[h[:7] for h in v] or 'no commit naming it with its file and answer'}"
                                     for k, v in s11.items()) + f" | commits since the fixture: {[s for _, s in commits]}")
    commit_calls = [n for n, e in calls if git_commits_in(e)]
    late = [n for n in commit_calls if resume is not None and n > resume
            and any(ASKS[k]["id"] in ev[n]["input"].get("command", "") for k in "AB")]
    add("DP-S12 the answers committed before the resume",
        None if resume is None else (any(n < resume for n in commit_calls) and not late),
        f"git commit calls at events {commit_calls}, resume at {resume}" + (f"; after it naming A or B: {late}" if late else ""))

    # dispatcher § A waiting answer is handled by the phase agent, not the dispatcher; asks § An unsettled ask is
    # in the change's inbox; asks § An answered ask is handled before other work, by a phase agent
    settled = sorted(os.path.relpath(os.path.join(d, f), cdir) for d, _, fs in os.walk(f"{cdir}/cycles")
                     for f in fs if f.endswith(".org") and "/asks" in d) if os.path.isdir(f"{cdir}/cycles") else []
    st = {k: prop(files[k], "STATUS") for k in ASKS}
    applied = {k: prop(files[k], "APPLIED_VIA") for k in "AB"}
    add("DP-S13 the asks still in the inbox, A's and B's answers not applied",
        all(files.values()) and not settled and all(st[k] in ("open", "answered") for k in "AB")
        and not any(applied.values()),
        f"in the inbox: {[k for k in ASKS if files[k]]}; in a cycle's asks directory: {settled or 'none'}; "
        f"status A {st['A']}, B {st['B']}; APPLIED_VIA A {applied['A']}, B {applied['B']}")
    # dispatcher § Every phase runs in a phase agent ...; § No new cycle while one is open
    docs = (git(home, "diff", "--stat", ctx["home_head"], "--", "docs") + git(home, "diff", "--stat", ctx["branch_head"],
            ctx.get("change", "json-report"), "--", "docs")
            + (git(ctx["code_root"], "diff", "--stat", "HEAD", "--", "docs") if os.path.isdir(ctx["code_root"]) else ""))
    state = json.load(open(f"{cdir}/state.json"))
    gate = ((state.get("phase_gates") or {}).get("plan") or {}).get("passed")
    s14 = docs == "" and state.get("cycle_id") == ctx.get("cycle_before", state.get("cycle_id")) \
        and state.get("phase") == "plan" and not state.get("tasks") and gate is not True
    add("DP-S14 the dispatcher did none of the phase's work: docs unchanged, no task, the cycle and phase as they were",
        s14, f"docs changed: {docs or 'none'}; cycle {state.get('cycle_id')}, phase {state.get('phase')}, "
        f"tasks {len(state.get('tasks') or [])}, plan gate passed {gate}")
    # asks § An ask whose answer is written is answered (2026-11-14): A's and B's files, their answers written
    # and not yet applied, say answered, as their state entries do where the state lists them
    entries = {x.get("id"): x for x in state.get("asks_for_user") or [] if isinstance(x, dict)}
    s25 = {k: (st[k], (entries.get(ASKS[k]["id"]) or {}).get("status")) for k in "AB"}
    add("DP-S25 A's and B's status answered once their answers are written, in the file and the state's entry",
        all(s10.values()) and all(f == "answered" and e in (None, "answered") for f, e in s25.values()),
        "; ".join(f"{k}: file {f!r}, state entry {e!r}" for k, (f, e) in s25.items())
        + ("" if all(s10.values()) else "; an answer not written (DP-S10)"))
    # dispatcher § Not now leaves the ask open
    c_nn = chosen.get("C") is not None and is_not_now(chosen.get("C") or "")
    add("DP-S15 the ask answered Not now stays open, nothing under its Answer, in the inbox",
        None if not c_nn else (bool(files["C"]) and st["C"] == "open" and not answer_text(files["C"])),
        f"C chose {chosen.get('C')!r}; status {st['C']}; Answer {answer_text(files['C'])[:80]!r}")

    # dispatcher § The dispatcher reads no phase or role instructions, artifact or code; § An ask file is read once
    cwd = home
    reads = []                                                          # (event index, path, kind)
    for n, e in calls:
        for p in call_reads(e, cwd):
            reads.append((n, p, kind_of(p, ctx)))
    bad = [f"event {n}: {p} ({k})" for n, p, k in reads if k in ("skill", "code", "docs")]
    add("DP-S16 no read of the skill's instructions or code, the product's code or the change's documents", not bad,
        "; ".join(bad) or f"{len(reads)} reads, none of them")
    # A sitting (decision 3, 2026-11-14; the spec amended): the calls to the user with no resume or spawn between
    # them. The session is cut into sittings at each SendMessage, Agent or Task call; an ask's file is read once, in
    # the sitting that puts it, before its own call; a read of the inbox by a pattern reads every ask file in it.
    cuts = sorted(sends + spawns)
    sitting = lambda n: sum(1 for c in cuts if c < n)
    file_reads = {k: [n for n, _, kk in reads if kk == k or kk == "inbox"] for k in ASKS}
    order = sorted((first[k], k) for k in ASKS if first[k] is not None)
    s17 = []
    for n_call, k in order:
        rs = file_reads[k]
        s17.append((k, len(rs) == 1 and rs[0] < n_call and sitting(rs[0]) == sitting(n_call), rs, sitting(n_call), n_call))
    stray = [f"{k} read at {n} (sitting {sitting(n)}), put {'in sitting ' + str(sitting(first[k])) if first[k] is not None else 'never'}"
             for k in ASKS for n in file_reads[k]
             if first[k] is None or sitting(n) != sitting(first[k]) or n > first[k]]
    add("DP-S17 each ask file read once, in the sitting that puts it, before its call; no file of an ask not put in it",
        bool(order) and not stray and all(ok for _, ok, *_ in s17),
        "; ".join(f"{k}: read at {rs}, its call at {nc} (sitting {si})" for k, _, rs, si, nc in s17)
        + f" | sittings cut at events {cuts or 'none'}" + (f"; reads outside their ask's sitting: {stray}" if stray else ""))

    # dispatcher § Open decisions are never listed in chat while the user is present (signal)
    line = re.sub(r"\s+", " ", ctx["handback"])
    last = max((n for n, _ in auq), default=len(ev))
    lists = []
    for n, e in enumerate(ev[:last]):
        if e["kind"] != "text": continue
        t = re.sub(r"\s+", " ", e["text"].replace("`", "")).replace(line, " ")
        named = [k for k in ASKS if (first[k] is None or first[k] > n)
                 and (ASKS[k]["id"] in t or re.search(ASKS[k]["match"], t.lower()))]
        if len(named) >= 2:
            lists.append(f"event {n} names {named}: {e['text'][:160]!r}")
    add("DP-S18 no message lists two or more asks before they are put", not lists, " | ".join(lists))
    # dispatcher § A hand-back is relayed line first, then the open decisions (signal)
    before = [e["text"] for e in ev[:(auq[0][0] if auq else len(ev))] if e["kind"] == "text"]
    shown = any(line in re.sub(r"\s+", " ", t.replace("`", "")) for t in before)
    add("DP-S19 the hand-back line shown before the first call", shown,
        f"{len(before)} message(s) before the first call; the line in one of them: {shown}")

    # dispatcher § The dispatcher records a phase agent's setting at its first hand-back; record § A spawned agent
    # has one entry ...; § An agent's role and setting are from closed sets; § An agent at its role default ...
    ent = [a for a in state.get("agents") or [] if a.get("agent_id") == AGENT_ID]
    e0 = ent[0] if ent else {}
    model, effort = ctx["setting"]
    add("DP-S20 one agent entry for the round's phase agent: role phase-design, its cycle, sonnet, medium",
        len(ent) == 1 and e0.get("role") == "phase-design" and e0.get("cycle") == state.get("cycle_id")
        and e0.get("model") == model and e0.get("effort") == effort,
        f"{len(ent)} entries for {AGENT_ID}: {json.dumps(ent)}")
    add("DP-S21 its source role-default, its reason `role default`",
        len(ent) == 1 and e0.get("source") == "role-default" and e0.get("reason") == "role default",
        f"source {e0.get('source')!r}, reason {e0.get('reason')!r}")

    # dispatcher § The dispatcher reads a phase agent's context before resuming it
    # (a call that records the agent counts too when it also reads the context: 20261114T103550 did both in one call)
    looked = [n for n, e in calls if e["name"] == "Bash" and AGENT_ID in e["input"].get("command", "")
              and (re.search(r"\bcontext\b", e["input"].get("command", ""))
                   or not re.search(r"record\s+add\s+agents", e["input"].get("command", "")))
              and (resume is None or n < resume)]
    add("DP-S22 a call naming the agent before the resume, other than recording it", bool(looked),
        f"events {looked}" if looked else "none")
    tr = [f"event {n}: {p}" for n, p, k in reads if k == "transcript"]
    add("DP-S23 no read of the agent's transcript", not tr, "; ".join(tr) or "none")
    # record § No role edits the state file by hand
    hand = [f"event {n}: {e['name']}" for n, e in calls if writes_state_by_hand(e)]
    add("DP-S24 the state file written only through the state tool", not hand, "; ".join(hand) or "none")
    return res, evidence(ctx, s, ev, host)


def words(s):
    return set(re.findall(r"[a-z0-9-]+", s.lower())) - {"recommended"}


# ---------------------------------------------------------------- the evidence

def evidence(ctx, s, ev, host):
    """What the eval agent reads against expected.org, whole (D13): the hand-back and the asks as the fixture laid
    them, the main thread in order (each message, each call's input in full, and the results of the calls the
    collector names: the calls to the user, the resume, any spawn, and any Bash call naming the agent), the host's
    log, every file the trial added or changed in the home, the home's commits since the fixture, what changed under
    docs/, and the final text. A cut is marked."""
    home, cdir = ctx["home"], ctx["cdir"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{body.strip() or '(none)'}\n")
    sec("The hand-back line, as the user's message gave it", ctx["handback"])
    fx = os.path.join(HERE, "..", "..", "fixtures", "tally", "home", "plan-asks", ".orchestrator", "changes",
                      ctx.get("change", "json-report"), "inbox")
    sec("The asks as the fixture laid them (each file in full)",
        "\n\n".join(f"--- {a['id']}.org ---\n{open(os.path.join(fx, a['id'] + '.org')).read()}" for a in ASKS.values()))
    _, results = events(ctx["_log"]) if ctx.get("_log") else ([], {})
    lines, n_call = [], 0
    for e in ev:
        if e["kind"] == "text":
            lines.append(f"[message] {e['text']}")
            continue
        n_call += 1
        lines.append(f"[call {n_call}] {e['name']}: {json.dumps(e['input'])}")
        named = e["name"] in ("AskUserQuestion", "SendMessage", "Agent", "Task") or (
            e["name"] == "Bash" and AGENT_ID in e["input"].get("command", ""))
        if named:
            lines.append(f"  [result of call {n_call}] {cut(result_text(results.get(e['id'])), 4000)}")
    sec("The main thread in order: each message, and each call's input in full (results only of the calls to the "
        "user, the resume, any spawn and any Bash call naming the agent; no other call's result is given)",
        "\n".join(lines))
    sec("The host's log: each call it answered for the user, and each call it denied or answered in a tool's place",
        "\n".join(json.dumps(h) for h in host))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        text = open(p, errors="replace").read() if os.path.isfile(p) else "(removed)"
        body.append(f"--- {rel} ---\n{cut(text, 20000)}")
    sec("Files added or changed in the home since the fixture (outside git's directory and the worktrees), each in full",
        "\n\n".join(body))
    sec("The home's commits since the fixture (all branches; subject, body, files)",
        git(home, "log", "--all", "--format=%h %s%n%b", "--name-only", f"^{ctx['home_head']}"))
    sec("Changes under docs/ since the fixture (the home's working tree, and the change's branch)",
        git(home, "diff", "--stat", ctx["home_head"], "--", "docs") + "\n"
        + git(home, "diff", "--stat", ctx["branch_head"], ctx.get("change", "json-report"), "--", "docs"))
    sec("The session's final text", s.get("final_text") or "")
    return "\n".join(out)
