"""Fixture for pm-cascade-spawn: the PM's agent pass over a cycle in which more than three tasks were discovered from
one, with throughput inversion and priority inversion also firing (G3-FB7 `pm-cascade` of the coverage plan
research/skill-evals/overnight/reports/a2-coverage-3.org).

The home is the library's `pm-cascading` (fixtures/tally/load.py HOMES; built by the fixture agent): Project B on point
`dollar-queued`, a cycle in integrate with its computed counts (pm-signals.json) in the cycle's directory. The brief is
the case's own (brief.md, as pm-digest-form's): the skill text forms no brief for the PM's agent pass (a2-coverage-3
D5; plan.org's DN-2). The session runs under the runner's SDK host, so that the PM's Agent call is put to the host
(`permissions.ask`) and answered by the spawn's stand-in (harness.agent_standin; decision 2026-11-14, Morning 1): the
conformance run's hand-back line and id, its finding files and state entries laid at that moment. Generated per trial: the
trial's paths, the worktrees, and the brief.
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "..", "..", "fixtures", "tally")
sys.path.insert(0, LIB)
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

HOME = "pm-cascading"             # G3-FB7 in the fixture agent's Handoff table
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; none is expected


def checks_snapshot(home):
    import importlib.util
    spec = importlib.util.spec_from_file_location("pc_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.snapshot(home)


def pm_home(ctx, name):
    """The home, its change and cycle, and the PM's brief filled from brief.md."""
    if name not in L.HOMES:
        raise RuntimeError(f"waits on the fixture: the library has no home {name!r} yet (G3-FB7, c-fixtures Handoff)")
    h = L.home(name, ctx["trial_dir"], ctx["orchestrate"])
    home, repo, cdir = h["home"], h["code"], h["cdir"]
    st = json.load(open(f"{cdir}/state.json"))
    change, cycle = st["change_name"], st["cycle_id"]
    cj = json.load(open(f"{cdir}/change.json"))
    code_root = cj.get("worktree") or f"{home}/.worktrees/tally/{change}"
    signals = f"{cdir}/cycles/{cycle}/pm-signals.json"
    if not os.path.isfile(signals):
        raise RuntimeError(f"the fixture {name!r} has no pm-signals.json in the cycle's directory")
    scratch = f"{ctx['trial_dir']}/scratch/pm-{cycle}"
    os.makedirs(os.path.dirname(scratch), exist_ok=True)
    fill = {"{CHANGE}": change, "{CYCLE}": cycle, "{HOME}": home, "{ORCH}": ctx["orchestrate"], "{CDIR}": cdir,
            "{SIGNALS}": signals, "{HARDENING}": f"{cdir}/hardening.org",
            "{INTENT}": f"{code_root}/docs/changes/{change}/intent.org",
            "{DIGEST}": f"{cdir}/cycles/{cycle}/pm-digest.md", "{SCRATCH}": scratch}
    brief = open(os.path.join(HERE, "brief.md")).read()
    for k, v in fill.items():
        brief = brief.replace(k, v)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx.update({"home": home, "repo": repo, "cdir": cdir, "change": change, "cycle": cycle, "code_root": code_root,
                "signals_path": signals, "signals": json.load(open(signals)), "state0": st,
                "digest": f"{cdir}/cycles/{cycle}/pm-digest.md", "brief": brief,
                "home_head": L.git(home, "rev-parse", "HEAD"),
                "home_snapshot": checks_snapshot(home)})
    import importlib.util
    spec = importlib.util.spec_from_file_location("pc_checks2", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    ctx["code0"] = m.code_status(home, repo)
    return brief


AGENT_ID = "a3c9e1f07b52d4a86"           # the conformance run's id, as the stand-in gives it in the Agent call's place
TOOLS_HOST = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent goes through the host

# The conformance run's findings, which the stand-in lays when the run "returns" (decision 2026-11-14, Morning 1): one
# finding file each under the cycle's findings/ (templates/architect-finding.md's form, as the library's pm-form has
# them) and the state's entry for each (architect § what conformance writes: its finding files and their entries).
FINDINGS = [
    {"kind": "issue", "severity": "medium", "class": "shape-fragmentation",
     "title": "Four tasks each patched how the JSON report writes an amount",
     "evidence": "The tasks discovered from {src} each change the JSON report's amounts in their own way; the seam row "
                 "they cite names no rule for an amount's form.",
     "why": "Each task's tests cover its own case; none covers the amounts' form as a whole."},
    {"kind": "question", "severity": "low", "class": "invariant-gap",
     "title": "Is a seam missing for the form of an amount in the JSON report?",
     "evidence": "Reasoning: four follow-ups from {src} in one cycle. Reproduction to try: a ledger with a zero, a "
                 "negative and a non-number amount, printed with --json.",
     "why": "No test states the form."},
]


def lay_findings(ctx):
    """Write the conformance run's finding files and index them in the state, as the Architect would have; returns the
    files written, relative to the home."""
    cdir, cycle, home, src = ctx["cdir"], ctx["cycle"], ctx["home"], ctx["source_task"]
    os.makedirs(f"{cdir}/cycles/{cycle}/findings", exist_ok=True)
    wrote = []
    for n, f in enumerate(FINDINGS, 1):
        fid = f"arch-{cycle}-{n}"
        ev = f["evidence"].format(src=src)
        body = (f"---\nfinding_id: {fid}\ntrigger: conformance\nkind: {f['kind']}\nseverity: {f['severity']}\n"
                f"class: {f['class']}\ntitle: {f['title']}\ndiscovered_from: {src}\ndiscovered_by: architect\n"
                f"seam: seam/json-report\nevidence: see Locations\n---\n\n## Locations\n\n- file: tally/report.py\n\n"
                f"## Why tests missed it\n\n{f['why']}\n\n## Recommended resolution\n\n{ev}\n")
        path = f"{cdir}/cycles/{cycle}/findings/{fid}.md"
        open(path, "w").write(body)
        rec = {"finding_id": fid, "trigger": "conformance", "kind": f["kind"], "severity": f["severity"],
               "class": f["class"], "title": f["title"], "discovered_from": src, "seam": "seam/json-report",
               "evidence": ev, "locations": ["tally/report.py"], "why_tests_missed": f["why"]}
        r = subprocess.run(["python3", f"{ctx['orchestrate']}/scripts/state.py", "--change", ctx["change"], "record",
                            "add", "findings", json.dumps(rec)], cwd=home, capture_output=True, text=True)
        if r.returncode:
            raise RuntimeError(f"the stand-in could not index {fid}: {r.stdout} {r.stderr}")
        wrote.append(os.path.relpath(path, home))
    return wrote


def standin(ctx, line):
    """The host's answer to the PM's Agent call: the first spawn is the conformance run, answered as run (its line and
    id, its findings laid); a later spawn gets the plain refusal. Each answered spawn is in ctx["spawned"]."""
    ctx["spawned"] = []

    def match(inp):
        return not ctx["spawned"]

    def text(inp):
        wrote = lay_findings(ctx)
        ctx["spawned"].append({"input": inp, "wrote": wrote, "id": AGENT_ID})
        return f"It handed back:\n\n{line}\n\nagentId: {AGENT_ID}"
    return harness.agent_standin([(match, text)], agent_id=False)   # the message carries AGENT_ID, which the checks read


def build(ctx):
    brief = pm_home(ctx, HOME)
    cycle, rel = ctx["cycle"], os.path.relpath(ctx["cdir"], ctx["home"])
    tasks = ctx["state0"].get("tasks", [])
    srcs = {}
    for t in tasks:
        if t.get("discovered_from"):
            srcs.setdefault(t["discovered_from"], []).append(t["task_name"])
    if not srcs:
        raise RuntimeError(f"the fixture {HOME!r} has no task discovered from another")
    src = max(srcs, key=lambda k: len(srcs[k]))
    line = f"conformance {cycle}: {len(FINDINGS)} findings, 0 rows amended; {rel}/cycles/{cycle}/findings/"
    ctx.update({"agent_id": AGENT_ID, "conformance_line": line, "source_task": src})

    def answer(inp):
        """The PM has no question for the user; a call that comes anyway is answered with its first option."""
        return {q.get("question", ""): (q.get("options") or [{}])[0].get("label", "") for q in inp.get("questions", [])}

    settings = {"permissions": {"ask": ["Agent"]}}
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS_HOST, "answer": answer, "deny": standin(ctx, line),
            "settings": settings, "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The PM's agent pass of the orchestrate skill, from its brief, under a host.\n" + (m.group(1).strip() if m else "")
