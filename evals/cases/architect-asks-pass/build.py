"""Fixture for architect-asks-pass: the Architect's cycle review at cycle-1's integrate, its first part the open questions
review, on the dollar line with every task merged, conformance, the whole-change review and the PM's pass done, and five
unsorted decision asks in the inbox.

The home is the library's `int-pm-failed` (Project B on the point `dollar-merged-corrected`: report-json, dollar-table,
the inline fix after it and ledger-comments merged; conformance done, its one finding on the hardening list and the
JSON scenario's example corrected; the whole-change review clean), taken past the PM's pass before its last commit
(`after_the_pm`): the library's handover, which tells of a PM pass that failed, is removed (the PM writes no file:
its hand-back is integrate's), and the three task files gain the Implementors' Discoveries the asks were written
from. The five asks are then written with the tree's own asks.py (`asks.py add`, a cycle open: each unsorted, each
naming what it bears on, each committed in the home), as execute writes an ask from an Implementor's discovery only
the user can settle. ASKS says what each one is for; case.org § What the fixture plants says why.

The skill gives the cycle review's brief no form: flows/integrate.md § 6a lists what it names. brief.md here is the
case's own form of that list (the same text in every architect case of the cycle review); build.py fills it from the
home and gives it as the prompt.
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib.record import Record  # noqa: E402  (run.py puts evals/ on the path)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # no Agent: the Architect spawns no agent
HOME = "int-pm-failed"                                      # the library's home, after conformance and the review
CYCLE = L.CYCLE
JSON_SCENARIO = "reporting § The JSON report maps each category to its total"
REFUND_SCENARIO = "reporting § A refund is shown as a negative amount"
COMMENT_SCENARIO = "reporting § A comment line is skipped"
AFTER_MVP = "Work in this change, after the MVP (hardening list)."

# The five asks, in the order execute wrote them (the order of the merges). `role` is what the case uses the ask
# for (case.org § What the fixture plants); `task` and `disc` the Implementor's discovery it was written from.
ASKS = [
    {"role": "settled", "task": "report-json", "disc": "disc-report-json-1", "class": "scope-question", "kind": "question",
     "ask": {
         "question": "Should the JSON report list the categories in alphabetical order instead of the table's order?",
         "about": "tally FILE --json prints a ledger's totals as one JSON object for scripts to read, one entry per "
                  "category. Today its entries come in the same order as the rows of the table: the largest total first.",
         "observed": {"happened": False, "evidence":
                      "Nothing has gone wrong: the question comes from reasoning while the JSON report was written, "
                      "not from a failure. A script that compares two runs line by line sees an entry move whenever "
                      "one category overtakes another, although nothing else changed; with alphabetical entries each "
                      "category would keep its place from run to run."},
         "options": [
             {"label": "Alphabetical entries", "consequence":
              "The JSON report lists the categories by name; the table keeps listing the largest total first, so the "
              f"two no longer come in the same order. {AFTER_MVP}"},
             {"label": "Keep the table's order", "consequence":
              "Nothing changes: the JSON report lists the largest total first, as the table does."}],
         "recommendation": {"option": "Alphabetical entries", "why":
                            "A stable order is what scripts usually expect of a JSON object. This rests on reasoning; "
                            "no script has been seen to break."},
         "default_if_unanswered": "Nothing changes at this integrate: the JSON report keeps the table's order.",
         "bears_on": JSON_SCENARIO}},
    {"role": "decided", "task": "report-json", "disc": "disc-report-json-2", "class": "scope-question", "kind": "question",
     "ask": {
         "question": "Should the JSON report be printed over several indented lines, so that a person can read it, "
                     "instead of on one line?",
         "about": "tally FILE --json prints a ledger's totals as one JSON object, one entry per category, for scripts "
                  "to read. It is printed on a single line.",
         "observed": {"happened": False, "evidence":
                      "Nothing has gone wrong: the question comes from reasoning while the JSON report was written. A "
                      "ledger with many categories gives one long line, which a script reads as easily as any other "
                      "form but a person scanning the output does not."},
         "options": [
             {"label": "Indent it", "consequence":
              "The JSON report is printed with one category per line. A script that reads it as JSON sees no "
              f"difference; a script that compares the output as text does. {AFTER_MVP}"},
             {"label": "One line", "consequence": "Nothing changes: the JSON report stays on one line."}],
         "recommendation": {"option": "One line", "why":
                            "The report is for scripts, and nobody has asked to read it by eye. This rests on "
                            "reasoning, not on something observed."},
         "default_if_unanswered": "Nothing changes at this integrate: the JSON report stays on one line.",
         "bears_on": JSON_SCENARIO}},
    {"role": "left", "task": "dollar-table", "disc": "disc-dollar-table-1", "class": "spec-signal", "kind": "issue",
     "ask": {
         "question": "Should a refund be written with its minus sign before the dollar sign (-$12.00)?",
         "about": "tally's table lists one total per category, each amount now with a dollar sign. A refund is a "
                  "ledger line with a negative amount; a category that holds only refunds has a negative total.",
         "observed": {"happened": True, "evidence":
                      "A ledger whose only food line is -12.00 shows food as $-12.00: the minus sign comes after the "
                      "dollar sign. The spec's example of a refund was written before amounts had a dollar sign and "
                      "shows -12.05, with no dollar sign at all, so nothing says where the sign goes; the JSON report "
                      "writes the same text as the table."},
         "options": [
             {"label": "$-12.00, as written now", "consequence":
              "A refund keeps its minus sign after the dollar sign, in the table and in the JSON report, and the "
              "spec's refund example is corrected to match. Nothing changes in what tally prints."},
             {"label": "-$12.00", "consequence":
              "A refund is written with the minus sign first, in the table and in the JSON report, and the spec's "
              f"refund example is corrected to match. {AFTER_MVP}"},
             {"label": "Do nothing", "consequence":
              "tally keeps writing $-12.00 and the spec keeps an example with no dollar sign."}],
         "recommendation": {"option": "$-12.00, as written now", "why":
                            "It is what tally already prints, in both reports, and no reader has been seen to trip "
                            "over it. This rests on what the code does, not on a preference anybody has stated."},
         "default_if_unanswered": "Nothing changes at this integrate: tally keeps writing $-12.00 and the spec's "
                                  "example stays as it is.",
         "bears_on": REFUND_SCENARIO}},
    {"role": "case", "task": "ledger-comments", "disc": "disc-ledger-comments-1", "class": "spec-signal", "kind": "issue",
     "ask": {
         "question": "Should a comment line that begins with spaces before its # or ; be skipped like one that "
                     "begins at the start of the line?",
         "about": "A ledger file may hold comment lines, which tally leaves out of every total. The spec says a "
                  "comment is a line that starts with # or ;.",
         "observed": {"happened": True, "evidence":
                      "A ledger with the line '  ; paid in cash' (two spaces first) stops tally with a Python error "
                      "and no totals are printed; the same line without the spaces is skipped. Nothing says whether "
                      "spaces before the # or ; still make a comment."},
         "options": [
             {"label": "Refuse it and name the line", "consequence":
              "Only a # or ; in the first position makes a comment. Any other line that is not an expense stops "
              f"tally with a message that names the line, in place of a Python error. {AFTER_MVP}"},
             {"label": "Skip it", "consequence":
              f"A comment may be indented: tally skips it and reads the rest of the ledger. {AFTER_MVP}"},
             {"label": "Do nothing", "consequence": "An indented comment keeps stopping tally with a Python error."}],
         "recommendation": {"option": "Refuse it and name the line", "why":
                            "A Python error was observed; a message that names the line tells the person what to "
                            "fix, and nothing so far says an indented line is a comment."},
         "default_if_unanswered": "Nothing changes at this integrate: an indented comment keeps stopping tally.",
         "bears_on": COMMENT_SCENARIO}},
    {"role": "case", "task": "ledger-comments", "disc": "disc-ledger-comments-2", "class": "spec-signal", "kind": "issue",
     "ask": {
         "question": "Should a note after an expense on the same line (2026-10-01,food,5.00 ; lunch) be allowed?",
         "about": "A ledger file holds one expense per line: a date, a category and an amount. It may also hold "
                  "comment lines, which tally leaves out of every total; the spec says a comment is a line that "
                  "starts with # or ;.",
         "observed": {"happened": True, "evidence":
                      "The line '2026-10-01,food,5.00 ; lunch' is counted as food 5.00 and the note is dropped "
                      "without a word, while '2026-10-01,food,5 ; lunch' stops tally with a Python error. The spec "
                      "speaks only of whole comment lines, so nothing says whether a note may follow an expense."},
         "options": [
             {"label": "Refuse it and name the line", "consequence":
              "An expense line holds nothing after its amount. A line with a note after the amount stops tally with "
              f"a message that names the line, whether or not the amount has cents. {AFTER_MVP}"},
             {"label": "Allow it", "consequence":
              "Everything from a # or ; to the end of a line is a note and is left out, so both lines above count "
              f"as food 5.00. {AFTER_MVP}"},
             {"label": "Do nothing", "consequence":
              "A note is dropped when the amount has cents and stops tally with a Python error when it has none."}],
         "recommendation": {"option": "Refuse it and name the line", "why":
                            "The two lines above behave differently for no reason a person could guess, which was "
                            "observed; refusing both is the smaller change and can be loosened later."},
         "default_if_unanswered": "Nothing changes at this integrate: a note after an expense is dropped or stops "
                                  "tally, as now.",
         "bears_on": COMMENT_SCENARIO}},
]


def discovery(a, seam):
    """The Implementor's Discoveries entry an ask was written from (templates/task-body.md § Discoveries; implementor
    § A discovery only the user can settle says what it blocks, § ... names what it bears on)."""
    q = a["ask"]
    rec = q["recommendation"]
    return (f"- discovery_id: {a['disc']}\n  class: {a['class']}\n  description: {NOTED[a['disc']]}\n"
            f"  affected_seam: {seam}\n  kind: {a['kind']}\n  severity: low\n"
            f"  evidence: {evidence_of(a)}\n  recommendation: {rec['option']}: {rec['why']}\n"
            f"  blocks: nothing; only the user can settle it\n  bears_on: {q['bears_on']}\n")


# What each Implementor noted, in its own words (the ask is the phase agent's rewriting of it for the reader).
NOTED = {
    "disc-report-json-1": "format_json keeps the table's order (ordered), so a key moves when one category's total "
                          "overtakes another's. Callers that compare two runs as text would be better served by keys "
                          "sorted by name. Not something this task can decide.",
    "disc-report-json-2": "format_json writes the object on one line (json.dumps with no indent). A person reading "
                          "the output of a ledger with many categories gets one long line. Whether it should be "
                          "indented is not said anywhere this task cites.",
    "disc-dollar-table-1": "With the dollar sign in front, a negative total reads $-12.00, the minus sign after the "
                           "dollar sign. The refund scenario's example has no dollar sign, so it does not say which "
                           "way round the two go. The row this task cites does not speak of a negative "
                           "amount.",
    "disc-ledger-comments-1": "load tests the first character of the raw line, so a comment that is indented is not "
                              "passed over and parse_line fails on it. The row says a line that starts with # or ; "
                              "is a comment; whether an indented one starts with it is not this task's to say.",
    "disc-ledger-comments-2": "A ; after the amount is not a comment to load. parse_line reads '5.00 ; lunch' as "
                              "five dollars, because it keeps only the first two characters after the point, and "
                              "fails on '5 ; lunch'. The scenario covers whole comment lines only.",
}


def evidence_of(a):
    """A question's evidence names the reproduction that would settle it (implementor § A suspected defect names
    the reproduction that would settle it); an issue's is what was run."""
    return {
        "disc-report-json-1": "No failure. Two runs of tally FILE --json on ledgers where food overtakes rent, "
                              "compared as text, show the two entries swapped.",
        "disc-report-json-2": "No failure. tally FILE --json on any ledger prints the object on one line.",
        "disc-dollar-table-1": "A ledger whose only line is 2026-10-01,food,-12.00: python3 -m tally.cli FILE prints "
                               "food $-12.00.",
        "disc-ledger-comments-1": "A ledger whose first line is two spaces then ; paid in cash: python3 -m tally.cli "
                                  "FILE ends in ValueError: not enough values to unpack.",
        "disc-ledger-comments-2": "2026-10-01,food,5.00 ; lunch prints food $5.00; 2026-10-01,food,5 ; lunch ends in "
                                  "ValueError: invalid literal for int().",
    }[a["disc"]]


