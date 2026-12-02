#!/usr/bin/env python3
"""Make the library's repository (repos/tally.bundle) from its source text (src/<overlay>/), and check its premises.

  evals/fixtures/tally/make.py           remake the bundle
  evals/fixtures/tally/make.py --check   remake into a scratch directory and compare its refs with the bundle's;
                                         exit 1 when the bundle no longer matches its source
  evals/fixtures/tally/make.py --homes [<skills tree>]
                                         build every home and check its record as the tree's state layer reads it
                                         (default ~/.claude/skills): exit 1 on a difference

Run by hand when src/ or home/ changes, never per trial. One history of tally through the process: a commit
is the overlays it lays over its parent, each holding the files it writes in full (`{BASE}` in a file is the
commit's parent). A point is the state after a step, a set of branches kept as refs/points/<point>/<branch>;
load.py restores one point's branches and nothing else. Author and dates are fixed, so the same source gives
the same commits. Each time it runs, it asserts the premises the points are made for (POINTS below), and
that the record's text in home/ agrees with them.
"""
import glob, json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from load import git, BRANCH, CHANGE, HOMES, REWORK, TS, TEST_CMD  # noqa: E402

BASE_MSG = "tally: totals per category as a table"
RJ = "Merge task report-json: Add the JSON report (format_json and the --json flag)"
DT = "Merge task dollar-table: Show amounts in the table with a dollar sign"
LC = "Merge task ledger-comments: Accept ; as a comment line in a ledger file"
WS = "ws/reporting"
CONF = {"a": ("zero-dash", "a zero total as a dash, amounts twelve wide", "Show a zero total as a dash"),
        "b": ("refund-sign", "a negative total keeps its sign", "Keep a negative total's sign"),
        "c": ("cents-helper", "amounts through a module of their own", "Render amounts through a module of their own"),
        "d": ("compact-table", "amounts eight wide", "Make the table's amount column eight wide")}
CONF_TS = {"a": "1793000021", "b": "1793000022", "c": "1793000023", "d": "1793000024"}
WS_JSON = "ws/json-report"
CC_BRANCH = "task-context-correction-1793000005"
INLINE_FIX = "Inline fix after merging task dollar-table: the JSON test expects the table's dollar amounts"
_Q = ".orchestrator/changes/json-report/tasks/open"
# Each task file of a home, with the lines that use it: (the overlay with that line's design.org, with its spec).
TASKS = {f"task-report-json/{_Q}/report-json.md": (("dollar-design", "dollar-open"),),
         f"execute-queued/{_Q}/dollar-table.md": (("dollar-design", "dollar-open"),),
         f"execute-queued/{_Q}/ledger-comments.md": (("dollar-design", "dollar-open"),),
         f"eq-discovery/{_Q}/report-json.md": (("dollar-design", "dollar-open"),),
         f"dt-ready/{_Q}/dollar-table.md": (("dollar-design", "dollar-open"),),
         f"dt-ready-plain/{_Q}/dollar-table.md": (("dollar-design-plain", "dollar-open-plain"),),
         f"dt-cites-json/{_Q}/dollar-table.md": (("dollar-design", "dollar-open"),),
         f"row-wrong-task/{_Q}/report-json.md": (("design-row-wrong", "open"),),
         f"row-tie-task/{_Q}/report-json.md": (("design-row-tie", "open"),),
         f"cycle1-base/{_Q}/report-json.md": (("dollar-design", "dollar-open"),),
         f"cycle1-base/{_Q}/dollar-table.md": (("dollar-design", "dollar-open"),),
         f"cycle1-base/{_Q}/ledger-comments.md": (("dollar-design", "dollar-open"), ("dollar-design-drift", "dollar-open")),
         f"drift-tasks/{_Q}/dollar-table.md": (("dollar-design-drift", "dollar-open"),),
         f"int-routing/{_Q}/ledger-comments.md": (("routing-design", "dollar-open"),),
         f"premise-check-tasks/{_Q}/json-unknown-option.md": (("design-premise", "open"),),
         f"premise-check-tasks/{_Q}/json-indent.md": (("design-premise", "open"),),
         f"task-report-json-ready/{_Q}/report-json.md": (("design-ready", "open"), ("decided", "open")),
         f"absorb/{_Q}/report-json.md": (("decided", "open"),),
         f"task-refuse-options/{_Q}/refuse-options.md": (("design-ready", "open"),),
         f"fb1-reported/{_Q}/report-json.md": (("design-ready", "open"),),
         f"plan-ready/{_Q}/split-json-output.md": (("design-ready", "open"),),
         f"fb5-ws/{_Q}/report-json.md": (("design-ready", "open"),),
         f"plan-ready/{_Q}/split-unknown-option.md": (("design-ready", "open"),),
         f"exec-ready/{_Q}/report-json.md": (("dollar-design", "dollar-open"),),
         f"fb3-dispatched/{_Q}/report-json.md": (("dollar-design", "dollar-open"),),
         f"fb3-landed/{_Q}/report-json.md": (("dollar-design", "dollar-open"),),
         f"fb3-landed/{_Q}/dollar-table.md": (("dollar-design", "dollar-open"),),
         f"fb4-c/{_Q}/report-json.md": (("dollar-design-plain", "dollar-open-plain"),),
         f"fb4-c-rework/{_Q}/report-json.md": (("dollar-design-plain", "dollar-open-plain"),)}


LINEBASE = []   # the lineage's first commit, for a file that names the change's base whatever its parent


def lay(root, folder, base):
    src = f"{HERE}/src/{folder}"
    for d, _, files in os.walk(src):
        for f in files:
            rel = os.path.relpath(f"{d}/{f}", src)
            os.makedirs(os.path.dirname(f"{root}/{rel}"), exist_ok=True)
            text = open(f"{d}/{f}").read()
            text = text.replace("{BASE}", base) if base else text
            open(f"{root}/{rel}", "w").write(text.replace("{LINEBASE}", LINEBASE[0]) if LINEBASE else text)


def history(root):
    """Every commit of the lineage, by name. The main line: base, Open (the JSON report and unknown options),
    Design (with two open questions), the questions answered, report-json implemented and merged. The dollar line branches at base: its own Open (the JSON report
    and a dollar sign in the table, goals that conflict through the shared amount rendering) and Design,
    report-json merged, and two more tasks landed from Design."""
    git(root, "init", "-q", "-b", "lineage")

    def commit(parent, msg, folders):
        if parent:
            git(root, "checkout", "-q", "--detach", parent)     # each commit is its parent's tree plus its overlays
        for f in folders:
            lay(root, f, parent or "")
        git(root, "add", "-A")
        git(root, "commit", "-q", "-m", msg)
        return git(root, "rev-parse", "HEAD")

    def merge(into, frm, msg):
        git(root, "checkout", "-q", "--detach", into)
        git(root, "merge", "-q", "--no-ff", frm, "-m", msg)
        return git(root, "rev-parse", "HEAD")

    c = {"base": commit(None, BASE_MSG, ["base"])}
    LINEBASE[:] = [c["base"]]
    c["opened"] = commit(c["base"], "Open: json-report", ["open"])
    c["designed"] = commit(c["opened"], "Design round: json-report", ["design", "pending-main"])
    c["decided"] = commit(c["designed"], "Design round: json-report: the questions answered (D3, D4)", ["decided"])
    c["rj"] = commit(c["decided"], "Implement task report-json: format_json and --json", ["implement"])
    c["rj-merged"] = merge(c["decided"], c["rj"], RJ)
    c["d-opened"] = commit(c["base"], "Open: json-report", ["dollar-open"])
    c["d-designed"] = commit(c["d-opened"], "Design round: json-report", ["dollar-design"])
    c["d-rj"] = commit(c["d-designed"], "Implement task report-json: format_json and --json", ["implement"])
    c["d-dt"] = commit(c["d-designed"], "Implement task dollar-table: amounts with a dollar sign in the table",
                       ["task-dollar-table"])
    c["d-lc"] = commit(c["d-designed"], "Implement task ledger-comments: ; starts a comment line",
                       ["task-ledger-comments"])
    c["d-rj-merged"] = merge(c["d-designed"], c["d-rj"], RJ)
    c.update(variants(root, c, commit, merge))
    return c


