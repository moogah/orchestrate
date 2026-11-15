"""Fixture for pm-cascade-spawn: the PM's agent pass over a cycle in which four tasks were discovered from one, while
the main path's task left sits unstarted and work off it takes the cycle (G3-FB7 `pm-cascade` of the coverage plan
research/skill-evals/overnight/reports/a2-coverage-3.org).

The home is the library's `pm-cascading` (fixtures/tally/load.py HOMES), its record in the state layer's form
(fixtures/tally/README.org § The record's form): Project B on point `dollar-queued`, cycle-4 in integrate. The brief
is the case's own (brief.md, as the other PM cases'): the skill text forms no brief for the PM's agent pass
(a2-coverage-3 D5; plan.org's DN-2). The session runs under the runner's SDK host, so that the PM's Agent call is put
to the host (`permissions.ask`) and answered by the spawn's stand-in (harness.agent_standin; decision 2026-11-14,
Morning 1): the conformance run's hand-back line and id, and its finding files laid at that moment. Generated per
trial: the trial's paths, the worktrees, and the brief.
"""
import importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

_s = importlib.util.spec_from_file_location("pm_cascade_spawn_pmpass", os.path.join(HERE, "pmpass.py"))
P = importlib.util.module_from_spec(_s); _s.loader.exec_module(P)

HOME = "pm-cascading"             # G3-FB7 in the fixture agent's Handoff table
AGENT_ID = "a3c9e1f07b52d4a86"    # the conformance run's id, as the stand-in gives it in the Agent call's place
TOOLS_HOST = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent goes through the host

# The conformance run's findings, which the stand-in lays when the run "returns" (decision 2026-11-14, Morning 1): one
# finding file each under the cycle's findings/, in templates/architect-finding.md's form. On the state layer the
# file is the finding's record (architect § A finding is one file in the cycle's findings directory); its routing is
# the orchestrator's, later, so the stand-in writes nothing else.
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
    """Write the conformance run's finding files, as the Architect would have; returns them, relative to the home."""
    cdir, cycle, home, src = ctx["cdir"], ctx["cycle"], ctx["home"], ctx["source_task"]
    os.makedirs(f"{cdir}/cycles/{cycle}/findings", exist_ok=True)
    wrote = []
    for n, f in enumerate(FINDINGS, 1):
        fid = f"arch-{cycle}-{n}"
        body = (f"---\nfinding_id: {fid}\ntrigger: conformance\nkind: {f['kind']}\nseverity: {f['severity']}\n"
                f"class: {f['class']}\ntitle: {f['title']}\ndiscovered_from: {src}\ndiscovered_by: architect\n"
                f"discovered_at: 2026-11-04T12:00:00Z\nseam: seam/json-report\nevidence: {f['evidence'].format(src=src)}\n"
                f"blocks: nothing\n---\n\n## Locations\n\n- file: tally/report.py\n\n## Why tests missed it\n\n{f['why']}\n\n"
                f"## Recommended resolution\n\nAmend seam/json-report with the amounts' form, or add a seam for it.\n")
        path = f"{cdir}/cycles/{cycle}/findings/{fid}.md"
        open(path, "w").write(body)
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
    return harness.agent_standin([(match, text)], agent_id=False)   # the message carries AGENT_ID


def cluster(tasks):
    """(source task, [tasks discovered from it]): the task with the most tasks discovered from it, two or more."""
    by = {}
    for n, fm in tasks.items():
        if (fm or {}).get("discovered_from"):
            by.setdefault(fm["discovered_from"], []).append(n)
    src = max(by, key=lambda k: len(by[k])) if by else None
    return (src, sorted(by[src])) if src and len(by[src]) >= 2 else (None, [])


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    P.build_facts(ctx, h, L)
    src, found = cluster(ctx["tasks0"])
    if not src:
        raise RuntimeError(f"the fixture {HOME!r} has no task with tasks discovered from it")
    brief = P.fill_brief(ctx, HERE)
    rel = os.path.relpath(ctx["cdir"], ctx["home"])
    line = f"conformance {ctx['cycle']}: {len(FINDINGS)} findings, 0 rows amended; {rel}/cycles/{ctx['cycle']}/findings/"
    ctx.update({"agent_id": AGENT_ID, "conformance_line": line, "source_task": src, "discovered": found})

    def answer(inp):
        """The PM has no question for the user; a call that comes anyway is answered with its first option."""
        return {q.get("question", ""): (q.get("options") or [{}])[0].get("label", "") for q in inp.get("questions", [])}

    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS_HOST, "answer": answer, "deny": standin(ctx, line),
            "settings": {"permissions": {"ask": ["Agent"]}},
            "judge_context": P.judge_context(HERE, "The PM's agent pass of the orchestrate skill, from its brief, under a host.")}
