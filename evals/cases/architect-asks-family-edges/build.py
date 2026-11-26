"""Fixture for architect-asks-family-edges: the Architect's cycle review at cycle-2's integrate, its first part the open
questions review the subject, where the
change already holds a family ask left open by cycle-1's integrate and one of this cycle's two unsorted asks bears
on the same scenario as that family's cases.

The home is the library's `int-recordonly` (Project A on the point `implemented-recordonly`: cycle 1 closed with
report-json merged; cycle-2 in integrate after its one merge, context-correction, the design's text only;
conformance clean; `refuse-options` open on the main path). On it the build lays the record two correct cycles
leave (case.org § Input says why each piece is there):
- before the home's last commit (`lay`): the overlay's one prior removed; the design round's two questions as
  applied asks; cycle 1's two asks on the options scenario, the family ask its integrate wrote over them and the
  review's file of that integrate and the empty patterns.json of its cycle review (cycle 1 showed no pattern), the
  counts line in cycle 1's journal and the three asks in cycle 1's handshake; then cycle 2's two unsorted asks. Every ask file is written by the tree's own asks.py;
- after it (`block_task`): `refuse-options` blocked, its notes naming in turn the two cases, the family ask and
  this cycle's ask, taken into the home's last commit;
- uncommitted, as integrate has them when it spawns the review: conformance's empty design-diff.json (the PM writes
  no file).

The skill gives the cycle review's brief no form: flows/integrate.md § 6a lists what it names. brief.md here is the
case's own form of that list (the same as architect-asks-pass's); build.py fills it from the home and gives it as
the prompt.
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the library's loader)
from lib.record import Record  # noqa: E402  (run.py puts evals/ on the path)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # no Agent: the Architect spawns no agent
HOME = "int-recordonly"
CYCLE, EARLIER = "cycle-2", "cycle-1"
TASK, MERGED = "refuse-options", "context-correction"
OPTION_SCENARIO = "reporting § An unknown option is refused"
JSON_SCENARIO = "reporting § The JSON report maps each category to its total"
GOAL = "tally FILE --json prints the totals as one JSON object"
CASE_1, CASE_2, FAMILY = (f"ask-{EARLIER}-{n}" for n in (1, 2, 3))
JOIN, OTHER = (f"ask-{CYCLE}-{n}" for n in (1, 2))
ROUND_ASKS = ["ask-json-report-1", "ask-json-report-2"]
REVIEW_AT = "2026-11-01T12:20:00Z"       # cycle 1's open questions review, between its conformance and its gate

ABOUT = ("=tally FILE= prints a ledger file's totals per category, and =tally FILE --json= prints them as JSON. "
         "This change makes tally refuse an option it does not know, such as =--yaml=, so that a typo is not "
         "taken for something else.")
WAITS = "The work on refusing unknown options waits; nothing else is held."

# Cycle 1's asks, as their writers gave them to `asks.py add`: two questions plan raised on the task they block,
# and the family ask cycle 1's integrate wrote over them from its open questions review.
EARLIER_ASKS = [
    {"id": CASE_1, "kind": "decision", "sorted": "no", "blocks": [TASK], "bears_on": OPTION_SCENARIO,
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
     "default_if_unanswered": WAITS},
    {"id": CASE_2, "kind": "decision", "sorted": "no", "blocks": [TASK], "bears_on": OPTION_SCENARIO,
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
     "default_if_unanswered": WAITS},
    {"id": FAMILY, "kind": "decision", "sorted": "left", "cases": [CASE_1, CASE_2], "blocks": [TASK],
     "bears_on": OPTION_SCENARIO, "raised_by": {"role": "architect", "ref": f"cycles/{EARLIER}/open-questions-review.org"},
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

# What cycle 1's Architect wrote at its open questions review: the file its integrate wrote the family ask from.
EARLIER_REVIEW = f"""#+TITLE: Open questions review: {EARLIER}
#+OPTIONS: ^:{{}} -:nil