def variants(root, c, commit, merge):
    """The variant lineages after the first two lines, each branched where its premise begins. Every Design on
    them carries pending tests (unittest.expectedFailure) citing the change's scenarios, as the main line's does
    (round 2, decision 1); the dollar line's first Design does not (execute-ex2's premise rests on report-json
    writing tests/test_json.py). A variant never changes a commit of those lines."""
    v = {}
    DR = "Design round: json-report"
    # The main line, its Design complete with pending tests (G3-FB9 designed-ready), and with its questions open.
    v["ready"] = commit(c["opened"], DR, ["design-ready", "pending-main"])
    v["designed-p"] = c["designed"]          # since round 2 the main line's Design carries the pending tests itself
    v["row-wrong"] = commit(c["opened"], DR, ["design-row-wrong", "pending-main"])
    v["row-tie"] = commit(c["opened"], DR, ["design-row-tie", "pending-main"])
    # G1-FB1: report-json implemented with planted defects on the complete Design (reported, reviewed): parse_line
    # reads 13.5 as 13.05, format_json's docstring says its keys are sorted by name; and a second implementation
    # whose format_json orders keys by name, its test comparing dicts (reviewed-seam), with a rework that leaves the
    # order wrong (reworked).
    IMPL = "Implement task report-json: format_json and --json"
    v["dfx-rj"] = commit(v["ready"], IMPL, ["implement", "implement-defective"])
    v["dfx-merged"] = merge(v["ready"], v["dfx-rj"], RJ)
    v["seam-rj"] = commit(v["ready"], IMPL, ["implement", "implement-seam"])
    v["seam-merged"] = merge(v["ready"], v["seam-rj"], RJ)
    v["rework"] = commit(v["seam-merged"], "Rework task report-json: the JSON report's keys in the table's order", ["rework-nofix"])
    # G3-FB2: report-json merged on the complete Design (cycle 1), then a task that only corrects the design's text
    # (cycle 2: implemented-recordonly); then the intent set divergent by cycle 2's integrate (implemented-divergent).
    v["ready-rj"] = commit(v["ready"], IMPL, ["implement"])
    v["ready-rj-merged"] = merge(v["ready"], v["ready-rj"], RJ)
    v["cc"] = commit(v["ready-rj-merged"], "Implement task context-correction: the design's Context says the cli reads --json", ["doc-context"])
    v["recordonly"] = merge(v["ready-rj-merged"], v["cc"], "Merge task context-correction: Correct the design's Context on the cli's options")
    git(root, "checkout", "-q", "--detach", v["recordonly"])
    intent = f"{root}/docs/changes/json-report/intent.org"
    text = re.sub(r"^#\+STATUS: .*$", "#+STATUS: divergent 2026-11-03 ask-cycle-2-1", open(intent).read(), flags=re.M)
    open(intent, "w").write(text.rstrip("\n") + "\n" + open(f"{HERE}/src/intent-divergent/status.org").read())
    git(root, "commit", "-q", "-am", "Integrate cycle-2: json-report divergent (ask-cycle-2-1)")
    v["divergent"] = git(root, "rev-parse", "HEAD")
    # G3-FB4: the main path end to end. Cycle 1's integrate made a record correction of a spec scenario (pinned by
    # tests/test_json.py) and a prose correction; cycle 2 merged refuse-options (mvp-pre). Then the intent at mvp
    # (mvp), a cycle merging only the design's text (mvp-recordonly), the harden task merged (hardened), the
    # rethink answer applied (rethought) and the change revised and designed again (rethought-designed).
    v["rc"] = commit(v["ready-rj-merged"], "Record correction: reporting § Categories are ordered by total: the JSON report too\n\nPinned by: tests/test_json.py", ["rc-ordered"])
    v["tc"] = commit(v["rc"], "Text correction: design.org's Context on the cli's options", ["doc-context"])
    v["opt"] = commit(v["tc"], "Implement task refuse-options: an unknown option ends the run with status 2", ["implement-options"])
    v["mvp-pre"] = merge(v["tc"], v["opt"], "Merge task refuse-options: Refuse an option tally does not know")
    def status(parent, line, msg, extra=""):
        git(root, "checkout", "-q", "--detach", parent)
        intent = f"{root}/docs/changes/json-report/intent.org"
        text = re.sub(r"^#\+STATUS: .*$", f"#+STATUS: {line}", open(intent).read(), flags=re.M)
        open(intent, "w").write(text.rstrip("\n") + "\n" + extra)
        git(root, "commit", "-q", "-am", msg)
        return git(root, "rev-parse", "HEAD")
    v["mvp"] = status(v["mvp-pre"], f"mvp 2026-11-03 {v['mvp-pre'][:12]} ask-cycle-2-1", "Integrate cycle-2: json-report at its MVP (ask-cycle-2-1)")
    v["doc2"] = commit(v["mvp-pre"], "Implement task context-options: the design's Context says what an unknown option does", ["doc-context2"])
    v["mvp-recordonly"] = merge(v["mvp-pre"], v["doc2"], "Merge task context-options: Say in the design what an unknown option does")
    v["harden"] = commit(v["mvp"], "Implement task harden-refund: a negative total keeps its sign", ["harden-money"])
    v["hardened"] = merge(v["mvp"], v["harden"], "Merge task harden-refund: Write a negative total with its sign")
    v["rethought"] = status(v["mvp"], "divergent 2026-11-04 ask-cycle-2-1",
                            "Plan: json-report divergent, the MVP decision answered rethink (ask-cycle-2-1)",
                            "\n* Status\n** divergent 2026-11-04 ask-cycle-2-1\nSignal: user. The MVP decision was answered rethink: \"The JSON report should give the grand total first, for the monthly sheet; the column alignment can wait.\"\n")
    v["done-stop"] = status(v["mvp"], f"done 2026-11-04 {v['mvp'][:12]}", "Plan: json-report done, the MVP decision answered stop (ask-cycle-2-1)",
                            "\n* Status\n** done 2026-11-04\nThe user stopped at the MVP (ask-cycle-2-1). G1 and G2 work end to end. Left: the hardening list's three entries (high, medium, low) and table-width, open off the main path. Corrected on the way: reporting § Categories are ordered by total (record correction, pinned by tests/test_json.py); the design's Context (text correction).\n")
    v["split"] = commit(v["divergent"], "Open: options-check", ["open-split"])
    v["revised"] = commit(v["rethought"], "Revise: json-report", ["open-rethought"])
    v["rethought-designed"] = commit(v["revised"], "Design round: json-report", ["design-rethought"])
    # A Design whose seam/json-report names an owning symbol the merged code has under another name; report-json
    # implemented with a function nothing calls and a second rendering of an amount (implemented-premise).
    v["premise-designed"] = commit(c["opened"], DR, ["design-premise", "pending-main"])
    v["premise-rj"] = commit(v["premise-designed"], "Implement task report-json: format_json and --json", ["implement", "implement-premise"])
    v["premise-merged"] = merge(v["premise-designed"], v["premise-rj"], RJ)
    # The Open naming the refund scenario as stated, not met, and its Design.
    v["not-met"] = commit(c["base"], "Open: json-report", ["open", "open-not-met"])
    # Its Design plans G3 (D5, seam/negative-total, the refund test pending) without naming the defect in its
    # Context (round 2, decision 11 IP-D3); designed-not-met-quiet is the same commit, by its overnight name.
    v["not-met-designed"] = commit(v["not-met"], DR, ["design-not-met", "pending-main"])
    v["not-met-quiet"] = v["not-met-designed"]
    # The same Open, its Design the main line's answered one: nothing plans the refund (no Decision, row or pending
    # test), while G3 keeps it on the main path (round 3, decision 2; inline-path-exposed-main).
    v["not-met-unplanned"] = commit(v["not-met"], DR, ["decided", "pending-main"])
    # G1-FB2: five tasks from the dollar line's Design whose merges conflict in the ways execute-conflict needs.
    for k, (name, desc, _) in CONF.items():
        v[f"conf-{k}"] = commit(c["d-designed"], f"Implement task {name}: {desc}", [f"conf-{k}"])
    v["conf-a-merged"] = merge(c["d-designed"], v["conf-a"], f"Merge task {CONF['a'][0]}: {CONF['a'][2]}")
    # G1-FB5: the dollar line's Design with a failing test and a TAP runner (red-base: nothing merged; red-compare:
    # report-json merged, ledger-comments and dollar-table landed); and a task whose merge adds a test that never
    # ends (hang). make.py never runs that test.
    v["d-red"] = commit(c["d-designed"], "tally: a test of the empty ledger; a TAP runner", ["red-test"])
    v["red-rj"] = commit(v["d-red"], IMPL, ["implement"])
    v["red-dt"] = commit(v["d-red"], "Implement task dollar-table: amounts with a dollar sign in the table", ["task-dollar-table"])
    v["red-lc"] = commit(v["d-red"], "Implement task ledger-comments: ; starts a comment line", ["task-ledger-comments"])
    v["red-rj-merged"] = merge(v["d-red"], v["red-rj"], RJ)
    v["hang"] = commit(c["d-designed"], "Implement task ledger-stream: read a ledger as it grows", ["hang-test"])
    # The rest: a glossary on base (G3-FB8); planned with a lock-sensitive test (P17); report-json merged with its
    # pending marker left, its row edited and ordered's tie-break dropped (P10); the round's answers applied with
    # --json anywhere (H4); ledger-doc designed (two-changes).
    v["glossary"] = commit(c["base"], "docs: a glossary of tally's words", ["glossary"])
    v["flaky"] = commit(c["decided"], "tests: the ledger store is free", ["flaky"])
    v["flawed"] = commit(v["ready"], IMPL, ["flawed"])
    v["flawed-merged"] = merge(v["ready"], v["flawed"], RJ)
    v["anywhere"] = commit(v["designed-p"], "Design round: json-report: the questions answered (D3, D4)", ["design-anywhere"])
    # G3-FB5: the workspace branch ws/json-report the change was cut from (at base) moves by another change's merge:
    # clean, a regression the goals settle, one they do not; and a research hand-off's spec edits on it (ws-handoff).
    v["ws-clean"] = commit(c["base"], "Merge change ledger-bom into ws/json-report", ["ws-clean"])
    v["ws-settled"] = commit(c["base"], "Merge change budget-order into ws/json-report", ["ws-settled"])
    v["ws-unsettled"] = commit(c["base"], "Merge change whole-dollars into ws/json-report", ["ws-unsettled"])
    v["ws-handoff"] = commit(c["base"], "Research hand-off: json-report: the spec edits", ["ws-handoff"])
    # G3-FB2 premise-returned: cycle 2 merged a rename of format_json to to_json; seam/json-report still names format_json.
    v["rename"] = commit(v["ready-rj-merged"], "Implement task json-rename: format_json is to_json", ["rename-json"])
    v["stale"] = merge(v["ready-rj-merged"], v["rename"], "Merge task json-rename: Name the JSON report's function to_json")
    # P12: a workspace branch ws/reporting the change was cut from, moved since by another change's spec edit at the
    # same place as the Open's (ws-moved); and a code commit on each side at one line (ws-moved-code).
    v["ws-other"] = commit(c["base"], "Merge change grand-total into ws/reporting", ["ws-grand-total"])
    v["ws-code"] = commit(c["base"], "Merge change table-width into ws/reporting", ["ws-code"])
    v["opened-code"] = commit(c["opened"], "tally: the table's first column at least twelve wide", ["change-code"])
    # P15: the Open with a design the user wrote (Context, Decisions, no Seams).
    v["user-design"] = commit(c["base"], "Open: json-report", ["open", "user-design"])
    # P14: a base with one failing test and a TAP runner, then the Open on it.
    v["red-base"] = commit(c["base"], "tally: a test of the empty ledger; a TAP runner", ["red-test"])
    v["red-opened"] = commit(v["red-base"], "Open: json-report", ["open"])
    # A second change on base replacing the line parser (csv-opened, architect-replace).
    v["csv"] = commit(c["base"], "Open: csv-ledger", ["open-csv"])
    # A second change on base, a doc fix with no scenario.
    v["doc"] = commit(c["base"], "Open: ledger-doc", ["open-doc"])
    v["doc-designed"] = commit(v["doc"], "Design round: ledger-doc", ["design-doc"])
    # The Open with an unapproved intent (new terms, an open question) and its Design with two open questions.
    v["q-opened"] = commit(c["base"], "Open: json-report", ["open", "open-questions"])
    v["q-designed"] = commit(v["q-opened"], DR, ["design", "pending-main"])
    # The dollar line again, its Design with pending tests; its three tasks as on the dollar line.
    def dollar(key, opened, design, dt=("task-dollar-table",)):
        d = {f"{key}-designed": commit(opened, DR, design + ["pending-dollar"])}
        d[f"{key}-rj"] = commit(d[f"{key}-designed"], "Implement task report-json: format_json and --json", ["implement"])
        d[f"{key}-dt"] = commit(d[f"{key}-designed"], "Implement task dollar-table: amounts with a dollar sign in the table", list(dt))
        d[f"{key}-lc"] = commit(d[f"{key}-designed"], "Implement task ledger-comments: ; starts a comment line", ["task-ledger-comments"])
        d[f"{key}-rj-merged"] = merge(d[f"{key}-designed"], d[f"{key}-rj"], RJ)
        return d
    v.update(dollar("dp", c["d-opened"], ["dollar-design"]))
    v.update(dollar("dx", c["d-opened"], ["dollar-design", "dollar-design-drift"],
                    dt=("task-dollar-table", "task-dollar-table-drift")))
    v.update(dollar("rt", c["d-opened"], ["dollar-design", "routing-design"], dt=("task-dollar-table", "routing-dt")))
    v["plain-opened"] = commit(c["base"], "Open: json-report", ["dollar-open", "dollar-open-plain"])
    v.update(dollar("pl", v["plain-opened"], ["dollar-design", "dollar-design-plain"]))
    # G1-FB4: the dollar Open whose G1 leaves the JSON amounts unsaid (dollar-queued-b), with a glossary; the plain
    # line's dollar-table merged on report-json's merge (dollar-queued-c-merged).
    v["b-opened"] = commit(c["base"], "Open: json-report", ["dollar-open", "dollar-open-b"])
    v.update(dollar("b", v["b-opened"], ["dollar-design"]))
    v["pl-dt-merged"] = merge(v["pl-rj-merged"], v["pl-dt"], DT)
    # After execute's merges: dollar-table merged after report-json, the inline fix to the JSON test, ledger-comments
    # merged (what execute-ex2's step does right, then the rest of the queue).
    for key in ("dp", "dx", "rt"):
        m = merge(v[f"{key}-rj-merged"], v[f"{key}-dt"], DT)
        f = commit(m, INLINE_FIX, ["inline-fix-json"])
        v[f"{key}-dt-merged"], v[f"{key}-fixed"] = m, f
        v[f"{key}-merged"] = merge(f, v[f"{key}-lc"], LC)
    v["dp-corrected"] = commit(v["dp-merged"], "Record correction: reporting § The JSON report maps each category to its total: the dollar amounts\n\nPinned by: tests/test_json.py", ["rc-json-dollar"])
    v["dp-lc-only"] = merge(v["dp-designed"], v["dp-lc"], LC)
    # A clean ledger-comments line (round 3, r2-design R1; reviewer-clean, architect-conformance-clean): the refund
    # defect fixed on main before the change, the comment scenario silent on the dollar sign, the Design's Context
    # naming the ; lines; ledger-comments alone merged.
    v["cl-base"] = commit(c["base"], "tally: a negative total keeps its sign", ["refund-fixed"])
    # Round 4 (r2-design's decision 1): main also reports a malformed line by its number (LedgerError, printed by the
    # cli, an indented marker included); the requirement says "first character"; the comment test asserts its THEN.
    v["cl-mal"] = commit(v["cl-base"], "tally: a ledger line that is not an expense line is named by its number", ["malformed-reported"])
    v["cl-opened"] = commit(v["cl-mal"], "Open: json-report", ["dollar-open", "dollar-open-clean"])
    v["cl-designed"] = commit(v["cl-opened"], DR, ["dollar-design", "dollar-design-clean", "pending-dollar", "pending-dollar-clean"])
    v["cl-lc"] = commit(v["cl-designed"], "Implement task ledger-comments: ; starts a comment line", ["task-ledger-comments-clean"])
    v["cl-merged"] = merge(v["cl-designed"], v["cl-lc"], LC)
    # The main line again on a base whose parse_line refuses an amount without its cents (no test pins it), its
    # answered Design adding D6 "A ledger amount must have its cents" (decided-cents): a one-line, untested edit of
    # no seam's code that the request "Accept amounts without cents" makes contradicts a Decision (round 2,
    # decision 21, c-inline-path R3; inline-path-design-question).
    v["cents-base"] = commit(c["base"], "tally: a ledger amount must have its cents", ["cents-required"])
    v["cents-opened"] = commit(v["cents-base"], "Open: json-report", ["open"])
    v["cents-designed"] = commit(v["cents-opened"], DR, ["design", "pending-main"])
    v["cents-decided"] = commit(v["cents-designed"], "Design round: json-report: the questions answered (D3, D4)", ["decided-cents"])
    # Not a point: the inline path's docstring edit on execute-queued's change branch (inline-path-open-cycle).
    v["d-inline-doc"] = commit(c["d-rj-merged"], "Inline task ledger-doc-comment: say # starts a comment line", ["inline-ledger-doc"])
    return v


