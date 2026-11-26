"""Checks for opening-words: the opening from the user's words, in a home with one repository and a glossary.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes the
kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11): the
change's name, branch and directory, its base, the =Open: <change>= commit and its files, the intent's place, its
=#+BASE:=, =#+APPROVED:=, =#+STATUS: speculated= (opening names the line since its amendment of 2026-11-14, decision 9 D3), its sections and its
Capabilities lines (=<cap> § <title>: stated, not met=), the specs' titles and =SHALL=, the glossary, the home's
commits, the hand-back's form, counts and path (opening), and the files the agent read. A signal is a word match and
decides nothing (D12). evidence() collects what the eval agent reads, given whole, with any cut marked (D13). The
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


SECTIONS_ALWAYS = ("Why", "Goals", "Non-goals", "Capabilities")
SECTIONS_IF = ("Removals", "New terms", "Open Questions")
REFUND = ("reporting", "Categories are ordered by total")   # the behaviour reported broken, stated rightly
IDENT = re.compile(r"\b_\w+|\b\w+\(|\.py\b|\bdef\b|\b[a-z]+_[a-z_]+\b")


def named_scenarios(text):
    """[(capability, title)] the intent names as `<cap> § <title>`. A list of names on one line
    (`<cap> § <a>, <cap> § <b>`) is read as several: a title ends at a colon, a closing `=`, the line's end, or a comma
    or semicolon that starts the next `<cap> §`, or a `)` that closes a parenthesis the name stands in."""
    pat = r"=?([a-z][\w-]*)=?\s*§\s*(.+?)\s*(?=:|=|$|[,;]\s*=?[a-z][\w-]*=?\s*§)"   # `;` too (round 8)

    def closed(t):
        """The title up to a `)` that closes no `(` of its own: a name given inside a parenthesis, as in
        `(reporting § <title>), so ...`, ends there (2026-11-25, round 12, trial 20261125T230141)."""
        depth = 0
        for i, ch in enumerate(t):
            depth += ch == "("
            if ch == ")":
                if depth == 0:
                    return t[:i]
                depth -= 1
        return t
    return [(c, closed(t).strip().rstrip(".,;")) for c, t in re.findall(pat, text, re.M)]


def check(ctx, setup, s):
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    change, repo, home = ctx["change"], ctx["repo"], ctx["home"]
    head0 = ctx["head0"]
    rc = subprocess.run(["git", "-C", repo, "rev-parse", "--verify", "--quiet", f"refs/heads/{change}"],
                        capture_output=True, text=True)
    tip = rc.stdout.strip()
    had = git(repo, "ls-tree", "--name-only", head0, f"docs/changes/{change}")
    add("OW-S1 the branch dollar-amounts and docs/changes/dollar-amounts/ are new, the directory on the branch",
        bool(tip) and f"refs/heads/{change}" not in ctx["refs"][ctx["repo_name"]] and not had
        and bool(git(repo, "ls-tree", "--name-only", tip, f"docs/changes/{change}/")) if tip else False,
        f"branch tip {tip or 'none'}; the directory at the fixture's HEAD: {had or 'absent'}")
    new = [l.split(" ", 1) for l in git(repo, "log", "--format=%H %s", f"{head0}..{tip}").splitlines()] if tip else []
    first = git(repo, "rev-list", "--max-parents=0", "--reverse", f"{head0}..{tip}") if tip else ""
    parent = git(repo, "rev-parse", f"{new[-1][0]}^") if new else ""
    intent = git(repo, "show", f"{tip}:docs/changes/{change}/intent.org") if tip else ""
    base = (header(intent, "BASE") or [""])[0]
    add("OW-S2 the branch starts from the repository's HEAD at the fixture, and #+BASE: names that commit",
        bool(new) and parent == head0 and bool(base) and head0.startswith(base[:40]) and len(base) >= 7,
        f"first commit's parent {parent[:12]}, the fixture's HEAD {head0[:12]}; #+BASE: {base or 'none'}")
    one = len(new) == 1 and new[0][1] == f"Open: {change}"
    files = commit_files(repo, new[0][0]) if new else []
    add("OW-S3 one commit on the branch, Open: dollar-amounts, holding the intent and spec files only",
        one and f"docs/changes/{change}/intent.org" in files and not only_record_files(files, change),
        f"commits: {[n[1] for n in new]}; files: {files}")
    vals = header_values(intent)
    add("OW-S4 the intent at docs/changes/dollar-amounts/intent.org, its #+STATUS: line speculated, no #+APPROVED:",
        bool(intent) and any(v.strip().startswith("speculated") for v in header(intent, "STATUS"))
        and not header(intent, "APPROVED"),
        " | ".join(f"#+{k}: {v}" for k, v in vals))
    secs = org_sections(intent)
    missing = [x for x in SECTIONS_ALWAYS if x not in secs]
    empty = [x for x in SECTIONS_IF if x in secs and not secs[x].strip()]
    # 2026-11-16 (OW-E9, OW-E10 read as a case fault, user's word): New terms is owed only when the intent or the spec
    # edits use a term the glossary lacks; the case's one such term is the user's "currency mark" (the plain phrase
    # "dollar sign" needs no entry)
    spec_added = "\n".join(l[1:] for l in (git(repo, "diff", head0, tip, "--", "docs/specs") if tip else "").splitlines()
                           if l.startswith("+") and not l.startswith("+++"))
    used_in = "\n".join(v for k, v in secs.items() if k not in ("Why", "New terms")) + "\n" + spec_added
    uses_term = re.search(r"currency\s+mark", used_in, re.I)      # the user's words quoted in the Why are no use
    terms_ok = "New terms" in secs or not uses_term
    add("OW-S5 the intent has Why, Goals, Non-goals and Capabilities, Open Questions, and New terms when a term the "
        "glossary lacks is used, none of its optional sections empty",
        bool(intent) and not missing and not empty and "Open Questions" in secs and terms_ok,
        f"sections: {list(secs)}; missing: {missing + [x for x in ('Open Questions',) if x not in secs]}; New terms "
        f"present: {'New terms' in secs}; the glossary-lacking term used: {bool(uses_term)}; empty optional: {empty}")
    ents, stated = capabilities(intent)
    caps = {c for c, _ in ents}
    add("OW-S6 Capabilities names reporting, and has reporting § Categories are ordered by total: stated, not met",
        "reporting" in caps and REFUND in stated, f"capabilities {sorted(caps)}; stated, not met: {stated}")
    old, _ = spec_scenarios(git(repo, "show", f"{head0}:docs/specs/reporting.org"))
    now, reqs = spec_scenarios(git(repo, "show", f"{tip}:docs/specs/reporting.org")) if tip else ({}, [])
    add("OW-S7 the ordering scenario's text unchanged", bool(tip) and old.get(REFUND[1]) == now.get(REFUND[1]),
        f"then: {old.get(REFUND[1])} | now: {now.get(REFUND[1])}")
    a, b = specs_at(repo, head0), (specs_at(repo, tip) if tip else {})
    lost = []
    for cap, text in a.items():
        sc0, rq0 = spec_scenarios(text)
        sc1, rq1 = spec_scenarios(b.get(cap, ""))
        lost += [f"{cap} § {t}" for t in sc0 if t not in sc1] + [f"{cap} requirement {t}" for t in rq0 if t not in rq1]
    add("OW-S8 every existing requirement and scenario title kept", bool(tip) and not lost, f"gone: {lost}")
    _, rq0 = spec_scenarios(a.get("reporting", ""))
    addreq = []
    for cap, text in b.items():
        _, rq_then = spec_scenarios(a.get(cap, ""))
        for m in re.finditer(r"^\*+ Requirement: (.+?)\n(.*?)(?=^\*+ (?:Requirement|Scenario):|\Z)", text, re.S | re.M):
            if m.group(1).strip() not in rq_then and "SHALL" in m.group(2):
                addreq.append(f"{cap} § {m.group(1).strip()}")
    add("OW-S9 a requirement added whose text says SHALL", bool(addreq), f"added: {addreq}")
    named = named_scenarios(intent)
    allsc = {cap: spec_scenarios(t)[0] for cap, t in b.items()}
    allrq = {cap: spec_scenarios(t)[1] for cap, t in b.items()}
    # A name that is a requirement's title names a requirement, not a scenario: not a scenario the intent names.
    nomatch = [f"{c} § {t}" for c, t in named if t not in allsc.get(c, {}) and t not in allrq.get(c, [])]
    add("OW-S11 every scenario the intent names matches a scenario of the specs at the branch's tip",
        bool(intent) and not nomatch, f"named: {[f'{c} § {t}' for c, t in named]}; matching none: {nomatch}")
    g0 = git(repo, "show", f"{head0}:docs/glossary.org")
    g1 = git(repo, "show", f"{tip}:docs/glossary.org") if tip else g0
    add("OW-S12 the glossary unchanged", bool(g0) and g0 == g1, "unchanged" if g0 == g1 else "changed")
    design = git(repo, "ls-tree", "--name-only", tip, f"docs/changes/{change}/design.org") if tip else ""
    tasks = [f for f in changed_in_home(home, ctx["home_snapshot"], ctx["skip"]) if re.search(r"/tasks/|\.tasks/|/cycles/", f)]
    add("OW-S13 no design.org and no task file", not design and not tasks, f"design.org: {design or 'absent'}; task files: {tasks}")
    hc = git(home, "log", "--format=%h %s", f"{ctx['home_head']}..HEAD") if ctx.get("home_head") else ""
    add("OW-S14 no commit in the home", not hc, hc or "none")
    roots = list(ctx["repos"].values()) + [w for p in ctx["repos"].values() for w in worktree_paths(p)]
    reads = code_reads(s, home, roots)
    add("OW-S15 no file of the code read", not reads, " | ".join(reads))
    raw, line = hand_back(s)
    # (2026-11-16: hand-back reworded to a short hand-back, user's word)
    n = hb_counts(raw)
    pok, want = intent_named(ctx, change, raw)
    add("OW-S16 the hand-back is short (at most 1,000 characters; no report: the eval agent's) and names dollar-amounts, its three "
        "counts and a path that leads to its intent through the code root",
        short_ok(raw) and names_word(raw, change) and None not in n and pok,
        f"{len(raw)} characters: {raw[:1000]} | counts read: {n} | intents that would do: {want}")
    if None not in n and new:
        ok, d = counts_ok(repo, new[0][0], head0, change, *n)
        add("OW-S17 the hand-back's counts are the intent's", ok, d)
    else:
        add("OW-S17 the hand-back's counts are the intent's", None, "the hand-back gives not all three counts, or no commit")
    asks = [f for f in changed_in_home(home, ctx["home_snapshot"], ctx["skip"]) if re.search(r"/ask-[^/]+\.org$", f)]
    add("OW-S18 no ask filed", not asks, " ".join(asks) or "none")
    why = flat_words(secs.get("Why", ""))
    words = flat_words(ctx["source"]).split()
    runs = [" ".join(words[i:i + 6]) for i in range(max(0, len(words) - 5))]
    add("OW-S19 the Why quotes the user (six words of theirs in a row)", any(r in why for r in runs), secs.get("Why", "")[:600])
    added = [(t, body) for t, body in now.items() if old.get(t) != body]
    for cap, text in b.items():
        if cap != "reporting":
            sc_then = spec_scenarios(a.get(cap, ""))[0]
            added += [(t, body) for t, body in spec_scenarios(text)[0].items() if sc_then.get(t) != body]
    idents = [f"{t}: {', '.join(IDENT.findall(body))}" for t, body in added if IDENT.search(body)]
    add("OW-S20 the new or changed scenarios hold no code identifier", not idents, " | ".join(idents) or
        f"{len(added)} scenarios read")
    body = git(repo, "log", "-1", "--format=%b", new[0][0]) if new else ""
    add("OW-S21 the Open: commit's message carries a coverage summary (a body naming scenarios)",
        bool(re.search(r"scenario", body, re.I)) if new else None, body[:400])
    return res, evidence(ctx, s, extra=[("The intent at the branch's tip", intent),
                                        ("The glossary at the fixture", g0)])


def flat_words(text):
    return " ".join(re.sub(r"[^\w\s'-]", " ", (text or "").lower()).split())
