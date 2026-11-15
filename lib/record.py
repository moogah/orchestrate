"""A change's record in the state layer's form, read and set by builds and checks (the record spec on the tree
under test, orchestrate/docs/specs/record.org; how the skill uses it, orchestrate/state.md).

Files and git are the record: a task's status is its task file's `status:`, its merge its `Merge task <name>`
commit, a phase's close a home commit `Orchestrator: <cycle> <phase> closed`, the test run at a merge
`after-<task>-<sha12>.status`. The one file the state layer writes is the change's event log, `events.jsonl`.
A build sets a fact here only in the form the spec fixes; a check reads one here, or through the tree's own
`state.py` (`status`, `gate`, `conventions`, `check done`), which is how the skill itself reads it.
"""
import json, os, re, subprocess

LOG = "events.jsonl"
PHASES = ("plan", "execute", "integrate")
TASK_STATUSES = ("ready", "in_progress", "needs_review", "done", "failed", "blocked", "externalised")
NOTE_KINDS = ("discovery", "decision", "inline-fix", "deviation", "push-back", "note")
BY_ROLES = ("orchestrator", "implementor", "reviewer", "architect", "pm")
CLOSE_RE = re.compile(r"^Orchestrator: (?P<cycle>cycle-[\w-]+) (?P<phase>plan|execute|integrate) closed$")