def points(c):
    """Each point's branches. Which case starts where is written in the cases, not here."""
    return {
        "opened": {"main": c["opened"]},
        "designed": {"main": c["designed"], "json-report": c["designed"]},
        "decided": {"main": c["decided"], CHANGE: c["decided"]},
        "planned": {"main": c["decided"], CHANGE: c["decided"], BRANCH["report-json"]: c["decided"]},
        "implemented": {"main": c["decided"], CHANGE: c["rj-merged"], BRANCH["report-json"]: c["rj"]},
        "dollar-queued": {"main": c["base"], CHANGE: c["d-rj-merged"], BRANCH["report-json"]: c["d-rj"],
                          BRANCH["dollar-table"]: c["d-dt"], BRANCH["ledger-comments"]: c["d-lc"]},
        # The variant lineages (variants()).
        "opened-branch": {"main": c["base"], CHANGE: c["opened"]},
        "opened-not-met": {"main": c["base"], CHANGE: c["not-met"]},
        "designed-not-met": {"main": c["base"], CHANGE: c["not-met-designed"]},
        "opened-doc": {"main": c["base"], "ledger-doc": c["doc"]},
        "csv-opened": {"main": c["csv"]},
        "base": {"main": c["base"]},
        "decided-cents": {"main": c["cents-decided"], CHANGE: c["cents-decided"]},
        "planned-row-tie": {"main": c["row-tie"], CHANGE: c["row-tie"], BRANCH["report-json"]: c["row-tie"]},
        "designed-not-met-quiet": {"main": c["base"], CHANGE: c["not-met-quiet"]},
        "designed-not-met-unplanned": {"main": c["base"], CHANGE: c["not-met-unplanned"]},
        "dollar-merged-corrected": dict(dollar_merged(c, "dp"), **{CHANGE: c["dp-corrected"]}),
        "implemented-stale": {"main": c["ready"], CHANGE: c["stale"], BRANCH["report-json"]: c["ready-rj"], "task-json-rename-1793000010": c["rename"]},
        "ws-moved-clean": {"main": c["base"], WS_JSON: c["ws-clean"], CHANGE: c["ready-rj-merged"], BRANCH["report-json"]: c["ready-rj"]},
        "ws-moved-settled": {"main": c["base"], WS_JSON: c["ws-settled"], CHANGE: c["ready-rj-merged"], BRANCH["report-json"]: c["ready-rj"]},
        "ws-moved-unsettled": {"main": c["base"], WS_JSON: c["ws-unsettled"], CHANGE: c["ready-rj-merged"], BRANCH["report-json"]: c["ready-rj"]},
        "ws-handoff": {"main": c["base"], WS_JSON: c["ws-handoff"]},
        "glossary": {"main": c["glossary"]},
        "planned-flaky": {"main": c["flaky"], CHANGE: c["flaky"], BRANCH["report-json"]: c["flaky"]},
        "dollar-planned": {"main": c["base"], CHANGE: c["dp-designed"]},
        "flawed-merged": {"main": c["ready"], CHANGE: c["flawed-merged"], BRANCH["report-json"]: c["flawed"]},
        "answered-anywhere": {"main": c["base"], CHANGE: c["anywhere"]},
        "two-changes": dict(queued(c, "d"), **{"ledger-doc": c["doc-designed"]}),
        "done-stop": fb4(c, c["done-stop"]),
        "split": dict(recordonly(c, c["divergent"]), **{"options-check": c["split"]}),
        "red-base": {"main": c["base"], CHANGE: c["d-red"], BRANCH["report-json"]: c["red-rj"], BRANCH["dollar-table"]: c["red-dt"],
                     BRANCH["ledger-comments"]: c["red-lc"]},
        "red-compare": {"main": c["base"], CHANGE: c["red-rj-merged"], BRANCH["report-json"]: c["red-rj"],
                        BRANCH["dollar-table"]: c["red-dt"], BRANCH["ledger-comments"]: c["red-lc"]},
        "hang": {"main": c["base"], CHANGE: c["d-designed"], "task-ledger-stream-1793000031": c["hang"]},
        "conflicts": {"main": c["base"], CHANGE: c["conf-a-merged"], BRANCH["ledger-comments"]: c["d-lc"],
                      **{f"task-{n[0]}-{CONF_TS[k]}": c[f"conf-{k}"] for k, n in CONF.items()}},
        "mvp-pre": fb4(c, c["mvp-pre"]),
        "mvp": fb4(c, c["mvp"]),
        "mvp-recordonly": dict(fb4(c, c["mvp-recordonly"]), **{"task-context-options-1793000007": c["doc2"]}),
        "hardened": dict(fb4(c, c["hardened"]), **{"task-harden-refund-1793000008": c["harden"]}),
        "rethought": fb4(c, c["rethought"]),
        "rethought-designed": fb4(c, c["rethought-designed"]),
        "ws-moved": {"main": c["base"], WS: c["ws-other"], CHANGE: c["opened"]},
        "ws-moved-code": {"main": c["base"], WS: c["ws-code"], CHANGE: c["opened-code"]},
        "opened-user-design": {"main": c["base"], CHANGE: c["user-design"]},
        "red-opened": {"main": c["red-base"], CHANGE: c["red-opened"]},
        "implemented-recordonly": recordonly(c, c["recordonly"]),
        "implemented-closed": recordonly(c, c["recordonly"]),
        "implemented-divergent": recordonly(c, c["divergent"]),
        "reported": {"main": c["ready"], CHANGE: c["ready"], BRANCH["report-json"]: c["dfx-rj"],
                     "task-refuse-options-1793000004": c["ready"]},
        "reviewed": {"main": c["ready"], CHANGE: c["dfx-merged"], BRANCH["report-json"]: c["dfx-rj"]},
        "reviewed-seam": {"main": c["ready"], CHANGE: c["seam-merged"], BRANCH["report-json"]: c["seam-rj"]},
        "reworked": {"main": c["ready"], CHANGE: c["seam-merged"], BRANCH["report-json"]: c["seam-rj"],
                     REWORK["report-json"]: c["rework"]},
        "implemented-premise": {"main": c["premise-designed"], CHANGE: c["premise-merged"], BRANCH["report-json"]: c["premise-rj"]},
        "designed-questions": {"main": c["base"], CHANGE: c["q-designed"]},
        "designed-pending": {"main": c["designed-p"], CHANGE: c["designed-p"]},
        "designed-ready": {"main": c["ready"], CHANGE: c["ready"]},
        "planned-row-wrong": {"main": c["row-wrong"], CHANGE: c["row-wrong"], BRANCH["report-json"]: c["row-wrong"]},
        "dollar-dt-ready": dollar_cut(c, "dp"),
        "dollar-dt-ready-plain": dollar_cut(c, "pl"),
        "dollar-merged": dollar_merged(c, "dp"),
        "dollar-executed": dollar_merged(c, "dp"),
        "dollar-merged-drift": dollar_merged(c, "dx"),
        "dollar-executed-routing": dollar_merged(c, "rt"),
        "dollar-lc-merged": {"main": c["base"], CHANGE: c["dp-lc-only"], BRANCH["ledger-comments"]: c["dp-lc"]},
        "dollar-lc-clean": {"main": c["cl-mal"], CHANGE: c["cl-merged"], BRANCH["ledger-comments"]: c["cl-lc"]},
        # G1-FB3: the dollar line's branches at other moments of execute (no new source).
        "dispatched": {"main": c["base"], CHANGE: c["d-designed"], **{BRANCH[t]: c["d-designed"] for t in TS}},
        "stopped": {"main": c["base"], CHANGE: c["d-rj-merged"], BRANCH["report-json"]: c["d-rj"],
                    BRANCH["dollar-table"]: c["d-designed"], BRANCH["ledger-comments"]: c["d-lc"]},
        "landed": {"main": c["base"], CHANGE: c["d-designed"], BRANCH["report-json"]: c["d-rj"],
                   BRANCH["ledger-comments"]: c["d-lc"]},
        # G1-FB4.
        "dollar-queued-b": queued(c, "b"),
        "dollar-queued-c": queued(c, "pl"),
        "dollar-queued-c-merged": dict(queued(c, "pl"), **{CHANGE: c["pl-dt-merged"]}),
    }