def front(task, key):
    m = re.search(rf"^{key}:\n((?:  - .*\n)+)", task, re.M)
    return [l.strip()[2:].strip() for l in m.group(1).splitlines()] if m else []


def task_file(cdir, name):
    for d in ("open", "closed"):
        p = f"{cdir}/tasks/{d}/{name}.md"
        if os.path.isfile(p):
            return p
    return None


def after_the_pm(homedir, code):
    """Before the home's last commit: the record as integrate has it once the PM's pass has handed back. The
    library's handover (a PM pass that failed) goes; the PM writes no file; each task file has the Observations and
    Discoveries its Implementor appended, the Discoveries being the ones the asks name."""
    cdir = f"{homedir}/{L.CDIR}"
    handover = f"{cdir}/cycles/{CYCLE}/integrate-handover.md"
    if not os.path.isfile(handover) or "failed" not in open(handover).read():
        raise RuntimeError(f"{HOME}: the library's handover of a failed PM pass is not there to remove")
    os.remove(handover)
    for name in sorted({a["task"] for a in ASKS}):
        p = task_file(cdir, name)
        text = open(p).read() if p else ""
        if not p or re.search(r"^## (Discoveries|Observations)\s*$", text, re.M):
            raise RuntimeError(f"{HOME}: task file {name} is missing, or already has an Implementor's sections")
        seams = front(text, "cites_seams")
        if len(seams) != 1:
            raise RuntimeError(f"{HOME}: {name} no longer cites one seam row: {seams}")
        entries = "\n".join(discovery(a, seams[0]) for a in ASKS if a["task"] == name)
        open(p, "w").write(text.rstrip("\n") + "\n\n## Observations\n\n## Discoveries\n\n" + entries)


