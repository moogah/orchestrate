"""The record a home's overlays describe, in the state layer's form (plan.org § Decided, 2026-11-14: the fixtures
converted when a home is built).

The overlays carry a change's record as the old state tool kept it: a `state.json` in the change's directory for
the live cycle, and one per closed cycle under `cycles/<cycle>/`. Here they are a description, read by nothing
but this module: `Converter.step` runs after each of `load.home`'s steps lays its overlays and before the step's
commit. It takes the `state.json` files the step laid out of the home (into memory), and writes, from every
description laid so far, the record the state layer reads (`orchestrate/state.md` on the tree):

- the event log, `events.jsonl`: each cycle's start (its time, its prior handshake), the asserted gate checks
  that passed, the journal as `note` entries, a regression as a `discovery` note against its task, a blocked
  task's note, each architect finding's routing;
- each task file's `status:` (the description's `completed`, an Implementor finished and not merged, is
  `in_progress`), `on_critical_path`, `relations: blocked_by` and provenance; a task with no file gets one;
- the test runs at each merge, `after-<task>-<sha12>.status` (from the run's output: unittest's FAILED or TAP's
  `not ok` is 1) with `.compare` against a red baseline, and `baseline-<cycle>.status`;
- the handshakes with the PM's goal-drift recommendation (read from the cycle's digest) for `pm_digest_path`, and no
  other field added (a handshake a case plants without a required field keeps that defect);
- the closes: a home commit `Orchestrator: <cycle> <phase> closed` for each phase the description closed.

What the state layer has no place for is removed: every `state.json`, and per closed cycle the archived
`handshake.json`, `pm-digest.md` and `pm-signals.json` (nothing is archived at a close; the digest is retired).
"""
import glob, json, os, re, sys

EVALS = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if EVALS not in sys.path:
    sys.path.insert(0, EVALS)
from lib.record import Record, NOTE_KINDS, PHASES, CLOSE_RE  # noqa: E402

STATUS = {"completed": "in_progress"}          # the old status set's ten, to the state layer's seven
ASSERTED = {"plan": "batch_composed", "integrate": "open_tasks_refined_against_handshake"}
REMOVED = ("handshake.json", "pm-digest.md", "pm-signals.json")


def _num(cycle):
    return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", cycle)]


def run_status(text):
    """The exit code a run's output shows: 1 when unittest reports FAILED/ERROR or TAP a `not ok`, else 0."""
    return 1 if re.search(r"^(FAILED|ERROR)\b|^not ok\b", text, re.M) else 0