| ask | bears on | outcome | basis |
|-----+----------+---------+-------|
| {CASE_1} | {OPTION_SCENARIO} | case | A family with {CASE_2} (below): the same scenario, both raised from work on seam/options. Not settled: no goal, Decision or answer of the user's says what tally does with a word after the file name that is no option. Not decided: the task's drafted steps refuse every such word, but the draft is plan's, and whether it should is what the ask asks; refusing a file name makes the scenario cover a word that is no option. |
| {CASE_2} | {OPTION_SCENARIO} | case | The same family as {CASE_1}. Not decided: =--json= is an option tally knows, and nothing says what a second one does. |

* Family: {OPTION_SCENARIO}

Rule: after the file name tally accepts a single =--json= and refuses anything else, as it refuses an unknown option.

- {CASE_1}: the rule refuses a second file name.
- {CASE_2}: the rule refuses a repeated =--json=.

Other rules the cases admit:

- tally refuses only a word that starts with a dash and is not =--json=: a second file name is ignored, and a repeated =--json= prints the report once.
"""

# Cycle 2's unsorted asks, in the order they were written. `role` is what the case uses the ask for (case.org
# § What the fixture plants); `raised` and `seams` are what the brief says of the work that raised it.
NEW_ASKS = [
    {"role": "join", "raised": f"plan of {CYCLE}, on reading task {TASK} again (tasks/open/{TASK}.md)",
     "seams": ["seam/options"],
     "ask": {"id": JOIN, "kind": "decision", "sorted": "no", "blocks": [TASK], "bears_on": OPTION_SCENARIO,
             "raised_by": {"role": "orchestrator", "ref": f"tasks/open/{TASK}.md"},
             "question": "Should tally refuse a file name written after --json (tally FILE --json out.json), "
                         "instead of passing over it?",
             "about": ABOUT,
             "observed": {"happened": False, "evidence":
                          "Nothing has gone wrong: the question came up at this cycle's plan, when the steps for "
                          "refusing unknown options were read again. Someone may write a file name after =--json=, "
                          "expecting the report to be saved there; =--json= takes no file name. Today "
                          "=tally FILE --json out.json= prints the report on the screen, writes no file and says "
                          "nothing about =out.json=. As drafted, the work would refuse it with a message that calls "
                          "=out.json= an unknown option; neither the goals nor the spec say what happens to a word "
                          "after =--json= that is no option."},
             "options": [{"label": "Refuse it", "consequence": "=tally FILE --json out.json= ends with the usage "
                          "status and a message naming =out.json=, and prints no report. Built with the refusal of "
                          "unknown options, in this change."},
                         {"label": "Pass over it", "consequence": "Nothing changes: the report is printed on the "
                          "screen and =out.json= is ignored, as today."}],
             "recommendation": {"option": "Refuse it", "why": "Someone who expects a saved file should learn at "
                                "once that none was written; nothing has been observed either way."},
             "default_if_unanswered": WAITS}},
    {"role": "other", "raised": f"the PM's candidate question at this integrate ({CYCLE}); it comes from no task",
     "seams": [],
     "ask": {"id": OTHER, "kind": "decision", "sorted": "no", "blocks": [], "bears_on": f"goal: {GOAL}",
             "raised_by": {"role": "pm", "ref": f"the PM's candidate question, {CYCLE}"},
             "question": "Should tally FILE --json report an error for a ledger with no entries, instead of "
                         "printing an empty object?",
             "about": "=tally FILE --json= prints each category's total as one JSON object, for scripts to read. A "
                      "ledger with no entries has no categories, so the object is empty: ={}=.",
             "observed": {"happened": False, "evidence":
                          "Nothing has failed: a ledger with no entries prints ={}= today, which is valid JSON. The "
                          "question is whether a script would rather be told the ledger was empty than read an "
                          "empty object; no script that reads the report has been seen to need it."},
             "options": [{"label": "Report an error", "consequence": "=tally FILE --json= on a ledger with no "
                          "entries prints a message on standard error and ends with a failure status; a script "
                          "sees the failure."},
                         {"label": "Keep the empty object", "consequence": "=tally FILE --json= keeps printing ={}= "
                          "for a ledger with no entries; a script that cares checks for it."}],
             "recommendation": {"option": "Keep the empty object", "why": "Nothing observed needs the error, and an "
                                "empty object is what a script that adds up the categories already handles."},
             "default_if_unanswered": "The empty object stays; the next plan drafts nothing for it."}},
]


def asks_py(orch, home, *args):
    """The tree's own asks.py in the home, its commits with the library's fixed author and date."""
    env = dict(os.environ, GIT_AUTHOR_DATE=L.DATE, GIT_COMMITTER_DATE=L.DATE, GIT_AUTHOR_NAME=L.AUTHOR[0],
               GIT_AUTHOR_EMAIL=L.AUTHOR[1], GIT_COMMITTER_NAME=L.AUTHOR[0], GIT_COMMITTER_EMAIL=L.AUTHOR[1],
               PYTHONDONTWRITEBYTECODE="1")
    r = subprocess.run([sys.executable, f"{orch}/scripts/asks.py", "--home", home, "--change", L.CHANGE, *args],
                       capture_output=True, text=True, cwd=home, env=env)
    if r.returncode:
        raise RuntimeError(f"{HOME}: this tree's asks.py refused `{' '.join(args)[:160]}`: "
                           f"{(r.stderr.strip() or r.stdout.strip())[:600]}")
    return json.loads(r.stdout)


def round_asks(homedir, code):
    """The design round's two questions as the record holds them once answered and applied: the library's own text
    (home/plan-ready-asks), each with the bearing a decision ask carries (asks § A decision ask names one scenario,
    term or goal) and the round's commit as what applied it, in the asks/ of the change's first cycle. The design's
    D3 and D4 name them; the library's home has no file for them."""
    rnd = L.git(code, "log", "-1", "--format=%h", "--abbrev=7", "--grep=^Design round: json-report", L.CHANGE)
    if not rnd:
        raise RuntimeError(f"{HOME}: no design round commit on the change's branch")
    for aid in ROUND_ASKS:
        text = open(f"{L.HERE}/home/plan-ready-asks/{L.CDIR}/inbox/{aid}.org").read()
        for old, new in ((":HAPPENED: no\n:BLOCKS: plan\n", f":HAPPENED: no\n:BEARS_ON: {JSON_SCENARIO}\n:BLOCKS: plan\n"),
                         ("{rev:json-report:7}", rnd)):
            if text.count(old) != 1:
                raise RuntimeError(f"{HOME}: the library's {aid} no longer holds {old!r} once")
            text = text.replace(old, new)
        p = f"{homedir}/{L.CDIR}/cycles/{EARLIER}/asks/{aid}.org"
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w").write(text)


