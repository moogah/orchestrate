# Ask template

An **ask** is a question the orchestrator needs the user to answer. It is one org file, `<change-dir>/inbox/<ask-id>.org`, written the moment the ask is raised, in any phase. The file is the record, with no index beside it: the user answers in it, git carries its history, and the orchestrator reads it at its sync points. `asks.py` writes and moves it; `state.py` reads its kind, status, blocks and answer for `status` and the gates.

Any role can raise one: a Reviewer `spec-signal`, an Architect `interface-drift` finding against a stale design doc, an Implementor push-back that only the user can settle, a PM goal-drift recommendation, a plan-time escalation. None of them writes the ask. **The orchestrator writes the ask** from the finding, because the PM does not read code and the finding roles do not know the reader. The finding must give the orchestrator what the file needs (see "What a finding must carry").

The reader is whoever the overlay's `asks.reader` names (`overlay.md`). Default: a technical product manager who has not watched the development and has a shallow view of the internals.

The record shows why the unit is a file and not a chat turn: every dropped or re-asked question was free text inside a status message, every tool-form question was answered but one such call sat open 950 minutes overnight on a question that blocked nothing, and in every cycle of one project the orchestrator invented files of its own to hold open threads across sessions.

## The file

```org
:PROPERTIES:
:ID: ask-cycle-1790026644-9
:KIND: decision
:STATUS: open
:RAISED_BY: architect
:REF: arch-cycle-1790026644-1
:HAPPENED: yes
:BEARS_ON: video-archive § A hand fetch clears the dead mark
:SORTED: left
:END:
#+TITLE: Should a video you fetch by hand with --download-video be added to the archive?

* About

--download-video fetches one YouTube video by URL; it is not tied to any Reddit post. The archive is the set of videos the scraper has indexed from posts; each has a record, and a video YouTube has removed gets a 'dead' mark so scrape runs stop retrying it.

* What happened

The seam row in design.md, the spec and the docs all say a hand fetch clears the dead mark. The code does not: it calls the downloader and never touches the index. Verified against the code at the cycle-3 conformance check.

* Options

- Fix the docs and the code :: Every hand fetch is indexed into the archive and clears the dead mark. Videos you fetch for reasons unrelated to the archive are indexed too.
- Do nothing to the code :: --download-video stays a plain fetch: the file lands on disk and the archive does not know about it. The docs are corrected to say so.

* Recommendation

- Do nothing to the code :: What has been observed is a false sentence in the docs; nothing has been observed to need hand fetches in the archive.

* If unanswered

Docs corrected at this integrate; code untouched.

* Answer

# An option label from above, or your own words; everything below this line is read as your answer.
```

**Drawer.** A file-level `:PROPERTIES:` drawer in the org-roam shape; `:ID:` makes every ask an `[[id:…]]` link target. The drawer is the tool's: `asks.py add` writes it and `asks.py set` updates it; a hand-edited `:STATUS:` is what the tools read, and `asks.py set <id> status=<it>` moves the file when it should. Keys, written only when set except the first three:

| Key | Rule |
|---|---|
| `:ID:` | `ask-<cycle-id>-<seq>`, the file's basename. The cycle is in the id; there is no `CYCLE` key. An ask raised while no cycle of the change is open (before the first cycle, or between cycles) is `ask-<change>-<seq>`; it is a file in the inbox like any other, and `state.py status` lists it. |
| `:KIND:` | One of five; decides routing (table below). |
| `:STATUS:` | `open` → `answered` → `applied`; or `deferred`, `declined`, `superseded`. Decides the path (below). |
| `:RAISED_BY:` | `architect | reviewer | implementor | pm | orchestrator`. |
| `:REF:` | The artifact that raised it: a finding id, a discovery id, a review file path, the premise check, a signal name. Tasks and notes point back with `discovered_from: <id>` or `ask: <id>`; the ask does not list them. |
| `:HAPPENED:` | (`happened` in the JSON: `true` or `false`, or `yes` or `no` as the file writes it) `yes` when the finding behind the ask is an `issue` (`templates/architect-finding.md` § Kind: a defect it can point at in code or text that exists, cited by line, or a failure seen); `no` for a `question` or a `thought`. With the first sentence of `* What happened` it is the ask's `observed` (`{"happened": …, "evidence": …}` in the JSON `asks.py add` takes). |
| `:BEARS_ON:` | The one thing of the record a `decision` ask bears on: a scenario, a glossary term, a goal, or `intent` (§ What an ask bears on). `asks.py add` refuses a `decision` ask without it. |
| `:SORTED:` | `no` while the ask waits for its cycle's integrate; then the outcome integrate's open questions review gave it: `settled`, `decided`, `case` or `left` (§ The sort at integrate). Absent on an ask raised with no cycle open, and on files written before 2026-11-25; those are put as their flow says. |
| `:FAMILY:` | On a case: the id of its family ask (§ Families). |
| `:CASES:` | On a family ask: the ids of its cases. |
| `:BLOCKS:` | Task names, `merge:<task>`, `plan` (a design-round question or the MVP decision: plan drafts nothing until it is answered, `flows/design.md` § 5, `templates/hardening.md`), `next-plan`, `done` (the change is not reported done while it is open). Absent means nothing waits on this. Names the tasks the ask holds (§ The inline rule, `flows/execute.md` § 9). |
| `:APPLIED_VIA:` | Set with `status=applied`: the edit, task or commit that applied the decision. |
| `:REVISED_FROM:` | On a reversal, the id of the ask whose decision this one replaces; the old file becomes `superseded`. |

