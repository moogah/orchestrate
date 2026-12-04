#!/usr/bin/env python3
"""orchestrate state layer (docs/specs/record.org).

Answers two questions about a change from its files and git history, and refuses what
would make the answers false:

1. Where does this change stand, and what comes next?   `status`
2. Is this really done?                                  `gate`, `check`, `conventions`

Files and git are the record. The one file this script writes is the change's event log,
<change-dir>/events.jsonl, for the few facts files and git do not hold (a cycle's start, an
asserted check, a finding's routing, a blocker note, a journal note, an inline fix's link to
its review). An entry is never edited or removed; a correction is a new entry naming it.

Every verb prints JSON on stdout. A refusal prints {"ok": false, "error": "<slug>",
"message": "..."} on stderr and exits 1; a gate that does not pass prints its report on
stdout and exits 1.

Usage: python3 state.py [--home PATH] [--change NAME] <verb> ...   (state.py -h lists the verbs)
"""

import argparse
import fcntl
import glob
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone

PHASES = ["plan", "execute", "integrate"]
TASK_STATUSES = ["ready", "in_progress", "needs_review", "done", "failed", "blocked", "externalised"]
STOPPED = {"done", "failed", "blocked", "externalised"}
CLOSED = {"done", "externalised"}  # a task in neither is open, for the main path
# The frontmatter keys templates/task-body.md names. Anything else is a convention break.
TASK_KEYS = {"task_name", "description", "change", "status", "task_class", "on_critical_path",
             "cites_seams", "cites_scenarios", "relations", "agent", "discovered_from", "discovered_by",
             "discovered_class"}
# Facts with one source elsewhere; a copy in a file is a break that names the source.
SECOND_COPIES = {
    "task": {"merge_commit": "a task's merge commit is read from its `Merge task <name>` commit",
             "created_at": "task times come from git", "started_at": "task times come from git",
             "completed_at": "task times come from git", "reviewed_at": "task times come from git"},
    "finding": {"decoration": "a finding's routing is in the event log (`state.py route`)",
                "resolution": "a finding's resolution is in the event log (`state.py route`)"},
}
# Gate checks no script can decide; an agent asserts them with `state.py assert`.
ASSERTED = {"plan": ["batch_composed"], "execute": [], "integrate": ["open_tasks_refined_against_handshake"]}
# record § The handshake holds eight required fields. A handshake an earlier release wrote may still hold
# `meta_discoveries`: it is accepted and the field is not read.
HANDSHAKE_REQUIRED = ["design_diff", "asks_for_user_open", "asks_for_user_resolved",
                      "user_resolved_goal_drift", "goal_drift_recommendation", "task_refinements",
                      "candidate_tasks", "journal"]
# architect § The cycle review names each pattern of the cycle and the one thing it asks for: the form of
# cycles/<cycle-id>/patterns.json (flows/integrate.md § 6a). A standard may carry `replaces`
# ({"standard": <the standing line's words>, "where": <its file>}): it rewords a standing one.
PATTERN_ASKS = ["standard", "work", "question", "process", "covered"]
PATTERN_ROLES = ["implementor", "reviewer", "architect"]
PATTERN_LABEL_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
PATTERN_SEAM_RE = re.compile(r"^seam/\S+$")
CANDIDATE_FIELDS = {"name": str, "source": str, "discovered_by": str, "discovered_class": str,
                    "critical": bool, "quote": str, "evidence": str, "placement": str}
CANDIDATE_REQUIRED = ["name", "source", "discovered_by", "critical", "quote"]
CANDIDATE_PLACEMENTS = ["in-change", ".tasks"]
DESIGN_DIFF_CHANGES = ["added", "amended", "retired"]
GOAL_DRIFT_OPTIONS = {"revise", "split", "abandon", "continue"}
DECORATIONS = ["blocking", "hardening"]
FINDING_KINDS = ["issue", "question"]
RESOLUTIONS = ["pending", "inline-fixed", "design-amended", "reverted", "accepted-with-note", "hardening-list"]
RESOLUTION_PREFIXES = ("candidate-task-", "followup-task-")
# record § A journal entry names who wrote it: the orchestrator (the phase agent) or a role.
BY_ROLES = ["orchestrator", "implementor", "reviewer", "architect", "pm"]
NOTE_KINDS = ["discovery", "decision", "inline-fix", "deviation", "push-back", "note"]
TEXT_CAP = 280
LOG_NAME = "events.jsonl"
# Each kind's required fields; every entry also carries seq, at, cycle and kind.
EVENT_FIELDS = {
    "cycle-started": [], "cycle-abandoned": ["why"], "asserted": ["phase", "check", "by"],
    "finding-routed": ["finding"], "blocker-note": ["task", "note"], "note": ["note_kind", "text"],
    "inline-fix-link": ["commit", "task", "review"], "correction": ["corrects", "why"],
    "sent-back": ["task", "review", "finding", "goal"],
}

MERGE_RE = re.compile(r"^Merge task (?P<name>[A-Za-z0-9._-]+?)(?P<rework> \(rework\))?(?::\s.*)?$")
TASK_BRANCH_RE = re.compile(r"\btask-(?P<name>[A-Za-z0-9._-]+?)-\d{6,}\b")
CLOSE_RE = re.compile(r"^Orchestrator: (?P<cycle>cycle-[\w-]+) (?P<phase>plan|execute|integrate) closed$")
CLOSE_LIKE_RE = re.compile(r"^Orchestrator: (?P<cycle>cycle-[\w-]+) (?P<phase>plan|execute|integrate)\b")
# execute § An inline fix's commit names its task, its cause and its pin. The review finding it answers
# is in the message, or linked by `fix-link`.
INLINE_FIX_RE = re.compile(r"^Inline fix after (?:merging|review of) task (?P<task>\S+): \S.*$")
# A rework's brief and review are numbered, `<task>-rework-<n>` (execute § 8), so each is a file of its
# own; the unnumbered `<task>-rework` of earlier records is read too.
REWORK_SUFFIX = r"-rework(?:-\d+)?"
NON_TASK_BRIEFS = re.compile(rf"^(review-.*|.*{REWORK_SUFFIX}|premise-check|conformance)$")


class Refusal(Exception):
    def __init__(self, slug, message, **extra):
        super().__init__(message)
        self.slug, self.message, self.extra = slug, message, extra


def now_iso():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def git(repo, *args):
    """stdout of a git command, or None when it fails."""
    r = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


# ---------------------------------------------------------------- reading files

def _yaml_scalar(raw):
    raw = raw.strip()
    if len(raw) >= 2 and raw[0] in "\"'" and raw[-1] == raw[0]:
        return raw[1:-1]
    raw = re.split(r"\s+#", raw)[0].strip()
    return "" if raw.startswith("#") else raw


def parse_yaml_subset(text):
    """Frontmatter YAML without a YAML library: nested maps, scalars, lists of scalars and of
    one-key maps (`- <task>: { status: merged }`), flow lists `[a, b]`, comments."""
    lines = []
    for raw in text.split("\n"):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        lines.append((len(raw) - len(raw.lstrip(" ")), raw.strip()))
    pos = [0]

    def key_of(content):
        if content[:1] in "\"'":
            return None
        m = re.match(r"^([^:#]+?):(?:\s+(.*))?$", content)
        return (m.group(1).strip().strip("\"'"), m.group(2) or "") if m else None

    def flow(val):
        return [_yaml_scalar(x) for x in val[1:-1].split(",") if x.strip()]

    def mapping(indent):
        out = {}
        while pos[0] < len(lines):
            ind, content = lines[pos[0]]
            if ind < indent or (ind == indent and content.startswith("- ")):
                break
            if ind > indent:
                pos[0] += 1
                continue
            kv = key_of(content)
            pos[0] += 1
            if not kv:
                continue
            key, rest = kv
            val = _yaml_scalar(rest)
            if val == "":
                if pos[0] < len(lines) and lines[pos[0]][0] > indent:
                    out[key] = block(lines[pos[0]][0])
                elif pos[0] < len(lines) and lines[pos[0]][0] == indent and lines[pos[0]][1].startswith("- "):
                    out[key] = seq(indent)
                else:
                    out[key] = None
            elif val.startswith("[") and val.endswith("]"):
                out[key] = flow(val)
            else:
                out[key] = val
        return out

    def seq(indent):
        out = []
        while pos[0] < len(lines):
            ind, content = lines[pos[0]]
            if ind != indent or not content.startswith("- "):
                break
            item = content[2:].strip()
            pos[0] += 1
            kv = key_of(item)
            if kv:
                d = {kv[0]: _yaml_scalar(kv[1])}
                if pos[0] < len(lines) and lines[pos[0]][0] > indent:
                    d.update(mapping(lines[pos[0]][0]))
                out.append(d)
            else:
                out.append(_yaml_scalar(item))
        return out

    def block(indent):
        if lines[pos[0]][1].startswith("- "):
            return seq(indent)
        if lines[pos[0]][1] == "[]":
            pos[0] += 1
            return []
        return mapping(indent)

    return mapping(lines[0][0]) if lines else {}


def read_frontmatter(path):
    """(dict, None) for a file opening with a `---` block; (None, problem) otherwise."""
    try:
        text = open(path, encoding="utf-8").read()
    except OSError as e:
        return None, str(e)
    m = re.match(r"^---\n(.*?)\n---\s*(\n|$)", text, re.S)
    if not m:
        return None, "no frontmatter"
    return parse_yaml_subset(m.group(1)), None


def _names(value):
    """A frontmatter list of names: scalars, or one-key maps (`- a: { status: merged }`)."""
    if not isinstance(value, list):
        return [] if value in (None, "") else [str(value)]
    return [next(iter(v)) if isinstance(v, dict) else str(v) for v in value if v not in (None, "")]


def _truthy(value):
    return str(value).strip().lower() in ("true", "yes", "1")


class Ask:
    """An ask file (templates/ask.md), read only: the drawer, the title, Options, Answer, Readback."""

    def __init__(self, path):
        self.path = path
        text = open(path, encoding="utf-8").read().lstrip("﻿")
        self.props, sections, cur = {}, {}, None
        in_drawer = False
        for line in text.split("\n"):
            s = line.strip()
            if cur is None and s.upper() == ":PROPERTIES:":
                in_drawer = True
                continue
            if in_drawer:
                if s.upper() == ":END:":
                    in_drawer = False
                else:
                    m = re.fullmatch(r":([A-Za-z_]+):\s*(.*)", s)
                    if m:
                        self.props[m.group(1).upper()] = m.group(2).strip()
                continue
            if line.startswith("* "):
                cur = _canon_section(line[2:])
                sections[cur] = []
            elif cur is not None and not re.match(r"\s*#(\s|$)", line):
                sections[cur].append(line)
        self.title = (re.search(r"^#\+title:\s*(.*)$", text, re.I | re.M) or [None, None])[1]
        self.id = self.props.get("ID") or os.path.basename(path)[:-4]
        self.kind = self.props.get("KIND")
        self.status = self.props.get("STATUS") or "open"
        self.blocks = [b.strip() for b in self.props.get("BLOCKS", "").split(",") if b.strip()]
        self.options = [re.sub(r"\s+::.*$", "", re.sub(r"^\s*[-+]\s+", "", l)).strip()
                        for l in sections.get("options", []) if re.match(r"\s*[-+]\s+\S", l)]
        self.answer = "\n".join(sections.get("answer", [])).strip() or None
        self.readback = "\n".join(sections.get("readback", [])).strip() or None
        self.applied_via = self.props.get("APPLIED_VIA") or None
        self.bears_on = self.props.get("BEARS_ON") or None
        self.sorted = self.props.get("SORTED") or None
        self.family = self.props.get("FAMILY") or None

    @property
    def held(self):
        """asks § A decision ask raised in a cycle waits for that cycle's integrate; § A case waits on its
        family ask: an open decision ask not yet sorted, or a case, is put to no one."""
        return self.kind == "decision" and self.status == "open" and self.sorted in ("no", "case")

    def answer_label(self):
        """The option the answer names exactly, or None."""
        norm = lambda s: re.sub(r"\s+", " ", (s or "").casefold()).strip().rstrip(".!?;:,")
        labels = {norm(o): o for o in self.options}
        return labels.get(norm(self.answer)) if self.answer else None

    def summary(self):
        return {"id": self.id, "kind": self.kind, "status": self.status, "blocks": self.blocks,
                "question": self.title, "answered": bool(self.answer), "readback": bool(self.readback),
                "bears_on": self.bears_on, "sorted": self.sorted, "path": self.path}

    def record(self, home):
        """The fields a handshake's ask lists carry (templates/handshake.md)."""
        return {"id": self.id, "kind": self.kind, "status": self.status, "blocks": self.blocks,
                "path": os.path.relpath(self.path, home), "question": self.title, "decision": self.answer,
                "decision_readback": self.readback, "applied_via": self.applied_via}


