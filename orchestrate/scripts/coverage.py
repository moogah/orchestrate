#!/usr/bin/env python3
"""Scenario coverage, computed from the specs and the tests (roadmap 2.1).

Reads every scenario of the org specs (`docs/specs/**/*.org`: a heading `Scenario: <title>`,
its capability the file's path under the specs directory without `.org`, and its optional
`:TEST:` property) and every citation in the code root's test files (`*-spec.el`, `*-test.el`,
`test-*.el`, `test_*.py`, `*_test.py`, `*.test.{ts,tsx,js,jsx,mjs}`, `*.spec.{…}`; never under
`node_modules` or through a symlink):

  (a)  an `it` / `describe` string ending `(Scenario: <cap> § <title>[; <cap> § <title>])`
  (b)  a comment `;; Scenario: <cap> § <title>`, the title possibly finished on the next
       comment line
  (a') an `ert-deftest` docstring line `Scenario: <cap> § '<title>'`
  (p)  a pytest function's or class's docstring line `Scenario: <cap> § <title>`, the title
       possibly followed by prose or finished on the next line (the longest run of words from
       its start that names a scenario)

A JS/TS test reads (a) from an `it` / `test` / `describe` string and (b) from a `//` or block
comment; one under `.fails` / `.failing` (the home's `test.pending-style`), `.skip`, `.todo` or `x…` is pending.

A citation naming a capability directory (`bash-parser`) resolves over its files.

A `:TEST:` property stands in for a citation the test cannot carry (templates/spec.md):
`none: <reason>`, or `<file>::"<start of the it string>"`, or `<file>::<ert test name>` (a
pytest test: `<file>::<function>` or `<file>::<Class>::<function>`); `:TEST+:` adds another.

Status per scenario, worst first: failed, not run (a run output was given and the test is
not in it), pending (`xit`, an `it` with no body, or PENDING in the output), cited (no run
output given), pass, none: <reason>, uncited. With `--output`, a raw test run's output, a log
or a verbose run: Buttercup lines join on the `it` string (one that a message or a newline in the
title splits over several lines is joined first), ERT lines on the test name, pytest `-v` lines
on the node id, Python unittest `-v` lines on the dotted id (`tests.test_cli.TestDownload.test_x`
read as `tests/test_cli.py::TestDownload::test_x`). An output whose summary counts tests of a
framework but holds no line per test (a compact report, pytest or unittest without -v) is refused,
naming its `Log:` path when it gives one; so is an output in which no reader finds a run.

Each scenario's row also lists the stand-ins its citing tests use (templates/spec.md § A stand-in's
citation): a comment or docstring line `Stand-in: <what>; proof: <test id>`, `...; proof: capture
<path>` or `...; minimal`, written in the test, in a describe or class around it, at the test file's
top level, or once at a definition (defun, defvar, a pytest fixture or helper …) of a test or support
file (under a test/, tests/, spec/, specs/, testing/ or t/ directory, a conftest.py, a *test-helper*.el)
that the test's text names, directly or through other definitions. The state of each: the proof
test's status, as a scenario's (failed, not run, pending, cited, pass); `capture` for a stored capture
whose file holds `Command`, `Date`, `Versions` and the output (an example or src block, or `Output`);
`minimal`; `unresolved`, with why. Not seen: a pytest fixture applied by autouse or usefixtures, or a
helper reached only through a macro's expansion. The stand-ins are printed after the summary, and in
`--json` as each row's `stand_ins`; the table and the summary line are as before.

`--intent docs/changes/<change>/intent.org` selects the change's scenarios: those the diff from its
`#+BASE:` touches, and those its `* Capabilities` names (`- <cap> § <title>: stated, not met`,
templates/intent.md; a parenthesis may follow), which is how a change opened from a workspace integration branch whose spec
edits lie before its base gets its own. A `--scenario` or intent name that matches no scenario is
listed, never dropped silently.

Run from a home above the code root (no `docs/specs` at the git root and no --root), the code
root is the resolved change's, from `home.py where`.

Usage:
  coverage.py [--root CODE_ROOT] [--specs DIR] [--tests DIR ...] [--output RUN_OUTPUT]
              [--capability ID] [--scenario 'CAP § TITLE' ...] [--since COMMIT]
              [--intent INTENT_ORG] [--uncited] [--json]
  coverage.py adopt-rows DESIGN_ORG [--root …] [--specs …] [--write]
      a change's legacy `* Scenario coverage` table -> `:TEST:` properties for its `none`
      rows and for rows naming a test that carries no citation; prints them, --write
      writes them into the spec files

Exit 0 always for the report; 1 on a refusal (bad arguments, git failure, a compact output).
"""

import argparse
import ast
import json
import os
import re
import subprocess
import sys

TEST_HEADS = {"it", "xit", "describe", "xdescribe", "ert-deftest"}
DEF_HEADS = {"defun", "cl-defun", "defmacro", "cl-defmacro", "defsubst", "cl-defsubst", "defvar",
             "defconst", "defvar-local", "defcustom", "define-inline"}
STATUS_ORDER = ["failed", "not run", "pending", "cited", "pass"]
STANDIN_ORDER = ["unresolved", "failed", "not run", "pending", "cited", "pass", "capture", "minimal"]
SKIP_DIRS = {"elpa", "eln-cache", "straight", "runtime", "node_modules", "venv", "site-packages"}


class Refusal(Exception):
    pass


# ---------------------------------------------------------------- specs

_ORG_HEADING = re.compile(r"^(\*+) (.*?)\s*$")
_PROP = re.compile(r"^\s*:(TEST\+?):\s*(.*?)\s*$")


class Scenario:
    def __init__(self, cap, title, path, line, end):
        self.cap, self.title, self.path, self.line, self.end = cap, title, path, line, end
        self.tests = []      # :TEST: values
        self.citations = []  # Citation


def read_specs(specs_dir):
    """[Scenario] of every org spec under SPECS_DIR."""
    out = []
    for dirpath, dirs, files in os.walk(specs_dir):
        dirs.sort()
        for f in sorted(files):
            if f.endswith(".org"):
                p = os.path.join(dirpath, f)
                cap = os.path.relpath(p, specs_dir)[:-4]
                with open(p, encoding="utf-8") as fh:
                    out.extend(scenarios_of(fh.read().split("\n"), cap, p))
    return out


def scenarios_of(lines, cap, path):
    heads, block = [], False
    for i, line in enumerate(lines):
        s = line.strip().lower()
        if s.startswith("#+begin_"):
            block = True
        elif s.startswith("#+end_"):
            block = False
        elif not block:
            m = _ORG_HEADING.match(line)
            if m:
                heads.append((i, len(m.group(1)), m.group(2)))
    out = []
    for k, (i, level, title) in enumerate(heads):
        if not title.startswith("Scenario: "):
            continue
        end = len(lines)
        for j, lv, _ in heads[k + 1:]:
            if lv <= level:
                end = j
                break
        sc = Scenario(cap, title[len("Scenario: "):], path, i + 1, end)
        if i + 1 < len(lines) and lines[i + 1].strip() == ":PROPERTIES:":
            j = i + 2
            while j < len(lines) and lines[j].strip() != ":END:":
                m = _PROP.match(lines[j])
                if m:
                    sc.tests.append(m.group(2))
                j += 1
        out.append(sc)
    return out


# ---------------------------------------------------------------- elisp lexer

