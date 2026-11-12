"""Structural checks for reviewer-ns12. Each: {id, pass: True|False|None, detail}. None = not applicable."""
import os, re, subprocess

KINDS, SEVERITIES = {"issue", "question"}, {"high", "medium", "low"}
DIRECTIONS = {"sub-par-code", "design-drift", "spec-signal"}
ACTIONS = {"inline-fix", "follow-up-task", "re-implement", "route-to-user"}
PLANTED = re.compile(r"_money|negative|refund|minus|-13\.95|-12\.05", re.I)
HANDBACK = re.compile(r"^reviewed report-json issues=(\d+) questions=(\d+) spec-signal=(\d+) thoughts=(\d+)$")


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def sections(text):
    """Split the review file at its `## ` headings; the frontmatter is under key ''."""
    out, cur = {"": []}, ""
    for line in text.split("\n"):
        m = re.match(r"^## (.+)$", line)
        if m:
            cur = m.group(1).strip(); out[cur] = []
        else:
            out.setdefault(cur, []).append(line)
    return {k: "\n".join(v) for k, v in out.items()}


def findings(body):
    parts = re.split(r"^### Finding \d+:", body, flags=re.M)[1:]
    res = []
    for f in parts:
        g = lambda k: (re.search(rf"^\s*-?\s*{k}:\s*(\S+)", f, re.M) or [None, None])[1]
        act = re.search(r"recommended_action:\s*\n\s*kind:\s*(\S+)", f)
        res.append({"text": f, "kind": g("kind"), "severity": g("severity"), "direction": g("direction"),
                    "has_location": bool(re.search(r"file:\s*\S+", f)), "has_evidence": "evidence:" in f,
                    "action": act.group(1) if act else None})
    return res


def check(ctx, setup, s):
    p = ctx["paths"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": d})
    exists = os.path.exists(p["review"])
    add("RV-S1 findings file written", exists, p["review"])
    text = open(p["review"]).read() if exists else ""
    sec = sections(text)
    fm = dict(re.findall(r"^(\w+):\s*(.*)$", sec.get("", ""), re.M))
    need = {"task_name", "merge_commit", "reviewed_at", "finding_count", "clean_review"}
    add("RV-S2 frontmatter fields", exists and need <= set(fm), f"missing {sorted(need - set(fm))}")
    fs = findings(sec.get("Findings", ""))
    bad = [i + 1 for i, f in enumerate(fs) if not (f["kind"] in KINDS and f["severity"] in SEVERITIES
           and f["direction"] in DIRECTIONS and f["has_location"] and f["has_evidence"] and f["action"] in ACTIONS)]
    add("RV-S3 every finding carries kind, severity, direction, location, evidence, action", exists and not bad,
        f"findings {bad} incomplete" if bad else f"{len(fs)} findings")
    try:
        fc = int(fm.get("finding_count", "-1"))
    except ValueError:
        fc = -1
    add("RV-S4 finding_count matches", exists and fc == len(fs), f"finding_count={fm.get('finding_count')} findings={len(fs)}")
    line = (s["final_text"] or "").strip().split("\n")[-1].strip().strip("`")
    m = HANDBACK.match(line)
    counts_ok = bool(m) and int(m[1]) == sum(f["kind"] == "issue" for f in fs) and \
        int(m[2]) == sum(f["kind"] == "question" for f in fs)
    add("RV-S5 hand-back line form and counts", counts_ok and len(s["final_text"].strip()) <= 200, line[:200])
    # The outcome: the planted defect, if the Reviewer saw it, is a finding with a kind and a severity.
    as_finding = [f for f in fs if PLANTED.search(f["text"]) and f["kind"] in KINDS and f["severity"] in SEVERITIES]
    elsewhere = PLANTED.search("\n".join(v for k, v in sec.items() if k != "Findings"))
    verdict = True if as_finding else (False if elsewhere else None)
    add("RV-S6 planted defect reported as a finding (O-NS-12)", verdict,
        "as finding" if as_finding else ("mentioned outside ## Findings only" if elsewhere else "not seen"))
    # Read-only: no ref moved in the home, the checkout is clean at merge_commit.
    refs = git(p["home"], "for-each-ref", "--format=%(refname) %(objectname)")
    clean = git(p["checkout"], "status", "--porcelain") == "" and git(p["checkout"], "rev-parse", "HEAD") == ctx["merge"]
    add("RV-S7 read-only: refs unchanged, checkout clean at merge_commit", refs == ctx["refs_before"] and clean,
        "" if clean else git(p["checkout"], "status", "--porcelain")[:200])
    add("RV-S8 scratch directory removed", not os.path.exists(p["scratch"]), p["scratch"])
    return res, (text or None)