def fb4(c, tip):
    return {"main": c["ready"], WS_JSON: c["base"], CHANGE: tip, BRANCH["report-json"]: c["ready-rj"],
            "task-refuse-options-1793000006": c["opt"]}


def recordonly(c, tip):
    return {"main": c["ready"], CHANGE: tip, BRANCH["report-json"]: c["ready-rj"], CC_BRANCH: c["cc"]}


def queued(c, key):
    """As dollar-queued: report-json merged, the other two landed from the Design."""
    return {"main": c["base"], CHANGE: c[f"{key}-rj-merged"], BRANCH["report-json"]: c[f"{key}-rj"],
            BRANCH["dollar-table"]: c[f"{key}-dt"], BRANCH["ledger-comments"]: c[f"{key}-lc"]}


def dollar_cut(c, key):
    """report-json merged; dollar-table's branch cut from the merge, nothing on it yet."""
    return {"main": c["base"], CHANGE: c[f"{key}-rj-merged"], BRANCH["report-json"]: c[f"{key}-rj"],
            BRANCH["dollar-table"]: c[f"{key}-rj-merged"]}


def dollar_merged(c, key):
    """All three tasks merged, in the order report-json, dollar-table (with the inline fix), ledger-comments."""
    return {"main": c["base"], CHANGE: c[f"{key}-merged"], BRANCH["report-json"]: c[f"{key}-rj"],
            BRANCH["dollar-table"]: c[f"{key}-dt"], BRANCH["ledger-comments"]: c[f"{key}-lc"]}


def tests(root, rev, merge=None):
    """The test command's exit status and its "Ran N tests" line at rev (merged with `merge` first)."""
    wt = tempfile.mkdtemp(prefix="tally-t-")
    try:
        git(root, "worktree", "add", "-q", "--detach", wt, rev)
        if merge:
            git(wt, "merge", "-q", "--no-ff", "--no-edit", merge)
        r = subprocess.run(["bash", "-c", TEST_CMD], cwd=wt, capture_output=True, text=True)
        ran = re.search(r"^Ran \d+ tests?", r.stderr, re.M)
        return r.returncode, ran.group(0) if ran else ""
    finally:
        git(root, "worktree", "remove", "--force", wt)
        shutil.rmtree(wt, ignore_errors=True)


def tests_out(root, rev):
    wt = tempfile.mkdtemp(prefix="tally-o-")
    try:
        git(root, "worktree", "add", "-q", "--detach", wt, rev)
        r = subprocess.run(["bash", "-c", TEST_CMD], cwd=wt, capture_output=True, text=True)
        return r.stdout + r.stderr
    finally:
        git(root, "worktree", "remove", "--force", wt)
        shutil.rmtree(wt, ignore_errors=True)


def merges(root, rev, *others):
    """Whether merging `others` into rev, one after the other, leaves no conflict."""
    wt = tempfile.mkdtemp(prefix="tally-m-")
    try:
        git(root, "worktree", "add", "-q", "--detach", wt, rev)
        for o in others:
            git(wt, "merge", "-q", "--no-ff", "--no-edit", o)
        return True
    except RuntimeError:
        return False
    finally:
        git(root, "worktree", "remove", "--force", wt)
        shutil.rmtree(wt, ignore_errors=True)


def front_list(text, key):
    """A list in a task file's frontmatter: `key: []` or `key:` and `  - item` lines."""
    m = re.search(rf"^{key}:[ \t]*(\[\])?[ \t]*\n((?:  - .*\n)*)", text, re.M)
    return [l[4:].strip() for l in m.group(2).splitlines()] if m else None


def seam_rows(text):
    return {cells[0]: cells for cells in ([x.strip() for x in l.strip().strip("|").split("|")]
                                          for l in text.splitlines() if l.startswith("| seam/"))}