def _canon_section(name):
    n = name.strip().lower()
    return {"decision": "answer"}.get(n, n)


# ---------------------------------------------------------------- the change

def find_home(explicit=None):
    if explicit:
        return os.path.abspath(explicit)
    d = os.getcwd()
    while True:
        if os.path.exists(os.path.join(d, ".claude", "orchestrator", "config.yaml")):
            return d
        parent = os.path.dirname(d)
        if parent == d:
            raise Refusal("no_home", f"no .claude/orchestrator/config.yaml walking up from {os.getcwd()}; "
                                     "pass --home")
        d = parent


def _under(path, parent):
    rp, pp = os.path.realpath(path), os.path.realpath(parent)
    return rp == pp or rp.startswith(pp.rstrip(os.sep) + os.sep)


def open_changes(home):
    """Every change.json under the home, as read."""
    recs = []
    for p in sorted(glob.glob(os.path.join(home, ".orchestrator", "changes", "*", "change.json"))):
        try:
            rec = json.load(open(p))
        except (OSError, json.JSONDecodeError):
            continue
        if isinstance(rec, dict) and rec.get("change") == os.path.basename(os.path.dirname(p)):
            recs.append(rec)
    return recs


def find_change(home, explicit=None):
    """(name, how): --change ("flag"), then $ORCH_CHANGE ("env"), then the open change whose worktree
    holds the cwd ("cwd"), then the only open change ("only"); (None, None) when none of them names one.
    The one resolution every tool of the skill uses."""
    if explicit:
        return explicit, "flag"
    if os.environ.get("ORCH_CHANGE"):
        return os.environ["ORCH_CHANGE"], "env"
    recs = open_changes(home)
    for r in recs:
        wt = r.get("worktree")
        if wt and os.path.realpath(wt) != os.path.realpath(home) and _under(os.getcwd(), wt):
            return r["change"], "cwd"
    if len(recs) == 1:
        return recs[0]["change"], "only"
    return None, None


def resolve_change(home, explicit=None):
    name, _ = find_change(home, explicit)
    if name is None:
        raise Refusal("no_change", "name the change with --change or $ORCH_CHANGE",
                      changes=[r.get("change") for r in open_changes(home)])
    return name


class Change:
    """One change's record, read from its files and git; every reader is cached for the call."""

    def __init__(self, home, name):
        self.home, self.name = home, name
        self.dir = os.path.join(home, ".orchestrator", "changes", name)
        self.rec = None
        p = os.path.join(self.dir, "change.json")
        if os.path.exists(p):
            try:
                self.rec = json.load(open(p))
            except (OSError, json.JSONDecodeError) as e:
                raise Refusal("bad_change_json", f"{p}: {e}")
        self.worktree = (self.rec or {}).get("worktree")
        self.branch = (self.rec or {}).get("branch") or name
        self.base = (self.rec or {}).get("base")
        self.record_dir = os.path.join(self.worktree, "docs", "changes", name) if self.worktree else None
        self._cache = {}

    def _cached(self, key, fn):
        if key not in self._cache:
            self._cache[key] = fn()
        return self._cache[key]

    def rel(self, path):
        return os.path.relpath(path, self.home)

    # -- the event log
    @property
    def log_path(self):
        return os.path.join(self.dir, LOG_NAME)

    def raw_events(self):
        def read():
            if not os.path.exists(self.log_path):
                return []
            out = []
            for i, line in enumerate(open(self.log_path, encoding="utf-8"), 1):
                if line.strip():
                    try:
                        out.append(json.loads(line))
                    except json.JSONDecodeError:
                        raise Refusal("bad_log", f"{self.rel(self.log_path)} line {i} is not JSON")
            return out
        return self._cached("raw_events", read)

    def lost_log(self):
        """What says a cycle ran when the event log is not on disk: [evidence], else [] (record § A
        missing event log is restored from git). A change on the older state file has none to lose."""
        if os.path.exists(self.log_path) or os.path.exists(os.path.join(self.dir, "state.json")):
            return []
        out = [self.rel(p) for p in sorted(glob.glob(os.path.join(self.dir, "cycles", "*", "*-handover.md")))]
        out += [f"cycles/{os.path.basename(p)}/" for p in sorted(glob.glob(os.path.join(self.dir, "cycles", "*")))
                if os.path.isdir(p)]
        out += [f"commit {sha[:12]} {s!r}" for sha, s in self.home_subjects() if CLOSE_RE.match(s)
                and os.path.isdir(os.path.join(self.dir, "cycles", CLOSE_RE.match(s)["cycle"]))]
        if copy := self.log_copy():
            out.append(f"{self.rel(self.log_path)} in commit {copy}")
        return out

    def log_copy(self):
        """The newest home commit that holds the event log, or None."""
        return (git(self.home, "log", "-1", "--format=%h", "--diff-filter=AM", "--", self.rel(self.log_path))
                or "").strip() or None

    def events(self, kind=None):
        """The log with every corrected entry left out."""
        def applied():
            raw = self.raw_events()
            corrected = {e["corrects"] for e in raw if e["kind"] == "correction"}
            return [e for e in raw if e["seq"] not in corrected and e["kind"] != "correction"]
        evs = self._cached("events", applied)
        return [e for e in evs if kind is None or e["kind"] == kind]

    # -- cycles and phases
    def cycles(self):
        return [e["cycle"] for e in self.events("cycle-started")]

    def home_subjects(self):
        def read():
            out = git(self.home, "log", "--format=%H%x1f%s")
            if out is None:
                raise Refusal("home_not_git", f"{self.home} is not a git repository with a commit; the "
                                              "state layer reads phase closes from its history")
            return [tuple(l.split("\x1f", 1)) for l in out.splitlines() if "\x1f" in l]
        return self._cached("home_subjects", read)

    def closed_phases(self, cycle):
        return {m["phase"] for _, s in self.home_subjects() if (m := CLOSE_RE.match(s)) and m["cycle"] == cycle}

    def abandoned(self):
        return {e["cycle"] for e in self.events("cycle-abandoned")}

    def open_cycle(self):
        """(cycle, phase) of the open cycle, or (None, None)."""
        cycles = self.cycles()
        if not cycles:
            return None, None
        last = cycles[-1]
        closed = self.closed_phases(last)
        if "integrate" in closed or last in self.abandoned():
            return None, None
        return last, next(p for p in PHASES if p not in closed)

    # -- the change branch
    def first_parent(self):
        """[(sha, parent count, subject)] on the change branch since its base, oldest first."""
        def read():
            if not self.worktree:
                return []
            rng = f"{self.base}..{self.branch}" if self.base else self.branch
            out = git(self.worktree, "log", "--first-parent", "--reverse", "--format=%H%x1f%P%x1f%s", rng)
            if out is None:
                raise Refusal("branch_unreadable", f"git log {rng} failed in {self.worktree}")
            rows = []
            for l in out.splitlines():
                sha, parents, subject = l.split("\x1f", 2)
                rows.append((sha, len(parents.split()), subject))
            return rows
        return self._cached("first_parent", read)

    def merges(self, task):
        """Every `Merge task <task>` commit on the change branch, oldest first."""
        return [sha for sha, n, s in self.first_parent() if n > 1 and (m := MERGE_RE.match(s)) and m["name"] == task]

    def malformed_merges(self, task=None):
        """[(sha, subject, task)] merges of a task branch whose subject is not the form."""
        out = []
        for sha, n, s in self.first_parent():
            if n < 2 or MERGE_RE.match(s):
                continue
            m = TASK_BRANCH_RE.search(s)
            if m and (task is None or m["name"] == task):
                out.append((sha, s, m["name"]))
        return out

    # -- files in the change directory
    def tasks(self):
        """{name: {"path", "fm", "problem"}} from tasks/open and tasks/closed."""
        def read():
            out = {}
            for sub in ("open", "closed"):
                for p in sorted(glob.glob(os.path.join(self.dir, "tasks", sub, "*.md"))):
                    fm, problem = read_frontmatter(p)
                    out[os.path.basename(p)[:-3]] = {"path": p, "fm": fm or {}, "problem": problem}
            return out
        return self._cached("tasks", read)

    def task(self, name):
        t = self.tasks().get(name)
        if t is None:
            raise Refusal("no_task", f"no task file {name}.md under {self.rel(self.dir)}/tasks/")
        return t

    def cycle_dir(self, cycle):
        return os.path.join(self.dir, "cycles", cycle)

    def batch(self, cycle):
        """The task names under cycles/<cycle>/briefs/, less review, rework, premise-check and
        conformance briefs."""
        names = [os.path.basename(p)[:-3] for p in glob.glob(os.path.join(self.cycle_dir(cycle), "briefs", "*.md"))]
        return sorted(n for n in names if not NON_TASK_BRIEFS.match(n))

    def reviews(self, task):
        """[(path, frontmatter)] of every review of the task, in any cycle."""
        paths = [p for p in glob.glob(os.path.join(self.dir, "cycles", "*", "reviews", f"{task}*.md"))
                 if re.fullmatch(rf"{re.escape(task)}({REWORK_SUFFIX})?", os.path.basename(p)[:-3])]
        return [(p, read_frontmatter(p)[0] or {}) for p in sorted(paths)]

    def findings(self):
        """{finding id: path}: every cycle's findings/, and the change's own findings/ for those made
        before any cycle (the design round's)."""
        def read():
            out = {}
            paths = glob.glob(os.path.join(self.dir, "findings", "*.md"))
            paths += glob.glob(os.path.join(self.dir, "cycles", "*", "findings", "*.md"))
            for p in sorted(paths):
                fm, _ = read_frontmatter(p)
                out[(fm or {}).get("finding_id") or os.path.basename(p)[:-3]] = p
            return out
        return self._cached("findings", read)

    def routing(self):
        """{finding id: {"decoration", "resolution"}}, the latest value of each from the log."""
        out = {}
        for e in self.events("finding-routed"):
            r = out.setdefault(e["finding"], {"decoration": None, "resolution": None})
            for k in ("decoration", "resolution"):
                if e.get(k):
                    r[k] = e[k]
        return out

    def asks(self, where="inbox"):
        """Ask files in the inbox, or ("all") the inbox and every cycle's asks/."""
        pats = [os.path.join(self.dir, "inbox", "*.org")]
        if where == "all":
            pats.append(os.path.join(self.dir, "cycles", "*", "asks", "*.org"))
        return [Ask(p) for pat in pats for p in sorted(glob.glob(pat))]

    def find_ask(self, ask_id):
        return next((a for a in self.asks("all") if a.id == ask_id), None)

    def handshakes(self):
        """[(cycle, path)] oldest first, by the cycle id's number."""
        out = []
        for p in glob.glob(os.path.join(self.dir, "handshake-*.json")):
            cycle = os.path.basename(p)[len("handshake-"):-len(".json")]
            out.append((cycle, p))
        key = lambda cp: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", cp[0])]
        return sorted(out, key=key)

    def one_agent_candidates(self):
        """The candidates a stopped one-agent run left for plan (flows/one-agent.md § 3): the entries of
        `one-agent/candidate-tasks.json`, a JSON array in the form of a handshake's `candidate_tasks`; [] when
        the file is absent or cannot be read."""
        try:
            data = json.load(open(os.path.join(self.dir, "one-agent", "candidate-tasks.json")))
        except (OSError, json.JSONDecodeError):
            return []
        return [c for c in data if isinstance(c, dict)] if isinstance(data, list) else []

    def candidate_names(self):
        names = {c.get("name") for c in self.one_agent_candidates()}
        for _, p in self.handshakes():
            try:
                names |= {c.get("name") for c in json.load(open(p)).get("candidate_tasks", []) if isinstance(c, dict)}
            except (OSError, json.JSONDecodeError, AttributeError):
                continue
        return names

    # -- the record in the code root
    def intent(self):
        """{"path", "exists", "approved", "status": [words]}."""
        p = os.path.join(self.record_dir, "intent.org") if self.record_dir else None
        if not p or not os.path.exists(p):
            return {"path": p, "exists": False, "approved": False, "status": []}
        text = open(p, encoding="utf-8").read()
        approved = re.search(r"^#\+APPROVED:[ \t]*(\S.*)$", text, re.M)
        status = re.search(r"^#\+STATUS:[ \t]*(.*)$", text, re.M)
        return {"path": p, "exists": True, "approved": bool(approved),
                "status": status.group(1).split() if status else []}

    def design_seams_form(self):
        """"table" when the Seams section is a table with a row; "none-needed" when, with no table, it is one
        line at its top saying no scenario needs a seam and why (flows/design.md; design-round spec); None
        when there is no design, no Seams section, or neither form."""
        p = os.path.join(self.record_dir, "design.org") if self.record_dir else None
        if not p or not os.path.exists(p):
            return None
        m = re.search(r"^\* Seams[ \t]*\n(.*?)(?=^\* |\Z)", open(p, encoding="utf-8").read(), re.S | re.M)
        if not m:
            return None
        lines = [l.strip() for l in m.group(1).splitlines() if l.strip()]
        table = [l for l in lines if l.startswith("|")]
        if not table:
            return "none-needed" if lines and not lines[0].startswith(("#", ":")) else None
        sep = next((i for i, l in enumerate(table) if re.match(r"^\|[-+|\s]+\|?$", l)), None)
        rows = sep is not None and any(not re.match(r"^\|[-+|\s]+\|?$", l) for l in table[sep + 1:])
        return "table" if rows else None

    def design_has_seams(self):
        """The Seams section is a table with a row, or the one line saying no scenario needs a seam."""
        return self.design_seams_form() is not None

    def design_shape(self, answered=False):
        """The change's shape from the design's Estimate (templates/design.md § Estimate): the last
        `- Shape ::` line, else the Architect's `- Call ::` (not with answered: a one-agent Call waits on the
        user's answer to the shape's ask, and the run starts only on it); "one-agent", "multi-agent" or None."""
        p = os.path.join(self.record_dir, "design.org") if self.record_dir else None
        if not p or not os.path.exists(p):
            return None
        m = re.search(r"^\* Estimate[ \t]*\n(.*?)(?=^\* |\Z)", open(p, encoding="utf-8").read(), re.S | re.M)
        if not m:
            return None
        lines = re.findall(r"^\s*- (Shape|Call) ::\s*(.*)$", m.group(1), re.M)
        value = ([v for k, v in lines if k == "Shape"] or ([] if answered else [v for k, v in lines if k == "Call"])
                 or [None])[-1]
        for shape in ("one-agent", "multi-agent"):
            if value and value.startswith(shape + " process"):
                return shape
        return None