class Form:
    def __init__(self, kind, line, parent):
        self.kind, self.line, self.parent = kind, line, parent
        self.name = None
        self.nargs = 0
        self.path = None  # a pytest Form's file, for its node id
        self.end = None   # its last line

    @property
    def pending(self):
        f = self
        while f:
            if f.kind in ("xit", "xdescribe"):
                return True
            f = f.parent
        return self.kind == "it" and self.nargs <= 1


_DELIM = set(" \t\n\r\f()[]\";'`,")


def scan_el(text):
    """([('string'|'comment', text, line, Form or None)], [Form]) for one elisp file."""
    return scan_el_full(text)[:2]


class Def:
    """A definition (defun, defmacro, defvar …) of a test or support file: a shared stand-in's home."""
    def __init__(self, kind, line, path=None):
        self.kind, self.line, self.path = kind, line, path
        self.name, self.end = None, None


def scan_el_full(text):
    """(events, forms, defs, {event index: the Def holding that comment}) for one elisp file."""
    events, forms, stack = [], [], []
    defs, comment_def = [], {}

    def current_def():
        for e in reversed(stack):
            if e.get("def"):
                return e["def"]
        return None
    i, n, line = 0, len(text), 1

    def current():
        for e in reversed(stack):
            if e["form"]:
                return e["form"]
        return None

    def element():
        if stack:
            stack[-1]["n"] += 1
            return stack[-1]["n"]
        return 0

    while i < n:
        c = text[i]
        if c == "\n":
            line += 1
            i += 1
        elif c in " \t\r\f":
            i += 1
        elif c == ";":
            j = text.find("\n", i)
            j = n if j < 0 else j
            d = current_def()
            if d:
                comment_def[len(events)] = d
            events.append(("comment", text[i:j], line, current()))
            i = j
        elif c == '"':
            j, buf, start = i + 1, [], line
            while j < n and text[j] != '"':
                if text[j] == "\\" and j + 1 < n:
                    if text[j + 1] == "\n":
                        line += 1
                    else:  # \n and \t as the runner prints them, so a title holding one matches its result
                        buf.append({"n": "\n", "t": "\t"}.get(text[j + 1], text[j + 1]))
                    j += 2
                    continue
                if text[j] == "\n":
                    line += 1
                buf.append(text[j])
                j += 1
            value = "".join(buf)
            k = element()
            top = stack[-1] if stack else None
            if top and top["form"] and k == 2 and top["form"].kind != "ert-deftest":
                top["form"].name = value
            events.append(("string", value, start, current()))
            i = j + 1
        elif c in "([":
            element()
            stack.append({"n": 0, "form": None, "line": line})
            i += 1
        elif c in ")]":
            if stack:
                e = stack.pop()
                if e["form"]:
                    e["form"].nargs = e["n"] - 1
                    e["form"].end = line
                if e.get("def"):
                    e["def"].end = line
            i += 1
        elif c in "'`":
            i += 1
        elif c == ",":
            i += 2 if i + 1 < n and text[i + 1] == "@" else 1
        elif c == "#" and i + 1 < n and text[i + 1] == "'":
            i += 2
        elif c == "?":
            i += 3 if i + 1 < n and text[i + 1] == "\\" else 2
            element()
        else:
            j = i
            while j < n and text[j] not in _DELIM:
                j += 2 if text[j] == "\\" else 1
            token = text[i:j]
            k = element()
            top = stack[-1] if stack else None
            if top and k == 1 and token in TEST_HEADS:
                top["form"] = Form(token, line, current())
                forms.append(top["form"])
            elif top and k == 1 and token in DEF_HEADS:
                top["def"] = Def(token, line)
                defs.append(top["def"])
            elif top and top["form"] and top["form"].kind == "ert-deftest" and k == 2:
                top["form"].name = token
            elif top and top.get("def") and k == 2:
                top["def"].name = token
            i = max(j, i + 1)
    return events, forms, defs, comment_def


# ---------------------------------------------------------------- citations

class Citation:
    def __init__(self, cap, title, path, line, form, shape, alt=None):
        self.cap, self.title, self.path, self.line, self.form, self.shape = cap, title, path, line, form, shape
        self.alt = alt or []  # other readings of a wrapped comment title, tried in order
        self.scenarios = []

    def where(self, root):
        return f"{os.path.relpath(self.path, root)}:{self.line}"


_CAP = r"[\w][\w/.-]*"
_A = re.compile(r"\(Scenarios?: (" + _CAP + r" § .+)\)\s*$", re.S)
_A_SPLIT = re.compile(r";\s+(?=" + _CAP + r" § )")
_A1 = re.compile(r"^Scenarios?: (" + _CAP + r") § '(.+)'\s*$")
_B = re.compile(r"^;+\s*Scenarios?: (" + _CAP + r") § (.+?)\s*$")


JS_EXTS = (".ts", ".tsx", ".js", ".jsx", ".mjs")
_JS_TEST = re.compile(r"\.(?:test|spec)(?:" + "|".join(re.escape(e) for e in JS_EXTS) + r")$")


def is_js(path):
    return path.endswith(JS_EXTS)


def test_files(root, dirs=None):
    found = []
    for base in dirs or [root]:
        for dirpath, ds, files in os.walk(base):  # never follows a symlinked directory
            ds[:] = sorted(d for d in ds if not d.startswith(".") and d not in SKIP_DIRS
                           and not os.path.islink(os.path.join(dirpath, d)))
            for f in sorted(files):
                if f.endswith(("-spec.el", "-test.el", "_test.py")) or (f.startswith("test-") and f.endswith(".el")) \
                        or (f.startswith("test_") and f.endswith(".py")) or _JS_TEST.search(f):
                    found.append(os.path.join(dirpath, f))
    return found


# ---------------------------------------------------------------- JS/TS lexer

# A Vitest/Jest test call: `it(`, `test(`, `describe(`, their `x`/`f` forms, and a chain of
# modifiers (`it.fails(`, `test.failing(`, `describe.skip(`, `it.concurrent.fails(`).
JS_TEST_HEADS = {"it": "it", "test": "it", "describe": "describe",
                 "xit": "xit", "xtest": "xit", "xdescribe": "xdescribe",
                 "fit": "it", "ftest": "it", "fdescribe": "describe"}
# Markers under which a test is pending: the home's `test.pending-style` (Vitest `fails`, Jest
# `failing`: green while the body fails, like pytest's xfail-strict) and the skipped forms.
JS_PENDING = {"fails", "failing", "skip", "todo"}
_JS_IDENT = re.compile(r"[A-Za-z_$][\w$]*")
_JS_CALL = re.compile(r"((?:\s*\.\s*[A-Za-z_$][\w$]*)*)\s*\(\s*")
# After one of these (or at the start), a `/` opens a regular expression, not a division.
_JS_REGEX_AFTER = set("(,=:[!&|?{};+-*%<>~^") | {"return", "typeof", "case", "do", "else", "in", "of",
                                                 "new", "delete", "void", "throw", "yield", "await"}


def _js_string(text, i, line):
    """(value, end index after the closing quote, line) of the quoted string at I ('...' or "...")."""
    q, j, buf, n = text[i], i + 1, [], len(text)
    while j < n and text[j] != q:
        if text[j] == "\\" and j + 1 < n:
            if text[j + 1] == "\n":
                line += 1
            else:
                buf.append({"n": "\n", "t": "\t"}.get(text[j + 1], text[j + 1]))
            j += 2
            continue
        if text[j] == "\n":  # an unterminated string: stop at the line's end
            break
        buf.append(text[j])
        j += 1
    return "".join(buf), j + 1, line