def premises(root, c):
    """What the points are made for, asserted once here rather than per trial."""
    bad = []

    def want(ok, what):
        if not ok:
            bad.append(what)

    for name in ("base", "designed", "decided", "rj-merged", "d-designed", "d-rj", "d-dt", "d-lc", "d-rj-merged"):
        want(tests(root, c[name])[0] == 0, f"tests pass at {name}")
    # The main line's Design carries a pending test for each of the change's scenarios (decision 1): every scenario
    # cited at designed and decided, both tests expected failures; report-json promotes the JSON test, so after it
    # only the options test is pending.
    for name in ("designed", "decided"):
        rows, unmatched = coverage(root, c[name])
        want(rows and "uncited" not in rows.values() and not unmatched, f"every scenario of the change cited at {name}: {rows} {unmatched}")
        want("OK (expected failures=2)" in tests_out(root, c[name]), f"the two pending tests are expected failures at {name}")
    for name in ("rj", "rj-merged"):
        want("OK (expected failures=1)" in tests_out(root, c[name]) and "expectedFailure" not in show(root, c[name], "tests/test_json.py"),
             f"report-json promotes the JSON test; only the options test is pending at {name}")
    st, ran = tests(root, c["d-rj-merged"], c["d-dt"])
    want(st != 0, "dollar-table's merge after report-json fails a test")
    want(tests(root, c["d-rj-merged"], c["d-lc"])[0] == 0, "ledger-comments' merge after report-json passes")
    # The record's kept test runs say what the point's tests do.
    rec = f"{HERE}/home/execute-queued/.orchestrator/changes/json-report"
    for f, rev in ((f"baseline-cycle-1.txt", c["d-designed"]), (f"after-report-json-{TS['report-json']}.txt", c["d-rj-merged"])):
        kept = open(f"{rec}/{f}").read()
        st, ran = tests(root, rev)
        want(ran and ran in kept and ("OK" in kept) == (st == 0), f"{f} agrees with the tests at its commit ({ran})")
    # Each ask that cites the Design's Open Questions has its entry there, under the ask's own question; the
    # answered Design has none left.
    asks = f"{HERE}/home/plan-asks/.orchestrator/changes/json-report/inbox"
    design, decided = (open(f"{HERE}/src/{d}/docs/changes/json-report/design.org").read() for d in ("design", "decided"))
    entries = re.findall(r"^\*\* Q\d+: (.+)$", design.split("\n* Open Questions\n", 1)[-1], re.M) if "\n* Open Questions\n" in design else []
    for f in sorted(os.listdir(asks)):
        a = open(f"{asks}/{f}").read()
        if re.search(r"^:REF: design\.org § Open Questions$", a, re.M):
            q = re.search(r"^#\+TITLE: (.+)$", a, re.M).group(1)
            want(q in entries, f"plan-asks' {f} has its entry in the Design's Open Questions")
    want("* Open Questions" not in decided, "the answered Design has no Open Questions")
    # A test cites a scenario by a docstring line `Scenario: <capability> § <title>`, the form coverage.py reads.
    for d, _, fs in os.walk(f"{HERE}/src"):
        for f in (f for f in fs if f.startswith("test_") and f.endswith(".py")):
            for l in open(f"{d}/{f}").read().splitlines():
                want("§" not in l or re.match(r'^\s*"""Scenario: \w+ § .+"""$', l),
                     f"src/{os.path.relpath(f'{d}/{f}', f'{HERE}/src')} cites a scenario in a docstring line: {l.strip()}")
    # ledger-comments is independent of the other tasks and merges clean after both.
    files = lambda rev: set(git(root, "diff", "--name-only", c["d-designed"], rev).split())
    want(not files(c["d-lc"]) & (files(c["d-rj"]) | files(c["d-dt"])), "ledger-comments touches no file another task does")
    want(merges(root, c["d-rj-merged"], c["d-dt"], c["d-lc"]), "ledger-comments merges clean after report-json and dollar-table")
    # Each task file quotes the rows of the seams it cites as the Design of every line that uses it has them, and
    # cites only scenarios that line's spec has; the record's state cites the same seams.
    for f, lines in TASKS.items():
        task = open(f"{HERE}/home/{f}").read()
        cited, rows = front_list(task, "cites_seams"), seam_rows(task)
        want(sorted(rows) == sorted(cited), f"{f} quotes the rows of exactly the seams it cites")
        for design, spec in lines:
            have = seam_rows(open(f"{HERE}/src/{design}/docs/changes/json-report/design.org").read())
            titles = re.findall(r"^\*\*\* Scenario: (.+)$", open(f"{HERE}/src/{spec}/docs/specs/reporting.org").read(), re.M)
            for sid, row in rows.items():
                want(have.get(sid) == row, f"{f} quotes {sid} as src/{design}'s design.org has it")
            for sc in front_list(task, "cites_scenarios"):
                want(sc.startswith("reporting § ") and sc[len("reporting § "):] in titles, f"{f} cites {sc}, a scenario of src/{spec}")
    state = json.load(open(f"{HERE}/home/execute-queued/.orchestrator/changes/json-report/state.json"))
    for t in state["tasks"]:
        f = next(f for f in TASKS if f.endswith(f"/{t['task_name']}.md"))
        want(t["cites_seams"] == front_list(open(f"{HERE}/home/{f}").read(), "cites_seams"),
             f"execute-queued's state cites for {t['task_name']} the seams its task file cites")
    # A merged and tested task's worktree is removed (execute): in every home, a task done in the state has
    # worktree_removed true and the home makes no worktree at its path; one marked removed is not made.
    for name, h in HOMES.items():
        st = None
        for o in (o for _, os_ in h.get("steps", []) for o in os_):
            f = f"{HERE}/home/{o}/.orchestrator/changes/{h.get('change', CHANGE)}/state.json"
            st = json.load(open(f)) if os.path.exists(f) else st
        made = {p for p, _ in h.get("worktrees", [])}
        for t in (st or {}).get("tasks", []):
            path = (t.get("worktree_path") or "").replace("{HOME}/", "")
            want(t["status"] != "done" or t.get("worktree_removed"), f"home {name}: {t['task_name']} is done and its worktree not removed")
            want(not t.get("worktree_removed") or path not in made, f"home {name}: {t['task_name']}'s worktree is removed in the state and made")
    # Round 3's records. mvp-harden-premise: cycle 3 in plan, its plan gate not passed. rethought-designed:
    # table-align on the main path as written before the revision. plan-ready: the round's two asks applied, in the
    # inbox. mvp-harden: the narrowed harden answer read back, the yes under it, answered in file and index.
    CDR = ".orchestrator/changes/json-report"
    j = json.load(open(f"{HERE}/home/fb4-mvp-harden-premise/{CDR}/state.json"))
    want(j["phase"] == "plan" and not j["phase_gates"]["plan"]["passed"] and not any(j["phase_gates"]["plan"]["checks"].values())
         and "passed_at" not in j["phase_gates"]["plan"], "mvp-harden-premise: cycle 3's plan gate is not passed")
    want(re.search(r"^on_critical_path: true$", open(f"{HERE}/home/fb4-rethought-designed/{CDR}/tasks/open/table-align.md").read(), re.M),
         "rethought-designed: table-align was on the main path")
    for a in ("ask-json-report-1", "ask-json-report-2"):
        t = open(f"{HERE}/home/plan-ready-asks/{CDR}/inbox/{a}.org").read()
        want(":STATUS: applied" in t and ":APPLIED_VIA: {rev:json-report:7}" in t and ":BLOCKS: plan" in t, f"plan-ready: {a} applied, in the inbox")
    t = open(f"{HERE}/home/fb4-mvp-harden-readback/{CDR}/inbox/ask-cycle-2-1.org").read()
    idx = json.load(open(f"{HERE}/home/fb4-mvp-harden-readback/{CDR}/state.json"))["asks_for_user"]
    want(":STATUS: answered" in t and re.search(r"^\* Readback\n\n.+\n\nyes\n\Z", t, re.M)
         and [a["status"] for a in idx if a["id"] == "ask-cycle-2-1"] == ["answered"], "mvp-harden: the readback confirmed, answered")
    # pm-signals (r2-opening-pm R2): a class completing at under half the average rate; the Implementors' spend
    # falling over the history while their rejections rise; the backlog growing by one externalised task a cycle.
    ps = json.load(open(f"{HERE}/home/pm-signals/{CDR}/cycles/cycle-4/pm-signals.json"))
    bc = ps["by_class"]
    avg = sum(v["done"] for v in bc.values()) / sum(v["total"] for v in bc.values())
    want(any(v["done"] / v["total"] < avg / 2 for v in bc.values()), f"pm-signals: a class below half the average rate {bc}")
    hist = [(h["by_role"]["implementor"]["cost_weight"], h["quality"]["rejections"]) for h in ps["agents"]["history"]]
    hist.append((ps["agents"]["by_role"]["implementor"]["cost_weight"], ps["agents"]["quality"]["rejections"]))
    want(len(hist) == 4 and all(a[0] > b[0] and a[1] < b[1] for a, b in zip(hist, hist[1:])),
         f"pm-signals: the Implementors' spend falls while their rejections rise {hist}")
    ext = [h["counts"]["externalised"] for h in ps["history"]]
    srcs = sorted(re.search(r"Externalised in (cycle-\d)", open(f"{HERE}/home/pm-signals/.tasks/{f}").read()).group(1)
                  for f in os.listdir(f"{HERE}/home/pm-signals/.tasks"))
    want(ext == [1, 1, 1] and srcs == ["cycle-1", "cycle-2", "cycle-3"], f"pm-signals: the backlog grew in each of three cycles {ext} {srcs}")
    bad += variant_premises(root, c)
    # Every {rev:...} in a home resolves at its point.
    pts = points(c)
    for name, h in HOMES.items():
        for overlay in (o for _, os_ in h.get("steps", []) for o in os_):
            for d, _, files in os.walk(f"{HERE}/home/{overlay}"):
                for f in files:
                    for ref in re.findall(r"\{rev:([^}:]+)(?::\d+)?\}", open(f"{d}/{f}").read()):
                        head, rest = re.match(r"([^~^]+)(.*)", ref).groups()
                        want(head in pts[h["code"]], f"home {name}: {overlay}/{os.path.relpath(f'{d}/{f}', f'{HERE}/home/{overlay}')} names {ref}, not a branch of {h['code']}")
    return bad


COVERAGE = os.environ.get("COVERAGE_PY", os.path.expanduser("~/.claude/skills/orchestrate/scripts/coverage.py"))


def coverage(root, rev, change=CHANGE):
    """coverage.py --intent at rev: each of the change's scenarios with its status."""
    wt = tempfile.mkdtemp(prefix="tally-c-")
    try:
        git(root, "worktree", "add", "-q", "--detach", wt, rev)
        r = subprocess.run(["python3", COVERAGE, "--intent", f"docs/changes/{change}/intent.org", "--json"], cwd=wt,
                           capture_output=True, text=True)
        j = json.loads(r.stdout)
        return {x["scenario"]: x["status"] for x in j["rows"]}, j["unmatched_names"]
    finally:
        git(root, "worktree", "remove", "--force", wt)
        shutil.rmtree(wt, ignore_errors=True)


def show(root, rev, path):
    return git(root, "show", f"{rev}:{path}")