# ---------------------------------------------------------------- the checks

def done_problems(ch, name):
    """Why the task is not done, or [] with its merge commit. A merge in another form fails the
    check rather than being read as the task's merge."""
    problems = []
    merges = ch.merges(name)
    for sha, subject, _ in ch.malformed_merges(name):
        problems.append(f"merge commit {sha[:12]} ({subject!r}) is not in the form `Merge task {name}`")
    if not merges:
        problems.append(f"no `Merge task {name}` commit on {ch.branch}")
        return problems, None
    sha = merges[-1]
    # The review names the merge, or a later commit on the first parent that holds it: after a
    # regression's inline fix it reads the code through the fix (execute § 4).
    shas = [c for c, _n, _s in ch.first_parent()]
    through = shas[shas.index(sha):] if sha in shas else [sha]
    named = [p for p, fm in ch.reviews(name) if any(_same_sha(fm.get("merge_commit"), c) for c in through)]
    if not named:
        problems.append(f"no review file (cycles/*/reviews/{name}.md or {name}-rework-<n>.md) names its merge "
                        f"commit {sha[:12]} or a later commit through it")
    problems += test_problems(ch, name, sha)
    return problems, sha


def _read_int(path):
    try:
        return int(open(path).read().strip())
    except (OSError, ValueError):
        return None


def test_problems(ch, name, sha):
    """The test run recorded for the merge commit passes: `after-<task>-<sha12>.status` holds 0, or,
    against a red baseline of the cycle whose batch holds the task, `after-<task>-<sha12>.compare`
    (test.compare's exit code) holds 0. When runs after a regression's fix exist
    (`after-<task>-<sha12>-fix-<n>`), the newest of them is read instead. The state layer reads the files; it runs nothing. The
    `.status` and `.compare` files are tracked, so every clone gives the same answer; the run's
    output, `.txt`, is not."""
    stem = os.path.join(ch.dir, f"after-{name}-{sha[:12]}")
    # After a regression's fix the newest run after it decides; the merge's own run stays as the
    # regression's evidence (execute § 4: `after-<task>-<sha12>-fix-<n>`).
    fixes = [(int(m.group(1)), p[:-len(".status")]) for p in glob.glob(stem + "-fix-*.status")
             if (m := re.search(r"-fix-(\d+)\.status$", p))]
    if fixes:
        stem = max(fixes)[1]
    rel = ch.rel(stem)
    if not os.path.exists(stem + ".status"):
        return [f"no test run for merge commit {sha[:12]}: {rel}.status is missing (flows/execute.md § 4)"]
    status = _read_int(stem + ".status")
    if status is None:
        return [f"{rel}.status does not hold the test command's exit code"]
    if status == 0:
        return []
    cycle = next((c for c in reversed(ch.cycles()) if name in ch.batch(c)), None)
    baseline = _read_int(os.path.join(ch.dir, f"baseline-{cycle}.status")) if cycle else None
    if not baseline:
        return [f"the tests fail after merge commit {sha[:12]} (exit {status}) on a green baseline: {rel}.txt"]
    compare = _read_int(stem + ".compare")
    if compare is None:
        return [f"the baseline is red and {rel}.compare holds no test.compare exit code"]
    if compare != 0:
        return [f"test.compare finds a regression after merge commit {sha[:12]} (exit {compare}): {rel}.txt"]
    return []


def _same_sha(a, b):
    a = str(a or "").strip()
    return len(a) >= 7 and b.startswith(a)


def start_problems(ch, name):
    t = ch.task(name)
    return [f"blocked_by {b} has no `Merge task {b}` commit on {ch.branch}"
            for b in _names((t["fm"].get("relations") or {}).get("blocked_by")) if not ch.merges(b)]


def provenance_problems(ch, name):
    """A follow-up (a handshake candidate, or a task carrying any discovered_* field) names its source."""
    fm = ch.task(name)["fm"]
    follow_up = name in ch.candidate_names() or any(fm.get(k) for k in ("discovered_from", "discovered_by",
                                                                         "discovered_class"))
    if not follow_up:
        return []
    return [f"follow-up task {name} has no {k}" for k in ("discovered_from", "discovered_by") if not fm.get(k)]


def _plain(text):
    """Text folded for comparison: org emphasis marks dropped, whitespace collapsed, case folded."""
    return re.sub(r"\s+", " ", re.sub(r"[=~*/_]", "", text or "")).casefold().strip().rstrip(".!?;:,")


def goal_held(ch, words):
    """Whether the change's intent holds the words under its Goals (spacing and markup aside)."""
    intent = ch.intent()
    text = open(intent["path"], encoding="utf-8").read() if intent["exists"] else ""
    goals = re.search(r"^\* Goals[ \t]*\n(.*?)(?=^\* |\Z)", text, re.S | re.M)
    return bool(goals and _plain(words) and _plain(words) in _plain(goals.group(1)))


def bearing_problem(ch, ask):
    """Why the ask's :BEARS_ON: names nothing the record holds, or None (asks § A bearing the record no longer
    holds keeps integrate from its gate). An ask with none, or a change with no code root to read, has no problem."""
    b = (ask.bears_on or "").strip()
    if not b or not ch.worktree:
        return None
    if b == "intent":
        return None if ch.intent()["exists"] else "bears on the intent, and the change has none"
    if m := re.fullmatch(r"term:\s*(\S.*)", b):
        path = os.path.join(ch.worktree, "docs", "glossary.org")
        # A term is a `* <term>` heading (templates/glossary.md) or, as some glossaries list them, a `- *<term>*` item.
        text = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
        terms = [_plain(a or b) for a, b in re.findall(r"^\* (.+)$|^- \*([^*\n]+)\*", text, re.M)]
        return None if _plain(m.group(1)) in terms else f"docs/glossary.org has no term {m.group(1)!r}"
    if m := re.fullmatch(r"goal:\s*(\S.*)", b):
        return None if goal_held(ch, m.group(1)) else f"no goal of the intent holds the words {m.group(1)!r}"
    # A capability id is the spec's path under docs/specs/ without `.org` (templates/spec.md), so it may hold a `/`.
    if m := re.fullmatch(r"([A-Za-z0-9_-]+(?:/[A-Za-z0-9_-]+)*) § (\S.*)", b):
        path = os.path.join(ch.worktree, "docs", "specs", *m.group(1).split("/")) + ".org"
        if not os.path.exists(path):
            return f"docs/specs/{m.group(1)}.org does not exist"
        titles = re.findall(r"^\*+ Scenario:[ \t]*(.*?)[ \t]*$", open(path, encoding="utf-8").read(), re.M)
        return None if m.group(2).strip() in titles else f"docs/specs/{m.group(1)}.org has no scenario {m.group(2)!r}"
    return ("BEARS_ON is not one of `<capability> § <scenario title>`, `term: <term>`, `goal: <words>`, `intent`: "
            f"{b!r}")


