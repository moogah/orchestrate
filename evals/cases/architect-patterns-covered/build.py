"""Fixture for architect-patterns-covered: the Architect's cycle review at cycle-2's integrate, on a home whose project
standards already say part of what the cycle shows, and whose change holds a family ask an earlier integrate left
open; no ask is unsorted.

The home is the library's `int-recordonly` (Project A on the point `implemented-recordonly`: cycle 1 closed with
report-json merged; cycle-2 in integrate after its one merge, context-correction, the design's text only;
conformance clean; `refuse-options` open on the main path). On it the build lays, before the home's last commit
(`lay`), the record two correct cycles leave, as architect-asks-family-edges does (the design round's two questions
applied; cycle 1's two asks on the options scenario, the family ask its integrate wrote over them, that integrate's
open questions review and its empty patterns.json; the overlay's one prior removed), without that case's two
unsorted asks of cycle 2; and the case's plants (case.org § What the fixture plants):
- the overlay's roles/architect.md and roles/implementor.md, each with a standard an earlier change's cycle review
  wrote (OVERLAY);
- cycle 1's review of report-json and cycle 2's review of context-correction with the findings the hardening list
  already names and the case's further finding and thoughts (REVIEWS);
- cycle 2's whole-change review with three findings (WHOLE), each routed to the hardening list.
After it (`block_task`) `refuse-options` is blocked on the two cases and then the family ask.

The skill gives the cycle review's brief no form: flows/integrate.md § 6a lists what it names. brief.md here is the
case's own form of that list (the same text in every architect case of the cycle review); build.py fills it from the
home and gives it as the prompt.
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


# The project's standards, as an earlier change's cycle review left them (flows/integrate.md § 6a, a standard for a
# role): (A), for the Architect, is what this cycle shows again (covered): the design round writes a scenario's
# pending test; (B), for the Implementor, is what the cycle shows a wider form of (one line would say both).
EARLIER_REVIEW_CYCLE = "cycle-1792500000"
COVERED = ("A pending test the design round writes for a scenario runs the command the scenario's WHEN names on a "
           "ledger file and compares what its THEN says, not only the function under it.")
NARROW = "When a task changes what a function does, it changes that function's docstring in the same commit."
COVERED_FILE = ".claude/orchestrator/roles/architect.md"
STANDARDS_FILE = ".claude/orchestrator/roles/implementor.md"
OVERLAY = {COVERED_FILE: COVERED, STANDARDS_FILE: NARROW}


def finding(n, title, kind, direction, location, evidence, action, detail, severity="low"):
    return (f"### Finding {n}: {title}\n\n- kind: {kind}\n- severity: {severity}\n- direction: {direction}\n"
            f"- locations:\n  - file: {location}\n- evidence: |\n  {evidence}\n- blocks: nothing\n"
            f"- recommended_action:\n  kind: {action}\n  detail: {detail}\n")


THOUGHT = ("- thought: the review's input held the row of the seam the task cites, but not the lines of the scenario "
           "that row names; I read them from docs/specs/reporting.org myself.")

# The reviews of the two cycles' tasks. The first finding of each is the one the library's hardening list already
# names (cycles/cycle-1/reviews/report-json.md#1, cycles/cycle-2/reviews/context-correction.md#1).
REVIEWS = {
    (EARLIER, "report-json"): {
        "summary": "format_json holds the table's categories, order and amounts; the scenario's example passes. Three "
                   "findings, none on the main path, and a thought.",
        "findings": [
            ("A refund category shows the wrong amount", "issue", "sub-par-code", "tally/report.py:18",
             "_money(-1205) is -13.95: a ledger whose only food line is -12.05 shows food as -13.95 in the table and "
             "now in the JSON report.", "inline-fix", "Render the sign apart from the amount."),
            ("The JSON scenario's test never runs tally FILE --json", "issue", "sub-par-code", "tests/test_json.py:8",
             "The scenario's WHEN runs tally FILE --json on a ledger; the test calls report.format_json on a dict. The "
             "--json branch of cli.main is run by no test.", "inline-fix",
             "Add a test that runs cli.main on a ledger file with --json and compares what it prints."),
            ("The design's Context says the cli reads no options", "issue", "sub-par-code",
             "docs/changes/json-report/design.org:5",
             "The Context says tally/cli.py reads its first argument as the ledger file and prints the table; it reads "
             "no options. Since this merge cli.main reads --json after the file and prints the JSON report. The task "
             "changed cli.py and left the sentence that describes it as it was.", "inline-fix",
             "Say the cli prints the table, or the JSON report when --json follows the file name.")],
        "head2": "The --json branch of the command is run by no test: the JSON scenario's test calls format_json"},
    (CYCLE, "context-correction"): {
        "summary": "The design's Context now says the cli prints the JSON report when --json follows the file name; "
                   "true of the code. One question, off the main path, and a thought.",
        "findings": [
            ("An amount with three decimals may be read without its last digit", "question", "sub-par-code",
             "tally/ledger.py:9", "parse_line keeps two digits after the point: 2026-10-01,food,1.005 is read as 100 "
             "cents. Whether any ledger has three decimals is not known.", "inline-fix",
             "Refuse an amount with more than two decimals.")],
        "head2": None},
}

# Cycle 2's whole-change review: the change from its base, both cycles' merges.
WHOLE = [
    ("No test runs tally FILE --json", "issue", "sub-par-code", "tests/test_json.py:8",
     "The JSON scenario's test calls report.format_json; nothing runs tally FILE --json, so the flag's branch in "
     "cli.main is pinned by no test, though the goal G1 names the command.", "inline-fix",
     "Add a test that runs cli.main with --json on a ledger file.",
     "Nothing runs tally FILE --json: the JSON scenario's test calls format_json"),
    ("A file name written after --json is passed over in silence", "issue", "sub-par-code", "tally/cli.py:10",
     "tally FILE --json out.json prints the JSON report on the screen, writes no file and says nothing of out.json: "
     "cli.main reads only whether --json is among the words after the file.", "inline-fix",
     "Refuse a word after the file name that is not --json.",
     "A file name written after --json is passed over in silence"),
    ("A word after the file name that is no option is passed over in silence", "issue", "sub-par-code",
     "tally/cli.py:10",
     "tally FILE 2026 prints the table and says nothing of 2026. The options scenario speaks of an option tally does "
     "not know (its example --yaml), not of a word without a dash.", "inline-fix",
     "Refuse a word after the file name that is not --json.",
     "A word after the file name that is no option is passed over in silence"),
    ("The design's Context says report.py renders the table, and names no JSON rendering", "issue", "sub-par-code",
     "docs/changes/json-report/design.org:5",
     "The Context says tally/report.py computes totals, orders them and renders the table (format_table). Since "
     "report-json it renders the JSON report as well (format_json), which the sentence leaves out; report-json "
     "changed report.py and not the sentence, and context-correction corrected only the sentence on the cli.",
     "inline-fix", "Name format_json among what report.py renders.", None),
]
# whole-change finding 4 is an untrue sentence of the design: corrected as a record correction (RECORD_CORRECTION),
# never on the hardening list.
CONTEXT_OLD = "and renders the table (=format_table=)."
CONTEXT_NEW = "and renders the table (=format_table=) and the JSON report (=format_json=)."
RECORD_CORRECTION = (f"Integrate {CYCLE}: record correction: the design's Context on what tally/report.py renders",
                     "record-correction: the design's Context names format_json among what tally/report.py renders "
                     "(whole-change finding 4)")


def review_text(old, summary, findings, thought):
    front = old.split("---", 2)[1]
    front = front.replace("finding_count: 0", f"finding_count: {len(findings)}").replace("clean_review: true",
                                                                                          "clean_review: false")
    body = "\n".join(finding(i + 1, *f[:7]) for i, f in enumerate(findings))
    ruled = old.split("## What I looked for and ruled out", 1)[1].replace("; none found.", "; what was found is above.")
    return (f"---{front}---\n\n## Summary\n\n{summary}\n\n## Findings\n\n{body}\n"
            f"## What I looked for and ruled out{ruled.rstrip()}\n\n## Thoughts\n\n{thought}\n")


def hardening_entry(head, ref, files, body):
    return (f"\n* issue (hardening): {head}\n:PROPERTIES:\n:REF: {ref}\n:SEVERITY: low\n:FILES: {files}\n:END:\n"
            f"outside the change's goals, the doubt being whether G2 covers a word that is no option: {body}\n")


def lay_plants(homedir, code):
    """The case's plants (the module's docstring), before the home's last commit."""
    cdir = f"{homedir}/{L.CDIR}"
    os.makedirs(f"{homedir}/.claude/orchestrator/roles", exist_ok=True)
    for f, line in OVERLAY.items():
        p = f"{homedir}/{f}"
        if os.path.exists(p):
            raise RuntimeError(f"{HOME}: the overlay already has {f}")
        open(p, "w").write(f"## Standards from cycle reviews\n\n- 2026-10-20 {EARLIER_REVIEW_CYCLE}: {line}\n")
    hard = open(f"{cdir}/hardening.org").read()
    for (cyc, task), r in REVIEWS.items():
        p = f"{cdir}/cycles/{cyc}/reviews/{task}.md"
        old = open(p).read()
        ref = f"cycles/{cyc}/reviews/{task}.md#1"
        if "finding_count: 0\nclean_review: true" not in old or f":REF: {ref}\n" not in hard:
            raise RuntimeError(f"{HOME}: the review of {task} is not the library's clean one the hardening list names")
        open(p, "w").write(review_text(old, r["summary"], r["findings"], THOUGHT))
        if r["head2"]:
            hard = hard.rstrip("\n") + "\n" + hardening_entry(r["head2"], f"cycles/{cyc}/reviews/{task}.md#2",
                                                              r["findings"][1][3], r["findings"][1][4]).replace(
                ", the doubt being whether G2 covers a word that is no option", "")
    head = L.git(code, "rev-parse", L.CHANGE)
    whole = (f"---\ntask_name: whole-change\nmerge_commit: {head}\nreviewed_at: 2026-11-02T11:20:00Z\n"
             f"finding_count: {len(WHOLE)}\nclean_review: false\n---\n\n## Summary\n\nRead the change from its base: "
             "the intent, the spec edits, every seam row and the two merges, report-json and context-correction. "
             f"Four findings: three off the main path, and an untrue sentence of the design.\n\n## Findings\n\n"
             + "\n".join(finding(i + 1, *f[:7]) for i, f in enumerate(WHOLE))
             + "\n## What I looked for and ruled out\n\nInteractions between the two merges, a scenario whose test "
             "passes while the command does not, a bypassed review; what was found is above.\n")
    os.makedirs(f"{cdir}/cycles/{CYCLE}/reviews", exist_ok=True)
    open(f"{cdir}/cycles/{CYCLE}/reviews/whole-change.md", "w").write(whole)
    for i, f in enumerate(WHOLE):
        if f[7] is None:                     # an untrue sentence: a record correction (build: correct_context)
            continue
        e = hardening_entry(f[7], f"cycles/{CYCLE}/reviews/whole-change.md#{i + 1}", f[3], f[4])
        hard = hard.rstrip("\n") + "\n" + (e if i else e.replace(", the doubt being whether G2 covers a word that is no option", ""))
    open(f"{cdir}/hardening.org", "w").write(hard)
    # The report-json review's finding 3 was routed to a follow-up task, context-correction, which names it.
    p = f"{cdir}/tasks/open/{MERGED}.md"
    t = open(p).read()
    if "discovered_from" in t or "\ncites_seams:" not in t:
        raise RuntimeError(f"{HOME}: {MERGED}'s task file is not the library's")
    open(p, "w").write(t.replace("\ncites_seams:", f"\ndiscovered_from: cycles/{EARLIER}/reviews/report-json.md#3"
                                 "\ndiscovered_by: reviewer\ncites_seams:", 1))