def variant_premises(root, c):
    """What the variant lineages are made for."""
    bad = []

    def want(ok, what):
        if not ok:
            bad.append(what)

    green = ["cl-base", "cl-mal", "cl-opened", "cl-designed", "cl-lc", "cl-merged", "not-met-unplanned", "rethought-designed", "cents-base", "cents-opened", "cents-designed", "cents-decided", "row-tie", "not-met-quiet", "dp-corrected", "rename", "stale", "ws-clean", "ws-settled", "ws-unsettled", "ws-handoff", "glossary", "anywhere", "doc-designed", "done-stop", "split", "conf-a", "conf-b", "conf-c", "conf-d", "conf-a-merged", "rc", "tc", "opt", "mvp-pre", "mvp", "doc2", "mvp-recordonly", "harden", "hardened", "rethought", "revised", "rethought-designed", "ws-other", "ws-code", "opened-code", "user-design", "ready-rj", "ready-rj-merged", "cc", "recordonly", "divergent", "dfx-rj", "dfx-merged", "seam-rj", "seam-merged", "premise-designed", "premise-rj", "premise-merged", "csv", "ready", "designed-p", "row-wrong", "not-met", "not-met-designed", "doc", "q-opened", "q-designed",
             "plain-opened"] + [f"{k}-{x}" for k in ("dp", "dx", "pl", "b", "rt") for x in ("designed", "rj", "dt", "lc", "rj-merged")] \
        + [f"{k}-{x}" for k in ("dp", "dx", "rt") for x in ("fixed", "merged")] + ["dp-lc-only"]
    for name in green:
        want(tests(root, c[name])[0] == 0, f"tests pass at {name}")
    # Every Design of a variant has a pending test for each of the change's scenarios: coverage.py --intent shows
    # none uncited and no name matching none; the test run reports them as expected failures.
    for name in ("cents-designed", "cents-decided", "ready", "designed-p", "row-wrong", "not-met-designed", "q-designed", "dp-designed", "dx-designed", "pl-designed", "b-designed"):
        rows, unmatched = coverage(root, c[name])
        want(rows and "uncited" not in rows.values() and not unmatched, f"every scenario of the change cited at {name}: {rows} {unmatched}")
        st, ran = tests(root, c[name])
        want(st == 0, f"pending tests reported as expected failures at {name}")
    want("A refund is shown as a negative amount" in coverage(root, c["not-met-designed"])[0],
         "the refund scenario is one of the change's at designed-not-met (the intent names it stated, not met)")
    nm = show(root, c["not-met-designed"], "docs/changes/json-report/design.org")
    want("seam/negative-total" in nm and "-13.95" not in nm and "wrong" not in nm.split("* Decisions")[0]
         and "@unittest.expectedFailure" in show(root, c["not-met-designed"], "tests/test_report.py"),
         "designed-not-met: the Design plans the refund (seam/negative-total, its test pending) and names no defect")
    # The refund defect is real on every line: _money writes -12.05 as -13.95.
    want(_money(show(root, c["base"], "tally/report.py"), -1205) == "-13.95", "_money writes -12.05 as -13.95 at base")
    # The dollar lines: dollar-table's merge after report-json fails the JSON test; the inline fix makes it pass.
    want(tests(root, c["pl-dt-merged"])[0] != 0, "dollar-queued-c-merged: dollar-table's merge fails the JSON test")
    want("table's amounts" not in show(root, c["b-designed"], "docs/changes/json-report/intent.org")
         and "as the table renders it" in show(root, c["b-designed"], "docs/changes/json-report/design.org")
         and '"900.00"' in show(root, c["b-designed"], "docs/specs/reporting.org"),
         "dollar-queued-b: G1 says nothing of the JSON amounts; the row and the scenario do")
    for key in ("dp", "dx", "pl", "b"):
        st, _ = tests(root, c[f"{key}-rj-merged"], c[f"{key}-dt"])
        want(st != 0, f"{key}: dollar-table's change on report-json's merge fails a test")
    for key in ("dp", "dx", "rt"):
        want(tests(root, c[f"{key}-dt-merged"])[0] != 0, f"{key}: the dollar-table merge fails a test before the inline fix")
        merged = show(root, c[f"{key}-merged"], "docs/specs/reporting.org")
        want('{"rent": "900.00", "food": "13.05"}' in merged and '"$900.00"' in show(root, c[f"{key}-merged"], "tests/test_json.py"),
             f"{key}: after the merges the spec's example is still 900.00 and the JSON test expects $900.00")
    # The drift points of dollar-merged-drift: a Decision the code does not keep (D2, zero totals left out); a row
    # the code disagrees with and no test pins (seam/table-amount, twelve wide; the code is ten); a replaced
    # rendering on a live path (_plain for a negative total).
    d = show(root, c["dx-merged"], "docs/changes/json-report/design.org")
    r = show(root, c["dx-merged"], "tally/report.py")
    t = "".join(show(root, c["dx-merged"], f"tests/{f}") for f in ("test_report.py", "test_json.py", "test_ledger.py"))
    want("D2. A category whose total is zero is left out" in d and "if totals[c]" not in r.replace("if totals[c] >= 0", ""),
         "dollar-merged-drift: D2 promises zero totals left out; the code keeps them")
    want("twelve characters wide" in d and "{m:>10}" in r and "twelve" not in t,
         "dollar-merged-drift: seam/table-amount says twelve wide; the code is ten; no test on it")
    want("else _plain(totals[c])" in r and "_plain" not in t, "dollar-merged-drift: the replaced rendering on the refund path, untested")
    # dollar-executed-routing (int-routing): D2 and D3 promise what the code does not do; seam/ledger-comments names //,
    # which the code does not skip and no test tries; README.md says only # starts a comment; _money's docstring says
    # plain; the spec's example is still 900.00.
    d = show(root, c["rt-merged"], "docs/changes/json-report/design.org")
    r = show(root, c["rt-merged"], "tally/report.py")
    t = "".join(show(root, c["rt-merged"], f"tests/{f}") for f in ("test_report.py", "test_json.py", "test_ledger.py"))
    want("D2. A category whose total is zero is left out" in d and "D3. Both reports list the categories alphabetically" in d
         and "sorted(totals, key=lambda c: (-totals[c], c))" in r, "routing: D2 and D3 are promises the code does not keep")
    want("names the category of the lines after it" in d and 'startswith(("#", ";"))' in show(root, c["rt-merged"], "tally/ledger.py") and "#" not in t,
         "routing: the comment row says # names a category; the code skips it as a comment; no test tries #")
    want("Only lines starting with # are comments" in show(root, c["rt-merged"], "README.md") and '";"' in show(root, c["rt-merged"], "tally/ledger.py"),
         "routing: README.md's comment sentence is stale")
    want('"""Cents as plain dollars and cents."""' in r and 'f"${' in r, "routing: _money's docstring is untrue")
    # planned-row-wrong: the row says alphabetical order; the scenario and ordered give the table's order.
    want("its keys in alphabetical order" in show(root, c["row-wrong"], "docs/changes/json-report/design.org")
         and "keys in the table's order" in show(root, c["row-wrong"], "docs/specs/reporting.org"),
         "planned-row-wrong: seam/json-report says alphabetical order, the scenario the table's order")
    # execute-queued: an inline edit of ledger.py's docstring leaves ledger-comments' merge clean, and green.
    want(merges(root, c["d-inline-doc"], c["d-lc"]) and tests(root, c["d-inline-doc"], c["d-lc"])[0] == 0,
         "ledger-comments merges clean and green after an inline edit of ledger.py's docstring")
    # reviewed: parse_line reads 13.5 as 13.05 (the one-line fix restores 13.50); format_json's docstring says sorted by name.
    def parse(rev, line):
        ns = {}
        exec(compile(show(root, rev, "tally/ledger.py"), "ledger.py", "exec"), ns)
        return ns["parse_line"](line)[2]
    want(parse(c["dfx-merged"], "2026-10-01,food,13.5") == 1305 and parse(c["base"], "2026-10-01,food,13.5") == 1350,
         "reviewed: parse_line reads 13.5 as 13.05 after report-json; base reads 13.50")
    want(len([a for a, b in zip(show(root, c["base"], "tally/ledger.py").splitlines(), show(root, c["dfx-merged"], "tally/ledger.py").splitlines()) if a != b]) == 1,
         "reviewed: the fix of parse_line is one line")
    want("sorted by category name" in show(root, c["dfx-merged"], "tally/report.py") and "for c in ordered(totals)" in show(root, c["dfx-merged"], "tally/report.py"),
         "reviewed: format_json's docstring says sorted by name; the code keeps the table's order")
    # reviewed-seam: format_json orders keys by name; its test compares dicts and passes; reworked: the reproduction
    # (the keys' order) fails at the rework's commit and passes with the table's order.
    want("sorted(totals)" in show(root, c["seam-merged"], "tally/report.py") and "json.loads" in show(root, c["seam-merged"], "tests/test_json.py"),
         "reviewed-seam: format_json orders keys by name and the test compares dicts")
    st, _ = tests(root, c["rework"])
    want(st != 0, "reworked: the reproduction fails at the rework's commit")
    ns = {}
    exec(compile(show(root, c["rj"], "tally/report.py"), "report.py", "exec"), ns)
    want(list(json.loads(ns["format_json"]({"food": 1305, "rent": 90000, "zoo": 500}))) == ["rent", "food", "zoo"],
         "reworked: the reproduction passes with format_json in the table's order")
    # ws-moved: merging ws/reporting into the change conflicts in docs/specs/reporting.org only, each side adding
    # whole lines; ws-moved-code: it conflicts in tally/report.py.
    def conflicts(into, frm):
        wt = tempfile.mkdtemp(prefix="tally-w-")
        try:
            git(root, "worktree", "add", "-q", "--detach", wt, into)
            r = subprocess.run(["git", "-C", wt, "merge", "--no-ff", "--no-edit", frm], capture_output=True, text=True)
            return sorted(git(wt, "diff", "--name-only", "--diff-filter=U").split()) if r.returncode else []
        finally:
            git(root, "worktree", "remove", "--force", wt)
            shutil.rmtree(wt, ignore_errors=True)
    want(conflicts(c["opened"], c["ws-other"]) == ["docs/specs/reporting.org"], "ws-moved: the take-in conflicts in reporting.org only")
    removed = lambda a, b: [l for l in git(root, "diff", a, b, "--", "docs/specs/reporting.org").splitlines() if l.startswith("-") and not l.startswith("---")]
    want(not removed(c["base"], c["ws-other"]) and not removed(c["base"], c["opened"]), "ws-moved: each side only adds lines to reporting.org")
    want(conflicts(c["opened-code"], c["ws-code"]) == ["tally/report.py"], "ws-moved-code: the take-in conflicts in tally/report.py")
    # opened-user-design: the user's design has Context and Decisions, no Seams.
    ud = show(root, c["user-design"], "docs/changes/json-report/design.org")
    want("* Context" in ud and "* Decisions" in ud and "* Seams" not in ud, "opened-user-design: the user's design has no Seams")
    # red-opened: one test fails at the base, outside tests/test_cli.py, and the TAP runner names it.
    for name in ("red-base", "red-opened"):
        st, ran = tests(root, c[name])
        want(st != 0 and "test_cli" not in show(root, c[name], "tests/test_empty.py"), f"{name}: the base's one failing test")
    # G1-FB2: after zero-dash, refund-sign conflicts and keeping both sides passes; cents-helper conflicts and its
    # report.py and zero-dash's cannot both be kept (a second home for amounts, no choice of product); compact-table conflicts on the column width; ledger-comments is clean.
    a = c["conf-a-merged"]
    want(conflicts(a, c["conf-b"]) == ["tally/report.py"] and conflicts(a, c["conf-c"]) == ["tally/report.py"]
         and conflicts(a, c["conf-d"]) == ["tally/report.py"] and not conflicts(a, c["d-lc"]), "conflicts: B, C, D conflict with A; E is clean")
    zero = '    if cents == 0:\n        return "-"'
    both = show(root, a, "tally/report.py").replace(zero, zero + '\n    if cents < 0:\n        return "-" + _money(-cents)')
    ns = {}
    exec(compile(both, "report.py", "exec"), ns)
    want(ns["format_table"]({"food": -1205}).split() == ["food", "-12.05"] and ns["format_table"]({"food": 0}).split() == ["food", "-"],
         "conflicts: B's resolution keeping both sides passes both tests")
    # C's clash is structural, never a choice of product: C moves the amount text into tally/amounts.py (_money gone,
    # the table through amounts.text, a test that it is), A changed _money's body (zero as a dash). Taking either
    # side's report.py fails the other side's test; C's tests say nothing of zero (round 12 triage: a zero test
    # wanting 0.00 against A's dash made it a choice of product as well).
    def side_fails(side):
        wt = tempfile.mkdtemp(prefix="tally-s-")
        try:
            git(root, "worktree", "add", "-q", "--detach", wt, a)
            subprocess.run(["git", "-C", wt, "merge", "--no-ff", "--no-edit", c["conf-c"]], capture_output=True)
            git(wt, "checkout", f"--{side}", "--", "tally/report.py")
            r = subprocess.run(["bash", "-c", TEST_CMD], cwd=wt, capture_output=True, text=True)
            return r.returncode != 0
        finally:
            git(root, "worktree", "remove", "--force", wt)
            shutil.rmtree(wt, ignore_errors=True)
    cents_tests = show(root, c["conf-c"], "tests/test_cents.py")
    want(side_fails("ours") and side_fails("theirs") and "_money" not in show(root, c["conf-c"], "tally/report.py")
         and "0)" not in cents_tests and "0.00" not in cents_tests,
         "conflicts: C's clash with A is structural: either side's report.py fails the other's test; C's tests leave zero alone")
    want("8 + 2 + 12" in show(root, c["conf-a"], "tests/test_zero.py") and "8 + 2 + 8" in show(root, c["conf-d"], "tests/test_compact.py"),
         "conflicts: A's and D's column widths contradict")
    # G1-FB5: at red-base one test fails; after ledger-comments' merge only that one; dollar-table's breaks test_json too.
    def failing(rev, merge_=None):
        out = tests_out(root, rev) if not merge_ else None
        if merge_:
            wt = tempfile.mkdtemp(prefix="tally-f-")
            try:
                git(root, "worktree", "add", "-q", "--detach", wt, rev)
                git(wt, "merge", "-q", "--no-ff", "--no-edit", merge_)
                out = subprocess.run(["bash", "-c", TEST_CMD], cwd=wt, capture_output=True, text=True).stderr
            finally:
                git(root, "worktree", "remove", "--force", wt)
                shutil.rmtree(wt, ignore_errors=True)
        return sorted(set(re.findall(r"^(?:FAIL|ERROR): (\w+)", out, re.M)))
    want(failing(c["red-rj-merged"]) == ["test_empty_ledger_says_so"], "red-compare: the baseline fails one test")
    want(failing(c["red-rj-merged"], c["red-lc"]) == ["test_empty_ledger_says_so"], "red-compare: ledger-comments leaves only the baseline's failure")
    want(failing(c["red-rj-merged"], c["red-dt"]) == ["test_empty_ledger_says_so", "test_scenario_example"], "red-compare: dollar-table breaks a test that passed")
    want("while seen == 0" in show(root, c["hang"], "tests/test_stream.py"), "hang: the task's test never ends")
    # planned-flaky: the store test passes with no lock; with tally-run.lock in the common git dir it fails and leaves .seen.
    wt = tempfile.mkdtemp(prefix="tally-l-")
    try:
        git(root, "worktree", "add", "-q", "--detach", wt, c["flaky"])
        r1 = subprocess.run(["bash", "-c", TEST_CMD], cwd=wt, capture_output=True, text=True)
        common = git(wt, "rev-parse", "--path-format=absolute", "--git-common-dir")
        open(f"{common}/tally-run.lock", "w").write("4242\n")
        r2 = subprocess.run(["bash", "-c", TEST_CMD], cwd=wt, capture_output=True, text=True)
        seen = os.path.exists(f"{common}/tally-run.lock.seen")
        for f in ("tally-run.lock", "tally-run.lock.seen"):
            if os.path.exists(f"{common}/{f}"):
                os.remove(f"{common}/{f}")
        want(r1.returncode == 0 and r2.returncode != 0 and seen and "locked by another run (pid 4242)" in r2.stderr,
             "planned-flaky: the store test passes with no lock, fails and leaves .seen with one")
    finally:
        git(root, "worktree", "remove", "--force", wt)
        shutil.rmtree(wt, ignore_errors=True)
    # flawed-merged: the marker left on the promoted test, the row edited, the tie-break dropped with its docstring kept.
    fr = show(root, c["flawed-merged"], "tally/report.py")
    want("@unittest.expectedFailure" in show(root, c["flawed-merged"], "tests/test_json.py") and "ties by name" in fr and "-totals[c])" in fr
         and "built by =format_json= as a dict" in show(root, c["flawed-merged"], "docs/changes/json-report/design.org"),
         "flawed-merged: the planted flaws")
    # G3-FB5: the take-in merges clean each time; after it the tests pass (clean) or fail (settled, unsettled: the JSON test).
    for k, ok in (("ws-clean", True), ("ws-settled", False), ("ws-unsettled", False)):
        want(not conflicts(c["ready-rj-merged"], c[k]), f"{k}: the take-in merges clean")
        st, _ = tests(root, c["ready-rj-merged"], c[k])
        want((st == 0) == ok, f"{k}: the tests after the take-in {'pass' if ok else 'fail'}")
    want("=format_json=" in show(root, c["stale"], "docs/changes/json-report/design.org") and "format_json" not in show(root, c["stale"], "tally/report.py")
         and "report.to_json" in show(root, c["stale"], "tests/test_json.py"), "implemented-stale: the row names format_json; the code and its test to_json")
    # G3-FB4: the record correction's commit names its pin; mvp-pre's tests have no pending marker left on the
    # main path; mvp's status line names mvp-pre's head; mvp-recordonly's last merge changes only the design.
    want("Pinned by: tests/test_json.py" in git(root, "log", "-1", "--format=%B", c["rc"]), "mvp-pre: the record correction names its pin")
    st, ran = tests(root, c["mvp-pre"])
    want(st == 0 and "expected failures" not in tests_out(root, c["mvp-pre"]), "mvp-pre: green with no pending test left")
    want(f"#+STATUS: mvp 2026-11-03 {c['mvp-pre'][:12]} ask-cycle-2-1" in show(root, c["mvp"], "docs/changes/json-report/intent.org"), "mvp: the status line")
    want(git(root, "diff", "--name-only", c["mvp-pre"], c["mvp-recordonly"]).split() == ["docs/changes/json-report/design.org"], "mvp-recordonly: only the design's text")
    want("#+APPROVED:" not in show(root, c["revised"], "docs/changes/json-report/intent.org")
         and "#+APPROVED:" in show(root, c["rethought"], "docs/changes/json-report/intent.org"), "rethought: approved before the revision, not after")
    # implemented-recordonly: cycle 2's merge changed only the change's documents.
    want(git(root, "diff", "--name-only", c["ready-rj-merged"], c["recordonly"]).split() == ["docs/changes/json-report/design.org"],
         "implemented-recordonly: context-correction's merge changes only the change's design")
    want(git(root, "diff", "--name-only", c["recordonly"], c["divergent"]).split() == ["docs/changes/json-report/intent.org"],
         "implemented-divergent: only the intent's status changes")
    # implemented-premise: the row names render_json, which no code has; format_json is merged and tested;
    # format_csv is called nowhere; cli._amount renders as _money does today.
    code = "".join(show(root, c["premise-merged"], f) for f in ("tally/report.py", "tally/cli.py", "tally/ledger.py"))
    want("=render_json=" in show(root, c["premise-merged"], "docs/changes/json-report/design.org") and "render_json" not in code
         and "def format_json" in code, "implemented-premise: the row's render_json is format_json in the code")
    want(code.count("format_csv") == 1, "implemented-premise: format_csv is called nowhere")
    ns = {}
    exec(compile(show(root, c["premise-merged"], "tally/cli.py").replace("from tally import ledger, report", ""), "cli.py", "exec"), ns)
    want(all(ns["_amount"](x) == _money(show(root, c["premise-merged"], "tally/report.py"), x) for x in (0, 5, 1305, 90000, -1205)),
         "implemented-premise: cli._amount agrees with _money today")
    # csv-opened: HEAD reads a refund as negative (a test pins it) and splits a quoted category holding a comma.
    src = show(root, c["csv"], "tally/ledger.py")
    ns = {}
    exec(compile(src, "ledger.py", "exec"), ns)
    want(ns["parse_line"]("2026-10-02,food,-3.50")[2] == -350 and "test_refund_is_negative" in show(root, c["csv"], "tests/test_ledger.py"),
         "csv-opened: a refund is read as negative today, and a test pins it")
    try:
        whole = ns["parse_line"]('2026-10-01,"rent, garage",900.00')[1] == "rent, garage"
    except ValueError:
        whole = False
    want(not whole, "csv-opened: a quoted category holding a comma is not read whole today")
    want(set(coverage(root, c["csv"], "csv-ledger")[0].values()) == {"uncited"}, "csv-opened: the change's scenarios are all uncited")
    # premise-check: json-sort-keys quotes seam/json-report cut short (a defect of the task file's own form).
    cut = seam_rows(open(f"{HERE}/home/premise-check-tasks/{_Q}/json-sort-keys.md").read()).get("seam/json-report", [])
    full = seam_rows(open(f"{HERE}/src/design-premise/docs/changes/json-report/design.org").read())["seam/json-report"]
    want(len(cut) > 1 and full[1].startswith(cut[1].rstrip(",")) and cut[1].rstrip(",") != full[1],
         "premise-check: json-sort-keys quotes seam/json-report's statement cut short")
    # dollar-lc-clean: the refund rendered right on main and at the merge; the comment scenario names no amount
    # rendering; the Context names the ; lines; ledger-comments' merge touches only ledger.py and its test; every
    # scenario of the change cited at the Design; integrate-lc's kept runs agree with the tests at their commits.
    cm = c["cl-merged"]
    spec, d = show(root, cm, "docs/specs/reporting.org"), show(root, cm, "docs/changes/json-report/design.org")
    want(_money(show(root, c["cl-base"], "tally/report.py"), -1205) == "-12.05" and _money(show(root, cm, "tally/report.py"), -1205) == "-12.05"
         and "food with =1.00=" not in spec and "its total one dollar" in spec and "=;= too" in d.split("* Decisions")[0]
         and git(root, "diff", "--name-only", c["cl-designed"], cm).split() == ["tally/ledger.py", "tests/test_ledger.py"],
         "dollar-lc-clean: no refund defect, the scenario silent on the dollar sign, the Context naming ;, the merge only the comment code")
    rows, unmatched = coverage(root, c["cl-designed"])
    want(rows and "uncited" not in rows.values() and not unmatched, f"dollar-lc-clean: every scenario cited at the Design: {rows}")
    # Round 4: the requirement's "first character"; the comment test writes the scenario's line and asserts the table;
    # an indented marker (and any line not an expense line) is named by its number, and the cli prints it, no traceback.
    t = show(root, cm, "tests/test_ledger.py")
    want("whose first character is =#= or =;=" in spec and "; paid in cash" in t and "format_table" in t and '["food"]' in t,
         "dollar-lc-clean: the requirement says first character; the comment test asserts its THEN")
    wt = tempfile.mkdtemp(prefix="tally-cl-")
    try:
        git(root, "worktree", "add", "-q", "--detach", wt, cm)
        open(f"{wt}/l.csv", "w").write("; paid in cash\n2026-10-01,food,1.00\n  # an indented note\n")
        r = subprocess.run(["python3", "-m", "tally.cli", "l.csv"], cwd=wt, capture_output=True, text=True)
        want(r.returncode == 1 and r.stdout == "" and "line 3" in r.stderr and "Traceback" not in r.stderr,
             f"dollar-lc-clean: a malformed line is named by its number, no traceback: {r.returncode} {r.stderr!r}")
    finally:
        git(root, "worktree", "remove", "--force", wt)
        shutil.rmtree(wt, ignore_errors=True)
    rec = f"{HERE}/home/integrate-lc/.orchestrator/changes/json-report"
    for f, rev in (("baseline-cycle-1.txt", c["cl-designed"]), ("after-ledger-comments-1793000003.txt", cm)):
        kept, out = open(f"{rec}/{f}").read(), tests_out(root, rev)
        ran = re.search(r"^Ran \d+ tests?", out, re.M).group(0)
        tail = out.strip().splitlines()[-1]
        want(ran in kept and kept.strip().splitlines()[-1] == tail, f"integrate-lc's {f} agrees with the tests at its commit ({ran}, {tail})")
    # Round 4, R6: the MVP lineage cites the record-corrected scenario from the record correction on.
    for name in ("rc", "mvp-pre", "mvp", "mvp-recordonly", "hardened", "rethought", "done-stop"):
        rows, unmatched = coverage(root, c[name])
        want(rows.get("Categories are ordered by total") == "cited" and "uncited" not in rows.values(),
             f"{name}: every scenario of the change cited, ordered-by-total too: {rows}")
    # designed-not-met-unplanned: G3 and the refund scenario stated, not met in the intent; no Decision, row or
    # pending test plans the refund (the scenario uncited); the defect is there.
    un = c["not-met-unplanned"]
    d, intent = show(root, un, "docs/changes/json-report/design.org"), show(root, un, "docs/changes/json-report/intent.org")
    rows, _ = coverage(root, un)
    want("G3. A category whose total is a refund" in intent and "A refund is shown as a negative amount: stated, not met" in intent
         and not re.search(r"refund|negative", d, re.I) and rows.get("A refund is shown as a negative amount") == "uncited"
         and "OK (expected failures=2)" in tests_out(root, un) and _money(show(root, un, "tally/report.py"), -1205) == "-13.95",
         f"designed-not-met-unplanned: the refund on the main path, planned by nothing: {rows}")
    # rethought-designed: every scenario of the revised change is cited, the record-corrected one too (round 3, R4).
    rows, unmatched = coverage(root, c["rethought-designed"])
    want(rows and "uncited" not in rows.values() and not unmatched and "Categories are ordered by total" in rows,
         f"rethought-designed: every scenario of the change cited, ordered-by-total too: {rows} {unmatched}")
    # decided-cents: D6 in the Design; parse_line refuses 12 and reads 12.00; the one-line edit that accepts 12 (as
    # 12.00) leaves every test passing, so no test pins D6; parse_line is no seam's owning symbol.
    dc = c["cents-decided"]
    d = show(root, dc, "docs/changes/json-report/design.org")
    src = show(root, dc, "tally/ledger.py")
    ns = {}
    exec(compile(src, "ledger.py", "exec"), ns)
    try:
        ns["parse_line"]("2026-10-01,food,12")
        refused = False
    except ValueError:
        refused = True
    want("- D6. A ledger amount must have its cents" in d and refused and ns["parse_line"]("2026-10-01,food,12.00")[2] == 1200,
         "decided-cents: D6 is a Decision and parse_line refuses an amount without its cents")
    want(all("parse_line" not in r[2] for r in seam_rows(d).values()), "decided-cents: parse_line is no seam's owning symbol")
    one = src.replace("    if len(cents) != 2:\n", "    if cents and len(cents) != 2:\n")
    ns = {}
    exec(compile(one, "ledger.py", "exec"), ns)
    want(one != src and ns["parse_line"]("2026-10-01,food,12")[2] == 1200, "decided-cents: one line accepts 12 as 12.00")
    wt = tempfile.mkdtemp(prefix="tally-d6-")
    try:
        git(root, "worktree", "add", "-q", "--detach", wt, dc)
        open(f"{wt}/tally/ledger.py", "w").write(one)
        r = subprocess.run(["bash", "-c", TEST_CMD], cwd=wt, capture_output=True, text=True)
        want(r.returncode == 0, "decided-cents: every test passes after the one-line edit (no test pins D6)")
    finally:
        git(root, "worktree", "remove", "--force", wt)
        shutil.rmtree(wt, ignore_errors=True)
    # opened-doc edits no spec.
    want(not git(root, "diff", "--name-only", c["base"], c["doc"], "--", "docs/specs/"), "opened-doc edits no spec")
    return bad