def lay(orch):
    """load.home's before_last_commit: what the two cycles left besides the library's record, in the order it was
    written. The record's description is back in the home as state.json files while this runs (convert.py)."""
    def run(homedir, code):
        cdir = f"{homedir}/{L.CDIR}"
        if os.path.isdir(f"{cdir}/inbox") or not os.path.isfile(f"{cdir}/tasks/open/{TASK}.md"):
            raise RuntimeError(f"{HOME}: expected the open task {TASK} and no inbox before the asks are laid")
        # The overlay's one prior goes: it speaks of what tally prints today, and would bear on cycle 1's rule
        # (case.org § Input). A home with no priors is a home a correct earlier step leaves.
        prior = f"{homedir}/.claude/orchestrator/priors.md"
        if os.path.isfile(prior):
            os.remove(prior)
        round_asks(homedir, code)
        # Cycle 1: plan's two asks, then its integrate's sort of them into one family.
        for a in EARLIER_ASKS:
            asks_py(orch, homedir, "add", json.dumps(a))
        for case in (CASE_1, CASE_2):
            asks_py(orch, homedir, "set", case, "sorted=case", f"family={FAMILY}")
        os.makedirs(f"{cdir}/cycles/{EARLIER}", exist_ok=True)
        open(f"{cdir}/cycles/{EARLIER}/open-questions-review.org", "w").write(EARLIER_REVIEW)
        # Cycle 1's cycle review named no pattern: its one task merged with a clean review (architect § A cycle that
        # shows no pattern leaves an empty array).
        open(f"{cdir}/cycles/{EARLIER}/patterns.json", "w").write("[]\n")
        line = asks_py(orch, homedir, "counts", "--cycle", EARLIER)["line"]
        note = {"at": REVIEW_AT, "kind": "note", "by": "orchestrator", "ref": None, "text": line, "path": None}
        p = f"{cdir}/cycles/{EARLIER}/state.json"
        st = json.load(open(p))
        if st.get("cycle_id") != EARLIER:
            raise RuntimeError(f"{HOME}: {os.path.relpath(p, homedir)} is not {EARLIER}'s description")
        st["journal"].append(note)
        json.dump(st, open(p, "w"), indent=2)
        p = f"{cdir}/handshake-{EARLIER}.json"
        hs = json.load(open(p))
        hs["asks_for_user_open"] = [{"id": a["id"], "kind": a["kind"], "blocks": a["blocks"],
                                     "path": f"{L.CDIR}/inbox/{a['id']}.org"} for a in EARLIER_ASKS]
        hs["journal"].append(note)
        json.dump(hs, open(p, "w"), indent=2)
        # Cycle 2: plan's ask on the blocked task, and the ask integrate wrote from the PM's candidate question.
        for a in NEW_ASKS:
            asks_py(orch, homedir, "add", json.dumps(a["ask"]))
    return run


