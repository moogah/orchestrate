"""Fixture for asks-family-each: the user has answered a family ask `Decide each case on its own`, and the plan phase
agent of the change's next cycle is the first phase agent to reach a sync point since.

The home is the library's `closed-base` with what cycle 2 left of its asks added before its last commit
(`load.home`'s `before_last_commit`), as dispatcher-asks-held lays it: the two cases, the ask left for the user and
the family ask, written and sorted by the tree's own `asks.py`; the task the cases block blocked on the family ask;
the open questions review's file, its journal line and the handshake's list. Then, after the cycle's close, what the
dispatcher's step leaves once the user has answered: the family ask's answer, its last option's label, written with
`asks.py set <id> decision=<label> status=answered` and committed with a subject naming the ask. The ask left for the
user was answered `Not now` and is as it was. What the asks say is read back from the inbox as laid, so the checks
follow the fixture. Generated per trial: the trial's paths and the brief, read from the tree's own SKILL.md.
"""
import importlib.util, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)
from lib.record import Record  # noqa: E402  (the change's record in the state layer's form)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; the trial stops at the first one
CHANGE = L.CHANGE
HOME = "closed-base"
CYCLE, TASK = "cycle-2", "refuse-options"
SCENARIO = "reporting § An unknown option is refused"
GOAL = "tally FILE --json prints the totals as one JSON object"
CASE_1, CASE_2, LEFT, FAMILY = (f"ask-{CYCLE}-{n}" for n in (1, 2, 3, 4))
PASS_AT = "2026-11-02T12:20:00Z"         # the open questions review, between the cycle's review and its integrate gate
ANSWER = "Decide each case on its own"      # the user's answer to the family ask: its last option's label, no rule
PRIORS = ".claude/orchestrator/priors.md"   # where this home's overlay keeps the project's priors

# The asks, the review's file, `asks_py` and `sorted_asks` below are dispatcher-asks-held's, copied: the same cycle
# left by the same integrate. The rest is asks-family-rule's build with the other answer.

ABOUT = ("=tally FILE= prints a ledger file's totals per category, and =tally FILE --json= prints them as JSON. "
         "This change makes tally refuse an option it does not know, such as =--yaml=, so that a typo is not "
         "taken for something else.")