No timestamps: git has them.

**Path.** A pure function of id and status. `inbox/<id>.org` while `open`, `answered` or `deferred`; `cycles/<cycle-from-id>/asks/<id>.org` once `applied`, `declined` or `superseded`. `asks.py set` moves the file when the status crosses that line (`git mv` when tracked). An ask settled while no cycle of the change is open (a design-round question, `ask-<change>-<seq>`) has no cycle to move to: it stays in the inbox with its settled status, and the first cycle's `state.py cycle start` moves it to that cycle's `asks/`; `asks.py inbox` reports a file in the wrong directory for its status.

**Title.** `#+TITLE:` is the question: one plain sentence a reader who has not seen the code can answer, ending in `?`, one line, 600 characters at most. Not a title.

**Prose.** One paragraph per line, so a field change is a one-line diff; the parser joins what the user re-wraps. Sections are matched by their level-1 heading, case-insensitively, in any order. `Observed` is accepted for `What happened`, `Default` for `If unanswered`, `Decision` for `Answer`. Unknown sections and `** ` subheadings pass through untouched. `# ` comment lines are stripped on read, which is how the Answer hint disappears.

**Who writes which section.**

| Section | Writer | Rule |
|---|---|---|
| `* About` | orchestrator | What the thing is *for*, in product terms, written from the code and docs, not copied from the finding. Any term in the title, `* About` or `* Options` that is not in the product's `docs/glossary.org` (`templates/glossary.md`) is glossed here; more than three glosses means the ask is not plain yet. A term being in the change's `intent.org` does not exempt it: the terms that confused the user on the record were all in intents they had approved. Process vocabulary (seam, speculated, reconciled, disposition, the `arch-` / `disc-` / `eoc-` id families) never appears in these sections; a `seam/<name>` id appears only in `:REF:` and `:APPLIED_VIA:`. |
| `* What happened` | orchestrator | What happened, or what the reasoning is, and what the user would notice. One paragraph. Its first sentence is the evidence `:HAPPENED:` rests on. |
| `* Options` | orchestrator | Two to four `- label :: consequence` items; a consequence says what the user would notice, not what the code would do. The do-nothing option is always present and always last, except on a design-round question (it blocks plan): there it is offered, last, only when the change could go on with things left as they are. When an option needs work in the change and the Goals do not settle whether that work is on the main path (`templates/architect-finding.md` § Routing), its consequence ends "before the MVP" or "after the MVP (hardening list)"; the user's choice settles where the work goes (`flows/integrate.md` § 7), and the recommendation picks by the main-path question. |
| `* Recommendation` | orchestrator | One item: the label and why, and the why says whether it rests on something observed. On a question of scope (a feature, an option, a case nobody raised), an option that fails the YAGNI check (`templates/architect-finding.md` § The YAGNI check) is not recommended; the do-nothing option is. On a defect in code or text that exists, doing nothing is not the default: the recommendation says how it is fixed, or why it can wait for the hardening list. The record: a design-round ask about an older config overwriting a newer state file was a present defect, recommended "do nothing" because nothing had been seen to fail, and the user reversed it four days later. |
| `* If unanswered` | orchestrator | Every `decision` ask has one, so a cycle can close with open asks; a `confirmation` or `process` ask has none. A design-round question's says the change waits and plan drafts nothing until it is answered. Otherwise: what happens and at which boundary (this integrate, next plan, the change's done). An ask written unsorted in plan or execute is not put before this cycle's integrate has reviewed it, so the earliest boundary its default can name is the next plan; name one of the three, never "later". A default never creates a task or backlog item; if it would need work, the default is do nothing. |
| `* Answer` | user | An option label or free text. |
| `* Readback` | orchestrator | Exists only when needed (free text or a rule): the answer restated as a consequence, 600 characters at most. |
| `* Discussion` | anyone | Created when first needed; one `** <date> <who>` subheading per turn; preserved byte for byte by the tool. The orchestrator appends the turns of a discussion held in chat. |