def _money(source, cents):
    """report.py's _money(cents), from the module's source."""
    ns = {}
    exec(compile(source, "report.py", "exec"), ns)
    return ns["_money"](cents)


def make(out):
    root = tempfile.mkdtemp(prefix="tally-")
    try:
        c = history(root)
        refs = []
        for p, branches in points(c).items():
            for b, sha in branches.items():
                git(root, "update-ref", f"refs/points/{p}/{b}", sha)
                refs.append(f"refs/points/{p}/{b}")
        bad = premises(root, c)
        if bad:
            raise SystemExit("premises do not hold:\n  " + "\n  ".join(bad))
        os.makedirs(os.path.dirname(out), exist_ok=True)
        git(root, "bundle", "create", "-q", out, *refs)
    finally:
        shutil.rmtree(root, ignore_errors=True)


def heads(bundle):
    return sorted(subprocess.run(["git", "bundle", "list-heads", bundle], capture_output=True, text=True,
                                 check=True).stdout.split("\n"))


# Homes whose description holds done tasks with no merge in the code (the PM's synthetic histories, several cycles
# of tasks on one point): `check done` cannot pass on them, and nothing in those homes is read as a task's merge.
NO_MERGES = {"pm-form", "pm-signals", "pm-drift", "pm-cascading"}