def waiting_critical_candidates(ch):
    """Names of the candidates with `critical` true that are not yet a task file of the change (open or
    closed): the newest handshake's, or, before any cycle has written one, those a stopped one-agent run left
    (record § A stopped one-agent run's critical candidate not yet a task keeps the main path open). A handshake
    that cannot be read gives none."""
    handshakes = ch.handshakes()
    if handshakes:  # the first cycle's handshake supersedes the run's file, as each handshake does the one before
        try:
            candidates = json.load(open(handshakes[-1][1])).get("candidate_tasks") or []
        except (OSError, json.JSONDecodeError, AttributeError):
            return []
    else:
        candidates = ch.one_agent_candidates()
    tasks = ch.tasks()
    return [c.get("name") for c in candidates if isinstance(c, dict) and _truthy(c.get("critical"))
            and c.get("name") not in tasks]


def redirected(ch, status):
    """(stage, next) when the user's answer has taken the change off its main path: `rethink` on the MVP
    decision (the line `divergent <date> <ask-id>`, that ask answered rethink) or `abandon` on goal drift
    (`reconciled <date> abandon`); else None. Either way the main path's end asks for no MVP decision."""
    if status[:1] == ["reconciled"] and len(status) >= 3 and status[2].casefold() == "abandon":
        return "abandoned", "nothing: the user abandoned the change (templates/intent.md § Lifecycle)"
    if status[:1] == ["divergent"] and len(status) >= 3 and (a := ch.find_ask(status[2])) is not None \
            and (a.answer_label() or "").casefold() == "rethink":
        return "rethink", ("an opening revises the change in place from the answer (flows/open.md), then the "
                           "design round; not another plan, and no MVP decision")
    return None


def main_path_ended(ch, intent=None):
    """No open task on the main path, at least one on it, no mvp or done status, the user's answer has not
    taken the change off it (rethink, abandon), and no critical candidate of the newest handshake still waiting
    to become a task (integrate's MVP rule, flows/integrate.md § 9)."""
    intent = intent or ch.intent()
    if intent["status"][:1] in (["mvp"], ["done"]) or redirected(ch, intent["status"]):
        return False
    on_path = [t for t in ch.tasks().values() if _truthy(t["fm"].get("on_critical_path"))]
    return (bool(on_path) and all(t["fm"].get("status") in CLOSED for t in on_path)
            and not waiting_critical_candidates(ch))


def _hardening_entries(ch):
    """[(heading, {property: value})] of the change's hardening.org (templates/hardening.md)."""
    p = os.path.join(ch.dir, "hardening.org")
    if not os.path.exists(p):
        return []
    out = []
    for line in open(p, encoding="utf-8").read().split("\n"):
        if line.startswith("* "):
            out.append((line[2:].strip(), {}))
        elif out and (m := re.fullmatch(r"\s*:([A-Za-z_]+):\s*(.*)", line)):
            out[-1][1][m.group(1).upper()] = m.group(2).strip()
    return out


def done_owed(ch, cycle):
    """(owed, why) for integrate § 9's Done after `harden`: the intent at `mvp <date> <commit> <ask>`, that
    ask applied with `harden`, every hardening entry worked (`:TASK:`, the task closed) or `:LEFT:`, no open
    task on the main path or in any cycle's batch, no candidate in this cycle, and this cycle's whole-change
    review run on a HEAD later than the MVP's. Read from the record alone; anything unreadable is not owed."""
    status = ch.intent()["status"]
    if status[:1] != ["mvp"] or len(status) < 4:
        return False, "the intent's status line is not at mvp"
    a = ch.find_ask(status[3])
    if a is None or a.status != "applied" or not re.match(r"harden\b", (a.answer or "").strip().casefold()):
        return False, f"the MVP ask {status[3]} is not applied with harden"
    tasks = ch.tasks()
    for head, props in _hardening_entries(ch):
        t = props.get("TASK")
        if not props.get("LEFT") and not (t and tasks.get(t, {}).get("fm", {}).get("status") in CLOSED):
            return False, f"hardening entry {head!r} is not worked or left"
    batched = {n for c in ch.cycles() for n in ch.batch(c)}
    for n, t in tasks.items():
        if t["fm"].get("status") not in CLOSED and (_truthy(t["fm"].get("on_critical_path")) or n in batched):
            return False, f"task {n} is open"
    for p in (os.path.join(ch.cycle_dir(cycle), "candidate-tasks.json"), os.path.join(ch.dir, f"handshake-{cycle}.json")):
        try:
            data = json.load(open(p))
        except (OSError, json.JSONDecodeError):
            continue
        if (data.get("candidate_tasks") if isinstance(data, dict) else data):
            return False, f"{ch.rel(p)} holds a candidate"
    if any((r["resolution"] or "pending") == "pending" for r in ch.routing().values() if r["decoration"] == "blocking"):
        return False, "a blocking finding is pending"
    review = os.path.join(ch.cycle_dir(cycle), "reviews", "whole-change.md")
    if not os.path.exists(review):
        return False, f"no whole-change review in {cycle}"
    if _same_sha(status[2], str((read_frontmatter(review)[0] or {}).get("merge_commit") or "")):
        return False, f"{cycle}'s whole-change review read the MVP's HEAD"
    return True, f"harden was applied ({status[3]}), its work is closed and {cycle}'s whole-change review is clean"


def done_made_problems(ch):
    """Why the done step is not made (integrate § 9 Done): the intent's `#+STATUS: done` with a `* Status`,
    committed on the change branch, and that commit merged into the workspace integration branch
    (`change.json`'s `from`), when the change has one."""
    intent = ch.intent()
    if intent["status"][:1] != ["done"]:
        return [f"intent.org's status line is {' '.join(intent['status'])!r}, not `done <date> <HEAD>`"]
    problems = []
    if not re.search(r"^\* Status[ \t]*$", open(intent["path"], encoding="utf-8").read(), re.M):
        problems.append("intent.org has no `* Status` with the closing summary")
    rel = os.path.relpath(intent["path"], ch.worktree)
    committed = git(ch.worktree, "show", f"{ch.branch}:./{rel}") or ""
    if not re.search(r"^#\+STATUS:[ \t]*done\b", committed, re.M):
        problems.append(f"the done line is not committed on {ch.branch}")
        return problems
    frm = (ch.rec or {}).get("from")
    sha = (git(ch.worktree, "log", "-1", "--format=%H", ch.branch, "--", f"./{rel}") or "").strip()
    if frm and git(ch.worktree, "merge-base", "--is-ancestor", sha, frm) is None:
        problems.append(f"{ch.branch} is not merged into {frm} (`git merge --no-ff {ch.name} -m \"Merge {ch.name}\"` "
                        "in that branch's worktree)")
    return problems


def done_step_problems(ch):
    """A `done` line, whatever led to it, is committed and merged (integrate § 9 Done); [] otherwise."""
    if ch.intent()["status"][:1] == ["done"]:
        return done_made_problems(ch), "the change is done: the line committed with its summary, and merged"
    return [], "the intent is not done"


def done_advice(ch, cycle):
    """Advice, not a refusal: the done step after `harden` looks owed (done_owed) and is not made; or None."""
    if not cycle or ch.intent()["status"][:1] == ["done"]:
        return None
    owed, why = done_owed(ch, cycle)
    return (f"the done step looks owed and is not made: {why}; see flows/integrate.md § 9 Done (the done line "
            "with the closing summary, its commit, the merge into the workspace integration branch)") if owed else None


def handshake_problems(path, prior=False):
    if not path or not os.path.exists(path):
        return [f"{path} does not exist"]
    try:
        h = json.load(open(path))
    except (OSError, json.JSONDecodeError) as e:
        return [f"{path}: {e}"]
    if not isinstance(h, dict):
        return [f"{path}: not a JSON object"]
    required = list(HANDSHAKE_REQUIRED)
    if prior and "pm_digest_path" in h:
        # Written by the state tool before this layer: its goal-drift recommendation is in the digest.
        required.remove("goal_drift_recommendation")
        h.setdefault("candidate_tasks", [])
    problems = [f"missing field {k}" for k in required if k not in h]
    problems += [f"{k}: expected a JSON array" for k in required
                 if k in h and k != "goal_drift_recommendation" and not isinstance(h[k], list)]
    problems += [f"asks_for_user_open[{i}]: expected an ask id or {{\"id\": …}}"
                 for i, a in enumerate(h.get("asks_for_user_open") if isinstance(h.get("asks_for_user_open"), list) else [])
                 if not (isinstance(a, str) or (isinstance(a, dict) and isinstance(a.get("id"), str)))]
    if problems:
        return problems
    problems += _candidate_problems(h.get("candidate_tasks", []))
    problems += _design_diff_problems(h.get("design_diff", []))
    return problems


def _candidate_problems(cands):
    if not isinstance(cands, list):
        return ["candidate_tasks: expected a JSON array"]
    out, names = [], set()
    for i, c in enumerate(cands):
        w = f"candidate_tasks[{i}]"
        if not isinstance(c, dict):
            out.append(f"{w}: not an object")
            continue
        out += [f"{w}.{k}: missing" for k in CANDIDATE_REQUIRED if k not in c]
        for k, v in c.items():
            if k not in CANDIDATE_FIELDS:
                out.append(f"{w}.{k}: unknown field")
            elif not isinstance(v, CANDIDATE_FIELDS[k]) or (CANDIDATE_FIELDS[k] is str and not v.strip()):
                out.append(f"{w}.{k}: expected non-empty {CANDIDATE_FIELDS[k].__name__}")
        if c.get("placement", "in-change") not in CANDIDATE_PLACEMENTS:
            out.append(f"{w}.placement: not one of {CANDIDATE_PLACEMENTS}")
        if c.get("name") in names:
            out.append(f"{w}.name: {c['name']!r} named twice")
        names.add(c.get("name"))
    return out


def _design_diff_problems(diff):
    if not isinstance(diff, list):
        return ["design_diff: expected a JSON array"]
    out = []
    for i, e in enumerate(diff):
        w = f"design_diff[{i}]"
        if not isinstance(e, dict):
            out.append(f"{w}: not an object")
            continue
        if not isinstance(e.get("seam"), str) or not e["seam"].strip():
            out.append(f"{w}.seam: expected non-empty string")
        if e.get("change") not in DESIGN_DIFF_CHANGES:
            out.append(f"{w}.change: not one of {DESIGN_DIFF_CHANGES}")
        if not isinstance(e.get("ref"), str):
            out.append(f"{w}.ref: expected string")
    return out


def _text(v):
    return isinstance(v, str) and bool(v.strip())


def _option_label(o):
    """An option of a pattern's question: a label, or {"label": …, …} as an ask's options are."""
    if _text(o):
        return o.strip()
    if isinstance(o, dict) and _text(o.get("label")):
        return o["label"].strip()
    return None