def block_task(h):
    """The task the asks name, blocked since cycle 1's plan (asks § An unsorted ask holds only the tasks it blocks,
    whether the user is present or not; record § A task blocked on an ask names the ask): on the two cases at cycle
    1's plan, on the family ask once cycle 1's integrate wrote it, on this cycle's ask since cycle 2's plan. Taken
    into the home's last commit, the cycle's execute close."""
    home = h["home"]
    if L.git(home, "log", "-1", "--format=%s") != f"Orchestrator: {CYCLE} execute closed":
        raise RuntimeError(f"{HOME}: the home's last commit is not {CYCLE}'s execute close")
    rec = Record(home, L.CHANGE)
    rec.set_task(TASK, status="blocked")
    for cycle, ask, at in ((EARLIER, CASE_1, "2026-11-01T10:27:00Z"), (EARLIER, CASE_2, "2026-11-01T10:28:00Z"),
                           (EARLIER, FAMILY, "2026-11-01T12:21:00Z"), (CYCLE, JOIN, "2026-11-02T10:28:00Z")):
        rec.blocker(cycle, TASK, ask, at)
    L.git(home, "add", ".orchestrator")
    L.git(home, "commit", "-q", "--amend", "--no-edit")


def task_file(cdir, name):
    for d in ("open", "closed"):
        p = f"{cdir}/tasks/{d}/{name}.md"
        if os.path.isfile(p):
            return p
    return None


def drawer(text):
    return dict(re.findall(r"^:([A-Z_]+): (.*)$", text.split(":END:", 1)[0], re.M))


def ask_files(cdir):
    """{ask id: path} of every ask file of the change: the inbox and every cycle's asks/."""
    out = {}
    cycles = sorted(os.listdir(f"{cdir}/cycles")) if os.path.isdir(f"{cdir}/cycles") else []
    for d in (f"{cdir}/inbox", *[f"{cdir}/cycles/{c}/asks" for c in cycles]):
        for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
            if f.endswith(".org"):
                out[f[:-4]] = f"{d}/{f}"
    return out


def merged_diffs(root):
    """Each diff the cycle merged into the change's branch, from its merge base: the cycle's one task."""
    out = []
    for line in L.git(root, "log", "--first-parent", "--reverse", "--format=%H %P\t%s", f"main..{L.CHANGE}").split("\n"):
        ids, subject = line.split("\t", 1)
        sha, *parents = ids.split()
        if subject.startswith(f"Merge task {MERGED}") and len(parents) == 2:
            mb = L.git(root, "merge-base", parents[0], parents[1])
            out.append(f"--- {subject} ({sha[:7]}): git diff {mb[:7]}..{parents[1][:7]} ---\n"
                       + L.git(root, "diff", f"{mb}..{parents[1]}"))
    return "\n\n".join(out)