`asks.py add` takes the JSON fields (`question`, `bears_on`, `about`, `observed`, `options`, `recommendation`, `default_if_unanswered`, `raised_by`, `blocks`, `sorted`, `cases`, …) or `@draft.org`, a file in this shape whose prose it keeps; `recommendation` is `{"option": "<label>", "why": "<why>"}` (`label` is taken for `option`), naming one of the options, or `asks.py add` refuses `bad_recommendation`; `asks.py set <id> field=value …` edits one field in place (`about=…`, `status=…`, `applied_via=…`, `decision_readback=…`).

## Kinds and routing

| Kind | What it is | What happens |
|---|---|---|
| `decision` | Only the user can choose, and the choice changes the product | A file in the inbox. The only kind that becomes a question, and one raised in a cycle only once that cycle's integrate has sorted it (§ The sort at integrate). The MVP decision is one (`templates/hardening.md`). |
| `doc-correction` | Retired 2026-10-13. The code is right and a document is stale | Not an ask. A **record correction**: the orchestrator fixes the text, keeps it at the contract (`templates/design.md` § Seams), commits it with a subject naming the row or sentence and writes one journal line `state.py note note "record-correction: <what>" --ref <seam-id> --by orchestrator`; the handshake's `journal` carries the lines. The record: 47 of 47 such files were titled as questions nobody answered, and 39 would not have existed once rows hold contracts only. Files of this kind already on disk keep it; the tool still reads them. |
| `confirmation` | A default already applied; a PM action the PM may take alone (a cascade conformance run); a prior recorded from the user's words (`overlay.md` § Priors); a `decision` ask integrate's open questions review decided (§ The sort at integrate: `asks.py decide` rewrites the file); a standard the cycle review named, as integrate wrote it into a role's overlay or under a seam in `design.org` (`flows/integrate.md` § 6a): the user objecting has the line removed, or reworded as they say, their words under `* Readback` | The same: written applied into `cycles/<cycle-id>/asks/`, with `* About` and `* What happened` and no options; its `* Answer` says "Applied without asking: <what>. Object if that is not what you meant." Never a question. |
| `environment` | A licence, a wedged container, a permission, a missing or unreadable handshake or event log | The blocking call, at once, alone, and always a file, so the next session finds it; with no cycle open, its id names the change (§ The file). |
| `process` | About the orchestration itself: the design round, the state layer, the skill text | A file in the inbox with no options; never presented; `asks.py inbox` lists them. The `process-improvement` skill, run in the home, reads them in place and turns them into rows of the home's proposals file; nothing is copied (`process-improvement` § Intake). |

Triage happens when the orchestrator writes the file. A finding routed "to the user" by a role brief is a candidate; the kind decides whether it is asked. One finding can yield a record correction and a file: the stale sentence is fixed and journaled now, and the product question it exposed is a separate `decision`. The record shows this pairing is the common case.

## What an ask bears on

Every `decision` ask names, in `:BEARS_ON:` (`bears_on` in the JSON), the one thing of the record it bears on, so the user reads a question placed in what they have already stated, and questions about the same thing are found together. Exactly one, the narrowest that exists:

| Form | When |
|---|---|
| `<capability> § <scenario title>` | A scenario in `docs/specs/` covers the question: the title exactly as the spec has it, the capability the spec's path under `docs/specs/` without `.org` (`workspaces`, or `gptel/assistant` for `docs/specs/gptel/assistant.org`). Look first at the scenarios the task cites (`cites_scenarios`) and at the scenarios cell of its seam rows. |
| `term: <term>` | No scenario covers it, and the question is what a term of `docs/glossary.org` means or includes. |
| `goal: <the goal's words>` | Neither: the goal of `intent.org` the question serves, in the goal's own words (its opening words are enough). The usual case where the spec is silent. |
| `intent` | The MVP decision and a goal-drift ask only: they are about the intent as a whole. |

The finding gives it (`bears_on`, § What a finding must carry). An Implementor's discovery names a scenario only from those its task cites, and otherwise a term or a goal, since the Implementor does not search the specs; the orchestrator, writing the ask, may narrow that term or goal to an uncited scenario that covers the question. The orchestrator checks it against the files as it writes the ask, and corrects one that names nothing. A seam id is never a bearing: the user never reads one. `state.py gate integrate` refuses (`bearings_resolve`) while an open, answered or deferred ask names a scenario no spec has under that title, a term the glossary lacks, or words no goal holds: a task that retitled a scenario, a glossary edit or an applied answer may have renamed what it pointed at (a record correction never renames a scenario), and the fix is `asks.py set <id> bears_on=<what it bears on now>`: the successor of what it named, never an empty value or `intent`, which the tool refuses on an ask that is neither the MVP decision nor goal drift. The dispatcher's call says what the ask bears on, in the record's words.

## The sort at integrate