def read_patterns(path):
    """(entries, problems) of a cycle review's patterns.json: problems is every way it is out of form."""
    if not os.path.exists(path):
        return None, ["does not exist"]
    try:
        entries = json.load(open(path))
    except (OSError, json.JSONDecodeError) as e:
        return None, [str(e)]
    if not isinstance(entries, list):
        return None, ["expected a JSON array"]
    out, labels = [], set()
    for i, p in enumerate(entries):
        w = f"[{i}]"
        if not isinstance(p, dict):
            out.append(f"{w}: not an object")
            continue
        label = p.get("label")
        if not (isinstance(label, str) and PATTERN_LABEL_RE.match(label)):
            out.append(f"{w}.label: expected a short kebab-case label")
        elif label in labels:
            out.append(f"{w}.label: {label!r} named twice")
        else:
            w = f"{label}"
        labels.add(label)
        kind = p.get("asks_for")
        if kind not in PATTERN_ASKS:
            out.append(f"{w}.asks_for: not one of {PATTERN_ASKS}")
        shown = p.get("shown_by")
        if not (isinstance(shown, list) and all(_text(s) for s in shown) and len(set(shown)) >= 2):
            out.append(f"{w}.shown_by: expected at least two ids of tasks, findings or reviews")
        if not _text(p.get("words")):
            out.append(f"{w}.words: expected one or two sentences")
        if kind == "standard":
            role, seam = p.get("role"), p.get("seam")
            if (role is None) == (seam is None):
                out.append(f"{w}: a standard names exactly one of role or seam")
            elif role is not None and role not in PATTERN_ROLES:
                out.append(f"{w}.role: not one of {PATTERN_ROLES}")
            elif seam is not None and not (isinstance(seam, str) and PATTERN_SEAM_RE.match(seam)):
                out.append(f"{w}.seam: expected seam/<name>")
            if "replaces" in p:
                r = p["replaces"]
                if not (isinstance(r, dict) and _text(r.get("standard")) and _text(r.get("where"))):
                    out.append(f"{w}.replaces: expected {{\"standard\": <the standing line's words>, "
                               f"\"where\": <the file it stands in>}}")
        elif kind == "work":
            if "task" not in p or not (p["task"] is None or _text(p["task"])):
                out.append(f"{w}.task: expected an open task's name, or null")
            if not (isinstance(p.get("files"), list) and all(_text(f) for f in p["files"])):
                out.append(f"{w}.files: expected a list of files")
        elif kind == "question":
            for k in ("question", "bears_on"):
                if not _text(p.get(k)):
                    out.append(f"{w}.{k}: expected non-empty string")
            opts = p.get("options")
            names = [_option_label(o) for o in opts] if isinstance(opts, list) else []
            if not (isinstance(opts, list) and 2 <= len(opts) <= 3 and all(names)):
                out.append(f"{w}.options: expected two or three options")
            rec = p.get("recommendation")
            pick = (rec.get("option") or rec.get("label")) if isinstance(rec, dict) else None
            if not (_text(pick) and _text(rec.get("why"))):
                out.append(f"{w}.recommendation: expected {{\"option\": <an option>, \"why\": <text>}}")
            elif all(names) and pick.strip() not in names:
                out.append(f"{w}.recommendation: {pick!r} is none of the options")
            if "family" in p and not _text(p["family"]):
                out.append(f"{w}.family: expected an open family ask's id")
        elif kind == "covered":
            for k in ("standard", "where"):
                if not _text(p.get(k)):
                    out.append(f"{w}.{k}: expected non-empty string")
        if "replaces" in p and kind != "standard":
            out.append(f"{w}.replaces: only a standard rewords a standing one")
    return entries, out


def pattern_counts(entries):
    """integrate § One journal line counts the cycle's patterns: read from patterns.json, nothing judged."""
    c = {"patterns": len(entries), "role_standards": 0, "seam_standards": 0, "reworded": 0, "work": 0,
         "questions": 0, "process": 0, "covered": 0}
    for p in entries:
        kind = p.get("asks_for")
        if kind == "standard":
            c["seam_standards" if p.get("seam") is not None else "role_standards"] += 1
            c["reworded"] += "replaces" in p
        elif kind in ("work", "process", "covered"):
            c[kind] += 1
        elif kind == "question":
            c["questions"] += 1
    return c


def patterns_line(cycle, c):
    return (f"patterns {cycle}: {c['patterns']} named: {c['role_standards']} standards for a role, "
            f"{c['seam_standards']} on a seam (of the standards, {c['reworded']} rewords a standing one), "
            f"{c['work']} work, {c['questions']} questions, {c['process']} on the process, "
            f"{c['covered']} covered by a standard already written")


def evaluate_gate(ch, cycle, phase):
    """Every check of the phase's gate, computed afresh, with the asserted ones from the log."""
    checks = []

    def put(name, problems, fine):
        checks.append({"check": name, "kind": "computed", "ok": not problems,
                       "reason": "; ".join(problems) if problems else fine})

    batch = ch.batch(cycle)
    tasks = ch.tasks()
    if phase == "plan":
        started = next((e for e in ch.events("cycle-started") if e["cycle"] == cycle), {})
        prior = started.get("prior_handshake")
        put("prior_handshake_complete",
            [f"{prior}: {p}" for p in handshake_problems(os.path.join(ch.home, prior), prior=True)] if prior else [],
            f"{prior} has every required field" if prior else "first cycle: no prior handshake")
        missing = [n for n in batch if n not in tasks]
        seamless = ch.design_seams_form() == "none-needed"
        put("batch_cites_seams",
            (["no batch: no task brief under " + ch.rel(os.path.join(ch.cycle_dir(cycle), "briefs"))] if not batch else [])
            + [f"no task file for brief {n}" for n in missing]
            + ([] if seamless else
               [f"{n} cites no seam" for n in batch if n in tasks and not _names(tasks[n]["fm"].get("cites_seams"))]),
            "the design needs no seam: no task need cite one" if seamless
            else "every task in the batch cites at least one seam")
        held = {}
        for a in ch.asks():
            if a.status not in ("applied", "declined", "superseded"):
                for t in a.blocks:
                    held.setdefault(t, []).append(a.id)
        put("batch_not_blocked",
            [f"{n} is status: blocked" for n in batch if tasks.get(n, {}).get("fm", {}).get("status") == "blocked"]
            + [f"{n} is blocked by {', '.join(held[n])}, not applied" for n in batch if n in held],
            "no task in the batch is blocked or named by an ask not yet applied")
        put("follow_ups_name_their_source",
            [p for n in batch if n in tasks for p in provenance_problems(ch, n)],
            "every follow-up in the batch names discovered_from and discovered_by")
        drift = []
        for a in ch.asks():
            if a.kind == "decision" and {o.casefold() for o in a.options} >= GOAL_DRIFT_OPTIONS:
                if a.status not in ("answered", "applied"):
                    drift.append(f"goal-drift ask {a.id} is {a.status}")
                elif (a.answer_label() or "").casefold() not in GOAL_DRIFT_OPTIONS:
                    drift.append(f"goal-drift ask {a.id}'s answer names none of revise/split/abandon/continue")
        put("goal_drift_signed_off", drift, "no goal-drift ask waits on the user")
        put("mvp_decision_not_due", ["the main path has ended: integrate's MVP decision comes first"]
            if main_path_ended(ch) else [],
            "an open task remains on the main path, none is on it yet, or a critical candidate waits to become a task")
    elif phase == "execute":
        problems = [] if batch else ["no batch: no task brief under " + ch.rel(os.path.join(ch.cycle_dir(cycle), "briefs"))]
        for n in batch:
            st = tasks.get(n, {}).get("fm", {}).get("status")
            if n not in tasks:
                problems.append(f"no task file for brief {n}")
            elif st not in TASK_STATUSES:
                problems.append(f"{n}: status {st!r} is not in the task status set")
            elif st not in STOPPED:
                problems.append(f"{n} is {st}")
        put("batch_stopped", problems, "every task in the batch is done, failed, blocked or externalised")
        problems = []
        for n in batch:
            if tasks.get(n, {}).get("fm", {}).get("status") == "done":
                problems += [f"{n}: {p}" for p in done_problems(ch, n)[0]]
        put("done_tasks_merged_and_reviewed", problems,
            "every done task has its merge commit and a review naming it")
        order = {sha: i for i, (sha, _, _) in enumerate(ch.first_parent())}
        problems = []
        for n in batch:
            mine = ch.merges(n)
            if not mine or n not in tasks:
                continue
            for b in _names((tasks[n]["fm"].get("relations") or {}).get("blocked_by")):
                theirs = ch.merges(b)
                if not theirs or order[theirs[0]] > order[mine[0]]:
                    problems.append(f"{n} merged before its blocker {b}")
        put("blocked_by_order", problems, "every merged task merged after its blocked_by tasks")
    elif phase == "integrate":
        routing = ch.routing()
        put("blocking_findings_resolved",
            [f"finding {f} is routed blocking and {r['resolution'] or 'pending'}" for f, r in sorted(routing.items())
             if r["decoration"] == "blocking" and (r["resolution"] or "pending") == "pending"],
            "no blocking finding is pending")
        hpath = os.path.join(ch.dir, f"handshake-{cycle}.json")
        hp = handshake_problems(hpath)
        if not hp:
            named = {c.get("name") for c in json.load(open(hpath))["candidate_tasks"]}
            hp = [f"finding {f} is routed {r['resolution']} and candidate_tasks has no {r['resolution'][len('candidate-task-'):]}"
                  for f, r in sorted(routing.items()) if (r["resolution"] or "").startswith("candidate-task-")
                  and r["resolution"][len("candidate-task-"):] not in named]
        put("handshake_written", [f"{ch.rel(hpath)}: {p}" for p in hp], f"{ch.rel(hpath)} has every required field")
        if hp:
            put("asks_routed", ["the handshake is not written yet"], "")
        else:
            listed = {a.get("id") if isinstance(a, dict) else a for a in json.load(open(hpath))["asks_for_user_open"]}
            problems = []
            for a in ch.asks():
                if a.status == "open" and a.id not in listed:
                    problems.append(f"open ask {a.id} is not in the handshake's asks_for_user_open")
                if a.status == "open" and a.answer and not a.readback:
                    problems.append(f"ask {a.id} has an answer not acted on (apply it, or write the readback)")
            put("asks_routed", problems, "every open ask is in the handshake and no answer waits")
        unsorted = [a.id for a in ch.asks() if a.kind == "decision" and a.status == "open" and a.sorted == "no"]
        put("asks_sorted",
            [f"unsorted decision ask{'s' if len(unsorted) > 1 else ''} {', '.join(unsorted)}: run the Architect's "
             "cycle review (its first part, the open questions review) and write each outcome (flows/integrate.md § 6a); an ask "
             "written after the review (on a task that may be obsolete) is written sorted=left"] if unsorted else [],
            "no decision ask is unsorted")
        put("bearings_resolve",
            [f"ask {a.id}: {p}" for a in ch.asks() if a.status in ("open", "answered", "deferred")
             and (p := bearing_problem(ch, a))],
            "every unsettled ask's BEARS_ON names something the record holds")
        ppath = os.path.join(ch.cycle_dir(cycle), "patterns.json")
        merged = [n for n in batch if ch.merges(n)]
        if merged or os.path.exists(ppath):
            entries, pp = read_patterns(ppath)
            if entries is not None and not pp:
                known = set(tasks) | set(ch.findings()) | {
                    os.path.basename(r)[:-3] for r in glob.glob(os.path.join(ch.dir, "cycles", "*", "reviews", "*.md"))}
                def holds(i):
                    if i in known:
                        return True
                    path = i.split("#")[0]
                    return any(os.path.isfile(os.path.join(base, path + ext))
                               for base in (ch.dir, ch.cycle_dir(cycle), ch.home) for ext in ("", ".md"))
                pp = [f"{p['label']}.shown_by: {i!r} is no task, finding id or review the change holds "
                      "(a name, an id, or a path to the file)" for p in entries for i in p["shown_by"] if not holds(i)]
            put("patterns_written",
                [f"{ch.rel(ppath)}: {p}" for p in pp]
                + ([f"(a task of the batch merged: {', '.join(merged)}; spawn the Architect's cycle review, "
                    "flows/integrate.md § 6a)"] if pp and merged else []),
                f"{ch.rel(ppath)} names the cycle's patterns in form")
        else:
            put("patterns_written", [], "no task of the batch merged: no cycle review is owed for patterns")
        put("done_step_made", *done_step_problems(ch))
    put("answered_asks_applied", [f"ask {i} is answered and not applied ({p})" for i, p in answered_waiting(ch)],
        "no answered ask waits in the inbox")
    asserted = {e["check"]: e for e in ch.events("asserted") if e["cycle"] == cycle and e["phase"] == phase}
    for name in ASSERTED[phase]:
        e = asserted.get(name)
        checks.append({"check": name, "kind": "asserted", "ok": bool(e), "by": e and e["by"], "at": e and e["at"],
                       "reason": "asserted" if e else f"not asserted (state.py assert {name} --by <role>)"})
    report = {"cycle": cycle, "phase": phase, "passes": all(c["ok"] for c in checks), "checks": checks}
    advice = done_advice(ch, cycle) if phase == "integrate" else None
    if advice:
        report["advice"] = [advice]
    return report


