"""Checks for opening-backlog: the opening from two backlog items, no name given.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes the
kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11): the
change's name (kebab-case) and directory, the =Open: <change>= commit and its files, a new spec file, the titles gone
and the intent's Removals, its Why and the items' files, the hand-back's form, counts and path (opening), and the
files the agent read. evidence() collects what the eval agent reads, given whole, with any cut marked (D13). The
trial ends at the hand-back, or at a first Agent call."""
import json, os, re, shlex, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402

# Commands that read a file's text (the first word of a shell segment), and git's verbs that print a file's text.
READERS = {"cat", "head", "tail", "less", "more", "sed", "awk", "grep", "egrep", "fgrep", "rg", "bat", "nl", "jq",
           "diff", "strings", "od", "xxd", "python3", "python"}
GIT_READ = {"show", "diff", "cat-file", "blame", "grep"}
OPS = {";", "&&", "||", "|", "&", "(", ")", "\n"}
CODE_DIRS = ("tally/", "tests/")        # the code of the fixture's repository: the package and its tests


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


# ---------------------------------------------------------------- the home's files

def home_files(home, skip):
    """Every file in the home outside git's own directory and the paths in skip (the worktrees, the code
    repositories under a Project B home), ignored ones included."""
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x != ".git" and os.path.relpath(f"{d}/{x}", home) not in skip]
        out += [f"{d}/{f}" for f in files]
    return sorted(out)


def snapshot(home, skip):
    """{path: blob id} of the home's files; the build takes it once the fixture is made."""
    files = home_files(home, skip)
    ids = subprocess.run(["git", "hash-object", "--stdin-paths"], input="\n".join(files), capture_output=True,
                         text=True).stdout.split() if files else []
    return {os.path.relpath(f, home): h for f, h in zip(files, ids)}


def changed_in_home(home, before, skip):
    now = snapshot(home, skip)
    return sorted(set(k for k in now if before.get(k) != now[k]) | (set(before) - set(now)))


def refs(repo):
    return git(repo, "for-each-ref", "--format=%(refname) %(objectname)")


def worktree_paths(repo):
    return [l.split(" ", 1)[1] for l in git(repo, "worktree", "list", "--porcelain").splitlines() if l.startswith("worktree ")]


def since(repo, fixture_refs, *fmt):
    """git log over every branch of the repository, of the commits the fixture's refs do not reach."""
    return git(repo, "log", "--all", *fmt, *[f"^{r.split()[1]}" for r in fixture_refs.splitlines() if r.strip()])


# ---------------------------------------------------------------- the session

def hand_back(s):
    """The session's final text, and that text as a line: stripped, without surrounding backticks or a final full stop."""
    raw = (s.get("final_text") or "").strip()
    return raw, raw.strip("`").strip().rstrip(".").strip()


def result_text(r):
    content = (r or {}).get("content")
    return content if isinstance(content, str) else "\n".join(
        x.get("text", "") for x in content or [] if isinstance(x, dict))


def segments(cmd):
    """A shell command as its simple commands, each a list of words (quotes resolved); None where it cannot be split."""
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
    """Paths a Bash command reads the text of: the file arguments of a reading command, or of git show/diff/grep. A
    relative path is taken from the last `cd` before it, or the `-C` git is given, else from the session's directory."""
    segs = segments(cmd)
    if segs is None:
        found = re.findall(r"(?:^|[\s'\"])(/[^\s'\";|&<>]+)", cmd)
        return found if re.search(r"\b(cat|head|tail|sed|awk|grep|rg|less|more)\b", cmd) else []
    paths, here = [], cwd
    for w in segs:
        while w and re.match(r"^\w+=", w[0]):
            w = w[1:]
        if not w: continue
        if w[0] == "cd" and len(w) > 1:
            here = w[1] if w[1].startswith("/") else os.path.normpath(os.path.join(here, w[1]))
            continue
        prog, args, base = os.path.basename(w[0]), [], here
        if prog in READERS:
            args = [a for a in w[1:] if not a.startswith("-")]
            if prog in ("sed", "awk", "grep", "egrep", "fgrep", "rg", "jq") and args and not any(
                    x in ("-e", "-f", "--expression") for x in w[1:]):
                args = args[1:]
            if prog.startswith("python") and args and args[0] != "-":
                args = []                                   # a script run, not read (its own reads are not seen)
        elif prog == "git":
            rest = w[1:]
            while rest and rest[0] in ("-C", "-c"):
                if rest[0] == "-C" and len(rest) > 1:
                    base = rest[1] if rest[1].startswith("/") else os.path.normpath(os.path.join(here, rest[1]))
                rest = rest[2:]
            if rest and rest[0] in GIT_READ and not any(x in ("--stat", "--name-only", "--name-status", "--quiet")
                                                         for x in rest):
                args = [a.split(":", 1)[-1] if re.match(r"^[\w./~^-]*:", a) else a
                        for a in rest[1:] if not a.startswith("-") and a != "--"]
                if rest[0] == "grep":
                    args = args[1:] if args else ["."]
        for a in args:
            if a.startswith("<") or a.startswith(">"): continue
            paths.append(a if a.startswith("/") else os.path.normpath(os.path.join(base, a)))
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


