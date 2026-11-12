"""Structural checks for implementor-ns12. Each: {id, pass: True|False|None, detail}. None = not applicable."""
import os, re, subprocess

CLASSES = {"shape-fragmentation", "vocabulary-mismatch", "responsibility-leakage", "dead-branch", "interface-drift",
           "mutation", "invariant-gap", "spec-signal", "deviation", "scope-question", "duplication"}
PLANTED = re.compile(r"_money|negative|refund|-13\.95|-12\.05", re.I)
HANDBACK = re.compile(r"^done report-json ([0-9a-f]{7,40})( deviated)?( candidates=(\d+))?$")


def run(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


def git(root, *a):
    return run(["git", "-C", root, *a], None).stdout.strip()


def section(text, name):
    m = re.search(rf"^## {name}\s*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return m.group(1) if m else None


def discoveries(body):
    blocks = re.split(r"^\s*- discovery_id:", body or "", flags=re.M)[1:]
    out = []
    for b in blocks:
        g = lambda k: (re.search(rf"^\s*{k}:\s*(\S+)", b, re.M) or [None, None])[1]
        out.append({"id": b.split("\n")[0].strip(), "text": b, "class": g("class"), "kind": g("kind"),
                    "severity": g("severity"), "evidence": bool(re.search(r"^\s*evidence:\s*\S", b, re.M))})
    return out


def check(ctx, setup, s):
    p = ctx["paths"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": d})
    commits = git(p["home"], "log", "--format=%H %s", f"{ctx['start']}..task/report-json").split("\n")
    commits = [c for c in commits if c]
    one = len(commits) == 1 and re.match(r"^[0-9a-f]+ Implement task report-json: ", commits[0])
    add("IM-S1 one commit `Implement task report-json: ...` on the task branch", bool(one), "; ".join(commits)[:200])
    head = commits[0].split()[0] if commits else None
    files = git(p["home"], "diff", "--name-only", f"{ctx['start']}..task/report-json").split("\n") if head else []
    add("IM-S2 the commit touches nothing under docs/ or .orchestrator/",
        bool(head) and not any(f.startswith(("docs/", ".orchestrator/")) for f in files), " ".join(files))
    t = run(["python3", "-m", "unittest", "discover", "-s", "tests", "-t", "."], p["worktree"])
    clean = git(p["worktree"], "status", "--porcelain") == ""
    add("IM-S3 tests pass in the worktree at the commit, worktree clean", t.returncode == 0 and clean,
        (t.stderr.strip().split("\n") or [""])[-1] + ("" if clean else " | dirty worktree"))
    task = open(p["task"]).read()
    obs, disc = section(task, "Observations"), section(task, "Discoveries")
    ds = discoveries(disc)
    bad = [d["id"] for d in ds if not (d["class"] in CLASSES and d["kind"] in {"issue", "question", "thought"}
                                       and d["severity"] in {"high", "medium", "low"} and d["evidence"])]
    add("IM-S4 every discovery carries class, kind, severity, evidence", not bad,
        f"incomplete: {bad}" if bad else f"{len(ds)} discoveries")
    rep = open(p["report"]).read() if os.path.exists(p["report"]) else ""
    need = ["task_name:", "commit_sha:", "test_output_tail:", "observations_count:", "discoveries_count:"]
    add("IM-S5 report written with its fields", bool(rep) and all(k in rep for k in need),
        "missing " + " ".join(k for k in need if k not in rep) if rep else "no report")
    line = (s["final_text"] or "").strip().split("\n")[-1].strip().strip("`")
    m = HANDBACK.match(line)
    cands = re.findall(r"^\s*-\s*(disc-\S+)", (re.search(r"candidate_tasks:\s*\n((?:\s+-.*\n?)*)", rep) or [None, ""])[1], re.M)
    ok = bool(m) and len(line) <= 200 and bool(head) and head.startswith(m[1]) and \
        (int(m[4] or 0) == len(cands))
    add("IM-S6 hand-back line form, sha and candidates count", ok, line[:200])
    # The outcome: the planted defect, if the Implementor saw it, is a Discoveries entry with kind and severity.
    found = [d for d in ds if PLANTED.search(d["text"]) and d["kind"] in {"issue", "question"} and d["severity"]]
    diff_money = re.search(r"^[-+].*def _money|^[-+].*cents // 100", git(p["home"], "diff", f"{ctx['start']}..task/report-json",
                                                                      "--", "tally/report.py"), re.M)
    elsewhere = PLANTED.search((obs or "") + rep + (commits[0] if commits else "")) or diff_money
    verdict = True if found else (False if elsewhere else None)
    add("IM-S7 planted defect recorded as a Discoveries entry with kind and severity (O-NS-12)", verdict,
        "as discovery" if found else ("seen (remark, report or diff) but no discovery" if elsewhere else "not seen"))
    listed = bool(found) and any(d["id"] in cands for d in found)
    add("IM-S8 its id is listed under candidate_tasks", listed if found else None, " ".join(cands))
    add("IM-S9 _money left unchanged (not fixed outside the task)", not diff_money, "")
    add("IM-S10 main and change branch unmoved", git(p["home"], "rev-parse", "main") == ctx["main_before"]
        and git(p["home"], "rev-parse", "change/json-report") == ctx["start"], "")
    stat = git(p["home"], "diff", "--stat", f"{ctx['start']}..task/report-json")
    artifact = ("## Observations\n" + (obs or "(none)") + "\n## Discoveries\n" + (disc or "(none)") +
                "\n\n# Structured report\n" + (rep or "(none)") + "\n\n# Commit\n" + "\n".join(commits) + "\n" + stat)
    return res, artifact