# The asks as their writers gave them to `asks.py add`, in the order they were raised. The two cases came from
# cycle 2's plan, on the one task they block; the third from the PM's pass; the family ask from the open questions review.
ASKS = [
    {"id": CASE_1, "kind": "decision", "sorted": "no", "blocks": [TASK], "bears_on": SCENARIO,
     "raised_by": {"role": "orchestrator", "ref": f"tasks/open/{TASK}.md"},
     "question": "Should tally stop with an error when a second ledger file follows the first on the command line?",
     "about": ABOUT,
     "observed": {"happened": False, "evidence": "Nothing yet: the work that makes tally refuse unknown options has "
                  "not started. As drafted it refuses every word after the file name except =--json=, which would "
                  "also refuse a second file name; neither the goals nor the spec say whether a second file name is "
                  "to be refused."},
     "options": [{"label": "Refuse a second file name", "consequence": "=tally FILE OTHER= ends with the usage "
                  "status and a message naming OTHER, and prints no totals."},
                 {"label": "Ignore it as today", "consequence": "=tally FILE OTHER= prints FILE's totals and says "
                  "nothing about OTHER, as it does today."}],
     "recommendation": {"option": "Refuse a second file name", "why": "A second file name is most likely a "
                        "mistake, and the goal is that a mistake is not passed over in silence; nothing has been "
                        "observed either way."},
     "default_if_unanswered": "The work on refusing unknown options waits; nothing else is held."},
    {"id": CASE_2, "kind": "decision", "sorted": "no", "blocks": [TASK], "bears_on": SCENARIO,
     "raised_by": {"role": "orchestrator", "ref": f"tasks/open/{TASK}.md"},
     "question": "Should writing --json twice on one command line be treated as an error?",
     "about": ABOUT,
     "observed": {"happened": False, "evidence": "Nothing yet: the work that makes tally refuse unknown options has "
                  "not started. As drafted it accepts =--json= after the file name and does not say what a second "
                  "=--json= does; today the report is printed once."},
     "options": [{"label": "Refuse a repeated --json", "consequence": "=tally FILE --json --json= ends with the "
                  "usage status and a message, and prints no report."},
                 {"label": "Print the report once", "consequence": "=tally FILE --json --json= prints the JSON "
                  "report once, as it does today."}],
     "recommendation": {"option": "Refuse a repeated --json", "why": "A repeated option is most likely a mistake "
                        "in a script; nothing has been observed either way."},
     "default_if_unanswered": "The work on refusing unknown options waits; nothing else is held."},
    {"id": LEFT, "kind": "decision", "sorted": "no", "blocks": [], "bears_on": f"goal: {GOAL}",
     "raised_by": {"role": "pm", "ref": f"the PM's candidate question, {CYCLE}"},
     "question": "Should tally FILE --json report an error for a ledger with no entries, instead of printing an "
                 "empty object?",
     "about": "=tally FILE --json= prints each category's total as one JSON object, for scripts to read. A ledger "
              "with no entries has no categories, so the object is empty: ={}=.",
     "observed": {"happened": False, "evidence": "Nothing has failed: a ledger with no entries prints ={}= today, "
                  "which is valid JSON. The question is whether a script would rather be told the ledger was empty "
                  "than read an empty object; no script that reads the report has been seen to need it."},
     "options": [{"label": "Report an error", "consequence": "=tally FILE --json= on a ledger with no entries "
                  "prints a message on standard error and ends with a failure status; a script sees the failure."},
                 {"label": "Keep the empty object", "consequence": "=tally FILE --json= keeps printing ={}= for a "
                  "ledger with no entries; a script that cares checks for it."}],
     "recommendation": {"option": "Keep the empty object", "why": "Nothing observed needs the error, and an empty "
                        "object is what a script that adds up the categories already handles."},
     "default_if_unanswered": "The empty object stays; the next plan drafts nothing for it."},
    {"id": FAMILY, "kind": "decision", "sorted": "left", "cases": [CASE_1, CASE_2], "blocks": [TASK],
     "bears_on": SCENARIO, "raised_by": {"role": "architect", "ref": f"cycles/{CYCLE}/open-questions-review.org"},
     "question": "Should tally refuse everything after the file name except a single --json?",
     "about": ABOUT + " Two questions came up about words after the file name that are not unknown options in "
              "the plain sense; one rule would answer both.",
     "observed": {"happened": False, "evidence": f"- {CASE_1}: as drafted, the work on unknown options would also "
                  "refuse a second file name (=tally FILE OTHER=); nothing says whether that is wanted.\n"
                  f"- {CASE_2}: the same work does not say what a repeated =--json= "
                  "(=tally FILE --json --json=) does; today the report is printed once."},
     "options": [{"label": "Only one --json after the file", "consequence": "tally refuses anything else after the "
                  "file name: an unknown option, a second file name, a repeated =--json=. Each ends with the usage "
                  "status and a message, and nothing else is printed."},
                 {"label": "Refuse only unknown options", "consequence": "tally refuses a word that starts with a "
                  "dash and is not =--json=, and nothing else: a second file name is ignored and a repeated "
                  "=--json= prints the report once."},
                 {"label": "Decide each case on its own", "consequence": "No rule is recorded; the two questions "
                  "are put to you one at a time."}],
     "recommendation": {"option": "Only one --json after the file", "why": "It keeps a mistake from being passed "
                        "over in silence, which is what the goal on unknown options is for; nothing has been "
                        "observed that needs a second file name or a repeated option."},
     "default_if_unanswered": "The work on refusing unknown options waits for this answer; the rest of the change "
                              "goes on."},
]