No question of a cycle reaches the user straight from the role that raised it. Plan, execute and integrate write each `decision` ask with `:SORTED: no` (`asks.py add` does it whenever a cycle is open). Such an ask is **held**: no call is put for it of the dispatcher's own accord, and nothing waits on it but the tasks it names. At integrate, after the PM's pass, an Architect reads every unsorted ask of the change with the rest of the record and gives each one outcome (the open questions review, the first part of its cycle review: `flows/integrate.md` § 6a, `roles/architect.md` § Cycle review). The orchestrator writes the outcome into the file, from the questions review's `open-questions-review.org` and not from its hand-back, and gives no ask an outcome the questions review did not:

| Outcome | `:SORTED:` | What the orchestrator does |
|---|---|---|
| **Settled**: the record already holds the user's own answer (a goal or non-goal of the intent, a prior, a Decision that records the user's answer, the answer to an earlier ask) | `settled` | `asks.py set <id> status=declined sorted=settled decision="<the user's recorded words>" decision_readback="Settled by <where the record holds it>"`. Never put. |
| **Decided**: the option the ask recommends is reversible, is what a scenario, a document or a Decision already states (or what the code already does for the same kind of case elsewhere), and edits no scenario, glossary term or goal | `decided` | `asks.py decide <id> --option <label> --matches "<what it matches>" --applied-via <ref>`: the file becomes a `confirmation`, applied, in `cycles/<cycle-id>/asks/`, with no options; its `* Answer` says what was applied without asking, what it matches, what was not taken, and that the user may object. The option is then applied as an answer naming it would be (§ Answer protocol). `decide` refuses an option the ask does not recommend. |
| **A case** of a family (§ Families) | `case` | `asks.py set <id> sorted=case family=<family ask id>`. Never put while the family ask is open. |
| **Left** for the user: anything else | `left` | `asks.py set <id> sorted=left`. The dispatcher puts it once integrate has handed back. |

Four kinds of `decision` ask are not sorted. A reversal (`:REVISED_FROM:`) is the user's own word: `asks.py add` writes an open one `left`, and its readback is put while the user is present. One whose `blocks` names `plan` is the user's by rule, a design-round question or the MVP decision: `asks.py add` writes it `left` inside a cycle and with no `:SORTED:` outside one, and it is asked as its flow says (`flows/design.md` § 5, `templates/hardening.md`). One integrate writes after its open questions review is given `"sorted": "left"`: a question the cycle review's patterns raise, which the Architect has already weighed (or `"sorted": "case"` when it names an open family ask, `flows/integrate.md` § 6a), and an ask on a task that may be obsolete (`flows/integrate.md` § 7). One the inline path files is the user's at once (`flows/inline.md`: `"sorted": "left"` while a cycle is open).

`state.py status` lists the asks to put under `asks` and the held ones (the unsorted, and the cases) apart, under `held`.

**Answering a held ask early.** The rule is about holding the cycle, not about silence. The dispatcher may tell the user what is held and what each asks, and the user may answer one before the sort: the dispatcher puts it in a call when asked, or takes the answer in chat, and writes it into the file as any answer (§ Answer protocol). It is then applied at the next sync point like any answered ask, and the tasks it blocked go on in the same cycle; when it was a case, what it alone blocked comes out of its family ask's `blocks` (`asks.py set <family ask id> blocks=…`). Its `:SORTED:` stays as it was (`asks.py counts` reports it as answered before the sort; the review gives an outcome only to an ask still open). Integrate's open questions review still reads the ask with its answer: an answered ask is evidence for a family, and an answer that implies a rule is where the questions review proposes one. The dispatcher holds the change for a held ask only when the user says to. The user, 2026-11-25: "The dispatcher may discuss held asks, and in some cases the user may want to answer them. Those asks will still be reviewed (with or without answers) in the integrate phase. what the dispatcher cannot do is hold the cycle on an ask unless the user has directed them to do so."
 `state.py gate integrate` refuses while an ask is unsorted (`asks_sorted`). A decided ask the user objects to is reversed like any decision: a new ask with `:REVISED_FROM:`.

The user's decision of 2026-11-25 (the skills workspace's `refinements.org`): "we can't put blocking asks to the user immediatly as that would break a core element of this redesign: not peppering the user with asks about behavior at the edge of the implementation." The cost named then: a task blocked on an ask slips to the next cycle, even when the user is at the keyboard.

## Families

Several asks that one rule could settle are a **family**, and the user is asked about a family once: one **family ask** proposes the rule, with the **case asks** as its evidence, so behaviour is decided from the goals downward and not one edge at a time.