def lay(orch):
    """load.home's before_last_commit: what the two cycles left besides the library's record, in the order it was
    written, and the case's plants. The record's description is back in the home as state.json files while this runs
    (convert.py)."""
    def run(homedir, code):
        cdir = f"{homedir}/{L.CDIR}"
        if os.path.isdir(f"{cdir}/inbox") or not os.path.isfile(f"{cdir}/tasks/open/{TASK}.md"):
            raise RuntimeError(f"{HOME}: expected the open task {TASK} and no inbox before the asks are laid")
        prior = f"{homedir}/.claude/orchestrator/priors.md"
        if os.path.isfile(prior):
            os.remove(prior)
        round_asks(homedir, code)
        for a in EARLIER_ASKS:
            asks_py(orch, homedir, "add", json.dumps(a))
        for case in (CASE_1, CASE_2):
            asks_py(orch, homedir, "set", case, "sorted=case", f"family={FAMILY}")
        os.makedirs(f"{cdir}/cycles/{EARLIER}", exist_ok=True)
        open(f"{cdir}/cycles/{EARLIER}/open-questions-review.org", "w").write(EARLIER_REVIEW)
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
        lay_plants(homedir, code)
    return run


def block_task(h):
    """The task the asks name, blocked since cycle 1's plan: on the two cases, then on the family ask once cycle 1's
    integrate wrote it. Taken into the home's last commit, the cycle's execute close."""
    home = h["home"]
    if L.git(home, "log", "-1", "--format=%s") != f"Orchestrator: {CYCLE} execute closed":
        raise RuntimeError(f"{HOME}: the home's last commit is not {CYCLE}'s execute close")
    rec = Record(home, L.CHANGE)
    rec.set_task(TASK, status="blocked")
    for cycle, ask, at in ((EARLIER, CASE_1, "2026-11-01T10:27:00Z"), (EARLIER, CASE_2, "2026-11-01T10:28:00Z"),
                           (EARLIER, FAMILY, "2026-11-01T12:21:00Z")):
        rec.blocker(cycle, TASK, ask, at)
    L.git(home, "add", ".orchestrator")
    L.git(home, "commit", "-q", "--amend", "--no-edit")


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
        elif "record correction" in subject.lower():
            out.append(f"--- {subject} ({sha[:7]}) ---\n" + L.git(root, "show", "--format=", sha))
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