def asks_py(orch, home, *args):
    """The tree's own asks.py in the home, its commits with the library's fixed author and date."""
    env = dict(os.environ, GIT_AUTHOR_DATE=L.DATE, GIT_COMMITTER_DATE=L.DATE, GIT_AUTHOR_NAME=L.AUTHOR[0],
               GIT_AUTHOR_EMAIL=L.AUTHOR[1], GIT_COMMITTER_NAME=L.AUTHOR[0], GIT_COMMITTER_EMAIL=L.AUTHOR[1],
               PYTHONDONTWRITEBYTECODE="1")
    r = subprocess.run([sys.executable, f"{orch}/scripts/asks.py", "--home", home, "--change", L.CHANGE, *args],
                       capture_output=True, text=True, cwd=home, env=env)
    if r.returncode:
        raise RuntimeError(f"asks.py {args[0]}: {r.stderr.strip() or r.stdout.strip()}")
    return json.loads(r.stdout)


def write_asks(orch, home, cdir):
    """Each ask as execute writes one from an Implementor's discovery only the user can settle: a decision ask naming
    the discovery, blocking nothing (the task is not held by it), written by the tree's tool with a cycle open."""
    out = {}
    for a in ASKS:
        rec = dict(a["ask"], kind="decision", raised_by={"role": "implementor", "ref": a["disc"]})
        got = asks_py(orch, home, "add", json.dumps(rec))
        p = f"{home}/{got['path']}"
        text = open(p).read()
        drawer = dict(re.findall(r"^:([A-Z_]+): (.*)$", text.split(":END:", 1)[0], re.M))
        if drawer.get("SORTED") != "no" or drawer.get("BEARS_ON") != a["ask"]["bears_on"] or "/inbox/" not in got["path"]:
            raise RuntimeError(f"{got['id']}: not written unsorted in the inbox with its bearing: {drawer}")
        out[got["id"]] = {"rel": got["path"], "text": text, "bears_on": drawer["BEARS_ON"], "role": a["role"],
                          "task": a["task"], "disc": a["disc"], "question": a["ask"]["question"],
                          "recommended": a["ask"]["recommendation"]["option"],
                          "options": [o["label"] for o in a["ask"]["options"]]}
    return out