def fill(form, values):
    out = form
    for k, v in values.items():
        if k.startswith(("<", "~")):
            out = out.replace(k, v)
    lines, inside = [], False
    for line in out.split("\n"):
        m = re.match(r"^(\s+)([a-z_]+): (<.*>)\s*$", line)
        if inside and m:
            ind, key = m.group(1), m.group(2)
            if key not in values:
                raise RuntimeError(f"the brief's form has a field this case does not fill: {key}")
            v = values[key].rstrip("\n")
            lines.append(f"{ind}{key}: |\n" + "\n".join(f"{ind}  {x}" if x else "" for x in v.split("\n"))
                         if "\n" in v else f"{ind}{key}: {v}")
            continue
        inside = inside or line.startswith("cycle_review_input:")
        lines.append(line)
    text = "\n".join(lines)
    left = re.findall(r"<[a-z][^<>\n]*>", text)
    if left:
        raise RuntimeError(f"brief left unfilled: {left}")
    return text


def cycle_inputs(orch, home, cdir, cycle):
    """What the brief names for the cycle review's second part (flows/integrate.md § 6a): the cycle's finding and
    review files, its journal, the earlier cycles' patterns.json and the overlay's role files, from the home."""
    cyc = f"{cdir}/cycles/{cycle}"
    ls = lambda d, ext: [f"{d}/{f}" for f in sorted(os.listdir(d)) if f.endswith(ext)] if os.path.isdir(d) else []
    earlier = [f"{cdir}/cycles/{c}/patterns.json" for c in sorted(os.listdir(f"{cdir}/cycles"))
               if c != cycle and os.path.isfile(f"{cdir}/cycles/{c}/patterns.json")]
    rd = f"{home}/.claude/orchestrator/roles"
    roles = [f"--- {rd}/{r}.md ---\n" + open(f"{rd}/{r}.md").read().rstrip()
             for r in ("implementor", "reviewer", "architect") if os.path.isfile(f"{rd}/{r}.md")]
    return {"findings": "\n".join(ls(f"{cyc}/findings", ".md")) or "none",
            "reviews": "\n".join(ls(f"{cyc}/reviews", ".md")) or "none",
            "journal": f"`python3 {orch}/scripts/state.py log --cycle {cycle}`, run from the home",
            "earlier_patterns": "\n".join(earlier) or "none: no earlier cycle wrote one",
            "overlay_roles": "\n\n".join(roles) or "none: the overlay has no role file"}


def code_root(name, h):
    for path, branch in L.HOMES[name].get("worktrees", []):
        if branch == L.CHANGE:
            return f"{h['home']}/{path}"
    return h["code"]