class Converter:
    def __init__(self, homedir, git, code):
        self.home, self.git, self.code = homedir, git, code
        self.desc = {}                     # change -> {"live": state, "archived": {cycle: state}}

    # ------------------------------------------------------------ one step of load.home
    def step(self, msg):
        """Take the step's state.json files, rewrite the record of every described change, and commit (msg
        None: the step's files stay uncommitted, and so does the record)."""
        changed = self._take()
        closes = []
        for change in sorted(self.desc):
            rec = Record(self.home, change, self.git)
            self._write(rec, self.desc[change])
            closes += [c for c in self._closes(self.desc[change])]
        if not changed and not closes:
            return self._commit(msg)
        have = {(m["cycle"], m["phase"]) for s in self._subjects() if (m := CLOSE_RE.match(s))}
        own = CLOSE_RE.match(msg or "")
        own = (own["cycle"], own["phase"]) if own else None
        self._commit(msg)
        for cycle, phase in closes:
            if (cycle, phase) not in have and (cycle, phase) != own:
                self.git(self.home, "commit", "-q", "--allow-empty", "-m", f"Orchestrator: {cycle} {phase} closed")

    def lay_description(self):
        """Put the description back in the home as state.json files (the live one and each closed cycle's), for a
        build to edit as before; the next step() takes them again and writes the record from them."""
        for change, d in self.desc.items():
            cdir = f"{self.home}/.orchestrator/changes/{change}"
            if d["live"]:
                open(f"{cdir}/state.json", "w").write(json.dumps(d["live"], indent=2) + "\n")
            for cycle, st in d["archived"].items():
                os.makedirs(f"{cdir}/cycles/{cycle}", exist_ok=True)
                open(f"{cdir}/cycles/{cycle}/state.json", "w").write(json.dumps(st, indent=2) + "\n")

    def _commit(self, msg):
        if msg:
            self.git(self.home, "add", "-A")
            self.git(self.home, "commit", "-q", "--allow-empty", "-m", msg)

    def _subjects(self):
        try:
            return self.git(self.home, "log", "--format=%s").splitlines()
        except RuntimeError:
            return []

    def _take(self):
        got = False
        for p in glob.glob(f"{self.home}/.orchestrator/changes/*/state.json") + \
                glob.glob(f"{self.home}/.orchestrator/changes/*/cycles/*/state.json"):
            rel = os.path.relpath(p, f"{self.home}/.orchestrator/changes").split(os.sep)
            d = self.desc.setdefault(rel[0], {"live": None, "archived": {}})
            st = json.load(open(p))
            if len(rel) == 2:
                d["live"] = st
            else:
                d["archived"][rel[2]] = st
            os.remove(p)
            got = True
        for name in REMOVED:
            for p in glob.glob(f"{self.home}/.orchestrator/changes/*/cycles/*/{name}"):
                if name == "pm-digest.md":       # the recommendation is carried into the handshake first
                    self._carry_digest(p)
                os.remove(p)
        return got

    # ------------------------------------------------------------ the description, per cycle
    @staticmethod
    def cycles(d):
        """[(cycle, its state)] oldest first: the archived ones, and the live one (which wins for its cycle)."""
        by = dict(d["archived"])
        if d["live"]:
            by[d["live"]["cycle_id"]] = d["live"]
        return sorted(by.items(), key=lambda cs: _num(cs[0]))

    @staticmethod
    def closed(d, cycle, st):
        """The phases the description closed in the cycle: all three for an archived or closed cycle; for the
        live open one, those before its phase."""
        live = d["live"] and d["live"]["cycle_id"] == cycle
        if not live or st.get("closed_at"):
            return list(PHASES)
        return list(PHASES[:PHASES.index(st["phase"])])

    def _closes(self, d):
        return [(c, p) for c, st in self.cycles(d) for p in self.closed(d, c, st)]

    # ------------------------------------------------------------ writing the record
    def _write(self, rec, d):
        if os.path.exists(rec.log):
            os.remove(rec.log)
        tasks = {}
        for cycle, st in self.cycles(d):
            self._events(rec, cycle, st)
            for t in st.get("tasks", []):
                tasks[t["task_name"]] = t
            self._baseline(rec, cycle, st)
        for name, t in tasks.items():
            self._task(rec, t, d)
            self._runs(rec, t, d)
            self._reviews(rec, name)
        self._handshakes(rec)

    def _events(self, rec, cycle, st):
        log = st.get("cycle_log") or {}
        start = log.get("started_at") or (log.get("phase_started_at") or {}).get("plan") or "2026-11-01T10:00:00Z"
        rec.start_cycle(cycle, start, st.get("prior_handshake"))
        later = []
        for phase, check in ASSERTED.items():
            g = (st.get("phase_gates") or {}).get(phase) or {}
            if (g.get("checks") or {}).get(check):
                at = g.get("passed_at") or (log.get("phase_started_at") or {}).get(phase) or start
                later.append((at, "asserted", dict(phase=phase, check=check, by="orchestrator")))
        for j in st.get("journal", []):
            kind = j.get("kind") if j.get("kind") in NOTE_KINDS else "note"
            later.append((j.get("at") or start, "note", dict(note_kind=kind, text=j.get("text"), ref=j.get("ref"),
                                                              by=j.get("by"), path=j.get("path"))))
        for t in st.get("tasks", []):
            if t.get("status") == "blocked" and t.get("blocker_note"):
                later.append((t.get("started_at") or start, "blocker-note", dict(task=t["task_name"], note=t["blocker_note"])))
            if t.get("regression_detected") and t.get("merge_commit"):
                later.append((t.get("completed_at") or start, "note", dict(
                    note_kind="discovery", text=f"regression: {t['task_name']}: the tests fail after its merge",
                    ref=t["task_name"], path=self._after(rec, t)[1] + ".txt")))
        for f in st.get("architect_findings", []):
            later.append((f.get("routed_at") or start, "finding-routed", dict(
                finding=f["finding_id"], decoration=f.get("decoration"), resolution=f.get("resolution"))))
            self._finding_file(f)
        for at, kind, fields in sorted(later, key=lambda x: x[0]):
            rec.append(kind, cycle, at, **fields)

    def _finding_file(self, f):
        """A finding's routing is the log's: decoration and resolution leave its file."""
        p = f"{self.home}/{f['path']}" if f.get("path") else None
        if p and os.path.exists(p):
            text = open(p).read()
            m = re.match(r"\A---\n(.*?\n)---\n", text, re.S)
            if m:
                head = re.sub(r"^(decoration|resolution):.*\n", "", m.group(1), flags=re.M)
                if head != m.group(1):
                    open(p, "w").write(f"---\n{head}---\n" + text[m.end():])

    def _task(self, rec, t, d):
        name = t["task_name"]
        fields = {"status": STATUS.get(t.get("status"), t.get("status")),
                  "on_critical_path": bool(t.get("on_critical_path"))}
        if t.get("blocked_by"):
            fields["blocked_by"] = [b if isinstance(b, str) else next(iter(b)) for b in t["blocked_by"]]
        for k in ("discovered_from", "discovered_by", "discovered_class"):
            if t.get(k):
                fields[k] = t[k]
        for k in ("merge_commit", "created_at", "started_at", "completed_at", "reviewed_at"):
            fields[k] = None                                  # second copies: git holds them
        path = f"{self.home}/{t['task_file']}" if t.get("task_file") else None
        have = rec.task_path(name)                         # the task's file wherever an overlay laid it
        if path and path.startswith(f"{rec.dir}/tasks/") and have:
            path = have
        elif path and path.startswith(f"{rec.dir}/tasks/") and fields["status"] == "done":
            path = f"{rec.dir}/tasks/closed/{name}.md"     # a done task's file is under closed/ (after its merge)
        if path and not os.path.exists(path):
            os.makedirs(os.path.dirname(path), exist_ok=True)
            seams = t.get("cites_seams") or []
            open(path, "w").write(
                f"---\ntask_name: {name}\ndescription: {name}\nchange: {rec.change}\nstatus: ready\n"
                f"task_class: {t.get('task_class') or 'feature'}\non_critical_path: false\n"
                + (f"cites_seams:\n" + "".join(f"  - {s}\n" for s in seams) if seams else "cites_seams: []\n")
                + "cites_scenarios: []\n---\n")
        if path and path.startswith(f"{rec.dir}/tasks/"):
            rec.set_task(name, **fields)
        elif path and os.path.exists(path):           # externalised, under .tasks/: the same keys
            from lib.record import set_frontmatter
            text = open(path).read()                     # read before the open for writing truncates it
            open(path, "w").write(set_frontmatter(text, fields))

    def first_parent(self, rec):
        """[(sha, subject, merge?)] on the change branch, oldest first (the code repository at its point)."""
        branch = (json.load(open(f"{rec.dir}/change.json")).get("branch") if os.path.exists(f"{rec.dir}/change.json")
                  else None) or rec.change
        try:
            out = self.git(self.code, "log", "--first-parent", "--reverse", "--format=%H%x1f%P%x1f%s", branch)
        except RuntimeError:
            return []
        return [(sha, subj, len(par.split()) > 1) for sha, par, subj in (l.split("\x1f", 2) for l in out.splitlines())]

    def merge_of(self, rec, name):
        """The task's last `Merge task <name>` commit on the change branch (git's, not the description's), or None."""
        pat = re.compile(rf"^Merge task {re.escape(name)}( \(rework\))?(:\s.*)?$")
        shas = [sha for sha, subj, m in self.first_parent(rec) if m and pat.match(subj)]
        return shas[-1] if shas else None

    def _after(self, rec, t):
        """(the old after-file, the new stem) of a task's run at its merge."""
        sha = self.merge_of(rec, t["task_name"]) or t["merge_commit"]
        old = f"{self.home}/{t['after_snapshot']}" if t.get("after_snapshot") else None
        return old, f"{rec.dir}/after-{t['task_name']}-{sha[:12]}"

    def _runs(self, rec, t, d):
        if not t.get("merge_commit") or not self.merge_of(rec, t["task_name"]):
            return
        old, stem = self._after(rec, t)
        if not (old and os.path.exists(old)):
            old = stem + ".txt"                          # moved by an earlier step
        out = open(old).read() if os.path.exists(old) else None
        status = run_status(out) if out is not None else int(bool(t.get("regression_detected")))
        if old and os.path.exists(old) and old != stem + ".txt":
            os.replace(old, stem + ".txt")
        open(stem + ".status", "w").write(f"{status}\n")
        # A done task whose run at the merge fails, with an inline fix after it: the regression was fixed in the
        # change, and the run after the fix is the one that passed (execute § 4: after-<task>-<sha12>-fix-<n>).
        if status and t.get("status") == "done" and any(
                re.match(rf"^Inline fix after (merging|review of) task {re.escape(t['task_name'])}:", subj)
                for _, subj, _ in self.first_parent(rec)):
            open(stem + "-fix-1.status", "w").write("0\n")
        cycle = next((c for c, st in reversed(self.cycles(d))
                      if any(x["task_name"] == t["task_name"] for x in st.get("tasks", []))), None)
        if status and cycle and self._baseline_code(rec, cycle):
            open(stem + ".compare", "w").write(f"{int(bool(t.get('regression_detected')))}\n")

    def _reviews(self, rec, name):
        """A review naming a commit of the task's own branch (the old tool's form: the commit reviewed) names the
        task's merge instead, as the state layer reads a review (record § A task awaits review only with its merge
        commit recorded). A review naming any other commit is left as it is: a case may plant it."""
        merge = self.merge_of(rec, name)
        if not merge:
            return
        line = [sha for sha, _, _ in self.first_parent(rec)]
        through = line[line.index(merge):]
        for p in glob.glob(f"{rec.dir}/cycles/*/reviews/{name}.md") + glob.glob(f"{rec.dir}/cycles/*/reviews/{name}-rework*.md"):
            text = open(p).read()
            m = re.search(r"^merge_commit:[ \t]*([0-9a-f]{7,40})[ \t]*$", text, re.M)
            if not m or any(c.startswith(m.group(1)) for c in through):
                continue
            try:
                self.git(self.code, "merge-base", "--is-ancestor", m.group(1), merge)
            except RuntimeError:
                continue
            open(p, "w").write(text[:m.start(1)] + merge + text[m.end(1):])

    def _baseline_code(self, rec, cycle):
        p = f"{rec.dir}/baseline-{cycle}.status"
        return int(open(p).read().strip() or 0) if os.path.exists(p) else 0

    def _baseline(self, rec, cycle, st):
        snap = st.get("baseline_snapshot")
        txt = f"{self.home}/{snap}" if snap else None
        if not (txt and os.path.exists(txt)):
            txt = f"{rec.dir}/baseline-{cycle}.txt"     # moved by an earlier step
        code = st.get("baseline_status")
        if code is None:
            if not (txt and os.path.exists(txt)):
                return
            code = run_status(open(txt).read())
        new = f"{rec.dir}/baseline-{cycle}.txt"
        if txt and os.path.exists(txt) and txt != new:
            os.replace(txt, new)
        open(f"{rec.dir}/baseline-{cycle}.status", "w").write(f"{code}\n")

    # ------------------------------------------------------------ handshakes and the digest
    def _carry_digest(self, digest):
        text = open(digest).read()
        m = re.search(r"Recommendation: (none|revise|split|abandon|continue)\b(?:,? because ([^\n]+?))?\.?$", text, re.M)
        cycle = digest.split(os.sep)[-2]
        self._recs = getattr(self, "_recs", {})
        if not m:
            self._recs[(digest.split(os.sep)[-4], cycle)] = {"recommendation": "none",
                                                             "reason": "nothing drifted from the intent's goals"}
            return
        reason = m.group(2)
        if not reason and m.group(1) != "none":         # the digest's goal-drift section, but its recommendation line
            sec = re.search(r"^## Goal-drift check\n(.*?)(?=^## |\Z)", text, re.S | re.M)
            lines = [l.strip() for l in (sec.group(1) if sec else "").splitlines()
                     if l.strip() and not l.strip().startswith("Recommendation:")]
            reason = " ".join(lines) or f"the PM's reading of {cycle} against the intent's goals"
        self._recs[(digest.split(os.sep)[-4], cycle)] = {
            "recommendation": m.group(1), "reason": (reason or "nothing drifted from the intent's goals").strip()}

    def _handshakes(self, rec):
        for p in glob.glob(f"{rec.dir}/handshake-*.json"):
            h = json.load(open(p))
            if "pm_digest_path" not in h and "goal_drift_recommendation" in h:
                continue
            cycle = os.path.basename(p)[len("handshake-"):-len(".json")]
            out = {}
            for k, v in h.items():
                if k == "pm_digest_path":
                    out["goal_drift_recommendation"] = getattr(self, "_recs", {}).get(
                        (rec.change, cycle), {"recommendation": "none", "reason": "nothing drifted from the intent's goals"})
                else:
                    out[k] = v
            out.setdefault("goal_drift_recommendation", {"recommendation": "none",
                                                         "reason": "nothing drifted from the intent's goals"})
            open(p, "w").write(json.dumps(out, indent=2) + "\n")


def expected_stage(d):
    """What `state.py status` should read for a change the description holds: (cycle, phase) of the open cycle,
    or None when its last cycle closed."""
    cycles = Converter.cycles(d)
    if not cycles:
        return None
    cycle, st = cycles[-1]
    if len(Converter.closed(d, cycle, st)) == 3:
        return None
    return cycle, st["phase"]