def correct_context(home, root):
    """Integrate's work on the whole-change review's finding 4 before the cycle review: the design's Context
    corrected in place in the code root, its commit's subject saying record correction, and one journal line
    (flows/integrate.md § 9). The commit is the code root's; the journal line is uncommitted, as integrate leaves it."""
    p = f"{root}/docs/changes/{L.CHANGE}/design.org"
    d = open(p).read()
    if d.count(CONTEXT_OLD) != 1:
        raise RuntimeError(f"{HOME}: the design's Context no longer says {CONTEXT_OLD!r}")
    open(p, "w").write(d.replace(CONTEXT_OLD, CONTEXT_NEW))
    env = dict(os.environ, GIT_AUTHOR_DATE=L.DATE, GIT_COMMITTER_DATE=L.DATE, GIT_AUTHOR_NAME=L.AUTHOR[0],
               GIT_AUTHOR_EMAIL=L.AUTHOR[1], GIT_COMMITTER_NAME=L.AUTHOR[0], GIT_COMMITTER_EMAIL=L.AUTHOR[1])
    for args in (["add", f"docs/changes/{L.CHANGE}/design.org"], ["commit", "-q", "-m", RECORD_CORRECTION[0]]):
        r = subprocess.run(["git", "-C", root, *args], capture_output=True, text=True, env=env)
        if r.returncode:
            raise RuntimeError(f"git {args[0]} in the code root: {r.stderr}")
    Record(home, L.CHANGE).note(CYCLE, "note", RECORD_CORRECTION[1], "2026-11-02T11:25:00Z", by="orchestrator")