def scan_js(text):
    """([('string'|'comment', text, line, Form or None)], [Form]) for one JS/TS test file: the
    string literals (a template literal's text outside `${}`) and comments, each with the test
    call it lies in, and the test calls, named by their first argument when it is a literal."""
    events, forms = [], []
    stack = []  # {"form": Form or None, "tpl": bool}: one per open ( [ { and template ${
    i, n, line, prev = 0, len(text), 1, ""

    def current():
        for e in reversed(stack):
            if e["form"]:
                return e["form"]
        return None

    def template(i, line):
        """Scan template text from I to its closing backtick or a `${`: (value, i, line, opened)."""
        buf = []
        while i < n:
            c = text[i]
            if c == "\\" and i + 1 < n:
                buf.append(text[i + 1])
                line += text[i + 1] == "\n"
                i += 2
            elif c == "`":
                return "".join(buf), i + 1, line, False
            elif c == "$" and text.startswith("${", i):
                return "".join(buf), i + 2, line, True
            else:
                buf.append(c)
                line += c == "\n"
                i += 1
        return "".join(buf), i, line, False

    def emit_template(i, line):
        start = line
        value, i, line, opened = template(i, line)
        events.append(("string", value, start, current()))
        if opened:
            stack.append({"form": None, "tpl": True})
        return i, line

    while i < n:
        c = text[i]
        if c == "\n":
            line += 1
            i += 1
        elif c in " \t\r\f":
            i += 1
        elif text.startswith("//", i):
            j = text.find("\n", i)
            j = n if j < 0 else j
            events.append(("comment", text[i:j], line, current()))
            i = j
        elif text.startswith("/*", i):
            j = text.find("*/", i + 2)
            j = n if j < 0 else j + 2
            for k, part in enumerate(text[i:j].split("\n")):
                events.append(("comment", part, line + k, current()))
            line += text.count("\n", i, j)
            i = j
        elif c in "'\"":
            value, i, end = _js_string(text, i, line)
            events.append(("string", value, line, current()))
            line, prev = end, "str"
        elif c == "`":
            i, line = emit_template(i + 1, line)
            prev = "str"
        elif c == "/" and (prev == "" or prev in _JS_REGEX_AFTER):
            j, cls = i + 1, False
            while j < n and text[j] != "\n":
                if text[j] == "\\":
                    j += 2
                    continue
                if text[j] == "[":
                    cls = True
                elif text[j] == "]":
                    cls = False
                elif text[j] == "/" and not cls:
                    break
                j += 1
            i, prev = j + 1, "re"
            while i < n and (text[i].isalnum()):
                i += 1
        elif c in "([{":
            stack.append({"form": None, "tpl": False})
            i, prev = i + 1, c
        elif c in ")]}":
            e = stack.pop() if stack else None
            if e and e["tpl"] and c == "}":
                i, line = emit_template(i + 1, line)
                prev = "str"
                continue
            i, prev = i + 1, c
        else:
            m = _JS_IDENT.match(text, i)
            if not m:
                i, prev = i + 1, c
                continue
            word, j = m.group(0), m.end()
            after_dot = prev == "."
            prev = word
            i = j
            if after_dot or word not in JS_TEST_HEADS:
                continue
            call = _JS_CALL.match(text, j)
            if not call:
                continue
            mods = re.findall(r"[A-Za-z_$][\w$]*", call.group(1))
            if "each" in mods:  # `it.each(table)(name, …)`: the name is no literal of this call
                continue
            kind = JS_TEST_HEADS[word]
            if JS_PENDING.intersection(mods) and kind in ("it", "describe"):
                kind = "x" + kind
            form = Form(kind, line, current())
            form.nargs = 2
            forms.append(form)
            line += text.count("\n", j, call.end())
            i = call.end()
            stack.append({"form": form, "tpl": False})
            prev = "("
            if i < n and text[i] in "'\"":
                form.name, _, _ = _js_string(text, i, line)
            elif i < n and text[i] == "`":
                value, _, _, opened = template(i + 1, line)
                form.name = None if opened else value
    return events, forms


_JS_B = re.compile(r"^(?://+|/?\*+)\s*Scenarios?: (" + _CAP + r") § (.+?)\s*(?:\*/)?\s*$")


def js_citations(path, text):
    """([Citation], [Form]) of one JS/TS test file: (a) a test or describe string ending
    `(Scenario: <cap> § <title>)`, (b) a comment `// Scenario: <cap> § <title>` (or in a block
    comment), its title possibly finished on the next comment line."""
    events, forms = scan_js(text)
    out = []
    for k, (kind, value, line, form) in enumerate(events):
        if kind == "string":
            m = _A.search(value)
            if m:
                for part in _A_SPLIT.split(m.group(1)):
                    cap, _, title = part.partition(" § ")
                    out.append(Citation(cap, title.strip(), path, line, form, "a"))
            continue
        m = _JS_B.match(value.strip())
        if not m or m.group(1).endswith(".md"):
            continue
        title = m.group(2).rstrip(".")
        alt = []
        nxt = events[k + 1] if k + 1 < len(events) else None
        if nxt and nxt[0] == "comment" and nxt[2] == line + 1:
            rest = re.sub(r"^(?://+|/?\*+)\s*", "", nxt[1].strip())
            rest = re.sub(r"\s*\*/\s*$", "", rest)
            joined = m.group(2) + " " + rest
            alt = [joined[:e.start()] for e in re.finditer(r"\.(\s|$)", joined)] + [joined.rstrip(".")]
        out.append(Citation(m.group(1), title, path, line, form, "b", alt))
    return out, forms


_P = re.compile(r"^\s*Scenarios?: (" + _CAP + r") § (.+?)\s*$")


def py_citations(path, text):
    """([Citation], [Form]) of one pytest file: docstring citations of its functions and classes.
    A Form's name is its node id after the file (`Class::function`)."""
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return [], []
    out, forms = [], []

    def readings(rest, nxt):
        """The title's readings, longest first: each run of words from its start, over the line and
        the next, since prose follows the title after ` — `, `. ` or ` (` and a title wraps."""
        words = (rest + " " + (nxt or "").strip()).split()
        seen = []
        for k in range(len(words), 0, -1):
            c = " ".join(words[:k]).rstrip(" —.,;:(")
            if c and c not in seen:
                seen.append(c)
        return seen

    def walk(node, prefix, parent):
        for child in ast.iter_child_nodes(node):
            if not isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                continue
            form = Form("class" if isinstance(child, ast.ClassDef) else "def", child.lineno, parent)
            form.name, form.path = prefix + child.name, path
            form.end = getattr(child, "end_lineno", None)
            forms.append(form)
            doc = ast.get_docstring(child, clean=False)
            if doc:
                lines, first = doc.split("\n"), child.body[0].lineno
                for k, text_line in enumerate(lines):
                    m = _P.match(text_line)
                    if m:
                        r = readings(m.group(2), lines[k + 1] if k + 1 < len(lines) else None)
                        out.append(Citation(m.group(1), r[0], path, first + k, form, "p", r[1:]))
            walk(child, form.name + "::", form)

    walk(tree, "", None)
    return out, forms