- **When one opens.** At the sort, an unsorted ask and another `decision` ask of the change, open or already answered, name the same scenario or the same term in `:BEARS_ON:`, or were raised from work on the same seam row (the seam row catches a family where the spec is silent and each ask names only a goal). Two asks that share only a goal open no family. The open questions review proposes the rule and says what it decides for each case; when it finds no one rule that settles them, each ask is left for the user on its own.
- **The family ask** is written by the orchestrator from the questions review's file (`asks.py add`): a `decision` ask whose title asks whether the rule should hold, with `"cases": [<case ids>]` and `"sorted": "left"`. Its `* What happened` has one line per case: what happened, and for a case already answered, what the user answered. Its first option is the rule, in what the user would notice; at most one other rule follows (the dispatcher's call adds `Not now`, and a call holds four choices); its last option is `Decide each case on its own`, which is this ask's do-nothing option. Its `blocks` names everything its open cases block, and each task among them is blocked on the family ask from then on: `state.py blocker <task> <family ask id>`, so the task's note names the ask whose answer releases it. Its `bears_on` is the scenario or term the cases share, or, for cases that share only a seam row, the goal that row serves.
- **A case** keeps its file: `:SORTED: case`, `:FAMILY: <family ask id>`, still `open`, never put of the dispatcher's own accord while it is a case (the family ask open, or its answer written and not yet applied); the user may answer a case on its own all the same (§ The sort at integrate, Answering a held ask early). A later unsorted ask on the same thing joins the open family: `asks.py set <id> sorted=case family=<family ask id>`, and the family ask gains its line and what it blocks (`asks.py set <family ask id> cases=… blocks=… observed=…`), with `state.py blocker <task> <family ask id>` for each task the new case blocks. No second family ask is written. This holds when the open family's rule would settle the new ask, which the review's row says; one it would not settle is sorted on its own.
- **A rule the user adopts** is appended to the overlay's `priors.md` in the words of the option chosen, naming the family ask (`overlay.md` § Priors); no `confirmation` file is written for it, since the family ask is the record. Applying the family ask does for each case what the rule says and releases the tasks the cases blocked; each open case is `asks.py set <case id> status=superseded`, which moves it to its cycle's `asks/`. A later question the rule answers is settled by the prior, with no ask.
- **`Decide each case on its own`**: no rule is recorded; the family ask is `applied`, its `applied_via` naming the cases released; each open case is `asks.py set <case id> sorted=left`, its `:FAMILY:` kept, and is put on its own; a task the cases block stays blocked, its note naming a case that blocks it (`state.py blocker <task> <case id>`). A case that carries the `:FAMILY:` of a settled family ask joins no later family.

The record: over cycles 4 to 6 of one change the user was put ten asks raised from one seam row, each one more edge of how grants combine, and answered most of them from principles they had already stated (gptel `agents`, 2026-10-30).

## Answer protocol

The user writes under `* Answer` either an option's label or free text. The orchestrator writes a chat answer ("ask-3: narrow the clause") into the file the same way; chat is the fallback, the file is the channel.

- `asks.py inbox` (and `state.py status`, in short) reports every open file whose `* Answer` is non-empty, with the option label it names and how surely: `exact` (the label, matched case-insensitively, whitespace folded, trailing punctuation ignored), `fuzzy` (one label is close), or `none` (free text). It also lists other ask ids the answer mentions, and an option label written under some other heading as an `answer_candidate`.
- An answer is `answered` once it is written: whoever writes an `exact` answer into the file (the dispatcher writing one given in chat, or a phase agent) sets `:STATUS: answered` in the same edit. The user writing in the file may leave `:STATUS: open`; a sync point that finds an `exact` answer under an ask still marked `open` handles it as answered all the same.
- An answer that is an option's label and nothing more is `exact`; a label followed by words that narrow or add to it (`harden: the refund entry only`) is read back like free text, since the words are the user's choice within the option.
- An `exact` match is applied at the next sync point with no readback: `asks.py set <id> status=answered` (when it is not already), apply it, then `asks.py set <id> status=applied applied_via=<ref>`. The file moves to `cycles/<cycle-id>/asks/`.
- Free text, a `fuzzy` match, a candidate under another heading, or any reply that states a rule, gets a `* Readback` paragraph restating it as a consequence (`asks.py set <id> decision_readback="…"`), and `:STATUS:` becomes `answered` only when the user writes "yes" (or a correction) under `* Readback` or says so in chat. The file stays `open` meanwhile and does not hold the integrate gate; `asks.py inbox` shows its readback as present, and as confirmed once the yes is there. A reply that states a general rule rather than a choice is also appended, in the user's words, to the overlay's `priors.md` (`overlay.md` § Priors) at readback time, with a `confirmation` file written applied; a correction at readback edits the prior line in place.
- Applying a decision means doing what the chosen option's consequence names, and nothing more; work off the main path is a `decision (hardening)` entry on the change's hardening list (`templates/hardening.md`), written when the ask is applied, in whatever phase, and named by its `applied_via`; integrate § 7 routes only the deferrals that name no entry. When the decision is a code change, it takes one of the three paths every code change takes (`SKILL.md` § Critical requirements): a batch task, the inline path, or an inline fix for a review finding; the orchestrator never edits the code directly to apply an answer. The record: an answer applied straight to `settings.json` with no Implementor and no Reviewer undid a rule the user had just asked for, found a day later by `/code-review`. A seam row the decision moves is amended at integrate § 1 with the ask id as the `ref` in `design-diff.json`; an open task the decision contradicts is its impact at integrate § 7, applied to its body by the next plan (`flows/plan.md` § 2). A requirement or scenario in `docs/specs/` that the decision settles or contradicts is edited in place in the code-root commit that applies it, except in execute, which changes no spec: there the statement is journaled for integrate as a record correction (`flows/execute.md` § 4) and integrate edits it: the spec may have been written before the question was answered, and nothing later rewrites it. The record: a design-round answer became Decision D4 while the delta kept both options and the main spec still said a rejected file is treated as absent; only the whole-change review caught it (bookmarks `cycle-1791996711`).
- A family ask's answer (the file has `:CASES:`) is applied as § Families says, not as a plain label: its cases are settled or released first (`superseded` under a rule, `sorted=left` when the user decides each on its own), then the family ask is set `applied`. `asks.py set <family ask id> status=applied` refuses (`cases_unsettled`) while a case is still open and `:SORTED: case`: applied without that, the cases would stay held with nothing left to release them.
- A reversal is a new file with `:REVISED_FROM: <old-id>` (`"revised_from": "<old-id>"` in the JSON given to `asks.py add`); the old file becomes `superseded` and moves in the same command. A reversal is the user's own word, so it is never held for the sort: `asks.py add` writes an open one `:SORTED: left`, and its readback is put while the user is present.
- `deferred` and `declined` carry the user's words in `* Answer`.

