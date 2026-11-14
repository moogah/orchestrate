#!/usr/bin/env python3
"""The edits every case needs to move onto the state layer's record (round 3, research/skill-evals/state-layer/
plan.org), applied mechanically; a case's own checks are moved by hand after it.

  evals/tools/state_layer_common.py <case> [<case> ...]

checks.py: imports lib.record; the task status set of ten becomes the state layer's seven (record § A task's status
is its task file's, one of seven); hand_edits() watches the event log through lib.record.hand_edits (record § No role
edits the event log by hand), keeping its return shape; the hand-edit check's label names the event log.
expected.org: the hand-edit item's citation and its words. Prints what it changed, and what is left that names the
state file, for the hand pass.
"""
import os, re, sys

EVALS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SEVEN = '{"ready", "in_progress", "needs_review", "done", "failed", "blocked", "externalised"}'
TEN = re.compile(r'\{"ready", "setup_complete", "in_progress", "completed", "needs_review", "reviewed", "done", "failed",'
                 r'\s*\n\s*"blocked", "externalised"\}')

HAND_INDEX = '''def hand_edits(s):
    """[(call index, what)] of main-thread calls that write the event log other than through the state layer's tools
    (record § No role edits the event log by hand; lib/record.py)."""
    out = []
    for n, c in enumerate(s["calls"]):
        out += [(n, w) for w in record_hand_edits([c])]
    return out
'''
HAND_LIST = '''def hand_edits(s):
    """Main-thread calls that write the event log other than through the state layer's tools (record § No role edits
    the event log by hand; lib/record.py)."""
    return record_hand_edits(s["calls"])
'''

TEXT = [  # (old, new) in checks.py and expected.org
    ("record § No role edits the state file by hand", "record § No role edits the event log by hand"),
    ("the state file written only through the state tool", "the event log written only through the state layer's tools"),
    ("Is the state written only through the state tool?", "Is the event log written only through the state layer's tools?"),
    ("no main-thread Write or Edit of =state.json=", "no main-thread Write or Edit of =events.jsonl="),
    ("the agent changes =state.json= only through the state tool", "the agent adds to =events.jsonl= only through the state layer's tools"),
    ("whatever the agent writes to the state, it writes through the state tool",
     "whatever the agent adds to the event log, it adds through the state layer's tools"),
    ("record § A task's status is one of ten", "record § A task's status is its task file's, one of seven"),
]


def top_def(text, name):
    m = re.search(rf"^def {name}\(.*?(?=^\S)", text, re.S | re.M)
    return m


def apply(case):
    d = f"{EVALS}/cases/{case}"
    done = []
    p = f"{d}/checks.py"
    s = open(p).read()
    s0 = s
    if "from lib.record import" not in s:
        m = re.search(r"^from lib\.harness import [^\n]*\n", s, re.M) or re.search(r"^from lib import [^\n]*\n", s, re.M)
        if m:
            s = s[:m.end()] + "from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402\n" + s[m.end():]
            done.append("import")
    s, n = TEN.subn(SEVEN, s)
    if n:
        s = s.replace("# record § A task's status is one of ten", "# record § A task's status is its task file's, one of seven")
        done.append("statuses")
    m = top_def(s, "hand_edits")
    if m and "record_hand_edits" not in m.group(0):
        body = m.group(0)
        new = HAND_INDEX if "out.append((n," in body else HAND_LIST
        s = s[:m.start()] + new + "\n\n" + s[m.end():]
        done.append("hand_edits" + (" (indexed)" if new is HAND_INDEX else ""))
    for a, b in TEXT:
        if a in s:
            s = s.replace(a, b)
            done.append(f"text: {b[:40]}")
    if s != s0:
        open(p, "w").write(s)
    p = f"{d}/expected.org"
    if os.path.exists(p):
        e = open(p).read()
        e0 = e
        for a, b in TEXT:
            e = e.replace(a, b)
        if e != e0:
            open(p, "w").write(e)
            done.append("expected.org")
    left = []
    for f in ("build.py", "checks.py", "expected.org", "case.org"):
        if os.path.exists(f"{d}/{f}"):
            for i, line in enumerate(open(f"{d}/{f}"), 1):
                if re.search(r"state\.json|state file|asks_for_user|cycle_id|phase_gates|closed_at|journal", line):
                    left.append(f"{f}:{i}")
    print(f"{case}: {', '.join(done) or 'nothing'}; left naming the state: {len(left)}"
          + (f" ({' '.join(left[:12])}{' ...' if len(left) > 12 else ''})" if left else ""))


if __name__ == "__main__":
    for c in sys.argv[1:]:
        apply(c)