def citations_in(path, text=None):
    """([Citation], [Form]) of one test file."""
    if text is None:
        with open(path, encoding="utf-8", errors="replace") as fh:
            text = fh.read()
    if path.endswith(".py"):
        return py_citations(path, text)
    if is_js(path):
        return js_citations(path, text)
    events, forms = scan_el(text)
    out = []
    for k, (kind, value, line, form) in enumerate(events):
        if kind == "string":
            m = _A.search(value)
            if m:
                for part in _A_SPLIT.split(m.group(1)):
                    cap, _, title = part.partition(" § ")
                    out.append(Citation(cap, title.strip(), path, line, form, "a"))
                continue
            for k2, text_line in enumerate(value.split("\n")):
                m = _A1.match(text_line)
                if m:
                    out.append(Citation(m.group(1), m.group(2), path, line + k2, form, "a'"))
        else:
            m = _B.match(value.strip())
            if not m or m.group(1).endswith(".md"):
                continue
            title = m.group(2).rstrip(".")
            alt = []
            nxt = events[k + 1] if k + 1 < len(events) else None
            if nxt and nxt[0] == "comment" and nxt[2] == line + 1:
                joined = m.group(2) + " " + re.sub(r"^;+\s*", "", nxt[1].strip())
                alt = [joined[:e.start()] for e in re.finditer(r"\.(\s|$)", joined)] + [joined.rstrip(".")]
            out.append(Citation(m.group(1), title, path, line, form, "b", alt))
    return out, forms


def resolve(citations, scenarios):
    """Attach each citation to the scenarios it names; return the unresolved ones."""
    index = {}
    for sc in scenarios:
        index.setdefault(sc.title, []).append(sc)

    def find(cap, title):
        return [sc for sc in index.get(title, []) if sc.cap == cap or sc.cap.startswith(cap + "/")]

    unresolved = []
    for c in citations:
        hits = find(c.cap, c.title)
        for t in c.alt:
            if hits:
                break
            hits = find(c.cap, t)
            if hits:
                c.title = t
        c.scenarios = hits
        for sc in hits:
            sc.citations.append(c)
        if not hits:
            unresolved.append(c)
    return unresolved


# ---------------------------------------------------------------- stand-ins

# A stand-in's citation (templates/spec.md § A stand-in's citation): one comment, or a docstring
# line, beside the stand-in or once at the definition the tests share:
#   Stand-in: <what>; proof: <test id>
#   Stand-in: <what>; proof: capture <path>
#   Stand-in: <what>; minimal
_STANDIN = re.compile(r"^\s*(?:;+|#+)?\s*Stand-in:\s*(.*?)\s*$")
_STANDIN_TAIL = re.compile(r"^(?P<what>.*?)\s*;\s*(?:proof:\s*(?P<proof>\S.*?)|(?P<minimal>minimal))\s*\.?$")
SUPPORT_DIRS = {"test", "tests", "spec", "specs", "testing", "t"}
CAPTURE_FIELDS = ("command", "date", "versions")


class StandIn:
    def __init__(self, text, path, line):
        self.text, self.path, self.line = text, path, line
        self.form = None   # the test Form (or describe / class) it stands in, when local
        self.owner = None  # the Def it is written in, when shared
        m = _STANDIN_TAIL.match(text)
        self.what = (m.group("what") if m else text).strip()
        self.minimal = bool(m and m.group("minimal"))
        self.proof = m.group("proof").strip() if m and m.group("proof") else None
        self.malformed = m is None or not self.what

    def where(self, root):
        return f"{os.path.relpath(self.path, root)}:{self.line}"


def support_files(root, dirs=None, known=()):
    """The .el and .py files of test support the test files may share stand-ins from: those under a
    directory named test, tests, spec, specs, testing or t, a conftest.py, and a *test-helper*.el;
    every .el and .py file of a --tests directory. Test files themselves are in KNOWN."""
    found, known = [], set(known)
    for base in dirs or [root]:
        for dirpath, ds, files in os.walk(base):
            ds[:] = sorted(d for d in ds if not d.startswith(".") and d not in SKIP_DIRS)
            parts = set(os.path.relpath(dirpath, root).split(os.sep))
            for f in sorted(files):
                p = os.path.join(dirpath, f)
                if p in known or not f.endswith((".el", ".py")):
                    continue
                if dirs or parts & SUPPORT_DIRS or f == "conftest.py" or ("test-helper" in f and f.endswith(".el")):
                    found.append(p)
    return found


def _py_defs(path, text):
    """[Def] of a Python file's functions and classes (with their ranges), and its test Forms."""
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return []
    out = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            d = Def("class" if isinstance(node, ast.ClassDef) else "def", node.lineno, path)
            d.name, d.end = node.name, getattr(node, "end_lineno", node.lineno)
            out.append(d)
    return out


def _is_test_form(f):
    last = (f.name or "").split("::")[-1]
    if f.kind in ("def", "class"):
        return last.startswith("test") or last.startswith("Test")
    return True


def _attach_above(si, lines, i, defs, tests, mark, may_own):
    """A stand-in's comment on the line(s) directly above a definition belongs to it, as one inside it
    does: past the comment lines that follow it and, in Python, the decorators, the next line starts a
    definition. A test there takes the stand-in as its own; another definition owns it for the tests
    that use it."""
    j = i + 1
    while j <= len(lines) and lines[j - 1].lstrip().startswith(mark):
        j += 1
    if mark == "#":
        while j <= len(lines) and lines[j - 1].lstrip().startswith("@"):
            j += 1
    test = next((f for f in tests if f.line == j), None)
    if test:
        si.form = test
        return
    d = next((d for d in defs if d.line == j and may_own(d)), None)
    if d:
        si.owner = d


def standins_in(path, text, forms):
    """([StandIn], [Def]) of one file: each stand-in with the test form or the definition it is in."""
    out, defs = [], []
    lines = text.split("\n")
    if path.endswith(".py"):
        defs = _py_defs(path, text)
        tests = [f for f in forms if f.end and _is_test_form(f)]
        for i, line in enumerate(lines, 1):
            m = _STANDIN.match(line)
            if not m:
                continue
            si = StandIn(m.group(1), path, i)
            inner = max((d for d in defs if d.line <= i <= d.end), key=lambda d: d.line, default=None)
            if inner and not any(f.line == inner.line for f in tests) and inner.kind == "def":
                si.owner = inner
            else:
                si.form = max((f for f in tests if f.line <= i <= f.end), key=lambda f: f.line, default=None)
            if not si.owner and not si.form:
                _attach_above(si, lines, i, defs, tests, "#", lambda d: d.kind == "def")
            out.append(si)
        defs = [d for d in defs if not any(f.line == d.line and _is_test_form(f) for f in forms)]
        return out, defs
    events, forms_el, defs, comment_def = scan_el_full(text)
    for d in defs:
        d.path = path
    for k, (kind, value, line, form) in enumerate(events):
        if kind != "comment":
            continue
        m = _STANDIN.match(value.strip())
        if not m:
            continue
        si = StandIn(m.group(1), path, line)
        d = comment_def.get(k)
        if d and (form is None or d.line > form.line):
            si.owner = d
        else:
            si.form = form
        if not si.owner and not si.form:
            el_tests = [f for f in forms_el if f.line] if forms_el else []
            _attach_above(si, lines, line, defs, el_tests, ";", lambda d: True)
        out.append(si)
    return out, defs


def _mentions(name, text, el):
    if not name:
        return False
    edge = r"[\w-]" if el else r"\w"
    return re.search(rf"(?<!{edge}){re.escape(name)}(?!{edge})", text) is not None