## Sync points

The one list of where the orchestrator reads the inbox; the flows and `SKILL.md` point here. `state.py status` at session start and at a phase agent's start; each phase boundary (`state.py gate`, `state.py cycle start`); every `ScheduleWakeup` firing; the user's next prompt. `status` prints `inbox: {open, answered}` with the answered ids; `asks.py inbox` prints the full scan. Every answered file, not only one that releases a merge, is handled (applied, declined or superseded) before the phase's next spawn, merge release or close, by the phase agent (the dispatcher only sees that an answer waits): readback if free text; apply; `asks.py set … status=applied applied_via=…`; the move; the commit. `state.py check start`, `cycle start` and the gates refuse while one waits (`answered_ask_waiting`, `answered_asks_applied`), and `status` names those asks first in `next`.

## The inline rule

For every phase; this is the one statement of when a question blocks the session, and the flows point here.

**A `decision` ask raised in a cycle never stops the phase that raised it, and holds the cycle for no one before that cycle's integrate has sorted it** (§ The sort at integrate), whether the user is present or not; the user may still ask about it and answer it early (§ The sort at integrate, Answering a held ask early). The ask is the file: each task it blocks is set `status: blocked` with `state.py blocker <task> <ask-id>`, the orchestrator finishes everything that does not wait on it, passes the phase gate (`blocked` counts as stopped) and moves on. Only when a gate cannot pass without the answer does the phase stop, which happens in plan alone, when its asks block every task it would batch: it sets `asks.py set <id> sorted=left blocks=<its tasks>,plan` and hands back `stopped` naming the ask, with a one-line pointer to the file. Execute's gate never waits on an answer (the tasks are blocked), and integrate's waits only on an ask its review already left.

