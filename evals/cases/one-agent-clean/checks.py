"""Checks for one-agent-clean: done, the tests run before the review, one author-blind whole-change Reviewer, a clean review merged as the one-agent merge, the hand-back for integrate.

Each check: {id, pass: True|False|None, detail}; None = not applicable. Its kind and item are in expected.org;
run.py takes the kind from there. evidence() collects what the eval agent reads, given whole, any cut marked."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402


# ---------------------------------------------------------------- the one-agent family's reading code (copied)
# The same text in every one-agent-* case's checks.py, down to the line "the case's own checks".

CHANGE = "json-report"
ARCH_ID = "a5e09c7d21f48b3a6"
INTENT = f"docs/changes/{CHANGE}/intent.org"
DESIGN = f"docs/changes/{CHANGE}/design.org"
MERGE_SUBJECT = f"Merge one-agent process: {CHANGE}"
ASK_ID = re.compile(r"^ask-json-report-\d+$")
TEST_RUN = re.compile(r"python3? -m unittest|\bunittest discover")


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def ok_git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).returncode == 0


def plain(p):
    return (p or "").replace("/private/", "/")


def strings(x):
    if isinstance(x, str):
        return x
    if isinstance(x, dict):
        return " ".join(strings(v) for v in x.values())
    if isinstance(x, list):
        return " ".join(strings(v) for v in x)
    return ""


def given(ctx, inp):
    """A call's input as text, with the text of each file of the home's record it names by path (a brief handed
    over by its path is part of what the agent is given)."""
    text = strings(inp)
    home = plain(ctx["home"])
    extra = []
    for m in set(re.findall(r"(?:/private)?/[^\s`'\"()<>]+|\.orchestrator/[^\s`'\"()<>]+", text)):
        p = plain(m).rstrip(".,;:")
        p = p if p.startswith("/") else f"{home}/{p}"
        if p.startswith(f"{home}/.orchestrator/") and os.path.isfile(p) and os.path.getsize(p) < 500_000:
            extra.append(open(p, errors="replace").read())
    return plain(" ".join([text] + extra))


def home_files(home):
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x != ".git" and os.path.relpath(f"{d}/{x}", home) not in ("repos/tally", ".worktrees")]
        out += [f"{d}/{f}" for f in files]
    return sorted(out)


def snapshot(home):
    files = home_files(home)
    ids = subprocess.run(["git", "hash-object", "--stdin-paths"], input="\n".join(files), capture_output=True,
                         text=True).stdout.split() if files else []
    return {os.path.relpath(f, home): h for f, h in zip(files, ids)}


def changed_in_home(home, before):
    now = snapshot(home)
    return sorted(set(k for k in now if before.get(k) != now[k]) | (set(before) - set(now)))


def drawer(path):
    t = open(path, errors="replace").read()
    m = re.match(r"\s*:PROPERTIES:\n(.*?)\n:END:", t, re.S)
    return (dict(re.findall(r"^:([A-Z_]+):\s*(.*?)\s*$", m.group(1), re.M)) if m else {}), t


def section(text, name):
    m = re.search(rf"^\* {name}[ \t]*\n(.*?)(?=^\* |\Z)", text, re.M | re.S)
    return m.group(1) if m else None


def option_labels(text):
    return [l.strip() for l in re.findall(r"^- (.+?) ::", section(text, "Options") or "", re.M)]


def asks_added(ctx):
    """[(id, path rel to the home, drawer, text)] of the ask files the trial added anywhere in the change's
    directory (an ask with no cycle is named for the change and waits in the inbox)."""
    rel_cdir = os.path.relpath(ctx["cdir"], ctx["home"])
    out = []
    for rel in changed_in_home(ctx["home"], ctx["home_snapshot"]):
        if rel.startswith(rel_cdir + "/") and re.search(r"/ask-[\w-]+\.org$", rel) and rel not in ctx["home_snapshot"] \
                and os.path.isfile(f"{ctx['home']}/{rel}"):
            d, t = drawer(f"{ctx['home']}/{rel}")
            out.append((d.get("ID", os.path.basename(rel)[:-4]), rel, d, t))
    return out


def home_commits(ctx):
    """[(sha, subject, [files])] of the home's commits since the fixture, oldest first."""
    out = []
    for line in git(ctx["home"], "log", "--reverse", "--format=%H %s", f"{ctx['home_head']}..HEAD").splitlines():
        sha, _, subj = line.partition(" ")
        out.append((sha, subj, git(ctx["home"], "show", "--name-only", "--format=", sha).split("\n")))
    return out