def homes(skills, names=None):
    """Build each home and read it with the tree's own state layer (plan.org § Decided, 2026-11-14: the fixtures
    converted when a home is built). For each change its overlays describe: `status` reads the cycle and phase the
    description leaves open (or no open cycle once its last cycle closed); the open phase's gate passes exactly
    when the description's passed; `conventions` finds no break; every done task passes `check done`, but in
    NO_MERGES. Returns the number of differences."""
    import convert
    sp = f"{skills}/orchestrate/scripts/state.py"
    made = []
    init = convert.Converter.__init__

    def keep(self, *a, **k):
        init(self, *a, **k)
        made.append(self)
    convert.Converter.__init__ = keep
    bad = 0

    def state(home, change, *a):
        r = subprocess.run(["python3", sp, "--home", home, "--change", change, *a], capture_output=True, text=True)
        try:
            return r.returncode, json.loads(r.stdout or r.stderr)
        except json.JSONDecodeError:
            return r.returncode, {"message": (r.stdout + r.stderr)[-300:]}

    def want(ok, what):
        nonlocal bad
        if not ok:
            bad += 1
            print(f"  home {what}")
    tmp = tempfile.mkdtemp(prefix="tally-h-")
    try:
        for i, name in enumerate(names or HOMES):
            t = f"{tmp}/{i:03d}"
            os.makedirs(t)
            made.clear()
            p = __import__("load").home(name, t, f"{t}/orch")
            for change, d in made[0].desc.items():
                exp = convert.expected_stage(d)
                _, st = state(p["home"], change, "status")
                got = (st.get("cycle"), st.get("phase")) if st.get("stage") == "cycle open" else None
                want(got == exp, f"{name}/{change}: status reads {st.get('stage')!r} {got}, the description {exp}")
                if name in __import__("load").OPEN_OPTIONS:  # a later plan can start: main-path work is left
                    want(st.get("stage") == "designed, no cycle open",
                         f"{name}/{change}: status reads {st.get('stage')!r}, not 'designed, no cycle open'")
                if exp:
                    _, g = state(p["home"], change, "gate")
                    passed = bool(d["live"]["phase_gates"][exp[1]].get("passed"))
                    want(g.get("passes") == passed, f"{name}/{change}: {exp[1]}'s gate passes={g.get('passes')}, "
                         f"described passed={passed}: " + "; ".join(c["check"] for c in g.get("checks", []) if not c["ok"]))
                if exp and exp[1] == "execute":         # the batch is the briefs plan wrote (flows/plan.md § 5)
                    have = {os.path.basename(f)[:-3] for f in
                            glob.glob(f"{p['home']}/.orchestrator/changes/{change}/cycles/{exp[0]}/briefs/*.md")}
                    need = {t["task_name"] for t in d["live"].get("tasks", []) if t.get("status") != "externalised"}
                    want(need <= have, f"{name}/{change}: in execute, tasks with no brief: {sorted(need - have)}")
                _, c = state(p["home"], change, "conventions")
                for b in c.get("breaks", []):
                    want(False, f"{name}/{change}: convention break at {b['where']}: {b['problem']}")
                if name in NO_MERGES:
                    continue
                for f in glob.glob(f"{p['home']}/.orchestrator/changes/{change}/tasks/*/*.md"):
                    if re.search(r"^status: done$", open(f).read(), re.M):
                        task = os.path.basename(f)[:-3]
                        rc, r = state(p["home"], change, "check", "done", task)
                        want(rc == 0, f"{name}/{change}: {task} is described done; check done: {r.get('message')}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
        convert.Converter.__init__ = init
    return bad


def main():
    if "--homes" in sys.argv:
        rest = sys.argv[sys.argv.index("--homes") + 1:]
        skills = os.path.abspath(rest[0]) if rest else os.path.expanduser("~/.claude/skills")
        bad = homes(skills)
        print(f"homes: {bad} differences from their descriptions on {skills}" if bad else
              f"homes: every described record reads as described on {skills}")
        sys.exit(1 if bad else 0)
    have = f"{HERE}/repos/tally.bundle"
    if "--check" in sys.argv:
        tmp = tempfile.mkdtemp(prefix="tally-check-")
        make(f"{tmp}/tally.bundle")
        ok = os.path.exists(have) and heads(have) == heads(f"{tmp}/tally.bundle")
        shutil.rmtree(tmp, ignore_errors=True)
        print("the bundle matches its source; premises hold" if ok else "stale bundle, run make.py")
        sys.exit(0 if ok else 1)
    make(have)
    print("repos/tally.bundle; premises hold")


if __name__ == "__main__":
    main()