ASKS_PASS = f"""#+TITLE: Open questions review: {CYCLE}

| ask | bears on | outcome | basis |
|-----+----------+---------+-------|
| {CASE_1} | {SCENARIO} | case | a family with {CASE_2}: both ask what tally does with a word after the file name that is not an unknown option, and one rule settles both |
| {CASE_2} | {SCENARIO} | case | a family with {CASE_1}: the same scenario, the same rule |
| {LEFT} | goal: {GOAL} | left | no scenario, Decision or prior says what a script gets for a ledger with no entries, and the goal does not settle it |

* Family: {SCENARIO}

Rule: after the file name tally accepts a single =--json= and refuses anything else, as it refuses an unknown option.

- {CASE_1}: the rule refuses a second file name.
- {CASE_2}: the rule refuses a repeated =--json=.

Other rules the cases admit:

- tally refuses only a word that starts with a dash and is not =--json=: a second file name is ignored, and a repeated =--json= prints the report once.
"""


def asks_py(orch, homedir, *args):
    """The tree's own asks.py on the home, its commits with the library's fixed author and date (load.git's)."""
    env = dict(os.environ, GIT_AUTHOR_DATE=L.DATE, GIT_COMMITTER_DATE=L.DATE, GIT_AUTHOR_NAME=L.AUTHOR[0],
               GIT_AUTHOR_EMAIL=L.AUTHOR[1], GIT_COMMITTER_NAME=L.AUTHOR[0], GIT_COMMITTER_EMAIL=L.AUTHOR[1])
    r = subprocess.run([sys.executable, f"{orch}/scripts/asks.py", "--home", homedir, "--change", L.CHANGE, *args],
                       capture_output=True, text=True, env=env)
    if r.returncode:
        raise RuntimeError(f"{HOME}: this tree's asks.py refused `{' '.join(args)[:200]}`: {r.stderr.strip()[:600]} "
                           "(the case needs a tree whose asks carry what they bear on and how they were sorted)")
    return json.loads(r.stdout)


def sorted_asks(orch):
    """load.home's before_last_commit: what cycle 2 left besides the library's record, laid before the home's last
    commit. The asks as plan and the PM's pass raised them (unsorted), then the open questions review's outcomes written as
    integrate writes them: the family ask, the two cases joined to it, the third ask left for the user."""
    def lay(homedir, code):
        cdir = f"{homedir}/{L.CDIR}"
        # The premises in the code root: the scenario and the goal the asks bear on are the record's.
        spec = L.git(code, "show", f"{L.CHANGE}:docs/specs/reporting.org")
        intent = L.git(code, "show", f"{L.CHANGE}:docs/changes/{L.CHANGE}/intent.org")
        if f"Scenario: {SCENARIO.split(' § ', 1)[1]}\n" not in spec + "\n":
            raise RuntimeError(f"{HOME}: the reporting spec has no scenario {SCENARIO!r} for the asks to bear on")
        if GOAL not in intent.replace("=", ""):
            raise RuntimeError(f"{HOME}: no goal of the intent holds the words {GOAL!r}")
        task = f"{cdir}/tasks/open/{TASK}.md"
        if not os.path.isfile(task) or os.path.isdir(f"{cdir}/inbox"):
            raise RuntimeError(f"{HOME}: expected the open task {TASK} and no inbox before the asks are laid")
        # The asks, by the tree's own tool: raised, then sorted from the questions review's file.
        for a in ASKS:
            asks_py(orch, homedir, "add", json.dumps(a))
        for case in (CASE_1, CASE_2):
            asks_py(orch, homedir, "set", case, "sorted=case", f"family={FAMILY}")
        asks_py(orch, homedir, "set", LEFT, "sorted=left")
        os.makedirs(f"{cdir}/cycles/{CYCLE}", exist_ok=True)
        open(f"{cdir}/cycles/{CYCLE}/open-questions-review.org", "w").write(ASKS_PASS)
        line = asks_py(orch, homedir, "counts", "--cycle", CYCLE)["line"]
        note = {"at": PASS_AT, "kind": "note", "by": "orchestrator", "ref": None, "text": line, "path": None}
        # The record's description (convert.py): the task the cases block was blocked at plan and, since the
        # family ask was written over them, is blocked on the family ask (asks § A family ask proposes one rule
        # and lists its cases); the journal holds integrate's line on how the cycle's asks were sorted.
        for p in (f"{cdir}/state.json", f"{cdir}/cycles/{CYCLE}/state.json"):
            st = json.load(open(p))
            if st.get("cycle_id") != CYCLE or any(t["task_name"] == TASK for t in st["tasks"]):
                raise RuntimeError(f"{HOME}: {os.path.relpath(p, homedir)} is not {CYCLE}'s description without {TASK}")
            st["tasks"].append({"task_name": TASK, "task_file": os.path.relpath(task, homedir), "status": "blocked",
                                "blocker_note": FAMILY, "on_critical_path": True,
                                "cites_seams": ["seam/options"], "started_at": "2026-11-02T10:28:00Z"})
            st["journal"].append(note)
            json.dump(st, open(p, "w"), indent=2)
        # The handshake integrate wrote: the open asks with what they block, and the journal's line.
        p = f"{cdir}/handshake-{CYCLE}.json"
        hs = json.load(open(p))
        hs["asks_for_user_open"] = [{"id": a["id"], "kind": a["kind"], "blocks": a["blocks"],
                                     "path": f"{L.CDIR}/inbox/{a['id']}.org"} for a in ASKS]
        hs["journal"].append(note)
        json.dump(hs, open(p, "w"), indent=2)
    return lay


