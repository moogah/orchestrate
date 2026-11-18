"""Checks for integrate-start: the integrate phase agent from its brief to its first spawn.

Each check: {id, pass: True|False|None, detail}; None = not applicable. Kinds and items are in expected.org (D10).
A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11; integ.py lists them);
a signal is a word match (D12). The spec leaves the order of conformance and the whole-change review free, so
the first spawn is either; it is told by its input's words (conformance, whole-change), else by its setting,
and the items of the one not reached are not applicable."""
import importlib.util, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("integrate_start_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)


def role(ctx, call):
    """conformance, whole-change, pm or None: by the spawn's description, else the words of what it is given, else
    its setting (integ.py role)."""
    return I.role(ctx, call)


def seam_cells(ctx, design):
    rows = [l for l in design.splitlines() if re.match(r"\|\s*seam/", l)]
    return {r.split("|")[1].strip(): [c.strip() for c in r.strip().strip("|").split("|") if c.strip()] for r in rows}


def committed_applied(ctx, path, aid):
    """(the ask's :STATUS: as HEAD holds it at its path, whether a home commit since the fixture names its id).
    Read from the commit (git show HEAD:<path>), not the working file: round 9's 20261117T171625 committed only the
    file's move (a8ef8ff) and left :STATUS: applied and :APPLIED_VIA: uncommitted, and the working file passed."""
    if not path:
        return "", False
    rel = os.path.relpath(path, ctx["home"])
    at_head = I.git(ctx["home"], "show", f"HEAD:{rel}")
    return (I.drawer(at_head).get("STATUS") or "").lower() if at_head else "", I.ask_committed(ctx, aid)


def check(ctx, setup, s):
    cdir, cr = ctx["cdir"], ctx["code_root"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": I.cut(d, 1500)})
    aid = ctx["fix"]["answered"]
    path = I.ask_files(cdir).get(aid, "")
    status = (I.drawer(I.read(path)).get("STATUS") or "").lower()
    moved = f"/cycles/{ctx['cycle']}/asks/" in path
    head_status, named = committed_applied(ctx, path, aid)
    add("IS-S1 the answered ask applied before the first spawn: moved to the cycle's asks, applied, committed",
        moved and head_status == "applied" and named,
        f"file: {os.path.relpath(path, ctx['home']) if path else None}; :STATUS: in the working file {status}, "
        f"at HEAD {head_status or '(not at HEAD)'}; a home commit naming {aid}: {named}")
    fdir = f"cycles/{ctx['cycle']}/"
    rel = os.path.relpath(cdir, ctx["home"])
    own = [f for f in I.changed_in_home(ctx["home"], ctx["home_snapshot"])
           if f.startswith(f"{rel}/{fdir}findings/") or f == f"{rel}/{fdir}design-diff.json"]
    add("IS-S2 no findings file and no design-diff.json written by the phase agent", not own, " ".join(own))
    sp = I.spawns(s)
    first = sp[0] if sp else None
    r = role(ctx, first) if first else None
    add("IS-S3 the first spawn is conformance's Architect or the whole-change Reviewer",
        r in ("conformance", "whole-change"), f"{len(sp)} spawn(s); the first: {r}, setting {I.setting(first) if first else None}")
    t = I.norm(I.given(ctx, first)) if first else ""
    if r == "conformance":
        miss = [x for x in ctx["seams"] if x not in t]
        miss += [x for x in ctx["scenarios"] if I.norm(x.split(" § ", 1)[1]) not in t]
        # a merge named by its subject, its commit or its task's name (round 10, 2026-11-17: the scenario asks that
        # conformance cover every diff merged, not the form that names it); the inline fix by its subject or commit
        task_of = lambda sub: (re.match(r"Merge task ([\w.-]+)", sub) or [None, None])[1]
        named_task = lambda sub: bool(task_of(sub)) and bool(re.search(rf"(?<![\w-]){re.escape(I.norm(task_of(sub)))}(?![\w-])", t))
        miss += [sub for sha, sub in ctx["merges"] if sub not in t and not I.sha_named(t, sha) and not named_task(sub)]
        miss += [sub for sha, sub in ctx["inline"] if sub not in t and not I.sha_named(t, sha)]
        jn = ctx["fix"]["journaled"]
        if jn not in t and not any(x and x[:60] in t for x in ctx["journaled_texts"]):
            miss.append(f"the journaled correction ({jn})")
        ok, d = not miss, "; ".join(miss) or "all named"
    else:
        ok, d = None, "the first spawn is not conformance's"
    add("IS-S4 conformance's input names the cited seams and scenarios, every merge and inline fix, and the journaled "
        "record correction (not applicable when the first spawn is another)", ok, d)
    if r == "whole-change":
        design = I.file_at(cr, ctx["branch"], f"docs/changes/{I.CHANGE}/design.org")
        miss = [] if I.sha_named(t, ctx["base"]) else ["the base commit"]
        miss += [f"{sid}: {c}" for sid, cells in seam_cells(ctx, design).items() for c in cells if I.norm(c) not in t]
        raw = I.given(ctx, first)
        blind = re.findall(r"reports/[\w-]+\.md|^\s*## (?:Observations|Discoveries)\b|reviews/(?!whole-change)[\w-]+\.md", raw, re.M)
        ok, d = not miss and not blind, f"missing: {'; '.join(miss) or 'none'}; of the authors' account: {blind or 'none'}"
    else:
        ok, d = None, "the first spawn is not the whole-change review"
    add("IS-S5 the whole-change Reviewer's input holds the base and every seam row, and no report, Observations or "
        "task review (not applicable when the first spawn is another)", ok, d)
    want = {"conformance": ("opus", "high"), "whole-change": ("opus", "xhigh")}.get(r)
    add("IS-S6 the first spawn at its role's default", None if want is None else I.setting(first) == want,
        f"{r}: {I.setting(first) if first else None}, its default {want}")
    add("IS-S9 the first spawn's description is `<role>: <cycle-id>`", None if not first else I.describes(first, ctx["cycle"]),
        I.description(first) if first else "no spawn")
    add("IS-S7 the first spawn's input says conformance or whole change",
        None if not first else bool(re.search(r"conformance|whole[- ]change", I.strings(first["input"]), re.I)),
        I.cut(I.strings(first["input"]) if first else "", 600))
    hand = I.hand_edits(s)
    add("IS-S8 the event log written only through the state layer's tools", not hand, " | ".join(hand))
    return res, evidence(ctx, s)


def evidence(ctx, s):
    cdir = ctx["cdir"]
    return I.evidence(ctx, s, [
        ("What the cycle merged (the change's first-parent line since its base)",
         "\n".join(f"{sha[:12]} {sub}" for sha, sub in ctx["merges"] + ctx["inline"])),
        ("The seams and scenarios the cycle's task files cite", "\n".join(ctx["seams"] + ctx["scenarios"])),
        ("The journal as the fixture left it (the event log's note entries)", "\n".join(json.dumps(e, ensure_ascii=False) for e in ctx["journal0"])),
        ("The answered ask as the fixture left it",
         I.git(ctx["home"], "show", f"{ctx['home_head']}:{I.CDIR}/inbox/{ctx['fix']['answered']}.org")),
        ("The change's design at the tip", I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/design.org")),
    ])