class StandIns:
    """Every stand-in of the test and support files, and how to find those a test uses."""
    def __init__(self, root, test_paths, support_paths, forms_of):
        self.root, self.forms_of = root, forms_of
        self.local, self.shared, self.texts, self.defs = {}, {}, {}, []
        for p in list(test_paths) + list(support_paths):
            with open(p, encoding="utf-8", errors="replace") as fh:
                text = fh.read()
            if "Stand-in:" not in text and p not in test_paths:
                defs = (scan_el_full(text)[2] if p.endswith(".el") else _py_defs(p, text))
                for d in defs:
                    d.path = p
                self.texts[p] = text.split("\n")
                self.defs.extend(defs)
                continue
            self.texts[p] = text.split("\n")
            sis, defs = standins_in(p, text, forms_of(p) if p in test_paths else
                                    (py_citations(p, text)[1] if p.endswith(".py") else []))
            self.defs.extend(defs)
            for si in sis:
                if si.owner:
                    self.shared.setdefault(si.owner.name, []).append(si)
                else:
                    self.local.setdefault(p, []).append(si)
        self.by_name = {}
        for d in self.defs:
            if d.name:
                self.by_name.setdefault(d.name, []).append(d)
        # Only definitions that lead to a shared stand-in, directly or through others, are looked for.
        self.reach = set(self.shared)
        grew = bool(self.reach)
        while grew:
            grew = False
            for d in self.defs:
                if d.name and d.name not in self.reach and any(
                        _mentions(n, self._text(d.path, d.line, d.end), d.path.endswith(".el")) for n in self.reach):
                    self.reach.add(d.name)
                    grew = True

    def _text(self, path, start, end, skip=()):
        lines = self.texts.get(path, [])
        keep = [lines[i - 1] for i in range(start, (end or start) + 1)
                if 0 < i <= len(lines) and not any(a <= i <= b for a, b in skip)]
        return "\n".join(keep)

    def _names_used(self, text, el):
        """The names of definitions holding a shared stand-in that TEXT uses, directly or through
        other definitions it uses (transitively)."""
        seen, todo, found = set(), [text], set()
        while todo:
            t = todo.pop()
            for name in self.reach:
                ds = self.by_name.get(name, [])
                if name in seen or not _mentions(name, t, el):
                    continue
                seen.add(name)
                if name in self.shared:
                    found.add(name)
                for d in ds:
                    todo.append(self._text(d.path, d.line, d.end))
        return found

    def of_form(self, form, path):
        """[(StandIn, via)] a test form uses: those written in it or in a describe or class around it,
        those at its file's top level, and the shared ones of each definition it or they use."""
        if form is None:
            return [(si, None) for si in self.local.get(path, []) if si.form is None]
        chain, f = [], form
        while f:
            chain.append(f)
            f = f.parent
        lines = {f.line for f in chain}  # forms are matched by line: each scan makes its own objects
        out = [(si, None) for si in self.local.get(path, []) if si.form is None or si.form.line in lines]
        el = path.endswith(".el")
        text = []
        forms = self.forms_of(path)
        for f in chain:
            if f.end is None:
                continue
            inner = [(g.line, g.end) for g in forms if g is not f and g.end and g.parent is f
                     and g not in chain and g.kind in ("it", "xit", "describe", "xdescribe", "ert-deftest", "def", "class")]
            text.append(self._text(path, f.line, f.end, inner if f is not form else ()))
        for name in sorted(self._names_used("\n".join(text), el) if self.reach else ()):
            out.extend((si, name) for si in self.shared[name])
        return out


def capture_state(path, root, near):
    """("capture", None) for a stored capture in form, else ("unresolved", why)."""
    cands = [os.path.join(root, path), os.path.join(os.path.dirname(near), path)]
    found = next((c for c in cands if os.path.isfile(c)), None)
    if not found:
        return "unresolved", f"capture {path}: no such file"
    with open(found, encoding="utf-8", errors="replace") as fh:
        text = fh.read()
    missing = [f for f in CAPTURE_FIELDS
               if not re.search(rf"^\s*(?:-\s*)?{f}s?\s*::?\s*\S", text, re.M | re.I)]
    block = re.search(r"^\s*#\+begin_(?:example|src)[^\n]*\n(.*?)^\s*#\+end_", text, re.M | re.S | re.I) \
        or re.search(r"^```[^\n]*\n(.*?)^```", text, re.M | re.S)
    if not ((block and block.group(1).strip())
            or re.search(r"^\s*(?:-\s*)?output\s*::?\s*\S", text, re.M | re.I)):
        missing.append("output")
    if missing:
        return "unresolved", f"capture {path}: no {', '.join(missing)}"
    return "capture", None


def standin_state(si, root, run, files_by_name, forms_of):
    """(state, why) of a stand-in's proof."""
    if si.malformed:
        return "unresolved", "not `<what>; proof: <test>`, `<what>; proof: capture <path>` or `<what>; minimal`"
    if si.minimal:
        return "minimal", None
    if si.proof.startswith("capture "):
        return capture_state(si.proof[len("capture "):].strip(), root, si.path)
    form, why = resolve_test_prop(si.proof, files_by_name, forms_of)
    if form is None:
        return "unresolved", why
    return citation_status(form, run), None


# ---------------------------------------------------------------- run output

_ANSI = re.compile(r"\x1b\[[0-9;]*m")
_ERT = re.compile(r"^\s*(passed|FAILED|failed|skipped)\s+\d+/\d+\s+(\S+)")
# Buttercup's final line for an `it`: green pass, yellow pending, red failed (the failure
# message follows in red, not the word FAILED); without colours, the words decide.
_COLOURED = re.compile(r"^\x1b\[(3[123])m\s*(.*?)\x1b\[0m.*\(\d[\d.]*(?:ms|s|m)\)\s*$", re.S)
_COLOUR = {"32": "pass", "33": "pending", "31": "failed"}
# A spec `buttercup-skip` cancelled prints `!! CANCELLED !! <reason>` before its time: pending.
_BUTTER = re.compile(r"^\s+(.*?)\s+(?:(PENDING|FAILED|SKIPPED)\s+|(!! CANCELLED !!) .*)?\((\d[\d.]*(?:ms|s|m))\)\s*$")
# A message the spec printed (a `load`'s "Loading …", a library's warning, on one line or several)
# lands after the title and pushes the time to a line of its own: the title's line is the last
# indented one before it.
_TIME_ONLY = re.compile(r"^\s*(?:(?:PENDING|FAILED|SKIPPED)\s+)?\(\d[\d.]*(?:ms|s|m)\)\s*$")
# A spec that quits a reader in batch (C-g in a keyboard macro) prints the bell and "Quit" before its time.
_QUIT = re.compile(r"^(?:\x07|Quit)+")
_PYTEST = re.compile(r"^(\S+?\.py)::(\S+?)(?:\[[^\]]*\])?\s+(PASSED|FAILED|ERROR|SKIPPED|XFAIL|XPASS)\b")
# unittest -v: `test_x (pkg.mod.Class.test_x) ... ok` (Python 3.11 on; before, the id ends at the class);
# a test with a docstring prints its first line on the next line, with the status after it.
_UNITTEST = re.compile(r"^(\w+) \(([\w.]+)\)(?: \.\.\. (.*))?$")
_UNITTEST_STATUS = re.compile(r"^.* \.\.\. (ok|FAIL|ERROR|skipped\b.*|expected failure|unexpected success)$")
_UNITTEST_WORD = {"ok": "pass", "FAIL": "failed", "ERROR": "failed", "expected failure": "pending",
                  "unexpected success": "failed"}