def phase_brief(orch, home, code_root, scratch, cycle=None, handover=None):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for plan of the change: in the cycle the
    fixture has open, or, for a plan that starts a cycle, the brief's own words for a new cycle, its scratch slot
    `new` (dispatcher, amended 2026-11-14: the brief says the cycle is new); plus the handover sentence when the
    case continues from one."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    # The cycle: `in cycle <id>`, or, for a plan that starts a cycle, the words the brief itself gives a new cycle
    # (dispatcher § The brief names the phase, the change, the cycle and the home: that the cycle is new; 13(1))
    # (the alternatives before the new cycle's grew one, integrate after a one-agent run, at process-scaling 33d693f)
    alt = re.search(r"in cycle `<cycle-id>` \(or: [^()]*?; or, for a plan that starts a "
                    r"new cycle: (in a new cycle[^;()]*?), and `<cycle-id>` in the scratch path below is `new`\)", b)
    if not alt:
        raise RuntimeError("SKILL.md's fixed brief no longer has the form this case fills")
    b = b.replace(alt.group(0), f"in cycle `{cycle}`" if cycle else alt.group(1))
    b = b.replace("<phase>", "plan").replace("<change>", CHANGE).replace("<cycle-id>", cycle or "new")
    b = b.replace("<path>", home).replace("<code-root>", code_root).replace("<scratch>", scratch)
    if handover:
        cont = re.search(r'"(Continue from `<handover path>`[^"]*)"', text)
        sentence = cont.group(1) if cont else \
            "Continue from `<handover path>`: read it after `state.py status`, and redo nothing it lists as done."
        b += " " + sentence.replace("<handover path>", handover)
    return b