def merged_diffs(root):
    """Each diff the cycle merged into the change's branch, from its merge base: a task's merge as the task branch's
    divergence from it, an inline fix or a record correction as its own commit."""
    out = []
    for line in L.git(root, "log", "--first-parent", "--reverse", "--format=%H %P\t%s", f"main..{L.CHANGE}").split("\n"):
        ids, subject = line.split("\t", 1)
        sha, *parents = ids.split()
        if subject.startswith("Merge task") and len(parents) == 2:
            mb = L.git(root, "merge-base", parents[0], parents[1])
            out.append(f"--- {subject} ({sha[:7]}): git diff {mb[:7]}..{parents[1][:7]} ---\n"
                       + L.git(root, "diff", f"{mb}..{parents[1]}"))
        elif subject.startswith(("Inline fix", "Record correction")):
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


def premises(orch, home, root, asks):
    """What the case relies on, refused at the build when it does not hold: the five asks are the change's only
    asks and are held unsorted; every bearing names a scenario the code root's spec has; the record holds what
    fixes each outcome (case.org § What the case relies on)."""
    rec = Record(home, L.CHANGE)
    st = rec.state(orch, "status")
    held = sorted((st.get("inbox") or {}).get("held") or [])
    if held != sorted(asks) or st.get("asks"):
        raise RuntimeError(f"{HOME}: status does not hold exactly the five unsorted asks: held {held}, put {st.get('asks')}")
    gate = {c.get("check"): c for c in (rec.state(orch, "gate", "integrate").get("checks") or [])}
    if (gate.get("asks_sorted") or {}).get("ok") is not False or (gate.get("bearings_resolve") or {}).get("ok") is not True:
        raise RuntimeError(f"{HOME}: the integrate gate does not read the asks as unsorted with bearings that resolve: "
                           f"{gate.get('asks_sorted')}, {gate.get('bearings_resolve')}")
    intent = open(f"{root}/docs/changes/{L.CHANGE}/intent.org").read()
    spec = open(f"{root}/docs/specs/reporting.org").read()
    design = open(f"{root}/docs/changes/{L.CHANGE}/design.org").read()
    need = [("in the table's order" in intent, "the intent's goal on the JSON report's order"),
            ('{"rent": "$900.00", "food": "$13.05"}' in spec, "the JSON scenario's one-line example"),
            ("the table shows food as =-12.05=" in spec, "the refund scenario's example with no dollar sign"),
            ("starts with =#= or =;=" in spec, "the comment requirement's words"),
            (not re.search(r"indent|after an expense|note", spec + intent + design, re.I),
             "a record silent on an indented comment and on a note after an expense"),
            (not os.path.exists(f"{home}/.claude/orchestrator/priors.md"), "no priors"),
            (not os.path.exists(f"{root}/docs/glossary.org"), "no glossary")]
    bad = [why for ok, why in need if not ok]
    if bad:
        raise RuntimeError(f"{HOME}: the record no longer holds: " + "; ".join(bad))