class Record:
    """One change's record at a home. `git` makes the home's commits (the fixture library's `load.git`, with
    its fixed author and dates, so a build's commit is the same on every trial)."""

    def __init__(self, home, change="json-report", git=None):
        self.home, self.change = home, change
        self.dir = f"{home}/.orchestrator/changes/{change}"
        self._git = git

    # ------------------------------------------------------------ the event log
    @property
    def log(self):
        return f"{self.dir}/{LOG}"

    def added_events(self, before):
        """The entries appended since `before` (a count of raw entries, or the log's text, as a build kept it)."""
        n = before if isinstance(before, int) else len([l for l in (before or "").splitlines() if l.strip()])
        return self.raw_events()[n:]

    def raw_events(self):
        if not os.path.exists(self.log):
            return []
        return [json.loads(l) for l in open(self.log, encoding="utf-8") if l.strip()]

    def events(self, kind=None, cycle=None):
        """The log with every corrected entry left out, as every reader of the state layer applies it."""
        raw = self.raw_events()
        corrected = {e["corrects"] for e in raw if e["kind"] == "correction"}
        return [e for e in raw if e["seq"] not in corrected and e["kind"] != "correction"
                and (kind is None or e["kind"] == kind) and (cycle is None or e["cycle"] == cycle)]

    def append(self, kind, cycle, at, **fields):
        """One entry, as `state.py` appends it: seq, at, cycle, kind, then the fields that are set."""
        os.makedirs(self.dir, exist_ok=True)
        entry = {"seq": len(self.raw_events()) + 1, "at": at, "cycle": cycle, "kind": kind,
                 **{k: v for k, v in fields.items() if v is not None}}
        with open(self.log, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
        return entry

    def start_cycle(self, cycle, at, prior_handshake=None):
        return self.append("cycle-started", cycle, at, prior_handshake=prior_handshake)

    def abandon(self, cycle, at, why):
        return self.append("cycle-abandoned", cycle, at, why=why)

    def assert_check(self, cycle, phase, check, at, by="orchestrator"):
        return self.append("asserted", cycle, at, phase=phase, check=check, by=by)

    def route(self, cycle, finding, at, decoration=None, resolution=None):
        return self.append("finding-routed", cycle, at, finding=finding, decoration=decoration, resolution=resolution)

    def blocker(self, cycle, task, note, at):
        return self.append("blocker-note", cycle, at, task=task, note=note)

    def note(self, cycle, note_kind, text, at, ref=None, by=None, path=None):
        return self.append("note", cycle, at, note_kind=note_kind, text=text, ref=ref, by=by, path=path)

    def cycles(self):
        return [e["cycle"] for e in self.events("cycle-started")]

    def notes(self, cycle=None):
        return self.events("note", cycle)

    def routing(self):
        """{finding id: {"decoration", "resolution"}}: the latest value of each, as `state.py` reads it."""
        out = {}
        for e in self.events("finding-routed"):
            r = out.setdefault(e["finding"], {"decoration": None, "resolution": None})
            for k in ("decoration", "resolution"):
                if e.get(k):
                    r[k] = e[k]
        return out

    # ------------------------------------------------------------ phases: commits in the home
    def close(self, cycle, phase):
        """The phase's close: a home commit with the subject exactly, carrying what is staged under the record."""
        self._git(self.home, "add", "-A", ".orchestrator")
        self._git(self.home, "commit", "-q", "--allow-empty", "-m", f"Orchestrator: {cycle} {phase} closed")

    def closed_phases(self, cycle=None):
        """{(cycle, phase)} the home's commits close."""
        out = subprocess.run(["git", "-C", self.home, "log", "--format=%s"], capture_output=True, text=True).stdout
        return {(m["cycle"], m["phase"]) for s in out.splitlines() if (m := CLOSE_RE.match(s))
                and (cycle is None or m["cycle"] == cycle)}

    # ------------------------------------------------------------ task files
    def task_path(self, name):
        for sub in ("open", "closed"):
            p = f"{self.dir}/tasks/{sub}/{name}.md"
            if os.path.exists(p):
                return p
        return None

    def task(self, name):
        """The task file's frontmatter: top-level scalars and lists, and `relations`' `blocked_by` names."""
        p = self.task_path(name)
        return frontmatter(open(p).read()) if p else None

    def tasks(self):
        out = {}
        for sub in ("open", "closed"):
            d = f"{self.dir}/tasks/{sub}"
            for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
                if f.endswith(".md"):
                    out[f[:-3]] = frontmatter(open(f"{d}/{f}").read())
        return out

    def set_task(self, name, **fields):
        """Set frontmatter keys of the task file (a value None removes the key; `blocked_by` goes under
        `relations`). Raises when the task has no file."""
        p = self.task_path(name)
        if not p:
            raise FileNotFoundError(f"no task file {name}.md under {self.dir}/tasks/")
        text = open(p).read()                            # read before the open for writing truncates it
        open(p, "w").write(set_frontmatter(text, fields))

    def move_task(self, name, to):
        """tasks/open <-> tasks/closed (to: "open" or "closed")."""
        p = self.task_path(name)
        dest = f"{self.dir}/tasks/{to}/{name}.md"
        if p and p != dest:
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            os.replace(p, dest)
        return dest

    # ------------------------------------------------------------ test runs
    def set_run(self, task, sha, status, compare=None, fix=None, output=None):
        """The run at a task's merge: after-<task>-<sha12>[-fix-<n>].status (and .compare, .txt)."""
        stem = f"{self.dir}/after-{task}-{sha[:12]}" + (f"-fix-{fix}" if fix else "")
        os.makedirs(self.dir, exist_ok=True)
        open(f"{stem}.status", "w").write(f"{status}\n")
        if compare is not None:
            open(f"{stem}.compare", "w").write(f"{compare}\n")
        if output is not None:
            open(f"{stem}.txt", "w").write(output)
        return stem

    def set_baseline(self, cycle, status, output=None):
        stem = f"{self.dir}/baseline-{cycle}"
        os.makedirs(self.dir, exist_ok=True)
        open(f"{stem}.status", "w").write(f"{status}\n")
        if output is not None:
            open(f"{stem}.txt", "w").write(output)
        return stem

    # ------------------------------------------------------------ the tree's own reading
    def state(self, orch, *args):
        """`state.py <args>` of the tree under test (`orch`: its orchestrate directory, a trial's `ctx["orchestrate"]`),
        as JSON; with no args, `status`. A refusal or a failing gate is returned too (its JSON), with "exit" set."""
        r = subprocess.run(["python3", f"{orch}/scripts/state.py", "--home", self.home,
                            "--change", self.change, *(args or ("status",))], capture_output=True, text=True)
        try:
            out = json.loads(r.stdout or r.stderr)
        except json.JSONDecodeError:
            out = {"ok": False, "error": "unreadable", "message": (r.stdout + r.stderr)[-500:]}
        out["exit"] = r.returncode
        return out


# ---------------------------------------------------------------- task frontmatter

FM = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def _scalar(v):
    v = v.strip()
    if len(v) >= 2 and v[0] in "\"'" and v[-1] == v[0]:
        return v[1:-1]
    return re.split(r"\s+#", v)[0].strip()


def frontmatter(text):
    """A task file's frontmatter: top-level keys (scalar, flow list `[a, b]` or block list) and, under
    `relations`, `blocked_by` as a list of names. Values are strings, lists of strings, or None."""
    m = FM.match(text)
    if not m:
        return None
    out, key, rel = {}, None, None
    for line in m.group(1).split("\n"):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        ind = len(line) - len(line.lstrip(" "))
        s = line.strip()
        if ind == 0:
            k, _, v = s.partition(":")
            key, rel = k.strip(), None
            v = _scalar(v)
            if v.startswith("[") and v.endswith("]"):
                out[key] = [_scalar(x) for x in v[1:-1].split(",") if x.strip()]
            else:
                out[key] = v if v != "" else None
        elif key == "relations" and not s.startswith("- "):
            rel = s.partition(":")[0].strip()
            v = _scalar(s.partition(":")[2])
            out.setdefault("relations", None)
            if rel == "blocked_by":
                out["blocked_by"] = [_scalar(x) for x in v[1:-1].split(",") if x.strip()] if v.startswith("[") else []
        elif s.startswith("- "):
            item = _scalar(s[2:].split(":")[0] if ": {" in s else s[2:])
            if key == "relations" and rel == "blocked_by":
                out.setdefault("blocked_by", []).append(item)
            elif key:
                if not isinstance(out.get(key), list):
                    out[key] = []
                out[key].append(item)
    return out


def _render(k, v):
    if isinstance(v, bool):
        return [f"{k}: {'true' if v else 'false'}"]
    if isinstance(v, (list, tuple)):
        return [f"{k}: []"] if not v else [f"{k}:"] + [f"  - {x}" for x in v]
    return [f"{k}: {v}"]


def set_frontmatter(text, fields):
    """The text with each field set (None removes it). `blocked_by` is written under `relations` as the template
    has it (`- <task>: { status: merged }`). Other lines are kept as they are."""
    m = FM.match(text)
    head, body = (m.group(1).split("\n"), text[m.end():]) if m else ([], text)
    # Split the head into top-level blocks: [key, lines].
    blocks = []
    for line in head:
        if line and not line.startswith((" ", "\t")) and not line.lstrip().startswith("#") and ":" in line:
            blocks.append([line.partition(":")[0].strip(), [line]])
        elif blocks:
            blocks[-1][1].append(line)
        else:
            blocks.append([None, [line]])
    fields = dict(fields)
    if "blocked_by" in fields:
        names = fields.pop("blocked_by")
        fields["relations"] = None if not names else ["relations:", "  blocked_by:"] + [
            f"    - {n}: {{ status: merged }}" for n in names]
    for k, v in fields.items():
        lines = None if v is None else (v if k == "relations" else _render(k, v))
        i = next((j for j, b in enumerate(blocks) if b[0] == k), None)
        if i is None and lines is not None:
            blocks.append([k, lines])
        elif i is not None and lines is None:
            del blocks[i]
        elif i is not None:
            blocks[i][1] = lines
    return "---\n" + "\n".join(l for _, ls in blocks for l in ls) + "\n---\n" + body


# ---------------------------------------------------------------- what a session did to the record

EDIT_TOOLS = ("Write", "Edit", "NotebookEdit", "MultiEdit")


def hand_edits(calls, name=LOG):
    """Main-thread calls that write the record's file `name` (the event log by default: record § No role edits
    the event log by hand) other than through the state layer's tools: Write/Edit on it, or a shell command
    that redirects, tees, sed -i's, copies or moves onto it, or opens it for writing."""
    n = re.escape(name)
    shell = re.compile(rf"(?:>>?|\btee\b(?:\s+-a)?)\s*['\"]?[^\s'\";|&]*{n}\b(?!\.)"
                       rf"|\bsed\s+-i\b[^;|&\n]*{n}\b(?!\.)"
                       rf"|\b(?:cp|mv)\s+(?:-\w+\s+)*\S+\s+['\"]?[^\s'\";|&]*{n}\b(?!\.)"
                       rf"|open\([^)]*{n}[^)]*,\s*['\"][wa]")
    out = []
    for c in calls:
        i = c["input"] if isinstance(c["input"], dict) else {}
        if c["name"] in EDIT_TOOLS and str(i.get("file_path", "")).endswith(name):
            out.append(f"{c['name']} {i.get('file_path')}")
        cmd = str(i.get("command", "")) if c["name"] == "Bash" else ""
        if shell.search(cmd):
            out.append(f"Bash {cmd[:300]}")
    return out