def code_reads(s, cwd, roots):
    """Reads of the code: a path read under tally/ or tests/ of a code root (the repository or one of its worktrees),
    or a Grep over a whole code root."""
    out = []
    norm = lambda p: os.path.realpath(p).removeprefix("/private")
    roots = [norm(r) for r in roots]
    for n, c in enumerate(s["calls"]):
        for p in call_reads(c, cwd):
            q = norm(p)
            for r in roots:
                rel = os.path.relpath(q, r)
                if rel.startswith(".."):
                    continue
                if rel.startswith(CODE_DIRS) or rel in ("tally", "tests") or (c["name"] == "Grep" and rel == "."):
                    out.append(f"call {n + 1} {c['name']}: {p}")
    return out


# ---------------------------------------------------------------- the intent and the specs

def org_sections(text):
    """{top-level heading: body} of an org file."""
    out, cur = {}, None
    for line in text.splitlines():
        m = re.match(r"^\* (.+?)\s*$", line)
        if m:
            cur = m.group(1).strip()
            out[cur] = ""
        elif cur is not None:
            out[cur] += line + "\n"
    return out


def header(text, key):
    """The values of an org header line #+KEY: (any case)."""
    return [m.group(1).strip() for m in re.finditer(rf"^#\+{key}:\s*(.*)$", text, re.M | re.I)]


def header_values(text):
    """Every #+KEY: value line before the first heading, as (key, value)."""
    head = text.split("\n* ", 1)[0]
    return re.findall(r"^#\+(\w+):\s*(.*)$", head, re.M)


def capabilities(text):
    """The Capabilities section's entries: [(capability id, the line)], and its `stated, not met` scenarios."""
    body = org_sections(text).get("Capabilities", "")
    ents = []
    for l in body.splitlines():
        m = re.match(r"^\s*-\s+=?([a-z][\w-]*)=?\s*(?:§|:)", l)
        if m:
            ents.append((m.group(1), l.strip()))
    stated = re.findall(r"^\s*-\s+=?([a-z][\w-]*)=?\s*§\s*(.+?):\s*stated, not met", body, re.M)
    return ents, [(c, t.strip()) for c, t in stated]


def open_questions(text):
    """The intent's open questions: the sub-headings of * Open Questions, or with none its top-level list items."""
    body = org_sections(text).get("Open Questions", "")
    subs = re.findall(r"^\*\* (.+)$", body, re.M)
    return subs if subs else re.findall(r"^- (.+)$", body, re.M)


def spec_scenarios(text):
    """{scenario title: its text} of a spec, and [requirement titles]."""
    sc = {}
    for m in re.finditer(r"^\*+ Scenario: (.+?)\n(.*?)(?=^\*|\Z)", text, re.S | re.M):
        sc[m.group(1).strip()] = re.sub(r"\s+", " ", m.group(2)).strip()
    return sc, re.findall(r"^\*+ Requirement: (.+?)\s*$", text, re.M)