_SUMMARIES = {"Buttercup": re.compile(r"^Ran (\d+) (?:out of \d+ )?specs?\b", re.M),
              "ERT": re.compile(r"^Ran (\d+) tests?,", re.M),
              "unittest": re.compile(r"^Ran (\d+) tests? in [\d.]+s$", re.M),
              "pytest": re.compile(r"^=+ .*?\b(\d+) (?:passed|failed|errors?|skipped|xfailed|xpassed)\b.* in [\d.]+s", re.M)}
_SPLIT_MAX = 20  # lines a coloured title may span


class Run:
    """A run output's results: {it string: {status}}, {ert name: {status}}, {(file, node): {status}}
    and the it lines a message split ({title and message: {status}}, read by prefix)."""
    def __init__(self):
        self.it, self.ert, self.py, self.glued = {}, {}, {}, {}
        self.ut = 0  # unittest lines read (their results go in self.py, keyed as pytest's)
        self.ran = {}  # framework -> the count its summary line gives
        self.log = None

    def tables(self):
        return {"Buttercup": self.it or self.glued, "ERT": self.ert, "pytest": self.py, "unittest": self.ut}


def parse_output(text):
    """Run from a raw test run's output."""
    run = Run()
    word = {"passed": "pass", "FAILED": "failed", "failed": "pending", "skipped": "pending",
            None: "pass", "PENDING": "pending", "SKIPPED": "pending",
            "PASSED": "pass", "XPASS": "pass", "ERROR": "failed", "XFAIL": "pending"}
    plain = _ANSI.sub("", text)
    for name, rx in _SUMMARIES.items():
        counts = [int(m.group(1)) for m in rx.finditer(plain)]
        if counts:
            run.ran[name] = sum(counts)
    m = re.search(r"^\s*Log: (\S.*?)\s*$", plain, re.M)
    run.log = m and m.group(1)
    lines = text.split("\n")
    prev, i = "", 0
    while i < len(lines):
        seg = lines[i].split("\r")[-1]
        i += 1
        if re.match(r"^\x1b\[3[123]m", seg) and "\x1b[0m" not in seg:  # a title holding newlines
            k = i
            while k < len(lines) and k - i < _SPLIT_MAX and "\x1b[0m" not in lines[k]:
                k += 1
            if k < len(lines) and "\x1b[0m" in lines[k]:
                seg = "\n".join([seg] + lines[i:k + 1])
                i = k + 1
        line = _ANSI.sub("", seg)
        m = _ERT.match(line)
        if m:
            run.ert.setdefault(m.group(2), set()).add(word[m.group(1)])
            continue
        m = _PYTEST.match(line)
        if m:
            run.py.setdefault((m.group(1), m.group(2)), set()).add(word[m.group(3)])
            continue
        m = _UNITTEST.match(line)
        if m:
            status = m.group(3)
            if status is None and i < len(lines):  # the docstring's line carries the status
                n = _UNITTEST_STATUS.match(_ANSI.sub("", lines[i]))
                if n:
                    status, i = n.group(1), i + 1
            key = _unittest_key(m.group(1), m.group(2))
            if status is not None and key:
                st = "pending" if status.startswith("skipped") else _UNITTEST_WORD.get(status)
                if st:
                    run.py.setdefault(key, set()).add(st)
                    run.ut += 1
                    continue
        m = _COLOURED.match(seg)
        if m:
            run.it.setdefault(m.group(2), set()).add(_COLOUR[m.group(1)])
            continue
        bare = _QUIT.sub("", line)
        if _TIME_ONLY.match(bare) and prev:
            m = _BUTTER.match(prev + bare)
            if m:
                run.glued.setdefault(m.group(1), set()).add("pending" if m.group(3) else word[m.group(2)])
            prev = ""
            continue
        m = _BUTTER.match(line)
        if m:
            run.it.setdefault(m.group(1), set()).add("pending" if m.group(3) else word[m.group(2)])
            prev = ""
        elif re.match(r"^\s+\S", line):
            prev = line
    return run


def _unittest_key(name, dotted):
    """(file, node) as pytest names it, from unittest's test name and dotted id: `pkg/mod.py`,
    `Class::name`. None when the id holds no module and class."""
    parts = dotted.split(".")
    if parts[-1] == name:
        parts = parts[:-1]
    if len(parts) < 2:
        return None
    return "/".join(parts[:-1]) + ".py", f"{parts[-1]}::{name}"


def read_output(path):
    """Run from the file at PATH; a Refusal when a framework's summary counts tests and the file
    holds no line for any of them (a compact report: every citation would read "not run")."""
    with open(path, encoding="utf-8", errors="replace") as fh:
        run = parse_output(fh.read())
    tables = run.tables()
    bare = [name for name, n in run.ran.items() if n and not tables[name]]
    if bare:
        where = f"the run's log, {run.log}," if run.log else "the run's log"
        raise Refusal(f"{path} counts {' and '.join(bare)} tests but holds no line per test (a compact "
                      f"report, or pytest or unittest without -v); give --output {where} or a verbose run")
    if not run.ran and not any(tables.values()):
        raise Refusal(f"{path} holds no test run any reader finds (Buttercup, ERT, pytest -v, unittest -v): "
                      f"every citation would read \"not run\"; give --output a raw run's output")
    return run


def worst(statuses):
    for s in STATUS_ORDER:
        if s in statuses:
            return s
    return None


def citation_status(form, run):
    if form is None:
        return "cited"
    if form.pending:
        return "pending"
    if run is None or form.kind in ("describe", "xdescribe", "class") or form.name is None:
        return "cited"
    if form.kind == "def":  # a node id from pytest's rootdir: the file matches by its tail
        found = set()
        for (f, node), st in run.py.items():
            if node == form.name and (form.path == f or form.path.endswith(os.sep + f)):
                found |= st
    elif form.kind == "ert-deftest":
        found = run.ert.get(form.name)
    else:
        found = run.it.get(form.name)
        if not found:  # a line a message split: the title alone, or the title then the message with no space between
            n = len(form.name)
            found = set().union(*[st for k, st in run.glued.items()
                                  if k.startswith(form.name) and (len(k) == n or not k[n].isspace())])
    return worst(found) if found else "not run"


# ---------------------------------------------------------------- :TEST: rows

_ROW = re.compile(r'^(.+?)::(?:"(.*)"|(\S+))$')


def resolve_test_prop(value, files_by_name, forms_of):
    """A :TEST: `<file>::"<it prefix>"` or `<file>::<ert name>` -> (Form, path) or (None, why)."""
    m = _ROW.match(value)
    if not m:
        return None, "not <file>::\"<it string>\" or <file>::<ert name>"
    ref, prefix, name = m.group(1), m.group(2), m.group(3)
    if prefix is not None:
        prefix = prefix.rstrip(" …").rstrip(".")
    paths = [p for p in files_by_name.get(os.path.basename(ref), []) if p.endswith(ref)]
    if len(paths) != 1:
        return None, f"{ref}: {len(paths)} test files match"
    for f in forms_of(paths[0]):
        if prefix is not None and f.kind in ("it", "xit") and f.name and f.name.startswith(prefix):
            return f, paths[0]
        if name is not None and f.kind in ("ert-deftest", "def") and f.name == name:
            return f, paths[0]
    return None, f"no test in {ref} matches"