def convention_breaks(ch):
    """Every break of the forms in the spec's § Conventions: [{"where", "problem", "expected"}]."""
    out = []

    def brk(where, problem, expected):
        out.append({"where": where, "problem": problem, "expected": expected})

    for sha, subject, task in ch.malformed_merges():
        brk(sha, f"merge subject {subject!r}", f"Merge task {task}")
    for sha, n, s in ch.first_parent():
        if s.startswith("Inline fix") and not INLINE_FIX_RE.match(s):
            brk(sha, f"inline-fix subject {s!r}", "Inline fix after <merging|review of> task <task>: <what>")
    cycles = set(ch.cycles())
    for sha, s in ch.home_subjects():
        m = CLOSE_LIKE_RE.match(s)
        if m and m["cycle"] in cycles and not CLOSE_RE.match(s):
            brk(sha, f"phase subject {s!r} is not read as a close", f"Orchestrator: {m['cycle']} {m['phase']} closed")
    tasks = ch.tasks()
    for name, t in tasks.items():
        where = ch.rel(t["path"])
        if t["problem"]:
            brk(where, t["problem"], "a `---` frontmatter block (templates/task-body.md)")
            continue
        fm = t["fm"]
        if fm.get("task_name") not in (None, name):
            brk(where, f"task_name {fm.get('task_name')!r} differs from the file name", name)
        if fm.get("status") not in TASK_STATUSES:
            brk(where, f"status {fm.get('status')!r} is not in the task status set", " | ".join(TASK_STATUSES))
        for k in fm:
            if k in SECOND_COPIES["task"]:
                brk(where, f"key {k}: {SECOND_COPIES['task'][k]}", f"no {k} key")
            elif k not in TASK_KEYS:
                brk(where, f"unknown key {k}", "the keys templates/task-body.md names")
    for fid, p in ch.findings().items():
        fm, _ = read_frontmatter(p)
        # record § A finding with no kind or no evidence is refused: a finding is a file, so the
        # refusal is a break here (templates/architect-finding.md § kind).
        if (fm or {}).get("kind") not in FINDING_KINDS:
            brk(ch.rel(p), f"kind {(fm or {}).get('kind')!r} is not a finding's kind", " | ".join(FINDING_KINDS))
        if not str((fm or {}).get("evidence") or "").strip():
            brk(ch.rel(p), "evidence is missing", "evidence: the line, the run, the output or the reasoning")
        for k in fm or {}:
            if k in SECOND_COPIES["finding"]:
                brk(ch.rel(p), f"key {k}: {SECOND_COPIES['finding'][k]}", f"no {k} key")
    for p in sorted(glob.glob(os.path.join(ch.dir, "cycles", "*", "reviews", "*.md"))):
        n = os.path.basename(p)[:-3]
        if n != "whole-change" and re.sub(rf"{REWORK_SUFFIX}$", "", n) not in tasks:
            brk(ch.rel(p), "review file names no task", "reviews/<task>.md or <task>-rework-<n>.md")
    for p in sorted(glob.glob(os.path.join(ch.dir, "cycles", "*", "briefs", "*.md"))):
        n = os.path.basename(p)[:-3]
        base = re.sub(rf"{REWORK_SUFFIX}$", "", re.sub(r"^review-", "", n))
        if n not in ("premise-check", "conformance", "review-whole-change") and base not in tasks:
            brk(ch.rel(p), "brief file names no task",
                "briefs/<task>.md, <task>-rework-<n>.md, review-<task>.md, premise-check.md or conformance.md")
    return out


# ---------------------------------------------------------------- where the change stands

def where(ch):
    """The stage, the next step and what blocks it; one answer for any session at one commit."""
    out = {"change": ch.name, "stage": None, "next": None, "cycle": None, "phase": None}
    if ch.rec is None:
        return {**out, "stage": "not open", "next": "open the change (flows/open.md)"}
    intent = ch.intent()
    out["intent"] = {"approved": intent["approved"], "status": " ".join(intent["status"]) or None}
    inbox = ch.asks()
    waiting = [i for i, _ in answered_waiting(ch)]
    # `open` counts what `asks` lists as open: a held ask is not among the open decisions (dispatcher § An unsorted
    # ask or a case is never put).
    out["inbox"] = {"open": sum(a.status == "open" and not a.held for a in inbox), "answered": waiting,
                    "held": [a.id for a in inbox if a.held]}
    # Every ask still waiting, those that block work first (SKILL.md § The dispatcher puts the rest in this order).
    # An unsorted ask and a case of a family are held: counted above, listed nowhere, put to no one.
    out["asks"] = [a.summary() for a in sorted((a for a in inbox if a.status in ("open", "answered") and not a.held),
                                               key=lambda a: not a.blocks)]
    # The held asks, apart: the dispatcher may say what they ask and take the user's answer to one, puts none of
    # its own accord and holds the change for none (dispatcher § A held ask never holds the change).
    out["held"] = [a.summary() for a in inbox if a.held]
    status = intent["status"]
    cycle, phase = ch.open_cycle()
    if not intent["exists"]:
        out.update(stage="open, no intent", next="write the intent (flows/open.md)")
    elif status[:1] == ["done"]:
        out.update(stage="done", next="nothing")
    elif lost := ch.lost_log():
        rel, copy = ch.rel(ch.log_path), ch.log_copy()
        out.update(stage="event log missing", log_missing={"path": rel, "evidence": lost, "in_git": copy},
                   next=(f"restore {rel} from the home's git (`git -C <home> checkout {copy} -- {rel}`) and redo "
                         "what was appended since that close (state.md § Recovery)" if copy else
                         f"{rel} is in no commit of the home: an environment ask; write no log meanwhile "
                         "(state.md § Recovery)"))
    elif status[:1] == ["mvp"] and len(status) >= 4 and _unanswered(ch, status[3]):
        out.update(stage="MVP decision", next=f"wait for the user's answer to {status[3]}")
    elif not ch.design_has_seams():
        out.update(stage="intent, no design", next="the design round (flows/design.md)")
    elif (ch.design_shape(answered=True) == "one-agent" and not cycle and not ch.cycles()
          and status[:1] not in (["mvp"], ["divergent"])):
        # one-agent-process: no cycle; the design round's phase agent runs it to its merge (record § A one-agent
        # change not yet merged resumes the design round), then integrate runs for it with no cycle (record § A
        # merged one-agent change goes to integrate).
        merged = any(subj == f"Merge one-agent process: {ch.name}" for _, _, subj in ch.first_parent())
        closed = any(subj == f"Orchestrator: one-agent {ch.name} integrate closed" for _, subj in ch.home_subjects())
        if merged and not closed:
            out.update(stage="one-agent process merged",
                       next="integrate, for the one-agent change, with no cycle (flows/integrate.md § After a one-agent run)")
        else:
            out.update(stage="one-agent process under way",
                       next="the design round, whose phase agent runs the one-agent process (flows/one-agent.md)")
    elif cycle:
        gate = evaluate_gate(ch, cycle, phase)
        out.update(stage="cycle open", cycle=cycle, phase=phase, gate=gate)
        if gate["passes"]:
            after = {"plan": "execute", "execute": "integrate", "integrate": "the next plan"}[phase]
            out["next"] = (f"close {phase}: commit `Orchestrator: {cycle} {phase} closed` in the home, "
                           f"then {after}")
        else:
            out["next"] = f"resume {phase} (flows/{phase}.md)"
    elif off := redirected(ch, status):
        out.update(stage=off[0], next=off[1])
    elif main_path_ended(ch, intent):
        out.update(stage="main path ended",
                   next="integrate's MVP decision (flows/integrate.md § 9), not another plan")
    else:
        out.update(stage="designed, no cycle open", next="start a plan: state.py cycle start (flows/plan.md)")
    if out["stage"] == "cycle open":
        advice = out["gate"].get("advice")
    elif out["stage"] in ("designed, no cycle open", "main path ended"):
        last = (ch.cycles() or [None])[-1]
        closed = last and "integrate" in ch.closed_phases(last) and last not in ch.abandoned()
        advice = [a] if closed and (a := done_advice(ch, last)) else None
    else:
        advice = None
    if advice:
        out["advice"] = advice
        out["next"] += f" (advice: {advice[0]})"
    if waiting and out["stage"] not in ("done", "event log missing"):
        out["next"] = (f"handle the answered asks first (templates/ask.md § Answer protocol): {', '.join(waiting)}; "
                       f"then {out['next']}")
    breaks = convention_breaks(ch)
    if breaks:
        out["convention_breaks"] = len(breaks)
    return out


def _waits_on_phase_agent(a):
    """An inbox ask whose answer the phase agent has still to handle (templates/ask.md § Answer protocol):
    status answered; open with an answer, unless its readback is written and waits on the user's yes;
    applied, declined or superseded and still in the inbox though its id names a cycle (one settled
    while no cycle was open waits there for `cycle start`). Deferred stays in the inbox by rule."""
    if a.status == "answered":
        return True
    if a.status == "open":
        if not a.answer:
            return False
        confirmed = a.readback and any(re.sub(r"\s+", " ", l.casefold()).strip().rstrip(".!?;:,")
                                       in ("yes", "confirmed", "ok") for l in a.readback.splitlines())
        return not a.readback or bool(confirmed)
    return a.status in ("applied", "declined", "superseded") and bool(re.fullmatch(r"ask-cycle-.+-\d+", a.id))


def answered_waiting(ch):
    """[(id, path)] of the inbox asks an answer waits on (_waits_on_phase_agent); `status` shows the same
    ids as inbox.answered. Each is handled (applied, declined or superseded) before the phase's next
    spawn, merge release, cycle start or close (asks § An answered ask is handled before the next spawn,
    by a phase agent)."""
    return [(a.id, ch.rel(a.path)) for a in ch.asks() if _waits_on_phase_agent(a)]


def _unanswered(ch, ask_id):
    a = ch.find_ask(ask_id)
    return a is None or not (a.answer or a.status in ("answered", "applied"))


# ---------------------------------------------------------------- writing the log

def append_event(ch, kind, cycle, **fields):
    """Appends one entry under a lock and returns it. The only write the state layer makes."""
    if kind != "cycle-started":
        _require_log(ch)
    missing = [k for k in EVENT_FIELDS[kind] if fields.get(k) in (None, "")]
    if missing:
        raise Refusal("bad_entry", f"a {kind} entry needs {', '.join(missing)}")
    os.makedirs(ch.dir, exist_ok=True)
    with open(ch.log_path, "a+", encoding="utf-8") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        f.seek(0)
        seq = sum(1 for line in f if line.strip()) + 1
        entry = {"seq": seq, "at": now_iso(), "cycle": cycle, "kind": kind,
                 **{k: v for k, v in fields.items() if v is not None}}
        f.seek(0, os.SEEK_END)
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
        f.flush()
        os.fsync(f.fileno())
    ch._cache.clear()
    return entry


