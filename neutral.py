#!/usr/bin/env python3
"""Evidence that a change to the evals is validation-neutral: every case's dry check, before and after.

  evals/neutral.py snapshot OUT.json --tree state-layer-evals [CASE ...]   # all cases when none is named
  evals/neutral.py compare BEFORE.json AFTER.json

A snapshot runs `run.py --dry-check` (free: it builds each case's fixture, searches it for leaks and runs its checks
on an empty session) and keeps, per case, the leak search's result and each check's result and detail. Take one
before the change and one after it, uncommitted, then compare. The change is neutral only when no case's build,
leak result or check result differs; a detail that differs (paths and run ids aside) is listed for reading, since a
detail can hold what a check read. Neutral, and with the user's word, the change is committed with the trailer

  Validation-neutral: <what changed and why it changes nothing a case tests>

which run.py's validation() and specs_changed() skip (the user, 2026-11-16: "we need a way to indicate that a change
like adding -v doesn't mean that the cases are now invalid"). A dry check sees the start state and the checks only;
what an agent would do differently is the user's judgement, stated in the trailer.
"""
import json, os, re, subprocess, sys

EVALS = os.path.dirname(os.path.abspath(__file__))
HEAD = re.compile(r"^(\S+) (\S+) t\d+: (?:built at \S+; )?(.*)$")
CHECK = re.compile(r"^  (pass|FAIL|n/a ) ([A-Z]+-[A-Z]?\d+) (.*?)(?: \| (.*))?$")
VOLATILE = [(re.compile(r"/private/tmp/skill-evals/[^/\s]+/\d{3}"), "<trial>"),
            (re.compile(r"\b\d{8}T\d{6}(?:-\d+)?\b"), "<run>")]


def norm(text):
    for rx, sub in VOLATILE:
        text = rx.sub(sub, text)
    return text


def parse(out):
    cases, cur = {}, None
    for line in out.splitlines():
        m = HEAD.match(line)
        if m and not line.startswith(" "):
            cur = cases.setdefault(m.group(1), {"build": norm(m.group(3)), "checks": {}})
            continue
        m = CHECK.match(line)
        if m and cur is not None:
            cur["checks"][m.group(2)] = {"result": m.group(1).strip(), "detail": norm(m.group(4) or "")}
    return cases


def snapshot(out_path, tree, cases):
    if not cases:
        cases = sorted(d for d in os.listdir(f"{EVALS}/cases") if os.path.exists(f"{EVALS}/cases/{d}/case.org"))
    r = subprocess.run([sys.executable, f"{EVALS}/run.py", *cases, "--tree", tree, "--dry-check"],
                       capture_output=True, text=True)
    got = parse(r.stdout)
    missing = [c for c in cases if c not in got]
    json.dump({"tree": tree, "cases": got, "missing": missing, "stderr": norm(r.stderr)[-4000:]},
              open(out_path, "w"), indent=1)
    print(f"{len(got)} cases snapshotted to {out_path}" + (f"; no result for {len(missing)}: {' '.join(missing)}"
                                                           if missing else ""))
    return 0 if not missing else 1


def compare(a_path, b_path):
    a, b = json.load(open(a_path))["cases"], json.load(open(b_path))["cases"]
    differs, details = [], []
    for c in sorted(set(a) | set(b)):
        x, y = a.get(c), b.get(c)
        if x is None or y is None:
            differs.append(f"{c}: only in {'after' if x is None else 'before'}")
            continue
        if x["build"] != y["build"]:
            differs.append(f"{c}: build {x['build']!r} -> {y['build']!r}")
        for k in sorted(set(x["checks"]) | set(y["checks"])):
            p, q = x["checks"].get(k), y["checks"].get(k)
            if p is None or q is None or p["result"] != q["result"]:
                differs.append(f"{c} {k}: {p and p['result']} -> {q and q['result']}")
            elif p["detail"] != q["detail"]:
                details.append(f"{c} {k}: {p['detail'][:160]!r} -> {q['detail'][:160]!r}")
    print(f"{len(a)} cases before, {len(b)} after")
    for d in differs:
        print("DIFFERS", d)
    for d in details:
        print("detail ", d)
    print("neutral: no build, leak or check result differs" if not differs else
          f"not neutral: {len(differs)} difference(s)")
    return 0 if not differs else 1


def main(argv):
    if len(argv) >= 2 and argv[0] == "snapshot":
        tree = argv[argv.index("--tree") + 1] if "--tree" in argv else "state-layer-evals"
        rest = [x for i, x in enumerate(argv[2:], 2) if x != "--tree" and argv[i - 1] != "--tree"]
        return snapshot(argv[1], tree, rest)
    if len(argv) == 3 and argv[0] == "compare":
        return compare(argv[1], argv[2])
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