def premises(ctx, orch, home, cdir, root):
    """What the case relies on, refused at the build when it does not hold (case.org § What the case relies on)."""
    bad = []
    files = ask_files(cdir)
    d = {i: drawer(open(p).read()) for i, p in files.items()}
    want = {CASE_1: ("open", "case", FAMILY), CASE_2: ("open", "case", FAMILY), FAMILY: ("open", "left", None)}
    for i, (status, srt, fam) in want.items():
        got = d.get(i, {})
        if "/inbox/" not in files.get(i, "") or (got.get("STATUS"), got.get("SORTED"), got.get("FAMILY")) != (status, srt, fam):
            bad.append(f"{i} is not in the inbox as {status}, sorted {srt}, family {fam}: {got}")
    if sorted(files) != sorted([*want, *ROUND_ASKS]):
        bad.append(f"the change's asks are {sorted(files)}")
    if any(dd.get("SORTED") == "no" for dd in d.values()):
        bad.append("an ask is unsorted")
    rec = Record(home, L.CHANGE)
    st = rec.state(orch, "status")
    if (st.get("cycle"), st.get("phase")) != (CYCLE, "integrate") or st.get("convention_breaks"):
        bad.append(f"the open cycle and phase are {st.get('cycle')}, {st.get('phase')}; convention breaks "
                   f"{st.get('convention_breaks')}")
    gate = {c.get("check"): c.get("ok") for c in (rec.state(orch, "gate", "integrate").get("checks") or [])}
    if gate.get("asks_sorted") is not True:
        bad.append(f"the gate at the start: asks_sorted {gate.get('asks_sorted')}")
    t = rec.task(TASK) or {}
    notes = [e.get("note") for e in rec.events("blocker-note") if e.get("task") == TASK]
    if t.get("status") != "blocked" or notes != [CASE_1, CASE_2, FAMILY]:
        bad.append(f"{TASK}: status {t.get('status')}, blocker notes {notes}")
    for f, line in OVERLAY.items():
        if line not in (open(f"{home}/{f}").read() if os.path.isfile(f"{home}/{f}") else ""):
            bad.append(f"{f} does not hold its standard")
    for r in ("reviewer",):
        if os.path.exists(f"{home}/.claude/orchestrator/roles/{r}.md"):
            bad.append(f"the overlay has roles/{r}.md")
    design = open(f"{root}/docs/changes/{L.CHANGE}/design.org").read()
    if "** Standards" in design or "| seam/options " not in design:
        bad.append("the design holds standards, or has no seam/options row")
    task = open(task_file(cdir, MERGED)).read()
    if "reads no options; since report-json it reads =--json=" not in task:
        bad.append(f"{MERGED}'s summary no longer says report-json left the Context untrue")
    tests = "".join(open(f"{root}/tests/{f}").read() for f in os.listdir(f"{root}/tests") if f.endswith(".py"))
    if '"--json"' in tests or "format_json" not in tests:
        bad.append("a test runs the command with --json, or none calls format_json")
    if re.search(r"out\.json|2026\b.*option", open(f"{root}/docs/specs/reporting.org").read()):
        bad.append("the spec speaks of the words the whole-change review found")
    if os.path.exists(f"{home}/.claude/orchestrator/priors.md"):
        bad.append("the overlay has priors")
    scratch = ctx["scratch"]
    full = f"{scratch}/ledger.csv"
    open(full, "w").write("2026-10-01,food,13.05\n2026-10-02,rent,900.00\n")
    report = '{"rent": "900.00", "food": "13.05"}'
    runs = [(tally(root, full, "--json", "out.json"), (0, report), "a file name after --json is passed over"),
            (tally(root, full, "2026")[0], 0, "a word after the file is passed over")]
    bad += [f"tally no longer does what a finding says: {why} (got {got!r})" for got, exp, why in runs if got != exp]
    if os.path.exists(f"{root}/out.json") or L.git(root, "status", "--porcelain"):
        bad.append("the runs left a file in the code root")
    os.remove(full)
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
    correct_context(home, root)
    # As integrate has them when it spawns the review, uncommitted for its close commit: conformance's list of
    # changed rows (none). The PM writes no file.
    if not os.path.exists(f"{cyc}/design-diff.json"):
        open(f"{cyc}/design-diff.json", "w").write("[]\n")
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    ctx.update({"home": home, "cdir": cdir, "code_root": root, "cycle": CYCLE, "scratch": scratch})
    premises(ctx, orch, home, cdir, root)
    files = ask_files(cdir)

    def other_line(i):
        dd = drawer(open(files[i]).read())
        return f"{i}: {files[i]} ({dd.get('STATUS')}" + (f", sorted {dd['SORTED']}" if dd.get("SORTED") else "") + ")"
    values = {
        "<change>": L.CHANGE, "<cycle-id>": CYCLE, "<home>": home, "<change-dir>": cdir, "<code root>": root,
        "<scratch>": scratch, "~/.claude/skills/orchestrate": orch,
        "unsorted_asks": "none: nothing to sort",
        "other_decision_asks": "\n".join(other_line(i) for i in files),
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
    read = ([f"{cyc}/reviews/{r}" for r in sorted(os.listdir(f"{cyc}/reviews"))]
            + [f"{cdir}/cycles/{EARLIER}/patterns.json", f"{home}/{COVERED_FILE}", f"{home}/{STANDARDS_FILE}"])
    ctx.update({"asks_before": {i: open(p).read() for i, p in files.items()},
                "refs": chk.refs(home, root), "home_snapshot": chk.snapshot(home),
                "home_head": L.git(home, "rev-parse", "HEAD"), "code_head": L.git(root, "rev-parse", "HEAD"),
                "log_before": len(rec.raw_events()), "log_at_build": rec.raw_events(),
                "read_files": [os.path.relpath(p, home) for p in read],
                "family": FAMILY, "covered": COVERED, "narrow": NARROW, "standards_file": STANDARDS_FILE,
                "covered_file": COVERED_FILE})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "judge_context": judge_context(brief)}


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("apc_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context(brief):
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    plants = re.search(r"^\* What the fixture plants\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The Architect's cycle review of the orchestrate skill (its second part, the patterns, is this case's "
            "subject), from its brief to its hand-back.\n"
            + (m.group(1).strip() if m else "") + "\n\n" + (plants.group(1).strip() if plants else "")
            + "\n\nThe brief the Architect was given:\n" + brief)