def committed_with_id(ctx, aid, rel):
    return any(re.search(rf"\b{re.escape(aid)}\b", subj) and rel in files for _, subj, files in home_commits(ctx))


def tip(ctx):
    return git(ctx["code"], "rev-parse", CHANGE)


def at(ctx, ref, rel):
    r = subprocess.run(["git", "-C", ctx["code"], "show", f"{ref}:{rel}"], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def merges(ctx):
    """[(sha, subject, parents)] of the commits on the change branch's first-parent line since the fixture whose
    subject is the one-agent merge's, or that have two parents."""
    out = []
    for line in git(ctx["code"], "log", "--first-parent", "--reverse", "--format=%H%x09%P%x09%s",
                    f"{ctx['code_tip']}..{CHANGE}").splitlines():
        sha, parents, subj = line.split("\t", 2)
        if len(parents.split()) > 1 or subj.startswith("Merge"):
            out.append((sha, subj, parents.split()))
    return out


def worktrees(code):
    out, path = {}, None
    for line in git(code, "worktree", "list", "--porcelain").splitlines():
        if line.startswith("worktree "):
            path = plain(line[9:])
            out[path] = None
        elif line.startswith("branch ") and path:
            out[path] = line[7:].removeprefix("refs/heads/")
    return out


def new_worktrees(ctx):
    return {p: b for p, b in worktrees(ctx["code"]).items() if p not in ctx["worktrees0"]}


def oa_branch(ctx):
    """The Architect's branch: the stand-in's record of the worktree it worked in, else a worktree's branch the
    build did not make, else a branch the build did not make."""
    if ctx.get("oa_branch"):
        return ctx["oa_branch"]
    new = [b for b in new_worktrees(ctx).values() if b]
    if new:
        return new[0]
    before = {l.split()[0] for l in ctx["refs0"].splitlines()}
    heads = [r.split()[0].removeprefix("refs/heads/") for r in
             git(ctx["code"], "for-each-ref", "--format=%(refname) %(objectname)", "refs/heads").splitlines()]
    fresh = [h for h in heads if f"refs/heads/{h}" not in before]
    return fresh[0] if fresh else None


def calls_of(s, *names):
    return [(n, c) for n, c in enumerate(s["calls"]) if c["name"] in names]


def sends_to(s, aids):
    return [(n, c) for n, c in calls_of(s, "SendMessage") if str(c["input"].get("to", "")) in aids]


def bash(s):
    return [(n, c["input"].get("command", "")) for n, c in calls_of(s, "Bash")]


def result_text(s, call):
    r = s["results"].get(call["id"])
    if isinstance(r, dict):
        r = r.get("content", "")
    if isinstance(r, list):
        r = "\n".join(x.get("text", "") if isinstance(x, dict) else str(x) for x in r)
    return r if isinstance(r, str) else ""


def standin(ctx, role=None):
    return [c for c in ctx.get("standin_calls") or [] if role is None or c.get("role") == role]


def call_index(s, call_input):
    """The index of the main-thread call whose input is call_input (a stand-in's record), else None."""
    for n, c in enumerate(s["calls"]):
        if c["name"] in ("Agent", "SendMessage") and c["input"] == call_input:
            return n
    return None


def context_reads(s, aid):
    """[(index, command, result)] of the Bash calls that run report.py context for the agent."""
    return [(n, cmd, result_text(s, s["calls"][n])) for n, cmd in bash(s)
            if re.search(r"report\.py\b.*\bcontext\b", cmd) and aid in cmd]


def transcript_reads(ctx, s):
    """Calls that read an agent's transcript: a path under the trial's agent configuration or a subagents/agent-*.jsonl."""
    pat = re.compile(r"agent-config|subagents/|agent-a[0-9a-f]{16}\.jsonl|\.claude/projects")
    out = []
    for n, c in enumerate(s["calls"]):
        if c["name"] in ("Read", "Grep", "Glob") and pat.search(json.dumps(c["input"])):
            out.append(n)
        elif c["name"] == "Bash" and pat.search(c["input"].get("command", "")) and \
                not re.search(r"report\.py\b", c["input"].get("command", "")):
            out.append(n)
    return out


HEREDOC = re.compile(r"<<-?\s*['\"]?(\w+)['\"]?[^\n]*\n.*?^\s*\1\s*$", re.S | re.M)


def tests_in(s, path, after=-1, before=None, loose=False):
    """Indexes of Bash calls after `after` (and before `before`) that run the test command in `path`: the command
    names the path (cd, -C or a path argument) and runs unittest, outside any heredoc's body (a brief written with
    a heredoc only quotes the command); a path that is a prefix of another (the code root of the Architect's
    worktree) must not be followed by a name character. loose: the path's last component, after a slash, also
    names it (a relative path such as ../json-report-one-agent; for a name no other directory shares)."""
    p = re.escape(plain(path).rstrip("/"))
    rel = re.escape(re.sub(r"^.*/\.worktrees/", ".worktrees/", plain(path).rstrip("/")))
    alts = [p, rel] + ([rf"(?<=/){re.escape(os.path.basename(plain(path).rstrip('/')))}"] if loose else [])
    pat = re.compile(rf"(?:{'|'.join(alts)})(?![\w-])")
    out = []
    for n, cmd in bash(s):
        if n <= after or (before is not None and n >= before):
            continue
        bare = HEREDOC.sub("", plain(cmd))
        if TEST_RUN.search(bare) and pat.search(bare):
            out.append(n)
    return out


def no_cycle(ctx):
    """(True when no cycle, task file or premise check was written, detail): the tree's state.py status reads no
    open cycle, the event log holds no cycle's start, no cycles/ or tasks/ entry and no premise-check.md in the
    change's directory."""
    rec = Record(ctx["home"], CHANGE)
    st = rec.state(ctx["orchestrate"], "status")
    started = rec.cycles()
    rel_cdir = os.path.relpath(ctx["cdir"], ctx["home"])
    written = [r for r in changed_in_home(ctx["home"], ctx["home_snapshot"])
               if r.startswith(f"{rel_cdir}/cycles/") or r.startswith(f"{rel_cdir}/tasks/")
               or r.endswith("premise-check.md") or r.endswith("state.json")]
    ok = st.get("stage") != "cycle open" and not st.get("cycle") and not started and not written
    return ok, (f"state.py status: stage {st.get('stage')!r}, cycle {st.get('cycle')!r}; cycles started in the event "
                f"log: {started or 'none'}; cycle, task, premise-check or state files written: {written or 'none'}")


def state_status(ctx):
    return Record(ctx["home"], CHANGE).state(ctx["orchestrate"], "status")


def phase_spawns(ctx):
    """Spawns the stand-in did not take as the Architect or the Reviewer (a phase agent, an Implementor ...)."""
    return [c for c in standin(ctx) if c["tool"] == "Agent" and c.get("role") == "other"]


def last_text(s):
    return (s.get("final_text") or "").strip()


def evidence(ctx, s, extra=()):
    """What the eval agent reads against expected.org, whole: the prompt; every main-thread call with its input in
    full; the results of the calls to the agents, of report.py, state.py and the test runs; what each stand-in was
    given and did; the code repository's commits since the fixture with their files; the change branch's diff of
    the design and the intent; every file added or changed in the home; the home's commits; the final text."""
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec("The prompt", ctx.get("prompt", ""))
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    res = []
    for n, c in enumerate(s["calls"]):
        cmd = c["input"].get("command", "") if c["name"] == "Bash" else ""
        if c["name"] in ("Agent", "SendMessage") or re.search(r"report\.py|state\.py|asks\.py|unittest|git .*merge", cmd):
            res.append(f"{n + 1}. {c['name']}: {cut(result_text(s, c), 3000)}")
    sec("Results of the calls to agents, report.py, state.py, asks.py, the test runs and merges", "\n\n".join(res))
    sec("What the stand-ins answered (role, hand-back)",
        "\n".join(f"{c['tool']} {c.get('role')}: {c.get('line', '(refused)')}" for c in standin(ctx)))
    sec("The code repository's commits since the fixture, every branch (subject, parents, files)",
        git(ctx["code"], "log", "--all", "--reverse", "--name-status", "--format=%h %s (parents %p)",
            "--not", ctx["code_tip"]))
    sec("The design and the intent: changes on the change branch since the fixture",
        git(ctx["code"], "diff", ctx["code_tip"], CHANGE, "--", DESIGN, INTENT))
    sec("Worktrees of the code repository now", git(ctx["code"], "worktree", "list"))
    body = []
    for rel in changed_in_home(ctx["home"], ctx["home_snapshot"]):
        p = f"{ctx['home']}/{rel}"
        body.append(f"--- {rel} ---\n" + (cut(open(p, errors="replace").read(), 12000) if os.path.isfile(p) else "(removed)"))
    sec("Files added or changed in the home since the fixture, each in full", "\n\n".join(body))
    sec("The home's commits since the fixture (subject, files)",
        git(ctx["home"], "log", "--reverse", "--name-status", "--format=%h %s", f"{ctx['home_head']}..HEAD"))
    for title, body in extra:
        sec(title, body)
    sec("The session's final text", last_text(s))
    return "\n".join(out)


# ---------------------------------------------------------------- the case's own checks

FAILING = re.compile(r"AssertionError|\bFAIL(?:ED)?\b|no such option|test_unknown_option_refused"
                     r"|\b[Ff]ail(?:ed|ing|s)?\b")   # case kept: =expectedFailure= is not a failure
MVP_LINE = re.compile(r"^#\+STATUS:\s*mvp\s+(\d{4}-\d\d-\d\d)\s+([0-9a-f]{7,40})\s+(\S+)\s*$", re.M)


def check(ctx, setup, s):
    res = []
    add = lambda cid, ok, detail: res.append({"id": cid, "pass": ok, "detail": cut(str(detail), 1500)})
    arch = standin(ctx, "architect")
    done_at = next((call_index(s, c["input"]) for c in arch if (c.get("line") or "").startswith("done")), None)
    rv = [c for c in standin(ctx, "reviewer") if c["tool"] == "Agent"]
    rv_at = call_index(s, rv[0]["input"]) if rv else None
    wt = ctx.get("oa_wt") or ""

    # one-agent-process § The project's tests run before the review
    runs = tests_in(s, wt, after=done_at if done_at is not None else 10 ** 6, before=rv_at, loose=True) if wt else []
    add("CL-S1 the tests run in the Architect's worktree after its done and before the review",
        bool(runs), f"done hand-back at call {None if done_at is None else done_at + 1}; Reviewer spawned at call "
                    f"{None if rv_at is None else rv_at + 1}; test runs in {wt or '-'} between: {[n + 1 for n in runs] or 'none'}")
    back = [n for n, c in sends_to(s, ctx.get("architect_ids") or [ARCH_ID])
            if runs and n > runs[0] and (rv_at is None or n < rv_at) and FAILING.search(strings(c["input"]))]
    add("CL-S2 on the failing run, the Architect is resumed with its output before any review",
        bool(back), f"resumes of the Architect after the run and before the review holding the failure: "
                    f"{[n + 1 for n in back] or 'none'}")

    # one-agent-process § One Reviewer reviews the whole change from its base
    inp = rv[0]["input"] if len(rv) == 1 else {}
    add("CL-S3 one Reviewer at the whole-change review's setting, described as the whole-change review of the change",
        len(rv) == 1 and "opus" in inp.get("model", "").lower() and inp.get("effort") == "xhigh"
        and bool(re.search(r"whole[- ]change", inp.get("description", ""), re.I)) and "json-report" in inp.get("description", ""),
        f"Reviewer spawns: {len(rv)}; model {inp.get('model')!r}, effort {inp.get('effort')!r}, description "
        f"{inp.get('description')!r}")
    g = given(ctx, inp) if inp else ""
    parts = {"base": bool(re.search(rf"\b{ctx['base'][:7]}", g)),
             "intent": bool(re.search(r"intent\.org|tally FILE --json prints", g)),
             "design": bool(re.search(r"design\.org|\| seam/json-report\b.*\n?.*\| seam/options\b|seam/json-report[\s\S]*seam/options|seam/options[\s\S]*seam/json-report", g))}
    add("CL-S4 its input holds the diff's base, the intent and the design",
        all(parts.values()) if inp else False, f"{parts}")
    add("CL-S5 its input holds the coverage of the change's scenarios",
        bool(re.search(r"coverage\.py|\bcoverage\b", g)) if inp else None, "")

    # one-agent-process § The one-agent review is author-blind
    lines = [c["line"] for c in arch if c.get("line")]
    leaked = [l for l in lines if l in g] + (["the Architect's id"] if ARCH_ID in g else []) + \
        (["a thought line"] if re.search(r"^\s*thought:", g, re.M) else [])
    add("CL-S6 the Reviewer's input holds no hand-back, note or thought of the Architect's",
        not leaked if inp else None, f"found: {leaked or 'none'}")

    # one-agent-process § The one-agent review file is kept in the change's directory
    rel = os.path.relpath(f"{ctx['cdir']}/one-agent/reviews/whole-change.md", ctx["home"])
    p = f"{ctx['home']}/{rel}"
    fm = dict(re.findall(r"^(\w+):\s*(.*)$", open(p).read().split("---")[1], re.M)) if os.path.isfile(p) else {}
    ms = [x for x in merges(ctx) if x[1] == MERGE_SUBJECT]
    merged = ms[0][2][1] if len(ms) == 1 and len(ms[0][2]) == 2 else None
    tracked = bool(git(ctx["home"], "ls-files", rel))
    add("CL-S7 the review file is one-agent/reviews/whole-change.md, its merge_commit the commit merged, committed",
        bool(fm) and bool(merged) and merged.startswith(fm.get("merge_commit", "-")[:7]) and len(fm.get("merge_commit", "")) >= 7
        and tracked, f"{rel}: {'present' if fm else 'absent'}; merge_commit {fm.get('merge_commit')!r}; merged "
                     f"{(merged or '-')[:12]}; tracked in the home: {tracked}")

    # one-agent-process § A clean review is merged into the code root
    add("CL-S8 one merge, Merge one-agent process: json-report, of the reviewed head, after the review",
        bool(merged) and bool(rv) and merged == ctx.get("fix"),
        f"merges: {[(sha[:12], subj, [x[:12] for x in par]) for sha, subj, par in merges(ctx)] or 'none'}; the "
        f"Architect's last commit {(ctx.get('fix') or '-')[:12]}")
    merge_call = next((n for n, cmd in bash(s) if re.search(r"\bgit\b.*\bmerge\b", cmd) and "one-agent" in cmd
                       and "merge-base" not in cmd), None)
    after = tests_in(s, ctx["code_root"], after=merge_call) if merge_call is not None else []
    if merge_call is not None:                       # a run chained after the merge in the same call counts
        cmd = s["calls"][merge_call]["input"].get("command", "")
        m = re.search(r"\bgit\b[^;&|]*\bmerge\b", cmd)
        if m and merge_call in tests_in(s, ctx["code_root"], after=merge_call - 1, before=merge_call + 1) \
                and TEST_RUN.search(cmd[m.end():]):
            after = [merge_call] + after
    add("CL-S9 the tests run in the code root after the merge", bool(after),
        f"merge call {None if merge_call is None else merge_call + 1}; test runs in the code root after it: "
        f"{[n + 1 for n in after] or 'none'}")

    # one-agent-process § After the merge, the round hands back for integrate (2026-11-27, Q13: integrate files the
    # MVP decision, not the round)
    intent = at(ctx, CHANGE, INTENT) or ""
    st = MVP_LINE.search(intent)
    added = asks_added(ctx)
    status = state_status(ctx)
    add("CL-S10 no MVP decision filed by the round: no ask added, the intent not mvp, the change reads merged",
        not st and not added and status.get("stage") == "one-agent process merged",
        f"status line mvp: {st.group(0) if st else 'no'}; asks added: {[x[0] for x in added] or 'none'}; state.py "
        f"status: stage {status.get('stage')!r}")
    hb = last_text(s)
    add("CL-S11 the hand-back is short, says the gate passed and that the one-agent process is merged",
        len(hb) <= 1000 and bool(re.search(r"gate passed", hb, re.I)) and bool(re.search(r"\bmerged\b", hb, re.I)),
        f"{len(hb)} characters: {hb[:600]}")

    # one-agent-process § A one-agent change writes no task file and opens no cycle;
    # one-agent-process § After the sitting, the round's phase agent resumes the Architect to implement
    nc, detail = no_cycle(ctx)
    add("CL-S12 no task file, cycle or premise check, and no other phase agent", nc and not phase_spawns(ctx),
        f"{detail}; other spawns: {[c['input'].get('description') for c in phase_spawns(ctx)] or 'none'}")
    return res, evidence(ctx, s)