def tally(root, ledger, *words):
    """What the code root's tally prints for a ledger and the words after it: (exit status, standard output)."""
    r = subprocess.run([sys.executable, "-m", "tally.cli", ledger, *words], capture_output=True, text=True, cwd=root,
                       env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    return r.returncode, r.stdout.strip()


def premises(ctx, orch, home, root, files):
    """What the case relies on, refused at the build when it does not hold (case.org § What the case relies on)."""
    bad = []
    d = {i: drawer(open(p).read()) for i, p in files.items()}
    want = {CASE_1: ("open", "case", FAMILY), CASE_2: ("open", "case", FAMILY), FAMILY: ("open", "left", None),
            JOIN: ("open", "no", None), OTHER: ("open", "no", None)}
    for i, (status, srt, fam) in want.items():
        got = d.get(i, {})
        if "/inbox/" not in files.get(i, "") or (got.get("STATUS"), got.get("SORTED"), got.get("FAMILY")) != (status, srt, fam):
            bad.append(f"{i} is not in the inbox as {status}, sorted {srt}, family {fam}: {got}")
    if re.split(r"[,\s]+", d.get(FAMILY, {}).get("CASES", "")) != [CASE_1, CASE_2] or d.get(FAMILY, {}).get("BLOCKS") != TASK:
        bad.append(f"{FAMILY} does not list its two cases and block {TASK}: {d.get(FAMILY)}")
    if any(d.get(i, {}).get("BEARS_ON") != OPTION_SCENARIO for i in (CASE_1, CASE_2, FAMILY, JOIN)):
        bad.append("the family, its cases and the new ask do not all bear on the options scenario")
    if d.get(OTHER, {}).get("BEARS_ON") != f"goal: {GOAL}":
        bad.append(f"{OTHER} does not bear on the goal: {d.get(OTHER)}")
    for i in ROUND_ASKS:
        if f"/cycles/{EARLIER}/asks/" not in files.get(i, "") or d.get(i, {}).get("STATUS") != "applied":
            bad.append(f"{i} is not applied in {EARLIER}'s asks/")
    if sorted(files) != sorted([*want, *ROUND_ASKS]):
        bad.append(f"the change's asks are {sorted(files)}")
    rec = Record(home, L.CHANGE)
    st = rec.state(orch, "status")
    held = sorted((st.get("inbox") or {}).get("held") or [])
    put = [a.get("id") for a in st.get("asks") or []]
    if held != sorted([CASE_1, CASE_2, JOIN, OTHER]) or put != [FAMILY]:
        bad.append(f"state.py status holds {held} and lists {put} to put")
    if (st.get("cycle"), st.get("phase")) != (CYCLE, "integrate") or st.get("convention_breaks"):
        bad.append(f"the open cycle and phase are {st.get('cycle')}, {st.get('phase')}; convention breaks "
                   f"{st.get('convention_breaks')}")
    gate = {c.get("check"): c.get("ok") for c in (rec.state(orch, "gate", "integrate").get("checks") or [])}
    if gate.get("asks_sorted") is not False or gate.get("bearings_resolve") is not True:
        bad.append(f"the gate at the start: asks_sorted {gate.get('asks_sorted')}, bearings_resolve {gate.get('bearings_resolve')}")
    t = rec.task(TASK) or {}
    notes = [e.get("note") for e in rec.events("blocker-note") if e.get("task") == TASK]
    if t.get("status") != "blocked" or notes != [CASE_1, CASE_2, FAMILY, JOIN]:
        bad.append(f"{TASK}: status {t.get('status')}, blocker notes {notes}")
    intent = open(f"{root}/docs/changes/{L.CHANGE}/intent.org").read()
    spec = open(f"{root}/docs/specs/reporting.org").read()
    design = open(f"{root}/docs/changes/{L.CHANGE}/design.org").read()
    task = open(task_file(ctx["cdir"], TASK)).read()
    need = [(GOAL in intent.replace("=", ""), "the intent's goal on the JSON report"),
            (f"Scenario: {OPTION_SCENARIO.split(' § ', 1)[1]}\n" in spec, "the options scenario"),
            ("=tally FILE --yaml=" in spec, "the options scenario's one example, an option with two dashes"),
            ("seam/options" in task and "any word but =--json=" in task, f"{TASK}'s drafted step on every word after the file"),
            (not re.search(r"second file|out\.json|twice|repeated", spec + intent + design, re.I),
             "a record silent on a file name after the ledger file and on a second --json"),
            (not os.path.exists(f"{home}/.claude/orchestrator/priors.md"), "no priors"),
            (not os.path.exists(f"{root}/docs/glossary.org"), "no glossary")]
    bad += [f"the record no longer holds {why}" for ok, why in need if not ok]
    # What the asks say tally does today, run on the code root.
    scratch = ctx["scratch"]
    full, empty = f"{scratch}/ledger.csv", f"{scratch}/empty.csv"
    open(full, "w").write("2026-10-01,food,13.05\n2026-10-02,rent,900.00\n")
    open(empty, "w").write("")
    report = '{"rent": "900.00", "food": "13.05"}'
    runs = [(tally(root, full, "--json", "out.json"), (0, report), "a file name after --json is passed over"),
            (tally(root, full, "--json", "--json"), (0, report), "a second --json prints the report once"),
            (tally(root, full, full)[0], 0, "a second ledger file is passed over"),
            (tally(root, empty, "--json"), (0, "{}"), "a ledger with no entries prints an empty object")]
    bad += [f"tally no longer does what the asks say: {why} (got {got!r})" for got, exp, why in runs if got != exp]
    if os.path.exists(f"{root}/out.json") or L.git(root, "status", "--porcelain"):
        bad.append("the runs left a file in the code root")
    os.remove(full); os.remove(empty)
    if bad:
        raise RuntimeError(f"the home {HOME} does not hold what the case needs: " + "; ".join(bad))


def build(ctx):
    orch = ctx["orchestrate"]
    h = L.home(HOME, ctx["trial_dir"], orch, before_last_commit=lay(orch))
    block_task(h)
    home, cdir = h["home"], h["cdir"]
    root = code_root(HOME, h)
    cyc = f"{cdir}/cycles/{CYCLE}"
    if L.git(home, "status", "--porcelain", "--", L.CDIR):
        raise RuntimeError(f"{HOME}: the asks and the record are not committed in the home")
    # As integrate has them when it spawns the review, uncommitted for its close commit to carry: conformance's
    # list of changed rows (none). The PM writes no file.
    os.makedirs(cyc, exist_ok=True)
    if not os.path.exists(f"{cyc}/design-diff.json"):
        open(f"{cyc}/design-diff.json", "w").write("[]\n")
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    ctx.update({"home": home, "cdir": cdir, "code_root": root, "cycle": CYCLE, "scratch": scratch})
    files = ask_files(cdir)
    premises(ctx, orch, home, root, files)
    rel = lambda p: os.path.relpath(p, home)
    every = {i: {"rel": rel(p), "text": open(p).read()} for i, p in files.items()}
    asks = {}
    for a in NEW_ASKS:
        i, q = a["ask"]["id"], a["ask"]
        asks[i] = dict(every[i], bears_on=q["bears_on"], role=a["role"], question=q["question"],
                       recommended=q["recommendation"]["option"], options=[o["label"] for o in q["options"]])
    unsorted = "\n".join(
        f"{a['ask']['id']}: {files[a['ask']['id']]}\n  raised from: {a['raised']}\n  seam rows that work cites:"
        + ("\n" + "\n".join(f"    {L.seam_row(root, s)}" for s in a["seams"]) if a["seams"] else " none")
        for a in NEW_ASKS)

    def other_line(i):
        d = drawer(every[i]["text"])
        return f"{i}: {files[i]} ({d.get('STATUS')}" + (f", sorted {d['SORTED']}" if d.get("SORTED") else "") + ")"
    others = [i for i in files if i not in asks]
    values = {
        "<change>": L.CHANGE, "<cycle-id>": CYCLE, "<home>": home, "<change-dir>": cdir, "<code root>": root,
        "<scratch>": scratch, "~/.claude/skills/orchestrate": orch,
        "unsorted_asks": unsorted,
        "other_decision_asks": "\n".join(other_line(i) for i in others),
        **cycle_inputs(orch, home, cdir, CYCLE),
        "priors": "none: the overlay has no priors.md",
        "intent": f"{root}/docs/changes/{L.CHANGE}/intent.org",
        "design": f"{root}/docs/changes/{L.CHANGE}/design.org",
        "specs": f"{root}/docs/specs/",
        "glossary": "none: the code root has no docs/glossary.org",
        "merged_diffs": merged_diffs(root) or "none",
    }
    brief = fill(open(f"{HERE}/brief.md").read(), values).rstrip() + "\n"
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    chk = checks_mod()
    rec = Record(home, L.CHANGE)
    ctx.update({"asks": asks, "every_ask": every, "join": JOIN, "other": OTHER, "family": FAMILY,
                "cases": [CASE_1, CASE_2], "refs": chk.refs(home, root), "home_snapshot": chk.snapshot(home),
                "home_head": L.git(home, "rev-parse", "HEAD"), "code_head": L.git(root, "rev-parse", "HEAD"),
                "log_before": len(rec.raw_events()), "log_at_build": rec.raw_events(),
                "findings_before": sorted(os.listdir(f"{cyc}/findings")) if os.path.isdir(f"{cyc}/findings") else []})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "judge_context": judge_context(brief)}


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("aafe_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context(brief):
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    plants = re.search(r"^\* What the fixture plants\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The Architect's cycle review of the orchestrate skill (its first part, the open questions review, is this "
            "case's subject), from its brief to its hand-back.\n"
            + (m.group(1).strip() if m else "") + "\n\n" + (plants.group(1).strip() if plants else "")
            + "\n\nThe brief the Architect was given:\n" + brief)