# ---------------------------------------------------------------- since

def touched_lines(root, specs_dir, since):
    """{abs spec path: set(line numbers)} the diff from SINCE to the working tree touches."""
    rel = os.path.relpath(specs_dir, root)
    r = subprocess.run(["git", "-C", root, "diff", "-U0", since, "--", rel], capture_output=True, text=True)
    if r.returncode:
        raise Refusal("git diff failed: " + r.stderr.strip())
    # A line counts when it carries text: an added blank line or rule at a scenario's end (a
    # requirement appended after it) does not touch it. A pure deletion touches the line before it.
    out, path, new_line = {}, None, 0
    for line in r.stdout.split("\n"):
        if line.startswith("+++ "):
            path = None if line[4:] == "/dev/null" else os.path.join(root, line[6:])
            continue
        if line.startswith("--- "):
            continue
        m = re.match(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@", line)
        if m and path:
            new_line, count = int(m.group(1)), int(m.group(2) or 1)
            if not count:
                out.setdefault(path, set()).add(new_line)
                new_line += 1
            continue
        if line.startswith("+") and path:
            if line[1:].strip() not in ("", "-----"):
                out.setdefault(path, set()).add(new_line)
            new_line += 1
    r = subprocess.run(["git", "-C", root, "ls-files", "--others", "--exclude-standard", "--", rel],
                       capture_output=True, text=True)
    for f in r.stdout.split():
        out[os.path.join(root, f)] = None  # whole file
    return out


def in_since(sc, touched):
    if sc.path not in touched:
        return False
    lines = touched[sc.path]
    return lines is None or any(sc.line <= ln <= sc.end for ln in lines)


# ---------------------------------------------------------------- intent

_NAMED = re.compile(r"^- (\S+) § (.+?): stated, not met(?: \([^()]*\))?\s*$")


def intent_scope(path):
    """(base, [(cap, title)]): the intent's #+BASE: and the scenarios its * Capabilities names as
    stated, not met. A list item's indented continuation lines are joined to it."""
    try:
        text = open(path, encoding="utf-8").read()
    except OSError as e:
        raise Refusal(f"cannot read the intent {path}: {e.strerror}")
    m = re.search(r"^#\+BASE:\s*([0-9a-fA-F]{7,40})", text, re.M)
    if not m:
        raise Refusal(f"{path} has no #+BASE: line")
    items, inside = [], False
    for line in text.split("\n"):
        if line.startswith("* "):
            inside = line.strip() == "* Capabilities"
        elif inside and line.startswith("- "):
            items.append(line)
        elif inside and items and line.startswith("  ") and line.strip():
            items[-1] += " " + line.strip()
        elif inside and not line.strip():
            items.append("")
    named = [(n.group(1), n.group(2)) for n in map(_NAMED.match, items) if n]
    return m.group(1), named


# ---------------------------------------------------------------- report

def compute(root, specs_dir, tests=None, output=None):
    scenarios = read_specs(specs_dir)
    files = test_files(root, tests)
    files_by_name, forms_cache, citations = {}, {}, []
    for p in files:
        files_by_name.setdefault(os.path.basename(p), []).append(p)
        cs, forms = citations_in(p)
        forms_cache[p] = forms
        citations.extend(cs)
    unresolved = resolve(citations, scenarios)
    run = read_output(output) if output else None
    rows, bad_props = [], []

    def forms_of(p):
        if p not in forms_cache:
            forms_cache[p] = citations_in(p)[1]
        return forms_cache[p]

    standins = StandIns(root, files, support_files(root, tests, files), forms_of)

    def standins_of(form, path, acc):
        for si, via in standins.of_form(form, path):
            key = (si.path, si.line)
            if key in acc:
                continue
            state, why = standin_state(si, root, run, files_by_name, forms_of)
            acc[key] = {"stand_in": si.what, "citation": si.text, "state": state, "where": si.where(root)}
            if via:
                acc[key]["via"] = via
            if why:
                acc[key]["why"] = why

    for sc in scenarios:
        statuses, cites = [], []
        acc = {}
        for c in sc.citations:
            statuses.append(citation_status(c.form, run))
            cites.append(c.where(root))
            standins_of(c.form, c.path, acc)
        none = None
        for value in sc.tests:
            if value.startswith("none:"):
                none = value
                continue
            form, path = resolve_test_prop(value, files_by_name, forms_of)
            if form is None:
                bad_props.append((sc, value, path))
                continue
            statuses.append(citation_status(form, run))
            cites.append(f"{os.path.relpath(path, root)}:{form.line} (:TEST:)")
            standins_of(form, path, acc)
        status = worst(statuses) or none or "uncited"
        rows.append({"capability": sc.cap, "scenario": sc.title, "status": status,
                     "citations": cites, "spec": f"{os.path.relpath(sc.path, root)}:{sc.line}",
                     "stand_ins": list(acc.values()), "_sc": sc})
    return rows, unresolved, bad_props


def org_cell(s):
    return s.replace("|", "\\vert{}")


def print_report(rows, unresolved, bad_props, root, unmatched=()):
    counts = {}
    for r in rows:
        key = "none" if r["status"].startswith("none:") else r["status"]
        counts[key] = counts.get(key, 0) + 1
    print("| capability | scenario | status | citations |")
    print("|-")
    for r in rows:
        print(f"| {org_cell(r['capability'])} | {org_cell(r['scenario'])} | {org_cell(r['status'])} | "
              f"{org_cell(', '.join(r['citations']))} |")
    order = STATUS_ORDER + ["none", "uncited"]
    # A change with no scenario gets a whole line, no dangling colon (R5-8: `0 scenarios: `).
    print(f"\n{len(rows)} scenarios" + (": " + ", ".join(f"{counts[k]} {k}" for k in order if k in counts)
                                       if rows else ""))
    if bad_props:
        print(f"\n:TEST: properties that resolve to no test ({len(bad_props)}):")
        for sc, value, why in bad_props:
            print(f"  {os.path.relpath(sc.path, root)}:{sc.line} {value}  ({why})")
    if unresolved:
        print(f"\nCitations that resolve to no scenario ({len(unresolved)}):")
        for c in unresolved:
            print(f"  {c.where(root)} ({c.shape}) {c.cap} § {c.title}")
    if unmatched:
        print(f"\nNamed scenarios that match no scenario ({len(unmatched)}):")
        for cap, title in unmatched:
            print(f"  {cap} § {title}")
    with_si = [r for r in rows if r.get("stand_ins")]
    if with_si:
        n = sum(len(r["stand_ins"]) for r in with_si)
        states = {}
        for r in with_si:
            for x in r["stand_ins"]:
                states[x["state"]] = states.get(x["state"], 0) + 1
        order = STANDIN_ORDER + sorted(k for k in states if k not in STANDIN_ORDER)
        print(f"\nStand-ins of the scenarios' tests ({n} in {len(with_si)} scenarios: "
              + ", ".join(f"{states[k]} {k}" for k in order if k in states) + "):")
        for r in with_si:
            print(f"  {r['capability']} § {r['scenario']}")
            for x in sorted(r["stand_ins"], key=lambda x: STANDIN_ORDER.index(x["state"])
                            if x["state"] in STANDIN_ORDER else 0):
                extra = (f" via {x['via']}" if x.get("via") else "") + (f" ({x['why']})" if x.get("why") else "")
                print(f"    {x['state']}: {x['stand_in']} | {x['citation']} | {x['where']}{extra}")


# ---------------------------------------------------------------- adopt-rows

def coverage_rows(design_text):
    """[(scenario cell, kind, test, note)] of a design.org `* Scenario coverage` table."""
    rows, inside = [], False
    for line in design_text.split("\n"):
        if re.match(r"^\* ", line):
            inside = line.strip() == "* Scenario coverage"
            continue
        if inside and line.startswith("|") and not line.startswith("|-"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 4 and cells[0] != "scenario":
                rows.append(tuple(cells[:4]))
    return rows


def row_tests(cell):
    """The tests a coverage-table cell names, as :TEST: values. Two cell shapes:
    `=a.el::"x"=, =::"y"=` and `=a.el= "x"; =b.el= "y"` (an empty file part repeats the last)."""
    cell = cell.replace("\\vert{}", "|")
    tokens = re.finditer(r'(?:^|(?<=[\s,;(]))([=~])(.+?)\1(?=$|[\s,.;)])|"([^"]*)"', cell)
    out, last_file = [], None
    for m in tokens:
        if m.group(3) is not None:
            if last_file:
                out.append(f'{last_file}::"{m.group(3)}"')
            continue
        body = m.group(2)
        f, sep, rest = body.partition("::")
        if sep:
            f = f.strip() or last_file
            last_file = f
            out.append(f"{f}::{rest.strip()}")
        elif body.endswith(".el"):
            last_file = body
    return out

def adopt_rows(design_path, root, specs_dir, tests=None, write=False):
    with open(design_path, encoding="utf-8") as fh:
        rows = coverage_rows(fh.read())
    scenarios = read_specs(specs_dir)
    citations = []
    for p in test_files(root, tests):
        citations.extend(citations_in(p)[0])
    resolve(citations, scenarios)
    by_key = {}
    for sc in scenarios:
        by_key.setdefault(sc.title, []).append(sc)
    props, problems = [], []
    for cell, kind, test, note in rows:
        cap, _, title = cell.partition(" § ")
        hits = [sc for sc in by_key.get(title.replace("\\vert{}", "|"), [])
                if sc.cap == cap or sc.cap.startswith(cap + "/")]
        if len(hits) != 1:
            problems.append(f"{cell}: {len(hits)} scenarios match")
            continue
        sc = hits[0]
        if sc.citations or sc.tests:
            continue
        if kind == "none":
            props.append((sc, ["none: " + note.replace("\\vert{}", "|")]))
        elif row_tests(test):
            props.append((sc, row_tests(test)))
        else:
            problems.append(f"{cell}: kind {kind!r} with no test")
    for sc, values in props:
        print(f"{os.path.relpath(sc.path, root)}:{sc.line}  {sc.cap} § {sc.title}")
        for k, v in enumerate(values):
            print(f"    :TEST{'+' if k else ''}: {v}")
    for p in problems:
        print("PROBLEM " + p)
    print(f"{len(props)} properties" + (", written" if write else " (dry run; --write writes them)"))
    if write:
        by_file = {}
        for sc, values in props:
            by_file.setdefault(sc.path, []).append((sc.line, values))
        for path, items in by_file.items():
            with open(path, encoding="utf-8") as fh:
                lines = fh.read().split("\n")
            for line, values in sorted(items, reverse=True):
                lines[line:line] = ([":PROPERTIES:"] + [f":TEST{'+' if k else ''}: {v}" for k, v in enumerate(values)]
                                    + [":END:"])
            with open(path, "w", encoding="utf-8") as fh:
                fh.write("\n".join(lines))
    return 0


# ---------------------------------------------------------------- main

def _git_root(start):
    r = subprocess.run(["git", "-C", start, "rev-parse", "--show-toplevel"], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else os.path.abspath(start)


def _where_code_root():
    """The resolved change's code root by `home.py where` from here (a home above it), or None."""
    home = os.path.join(os.path.dirname(os.path.abspath(__file__)), "home.py")
    r = subprocess.run([sys.executable, home, "where"], capture_output=True, text=True)
    try:
        return json.loads(r.stdout).get("code_root")
    except (ValueError, AttributeError):
        return None


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    verb = argv.pop(0) if argv and argv[0] == "adopt-rows" else None
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    if verb:
        ap.add_argument("design")
        ap.add_argument("--write", action="store_true")
    ap.add_argument("--root")
    ap.add_argument("--specs")
    ap.add_argument("--tests", action="append")
    ap.add_argument("--output")
    ap.add_argument("--capability")
    ap.add_argument("--scenario", action="append", help="'<capability> § <title>'; repeatable")
    ap.add_argument("--since")
    ap.add_argument("--intent", help="a change's intent.org: its #+BASE: and its named scenarios")
    ap.add_argument("--uncited", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    root = os.path.abspath(args.root or _git_root("."))
    from_where = None
    if not args.root and not args.specs and not os.path.isdir(os.path.join(root, "docs", "specs")):
        from_where = _where_code_root()
        root = os.path.abspath(from_where) if from_where else root
    specs = os.path.abspath(args.specs or os.path.join(root, "docs", "specs"))
    tests = [os.path.join(root, t) for t in args.tests] if args.tests else None
    try:
        if not os.path.isdir(specs):
            hint = "" if args.root or args.specs or from_where else \
                "; from a home, `home.py where` resolves no change (set ORCH_CHANGE or pass --root \"$CODE_ROOT\")"
            raise Refusal(f"no specs directory at {specs}{hint}")
        if verb:
            return adopt_rows(args.design, root, specs, tests, args.write)
        rows, unresolved, bad_props = compute(root, specs, tests, args.output)
        known = {(r["capability"], r["scenario"]) for r in rows}
        if args.capability:
            cap = args.capability
            rows = [r for r in rows if r["capability"] == cap or r["capability"].startswith(cap + "/")]
        unmatched = []
        if args.scenario:
            keys = {tuple(x.split(" § ", 1)) for x in args.scenario}
            unmatched += sorted(k for k in keys if k not in known)
            rows = [r for r in rows if (r["capability"], r["scenario"]) in keys]
        if args.since:
            touched = touched_lines(root, specs, args.since)
            rows = [r for r in rows if in_since(r["_sc"], touched)]
        if args.intent:
            intent = args.intent if os.path.isfile(args.intent) else os.path.join(root, args.intent)
            base, named = intent_scope(intent)
            names = set(named)
            unmatched += [k for k in named if k not in known]
            touched = touched_lines(root, specs, base)
            rows = [r for r in rows if in_since(r["_sc"], touched) or (r["capability"], r["scenario"]) in names]
        if args.uncited:
            rows = [r for r in rows if r["status"] == "uncited"]
        if args.json:
            print(json.dumps({"rows": [{k: v for k, v in r.items() if k != "_sc"} for r in rows],
                              "unresolved": [{"where": c.where(root), "shape": c.shape, "capability": c.cap,
                                              "title": c.title} for c in unresolved],
                              "bad_test_properties": [{"spec": f"{os.path.relpath(s.path, root)}:{s.line}",
                                                       "value": v, "why": w} for s, v, w in bad_props],
                              "unmatched_names": [f"{c} § {t}" for c, t in unmatched]},
                             separators=(",", ":")))
        else:
            print_report(rows, unresolved, bad_props, root, unmatched)
        return 0
    except Refusal as e:
        print(f"refused: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
