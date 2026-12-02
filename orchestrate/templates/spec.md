# Spec file: the living record of one capability

The specs are one copy, in org, in the code root: `docs/specs/`. A change edits them in place on the branch its tasks merge into; there is no delta, sync or archive step, and `git diff <base> -- docs/specs/` is the change's spec record (`templates/intent.md`).

## Where

- A capability with one file is `docs/specs/<capability>.org`; one with several is a directory, `docs/specs/<capability>/<file>.org`.
- A **capability id** is the path under `docs/specs/` without `.org`: `workspaces`, `bash-parser/security`. A citation that names a directory (`bash-parser`) resolves over its files.

## Form

```org
#+TITLE: workspaces

* Purpose
<What the capability is for, in a paragraph.>

* Requirements

** Requirement: Per-machine persistence and restoration
The package SHALL …

*** Scenario: An absent file starts fresh and saves normally
- *WHEN* no state file exists at startup
- *THEN* the registry starts empty
- *AND* the first save writes a file the next startup reads
  (a continuation line is indented two spaces)

*** Scenario: A tab in another frame counts as open
:PROPERTIES:
:TEST: none: batch Emacs cannot create a second frame; seam/on-screen's statement carries the rule
:END:
- *WHEN* …
```

- Requirement and scenario titles are **citation keys**: a test cites `<capability> § <scenario title>` byte for byte. Rename a title only in the commit that updates its citations; `coverage.py` lists every citation that resolves to no scenario.
- Steps are `- *WHEN*`, `- *THEN*`, `- *AND*` bullets. Inline code is `=x=`, or `~x~` when it holds `=`; code blocks are `#+begin_src <lang>` or `#+begin_example`. No markdown.
- Other top-level sections a capability needs (Key Concepts, Integration Points) sit beside `* Purpose` and `* Requirements`; only `** Requirement:` headings under `* Requirements` are requirements.
- A change removes a requirement or scenario by deleting it; its reason goes in the intent's `* Removals`.

## A scenario's test

A test carries its citation itself, in the form the runner prints when it can:

| where | form |
|---|---|
| a Buttercup `it` string (preferred: the run output shows its status) | `(it "… (Scenario: <capability> § <title>)" …)`; several: `(Scenario: a § X; b § Y)` |
| a comment inside the test | `;; Scenario: <capability> § <title>` (the title may finish on the next comment line) |
| an ERT docstring line | `Scenario: <capability> § '<title>'` |
| vitest, jest | the `it` / `test` name, `it("… (Scenario: <capability> § <title>)", …)`, or a `// Scenario: <capability> § <title>` comment inside the test |
| pytest, other runners | the test's docstring or header, `Scenario: <capability> § <title>` |

A contract test also cites `seam/<name>`. The `:TEST:` property holds what a test cannot: `none: <reason>` for a scenario no test is worth writing for (no driveable surface, or a stated cost; the seam that stands in when one exists), or `<file>::"<start of the it string>"` / `<file>::<ert test name>` for a test that carries no citation and is not this change's to edit (a legacy coverage row). `:TEST+:` adds another.

## A stand-in's citation

A **stand-in** is anything a test uses in place of the real behaviour: a mock or stub, a fake, canned data, hand-set state, a fixture or a test's starting state. Each one carries its **citation** of the proof that the real thing behaves as it does in the case it is used for: one comment per stand-in, beside it, or once at the definition the tests share (a helper, a `defvar`, a pytest fixture), never repeated in each test that uses it. The method behind it (which stand-ins need a proof, the order of proofs, real-scenario tests, captures, minimal fixtures, what to do when a proof breaks) is the `software-testing` skill's `references/stand-ins.md`.

| citation | the proof |
|---|---|
| `Stand-in: <what>; proof: <test id>` | a test in the suite, by the runner's own address: `<file>::"<start of the it string>"` (Buttercup), `<file>::<ert-test-name>` (ERT), `<file>::<function>` or `<file>::<Class>::<function>` (pytest), the file relative to the code root |
| `Stand-in: <what>; proof: capture <path>` | a stored capture, its path relative to the code root (or to the citing file) |
| `Stand-in: <what>; minimal` | none: a deliberately minimal state, not the ordinary case |

The line is a comment (`;; Stand-in: …` in elisp, `# Stand-in: …` in Python, `// Stand-in: …` in JavaScript or TypeScript) or a line of a test's or fixture's docstring. Examples:

```elisp
(before-each
  ;; Stand-in: fake gh; proof: test/gh-contract-spec.el::"lists PRs"
  (spy-on 'my-gh--call :and-return-value my-test-pr-json))
```

```python
@pytest.fixture
def gh(monkeypatch):
    # Stand-in: fake gh; proof: capture tests/captures/gh-pr-list.org
    ...
```

A **boundary stand-in** (for something the project does not own, or a starting state that claims to be the ordinary case) gets its proof from the design round, as a pending test citing `seam/<name>`, or later from a proof task (`flows/design.md` § 4a, `flows/plan.md` § 2). An ordinary-case starting state's proof is a real-scenario test whose starting state is built with the code's real constructors. The design lists no stand-in and no proof (an Open Questions entry may name those that wait on its answer).

**A stored capture** is a file beside the tests (`test/captures/`, `tests/captures/`), for a proof too heavy to run in the suite, in this form:

```org
#+TITLE: Capture: <what was run>
- Command :: <the command, exactly>
- Date :: <YYYY-MM-DD>
- Versions :: <the real thing's versions>
- Run by :: <who or which task>        (optional)
- Notes :: <how it was run, what was removed>   (optional)

#+begin_example
<the output>
#+end_example
```

Command, Date, Versions and the output are required; `coverage.py` checks that each is there and not empty. A capture is run again by hand when its recorded versions change; the suite never calls the real thing to check one.

## Coverage

`python3 <skill-dir>/scripts/coverage.py --root "$CODE_ROOT"` prints one row per scenario: capability, title, status, citations. Status, worst first: `failed`, `not run`, `pending`, `cited` (no run output given), `pass`, `none: <reason>`, `uncited`. `--output <raw test-run output>` joins Buttercup lines on the `it` string, ERT lines on the test name and pytest `-v` lines on the node id, and refuses an output with no line per test (a compact report: give it the run's log or a verbose run); run from the home, it finds the code root through `home.py where`; `--intent docs/changes/<change>/intent.org` keeps **the change's scenarios**: those the diff from its `#+BASE:` touches and those its `* Capabilities` names as stated, not met (`templates/intent.md`), and lists any name that matches no scenario; `--since <commit>` keeps only the touched ones; `--capability <id>`, `--scenario '<capability> § <title>'` (a name matching no scenario is listed) and `--uncited` narrow further; `--json` for a tool. After the summary line it lists, per scenario, **the stand-ins** its citing tests use (a citation in the test, in a describe or class around it, at the file's top level, or at a definition in a test or support file that the test names, directly or through other definitions), each with its proof's state: the proof test's status as above, `capture` for a stored capture in form, `minimal`, or `unresolved` with why (no such test, no such file, a capture missing a field, a citation out of form); in `--json`, each row's `stand_ins`. It does not see a pytest fixture applied by `autouse` or `usefixtures`, nor a stand-in no citation marks: those are the Reviewer's. The design round's exit and integrate's conformance read it; nobody writes coverage by hand.

## Who edits `docs/specs/`

The change's author before the design round (the user, or the orchestrator opening or splitting a change, `flows/open.md`), the design round, an applied answer (`templates/ask.md` § Answer protocol) and a record correction. Never an Implementor: a scenario an implementation shows to be wrong is a push-back in `## Discoveries`.