def _require_open_change(ch):
    if ch.rec is None:
        raise Refusal("change_not_open", f"{ch.name} has no change.json; open it first (flows/open.md)")


def _require_log(ch):
    """Only `cycle start` begins a log; any other writer, and a reader of the open cycle, refuses while
    there is none, so a lost log is never replaced by a fresh one (record § A lost or older record is
    recovered, never invented)."""
    if not os.path.exists(ch.log_path):
        lost = ch.lost_log()
        raise Refusal("no_log", f"{ch.rel(ch.log_path)} does not exist; only `state.py cycle start` begins it"
                      + (f". A cycle ran ({'; '.join(lost)}): restore the log from the home's git, or, with no "
                         "copy there, an environment ask (state.md § Recovery)" if lost else ""),
                      **({"evidence": lost} if lost else {}))


def _require_open_cycle(ch):
    _require_log(ch)
    cycle, phase = ch.open_cycle()
    if not cycle:
        raise Refusal("no_open_cycle", f"{ch.name} has no open cycle")
    return cycle, phase


def _by(by, required=False):
    if by is None and not required:
        return None
    if by not in BY_ROLES:
        raise Refusal("bad_by", f"--by {by!r}: one of {', '.join(BY_ROLES)} (the phase agent is orchestrator)")
    return by


def _git_ignores(repo, rel):
    return subprocess.run(["git", "-C", repo, "check-ignore", "-q", "--", rel], capture_output=True).returncode == 0


def _cap(text, what="text"):
    if len(text) > TEXT_CAP:
        raise Refusal("too_long", f"{what} is {len(text)} characters; the cap is {TEXT_CAP}: "
                                  "write the long form in a file and pass --path")
    return text


# ---------------------------------------------------------------- verbs

def verb_status(ch, args):
    return where(ch)


def verb_gate(ch, args):
    cycle, phase = _require_open_cycle(ch)
    want = args.phase or phase
    report = evaluate_gate(ch, cycle, want)
    return report, (0 if report["passes"] else 1)


def verb_conventions(ch, args):
    breaks = convention_breaks(ch)
    return {"ok": not breaks, "breaks": breaks}


def verb_check(ch, args):
    name = args.task
    if args.what == "done":
        problems, sha = done_problems(ch, name)
        if problems:
            raise Refusal("not_done", f"{name} is not done: " + "; ".join(problems), problems=problems)
        return {"ok": True, "task": name, "merge_commit": sha}
    if args.what == "start":
        waiting = answered_waiting(ch)
        if waiting:
            raise Refusal("answered_ask_waiting", f"{name} may not start: an answered ask waits in the inbox; "
                          "handle it first (templates/ask.md § Answer protocol): "
                          + ", ".join(f"{i} ({p})" for i, p in waiting), asks=[i for i, _ in waiting])
        problems = start_problems(ch, name)
        if problems:
            raise Refusal("blocked", f"{name} may not start: " + "; ".join(problems), problems=problems)
        return {"ok": True, "task": name}
    problems = provenance_problems(ch, name)
    fm = ch.task(name)["fm"]
    if fm.get("status") not in TASK_STATUSES:
        problems.append(f"status {fm.get('status')!r} is not in the task status set")
    if problems:
        raise Refusal("bad_task", f"{name}: " + "; ".join(problems), problems=problems)
    return {"ok": True, "task": name}


def verb_cycle_start(ch, args):
    _require_open_change(ch)
    cycle, _ = ch.open_cycle()
    if cycle:
        raise Refusal("cycle_open", f"{cycle} is open; close it or `state.py cycle abandon --why`")
    waiting = answered_waiting(ch)
    if waiting:
        raise Refusal("answered_ask_waiting", "an answered ask waits in the inbox; apply it before the cycle "
                      "starts (templates/ask.md): " + ", ".join(f"{i} ({p})" for i, p in waiting),
                      asks=[i for i, _ in waiting])
    # record § No cycle starts in a home whose git ignores the record; § No cycle starts while the
    # code root holds a record of its own.
    if _git_ignores(ch.home, ".orchestrator"):
        raise Refusal("orchestrator_ignored", ".orchestrator/ is ignored by the home's .gitignore; the record "
                                              "is tracked. Delete that line and start again (an environment ask)")
    if ch.worktree and os.path.realpath(ch.worktree) != os.path.realpath(ch.home) \
            and os.path.exists(os.path.join(ch.worktree, ".orchestrator")):
        raise Refusal("misplaced_artifacts", f".orchestrator/ found in the code root {ch.worktree}; the record "
                                             f"lives in the home {ch.home}. Move it there (an environment ask)")
    stage = where(ch)
    if stage["stage"] == "main path ended":
        raise Refusal("mvp_decision_due", "the main path has ended: integrate's MVP decision "
                                          "(flows/integrate.md § 9) comes before another plan")
    if stage["stage"] != "designed, no cycle open":
        raise Refusal("not_ready", f"{ch.name} is at {stage['stage']!r}: {stage['next']}")
    prior = ch.handshakes()[-1][1] if ch.handshakes() else None
    if prior:
        problems = handshake_problems(prior, prior=True)
        if problems:
            raise Refusal("bad_prior_handshake", f"{ch.rel(prior)}: " + "; ".join(problems), problems=problems)
    elif any("integrate" in ch.closed_phases(c) for c in ch.cycles()):
        # Only integrate writes a handshake; a change whose every cycle was abandoned starts as a first.
        raise Refusal("no_prior_handshake", f"{ch.name} has closed a cycle and no handshake-<cycle-id>.json is in "
                                            f"{ch.rel(ch.dir)}")
    new = args.cycle or f"cycle-{int(time.time())}"
    if new in ch.cycles():
        raise Refusal("cycle_exists", f"{new} was started before")
    entry = append_event(ch, "cycle-started", new, prior_handshake=ch.rel(prior) if prior else None)
    # An ask settled while no cycle was open waited in the inbox; it moves to this cycle's asks/ now
    # (asks § An ask settled before any cycle waits in the inbox for the first). The one file move the
    # state layer makes, done by the ask tool's own mover.
    import asks as ask_tool  # noqa: E402  imported here: asks.py imports this module
    return {**entry, "asks_moved": ask_tool.move_settled_into(ch, new)}


def verb_cycle_abandon(ch, args):
    cycle, _ = _require_open_cycle(ch)
    return append_event(ch, "cycle-abandoned", cycle, why=_cap(args.why, "--why"))


def verb_assert(ch, args):
    cycle, phase = _require_open_cycle(ch)
    owner = next((p for p, cs in ASSERTED.items() if args.check in cs), None)
    if owner is None:
        computed = {c["check"] for p in PHASES for c in evaluate_gate(ch, cycle, p)["checks"]}
        if args.check in computed:
            raise Refusal("computed_check", f"{args.check} is computed; it cannot be asserted")
        raise Refusal("unknown_check", f"{args.check} is no gate's check; asserted checks: "
                                       + ", ".join(c for cs in ASSERTED.values() for c in cs))
    if owner != phase:
        raise Refusal("wrong_phase", f"{args.check} is {owner}'s; {cycle} is in {phase}")
    return append_event(ch, "asserted", cycle, phase=owner, check=args.check, by=_by(args.by, required=True))


def verb_route(ch, args):
    if args.finding not in ch.findings():
        raise Refusal("no_finding", f"no finding file for {args.finding} under findings/ or cycles/*/findings/")
    if not (args.decoration or args.resolution):
        raise Refusal("bad_entry", "route needs --decoration, --resolution or both")
    if not args.decoration and not ch.routing().get(args.finding, {}).get("decoration"):
        raise Refusal("no_decoration", f"{args.finding} has not been routed: its first route names "
                                       "--decoration blocking or hardening (templates/architect-finding.md "
                                       "§ Routing); later routes may give --resolution alone")
    r = args.resolution
    if r and r not in RESOLUTIONS and not r.startswith(RESOLUTION_PREFIXES):
        raise Refusal("bad_resolution", f"{r!r}: one of {', '.join(RESOLUTIONS)}, or candidate-task-<name>, "
                                        "followup-task-<name>")
    return append_event(ch, "finding-routed", ch.open_cycle()[0], finding=args.finding,
                        decoration=args.decoration, resolution=r)


def verb_blocker(ch, args):
    ch.task(args.task)
    return append_event(ch, "blocker-note", ch.open_cycle()[0], task=args.task, note=_cap(args.note, "the note"))


def verb_note(ch, args):
    return append_event(ch, "note", ch.open_cycle()[0], note_kind=args.kind, text=_cap(args.text),
                        ref=args.ref, by=_by(args.by, required=True), path=args.path)


def verb_fix_link(ch, args):
    ch.task(args.task)
    if not any(sha.startswith(args.commit) for sha, _, _ in ch.first_parent()):
        raise Refusal("no_commit", f"{args.commit} is not on {ch.branch}'s first parent since its base")
    return append_event(ch, "inline-fix-link", ch.open_cycle()[0], commit=args.commit, task=args.task,
                        review=args.review)


def verb_send_back(ch, args):
    """record § A send-back's entry names a goal the intent holds: the task, the review file of the open cycle and
    its finding's number, and words of a goal of the intent the defect breaks. One entry for each finding sent back."""
    ch.task(args.task)
    cycle = ch.open_cycle()[0]
    m = re.fullmatch(r"(?:.*/)?([^/#]+\.md)#(\d+)", args.review.strip())
    if not m:
        raise Refusal("bad_entry", f"--review is `<the review file's name>#<the finding's number>`, as "
                                   f"`{args.task}.md#1`: {args.review!r}")
    name, n = m.group(1), m.group(2)
    path = os.path.join(ch.cycle_dir(cycle), "reviews", name) if cycle else None
    if not path or not os.path.exists(path):
        raise Refusal("no_review", f"no review file {name} under cycles/{cycle}/reviews/")
    if not re.search(rf"^### Finding {n}\b", open(path, encoding="utf-8").read(), re.M):
        raise Refusal("no_finding", f"{name} has no `### Finding {n}`")
    if not goal_held(ch, args.goal):
        raise Refusal("no_goal", f"no goal of the intent holds the words {args.goal!r}: give words of a goal as the "
                                 "intent writes them. A defect that no goal's words cover is off the main path: it "
                                 "is an entry on the hardening list, not a send-back (templates/architect-finding.md "
                                 "§ Routing)")
    entry = append_event(ch, "sent-back", cycle, task=args.task, review=name, finding=int(n), goal=_cap(args.goal, "the goal's words"))
    # The answer repeats the routing question where the choice is made: a prompt-level probe (2026-12-04) routed
    # one real finding to the hardening list 40 times of 40, and the cycle it came from had sent it back.
    return dict(entry, rule="A send-back is for a defect that breaks this goal on the inputs and errors the goals name. "
                            "A defect that needs a circumstance the goals do not mention is an entry on the hardening "
                            "list (templates/architect-finding.md § Routing): if this is one, take the entry back with "
                            f"`state.py correct {entry['seq']} --why ...` and list the finding there.")


def verb_correct(ch, args):
    _require_log(ch)
    target = next((e for e in ch.raw_events() if e["seq"] == args.seq), None)
    if target is None:
        raise Refusal("no_entry", f"no entry {args.seq} in {ch.rel(ch.log_path)}")
    if target["kind"] == "correction":
        raise Refusal("bad_entry", "a correction is not corrected; record the fact again")
    return append_event(ch, "correction", target.get("cycle"), corrects=args.seq, why=_cap(args.why, "--why"))