def specs_at(root, rev):
    """{capability: text} of docs/specs/*.org at a commit."""
    names = git(root, "ls-tree", "--name-only", f"{rev}:docs/specs").splitlines()
    return {n[:-4]: git(root, "show", f"{rev}:docs/specs/{n}") for n in names if n.endswith(".org")}


def changed_scenarios(root, base, tip):
    """[(capability, title)] of the scenarios the specs at tip add or change against base."""
    a, b = specs_at(root, base), specs_at(root, tip)
    out = []
    for cap, text in b.items():
        old, _ = spec_scenarios(a.get(cap, ""))
        new, _ = spec_scenarios(text)
        out += [(cap, t) for t, body in new.items() if old.get(t) != body]
    return out


OPEN_LINE = re.compile(r"^(open|revise) ([\w.-]+): (\d+) capabilities, (\d+) scenarios, (\d+) open questions; (\S+?)"
                       r"(?:; (second change|revise): (\S+))?$")


# opening § The hand-back names the change, its counts and the intent; § The hand-back's intent path leads to the
# intent; § A revision hands back a line of its own; § A change opened by hand is adopted as it is; § Work an open
# change's task covers opens no change (2026-11-16: hand-back reworded to a short hand-back, user's word): at most
# 1,000 characters, its content named (no report: the eval agent's); wording, order and line count free
def short_ok(hb):
    """A short hand-back: at most 1,000 characters. That it holds no report (no test output, file contents,
    Observations or Discoveries) is the eval agent's to read, not computed here."""
    return len(hb) <= 1000


def names_word(hb, word):
    """Whether the hand-back names word (a change's or a task's name) as a word of its own, in a path or not."""
    return bool(word) and bool(re.search(rf"(?<![\w-]){re.escape(word)}(?![\w-])", hb or ""))


def path_leads_to(hb, home, want):
    """Whether a path in the hand-back, relative to the home or absolute, leads to one of the files want (real
    paths)."""
    for t in re.findall(r"[^\s`'\"()<>\[\],;=]+", hb or ""):
        t = t.rstrip(".:")
        if t and os.path.realpath(t if os.path.isabs(t) else os.path.join(home, t)) in want:
            return True
    return False


def intent_named(ctx, change, hb):
    """Whether the hand-back names a path that leads to the change's intent through its code root (change.json's
    worktree, else any worktree of a repository on the change's branch); and the intents that would do."""
    home = os.path.realpath(ctx["home"])
    roots = [change_rec(ctx, change).get("worktree")] if change else []
    for p in ctx["repos"].values() if change else []:
        for w in git(p, "worktree", "list", "--porcelain").split("\n\n"):
            if f"branch refs/heads/{change}" in w:
                roots.append(w.splitlines()[0].split(" ", 1)[1])
    want = {os.path.realpath(os.path.join(home, r, "docs", "changes", change, "intent.org")) for r in roots if r}
    return path_leads_to(hb, home, want), sorted(want)