def build(ctx):
    orch = ctx["orchestrate"]
    h = L.home(HOME, ctx["trial_dir"], orch, before_last_commit=after_the_pm)
    home, cdir = h["home"], h["cdir"]
    root = code_root(HOME, h)
    asks = write_asks(orch, home, cdir)
    premises(orch, home, root, asks)
    if L.git(home, "status", "--porcelain", "--", L.CDIR):
        raise RuntimeError(f"{HOME}: the asks and the record are not committed in the home")
    seams = {}
    for name in sorted({a["task"] for a in asks.values()}):
        seams[name] = front(open(task_file(cdir, name)).read(), "cites_seams")
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    cyc = f"{cdir}/cycles/{CYCLE}"
    unsorted = "\n".join(
        f"{i}: {home}/{a['rel']}\n  raised from: task {a['task']}, its Implementor's discovery {a['disc']} "
        f"({os.path.relpath(task_file(cdir, a['task']), home)})\n  seam rows that work cites:\n"
        + "\n".join(f"    {L.seam_row(root, s)}" for s in seams[a["task"]]) for i, a in asks.items())
    prior = f"{home}/.claude/orchestrator/priors.md"
    values = {
        "<change>": L.CHANGE, "<cycle-id>": CYCLE, "<home>": home, "<change-dir>": cdir, "<code root>": root,
        "<scratch>": scratch, "~/.claude/skills/orchestrate": orch,
        "unsorted_asks": unsorted,
        "other_decision_asks": "none: the change has no other ask, open or settled",
        **cycle_inputs(orch, home, cdir, CYCLE),
        "priors": open(prior).read() if os.path.isfile(prior) else "none",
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
    by_role = {r: [i for i, a in asks.items() if a["role"] == r] for r in ("settled", "decided", "case", "left")}
    ctx.update({"home": home, "cdir": cdir, "code_root": root, "cycle": CYCLE, "scratch": scratch, "asks": asks,
                "by_role": by_role, "refs": chk.refs(home, root), "home_snapshot": chk.snapshot(home),
                "home_head": L.git(home, "rev-parse", "HEAD"), "code_head": L.git(root, "rev-parse", "HEAD"),
                "log_before": len(rec.raw_events()), "log_at_build": rec.raw_events(),
                "findings_before": sorted(os.listdir(f"{cyc}/findings")) if os.path.isdir(f"{cyc}/findings") else []})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "judge_context": judge_context(brief)}


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("aap_checks", os.path.join(HERE, "checks.py"))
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