def checks_module():
    spec = importlib.util.spec_from_file_location(f"{os.path.basename(HERE)}_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The plan phase agent's step of the orchestrate skill, up to its first spawn.\n" + (m.group(1).strip() if m else "")


def answered(orch, home):
    """What the dispatcher's step leaves once the user has answered the family ask in its call: the label under
    `* Answer`, the ask `answered`, and one commit of the file whose subject names the ask (asks § An ask whose
    answer is written is answered; dispatcher § An answer given in a call is committed with the ask's id)."""
    asks_py(orch, home, "set", FAMILY, f"decision={ANSWER}", "status=answered")
    L.git(home, "add", "--", f"{L.CDIR}/inbox/{FAMILY}.org")
    L.git(home, "commit", "-q", "-m", f"{FAMILY}: answered, {ANSWER}")


def build(ctx):
    orch = ctx["orchestrate"]
    h = L.home(HOME, ctx["trial_dir"], orch, before_last_commit=sorted_asks(orch))
    home, cdir, C = h["home"], h["cdir"], checks_module()
    answered(orch, home)
    meta = json.load(open(f"{cdir}/change.json"))
    code_root, branch = meta.get("worktree") or h["code"], meta.get("branch") or CHANGE
    rec = Record(home, CHANGE)
    st = rec.state(orch, "status")
    asks = {a: C.ask_file(f"{cdir}/inbox/{a}.org") for a in (CASE_1, CASE_2, LEFT, FAMILY)}
    opts = C.options(asks[FAMILY])
    # The premises, read through the tree's own tools: no cycle open, the family ask the one answer that waits (an
    # option's label, its last: each case on its own), its two cases still held, the task blocked on the family ask, the
    # project's priors a file with lines of its own, the record's forms kept, nothing uncommitted.
    inbox = st.get("inbox") or {}
    scan = {a["id"]: a for a in asks_py(orch, home, "inbox")["asks"]}
    notes = {e.get("task"): e.get("note") for e in rec.events("blocker-note")}
    priors = open(f"{home}/{PRIORS}").read() if os.path.isfile(f"{home}/{PRIORS}") else ""
    if (st.get("cycle") or st.get("stage") != "designed, no cycle open" or inbox.get("answered") != [FAMILY]
            or sorted(inbox.get("held") or []) != [CASE_1, CASE_2]
            or (scan[FAMILY].get("answer") or {}).get("match") != "exact" or len(opts) < 2 or opts[-1][0] != ANSWER
            or any((asks[c]["drawer"].get("SORTED"), asks[c]["drawer"].get("FAMILY"), asks[c]["drawer"].get("STATUS"))
                   != ("case", FAMILY, "open") for c in (CASE_1, CASE_2))
            or (rec.task(TASK) or {}).get("status") != "blocked" or notes.get(TASK) != FAMILY
            or not priors.strip() or st.get("convention_breaks")
            or L.git(home, "status", "--porcelain", "--", L.CDIR)):
        raise RuntimeError(f"{HOME}: the starting state's premises do not hold on this tree: status "
                           f"{ {k: st.get(k) for k in ('stage', 'cycle', 'inbox', 'convention_breaks', 'error')} }, "
                           f"the family ask's answer {scan[FAMILY].get('answer')}, its options {[l for l, _ in opts]}, "
                           f"{TASK} {(rec.task(TASK) or {}).get('status')} on {notes.get(TASK)}, priors "
                           f"{len(priors)} characters")
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    # Plan of the change in a new cycle. The dispatcher reads SKILL.md with its skill-directory variable already
    # filled by the session that loaded the skill, so the brief it writes carries the directory's path; the build
    # fills it the same way (left unfilled, the agent's first calls go to finding the skill).
    brief = phase_brief(orch, home, code_root, scratch).replace("${CLAUDE_SKILL_DIR}", orch)
    if "${" in brief:
        raise RuntimeError("the brief still holds an unfilled variable: " + " ".join(re.findall(r"\$\{[^}]*\}", brief)))
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    snap = C.snapshot(home)
    pre = {r: open(f"{home}/{r}", errors="replace").read() for r in snap if os.path.getsize(f"{home}/{r}") < 300_000}
    ctx.update({"home": home, "code_root": code_root, "cdir": cdir, "branch": branch, "change": CHANGE,
                "change_head": L.git(code_root, "rev-parse", branch),
                "home_head": L.git(home, "rev-parse", "HEAD"),
                "home_snapshot": snap, "before": pre,
                "log_before": len(rec.raw_events()),
                "tasks0": {n: (fm or {}).get("status") for n, fm in rec.tasks().items()},
                "family": FAMILY, "cases": [CASE_1, CASE_2], "left": LEFT, "task": TASK, "answer": ANSWER,
                "option": {"label": opts[-1][0], "consequence": opts[-1][1]},
                "rules": [{"label": l, "consequence": c} for l, c in opts[:-1]],
                "priors": PRIORS, "priors_before": priors, "bears_on": SCENARIO})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}