def verb_log(ch, args):
    evs = ch.events(args.kind)
    if args.cycle:
        evs = [e for e in evs if e["cycle"] == args.cycle]
    return {"entries": evs}


def touched_asks(ch, cycle):
    """Ask ids whose file the home's git touched since the cycle's start, or that are changed and
    not yet committed: when an ask is answered or applied it is committed then (templates/ask.md
    § Commit rule), so git dates the resolution, wherever the file now sits."""
    started = next((e for e in ch.events("cycle-started") if e["cycle"] == cycle), None)
    if started is None:
        raise Refusal("no_cycle", f"{cycle} was never started (no cycle-started entry)")
    rel = ch.rel(ch.dir)
    paths = (git(ch.home, "log", f"--since={started['at']}", "--format=", "--name-only", "--", rel) or "").split()
    paths += [l[3:].split(" -> ")[-1] for l in (git(ch.home, "status", "--porcelain", "-uall", "--", rel) or "").splitlines()]
    return {os.path.basename(p)[:-4] for p in paths
            if p.endswith(".org") and ("/inbox/" in p or "/asks/" in p)}


def verb_asks(ch, args):
    if args.cycle:
        touched = touched_asks(ch, args.cycle)
        asks = ch.asks("all")
        # An answered or deferred file still in the inbox waits on someone, so it is carried every cycle.
        inbox = {a.id for a in ch.asks() if a.status in ("answered", "deferred")}
        return {"cycle": args.cycle,
                "open": [a.record(ch.home) for a in asks if a.status == "open"],
                "resolved": [a.record(ch.home) for a in asks if a.status != "open"
                             and (a.id in touched or a.id in inbox)]}
    return {"asks": [a.record(ch.home) for a in ch.asks("all" if args.all else "inbox")]}


def verb_patterns(ch, args):
    """integrate § One journal line counts the cycle's patterns: the counts and the line, from patterns.json."""
    cycle = args.cycle or ch.open_cycle()[0]
    if not cycle:
        raise Refusal("no_cycle", "no cycle is open: name one with --cycle")
    path = os.path.join(ch.cycle_dir(cycle), "patterns.json")
    entries, problems = read_patterns(path)
    if problems:
        raise Refusal("bad_patterns", f"{ch.rel(path)}: " + "; ".join(problems))
    c = pattern_counts(entries)
    return {"ok": True, "cycle": cycle, "path": ch.rel(path), "counts": c, "line": patterns_line(cycle, c)}


def _git_has_remerge_diff(repo):
    m = re.search(r"(\d+)\.(\d+)", git(repo, "version") or "")
    return bool(m) and (int(m[1]), int(m[2])) >= (2, 36)


def _hand_resolved(repo, sha):
    """The files a merge commit holds otherwise than git's own merge of its parents would
    (`git show --remerge-diff`): a conflict resolved in it, or any change made in the merge."""
    out = git(repo, "show", "--remerge-diff", "--format=", "--name-only", sha)
    if out is None:
        raise Refusal("branch_unreadable", f"git show --remerge-diff {sha[:12]} failed in {repo}")
    return sorted(set(out.split()))


def _other_tasks(repo, merge_base, side, files):
    """The tasks merged on `side`'s first-parent line since `merge_base` that touched `files`."""
    out = git(repo, "log", "--first-parent", "--format=%s", f"{merge_base}..{side}", "--", *files) or ""
    return sorted({m["name"] for s in out.splitlines() if (m := MERGE_RE.match(s))})


def cycle_conflicts(ch, cycle):
    """integrate § 1: every conflict of the cycle's merges, read from git. A `Merge task` commit of
    the cycle that differs from git's own merge of its parents was resolved by hand (`in-merge`); a
    merge of the integration branch into the task's branch that differs was resolved in the rework
    (`in-rework`); a task the cycle sent back (a `merge-conflict` blocker note) that neither shows
    is `sent-back`, its resolution not in git (not merged yet, or rebased)."""
    if not any(e["cycle"] == cycle for e in ch.events("cycle-started")):
        raise Refusal("no_cycle", f"{cycle} was never started (no cycle-started entry)")
    if not ch.worktree:
        return []
    repo = ch.worktree
    if not _git_has_remerge_diff(repo):
        raise Refusal("git_too_old", "listing conflicts needs git 2.36 or later (git show --remerge-diff)")
    # The cycle's tasks are those it briefed an Implementor for, a rework's brief included.
    briefs = glob.glob(os.path.join(ch.cycle_dir(cycle), "briefs", "*.md"))
    tasks = {re.sub(rf"{REWORK_SUFFIX}$", "", os.path.basename(p)[:-3]) for p in briefs}
    tasks -= {n for n in tasks if NON_TASK_BRIEFS.match(n)}
    found, seen = [], set()
    for sha, n, subject in ch.first_parent():
        m = MERGE_RE.match(subject)
        if n < 2 or not m or m["name"] not in tasks:
            continue
        task = m["name"]
        ours, theirs = git(repo, "rev-list", "--parents", "-n", "1", sha).split()[1:3]
        files = _hand_resolved(repo, sha)
        if files:
            mb = git(repo, "merge-base", ours, theirs).strip()
            found.append({"task": task, "how": "in-merge", "commit": sha, "files": files,
                          "other_tasks": _other_tasks(repo, mb, ours, files)})
            seen.add(task)
        for r in (git(repo, "rev-list", "--merges", "--reverse", f"{ours}..{theirs}") or "").split():
            files = _hand_resolved(repo, r)
            if not files:
                continue
            rp = git(repo, "rev-list", "--parents", "-n", "1", r).split()[1:]
            integ = next((p for p in rp if git(repo, "merge-base", "--is-ancestor", p, ours) is not None), rp[-1])
            mb = git(repo, "merge-base", *rp[:2]).strip()
            found.append({"task": task, "how": "in-rework", "commit": r, "files": files,
                          "other_tasks": _other_tasks(repo, mb, integ, files)})
            seen.add(task)
    for e in ch.events("blocker-note"):
        if e["cycle"] == cycle and "merge-conflict" in e["note"] and e["task"] not in seen:
            seen.add(e["task"])
            found.append({"task": e["task"], "how": "sent-back", "commit": None, "files": [], "other_tasks": []})
    for f in found:
        if f["commit"]:
            f["see"] = f"git -C {ch.worktree} show --remerge-diff {f['commit'][:12]}"
    return found


def verb_conflicts(ch, args):
    cycle = args.cycle or ch.open_cycle()[0]
    if not cycle:
        raise Refusal("no_cycle", "no cycle is open: name one with --cycle")
    return {"cycle": cycle, "conflicts": cycle_conflicts(ch, cycle)}


# ---------------------------------------------------------------- CLI

def build_parser():
    p = argparse.ArgumentParser(prog="state.py", description=__doc__.split("\n\n")[0])
    p.add_argument("--home", help="the home (default: walk up from cwd for .claude/orchestrator/config.yaml)")
    p.add_argument("--change", help="the change (default: $ORCH_CHANGE, the worktree holding cwd, the only one)")
    sub = p.add_subparsers(dest="verb", required=True)

    sub.add_parser("status", help="the stage, the next step, the open cycle's gate and the asks that block it")
    s = sub.add_parser("gate", help="the open cycle's gate, re-evaluated (exit 1 when it does not pass)")
    s.add_argument("phase", nargs="?", choices=PHASES, help="default: the open cycle's phase")
    sub.add_parser("conventions", help="every break of the record's forms, with the form expected")
    s = sub.add_parser("check", help="check done|start|new <task>: refuses what would make the record false")
    s.add_argument("what", choices=["done", "start", "new"])
    s.add_argument("task")

    c = sub.add_parser("cycle", help="cycle start | abandon").add_subparsers(dest="sub", required=True)
    s = c.add_parser("start", help="start a cycle in plan; refuses while one is open or on a bad prior handshake")
    s.add_argument("--cycle", help="the id (default cycle-<epoch>)")
    s = c.add_parser("abandon", help="end the open cycle without closing it")
    s.add_argument("--why", required=True)

    s = sub.add_parser("assert", help="assert an asserted check of the open phase")
    s.add_argument("check")
    s.add_argument("--by", required=True, help="the role asserting it")
    s = sub.add_parser("route", help="a finding's decoration and resolution")
    s.add_argument("finding")
    s.add_argument("--decoration", choices=DECORATIONS)
    s.add_argument("--resolution")
    s = sub.add_parser("blocker", help="a task's blocker note: an ask id, a finding id or free text")
    s.add_argument("task")
    s.add_argument("note")
    s = sub.add_parser("note", help="one journal line (<= 280 chars); the long form in a file via --path")
    s.add_argument("kind", choices=NOTE_KINDS)
    s.add_argument("text")
    s.add_argument("--ref")
    s.add_argument("--by", help="who wrote it: one of the roles (the phase agent is orchestrator)")
    s.add_argument("--path")
    s = sub.add_parser("fix-link", help="link an inline-fix commit to its review when the subject does not")
    s.add_argument("commit")
    s.add_argument("--task", required=True)
    s.add_argument("--review", required=True, help="the review finding's number")
    s = sub.add_parser("send-back", help="a review finding sent back to its task's Implementor, with the goal it breaks")
    s.add_argument("task")
    s.add_argument("--review", required=True, help="<the review file's name>#<the finding's number>")
    s.add_argument("--goal", required=True, help="words of a goal of the intent that the defect breaks")
    s = sub.add_parser("correct", help="a correction naming an entry of the log")
    s.add_argument("seq", type=int)
    s.add_argument("--why", required=True)

    s = sub.add_parser("log", help="the event log with corrections applied")
    s.add_argument("--cycle")
    s.add_argument("--kind", choices=sorted(EVENT_FIELDS))
    s = sub.add_parser("asks", help="the inbox's ask files (--all: and every cycle's asks/; --cycle: the "
                                    "open ones and those resolved since that cycle started)")
    s.add_argument("--all", action="store_true")
    s.add_argument("--cycle", help="a cycle id: its handshake's open and resolved asks")
    s = sub.add_parser("patterns", help="the cycle review's patterns.json counted by what each asks for, and the "
                                        "line integrate journals (read-only)")
    s.add_argument("--cycle", help="the cycle (default: the open cycle)")
    s = sub.add_parser("conflicts", help="every conflict of the cycle's merges, read from git: resolved in the "
                                         "merge, in a rework, or sent back (read-only)")
    s.add_argument("--cycle", help="the cycle (default: the open cycle)")
    return p


VERBS = {
    "status": verb_status, "gate": verb_gate, "conventions": verb_conventions, "check": verb_check,
    ("cycle", "start"): verb_cycle_start, ("cycle", "abandon"): verb_cycle_abandon, "assert": verb_assert,
    "route": verb_route, "blocker": verb_blocker, "note": verb_note, "fix-link": verb_fix_link,
    "send-back": verb_send_back,
    "correct": verb_correct, "log": verb_log, "asks": verb_asks, "patterns": verb_patterns,
    "conflicts": verb_conflicts,
}


def main(argv=None):
    args = build_parser().parse_args(argv)
    fn = VERBS.get((args.verb, getattr(args, "sub", None))) or VERBS[args.verb]
    try:
        home = find_home(args.home)
        ch = Change(home, resolve_change(home, args.change))
        result = fn(ch, args)
    except Refusal as r:
        print(json.dumps({"ok": False, "error": r.slug, "message": r.message, **r.extra}), file=sys.stderr)
        return 1
    code = 0
    if isinstance(result, tuple):
        result, code = result
    print(json.dumps(result, ensure_ascii=False, indent=1))
    return code


if __name__ == "__main__":
    sys.exit(main())