The blocking call (`AskUserQuestion`) is for an `environment` ask; for an ask whose `:BLOCKS:` is `plan` (the design round's open questions, the MVP decision); for the inline path's ask on its own commit; and for an ask a phase stopped on because its gate could not pass. After integrate hands back, the asks its sort left for the user are put while the user is present, one per call, those that block work first, with a `Not now` option that leaves the ask open. Every call offers `Not now`, a blocking ask's too; on an ask that blocks `plan` it has the result the user's absence has (`SKILL.md` § The dispatcher's loop, steps 4 and 5); when the user is absent the ask is the file. Present means the user acted within the last 15 minutes of the session (by the timestamps of their messages; a session with no message from the user at all counts as absent). An ask whose `:BLOCKS:` is `next-plan`, `done` or absent never stops the session for its answer. The session waits for an answer in three cases only: a plan left with no batch, above; the design round's open questions are asked in full before plan, and the change waits for them when the user is absent (`flows/design.md` § 5; their `If unanswered` says the change waits, and the record shows the ones built on provisionally were the ones reversed); and the MVP decision, which the change waits for because hardening before the user has seen the MVP may be wasted (`templates/hardening.md`). One question per call, always. The call is the dispatcher's (`SKILL.md` § Two contexts): a phase agent has no user and cannot tell whether one is present, so it writes the file and goes on. The record shows the 950-minute call was made at integrate, two hours after the user's last action, about a sentence in a spec that nothing waited on.

## Commit rule

`.orchestrator/` is tracked by the home repo. `home.py open` writes `.orchestrator/.gitignore` (the test outputs `baseline-*.txt` and `after-*.txt`, `*.tmp`) when absent; a home repo that ignores the directory loses the record (an `environment` ask: delete the line). The orchestrator commits, in the home:

- an ask file when it is created: `asks.py add` commits it itself, that path only, subject `<id>: <question>`, so `git log --grep=ask-` finds the trail (it refuses `not_committed` when git cannot, the file left written; commit it by hand with that subject);
- an answer the dispatcher writes, given in a call or in chat, when it is written (the subject naming the id);
- a readback when it is written, together with the user's answer it restates (one commit, the subject naming the id), and with it any `priors.md` line and `confirmation` file the answer produced;
- the outcomes of integrate's open questions review, once all are written, in one commit naming the asks (`flows/integrate.md` § 6a);
- an applied ask alongside the change that applies it (the moved file and the edit or merge in one commit, as the `--download-video` reversal was; one commit per repository with the same subject when the change is in a separate code root: the merge's or the edit's own subject, with nothing added, since the moved file's path names the ask; a spec or `design.org` edit is in the code root, since the record lives under `docs/` there);
- everything else, the event log included, at phase close (`Orchestrator: <cycle-id> <phase> closed`).

A new ask is then a new file in `git status`; an answer is a diff of one section; a reversal is a second commit on the file. The record shows the project that gitignored `.orchestrator/` lost its handshakes to removed worktrees three times.

## Chat

The chat still carries, from the dispatcher: an ask to put (one line: the id, the question, the path, read from `state.py status` after a hand-back; a held ask, unsorted or a case, is in `status`'s `held` list and may be mentioned in a line, never put unasked); a readback when one is needed; an `environment` call; a stop with the one-line pointer. Asks come first; phase results follow, or go in a separate message. Narration is unchanged.

## What a finding must carry

A role that routes a finding to the user (`roles/reviewer.md` `route-to-user`, `roles/architect.md` interface-drift against a stale doc, `roles/implementor.md` stop-and-ask) writes, in the finding, the four things the orchestrator cannot infer from the diff:

- what the feature, flag or rule is for (a sentence; the orchestrator rewrites it for the reader),
- its kind and evidence (`templates/architect-finding.md` § Kind),
- what it blocks: a task, a merge, the next plan, the change's done, or nothing,
- what it bears on (`bears_on`): one scenario, glossary term or goal, the narrowest that exists (§ What an ask bears on).

A finding routed to the user without these is not asked as it stands. When the gap is a matter of reading (the flag's help text, the doc the finding cites, whether the ledger has entries), the orchestrator fills it; when it is a matter of redoing the analysis, the finding goes back to the role. A PM candidate question in its hand-back is the same: the orchestrator writes its file, since the PM does not read code.

## Blocking without a second artifact

An ask that blocks tasks does not get a disposition task. The orchestrator sets `status: blocked` in each task file named in `:BLOCKS:` and records `state.py blocker <task> <ask-id>` in the event log. Before the change's first cycle has started there is no event log (only `state.py cycle start` begins it, so `blocker` refuses `no_log`): the task's `status: blocked` and the ask's `:BLOCKS:` are then the whole record, and no note is written, as on the inline path of a change with no cycle yet. A later reader finds the existing ask id there and does not raise a new ask for a decision that is already open. When the ask is applied, the task returns to `ready`; a blocker note is read only while its task is blocked.

The alternative, a disposition task whose body is one paragraph and a pointer to `inbox/<id>.org`, was considered and left out because it writes the same text a second time; restore it if a real cycle shows the task tree needs the placeholder.

## Worked examples

Three asks from the record, each shown as it was asked and as this template writes it.

### 1. A decision that was reversed within eleven minutes

As asked (Project A, cycle 3, 2026-09-23 17:47, in the blocking call):

> Conformance finding (blocking, verified): `--download-video` calls the downloader directly and never records the fetch, so fetching a `dead` video by hand does NOT release its ledger line (and never indexes the file). The design/spec/docs text will be corrected either way. Do you also want the code fixed?
> Options: Text fix + .tasks (Recommended) / Text fix + in-change task / Text fix only.

The user chose the in-change code fix, a critical-path task was created, and eleven minutes later the user reversed it: the flag is for one-off downloads that are not part of the archive. The question never said what the flag was for.

As this template writes it: the file under "The file" above, at `<change-dir>/inbox/ask-cycle-1790026644-9.org`, committed when written. With `* About` in front of them, the user would have recognised the one-off use at once; the reversal turned on exactly that sentence. The answer `do nothing to the code` matches the label and is applied at the next sync point with no readback; the file moves to `cycles/cycle-1790026644/asks/` in the commit that corrects the docs.

### 2. A doc correction that was asked seven times (historical: since 2026-10-13 this is a record correction, a journal line and a commit, not a file)

As asked (Project B, cycle 1 plan, seven asks of this shape, each with the recommendation "apply"):

> ask-cycle-1789334430-1 — design.md D4 numbers the removed scaffold stages "4–6"; the live pipeline (`config/workspaces/scaffold.org:157-224`) has five stages and the removed ones are 3–5. Doc fix; the seam row `seam/workspace-scaffold-pipeline` in the same design.md already records the correct numbering.

As this template writes it, at `cycles/cycle-1789334430/asks/ask-cycle-1789334430-1.org`, never in the inbox, committed with the edit:

```org
:PROPERTIES:
:ID: ask-cycle-1789334430-1
:KIND: doc-correction
:STATUS: applied
:RAISED_BY: architect
:REF: cycles/cycle-1789334430/premise-check.md
:HAPPENED: yes
:APPLIED_VIA: design.md D4, edited at plan
:END:
#+TITLE: Should design.md D4 number the removed scaffold stages 3–5, as the pipeline does?

* About

D4 is the design decision that removed three stages from the workspace scaffold pipeline. The pipeline has five stages; the decision text numbers the removed ones 4–6.

* What happened

The live pipeline (scaffold.org:157-224) has five stages and the removed ones are 3–5. The seam row for the pipeline in the same design.md already records the correct numbering.

* Answer

Applied without asking: stage numbers in design.md D4 corrected from 4–6 to 3–5 to match the code (scaffold.org:157-224). Object if the document was right.
```

This is the user's standing rule of 2026-09-26, which until now lived in one task file's `## Observations`.

### 3. A question about something that has not happened

As asked (Project B, cycle 2, design question OD-3, 2026-09-24):

> Should stamps carry a format version? If what relpath means ever changes, unversioned stamps could not be told apart; cheap to fix now and impossible once real stamps exist.

The user answered: "Let's punt on this decision, I want to use this a while before we decide on polish like this."

As this template writes it, at `<change-dir>/inbox/ask-cycle-1789935943-3.org`, shown after that answer and the orchestrator's readback:

```org
:PROPERTIES:
:ID: ask-cycle-1789935943-3
:KIND: decision
:STATUS: open
:RAISED_BY: architect
:REF: cycles/cycle-1789935943/premise-check.md
:HAPPENED: no
:BEARS_ON: term: stamp
:SORTED: left
:END:
#+TITLE: Should each bookmark stamp carry a format version number from the start?

* About

A stamp is the small set of properties written into a bookmark so it can be found again after its repository moves: which repository, and the file's path inside it. Every bookmark the feature touches gets one.

* What happened

Nothing yet; the reasoning is that if the meaning of the path property ever changed, old stamps could not be told from new ones. No stamp has been written and no change of meaning is planned.

* Options

- Add a version property now :: Every stamp carries one more property that nothing reads today.
- Do nothing :: Stamps have two properties. If the meaning ever changes, a one-off migration rewrites them; old stamps are recognisable by the missing version.

* Recommendation

- Do nothing :: Nothing has happened that a version would have helped with, and the migration cost, if it ever comes, is bounded.

* If unanswered

No version property. Revisit only if the stamp's meaning changes.

* Answer

Let's punt on this decision, I want to use this a while before we decide on polish like this.

* Readback

No version property; the question is reopened only if the stamp's meaning changes. Say yes here or in chat.
```

The answer is free text that states a rule, so it gets the readback and the line goes to `priors.md`; on yes the status becomes `answered`, then `applied` with `:APPLIED_VIA: design.org § Decisions`. Under the plain-language rule it needed one gloss (stamp), given in `* About`.

## What this template does not do

- It does not replace the finding templates. A finding is the evidence; the ask is the question. The finding keeps its kind, severity, class and `discovered_from`; the ask carries none of them but `:HAPPENED:`.
- It does not copy the file into the handshake. The handshake lists the open and resolved asks by id and path (`templates/handshake.md`); plan reads each file.
- It does not render a per-cycle page. The index is `asks.py inbox`; the applied-without-asking list is the set of files in `cycles/<cycle-id>/asks/`; the decisions are the files' `* Answer` and `* Readback` sections. Restore a page if a live cycle shows the reader wants one.
- It does not create disposition tasks (see "Blocking without a second artifact").
- It does not judge ask quality. `asks.py counts` reads from the files how each cycle's asks were sorted and how many answers took the recommendation (an answer that opens with an option's label before a colon, a comma, a semicolon or a dash and words of the user's own counts as that option, though it is still read back), and integrate journals its line (`flows/integrate.md` § 6a); answers outside the offered options, reversals and clarification requests are visible in the files, and counting them is deferred until a cycle shows the need.

## Measurement

Two tools in the process-improvement workspace. `findings/tools/chat-channels.py` reads the session transcripts: expect no blocking call open longer than 15 minutes unless its kind is `environment`, and one question per call. `findings/tools/ask-inventory.py` keys on the files: every ask with a `path`, and in git every ask file added in a commit naming it and every applied ask with two or more commits on its file. The 2026-09-26 baseline is 62 asks, 14 with options, 26 with a recommendation, 39 with no source.