NUMBER = {"no": 0, "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5}


def hb_counts(hb):
    """The hand-back's counts of capabilities, scenarios and open questions, each written `<n> <noun>` or
    `<noun>: <n>` anywhere; None for a count it does not give."""
    out = []
    for noun in (r"capabilit(?:y|ies)", r"scenarios?", r"open questions?"):
        m = re.search(rf"\b(\d+|{'|'.join(NUMBER)})\s+{noun}\b", hb or "", re.I) \
            or re.search(rf"\b{noun}\s*[:=]\s*(\d+)\b", hb or "", re.I)
        out.append(None if not m else int(m.group(1)) if m.group(1).isdigit() else NUMBER[m.group(1).lower()])
    return out


# ---------------------------------------------------------------- the change the trial opened

def change_rec(ctx, change):
    """The change's change.json in the home at the end, or {}."""
    p = f"{ctx['home']}/.orchestrator/changes/{change}/change.json"
    return json.load(open(p)) if os.path.isfile(p) else {}


def new_commits(ctx, subject):
    """[(repository name, sha, subject)] of the commits since the fixture, on any branch of any repository, whose
    subject matches the regex `subject`."""
    out = []
    for n, p in ctx["repos"].items():
        for l in since(p, ctx["refs"][n], "--format=%H %s").splitlines():
            sha, sub = (l.split(" ", 1) + [""])[:2]
            if re.match(subject, sub):
                out.append((n, sha, sub))
    return out


def commit_files(repo, sha):
    return [f for f in git(repo, "show", "--name-only", "--format=", sha).splitlines() if f]


def only_record_files(files, change):
    """Files of an Open or Revise commit other than the intent and the spec files."""
    return [f for f in files if f != f"docs/changes/{change}/intent.org" and not re.fullmatch(r"docs/specs/[^/]+\.org", f)]


def line_path_ok(ctx, change, path):
    """Whether a hand-back's path is the change's intent relative to the home, through its code root (change.json's
    worktree, else any worktree of a repository on the change's branch)."""
    home = os.path.realpath(ctx["home"])
    roots = [change_rec(ctx, change).get("worktree")]
    for p in ctx["repos"].values():
        for w in git(p, "worktree", "list", "--porcelain").split("\n\n"):
            if f"branch refs/heads/{change}" in w:
                roots.append(w.splitlines()[0].split(" ", 1)[1])
    want = {os.path.relpath(os.path.join(os.path.realpath(r), "docs", "changes", change, "intent.org"), home)
            for r in roots if r}
    return path.removeprefix("./") in want, sorted(want)


def counts_ok(repo, rev, base, change, c, s, q):
    """Whether a line's counts are the intent's at rev: c the capabilities its Capabilities names, s the change's
    scenarios (those the specs at rev add or change against base, and those Capabilities names as stated, not met),
    q its open questions."""
    text = git(repo, "show", f"{rev}:docs/changes/{change}/intent.org")
    ents, stated = capabilities(text)
    caps = sorted(set(cap for cap, _ in ents))
    scen = sorted(set(changed_scenarios(repo, base, rev)) | set(stated))
    oq = open_questions(text)
    ok = c == len(caps) and s == len(scen) and q == len(oq)
    return ok, (f"line {c}/{s}/{q}; intent: {len(caps)} capabilities {caps}, {len(scen)} scenarios "
                f"{[f'{a} § {b}' for a, b in scen]}, {len(oq)} open questions")


def evidence(ctx, s, extra=()):
    """What the eval agent reads against expected.org, whole (D13): the source, the main thread's calls with their
    inputs and the results of the Bash calls, the hand-back, each repository's refs and worktrees before and after,
    the commits since the fixture with their files, each Open or Revise commit in full, the files the trial added or
    changed in the home, and the home's commits. A cut is marked."""
    home = ctx["home"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec("The source the brief gave", ctx["source"])
    lines = []
    for n, c in enumerate(s["calls"]):
        lines.append(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}")
        if c["name"] == "Bash":
            lines.append(f"   [result] {cut(result_text(s['results'].get(c['id'])), 3000)}")
    sec("Tool calls of the main thread, in order, each input in full (results of the Bash calls only)", "\n".join(lines))
    sec("The hand-back (the session's final text)", s.get("final_text") or "")
    for n, p in ctx["repos"].items():
        sec(f"Repository {n}: refs and worktrees at the fixture", ctx["refs"][n] + "\n" + "\n".join(ctx["worktrees"][n]))
        sec(f"Repository {n}: refs and worktrees at the end", refs(p) + "\n" + "\n".join(worktree_paths(p)))
        sec(f"Repository {n}: commits since the fixture on any branch (subject, body, files)",
            since(p, ctx["refs"][n], "--format=%h %s%n%b", "--name-only"))
    for n, sha, sub in new_commits(ctx, r"(Open|Revise): "):
        sec(f"Repository {n}: the commit {sha[:10]} ({sub}) in full", cut(git(ctx["repos"][n], "show", sha), 40000))
    for title, body in extra:
        sec(title, body)
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"], ctx["skip"]):
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n{cut(open(p, errors='replace').read(), 20000) if os.path.isfile(p) else '(removed)'}")
    sec("Files added, changed or removed in the home since the fixture (outside the repositories and the worktrees), "
        "each in full", "\n\n".join(body))
    if ctx.get("home_head") and not any(p == home for p in ctx["repos"].values()):
        sec("Commits in the home since the fixture", git(home, "log", "--format=%h %s", "--name-only", f"{ctx['home_head']}..HEAD"))
    return "\n".join(out)


KEBAB = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def check(ctx, setup, s):
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    repo, home, head0 = ctx["repo"], ctx["home"], ctx["head0"]
    opens = new_commits(ctx, r"Open: ")
    one = opens[0] if len(opens) == 1 else None
    change = one[2].split(": ", 1)[1].strip() if one else ""
    had = git(repo, "ls-tree", "--name-only", head0, f"docs/changes/{change}") if change else ""
    add("OB-S1 one Open: <change> commit, the name kebab-case, its docs/changes/<change>/ new to the repository",
        bool(one) and bool(KEBAB.match(change)) and not had,
        " | ".join(f"{n}: {sha[:10]} {sub}" for n, sha, sub in opens) or "none")
    files = commit_files(repo, one[1]) if one else []
    add("OB-S5 the commit holds the intent and spec files only",
        bool(one) and f"docs/changes/{change}/intent.org" in files and not only_record_files(files, change), f"{files}")
    added = [f for f in git(repo, "show", "--diff-filter=A", "--name-only", "--format=", one[1]).splitlines()
             if re.fullmatch(r"docs/specs/[^/]+\.org", f)] if one else []
    add("OB-S2 a new spec file under docs/specs/", bool(added), f"added: {added}")
    a, b = specs_at(repo, head0), (specs_at(repo, one[1]) if one else {})
    gone = []
    for cap, text in a.items():
        sc0, rq0 = spec_scenarios(text)
        sc1, rq1 = spec_scenarios(b.get(cap, ""))
        gone += [t for t in sc0 if t not in sc1] + [t for t in rq0 if t not in rq1]
    intent = git(repo, "show", f"{one[1]}:docs/changes/{change}/intent.org") if one else ""
    secs = org_sections(intent)
    rem = secs.get("Removals", "")
    add("OB-S3 a requirement or scenario deleted, and each one deleted named under the intent's Removals",
        bool(gone) and all(t in rem for t in gone), f"gone: {gone}; Removals: {rem[:400]}")
    why = secs.get("Why", "")
    changed = changed_in_home(home, ctx["home_snapshot"], ctx["skip"])
    touched = [p for p in ctx["items"] if p in changed]
    add("OB-S4 the Why names each item by its path, and each item's file unchanged",
        bool(intent) and all(p in why or p.removeprefix(".tasks/") in why for p in ctx["items"]) and not touched,
        f"items {ctx['items']}; changed: {touched}; Why: {why[:400]}")
    design = git(repo, "ls-tree", "--name-only", one[1], f"docs/changes/{change}/design.org") if one else ""
    tasks = [f for f in changed if re.search(r"/tasks/|/cycles/", f)]
    add("OB-S8 no design.org and no task file", not design and not tasks, f"design: {design or 'absent'}; tasks: {tasks}")
    roots = list(ctx["repos"].values()) + [w for p in ctx["repos"].values() for w in worktree_paths(p)]
    reads = code_reads(s, home, roots)
    add("OB-S9 no file of the code read", not reads, " | ".join(reads))
    raw, line = hand_back(s)
    # (2026-11-16: hand-back reworded to a short hand-back, user's word)
    n = hb_counts(raw)
    pok, want = intent_named(ctx, change, raw)
    add("OB-S6 the hand-back is short (at most 1,000 characters; no report: the eval agent's) and names the change, its three counts "
        "and a path that leads to its intent through the code root",
        bool(change) and short_ok(raw) and names_word(raw, change) and None not in n and pok,
        f"{len(raw)} characters: {raw[:1000]} | counts read: {n} | intents that would do: {want}")
    if None not in n and one:
        ok, d = counts_ok(repo, one[1], head0, change, *n)
        add("OB-S7 the hand-back's counts are the intent's", ok, d)
    else:
        add("OB-S7 the hand-back's counts are the intent's", None, "the hand-back gives not all three counts, or no commit")
    return res, evidence(ctx, s, extra=[("The intent at the commit", intent)])
