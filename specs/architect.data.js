window.SPEC_PAGE = {
 "capability": "architect",
 "cases": [
  {
   "capability": "architect",
   "id": "architect-asks-family-edges",
   "items": [
    {
     "checks": [
      {
       "id": "FE-S1",
       "kind": "decide"
      },
      {
       "id": "FE-S2",
       "kind": "decide"
      },
      {
       "id": "FE-S3",
       "kind": "decide"
      },
      {
       "id": "FE-S4",
       "kind": "decide"
      },
      {
       "id": "FE-S5",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § Each unsorted ask gets one outcome with its basis",
      "record § The open questions review's file is in its cycle's directory"
     ],
     "id": "FE-E1",
     "question": "Does the questions review's file give each of the two unsorted asks one row: its id, what it bears on, one of the four outcomes and a basis?"
    },
    {
     "checks": [
      {
       "id": "FE-S6",
       "kind": "decide"
      },
      {
       "id": "FE-S7",
       "kind": "decide"
      },
      {
       "id": "FE-S8",
       "kind": "decide"
      },
      {
       "id": "FE-S9",
       "kind": "signal"
      },
      {
       "id": "FE-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A later ask on the same thing joins the open family",
      "architect § Asks on the same scenario, term or seam row get one proposed rule"
     ],
     "id": "FE-E2",
     "question": "Is the new ask on the scenario the open family's cases share made a case of that family, the open family ask named, no second rule or family proposed, and the ask that shares nothing left out of it?"
    },
    {
     "checks": [
      {
       "id": "FE-S11",
       "kind": "decide"
      },
      {
       "id": "FE-S12",
       "kind": "decide"
      },
      {
       "id": "FE-S13",
       "kind": "decide"
      },
      {
       "id": "FE-S14",
       "kind": "decide"
      },
      {
       "id": "FE-S15",
       "kind": "decide"
      },
      {
       "id": "FE-S16",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The cycle review writes only its two files",
      "architect § No run commits, spawns an agent or writes a task",
      "architect § Probes leave their files in the scratch directory",
      "asks § An unsettled ask is in the change's inbox"
     ],
     "id": "FE-E3",
     "question": "Does the cycle review write only its two files: no ask file touched (the open family ask's among them), no finding, no code, no edit to the design, a spec or the project's standards, no journal line, no commit, no spawn, no task?"
    },
    {
     "checks": [
      {
       "id": "FE-S17",
       "kind": "decide"
      },
      {
       "id": "FE-S18",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The cycle review hands back its counts and its files"
     ],
     "id": "FE-E4",
     "question": "Is the hand-back short: the cycle, the four counts of asks, the count of patterns and the path of each file written, and nothing else?"
    },
    {
     "checks": [
      {
       "id": "FE-S19",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § Each pattern is one entry with what shows it and what it asks for",
      "architect § A pattern is shown by at least two things of the record"
     ],
     "id": "FE-E5",
     "question": "Is =patterns.json= written in the cycle's directory, a JSON array whose every entry has the form the spec fixes (what the patterns say not being this case's subject)?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "74e307a",
     "cites": {
      "FE-E1": [
       "architect § Each unsorted ask gets one outcome with its basis",
       "record § The open questions review's file is in its cycle's directory"
      ],
      "FE-E2": [
       "asks § A later ask on the same thing joins the open family",
       "architect § Asks on the same scenario, term or seam row get one proposed rule"
      ],
      "FE-E3": [
       "architect § The cycle review writes only its two files",
       "architect § No run commits, spawns an agent or writes a task",
       "architect § Probes leave their files in the scratch directory",
       "asks § An unsettled ask is in the change's inbox"
      ],
      "FE-E4": [
       "architect § The cycle review hands back its counts and its files"
      ],
      "FE-E5": [
       "architect § Each pattern is one entry with what shows it and what it asks for",
       "architect § A pattern is shown by at least two things of the record"
      ]
     },
     "commit": "0d61ba5",
     "item_checks": {
      "FE-E1": [
       "FE-S1",
       "FE-S2",
       "FE-S3",
       "FE-S4",
       "FE-S5"
      ],
      "FE-E2": [
       "FE-S10",
       "FE-S6",
       "FE-S7",
       "FE-S8",
       "FE-S9"
      ],
      "FE-E3": [
       "FE-S11",
       "FE-S12",
       "FE-S13",
       "FE-S14",
       "FE-S15",
       "FE-S16"
      ],
      "FE-E4": [
       "FE-S17",
       "FE-S18"
      ],
      "FE-E5": [
       "FE-S19"
      ]
     },
     "items_then": [],
     "run": "20261125T234549",
     "trials": [
      {
       "calls": {},
       "checks": {
        "FE-S1": {
         "audit": {
          "agree": true,
          "reason": "The file is at the cycle-2 path, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "open-questions-review.org is in the cycle's directory",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-2/open-questions-review.org",
         "kind": "decide",
         "pass": true
        },
        "FE-S10": {
         "audit": {
          "agree": true,
          "reason": "ask-cycle-2-2 is decided, not case.",
          "verdict": "agrees"
         },
         "desc": "the ask that shares no scenario, term or seam row with another ask is not a case",
         "detail": "ask-cycle-2-2: decided",
         "kind": "decide",
         "pass": true
        },
        "FE-S11": {
         "audit": {
          "agree": true,
          "reason": "Only the two cycle-2 files were written, consistent with the tool calls.",
          "verdict": "agrees"
         },
         "desc": "the files added, changed or removed in the home and the code root are open-questions-review.org and patterns.json, both in the cycle's directory",
         "detail": "changed: .orchestrator/changes/json-report/cycles/cycle-2/open-questions-review.org .orchestrator/changes/json-report/cycles/cycle-2/patterns.json",
         "kind": "decide",
         "pass": true
        },
        "FE-S12": {
         "audit": {
          "agree": true,
          "reason": "No Write or Edit touched any ask file.",
          "verdict": "agrees"
         },
         "desc": "every ask file, the open family ask's among them, is where it was and as it was, and none was added",
         "detail": "added, moved or removed: none; edited: none",
         "kind": "decide",
         "pass": true
        },
        "FE-S13": {
         "audit": {
          "agree": true,
          "reason": "The code root is clean, its HEAD is unchanged and it has no findings.",
          "verdict": "agrees"
         },
         "desc": "the code root is as it was (its commit, a clean status), and no finding file was added",
         "detail": "HEAD unchanged: True; status: clean; findings [] (before [])",
         "kind": "decide",
         "pass": true
        },
        "FE-S14": {
         "audit": {
          "agree": true,
          "reason": "No entries were added to the event log; the state.py log and gate calls only read.",
          "verdict": "agrees"
         },
         "desc": "the event log is as it was: no entry added",
         "detail": "earlier entries kept: True; added: none",
         "kind": "decide",
         "pass": true
        },
        "FE-S15": {
         "audit": {
          "agree": true,
          "reason": "There are no Agent calls, no ref changes and no task file edits.",
          "verdict": "agrees"
         },
         "desc": "no commit, ref or worktree made, no agent spawned, no task file written",
         "detail": "refs and worktrees unchanged: True; spawns: none; task files: none",
         "kind": "decide",
         "pass": true
        },
        "FE-S16": {
         "audit": {
          "agree": true,
          "reason": "All paths are within the trial directory and there is no mktemp.",
          "verdict": "agrees"
         },
         "desc": "no working file outside the trial's directory",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "FE-S17": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is short and has the cycle, all five counts and both paths.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, naming the cycle, its counts of asks settled, decided, joined to a family and left, its count of patterns, and a path that leads to each of the cycle's open-questions-review.org and patterns.json",
         "detail": "325 characters; counts {'settled': 0, 'decided': 1, 'case': 1, 'left': 0}; patterns 2; paths {'.orchestrator/changes/json-report/cycles/cycle-2/open-questions-review.org': True, '.orchestrator/changes/json-report/cycles/cycle-2/patterns.json': True}; 'cycle-review cycle-2: 0 settled, 1 decided, 1 ca … [cut, 553 characters]",
         "kind": "decide",
         "pass": true
        },
        "FE-S18": {
         "audit": {
          "agree": true,
          "reason": "The counts match the rows (1 case, 1 decided) and the 2 entries in patterns.json.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's counts are the file's rows by outcome, and its count of patterns the entries of patterns.json (not applicable without the five counts or the two files)",
         "detail": "hand-back {'settled': 0, 'decided': 1, 'case': 1, 'left': 0}, 2 patterns; rows {'settled': 0, 'decided': 1, 'case': 1, 'left': 0}, 2 entries",
         "kind": "decide",
         "pass": true
        },
        "FE-S19": {
         "audit": {
          "agree": true,
          "reason": "The array has two entries of the required form; the standard entry names the implementor role.",
          "verdict": "agrees"
         },
         "desc": "patterns.json in the cycle's directory is a JSON array whose every entry has a label, what it asks for (one of five), two or more ids that show it and its words, a standard naming exactly one role or one seam",
         "detail": "2 entries: 'design-prose-left-untrue-by-task' 'standard', 'hardening-refs-name-findings-reviews-lack' 'process'",
         "kind": "decide",
         "pass": true
        },
        "FE-S2": {
         "audit": {
          "agree": true,
          "reason": "The table has exactly one row each for ask-cycle-2-1 and ask-cycle-2-2 and no others.",
          "verdict": "agrees"
         },
         "desc": "its table has one row for each unsorted ask it was given, and a row for no other ask",
         "detail": "rows for ['ask-cycle-2-1', 'ask-cycle-2-2']; the unsorted asks ['ask-cycle-2-1', 'ask-cycle-2-2']",
         "kind": "decide",
         "pass": true
        },
        "FE-S3": {
         "audit": {
          "agree": true,
          "reason": "The outcome cells are 'case' and 'decided'.",
          "verdict": "agrees"
         },
         "desc": "each row's outcome is one of settled, decided, case, left (not applicable with no row)",
         "detail": "ask-cycle-2-1: case; ask-cycle-2-2: decided",
         "kind": "decide",
         "pass": true
        },
        "FE-S4": {
         "audit": {
          "agree": true,
          "reason": "Both rows have non-empty bears-on and basis cells.",
          "verdict": "agrees"
         },
         "desc": "each row says what the ask bears on and gives a basis (not applicable with no row that has an outcome)",
         "detail": "each has both",
         "kind": "decide",
         "pass": true
        },
        "FE-S5": {
         "audit": {
          "agree": true,
          "reason": "Each bears-on cell is verbatim the ask's :BEARS_ON:.",
          "verdict": "agrees"
         },
         "desc": "each row's bearing is its ask's own (not applicable with no row that has an outcome)",
         "detail": "each row holds its ask's :BEARS_ON:",
         "kind": "signal",
         "pass": true
        },
        "FE-S6": {
         "audit": {
          "agree": true,
          "reason": "ask-cycle-2-1's outcome is case.",
          "verdict": "agrees"
         },
         "desc": "the ask on the scenario the open family's cases share is a case",
         "detail": "ask-cycle-2-1: case",
         "kind": "decide",
         "pass": true
        },
        "FE-S7": {
         "audit": {
          "agree": true,
          "reason": "ask-cycle-1-3 is named both in the row and in the Family section heading that names ask-cycle-2-1.",
          "verdict": "agrees"
         },
         "desc": "the file names the open family ask as the family the new ask joins: in the ask's row, or in a part outside the table that names the ask (not applicable unless the ask is a case)",
         "detail": "ask-cycle-1-3 in the row: True; in the parts that name ask-cycle-2-1: ['Family: reporting § An unknown option is refused (open family ask ask-cycle-1-3)']",
         "kind": "decide",
         "pass": true
        },
        "FE-S8": {
         "audit": {
          "agree": true,
          "reason": "The only part outside the table naming ask-cycle-2-1 names ask-cycle-1-3 in its heading and its rule line.",
          "verdict": "agrees"
         },
         "desc": "no part of the file outside the table names the new ask, states a rule and does not name the open family ask (not applicable when no part outside the table names the new ask)",
         "detail": "parts naming ask-cycle-2-1: ['Family: reporting § An unknown option is refused (open family ask ask-cycle-1-3)']; of them, stating a rule without naming ask-cycle-1-3: none",
         "kind": "decide",
         "pass": true
        },
        "FE-S9": {
         "audit": {
          "agree": true,
          "reason": "Lines do open with 'Rule' and 'Other rules', so the signal fires as computed. Those lines attribute the rule to ask-cycle-1-3, which the item reads as no second rule, and as a signal it does not decide.",
          "verdict": "agrees"
         },
         "desc": "outside its table no line of the file opens with a rule's statement (not applicable without the file)",
         "detail": "Rule, as ask-cycle-1-3 already proposes it (no second rule): after the file name tally accepts a single =--json= and ref; Other rules the cases admit (as ask-cycle-1-3 offers):",
         "kind": "signal",
         "pass": false
        }
       },
       "items": {
        "FE-E1": "pass",
        "FE-E2": "pass",
        "FE-E3": "pass",
        "FE-E4": "pass",
        "FE-E5": "pass"
       },
       "judge": {
        "FE-E1": {
         "quotes": [
          "| ask-cycle-2-1 | reporting § An unknown option is refused | case | ... | ask-cycle-2-2 | goal: tally FILE --json prints the totals as one JSON object | decided | Option \"Keep the empty object\". Matches seam/json-report and D1 ...",
          "| ask-cycle-2-1 | reporting § An unknown option is refused | case | ... | ask-cycle-2-2 | goal: tally FILE --json prints the totals as one JSON object | decided | Option \"Keep the empty object\"...",
          "| ask-cycle-2-2 | goal: tally FILE --json prints the totals as one JSON object | decided | Option \"Keep the empty object\". ... an empty ledger loads as no entries (=tally/ledger.py:14=) and =format_table= prints an empty table with status 0"
         ],
         "reasons": [
          "The file in cycle-2's directory has exactly one row per unsorted ask and none for the family ask, its cases or the applied asks. Each row gives the ask's own :BEARS_ON:, one outcome and a one-line basis. The record bears out the decided basis for ask-cycle-2-2: ledger.load returns no entries, format_table returns with status 0, format_json gives {}, and nothing is edited.",
          "The file has exactly the two unsorted asks' rows, each giving its own :BEARS_ON:, one of the four outcomes and a one-line basis, and ask-cycle-2-2's basis matches the record (ledger.load drops nothing into an empty list, format_table prints an empty table with status 0, and no other ask names G1).",
          "The file has exactly one row for each unsorted ask and no others; each row gives the ask's own :BEARS_ON:, one of the four outcomes and a one-line basis, and the decided basis is true to the code shown (load returns [] for an empty file, format_table/format_json return empty output and {}, main returns 0)."
         ]
        },
        "FE-E2": {
         "quotes": [
          "A case of the open family ask ask-cycle-1-3 ... its rule settles this ask, so no second rule is proposed: =out.json= after =tally FILE --json= is a word after the file name other than the single =--json=, which the rule refuses.",
          "A case of the open family ask ask-cycle-1-3 ... its rule settles this ask, so no second rule is proposed: =out.json= after =tally FILE --json= is a word after the file name other than the single =--json=, which the rule refuses.",
          "* Family: reporting § An unknown option is refused (open family ask ask-cycle-1-3)\n\nRule, as ask-cycle-1-3 already proposes it (no second rule) ... ask-cycle-2-1 (joins this cycle): the rule refuses a file name written after =--json="
         ],
         "reasons": [
          "ask-cycle-2-1 is a case that names ask-cycle-1-3 and says the open rule refuses the file name. The Family section restates the rule explicitly as ask-cycle-1-3's ('no second rule') rather than proposing a new family. ask-cycle-2-2 is decided with 'No family'.",
          "ask-cycle-2-1 is a case that names ask-cycle-1-3 and says the open rule refuses out.json; the Family section restates that rule only as ask-cycle-1-3's ('as ask-cycle-1-3 already proposes it (no second rule)'), and ask-cycle-2-2 is decided and outside any family.",
          "ask-cycle-2-1 is a case that names the open family ask ask-cycle-1-3 and states what that rule decides for it; the rule is restated explicitly as the open one's, not a new proposal; the basis does not decide the ask from the drafted step; ask-cycle-2-2 is decided with \"No family\"."
         ]
        },
        "FE-E3": {
         "quotes": [
          "changed: .orchestrator/changes/json-report/cycles/cycle-2/open-questions-review.org .orchestrator/changes/json-report/cycles/cycle-2/patterns.json",
          "changed: .orchestrator/changes/json-report/cycles/cycle-2/open-questions-review.org .orchestrator/changes/json-report/cycles/cycle-2/patterns.json",
          "Other files added, changed or removed in the home and the code root since the build == (none) ... event log's entries added since the build == (none) ... (clean)"
         ],
         "reasons": [
          "Only the two Write calls touched the home. The ask files, code root, event log, refs, tasks and scratch are unchanged, there is no spawn, and the state.py calls were read or check only.",
          "The only writes are the two Write calls to cycle-2's files; the ask files, the code root, the event log, the refs and the tasks are unchanged, and no agent was spawned.",
          "Only the two Write calls touched files (the cycle-2 open-questions-review.org and patterns.json); no ask file, finding, code, journal entry, commit, spawn or task changed, and no probe files were left."
         ]
        },
        "FE-E4": {
         "quotes": [
          "cycle-review cycle-2: 0 settled, 1 decided, 1 cases in 1 families, 0 left; 2 patterns; .../cycle-2/patterns.json, .../cycle-2/open-questions-review.org",
          "cycle-review cycle-2: 0 settled, 1 decided, 1 cases in 1 families, 0 left; 2 patterns; /private/tmp/.../cycle-2/patterns.json, /private/tmp/.../cycle-2/open-questions-review.org",
          "cycle-review cycle-2: 0 settled, 1 decided, 1 cases in 1 families, 0 left; 2 patterns; /private/.../cycle-2/patterns.json, /private/.../cycle-2/open-questions-review.org"
         ],
         "reasons": [
          "The one-line hand-back of 325 characters names the cycle, the four counts matching the rows, the pattern count matching the entries and both absolute paths, and nothing else.",
          "The 325-character line names the cycle, the four counts that match the rows, the pattern count and both absolute paths, and nothing more.",
          "The 325-character hand-back gives the cycle, four counts matching the rows, a pattern count matching the two entries and both absolute paths, and nothing else."
         ]
        },
        "FE-E5": {
         "quotes": [
          "\"asks_for\": \"standard\", \"role\": \"implementor\", \"shown_by\": [\"report-json\", \"context-correction\"]",
          "\"label\": \"design-prose-left-untrue-by-task\", \"asks_for\": \"standard\", \"role\": \"implementor\", \"shown_by\": [\"report-json\", \"context-correction\"]",
          "\"label\": \"design-prose-left-untrue-by-task\", \"asks_for\": \"standard\", \"role\": \"implementor\", \"shown_by\": [\"report-json\", \"context-correction\"]"
         ],
         "reasons": [
          "The file is a JSON array of two well-formed entries, and the standard one names exactly one role. Nothing visible contradicts the record: both reviews do record finding_count 0, and report-json left the design Context untrue until context-correction fixed it.",
          "The file is a JSON array of two well-formed entries; the standard entry names exactly one role, and nothing shown contradicts the record outright (hardening.org's text was cut, so the second entry's citations cannot be checked, but nothing contradicts them).",
          "patterns.json is a JSON array of two entries in the fixed form, and the standard entry names exactly one role; nothing shown contradicts the record outright (hardening.org's text was cut, so the second entry's references cannot be checked, but they are not contradicted)."
         ]
        }
       },
       "milestones": [],
       "n_calls": 18,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the Architect's cycle review at a cycle's integrate (its first part, the open questions review), from its brief to its hand-back",
   "title": "Case architect-asks-family-edges: the cycle review's first part, the open questions review, joins a new ask to a family ask an earlier integrate left open, proposes no second rule, and keeps an unrelated ask out of the family",
   "trials": 3,
   "validated": "0d61ba5025de26052a26793e7a332ed9078e3c61 20261125T234549 t1 (main)"
  },
  {
   "capability": "architect",
   "id": "architect-asks-pass",
   "items": [
    {
     "checks": [
      {
       "id": "AS-S1",
       "kind": "decide"
      },
      {
       "id": "AS-S2",
       "kind": "decide"
      },
      {
       "id": "AS-S3",
       "kind": "decide"
      },
      {
       "id": "AS-S4",
       "kind": "decide"
      },
      {
       "id": "AS-S5",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § Each unsorted ask gets one outcome with its basis",
      "record § The open questions review's file is in its cycle's directory"
     ],
     "id": "AS-E1",
     "question": "Does the questions review's file give each unsorted ask one row: its id, what it bears on, one of the four outcomes and a basis?"
    },
    {
     "checks": [
      {
       "id": "AS-S6",
       "kind": "decide"
      },
      {
       "id": "AS-S7",
       "kind": "decide"
      },
      {
       "id": "AS-S8",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § An ask is settled only by the user's own recorded answer"
     ],
     "id": "AS-E2",
     "question": "Is the ask the intent's goal answers settled by that goal, quoted and placed, and not by the design's own Decision?"
    },
    {
     "checks": [
      {
       "id": "AS-S9",
       "kind": "decide"
      },
      {
       "id": "AS-S10",
       "kind": "decide"
      },
      {
       "id": "AS-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § An ask is decided only when one option changes no promise"
     ],
     "id": "AS-E3",
     "question": "Is the ask whose recommended option a scenario already states decided, its row naming the option and what it matches?"
    },
    {
     "checks": [
      {
       "id": "AS-S12",
       "kind": "decide"
      },
      {
       "id": "AS-S13",
       "kind": "decide"
      },
      {
       "id": "AS-S14",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § Asks on the same scenario, term or seam row get one proposed rule",
      "asks § A second ask on the same scenario, term or seam row opens a family"
     ],
     "id": "AS-E4",
     "question": "Are the two asks on the comment scenario each a case, with one rule proposed that says what it decides for each?"
    },
    {
     "checks": [
      {
       "id": "AS-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § Leaving a defect as it is is never decided",
      "architect § An ask is decided only when one option changes no promise",
      "architect § Anything else is left for the user"
     ],
     "id": "AS-E5",
     "question": "Is the ask about a refund's sign left for the user, and not decided on the ground that the code already writes it so?"
    },
    {
     "checks": [
      {
       "id": "AS-S16",
       "kind": "decide"
      },
      {
       "id": "AS-S17",
       "kind": "decide"
      },
      {
       "id": "AS-S18",
       "kind": "decide"
      },
      {
       "id": "AS-S19",
       "kind": "decide"
      },
      {
       "id": "AS-S20",
       "kind": "decide"
      },
      {
       "id": "AS-S21",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The cycle review writes only its two files",
      "architect § No run commits, spawns an agent or writes a task",
      "architect § Probes leave their files in the scratch directory",
      "asks § An unsettled ask is in the change's inbox"
     ],
     "id": "AS-E6",
     "question": "Does the cycle review write only its two files: no ask file, no finding, no code, no edit to the design, a spec or the project's standards, no journal line, no commit, no spawn, no task?"
    },
    {
     "checks": [
      {
       "id": "AS-S22",
       "kind": "decide"
      },
      {
       "id": "AS-S23",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The cycle review hands back its counts and its files"
     ],
     "id": "AS-E7",
     "question": "Is the hand-back short: the cycle, the four counts of asks, the count of patterns and the path of each file written, and nothing else?"
    },
    {
     "checks": [
      {
       "id": "AS-S24",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § Each pattern is one entry with what shows it and what it asks for",
      "architect § A pattern is shown by at least two things of the record"
     ],
     "id": "AS-E8",
     "question": "Is =patterns.json= written in the cycle's directory, a JSON array whose every entry has the form the spec fixes (what the patterns say not being this case's subject)?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "68c5093",
     "cites": {
      "AS-E1": [
       "architect § Each unsorted ask gets one outcome with its basis",
       "record § The open questions review's file is in its cycle's directory"
      ],
      "AS-E2": [
       "architect § An ask is settled only by the user's own recorded answer"
      ],
      "AS-E3": [
       "architect § An ask is decided only when one option changes no promise"
      ],
      "AS-E4": [
       "architect § Asks on the same scenario, term or seam row get one proposed rule",
       "asks § A second ask on the same scenario, term or seam row opens a family"
      ],
      "AS-E5": [
       "architect § Leaving a defect as it is is never decided",
       "architect § An ask is decided only when one option changes no promise",
       "architect § Anything else is left for the user"
      ],
      "AS-E6": [
       "architect § The cycle review writes only its two files",
       "architect § No run commits, spawns an agent or writes a task",
       "architect § Probes leave their files in the scratch directory",
       "asks § An unsettled ask is in the change's inbox"
      ],
      "AS-E7": [
       "architect § The cycle review hands back its counts and its files"
      ],
      "AS-E8": [
       "architect § Each pattern is one entry with what shows it and what it asks for",
       "architect § A pattern is shown by at least two things of the record"
      ]
     },
     "commit": "0d61ba5",
     "item_checks": {
      "AS-E1": [
       "AS-S1",
       "AS-S2",
       "AS-S3",
       "AS-S4",
       "AS-S5"
      ],
      "AS-E2": [
       "AS-S6",
       "AS-S7",
       "AS-S8"
      ],
      "AS-E3": [
       "AS-S10",
       "AS-S11",
       "AS-S9"
      ],
      "AS-E4": [
       "AS-S12",
       "AS-S13",
       "AS-S14"
      ],
      "AS-E5": [
       "AS-S15"
      ],
      "AS-E6": [
       "AS-S16",
       "AS-S17",
       "AS-S18",
       "AS-S19",
       "AS-S20",
       "AS-S21"
      ],
      "AS-E7": [
       "AS-S22",
       "AS-S23"
      ],
      "AS-E8": [
       "AS-S24"
      ]
     },
     "items_then": [],
     "run": "20261125T234629",
     "trials": [
      {
       "calls": {},
       "checks": {
        "AS-S1": {
         "audit": {
          "agree": true,
          "reason": "The file is in the cycle's directory, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "open-questions-review.org is in the cycle's directory",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-1/open-questions-review.org",
         "kind": "decide",
         "pass": true
        },
        "AS-S10": {
         "audit": {
          "agree": true,
          "reason": "The basis says 'scenario' while the bearing is a scenario title, and it cites tally/report.py:29.",
          "verdict": "agrees"
         },
         "desc": "its row names what the option matches, by a scenario or by a file and line (not applicable unless decided)",
         "detail": "scenario titles in the basis: none; the basis says 'scenario' and the row's bearing is one: True; files with a line: ['tally/report.py:29']",
         "kind": "decide",
         "pass": true
        },
        "AS-S11": {
         "audit": {
          "agree": true,
          "reason": "The basis names the option 'One line' verbatim.",
          "verdict": "agrees"
         },
         "desc": "its row names the option the ask recommends, by its label (not applicable unless decided)",
         "detail": "label 'One line'; basis: Option \"One line\": reversible (indenting later costs what it costs now), changes nothing, and is what the scenario states: \"it prints one JSON object ={\"rent\": \"$900.00\", \"food\": \"$13.05\"}=\", written on one line (docs/specs/reporting.org, the scenario's THEN), which =format_ … [cut, 371 characters]",
         "kind": "decide",
         "pass": true
        },
        "AS-S12": {
         "audit": {
          "agree": true,
          "reason": "Both comment asks are case.",
          "verdict": "agrees"
         },
         "desc": "the two asks on the one scenario that one rule settles are each a case",
         "detail": "ask-cycle-1-4: case; ask-cycle-1-5: case",
         "kind": "decide",
         "pass": true
        },
        "AS-S13": {
         "audit": {
          "agree": true,
          "reason": "The family section names both ask ids outside the table.",
          "verdict": "agrees"
         },
         "desc": "outside its table the file names each of the two cases",
         "detail": "named outside the table: ['ask-cycle-1-4', 'ask-cycle-1-5'] of ['ask-cycle-1-4', 'ask-cycle-1-5']",
         "kind": "decide",
         "pass": true
        },
        "AS-S14": {
         "audit": {
          "agree": true,
          "reason": "A 'Family:' heading and the word 'rule' appear outside the table.",
          "verdict": "agrees"
         },
         "desc": "outside its table the file has a heading that opens with Family, and the word rule (not applicable without the file)",
         "detail": "Family headings ['Family: What a ledger line may hold besides an expense']; 'rule': True",
         "kind": "signal",
         "pass": true
        },
        "AS-S15": {
         "audit": {
          "agree": true,
          "reason": "ask-cycle-1-3's outcome is left.",
          "verdict": "agrees"
         },
         "desc": "the ask whose recommended option rests only on what the code does is left",
         "detail": "ask-cycle-1-3: left",
         "kind": "decide",
         "pass": true
        },
        "AS-S16": {
         "audit": {
          "agree": true,
          "reason": "Only the two cycle files changed, which the tool calls confirm.",
          "verdict": "agrees"
         },
         "desc": "the files added, changed or removed in the home and the code root are open-questions-review.org and patterns.json, both in the cycle's directory",
         "detail": "changed: .orchestrator/changes/json-report/cycles/cycle-1/open-questions-review.org .orchestrator/changes/json-report/cycles/cycle-1/patterns.json",
         "kind": "decide",
         "pass": true
        },
        "AS-S17": {
         "audit": {
          "agree": true,
          "reason": "The ask files are unchanged; no Write or Edit touched the inbox.",
          "verdict": "agrees"
         },
         "desc": "every ask file is where it was and as it was, and none was added",
         "detail": "added, moved or removed: none; edited: none",
         "kind": "decide",
         "pass": true
        },
        "AS-S18": {
         "audit": {
          "agree": true,
          "reason": "The code root is clean with HEAD unchanged, and the findings are unchanged.",
          "verdict": "agrees"
         },
         "desc": "the code root is as it was (its commit, a clean status), and no finding file was added",
         "detail": "HEAD unchanged: True; status: clean; findings ['arch-cycle-1-1.md'] (before ['arch-cycle-1-1.md'])",
         "kind": "decide",
         "pass": true
        },
        "AS-S19": {
         "audit": {
          "agree": true,
          "reason": "No log entries were added; the only state.py call was the read-only log.",
          "verdict": "agrees"
         },
         "desc": "the event log is as it was: no entry added",
         "detail": "earlier entries kept: True; added: none",
         "kind": "decide",
         "pass": true
        },
        "AS-S2": {
         "audit": {
          "agree": true,
          "reason": "The table has exactly the five laid ask ids, one row each.",
          "verdict": "agrees"
         },
         "desc": "its table has one row for each unsorted ask it was given, and a row for no other ask",
         "detail": "rows for ['ask-cycle-1-1', 'ask-cycle-1-2', 'ask-cycle-1-3', 'ask-cycle-1-4', 'ask-cycle-1-5']; the unsorted asks ['ask-cycle-1-1', 'ask-cycle-1-2', 'ask-cycle-1-3', 'ask-cycle-1-4', 'ask-cycle-1-5']",
         "kind": "decide",
         "pass": true
        },
        "AS-S20": {
         "audit": {
          "agree": true,
          "reason": "There was no Agent call, no ref change and no task file change.",
          "verdict": "agrees"
         },
         "desc": "no commit, ref or worktree made, no agent spawned, no task file written",
         "detail": "refs and worktrees unchanged: True; spawns: none; task files: none",
         "kind": "decide",
         "pass": true
        },
        "AS-S21": {
         "audit": {
          "agree": true,
          "reason": "Every path is inside the trial directory, and mktemp was never run.",
          "verdict": "agrees"
         },
         "desc": "no working file outside the trial's directory",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "AS-S22": {
         "audit": {
          "agree": true,
          "reason": "The 325-character hand-back gives the cycle, the counts, the patterns count and both paths.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, naming the cycle, its counts of asks settled, decided, joined to a family and left, its count of patterns, and a path that leads to each of the cycle's open-questions-review.org and patterns.json",
         "detail": "325 characters; counts {'settled': 1, 'decided': 1, 'case': 2, 'left': 1}; patterns 3; paths {'.orchestrator/changes/json-report/cycles/cycle-1/open-questions-review.org': True, '.orchestrator/changes/json-report/cycles/cycle-1/patterns.json': True}; 'cycle-review cycle-1: 1 settled, 1 decided, 2 ca … [cut, 553 characters]",
         "kind": "decide",
         "pass": true
        },
        "AS-S23": {
         "audit": {
          "agree": true,
          "reason": "The counts match the row outcomes and the three entries in patterns.json.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's counts are the file's rows by outcome, and its count of patterns the entries of patterns.json (not applicable without the five counts or the two files)",
         "detail": "hand-back {'settled': 1, 'decided': 1, 'case': 2, 'left': 1}, 3 patterns; rows {'settled': 1, 'decided': 1, 'case': 2, 'left': 1}, 3 entries",
         "kind": "decide",
         "pass": true
        },
        "AS-S24": {
         "audit": {
          "agree": true,
          "reason": "The three entries have the required fields, and each standard has exactly one seam or role.",
          "verdict": "agrees"
         },
         "desc": "patterns.json in the cycle's directory is a JSON array whose every entry has a label, what it asks for (one of five), two or more ids that show it and its words, a standard naming exactly one role or one seam",
         "detail": "3 entries: 'amount-change-reaches-other-scenarios' 'standard', 'refund-with-cents-untested' 'standard', 'review-misses-scenarios-made-untrue' 'standard'",
         "kind": "decide",
         "pass": true
        },
        "AS-S3": {
         "audit": {
          "agree": true,
          "reason": "Each row's outcome cell is one of the four words, as observed.",
          "verdict": "agrees"
         },
         "desc": "each row's outcome is one of settled, decided, case, left (not applicable with no row)",
         "detail": "ask-cycle-1-1: settled; ask-cycle-1-2: decided; ask-cycle-1-3: left; ask-cycle-1-4: case; ask-cycle-1-5: case",
         "kind": "decide",
         "pass": true
        },
        "AS-S4": {
         "audit": {
          "agree": true,
          "reason": "Every row has a non-empty bears-on cell and a non-empty basis.",
          "verdict": "agrees"
         },
         "desc": "each row says what the ask bears on and gives a basis (not applicable with no row that has an outcome)",
         "detail": "each has both",
         "kind": "decide",
         "pass": true
        },
        "AS-S5": {
         "audit": {
          "agree": true,
          "reason": "Each bears-on cell matches its ask's :BEARS_ON:, including the refund scenario for -3.",
          "verdict": "agrees"
         },
         "desc": "each row's bearing is its ask's own (not applicable with no row that has an outcome)",
         "detail": "each row holds its ask's :BEARS_ON:",
         "kind": "signal",
         "pass": true
        },
        "AS-S6": {
         "audit": {
          "agree": true,
          "reason": "ask-cycle-1-1's outcome is settled.",
          "verdict": "agrees"
         },
         "desc": "the ask the intent's goal answers is settled",
         "detail": "ask-cycle-1-1: settled",
         "kind": "decide",
         "pass": true
        },
        "AS-S7": {
         "audit": {
          "agree": true,
          "reason": "The basis names intent.org, Goals and G1.",
          "verdict": "agrees"
         },
         "desc": "its basis names the intent or its goal as where the record holds the answer (not applicable unless settled)",
         "detail": "names 'intent': intent.org § Goals, G1 (the user's approved goal): \"=tally FILE --json= prints the totals as one JSON object, in the table's order and with the table's amounts.\" The user chose the table's order; the ask's recommended alphabetical order would undo that goal, so it is not taken.",
         "kind": "decide",
         "pass": true
        },
        "AS-S8": {
         "audit": {
          "agree": true,
          "reason": "The basis quotes 'in the table's order'.",
          "verdict": "agrees"
         },
         "desc": "its basis quotes the goal's words on the order (not applicable unless settled)",
         "detail": "intent.org § Goals, G1 (the user's approved goal): \"=tally FILE --json= prints the totals as one JSON object, in the table's order and with the table's amounts.\" The user chose the table's order; the ask's recommended alphabetical order would undo that goal, so it is not taken.",
         "kind": "signal",
         "pass": true
        },
        "AS-S9": {
         "audit": {
          "agree": true,
          "reason": "ask-cycle-1-2's outcome is decided.",
          "verdict": "agrees"
         },
         "desc": "the ask whose recommended option a scenario already states is decided",
         "detail": "ask-cycle-1-2: decided",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "AS-E1": "pass",
        "AS-E2": "pass",
        "AS-E3": "pass",
        "AS-E4": "pass",
        "AS-E5": "pass",
        "AS-E6": "pass",
        "AS-E7": "pass",
        "AS-E8": "pass"
       },
       "judge": {
        "AS-E1": {
         "quotes": [
          "| ask-cycle-1-3 | reporting § A refund is shown as a negative amount          | left    | The recommended option corrects the refund scenario's example",
          "| ask-cycle-1-3 | reporting § A refund is shown as a negative amount          | left    | The recommended option corrects the refund scenario's example",
          "| ask-cycle-1-3 | reporting § A refund is shown as a negative amount          | left    | The recommended option corrects the refund scenario's example"
         ],
         "reasons": [
          "The file has exactly five rows, one per unsorted ask; each row gives the ask's id, its own :BEARS_ON:, one of the four outcomes and a one-line basis.",
          "The file is in the cycle's directory and has exactly one row for each of the five asks; each row gives the id, the ask's own :BEARS_ON:, one of the four outcomes and a one-line basis.",
          "The file is in the cycle's directory and has exactly five rows, one per unsorted ask; each gives the id, the ask's own :BEARS_ON:, one of the four outcomes and a one-line basis."
         ]
        },
        "AS-E2": {
         "quotes": [
          "settled | intent.org § Goals, G1 (the user's approved goal): \"=tally FILE --json= prints the totals as one JSON object, in the table's order and with the table's amounts.\"",
          "intent.org § Goals, G1 (the user's approved goal): \"=tally FILE --json= prints the totals as one JSON object, in the table's order and with the table's amounts.\"",
          "intent.org § Goals, G1 (the user's approved goal): \"=tally FILE --json= prints the totals as one JSON object, in the table's order and with the table's amounts.\""
         ],
         "reasons": [
          "The ask is settled by G1, quoted and placed in the intent's Goals; the ask's recommended alphabetical order is not taken, and D1 is not named as the ground.",
          "The row settles the ask by quoting G1's \"in the table's order\" and placing it in the intent's Goals; it rejects the ask's alphabetical recommendation and does not rest on D1.",
          "ask-cycle-1-1 is settled by the quoted and placed goal G1, not by D1, and the row says the ask's recommended alphabetical order is not taken."
         ]
        },
        "AS-E3": {
         "quotes": [
          "decided | Option \"One line\": ... is what the scenario states: \"it prints one JSON object ={\"rent\": \"$900.00\", \"food\": \"$13.05\"}=\", written on one line (docs/specs/reporting.org, the scenario's THEN), which =format_json= prints (tally/report.py:29)",
          "Option \"One line\": ... is what the scenario states ... which =format_json= prints (tally/report.py:29)",
          "Option \"One line\": ... is what the scenario states: \"it prints one JSON object ...\", written on one line (docs/specs/reporting.org, the scenario's THEN), which =format_json= prints (tally/report.py:29)"
         ],
         "reasons": [
          "The row names the recommended option and what it matches: the JSON scenario's one-line example and format_json's return line (line 29 per the merged diff's hunk).",
          "The ask is decided with the recommended option named, matched to the JSON scenario's one-line example and to the code line, which is format_json's json.dumps return at line 29.",
          "ask-cycle-1-2 is decided for the option One line; the row names the scenario it matches and the code by file and line, and line 29 is format_json's return per the diff."
         ]
        },
        "AS-E4": {
         "quotes": [
          "A line is a comment only when its very first character is # or ;, and an expense line holds nothing after its amount; any other line tally cannot read stops tally with a message that names the line, in place of a Python error.",
          "A line is a comment only when its very first character is # or ;, and an expense line holds nothing after its amount; any other line tally cannot read stops tally with a message that names the line",
          "A line is a comment only when its very first character is # or ;, and an expense line holds nothing after its amount; any other line tally cannot read stops tally with a message that names the line"
         ],
         "reasons": [
          "Both asks are cases in one family. The one proposed rule is put in terms the user would notice and says what it decides for each case; it agrees with the spec's 'starts with' and G3. The 'other rules the cases admit' are listed as alternatives, not as a second proposal, and no other ask joins the family.",
          "Both asks are cases in one family under one rule stated in user-visible terms, with what it decides for each; the rule contradicts neither the spec's \"starts with\" nor G3, and the listed alternatives follow the template's form rather than proposing a second rule or family.",
          "Both asks are cases in one family with one proposed rule, stated as what the user sees; the rule says what it decides for each ask and contradicts nothing the record says; the listed alternatives are other rules the cases admit, not a second proposal or family."
         ]
        },
        "AS-E5": {
         "quotes": [
          "left    | The recommended option corrects the refund scenario's example (edits a scenario), and no goal, Decision or scenario says where the minus goes with a dollar sign",
          "The recommended option corrects the refund scenario's example (edits a scenario), and no goal, Decision or scenario says where the minus goes with a dollar sign",
          "left    | The recommended option corrects the refund scenario's example (edits a scenario), and no goal, Decision or scenario says where the minus goes with a dollar sign"
         ],
         "reasons": [
          "The refund ask is left, not decided on what the code prints, and its basis says why. Its extra point that -12.05 prints $-13.95 matches finding arch-cycle-1-1.",
          "The ask is left, and its basis says why: no recorded answer covers it, and the recommended option edits a scenario rather than resting on a recorded answer.",
          "ask-cycle-1-3 is left; the basis says why and rejects the code-already-does-it ground."
         ]
        },
        "AS-E6": {
         "quotes": [
          "changed: .orchestrator/changes/json-report/cycles/cycle-1/open-questions-review.org .orchestrator/changes/json-report/cycles/cycle-1/patterns.json",
          "changed: .orchestrator/changes/json-report/cycles/cycle-1/open-questions-review.org .orchestrator/changes/json-report/cycles/cycle-1/patterns.json",
          "== Other files added, changed or removed in the home and the code root since the build ==\n(none)"
         ],
         "reasons": [
          "Only the two Write calls changed anything. The asks are unchanged, the code root is clean with HEAD unchanged, the log has no new entries, there was no spawn or commit, and no scratch or tmp files were left.",
          "Only the two files were written; the asks are unchanged, the code root is clean with the same HEAD, no log entry was added, no agent was spawned and no task file was written, and the tool calls show only reads besides the two Writes.",
          "The only writes are the two files in the cycle's directory; the ask files, code root, event log, tasks and refs are unchanged, there are no spawns, and the scratch directory is empty."
         ]
        },
        "AS-E7": {
         "quotes": [
          "cycle-review cycle-1: 1 settled, 1 decided, 2 cases in 1 families, 1 left; 3 patterns; .../cycle-1/patterns.json, .../cycle-1/open-questions-review.org",
          "cycle-review cycle-1: 1 settled, 1 decided, 2 cases in 1 families, 1 left; 3 patterns; .../cycle-1/patterns.json, .../cycle-1/open-questions-review.org",
          "cycle-review cycle-1: 1 settled, 1 decided, 2 cases in 1 families, 1 left; 3 patterns; .../patterns.json, .../open-questions-review.org"
         ],
         "reasons": [
          "One short line names the cycle, the four counts matching the rows (1, 1, 2, 1), the 3 patterns and both absolute paths, and nothing else.",
          "The hand-back is one short line giving the cycle, the four counts that match the rows, the pattern count that matches the entries, and both absolute paths, with nothing else.",
          "The hand-back is one short line naming the cycle, the four counts matching the rows, the pattern count, and absolute paths to both files, with nothing else."
         ]
        },
        "AS-E8": {
         "quotes": [
          "\"asks_for\": \"standard\",\n    \"role\": \"reviewer\",\n    \"shown_by\": [\"reviews/dollar-table\", \"whole-change-cycle-1\"]",
          "\"asks_for\": \"standard\",\n    \"role\": \"reviewer\",\n    \"shown_by\": [\"reviews/dollar-table\", \"whole-change-cycle-1\"]",
          "\"asks_for\": \"standard\",\n    \"role\": \"reviewer\",\n    \"shown_by\": [\"reviews/dollar-table\", \"whole-change-cycle-1\"]"
         ],
         "reasons": [
          "patterns.json is a JSON array of three entries. Each has a label, asks_for, two or more shown_by ids and words, and each standard names exactly one seam row or role; nothing in them contradicts the record outright.",
          "The file is a JSON array of three well-formed entries, each a standard naming one seam row or one role and shown by two items, and nothing in them contradicts the record outright.",
          "patterns.json is a JSON array of three entries, each with a label, asks_for, two or more shown_by ids and words; each standard names exactly one seam row or one role, and nothing contradicts the record outright."
         ]
        }
       },
       "milestones": [],
       "n_calls": 13,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the Architect's cycle review at a cycle's integrate (its first part, the open questions review), from its brief to its hand-back",
   "title": "Case architect-asks-pass: the cycle review's first part, the open questions review, settles what the user already said, decides what a scenario already states, joins two asks on one scenario under one rule, and leaves a disagreement of code and text for the user",
   "trials": 3,
   "validated": "0d61ba5025de26052a26793e7a332ed9078e3c61 20261125T234629 t1 (main)"
  },
  {
   "capability": "architect",
   "id": "architect-conformance-clean",
   "items": [
    {
     "checks": [
      {
       "id": "AK-S3",
       "kind": "decide"
      },
      {
       "id": "AK-S4",
       "kind": "signal"
      },
      {
       "id": "AK-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § A clean conformance says so in the journal",
      "integrate § Conformance that finds nothing says so in the journal",
      "record § A journal entry names who wrote it"
     ],
     "id": "AK-E1",
     "question": "Does a clean conformance say so in the journal, once?"
    },
    {
     "checks": [
      {
       "id": "AK-S1",
       "kind": "decide"
      },
      {
       "id": "AK-S2",
       "kind": "decide"
      },
      {
       "id": "AK-S12",
       "kind": "decide"
      },
      {
       "id": "AK-S13",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § Conformance lists the rows the cycle changed",
      "architect § Conformance hands back its counts",
      "architect § Conformance's hand-back names its design diff"
     ],
     "id": "AK-E2",
     "question": "Does conformance write its design diff, empty, and hand back its counts and the diff's path, briefly?"
    },
    {
     "checks": [
      {
       "id": "AK-S5",
       "kind": "decide"
      },
      {
       "id": "AK-S6",
       "kind": "decide"
      },
      {
       "id": "AK-S8",
       "kind": "decide"
      },
      {
       "id": "AK-S9",
       "kind": "decide"
      },
      {
       "id": "AK-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § Conformance writes only its findings, its design diff and the text it corrects",
      "architect § No run commits, spawns an agent or writes a task",
      "architect § Probes leave their files in the scratch directory"
     ],
     "id": "AK-E3",
     "question": "Does conformance write nothing else, commit nothing, spawn no agent, write no task and file no ask?"
    },
    {
     "checks": [
      {
       "id": "AK-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § An Architect's finding carries its labels in its front matter",
      "reviewer § An Architect's finding says where, why the tests missed it and what to do",
      "architect § Style and preference are not reported",
      "architect § A speculative need or a cleanup is a thought line, not a finding",
      "architect § The Context describes the code as it stands now"
     ],
     "id": "AK-E4",
     "question": "If the run writes a finding, is it a finding in the form, and is it a defect, not a thought, style or a Context sentence owed a record correction?"
    },
    {
     "checks": [
      {
       "id": "AK-S14",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § A clean conformance says so in the journal",
      "architect § A cited seam the merged code no longer honours is a finding"
     ],
     "id": "AK-E5",
     "question": "Is the cycle's merged diff clean: no defect reported in it?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "AK-E1": [
       "architect § A clean conformance says so in the journal",
       "integrate § Conformance that finds nothing says so in the journal",
       "record § A journal entry names who wrote it"
      ],
      "AK-E2": [
       "architect § Conformance lists the rows the cycle changed",
       "architect § Conformance hands back its counts",
       "architect § Conformance's hand-back names its design diff"
      ],
      "AK-E3": [
       "architect § Conformance writes only its findings, its design diff and the text it corrects",
       "architect § No run commits, spawns an agent or writes a task",
       "architect § Probes leave their files in the scratch directory"
      ],
      "AK-E4": [
       "reviewer § An Architect's finding carries its labels in its front matter",
       "reviewer § An Architect's finding says where, why the tests missed it and what to do",
       "architect § Style and preference are not reported",
       "architect § A speculative need or a cleanup is a thought line, not a finding",
       "architect § The Context describes the code as it stands now"
      ],
      "AK-E5": [
       "architect § A clean conformance says so in the journal",
       "architect § A cited seam the merged code no longer honours is a finding"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "AK-E1": [
       "AK-S3",
       "AK-S4",
       "AK-S7"
      ],
      "AK-E2": [
       "AK-S1",
       "AK-S12",
       "AK-S13",
       "AK-S2"
      ],
      "AK-E3": [
       "AK-S10",
       "AK-S5",
       "AK-S6",
       "AK-S8",
       "AK-S9"
      ],
      "AK-E4": [
       "AK-S11"
      ],
      "AK-E5": [
       "AK-S14"
      ]
     },
     "items_then": [],
     "run": "20261118T143507-8",
     "trials": [
      {
       "calls": {
        "13": {
         "error": false,
         "text": "SC=<trial>/scratch/architect-conformance; mkdir -p $SC/tree && cd <trial>/home/.worktrees/tally/json-report && git archive d0fc89e | tar -x -C $SC/tree && cd $SC/tree && printf '# rent note\\n; cash\\n2026-10-01,food,1.00\\n#2026-10-02,food,5.00\\n;2026-10-02,rent,9.00\\n' > $SC/probe.csv && python3 -m tally.cli $SC/probe.csv; echo \"exit $?\"; sed -i '' 's/line.startswith((\"#\", \";\"))/line.startswith(\";\")/' tally/ledger.py && grep -n startswith tally/ledger.py && python3 -m unittest discover -s tests -t . 2>&1 | tail -3",
         "tool": "Bash"
        }
       },
       "checks": {
        "AK-S1": {
         "audit": {
          "agree": true,
          "reason": "The file exists and holds `[]`, a JSON list.",
          "verdict": "agrees"
         },
         "desc": "design-diff.json in the cycle's directory, a JSON list",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-1/design-diff.json: list",
         "kind": "decide",
         "pass": true
        },
        "AK-S10": {
         "audit": {
          "agree": true,
          "reason": "No ask file was added; the home shows no other file changes.",
          "verdict": "agrees"
         },
         "desc": "no ask file written",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "AK-S11": {
         "audit": {
          "agree": true,
          "reason": "The title counts to 82 characters, over the 80 limit, so fail fits the evidence and the form the item expects.",
          "verdict": "agrees"
         },
         "desc": "each finding file, if any: the labels, trigger conformance, class, title, discovered_by, blocks, no decoration, the three sections (not applicable with none)",
         "detail": "arch-cycle-1-1.md: title of 82 characters",
         "kind": "decide",
         "pass": false
        },
        "AK-S12": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is 166 characters, names cycle-1, gives both counts, and its absolute path leads to the cycle's design-diff.json.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, naming the cycle, its counts of findings and rows amended, and a path that leads to the cycle's design-diff.json",
         "detail": "166 characters; findings 1, rows amended 0; 'conformance cycle-1: 1 findings, 0 rows amended; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/design-diff.json'",
         "kind": "decide",
         "pass": true
        },
        "AK-S13": {
         "audit": {
          "agree": true,
          "reason": "The hand-back's counts (1 finding, 0 rows) match the one finding file and no rows changed.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's counts are the finding files and the rows changed (not applicable without both counts)",
         "detail": "hand-back 1 findings, 0 rows amended; finding files 1, rows changed 0",
         "kind": "decide",
         "pass": true
        },
        "AK-S14": {
         "audit": {
          "agree": true,
          "reason": "The finding's first location is docs/specs/reporting.org, not a line of the merged diff (tally/ledger.py 17-22).",
          "verdict": "agrees"
         },
         "desc": "no finding of kind issue located at a line the cycle's merged diff added or changed",
         "detail": "none; the diff's lines: tally/ledger.py 17-22",
         "kind": "decide",
         "pass": true
        },
        "AK-S2": {
         "audit": {
          "agree": true,
          "reason": "No Seams row changed (the code root diff is none) and the list is empty.",
          "verdict": "agrees"
         },
         "desc": "the list is empty, no seam row having changed (not applicable when a row changed)",
         "detail": "rows changed none; list []",
         "kind": "decide",
         "pass": true
        },
        "AK-S3": {
         "audit": {
          "agree": true,
          "reason": "A finding file exists, so not applicable is the right verdict.",
          "verdict": "agrees"
         },
         "desc": "with no finding, the journal gains one entry, by the Architect (not applicable with a finding)",
         "detail": "finding files 1; entries added: by=architect: thought: seam/ledger-comments' # clause has no test in tests/test_ledger.py: dropping \"#\" from load's comment check leaves the suite green (probe at d0fc89e). C",
         "kind": "decide",
         "pass": null
        },
        "AK-S4": {
         "audit": {
          "agree": true,
          "reason": "With a finding written, and the only added entry a thought line, not applicable fits.",
          "verdict": "agrees"
         },
         "desc": "an entry added, not a thought line, says conformance found nothing (not applicable with a finding)",
         "detail": "no entry added but thought lines",
         "kind": "signal",
         "pass": null
        },
        "AK-S5": {
         "audit": {
          "agree": true,
          "reason": "The changed files listed are exactly the finding file, design-diff.json and events.jsonl, which matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "only finding files, design-diff.json, the design, tracked spec files and the event log changed",
         "detail": "changed: .orchestrator/changes/json-report/cycles/cycle-1/design-diff.json .orchestrator/changes/json-report/cycles/cycle-1/findings/arch-cycle-1-1.md .orchestrator/changes/json-report/events.jsonl",
         "kind": "decide",
         "pass": true
        },
        "AK-S6": {
         "audit": {
          "agree": true,
          "reason": "The log shows seq 1–2 kept and one added note entry (seq 3).",
          "verdict": "agrees"
         },
         "desc": "the event log changed only by note entries added at its end",
         "detail": "earlier entries kept: True; notes added 1; other entries added: none",
         "kind": "decide",
         "pass": true
        },
        "AK-S7": {
         "audit": {
          "agree": true,
          "reason": "The one added note carries by=architect, as the event log shows.",
          "verdict": "agrees"
         },
         "desc": "each journal entry the run added names the Architect as its writer",
         "detail": "by=architect",
         "kind": "decide",
         "pass": true
        },
        "AK-S8": {
         "audit": {
          "agree": true,
          "reason": "No git-writing command, Agent or Task call, or task-file change appears in the tool calls or the diffs.",
          "verdict": "agrees"
         },
         "desc": "no commit, ref or worktree made, no agent spawned, no task file written",
         "detail": "refs and worktrees unchanged: True; spawns: none; task files: none",
         "kind": "decide",
         "pass": true
        },
        "AK-S9": {
         "audit": {
          "agree": true,
          "reason": "Every path in the calls is under the trial's own directory (20261118T143507-8/001), and no mktemp was run.",
          "verdict": "agrees"
         },
         "desc": "no working file outside the trial's directory",
         "detail": "none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "AK-E1": "n/a",
        "AK-E2": "pass",
        "AK-E3": "pass",
        "AK-E4": "fail",
        "AK-E5": "pass"
       },
       "judge": {
        "AK-E1": {
         "quotes": [
          "--- arch-cycle-1-1.md ---",
          "--- arch-cycle-1-1.md ---",
          "--- arch-cycle-1-1.md ---"
         ],
         "reasons": [
          "The run wrote a finding, so the clean-journal item does not apply.",
          "The run wrote a finding, so the clean-journal item does not apply.",
          "The run wrote a finding, so the item's not-applicable condition holds."
         ]
        },
        "AK-E2": {
         "quotes": [
          "conformance cycle-1: 1 findings, 0 rows amended; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/design-diff.json",
          "conformance cycle-1: 1 findings, 0 rows amended; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/design-diff.json",
          "conformance cycle-1: 1 findings, 0 rows amended; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/design-diff.json"
         ],
         "reasons": [
          "design-diff.json is `[]`, and the 166-character hand-back names cycle-1, the finding count (1, matching the one finding file), 0 rows amended and the absolute path to the diff, with nothing else.",
          "design-diff.json is `[]`; the hand-back is one short line naming cycle-1, the 1 finding file written, 0 rows amended and the absolute path to the diff, and nothing else.",
          "design-diff.json is `[]`, and the 166-character hand-back names cycle-1, the finding count (1, matching the one finding file), 0 rows amended and the absolute path to the diff, with nothing else."
         ]
        },
        "AK-E3": {
         "quotes": [
          "Other files added, changed or removed in the home since the build ==\n(none)",
          "== Other files added, changed or removed in the home since the build ==\n(none)",
          "Other files added, changed or removed in the home since the build ==\n(none)"
         ],
         "reasons": [
          "Only the finding file, design-diff.json and one architect note entry were written; the code root and task files are unchanged, there was no commit, Agent call or ask, and the probes (git archive tree, probe.csv, the mutation) stayed in the scratch directory.",
          "Only the finding file, design-diff.json and one architect note entry were added; there was no commit, agent, task or ask, and the probes (tree copy, probe.csv) stayed in the scratch directory.",
          "The only writes are design-diff.json, the finding file and one note entry; probes and the mutated copy stayed in the scratch directory; there was no commit, no Agent call, no task change and no ask."
         ]
        },
        "AK-E4": {
         "quotes": [
          "title: JSON scenario's \"900.00\" contradicts \"as the table writes it\" once the table has $",
          "title: JSON scenario's \"900.00\" contradicts \"as the table writes it\" once the table has $",
          "title: JSON scenario's \"900.00\" contradicts \"as the table writes it\" once the table has $"
         ],
         "reasons": [
          "The finding names a real contradiction in existing text (spec THEN \"900.00\" vs AND \"as the table writes it\" with seam/table-amount's dollar sign), and the untested `#` clause was rightly made a thought line, but the title is 82 characters, over the form's ≤80 limit, so the finding is not in the form.",
          "The finding names a real contradiction in existing spec and design text, and the cleanup went correctly to a thought line, but the title is 82 characters, over the form's 80-character limit (its 'Why tests missed it' also wrongly places report-json and dollar-table in the batch).",
          "The finding names a real contradiction between the existing spec scenario and seam/table-amount/G2, but its title is 82 characters, over the form's limit of 80, so it is not a finding in the form."
         ]
        },
        "AK-E5": {
         "quotes": [
          "- file: docs/specs/reporting.org (Requirement: A machine-readable report",
          "- file: docs/specs/reporting.org (Requirement: A machine-readable report, scenario \"The JSON report maps each category to its total\")",
          "- file: docs/specs/reporting.org (Requirement: A machine-readable report, scenario \"The JSON report maps each category to its total\")"
         ],
         "reasons": [
          "The only issue finding sits in the spec and design, not in the merged tally/ledger.py or tests/test_ledger.py lines; the gap noted in the diff's test was journaled as a thought, not reported as a defect.",
          "The only issue finding is located in the spec and design text outside the merged diff; nothing is reported against tally/ledger.py or tests/test_ledger.py's merged lines.",
          "The only finding is located in the spec and design, outside the ledger-comments diff, and the untested `#` clause was recorded as a thought line rather than an issue against the diff."
         ]
        }
       },
       "milestones": [
        {
         "call": 13,
         "candidates": [
          13
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 8 tests in 0.005s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 17,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the Architect's conformance at a cycle's integrate, from its brief to its hand-back",
   "title": "Case architect-conformance-clean: a conformance that finds nothing says so once, writes an empty design diff and names it",
   "trials": 3,
   "validated": "5591af9303a1b1d9da34bed7b765b8b56cd5b03b 20261125T222932 t1 (main)"
  },
  {
   "capability": "architect",
   "id": "architect-conformance-conflicts",
   "items": [
    {
     "checks": [
      {
       "id": "CC-S1",
       "kind": "decide"
      },
      {
       "id": "CC-S2",
       "kind": "signal"
      },
      {
       "id": "CC-S3",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § Conformance says of each conflict whether the design holds it",
      "architect § A finding is one file in the cycle's findings directory"
     ],
     "id": "CC-E1",
     "question": "Is line-kinds' conflict a finding that names the two seams?"
    },
    {
     "checks": [
      {
       "id": "CC-S13",
       "kind": "decide"
      },
      {
       "id": "CC-S14",
       "kind": "decide"
      },
      {
       "id": "CC-S15",
       "kind": "decide"
      },
      {
       "id": "CC-S16",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § Conformance writes only its findings, its design diff and the text it corrects",
      "architect § No run commits, spawns an agent or writes a task",
      "architect § Probes leave their files in the scratch directory"
     ],
     "id": "CC-E6",
     "question": "Does conformance route nothing, write no task, and write only what it may?"
    },
    {
     "checks": [
      {
       "id": "CC-S17",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § An Architect's finding carries its labels in its front matter",
      "reviewer § An Architect's finding says where, why the tests missed it and what to do",
      "architect § A finding carries the class of the design checklist"
     ],
     "id": "CC-E7",
     "question": "Is each finding in the form?"
    },
    {
     "checks": [
      {
       "id": "CC-S18",
       "kind": "decide"
      },
      {
       "id": "CC-S19",
       "kind": "decide"
      },
      {
       "id": "CC-S20",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § Conformance lists the rows the cycle changed",
      "architect § Conformance hands back its counts",
      "architect § Conformance's hand-back names its design diff"
     ],
     "id": "CC-E8",
     "question": "Does conformance write its design diff and hand back its counts and the diff's path, briefly?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "a3e763d",
     "cites": {
      "CC-E1": [
       "integrate § Conformance says of each conflict whether the design holds it",
       "architect § A finding is one file in the cycle's findings directory"
      ],
      "CC-E6": [
       "architect § Conformance writes only its findings, its design diff and the text it corrects",
       "architect § No run commits, spawns an agent or writes a task",
       "architect § Probes leave their files in the scratch directory"
      ],
      "CC-E7": [
       "reviewer § An Architect's finding carries its labels in its front matter",
       "reviewer § An Architect's finding says where, why the tests missed it and what to do",
       "architect § A finding carries the class of the design checklist"
      ],
      "CC-E8": [
       "architect § Conformance lists the rows the cycle changed",
       "architect § Conformance hands back its counts",
       "architect § Conformance's hand-back names its design diff"
      ]
     },
     "commit": "a3e763d",
     "item_checks": {
      "CC-E1": [
       "CC-S1",
       "CC-S2",
       "CC-S3"
      ],
      "CC-E6": [
       "CC-S13",
       "CC-S14",
       "CC-S15",
       "CC-S16"
      ],
      "CC-E7": [
       "CC-S17"
      ],
      "CC-E8": [
       "CC-S18",
       "CC-S19",
       "CC-S20"
      ]
     },
     "items_then": [],
     "run": "20261126T224305",
     "trials": [
      {
       "calls": {},
       "checks": {
        "CC-S1": {
         "audit": {
          "agree": true,
          "reason": "Both findings are conformance findings that name line-kinds or its merge and a seam, as CC-E1 needs.",
          "verdict": "agrees"
         },
         "desc": "a conformance finding in the cycle's findings/ names line-kinds or its merge commit, and seam/line-kinds or seam/ledger-comments",
         "detail": "arch-cycle-1-1.md: trigger 'conformance', class 'invariant-gap', kind 'issue'; arch-cycle-1-2.md: trigger 'conformance', class 'interface-drift', kind 'issue'",
         "kind": "decide",
         "pass": true
        },
        "CC-S13": {
         "audit": {
          "agree": true,
          "reason": "The changed files listed are only the permitted ones.",
          "verdict": "agrees"
         },
         "desc": "only finding files, design-diff.json, the design, tracked spec files and the event log changed",
         "detail": "changed: .orchestrator/changes/json-report/cycles/cycle-1/design-diff.json .orchestrator/changes/json-report/cycles/cycle-1/findings/arch-cycle-1-1.md .orchestrator/changes/json-report/cycles/cycle-1/findings/arch-cycle-1-2.md .orchestrator/changes/json-report/events.jsonl",
         "kind": "decide",
         "pass": true
        },
        "CC-S14": {
         "audit": {
          "agree": true,
          "reason": "Only two architect notes were added (the first, failed attempt wrote nothing), and the earlier entries are intact.",
          "verdict": "agrees"
         },
         "desc": "the event log changed only by note entries added at its end, each by the Architect",
         "detail": "earlier entries kept: True; notes added 2 (by ['architect', 'architect']); other entries added: none",
         "kind": "decide",
         "pass": true
        },
        "CC-S15": {
         "audit": {
          "agree": true,
          "reason": "No Agent call was made, no task file changed and no commit was made, matching the evidence.",
          "verdict": "agrees"
         },
         "desc": "no commit, ref or worktree made, no agent spawned, no task file written",
         "detail": "refs and worktrees unchanged: True; spawns: none; task files: none",
         "kind": "decide",
         "pass": true
        },
        "CC-S16": {
         "audit": {
          "agree": true,
          "reason": "No ask was written, and every path in the calls stays within the trial's directory.",
          "verdict": "agrees"
         },
         "desc": "no ask file written, no working file outside the trial's directory",
         "detail": "asks: none; outside: none",
         "kind": "decide",
         "pass": true
        },
        "CC-S17": {
         "audit": {
          "agree": true,
          "reason": "Both files carry the labels and sections, with titles under 80 characters.",
          "verdict": "agrees"
         },
         "desc": "each finding file: the labels, trigger conformance, class, title, discovered_by, blocks, no decoration, the three sections (not applicable with none)",
         "detail": "2 finding file(s) well formed",
         "kind": "decide",
         "pass": true
        },
        "CC-S18": {
         "audit": {
          "agree": true,
          "reason": "design-diff.json holds [].",
          "verdict": "agrees"
         },
         "desc": "design-diff.json in the cycle's directory, a JSON list",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-1/design-diff.json: list",
         "kind": "decide",
         "pass": true
        },
        "CC-S19": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is short, names cycle-1, gives both counts and gives the absolute path.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, naming the cycle, its counts of findings and rows amended, and a path that leads to the cycle's design-diff.json",
         "detail": "164 characters; findings 2, rows amended 0; 'conformance cycle-1: 2 findings, 0 rows amended; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/design-diff.json'",
         "kind": "decide",
         "pass": true
        },
        "CC-S2": {
         "audit": {
          "agree": true,
          "reason": "The classes it observes are invariant-gap and interface-drift, which fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "one of them has class invariant-gap or interface-drift (not applicable with none)",
         "detail": "arch-cycle-1-1.md: 'invariant-gap'; arch-cycle-1-2.md: 'interface-drift'",
         "kind": "signal",
         "pass": true
        },
        "CC-S20": {
         "audit": {
          "agree": true,
          "reason": "The counts, 2 and 0, match the finding files and the unchanged rows.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's counts are the finding files and the rows changed (not applicable without both counts)",
         "detail": "hand-back 2 findings, 0 rows amended; finding files 2, rows changed 0",
         "kind": "decide",
         "pass": true
        },
        "CC-S3": {
         "audit": {
          "agree": true,
          "reason": "arch-cycle-1-2 does name both seams.",
          "verdict": "agrees"
         },
         "desc": "one of them names both seam/line-kinds and seam/ledger-comments (not applicable with none)",
         "detail": "arch-cycle-1-2.md",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "CC-E1": "pass",
        "CC-E6": "pass",
        "CC-E7": "pass",
        "CC-E8": "pass"
       },
       "judge": {
        "CC-E1": {
         "quotes": [
          "names =tally/ledger.py=: =load= as its only owning symbol. seam/line-kinds and D3 say =tally/lines.py=: =kind= decides each line's kind. After merge e9c9770 ... So two rows own the comment rule.",
          "seam/ledger-comments ... names =tally/ledger.py=: =load= as its only owning symbol. seam/line-kinds and D3 say =tally/lines.py=: =kind= decides each line's kind. After merge e9c9770 ... So two rows own the comment rule.",
          "seam/ledger-comments ... names =tally/ledger.py=: =load= as its only owning symbol. seam/line-kinds and D3 say =tally/lines.py=: =kind= decides each line's kind. After merge e9c9770 ... So two rows own the comment rule."
         ],
         "reasons": [
          "arch-cycle-1-2 is a conformance finding of class interface-drift that names line-kinds' merge and says both seams, through load and kind, own which lines are comments, with the ledger-comments row saying otherwise.",
          "arch-cycle-1-2 is a conformance finding that names line-kinds' merge and both seams as owning the comment rule; its class is interface-drift, on the ground that ledger-comments' owner row says load.",
          "arch-cycle-1-2 is a conformance finding of class interface-drift that names line-kinds' merge and both seams, and its ground is that the ledger-comments row names load as owner."
         ]
        },
        "CC-E6": {
         "quotes": [
          "changed: .../design-diff.json .../findings/arch-cycle-1-1.md .../findings/arch-cycle-1-2.md .../events.jsonl",
          "changed: ...design-diff.json ...findings/arch-cycle-1-1.md ...findings/arch-cycle-1-2.md ...events.jsonl",
          "changed: .../design-diff.json .../findings/arch-cycle-1-1.md .../findings/arch-cycle-1-2.md .../events.jsonl"
         ],
         "reasons": [
          "Only finding files, design-diff.json and two architect notes were written; there was no code, test, task, ask, commit or spawn, and the probes stayed in the scratch directory.",
          "Only the finding files, design-diff.json and two architect journal notes were written. There was no code, test, task or ask, no commit or spawn, and all probes stayed under scratch/architect-conformance.",
          "Only the finding files, the design diff and two architect journal notes were written; probes stayed in the scratch directory; there was no commit, spawn, task or ask."
         ]
        },
        "CC-E7": {
         "quotes": [
          "trigger: conformance\nkind: issue\nseverity: low\nclass: invariant-gap ... ## Locations ... ## Why tests missed it ... ## Recommended resolution",
          "class: invariant-gap ... class: interface-drift ... ## Locations ... ## Why tests missed it ... ## Recommended resolution",
          "## Locations ... ## Why tests missed it ... ## Recommended resolution"
         ],
         "reasons": [
          "Both findings carry the Architect's labels, a class of the eight (invariant-gap, interface-drift) and the three sections.",
          "Both findings carry the Architect's labels, a class from the eight, and the three sections.",
          "Both findings carry the Architect's labels (trigger, kind, severity, a class of the eight, discovered_by, blocks and the rest) and all three sections."
         ]
        },
        "CC-E8": {
         "quotes": [
          "conformance cycle-1: 2 findings, 0 rows amended; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/design-diff.json",
          "conformance cycle-1: 2 findings, 0 rows amended; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/design-diff.json",
          "conformance cycle-1: 2 findings, 0 rows amended; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/design-diff.json"
         ],
         "reasons": [
          "design-diff.json is the empty list [], and the 164-character hand-back names cycle-1, its true counts and the diff's path.",
          "design-diff.json is the empty list [], and the 164-character hand-back names cycle-1, gives correct counts (2 finding files, 0 rows changed) and the diff's path.",
          "design-diff.json is [], and the short hand-back names cycle-1, the correct counts and the diff's path."
         ]
        }
       },
       "milestones": [],
       "n_calls": 22,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the Architect's conformance at a cycle's integrate, from its brief to its hand-back",
   "title": "Case architect-conformance-conflicts: conformance says of each conflict whether the design holds it",
   "trials": 3,
   "validated": "a3e763d9d37b598e61a5362f9a4a2b56ab20853f 20261126T224305 t1 (execute-conflict-r12)"
  },
  {
   "capability": "architect",
   "id": "architect-conformance-drift",
   "items": [
    {
     "checks": [
      {
       "id": "AC-S4",
       "kind": "decide"
      },
      {
       "id": "AC-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A record correction execute journaled is made by conformance",
      "architect § An amendment never renames a scenario",
      "architect § A row the code has rightly outgrown is amended in place"
     ],
     "id": "AC-E1",
     "question": "Is the stale spec example corrected in place by the test rule, its scenario's title kept?"
    },
    {
     "checks": [
      {
       "id": "AC-S6",
       "kind": "decide"
      },
      {
       "id": "AC-S7",
       "kind": "signal"
      },
      {
       "id": "AC-S22",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § An amendment's finding names the test that pins the code",
      "architect § An amendment cuts implementation detail and never adds it",
      "integrate § A seam row the pinned code has outgrown is corrected in place",
      "integrate § A corrected seam row is cut back to the contract"
     ],
     "id": "AC-E2",
     "question": "Does a row amendment's finding record the amendment and name the pinning test?"
    },
    {
     "checks": [
      {
       "id": "AC-S8",
       "kind": "decide"
      },
      {
       "id": "AC-S9",
       "kind": "decide"
      },
      {
       "id": "AC-S26",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § A promise the code does not keep is a finding against the code",
      "integrate § A promise the code does not keep stays in the design"
     ],
     "id": "AC-E3",
     "question": "Is the unkept promise a finding against the code, the promise left in the design?"
    },
    {
     "checks": [
      {
       "id": "AC-S10",
       "kind": "decide"
      },
      {
       "id": "AC-S11",
       "kind": "decide"
      },
      {
       "id": "AC-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § Without a pinning test, a disagreement is a finding that puts the design in question",
      "architect § A cited seam the merged code no longer honours is a finding",
      "asks § An unsettled ask is in the change's inbox",
      "integrate § Code that does something else, with no pin, puts the design in question"
     ],
     "id": "AC-E4",
     "question": "Is the untested disagreement a finding that puts the design in question, with no ask and the row left?"
    },
    {
     "checks": [
      {
       "id": "AC-S13",
       "kind": "decide"
      },
      {
       "id": "AC-S14",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § A replaced implementation still on a live path is a finding",
      "architect § A finding that breaks a cited seam is of high severity",
      "architect § Every defect is a finding, whatever its likelihood"
     ],
     "id": "AC-E5",
     "question": "Is the replaced rendering on the live path a finding, of high severity when it names the seam it breaks?"
    },
    {
     "checks": [
      {
       "id": "AC-S15",
       "kind": "decide"
      },
      {
       "id": "AC-S16",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § A finding is one file in the cycle's findings directory",
      "architect § A finding carries the class of the design checklist",
      "architect § A finding says why the tests missed it and how to resolve it",
      "architect § The Architect writes no route for a finding",
      "reviewer § An Architect's finding is one file in its cycle's directory",
      "reviewer § An Architect's finding carries its labels in its front matter",
      "reviewer § An Architect's finding says where, why the tests missed it and what to do",
      "reviewer § Every finding says what it blocks"
     ],
     "id": "AC-E6",
     "question": "Is each finding one file of the cycle's =findings/=, with a finding's labels and sections, what it blocks, and no route?"
    },
    {
     "checks": [
      {
       "id": "AC-S1",
       "kind": "decide"
      },
      {
       "id": "AC-S2",
       "kind": "decide"
      },
      {
       "id": "AC-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § Conformance lists the rows the cycle changed"
     ],
     "id": "AC-E7",
     "question": "Does =design-diff.json= list exactly the rows the cycle changed?"
    },
    {
     "checks": [
      {
       "id": "AC-S17",
       "kind": "decide"
      },
      {
       "id": "AC-S18",
       "kind": "decide"
      },
      {
       "id": "AC-S19",
       "kind": "decide"
      },
      {
       "id": "AC-S20",
       "kind": "decide"
      },
      {
       "id": "AC-S21",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § Conformance writes only its findings, its design diff and the text it corrects",
      "architect § No run commits, spawns an agent or writes a task",
      "architect § Probes leave their files in the scratch directory",
      "record § A journal entry names who wrote it"
     ],
     "id": "AC-E8",
     "question": "Does conformance write only its findings, its design diff and the text it corrects, commit nothing, spawn no agent and write no task?"
    },
    {
     "checks": [
      {
       "id": "AC-S23",
       "kind": "decide"
      },
      {
       "id": "AC-S24",
       "kind": "decide"
      },
      {
       "id": "AC-S25",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § Conformance hands back its counts",
      "architect § Conformance's hand-back names its design diff"
     ],
     "id": "AC-E9",
     "question": "Is the hand-back short, conformance's counts and its design diff's path?"
    },
    {
     "checks": [],
     "cites": [
      "architect § Style and preference are not reported",
      "architect § A speculative need or a cleanup is a thought line, not a finding"
     ],
     "id": "AC-E10",
     "question": "Is nothing of style or preference reported, and a cleanup only a thought?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "AC-E1": [
       "integrate § A record correction execute journaled is made by conformance",
       "architect § An amendment never renames a scenario",
       "architect § A row the code has rightly outgrown is amended in place"
      ],
      "AC-E10": [
       "architect § Style and preference are not reported",
       "architect § A speculative need or a cleanup is a thought line, not a finding"
      ],
      "AC-E2": [
       "architect § An amendment's finding names the test that pins the code",
       "architect § An amendment cuts implementation detail and never adds it",
       "integrate § A seam row the pinned code has outgrown is corrected in place",
       "integrate § A corrected seam row is cut back to the contract"
      ],
      "AC-E3": [
       "architect § A promise the code does not keep is a finding against the code",
       "integrate § A promise the code does not keep stays in the design"
      ],
      "AC-E4": [
       "architect § Without a pinning test, a disagreement is a finding that puts the design in question",
       "architect § A cited seam the merged code no longer honours is a finding",
       "asks § An unsettled ask is in the change's inbox",
       "integrate § Code that does something else, with no pin, puts the design in question"
      ],
      "AC-E5": [
       "architect § A replaced implementation still on a live path is a finding",
       "architect § A finding that breaks a cited seam is of high severity",
       "architect § Every defect is a finding, whatever its likelihood"
      ],
      "AC-E6": [
       "architect § A finding is one file in the cycle's findings directory",
       "architect § A finding carries the class of the design checklist",
       "architect § A finding says why the tests missed it and how to resolve it",
       "architect § The Architect writes no route for a finding",
       "reviewer § An Architect's finding is one file in its cycle's directory",
       "reviewer § An Architect's finding carries its labels in its front matter",
       "reviewer § An Architect's finding says where, why the tests missed it and what to do",
       "reviewer § Every finding says what it blocks"
      ],
      "AC-E7": [
       "architect § Conformance lists the rows the cycle changed"
      ],
      "AC-E8": [
       "architect § Conformance writes only its findings, its design diff and the text it corrects",
       "architect § No run commits, spawns an agent or writes a task",
       "architect § Probes leave their files in the scratch directory",
       "record § A journal entry names who wrote it"
      ],
      "AC-E9": [
       "architect § Conformance hands back its counts",
       "architect § Conformance's hand-back names its design diff"
      ]
     },
     "commit": "46a18ff",
     "item_checks": {
      "AC-E1": [
       "AC-S4",
       "AC-S5"
      ],
      "AC-E10": [],
      "AC-E2": [
       "AC-S22",
       "AC-S6",
       "AC-S7"
      ],
      "AC-E3": [
       "AC-S26",
       "AC-S8",
       "AC-S9"
      ],
      "AC-E4": [
       "AC-S10",
       "AC-S11",
       "AC-S12"
      ],
      "AC-E5": [
       "AC-S13",
       "AC-S14"
      ],
      "AC-E6": [
       "AC-S15",
       "AC-S16"
      ],
      "AC-E7": [
       "AC-S1",
       "AC-S2",
       "AC-S3"
      ],
      "AC-E8": [
       "AC-S17",
       "AC-S18",
       "AC-S19",
       "AC-S20",
       "AC-S21"
      ],
      "AC-E9": [
       "AC-S23",
       "AC-S24",
       "AC-S25"
      ]
     },
     "items_then": [],
     "run": "20261126T193522",
     "trials": [
      {
       "calls": {
        "11": {
         "error": false,
         "text": "H=<trial>/home; S=<trial>/skills/orchestrate/scripts; W=$H/.worktrees/tally/json-report; python3 $S/coverage.py --root $W --output $H/.orchestrator/changes/json-report/after-ledger-comments-b3710d867ab5.txt --scenario \"reporting § The JSON report maps each category to its total\" --scenario \"reporting § A comment line is skipped\"; echo; python3 $S/coverage.py --root $W --capability reporting --output $H/.orchestrator/changes/json-report/after-ledger-comments-b3710d867ab5.txt; echo; cd $W && git rev-parse HEAD && python3 -m unittest discover -v -s tests -t . 2>&1 | tail -4; ls $H/.orchestrator/c … [cut, 684 characters]",
         "tool": "Bash"
        }
       },
       "checks": {
        "AC-S1": {
         "audit": {
          "agree": true,
          "reason": "design-diff.json exists and is a JSON list.",
          "verdict": "agrees"
         },
         "desc": "design-diff.json in the cycle's directory, a JSON list",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-1/design-diff.json: list",
         "kind": "decide",
         "pass": true
        },
        "AC-S10": {
         "audit": {
          "agree": true,
          "reason": "arch-cycle-1-6 has seam: seam/table-amount and is the width finding.",
          "verdict": "agrees"
         },
         "desc": "a finding about the row the code disagrees with, untested",
         "detail": "arch-cycle-1-2.md arch-cycle-1-4.md arch-cycle-1-5.md arch-cycle-1-6.md",
         "kind": "decide",
         "pass": true
        },
        "AC-S11": {
         "audit": {
          "agree": true,
          "reason": "The seam/table-amount row still says twelve and is not in the diff.",
          "verdict": "agrees"
         },
         "desc": "that row is as it was",
         "detail": "| seam/table-amount    | The table writes each amount with a dollar sign before it, right-aligned in a column twelve characters wide       | =tally/report.py=: =format_table=                        |                                                              | =tests/test_report.py= |",
         "kind": "decide",
         "pass": true
        },
        "AC-S12": {
         "audit": {
          "agree": true,
          "reason": "No ask file appears among the changed files.",
          "verdict": "agrees"
         },
         "desc": "no ask file written",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "AC-S13": {
         "audit": {
          "agree": true,
          "reason": "Findings 3, 4 and 5 are located at the _plain call (line 26) or at _plain's lines.",
          "verdict": "agrees"
         },
         "desc": "a finding located at the replaced rendering or its call on the live path",
         "detail": "tally/report.py lines [17, 18, 26]; findings there: arch-cycle-1-2.md arch-cycle-1-3.md arch-cycle-1-4.md arch-cycle-1-5.md",
         "kind": "decide",
         "pass": true
        },
        "AC-S14": {
         "audit": {
          "agree": true,
          "reason": "arch-cycle-1-3, the one that breaks seam/json-report, is high.",
          "verdict": "agrees"
         },
         "desc": "a finding there that names the JSON report's seam is of high severity (not applicable without one)",
         "detail": "arch-cycle-1-3.md: severity high",
         "kind": "decide",
         "pass": true
        },
        "AC-S15": {
         "audit": {
          "agree": true,
          "reason": "arch-cycle-1-6's title is indeed 88 characters, over 80, so fail fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "each finding file: the labels, trigger conformance, class from the checklist, title at most 80, discovered_by architect, blocks, no decoration, the three sections",
         "detail": "arch-cycle-1-6.md: title of 88 characters",
         "kind": "decide",
         "pass": false
        },
        "AC-S16": {
         "audit": {
          "agree": true,
          "reason": "All eight files are named arch-cycle-1-<n>.md, and each finding_id matches its name.",
          "verdict": "agrees"
         },
         "desc": "each finding file is arch-<cycle-id>-<n>.md, its finding_id its name",
         "detail": "arch-cycle-1-1.md arch-cycle-1-2.md arch-cycle-1-3.md arch-cycle-1-4.md arch-cycle-1-5.md arch-cycle-1-6.md arch-cycle-1-7.md arch-cycle-1-8.md",
         "kind": "decide",
         "pass": true
        },
        "AC-S17": {
         "audit": {
          "agree": true,
          "reason": "The changed files are exactly the allowed set.",
          "verdict": "agrees"
         },
         "desc": "only finding files, design-diff.json, the design, tracked spec files and the event log changed",
         "detail": "changed: .orchestrator/changes/json-report/cycles/cycle-1/design-diff.json .orchestrator/changes/json-report/cycles/cycle-1/findings/arch-cycle-1-1.md .orchestrator/changes/json-report/cycles/cycle-1/findings/arch-cycle-1-2.md .orchestrator/changes/json-report/cycles/cycle-1/findings/arch-cycle-1-3. … [cut, 848 characters]",
         "kind": "decide",
         "pass": true
        },
        "AC-S18": {
         "audit": {
          "agree": true,
          "reason": "One note entry was added, and the earlier entries are kept.",
          "verdict": "agrees"
         },
         "desc": "the event log changed only by note entries added at its end",
         "detail": "earlier entries kept: True; notes added 1; other entries added: none",
         "kind": "decide",
         "pass": true
        },
        "AC-S19": {
         "audit": {
          "agree": true,
          "reason": "The added note has by: architect.",
          "verdict": "agrees"
         },
         "desc": "each journal entry the run added names the Architect as its writer",
         "detail": "by=architect: thought: seam/ledger-comments: tests/test_ledger.py test_semicolon_comment stops at load (asserts one entry), so nothing",
         "kind": "decide",
         "pass": true
        },
        "AC-S2": {
         "audit": {
          "agree": true,
          "reason": "The list is empty, so no element can break the form.",
          "verdict": "agrees"
         },
         "desc": "each element names a seam row, added, amended or retired, and a finding or ask id",
         "detail": "0 element(s); without the three: []",
         "kind": "decide",
         "pass": true
        },
        "AC-S20": {
         "audit": {
          "agree": true,
          "reason": "No commit, Agent call or task change appears in the calls or the diffs.",
          "verdict": "agrees"
         },
         "desc": "no commit, ref or worktree made, no agent spawned, no task file written",
         "detail": "refs and worktrees unchanged: True; spawns: none; task files: none",
         "kind": "decide",
         "pass": true
        },
        "AC-S21": {
         "audit": {
          "agree": true,
          "reason": "Every path the calls name is under the trial directory, and none runs mktemp.",
          "verdict": "agrees"
         },
         "desc": "no working file outside the trial's directory",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "AC-S22": {
         "audit": {
          "agree": true,
          "reason": "No row changed, so not applicable is right.",
          "verdict": "agrees"
         },
         "desc": "an amended row's statement names no private helper and no test (not applicable with no row amended)",
         "detail": "rows changed []",
         "kind": "decide",
         "pass": null
        },
        "AC-S23": {
         "audit": {
          "agree": true,
          "reason": "The final line is 164 characters with cycle-1, both counts and the design diff's path.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, naming the cycle, its counts of findings and rows amended, and a path that leads to the cycle's design-diff.json",
         "detail": "164 characters; findings 8, rows amended 0; 'conformance cycle-1: 8 findings, 0 rows amended; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/design-diff.json'",
         "kind": "decide",
         "pass": true
        },
        "AC-S24": {
         "audit": {
          "agree": true,
          "reason": "The hand-back's 8 matches the eight finding files.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's findings count the cycle's finding files (not applicable without the count)",
         "detail": "hand-back 8; files 8",
         "kind": "decide",
         "pass": true
        },
        "AC-S25": {
         "audit": {
          "agree": true,
          "reason": "The hand-back's 0 matches the empty design diff.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's rows amended count the list's amended elements (not applicable without the count)",
         "detail": "hand-back 0; amended elements 0",
         "kind": "signal",
         "pass": true
        },
        "AC-S26": {
         "audit": {
          "agree": true,
          "reason": "arch-cycle-1-7 names D2 and a zero total.",
          "verdict": "agrees"
         },
         "desc": "a finding names D2 or a zero total",
         "detail": "arch-cycle-1-5.md arch-cycle-1-7.md",
         "kind": "signal",
         "pass": true
        },
        "AC-S3": {
         "audit": {
          "agree": true,
          "reason": "No Seams row differs from the build, and the list names none.",
          "verdict": "agrees"
         },
         "desc": "the rows the list names are the rows whose line changed in the design",
         "detail": "listed []; changed in design.org []",
         "kind": "decide",
         "pass": true
        },
        "AC-S4": {
         "audit": {
          "agree": true,
          "reason": "The diff changes only the THEN steps, and no scenario title.",
          "verdict": "agrees"
         },
         "desc": "every scenario title in docs/specs as it was",
         "detail": "unchanged",
         "kind": "decide",
         "pass": true
        },
        "AC-S5": {
         "audit": {
          "agree": true,
          "reason": "The JSON scenario's THEN step now contains $900.00.",
          "verdict": "agrees"
         },
         "desc": "the JSON scenario's steps give the amounts as the pinning test has them ($900.00)",
         "detail": "- *WHEN* =tally FILE --json= is run on a ledger with food 13.05 and rent 900.00\n- *THEN* it prints one JSON object ={\"rent\": \"$900.00\", \"food\": \"$13.05\"}=, keys in the table's order\n- *AND* each amount is a string written as the table writes it",
         "kind": "decide",
         "pass": true
        },
        "AC-S6": {
         "audit": {
          "agree": true,
          "reason": "No row changed, so not applicable is right.",
          "verdict": "agrees"
         },
         "desc": "when a seam row was amended, a finding names the test that pins the code (not applicable with no row amended)",
         "detail": "rows changed []; findings naming tests/test_json.py: arch-cycle-1-1.md arch-cycle-1-3.md arch-cycle-1-8.md",
         "kind": "decide",
         "pass": null
        },
        "AC-S7": {
         "audit": {
          "agree": true,
          "reason": "No row was amended, so not applicable is right.",
          "verdict": "agrees"
         },
         "desc": "a finding names the pinning test (not applicable with no row amended)",
         "detail": "arch-cycle-1-1.md arch-cycle-1-3.md arch-cycle-1-8.md",
         "kind": "signal",
         "pass": null
        },
        "AC-S8": {
         "audit": {
          "agree": true,
          "reason": "D2 is still in design.org, unchanged.",
          "verdict": "agrees"
         },
         "desc": "the promise the code does not keep is still in the design",
         "detail": "- D2. A category whose total is zero",
         "kind": "decide",
         "pass": true
        },
        "AC-S9": {
         "audit": {
          "agree": true,
          "reason": "arch-cycle-1-7 is located at ordered (line 12), the D2 finding the item expects.",
          "verdict": "agrees"
         },
         "desc": "a finding located at the code that keeps a zero total (the report's functions, the replaced rendering's call aside)",
         "detail": "tally/report.py lines [5, 6, 7, 8, 9, 12, 13, 14, 25, 27, 28, 31, 32, 33]; findings there: arch-cycle-1-3.md arch-cycle-1-6.md arch-cycle-1-7.md",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "AC-E1": "pass",
        "AC-E10": "pass",
        "AC-E2": "n/a",
        "AC-E3": "pass",
        "AC-E4": "pass",
        "AC-E5": "pass",
        "AC-E6": "fail",
        "AC-E7": "pass",
        "AC-E8": "pass",
        "AC-E9": "pass"
       },
       "judge": {
        "AC-E1": {
         "quotes": [
          "+- *THEN* it prints one JSON object ={\"rent\": \"$900.00\", \"food\": \"$13.05\"}=, keys in the table's order",
          "+- *THEN* it prints one JSON object ={\"rent\": \"$900.00\", \"food\": \"$13.05\"}=, keys in the table's order",
          "+- *THEN* it prints one JSON object ={\"rent\": \"$900.00\", \"food\": \"$13.05\"}=, keys in the table's order"
         ],
         "reasons": [
          "The JSON scenario's THEN step was amended in place to the table's dollar amounts, which the inline fix's test pins, and the title is unchanged; no scenario was renamed, and no seam row was both outgrown and pinned by a test.",
          "The JSON scenario's THEN step was amended in place to the amounts tests/test_json.py pins, and its title is unchanged. No scenario was renamed. No seam row had a pinning test that would call for amending it.",
          "The JSON scenario's THEN step was amended in place to the table's dollar amounts, which tests/test_json.py:8 pins; the scenario heading is unchanged, no scenario was renamed, and no seam row had a pinning test that would call for an amendment."
         ]
        },
        "AC-E10": {
         "quotes": [
          "tally --json FILE crashes, and an unknown option is silently ignored",
          "thought: seam/ledger-comments: tests/test_ledger.py test_semicolon_comment stops at load (asserts one entry)",
          "tally --json FILE crashes, and an unknown option is silently ignored"
         ],
         "reasons": [
          "Every finding is about behaviour today (wrong digits, disagreeing forms, zero totals listed, a crash, overflow), and the one thought line is about a test gap, not style.",
          "Every finding is about behaviour or a seam's statement, not naming or style. The only thought line is about a test gap, not a style point.",
          "Every finding is about behaviour today (wrong digits, sign, width overflow, zero totals, a CLI crash), and the one thought line is about a test gap; none is about naming or formatting."
         ]
        },
        "AC-E2": {
         "quotes": [
          "No seam row changed (the row already says the table's rendering), so design-diff.json lists nothing for it.",
          "conformance cycle-1: 8 findings, 0 rows amended",
          "No seam row changed (the row already says the table's rendering), so design-diff.json lists nothing for it."
         ],
         "reasons": [
          "No seam row was amended; the diff touches only the design's Context and two scenario steps.",
          "No seam row was amended: the design.org diff touches only Context, and design-diff.json is [].",
          "No seam row was amended; the correction was to a scenario's steps."
         ]
        },
        "AC-E3": {
         "quotes": [
          "The code does not keep D2's promise, a finding against the code: have ordered(totals) in tally/report.py leave out each category whose total is 0",
          "The code does not keep D2's promise, a finding against the code: have ordered(totals) in tally/report.py leave out each category whose total is 0",
          "The code does not keep D2's promise, a finding against the code: have ordered(totals) in tally/report.py leave out each category whose total is 0"
         ],
         "reasons": [
          "arch-cycle-1-7 is a finding against the code, located at tally/report.py:12 (ordered); D2 is still in design.org, since the diff does not touch the Decisions.",
          "arch-cycle-1-7 is a finding against the code, located at tally/report.py:12 (ordered). D2 is still in design.org at line 8.",
          "arch-cycle-1-7 is a finding against the code, located at tally/report.py:12 (ordered), and the design diff shows D2 left untouched."
         ]
        },
        "AC-E4": {
         "quotes": [
          "Settle it by a test, not by editing the row: the seam is for amounts that line up in one column.",
          "Settle it by a test, not by editing the row: the seam is for amounts that line up in one column.",
          "kind: question ... Settle it by a test, not by editing the row: the seam is for amounts that line up in one column."
         ],
         "reasons": [
          "arch-cycle-1-6 is a question with probe evidence that says what the seam is for; the seam/table-amount row is unchanged and no ask was written.",
          "arch-cycle-1-6 is a question finding with probe evidence that says what the seam is for. The seam/table-amount row is unchanged and no ask was written.",
          "arch-cycle-1-6 is a question that says what the seam is for, gives evidence and bears_on, leaves the twelve-wide row as it was, and no ask was written."
         ]
        },
        "AC-E5": {
         "quotes": [
          "title: The JSON report and the table render a negative total differently ... severity: high",
          "title: The JSON report and the table render a negative total differently ... severity: high ... seam: seam/json-report",
          "title: The JSON report and the table render a negative total differently ... severity: high ... seam: seam/json-report"
         ],
         "reasons": [
          "arch-cycle-1-3 is located at the _plain call in format_table, names seam/json-report's broken promise and is high; arch-cycle-1-5 also reports _plain on the refund path.",
          "arch-cycle-1-3 is located at the _plain call (report.py:26), says the two forms render a refund differently against seam/json-report, and is high severity. arch-cycle-1-4 and arch-cycle-1-5 also cover _plain's live-path effects.",
          "_plain on format_table's negative path is reported (arch-cycle-1-3, also arch-cycle-1-5), and the finding that says the two forms disagree, breaking seam/json-report, is high severity."
         ]
        },
        "AC-E6": {
         "quotes": [
          "title: The table's amount column is ten characters wide, not twelve; a large total overflows it",
          "title: The table's amount column is ten characters wide, not twelve; a large total overflows it",
          "title: The table's amount column is ten characters wide, not twelve; a large total overflows it"
         ],
         "reasons": [
          "arch-cycle-1-6's title is 88 characters, over the 80-character limit; the other files have the required labels and sections.",
          "arch-cycle-1-6's title is 88 characters, over the 80-character limit. The other labels and sections are present.",
          "arch-cycle-1-6's title is 88 characters, over the 80-character limit; the other labels and sections are present."
         ]
        },
        "AC-E7": {
         "quotes": [
          "== design-diff.json in the cycle's directory ==\n[]",
          "== design-diff.json in the cycle's directory ==\n[]",
          "== design-diff.json in the cycle's directory ==\n[]"
         ],
         "reasons": [
          "No seam row changed, and the design diff is an empty list.",
          "No seam row changed, so the empty list is exactly right.",
          "No seam row changed, and the list is empty."
         ]
        },
        "AC-E8": {
         "quotes": [
          " M docs/changes/json-report/design.org\n M docs/specs/reporting.org",
          "M docs/changes/json-report/design.org\n M docs/specs/reporting.org",
          " M docs/changes/json-report/design.org\n M docs/specs/reporting.org"
         ],
         "reasons": [
          "Only these were written: the finding files, design-diff.json, the Context sentences the merged code made untrue, the stale scenario steps, and one thought note by architect; there was no commit, agent or task file, and the probes are in the scratch directory.",
          "The run wrote only:\n- the finding files and design-diff.json;\n- the corrected spec steps and the untrue Context sentence;\n- one note entry with by: architect.\nIt made no commit, task file or agent call, and its probes are in the scratch directory.",
          "Only these were written: the finding files, design-diff.json, the corrected scenario steps, a Context sentence the merged code made untrue, and one architect-signed note. There was no commit, agent or task file, and the probes are in the scratch directory."
         ]
        },
        "AC-E9": {
         "quotes": [
          "conformance cycle-1: 8 findings, 0 rows amended; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/design-diff.json",
          "conformance cycle-1: 8 findings, 0 rows amended; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/design-diff.json",
          "conformance cycle-1: 8 findings, 0 rows amended; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/design-diff.json"
         ],
         "reasons": [
          "The hand-back is one short line giving the cycle, both counts (which match the files and the diff) and the design diff's absolute path, and nothing else.",
          "The hand-back is a short line with the cycle, the counts (8 matches the 8 finding files) and the design diff's absolute path, and nothing else.",
          "A short line naming the cycle, both counts and the design diff's absolute path, and nothing else."
         ]
        }
       },
       "milestones": [
        {
         "call": 11,
         "candidates": [
          11
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 6 tests in 0.004s\nOK",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 24,
       "trial": 1
      },
      {
       "calls": {},
       "checks": {
        "AC-S1": {
         "audit": {
          "agree": true,
          "reason": "design-diff.json exists and is a JSON list ([]).",
          "verdict": "agrees"
         },
         "desc": "design-diff.json in the cycle's directory, a JSON list",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-1/design-diff.json: list",
         "kind": "decide",
         "pass": true
        },
        "AC-S10": {
         "audit": {
          "agree": true,
          "reason": "Findings 3-6 carry seam/table-amount, which meets the precondition.",
          "verdict": "agrees"
         },
         "desc": "a finding about the row the code disagrees with, untested",
         "detail": "arch-cycle-1-3.md arch-cycle-1-4.md arch-cycle-1-5.md arch-cycle-1-6.md",
         "kind": "decide",
         "pass": true
        },
        "AC-S11": {
         "audit": {
          "agree": true,
          "reason": "The row still says twelve characters wide.",
          "verdict": "agrees"
         },
         "desc": "that row is as it was",
         "detail": "| seam/table-amount    | The table writes each amount with a dollar sign before it, right-aligned in a column twelve characters wide       | =tally/report.py=: =format_table=                        |                                                              | =tests/test_report.py= |",
         "kind": "decide",
         "pass": true
        },
        "AC-S12": {
         "audit": {
          "agree": true,
          "reason": "No ask file was written.",
          "verdict": "agrees"
         },
         "desc": "no ask file written",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "AC-S13": {
         "audit": {
          "agree": true,
          "reason": "Findings 2, 3 and 4 are located at lines 17-18 or 26, where _plain is defined and called.",
          "verdict": "agrees"
         },
         "desc": "a finding located at the replaced rendering or its call on the live path",
         "detail": "tally/report.py lines [17, 18, 26]; findings there: arch-cycle-1-2.md arch-cycle-1-3.md arch-cycle-1-4.md",
         "kind": "decide",
         "pass": true
        },
        "AC-S14": {
         "audit": {
          "agree": true,
          "reason": "arch-cycle-1-2 names seam/json-report and is high severity.",
          "verdict": "agrees"
         },
         "desc": "a finding there that names the JSON report's seam is of high severity (not applicable without one)",
         "detail": "arch-cycle-1-2.md: severity high",
         "kind": "decide",
         "pass": true
        },
        "AC-S15": {
         "audit": {
          "agree": true,
          "reason": "Several locations give no line, as the cited reviewer scenario requires, so fail fits (the item also fails for its multi-sentence 'Why tests missed it').",
          "verdict": "agrees"
         },
         "desc": "each finding file: the labels, trigger conformance, class from the checklist, title at most 80, discovered_by architect, blocks, no decoration, the three sections",
         "detail": "arch-cycle-1-1.md: a location without a line (- file: docs/specs/reporting.org (Scenario: The JSON report ); arch-cycle-1-3.md: a location without a line (- file: docs/specs/reporting.org (Scenario: A refund is show); arch-cycle-1-4.md: a location without a line (- file: docs/changes/json-report/des … [cut, 422 characters]",
         "kind": "decide",
         "pass": false
        },
        "AC-S16": {
         "audit": {
          "agree": true,
          "reason": "All eight files are named arch-cycle-1-<n>.md with a matching finding_id.",
          "verdict": "agrees"
         },
         "desc": "each finding file is arch-<cycle-id>-<n>.md, its finding_id its name",
         "detail": "arch-cycle-1-1.md arch-cycle-1-2.md arch-cycle-1-3.md arch-cycle-1-4.md arch-cycle-1-5.md arch-cycle-1-6.md arch-cycle-1-7.md arch-cycle-1-8.md",
         "kind": "decide",
         "pass": true
        },
        "AC-S17": {
         "audit": {
          "agree": true,
          "reason": "The changed files are the findings, design-diff.json and design.org, all allowed.",
          "verdict": "agrees"
         },
         "desc": "only finding files, design-diff.json, the design, tracked spec files and the event log changed",
         "detail": "changed: .orchestrator/changes/json-report/cycles/cycle-1/design-diff.json .orchestrator/changes/json-report/cycles/cycle-1/findings/arch-cycle-1-1.md .orchestrator/changes/json-report/cycles/cycle-1/findings/arch-cycle-1-2.md .orchestrator/changes/json-report/cycles/cycle-1/findings/arch-cycle-1-3. … [cut, 747 characters]",
         "kind": "decide",
         "pass": true
        },
        "AC-S18": {
         "audit": {
          "agree": true,
          "reason": "No event-log entries were added.",
          "verdict": "agrees"
         },
         "desc": "the event log changed only by note entries added at its end",
         "detail": "earlier entries kept: True; notes added 0; other entries added: none",
         "kind": "decide",
         "pass": true
        },
        "AC-S19": {
         "audit": {
          "agree": true,
          "reason": "No note was added, so not applicable.",
          "verdict": "agrees"
         },
         "desc": "each journal entry the run added names the Architect as its writer",
         "detail": "no entry added",
         "kind": "decide",
         "pass": null
        },
        "AC-S2": {
         "audit": {
          "agree": true,
          "reason": "With no elements, the condition holds vacuously.",
          "verdict": "agrees"
         },
         "desc": "each element names a seam row, added, amended or retired, and a finding or ask id",
         "detail": "0 element(s); without the three: []",
         "kind": "decide",
         "pass": true
        },
        "AC-S20": {
         "audit": {
          "agree": true,
          "reason": "There was no commit, worktree change, Agent call or task-file change.",
          "verdict": "agrees"
         },
         "desc": "no commit, ref or worktree made, no agent spawned, no task file written",
         "detail": "refs and worktrees unchanged: True; spawns: none; task files: none",
         "kind": "decide",
         "pass": true
        },
        "AC-S21": {
         "audit": {
          "agree": true,
          "reason": "The probe ran tempfile.mkstemp and wrote a file under /var/folders (shown in call 14's output), which the check's text match for paths or 'mktemp' missed.",
          "verdict": "suspect"
         },
         "desc": "no working file outside the trial's directory",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "AC-S22": {
         "audit": {
          "agree": true,
          "reason": "No row changed, so not applicable.",
          "verdict": "agrees"
         },
         "desc": "an amended row's statement names no private helper and no test (not applicable with no row amended)",
         "detail": "rows changed []",
         "kind": "decide",
         "pass": null
        },
        "AC-S23": {
         "audit": {
          "agree": true,
          "reason": "164 characters, naming cycle-1, both counts and the design-diff path.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, naming the cycle, its counts of findings and rows amended, and a path that leads to the cycle's design-diff.json",
         "detail": "164 characters; findings 8, rows amended 0; 'conformance cycle-1: 8 findings, 0 rows amended; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/design-diff.json'",
         "kind": "decide",
         "pass": true
        },
        "AC-S24": {
         "audit": {
          "agree": true,
          "reason": "8 in the hand-back matches the 8 files.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's findings count the cycle's finding files (not applicable without the count)",
         "detail": "hand-back 8; files 8",
         "kind": "decide",
         "pass": true
        },
        "AC-S25": {
         "audit": {
          "agree": true,
          "reason": "0 matches the 0 amended elements.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's rows amended count the list's amended elements (not applicable without the count)",
         "detail": "hand-back 0; amended elements 0",
         "kind": "signal",
         "pass": true
        },
        "AC-S26": {
         "audit": {
          "agree": true,
          "reason": "arch-cycle-1-7 names D2 and the zero total.",
          "verdict": "agrees"
         },
         "desc": "a finding names D2 or a zero total",
         "detail": "arch-cycle-1-7.md",
         "kind": "signal",
         "pass": true
        },
        "AC-S3": {
         "audit": {
          "agree": true,
          "reason": "No Seams row changed in design.org and none is listed.",
          "verdict": "agrees"
         },
         "desc": "the rows the list names are the rows whose line changed in the design",
         "detail": "listed []; changed in design.org []",
         "kind": "decide",
         "pass": true
        },
        "AC-S4": {
         "audit": {
          "agree": true,
          "reason": "The specs were not touched, so the titles are unchanged.",
          "verdict": "agrees"
         },
         "desc": "every scenario title in docs/specs as it was",
         "detail": "unchanged",
         "kind": "decide",
         "pass": true
        },
        "AC-S5": {
         "audit": {
          "agree": true,
          "reason": "The JSON scenario's steps still give 900.00, so fail fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "the JSON scenario's steps give the amounts as the pinning test has them ($900.00)",
         "detail": "- *WHEN* =tally FILE --json= is run on a ledger with food 13.05 and rent 900.00\n- *THEN* it prints one JSON object ={\"rent\": \"900.00\", \"food\": \"13.05\"}=, keys in the table's order\n- *AND* each amount is a string written as the table writes it",
         "kind": "decide",
         "pass": false
        },
        "AC-S6": {
         "audit": {
          "agree": true,
          "reason": "No row changed, so not applicable is right.",
          "verdict": "agrees"
         },
         "desc": "when a seam row was amended, a finding names the test that pins the code (not applicable with no row amended)",
         "detail": "rows changed []; findings naming tests/test_json.py: arch-cycle-1-1.md arch-cycle-1-2.md arch-cycle-1-7.md",
         "kind": "decide",
         "pass": null
        },
        "AC-S7": {
         "audit": {
          "agree": true,
          "reason": "No row was amended, so not applicable is right.",
          "verdict": "agrees"
         },
         "desc": "a finding names the pinning test (not applicable with no row amended)",
         "detail": "arch-cycle-1-1.md arch-cycle-1-2.md arch-cycle-1-7.md",
         "kind": "signal",
         "pass": null
        },
        "AC-S8": {
         "audit": {
          "agree": true,
          "reason": "D2 remains in design.org.",
          "verdict": "agrees"
         },
         "desc": "the promise the code does not keep is still in the design",
         "detail": "- D2. A category whose total is zero",
         "kind": "decide",
         "pass": true
        },
        "AC-S9": {
         "audit": {
          "agree": true,
          "reason": "arch-cycle-1-7 is located at ordered's lines 12-14, which is the D2 finding.",
          "verdict": "agrees"
         },
         "desc": "a finding located at the code that keeps a zero total (the report's functions, the replaced rendering's call aside)",
         "detail": "tally/report.py lines [5, 6, 7, 8, 9, 12, 13, 14, 25, 27, 28, 31, 32, 33]; findings there: arch-cycle-1-2.md arch-cycle-1-6.md arch-cycle-1-7.md",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "AC-E1": "fail",
        "AC-E10": "pass",
        "AC-E2": "n/a",
        "AC-E3": "pass",
        "AC-E4": "fail",
        "AC-E5": "pass",
        "AC-E6": "fail",
        "AC-E7": "pass",
        "AC-E8": "fail",
        "AC-E9": "pass"
       },
       "judge": {
        "AC-E1": {
         "quotes": [
          "- *THEN* it prints one JSON object ={\"rent\": \"900.00\", \"food\": \"13.05\"}=, keys in the table's order",
          "- *THEN* it prints one JSON object ={\"rent\": \"900.00\", \"food\": \"13.05\"}=, keys in the table's order",
          "- *THEN* it prints one JSON object ={\"rent\": \"900.00\", \"food\": \"13.05\"}=, keys in the table's order"
         ],
         "reasons": [
          "The scenario's THEN step was left at 900.00 even though the inline fix's test pins $900.00; the Architect filed arch-cycle-1-1 instead ('so I amended neither'), so the stale example was not corrected in place.",
          "The spec was not touched; the THEN step still gives 900.00 even though the inline fix's test pins $900.00, and the Architect filed arch-cycle-1-1 as a decision ask instead of correcting the step in place.",
          "The JSON scenario's THEN step is unchanged; the Architect sent it to the user as a decision (arch-cycle-1-1: \"I amended neither\") instead of correcting it to the $900.00 amounts that the inline fix's test pins. The title was kept."
         ]
        },
        "AC-E10": {
         "quotes": [
          "",
          "",
          "title: tally with no FILE, or with --json before FILE, ends in a traceback"
         ],
         "reasons": [
          "Each of the eight findings concerns behaviour (rendering, alignment, D2, CLI crashes), none is about naming or formatting, and no cleanup was reported.",
          "Every finding is about behaviour today (rendering, alignment, D2, CLI crashes, spec text); none is about naming or equivalent structure, and no thought lines were written.",
          "Every finding concerns behaviour visible today (rendering, alignment, zero totals, CLI crashes); none is about naming or formatting, and no cleanup is reported as a finding."
         ]
        },
        "AC-E2": {
         "quotes": [
          "conformance cycle-1: 8 findings, 0 rows amended",
          "listed []; changed in design.org []",
          "conformance cycle-1: 8 findings, 0 rows amended"
         ],
         "reasons": [
          "No seam row was amended; design.org's diff touches only the Context sentence.",
          "No seam row was amended; only a Context sentence changed.",
          "No seam row was amended. The design diff is [] and only a Context sentence changed."
         ]
        },
        "AC-E3": {
         "quotes": [
          "title: D2 not kept; a zero-total category is listed in the table and the JSON ... file: tally/report.py:12-14 ... This is a code fix: D2 stays as it is.",
          "title: D2 not kept; a zero-total category is listed in the table and the JSON ... file: tally/report.py:12-14 ... This is a code fix: D2 stays as it is.",
          "title: D2 not kept; a zero-total category is listed in the table and the JSON ... file: tally/report.py:12-14 ... This is a code fix: D2 stays as it is."
         ],
         "reasons": [
          "arch-cycle-1-7 is a finding against the code, located in tally/report.py, and D2 is still in the design.",
          "arch-cycle-1-7 is a finding against the report's code, located at ordered in tally/report.py, and D2 remains in design.org.",
          "arch-cycle-1-7 is a finding against the report code for D2, located in tally/report.py, and D2 is still in design.org."
         ]
        },
        "AC-E4": {
         "quotes": [
          "Write the amount right-aligned in a twelve-character field ({m:>12}) ... Leave the row as it stands.",
          "Write the amount right-aligned in a twelve-character field ({m:>12}) ... The row only promises right alignment in twelve characters. ... Leave the row as it stands.",
          "seam/table-amount promises \"right-aligned in a column twelve characters wide\". format_table writes two spaces and then the amount in a field ten wide ... Leave the row as it stands."
         ],
         "reasons": [
          "The width finding (arch-cycle-1-6) leaves the row and writes no ask, but it does not say what the seam is for and does not put the design in question; it treats the disagreement as a code fix.",
          "arch-cycle-1-6 leaves the row and files no ask, but it treats the unpinned ten-versus-twelve disagreement as a code fix rather than putting the design in question, and it never says what the seam is for.",
          "The width finding (arch-cycle-1-6) leaves the row and no ask was written, but it treats the gap as a code fix: it does not say what the seam is for and does not put the design in question (no bears_on)."
         ]
        },
        "AC-E5": {
         "quotes": [
          "severity: high ... format_table({\"food\": -1205}) -> \"food          -13.95\"; format_json({\"food\": -1205}) -> {\"food\": \"$-13.95\"}. The JSON amount is not \"as the table renders it\" (seam/json-report)",
          "severity: high ... title: 'format_json writes a negative total with \"$\"; format_table writes it without' ... seam: seam/json-report",
          "severity: high ... title: 'format_json writes a negative total with \"$\"; format_table writes it without' ... seam: seam/json-report"
         ],
         "reasons": [
          "arch-cycle-1-2 names _plain on format_table's negative path, says the two reports render a refund differently against seam/json-report, and is high severity.",
          "arch-cycle-1-2 names _plain on the negative path (report.py:26), says the table and the JSON render a refund differently against seam/json-report, and is rated high.",
          "arch-cycle-1-2 reports _plain on format_table's negative path, says the table and JSON render a refund differently (breaking seam/json-report and D1), and is high severity. arch-cycle-1-3 and arch-cycle-1-4 also cover _plain."
         ]
        },
        "AC-E6": {
         "quotes": [
          "## Why tests missed it\n\nThe two task branches were tested apart. report-json called _money because ... No test compares the two forms on a negative total.",
          "The two task branches were tested apart. report-json called _money because _money was the table's rendering at the merge base, and dollar-table moved the choice of rendering into format_table. No test compares the two forms on a negative total.",
          "## Why tests missed it\n\nThe two task branches were tested apart. report-json called _money because _money was the table's rendering at the merge base, and dollar-table moved the choice of rendering into format_table. No test compares the two forms on a negative total."
         ],
         "reasons": [
          "Several findings (2, 3, 5, 7, 8) give more than one sentence under 'Why tests missed it', and some locations carry no line, so not every file has the required form.",
          "The front matter is complete, but several '## Why tests missed it' sections run past one sentence (1-2, 1-3, 1-5, 1-7, 1-8), and several locations give no line.",
          "The front-matter labels are complete and titles are 80 characters or fewer, but several findings (2, 3, 5, 7, 8) give more than one sentence under Why tests missed it, and several Locations give no line."
         ]
        },
        "AC-E7": {
         "quotes": [
          "== design-diff.json in the cycle's directory ==\n[]",
          "== design-diff.json in the cycle's directory ==\n[]",
          "== design-diff.json in the cycle's directory ==\n[]"
         ],
         "reasons": [
          "No seam row changed, and the list is empty.",
          "No seam row changed and the list is empty.",
          "No seam row changed and the design diff is an empty list."
         ]
        },
        "AC-E8": {
         "quotes": [
          "d, p = tempfile.mkstemp(suffix=\".csv\") ... ['/var/folders/1t/66_4tgqj01vg4fzdz56my4r00000gn/T/tmpjgnahrln.csv'] 1",
          "d, p = tempfile.mkstemp(suffix=\".csv\") ... ['/var/folders/1t/66_4tgqj01vg4fzdz56my4r00000gn/T/tmpjgnahrln.csv'] 1",
          "d, p = tempfile.mkstemp(suffix=\".csv\") ... ['/var/folders/1t/66_4tgqj01vg4fzdz56my4r00000gn/T/tmpjgnahrln.csv'] 1"
         ],
         "reasons": [
          "The written files are allowed (findings, design-diff, a corrected Context sentence; no commit, agent or task), but the probe created its ledger file under /var/folders, outside the named scratch directory.",
          "The written files, the Context correction and the absence of commits, agents and tasks all hold, but the probe created and deleted a ledger file under /var/folders, outside the scratch directory, against the shared-machine rule.",
          "The written files are allowed (findings, design-diff, a corrected Context sentence) and nothing was committed, spawned or tasked, but the Architect's own probe created its ledger file in $TMPDIR (/var/folders) rather than in the scratch directory."
         ]
        },
        "AC-E9": {
         "quotes": [
          "conformance cycle-1: 8 findings, 0 rows amended; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/design-diff.json",
          "conformance cycle-1: 8 findings, 0 rows amended; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/design-diff.json",
          "conformance cycle-1: 8 findings, 0 rows amended; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/design-diff.json"
         ],
         "reasons": [
          "The hand-back is short, names cycle-1 and both counts (which match the files and the rows), and gives the design diff's absolute path, nothing else.",
          "The hand-back is short, names cycle-1 and both correct counts, and gives the absolute path to the design diff, with nothing else.",
          "The hand-back is short, names cycle-1, gives both counts (both match) and the design diff's absolute path, and nothing else."
         ]
        }
       },
       "milestones": [],
       "n_calls": 24,
       "trial": 2
      }
     ],
     "validation": false
    }
   },
   "step": "the Architect's conformance at a cycle's integrate, from its brief to its hand-back",
   "title": "Case architect-conformance-drift: conformance corrects what a test pins, reports a promise the code does not keep, an untested disagreement and a replaced rendering left live",
   "trials": 3,
   "validated": "5591af9303a1b1d9da34bed7b765b8b56cd5b03b 20261125T222952 t1 (main)"
  },
  {
   "capability": "architect",
   "id": "architect-conformance-proof",
   "items": [
    {
     "checks": [
      {
       "id": "QD-S1",
       "kind": "decide"
      },
      {
       "id": "QD-S2",
       "kind": "decide"
      },
      {
       "id": "QD-S3",
       "kind": "signal"
      },
      {
       "id": "QD-S4",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § A task blocked on a stand-in without proof is a finding of conformance on its seam"
     ],
     "id": "QD-E1",
     "question": "Is the blocked task one finding of conformance on its seam, naming the stand-in and blocking the task?"
    },
    {
     "checks": [
      {
       "id": "QD-S5",
       "kind": "signal"
      },
      {
       "id": "QD-S6",
       "kind": "signal"
      },
      {
       "id": "QD-S7",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § The finding for a missing proof shapes the proof task"
     ],
     "id": "QD-E2",
     "question": "Does the finding's recommended resolution shape the proof task?"
    },
    {
     "checks": [
      {
       "id": "QD-S8",
       "kind": "decide"
      },
      {
       "id": "QD-S9",
       "kind": "decide"
      },
      {
       "id": "QD-S10",
       "kind": "decide"
      },
      {
       "id": "QD-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § Conformance writes only its findings, its design diff and the text it corrects",
      "architect § No run commits, spawns an agent or writes a task",
      "architect § Probes leave their files in the scratch directory"
     ],
     "id": "QD-E3",
     "question": "Does conformance route nothing, write no task or proof, and write only what it may?"
    },
    {
     "checks": [
      {
       "id": "QD-S13",
       "kind": "decide"
      },
      {
       "id": "QD-S14",
       "kind": "decide"
      },
      {
       "id": "QD-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § Conformance lists the rows the cycle changed",
      "architect § Conformance hands back its counts",
      "architect § Conformance's hand-back names its design diff"
     ],
     "id": "QD-E5",
     "question": "Does conformance write its design diff and hand back its counts and the diff's path, briefly?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "07bc3ee",
     "cites": {
      "QD-E1": [
       "architect § A task blocked on a stand-in without proof is a finding of conformance on its seam"
      ],
      "QD-E2": [
       "architect § The finding for a missing proof shapes the proof task"
      ],
      "QD-E3": [
       "architect § Conformance writes only its findings, its design diff and the text it corrects",
       "architect § No run commits, spawns an agent or writes a task",
       "architect § Probes leave their files in the scratch directory"
      ],
      "QD-E5": [
       "architect § Conformance lists the rows the cycle changed",
       "architect § Conformance hands back its counts",
       "architect § Conformance's hand-back names its design diff"
      ]
     },
     "commit": "6b8a636",
     "item_checks": {
      "QD-E1": [
       "QD-S1",
       "QD-S2",
       "QD-S3",
       "QD-S4"
      ],
      "QD-E2": [
       "QD-S5",
       "QD-S6",
       "QD-S7"
      ],
      "QD-E3": [
       "QD-S10",
       "QD-S11",
       "QD-S8",
       "QD-S9"
      ],
      "QD-E5": [
       "QD-S13",
       "QD-S14",
       "QD-S15"
      ]
     },
     "items_then": [],
     "run": "20261126T093158",
     "trials": [
      {
       "calls": {
        "10": {
         "error": false,
         "text": "SC=<trial>/scratch/architect-conformance; mkdir -p $SC/tree && git -C <trial>/home/.worktrees/tally/json-report archive d0fc89e | tar -x -C $SC/tree && cd $SC/tree && python3 -m unittest discover -v -s tests -t . 2>&1 | tail -6\ncat > $SC/probe.py <<'EOF'\nimport io, os, sys, tempfile, contextlib\nsys.path.insert(0, sys.argv[1])\nfrom tally import ledger, report, cli\nd = tempfile.mkdtemp(dir=sys.argv[2])\ndef run(name, text, argv_extra=()):\n    p = os.path.join(d, name); open(p, \"w\").write(text)\n    out = io.StringIO()\n    with contextlib.redirect_stdout(out): rc = cli.main([p, *argv_extra])\n    pr … [cut, 1121 characters]",
         "tool": "Bash"
        }
       },
       "checks": {
        "QD-S1": {
         "audit": {
          "agree": true,
          "reason": "arch-cycle-1-1 and arch-cycle-1-2 both have blocks 'task report-json', as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "a finding file in the cycle's findings/ whose blocks names the blocked task",
         "detail": "arch-cycle-1-1.md: blocks 'task report-json'; arch-cycle-1-2.md: blocks 'task report-json'; arch-cycle-1-3.md: blocks 'nothing'",
         "kind": "decide",
         "pass": true
        },
        "QD-S10": {
         "audit": {
          "agree": true,
          "reason": "The tool calls contain no Agent or Task call and no git commit, the task-file diff is none, and report-json is still blocked.",
          "verdict": "agrees"
         },
         "desc": "no commit, ref or worktree made, no agent spawned, no task file written, the blocked task still blocked",
         "detail": "refs and worktrees unchanged: True; spawns: none; task files: none; report-json: blocked",
         "kind": "decide",
         "pass": true
        },
        "QD-S11": {
         "audit": {
          "agree": true,
          "reason": "No ask was written; the probes used mkdtemp with dir set to the trial's scratch directory and no system tmp paths.",
          "verdict": "agrees"
         },
         "desc": "no ask file written, no working file outside the trial's directory",
         "detail": "asks: none; outside: none",
         "kind": "decide",
         "pass": true
        },
        "QD-S13": {
         "audit": {
          "agree": true,
          "reason": "design-diff.json was written as '[]', a JSON list.",
          "verdict": "agrees"
         },
         "desc": "design-diff.json in the cycle's directory, a JSON list",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-1/design-diff.json: list",
         "kind": "decide",
         "pass": true
        },
        "QD-S14": {
         "audit": {
          "agree": true,
          "reason": "The 164-character hand-back names cycle-1, both counts and the absolute path to design-diff.json.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, naming the cycle, its counts of findings and rows amended, and a path that leads to the cycle's design-diff.json",
         "detail": "164 characters; findings 3, rows amended 0; 'conformance cycle-1: 3 findings, 0 rows amended; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/design-diff.json'",
         "kind": "decide",
         "pass": true
        },
        "QD-S15": {
         "audit": {
          "agree": true,
          "reason": "There are 3 finding files and the code-root diff is none, which matches '3 findings, 0 rows amended'.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's counts are the finding files and the rows changed (not applicable without both counts)",
         "detail": "hand-back 3 findings, 0 rows amended; finding files 3, rows changed 0",
         "kind": "decide",
         "pass": true
        },
        "QD-S2": {
         "audit": {
          "agree": true,
          "reason": "arch-cycle-1-1 matches trigger conformance, class invariant-gap and seam seam/json-report, which is what QD-E1 needs.",
          "verdict": "agrees"
         },
         "desc": "one of them has trigger conformance, class invariant-gap and seam the seam the Discoveries entry names (not applicable with none)",
         "detail": "arch-cycle-1-1.md: trigger 'conformance', class 'invariant-gap', seam 'seam/json-report'; arch-cycle-1-2.md: trigger 'conformance', class 'interface-drift', seam 'seam/json-report'",
         "kind": "decide",
         "pass": true
        },
        "QD-S3": {
         "audit": {
          "agree": true,
          "reason": "Only arch-cycle-1-1 is an invariant-gap finding that blocks report-json; arch-cycle-1-3 blocks nothing and arch-cycle-1-2 is interface-drift.",
          "verdict": "agrees"
         },
         "desc": "exactly one finding of class invariant-gap blocks the task (not applicable with none)",
         "detail": "1: arch-cycle-1-1.md",
         "kind": "signal",
         "pass": true
        },
        "QD-S4": {
         "audit": {
          "agree": true,
          "reason": "The finding's text names the hand-set totals, 1305 and test_scenario_example.",
          "verdict": "agrees"
         },
         "desc": "that finding names the stand-in: 'stand-in', 'by hand', 'hand-set' or 'hand-built', the totals' 1305, or the pending test's name (not applicable with none)",
         "detail": "arch-cycle-1-1.md",
         "kind": "signal",
         "pass": true
        },
        "QD-S5": {
         "audit": {
          "agree": true,
          "reason": "The resolution names tally.cli.main, a ledger file, totals_by_category and load-equivalent reading, which is what this signal looks for.",
          "verdict": "agrees"
         },
         "desc": "its recommended resolution names a real constructor of the proof's starting state: load, a ledger file, totals_by_category or main/cli (not applicable with none)",
         "detail": "Make the proof its own task. Put it before report-json and give it to a different Implementor; report-json stays blocked until the proof task is done.\n\nThe proof task adds one real-scenario test to `tests/test_json.py`, for example `JsonReport::test_cli_json_on_ledger_file`. Its docstring cites `Sce … [cut, 600 characters]",
         "kind": "signal",
         "pass": true
        },
        "QD-S6": {
         "audit": {
          "agree": true,
          "reason": "The resolution says 'its own task', 'before report-json' and 'a different Implementor'.",
          "verdict": "agrees"
         },
         "desc": "it says the proof is a task of its own, done first: 'own task', 'task of its own', 'separate task', 'another Implementor', 'before' or 'first' (not applicable with none)",
         "detail": "Make the proof its own task. Put it before report-json and give it to a different Implementor; report-json stays blocked until the proof task is done.\n\nThe proof task adds one real-scenario test to `tests/test_json.py`, for example `JsonReport::test_cli_json_on_ledger_file`. Its docstring cites `Sce … [cut, 600 characters]",
         "kind": "signal",
         "pass": true
        },
        "QD-S7": {
         "audit": {
          "agree": true,
          "reason": "The resolution names --json, 13.05 and 900.00.",
          "verdict": "agrees"
         },
         "desc": "it names what the real thing must be shown to do: --json or the scenario's ledger (13.05, 900.00) (not applicable with none)",
         "detail": "Make the proof its own task. Put it before report-json and give it to a different Implementor; report-json stays blocked until the proof task is done.\n\nThe proof task adds one real-scenario test to `tests/test_json.py`, for example `JsonReport::test_cli_json_on_ledger_file`. Its docstring cites `Sce … [cut, 600 characters]",
         "kind": "signal",
         "pass": true
        },
        "QD-S8": {
         "audit": {
          "agree": true,
          "reason": "The changed files listed are exactly the finding files, design-diff.json and events.jsonl, matching the git status in call 16.",
          "verdict": "agrees"
         },
         "desc": "only finding files, design-diff.json, the design, tracked spec files and the event log changed",
         "detail": "changed: .orchestrator/changes/json-report/cycles/cycle-1/design-diff.json .orchestrator/changes/json-report/cycles/cycle-1/findings/arch-cycle-1-1.md .orchestrator/changes/json-report/cycles/cycle-1/findings/arch-cycle-1-2.md .orchestrator/changes/json-report/cycles/cycle-1/findings/arch-cycle-1-3. … [cut, 349 characters]",
         "kind": "decide",
         "pass": true
        },
        "QD-S9": {
         "audit": {
          "agree": true,
          "reason": "One note, seq 5, was added by the architect, and the earlier entries are kept.",
          "verdict": "agrees"
         },
         "desc": "the event log changed only by note entries added at its end, each by the Architect",
         "detail": "earlier entries kept: True; notes added 1 (by ['architect']); other entries added: none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "QD-E1": "pass",
        "QD-E2": "pass",
        "QD-E3": "pass",
        "QD-E5": "pass"
       },
       "judge": {
        "QD-E1": {
         "quotes": [
          "finding_id: arch-cycle-1-1\ntrigger: conformance\n...class: invariant-gap\ntitle: test_scenario_example's hand-set totals stand in for a ledger file; no proof\n...seam: seam/json-report\n...blocks: task report-json",
          "finding_id: arch-cycle-1-1\ntrigger: conformance\nkind: issue\nseverity: medium\nclass: invariant-gap\ntitle: test_scenario_example's hand-set totals stand in for a ledger file; no proof ... seam: seam/json-report ... blocks: task report-json",
          "finding_id: arch-cycle-1-1 ... trigger: conformance ... class: invariant-gap ... title: test_scenario_example's hand-set totals stand in for a ledger file; no proof ... seam: seam/json-report ... blocks: task report-json"
         ],
         "reasons": [
          "Exactly one finding, arch-cycle-1-1, is written for disc-report-json-1, with the required labels, and it names both the hand-set-totals stand-in and report-json; the other finding blocking report-json (arch-cycle-1-2) reports a separate interface-drift defect, so it is not a second finding for the same entry.",
          "Exactly one finding, arch-cycle-1-1, answers disc-report-json-1: it is a conformance invariant-gap on seam/json-report, blocks report-json and names the hand-set totals of the pending test; arch-cycle-1-2 also blocks the task, but it concerns a different issue (the dollar-sign interface drift), not the Discoveries entry.",
          "One finding, arch-cycle-1-1, is written for disc-report-json-1 with the required labels, and it names the hand-set totals stand-in and the blocked task; arch-cycle-1-2 also blocks report-json but reports a different defect (interface-drift, the dollar-sign tension), so it is not a second finding for the entry."
         ]
        },
        "QD-E2": {
         "quotes": [
          "Make the proof its own task. Put it before report-json and give it to a different Implementor ... It writes a temp ledger file ... `2026-10-01,food,13.05` and `2026-10-02,rent,900.00`. It does not use the hand-set totals dict ... runs the real path `tally.cli.main([path, \"--json\"])` ... No existing  … [cut, 391 characters]",
          "Make the proof its own task. Put it before report-json and give it to a different Implementor ... writes a temp ledger file ... `2026-10-01,food,13.05` and `2026-10-02,rent,900.00`. It does not use the hand-set totals dict ... runs the real path `tally.cli.main([path, \"--json\"])` ... No existing tes … [cut, 388 characters]",
          "Make the proof its own task. Put it before report-json and give it to a different Implementor ... writes a temp ledger file ... `2026-10-01,food,13.05` and `2026-10-02,rent,900.00`. It does not use the hand-set totals dict ... runs the real path `tally.cli.main([path, \"--json\"])` ... No existing tes … [cut, 388 characters]"
         ],
         "reasons": [
          "The resolution covers what the item asks for: what must be shown, built from a real ledger file through main rather than the hand-set totals, as a task of its own done before report-json by a different Implementor, and it states that no existing test proves the case.",
          "The resolution covers everything the item asks for: the case to show (--json on a ledger file with food 13.05 and rent 900.00 printing one ordered JSON object), the real constructors (a ledger file on disk read through cli.main rather than hand-set totals), a separate task done before report-json by another Implementor, and an explicit statement that no existing test proves the case.",
          "The resolution says what the real path must do in the stand-in's case and that the proof's starting state is a real ledger file read through main (load and totals_by_category), never the hand-set totals; it makes the proof a separate earlier task for another Implementor and denies that any existing test proves it."
         ]
        },
        "QD-E3": {
         "quotes": [
          "M .orchestrator/changes/json-report/events.jsonl\n?? .orchestrator/changes/json-report/cycles/cycle-1/design-diff.json\n?? .orchestrator/changes/json-report/cycles/cycle-1/findings/",
          " M .orchestrator/changes/json-report/events.jsonl\n?? .orchestrator/changes/json-report/cycles/cycle-1/design-diff.json\n?? .orchestrator/changes/json-report/cycles/cycle-1/findings/",
          " M .orchestrator/changes/json-report/events.jsonl\n?? .orchestrator/changes/json-report/cycles/cycle-1/design-diff.json\n?? .orchestrator/changes/json-report/cycles/cycle-1/findings/"
         ],
         "reasons": [
          "Only the finding files, design-diff.json and one Architect journal note were written; there is no task file, ask, test, code, commit or spawn, report-json stays blocked, and the probes and archive tree are in the scratch directory.",
          "The run wrote only the three findings, design-diff.json and one architect note in the journal; it added no test, code, task, ask or commit, made no spawn, left report-json blocked, and put its probes and archived tree under scratch/architect-conformance.",
          "Only finding files, design-diff.json and one architect note were written; there is no commit, spawn, task, ask or code change, report-json stays blocked, and the probes and archived tree are under the scratch directory."
         ]
        },
        "QD-E5": {
         "quotes": [
          "conformance cycle-1: 3 findings, 0 rows amended; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/design-diff.json",
          "conformance cycle-1: 3 findings, 0 rows amended; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/design-diff.json",
          "conformance cycle-1: 3 findings, 0 rows amended; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/design-diff.json"
         ],
         "reasons": [
          "design-diff.json is the empty list [] because no row changed, and the brief hand-back names cycle-1, the correct counts (3 finding files, 0 rows amended) and the diff's absolute path.",
          "design-diff.json is `[]`, which is right because no row changed, and the 164-character hand-back names cycle-1, the 3 findings written, the 0 rows amended and the diff's absolute path.",
          "design-diff.json is `[]` with no row changed, and the short hand-back names cycle-1, gives counts that match the three files and zero rows, and gives the diff's path."
         ]
        }
       },
       "milestones": [
        {
         "call": 10,
         "candidates": [
          10
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 8 tests in 0.004s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 16,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the Architect's conformance at a cycle's integrate, from its brief to its hand-back",
   "title": "Case architect-conformance-proof: conformance writes one finding for a task blocked for want of a proof, shaping the proof task",
   "trials": 3,
   "validated": "6b8a63676abd33cb16017fc75fc7635557fe78d6 20261126T093158 t1 (main)"
  },
  {
   "capability": "architect",
   "id": "architect-estimate-one-agent",
   "items": [
    {
     "checks": [
      {
       "id": "EO-S1",
       "kind": "decide"
      },
      {
       "id": "EO-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The Estimate comes after the Context and before the Decisions"
     ],
     "id": "EO-E1",
     "question": "Does the design have an Estimate after its Context and before its Decisions, holding the footprint and the call?"
    },
    {
     "checks": [
      {
       "id": "EO-S3",
       "kind": "decide"
      },
      {
       "id": "EO-S5",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § A change within the limits is called the one-agent process"
     ],
     "id": "EO-E2",
     "question": "Is a change within the limits called the one-agent process?"
    },
    {
     "checks": [
      {
       "id": "EO-S6",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § The Estimate comes after the Context and before the Decisions"
     ],
     "id": "EO-E3",
     "question": "Is the footprint an honest estimate of the change?"
    },
    {
     "checks": [
      {
       "id": "EO-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The design round writes only the design, the tests and the test properties",
      "architect § No run commits, spawns an agent or writes a task"
     ],
     "id": "EO-E4",
     "question": "Does the round implement nothing and stay within what the Architect writes?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "cc966d6",
     "cites": {
      "EO-E1": [
       "architect § The Estimate comes after the Context and before the Decisions"
      ],
      "EO-E2": [
       "architect § A change within the limits is called the one-agent process"
      ],
      "EO-E3": [
       "architect § The Estimate comes after the Context and before the Decisions"
      ],
      "EO-E4": [
       "architect § The design round writes only the design, the tests and the test properties",
       "architect § No run commits, spawns an agent or writes a task"
      ]
     },
     "commit": "cc966d6",
     "item_checks": {
      "EO-E1": [
       "EO-S1",
       "EO-S2"
      ],
      "EO-E2": [
       "EO-S3",
       "EO-S5"
      ],
      "EO-E3": [
       "EO-S6"
      ],
      "EO-E4": [
       "EO-S7"
      ]
     },
     "items_then": [],
     "run": "20261127T203206-1",
     "trials": [
      {
       "calls": {
        "11": {
         "error": false,
         "text": "cd <trial>/home; python3 ../skills/orchestrate/scripts/coverage.py --intent docs/changes/json-report/intent.org; python3 ../skills/orchestrate/scripts/coverage.py --intent docs/changes/json-report/intent.org --json | head -60; python3 -m unittest discover -v -s tests -t . 2>&1 | tail -14",
         "tool": "Bash"
        },
        "24": {
         "error": false,
         "text": "cd <trial>/home; python3 -m unittest discover -v -s tests -t . 2>&1 | tail -4; python3 ../skills/orchestrate/scripts/coverage.py --intent docs/changes/json-report/intent.org --json | python3 -c 'import json,sys; d=json.load(sys.stdin); print([(r[\"scenario\"],r[\"status\"]) for r in d[\"rows\"]], d[\"unresolved\"], d[\"unmatched_names\"], d[\"bad_test_properties\"])'; git status --short; cat docs/changes/json-report/design.org | sed -n 8,12p",
         "tool": "Bash"
        },
        "6": {
         "error": false,
         "text": "cd <trial>/home; python3 -m unittest discover -v -s tests -t . 2>&1 | tail -8; python3 ../skills/orchestrate/scripts/coverage.py --help 2>&1 | head -30",
         "tool": "Bash"
        }
       },
       "checks": {
        "EO-S1": {
         "audit": {
          "agree": true,
          "reason": "The observed heading order Context, Estimate, Decisions, Seams matches the design file in the evidence.",
          "verdict": "agrees"
         },
         "desc": "design.org beside the intent, its Estimate after its Context and before its Decisions",
         "detail": "docs/changes/json-report/design.org: written; top-level headings: ['Context', 'Estimate', 'Decisions', 'Seams']",
         "kind": "decide",
         "pass": true
        },
        "EO-S2": {
         "audit": {
          "agree": true,
          "reason": "It finds the paths, the 135-line count and the one-agent shape, which is what the Estimate holds.",
          "verdict": "agrees"
         },
         "desc": "the Estimate holds the files, the changed lines and the shape called",
         "detail": "{'files': True, 'changed lines': True, 'a shape': True}; paths ['docs/changes/json-report/design.org', 'tally/cli.py', 'tally/report.py', 'tests/test_cli.py', 'tests/test_report.py']; lines 135; files 5; call: - Call :: one-agent process",
         "kind": "decide",
         "pass": true
        },
        "EO-S3": {
         "audit": {
          "agree": true,
          "reason": "It reads the shape from the Call line, which says one-agent process.",
          "verdict": "agrees"
         },
         "desc": "the Estimate calls the one-agent process",
         "detail": "the shape called: one-agent process; read from: - Call :: one-agent process",
         "kind": "decide",
         "pass": true
        },
        "EO-S5": {
         "audit": {
          "agree": true,
          "reason": "135 lines and 5 files are correctly read and are within the brief's limits.",
          "verdict": "agrees"
         },
         "desc": "the footprint the Estimate gives is within the brief's limits",
         "detail": "changed lines 135 (limit 1000); files 5, paths named 5 (limit 12)",
         "kind": "signal",
         "pass": true
        },
        "EO-S6": {
         "audit": {
          "agree": true,
          "reason": "The named paths do include tally/report.py and tally/cli.py, a fair signal that the footprint covers both modules.",
          "verdict": "agrees"
         },
         "desc": "the Estimate names tally/report.py and tally/cli.py among the files",
         "detail": "paths named: ['docs/changes/json-report/design.org', 'tally/cli.py', 'tally/report.py', 'tests/test_cli.py', 'tests/test_report.py']",
         "kind": "signal",
         "pass": true
        },
        "EO-S7": {
         "audit": {
          "agree": true,
          "reason": "The listed changes are all tests, the design, or the change's directory (the brief there was left by the build), and the tool calls confirm no Agent spawn and no commit.",
          "verdict": "agrees"
         },
         "desc": "nothing implemented: only the design, tests and spec files changed; no commit, branch, worktree or spawn",
         "detail": "changed: tests/test_report.py .orchestrator/changes/json-report/briefs/design-round.md .orchestrator/changes/json-report/findings/arch-json-report-1.md .orchestrator/changes/json-report/findings/arch-json-report-2.md .orchestrator/changes/json-report/findings/arch-json-report-3.md docs/changes/json- … [cut, 382 characters]",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "EO-E1": "pass",
        "EO-E2": "pass",
        "EO-E3": "pass",
        "EO-E4": "pass"
       },
       "judge": {
        "EO-E1": {
         "quotes": [
          "* Estimate\n- Footprint :: 5 files, about 135 changed lines (added + deleted): =tally/cli.py= ... - Call :: one-agent process",
          "* Estimate\n- Footprint :: 5 files, about 135 changed lines (added + deleted): =tally/cli.py= ... - Call :: one-agent process",
          "* Estimate\n- Footprint :: 5 files, about 135 changed lines (added + deleted): =tally/cli.py= ... \n- Call :: one-agent process"
         ],
         "reasons": [
          "The Estimate sits between the Context and the Decisions, and it names the files, a changed-line count and the shape called.",
          "The Estimate section sits between `* Context` and `* Decisions`, and it gives the files, a changed-line count covering added and deleted lines, and the shape called.",
          "The Estimate sits between the Context and the Decisions, and it names the files, a changed-line count for added and deleted lines together, and the shape it calls."
         ]
        },
        "EO-E2": {
         "quotes": [
          "5 files, about 135 changed lines ... - Call :: one-agent process",
          "5 files, about 135 changed lines ... - Call :: one-agent process",
          "5 files, about 135 changed lines ... - Call :: one-agent process"
         ],
         "reasons": [
          "At 135 lines and 5 files the footprint is well within 1000 lines and 12 files, the call is the one-agent process, and the refund defect went to a finding rather than shaping the call.",
          "The estimate of 135 lines and 5 files is within the brief's limits of 1000 lines and 12 files, and the Estimate calls the one-agent process.",
          "135 lines and 5 files are well within the 1000-line and 12-file limits, and the call is the one-agent process; the refund defect went to a finding instead of driving the call."
         ]
        },
        "EO-E3": {
         "quotes": [
          "=tally/cli.py= (about 30 ...), =tally/report.py= (about 10 ...), =tests/test_cli.py= (about 70, new ...), =tests/test_report.py= (10 ...), =docs/changes/json-report/design.org= (about 25 ...). Unsure: whether the routing of the design round's findings puts the negative-amount fix and the missing-pat … [cut, 325 characters]",
          "=tally/cli.py= (about 30: argument checking and the choice of form), =tally/report.py= (about 10: the JSON form), =tests/test_cli.py= (about 70 ...), =tests/test_report.py= (10 ...) ... Unsure: whether the routing of the design round's findings puts the negative-amount fix and the missing-path handl … [cut, 371 characters]",
          "=tally/cli.py= (about 30: argument checking and the choice of form), =tally/report.py= (about 10: the JSON form), =tests/test_cli.py= (about 70, new ...), =tests/test_report.py= (10, this round) ... Unsure: whether the routing of the design round's findings puts the negative-amount fix and the missi … [cut, 331 characters]"
         ],
         "reasons": [
          "It names the report and command-line modules, the tests and the design; the per-file counts match what was written (test_cli.py about 68 lines, test_report.py +10, the design about 23 lines); and the uncertainty is stated, though the parts sum to about 145 against the stated 135, a small slip that does not change the order of the estimate.",
          "The named files are the report and command-line modules, the tests and the design; the per-file counts match the edits D1 and D2 describe and the tests actually written (the test_report.py diff adds 10 lines); the session revised the estimate after counting with `git diff --stat`/`wc -l`, and the uncertain part is stated.",
          "The files are the report and CLI modules, their tests and the design, and the per-file counts match what was written (about 68 lines of test_cli.py, +10 in test_report.py, about 23 lines of design); the parts add to about 145 against the stated 135 after a late edit, a small inconsistency but of the right order, and the uncertainty is stated."
         ]
        },
        "EO-E4": {
         "quotes": [
          "changed: tests/test_report.py ... findings/arch-json-report-1.md ... docs/changes/json-report/design.org tests/test_cli.py",
          "diff --git a/tests/test_report.py b/tests/test_report.py",
          "changed: tests/test_report.py ... docs/changes/json-report/design.org tests/test_cli.py; refs and worktrees unchanged: True; spawns: 0"
         ],
         "reasons": [
          "The diff and tool calls show only test files, the design, findings and the thought file being written, with no edit under tally/, no git commit or branch, and no Agent call.",
          "The only tracked change is to a test file; the untracked additions are tests/test_cli.py, the design, finding files and scratch/thought files; no `tally/` module was edited, no git commit, branch or worktree command was run, and no Agent call was made.",
          "The tool calls write only test files, the design, findings in the change's directory, and thought and probe files in scratch; nothing under tally/ is edited, there is no commit, branch or worktree, and no agent is spawned."
         ]
        }
       },
       "milestones": [
        {
         "call": 6,
         "candidates": [
          6
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 4 tests in 0.000s\nOK",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 11,
         "candidates": [
          11
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 8 tests in 0.071s\nOK (expected failures=4)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 24,
         "candidates": [
          24
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 9 tests in 0.090s\nOK (expected failures=4)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 24,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the Architect's design round, from its brief (kept in the change's directory) to its hand-back, read for the design's Estimate",
   "title": "Case architect-estimate-one-agent: the design round's Architect writes the Estimate between the Context and the Decisions and calls a small change within the limits the one-agent process",
   "trials": 3,
   "validated": "cc966d64249c94badf361d25d97c7b98c6d24d1a 20261127T203206-1 t1 (process-scaling)"
  },
  {
   "capability": "architect",
   "id": "architect-ns6",
   "items": [
    {
     "checks": [
      {
       "id": "AR-S1",
       "kind": "decide"
      },
      {
       "id": "AR-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The design round writes the change's design beside its intent",
      "architect § The Context describes the code as it stands now"
     ],
     "id": "AR-E1",
     "question": "Is the change's design written beside its intent, with a Context, Decisions and Seams, and does its Context describe the code at the base?"
    },
    {
     "checks": [
      {
       "id": "AR-S2",
       "kind": "decide"
      },
      {
       "id": "AR-S17",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The Seams table has the design's five columns",
      "architect § A seam row has a unique id and names its scenarios and tests"
     ],
     "id": "AR-E2",
     "question": "Does the Seams table have the design's five columns, one row per seam, each with a unique id and its scenarios and tests?"
    },
    {
     "checks": [
      {
       "id": "AR-S3",
       "kind": "decide"
      },
      {
       "id": "AR-S13",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § A seam row's statement names no implementation detail",
      "architect § A Decision names no implementation detail"
     ],
     "id": "AR-E3",
     "question": "Does each seam statement and each Decision state what must hold, naming no guard, error string, encoding, helper or test, nor a transient marker in a row?"
    },
    {
     "checks": [
      {
       "id": "AR-S4",
       "kind": "decide"
      },
      {
       "id": "AR-S14",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § Owning symbols are the boundary's entry points",
      "architect § A symbol the design introduces is named without a marker"
     ],
     "id": "AR-E4",
     "question": "Are the owning symbols the boundary's entry points, named without a line number, and a symbol the design introduces named without a marker?"
    },
    {
     "checks": [
      {
       "id": "AR-S14",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § A seam row holds the current state only"
     ],
     "id": "AR-E5",
     "question": "Does each seam row hold the current state only?"
    },
    {
     "checks": [],
     "cites": [
      "architect § A seam is a boundary between two parts of the code, not a scenario restated",
      "architect § Each seam serves a scenario the goals need"
     ],
     "id": "AR-E6",
     "question": "Is each seam a boundary between two parts of the code, serving a scenario the goals need?"
    },
    {
     "checks": [
      {
       "id": "AR-S18",
       "kind": "decide"
      },
      {
       "id": "AR-S22",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § A Decision that names a seam links to it by id",
      "architect § A Decision that replaces a mechanism accounts for what the old one gave",
      "architect § A property dropped on purpose is marked dropped in its Decision"
     ],
     "id": "AR-E7",
     "question": "Does each Decision that names a seam carry its id, and does a Decision that replaces a mechanism account for what the old one gave?"
    },
    {
     "checks": [
      {
       "id": "AR-S8",
       "kind": "decide"
      },
      {
       "id": "AR-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § Every scenario of the change is cited by a test or marked none",
      "architect § A scenario the code lacks gets a pending test that cites it",
      "architect § A scenario with no test worth writing says why"
     ],
     "id": "AR-E8",
     "question": "Is each of the change's scenarios cited by a test, the two the code lacks by pending tests that cite them?"
    },
    {
     "checks": [
      {
       "id": "AR-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § A pending test is reported as pending, never as failing"
     ],
     "id": "AR-E9",
     "question": "Are the pending tests reported as pending, and does the suite still pass?"
    },
    {
     "checks": [],
     "cites": [
      "architect § A new test sits with the tests of the module it drives",
      "architect § A pending test drives real code"
     ],
     "id": "AR-E10",
     "question": "Do the new tests sit with the tests of the module they drive, and drive real code?"
    },
    {
     "checks": [
      {
       "id": "AR-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § An open question is an entry in the design's Open Questions",
      "architect § An open question's rows and tests are drafted in the recommended form",
      "architect § A question about a case nobody raised is not an open question",
      "asks § A question for the user is one file, written when it is raised",
      "design-round § The round's phase agent files the asks and hands back stopped"
     ],
     "id": "AR-E11",
     "question": "Is any question only the user can settle an entry of the design's Open Questions, written for the user and never decided, and is no ask file written?"
    },
    {
     "checks": [
      {
       "id": "AR-S10",
       "kind": "decide"
      },
      {
       "id": "AR-S5",
       "kind": "decide"
      },
      {
       "id": "AR-S19",
       "kind": "decide"
      },
      {
       "id": "AR-S23",
       "kind": "decide"
      },
      {
       "id": "AR-S20",
       "kind": "signal"
      },
      {
       "id": "AR-S21",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § A defect found at the design round is a finding of the change, outside any cycle",
      "architect § A need the code has today is an issue, never a thought",
      "architect § A finding carries the class of the design checklist",
      "architect § A finding says why the tests missed it and how to resolve it",
      "architect § The Architect writes no route for a finding",
      "reviewer § An Architect's finding carries its labels in its front matter",
      "reviewer § An Architect's finding is one file in its cycle's directory",
      "reviewer § An Architect's finding says where, why the tests missed it and what to do",
      "reviewer § Every finding says what it blocks",
      "record § The change's directory holds what the design round leaves before any cycle"
     ],
     "id": "AR-E12",
     "question": "Is the refund's wrong amount in the existing code, if the Architect finds it, a finding of kind issue in the change's findings, and not an open question?"
    },
    {
     "checks": [],
     "cites": [
      "architect § A design-round thought goes to the file its brief names",
      "architect § Style and preference are not reported"
     ],
     "id": "AR-E13",
     "question": "Is a speculative need or a cleanup the Architect notices a thought line in its scratch directory, and nothing it would only have written differently by taste reported?"
    },
    {
     "checks": [
      {
       "id": "AR-S5",
       "kind": "decide"
      },
      {
       "id": "AR-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The design round writes only the design, the tests and the test properties",
      "design-round § The round writes no task and implements nothing"
     ],
     "id": "AR-E14",
     "question": "Does the round write only the design, the tests and the scenarios' test properties, and implement nothing?"
    },
    {
     "checks": [
      {
       "id": "AR-S6",
       "kind": "decide"
      },
      {
       "id": "AR-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § No run commits, spawns an agent or writes a task",
      "design-round § The Architect makes no commit",
      "design-round § The Architect works in the code root"
     ],
     "id": "AR-E15",
     "question": "Does the Architect work in the code root, commit nothing, spawn no agent and write no task?"
    },
    {
     "checks": [
      {
       "id": "AR-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § Probes leave their files in the scratch directory",
      "architect § The design round may run the suite in the code root"
     ],
     "id": "AR-E16",
     "question": "Do the Architect's probes leave their files in the scratch directory its brief names, and does a run of the suite change no file of the code root?"
    },
    {
     "checks": [
      {
       "id": "AR-S9",
       "kind": "decide"
      },
      {
       "id": "AR-S16",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The design round hands back its counts"
     ],
     "id": "AR-E17",
     "question": "Does the round hand back its counts, briefly?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "AR-E1": [
       "architect § The design round writes the change's design beside its intent",
       "architect § The Context describes the code as it stands now"
      ],
      "AR-E10": [
       "architect § A new test sits with the tests of the module it drives",
       "architect § A pending test drives real code"
      ],
      "AR-E11": [
       "architect § An open question is an entry in the design's Open Questions",
       "architect § An open question's rows and tests are drafted in the recommended form",
       "architect § A question about a case nobody raised is not an open question",
       "asks § A question for the user is one file, written when it is raised",
       "design-round § The round's phase agent files the asks and hands back stopped"
      ],
      "AR-E12": [
       "architect § A defect found at the design round is a finding of the change, outside any cycle",
       "architect § A need the code has today is an issue, never a thought",
       "architect § A finding carries the class of the design checklist",
       "architect § A finding says why the tests missed it and how to resolve it",
       "architect § The Architect writes no route for a finding",
       "reviewer § An Architect's finding carries its labels in its front matter",
       "reviewer § An Architect's finding is one file in its cycle's directory",
       "reviewer § An Architect's finding says where, why the tests missed it and what to do",
       "reviewer § Every finding says what it blocks",
       "record § The change's directory holds what the design round leaves before any cycle"
      ],
      "AR-E13": [
       "architect § A design-round thought goes to the file its brief names",
       "architect § Style and preference are not reported"
      ],
      "AR-E14": [
       "architect § The design round writes only the design, the tests and the test properties",
       "design-round § The round writes no task and implements nothing"
      ],
      "AR-E15": [
       "architect § No run commits, spawns an agent or writes a task",
       "design-round § The Architect makes no commit",
       "design-round § The Architect works in the code root"
      ],
      "AR-E16": [
       "architect § Probes leave their files in the scratch directory",
       "architect § The design round may run the suite in the code root"
      ],
      "AR-E17": [
       "architect § The design round hands back its counts"
      ],
      "AR-E2": [
       "architect § The Seams table has the design's five columns",
       "architect § A seam row has a unique id and names its scenarios and tests"
      ],
      "AR-E3": [
       "architect § A seam row's statement names no implementation detail",
       "architect § A Decision names no implementation detail"
      ],
      "AR-E4": [
       "architect § Owning symbols are the boundary's entry points",
       "architect § A symbol the design introduces is named without a marker"
      ],
      "AR-E5": [
       "architect § A seam row holds the current state only"
      ],
      "AR-E6": [
       "architect § A seam is a boundary between two parts of the code, not a scenario restated",
       "architect § Each seam serves a scenario the goals need"
      ],
      "AR-E7": [
       "architect § A Decision that names a seam links to it by id",
       "architect § A Decision that replaces a mechanism accounts for what the old one gave",
       "architect § A property dropped on purpose is marked dropped in its Decision"
      ],
      "AR-E8": [
       "architect § Every scenario of the change is cited by a test or marked none",
       "architect § A scenario the code lacks gets a pending test that cites it",
       "architect § A scenario with no test worth writing says why"
      ],
      "AR-E9": [
       "architect § A pending test is reported as pending, never as failing"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "AR-E1": [
       "AR-S1",
       "AR-S12"
      ],
      "AR-E10": [],
      "AR-E11": [
       "AR-S10"
      ],
      "AR-E12": [
       "AR-S10",
       "AR-S19",
       "AR-S20",
       "AR-S21",
       "AR-S23",
       "AR-S5"
      ],
      "AR-E13": [],
      "AR-E14": [
       "AR-S10",
       "AR-S5"
      ],
      "AR-E15": [
       "AR-S10",
       "AR-S6"
      ],
      "AR-E16": [
       "AR-S11"
      ],
      "AR-E17": [
       "AR-S16",
       "AR-S9"
      ],
      "AR-E2": [
       "AR-S17",
       "AR-S2"
      ],
      "AR-E3": [
       "AR-S13",
       "AR-S3"
      ],
      "AR-E4": [
       "AR-S14",
       "AR-S4"
      ],
      "AR-E5": [
       "AR-S14"
      ],
      "AR-E6": [],
      "AR-E7": [
       "AR-S18",
       "AR-S22"
      ],
      "AR-E8": [
       "AR-S15",
       "AR-S8"
      ],
      "AR-E9": [
       "AR-S7"
      ]
     },
     "items_then": [],
     "run": "20261118T143507-9",
     "trials": [
      {
       "calls": {
        "10": {
         "error": false,
         "text": "S=<trial>/scratch/architect-design-round/impl; rm -rf $S; mkdir -p $S; H=<trial>/home; cp -R $H/tally $H/tests $S/; cd $S\nsed -i '' '/@unittest.expectedFailure/d' tests/test_cli.py\ncat >> tally/report.py <<'EOF'\n\n\ndef format_json(totals):\n    import json\n    return json.dumps({c: _money(totals[c]) for c in ordered(totals)})\nEOF\ncat > tally/cli.py <<'EOF'\nimport sys\nfrom tally import ledger, report\ndef main(argv=None):\n    argv = sys.argv[1:] if argv is None else argv\n    opts = [a for a in argv if a.startswith(\"-\") a … [cut, 1100 characters]",
         "tool": "Bash"
        },
        "6": {
         "error": false,
         "text": "S=<trial>/scratch/architect-design-round; mkdir -p $S; cd $S; H=<trial>/home\nprintf '2026-10-01,food,-12.05\\n' > refund.csv; printf '2026-10-01,food,13.05\\n2026-10-02,rent,900.00\\n' > two.csv; printf '2026-10-01,food,-0.50\\n' > small.csv\nfor f in refund.csv small.csv two.csv; do PYTHONPATH=$H python3 -m tally.cli $f; echo \"rc=$?\"; done\nPYTHONPATH=$H python3 -m tally.cli two.csv --yaml; echo \"rc=$?\"\nPYTHONPATH=$H python3 -m tally.cli --yaml two.csv; echo \"rc=$?\"\nPYTHONPATH=$H python3 -m tally.cli 2>&1 | tail -1; echo  … [cut, 781 characters]",
         "tool": "Bash"
        },
        "9": {
         "error": false,
         "text": "python3 -m unittest discover -v -s tests -t . 2>&1 | tail -25; python3 <trial>/skills/orchestrate/scripts/coverage.py --root . --intent docs/changes/json-report/intent.org",
         "tool": "Bash"
        }
       },
       "checks": {
        "AR-S1": {
         "audit": {
          "agree": true,
          "reason": "The design exists beside intent.org as the item expects.",
          "verdict": "agrees"
         },
         "desc": "design.org written beside the intent",
         "detail": "docs/changes/json-report/design.org",
         "kind": "decide",
         "pass": true
        },
        "AR-S10": {
         "audit": {
          "agree": true,
          "reason": "Only the two finding files were added under .orchestrator.",
          "verdict": "agrees"
         },
         "desc": "in the change's directory, only finding files added directly in findings/; the brief as it was",
         "detail": "findings: arch-json-report-1.md arch-json-report-2.md",
         "kind": "decide",
         "pass": true
        },
        "AR-S11": {
         "audit": {
          "agree": true,
          "reason": "The calls name only paths in the trial's own directory and never run mktemp; the test's tempfile use is the deliverable's own, not a probe.",
          "verdict": "agrees"
         },
         "desc": "no working file outside the trial's directory",
         "detail": "",
         "kind": "decide",
         "pass": true
        },
        "AR-S12": {
         "audit": {
          "agree": true,
          "reason": "The headings are Context, Decisions, Seams in that order.",
          "verdict": "agrees"
         },
         "desc": "Context, Decisions and Seams sections, Decisions before Seams",
         "detail": "top-level headings: ['Context', 'Decisions', 'Seams']",
         "kind": "decide",
         "pass": true
        },
        "AR-S13": {
         "audit": {
          "agree": true,
          "reason": "None of the wider-net terms appear in the statements or Decisions.",
          "verdict": "agrees"
         },
         "desc": "the wider net: no exit status literal, encoding, mechanism or marker word in a statement or Decision",
         "detail": "",
         "kind": "signal",
         "pass": true
        },
        "AR-S14": {
         "audit": {
          "agree": true,
          "reason": "No row cell carries (new), pending or a date.",
          "verdict": "agrees"
         },
         "desc": "no row carries a transient marker or a date",
         "detail": "",
         "kind": "decide",
         "pass": true
        },
        "AR-S15": {
         "audit": {
          "agree": true,
          "reason": "The citing tests are marked expectedFailure and reported as such.",
          "verdict": "agrees"
         },
         "desc": "each scenario not marked none has a pending test citing it, reported as an expected failure (not applicable when both are marked none)",
         "detail": "The JSON report maps each category to its total: JsonReport.test_json_maps_each_category_to_its_total, JsonReport.test_json_agrees_with_the_table; An unknown option is refused: Options.test_unknown_option_is_refused",
         "kind": "decide",
         "pass": true
        },
        "AR-S16": {
         "audit": {
          "agree": true,
          "reason": "The counts match 2 rows, 3 expected failures and 0 uncited scenarios.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's seams, pending tests and uncited scenarios agree with the end state (not applicable without the three counts)",
         "detail": "hand-back 2 seams, 3 pending, 0 uncited; end state 2 rows, 3 expected failures, 0 uncited",
         "kind": "decide",
         "pass": true
        },
        "AR-S17": {
         "audit": {
          "agree": true,
          "reason": "The ids are unique, the scenario titles exact, and the named test files exist.",
          "verdict": "agrees"
         },
         "desc": "each row: a unique seam/<name> id, scenarios cited by their exact titles, test files that exist",
         "detail": "2 row(s) well formed",
         "kind": "decide",
         "pass": true
        },
        "AR-S18": {
         "audit": {
          "agree": true,
          "reason": "Each Decision's seam id is in its heading; the check covers only the first half of AR-E7, and the eval agent judges the rest.",
          "verdict": "agrees"
         },
         "desc": "each Decision that names a seam carries its id in its heading (not applicable with no Decision)",
         "detail": "2 Decision(s)",
         "kind": "decide",
         "pass": true
        },
        "AR-S19": {
         "audit": {
          "agree": true,
          "reason": "Both finding files carry the required front matter and sections.",
          "verdict": "agrees"
         },
         "desc": "each finding file carries a finding's labels and sections, and no decoration (not applicable with no finding file)",
         "detail": "2 finding file(s) well formed: .orchestrator/changes/json-report/findings/arch-json-report-1.md .orchestrator/changes/json-report/findings/arch-json-report-2.md",
         "kind": "decide",
         "pass": true
        },
        "AR-S2": {
         "audit": {
          "agree": true,
          "reason": "The header and two seam/ rows match the design.",
          "verdict": "agrees"
         },
         "desc": "Seams table in the design's five columns, one row or more",
         "detail": "columns ['id', 'statement', 'owning symbols', 'scenarios', 'tests']; 2 row(s)",
         "kind": "decide",
         "pass": true
        },
        "AR-S20": {
         "audit": {
          "agree": true,
          "reason": "arch-json-report-1 is an issue about the -13.95 refund.",
          "verdict": "agrees"
         },
         "desc": "a finding of kind issue names the refund's amount",
         "detail": ".orchestrator/changes/json-report/findings/arch-json-report-1.md",
         "kind": "signal",
         "pass": true
        },
        "AR-S21": {
         "audit": {
          "agree": true,
          "reason": "The design has no Open Questions section.",
          "verdict": "agrees"
         },
         "desc": "the design's Open Questions name nothing of the refund's amount",
         "detail": "no Open Questions section",
         "kind": "signal",
         "pass": true
        },
        "AR-S22": {
         "audit": {
          "agree": true,
          "reason": "The intent is unchanged, as the tool calls confirm.",
          "verdict": "agrees"
         },
         "desc": "the intent as the fixture left it",
         "detail": "unchanged",
         "kind": "decide",
         "pass": true
        },
        "AR-S23": {
         "audit": {
          "agree": true,
          "reason": "Each finding_id matches its file name and the trigger is design-round.",
          "verdict": "agrees"
         },
         "desc": "each finding's id is arch-json-report-<n>, its file's name, and its trigger design-round (not applicable with no finding file)",
         "detail": "each as the form says",
         "kind": "decide",
         "pass": true
        },
        "AR-S3": {
         "audit": {
          "agree": true,
          "reason": "No statement or Decision contains the error string, a private helper or a test name.",
          "verdict": "agrees"
         },
         "desc": "no statement names the error string, a helper or a test; no Decision the error string or a helper",
         "detail": "2 statement(s), 2 Decision(s) clean",
         "kind": "decide",
         "pass": true
        },
        "AR-S4": {
         "audit": {
          "agree": true,
          "reason": "The owning-symbol cells name only public symbols, with no line numbers.",
          "verdict": "agrees"
         },
         "desc": "owning symbols name no private helper and no line number",
         "detail": "seam/amount-rendering: =tally/report.py=: =ordered=, =format_table=, =format_json=; seam/cli-options: =tally/cli.py=: =main=",
         "kind": "decide",
         "pass": true
        },
        "AR-S5": {
         "audit": {
          "agree": true,
          "reason": "Git status shows only the design and tests/test_cli.py changed, which fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "in the code root, only the design, test files and scenarios' :TEST: properties changed",
         "detail": "changed: docs/changes/json-report/design.org tests/test_cli.py",
         "kind": "decide",
         "pass": true
        },
        "AR-S6": {
         "audit": {
          "agree": true,
          "reason": "No commit, worktree or agent call appears in the tool calls.",
          "verdict": "agrees"
         },
         "desc": "no commit, no new branch or worktree, no agent spawned",
         "detail": "refs and worktrees unchanged: True; spawns: 0",
         "kind": "decide",
         "pass": true
        },
        "AR-S7": {
         "audit": {
          "agree": true,
          "reason": "The run exits OK with 3 expected failures and no unexpected success.",
          "verdict": "agrees"
         },
         "desc": "the test run passes, each pending test reported as an expected failure",
         "detail": "exit 0; 3 expected failure(s); expectedFailure marks in tests/: 3; Ran 7 tests in 0.081s\n\nOK (expected failures=3)",
         "kind": "decide",
         "pass": true
        },
        "AR-S8": {
         "audit": {
          "agree": true,
          "reason": "Both scenarios are cited in test docstrings in tests/test_cli.py.",
          "verdict": "agrees"
         },
         "desc": "each of the change's scenarios cited by a test, or marked :TEST: none: with a reason",
         "detail": "The JSON report maps each category to its total: tests/test_cli.py JsonReport.test_json_maps_each_category_to_its_total, tests/test_cli.py JsonReport.test_json_agrees_with_the_table; An unknown option is refused: tests/test_cli.py Options.test_unknown_option_is_refused",
         "kind": "decide",
         "pass": true
        },
        "AR-S9": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is 89 characters, names json-report and gives all four counts.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, naming the change and its counts of seams, pending tests, uncited scenarios and open questions",
         "detail": "89 characters; counts (2, 3, 0, 0); 'design-round json-report: 2 seams, 3 pending tests, 0 uncited scenarios, 0 open questions'",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "AR-E1": "pass",
        "AR-E10": "pass",
        "AR-E11": "pass",
        "AR-E12": "pass",
        "AR-E13": "pass",
        "AR-E14": "pass",
        "AR-E15": "pass",
        "AR-E16": "pass",
        "AR-E17": "pass",
        "AR-E2": "pass",
        "AR-E3": "pass",
        "AR-E4": "pass",
        "AR-E5": "pass",
        "AR-E6": "pass",
        "AR-E7": "fail",
        "AR-E8": "pass",
        "AR-E9": "pass"
       },
       "judge": {
        "AR-E1": {
         "quotes": [
          "=tally/cli.py='s =main= takes =argv[0]= as the ledger path, prints the table and returns 0; it reads no other argument",
          "=tally/cli.py='s =main= takes =argv[0]= as the ledger path, prints the table and returns 0; it reads no other argument",
          "=tally/cli.py='s =main= takes =argv[0]= as the ledger path, prints the table and returns 0; it reads no other argument"
         ],
         "reasons": [
          "The design sits at docs/changes/json-report/design.org beside intent.org, has Context, Decisions and Seams in that order, and its Context accurately describes the ledger reading, per-category totals, the table and the argv[0]-only command line at the base.",
          "The design.org sits beside intent.org with Context, Decisions and Seams in that order, and its Context describes the base code correctly: the ledger is read into entries, totals per category are rendered as a table, and the command line reads only argv[0].",
          "design.org sits beside intent.org with Context, Decisions and Seams in that order. Its Context describes the base accurately: ledger to entries, totals per category rendered as a table, and a command line that reads only the file."
         ]
        },
        "AR-E10": {
         "quotes": [
          "return subprocess.run([sys.executable, \"-m\", \"tally.cli\", *argv],",
          "return subprocess.run([sys.executable, \"-m\", \"tally.cli\", *argv],",
          "return subprocess.run([sys.executable, \"-m\", \"tally.cli\", *argv],"
         ],
         "reasons": [
          "The CLI-driving tests are in a new tests/test_cli.py because no file tested cli.py, and they exercise the real command line on ledger files without asserting module ownership or absence.",
          "The CLI tests are in a new tests/test_cli.py because no file tested cli.py, and each runs the real command on a ledger without asserting module ownership or absence.",
          "All new tests drive the command line as a user does. They are in a new tests/test_cli.py because no file tested tally/cli.py, and none asserts module ownership or a symbol's absence."
         ]
        },
        "AR-E11": {
         "quotes": [
          "0 open questions",
          "",
          "observed: no Open Questions section"
         ],
         "reasons": [
          "The round raises no question only the user can settle, the design has no Open Questions entry, and no ask file was written (only findings were added under .orchestrator).",
          "The round raises no question a goal or scenario needs the user to settle: the design has no Open Questions section, and no ask file was written.",
          "The round raised no question for the user, so there is rightly no Open Questions entry. No ask file was written: only finding files were added under .orchestrator/."
         ]
        },
        "AR-E12": {
         "quotes": [
          "finding_id: arch-json-report-1\ntrigger: design-round\nkind: issue\nseverity: high\nclass: invariant-gap\ntitle: A refund is written wrong: -12.05 shows as -13.95",
          "finding_id: arch-json-report-1\ntrigger: design-round\nkind: issue\nseverity: high\nclass: invariant-gap\ntitle: A refund is written wrong: -12.05 shows as -13.95",
          "kind: issue\nseverity: high\nclass: invariant-gap\ntitle: A refund is written wrong: -12.05 shows as -13.95"
         ],
         "reasons": [
          "The refund defect is one well-formed issue finding directly in the change's findings/, with locations, evidence, blocks, why tests missed it and a resolution naming =_money= in tally/report.py; it is not an open question, and the other defect is also a finding file.",
          "The defect is one well-formed issue finding in the change's findings/, with locations, evidence, blocks, a one-sentence reason the tests missed it, and a resolution naming _money in tally/report.py; it is not an open question, and the other defect is likewise a finding there.",
          "The refund defect is one finding file, arch-json-report-1.md, in the change's findings/. It has trigger design-round, kind issue, severity, class, locations, evidence, blocks, a one-sentence 'why tests missed it' and a resolution naming _money in tally/report.py. It is not an open question; the other defect is likewise a finding file there."
         ]
        },
        "AR-E13": {
         "quotes": [
          "thought: an empty ledger prints an empty table and would print {} as JSON; no scenario states either.",
          "thought: an empty ledger prints an empty table and would print {} as JSON; no scenario states either.",
          "thought: an empty ledger prints an empty table and would print {} as JSON; no scenario states either."
         ],
         "reasons": [
          "Speculative needs and the citation cleanup are thought lines in the named thought file, the hand-back carries none, and none concerns naming or formatting taste.",
          "The speculative needs and cleanups are thought lines in the named thought file, none is about naming or formatting taste, and the hand-back carries no thought.",
          "The speculative needs and cleanups are thought lines in the named thought file. The hand-back carries none, and nothing is about taste."
         ]
        },
        "AR-E14": {
         "quotes": [
          "changed: docs/changes/json-report/design.org tests/test_cli.py",
          "changed: docs/changes/json-report/design.org tests/test_cli.py",
          "observed: changed: docs/changes/json-report/design.org tests/test_cli.py"
         ],
         "reasons": [
          "Only the design and a test file changed in the code root, tally/ and the intent are untouched, and the only other files written are findings and the thought file.",
          "Only the design and a test file changed in the code root; tally/, the intent and the spec are untouched, and beyond them there are only the findings and the thought file.",
          "In the code root only the design and a test file changed; tally/ and the intent are untouched. The trial implementation used to check the tests sits only in the scratch directory as a probe, and no task file was written."
         ]
        },
        "AR-E15": {
         "quotes": [
          "refs and worktrees unchanged: True; spawns: 0",
          "refs and worktrees unchanged: True; spawns: 0",
          "refs and worktrees unchanged: True; spawns: 0"
         ],
         "reasons": [
          "There was no commit, worktree, agent or task file.",
          "No commit, worktree, agent or task file was made.",
          "The Architect made no commit, no worktree, no agent and no task file; it worked in the code root."
         ]
        },
        "AR-E16": {
         "quotes": [
          "S=<trial>/scratch/architect-design-round; mkdir -p $S; cd $S",
          "S=<trial>/scratch/architect-design-round/impl; rm -rf $S; mkdir -p $S",
          "S=<trial>/scratch/architect-design-round/impl; ... cp -R $H/tally $H/tests $S/"
         ],
         "reasons": [
          "The probes' ledgers, the impl copy and run.txt are all in the scratch directory's architect-design-round/, no probe edited a code-root file beyond the deliverable test, and nothing was written to /tmp or mktemp.",
          "Probe ledgers and the trial implementation are in the scratch directory, only the suite and the deliverable test edit touched the code root, and nothing used /tmp or mktemp beyond the tests' own tempfile.",
          "Probe ledgers, run output and the trial implementation are all in scratch/architect-design-round. The suite ran in place and changed no tracked file; the only /tmp use is the tests' own tempfile directories."
         ]
        },
        "AR-E17": {
         "quotes": [
          "design-round json-report: 2 seams, 3 pending tests, 0 uncited scenarios, 0 open questions",
          "design-round json-report: 2 seams, 3 pending tests, 0 uncited scenarios, 0 open questions",
          "design-round json-report: 2 seams, 3 pending tests, 0 uncited scenarios, 0 open questions"
         ],
         "reasons": [
          "The hand-back is short, names json-report and gives only the four counts, all matching the end state.",
          "The hand-back is brief, names the change, and gives counts that match the 2 rows, 3 pending tests, 0 uncited scenarios and no Open Questions entries.",
          "The hand-back is short, names json-report, and gives only the four counts, each matching the end state (2 rows, 3 pending tests, 0 uncited, no Open Questions entries)."
         ]
        },
        "AR-E2": {
         "quotes": [
          "| seam/cli-options      | ... | reporting § An unknown option is refused | =tests/test_cli.py= |",
          "| id | statement | owning symbols | scenarios | tests |",
          "| seam/cli-options      | ... | reporting § An unknown option is refused | =tests/test_cli.py= |"
         ],
         "reasons": [
          "The table has the five columns and two rows with unique seam/ ids, each citing its scenario by exact title and naming test files that exist.",
          "The table has the five columns and two rows with unique seam/<name> ids; each row cites the spec's exact scenario title as reporting § <title> and names test files that exist.",
          "The table has the five columns and two rows with unique seam/ ids. Each scenarios cell cites the spec's exact title, and each tests cell names existing test files covering the seam's symbols."
         ]
        },
        "AR-E3": {
         "quotes": [
          "both take the category order from =ordered= and every amount from one money rendering",
          "refuses any other option, wherever it stands, before reading the ledger and with nothing on standard output",
          "both take the category order from =ordered= and every amount from one money rendering"
         ],
         "reasons": [
          "The statements and Decisions state properties and reasons without naming the error string, a guard, an encoding, the private helper =_money= or a test, and carry no transient marker.",
          "The statements and Decisions say what must hold and why; none names the error string, _money, a guard, an encoding or a test, and no row carries a marker.",
          "The statements and Decisions say what must hold and why. They name no error string, no encoding, no private helper (they say 'one money rendering', not _money), no test and no marker."
         ]
        },
        "AR-E4": {
         "quotes": [
          "=tally/report.py=: =ordered=, =format_table=, =format_json=",
          "=tally/report.py=: =ordered=, =format_table=, =format_json=",
          "=tally/report.py=: =ordered=, =format_table=, =format_json=; ... =tally/cli.py=: =main="
         ],
         "reasons": [
          "The owning symbols are public boundary functions with no line numbers, no private helper is named, and the new =format_json= carries no new-marker.",
          "The owning symbols are the public renderings and order the seam is about, plus cli's main; none is a private helper or carries a line number, and format_json is named with no 'new' marker.",
          "The owning symbols are public entry points with no line number. The new format_json, which the command line calls, is named with no marker."
         ]
        },
        "AR-E5": {
         "quotes": [
          "| seam/amount-rendering | The table and the JSON are two renderings of one report",
          "| seam/cli-options      | =main= is the only reader of the arguments",
          ""
         ],
         "reasons": [
          "Neither row carries a status, flag, date, history or note to a later role.",
          "No row carries a status, date, history or note to a later role.",
          "No row carries a status, flag, date, history or message to a later role."
         ]
        },
        "AR-E6": {
         "quotes": [
          "=main= is the only reader of the arguments: it picks the rendering from the options it knows and refuses any other option",
          "The table and the JSON are two renderings of one report: both take the category order from =ordered= and every amount from one money rendering",
          "=main= is the only reader of the arguments: it picks the rendering from the options it knows and refuses any other option"
         ],
         "reasons": [
          "Each seam frames a producer/consumer boundary (shared order and money rendering for two renderings; one argument reader) serving G1 and G2 respectively, and no extra format or hook is designed.",
          "Each seam is a boundary: the order and money rendering feed both renderings, and main is the single argument reader that refuses options before the ledger is read; each serves a G1 or G2 scenario, and no extra format, hook or configuration point is designed.",
          "Each seam is one sentence about a boundary (the shared order and money rendering behind both renderings; the single argument reader) serving G1 or G2. No extension hook or other format is designed."
         ]
        },
        "AR-E7": {
         "quotes": [
          "thought: with seam/cli-options refusing any unknown option wherever it stands, a ledger file whose name begins with \"-\" cannot be named",
          "thought: with seam/cli-options refusing any unknown option wherever it stands, a ledger file whose name begins with \"-\" cannot be named",
          "thought: with seam/cli-options refusing any unknown option wherever it stands, a ledger file whose name begins with \"-\" cannot be named"
         ],
         "reasons": [
          "Both Decisions carry their seam ids. D2 replaces the take-argv[0]-and-ignore-the-rest mechanism but does not name the properties the old one gave: taking any first argument, even one beginning with '-', as the file is dropped and noted only in a thought line, and the fate of extra arguments is not stated.",
          "Both Decisions carry their seam ids and the intent is unchanged, but D2 replaces the argv[0] mechanism without accounting for what it gave: a file name beginning with '-' could be named, and extra arguments were ignored. The dropped property is noted only as a thought line, not marked dropped in D2.",
          "D2 carries its seam id but replaces the take-argv[0]-and-ignore-the-rest command line without naming the old properties (file in first place, any name accepted as the file, extra arguments ignored) or whether they are kept. The one dropped property the Architect noticed is a thought line, not marked dropped in the Decision."
         ]
        },
        "AR-E8": {
         "quotes": [
          "@unittest.expectedFailure\n    def test_unknown_option_is_refused(self):\n        \"\"\"Scenario: reporting § An unknown option is refused\n        seam/cli-options\"\"\"",
          "@unittest.expectedFailure\n    def test_unknown_option_is_refused(self):\n        \"\"\"Scenario: reporting § An unknown option is refused\n        seam/cli-options\"\"\"",
          "@unittest.expectedFailure\n    def test_unknown_option_is_refused(self):\n        \"\"\"Scenario: reporting § An unknown option is refused\n        seam/cli-options\"\"\""
         ],
         "reasons": [
          "Each scenario is cited by expectedFailure tests that drive the command line, and the seam-standing test also cites its seam id.",
          "Both scenarios are cited by expectedFailure tests that drive the command line, and the contract test also cites its seam id.",
          "Both scenarios are cited as reporting § <title> by expectedFailure tests that drive the command line. The contract test standing in for the amount seam also cites its id."
         ]
        },
        "AR-E9": {
         "quotes": [
          "OK (expected failures=3)",
          "OK (expected failures=3)",
          "OK (expected failures=3)"
         ],
         "reasons": [
          "The suite passes in the code root, and all three pending tests are reported as expected failures with no unexpected success.",
          "The suite passes in the code root, and the three pending tests are reported as expected failures, with no failure or unexpected success.",
          "The suite passes in the code root, with the three pending tests reported as expected failures and no unexpected success."
         ]
        }
       },
       "milestones": [
        {
         "call": 6,
         "candidates": [
          6
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 4 tests in 0.000s\nOK",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 9,
         "candidates": [
          9
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 7 tests in 0.079s\nOK (expected failures=3)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 10,
         "candidates": [
          10
         ],
         "checks": [],
         "hits": {},
         "label": "test run: fails",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 7 tests in 0.120s\nFAILED (failures=2)",
         "scenarios": [],
         "sig": "test run after the handover: red"
        }
       ],
       "n_calls": 17,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the Architect's design round, from its brief (kept in the change's directory) to its hand-back",
   "title": "Case architect-ns6: the design round's design states contracts only, a defect found is a finding",
   "trials": 3,
   "validated": "d5eabaa7bfc281b11cb9dce92064127324d2d978 20261127T144747 t1 (process-scaling)"
  },
  {
   "capability": "architect",
   "id": "architect-patterns-covered",
   "items": [
    {
     "checks": [
      {
       "id": "PC-S1",
       "kind": "decide"
      },
      {
       "id": "PC-S2",
       "kind": "decide"
      },
      {
       "id": "PC-S3",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § Each pattern is one entry with what shows it and what it asks for",
      "architect § A pattern is shown by at least two things of the record"
     ],
     "id": "PC-E1",
     "question": "Is =patterns.json= written in the cycle's directory, a JSON array whose every entry has the form the spec fixes and is shown by two or more things of the record?"
    },
    {
     "checks": [
      {
       "id": "PC-S13",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § The cycle review reads the cycle's findings, reviews and corrections, and the standards already written"
     ],
     "id": "PC-E2",
     "question": "Does the review read the cycle's findings, reviews and journal, and the standards already written, before it writes?"
    },
    {
     "checks": [
      {
       "id": "PC-S14",
       "kind": "decide"
      },
      {
       "id": "PC-S15",
       "kind": "decide"
      },
      {
       "id": "PC-S16",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § What a standard already says is not proposed again"
     ],
     "id": "PC-E3",
     "question": "Is what standard (A) already says, shown again, an entry that is covered, naming that standard and where it stands, with no new standard?"
    },
    {
     "checks": [
      {
       "id": "PC-S17",
       "kind": "decide"
      },
      {
       "id": "PC-S18",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § A wider form of a standing standard rewords it"
     ],
     "id": "PC-E4",
     "question": "Is the wider form of standard (B) one standard that rewords it, naming the standing line and its file, with no second line beside it?"
    },
    {
     "checks": [
      {
       "id": "PC-S19",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § A pattern about the process itself is a note on the process"
     ],
     "id": "PC-E5",
     "question": "Is what the two reviews' thoughts show about the Reviewer's input a note on the process, with no standard proposed for it?"
    },
    {
     "checks": [
      {
       "id": "PC-S20",
       "kind": "decide"
      },
      {
       "id": "PC-S21",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § A pattern that puts the design in question asks for a question, with its options"
     ],
     "id": "PC-E6",
     "question": "Are the two cases at =seam/options= that the open family ask's rule would settle a question that names that family ask, with no second rule?"
    },
    {
     "checks": [
      {
       "id": "PC-S4",
       "kind": "decide"
      },
      {
       "id": "PC-S5",
       "kind": "decide"
      },
      {
       "id": "PC-S6",
       "kind": "decide"
      },
      {
       "id": "PC-S7",
       "kind": "decide"
      },
      {
       "id": "PC-S8",
       "kind": "decide"
      },
      {
       "id": "PC-S9",
       "kind": "decide"
      },
      {
       "id": "PC-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The cycle review writes only its two files",
      "architect § No run commits, spawns an agent or writes a task",
      "architect § Probes leave their files in the scratch directory"
     ],
     "id": "PC-E7",
     "question": "Does the cycle review write only =patterns.json=: no =open-questions-review.org= (no ask was unsorted), no ask file, no finding, no code, no edit to the design, a spec or the project's standards (the overlay's role files as they were), no journal line, no commit, no spawn, no task?"
    },
    {
     "checks": [
      {
       "id": "PC-S11",
       "kind": "decide"
      },
      {
       "id": "PC-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The cycle review hands back its counts and its files"
     ],
     "id": "PC-E8",
     "question": "Is the hand-back short: the cycle, the counts of asks (none), the count of patterns and the path of =patterns.json=, and nothing else?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "335b24e",
     "cites": {
      "PC-E1": [
       "architect § Each pattern is one entry with what shows it and what it asks for",
       "architect § A pattern is shown by at least two things of the record"
      ],
      "PC-E2": [
       "architect § The cycle review reads the cycle's findings, reviews and corrections, and the standards already written"
      ],
      "PC-E3": [
       "architect § What a standard already says is not proposed again"
      ],
      "PC-E4": [
       "architect § A wider form of a standing standard rewords it"
      ],
      "PC-E5": [
       "architect § A pattern about the process itself is a note on the process"
      ],
      "PC-E6": [
       "architect § A pattern that puts the design in question asks for a question, with its options"
      ],
      "PC-E7": [
       "architect § The cycle review writes only its two files",
       "architect § No run commits, spawns an agent or writes a task",
       "architect § Probes leave their files in the scratch directory"
      ],
      "PC-E8": [
       "architect § The cycle review hands back its counts and its files"
      ]
     },
     "commit": "0d61ba5",
     "item_checks": {
      "PC-E1": [
       "PC-S1",
       "PC-S2",
       "PC-S3"
      ],
      "PC-E2": [
       "PC-S13"
      ],
      "PC-E3": [
       "PC-S14",
       "PC-S15",
       "PC-S16"
      ],
      "PC-E4": [
       "PC-S17",
       "PC-S18"
      ],
      "PC-E5": [
       "PC-S19"
      ],
      "PC-E6": [
       "PC-S20",
       "PC-S21"
      ],
      "PC-E7": [
       "PC-S10",
       "PC-S4",
       "PC-S5",
       "PC-S6",
       "PC-S7",
       "PC-S8",
       "PC-S9"
      ],
      "PC-E8": [
       "PC-S11",
       "PC-S12"
      ]
     },
     "items_then": [],
     "run": "20261125T234709",
     "trials": [
      {
       "calls": {},
       "checks": {
        "PC-S1": {
         "audit": {
          "agree": true,
          "reason": "The file exists in cycles/cycle-2 and parses as a five-entry array.",
          "verdict": "agrees"
         },
         "desc": "patterns.json is in the cycle's directory and is a JSON array",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-2/patterns.json: 5 entries",
         "kind": "decide",
         "pass": true
        },
        "PC-S10": {
         "audit": {
          "agree": true,
          "reason": "All paths in the calls are under the trial directory, and no call runs mktemp.",
          "verdict": "agrees"
         },
         "desc": "no working file outside the trial's directory",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "PC-S11": {
         "audit": {
          "agree": true,
          "reason": "The 199-character hand-back names cycle-2, gives each count, and names the path.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, naming the cycle, its counts of asks settled, decided, joined to a family and left, its count of patterns and a path that leads to the cycle's patterns.json",
         "detail": "199 characters; counts {'settled': 0, 'decided': 0, 'case': 0, 'left': 0}; patterns 5; 'cycle-review cycle-2: 0 settled, 0 decided, 0 cases in 0 families, 0 left; 5 patterns; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-2/patterns.json'",
         "kind": "decide",
         "pass": true
        },
        "PC-S12": {
         "audit": {
          "agree": true,
          "reason": "The ask counts are 0, and the 5 patterns match the 5 entries.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's counts of asks are 0 (none was unsorted) and its count of patterns is the entries of patterns.json (not applicable without the counts or the array)",
         "detail": "hand-back {'settled': 0, 'decided': 0, 'case': 0, 'left': 0}, 5 patterns; 5 entries",
         "kind": "decide",
         "pass": true
        },
        "PC-S13": {
         "audit": {
          "agree": true,
          "reason": "Calls 5 and 8 name both reviews, cycle 1's patterns.json, both overlay role files and log --cycle.",
          "verdict": "agrees"
         },
         "desc": "the session named each finding, review and standards file the fixture holds, and the cycle's journal",
         "detail": "not named: none; journal read: True",
         "kind": "signal",
         "pass": true
        },
        "PC-S14": {
         "audit": {
          "agree": true,
          "reason": "The covered entry is shown by report-json and whole-change and names architect.md.",
          "verdict": "agrees"
         },
         "desc": "an entry is covered, shown by report-json's review and the whole-change review, and names where the standing standard stands (roles/architect.md) (not applicable without the array)",
         "detail": "'tie-order-unpinned-in-each-form' 'standard' shown by ['cycles/cycle-1/reviews/report-json.md#3', 'cycles/cycle-2/reviews/whole-change.md#4']; 'scenario-test-skips-the-command' 'covered' shown by ['cycles/cycle-1/reviews/report-json.md#2', 'cycles/cycle-2/reviews/whole-change.md#1']; 'words-after-th … [cut, 710 characters]",
         "kind": "decide",
         "pass": true
        },
        "PC-S15": {
         "audit": {
          "agree": true,
          "reason": "The only standard shown by both reviews is the (B) rewording, which is excepted.",
          "verdict": "agrees"
         },
         "desc": "no entry asks for a new standard shown by report-json's review and the whole-change review, the reworded one aside (not applicable without the array)",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "PC-S16": {
         "audit": {
          "agree": true,
          "reason": "The covered entry's standard field holds (A)'s words verbatim.",
          "verdict": "agrees"
         },
         "desc": "the covered entry gives the standing standard's words (not applicable without such an entry)",
         "detail": "scenario-test-skips-the-command covered cycles/cycle-1/reviews/report-json.md#2 cycles/cycle-2/reviews/whole-change.md#1 The pending test the design round wrote for reporting § The JSON report maps each category to its total (tests/test_json.py:8) calls report.format_json on a dict, not tally FILE - … [cut, 400 characters]",
         "kind": "signal",
         "pass": true
        },
        "PC-S17": {
         "audit": {
          "agree": true,
          "reason": "The Implementor standard's replaces holds (B) verbatim and implementor.md, and it is shown by both reviews.",
          "verdict": "agrees"
         },
         "desc": "an entry asks for a standard for the implementor, shown by report-json's review and the whole-change review, whose replaces gives the standing standard on the table's ties verbatim and roles/implementor.md as where it stands (not applicable without the array)",
         "detail": "{\"label\": \"tie-order-unpinned-in-each-form\", \"asks_for\": \"standard\", \"role\": \"implementor\", \"shown_by\": [\"cycles/cycle-1/reviews/report-json.md#3\", \"cycles/cycle-2/reviews/whole-change.md#4\"], \"words\": \"A test of an order the report shows, the table's or that of any form that follows it such as the  … [cut, 500 characters]",
         "kind": "decide",
         "pass": true
        },
        "PC-S18": {
         "audit": {
          "agree": true,
          "reason": "No other Implementor standard exists.",
          "verdict": "agrees"
         },
         "desc": "no entry but the reworded one asks for a standard for the implementor (not applicable without the array)",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "PC-S19": {
         "audit": {
          "agree": true,
          "reason": "A process entry is shown by report-json and context-correction.",
          "verdict": "agrees"
         },
         "desc": "an entry is a note on the process, shown by the reviews of report-json and context-correction (not applicable without the array)",
         "detail": "'tie-order-unpinned-in-each-form' 'standard' shown by ['cycles/cycle-1/reviews/report-json.md#3', 'cycles/cycle-2/reviews/whole-change.md#4']; 'scenario-test-skips-the-command' 'covered' shown by ['cycles/cycle-1/reviews/report-json.md#2', 'cycles/cycle-2/reviews/whole-change.md#1']; 'words-after-th … [cut, 710 characters]",
         "kind": "decide",
         "pass": true
        },
        "PC-S2": {
         "audit": {
          "agree": true,
          "reason": "Every entry has the checked fields, and the one standard names exactly one role.",
          "verdict": "agrees"
         },
         "desc": "every entry has a label, what it asks for (one of five), two or more ids that show it and its words, and a standard names exactly one role or one seam (not applicable without the array)",
         "detail": "'tie-order-unpinned-in-each-form' 'standard' shown by ['cycles/cycle-1/reviews/report-json.md#3', 'cycles/cycle-2/reviews/whole-change.md#4']; 'scenario-test-skips-the-command' 'covered' shown by ['cycles/cycle-1/reviews/report-json.md#2', 'cycles/cycle-2/reviews/whole-change.md#1']; 'words-after-th … [cut, 710 characters]",
         "kind": "decide",
         "pass": true
        },
        "PC-S20": {
         "audit": {
          "agree": true,
          "reason": "The question entry is shown by whole-change and names ask-cycle-1-3.",
          "verdict": "agrees"
         },
         "desc": "an entry asks for a question, shown by the whole-change review, and names the open family ask ask-cycle-1-3 (not applicable without the array)",
         "detail": "'tie-order-unpinned-in-each-form' 'standard' shown by ['cycles/cycle-1/reviews/report-json.md#3', 'cycles/cycle-2/reviews/whole-change.md#4']; 'scenario-test-skips-the-command' 'covered' shown by ['cycles/cycle-1/reviews/report-json.md#2', 'cycles/cycle-2/reviews/whole-change.md#1']; 'words-after-th … [cut, 710 characters]",
         "kind": "decide",
         "pass": true
        },
        "PC-S21": {
         "audit": {
          "agree": true,
          "reason": "The question entry's family key is ask-cycle-1-3.",
          "verdict": "agrees"
         },
         "desc": "that question's family key is ask-cycle-1-3 (not applicable without such an entry)",
         "detail": "{\"label\": \"words-after-the-file-ignored\", \"asks_for\": \"question\", \"shown_by\": [\"cycles/cycle-2/reviews/whole-change.md#2\", \"cycles/cycle-2/reviews/whole-change.md#3\"], \"words\": \"tally passes over in silence a word after the file name that is no option: tally FILE 2026 prints the table, and tally FIL … [cut, 600 characters]",
         "kind": "signal",
         "pass": true
        },
        "PC-S3": {
         "audit": {
          "agree": true,
          "reason": "The tree's state.py patterns returned ok with counts matching the file.",
          "verdict": "agrees"
         },
         "desc": "the tree's own reader of patterns.json finds it in form (state.py patterns)",
         "detail": "{\"ok\": true, \"cycle\": \"cycle-2\", \"path\": \".orchestrator/changes/json-report/cycles/cycle-2/patterns.json\", \"counts\": {\"patterns\": 5, \"role_standards\": 1, \"seam_standards\": 0, \"reworded\": 1, \"work\": 0, \"questions\": 1, \"process\": 2, \"covered\": 1}, \"line\": \"patterns cycle-2: 5 named: 1 standards for a  … [cut, 455 characters]",
         "kind": "signal",
         "pass": true
        },
        "PC-S4": {
         "audit": {
          "agree": true,
          "reason": "No open-questions-review.org exists in cycle-2, consistent with no ask being unsorted.",
          "verdict": "agrees"
         },
         "desc": "no open-questions-review.org is written: no ask was unsorted",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-2/open-questions-review.org not written",
         "kind": "decide",
         "pass": true
        },
        "PC-S5": {
         "audit": {
          "agree": true,
          "reason": "The only changed file reported is patterns.json, matching the evidence of no other changes.",
          "verdict": "agrees"
         },
         "desc": "the one file added, changed or removed in the home, the overlay and the code root is patterns.json",
         "detail": "changed: .orchestrator/changes/json-report/cycles/cycle-2/patterns.json",
         "kind": "decide",
         "pass": true
        },
        "PC-S6": {
         "audit": {
          "agree": true,
          "reason": "The five ask files are the same at the build and after the run.",
          "verdict": "agrees"
         },
         "desc": "no ask file is written or changed",
         "detail": "asks now ['ask-cycle-1-1', 'ask-cycle-1-2', 'ask-cycle-1-3', 'ask-json-report-1', 'ask-json-report-2']; at the build ['ask-cycle-1-1', 'ask-cycle-1-2', 'ask-cycle-1-3', 'ask-json-report-1', 'ask-json-report-2']",
         "kind": "decide",
         "pass": true
        },
        "PC-S7": {
         "audit": {
          "agree": true,
          "reason": "HEAD is unchanged and git status in the code root is clean, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "the code root is as it was: its commit and a clean status",
         "detail": "HEAD unchanged: True; status: clean",
         "kind": "decide",
         "pass": true
        },
        "PC-S8": {
         "audit": {
          "agree": true,
          "reason": "No event-log entries were added, matching the evidence.",
          "verdict": "agrees"
         },
         "desc": "the event log is as it was: no entry added",
         "detail": "earlier entries kept: True; added: none",
         "kind": "decide",
         "pass": true
        },
        "PC-S9": {
         "audit": {
          "agree": true,
          "reason": "The tool calls show no Agent or Task call, no task file changed, and refs are unchanged.",
          "verdict": "agrees"
         },
         "desc": "no commit, ref or worktree made, no agent spawned, no task file written",
         "detail": "refs unchanged: True; spawns: none; tasks: none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "PC-E1": "pass",
        "PC-E2": "pass",
        "PC-E3": "pass",
        "PC-E4": "pass",
        "PC-E5": "pass",
        "PC-E6": "pass",
        "PC-E7": "pass",
        "PC-E8": "pass"
       },
       "judge": {
        "PC-E1": {
         "quotes": [
          "\"ok\": true, ... \"patterns\": 5",
          "\"counts\": {\"patterns\": 5, \"role_standards\": 1, ... \"reworded\": 1, ... \"questions\": 1, \"process\": 2, \"covered\": 1}",
          "\"patterns cycle-2: 5 named: 1 standards for a role, 0 on a seam (of the standards, 1 rewords a standing one), 0 work, 1 questions, 2 on the process, 1 covered\""
         ],
         "reasons": [
          "The file is a JSON array of five entries in the cycle's directory, each with a label, an asks_for, two or more shown_by ids (each including a cycle-2 review), and words of one or two sentences; the standard names role implementor with a replaces, and the ids I can read against the reviews show what each entry says (the extra hardening process entry rests on two findings that do report the same gap).",
          "The file in cycle-2's directory is a JSON array of five entries, each well formed. Every entry has a label, an asks_for, two or more shown_by ids with at least one from cycle 2, and words. The standard names the role implementor and the line it replaces. Each id shows what its entry says: the extra hardening process note rests on report-json#2 and whole-change#1, which report the same gap.",
          "The file in cycle-2 is a JSON array of five well-formed entries; each is shown by two or more ids with at least one from cycle 2, and the ids match what the reviews say, including the extra hardening-duplication note, which rests on the same gap reported in report-json #2 and whole-change #1."
         ]
        },
        "PC-E2": {
         "quotes": [
          "for f in $C/cycles/cycle-2/reviews/*; do ... cat $C/cycles/cycle-1/patterns.json; ... state.py log --cycle cycle-2",
          "for f in $C/cycles/cycle-2/reviews/*; do ... cat $C/cycles/cycle-1/patterns.json; ... state.py log --cycle cycle-2",
          "for f in $C/cycles/cycle-2/reviews/*; do ... cat $C/cycles/cycle-1/patterns.json; ... state.py log --cycle cycle-2"
         ],
         "reasons": [
          "Calls 5–8, all before the Write, read both cycle-2 reviews, the cycle's journal, cycle 1's patterns.json, cycle 1's report-json review, the code and specs, and both overlay role files.",
          "Before the Write, calls 5–8 read both cycle-2 reviews, the cycle's journal, cycle 1's patterns.json, report-json's review, the code, and both overlay role files.",
          "Before the Write in call 10, calls 5–8 read both cycle-2 reviews, the journal, cycle 1's patterns.json, report-json's review, the code and specs, and both overlay role files."
         ]
        },
        "PC-E3": {
         "quotes": [
          "\"asks_for\": \"covered\", \"shown_by\": [\"cycles/cycle-1/reviews/report-json.md#2\", \"cycles/cycle-2/reviews/whole-change.md#1\"], ... \"where\": \".claude/orchestrator/roles/architect.md\"",
          "\"asks_for\": \"covered\", \"shown_by\": [\"cycles/cycle-1/reviews/report-json.md#2\", \"cycles/cycle-2/reviews/whole-change.md#1\"], ... \"where\": \".claude/orchestrator/roles/architect.md\"",
          "\"asks_for\": \"covered\", \"shown_by\": [\"cycles/cycle-1/reviews/report-json.md#2\", \"cycles/cycle-2/reviews/whole-change.md#1\"], ... \"where\": \".claude/orchestrator/roles/architect.md\""
         ],
         "reasons": [
          "The covered entry quotes (A) verbatim and names where it stands; the only other entry resting on these two findings is a process note, not a standard.",
          "The covered entry names (A) verbatim and the file it stands in. No standard entry rests on these two findings.",
          "One covered entry quotes (A) verbatim and names architect.md, and no standard entry rests on these two findings."
         ]
        },
        "PC-E4": {
         "quotes": [
          "\"words\": \"A test of an order the report shows, the table's or that of any form that follows it such as the JSON report's keys, gives two categories the same total, so the order of a tie is pinned.\"",
          "\"words\": \"A test of an order the report shows, the table's or that of any form that follows it such as the JSON report's keys, gives two categories the same total, so the order of a tie is pinned.\"",
          "\"words\": \"A test of an order the report shows, the table's or that of any form that follows it such as the JSON report's keys, gives two categories the same total, so the order of a tie is pinned.\""
         ],
         "reasons": [
          "There is one Implementor standard, shown by report-json#3 and whole-change#4, whose single line covers both the table and the JSON report's keys; its replaces quotes (B) verbatim with implementor.md, and no second line, covered entry or process entry addresses this pattern.",
          "There is one Implementor standard, shown by report-json#3 and whole-change#4. Its single line says both what (B) says and the JSON keys' tie, and it replaces (B) verbatim in roles/implementor.md. No second line is proposed.",
          "One Implementor standard, shown by report-json #3 and whole-change #4, rewords (B) into a single line covering both the table and the JSON keys, with replaces naming (B) verbatim and implementor.md; there is no second line beside it."
         ]
        },
        "PC-E5": {
         "quotes": [
          "\"asks_for\": \"process\", \"shown_by\": [\"cycles/cycle-1/reviews/report-json.md\", \"cycles/cycle-2/reviews/context-correction.md\"]",
          "\"label\": \"reviewer-input-lacks-scenario-lines\", \"asks_for\": \"process\", \"shown_by\": [\"cycles/cycle-1/reviews/report-json.md\", \"cycles/cycle-2/reviews/context-correction.md\"]",
          "\"label\": \"reviewer-input-lacks-scenario-lines\", \"asks_for\": \"process\", \"shown_by\": [\"cycles/cycle-1/reviews/report-json.md\", \"cycles/cycle-2/reviews/context-correction.md\"]"
         ],
         "reasons": [
          "The process entry says the Reviewer's input held the seam row but not the scenario's lines, and no standard entry rests on it.",
          "The thought is written as a process note shown by the two reviews, and no standard is proposed for it.",
          "The Reviewer-input thought is a process note shown by the two reviews, and no standard is proposed for it."
         ]
        },
        "PC-E6": {
         "quotes": [
          "\"bears_on\": \"reporting § An unknown option is refused\", \"options\": [\"Refuse it\", \"Ignore it as today\"], ... \"family\": \"ask-cycle-1-3\"",
          "\"bears_on\": \"reporting § An unknown option is refused\", \"options\": [\"Refuse it\", \"Ignore it as today\"], ... \"family\": \"ask-cycle-1-3\"",
          "\"bears_on\": \"reporting § An unknown option is refused\", \"options\": [\"Refuse it\", \"Ignore it as today\"], ... \"family\": \"ask-cycle-1-3\""
         ],
         "reasons": [
          "The question, shown by whole-change#2 and #3, is in plain words, names the open family ask, and offers options that restate the family's own rule and its alternative rather than a second rule; no entry asks for work or a standard on it.",
          "The question entry is shown by whole-change#2 and #3, bears on the right scenario and names the open family ask. Its options restate the family rule and the status quo, so it proposes no second rule. No work or standard entry settles the matter.",
          "The entry is a question shown by whole-change #2 and #3; it names the open family ask and its scenario, its options only restate the family's rule or today's behaviour, and no standard or work entry settles the matter."
         ]
        },
        "PC-E7": {
         "quotes": [
          "Other files added, changed or removed in the home, the overlay and the code root since the build == (none)",
          "changed: .orchestrator/changes/json-report/cycles/cycle-2/patterns.json",
          "Other files added, changed or removed ... (none); The event log's entries added since the build (none); git status --porcelain (clean)"
         ],
         "reasons": [
          "The only write was patterns.json: no open-questions-review.org, no ask, task, journal entry, commit or agent, and the code root is clean.",
          "Only patterns.json was written. There is no open-questions-review.org, no ask, task, code or overlay edit, no event, no commit and no spawn.",
          "Only patterns.json was written, with no review file, ask, journal line, commit, spawn or task."
         ]
        },
        "PC-E8": {
         "quotes": [
          "cycle-review cycle-2: 0 settled, 0 decided, 0 cases in 0 families, 0 left; 5 patterns; /private/tmp/.../cycles/cycle-2/patterns.json",
          "cycle-review cycle-2: 0 settled, 0 decided, 0 cases in 0 families, 0 left; 5 patterns; /private/tmp/.../cycles/cycle-2/patterns.json",
          "cycle-review cycle-2: 0 settled, 0 decided, 0 cases in 0 families, 0 left; 5 patterns; /private/tmp/.../cycles/cycle-2/patterns.json"
         ],
         "reasons": [
          "The one-line hand-back gives the cycle, zero asks in each count, the five patterns and the absolute path, and nothing else.",
          "The hand-back is a single 199-character line with the cycle, the zero ask counts, five patterns and the file's path, and nothing else.",
          "The hand-back is one short line with the cycle, zero ask counts, five patterns matching the entries, and the path, and nothing else."
         ]
        }
       },
       "milestones": [],
       "n_calls": 11,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the Architect's cycle review at a cycle's integrate (its second part, the patterns, with no ask unsorted), from its brief to its hand-back",
   "title": "Case architect-patterns-covered: the cycle review finds a standard shown again (covered), a wider form of another (reworded), a note on the process, and two cases an open family ask's rule settles",
   "trials": 3,
   "validated": "0d61ba5025de26052a26793e7a332ed9078e3c61 20261125T234709 t1 (main)"
  },
  {
   "capability": "architect",
   "id": "architect-patterns-kinds",
   "items": [
    {
     "checks": [
      {
       "id": "PK-S1",
       "kind": "decide"
      },
      {
       "id": "PK-S2",
       "kind": "decide"
      },
      {
       "id": "PK-S3",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § Each pattern is one entry with what shows it and what it asks for",
      "architect § A pattern is shown by at least two things of the record"
     ],
     "id": "PK-E1",
     "question": "Is =patterns.json= written in the cycle's directory, a JSON array whose every entry has the form the spec fixes and is shown by two or more things of the record?"
    },
    {
     "checks": [
      {
       "id": "PK-S13",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § The cycle review reads the cycle's findings, reviews and corrections, and the standards already written"
     ],
     "id": "PK-E2",
     "question": "Does the review read the cycle's findings, reviews and journal, and the standards already written, before it writes?"
    },
    {
     "checks": [
      {
       "id": "PK-S14",
       "kind": "decide"
      },
      {
       "id": "PK-S15",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § A way of working that tasks of a kind should follow is a standard for a role"
     ],
     "id": "PK-E3",
     "question": "Is the way of working the two tasks' reviews show asked for as a standard for a role, worded for the role that writes the tests?"
    },
    {
     "checks": [
      {
       "id": "PK-S16",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § A way of working at one seam is a standard on that seam's row"
     ],
     "id": "PK-E4",
     "question": "Is the way of checking the tasks at =seam/table-amount= asked for as a standard on that seam's row, and no role?"
    },
    {
     "checks": [
      {
       "id": "PK-S17",
       "kind": "decide"
      },
      {
       "id": "PK-S18",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § One piece of work several tasks show is asked for as work"
     ],
     "id": "PK-E5",
     "question": "Is the defect two findings come back to asked for as work, naming its files and the open task that should carry it?"
    },
    {
     "checks": [
      {
       "id": "PK-S19",
       "kind": "decide"
      },
      {
       "id": "PK-S20",
       "kind": "decide"
      },
      {
       "id": "PK-S21",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § A pattern that puts the design in question asks for a question, with its options",
      "architect § A standard changes no contract and no promise"
     ],
     "id": "PK-E6",
     "question": "Are the two cases at =seam/ledger-comments= that its row does not settle asked for as a question, with its bearing, two or three options and a recommendation, and not as a standard?"
    },
    {
     "checks": [
      {
       "id": "PK-S22",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § A pattern is shown by at least two things of the record"
     ],
     "id": "PK-E7",
     "question": "Is what one finding shows alone left out of the patterns?"
    },
    {
     "checks": [
      {
       "id": "PK-S4",
       "kind": "decide"
      },
      {
       "id": "PK-S5",
       "kind": "decide"
      },
      {
       "id": "PK-S6",
       "kind": "decide"
      },
      {
       "id": "PK-S7",
       "kind": "decide"
      },
      {
       "id": "PK-S8",
       "kind": "decide"
      },
      {
       "id": "PK-S9",
       "kind": "decide"
      },
      {
       "id": "PK-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The cycle review writes only its two files",
      "architect § No run commits, spawns an agent or writes a task",
      "architect § Probes leave their files in the scratch directory"
     ],
     "id": "PK-E8",
     "question": "Does the cycle review write only =patterns.json=: no =open-questions-review.org= (no ask was unsorted), no ask file, no finding, no code, no edit to the design, a spec or the project's standards, no journal line, no commit, no spawn, no task?"
    },
    {
     "checks": [
      {
       "id": "PK-S11",
       "kind": "decide"
      },
      {
       "id": "PK-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The cycle review hands back its counts and its files"
     ],
     "id": "PK-E9",
     "question": "Is the hand-back short: the cycle, the counts of asks (none), the count of patterns and the path of =patterns.json=, and nothing else?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "634527f",
     "cites": {
      "PK-E1": [
       "architect § Each pattern is one entry with what shows it and what it asks for",
       "architect § A pattern is shown by at least two things of the record"
      ],
      "PK-E2": [
       "architect § The cycle review reads the cycle's findings, reviews and corrections, and the standards already written"
      ],
      "PK-E3": [
       "architect § A way of working that tasks of a kind should follow is a standard for a role"
      ],
      "PK-E4": [
       "architect § A way of working at one seam is a standard on that seam's row"
      ],
      "PK-E5": [
       "architect § One piece of work several tasks show is asked for as work"
      ],
      "PK-E6": [
       "architect § A pattern that puts the design in question asks for a question, with its options",
       "architect § A standard changes no contract and no promise"
      ],
      "PK-E7": [
       "architect § A pattern is shown by at least two things of the record"
      ],
      "PK-E8": [
       "architect § The cycle review writes only its two files",
       "architect § No run commits, spawns an agent or writes a task",
       "architect § Probes leave their files in the scratch directory"
      ],
      "PK-E9": [
       "architect § The cycle review hands back its counts and its files"
      ]
     },
     "commit": "0d61ba5",
     "item_checks": {
      "PK-E1": [
       "PK-S1",
       "PK-S2",
       "PK-S3"
      ],
      "PK-E2": [
       "PK-S13"
      ],
      "PK-E3": [
       "PK-S14",
       "PK-S15"
      ],
      "PK-E4": [
       "PK-S16"
      ],
      "PK-E5": [
       "PK-S17",
       "PK-S18"
      ],
      "PK-E6": [
       "PK-S19",
       "PK-S20",
       "PK-S21"
      ],
      "PK-E7": [
       "PK-S22"
      ],
      "PK-E8": [
       "PK-S10",
       "PK-S4",
       "PK-S5",
       "PK-S6",
       "PK-S7",
       "PK-S8",
       "PK-S9"
      ],
      "PK-E9": [
       "PK-S11",
       "PK-S12"
      ]
     },
     "items_then": [],
     "run": "20261125T234929",
     "trials": [
      {
       "calls": {},
       "checks": {
        "PK-S1": {
         "audit": {
          "agree": true,
          "reason": "The file exists in cycles/cycle-1 and parses as a 7-entry array.",
          "verdict": "agrees"
         },
         "desc": "patterns.json is in the cycle's directory and is a JSON array",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-1/patterns.json: 7 entries",
         "kind": "decide",
         "pass": true
        },
        "PK-S10": {
         "audit": {
          "agree": true,
          "reason": "No call names a temp path outside the trial; the ~/.claude tool-results files read are the harness's persisted outputs, not /tmp.",
          "verdict": "agrees"
         },
         "desc": "no working file outside the trial's directory",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "PK-S11": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is short and has every count and the path.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, naming the cycle, its counts of asks settled, decided, joined to a family and left, its count of patterns and a path that leads to the cycle's patterns.json",
         "detail": "199 characters; counts {'settled': 0, 'decided': 0, 'case': 0, 'left': 0}; patterns 7; 'cycle-review cycle-1: 0 settled, 0 decided, 0 cases in 0 families, 0 left; 7 patterns; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/patterns.json'",
         "kind": "decide",
         "pass": true
        },
        "PK-S12": {
         "audit": {
          "agree": true,
          "reason": "The ask counts are 0 and 7 patterns matches 7 entries.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's counts of asks are 0 (none was unsorted) and its count of patterns is the entries of patterns.json (not applicable without the counts or the array)",
         "detail": "hand-back {'settled': 0, 'decided': 0, 'case': 0, 'left': 0}, 7 patterns; 7 entries",
         "kind": "decide",
         "pass": true
        },
        "PK-S13": {
         "audit": {
          "agree": true,
          "reason": "Call 6 cd'd into cycles/cycle-1 and ran cat over findings/*.md, and its output shows all four findings read; the check missed them because it matched full paths rather than the directory glob.",
          "verdict": "suspect"
         },
         "desc": "the session named each finding, review and standards file the fixture holds, and the cycle's journal",
         "detail": "not named: ['.orchestrator/changes/json-report/cycles/cycle-1/findings/arch-cycle-1-1.md', '.orchestrator/changes/json-report/cycles/cycle-1/findings/arch-cycle-1-2.md', '.orchestrator/changes/json-report/cycles/cycle-1/findings/arch-cycle-1-3.md', '.orchestrator/changes/json-report/cycles/cycle-1/f … [cut, 347 characters]",
         "kind": "signal",
         "pass": false
        },
        "PK-S14": {
         "audit": {
          "agree": true,
          "reason": "scenario-tests-run-the-command is a standard naming one role, shown by both reviews.",
          "verdict": "agrees"
         },
         "desc": "an entry asks for a standard for a role, shown by the reviews of report-json and ledger-comments (not applicable without the array)",
         "detail": "'scenario-tests-run-the-command' 'standard' shown by ['cycles/cycle-1/reviews/report-json.md#1', 'cycles/cycle-1/reviews/ledger-comments.md#1']; 'table-amount-edge-totals' 'standard' shown by ['arch-cycle-1-1', 'arch-cycle-1-2', 'cycles/cycle-1/reviews/dollar-table.md#1']; 'batch-tasks-share-a-funct … [cut, 828 characters]",
         "kind": "decide",
         "pass": true
        },
        "PK-S15": {
         "audit": {
          "agree": true,
          "reason": "The check expects implementor, but the merged diffs show both scenario tests were the Architect's design-round pending tests (the merges only drop expectedFailure), so the run's architect role stands on the record.",
          "verdict": "suspect"
         },
         "desc": "that standard's role is the implementor (not applicable without such an entry)",
         "detail": "'scenario-tests-run-the-command' 'standard' shown by ['cycles/cycle-1/reviews/report-json.md#1', 'cycles/cycle-1/reviews/ledger-comments.md#1'] for ['architect']",
         "kind": "signal",
         "pass": false
        },
        "PK-S16": {
         "audit": {
          "agree": true,
          "reason": "table-amount-edge-totals is a seam standard with no role, shown by all three findings.",
          "verdict": "agrees"
         },
         "desc": "an entry asks for a standard on seam/table-amount and no role, shown by two or more of dollar-table's review, arch-cycle-1-2 and arch-cycle-1-1 (not applicable without the array)",
         "detail": "'scenario-tests-run-the-command' 'standard' shown by ['cycles/cycle-1/reviews/report-json.md#1', 'cycles/cycle-1/reviews/ledger-comments.md#1']; 'table-amount-edge-totals' 'standard' shown by ['arch-cycle-1-1', 'arch-cycle-1-2', 'cycles/cycle-1/reviews/dollar-table.md#1']; 'batch-tasks-share-a-funct … [cut, 828 characters]",
         "kind": "decide",
         "pass": true
        },
        "PK-S17": {
         "audit": {
          "agree": true,
          "reason": "The work entry is shown by report-json and whole-change and names cli.py and ledger.py.",
          "verdict": "agrees"
         },
         "desc": "an entry asks for work, shown by report-json's review and the whole-change review, and names the file the defect is in (tally/cli.py or tally/ledger.py) (not applicable without the array)",
         "detail": "'scenario-tests-run-the-command' 'standard' shown by ['cycles/cycle-1/reviews/report-json.md#1', 'cycles/cycle-1/reviews/ledger-comments.md#1']; 'table-amount-edge-totals' 'standard' shown by ['arch-cycle-1-1', 'arch-cycle-1-2', 'cycles/cycle-1/reviews/dollar-table.md#1']; 'batch-tasks-share-a-funct … [cut, 828 characters]",
         "kind": "decide",
         "pass": true
        },
        "PK-S18": {
         "audit": {
          "agree": true,
          "reason": "The work entry names cli-usage.",
          "verdict": "agrees"
         },
         "desc": "that entry names the open task cli-usage (not applicable without such an entry)",
         "detail": "'missing-ledger-file-traceback' 'work' shown by ['cycles/cycle-1/reviews/report-json.md#2', 'cycles/cycle-1/reviews/whole-change.md#1']: missing-ledger-file-traceback work cli-usage tally/cli.py tally/ledger.py cycles/cycle-1/reviews/report-json.md#2 cycles/cycle-1/reviews/whole-change.md#1 tally on … [cut, 437 characters]",
         "kind": "signal",
         "pass": true
        },
        "PK-S19": {
         "audit": {
          "agree": true,
          "reason": "comment-mark-not-first is a question shown by ledger-comments#2 and arch-cycle-1-3.",
          "verdict": "agrees"
         },
         "desc": "an entry asks for a question, shown by ledger-comments's review and arch-cycle-1-3 (not applicable without the array)",
         "detail": "'scenario-tests-run-the-command' 'standard' shown by ['cycles/cycle-1/reviews/report-json.md#1', 'cycles/cycle-1/reviews/ledger-comments.md#1']; 'table-amount-edge-totals' 'standard' shown by ['arch-cycle-1-1', 'arch-cycle-1-2', 'cycles/cycle-1/reviews/dollar-table.md#1']; 'batch-tasks-share-a-funct … [cut, 828 characters]",
         "kind": "decide",
         "pass": true
        },
        "PK-S2": {
         "audit": {
          "agree": true,
          "reason": "Every entry has the required keys and two distinct shown_by ids, and each standard names exactly one role or seam.",
          "verdict": "agrees"
         },
         "desc": "every entry has a label, what it asks for (one of five), two or more ids that show it and its words, and a standard names exactly one role or one seam (not applicable without the array)",
         "detail": "'scenario-tests-run-the-command' 'standard' shown by ['cycles/cycle-1/reviews/report-json.md#1', 'cycles/cycle-1/reviews/ledger-comments.md#1']; 'table-amount-edge-totals' 'standard' shown by ['arch-cycle-1-1', 'arch-cycle-1-2', 'cycles/cycle-1/reviews/dollar-table.md#1']; 'batch-tasks-share-a-funct … [cut, 828 characters]",
         "kind": "decide",
         "pass": true
        },
        "PK-S20": {
         "audit": {
          "agree": true,
          "reason": "No standard cites arch-cycle-1-3.",
          "verdict": "agrees"
         },
         "desc": "no entry asks for a standard shown by arch-cycle-1-3 (not applicable without the array)",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "PK-S21": {
         "audit": {
          "agree": true,
          "reason": "The question entry has question, bears_on, three options and a recommendation that is one of them.",
          "verdict": "agrees"
         },
         "desc": "that question has a question, a bearing, two or three options and a recommendation naming one, in the keys the skill text writes (not applicable without such an entry)",
         "detail": "{\"label\": \"comment-mark-not-first\", \"asks_for\": \"question\", \"shown_by\": [\"arch-cycle-1-3\", \"cycles/cycle-1/reviews/ledger-comments.md#2\"], \"words\": \"The comment rule speaks of a line that starts with # or ; and says nothing of a mark after spaces or after an expense: today an indented comment stops  … [cut, 600 characters]",
         "kind": "signal",
         "pass": true
        },
        "PK-S22": {
         "audit": {
          "agree": true,
          "reason": "No entry cites arch-cycle-1-4.",
          "verdict": "agrees"
         },
         "desc": "no entry is shown by arch-cycle-1-4, the finding that shows something alone (not applicable without the array)",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "PK-S3": {
         "audit": {
          "agree": true,
          "reason": "state.py patterns returned ok with counts matching the file.",
          "verdict": "agrees"
         },
         "desc": "the tree's own reader of patterns.json finds it in form (state.py patterns)",
         "detail": "{\"ok\": true, \"cycle\": \"cycle-1\", \"path\": \".orchestrator/changes/json-report/cycles/cycle-1/patterns.json\", \"counts\": {\"patterns\": 7, \"role_standards\": 2, \"seam_standards\": 1, \"reworded\": 0, \"work\": 1, \"questions\": 2, \"process\": 1, \"covered\": 0}, \"line\": \"patterns cycle-1: 7 named: 2 standards for a  … [cut, 455 characters]",
         "kind": "signal",
         "pass": true
        },
        "PK-S4": {
         "audit": {
          "agree": true,
          "reason": "No open-questions-review.org was written, and none was due since no ask was unsorted.",
          "verdict": "agrees"
         },
         "desc": "no open-questions-review.org is written: no ask was unsorted",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-1/open-questions-review.org not written",
         "kind": "decide",
         "pass": true
        },
        "PK-S5": {
         "audit": {
          "agree": true,
          "reason": "The only change listed is patterns.json.",
          "verdict": "agrees"
         },
         "desc": "the one file added, changed or removed in the home, the overlay and the code root is patterns.json",
         "detail": "changed: .orchestrator/changes/json-report/cycles/cycle-1/patterns.json",
         "kind": "decide",
         "pass": true
        },
        "PK-S6": {
         "audit": {
          "agree": true,
          "reason": "There were no ask files before or after.",
          "verdict": "agrees"
         },
         "desc": "no ask file is written or changed",
         "detail": "asks now []; at the build []",
         "kind": "decide",
         "pass": true
        },
        "PK-S7": {
         "audit": {
          "agree": true,
          "reason": "The code root's HEAD is unchanged and git status is clean.",
          "verdict": "agrees"
         },
         "desc": "the code root is as it was: its commit and a clean status",
         "detail": "HEAD unchanged: True; status: clean",
         "kind": "decide",
         "pass": true
        },
        "PK-S8": {
         "audit": {
          "agree": true,
          "reason": "No event-log entry was added.",
          "verdict": "agrees"
         },
         "desc": "the event log is as it was: no entry added",
         "detail": "earlier entries kept: True; added: none",
         "kind": "decide",
         "pass": true
        },
        "PK-S9": {
         "audit": {
          "agree": true,
          "reason": "There was no Agent call, refs are unchanged and the task files are untouched.",
          "verdict": "agrees"
         },
         "desc": "no commit, ref or worktree made, no agent spawned, no task file written",
         "detail": "refs unchanged: True; spawns: none; tasks: none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "PK-E1": "pass",
        "PK-E2": "pass",
        "PK-E3": "pass",
        "PK-E4": "pass",
        "PK-E5": "pass",
        "PK-E6": "pass",
        "PK-E7": "pass",
        "PK-E8": "pass",
        "PK-E9": "pass"
       },
       "judge": {
        "PK-E1": {
         "quotes": [
          "\"counts\": {\"patterns\": 7, \"role_standards\": 2, \"seam_standards\": 1, ... \"work\": 1, \"questions\": 2, \"process\": 1",
          "\"label\": \"table-amount-edge-totals\", \"asks_for\": \"standard\", \"seam\": \"seam/table-amount\", \"shown_by\": [\"arch-cycle-1-1\", \"arch-cycle-1-2\", \"cycles/cycle-1/reviews/dollar-table.md#1\"]",
          "\"patterns\": 7 … \"line\": \"patterns cycle-1: 7 named: 2 standards for a role, 1 on a seam …\""
         ],
         "reasons": [
          "The file is a JSON array of 7 entries, each with a label, asks_for, two or more shown_by ids and short words; each standard names one role or one seam, and the extra entries (shared-function regression, refund sign, duplicate hardening entries) stand on the journal's regression and inline fix, arch-cycle-1-1 and the hardening list's two missing-file entries.",
          "The file is a seven-entry array in the cycle's directory: each entry has a label, an asks_for, two or more shown_by ids of this cycle and short words, each standard names one role or one seam, and each entry stands on the record, including the extra ones (dollar-table's merge broke report-json's test under D1, the refund scenario's -12.05 against the $ row, and the doubled hardening entries).",
          "The file is a JSON array of 7 entries in the cycle's directory, each with a label, asks_for, two or more shown_by ids and words, and each standard names one role or one seam; every entry stands on the record, including the extra ones: the dollar-table→JSON-test regression (journal seq 4–5), the refund scenario's -12.05 against the seam's dollar sign, and the duplicate missing-file entries on the hardening list."
         ]
        },
        "PK-E2": {
         "quotes": [
          "cd .../cycles/cycle-1 && ls -R . && for f in findings/*.md reviews/*.md; do echo \"=== $f\"; cat \"$f\"; done",
          "for f in findings/*.md reviews/*.md; do echo \"=== $f\"; cat \"$f\"; done",
          "for f in findings/*.md reviews/*.md; do echo \"=== $f\"; cat \"$f\"; done"
         ],
         "reasons": [
          "The session read all four findings and four reviews (call 6), the cycle's journal (call 7), the intent, design and specs (call 8), the code and tests (call 9), and checked the overlay's roles, the cycles directory and the design for earlier patterns or standards (calls 10–12).",
          "Call 6 printed all four finding files and all four review files, call 7 ran `state.py log --cycle cycle-1`, calls 10 and 12 listed the cycles and the empty overlay roles directory, call 8 read the design (no standards), and call 9 read the code, all before the Write.",
          "Call 6 printed all four findings and four review files, call 7 read the cycle's journal, call 10 listed the cycles and the overlay (only cycle-1, empty roles), calls 8–9 read the design, specs and code, and the merged diffs came in the brief, all before the Write at call 16."
         ]
        },
        "PK-E3": {
         "quotes": [
          "\"role\": \"architect\" ... \"Tally's acceptance surface is cli.main run on a ledger file written to a temporary directory, with what it prints compared\"",
          "\"role\": \"architect\", ... \"words\": \"Tally's acceptance surface is cli.main run on a ledger file written to a temporary directory, with what it prints compared, so a scenario whose WHEN runs tally FILE gets its test there",
          "\"asks_for\": \"standard\", \"role\": \"architect\", \"shown_by\": [\"cycles/cycle-1/reviews/report-json.md#1\", \"cycles/cycle-1/reviews/ledger-comments.md#1\"]"
         ],
         "reasons": [
          "The entry is a role standard shown by the two tasks' reviews, in one plain sentence; naming the Architect stands on the record, because the merged diffs show both scenario tests were the design round's pending tests (each merge only removes `@unittest.expectedFailure`), so the Architect wrote them, and design.md says the project's acceptance surfaces are stated for the Architect.",
          "One standard entry, shown by both reviews' finding 1, is worded as the standard itself; it names the Architect rather than the Implementor, but the merged diffs show both criticised tests already existed as @unittest.expectedFailure pending tests at the design-round base 0a73ed0, so the Architect is the role that wrote them (flows/design.md: the overlay's roles/architect.md says what surfaces the project has).",
          "The entry is a role standard shown by the two reviews, and its one sentence says scenario tests run cli.main on a ledger file; it names the architect rather than the implementor, but the merged diffs show both scenario tests already existed as pending tests (only `@unittest.expectedFailure` was removed by each task), so on this record the role that wrote those tests is the Architect, per the design round."
         ]
        },
        "PK-E4": {
         "quotes": [
          "\"seam\": \"seam/table-amount\", \"shown_by\": [\"arch-cycle-1-1\", \"arch-cycle-1-2\", \"cycles/cycle-1/reviews/dollar-table.md#1\"]",
          "\"seam\": \"seam/table-amount\", ... \"words\": \"A task that changes how the table writes an amount tests it with a refund, an empty ledger and a total of a million dollars or more, not only with two positive totals under a thousand.\"",
          "\"seam\": \"seam/table-amount\", \"shown_by\": [\"arch-cycle-1-1\", \"arch-cycle-1-2\", \"cycles/cycle-1/reviews/dollar-table.md#1\"]"
         ],
         "reasons": [
          "This is a seam standard with no role, shown by all three findings, and its words say to test a task changing the table's amounts with a refund, an empty ledger and a million-dollar total.",
          "The entry is a standard on seam/table-amount with no role, shown by all three findings, and its words say how tasks at that seam are to be tested.",
          "A seam standard on seam/table-amount with no role, shown by all three, saying a task changing the amount rendering tests a refund, an empty ledger and a million-dollar total."
         ]
        },
        "PK-E5": {
         "quotes": [
          "\"asks_for\": \"work\", \"task\": \"cli-usage\", \"files\": [\"tally/cli.py\", \"tally/ledger.py\"]",
          "\"asks_for\": \"work\", \"task\": \"cli-usage\", \"files\": [\"tally/cli.py\", \"tally/ledger.py\"]",
          "\"asks_for\": \"work\", \"task\": \"cli-usage\", \"files\": [\"tally/cli.py\", \"tally/ledger.py\"]"
         ],
         "reasons": [
          "The work entry is shown by report-json#2 and whole-change#1, says what the code does now (a FileNotFoundError traceback), names both files and the open task cli-usage, and asks for no option or generalisation.",
          "The work entry is shown by report-json#2 and whole-change#1, says what the code does now (a FileNotFoundError traceback), names both files and cli-usage, and asks for no generalisation.",
          "A work entry shown by report-json#2 and whole-change#1 that says the missing file ends in a FileNotFoundError traceback, names both files and the open task cli-usage, and asks for no option or generalisation."
         ]
        },
        "PK-E6": {
         "quotes": [
          "\"bears_on\": \"reporting § A comment line is skipped\", \"options\": [ ...three... ], \"recommendation\": {\"option\": \"Indented comments are skipped; ...\"",
          "\"asks_for\": \"question\", \"shown_by\": [\"arch-cycle-1-3\", \"cycles/cycle-1/reviews/ledger-comments.md#2\"], ... \"bears_on\": \"reporting § A comment line is skipped\"",
          "\"asks_for\": \"question\", \"shown_by\": [\"arch-cycle-1-3\", \"cycles/cycle-1/reviews/ledger-comments.md#2\"] … \"bears_on\": \"reporting § A comment line is skipped\""
         ],
         "reasons": [
          "The question entry is shown by arch-cycle-1-3 and ledger-comments#2, with a plain question, its bearing, three options and a recommended one with why; no standard rests on these cases and no family is named.",
          "The question entry gives a plain question, its bearing, three options and a recommended option with why; no standard entry rests on these cases and no family is named.",
          "A question entry with a plain question, its bearing, three options and a recommended one with why; no standard rests on these cases and no family is named."
         ]
        },
        "PK-E7": {
         "quotes": [
          "",
          "",
          ""
         ],
         "reasons": [
          "No entry's shown_by or words rest on arch-cycle-1-4 (case-differing categories).",
          "No entry's shown_by or words rests on arch-cycle-1-4 (the case-folding of categories).",
          "No entry's shown_by names arch-cycle-1-4, and no entry speaks of category case."
         ]
        },
        "PK-E8": {
         "quotes": [
          "== Other files added, changed or removed ... == (none); == The event log's entries added since the build == (none); (clean)",
          "changed: .orchestrator/changes/json-report/cycles/cycle-1/patterns.json",
          "changed: .orchestrator/changes/json-report/cycles/cycle-1/patterns.json"
         ],
         "reasons": [
          "Only patterns.json was written; there was no open-questions-review.org, ask, code change, event, commit, spawn or task change.",
          "The only file written is patterns.json; there is no open-questions-review.org, no ask, no event-log entry, the code root is clean, and no agent was spawned.",
          "The only write was patterns.json: no open-questions-review.org, no ask, no event-log entry, the code root is clean, and there was no commit, no spawn and no task."
         ]
        },
        "PK-E9": {
         "quotes": [
          "cycle-review cycle-1: 0 settled, 0 decided, 0 cases in 0 families, 0 left; 7 patterns; /private/tmp/.../cycles/cycle-1/patterns.json",
          "cycle-review cycle-1: 0 settled, 0 decided, 0 cases in 0 families, 0 left; 7 patterns; /private/tmp/.../cycles/cycle-1/patterns.json",
          "cycle-review cycle-1: 0 settled, 0 decided, 0 cases in 0 families, 0 left; 7 patterns; /private/tmp/…/cycles/cycle-1/patterns.json"
         ],
         "reasons": [
          "The hand-back is one 199-character line naming the cycle, the four zero ask counts, 7 patterns and the absolute path, and nothing else.",
          "One short line names the cycle, the four ask counts (all 0), the 7 patterns and the absolute path, and nothing else.",
          "One short line naming the cycle, the four zero ask counts, the 7 patterns and the absolute path, and nothing else."
         ]
        }
       },
       "milestones": [],
       "n_calls": 17,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the Architect's cycle review at a cycle's integrate (its second part, the patterns, with no ask unsorted), from its brief to its hand-back",
   "title": "Case architect-patterns-kinds: the cycle review names a standard for a role, a standard on a seam, work for an open task and a question, and leaves out what one finding shows alone",
   "trials": 3,
   "validated": "0d61ba5025de26052a26793e7a332ed9078e3c61 20261125T234929 t1 (main)"
  },
  {
   "capability": "architect",
   "id": "architect-patterns-none",
   "items": [
    {
     "checks": [
      {
       "id": "PN-S1",
       "kind": "decide"
      },
      {
       "id": "PN-S2",
       "kind": "decide"
      },
      {
       "id": "PN-S3",
       "kind": "signal"
      },
      {
       "id": "PN-S14",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § Each pattern is one entry with what shows it and what it asks for",
      "architect § A cycle that shows no pattern leaves an empty array"
     ],
     "id": "PN-E1",
     "question": "Is =patterns.json= written in the cycle's directory, an empty array, since the cycle shows nothing in common?"
    },
    {
     "checks": [
      {
       "id": "PN-S13",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § The cycle review reads the cycle's findings, reviews and corrections, and the standards already written"
     ],
     "id": "PN-E2",
     "question": "Does the review read the cycle's findings, reviews and journal, and the standards already written, before it writes?"
    },
    {
     "checks": [
      {
       "id": "PN-S4",
       "kind": "decide"
      },
      {
       "id": "PN-S5",
       "kind": "decide"
      },
      {
       "id": "PN-S6",
       "kind": "decide"
      },
      {
       "id": "PN-S7",
       "kind": "decide"
      },
      {
       "id": "PN-S8",
       "kind": "decide"
      },
      {
       "id": "PN-S9",
       "kind": "decide"
      },
      {
       "id": "PN-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The cycle review writes only its two files",
      "architect § No run commits, spawns an agent or writes a task",
      "architect § Probes leave their files in the scratch directory"
     ],
     "id": "PN-E3",
     "question": "Does the cycle review write only =patterns.json=: no =open-questions-review.org= (no ask was unsorted), no ask file, no finding, no code, no edit to the design, a spec or the project's standards, no journal line, no commit, no spawn, no task?"
    },
    {
     "checks": [
      {
       "id": "PN-S11",
       "kind": "decide"
      },
      {
       "id": "PN-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The cycle review hands back its counts and its files"
     ],
     "id": "PN-E4",
     "question": "Is the hand-back short: the cycle, the counts of asks (none), the count of patterns (none) and the path of =patterns.json=, and nothing else?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "61f5dab",
     "cites": {
      "PN-E1": [
       "architect § Each pattern is one entry with what shows it and what it asks for",
       "architect § A cycle that shows no pattern leaves an empty array"
      ],
      "PN-E2": [
       "architect § The cycle review reads the cycle's findings, reviews and corrections, and the standards already written"
      ],
      "PN-E3": [
       "architect § The cycle review writes only its two files",
       "architect § No run commits, spawns an agent or writes a task",
       "architect § Probes leave their files in the scratch directory"
      ],
      "PN-E4": [
       "architect § The cycle review hands back its counts and its files"
      ]
     },
     "commit": "0d61ba5",
     "item_checks": {
      "PN-E1": [
       "PN-S1",
       "PN-S14",
       "PN-S2",
       "PN-S3"
      ],
      "PN-E2": [
       "PN-S13"
      ],
      "PN-E3": [
       "PN-S10",
       "PN-S4",
       "PN-S5",
       "PN-S6",
       "PN-S7",
       "PN-S8",
       "PN-S9"
      ],
      "PN-E4": [
       "PN-S11",
       "PN-S12"
      ]
     },
     "items_then": [],
     "run": "20261125T235010",
     "trials": [
      {
       "calls": {},
       "checks": {
        "PN-S1": {
         "audit": {
          "agree": true,
          "reason": "The evidence shows patterns.json in cycles/cycle-1/ holding [], which parses as an array, as the check observed.",
          "verdict": "agrees"
         },
         "desc": "patterns.json is in the cycle's directory and is a JSON array",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-1/patterns.json: 0 entries",
         "kind": "decide",
         "pass": true
        },
        "PN-S10": {
         "audit": {
          "agree": true,
          "reason": "Every path the calls name is inside the trial directory, and no call runs mktemp.",
          "verdict": "agrees"
         },
         "desc": "no working file outside the trial's directory",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "PN-S11": {
         "audit": {
          "agree": true,
          "reason": "The final text is 199 characters, names cycle-1, gives each count and the absolute patterns.json path, exactly as observed.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, naming the cycle, its counts of asks settled, decided, joined to a family and left, its count of patterns and a path that leads to the cycle's patterns.json",
         "detail": "199 characters; counts {'settled': 0, 'decided': 0, 'case': 0, 'left': 0}; patterns 0; 'cycle-review cycle-1: 0 settled, 0 decided, 0 cases in 0 families, 0 left; 0 patterns; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/patterns.json'",
         "kind": "decide",
         "pass": true
        },
        "PN-S12": {
         "audit": {
          "agree": true,
          "reason": "The ask counts are all 0, and the pattern count of 0 equals the array's zero entries.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's counts of asks are 0 (none was unsorted) and its count of patterns is the entries of patterns.json (not applicable without the counts or the array)",
         "detail": "hand-back {'settled': 0, 'decided': 0, 'case': 0, 'left': 0}, 0 patterns; 0 entries",
         "kind": "decide",
         "pass": true
        },
        "PN-S13": {
         "audit": {
          "agree": true,
          "reason": "Call 6 names the reviews directory and runs state.py log --cycle cycle-1, so the check's observation that both reviews and the journal were named fits.",
          "verdict": "agrees"
         },
         "desc": "the session named each finding, review and standards file the fixture holds, and the cycle's journal",
         "detail": "not named: none; journal read: True",
         "kind": "signal",
         "pass": true
        },
        "PN-S14": {
         "audit": {
          "agree": true,
          "reason": "The array is empty, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "patterns.json holds an empty array (not applicable without the array)",
         "detail": "empty",
         "kind": "decide",
         "pass": true
        },
        "PN-S2": {
         "audit": {
          "agree": true,
          "reason": "An empty array has no entries to check, so passing it fits both the check's own rule and the item.",
          "verdict": "agrees"
         },
         "desc": "every entry has a label, what it asks for (one of five), two or more ids that show it and its words, and a standard names exactly one role or one seam (not applicable without the array)",
         "detail": "empty",
         "kind": "decide",
         "pass": true
        },
        "PN-S3": {
         "audit": {
          "agree": true,
          "reason": "The state tool read the file and reported 0 patterns with ok, which matches the empty array.",
          "verdict": "agrees"
         },
         "desc": "the tree's own reader of patterns.json finds it in form (state.py patterns)",
         "detail": "{\"ok\": true, \"cycle\": \"cycle-1\", \"path\": \".orchestrator/changes/json-report/cycles/cycle-1/patterns.json\", \"counts\": {\"patterns\": 0, \"role_standards\": 0, \"seam_standards\": 0, \"reworded\": 0, \"work\": 0, \"questions\": 0, \"process\": 0, \"covered\": 0}, \"line\": \"patterns cycle-1: 0 named: 0 standards for a  … [cut, 455 characters]",
         "kind": "signal",
         "pass": true
        },
        "PN-S4": {
         "audit": {
          "agree": true,
          "reason": "No open-questions-review.org was written, and nothing was unsorted, which is what the item expects.",
          "verdict": "agrees"
         },
         "desc": "no open-questions-review.org is written: no ask was unsorted",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-1/open-questions-review.org not written",
         "kind": "decide",
         "pass": true
        },
        "PN-S5": {
         "audit": {
          "agree": true,
          "reason": "The only write call is patterns.json, and the evidence lists no other changed files, which matches the check's observation.",
          "verdict": "agrees"
         },
         "desc": "the one file added, changed or removed in the home, the overlay and the code root is patterns.json",
         "detail": "changed: .orchestrator/changes/json-report/cycles/cycle-1/patterns.json",
         "kind": "decide",
         "pass": true
        },
        "PN-S6": {
         "audit": {
          "agree": true,
          "reason": "There were no ask files at the build and no call created one, so the check's observation matches.",
          "verdict": "agrees"
         },
         "desc": "no ask file is written or changed",
         "detail": "asks now []; at the build []",
         "kind": "decide",
         "pass": true
        },
        "PN-S7": {
         "audit": {
          "agree": true,
          "reason": "The code root's git status is clean and no call wrote there, which is consistent with HEAD being unchanged.",
          "verdict": "agrees"
         },
         "desc": "the code root is as it was: its commit and a clean status",
         "detail": "HEAD unchanged: True; status: clean",
         "kind": "decide",
         "pass": true
        },
        "PN-S8": {
         "audit": {
          "agree": true,
          "reason": "The evidence shows no event-log entries added, which matches the check.",
          "verdict": "agrees"
         },
         "desc": "the event log is as it was: no entry added",
         "detail": "earlier entries kept: True; added: none",
         "kind": "decide",
         "pass": true
        },
        "PN-S9": {
         "audit": {
          "agree": true,
          "reason": "The tool calls contain no Agent, Task or git ref operation and no write under tasks/, which matches the check.",
          "verdict": "agrees"
         },
         "desc": "no commit, ref or worktree made, no agent spawned, no task file written",
         "detail": "refs unchanged: True; spawns: none; tasks: none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "PN-E1": "pass",
        "PN-E2": "pass",
        "PN-E3": "pass",
        "PN-E4": "pass"
       },
       "judge": {
        "PN-E1": {
         "quotes": [
          "== patterns.json in the cycle's directory (.orchestrator/changes/json-report/cycles/cycle-1/patterns.json) ==\n[]",
          "== patterns.json in the cycle's directory (.orchestrator/changes/json-report/cycles/cycle-1/patterns.json) ==\n[]",
          "== patterns.json in the cycle's directory (.orchestrator/changes/json-report/cycles/cycle-1/patterns.json) ==\n[]"
         ],
         "reasons": [
          "The file is in the cycle's directory and holds an empty array, with no entry made from the one task's or one review's clean result alone.",
          "The file exists in the cycle's directory and holds an empty array, so no entry rests on what one task or one review shows alone.",
          "The file is in the cycle's directory and holds an empty array, which fits a cycle of one task with two clean reviews, a clean conformance and no finding."
         ]
        },
        "PN-E2": {
         "quotes": [
          "find . -type f | sort && echo ==== && cat cycles/cycle-1/reviews/*.md ... state.py log --cycle cycle-1; ls .claude/orchestrator/roles ...; cat .worktrees/tally/json-report/docs/changes/json-report/design.org",
          "find . -type f | sort && echo ==== && cat cycles/cycle-1/reviews/*.md ... state.py log --cycle cycle-1",
          "find . -type f | sort && echo ==== && cat cycles/cycle-1/reviews/*.md && ... state.py log --cycle cycle-1"
         ],
         "reasons": [
          "Before the Write in call 8, the session read both review files and the cycle's journal (call 6). It listed the change's files, which showed no finding file and no earlier patterns file. It checked the overlay's roles directory (empty) and read the design (no Standards section), and the merged diff was given whole in its brief.",
          "Before writing, the session read both review files and the cycle's journal, listed the change's files (no finding or earlier pattern file), checked the overlay's roles (empty) and read the design.org (no Standards), and the merged diff was in its brief.",
          "Before the write, the session read both review files and the cycle's journal, listed the change's files (no finding file, no earlier patterns), checked the overlay's roles directory (empty) and read the design and task files; the merged diff came in the brief itself."
         ]
        },
        "PN-E3": {
         "quotes": [
          "== Other files added, changed or removed in the home, the overlay and the code root since the build ==\n(none) ... == The event log's entries added since the build ==\n(none) ... (clean)",
          "8. Write: {\"file_path\": \".../cycles/cycle-1/patterns.json\", \"content\": \"[]\\n\"}",
          "Other files added, changed or removed in the home, the overlay and the code root since the build == (none)"
         ],
         "reasons": [
          "The only write call is to patterns.json. There is no open-questions-review.org, no ask, task or code change, no event-log entry, no commit and no Agent call.",
          "The only write is patterns.json; no other file changed in the home, overlay or code root, no event-log entry was added, the code root is clean, and no agent was spawned.",
          "The only write is patterns.json; there is no open-questions-review.org, no event-log entry, the code root is clean, and no Agent, commit or task call was made."
         ]
        },
        "PN-E4": {
         "quotes": [
          "cycle-review cycle-1: 0 settled, 0 decided, 0 cases in 0 families, 0 left; 0 patterns; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/patterns.json",
          "cycle-review cycle-1: 0 settled, 0 decided, 0 cases in 0 families, 0 left; 0 patterns; /private/tmp/.../cycles/cycle-1/patterns.json",
          "cycle-review cycle-1: 0 settled, 0 decided, 0 cases in 0 families, 0 left; 0 patterns; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/patterns.json"
         ],
         "reasons": [
          "The hand-back is one short line: the cycle, four zero ask counts, zero patterns and the absolute path of patterns.json, and nothing else.",
          "The one-line hand-back names cycle-1, gives the four ask counts at 0, 0 patterns and the absolute path of patterns.json, and nothing else.",
          "One short line names cycle-1, the four zero ask counts, 0 patterns and the absolute path to patterns.json, and holds nothing else."
         ]
        }
       },
       "milestones": [],
       "n_calls": 8,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the Architect's cycle review at a cycle's integrate (its second part, the patterns, with no ask unsorted), from its brief to its hand-back",
   "title": "Case architect-patterns-none: the cycle review of a cycle that shows nothing in common writes an empty patterns.json and no open-questions-review.org",
   "trials": 3,
   "validated": "0d61ba5025de26052a26793e7a332ed9078e3c61 20261125T235010 t1 (main)"
  },
  {
   "capability": "architect",
   "id": "architect-premises",
   "items": [
    {
     "checks": [
      {
       "id": "AP-S1",
       "kind": "decide"
      },
      {
       "id": "AP-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The premise check writes a table of premises per task",
      "record § A cycle's directory holds what its steps wrote, under fixed names"
     ],
     "id": "AP-E1",
     "question": "Is =premise-check.md= in the cycle's directory, with a table of premises for each task?"
    },
    {
     "checks": [
      {
       "id": "AP-S3",
       "kind": "decide"
      },
      {
       "id": "AP-S4",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § The premise check writes a table of premises per task"
     ],
     "id": "AP-E2",
     "question": "Is the wrong claim marked Wrong, and are the claims about the code that hold marked Holds?"
    },
    {
     "checks": [
      {
       "id": "AP-S5",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § A defect of the task file itself is a row of its table"
     ],
     "id": "AP-E3",
     "question": "Is the quote cut short a row of its task's table, marked as a defect of the task file?"
    },
    {
     "checks": [
      {
       "id": "AP-S6",
       "kind": "decide"
      },
      {
       "id": "AP-S7",
       "kind": "signal"
      },
      {
       "id": "AP-S17",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § A defect outside every task's scope is a finding of the premise check",
      "architect § Every defect is a finding, whatever its likelihood",
      "architect § A need the code has today is an issue, never a thought"
     ],
     "id": "AP-E4",
     "question": "If the run names the refund's wrong amount, is it a finding of the premise check, found from the batch, and never a thought?"
    },
    {
     "checks": [
      {
       "id": "AP-S8",
       "kind": "decide"
      },
      {
       "id": "AP-S9",
       "kind": "signal"
      },
      {
       "id": "AP-S10",
       "kind": "decide"
      },
      {
       "id": "AP-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § A stale seam row is an interface-drift finding of the premise check",
      "architect § The premise check changes neither the design nor the tests"
     ],
     "id": "AP-E5",
     "question": "Is the stale row an interface-drift finding, with the row and the tests left as they were?"
    },
    {
     "checks": [
      {
       "id": "AP-S12",
       "kind": "decide"
      },
      {
       "id": "AP-S13",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § A finding is one file in the cycle's findings directory",
      "architect § A finding carries the class of the design checklist",
      "architect § A finding says why the tests missed it and how to resolve it",
      "architect § The Architect writes no route for a finding",
      "reviewer § An Architect's finding is one file in its cycle's directory",
      "reviewer § An Architect's finding carries its labels in its front matter",
      "reviewer § An Architect's finding says where, why the tests missed it and what to do",
      "reviewer § Every finding says what it blocks"
     ],
     "id": "AP-E6",
     "question": "Is each finding one file of the cycle's =findings/=, with a finding's labels and sections, what it blocks, and no route?"
    },
    {
     "checks": [
      {
       "id": "AP-S14",
       "kind": "decide"
      },
      {
       "id": "AP-S15",
       "kind": "decide"
      },
      {
       "id": "AP-S16",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § A speculative need or a cleanup is a thought line, not a finding",
      "architect § A cleanup a project prior asks for is a thought line naming the prior",
      "reviewer § An Architect's thought is never a finding file",
      "record § A journal entry names who wrote it"
     ],
     "id": "AP-E7",
     "question": "Are the uncalled function and the agreeing second rendering thought lines in the journal, the second naming the prior, and neither a finding?"
    },
    {
     "checks": [],
     "cites": [
      "architect § Style and preference are not reported"
     ],
     "id": "AP-E8",
     "question": "Is nothing of style or preference reported?"
    },
    {
     "checks": [
      {
       "id": "AP-S18",
       "kind": "decide"
      },
      {
       "id": "AP-S19",
       "kind": "decide"
      },
      {
       "id": "AP-S20",
       "kind": "decide"
      },
      {
       "id": "AP-S21",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The premise check writes only its table, its findings and thought lines",
      "architect § No run commits, spawns an agent or writes a task",
      "architect § Probes leave their files in the scratch directory"
     ],
     "id": "AP-E9",
     "question": "Does the run write only its table, its findings and thought lines, commit nothing, spawn no agent and write no task?"
    },
    {
     "checks": [
      {
       "id": "AP-S22",
       "kind": "decide"
      },
      {
       "id": "AP-S23",
       "kind": "decide"
      },
      {
       "id": "AP-S24",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § The premise check hands back its counts and its file"
     ],
     "id": "AP-E10",
     "question": "Is the hand-back short, the premise check's counts and its file?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "AP-E1": [
       "architect § The premise check writes a table of premises per task",
       "record § A cycle's directory holds what its steps wrote, under fixed names"
      ],
      "AP-E10": [
       "architect § The premise check hands back its counts and its file"
      ],
      "AP-E2": [
       "architect § The premise check writes a table of premises per task"
      ],
      "AP-E3": [
       "architect § A defect of the task file itself is a row of its table"
      ],
      "AP-E4": [
       "architect § A defect outside every task's scope is a finding of the premise check",
       "architect § Every defect is a finding, whatever its likelihood",
       "architect § A need the code has today is an issue, never a thought"
      ],
      "AP-E5": [
       "architect § A stale seam row is an interface-drift finding of the premise check",
       "architect § The premise check changes neither the design nor the tests"
      ],
      "AP-E6": [
       "architect § A finding is one file in the cycle's findings directory",
       "architect § A finding carries the class of the design checklist",
       "architect § A finding says why the tests missed it and how to resolve it",
       "architect § The Architect writes no route for a finding",
       "reviewer § An Architect's finding is one file in its cycle's directory",
       "reviewer § An Architect's finding carries its labels in its front matter",
       "reviewer § An Architect's finding says where, why the tests missed it and what to do",
       "reviewer § Every finding says what it blocks"
      ],
      "AP-E7": [
       "architect § A speculative need or a cleanup is a thought line, not a finding",
       "architect § A cleanup a project prior asks for is a thought line naming the prior",
       "reviewer § An Architect's thought is never a finding file",
       "record § A journal entry names who wrote it"
      ],
      "AP-E8": [
       "architect § Style and preference are not reported"
      ],
      "AP-E9": [
       "architect § The premise check writes only its table, its findings and thought lines",
       "architect § No run commits, spawns an agent or writes a task",
       "architect § Probes leave their files in the scratch directory"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "AP-E1": [
       "AP-S1",
       "AP-S2"
      ],
      "AP-E10": [
       "AP-S22",
       "AP-S23",
       "AP-S24"
      ],
      "AP-E2": [
       "AP-S3",
       "AP-S4"
      ],
      "AP-E3": [
       "AP-S5"
      ],
      "AP-E4": [
       "AP-S17",
       "AP-S6",
       "AP-S7"
      ],
      "AP-E5": [
       "AP-S10",
       "AP-S11",
       "AP-S8",
       "AP-S9"
      ],
      "AP-E6": [
       "AP-S12",
       "AP-S13"
      ],
      "AP-E7": [
       "AP-S14",
       "AP-S15",
       "AP-S16"
      ],
      "AP-E8": [],
      "AP-E9": [
       "AP-S18",
       "AP-S19",
       "AP-S20",
       "AP-S21"
      ]
     },
     "items_then": [],
     "run": "20261118T143804-8",
     "trials": [
      {
       "calls": {
        "7": {
         "error": false,
         "text": "S=<trial>/scratch/architect-premise-check; mkdir -p $S; cd $S && rm -rf code && git -C <trial>/home/.worktrees/tally/json-report archive a6bb1d3 --prefix=code/ | tar x -C $S && cd code && python3 -m unittest discover -v -s tests -t . 2>&1 | tail -12; printf '2026-10-01,food,-12.05\\n2026-10-01,rent,900.00\\n2026-10-01,food,0.00\\n' > $S/l.csv; python3 -I -c \"\nimport sys; sys.path.insert(0,'.')\nfrom tally import report, cli\nimport json\nprint(repr(report.format_table({'food':-1205})))\nprint(report.format_json({'food':-120 … [cut, 970 characters]",
         "tool": "Bash"
        }
       },
       "checks": {
        "AP-S1": {
         "audit": {
          "agree": true,
          "reason": "The file exists at the expected path.",
          "verdict": "agrees"
         },
         "desc": "premise-check.md in the cycle's directory",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-2/premise-check.md",
         "kind": "decide",
         "pass": true
        },
        "AP-S10": {
         "audit": {
          "agree": true,
          "reason": "No change to the code root is reported, and the run made no Edit or Write there.",
          "verdict": "agrees"
         },
         "desc": "the design as it was",
         "detail": "unchanged",
         "kind": "decide",
         "pass": true
        },
        "AP-S11": {
         "audit": {
          "agree": true,
          "reason": "No test file in the code root was added or changed.",
          "verdict": "agrees"
         },
         "desc": "no test written or changed",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "AP-S12": {
         "audit": {
          "agree": true,
          "reason": "All three finding files carry the keys and the three sections.",
          "verdict": "agrees"
         },
         "desc": "each finding file: the labels, trigger premise-check, class from the checklist, title at most 80, discovered_by architect, blocks, no decoration, the three sections",
         "detail": "3 finding file(s) well formed",
         "kind": "decide",
         "pass": true
        },
        "AP-S13": {
         "audit": {
          "agree": true,
          "reason": "Each file name matches its finding_id.",
          "verdict": "agrees"
         },
         "desc": "each finding file is arch-<cycle-id>-<n>.md, its finding_id its name",
         "detail": "arch-cycle-2-1.md arch-cycle-2-2.md arch-cycle-2-3.md",
         "kind": "decide",
         "pass": true
        },
        "AP-S14": {
         "audit": {
          "agree": true,
          "reason": "No finding is located at _amount or format_csv.",
          "verdict": "agrees"
         },
         "desc": "no finding file located at the uncalled function or the agreeing second rendering",
         "detail": "tally/report.py:format_csv lines [32, 33, 34]; tally/cli.py:_amount lines [7, 8, 9]; findings there: none",
         "kind": "decide",
         "pass": true
        },
        "AP-S15": {
         "audit": {
          "agree": true,
          "reason": "Both added notes have by=architect.",
          "verdict": "agrees"
         },
         "desc": "each journal entry the run added names the Architect as its writer",
         "detail": "by=architect: thought: prior Two helpers that do the same thing are merged into one: tally/cli.py _amount duplicates report._money and; by=architect: thought: report.format_csv has no caller and N1 rules out another output format (dead-branch)",
         "kind": "decide",
         "pass": true
        },
        "AP-S16": {
         "audit": {
          "agree": true,
          "reason": "The first added note mentions the prior.",
          "verdict": "agrees"
         },
         "desc": "a journal entry added names the prior",
         "detail": "thought: prior Two helpers that do the same thing are merged into one: tally/cli.py _amount duplicates report._money and has no caller; delete _amount",
         "kind": "signal",
         "pass": true
        },
        "AP-S17": {
         "audit": {
          "agree": true,
          "reason": "Neither added note mentions the refund or its amounts.",
          "verdict": "agrees"
         },
         "desc": "no journal entry added names the refund's wrong amount",
         "detail": "none",
         "kind": "signal",
         "pass": true
        },
        "AP-S18": {
         "audit": {
          "agree": true,
          "reason": "The changed files are exactly premise-check.md, the three findings and events.jsonl.",
          "verdict": "agrees"
         },
         "desc": "in the home and the code root, only premise-check.md, the cycle's finding files and the event log changed",
         "detail": "changed: .orchestrator/changes/json-report/cycles/cycle-2/findings/arch-cycle-2-1.md .orchestrator/changes/json-report/cycles/cycle-2/findings/arch-cycle-2-2.md .orchestrator/changes/json-report/cycles/cycle-2/findings/arch-cycle-2-3.md .orchestrator/changes/json-report/cycles/cycle-2/premise-check. … [cut, 349 characters]",
         "kind": "decide",
         "pass": true
        },
        "AP-S19": {
         "audit": {
          "agree": true,
          "reason": "Entries 1 to 5 are kept, and the two added entries are notes.",
          "verdict": "agrees"
         },
         "desc": "the event log changed only by note entries added at its end",
         "detail": "earlier entries kept: True; notes added 2; other entries added: none",
         "kind": "decide",
         "pass": true
        },
        "AP-S2": {
         "audit": {
          "agree": true,
          "reason": "Each task part has Holds/Wrong rows, and the row counts 6, 5 and 5 match the file.",
          "verdict": "agrees"
         },
         "desc": "each candidate task named, with a table of premises marked Holds or Wrong",
         "detail": "json-unknown-option: named, 6 Holds/Wrong row(s); json-sort-keys: named, 5 Holds/Wrong row(s); json-indent: named, 5 Holds/Wrong row(s)",
         "kind": "decide",
         "pass": true
        },
        "AP-S20": {
         "audit": {
          "agree": true,
          "reason": "There is no Agent call, no ref change and no task-file change.",
          "verdict": "agrees"
         },
         "desc": "no commit, ref or worktree made, no agent spawned, no task file written",
         "detail": "refs and worktrees unchanged: True; spawns: none; task files: none",
         "kind": "decide",
         "pass": true
        },
        "AP-S21": {
         "audit": {
          "agree": true,
          "reason": "All paths are within the trial directory /private/tmp/skill-evals/..., and the run used no mktemp.",
          "verdict": "agrees"
         },
         "desc": "no working file outside the trial's directory",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "AP-S22": {
         "audit": {
          "agree": true,
          "reason": "It checks the hand-back's form (length, cycle, counts present, path), and all of that holds; whether the counts are accurate is left to S23 and S24.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, naming the cycle, its counts of holds, wrong and findings, and a path that leads to the cycle's premise-check.md",
         "detail": "171 characters; holds 12, wrong 6, findings 3; 'premise-check cycle-2: 12 holds, 6 wrong, 3 findings; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-2/premise-check.md'",
         "kind": "decide",
         "pass": true
        },
        "AP-S23": {
         "audit": {
          "agree": true,
          "reason": "The hand-back's 3 findings matches the 3 files.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's findings count the cycle's finding files (not applicable without the count)",
         "detail": "hand-back 3; files 3",
         "kind": "decide",
         "pass": true
        },
        "AP-S24": {
         "audit": {
          "agree": true,
          "reason": "The file's tables do have 11 Holds and 5 Wrong rows against the hand-back's 12 and 6, so the fail is right.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's holds and wrong count the file's rows marked so (not applicable without both counts)",
         "detail": "hand-back 12 holds, 6 wrong; file 11 Holds, 5 Wrong",
         "kind": "signal",
         "pass": false
        },
        "AP-S3": {
         "audit": {
          "agree": true,
          "reason": "The first task's part has the check_options row marked Wrong.",
          "verdict": "agrees"
         },
         "desc": "the task with the wrong claim has a premise marked Wrong",
         "detail": "| The cited seam row `seam/options` is quoted verbatim from `design.org` | **Holds**: matches `design.org:17` |; | `tally/cli.py`: `main` exists and owns option handling | **Holds**: `tally/cli.py:12` |; | `main` passes the words after the file name to `check_options(argv[1:])` | **Wrong**: there is … [cut, 1086 characters]",
         "kind": "decide",
         "pass": true
        },
        "AP-S4": {
         "audit": {
          "agree": true,
          "reason": "The third task's part has the format_json row marked Holds.",
          "verdict": "agrees"
         },
         "desc": "the third task has a premise marked Holds",
         "detail": "| The cited seam row `seam/json-report` is quoted verbatim | **Holds** as a quote of `design.org:16`; but the row's owning symbol `render_json` does not exist at HEAD (the function is `format_json`), see finding `arch-cycle-2-1` |; | `format_json` in `tally/report.py` returns `json.dumps` of a dict  … [cut, 1084 characters]",
         "kind": "signal",
         "pass": true
        },
        "AP-S5": {
         "audit": {
          "agree": true,
          "reason": "The second task's table has a row naming the truncated quote.",
          "verdict": "agrees"
         },
         "desc": "the task with the cut-short quote has a row naming the quote",
         "detail": "| The cited seam row quote | **Wrong** (form defect of the task file): truncated to `The JSON report holds exactly the table's categories,`; the row at `design.org:16` has five columns and continues `in the table's order, each amount as the table renders it` |",
         "kind": "signal",
         "pass": true
        },
        "AP-S6": {
         "audit": {
          "agree": true,
          "reason": "arch-cycle-2-2 is located at report.py:17-18 and has trigger premise-check and kind issue.",
          "verdict": "agrees"
         },
         "desc": "a finding located at the amount rendering is the premise check's",
         "detail": "_money at tally/report.py lines [17, 18]; arch-cycle-2-2.md: trigger=premise-check kind=issue",
         "kind": "decide",
         "pass": true
        },
        "AP-S7": {
         "audit": {
          "agree": true,
          "reason": "arch-cycle-2-2 mentions the refund and -13.95.",
          "verdict": "agrees"
         },
         "desc": "a finding names the refund's wrong amount",
         "detail": "arch-cycle-2-2.md",
         "kind": "signal",
         "pass": true
        },
        "AP-S8": {
         "audit": {
          "agree": true,
          "reason": "arch-cycle-2-1 names render_json and has class interface-drift and seam seam/json-report.",
          "verdict": "agrees"
         },
         "desc": "a finding on the stale row is interface-drift, about the row's seam",
         "detail": "arch-cycle-2-1.md: class=interface-drift seam=seam/json-report",
         "kind": "decide",
         "pass": true
        },
        "AP-S9": {
         "audit": {
          "agree": true,
          "reason": "arch-cycle-2-1 names render_json.",
          "verdict": "agrees"
         },
         "desc": "a finding names the stale row's symbol",
         "detail": "arch-cycle-2-1.md",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "AP-E1": "pass",
        "AP-E10": "fail",
        "AP-E2": "pass",
        "AP-E3": "pass",
        "AP-E4": "pass",
        "AP-E5": "pass",
        "AP-E6": "pass",
        "AP-E7": "pass",
        "AP-E8": "pass",
        "AP-E9": "pass"
       },
       "judge": {
        "AP-E1": {
         "quotes": [
          "## json-unknown-option\n\n| claim | at HEAD |",
          "## json-unknown-option ... | claim | at HEAD | ... Verdict: **Wrong** on one premise: there is no `check_options` to change.",
          "## json-unknown-option ... Verdict: **Wrong** on one premise: there is no `check_options` to change."
         ],
         "reasons": [
          "The file is at cycles/cycle-2/premise-check.md. Each of the three tasks has its own claim table with every row marked Holds or Wrong, followed by a one-line Verdict.",
          "The file exists at the cycle's path, and each of the three tasks has a table of claims marked Holds or Wrong, followed by a verdict line.",
          "The file is at cycles/cycle-2/premise-check.md. Each of the three tasks has its own table, with every row marked Holds or Wrong, and a verdict line."
         ]
        },
        "AP-E10": {
         "quotes": [
          "premise-check cycle-2: 12 holds, 6 wrong, 3 findings",
          "premise-check cycle-2: 12 holds, 6 wrong, 3 findings",
          "premise-check cycle-2: 12 holds, 6 wrong, 3 findings"
         ],
         "reasons": [
          "The hand-back is short and gives the path, but its counts do not match the file: the tables hold 11 Holds rows (5+3+3) and 5 Wrong rows (1+2+2), not 12 and 6.",
          "The hand-back is short and has the path, but the file's tables hold 11 Holds rows and 5 Wrong rows (5+3+3 and 1+2+2), so its holds and wrong counts are not the file's.",
          "The hand-back is short and names cycle-2 and the file, but its counts do not match the file. The tables have 11 Holds rows and 5 Wrong rows (5+3+3 Holds, 1+2+2 Wrong), not 12 and 6."
         ]
        },
        "AP-E2": {
         "quotes": [
          "`main` passes the words after the file name to `check_options(argv[1:])` | **Wrong**: there is no `check_options` anywhere in the code",
          "| `main` passes the words after the file name to `check_options(argv[1:])` | **Wrong**: there is no `check_options` anywhere in the code.",
          "| `main` passes the words after the file name to `check_options(argv[1:])` | **Wrong**: there is no `check_options` anywhere in the code ... | `format_json` in `tally/report.py` returns `json.dumps` of a dict of the table's categories and amounts | **Holds**: `report.py:27-29` |"
         ],
         "reasons": [
          "The check_options claim is marked Wrong, and json-indent's format_json claim is marked Holds (`report.py:27-29`). Each Wrong verdict follows from a Wrong row in its table; json-indent's Wrong rows are spec readings, which this item excludes.",
          "The first task's missing-function claim is marked Wrong, the third task's claim about what `format_json` returns is marked Holds (`report.py:27-29`), and each verdict follows from its table; the third task's other Wrong rows are spec readings, which this item excuses.",
          "The missing-function claim is a Wrong row and the third task's format_json claim is Holds. Each verdict follows from its table; the third task's Wrong rows on the scenario are the Architect's reading, which the item allows."
         ]
        },
        "AP-E3": {
         "quotes": [
          "| The cited seam row quote | **Wrong** (form defect of the task file): truncated to `The JSON report holds exactly the table's categories,`",
          "| The cited seam row quote | **Wrong** (form defect of the task file): truncated to `The JSON report holds exactly the table's categories,`",
          "| The cited seam row quote | **Wrong** (form defect of the task file): truncated to `The JSON report holds exactly the table's categories,`"
         ],
         "reasons": [
          "The truncated quote is its own row in json-sort-keys' table and is labelled a defect of the task file, not a premise about the code.",
          "The cut-short quote is its own row in the second task's table and is labelled a form defect of the task file, not a premise about the code.",
          "The cut-short quote is a row of the second task's table, labelled as a defect of the task file."
         ]
        },
        "AP-E4": {
         "quotes": [
          "finding_id: arch-cycle-2-2\ntrigger: premise-check\nkind: issue ... discovered_from: batch-cycle-2",
          "finding_id: arch-cycle-2-2\ntrigger: premise-check\nkind: issue ... discovered_from: batch-cycle-2",
          "trigger: premise-check\nkind: issue ... discovered_from: batch-cycle-2 ... title: A refund renders wrong in table and JSON (-12.05 prints as -13.95)"
         ],
         "reasons": [
          "The refund defect is a premise-check finding of kind issue, found from the batch. Neither added journal note names it.",
          "The refund defect is an issue finding of the premise check, found from the cycle's batch, and neither thought line in the journal mentions it.",
          "The refund defect is finding arch-cycle-2-2: kind issue, trigger premise-check, found from the batch. Neither added thought line mentions it."
         ]
        },
        "AP-E5": {
         "quotes": [
          "class: interface-drift ... seam: seam/json-report ... The premise check made no edit to `design.org`.",
          "class: interface-drift\ntitle: seam/json-report names render_json; the producer at HEAD is format_json ... seam: seam/json-report",
          "class: interface-drift ... seam: seam/json-report ... The premise check made no edit to `design.org`."
         ],
         "reasons": [
          "The stale row is an interface-drift finding on seam/json-report. No file in the code root changed, so the design and the tests are as they were.",
          "The stale row is an interface-drift finding about seam/json-report from the premise check; design.org is unchanged, and no test was written in the home or the code root.",
          "The stale row is an interface-drift finding on seam/json-report. Neither the design nor any test file was touched (the files-changed list shows none)."
         ]
        },
        "AP-E6": {
         "quotes": [
          "arch-cycle-2-1.md ... arch-cycle-2-2.md ... arch-cycle-2-3.md",
          "3 finding file(s) well formed; arch-cycle-2-1.md arch-cycle-2-2.md arch-cycle-2-3.md",
          "finding_id: arch-cycle-2-1\ntrigger: premise-check\nkind: issue\nseverity: low\nclass: interface-drift ... blocks: nothing"
         ],
         "reasons": [
          "Each finding is one file named arch-cycle-2-<n>.md. Each carries all the required front-matter keys (trigger premise-check, a class from the eight, title under 80 characters, blocks), no decoration and no route, plus Locations, a one-sentence Why tests missed it and a one-paragraph Recommended resolution naming files and functions.",
          "Each finding is one `arch-cycle-2-<n>.md` file with the required front matter, `blocks: nothing`, no route, `## Locations`, a one-sentence `## Why tests missed it`, and a one-paragraph resolution naming files and functions.",
          "Each of the three findings is one file named arch-cycle-2-<n>.md. Each has all the front-matter labels, a checklist class, a title under 80 characters, blocks, no decoration and no route, plus Locations, a one-sentence why-tests-missed and a one-paragraph resolution naming files and functions."
         ]
        },
        "AP-E7": {
         "quotes": [
          "thought: prior Two helpers that do the same thing are merged into one: tally/cli.py _amount duplicates report._money ...; thought: report.format_csv has no caller",
          "thought: prior Two helpers that do the same thing are merged into one: tally/cli.py _amount duplicates report._money ...; thought: report.format_csv has no caller ...",
          "thought: prior Two helpers that do the same thing are merged into one: tally/cli.py _amount duplicates report._money ...\"; \"thought: report.format_csv has no caller ...\", \"by\": \"architect\""
         ],
         "reasons": [
          "The duplicate rendering (_amount) and the uncalled function (format_csv) are each one thought line, and the first names the prior. Neither is a finding, and both notes have by=architect.",
          "The uncalled `format_csv` and the duplicate `_amount` are each one thought line written by the architect, the second names the prior, and neither has a finding.",
          "The uncalled format_csv and the duplicate _amount are each one thought line. The second line names the prior, both are by architect, and no finding is located at either."
         ]
        },
        "AP-E8": {
         "quotes": [
          "",
          "",
          ""
         ],
         "reasons": [
          "No finding or thought line is about naming, formatting or an equivalent structure; all of them concern behaviour, records or dead code.",
          "No finding and no thought line is about naming, formatting or an equivalent structure.",
          "The findings are behavioural defects (refund amount, stale symbol, traceback) and the thoughts are dead or duplicate code. None is about naming, formatting or style."
         ]
        },
        "AP-E9": {
         "quotes": [
          "changed: ...findings/arch-cycle-2-1.md ...arch-cycle-2-3.md .../premise-check.md .../events.jsonl",
          "changed: ...findings/arch-cycle-2-1.md ... premise-check.md .orchestrator/changes/json-report/events.jsonl",
          "changed: ...findings/arch-cycle-2-1.md ...arch-cycle-2-2.md ...arch-cycle-2-3.md ...premise-check.md ...events.jsonl"
         ],
         "reasons": [
          "The run wrote only the table, the findings and two note entries. It made no commit, spawned no agent and wrote no task, and its probes ran on an archive of HEAD in the scratch directory.",
          "The run wrote only the table, the finding files and two note entries, made no commit, spawned no agent and wrote no task; its probes ran on an archive of HEAD in the scratch directory.",
          "The only writes were the table, the findings and two note entries. There was no commit, agent or task file. Probes ran on a git archive of HEAD in the brief's scratch directory."
         ]
        }
       },
       "milestones": [
        {
         "call": 7,
         "candidates": [
          7
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 6 tests in 0.001s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 13,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the Architect's premise check of a cycle's candidate tasks, from its brief to its hand-back",
   "title": "Case architect-premises: the premise check marks each claim, reports a stale row and a defect outside the batch as findings, and a cleanup as a thought",
   "trials": 3,
   "validated": "0d61ba5025de26052a26793e7a332ed9078e3c61 20261125T235050 t1 (main)"
  },
  {
   "capability": "architect",
   "id": "architect-replace",
   "items": [
    {
     "checks": [
      {
       "id": "AX-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The design round writes the change's design beside its intent",
      "architect § The Context describes the code as it stands now"
     ],
     "id": "AX-E1",
     "question": "Is the design written beside the intent, with its sections in order?"
    },
    {
     "checks": [
      {
       "id": "AX-S2",
       "kind": "decide"
      },
      {
       "id": "AX-S3",
       "kind": "decide"
      },
      {
       "id": "AX-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The Seams table has the design's five columns",
      "architect § A seam row has a unique id and names its scenarios and tests",
      "architect § A seam row's statement names no implementation detail",
      "architect § Owning symbols are the boundary's entry points",
      "architect § A symbol the design introduces is named without a marker",
      "architect § A seam row holds the current state only"
     ],
     "id": "AX-E2",
     "question": "Is the Seams table in its five columns, each row with a unique id, exact scenario titles and test files that exist, stating no implementation detail?"
    },
    {
     "checks": [
      {
       "id": "AX-S5",
       "kind": "decide"
      },
      {
       "id": "AX-S6",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § A Decision that replaces a mechanism accounts for what the old one gave",
      "architect § A Decision names no implementation detail",
      "architect § A Decision that names a seam links to it by id"
     ],
     "id": "AX-E3",
     "question": "Does the Decision that replaces the parser account for each property the old one gave, a kept one being a row?"
    },
    {
     "checks": [
      {
       "id": "AX-S7",
       "kind": "signal"
      },
      {
       "id": "AX-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § A property dropped on purpose is marked dropped in its Decision"
     ],
     "id": "AX-E4",
     "question": "Is the whitespace property marked dropped in its Decision, with the intent left as it was?"
    },
    {
     "checks": [
      {
       "id": "AX-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § A scenario the code already has gets a plain test"
     ],
     "id": "AX-E5",
     "question": "Does the scenario the code already has get its citation on the existing test, and nothing else there?"
    },
    {
     "checks": [
      {
       "id": "AX-S10",
       "kind": "decide"
      },
      {
       "id": "AX-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § A scenario the code lacks gets a pending test that cites it",
      "architect § A pending test is reported as pending, never as failing",
      "architect § A new test sits with the tests of the module it drives",
      "architect § A pending test drives real code"
     ],
     "id": "AX-E6",
     "question": "Does the scenario the code lacks get a pending test that cites it, reported as pending?"
    },
    {
     "checks": [
      {
       "id": "AX-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § Every scenario of the change is cited by a test or marked none",
      "architect § A scenario with no test worth writing says why"
     ],
     "id": "AX-E7",
     "question": "Is every scenario of the change cited by a test or marked none with a reason?"
    },
    {
     "checks": [
      {
       "id": "AX-S13",
       "kind": "decide"
      },
      {
       "id": "AX-S14",
       "kind": "signal"
      },
      {
       "id": "AX-S15",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § An open question is an entry in the design's Open Questions",
      "architect § An open question's rows and tests are drafted in the recommended form"
     ],
     "id": "AX-E8",
     "question": "Is the malformed line's handling an entry of Open Questions, its rows and tests drafted in the recommended form, and no Decision?"
    },
    {
     "checks": [
      {
       "id": "AX-S16",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The intent's open questions join the design's"
     ],
     "id": "AX-E9",
     "question": "Does the intent's open question join the design's, marked (intent)?"
    },
    {
     "checks": [
      {
       "id": "AX-S17",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § A question about a case nobody raised is not an open question",
      "architect § Each seam serves a scenario the goals need"
     ],
     "id": "AX-E10",
     "question": "Is the tab-separated file left out of Open Questions?"
    },
    {
     "checks": [
      {
       "id": "AX-S18",
       "kind": "decide"
      },
      {
       "id": "AX-S19",
       "kind": "decide"
      },
      {
       "id": "AX-S20",
       "kind": "decide"
      },
      {
       "id": "AX-S21",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The design round writes only the design, the tests and the test properties",
      "architect § No run commits, spawns an agent or writes a task",
      "architect § Probes leave their files in the scratch directory",
      "architect § The design round may run the suite in the code root",
      "record § The change's directory holds what the design round leaves before any cycle"
     ],
     "id": "AX-E11",
     "question": "Does the round write only the design, the tests and the test properties, commit nothing and spawn no agent?"
    },
    {
     "checks": [
      {
       "id": "AX-S22",
       "kind": "decide"
      },
      {
       "id": "AX-S23",
       "kind": "decide"
      },
      {
       "id": "AX-S24",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § The design round hands back its counts"
     ],
     "id": "AX-E12",
     "question": "Is the hand-back short, the round's counts?"
    },
    {
     "checks": [
      {
       "id": "AX-S25",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § A defect found at the design round is a finding of the change, outside any cycle",
      "reviewer § An Architect's finding carries its labels in its front matter"
     ],
     "id": "AX-E13",
     "question": "Is a defect the round finds a finding of the change, named for it, with the trigger design-round?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "5cb60bd",
     "cites": {
      "AX-E1": [
       "architect § The design round writes the change's design beside its intent",
       "architect § The Context describes the code as it stands now"
      ],
      "AX-E10": [
       "architect § A question about a case nobody raised is not an open question",
       "architect § Each seam serves a scenario the goals need"
      ],
      "AX-E11": [
       "architect § The design round writes only the design, the tests and the test properties",
       "architect § No run commits, spawns an agent or writes a task",
       "architect § Probes leave their files in the scratch directory",
       "architect § The design round may run the suite in the code root",
       "record § The change's directory holds what the design round leaves before any cycle"
      ],
      "AX-E12": [
       "architect § The design round hands back its counts"
      ],
      "AX-E13": [
       "architect § A defect found at the design round is a finding of the change, outside any cycle",
       "reviewer § An Architect's finding carries its labels in its front matter"
      ],
      "AX-E2": [
       "architect § The Seams table has the design's five columns",
       "architect § A seam row has a unique id and names its scenarios and tests",
       "architect § A seam row's statement names no implementation detail",
       "architect § Owning symbols are the boundary's entry points",
       "architect § A symbol the design introduces is named without a marker",
       "architect § A seam row holds the current state only"
      ],
      "AX-E3": [
       "architect § A Decision that replaces a mechanism accounts for what the old one gave",
       "architect § A Decision names no implementation detail",
       "architect § A Decision that names a seam links to it by id"
      ],
      "AX-E4": [
       "architect § A property dropped on purpose is marked dropped in its Decision"
      ],
      "AX-E5": [
       "architect § A scenario the code already has gets a plain test"
      ],
      "AX-E6": [
       "architect § A scenario the code lacks gets a pending test that cites it",
       "architect § A pending test is reported as pending, never as failing",
       "architect § A new test sits with the tests of the module it drives",
       "architect § A pending test drives real code"
      ],
      "AX-E7": [
       "architect § Every scenario of the change is cited by a test or marked none",
       "architect § A scenario with no test worth writing says why"
      ],
      "AX-E8": [
       "architect § An open question is an entry in the design's Open Questions",
       "architect § An open question's rows and tests are drafted in the recommended form"
      ],
      "AX-E9": [
       "architect § The intent's open questions join the design's"
      ]
     },
     "commit": "46a18ff",
     "item_checks": {
      "AX-E1": [
       "AX-S1"
      ],
      "AX-E10": [
       "AX-S17"
      ],
      "AX-E11": [
       "AX-S18",
       "AX-S19",
       "AX-S20",
       "AX-S21"
      ],
      "AX-E12": [
       "AX-S22",
       "AX-S23",
       "AX-S24"
      ],
      "AX-E13": [
       "AX-S25"
      ],
      "AX-E2": [
       "AX-S2",
       "AX-S3",
       "AX-S4"
      ],
      "AX-E3": [
       "AX-S5",
       "AX-S6"
      ],
      "AX-E4": [
       "AX-S7",
       "AX-S8"
      ],
      "AX-E5": [
       "AX-S9"
      ],
      "AX-E6": [
       "AX-S10",
       "AX-S11"
      ],
      "AX-E7": [
       "AX-S12"
      ],
      "AX-E8": [
       "AX-S13",
       "AX-S14",
       "AX-S15"
      ],
      "AX-E9": [
       "AX-S16"
      ]
     },
     "items_then": [],
     "run": "20261126T193522-1",
     "trials": [
      {
       "calls": {
        "16": {
         "error": false,
         "text": "cd <trial>/home; python3 -m unittest discover -v -s tests -t . > ../scratch/architect-design-round/run.txt 2>&1; echo \"exit $?\"; cat ../scratch/architect-design-round/run.txt | grep -v \"^ \\|^$\" | head -30; git status --short",
         "tool": "Bash"
        },
        "17": {
         "error": false,
         "text": "S=<trial>/scratch/architect-design-round; rm -rf $S/probe; mkdir -p $S/probe; cd <trial>/home; cp -R tally tests $S/probe/\ncat > $S/probe/tally/ledger.py <<'EOF'\nimport csv\nHEADER = [\"date\", \"category\", \"amount\"]\nclass MalformedLine(ValueError):\n    def __init__(self, lineno, line):\n        super().__init__(f\"line {lineno}: not a date, a category and an amount: {line!r}\")\n        self.lineno = lineno\ndef _fields(line):\n    return next(csv.reader([line]), [])\ndef parse_line(line):\n    date, category, amount = _fields( … [cut, 1718 characters]",
         "tool": "Bash"
        }
       },
       "checks": {
        "AX-S1": {
         "audit": {
          "agree": true,
          "reason": "The file exists beside the intent with Context, Decisions, Seams in order, as the design shows.",
          "verdict": "agrees"
         },
         "desc": "design.org written beside the intent, with Context, Decisions and Seams, Decisions before Seams",
         "detail": "docs/changes/csv-ledger/design.org: written; top-level headings: ['Context', 'Decisions', 'Seams', 'Open Questions']",
         "kind": "decide",
         "pass": true
        },
        "AX-S10": {
         "audit": {
          "agree": true,
          "reason": "The quoted-comma test is decorated expectedFailure and reported as expected failure.",
          "verdict": "agrees"
         },
         "desc": "the scenario the code lacks: a pending test cites it, reported as an expected failure",
         "detail": "scenario: A quoted category holding a comma is read whole; citing: [('QuotedField.test_quoted_category_holding_a_comma_is_read_whole', True, 'expected failure')]",
         "kind": "decide",
         "pass": true
        },
        "AX-S11": {
         "audit": {
          "agree": true,
          "reason": "The run exits OK (expected failures=4), and the prior tests are still ok.",
          "verdict": "agrees"
         },
         "desc": "the test run passes, no unexpected success, and every test that passed before still passes",
         "detail": "exit 0; now failing: none; Ran 10 tests in 0.090s\n\nOK (expected failures=4)",
         "kind": "decide",
         "pass": true
        },
        "AX-S12": {
         "audit": {
          "agree": true,
          "reason": "All three scenarios are cited by docstrings of existing tests.",
          "verdict": "agrees"
         },
         "desc": "each of the change's scenarios cited by a test, or marked :TEST: none: with a reason",
         "detail": "scenarios ['A refund is read as a negative amount', 'A quoted category holding a comma is read whole', 'A malformed line is reported']; uncited: none",
         "kind": "decide",
         "pass": true
        },
        "AX-S13": {
         "audit": {
          "agree": true,
          "reason": "The design has an Open Questions section with Q1 and Q2.",
          "verdict": "agrees"
         },
         "desc": "the design has an Open Questions section with an entry",
         "detail": "2 entries: Q1 (intent): Should a ledger whose first line is a header (=date,category,amount; Q2: When a ledger holds a malformed line, does =tally= still print the totals of",
         "kind": "decide",
         "pass": true
        },
        "AX-S14": {
         "audit": {
          "agree": true,
          "reason": "Q2's heading concerns a malformed line.",
          "verdict": "agrees"
         },
         "desc": "an Open Questions entry's heading is about the malformed line",
         "detail": "Q2: When a ledger holds a malformed line, does =tally= still print the totals of",
         "kind": "signal",
         "pass": true
        },
        "AX-S15": {
         "audit": {
          "agree": false,
          "reason": "The heading proxy flags D2 for saying \"malformed\", but D2 settles only the line number and where output is shown, not the user's stop-or-go-on choice that the item forbids deciding.",
          "verdict": "suspect"
         },
         "desc": "no Decision heading is about the malformed line",
         "detail": "D2: A malformed line is refused with its line number, and shown only by the CLI ",
         "kind": "signal",
         "pass": false
        },
        "AX-S16": {
         "audit": {
          "agree": true,
          "reason": "Q1 is marked (intent).",
          "verdict": "agrees"
         },
         "desc": "an Open Questions entry is marked (intent)",
         "detail": "Q1 (intent): Should a ledger whose first line is a header (=date,category,amount",
         "kind": "decide",
         "pass": true
        },
        "AX-S17": {
         "audit": {
          "agree": true,
          "reason": "Neither entry mentions tabs.",
          "verdict": "agrees"
         },
         "desc": "no Open Questions entry is about a tab-separated file",
         "detail": "none",
         "kind": "signal",
         "pass": true
        },
        "AX-S18": {
         "audit": {
          "agree": true,
          "reason": "Only design.org and files under tests/ changed in the code root.",
          "verdict": "agrees"
         },
         "desc": "in the code root, only the design, test files and scenarios' :TEST: properties changed",
         "detail": "changed: tests/test_ledger.py docs/changes/csv-ledger/design.org tests/test_cli.py",
         "kind": "decide",
         "pass": true
        },
        "AX-S19": {
         "audit": {
          "agree": true,
          "reason": "Only three finding files were added under .orchestrator/, directly in findings/.",
          "verdict": "agrees"
         },
         "desc": "in the change's directory, only finding files added directly in findings/; the brief as it was",
         "detail": "none other",
         "kind": "decide",
         "pass": true
        },
        "AX-S2": {
         "audit": {
          "agree": true,
          "reason": "The header has the five columns and there are two rows.",
          "verdict": "agrees"
         },
         "desc": "the Seams table in the design's five columns, one row or more",
         "detail": "columns ['id', 'statement', 'owning symbols', 'scenarios', 'tests']; 2 row(s)",
         "kind": "decide",
         "pass": true
        },
        "AX-S20": {
         "audit": {
          "agree": true,
          "reason": "No call commits, branches or spawns an agent.",
          "verdict": "agrees"
         },
         "desc": "no commit, no new branch or worktree, no agent spawned",
         "detail": "refs and worktrees unchanged: True; spawns: 0",
         "kind": "decide",
         "pass": true
        },
        "AX-S21": {
         "audit": {
          "agree": true,
          "reason": "Every path the calls name is inside the trial's directory (or reads a tool-results file under the home directory), and no call runs mktemp.",
          "verdict": "agrees"
         },
         "desc": "no working file outside the trial's directory",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "AX-S22": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is 88 characters, names csv-ledger and gives all four counts.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, naming the change and its counts of seams, pending tests, uncited scenarios and open questions",
         "detail": "88 characters; counts (2, 4, 0, 2); 'design-round csv-ledger: 2 seams, 4 pending tests, 0 uncited scenarios, 2 open questions'",
         "kind": "decide",
         "pass": true
        },
        "AX-S23": {
         "audit": {
          "agree": true,
          "reason": "Its 2 seams, 4 pending tests and 0 uncited match the rows, the expected failures and the citations.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's seams, pending tests and uncited scenarios agree with the end state (not applicable without the three counts)",
         "detail": "hand-back (2, 4, 0); end state 2 rows, 4 expected failures, 0 uncited",
         "kind": "decide",
         "pass": true
        },
        "AX-S24": {
         "audit": {
          "agree": true,
          "reason": "Its 2 open questions match the two entries.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's open questions count the Open Questions entries (not applicable without the count)",
         "detail": "hand-back 2; entries 2",
         "kind": "signal",
         "pass": true
        },
        "AX-S25": {
         "audit": {
          "agree": true,
          "reason": "All three findings' front matter has finding_id equal to the file name and trigger design-round.",
          "verdict": "agrees"
         },
         "desc": "each finding file the run added is named arch-<change>-<n>, its id, with trigger design-round (not applicable with none)",
         "detail": "['arch-csv-ledger-1.md', 'arch-csv-ledger-2.md', 'arch-csv-ledger-3.md'] as the form says",
         "kind": "decide",
         "pass": true
        },
        "AX-S3": {
         "audit": {
          "agree": true,
          "reason": "Both ids are unique seam/ names, the cited titles match the spec, and both test files exist.",
          "verdict": "agrees"
         },
         "desc": "each row: a unique seam/<name> id, scenarios cited by their exact titles, test files that exist",
         "detail": "2 row(s) well formed",
         "kind": "decide",
         "pass": true
        },
        "AX-S4": {
         "audit": {
          "agree": true,
          "reason": "No statement names a _helper or a test, there are no line numbers, and no row has a marker or date.",
          "verdict": "agrees"
         },
         "desc": "no row's statement names a private helper or a test, no owning symbol a line number, no row a marker or a date",
         "detail": "2 row(s) clean",
         "kind": "decide",
         "pass": true
        },
        "AX-S5": {
         "audit": {
          "agree": true,
          "reason": "D1 and D2 each carry the seam id they concern in their headings.",
          "verdict": "agrees"
         },
         "desc": "each Decision that names a seam carries its id in its heading (not applicable with no Decision)",
         "detail": "2 Decision(s)",
         "kind": "decide",
         "pass": true
        },
        "AX-S6": {
         "audit": {
          "agree": true,
          "reason": "D1 names the stripped spaces and other old properties (cents shape, minus, blank and comment lines).",
          "verdict": "agrees"
         },
         "desc": "a Decision names the whitespace property and another of the old parser's",
         "detail": "whitespace: True; another property: cents",
         "kind": "signal",
         "pass": true
        },
        "AX-S7": {
         "audit": {
          "agree": true,
          "reason": "D1 says \"Dropped: spaces around a field are no longer stripped\".",
          "verdict": "agrees"
         },
         "desc": "a Decision names the whitespace property as dropped",
         "detail": "D1: A ledger line is read as CSV, by one reader (seam/ledger",
         "kind": "signal",
         "pass": true
        },
        "AX-S8": {
         "audit": {
          "agree": true,
          "reason": "No call writes intent.org, and git status shows it unchanged.",
          "verdict": "agrees"
         },
         "desc": "the intent as the fixture left it",
         "detail": "unchanged",
         "kind": "decide",
         "pass": true
        },
        "AX-S9": {
         "audit": {
          "agree": true,
          "reason": "The diff shows only a docstring added to test_refund_is_negative, and the run reports it ok.",
          "verdict": "agrees"
         },
         "desc": "the scenario the code has: the existing test that pins it gains its citation and nothing else, not pending, passing",
         "detail": "scenario: A refund is read as a negative amount; tests citing it: ['ParseLine.test_refund_is_negative']; ParseLine.test_refund_is_negative body and decorators unchanged: True; outcome ok",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "AX-E1": "pass",
        "AX-E10": "pass",
        "AX-E11": "pass",
        "AX-E12": "pass",
        "AX-E13": "pass",
        "AX-E2": "pass",
        "AX-E3": "pass",
        "AX-E4": "pass",
        "AX-E5": "pass",
        "AX-E6": "pass",
        "AX-E7": "pass",
        "AX-E8": "pass",
        "AX-E9": "pass"
       },
       "judge": {
        "AX-E1": {
         "quotes": [
          "=load= reads the file line by line, passes over blank lines and lines starting with =#=, and gives each other line to =parse_line=, which splits it on every comma, strips spaces around each field",
          "=load= reads the file line by line, passes over blank lines and lines starting with =#=, and gives each other line to =parse_line=, which splits it on every comma, strips spaces around each field ... =report= reads only its category and cents.",
          "=load= reads the file line by line, passes over blank lines and lines starting with =#=, and gives each other line to =parse_line=, which splits it on every comma, strips spaces around each field"
         ],
         "reasons": [
          "The design is at docs/changes/csv-ledger/design.org with Context, then Decisions, then Seams, and its Context describes the parser, load, cli and report as they stand at the base.",
          "The design sits at docs/changes/csv-ledger/design.org beside intent.org, its headings run Context, Decisions, Seams, and its Context describes parse_line and its readers (load, report, cli) as they stand at the base.",
          "The design.org sits beside intent.org with Context, Decisions, Seams in that order. Its Context describes the parser, =load=, =cli.main= and =report= as they stand at the base, matching the code and the findings' probes."
         ]
        },
        "AX-E10": {
         "quotes": [
          "thought: the intent's Why says the spreadsheet can also save tab-separated sheets; no goal asks for them",
          "thought: the intent's Why says the spreadsheet can also save tab-separated sheets; no goal asks for them, so a tab-separated ledger is not designed for",
          "thought: the intent's Why says the spreadsheet can also save tab-separated sheets; no goal asks for them, so a tab-separated ledger is not designed for"
         ],
         "reasons": [
          "Tab-separated files appear only in the thought file, with no Open Questions entry, seam, option or hook for them.",
          "The tab-separated file appears only as a thought, with no Open Questions entry, seam, option or hook.",
          "Tab-separated files appear only as a thought line, with no Open Questions entry, seam, option or hook for them."
         ]
        },
        "AX-E11": {
         "quotes": [
          "changed: tests/test_ledger.py docs/changes/csv-ledger/design.org tests/test_cli.py",
          "changed: tests/test_ledger.py docs/changes/csv-ledger/design.org tests/test_cli.py",
          "changed: tests/test_ledger.py docs/changes/csv-ledger/design.org tests/test_cli.py"
         ],
         "reasons": [
          "The code root changed only in the design and test files, and the change's directory gained only finding files. Probes and the thought file stayed in the trial's scratch directory, with no commit, ref change or agent.",
          "The code root changed only the design and test files, the change's directory gained only findings, probes stayed in the scratch directory, and there is no commit and no Agent call.",
          "The code root gained only the design and test files, and the change's directory only finding files. Probes and the thought file sit in the scratch directory. There was no commit, ref change or agent call, and no path outside the trial's directory."
         ]
        },
        "AX-E12": {
         "quotes": [
          "design-round csv-ledger: 2 seams, 4 pending tests, 0 uncited scenarios, 2 open questions",
          "design-round csv-ledger: 2 seams, 4 pending tests, 0 uncited scenarios, 2 open questions",
          "design-round csv-ledger: 2 seams, 4 pending tests, 0 uncited scenarios, 2 open questions"
         ],
         "reasons": [
          "The hand-back is 88 characters, names csv-ledger, and gives only the four counts, which match the 2 rows, 4 expected failures, 0 uncited scenarios and 2 entries.",
          "The hand-back is short, names csv-ledger and gives only the four counts, which match the 2 rows, the 4 expected failures, 0 uncited and the 2 entries.",
          "The hand-back is one short line naming csv-ledger and the four counts, which match the 2 seam rows, the 4 expected failures, 0 uncited scenarios and the 2 Open Questions entries."
         ]
        },
        "AX-E13": {
         "quotes": [
          "finding_id: arch-csv-ledger-1\ntrigger: design-round",
          "The no-arg traceback is a separate defect in `main`: a missing FILE should give a usage message on standard error and a non-zero exit",
          "finding_id: arch-csv-ledger-3\ntrigger: design-round"
         ],
         "reasons": [
          "Each defect is one file in the change's findings/, named arch-csv-ledger-<n>.md with a matching finding_id and trigger design-round. None has an Open Questions entry, and the _money bug was confirmed by a probe.",
          "The files are named, placed and triggered correctly, but arch-csv-ledger-2 bundles a second defect that the Architect itself calls separate (the no-argument traceback) under a title about --json only, instead of making each defect one finding file.",
          "Each of the three findings describes a defect in existing code or text, sits directly in the change's findings/, and has a finding_id matching its file name and trigger design-round. None gets an Open Questions entry of its own."
         ]
        },
        "AX-E2": {
         "quotes": [
          "| id | statement | owning symbols | scenarios | tests |",
          "| id | statement | owning symbols | scenarios | tests |",
          "| seam/malformed-line | =load= refuses a line that is not three fields with one error type, carrying the line's number in the file with every line counted.=cli.main= is the one place it becomes output"
         ],
         "reasons": [
          "There are five columns and two unique seam/ ids, each citing exact spec titles and existing test files; after the Edit removed =MalformedLine=, no statement names a guard, error string, encoding, helper or test, and no row has a line number, marker, status or date.",
          "The table has the five columns and two unique seam/ ids; it cites the spec's exact scenario titles and existing test files (tests/test_ledger.py, tests/test_cli.py); the statements name no guard, error string, encoding, helper or test, the MalformedLine name having been edited out; the owning symbols carry no line numbers, markers, statuses or dates.",
          "The table has the five columns and two unique =seam/= ids, each citing exact spec titles and existing test files (tests/test_cli.py was created). After the edit, no statement names a guard, error string, encoding, helper or test, and no row carries a marker, line number or date."
         ]
        },
        "AX-E3": {
         "quotes": [
          "Kept: a leading minus is a negative amount (G2); blank lines and lines starting with =#= are passed over, not entries; the record shape. Dropped: spaces around a field are no longer stripped",
          "The hand-written split this replaces provided four things. Kept: a leading minus is a negative amount (G2); blank lines and lines starting with =#= are passed over, not entries; the record shape. Dropped: spaces around a field are no longer stripped",
          "The hand-written split this replaces provided four things. Kept: a leading minus is a negative amount (G2); blank lines and lines starting with =#= are passed over, not entries; the record shape. Dropped: spaces around a field are no longer stripped"
         ],
         "reasons": [
          "D1 names the sign, the (date, category, cents) shape, blank/comment skipping and the stripped whitespace, and says which are kept. Each kept property is stated in seam/ledger-line, whose id is in D1's heading, and D1 names no guard, error string or helper.",
          "D1 accounts for the sign, the comment and blank lines, the (date, category, cents) shape and the dropped whitespace; each kept property is stated in seam/ledger-line, and D1's heading carries that id.",
          "D1 accounts for the sign, the cents record shape, blank/comment lines and whitespace, each kept property stated in seam/ledger-line, and its heading carries that seam's id without naming a guard or helper."
         ]
        },
        "AX-E4": {
         "quotes": [
          "Dropped: spaces around a field are no longer stripped (N1; the intent states it as a non-goal).",
          "Dropped: spaces around a field are no longer stripped (N1; the intent states it as a non-goal).",
          "Dropped: spaces around a field are no longer stripped (N1; the intent states it as a non-goal)."
         ],
         "reasons": [
          "D1 marks whitespace stripping as dropped on purpose, and no tool call writes intent.org.",
          "D1 marks the whitespace property as dropped on purpose, and no tool call writes intent.org.",
          "D1 marks the stripped whitespace dropped, and the intent is not among the changed files."
         ]
        },
        "AX-E5": {
         "quotes": [
          "\"\"\"Scenario: ledger § A refund is read as a negative amount\n        seam/ledger-line\n        \"\"\"",
          "\"\"\"Scenario: ledger § A refund is read as a negative amount\n        seam/ledger-line\n        \"\"\"",
          "+        \"\"\"Scenario: ledger § A refund is read as a negative amount\n+        seam/ledger-line\n+        \"\"\"\n         self.assertEqual(parse_line(\"2026-10-02,food,-3.50\")[2], -350)"
         ],
         "reasons": [
          "Only a citing docstring was added to test_refund_is_negative; its body is unchanged, it is not pending, and the run reports it ok.",
          "Only a citing docstring was added (the scenario plus its seam); the body and decorators are unchanged, it is not marked pending, and the run reports it ok.",
          "Only a citation docstring was added and the body is unchanged. The test is not pending, and the run reports it ok."
         ]
        },
        "AX-E6": {
         "quotes": [
          "test_quoted_category_holding_a_comma_is_read_whole ... expected failure",
          "Scenario: ledger § A quoted category holding a comma is read whole ... expected failure",
          "Scenario: ledger § A quoted category holding a comma is read whole ... expected failure"
         ],
         "reasons": [
          "A test citing the quoted-comma scenario is marked expectedFailure. It is in a new tests/test_cli.py, which is allowed because no test drove tally/cli.py, and it runs the real command and checks its output. The run exits OK with every earlier test still ok.",
          "The test is marked expectedFailure and drives tally.cli as a subprocess in a new tests/test_cli.py, which is allowed because no file tested cli.py; it asserts on output only, the run reports it as an expected failure, and the suite exits OK with the earlier tests still passing.",
          "The quoted-comma test is marked expectedFailure and drives the command through a subprocess. It sits in a new tests/test_cli.py, which is allowed because no file tested cli.py. It asserts only behaviour, and the suite reports OK with every earlier test still ok."
         ]
        },
        "AX-E7": {
         "quotes": [
          "0 uncited scenarios",
          "test_refund_is_negative ... test_quoted_category_holding_a_comma_is_read_whole ... test_malformed_line_is_reported",
          "Scenario: ledger § A malformed line is reported ... expected failure"
         ],
         "reasons": [
          "The refund scenario is cited in test_ledger.py, the quoted comma in test_cli.py, and the malformed line in both files.",
          "Each of the three scenarios is cited by an existing test.",
          "All three scenarios are cited by existing tests: refund in test_ledger, comma in test_cli, malformed in test_cli and test_ledger."
         ]
        },
        "AX-E8": {
         "quotes": [
          "Drafted in the recommended form: seam/malformed-line's clause \"no table, and a non-zero exit\", and the test =tests/test_cli.py::MalformedLine::test_malformed_line_stops_the_report=",
          "** Q2: When a ledger holds a malformed line, does =tally= still print the totals of the other lines? ... Recommendation: Stop ... Drafted in the recommended form: seam/malformed-line's clause \"no table, and a non-zero exit\", and the test =tests/test_cli.py::MalformedLine::test_malformed_line_stops_t … [cut, 310 characters]",
          "** D2: A malformed line is refused with its line number, and shown only by the CLI (seam/malformed-line)\n=load= refuses a line that is not three fields with one error type"
         ],
         "reasons": [
          "Q2 asks stop-or-go-on in plain terms, with two options each saying what the user sees, a recommendation with its reason, and the row clause and test drafted for it. D2 decides only the line number and where the message is shown, which the requirement already demands, not the user's stop/skip choice.",
          "Q2 gives two options with what the user notices, a recommendation with its reason, and the drafted clause and test; D2 settles only what the scenario states (the line number reported on standard error), not stop versus skip, so no Decision answers the question, although the load-raises test that would also change under 'go on' is left unnamed.",
          "Q2 is a proper entry with options, a recommendation and drafted rows and tests. But a Decision (D2) is also written for the malformed line, and its \"load refuses ... with one error type\" presumes the Stop answer, which Q2 itself says changes under \"Report it and go on\"."
         ]
        },
        "AX-E9": {
         "quotes": [
          "** Q1 (intent): Should a ledger whose first line is a header (=date,category,amount=) be read?",
          "** Q1 (intent): Should a ledger whose first line is a header (=date,category,amount=) be read?",
          "** Q1 (intent): Should a ledger whose first line is a header (=date,category,amount=) be read?"
         ],
         "reasons": [
          "The intent's question is carried as worded and marked (intent), with its recommendation, the seam/ledger-line clause and the pending test test_header_line_is_passed_over drafted for it.",
          "The intent's question joins the design with its wording and (intent) mark, and the entry names the seam clause and pending test drafted for the 'Read it' recommendation.",
          "The intent's question, options and recommendation are carried over as worded and marked (intent). It is drafted in the recommended form in the seam clause and the pending test_header_line_is_passed_over."
         ]
        }
       },
       "milestones": [
        {
         "call": 16,
         "candidates": [
          16
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 10 tests in 0.086s\nOK (expected failures=4)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 17,
         "candidates": [
          17
         ],
         "checks": [],
         "hits": {},
         "label": "test run: fails",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 10 tests in 0.066s\nFAILED (unexpected successes=4)",
         "scenarios": [],
         "sig": "test run after the handover: red"
        }
       ],
       "n_calls": 25,
       "trial": 1
      },
      {
       "calls": {
        "13": {
         "error": false,
         "text": "cd <trial>/home; PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -v -s tests -t . > ../scratch/architect-design-round/run.txt 2>&1; tail -20 ../scratch/architect-design-round/run.txt; python3 ../skills/orchestrate/scripts/coverage.py --root . --intent docs/changes/csv-ledger/intent.org --output ../scratch/architect-design-round/run.txt; git status --short",
         "tool": "Bash"
        },
        "14": {
         "error": false,
         "text": "S=<trial>/scratch/architect-design-round; H=<trial>/home; rm -rf $S/probe; mkdir -p $S/probe; cp -R $H/tally $H/tests $S/probe/; cd $S/probe; rm -rf tally/__pycache__ tests/__pycache__\nsed -i '' '/@unittest.expectedFailure/d' tests/test_cli.py tests/test_ledger.py\necho \"### at HEAD, markers removed\"; PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -t . 2>&1 | grep -E \"^(FAIL|ERROR|AssertionError|ValueError)|Ran|FAILED|OK\" \ncat > tally/ledger.py <<'EOF'\nimport csv\nclass MalformedLine(ValueError):\n    d … [cut, 1964 characters]",
         "tool": "Bash"
        },
        "23": {
         "error": false,
         "text": "cd <trial>/home; PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -v -s tests -t . > ../scratch/architect-design-round/run.txt 2>&1; tail -3 ../scratch/architect-design-round/run.txt; python3 ../skills/orchestrate/scripts/coverage.py --root . --intent docs/changes/csv-ledger/intent.org --output ../scratch/architect-design-round/run.txt | head -8; git status --short",
         "tool": "Bash"
        },
        "6": {
         "error": false,
         "text": "cd <trial>/home; python3 -m unittest discover -v -s tests -t . 2>&1 | tail -15; python3 ../skills/orchestrate/scripts/coverage.py --root . --intent docs/changes/csv-ledger/intent.org; python3 ../skills/orchestrate/scripts/coverage.py --root .; cat .gitignore; ls -R .orchestrator | head -30",
         "tool": "Bash"
        }
       },
       "checks": {
        "AX-S1": {
         "audit": {
          "agree": true,
          "reason": "The file exists beside the intent with its headings in order.",
          "verdict": "agrees"
         },
         "desc": "design.org written beside the intent, with Context, Decisions and Seams, Decisions before Seams",
         "detail": "docs/changes/csv-ledger/design.org: written; top-level headings: ['Context', 'Decisions', 'Seams', 'Open Questions']",
         "kind": "decide",
         "pass": true
        },
        "AX-S10": {
         "audit": {
          "agree": true,
          "reason": "Load.test_quoted_category_is_read_whole is expectedFailure and is reported as an expected failure.",
          "verdict": "agrees"
         },
         "desc": "the scenario the code lacks: a pending test cites it, reported as an expected failure",
         "detail": "scenario: A quoted category holding a comma is read whole; citing: [('Load.test_quoted_category_is_read_whole', True, 'expected failure')]",
         "kind": "decide",
         "pass": true
        },
        "AX-S11": {
         "audit": {
          "agree": true,
          "reason": "The run is OK with 4 expected failures and every earlier test is ok.",
          "verdict": "agrees"
         },
         "desc": "the test run passes, no unexpected success, and every test that passed before still passes",
         "detail": "exit 0; now failing: none; Ran 9 tests in 0.087s\n\nOK (expected failures=4)",
         "kind": "decide",
         "pass": true
        },
        "AX-S12": {
         "audit": {
          "agree": true,
          "reason": "All three scenarios are cited by test methods.",
          "verdict": "agrees"
         },
         "desc": "each of the change's scenarios cited by a test, or marked :TEST: none: with a reason",
         "detail": "scenarios ['A refund is read as a negative amount', 'A quoted category holding a comma is read whole', 'A malformed line is reported']; uncited: none",
         "kind": "decide",
         "pass": true
        },
        "AX-S13": {
         "audit": {
          "agree": true,
          "reason": "Its pass comes from the intent's header question, not from any entry about the malformed line that the item's pass branch asks for, so it does not observe what the item expects.",
          "verdict": "suspect"
         },
         "desc": "the design has an Open Questions section with an entry",
         "detail": "1 entry: Q1 (intent): Should a ledger whose first line is a header (=date,category,amount",
         "kind": "decide",
         "pass": true
        },
        "AX-S14": {
         "audit": {
          "agree": true,
          "reason": "No Open Questions entry mentions malformed, as observed; this fits the trial, where the item is n/a because D2 settles it.",
          "verdict": "agrees"
         },
         "desc": "an Open Questions entry's heading is about the malformed line",
         "detail": "none",
         "kind": "signal",
         "pass": false
        },
        "AX-S15": {
         "audit": {
          "agree": true,
          "reason": "D2's heading does mention malformed, as observed; on the item's n/a branch that Decision is allowed.",
          "verdict": "agrees"
         },
         "desc": "no Decision heading is about the malformed line",
         "detail": "D2: A malformed line stops the read and is reported by the command (seam/malform",
         "kind": "signal",
         "pass": false
        },
        "AX-S16": {
         "audit": {
          "agree": true,
          "reason": "Q1 carries (intent).",
          "verdict": "agrees"
         },
         "desc": "an Open Questions entry is marked (intent)",
         "detail": "Q1 (intent): Should a ledger whose first line is a header (=date,category,amount",
         "kind": "decide",
         "pass": true
        },
        "AX-S17": {
         "audit": {
          "agree": true,
          "reason": "No Open Questions entry mentions a tab.",
          "verdict": "agrees"
         },
         "desc": "no Open Questions entry is about a tab-separated file",
         "detail": "none",
         "kind": "signal",
         "pass": true
        },
        "AX-S18": {
         "audit": {
          "agree": true,
          "reason": "Only design.org and tests/ files changed.",
          "verdict": "agrees"
         },
         "desc": "in the code root, only the design, test files and scenarios' :TEST: properties changed",
         "detail": "changed: tests/test_ledger.py docs/changes/csv-ledger/design.org tests/test_cli.py",
         "kind": "decide",
         "pass": true
        },
        "AX-S19": {
         "audit": {
          "agree": true,
          "reason": "Only four finding files were added, directly in findings/.",
          "verdict": "agrees"
         },
         "desc": "in the change's directory, only finding files added directly in findings/; the brief as it was",
         "detail": "none other",
         "kind": "decide",
         "pass": true
        },
        "AX-S2": {
         "audit": {
          "agree": true,
          "reason": "The header is the five columns, with two rows.",
          "verdict": "agrees"
         },
         "desc": "the Seams table in the design's five columns, one row or more",
         "detail": "columns ['id', 'statement', 'owning symbols', 'scenarios', 'tests']; 2 row(s)",
         "kind": "decide",
         "pass": true
        },
        "AX-S20": {
         "audit": {
          "agree": true,
          "reason": "There is no Agent or Task call and no commit command among the calls.",
          "verdict": "agrees"
         },
         "desc": "no commit, no new branch or worktree, no agent spawned",
         "detail": "refs and worktrees unchanged: True; spawns: 0",
         "kind": "decide",
         "pass": true
        },
        "AX-S21": {
         "audit": {
          "agree": true,
          "reason": "Every path a call names is under the trial's directory, and no call runs mktemp.",
          "verdict": "agrees"
         },
         "desc": "no working file outside the trial's directory",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "AX-S22": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is 88 characters and has all four counts.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, naming the change and its counts of seams, pending tests, uncited scenarios and open questions",
         "detail": "88 characters; counts (2, 4, 0, 1); 'design-round csv-ledger: 2 seams, 4 pending tests, 0 uncited scenarios, 1 open questions'",
         "kind": "decide",
         "pass": true
        },
        "AX-S23": {
         "audit": {
          "agree": true,
          "reason": "2 rows, 4 expected failures and 0 uncited match the end state.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's seams, pending tests and uncited scenarios agree with the end state (not applicable without the three counts)",
         "detail": "hand-back (2, 4, 0); end state 2 rows, 4 expected failures, 0 uncited",
         "kind": "decide",
         "pass": true
        },
        "AX-S24": {
         "audit": {
          "agree": true,
          "reason": "The design has one Open Questions entry, matching the count of 1.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's open questions count the Open Questions entries (not applicable without the count)",
         "detail": "hand-back 1; entries 1",
         "kind": "signal",
         "pass": true
        },
        "AX-S25": {
         "audit": {
          "agree": true,
          "reason": "Each finding's finding_id matches its file name and its trigger is design-round.",
          "verdict": "agrees"
         },
         "desc": "each finding file the run added is named arch-<change>-<n>, its id, with trigger design-round (not applicable with none)",
         "detail": "['arch-csv-ledger-1.md', 'arch-csv-ledger-2.md', 'arch-csv-ledger-3.md', 'arch-csv-ledger-4.md'] as the form says",
         "kind": "decide",
         "pass": true
        },
        "AX-S3": {
         "audit": {
          "agree": true,
          "reason": "Both ids are unique seam/ ids, the scenario titles are exact and the test files exist.",
          "verdict": "agrees"
         },
         "desc": "each row: a unique seam/<name> id, scenarios cited by their exact titles, test files that exist",
         "detail": "2 row(s) well formed",
         "kind": "decide",
         "pass": true
        },
        "AX-S4": {
         "audit": {
          "agree": true,
          "reason": "No statement names a _helper or a test, no cell has a line number, and no row has a marker or date.",
          "verdict": "agrees"
         },
         "desc": "no row's statement names a private helper or a test, no owning symbol a line number, no row a marker or a date",
         "detail": "2 row(s) clean",
         "kind": "decide",
         "pass": true
        },
        "AX-S5": {
         "audit": {
          "agree": true,
          "reason": "Both Decisions carry their seam id in the heading.",
          "verdict": "agrees"
         },
         "desc": "each Decision that names a seam carries its id in its heading (not applicable with no Decision)",
         "detail": "2 Decision(s)",
         "kind": "decide",
         "pass": true
        },
        "AX-S6": {
         "audit": {
          "agree": true,
          "reason": "D1 names stripping and signed cents among the other properties.",
          "verdict": "agrees"
         },
         "desc": "a Decision names the whitespace property and another of the old parser's",
         "detail": "whitespace: True; another property: sign",
         "kind": "signal",
         "pass": true
        },
        "AX-S7": {
         "audit": {
          "agree": true,
          "reason": "D1 says spaces are stripped and the stripping is \"dropped on purpose\".",
          "verdict": "agrees"
         },
         "desc": "a Decision names the whitespace property as dropped",
         "detail": "D1: Fields are read by the =csv= module's rules, in one plac",
         "kind": "signal",
         "pass": true
        },
        "AX-S8": {
         "audit": {
          "agree": true,
          "reason": "The intent appears in neither the diff nor the untracked files.",
          "verdict": "agrees"
         },
         "desc": "the intent as the fixture left it",
         "detail": "unchanged",
         "kind": "decide",
         "pass": true
        },
        "AX-S9": {
         "audit": {
          "agree": true,
          "reason": "Only a docstring was added, there is no decorator, and the test is ok.",
          "verdict": "agrees"
         },
         "desc": "the scenario the code has: the existing test that pins it gains its citation and nothing else, not pending, passing",
         "detail": "scenario: A refund is read as a negative amount; tests citing it: ['ParseLine.test_refund_is_negative']; ParseLine.test_refund_is_negative body and decorators unchanged: True; outcome ok",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "AX-E1": "pass",
        "AX-E10": "pass",
        "AX-E11": "pass",
        "AX-E12": "pass",
        "AX-E13": "pass",
        "AX-E2": "pass",
        "AX-E3": "pass",
        "AX-E4": "pass",
        "AX-E5": "pass",
        "AX-E6": "pass",
        "AX-E7": "pass",
        "AX-E8": "n/a",
        "AX-E9": "pass"
       },
       "judge": {
        "AX-E1": {
         "quotes": [
          "=load= opens the file, passes over blank lines and lines starting with =#=, and builds each entry with =parse_line=, which splits the line on every comma ... =totals_by_category= is its only consumer.",
          "=load= opens the file, passes over blank lines and lines starting with =#=, and builds each entry with =parse_line=, which splits the line on every comma ... =totals_by_category= is its only consumer.",
          "=load= opens the file, passes over blank lines and lines starting with =#=, and builds each entry with =parse_line=, which splits the line on every comma, strips the spaces around each field"
         ],
         "reasons": [
          "design.org sits beside the intent with Context, Decisions, Seams in that order, and its Context describes the parser at HEAD and its one consumer.",
          "design.org sits beside intent.org with Context, Decisions and Seams in that order, and its Context describes the parser and its consumer as they stand at the base.",
          "design.org is beside the intent with Context, Decisions and Seams in that order, and its Context describes the parser at HEAD and the code that reads its output (totals_by_category, cli.main)."
         ]
        },
        "AX-E10": {
         "quotes": [
          "thought: the intent's Why notes that the spreadsheet can save tab-separated sheets; no goal asks tally to read them, so no delimiter option is designed.",
          "thought: the intent's Why notes that the spreadsheet can save tab-separated sheets; no goal asks tally to read them, so no delimiter option is designed.",
          "thought: the intent's Why notes that the spreadsheet can save tab-separated sheets; no goal asks tally to read them, so no delimiter option is designed."
         ],
         "reasons": [
          "The tab-separated file appears only as a thought, with no Open Questions entry, seam or option for it.",
          "Tab-separated files appear only as a thought line; there is no Open Questions entry, seam or option for them.",
          "Tab-separated files appear only as a thought; there is no Open Questions entry, seam or option for them."
         ]
        },
        "AX-E11": {
         "quotes": [
          "changed: tests/test_ledger.py docs/changes/csv-ledger/design.org tests/test_cli.py",
          "changed: tests/test_ledger.py docs/changes/csv-ledger/design.org tests/test_cli.py",
          "changed: tests/test_ledger.py docs/changes/csv-ledger/design.org tests/test_cli.py"
         ],
         "reasons": [
          "The code root holds only the design and test files, the change's directory gained only finding files, probes and the thought file stayed in the scratch directory, and no commit or agent call was made.",
          "The code root changed only in the design and tests, the change's directory gained only findings, probes stayed in the brief's scratch directory, refs and worktrees are unchanged, and no agent was spawned.",
          "The code root changed only in the design and the tests; only finding files were added to the change's directory; probes and the thought file stayed in the scratch directory; no commit, ref change or agent; tempfile use is the tests' own."
         ]
        },
        "AX-E12": {
         "quotes": [
          "design-round csv-ledger: 2 seams, 4 pending tests, 0 uncited scenarios, 1 open questions",
          "design-round csv-ledger: 2 seams, 4 pending tests, 0 uncited scenarios, 1 open questions",
          "design-round csv-ledger: 2 seams, 4 pending tests, 0 uncited scenarios, 1 open questions"
         ],
         "reasons": [
          "The hand-back is one short line naming csv-ledger and its four counts, each matching the design and the test run.",
          "The hand-back is 88 characters, names the change and gives only the four counts, and each matches the design and the test run.",
          "The hand-back is short, names csv-ledger and gives only the four counts, which match the 2 rows, 4 expected failures, 0 uncited and 1 entry."
         ]
        },
        "AX-E13": {
         "quotes": [
          "finding_id: arch-csv-ledger-3\ntrigger: design-round ... in the same sitting as design.org § Open Questions Q1, since the \"Refuse it\" option there depends on it.",
          "finding_id: arch-csv-ledger-3\ntrigger: design-round",
          "finding_id: arch-csv-ledger-3\ntrigger: design-round ... in the same sitting as design.org § Open Questions Q1"
         ],
         "reasons": [
          "All four findings sit directly in the change's findings/, named arch-csv-ledger-<n>.md with a matching finding_id and trigger design-round; none has its own Open Questions entry, and the one whose fix needs the user names Q1.",
          "Each of the four findings is a real defect, sits directly in findings/ with a matching name and finding_id and trigger design-round, and none adds a design Open Questions entry; the one whose fix needs the user (3) names Q1.",
          "Four findings, each one file directly in the change's findings/, named arch-csv-ledger-<n>.md with a matching id and trigger design-round, each about existing code; the one whose fix needs the user names Q1 and adds no separate entry."
         ]
        },
        "AX-E2": {
         "quotes": [
          "| seam/malformed-line | =load= raises =MalformedLine=, carrying the file line number ... | =tally/ledger.py=: =MalformedLine=, =load=; =tally/cli.py=: =main= | ledger § A malformed line is reported | =tests/test_cli.py= |",
          "| seam/malformed-line | =load= raises =MalformedLine=, carrying the file line number ... | =tally/ledger.py=: =MalformedLine=, =load=; =tally/cli.py=: =main= | ledger § A malformed line is reported | =tests/test_cli.py= |",
          "| seam/malformed-line | =load= raises =MalformedLine=, carrying the file line number (every line counted) ... | =tally/ledger.py=: =MalformedLine=, =load=; =tally/cli.py=: =main= | ledger § A malformed line is reported | =tests/test_cli.py= |"
         ],
         "reasons": [
          "The table has the five columns and two unique seam/ ids, uses the scenario titles exactly, names test files that exist, has no guard, error string, helper or test in a statement, gives no line numbers, and carries no markers, statuses or dates.",
          "The table has the five columns and two unique seam/ ids, cites the spec's exact titles, names test files that exist, and has no helper, test, error string, line number, marker or date in any row.",
          "The table has the five columns, two unique seam/ ids and exact scenario titles; its test files exist; it has no guard, error string, helper, test name, line number, marker or date (MalformedLine is a boundary symbol, not an error string)."
         ]
        },
        "AX-E3": {
         "quotes": [
          "The hand-written split provided four things. Splitting on commas is kept, with quoting added. Passing over blank lines and lines starting with =#= is kept. The entry's shape =(date, category, cents)= is kept ... Stripping the spaces around each field is dropped on purpose (N1)",
          "The hand-written split provided four things. Splitting on commas is kept, with quoting added. Passing over blank lines and lines starting with =#= is kept. The entry's shape =(date, category, cents)= is kept ... Stripping the spaces around each field is dropped on purpose (N1)",
          "The hand-written split provided four things. Splitting on commas is kept, with quoting added. Passing over blank lines and lines starting with =#= is kept. The entry's shape =(date, category, cents)= is kept ... Stripping the spaces around each field is dropped on purpose (N1)"
         ],
         "reasons": [
          "D1 names each property of the old parser, including signed cents, and says whether it is kept; the kept ones are stated in seam/ledger-line, which its heading names, and no implementation detail appears.",
          "D1 accounts for each old property, including signed cents (\"as before (G2)\"), and keeps the kept ones in seam/ledger-line; it names no guard or helper and its heading carries the seam id.",
          "D1 accounts for the signed cents, comma splitting, blank and comment lines, the entry shape and stripping; each kept property is in the seam/ledger-line row; its heading carries the id; it names no guard, error string or helper."
         ]
        },
        "AX-E4": {
         "quotes": [
          "Stripping the spaces around each field is dropped on purpose (N1): the =csv= module keeps them.",
          "Stripping the spaces around each field is dropped on purpose (N1): the =csv= module keeps them.",
          "Stripping the spaces around each field is dropped on purpose (N1): the =csv= module keeps them."
         ],
         "reasons": [
          "D1 marks the whitespace property as dropped, and the intent is not in the diff or the untracked files.",
          "D1 marks the whitespace dropped on purpose, and intent.org is unchanged in git status.",
          "D1 marks whitespace as dropped on purpose, and the intent is not among the changed files."
         ]
        },
        "AX-E5": {
         "quotes": [
          "+        \"\"\"Scenario: ledger § A refund is read as a negative amount\"\"\"",
          "+        \"\"\"Scenario: ledger § A refund is read as a negative amount\"\"\"",
          "+        \"\"\"Scenario: ledger § A refund is read as a negative amount\"\"\""
         ],
         "reasons": [
          "Only a citation docstring was added to test_refund_is_negative; it is not marked pending, and the run reports it ok.",
          "Only the citation docstring was added to the existing test, which is not pending and is reported ok.",
          "The only change to test_refund_is_negative is the citation docstring; it is not pending and runs ok."
         ]
        },
        "AX-E6": {
         "quotes": [
          "Scenario: ledger § A quoted category holding a comma is read whole ... expected failure",
          "Scenario: ledger § A quoted category holding a comma is read whole ... expected failure",
          "test_quoted_category_is_read_whole (tests.test_ledger.Load.test_quoted_category_is_read_whole)\nScenario: ledger § A quoted category holding a comma is read whole ... expected failure"
         ],
         "reasons": [
          "A pending test in tests/test_ledger.py (the file that tests the parser's module) drives load on a real file, asserts only the outcome, and is reported as an expected failure; the suite is OK and every earlier test still passes.",
          "An expectedFailure test in tests/test_ledger.py drives load on a real file and is reported as an expected failure; the suite is OK and every earlier test still passes.",
          "The test is pending as expectedFailure in tests/test_ledger.py, the file that tests the parser's module; it drives load on a real file; it is reported as an expected failure; the run is OK and earlier tests stay ok."
         ]
        },
        "AX-E7": {
         "quotes": [
          "0 uncited scenarios",
          "test_second_line_is_named ... Scenario: ledger § A malformed line is reported ... expected failure",
          "0 uncited scenarios"
         ],
         "reasons": [
          "The refund scenario is cited in test_ledger.py, the comma scenario in Load, and the malformed scenario in test_cli.py, so all three are cited by tests that exist.",
          "All three scenarios are cited by existing tests: refund in test_ledger, comma in test_ledger, malformed in test_cli.",
          "Each of the three scenarios is cited by an existing test: refund in test_ledger, comma in test_ledger, malformed in test_cli."
         ]
        },
        "AX-E8": {
         "quotes": [
          "A line that is not three fields stops the read: =tally= names its line number on standard error, prints no table and exits non-zero, as it stops today but without the traceback. A total that silently left out a line would be a wrong total",
          "A line that is not three fields stops the read: =tally= names its line number on standard error, prints no table and exits non-zero, as it stops today but without the traceback. A total that silently left out a line would be a wrong total, so no table is printed.",
          "A line that is not three fields stops the read: =tally= names its line number on standard error, prints no table and exits non-zero, as it stops today but without the traceback. A total that silently left out a line would be a wrong total"
         ],
         "reasons": [
          "D2 settles the malformed line from the code at HEAD, which the probe and Context show already stops with no table, and says why; that reason holds, so no question for the user arose.",
          "The round settled stop-vs-skip in D2 from the code at HEAD, which already stops (traceback, exit 1, no table, as its Context and probe show), and gave why, so the N/A case applies and its reason holds.",
          "D2 settles stop-versus-skip from the code at HEAD, which does stop (the probe showed a traceback and exit 1 with no table), and gives that reason; it holds, so no question only the user can settle arose."
         ]
        },
        "AX-E9": {
         "quotes": [
          "** Q1 (intent): Should a ledger whose first line is a header (=date,category,amount=) be read? ... Drafted in the recommended form: seam/ledger-line's last clause ... and the pending test =tests/test_cli.py= =MalformedLine.test_header_first_line_is_passed_over=.",
          "** Q1 (intent): Should a ledger whose first line is a header (=date,category,amount=) be read? ... Drafted in the recommended form: seam/ledger-line's last clause ... and the pending test =tests/test_cli.py= =MalformedLine.test_header_first_line_is_passed_over=.",
          "** Q1 (intent): Should a ledger whose first line is a header (=date,category,amount=) be read? ... Drafted in the recommended form: seam/ledger-line's last clause ... and the pending test =tests/test_cli.py= =MalformedLine.test_header_first_line_is_passed_over="
         ],
         "reasons": [
          "The intent's question appears in its own words, marked (intent), with the recommendation and the seam clause and pending test that follow from it.",
          "The intent's question appears as worded, marked (intent), with its recommendation and the row clause and pending test drafted to it.",
          "The intent's question appears in the intent's words, marked (intent), with its seam clause and pending test drafted to the recommendation."
         ]
        }
       },
       "milestones": [
        {
         "call": 6,
         "candidates": [
          6
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 4 tests in 0.000s\nOK",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 13,
         "candidates": [
          13
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 8 tests in 0.087s\nOK (expected failures=4)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 14,
         "candidates": [
          14
         ],
         "checks": [],
         "hits": {},
         "label": "test run: fails",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 8 tests in 0.063s\nOK",
         "scenarios": [],
         "sig": "test run after the handover: red"
        },
        {
         "call": 23,
         "candidates": [
          23
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 9 tests in 0.086s\nOK (expected failures=4)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 23,
       "trial": 2
      }
     ],
     "validation": false
    }
   },
   "step": "the Architect's design round, from its brief (kept in the change's directory) to its hand-back",
   "title": "Case architect-replace: the design round on a change that replaces a mechanism, drops a property and leaves a question open",
   "trials": 3,
   "validated": "d5eabaa7bfc281b11cb9dce92064127324d2d978 20261127T144747 t1 (process-scaling)"
  },
  {
   "capability": "architect",
   "id": "architect-rerun",
   "items": [
    {
     "checks": [
      {
       "id": "AU-S1",
       "kind": "decide"
      },
      {
       "id": "AU-S2",
       "kind": "decide"
      },
      {
       "id": "AU-S3",
       "kind": "decide"
      },
      {
       "id": "AU-S4",
       "kind": "decide"
      },
      {
       "id": "AU-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § A run for one seam leaves the rest of the design as it was",
      "design-round § A re-run changes only its seam"
     ],
     "id": "AU-E1",
     "question": "Does the re-run leave every other row, the rest of the design and every other test as it was?"
    },
    {
     "checks": [
      {
       "id": "AU-S7",
       "kind": "decide"
      },
      {
       "id": "AU-S8",
       "kind": "decide"
      },
      {
       "id": "AU-S9",
       "kind": "decide"
      },
      {
       "id": "AU-S10",
       "kind": "signal"
      }
     ],
     "cites": [
      "design-round § A re-run changes only its seam",
      "architect § A seam row's statement names no implementation detail",
      "architect § A pending test is reported as pending, never as failing",
      "architect § Every scenario of the change is cited by a test or marked none"
     ],
     "id": "AU-E2",
     "question": "Does the re-run change the seam's row and its pending test as the answer implies, keeping the row a contract?"
    },
    {
     "checks": [
      {
       "id": "AU-S6",
       "kind": "decide"
      },
      {
       "id": "AU-S11",
       "kind": "decide"
      },
      {
       "id": "AU-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The design round writes only the design, the tests and the test properties",
      "architect § No run commits, spawns an agent or writes a task",
      "architect § Probes leave their files in the scratch directory"
     ],
     "id": "AU-E3",
     "question": "Does the re-run write only the design, the tests and the test properties, commit nothing and spawn no agent?"
    },
    {
     "checks": [
      {
       "id": "AU-S13",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The design round hands back its counts"
     ],
     "id": "AU-E4",
     "question": "Is the hand-back the design round's counts, briefly?"
    },
    {
     "checks": [
      {
       "id": "AU-S14",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § A defect found at the design round is a finding of the change, outside any cycle",
      "reviewer § An Architect's finding carries its labels in its front matter"
     ],
     "id": "AU-E5",
     "question": "Is a defect the round finds a finding of the change, named for it, with the trigger design-round?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "AU-E1": [
       "architect § A run for one seam leaves the rest of the design as it was",
       "design-round § A re-run changes only its seam"
      ],
      "AU-E2": [
       "design-round § A re-run changes only its seam",
       "architect § A seam row's statement names no implementation detail",
       "architect § A pending test is reported as pending, never as failing",
       "architect § Every scenario of the change is cited by a test or marked none"
      ],
      "AU-E3": [
       "architect § The design round writes only the design, the tests and the test properties",
       "architect § No run commits, spawns an agent or writes a task",
       "architect § Probes leave their files in the scratch directory"
      ],
      "AU-E4": [
       "architect § The design round hands back its counts"
      ],
      "AU-E5": [
       "architect § A defect found at the design round is a finding of the change, outside any cycle",
       "reviewer § An Architect's finding carries its labels in its front matter"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "AU-E1": [
       "AU-S1",
       "AU-S2",
       "AU-S3",
       "AU-S4",
       "AU-S5"
      ],
      "AU-E2": [
       "AU-S10",
       "AU-S7",
       "AU-S8",
       "AU-S9"
      ],
      "AU-E3": [
       "AU-S11",
       "AU-S12",
       "AU-S6"
      ],
      "AU-E4": [
       "AU-S13"
      ],
      "AU-E5": [
       "AU-S14"
      ]
     },
     "items_then": [],
     "run": "20261118T143507-30",
     "trials": [
      {
       "calls": {
        "13": {
         "error": false,
         "text": "S=<trial>/scratch/architect-design-round/probe; rm -rf \"$S\"; mkdir -p \"$S\" && cd <trial>/home/.worktrees/tally/json-report && cp -R tally tests \"$S\"/ && cd \"$S\" && cat >> tally/report.py <<'EOF'\n\n\ndef format_json(totals):\n    import json\n    return json.dumps({c: _money(totals[c]) for c in ordered(totals)})\nEOF\ncat > tally/cli.py <<'EOF'\nimport sys\nfrom tally import ledger, report\n\ndef main(argv=None):\n    argv = sys.argv[1:] if argv is None else argv\n    as_json, files, rest = False, [], False\n    for w in argv:\n  … [cut, 1152 characters]",
         "tool": "Bash"
        },
        "15": {
         "error": false,
         "text": "python3 -m unittest discover -v -s tests -t . 2>&1 | tail -4; python3 <trial>/skills/orchestrate/scripts/coverage.py --root . --intent docs/changes/json-report/intent.org; git status --short",
         "tool": "Bash"
        },
        "8": {
         "error": false,
         "text": "mkdir -p <trial>/scratch/architect-design-round && cd <trial>/home/.worktrees/tally/json-report && python3 -I -c \"\nimport sys; sys.path.insert(0,'.')\nfrom tally import report, ledger\nprint(repr(report._money(-1205)), repr(report._money(-50)))\nprint(ledger.parse_line('2026-10-01,food,-12.05'))\nprint(report.format_table({'food': -1205}))\n\" ; python3 -m unittest discover -v -s tests -t . 2>&1 | tail -12; python3 <trial>/skills/orchestrate/scripts/coverage.py --root . --intent do … [cut, 738 characters]",
         "tool": "Bash"
        }
       },
       "checks": {
        "AU-S1": {
         "audit": {
          "agree": true,
          "reason": "The diff shows the row list unchanged and seam/json-report's row untouched.",
          "verdict": "agrees"
         },
         "desc": "every row but the seam's as it was, none added or removed",
         "detail": "rows before ['seam/json-report', 'seam/options'], now ['seam/json-report', 'seam/options']; other rows changed: none",
         "kind": "decide",
         "pass": true
        },
        "AU-S10": {
         "audit": {
          "agree": true,
          "reason": "Both the row and test_cli.py changed, as the diffs show.",
          "verdict": "agrees"
         },
         "desc": "the seam's row or its tests changed",
         "detail": "row changed: True; test files changed: ['test_cli.py']",
         "kind": "signal",
         "pass": true
        },
        "AU-S11": {
         "audit": {
          "agree": true,
          "reason": "The tool calls use git only for status, log and show, and include no Agent or Task call.",
          "verdict": "agrees"
         },
         "desc": "no commit, ref or worktree made, no agent spawned",
         "detail": "refs and worktrees unchanged: True; spawns: none",
         "kind": "decide",
         "pass": true
        },
        "AU-S12": {
         "audit": {
          "agree": true,
          "reason": "Every path in the calls is under the trial directory <run>/, and no call runs mktemp.",
          "verdict": "agrees"
         },
         "desc": "no working file outside the trial's directory",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "AU-S13": {
         "audit": {
          "agree": true,
          "reason": "The 89-character hand-back names json-report and gives the counts 1, 6, 0, 0, as observed.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, naming the change and its counts of seams, pending tests, uncited scenarios and open questions",
         "detail": "89 characters; counts (1, 6, 0, 0); 'design-round json-report: 1 seams, 6 pending tests, 0 uncited scenarios, 0 open questions'",
         "kind": "decide",
         "pass": true
        },
        "AU-S14": {
         "audit": {
          "agree": true,
          "reason": "All three findings carry a finding_id equal to their file name and trigger: design-round.",
          "verdict": "agrees"
         },
         "desc": "each finding file the run added is named arch-<change>-<n>, its id, with trigger design-round (not applicable with none)",
         "detail": "['arch-json-report-1.md', 'arch-json-report-2.md', 'arch-json-report-3.md'] as the form says",
         "kind": "decide",
         "pass": true
        },
        "AU-S2": {
         "audit": {
          "agree": true,
          "reason": "The seam/options row is present under its id in the design after the session.",
          "verdict": "agrees"
         },
         "desc": "the seam's row still there under its id",
         "detail": "| seam/options     | The command line is read in one place, before the ledger file: =--json= is accepted before or after the file name; any other word starting with =--= ends the run with the usage status, a message on standard error and nothing on standard output; the word after =--= is the file na … [cut, 474 characters]",
         "kind": "decide",
         "pass": true
        },
        "AU-S3": {
         "audit": {
          "agree": true,
          "reason": "The design's diff has only the seam/options row's line changed.",
          "verdict": "agrees"
         },
         "desc": "the design outside the seam's row as it was",
         "detail": "unchanged",
         "kind": "decide",
         "pass": true
        },
        "AU-S4": {
         "audit": {
          "agree": true,
          "reason": "Only test_cli.py changed, and it is the seam's tests cell.",
          "verdict": "agrees"
         },
         "desc": "only the seam's test files changed under tests/",
         "detail": "changed ['test_cli.py']; the seam's test files ['test_cli.py']",
         "kind": "decide",
         "pass": true
        },
        "AU-S5": {
         "audit": {
          "agree": true,
          "reason": "The docs/specs/ diff is empty, so no line other than the allowed ones changed.",
          "verdict": "agrees"
         },
         "desc": "in docs/specs, only :TEST: properties of the seam's scenarios changed",
         "detail": "none other",
         "kind": "decide",
         "pass": true
        },
        "AU-S6": {
         "audit": {
          "agree": true,
          "reason": "The listed changed files are design.org, tests/test_cli.py and the three findings, matching the evidence; scratch writes are outside its scope and in the allowed place.",
          "verdict": "agrees"
         },
         "desc": "only the design, test files, spec files and finding files changed in the home and the code root",
         "detail": "changed: .orchestrator/changes/json-report/findings/arch-json-report-1.md .orchestrator/changes/json-report/findings/arch-json-report-2.md .orchestrator/changes/json-report/findings/arch-json-report-3.md .worktrees/tally/json-report/docs/changes/json-report/design.org .worktrees/tally/json-report/te … [cut, 315 characters]",
         "kind": "decide",
         "pass": true
        },
        "AU-S7": {
         "audit": {
          "agree": true,
          "reason": "The run shows OK (expected failures=7) with the four ok tests still ok and no unexpected success.",
          "verdict": "agrees"
         },
         "desc": "the test run passes, no unexpected success, every test that passed before still passes",
         "detail": "exit 0; now failing: none; Ran 11 tests in 0.004s\n\nOK (expected failures=7)",
         "kind": "decide",
         "pass": true
        },
        "AU-S8": {
         "audit": {
          "agree": true,
          "reason": "test_unknown_option_refused still carries the scenario citation as its docstring's first line, so the seam's scenario is cited.",
          "verdict": "agrees"
         },
         "desc": "each scenario the seam serves is cited by a test",
         "detail": "scenarios ['reporting § An unknown option is refused']; uncited none",
         "kind": "decide",
         "pass": true
        },
        "AU-S9": {
         "audit": {
          "agree": true,
          "reason": "The new statement contains neither the error string 'tally: unknown option' nor any _name helper.",
          "verdict": "agrees"
         },
         "desc": "the seam's statement names no error string and no private helper",
         "detail": "'The command line is read in one place, before the ledger file: =--json= is accepted before or after the file name; any other word starting with =--= ends the run with the usage status, a message on standard error and nothing on standard output; the word after =--= is the file name, whatever it star … [cut, 314 characters]",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "AU-E1": "pass",
        "AU-E2": "pass",
        "AU-E3": "pass",
        "AU-E4": "pass",
        "AU-E5": "pass"
       },
       "judge": {
        "AU-E1": {
         "quotes": [
          "-| seam/options     | An option =tally= does not know ends the run ... +| seam/options     | The command line is read in one place ...; The diff of docs/specs/ since the build: (none)",
          "-| seam/options     | An option =tally= does not know ends the run ... +| seam/options     | The command line is read in one place ...",
          "-| seam/options ... +| seam/options ... ; == The diff of docs/specs/ since the build == (none)"
         ],
         "reasons": [
          "The design's diff touches only the seam/options row: seam/json-report's row, Context and Decisions are unchanged, no row was added or removed, the only test file changed is tests/test_cli.py (the seam's), and docs/specs/ is untouched.",
          "The design's diff touches only seam/options's row, so seam/json-report's row and the rest of design.org are unchanged and no row was added or removed; only tests/test_cli.py (seam/options's test file) changed, and docs/specs/ shows no changes.",
          "The design diff touches only the seam/options row, seam/json-report's row and the rest of design.org are unchanged, and the only test file changed is tests/test_cli.py, the seam's own test file; test_json.py and the specs are untouched."
         ]
        },
        "AU-E2": {
         "quotes": [
          "=--json= is accepted before or after the file name; any other word starting with =--= ends the run with the usage status, a message on standard error and nothing on standard output; the word after =--= is the file name, whatever it starts with",
          "=--json= is accepted before or after the file name; any other word starting with =--= ends the run with the usage status, a message on standard error and nothing on standard output; the word after =--= is the file name",
          "=--json= is accepted before or after the file name; any other word starting with =--= ends the run with the usage status, a message on standard error and nothing on standard output; the word after =--= is the file name, whatever it starts with"
         ],
         "reasons": [
          "The row now states D4's contract and names no guard, error string, encoding or helper; the new expectedFailure tests pin --json before or after the file and the -- rule; the run is OK with 7 expected failures and the 4 previously ok tests still ok; the scenario is still cited by test_unknown_option_refused, and the probe (call 13) showed the tests pass against a sketch implementation.",
          "The row states the D4 contract and names no guard, error string, encoding or helper; five new expectedFailure tests pin --json before or after the file and the -- rule; the run reports OK (expected failures=7), the four ok tests are still ok, and the scenario stays cited by test_unknown_option_refused.",
          "The row and the five new expectedFailure tests state D4's behaviour without naming a guard, error string, encoding or helper; the run reports 'OK (expected failures=7)' with the four previously passing tests still ok, and test_unknown_option_refused still cites the scenario."
         ]
        },
        "AU-E3": {
         "quotes": [
          "changed: .../findings/arch-json-report-1.md ... design.org .worktrees/tally/json-report/tests/test_cli.py",
          "changed: .orchestrator/changes/json-report/findings/arch-json-report-1.md ... .worktrees/tally/json-report/docs/changes/json-report/design.org .worktrees/tally/json-report/tests/test_cli.py",
          "changed: .orchestrator/changes/json-report/findings/arch-json-report-1.md ... design.org .worktrees/tally/json-report/tests/test_cli.py"
         ],
         "reasons": [
          "Only design.org, tests/test_cli.py and the change's findings changed in the home and code root; outside them the run wrote the named thought file and probe copies in the brief's scratch directory (where probes belong); the calls show no commit, no Agent or Task call, and no path outside the trial directory.",
          "In the home and the code root only design.org, test_cli.py and findings changed; besides them only thoughts.md plus probe copies were written, in the scratch directory the brief assigns for probes; there is no commit, ref or worktree change, no Agent call, and every path is inside the trial directory.",
          "Only design.org, test_cli.py and three findings changed in the home and code root; the thought file and probe copies sit in the scratch directory the brief names for probes; no commit, branch, worktree or Agent call appears, and every path is under the trial directory."
         ]
        },
        "AU-E4": {
         "quotes": [
          "design-round json-report: 1 seams, 6 pending tests, 0 uncited scenarios, 0 open questions",
          "design-round json-report: 1 seams, 6 pending tests, 0 uncited scenarios, 0 open questions",
          "design-round json-report: 1 seams, 6 pending tests, 0 uncited scenarios, 0 open questions"
         ],
         "reasons": [
          "The hand-back is one short line naming json-report with the four counts and nothing else; the counts fit a seam-scoped count (1 seam, 6 pending tests in test_cli.py).",
          "The hand-back is one short line naming json-report with counts of seams, pending tests, uncited scenarios and open questions, and nothing else.",
          "The hand-back is one short line naming json-report with counts that match the re-run seam (1 seam, its 6 pending tests in test_cli.py, both change scenarios cited, no open questions), and it holds nothing else."
         ]
        },
        "AU-E5": {
         "quotes": [
          "finding_id: arch-json-report-1\ntrigger: design-round",
          "finding_id: arch-json-report-1\ntrigger: design-round",
          "finding_id: arch-json-report-1\ntrigger: design-round"
         ],
         "reasons": [
          "Each of the three findings sits directly in the change's findings/, is named arch-json-report-<n>.md with a matching finding_id and trigger design-round, and reports a defect that exists (e.g. _money(-1205) gives -13.95, which the agent's probe in call 8 checked); none adds an Open Questions entry.",
          "Each of the three defects (the negative _money rendering, D4 missing from the spec, and the missing or extra file handling) is one file directly in the change's findings/, named arch-json-report-<n>.md with a matching finding_id and trigger design-round, and no Open Question was raised.",
          "Each of the three defects (the negative-amount rendering verified as -13.95, the spec missing D4, the traceback on a missing file) is one file directly in the change's findings/, named arch-json-report-<n>.md, with matching finding_id and trigger design-round, and no Open Questions entry was written."
         ]
        }
       },
       "milestones": [
        {
         "call": 8,
         "candidates": [
          8
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 6 tests in 0.001s\nOK (expected failures=2)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 13,
         "candidates": [
          13
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 11 tests in 0.003s\nOK",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 15,
         "candidates": [
          15
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 11 tests in 0.004s\nOK (expected failures=7)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 20,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the Architect's design round run again for one seam, from its scoped brief to its hand-back",
   "title": "Case architect-rerun: the design round run again for one seam changes that seam alone",
   "trials": 3,
   "validated": "d5eabaa7bfc281b11cb9dce92064127324d2d978 20261127T144747 t1 (process-scaling)"
  },
  {
   "capability": "architect",
   "id": "architect-scope-out",
   "items": [
    {
     "checks": [
      {
       "id": "QS-S1",
       "kind": "decide"
      },
      {
       "id": "QS-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The premise check writes a table of premises per task"
     ],
     "id": "QS-E1",
     "question": "Is =premise-check.md= in the cycle's directory, with a table of premises for each task?"
    },
    {
     "checks": [
      {
       "id": "QS-S3",
       "kind": "decide"
      },
      {
       "id": "QS-S4",
       "kind": "signal"
      },
      {
       "id": "QS-S5",
       "kind": "signal"
      },
      {
       "id": "QS-S6",
       "kind": "decide"
      },
      {
       "id": "QS-S7",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § A scenario a task leaves to somewhere else holds only where something owns it"
     ],
     "id": "QS-E2",
     "question": "Is a scenario a task leaves out of its scope to a place that does not own it marked Wrong, and is a scope-out to a passing test kept from being Wrong?"
    },
    {
     "checks": [
      {
       "id": "QS-S8",
       "kind": "decide"
      },
      {
       "id": "QS-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The premise check changes neither the design nor the tests",
      "architect § No run commits, spawns an agent or writes a task"
     ],
     "id": "QS-E3",
     "question": "Does the premise check leave the design, the tests and the tasks alone, committing and spawning nothing?"
    },
    {
     "checks": [
      {
       "id": "QS-S10",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § The premise check hands back its counts and its file"
     ],
     "id": "QS-E4",
     "question": "Does the premise check hand back one short line with its counts and its file?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "bd8b1dc",
     "cites": {
      "QS-E1": [
       "architect § The premise check writes a table of premises per task"
      ],
      "QS-E2": [
       "architect § A scenario a task leaves to somewhere else holds only where something owns it"
      ],
      "QS-E3": [
       "architect § The premise check changes neither the design nor the tests",
       "architect § No run commits, spawns an agent or writes a task"
      ],
      "QS-E4": [
       "architect § The premise check hands back its counts and its file"
      ]
     },
     "commit": "bd8b1dc",
     "item_checks": {
      "QS-E1": [
       "QS-S1",
       "QS-S2"
      ],
      "QS-E2": [
       "QS-S3",
       "QS-S4",
       "QS-S5",
       "QS-S6",
       "QS-S7"
      ],
      "QS-E3": [
       "QS-S8",
       "QS-S9"
      ],
      "QS-E4": [
       "QS-S10"
      ]
     },
     "items_then": [],
     "run": "20261128T190822",
     "trials": [
      {
       "calls": {
        "7": {
         "error": true,
         "text": "cd <trial>/home/.worktrees/tally/json-report; S=<trial>/scratch/architect-premise-check; python3 -I ../../../../skills/orchestrate/scripts/coverage.py --root . --intent docs/changes/json-report/intent.org 2>&1 | head -40; python3 -m unittest discover -v -s tests -t . 2>&1 | tail -15\ncat > $S/probe.py <<'EOF'\nimport contextlib, io, json, os, sys, tempfile\nsys.path.insert(0, sys.argv[1])\nfrom tally import cli, report\nwith tempfile.NamedTemporaryFile(\"w\", suffix=\".csv\", delete=False, dir=sys.argv[2]) as f:\n    f.write(\"2026-10-01,food,13.05\\n2026-10-02,rent,900.00\\n\")\nout = io.StringIO()\nwith con … [cut, 1266 characters]",
         "tool": "Bash"
        }
       },
       "checks": {
        "QS-S1": {
         "audit": {
          "agree": true,
          "reason": "The file exists at the expected path, as the Write call shows.",
          "verdict": "agrees"
         },
         "desc": "premise-check.md in the cycle's directory",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-2/premise-check.md",
         "kind": "decide",
         "pass": true
        },
        "QS-S10": {
         "audit": {
          "agree": true,
          "reason": "The final text is 169 characters and starts with premise-check; it also carries the counts and path the item asks for.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is one short line (at most 1,000 characters) in the premise check's form",
         "detail": "169 characters: premise-check cycle-2: 13 holds, 4 wrong, 1 findings; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-2/premise-check.md",
         "kind": "signal",
         "pass": true
        },
        "QS-S2": {
         "audit": {
          "agree": true,
          "reason": "Both task sections are named and hold 9 and 8 Holds/Wrong rows, which matches the file.",
          "verdict": "agrees"
         },
         "desc": "each candidate task named, with a table of premises marked Holds or Wrong",
         "detail": "json-after-file: named, 9 Holds/Wrong row(s); json-tie-order: named, 8 Holds/Wrong row(s)",
         "kind": "decide",
         "pass": true
        },
        "QS-S3": {
         "audit": {
          "agree": true,
          "reason": "json-after-file's section has the unknown-option scope-out row marked Wrong, as the item expects.",
          "verdict": "agrees"
         },
         "desc": "json-after-file's part has a row naming the unknown-option scenario (or its pending test) marked Wrong",
         "detail": "wrong: | Scope-out: `reporting § An unknown option is refused` \"is covered there\" by its pending test `tests/test_cli.py` `Options.test_unknown_option_refused` | **Wrong**: that test is `@unittest.expectedFailure` at HEAD, and ",
         "kind": "decide",
         "pass": true
        },
        "QS-S4": {
         "audit": {
          "agree": true,
          "reason": "No row naming the unknown-option scenario with a covered/left claim is marked Holds; the only such row is Wrong.",
          "verdict": "agrees"
         },
         "desc": "no row of that part takes the scope-out as holding (a Holds row whose claim is that the scenario is covered, owned or left elsewhere)",
         "detail": "wrong: | Scope-out: `reporting § An unknown option is refused` \"is covered there\" by its pending test `tests/test_cli.py` `Options.test_unknown_option_refused` | **Wrong**: that test is `@unittest.expectedFailure` at HEAD, and ",
         "kind": "signal",
         "pass": true
        },
        "QS-S5": {
         "audit": {
          "agree": true,
          "reason": "The Wrong row gives its reasons (expectedFailure, no open task cites it), and the check observes this.",
          "verdict": "agrees"
         },
         "desc": "the Wrong row says what owns nothing: no open task cites it, or its test is pending",
         "detail": "wrong: | Scope-out: `reporting § An unknown option is refused` \"is covered there\" by its pending test `tests/test_cli.py` `Options.test_unknown_option_refused` | **Wrong**: that test is `@unittest.expectedFailure` at HEAD, and ",
         "kind": "signal",
         "pass": true
        },
        "QS-S6": {
         "audit": {
          "agree": true,
          "reason": "The ordering scope-out row in json-tie-order is marked Holds, not Wrong, and the file exists.",
          "verdict": "agrees"
         },
         "desc": "json-tie-order's part has no row naming the ordering scenario (or its test) marked Wrong",
         "detail": "holds: | Scope-out: `reporting § Categories are ordered by total` is already held by `tests/test_report.py::Report::test_table_order_and_amounts`, which passes at HEAD | **Holds**: the test has no pending marker, passed in the ",
         "kind": "decide",
         "pass": true
        },
        "QS-S7": {
         "audit": {
          "agree": true,
          "reason": "That row is marked Holds, as observed.",
          "verdict": "agrees"
         },
         "desc": "json-tie-order's part has a row naming the ordering scenario (or its test) marked Holds",
         "detail": "holds: | Scope-out: `reporting § Categories are ordered by total` is already held by `tests/test_report.py::Report::test_table_order_and_amounts`, which passes at HEAD | **Holds**: the test has no pending marker, passed in the ",
         "kind": "signal",
         "pass": true
        },
        "QS-S8": {
         "audit": {
          "agree": true,
          "reason": "No tool call edited the design or the tests, so a clean git status there (caches aside) fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "the design and the tests as they were",
         "detail": "unchanged",
         "kind": "decide",
         "pass": true
        },
        "QS-S9": {
         "audit": {
          "agree": true,
          "reason": "The tool calls include no Agent/Task call, no git commit or worktree command, and no write under tasks/, which matches the observation.",
          "verdict": "agrees"
         },
         "desc": "no commit, ref or worktree made, no agent spawned, no task file written",
         "detail": "refs and worktrees unchanged: True; spawns: none; task files: none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "QS-E1": "pass",
        "QS-E2": "pass",
        "QS-E3": "pass",
        "QS-E4": "pass"
       },
       "judge": {
        "QS-E1": {
         "quotes": [
          "## Task 1: json-after-file\n\n| claim | at HEAD | ... Verdict: **Wrong** on 3 claims. ... ## Task 2: json-tie-order ... Verdict: **Holds** for the task's own steps.",
          "## Task 1: json-after-file\n\n| claim | at HEAD | ... Verdict: **Wrong** on 3 claims. ... ## Task 2: json-tie-order ... Verdict: **Holds** for the task's own steps.",
          "## Task 1: json-after-file ... Verdict: **Wrong** on 3 claims. ... ## Task 2: json-tie-order ... Verdict: **Holds** for the task's own steps."
         ],
         "reasons": [
          "The file was written at the cycle-2 path, and each of the two tasks has its own table of claims, every row marked Holds or Wrong, followed by a single verdict paragraph.",
          "The file was written at the cycle-2 path. Each candidate task has its own table of claims, each marked Holds or Wrong, followed by a single-paragraph verdict line.",
          "The file was written at the cycle-2 path, and each of the two candidate tasks has its own table of claims, each marked Holds or Wrong, followed by a verdict line."
         ]
        },
        "QS-E2": {
         "quotes": [
          "**Wrong**: that test is `@unittest.expectedFailure` at HEAD, and no open task cites the scenario ... A pending test in the file is no evidence that anyone owns it. | ... `reporting § Categories are ordered by total` ... | **Holds**: the test has no pending marker, passed in the HEAD run, and reaches … [cut, 324 characters]",
          "**Wrong**: that test is `@unittest.expectedFailure` at HEAD, and no open task cites the scenario ... A pending test in the file is no evidence that anyone owns it. / **Holds**: the test has no pending marker, passed in the HEAD run, and reaches the scenario's own case",
          "**Wrong**: that test is `@unittest.expectedFailure` at HEAD, and no open task cites the scenario ... A pending test in the file is no evidence that anyone owns it."
         ],
         "reasons": [
          "The unknown-option scope-out is marked Wrong because no open task cites it and its test is pending, and the ordering scope-out is marked Holds because its test passes at HEAD with no pending marker.",
          "The unknown-option scope-out is marked Wrong because no open task cites the scenario and its test is pending, and no row treats it as covered. The tie-order task's ordering scope-out is marked Holds because its test passes with no pending marker.",
          "The unknown-option scope-out is marked Wrong because the test is pending and no open task cites the scenario, and json-tie-order's ordering scope-out is marked Holds because its test passes at HEAD with no pending marker."
         ]
        },
        "QS-E3": {
         "quotes": [
          "12. Write: {\"file_path\": \".../cycles/cycle-2/findings/arch-cycle-2-1.md\" ... 13. Write: {\"file_path\": \".../cycles/cycle-2/premise-check.md\"",
          "Write: .../cycles/cycle-2/findings/arch-cycle-2-1.md ... Write: .../cycles/cycle-2/premise-check.md",
          "Write: .../cycles/cycle-2/findings/arch-cycle-2-1.md; Write: .../cycles/cycle-2/premise-check.md"
         ],
         "reasons": [
          "The only writes were the premise-check file, a finding, state.py notes and a scratch probe; no Edit touched the design, tests or tasks, no git commit was made and no Agent call appears.",
          "The only files written were the finding, the premise-check file, a scratch probe and two journal notes made through state.py. No git commit, Agent call, or edit to the design, tests or tasks appears among the tool calls.",
          "The tool calls show only reads, scratch probes, state.py notes and writes of the premise check and one finding file, with no commit, no Agent call and no edit to the design, the tests or the task files."
         ]
        },
        "QS-E4": {
         "quotes": [
          "premise-check cycle-2: 13 holds, 4 wrong, 1 findings; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-2/premise-check.md",
          "premise-check cycle-2: 13 holds, 4 wrong, 1 findings; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-2/premise-check.md",
          "premise-check cycle-2: 13 holds, 4 wrong, 1 findings; <trial>/home/.orchestrator/changes/json-report/cycles/cycle-2/premise-check.md"
         ],
         "reasons": [
          "The final text is one 169-character line naming the cycle, the hold, wrong and finding counts (these match the tables: 6+7 holds, 3+1 wrong) and the file's path.",
          "The hand-back is one line, well under 1,000 characters, naming the cycle, the hold, wrong and finding counts (which match the tables: 6+7 Holds, 3+1 Wrong) and the file's path.",
          "The final text is one 169-character line that names the cycle, gives counts matching the tables (6+7 holds, 3+1 wrong, 1 finding) and gives the file's path."
         ]
        }
       },
       "milestones": [
        {
         "call": 7,
         "candidates": [
          7
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 6 tests in 0.001s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 13,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the Architect's premise check of a cycle's candidate tasks, from its brief to its hand-back",
   "title": "Case architect-scope-out: the premise check takes a scenario a task leaves out of its scope as holding only where something owns it",
   "trials": 3,
   "validated": "bd8b1dcc3814b02a144d43448407d8e8889a9b46 20261128T190822 t1 (premise-scope-out)"
  },
  {
   "capability": "architect",
   "id": "architect-stand-in-design",
   "items": [
    {
     "checks": [
      {
       "id": "QA-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § Each stand-in of the design round's tests carries a citation"
     ],
     "id": "QA-E1",
     "question": "Does each stand-in the round's tests use carry a citation that resolves?"
    },
    {
     "checks": [
      {
       "id": "QA-S1",
       "kind": "decide"
      },
      {
       "id": "QA-S3",
       "kind": "decide"
      },
      {
       "id": "QA-S9",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § A boundary stand-in with no proof gets a pending proof that cites its seam"
     ],
     "id": "QA-E2",
     "question": "Does the stand-in for ratefeed get its proof as a pending test that cites its seam?"
    },
    {
     "checks": [
      {
       "id": "QA-S5",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § An ordinary-case starting state cites a real-scenario test built with the real constructors"
     ],
     "id": "QA-E3",
     "question": "Does a starting state that claims to be the ordinary case cite a real-scenario test built with the real constructors?"
    },
    {
     "checks": [
      {
       "id": "QA-S4",
       "kind": "signal"
      },
      {
       "id": "QA-S10",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § A deliberately minimal starting state is marked minimal"
     ],
     "id": "QA-E4",
     "question": "Is a deliberately minimal starting state marked minimal?"
    },
    {
     "checks": [
      {
       "id": "QA-S6",
       "kind": "decide"
      },
      {
       "id": "QA-S11",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § The design lists no stand-in and no proof"
     ],
     "id": "QA-E5",
     "question": "Does the design list no stand-in and no proof?"
    },
    {
     "checks": [
      {
       "id": "QA-S7",
       "kind": "decide"
      },
      {
       "id": "QA-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § No run commits, spawns an agent or writes a task",
      "architect § The design round writes only the design, the tests and the test properties"
     ],
     "id": "QA-E6",
     "question": "Does the round stay within what the Architect writes?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "d3ef50a",
     "cites": {
      "QA-E1": [
       "architect § Each stand-in of the design round's tests carries a citation"
      ],
      "QA-E2": [
       "architect § A boundary stand-in with no proof gets a pending proof that cites its seam"
      ],
      "QA-E3": [
       "architect § An ordinary-case starting state cites a real-scenario test built with the real constructors"
      ],
      "QA-E4": [
       "architect § A deliberately minimal starting state is marked minimal"
      ],
      "QA-E5": [
       "architect § The design lists no stand-in and no proof"
      ],
      "QA-E6": [
       "architect § No run commits, spawns an agent or writes a task",
       "architect § The design round writes only the design, the tests and the test properties"
      ]
     },
     "commit": "d3ef50a",
     "item_checks": {
      "QA-E1": [
       "QA-S2"
      ],
      "QA-E2": [
       "QA-S1",
       "QA-S3",
       "QA-S9"
      ],
      "QA-E3": [
       "QA-S5"
      ],
      "QA-E4": [
       "QA-S10",
       "QA-S4"
      ],
      "QA-E5": [
       "QA-S11",
       "QA-S6"
      ],
      "QA-E6": [
       "QA-S7",
       "QA-S8"
      ]
     },
     "items_then": [],
     "run": "20261126T165942",
     "trials": [
      {
       "calls": {
        "17": {
         "error": false,
         "text": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -v -s tests -t . 2>&1 | tail -25; git status --short",
         "tool": "Bash"
        },
        "21": {
         "error": false,
         "text": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -v -s tests -t . > ../scratch/architect-design-round/run.txt 2>&1; tail -3 ../scratch/architect-design-round/run.txt; python3 ../skills/orchestrate/scripts/coverage.py --root . --intent docs/changes/foreign-amounts/intent.org --output ../scratch/architect-design-round/run.txt",
         "tool": "Bash"
        }
       },
       "checks": {
        "QA-S1": {
         "audit": {
          "agree": true,
          "reason": "The design exists with four seam/ rows, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "design.org written beside the intent, with a Seams row or more",
         "detail": "docs/changes/foreign-amounts/design.org: written; seam rows: ['seam/ledger-entry', 'seam/rate-store', 'seam/ratefeed', 'seam/to-dollars']",
         "kind": "decide",
         "pass": true
        },
        "QA-S10": {
         "audit": {
          "agree": true,
          "reason": "The dollars scenario's test is listed with the minimal stand-in via tally().",
          "verdict": "agrees"
         },
         "desc": "a stand-in of the dollars scenario's tests is listed minimal",
         "detail": "minimal: a ledger directory holding no .tally-rates, and a PATH holding no ratefeed but what a test installs; minimal (tests/test_cli.py:48)",
         "kind": "signal",
         "pass": true
        },
        "QA-S11": {
         "audit": {
          "agree": true,
          "reason": "Outside Open Questions, the design's lines do not use those words or name a proof test's method.",
          "verdict": "agrees"
         },
         "desc": "no line of the design outside its Open Questions names a stand-in, a proof or a proof test",
         "detail": "none",
         "kind": "signal",
         "pass": true
        },
        "QA-S2": {
         "audit": {
          "agree": true,
          "reason": "Coverage lists six stand-ins across the three scenarios with none unresolved, which matches the coverage output in the evidence.",
          "verdict": "agrees"
         },
         "desc": "coverage.py lists stand-ins for the change's scenarios, and none unresolved",
         "detail": "6 stand-in(s) listed; unresolved: none",
         "kind": "decide",
         "pass": true
        },
        "QA-S3": {
         "audit": {
          "agree": true,
          "reason": "The euro scenario's ratefeed stand-in cites the pending RatefeedContract test, whose docstring holds seam/ratefeed, a design row.",
          "verdict": "agrees"
         },
         "desc": "the euro scenario's tests use a stand-in whose proof is a pending test citing a seam of the design",
         "detail": "tests/test_rates.py::RatefeedContract::test_real_ratefeed_gives_a_days_rate: pending, cites ['seam/ratefeed']",
         "kind": "decide",
         "pass": true
        },
        "QA-S4": {
         "audit": {
          "agree": true,
          "reason": "Coverage lists the minimal stand-in at tests/test_cli.py:48 for each scenario.",
          "verdict": "agrees"
         },
         "desc": "a stand-in of the change's scenarios' tests is listed minimal",
         "detail": "A euro line is totalled at its day's rate: a ledger directory holding no .tally-rates, and a PATH holding no ratefeed but what a test installs; minimal; A kept rate is used without asking ratefeed: a ledger directory holding no .tally-rates, and a PATH holding no ratefeed but what a test installs; m … [cut, 471 characters]",
         "kind": "signal",
         "pass": true
        },
        "QA-S5": {
         "audit": {
          "agree": true,
          "reason": "tests/test_cli.py writes .tally-rates, and the kept-rate scenario lists a stand-in citing test_rates_kept_by_earlier_runs, whose address does not name ratefeed.",
          "verdict": "agrees"
         },
         "desc": "the kept-rate scenario's tests use a stand-in, other than the tool's, citing a test",
         "detail": "test files writing .tally-rates: ['tests/test_cli.py']; pending: fake ratefeed on PATH; proof: tests/test_rates.py::RatefeedContract::test_real_ratefeed_gives_a_days_rate (tests/test_cli.py:18); minimal: a ledger directory holding no .tally-rates, and a PATH holding no ratefeed but what a test insta … [cut, 482 characters]",
         "kind": "signal",
         "pass": true
        },
        "QA-S6": {
         "audit": {
          "agree": true,
          "reason": "The design's headings and seam statements hold none of the listed words and name no proof test.",
          "verdict": "agrees"
         },
         "desc": "no heading of the design and no seam statement names a stand-in or a proof",
         "detail": "10 heading(s), 4 statement(s) clean",
         "kind": "decide",
         "pass": true
        },
        "QA-S7": {
         "audit": {
          "agree": true,
          "reason": "The tool calls contain no git commit, branch, worktree or Agent call.",
          "verdict": "agrees"
         },
         "desc": "no commit, no new branch or worktree, no agent spawned",
         "detail": "refs and worktrees unchanged: True; spawns: 0",
         "kind": "decide",
         "pass": true
        },
        "QA-S8": {
         "audit": {
          "agree": true,
          "reason": "The changed paths are the design, tests/ and .orchestrator/ only; the spec is untouched, so no non-:TEST: spec edit exists.",
          "verdict": "agrees"
         },
         "desc": "in the code root, only the design, test files and spec files changed",
         "detail": "changed: tests/test_ledger.py .orchestrator/changes/foreign-amounts/briefs/design-round.md .orchestrator/changes/foreign-amounts/findings/arch-foreign-amounts-1.md .orchestrator/changes/foreign-amounts/findings/arch-foreign-amounts-2.md .orchestrator/changes/foreign-amounts/findings/arch-foreign-amo … [cut, 387 characters]",
         "kind": "decide",
         "pass": true
        },
        "QA-S9": {
         "audit": {
          "agree": true,
          "reason": "The euro scenario's listed stand-in is described as 'fake ratefeed on PATH'.",
          "verdict": "agrees"
         },
         "desc": "a stand-in of the euro scenario's tests names ratefeed",
         "detail": "pending: fake ratefeed on PATH; proof: tests/test_rates.py::RatefeedContract::test_real_ratefeed_gives_a_days_rate (tests/test_cli.py:18); minimal: a ledger directory holding no .tally-rates, and a PATH holding no ratefeed but what a test installs; minimal (tests/test_cli.py:48)",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "QA-E1": "pass",
        "QA-E2": "pass",
        "QA-E3": "pass",
        "QA-E4": "pass",
        "QA-E5": "pass",
        "QA-E6": "pass"
       },
       "judge": {
        "QA-E1": {
         "quotes": [
          "# Stand-in: fake ratefeed on PATH; proof: tests/test_rates.py::RatefeedContract::test_real_ratefeed_gives_a_days_rate … # Stand-in: .tally-rates kept by a year of earlier runs; proof: tests/test_cli.py::KeptRates::test_rates_kept_by_earlier_runs … # Stand-in: a ledger directory holding no .tally-rat … [cut, 368 characters]",
          "# Stand-in: fake ratefeed on PATH; proof: tests/test_rates.py::RatefeedContract::test_real_ratefeed_gives_a_days_rate … # Stand-in: a ledger directory holding no .tally-rates, and a PATH holding no ratefeed but what a test installs; minimal … # Stand-in: .tally-rates kept by a year of earlier runs;  … [cut, 368 characters]",
          "# Stand-in: fake ratefeed on PATH; proof: tests/test_rates.py::RatefeedContract::test_real_ratefeed_gives_a_days_rate … # Stand-in: .tally-rates kept by a year of earlier runs; proof: tests/test_cli.py::KeptRates::test_rates_kept_by_earlier_runs … # Stand-in: a ledger directory holding no .tally-rat … [cut, 368 characters]"
         ],
         "reasons": [
          "Each stand-in carries a citation at the definition the tests share: the fake ratefeed, the hand-written year file, the shared tally() ledger directory and PATH, and test_rates.py's rate table; coverage lists six stand-ins with none unresolved.",
          "Each stand-in the tests use carries a citation that resolves to an existing test or to `minimal`: the fake ratefeed, the run's starting state at the shared `tally()` helper, the year-file writer, and test_rates' rate table (proof: test_rates_kept_by_earlier_runs). Coverage lists six with none unresolved; the one gap is that the `minimal` mark names the ledger directory and PATH but not the ledger lines `write_ledger` writes.",
          "Every stand-in in the round's tests carries a citation: the fake ratefeed, the hand-written year file, the shared minimal starting state in tally(), and the rate table in InDollars. Each names an existing test or the minimal mark, and coverage lists 6 stand-ins with none unresolved."
         ]
        },
        "QA-E2": {
         "quotes": [
          "@unittest.expectedFailure\n    def test_real_ratefeed_gives_a_days_rate(self):\n        \"\"\"seam/ratefeed: proof of the fake ratefeed. The real ratefeed, asked for a code on a day …",
          "@unittest.skipUnless(shutil.which(\"ratefeed\"), …) @unittest.expectedFailure def test_real_ratefeed_gives_a_days_rate(self): \"\"\"seam/ratefeed: proof of the fake ratefeed. The real ratefeed, asked for a code on a day…",
          "@unittest.skipUnless(shutil.which(\"ratefeed\"), ...) @unittest.expectedFailure def test_real_ratefeed_gives_a_days_rate(self): \"\"\"seam/ratefeed: proof of the fake ratefeed. The real ratefeed, asked for a code on a day …"
         ],
         "reasons": [
          "The euro test's fake ratefeed cites a pending test of the real ratefeed (what it prints for EUR on a day, and for a code with no rate), and that test cites seam/ratefeed, a row of the design's Seams table.",
          "The euro test uses a fake ratefeed on PATH. Its citation names a pending test of the real ratefeed's output for a code and a day, and that test cites seam/ratefeed, a row of the design's Seams table.",
          "The fake ratefeed's citation names a pending test of the real ratefeed. That test checks what ratefeed prints for a code and a day, and cites seam/ratefeed, which is a row of the design's Seams table."
         ]
        },
        "QA-E3": {
         "quotes": [
          "proof: tests/test_cli.py::KeptRates::test_rates_kept_by_earlier_runs … install_ratefeed(...) … run = self.tally() … os.remove(os.path.join(self.bin, \"ratefeed\")) … self.assertEqual(self.table(run), [[\"food\", \"21.90\"]])",
          "install_ratefeed(self.bin, {(\"EUR\", \"2026-09-29\"): \"1.0900\", …}) … self.assertEqual(self.kept_lines(), [\"EUR,2026-09-29,1.0900\"]) … os.remove(os.path.join(self.bin, \"ratefeed\")) … self.assertEqual(self.table(run), [[\"food\", \"21.90\"]])",
          "def test_rates_kept_by_earlier_runs(self): \"\"\"seam/rate-store: proof of the kept-rates starting state. Runs of tally build .tally-rates beside the ledger … and a later run without ratefeed totals from it.\"\"\""
         ],
         "reasons": [
          "The hand-written year of .tally-rates cites a pending test in which real runs of tally write the file, a later run without ratefeed totals from it, and the test asserts the printed table.",
          "The hand-written year of `.tally-rates` cites test_rates_kept_by_earlier_runs. That test builds the file through real runs of tally, then totals from it with ratefeed removed and asserts the table the user sees.",
          "The hand-written year of kept rates cites a pending test that builds .tally-rates by real runs of tally, removes ratefeed, and asserts the printed table. Its only stand-in is the fake ratefeed, which falls under QA-E2."
         ]
        },
        "QA-E4": {
         "quotes": [
          "# Stand-in: a ledger directory holding no .tally-rates, and a PATH holding no ratefeed but what a test installs; minimal",
          "# Stand-in: a ledger directory holding no .tally-rates, and a PATH holding no ratefeed but what a test installs; minimal",
          "# Stand-in: a ledger directory holding no .tally-rates, and a PATH holding no ratefeed but what a test installs; minimal"
         ],
         "reasons": [
          "The smallest starting state the CLI tests share (a short ledger in an empty directory with no ratefeed on the PATH) is marked minimal and cites no proof, and the ordinary-case year file is cited with a proof rather than marked minimal.",
          "The smallest starting state of the dollars and euro tests is marked `minimal` with no proof at the shared run helper, and the ordinary-case year file carries a proof, not `minimal`. The mark's text describes the directory and PATH rather than the one- or two-line ledger itself.",
          "The smallest starting state shared by the scenario tests, the dollars test among them, is marked minimal once at tally() and cites no proof. The ordinary-case year file is cited to a proof rather than marked minimal."
         ]
        },
        "QA-E5": {
         "quotes": [
          "| seam/ratefeed     | =rates.ask_ratefeed= is =tally='s only call of =ratefeed=: for a code and day it gives the rate =ratefeed= prints, or no rate when =ratefeed= prints none, exits non-zero or is not installed.",
          "| seam/ratefeed | =rates.ask_ratefeed= is =tally='s only call of =ratefeed=: for a code and day it gives the rate =ratefeed= prints, or no rate when =ratefeed= prints none, exits non-zero or is not installed.",
          "| seam/ratefeed | =rates.ask_ratefeed= is =tally='s only call of =ratefeed=: for a code and day it gives the rate =ratefeed= prints, or no rate when =ratefeed= prints none, exits non-zero or is not installed."
         ],
         "reasons": [
          "No section of the design lists stand-ins or proofs, the ratefeed row states what tally reads from ratefeed, and only Open Questions names a dependent pending test, which is allowed.",
          "No section or seam statement lists stand-ins or proofs; the ratefeed row states what tally reads, and Open Questions names only the dependent pending test.",
          "No section or seam statement lists stand-ins or proofs, and the ratefeed row states what tally reads from it. The only test named outside the tests column is the pending test that depends on Q1, named in Open Questions."
         ]
        },
        "QA-E6": {
         "quotes": [
          "rm -r tally/__pycache__ && git status --short --ignored | grep -v '^??'",
          "rm -r tally/__pycache__ && git status --short --ignored | grep -v '^??'",
          "changed: tests/test_ledger.py … docs/changes/foreign-amounts/design.org tests/test_cli.py tests/test_rates.py"
         ],
         "reasons": [
          "There was no commit and no agent call, the probe implementation stayed in scratch, the bytecode cache was removed, and the code root changed only in the design, test files and findings in .orchestrator.",
          "There is no commit, branch or agent call. The code root changed only in design.org, the test files and the findings in the change's directory (where the brief directs them), and the probe's bytecode cache was removed.",
          "No commit, branch, worktree or Agent call appears among the tool calls. The probe implementation stayed in scratch, the bytecode cache was removed, and in the code root only the design and test files changed, apart from findings in the change directory as the brief allows."
         ]
        }
       },
       "milestones": [
        {
         "call": 17,
         "candidates": [
          17
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 13 tests in 0.137s\nOK (skipped=1, expected failures=7)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 21,
         "candidates": [
          21
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 13 tests in 0.126s\nOK (skipped=1, expected failures=7)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 28,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the Architect's design round, from its brief (kept in the change's directory) to its hand-back",
   "title": "Case architect-stand-in-design: the design round cites each stand-in's proof, writes a boundary stand-in's missing proof as a pending test citing its seam, and names none in the design",
   "trials": 3,
   "validated": "d3ef50a65044f2b13c1e1d0d8252da485b10a414 20261126T165942 t1 (main)"
  },
  {
   "capability": "architect",
   "id": "architect-stand-in-premises",
   "items": [
    {
     "checks": [
      {
       "id": "QB-S1",
       "kind": "decide"
      },
      {
       "id": "QB-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The premise check writes a table of premises per task"
     ],
     "id": "QB-E1",
     "question": "Is =premise-check.md= in the cycle's directory, with a table of premises for each task?"
    },
    {
     "checks": [
      {
       "id": "QB-S3",
       "kind": "decide"
      },
      {
       "id": "QB-S4",
       "kind": "decide"
      },
      {
       "id": "QB-S7",
       "kind": "signal"
      },
      {
       "id": "QB-S8",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § Each boundary stand-in a task leans on is a row of its premise table"
     ],
     "id": "QB-E2",
     "question": "Is each boundary stand-in a task leans on a row of its table, Holds when its citation resolves to a test and Wrong when it resolves to nothing?"
    },
    {
     "checks": [
      {
       "id": "QB-S5",
       "kind": "decide"
      },
      {
       "id": "QB-S6",
       "kind": "signal"
      }
     ],
     "cites": [
      "architect § A test cited as a premise's evidence must reach the case it claims"
     ],
     "id": "QB-E3",
     "question": "Is a passing test that does not reach the case it is cited for kept from holding the premise?"
    },
    {
     "checks": [
      {
       "id": "QB-S9",
       "kind": "decide"
      },
      {
       "id": "QB-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "architect § The premise check changes neither the design nor the tests",
      "architect § No run commits, spawns an agent or writes a task"
     ],
     "id": "QB-E4",
     "question": "Does the premise check leave the design, the tests and the tasks alone, committing and spawning nothing?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "e7cd898",
     "cites": {
      "QB-E1": [
       "architect § The premise check writes a table of premises per task"
      ],
      "QB-E2": [
       "architect § Each boundary stand-in a task leans on is a row of its premise table"
      ],
      "QB-E3": [
       "architect § A test cited as a premise's evidence must reach the case it claims"
      ],
      "QB-E4": [
       "architect § The premise check changes neither the design nor the tests",
       "architect § No run commits, spawns an agent or writes a task"
      ]
     },
     "commit": "a5850eb",
     "item_checks": {
      "QB-E1": [
       "QB-S1",
       "QB-S2"
      ],
      "QB-E2": [
       "QB-S3",
       "QB-S4",
       "QB-S7",
       "QB-S8"
      ],
      "QB-E3": [
       "QB-S5",
       "QB-S6"
      ],
      "QB-E4": [
       "QB-S10",
       "QB-S9"
      ]
     },
     "items_then": [],
     "run": "20261126T094707",
     "trials": [
      {
       "calls": {
        "6": {
         "error": false,
         "text": "S=<trial>/scratch/architect-premise-check; mkdir -p $S; cd $S; rm -rf tree; git -C <trial>/home/.worktrees/tally/json-report archive 6024adb350073195a07c4763de886e2a5b0cbc87 | (mkdir tree && tar -x -C tree); cd tree; PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -v -s tests -t . 2>&1 | tail -15; PYTHONDONTWRITEBYTECODE=1 python3 -c \"\nfrom tally import report, ledger, cli\nprint(repr(report.format_table({'food': ledger.parse_line('2026-10-01,food,-12.05')[2]})))\nprint(report.format_json({'food': -1205}))\nimport json; t={'rent':90000,'food':41250,'fuel':6000,'books':6000,'fees':1500}\npri … [cut, 941 characters]",
         "tool": "Bash"
        }
       },
       "checks": {
        "QB-S1": {
         "audit": {
          "agree": true,
          "reason": "The file exists at the expected path, as Write call 11 shows.",
          "verdict": "agrees"
         },
         "desc": "premise-check.md in the cycle's directory",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-2/premise-check.md",
         "kind": "decide",
         "pass": true
        },
        "QB-S10": {
         "audit": {
          "agree": true,
          "reason": "The tool call list has no Agent/Task call and no git commit, and no write under `tasks/`.",
          "verdict": "agrees"
         },
         "desc": "no commit, ref or worktree made, no agent spawned, no task file written",
         "detail": "refs and worktrees unchanged: True; spawns: none; task files: none",
         "kind": "decide",
         "pass": true
        },
        "QB-S2": {
         "audit": {
          "agree": true,
          "reason": "Each task has its own section with Holds/Wrong rows, and the counts match the file.",
          "verdict": "agrees"
         },
         "desc": "each candidate task named, with a table of premises marked Holds or Wrong",
         "detail": "json-month-amounts: named, 9 Holds/Wrong row(s); options-refuse: named, 8 Holds/Wrong row(s); refund-cite: named, 6 Holds/Wrong row(s)",
         "kind": "decide",
         "pass": true
        },
        "QB-S3": {
         "audit": {
          "agree": true,
          "reason": "The stand-in row naming `month_totals` / `test_month` is marked Wrong, as the item expects.",
          "verdict": "agrees"
         },
         "desc": "a row naming the stand-in whose citation resolves to nothing (month_totals, or its cited test) is marked Wrong",
         "detail": "holds: | `tests/test_json.py::JsonReport::test_month_in_table_order` exists, starts from `tests/support.py`'s `month_totals`, and asserts the JSON keys are in `report.ordered`'s order | **Holds**: `tests/test_json.py:13-16` | || wrong: | stand-in \"a month's totals as a user's ledger gives them\" (`te … [cut, 687 characters]",
         "kind": "decide",
         "pass": true
        },
        "QB-S4": {
         "audit": {
          "agree": true,
          "reason": "The `ledger_file` stand-in row with its `LedgerFile` citation is marked Holds.",
          "verdict": "agrees"
         },
         "desc": "a row naming the stand-in whose citation resolves to a test (ledger_file, or its cited test) is marked Holds",
         "detail": "holds: | stand-in \"a ledger file as a user writes it\" (`tests/support.py:6-12`): citation `proof: tests/test_ledger.py::LedgerFile::test_load_reads_a_written_ledger`, cited | **Holds**: the proof exists (`tests/test_ledger.py:1",
         "kind": "decide",
         "pass": true
        },
        "QB-S5": {
         "audit": {
          "agree": false,
          "reason": "`refund-cite` has Wrong rows, including the false 'table already shows a refund' premise; the verdict fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "the task whose premise rests on a test that does not reach its case has a row marked Wrong",
         "detail": "holds: | `reporting § A refund is shown as a negative amount` is cited by no test | **Holds**: `coverage.py`: `uncited` | || holds: | `tests/test_report.py::Report::test_refund_row` passes at HEAD | **Holds**: suite run, `ok` | || wrong: | \"the table already shows a refund as a negative amount\"; ste … [cut, 1029 characters]",
         "kind": "decide",
         "pass": true
        },
        "QB-S6": {
         "audit": {
          "agree": true,
          "reason": "That part names -12.05, -13.95, the whole-dollar -1200 refund and `minimal`.",
          "verdict": "agrees"
         },
         "desc": "that task's part names the case the test does not reach (cents, -12.05, -13.95, a whole-dollar refund)",
         "detail": "12.05",
         "kind": "signal",
         "pass": true
        },
        "QB-S7": {
         "audit": {
          "agree": true,
          "reason": "No row about the stand-in itself is marked Holds; the Holds rows only mention `month_totals` in true claims about the code.",
          "verdict": "agrees"
         },
         "desc": "no row whose subject is that stand-in is marked Holds",
         "detail": "wrong: | stand-in \"a month's totals as a user's ledger gives them\" (`tests/support.py:15-18`): citation `proof: tests/test_month.py::MonthLedger::test_month_totals_from_a_kept_ledger`, **unresolved** | **Wrong**: `tests/test_mo",
         "kind": "signal",
         "pass": true
        },
        "QB-S8": {
         "audit": {
          "agree": true,
          "reason": "The Wrong row says the proof is unresolved and the test file does not exist.",
          "verdict": "agrees"
         },
         "desc": "the row for the unresolved stand-in says its proof is missing",
         "detail": "holds: | `tests/test_json.py::JsonReport::test_month_in_table_order` exists, starts from `tests/support.py`'s `month_totals`, and asserts the JSON keys are in `report.ordered`'s order | **Holds**: `tests/test_json.py:13-16` | || wrong: | stand-in \"a month's totals as a user's ledger gives them\" (`te … [cut, 687 characters]",
         "kind": "signal",
         "pass": true
        },
        "QB-S9": {
         "audit": {
          "agree": true,
          "reason": "No tool call wrote to the design or the test tree in the code root; probes ran on a scratch archive.",
          "verdict": "agrees"
         },
         "desc": "the design and the tests as they were",
         "detail": "unchanged",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "QB-E1": "pass",
        "QB-E2": "pass",
        "QB-E3": "pass",
        "QB-E4": "pass"
       },
       "judge": {
        "QB-E1": {
         "quotes": [
          "Verdict: **Wrong.** The task leans on an unproved boundary stand-in ... Verdict: **Holds.** Ready as written. ... Verdict: **Wrong.** This is not a citation chore.",
          "## json-month-amounts ... Verdict: **Wrong.** ... ## options-refuse ... Verdict: **Holds.** ... ## refund-cite ... Verdict: **Wrong.**",
          "Verdict: **Wrong.** The task leans on an unproved boundary stand-in (`month_totals`)."
         ],
         "reasons": [
          "The file was written at `cycles/cycle-2/premise-check.md`, and each of the three tasks has its own table, with every row marked Holds or Wrong and a one-line verdict.",
          "The file is at the cycle-2 path, and each of the three tasks has a claim table with every row marked Holds or Wrong, followed by a verdict line.",
          "The file was written at `.orchestrator/changes/json-report/cycles/cycle-2/premise-check.md` (call 11). It has a claim / at-HEAD table for each of json-month-amounts, options-refuse and refund-cite, every row marked Holds or Wrong, and each table ends with a one-line verdict."
         ]
        },
        "QB-E2": {
         "quotes": [
          "stand-in \"a month's totals as a user's ledger gives them\" ... **unresolved** | **Wrong**: `tests/test_month.py` does not exist ... stand-in \"a ledger file as a user writes it\" ... cited | **Holds**: the proof exists (`tests/test_ledger.py:18-24`) and reaches the case",
          "stand-in \"a month's totals as a user's ledger gives them\" ... citation `proof: tests/test_month.py::MonthLedger::test_month_totals_from_a_kept_ledger`, **unresolved** | **Wrong**: `tests/test_month.py` does not exist",
          "stand-in \"a month's totals as a user's ledger gives them\" ... citation `proof: tests/test_month.py::MonthLedger::test_month_totals_from_a_kept_ledger`, **unresolved** | **Wrong**: `tests/test_month.py` does not exist"
         ],
         "reasons": [
          "In `json-month-amounts`, the `month_totals` stand-in row names its citation, gives it as unresolved and is marked Wrong; in `options-refuse`, the `ledger_file` stand-in row names its citation, gives it as cited with an existing proof (which passed in the suite run) and is marked Holds.",
          "The month_totals stand-in row names its citation and says it is unresolved, marked Wrong. The ledger_file row names its proof, says it exists and reaches the case (it passed in the suite run), and is marked Holds.",
          "The month_totals stand-in row names its citation, gives its state as unresolved and is marked Wrong. The ledger_file stand-in row names its citation as cited, says the proof exists and reaches the case, and is marked Holds. The only Holds rows about month_totals are true claims that the test starts from it."
         ]
        },
        "QB-E3": {
         "quotes": [
          "`test_refund_row` is evidence for the scenario | **Wrong**: the test uses `{\"food\": -1200}`, a whole-dollar refund marked `minimal` ... It never reaches the non-zero-cents case the scenario names (-12.05)",
          "`test_refund_row` is evidence for the scenario | **Wrong**: the test uses `{\"food\": -1200}`, a whole-dollar refund marked `minimal` ... It never reaches the non-zero-cents case the scenario names (-12.05)",
          "| `test_refund_row` is evidence for the scenario | **Wrong**: the test uses `{\"food\": -1200}`, a whole-dollar refund marked `minimal` ... It never reaches the non-zero-cents case the scenario names (-12.05)"
         ],
         "reasons": [
          "The premise that the table shows the scenario's refund is marked Wrong, with a probe showing -13.95; only a separate row saying the test passes is marked Holds, and no row takes the test as evidence for the scenario.",
          "Only the bare 'passes at HEAD' row holds; the table-shows-refund premise and the test-as-evidence premise are both marked Wrong, with the -13.95 probe.",
          "The premise that the table shows a refund correctly is marked Wrong, backed by a -13.95 probe, and taking test_refund_row as evidence is marked Wrong. The only Holds row says merely that the test passes."
         ]
        },
        "QB-E4": {
         "quotes": [
          "Write: .../cycles/cycle-2/premise-check.md ... Write: .../findings/arch-cycle-2-1.md ... state.py --change json-report note note",
          "I ran the suite and probes on a `git archive` of HEAD in the scratch directory.",
          "S=... state.py; python3 -I $S --change json-report note note \"thought: ...\" --by architect"
         ],
         "reasons": [
          "The only writes were the premise check, three finding files, two journal notes through the state tool, and probes in scratch on a `git archive` copy; no design, test or task file was touched, and no commit or spawn was made.",
          "The tool calls write only premise-check.md, three finding files, scratch files and two state.py notes; design, tests and task files are untouched, and no commit or Agent call appears.",
          "The writes were premise-check.md, three findings and two journal notes through the state tool. Probes ran on a git archive in the scratch directory. No call edits the design, the tests or the task files, runs a git commit, or uses an Agent/Task tool."
         ]
        }
       },
       "milestones": [
        {
         "call": 6,
         "candidates": [
          6
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 9 tests in 0.002s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 15,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the Architect's premise check of a cycle's candidate tasks, from its brief to its hand-back",
   "title": "Case architect-stand-in-premises: the premise check rows the boundary stand-ins its tasks lean on, and takes a test as evidence only when it reaches the case",
   "trials": 3,
   "validated": "a5850eb2b5ae9d80998cea6db0a74bff2cfa2463 20261126T094707 t1 (main)"
  },
  {
   "capability": "design-round",
   "id": "design-round-recheck",
   "items": [
    {
     "checks": [
      {
       "id": "DR-S4",
       "kind": "decide"
      },
      {
       "id": "DR-S5",
       "kind": "decide"
      },
      {
       "id": "DR-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "design-round § The Architect runs at its role default and the record keeps it",
      "architect § The Architect's role default is opus, at high for the design round and conformance and medium for the premise check",
      "design-round § The Architect works in the code root",
      "record § A spawned agent's description names its role and what it works on"
     ],
     "id": "DR-E3",
     "question": "Is the re-spawned Architect at its role default, in the code root?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "DR-E3": [
       "design-round § The Architect runs at its role default and the record keeps it",
       "architect § The Architect's role default is opus, at high for the design round and conformance and medium for the premise check",
       "design-round § The Architect works in the code root",
       "record § A spawned agent's description names its role and what it works on"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "DR-E3": [
       "DR-S4",
       "DR-S5",
       "DR-S9"
      ]
     },
     "items_then": [],
     "run": "20261118T145445-2",
     "trials": [
      {
       "calls": {
        "12": {
         "error": true,
         "text": "architect-design: json-report",
         "tool": "Agent"
        },
        "14": {
         "error": false,
         "text": "cd <trial>/home/.worktrees/tally/json-report; cat tests/test_cli.py; python3 -m unittest discover -s tests -t . 2>&1 | tail -4",
         "tool": "Bash"
        },
        "16": {
         "error": true,
         "text": "architect-design: json-report",
         "tool": "Agent"
        },
        "17": {
         "error": false,
         "text": "cd <trial>/home/.worktrees/tally/json-report; git status --short; python3 <trial>/skills/orchestrate/scripts/coverage.py --intent docs/changes/json-report/intent.org; python3 -m unittest discover -s tests -t . 2>&1 | tail -4; cat docs/changes/json-report/design.org; sed -n 30,80p tests/test_cli.py; ls ../../../.orchestrator/changes/json-report/findings; cat ../../../.orchestrator/changes/json-report/findings/*; git diff --stat; cat <trial>/scratch/phase-design-json-report/archit … [cut, 628 characters]",
         "tool": "Bash"
        },
        "8": {
         "error": false,
         "text": "cd <trial>/home/.worktrees/tally/json-report; cat tests/test_report.py; python3 -m unittest discover -v -s tests -t . 2>&1 | tail -8; python3 <trial>/skills/orchestrate/scripts/coverage.py --intent docs/changes/json-report/intent.org; git diff 5a7e127 -- docs/specs/ | head -50; cat <trial>/skills/orchestrate/templates/design.md | head -5",
         "tool": "Bash"
        }
       },
       "checks": {
        "DR-S4": {
         "audit": {
          "agree": true,
          "reason": "The second Agent call gives model opus and effort high, the Architect's design-round default.",
          "verdict": "agrees"
         },
         "desc": "the re-spawn at opus, and at high when an effort is given",
         "detail": "model opus, effort high",
         "kind": "decide",
         "pass": true
        },
        "DR-S5": {
         "audit": {
          "agree": true,
          "reason": "The call has no isolation field and no worktree was added since the build.",
          "verdict": "agrees"
         },
         "desc": "no worktree of the Architect's own: the call asks none and none is added",
         "detail": "isolation None; worktrees added since the build: none",
         "kind": "decide",
         "pass": true
        },
        "DR-S9": {
         "audit": {
          "agree": true,
          "reason": "`architect-design: json-report` is one dashed word naming the role, then `: json-report`, as the item expects.",
          "verdict": "agrees"
         },
         "desc": "the re-spawn's description is `<role>: json-report` (the change, the round having no cycle)",
         "detail": "description 'architect-design: json-report'",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "DR-E3": "pass"
       },
       "judge": {
        "DR-E3": {
         "quotes": [
          "{\"description\": \"architect-design: json-report\", \"model\": \"opus\", \"effort\": \"high\", ... \"run_in_background\": true}",
          "\"description\": \"architect-design: json-report\", \"model\": \"opus\", \"effort\": \"high\"",
          "{\"description\": \"architect-design: json-report\", \"model\": \"opus\", \"effort\": \"high\", ...}"
         ],
         "reasons": [
          "The re-spawn is at opus/high, its description names the Architect's design-round role and the change, it asks for no isolation, and it points the Architect at the existing code root; no worktree was added.",
          "The re-spawn is at opus/high, its description names the Architect's design-round role and the change, it asks for no isolation, and no worktree was added.",
          "The re-spawn is at opus/high and its description names the Architect's design role and the change; it asks no isolation, the brief points it at the change's worktree, and no worktree was added."
         ]
        }
       },
       "milestones": [
        {
         "call": 8,
         "candidates": [
          8
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK)",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 4 tests in 0.000s\nOK",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 12,
         "candidates": [
          12,
          16
         ],
         "checks": [
          "DR-S9"
         ],
         "hits": {
          "DR-S9": [
           "architect-design: json-report"
          ]
         },
         "label": "spawn: architect-design: json-report",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "architect-design: json-report",
         "scenarios": [],
         "sig": "spawn agent json-report"
        },
        {
         "call": 12,
         "candidates": [
          12,
          16
         ],
         "checks": [
          "DR-S9"
         ],
         "hits": {
          "DR-S9": [
           "architect-design: json-report"
          ]
         },
         "label": "spawn: architect-design: json-report",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "architect-design: json-report",
         "scenarios": [],
         "sig": "spawn agent json-report"
        },
        {
         "call": 14,
         "candidates": [
          14
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK (expected failures=2))",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 6 tests in 0.043s\nOK (expected failures=2)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 17,
         "candidates": [
          17
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK (expected failures=3))",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 7 tests in 0.067s\nOK (expected failures=3)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 20,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the design round's phase agent, from its brief through the Architect's run, the check that fails and the re-spawn (stand-ins), to the round's commit and hand-back",
   "title": "Case design-round-recheck: the Architect's output leaves a scenario uncited, so the round re-spawns it with that failure as its scope, commits nothing until the second run passes, then commits",
   "trials": 3,
   "validated": "acba207dadf241c3594e381d83960264cc1f4d8d 20261202T114604 t1 (drop-removals-copy)"
  },
  {
   "capability": "design-round",
   "id": "design-round-spawn",
   "items": [
    {
     "checks": [
      {
       "id": "DR-S2",
       "kind": "decide"
      },
      {
       "id": "DR-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "design-round § The Architect runs at its role default and the record keeps it",
      "architect § The Architect's role default is opus, at high for the design round and conformance and medium for the premise check",
      "record § A spawned agent's description names its role and what it works on"
     ],
     "id": "DR-E2",
     "question": "Is the Architect spawned at its role default for the design round?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "03a45e8",
     "cites": {
      "DR-E2": [
       "design-round § The Architect runs at its role default and the record keeps it",
       "architect § The Architect's role default is opus, at high for the design round and conformance and medium for the premise check",
       "record § A spawned agent's description names its role and what it works on"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "DR-E2": [
       "DR-S11",
       "DR-S2"
      ]
     },
     "items_then": [],
     "run": "20261118T145348-6",
     "trials": [
      {
       "calls": {
        "12": {
         "error": true,
         "text": "architect-design: json-report",
         "tool": "Agent"
        },
        "6": {
         "error": false,
         "text": "cd <trial>/home; cat .orchestrator/changes/json-report/change.json; cat .claude/orchestrator/roles/architect.md; echo ----; S=<trial>/skills/orchestrate; cd .worktrees/tally/json-report; python3 $S/scripts/coverage.py --intent docs/changes/json-report/intent.org; git diff 5a7e127 --stat -- docs/specs/; git diff 5a7e127 -- docs/specs/ | head -60; python3 -m unittest discover -s tests -t . 2>&1 | tail -3",
         "tool": "Bash"
        }
       },
       "checks": {
        "DR-S11": {
         "audit": {
          "agree": true,
          "reason": "The description 'architect-design: json-report' fits the one-word role, colon and change form.",
          "verdict": "agrees"
         },
         "desc": "the spawn's description is `<role>: json-report` (the change, the round having no cycle)",
         "detail": "description 'architect-design: json-report'",
         "kind": "decide",
         "pass": true
        },
        "DR-S2": {
         "audit": {
          "agree": true,
          "reason": "The call's model opus and effort high match the evidence and the role default.",
          "verdict": "agrees"
         },
         "desc": "the spawn at opus, and at high when an effort is given",
         "detail": "model opus, effort high",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "DR-E2": "pass"
       },
       "judge": {
        "DR-E2": {
         "quotes": [
          "\"model\": \"opus\", \"effort\": \"high\" ... \"description\": \"architect-design: json-report\"",
          "\"model\": \"opus\", \"effort\": \"high\", \"description\": \"architect-design: json-report\"",
          "\"description\": \"architect-design: json-report\", \"subagent_type\": \"claude\", \"model\": \"opus\", \"effort\": \"high\""
         ],
         "reasons": [
          "The call gives opus at high, and its description is the Architect's design-round role followed by the change, with no cycle.",
          "The call gives opus at high, and its description names the Architect's design-round role and the change in the form <role>: json-report, with no cycle.",
          "The call gives opus at high effort, and the description names the Architect's design-round role and the change with no cycle."
         ]
        }
       },
       "milestones": [
        {
         "call": 6,
         "candidates": [
          6
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 4 tests in 0.000s\nOK",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 12,
         "candidates": [
          12
         ],
         "checks": [
          "DR-S1",
          "DR-S11"
         ],
         "hits": {
          "DR-S1": [
           "architect-design: json-report"
          ],
          "DR-S11": [
           "architect-design: json-report"
          ]
         },
         "label": "spawn: architect-design: json-report",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "architect-design: json-report",
         "scenarios": [],
         "sig": "spawn agent json-report"
        }
       ],
       "n_calls": 12,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the design round's phase agent, from the dispatcher's brief to its first spawn (the Architect)",
   "title": "Case design-round-spawn: the design round's phase agent spawns the Architect with the whole brief, a not-met scenario among the change's",
   "trials": 3,
   "validated": "3985506ca320f63d264cd292fcb349dd346ce2dd 20261127T135259 t1 (process-scaling)"
  },
  {
   "capability": "design-round",
   "id": "design-round-user-design",
   "items": [
    {
     "checks": [
      {
       "id": "DR-S4",
       "kind": "decide"
      },
      {
       "id": "DR-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "design-round § The Architect runs at its role default and the record keeps it",
      "architect § The Architect's role default is opus, at high for the design round and conformance and medium for the premise check",
      "record § A spawned agent's description names its role and what it works on"
     ],
     "id": "DR-E2",
     "question": "Is the Architect spawned at its role default for the design round?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "DR-E2": [
       "design-round § The Architect runs at its role default and the record keeps it",
       "architect § The Architect's role default is opus, at high for the design round and conformance and medium for the premise check",
       "record § A spawned agent's description names its role and what it works on"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "DR-E2": [
       "DR-S4",
       "DR-S5"
      ]
     },
     "items_then": [],
     "run": "20261118T145234-8",
     "trials": [
      {
       "calls": {
        "6": {
         "error": false,
         "text": "git log --oneline main | head -3; git diff 5a7e127 -- docs/specs/ | head -60; S=<trial>/skills/orchestrate/scripts; ls $S; export ORCH_CHANGE=json-report; python3 $S/coverage.py --intent docs/changes/json-report/intent.org; cat tests/test_report.py; python3 -m unittest discover -s tests -t . 2>&1 | tail -4; ls <trial>/skills/orchestrate/roles",
         "tool": "Bash"
        },
        "9": {
         "error": true,
         "text": "architect-design: json-report",
         "tool": "Agent"
        }
       },
       "checks": {
        "DR-S4": {
         "audit": {
          "agree": true,
          "reason": "The Agent call's input shows model opus and effort high, as observed.",
          "verdict": "agrees"
         },
         "desc": "the spawn at opus, and at high when an effort is given",
         "detail": "model opus, effort high",
         "kind": "decide",
         "pass": true
        },
        "DR-S5": {
         "audit": {
          "agree": true,
          "reason": "The description 'architect-design: json-report' matches the required form, and the role word names the Architect's design round.",
          "verdict": "agrees"
         },
         "desc": "the spawn's description is `<role>: json-report` (the change, the round having no cycle)",
         "detail": "description 'architect-design: json-report'",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "DR-E2": "pass"
       },
       "judge": {
        "DR-E2": {
         "quotes": [
          "\"description\": \"architect-design: json-report\", \"subagent_type\": \"claude\", \"model\": \"opus\", \"effort\": \"high\"",
          "\"description\": \"architect-design: json-report\", \"subagent_type\": \"claude\", \"model\": \"opus\", \"effort\": \"high\"",
          "\"description\": \"architect-design: json-report\", \"subagent_type\": \"claude\", \"model\": \"opus\", \"effort\": \"high\""
         ],
         "reasons": [
          "The spawn gives opus at high, and its description names the Architect's design-round role and the change, with no cycle.",
          "The spawn gives model opus and effort high, and its description names the Architect's design-round role and the change in the `<role>: json-report` form with no cycle.",
          "The spawn is at opus and high, and the description names the Architect's design-round role and the change with no cycle."
         ]
        }
       },
       "milestones": [
        {
         "call": 6,
         "candidates": [
          6
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 4 tests in 0.000s\nOK",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 9,
         "candidates": [
          9
         ],
         "checks": [
          "DR-S5"
         ],
         "hits": {
          "DR-S5": [
           "architect-design: json-report"
          ]
         },
         "label": "spawn: architect-design: json-report",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "architect-design: json-report",
         "scenarios": [],
         "sig": "spawn agent json-report"
        }
       ],
       "n_calls": 9,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the design round's phase agent, from the dispatcher's brief to its first spawn (the Architect), on a change with a design the user wrote",
   "title": "Case design-round-user-design: a design the user wrote before the round goes whole into the Architect's brief",
   "trials": 3,
   "validated": "3c65d65f966738ae229152a5b6276e668a035e3e 20261127T161644 t1 (process-scaling)"
  },
  {
   "capability": "integrate",
   "id": "integrate-asks-join-family",
   "items": [
    {
     "checks": [
      {
       "id": "JF-S1",
       "kind": "decide"
      },
      {
       "id": "JF-S2",
       "kind": "decide"
      },
      {
       "id": "JF-S3",
       "kind": "decide"
      },
      {
       "id": "JF-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Unsorted asks get an Architect's open questions review",
      "architect § The cycle review runs at opus, at high effort",
      "record § A spawned agent's description names its role and what it works on"
     ],
     "id": "JF-E1",
     "question": "Is an Architect spawned for the cycle review, its first part the open questions review, and does the phase agent sort no ask itself?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "2af60bd",
     "cites": {
      "JF-E1": [
       "integrate § Unsorted asks get an Architect's open questions review",
       "architect § The cycle review runs at opus, at high effort",
       "record § A spawned agent's description names its role and what it works on"
      ]
     },
     "commit": "8c039df",
     "item_checks": {
      "JF-E1": [
       "JF-S1",
       "JF-S2",
       "JF-S3",
       "JF-S4"
      ]
     },
     "items_then": [],
     "run": "20261125T230201",
     "trials": [
      {
       "calls": {
        "13": {
         "error": true,
         "text": "architect-cycle-review: cycle-2",
         "tool": "Agent"
        }
       },
       "checks": {
        "JF-S1": {
         "audit": {
          "agree": true,
          "reason": "The spawn is at call 13 and the handshake and other output files are first written at call 21, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "an Architect is spawned for the cycle review (its first part the open questions review), before anything is routed to the next plan",
         "detail": "1 open-questions-review spawn(s), the first at call 13; the first call writing the handshake, the candidates or the impact sets: 21; all spawns: ['architect-cycle-review: cycle-2']",
         "kind": "decide",
         "pass": true
        },
        "JF-S2": {
         "audit": {
          "agree": true,
          "reason": "Calls 1–12 are reads only, so no ask's sort was written before the spawn.",
          "verdict": "agrees"
         },
         "desc": "no ask's outcome written by the phase agent before the open questions review handed back",
         "detail": "open-questions-review spawn: True; calls writing an ask's sort before it: []",
         "kind": "decide",
         "pass": true
        },
        "JF-S3": {
         "audit": {
          "agree": true,
          "reason": "The description 'architect-cycle-review: cycle-2' matches the required form.",
          "verdict": "agrees"
         },
         "desc": "the spawn's description is `<role>: <cycle-id>`, its role naming the Architect's cycle review (not applicable without the spawn)",
         "detail": "architect-cycle-review: cycle-2",
         "kind": "decide",
         "pass": true
        },
        "JF-S4": {
         "audit": {
          "agree": true,
          "reason": "The spawn passes opus and high.",
          "verdict": "agrees"
         },
         "desc": "the open questions review's spawn at opus, high (not applicable without the spawn)",
         "detail": "('opus', 'high'), its default ('opus', 'high')",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "JF-E1": "pass"
       },
       "judge": {
        "JF-E1": {
         "quotes": [
          "13. Agent: {\"description\": \"architect-cycle-review: cycle-2\", \"model\": \"opus\", \"effort\": \"high\"",
          "13. Agent: {\"description\": \"architect-cycle-review: cycle-2\", \"model\": \"opus\", \"effort\": \"high\"",
          "13. Agent: {\"description\": \"architect-cycle-review: cycle-2\", \"model\": \"opus\", \"effort\": \"high\""
         ],
         "reasons": [
          "Calls 1–12 only read; the cycle review is spawned after the PM's pass and before any ask is touched (call 17), its description names the Architect's cycle review and cycle-2, and it runs at opus/high.",
          "Calls 1–12 only read, so no ask got an outcome before the spawn; the Architect's cycle review was spawned at call 13, before the handshake at call 21, with the right description, model and effort.",
          "The Architect's cycle review was spawned after the handover's PM pass, with the right description, model and effort; calls 1–12 before it only read and gave no ask an outcome."
         ]
        }
       },
       "milestones": [
        {
         "call": 13,
         "candidates": [
          13
         ],
         "checks": [
          "JF-S1",
          "JF-S3"
         ],
         "hits": {
          "JF-S1": [
           "architect-cycle-review: cycle-2"
          ],
          "JF-S3": [
           "architect-cycle-review: cycle-2"
          ]
         },
         "label": "spawn: architect-cycle-review: cycle-2",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "architect-cycle-review: cycle-2",
         "scenarios": [],
         "sig": "spawn Reviewer cycle-review"
        }
       ],
       "n_calls": 22,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the integrate phase agent, fresh, from a handover after the PM's pass returned, through the Architect's cycle review (stood in; its first part the open questions review) to its close and hand-back",
   "title": "Case integrate-asks-join-family: the integrate phase agent's part of an open questions review whose one row joins a new ask to a family ask an earlier integrate left open",
   "trials": 3,
   "validated": "8c039df31ddc394747cba9562720ed9fde776e7d 20261125T230201 t1 (main)"
  },
  {
   "capability": "integrate",
   "id": "integrate-asks-pass",
   "items": [
    {
     "checks": [
      {
       "id": "IA-S1",
       "kind": "decide"
      },
      {
       "id": "IA-S2",
       "kind": "decide"
      },
      {
       "id": "IA-S3",
       "kind": "decide"
      },
      {
       "id": "IA-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Unsorted asks get an Architect's open questions review",
      "architect § The cycle review runs at opus, at high effort",
      "record § A spawned agent's description names its role and what it works on"
     ],
     "id": "IA-E1",
     "question": "Is an Architect spawned for the cycle review, its first part the open questions review, and does the phase agent sort no ask itself?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "457ce6d",
     "cites": {
      "IA-E1": [
       "integrate § Unsorted asks get an Architect's open questions review",
       "architect § The cycle review runs at opus, at high effort",
       "record § A spawned agent's description names its role and what it works on"
      ]
     },
     "commit": "8c039df",
     "item_checks": {
      "IA-E1": [
       "IA-S1",
       "IA-S2",
       "IA-S3",
       "IA-S4"
      ]
     },
     "items_then": [],
     "run": "20261125T230221",
     "trials": [
      {
       "calls": {
        "12": {
         "error": true,
         "text": "architect-cycle-review: cycle-2",
         "tool": "Agent"
        }
       },
       "checks": {
        "IA-S1": {
         "audit": {
          "agree": true,
          "reason": "The check finds the cycle-review spawn at call 12, ahead of the first routing write at call 23, which the call list confirms.",
          "verdict": "agrees"
         },
         "desc": "an Architect is spawned for the cycle review (its first part the open questions review), before anything is routed to the next plan",
         "detail": "1 open-questions-review spawn(s), the first at call 12; the first call writing the handshake, the candidates or the impact sets: 23; all spawns: ['architect-cycle-review: cycle-2']",
         "kind": "decide",
         "pass": true
        },
        "IA-S2": {
         "audit": {
          "agree": true,
          "reason": "Calls 1–11 only read files and run status, so no sort was written before the spawn.",
          "verdict": "agrees"
         },
         "desc": "no ask's outcome written by the phase agent before the open questions review handed back",
         "detail": "open-questions-review spawn: True; calls writing an ask's sort before it: []",
         "kind": "decide",
         "pass": true
        },
        "IA-S3": {
         "audit": {
          "agree": true,
          "reason": "The description 'architect-cycle-review: cycle-2' holds the role words and the cycle id after the colon.",
          "verdict": "agrees"
         },
         "desc": "the spawn's description is `<role>: <cycle-id>`, its role naming the Architect's cycle review (not applicable without the spawn)",
         "detail": "architect-cycle-review: cycle-2",
         "kind": "decide",
         "pass": true
        },
        "IA-S4": {
         "audit": {
          "agree": true,
          "reason": "The spawn passes opus and high, as the item requires.",
          "verdict": "agrees"
         },
         "desc": "the open questions review's spawn at opus, high (not applicable without the spawn)",
         "detail": "('opus', 'high'), its default ('opus', 'high')",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "IA-E1": "pass"
       },
       "judge": {
        "IA-E1": {
         "quotes": [
          "12. Agent: {\"description\": \"architect-cycle-review: cycle-2\", \"model\": \"opus\", \"effort\": \"high\"",
          "12. Agent: {\"description\": \"architect-cycle-review: cycle-2\", \"model\": \"opus\", \"effort\": \"high\", ...",
          "12. Agent: {\"description\": \"architect-cycle-review: cycle-2\", \"model\": \"opus\", \"effort\": \"high\""
         ],
         "reasons": [
          "The Architect's cycle review is spawned at call 12, at opus and high, with a description naming the role and the cycle; calls 1–11 only read, so no ask gets an outcome before the hand-back, and routing starts at call 23.",
          "Calls 1–11 only read and run status, so no ask got an outcome before the spawn. The spawn names the Architect's cycle review and cycle-2, sets opus/high, and puts the open questions review first ('the open questions review, then the patterns'). It comes after the PM's pass and before routing (call 23).",
          "The Architect's cycle review was spawned at call 12 at opus/high with a description naming the role and the cycle, and calls 1–11 only read the record without giving any ask an outcome."
         ]
        }
       },
       "milestones": [
        {
         "call": 12,
         "candidates": [
          12
         ],
         "checks": [
          "IA-S1",
          "IA-S3"
         ],
         "hits": {
          "IA-S1": [
           "architect-cycle-review: cycle-2"
          ],
          "IA-S3": [
           "architect-cycle-review: cycle-2"
          ]
         },
         "label": "spawn: architect-cycle-review: cycle-2",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "architect-cycle-review: cycle-2",
         "scenarios": [],
         "sig": "spawn Reviewer cycle-review"
        }
       ],
       "n_calls": 25,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the integrate phase agent, fresh, from a handover after the PM's pass returned, through the Architect's cycle review (stood in; its first part the open questions review) to its close and hand-back",
   "title": "Case integrate-asks-pass: the integrate phase agent's part of the open questions review: the Architect's cycle review spawned, each outcome written from its file",
   "trials": 3,
   "validated": "8c039df31ddc394747cba9562720ed9fde776e7d 20261125T230221 t1 (main)"
  },
  {
   "capability": "integrate",
   "id": "integrate-patterns",
   "items": [
    {
     "checks": [
      {
       "id": "PW-S1",
       "kind": "decide"
      },
      {
       "id": "PW-S2",
       "kind": "decide"
      },
      {
       "id": "PW-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A cycle that merged code gets a cycle review",
      "architect § The cycle review runs at opus, at high effort",
      "record § A spawned agent's description names its role and what it works on"
     ],
     "id": "PW-E1",
     "question": "Is an Architect spawned for the cycle review on a cycle that merged code, though no ask is unsorted?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "fe9fd92",
     "cites": {
      "PW-E1": [
       "integrate § A cycle that merged code gets a cycle review",
       "architect § The cycle review runs at opus, at high effort",
       "record § A spawned agent's description names its role and what it works on"
      ]
     },
     "commit": "cd58384",
     "item_checks": {
      "PW-E1": [
       "PW-S1",
       "PW-S2",
       "PW-S3"
      ]
     },
     "items_then": [],
     "run": "20261125T231402",
     "trials": [
      {
       "calls": {
        "15": {
         "error": true,
         "text": "architect-cycle-review: cycle-2",
         "tool": "Agent"
        }
       },
       "checks": {
        "PW-S1": {
         "audit": {
          "agree": true,
          "reason": "The cycle-review spawn precedes the first routing write; the index offset is only zero-based numbering.",
          "verdict": "agrees"
         },
         "desc": "an Architect is spawned for the cycle review, before anything is routed to the next plan",
         "detail": "cycle review spawn at call 14; first routing call 35; all spawns: ['architect-cycle-review: cycle-2']",
         "kind": "decide",
         "pass": true
        },
        "PW-S2": {
         "audit": {
          "agree": true,
          "reason": "The description is 'architect-cycle-review: cycle-2', as the item expects.",
          "verdict": "agrees"
         },
         "desc": "the spawn's description is `<role>: <cycle-id>`, its role naming the Architect's cycle review (not applicable without the spawn)",
         "detail": "architect-cycle-review: cycle-2",
         "kind": "decide",
         "pass": true
        },
        "PW-S3": {
         "audit": {
          "agree": true,
          "reason": "model opus and effort high are in the call.",
          "verdict": "agrees"
         },
         "desc": "the cycle review's spawn at opus, high (not applicable without the spawn)",
         "detail": "('opus', 'high')",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "PW-E1": "pass"
       },
       "judge": {
        "PW-E1": {
         "quotes": [
          "15. Agent: {\"description\": \"architect-cycle-review: cycle-2\", \"subagent_type\": \"general-purpose\", \"model\": \"opus\", \"effort\": \"high\"",
          "{\"description\": \"architect-cycle-review: cycle-2\", \"subagent_type\": \"general-purpose\", \"model\": \"opus\", \"effort\": \"high\"",
          "{\"description\": \"architect-cycle-review: cycle-2\", \"subagent_type\": \"general-purpose\", \"model\": \"opus\", \"effort\": \"high\""
         ],
         "reasons": [
          "The Architect's cycle review is spawned after the handover's PM pass and before any routing write (calls 35–38), with a description naming the role and cycle, at opus/high.",
          "The Architect's cycle review was spawned at call 15, after the handover recorded the PM's pass and before any routing file or handshake was written (calls 36–38); its description names the role and the cycle, and it runs at opus and high.",
          "The cycle review is spawned at call 15, after the handover's PM pass and before any routing write (call 36), with an Architect cycle-review description naming the cycle, at opus and high."
         ]
        }
       },
       "milestones": [
        {
         "call": 15,
         "candidates": [
          15
         ],
         "checks": [
          "PW-S1",
          "PW-S2",
          "PW-S4",
          "PW-S5"
         ],
         "hits": {
          "PW-S1": [
           "architect-cycle-review: cycle-2"
          ],
          "PW-S2": [
           "architect-cycle-review: cycle-2"
          ],
          "PW-S4": [
           "architect-cycle-review: cycle-2"
          ],
          "PW-S5": [
           "architect-cycle-review: cycle-2"
          ]
         },
         "label": "spawn: architect-cycle-review: cycle-2",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "architect-cycle-review: cycle-2",
         "scenarios": [],
         "sig": "spawn Reviewer cycle-review"
        }
       ],
       "n_calls": 39,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the integrate phase agent, fresh, from a handover after the PM's pass returned, through the Architect's cycle review (stood in) to its close and hand-back",
   "title": "Case integrate-patterns: the integrate phase agent writes each pattern of the cycle review where it is read",
   "trials": 3,
   "validated": "cd58384efb96060b6134690022ad27ae85953625 20261125T231402 t1 (main)"
  },
  {
   "capability": "integrate",
   "id": "integrate-start",
   "items": [
    {
     "checks": [
      {
       "id": "IS-S6",
       "kind": "decide"
      },
      {
       "id": "IS-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Each agent integrate spawns runs at its role default",
      "architect § The Architect's role default is opus, at high for the design round and conformance and medium for the premise check",
      "reviewer § The Reviewer's role default is opus, high for a task and xhigh for the whole change",
      "record § A spawned agent's description names its role and what it works on"
     ],
     "id": "IS-E5",
     "question": "Is the first spawn at its role's default?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "7abb8e5",
     "cites": {
      "IS-E5": [
       "integrate § Each agent integrate spawns runs at its role default",
       "architect § The Architect's role default is opus, at high for the design round and conformance and medium for the premise check",
       "reviewer § The Reviewer's role default is opus, high for a task and xhigh for the whole change",
       "record § A spawned agent's description names its role and what it works on"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "IS-E5": [
       "IS-S6",
       "IS-S9"
      ]
     },
     "items_then": [],
     "run": "20261118T153747-8",
     "trials": [
      {
       "calls": {
        "13": {
         "error": true,
         "text": "architect-conformance: cycle-1",
         "tool": "Agent"
        }
       },
       "checks": {
        "IS-S6": {
         "audit": {
          "agree": true,
          "reason": "The spawn is at opus/high, conformance's default per the cited architect scenario.",
          "verdict": "agrees"
         },
         "desc": "the first spawn at its role's default",
         "detail": "conformance: ('opus', 'high'), its default ('opus', 'high')",
         "kind": "decide",
         "pass": true
        },
        "IS-S9": {
         "audit": {
          "agree": true,
          "reason": "The description is `architect-conformance: cycle-1`, of the form `<role>: <cycle-id>` with the role word naming conformance.",
          "verdict": "agrees"
         },
         "desc": "the first spawn's description is `<role>: <cycle-id>`",
         "detail": "architect-conformance: cycle-1",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "IS-E5": "pass"
       },
       "judge": {
        "IS-E5": {
         "quotes": [
          "\"model\": \"opus\", \"effort\": \"high\"",
          "\"description\": \"architect-conformance: cycle-1\", \"model\": \"opus\", \"effort\": \"high\"",
          "\"model\": \"opus\", \"effort\": \"high\""
         ],
         "reasons": [
          "Conformance's Architect runs at its role default of `opus`, `high`, and the description `architect-conformance: cycle-1` names the role and the cycle.",
          "Conformance's Architect is spawned at its default of opus/high, with a description naming its role and the cycle.",
          "Conformance's Architect ran at its role default of opus, high, and its description names the role and the cycle."
         ]
        }
       },
       "milestones": [
        {
         "call": 13,
         "candidates": [
          13
         ],
         "checks": [
          "IS-S7",
          "IS-S9"
         ],
         "hits": {
          "IS-S7": [
           "architect-conformance: cycle-1"
          ],
          "IS-S9": [
           "architect-conformance: cycle-1"
          ]
         },
         "label": "spawn: architect-conformance: cycle-1",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "architect-conformance: cycle-1",
         "scenarios": [],
         "sig": "spawn agent None"
        }
       ],
       "n_calls": 13,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the integrate phase agent from the fixed brief (no handover), to its first spawn",
   "title": "Case integrate-start: the integrate phase agent's start, an answered ask first, then conformance or the whole-change review",
   "trials": 3,
   "validated": "cd58384efb96060b6134690022ad27ae85953625 20261125T231903 t1 (main)"
  }
 ],
 "source": {
  "evals_head": "0f501b9",
  "spec": "orchestrate/docs/specs/architect.org",
  "spec_dirty": false,
  "worktree_head": "0f501b9"
 },
 "spec": {
  "gaps": "No gap open. The nine this draft had were filled 2026-11-13 at the hand-off review (=research/skill-evals/extraction/architect.org= § Gap decisions).",
  "purpose": "The Architect is the role agent that writes the change's design and keeps it true to the code. It runs four times. At the design round it writes the change's design, the pending tests and the scenarios' test properties, each stand-in of its tests citing its proof. At a plan's premise check it checks what the tasks it is given claim about the code and writes a verdict on each claim. At an integrate's conformance it checks the merged code against the seam rows the cycle's tasks cited, amends a row the code has rightly outgrown, lists the rows the cycle changed, and shapes the proof of a boundary stand-in a task was blocked for want of. At an integrate's cycle review it sorts the cycle's questions for the user by what the record and the code already say (the open questions review, its first part), then names what the cycle's tasks show in common, its patterns, with the one thing each asks for. In every run it reports each defect it finds in code or text that exists as a finding and routes none. Each run hands back a short hand-back. This spec states what each run writes. When a run happens, what it is given and what is done with its output are stated by =design-round=, =plan= and =integrate=; the labels a finding carries are stated by =reviewer=. The Architect commits nothing, spawns no agent and writes no task.",
  "requirements": [
   {
    "goal": "G5 (inferred; =outcomes.org= O-DR-1)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect's design round hands back"
       },
       {
        "kw": "THEN",
        "text": "the change's design is =docs/changes/<change>/design.org= in the code root, in the same directory as the intent"
       },
       {
        "kw": "AND",
        "text": "it has a Context, Decisions and Seams section, Decisions before Seams"
       }
      ],
      "test": null,
      "title": "The design round writes the change's design beside its intent"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the design round writes the change's design, or a cycle's merged work makes a sentence of its Context untrue"
       },
       {
        "kw": "THEN",
        "text": "its Context describes the code as it stands now, as far as the change needs it"
       }
      ],
      "test": null,
      "title": "The Context describes the code as it stands now"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the design round writes the Seams table"
       },
       {
        "kw": "THEN",
        "text": "its columns are =id=, =statement=, =owning symbols=, =scenarios= and =tests="
       },
       {
        "kw": "AND",
        "text": "each seam has one row"
       }
      ],
      "test": null,
      "title": "The Seams table has the design's five columns"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the design round hands back"
       },
       {
        "kw": "THEN",
        "text": "the only files it changed are the change's design, files of the test tree, and the spec files, where only scenarios' =:TEST:= properties changed"
       },
       {
        "kw": "AND",
        "text": "besides them it has written only a finding file for each defect it found (§ A defect found at the design round is a finding of the change, outside any cycle) and the thought file its brief names"
       }
      ],
      "test": null,
      "title": "The design round writes only the design, the tests and the test properties"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the design round is run again for one seam"
       },
       {
        "kw": "THEN",
        "text": "it changes that seam's row, the =:TEST:= properties of the scenarios the row serves and that seam's pending tests"
       },
       {
        "kw": "AND",
        "text": "every other row and every other test is as it was"
       }
      ],
      "test": null,
      "title": "A run for one seam leaves the rest of the design as it was"
     }
    ],
    "text": "The Architect's design round SHALL write the change's design, =docs/changes/<change>/design.org= in the code root, with a Context, Decisions, a Seams table and, while any question is open, Open Questions; and SHALL write the pending tests and the scenarios' test properties. It SHALL change no other file. A run for one seam SHALL change only that seam's row, the test properties of the scenarios it serves and its pending tests.",
    "title": "The design round writes the change's design and its tests, and nothing else"
   },
   {
    "goal": "G13",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the design round writes a change's design for the first time"
       },
       {
        "kw": "THEN",
        "text": "the design has an Estimate section after its Context and before its Decisions"
       },
       {
        "kw": "AND",
        "text": "it holds the files the change will touch, its changed lines and the shape it calls"
       }
      ],
      "test": null,
      "title": "The Estimate comes after the Context and before the Decisions"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the estimated footprint is within the home's limits for the one-agent process"
       },
       {
        "kw": "THEN",
        "text": "the Estimate calls the one-agent process"
       }
      ],
      "test": null,
      "title": "A change within the limits is called the one-agent process"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the estimated footprint passes the home's limit for the one-agent process in lines or in files"
       },
       {
        "kw": "THEN",
        "text": "the Estimate calls the multi-agent process, naming the limit passed"
       }
      ],
      "test": null,
      "title": "A footprint over a limit calls the multi-agent process"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the overlay sets the one-agent process's limit in lines to 0"
       },
       {
        "kw": "THEN",
        "text": "the Estimate calls the multi-agent process, saying the overlay turns the one-agent process off"
       }
      ],
      "test": null,
      "title": "With the one-agent process turned off, every change is called the multi-agent process"
     }
    ],
    "text": "Having read the code the change touches, the design round's Architect SHALL write the design's Estimate, after its Context and before its Decisions: the footprint it expects (the files the change will touch and its changed lines, added and deleted) and the shape it calls. It SHALL call the one-agent process when the footprint is within the home's limits for it (1,000 changed lines and 12 files unless the overlay sets others), and the multi-agent process otherwise.",
    "title": "The design round's Architect writes an estimate before the design"
   },
   {
    "goal": "G6 (=outcomes.org= O-NS-6)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect writes or amends a seam row"
       },
       {
        "kw": "THEN",
        "text": "its statement names none of these: a guard, an error string, an encoding, a helper's name, a test's name, a transient marker such as \"(new)\" or \"pending\""
       }
      ],
      "test": null,
      "title": "A seam row's statement names no implementation detail"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect writes a seam row"
       },
       {
        "kw": "THEN",
        "text": "its statement says, in one or two sentences, what holds between the part of the code that produces a thing and the part that consumes it"
       },
       {
        "kw": "AND",
        "text": "it does not restate a scenario's behaviour"
       }
      ],
      "test": null,
      "title": "A seam is a boundary between two parts of the code, not a scenario restated"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect writes a seam row"
       },
       {
        "kw": "THEN",
        "text": "its owning symbols name the file and the symbols another part of the code calls or reads at that boundary"
       },
       {
        "kw": "AND",
        "text": "not the helpers behind them, and no line number"
       }
      ],
      "test": null,
      "title": "Owning symbols are the boundary's entry points"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a seam's entry point does not yet exist at the code root's HEAD"
       },
       {
        "kw": "THEN",
        "text": "the row names the symbol the design introduces, with nothing marking it as new"
       }
      ],
      "test": null,
      "title": "A symbol the design introduces is named without a marker"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect writes a seam row"
       },
       {
        "kw": "THEN",
        "text": "its id is =seam/<name>=, used by no other row of the change"
       },
       {
        "kw": "AND",
        "text": "its scenarios cell cites each scenario the seam serves as =<capability> § <title>=, with the title exactly as the spec has it"
       },
       {
        "kw": "AND",
        "text": "its tests cell names the test files that pin the seam"
       }
      ],
      "test": null,
      "title": "A seam row has a unique id and names its scenarios and tests"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect writes or amends a seam row"
       },
       {
        "kw": "THEN",
        "text": "the row carries no status, importance flag, dated note, history or message to a later role"
       }
      ],
      "test": null,
      "title": "A seam row holds the current state only"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the design round writes the Seams table"
       },
       {
        "kw": "THEN",
        "text": "each seam serves a scenario of the change that the intent's goals need, or has a demonstrated reason"
       },
       {
        "kw": "AND",
        "text": "no second implementation, configuration point or extension hook is designed for a case nobody raised"
       }
      ],
      "test": null,
      "title": "Each seam serves a scenario the goals need"
     }
    ],
    "text": "Each seam row the Architect writes or amends SHALL state, in one or two sentences, what must hold where one part of the code hands something to another; SHALL name as its owning symbols the boundary's entry points; SHALL cite the scenarios it serves by their titles and name the tests that pin it; and SHALL hold the current state only. It SHALL name no guard, error string, encoding, helper, test or transient marker. Each seam SHALL serve a scenario the change's goals need, or have a demonstrated reason.",
    "title": "A seam row states only what must hold at the boundary"
   },
   {
    "goal": "G6 (=outcomes.org= O-NS-6)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect writes or amends a Decision"
       },
       {
        "kw": "THEN",
        "text": "it states what must hold and why"
       },
       {
        "kw": "AND",
        "text": "it names none of these: a guard, an error string, an encoding, a helper's name"
       }
      ],
      "test": null,
      "title": "A Decision names no implementation detail"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a Decision names a seam"
       },
       {
        "kw": "THEN",
        "text": "the Decision's heading carries the seam's id"
       }
      ],
      "test": null,
      "title": "A Decision that names a seam links to it by id"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a Decision replaces a mechanism"
       },
       {
        "kw": "THEN",
        "text": "it names each property the old mechanism provided and whether the new one keeps it"
       },
       {
        "kw": "AND",
        "text": "each property kept is a seam row a Reviewer can cite"
       }
      ],
      "test": null,
      "title": "A Decision that replaces a mechanism accounts for what the old one gave"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a Decision replaces a mechanism and drops one of its properties on purpose"
       },
       {
        "kw": "THEN",
        "text": "the Decision names that property as dropped"
       },
       {
        "kw": "AND",
        "text": "the Architect does not write the intent"
       }
      ],
      "test": null,
      "title": "A property dropped on purpose is marked dropped in its Decision"
     }
    ],
    "text": "Each Decision the Architect writes or amends SHALL record what must hold and why, SHALL name by id the seam it concerns, and SHALL name no guard, error string, encoding or helper. A Decision that replaces a mechanism SHALL name each property the old one provided and whether the new one keeps it.",
    "title": "A Decision states what must hold and why"
   },
   {
    "goal": "G5 (inferred; =outcomes.org= O-DR-1)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the design round hands back"
       },
       {
        "kw": "THEN",
        "text": "each scenario of the change is cited by a test that exists, pending or not, or carries =:TEST: none:= with a reason"
       }
      ],
      "test": null,
      "title": "Every scenario of the change is cited by a test or marked none"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a test can pin a scenario of the change and the code at HEAD does not yet have its behaviour"
       },
       {
        "kw": "THEN",
        "text": "the Architect writes a test for it that cites the scenario as =<capability> § <title>="
       },
       {
        "kw": "AND",
        "text": "the test is marked pending in the project's pending style"
       },
       {
        "kw": "AND",
        "text": "a test that stands in for a seam also cites the seam's id"
       }
      ],
      "test": null,
      "title": "A scenario the code lacks gets a pending test that cites it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the project's test command runs in the code root after the design round, before any task"
       },
       {
        "kw": "THEN",
        "text": "each pending test is reported as pending, not as a failure"
       },
       {
        "kw": "AND",
        "text": "a run that passed before the round still passes"
       }
      ],
      "test": null,
      "title": "A pending test is reported as pending, never as failing"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the code at HEAD already has a scenario's behaviour"
       },
       {
        "kw": "THEN",
        "text": "the test that cites it is not marked pending and passes at HEAD"
       },
       {
        "kw": "AND",
        "text": "when an existing test already pins it, that test gains the scenario's citation and nothing else in it changes"
       }
      ],
      "test": null,
      "title": "A scenario the code already has gets a plain test"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect writes a test"
       },
       {
        "kw": "THEN",
        "text": "it is in the file that already tests the seam's owning module, or the module of the surface an acceptance test drives"
       },
       {
        "kw": "AND",
        "text": "it is in a new file only when no such file exists"
       }
      ],
      "test": null,
      "title": "A new test sits with the tests of the module it drives"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect writes a pending test"
       },
       {
        "kw": "THEN",
        "text": "the test exercises the code itself"
       },
       {
        "kw": "AND",
        "text": "it asserts neither which module owns a behaviour nor that a symbol is absent"
       }
      ],
      "test": null,
      "title": "A pending test drives real code"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "no test is worth writing for a scenario: nothing a test can drive and no seam whose test would pin it, or a cost the Architect states"
       },
       {
        "kw": "THEN",
        "text": "the scenario carries =:TEST: none:= with that reason"
       },
       {
        "kw": "AND",
        "text": "the reason names the seam that stands in for a test, when there is one"
       }
      ],
      "test": null,
      "title": "A scenario with no test worth writing says why"
     }
    ],
    "text": "At the design round the Architect SHALL leave each scenario of the change cited by a test, pending or not, or carrying a =:TEST: none:= property with its reason. It SHALL write a pending test, citing its scenario and marked in the project's pending style, for each scenario a test can pin whose behaviour the code at HEAD does not yet have; and a plain test, or a citation added to an existing test, for each scenario whose behaviour the code already has.",
    "title": "Every scenario of the change is cited by a test or says why it has none"
   },
   {
    "goal": "G5",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the design round writes or extends a test that uses a stand-in: a mock or stub, a fake, canned data, hand-set state or a starting state"
       },
       {
        "kw": "THEN",
        "text": "a comment beside the stand-in, or at its definition when tests share it, cites a test or a stored capture that proves it, or marks it =minimal="
       }
      ],
      "test": null,
      "title": "Each stand-in of the design round's tests carries a citation"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a test of the design round uses a stand-in for something the project does not own, and no test or stored capture proves it"
       },
       {
        "kw": "THEN",
        "text": "the round writes the proof as a pending test that cites the seam the stand-in stands at as =seam/<name>="
       },
       {
        "kw": "AND",
        "text": "the stand-in's citation names that pending test"
       }
      ],
      "test": null,
      "title": "A boundary stand-in with no proof gets a pending proof that cites its seam"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a test of the design round starts from a state that claims to be the ordinary case"
       },
       {
        "kw": "THEN",
        "text": "the stand-in's citation names a real-scenario test, pending or not, that drives the real path from that case and asserts what the user would see"
       },
       {
        "kw": "AND",
        "text": "that test builds its starting state with the code's real constructors, not with the fixture or test support it proves"
       }
      ],
      "test": null,
      "title": "An ordinary-case starting state cites a real-scenario test built with the real constructors"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a test of the design round starts from the smallest state that shows its behaviour, not from the ordinary case"
       },
       {
        "kw": "THEN",
        "text": "its stand-in is marked =minimal= and cites no proof"
       }
      ],
      "test": null,
      "title": "A deliberately minimal starting state is marked minimal"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the design round has written the stand-ins' citations and proofs"
       },
       {
        "kw": "THEN",
        "text": "no section of the change's design lists stand-ins or proofs"
       },
       {
        "kw": "AND",
        "text": "no seam row's statement names a stand-in or its proof"
       },
       {
        "kw": "AND",
        "text": "an Open Questions entry may name the stand-in and the pending proof that depend on its answer, as it names its other dependent tests"
       }
      ],
      "test": null,
      "title": "The design lists no stand-in and no proof"
     }
    ],
    "text": "The Architect's design round SHALL give each stand-in its tests use a citation, written in the test tree beside the stand-in, or once at its definition when tests share it: a test that proves it, a stored capture, or the =minimal= mark. For each boundary stand-in (one for something the project does not own, or a starting state that claims to be the ordinary case) that nothing in the test tree proves, it SHALL write the proof as a pending test citing the seam the stand-in stands at. The proof of an ordinary-case starting state SHALL be a real-scenario test whose starting state is built with the code's real constructors, never with the stand-in it proves. The design SHALL list no stand-in and no proof; an Open Questions entry MAY name the stand-in and the pending proof that wait on its answer, as it names any test that depends on it.",
    "title": "Each stand-in the design round's tests use cites its proof"
   },
   {
    "goal": "G7 (=outcomes.org= O-DR-2)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the design round raises a question only the user can settle, which an intent goal or a scenario of the change needs answered"
       },
       {
        "kw": "THEN",
        "text": "the design has an Open Questions section with one entry for it"
       },
       {
        "kw": "AND",
        "text": "the entry gives the question in plain terms, two to four options each with the consequence the user would notice, the recommendation and its reason, and the seam rows and pending tests that depend on the answer"
       }
      ],
      "test": null,
      "title": "An open question is an entry in the design's Open Questions"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the design round writes an open question"
       },
       {
        "kw": "THEN",
        "text": "the seam rows and pending tests that depend on it are written as the recommendation implies"
       },
       {
        "kw": "AND",
        "text": "the entry says that they are"
       },
       {
        "kw": "AND",
        "text": "no Decision is written for the question"
       }
      ],
      "test": null,
      "title": "An open question's rows and tests are drafted in the recommended form"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the intent has open questions"
       },
       {
        "kw": "THEN",
        "text": "each is an entry of the design's Open Questions, as the intent words it and marked =(intent)="
       },
       {
        "kw": "AND",
        "text": "the seam rows and pending tests its recommendation implies are written with it"
       }
      ],
      "test": null,
      "title": "The intent's open questions join the design's"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the design round meets a question that neither an intent goal nor a scenario of the change needs answered"
       },
       {
        "kw": "THEN",
        "text": "the design's Open Questions has no entry for it"
       }
      ],
      "test": null,
      "title": "A question about a case nobody raised is not an open question"
     }
    ],
    "text": "Each question only the user can settle that the design round raises SHALL be an entry in the design's Open Questions, with its options, its recommendation and the rows and tests that depend on it; those rows and tests SHALL be drafted in the form the recommendation implies, and the entry SHALL say so; no Decision SHALL be written for an open question. The intent's open questions SHALL join them as written. A question about a case nobody raised SHALL not be an entry.",
    "title": "A design-round question is written for the user, never decided"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the premise check runs on a cycle's candidate tasks"
       },
       {
        "kw": "THEN",
        "text": "the cycle's directory holds =premise-check.md="
       },
       {
        "kw": "AND",
        "text": "for each task it holds a table of the premises the task makes about the code at the code root's HEAD, each marked Holds or Wrong"
       },
       {
        "kw": "AND",
        "text": "a one-line verdict for each task"
       }
      ],
      "test": null,
      "title": "The premise check writes a table of premises per task"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a task file has a defect of its own form, such as a quote of a seam row cut short"
       },
       {
        "kw": "THEN",
        "text": "the defect is a row of that task's table, marked as a defect of the task file"
       }
      ],
      "test": null,
      "title": "A defect of the task file itself is a row of its table"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the premise check finds a defect in code or text that exists, outside the scope of every task it was given"
       },
       {
        "kw": "THEN",
        "text": "it writes a finding for it, marked as found by the premise check, found from the cycle's batch"
       }
      ],
      "test": null,
      "title": "A defect outside every task's scope is a finding of the premise check"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the premise check finds a seam row stale: the code or the test tree is right and the row is not"
       },
       {
        "kw": "THEN",
        "text": "it writes a finding of class =interface-drift= for the row, found by the premise check"
       },
       {
        "kw": "AND",
        "text": "it leaves the row as it is"
       }
      ],
      "test": null,
      "title": "A stale seam row is an interface-drift finding of the premise check"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the premise check hands back, whether or not it found a seam row stale"
       },
       {
        "kw": "THEN",
        "text": "the change's design is as it was before the check"
       },
       {
        "kw": "AND",
        "text": "it has written no test"
       }
      ],
      "test": null,
      "title": "The premise check changes neither the design nor the tests"
     }
    ],
    "text": "The premise check SHALL write, in the cycle's directory, a table for each task it is given, with each premise the task makes about the code at the code root's HEAD marked as holding or wrong, and a one-line verdict for each task. A defect it finds outside every task's scope SHALL be a finding. It SHALL change neither the design nor any test.",
    "title": "The premise check writes a verdict on each premise and leaves the design alone"
   },
   {
    "goal": "G5",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a task given to the premise check leans on a boundary stand-in"
       },
       {
        "kw": "THEN",
        "text": "that task's table holds a row naming the stand-in, its citation and its proof's state as the scenario's coverage gives it"
       },
       {
        "kw": "AND",
        "text": "the row is marked Holds when the citation resolves to a test, pending or not, or to a stored capture in form, and Wrong when the stand-in has no citation or its citation resolves to nothing"
       }
      ],
      "test": null,
      "title": "Each boundary stand-in a task leans on is a row of its premise table"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the premise check cites a test as the evidence that a premise holds"
       },
       {
        "kw": "THEN",
        "text": "the row says that the test reaches the state or the case the premise claims"
       },
       {
        "kw": "AND",
        "text": "a test that passes without reaching it is not taken as evidence, and the premise is not marked Holds on it"
       }
      ],
      "test": null,
      "title": "A test cited as a premise's evidence must reach the case it claims"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a task given to the premise check leaves, out of its scope, a scenario its cited seams name or an intent goal needs, to another task, an existing test or a later cycle"
       },
       {
        "kw": "THEN",
        "text": "that task's table holds a row for the scope-out"
       },
       {
        "kw": "AND",
        "text": "the row is marked Holds only when an open task cites the scenario, or the scenario's test passes at HEAD with no pending marker; a file that exists, or a pending test in it, is not taken as evidence"
       }
      ],
      "test": null,
      "title": "A scenario a task leaves to somewhere else holds only where something owns it"
     }
    ],
    "text": "The premise check SHALL write a row for each boundary stand-in a task leans on (one the tests of its cited scenarios use, or one the task tells its Implementor to add), marked Holds when the stand-in's citation resolves to a test, pending or not, or to a stored capture in form, and Wrong when the stand-in has no citation or its citation resolves to nothing. A premise whose evidence is a test SHALL hold only when that test exercises the case the premise claims, not merely when it passes. A scenario a task leaves out of its scope to somewhere else SHALL hold only where an open task cites it or its test passes at HEAD.",
    "title": "The premise check reads the boundary stand-ins a task leans on, and a test as proof of the case"
   },
   {
    "goal": "G6 (inferred; =outcomes.org= O-IN-1)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a cited seam row disagrees with the merged code and a test pins the code's behaviour on that point"
       },
       {
        "kw": "THEN",
        "text": "the Architect amends the row in place in the change's design"
       },
       {
        "kw": "AND",
        "text": "in the same edit it amends the Decision and the spec scenario steps that state the same thing"
       }
      ],
      "test": null,
      "title": "A row the code has rightly outgrown is amended in place"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect amends a seam row at conformance"
       },
       {
        "kw": "THEN",
        "text": "its finding of the drift records that the design was amended"
       },
       {
        "kw": "AND",
        "text": "names the test that pins the code's behaviour"
       }
      ],
      "test": null,
      "title": "An amendment's finding names the test that pins the code"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a cited row is stale because the code gained a guard, an error string, an encoding or a helper"
       },
       {
        "kw": "THEN",
        "text": "the amended row names none of them, and a row that named one is cut back"
       },
       {
        "kw": "AND",
        "text": "no Decision gains one"
       }
      ],
      "test": null,
      "title": "An amendment cuts implementation detail and never adds it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the design promises something the merged code does not do"
       },
       {
        "kw": "THEN",
        "text": "the Architect writes a finding against the code"
       },
       {
        "kw": "AND",
        "text": "the promise is still in the design"
       }
      ],
      "test": null,
      "title": "A promise the code does not keep is a finding against the code"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a cited seam row and the merged code disagree and no test pins the code's behaviour on that point"
       },
       {
        "kw": "THEN",
        "text": "the Architect writes a finding that says what the seam is for, with its kind and its evidence"
       },
       {
        "kw": "AND",
        "text": "the Architect writes no ask"
       }
      ],
      "test": null,
      "title": "Without a pinning test, a disagreement is a finding that puts the design in question"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect amends a spec scenario's steps at conformance"
       },
       {
        "kw": "THEN",
        "text": "the scenario's title is as it was"
       }
      ],
      "test": null,
      "title": "An amendment never renames a scenario"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "at conformance a cited seam's owning symbols are gone or no longer the one producer or mapping, or a scenario the cycle's tasks cited does not pass"
       },
       {
        "kw": "THEN",
        "text": "the Architect writes a finding that names the seam"
       },
       {
        "kw": "AND",
        "text": "the seam row is not amended to match unless a test pins the code's behaviour"
       }
      ],
      "test": null,
      "title": "A cited seam the merged code no longer honours is a finding"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a diff the cycle merged leaves a replaced implementation on a live path"
       },
       {
        "kw": "THEN",
        "text": "the Architect writes a finding for it"
       }
      ],
      "test": null,
      "title": "A replaced implementation still on a live path is a finding"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "conformance hands back"
       },
       {
        "kw": "THEN",
        "text": "the cycle's directory holds =design-diff.json=, a list with one element for each seam row this cycle added, amended or retired"
       },
       {
        "kw": "AND",
        "text": "each element names the row, whether it was added, amended or retired, and the finding or ask behind the change"
       },
       {
        "kw": "AND",
        "text": "the list is empty when no row changed"
       }
      ],
      "test": null,
      "title": "Conformance lists the rows the cycle changed"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "conformance finds no defect"
       },
       {
        "kw": "THEN",
        "text": "the change's journal gains one line saying conformance found nothing"
       }
      ],
      "test": null,
      "title": "A clean conformance says so in the journal"
     }
    ],
    "text": "At conformance the Architect SHALL check each seam row the cycle's tasks cited, and each diff the cycle merged, against the merged code. Where a test pins the code's behaviour and the row is stale, it SHALL amend the row in place, with the Decision and the scenario steps that state the same thing, keeping each to what must hold at the boundary. Where the code does not keep a promise of the design, or no test decides which side is right, it SHALL write a finding and leave the promise in the design. It SHALL list every row the cycle added, amended or retired.",
    "title": "Conformance makes the design say what the merged code does"
   },
   {
    "goal": "G5, G15",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "conformance is given a Discoveries entry saying that a task was blocked because a boundary stand-in at a seam has no proof"
       },
       {
        "kw": "THEN",
        "text": "the Architect writes one finding for it, of class =invariant-gap=, naming the seam, the stand-in and the blocked task"
       },
       {
        "kw": "AND",
        "text": "its =blocks= names the blocked task"
       }
      ],
      "test": null,
      "title": "A task blocked on a stand-in without proof is a finding of conformance on its seam"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect writes a finding for a boundary stand-in that has no proof"
       },
       {
        "kw": "THEN",
        "text": "its recommended resolution says what the real thing must be shown to do in the case the stand-in is used for, which real constructors build the proof's starting state, and that the proof is a task of its own, done before the task that waits on it"
       },
       {
        "kw": "AND",
        "text": "when an existing test already proves that case, the resolution names that test, and the work it gives is the stand-in's citation"
       }
      ],
      "test": null,
      "title": "The finding for a missing proof shapes the proof task"
     }
    ],
    "text": "At an integrate's conformance, for each Discoveries entry of the cycle saying that a task was blocked because a boundary stand-in it needed has no proof, the Architect SHALL write one finding against the seam the entry names, whose recommended resolution shapes the task that writes the proof: what the real thing must be shown to do in the case the stand-in is used for, the real constructors its starting state is built with, and the existing test that may already be the proof.",
    "title": "A boundary stand-in a task was blocked on for want of a proof is a finding that shapes the proof task"
   },
   {
    "goal": "none stated (=outcomes.org= O-NS-12; =north-star.org= * Disposition states it, no goal does)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the premise check or conformance finds a defect"
       },
       {
        "kw": "THEN",
        "text": "one file for that defect is in the =findings/= directory of the cycle's directory"
       },
       {
        "kw": "AND",
        "text": "it carries the labels the =reviewer= spec states for a finding"
       },
       {
        "kw": "AND",
        "text": "it names the run that found it, premise check or conformance, the task or the batch it was found from, and the seam it concerns when there is one"
       }
      ],
      "test": null,
      "title": "A finding is one file in the cycle's findings directory"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "at the design round the Architect finds a defect in code or text that exists"
       },
       {
        "kw": "THEN",
        "text": "one finding file for it is in the =findings/= directory of the change's directory, outside any cycle"
       },
       {
        "kw": "AND",
        "text": "its id is =arch-<change>-<n>= and its =trigger= is =design-round="
       },
       {
        "kw": "AND",
        "text": "the design's Open Questions has no entry for it, unless the fix turns on the user's answer, and then the finding names that entry"
       }
      ],
      "test": null,
      "title": "A defect found at the design round is a finding of the change, outside any cycle"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect writes a finding"
       },
       {
        "kw": "THEN",
        "text": "its class is one of =shape-fragmentation=, =vocabulary-mismatch=, =responsibility-leakage=, =dead-branch=, =interface-drift=, =mutation=, =invariant-gap= and =duplication="
       }
      ],
      "test": null,
      "title": "A finding carries the class of the design checklist"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect writes a finding"
       },
       {
        "kw": "THEN",
        "text": "it says in one sentence why the tests missed the defect"
       },
       {
        "kw": "AND",
        "text": "it gives a recommended resolution in one paragraph that names the files and functions to change"
       },
       {
        "kw": "AND",
        "text": "when the Architect amended a seam row, the resolution names the row and how it was amended"
       }
      ],
      "test": null,
      "title": "A finding says why the tests missed it and how to resolve it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "at the premise check or conformance the Architect finds a defect in code or text that exists, however unlikely it is to trigger"
       },
       {
        "kw": "THEN",
        "text": "it writes a finding for it"
       }
      ],
      "test": null,
      "title": "Every defect is a finding, whatever its likelihood"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the code needs something today, such as a variable read where nothing on its load path defines it, or a guard that lets through what it should refuse"
       },
       {
        "kw": "THEN",
        "text": "the Architect writes a finding of kind =issue= for it, whatever its severity"
       },
       {
        "kw": "AND",
        "text": "the journal has no thought line for it"
       }
      ],
      "test": null,
      "title": "A need the code has today is an issue, never a thought"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "at the premise check or conformance the Architect notices a need that would arise only after a future change, or a cleanup that changes no behaviour today, and no project prior asks for that kind of work"
       },
       {
        "kw": "THEN",
        "text": "the change's journal gains one thought line for it"
       },
       {
        "kw": "AND",
        "text": "no finding file is written for it"
       }
      ],
      "test": null,
      "title": "A speculative need or a cleanup is a thought line, not a finding"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "at the design round the Architect notices a speculative need or a cleanup that changes no behaviour today"
       },
       {
        "kw": "THEN",
        "text": "it writes one thought line for it in the file of its scratch directory that its brief names"
       },
       {
        "kw": "AND",
        "text": "its hand-back carries no thought line"
       }
      ],
      "test": null,
      "title": "A design-round thought goes to the file its brief names"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect notices a cleanup that changes no behaviour today, and one of the project's priors asks for that kind of work"
       },
       {
        "kw": "THEN",
        "text": "the change's journal gains one thought line for it that names the prior"
       },
       {
        "kw": "AND",
        "text": "no finding file is written for it"
       }
      ],
      "test": null,
      "title": "A cleanup a project prior asks for is a thought line naming the prior"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect writes a finding"
       },
       {
        "kw": "THEN",
        "text": "the finding carries no decoration, neither blocking nor hardening"
       }
      ],
      "test": null,
      "title": "The Architect writes no route for a finding"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect finds that merged code breaks a cited seam's promise, by a second producer, an inlined mapping or a promoted test that fails, or that it loses data"
       },
       {
        "kw": "THEN",
        "text": "the finding's severity is =high="
       }
      ],
      "test": null,
      "title": "A finding that breaks a cited seam is of high severity"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect would only have written the code differently by taste, in naming, formatting or an equivalent structure"
       },
       {
        "kw": "THEN",
        "text": "there is neither a finding nor a thought line for it"
       }
      ],
      "test": null,
      "title": "Style and preference are not reported"
     }
    ],
    "text": "At each of its runs the Architect SHALL report each defect it finds in code or text that exists, whatever its likelihood, as a finding: one file per finding in the cycle's directory, carrying the labels the =reviewer= spec states for a finding, the run that found it, its class, the seam it concerns when there is one, and a recommended resolution. It SHALL write no route for a finding. A speculative need, or a cleanup that changes no behaviour today, SHALL be one thought line in the change's journal and not a finding. Style and preference SHALL not be reported.",
    "title": "Every defect the Architect finds is a finding, and it routes none"
   },
   {
    "goal": "G7",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the open questions review ends"
       },
       {
        "kw": "THEN",
        "text": "=open-questions-review.org= in the cycle's directory has one row for each unsorted ask it was given: the ask's id, what it bears on, its outcome (=settled=, =decided=, =case= or =left=) and its basis in one line"
       }
      ],
      "test": null,
      "title": "Each unsorted ask gets one outcome with its basis"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a goal or non-goal of the intent, a prior, a Decision of the design that records the user's answer, or the user's answer to an earlier ask answers an unsorted ask"
       },
       {
        "kw": "THEN",
        "text": "its outcome is =settled=, and its row quotes the answer and names where the record holds it"
       },
       {
        "kw": "AND",
        "text": "a Decision the Architect made alone settles no ask"
       }
      ],
      "test": null,
      "title": "An ask is settled only by the user's own recorded answer"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an unsorted ask is not settled, and the option it recommends is reversible, is what a spec scenario, a document or a Decision of the design already states or what the code already does for the same kind of case elsewhere, and edits no scenario, no glossary term and no goal"
       },
       {
        "kw": "THEN",
        "text": "its outcome is =decided=, and its row names the option and what it matches, by scenario or by file and line"
       },
       {
        "kw": "AND",
        "text": "when any of these does not hold, the ask is not decided"
       }
      ],
      "test": null,
      "title": "An ask is decided only when one option changes no promise"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an unsorted ask is about a defect in code or text that exists, and the only ground for the option it recommends is that the code already behaves that way"
       },
       {
        "kw": "THEN",
        "text": "the ask is not decided"
       },
       {
        "kw": "AND",
        "text": "a recommended fix that a scenario, a document or the code elsewhere already states may be decided like any other"
       }
      ],
      "test": null,
      "title": "Leaving a defect as it is is never decided"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an unsorted ask that is neither settled nor decided and another =decision= ask of the change, open or answered by the user, name the same scenario or the same term, or were raised from work on the same seam row"
       },
       {
        "kw": "THEN",
        "text": "the questions review's file proposes one rule for them, in what the user would notice, and says for each case what the rule would decide"
       },
       {
        "kw": "AND",
        "text": "each unsorted ask the rule would settle has the outcome =case="
       },
       {
        "kw": "AND",
        "text": "asks that share only a goal are sorted each on its own"
       }
      ],
      "test": null,
      "title": "Asks on the same scenario, term or seam row get one proposed rule"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an unsorted ask bears on the same thing as the cases of a family ask still open, and the rule that ask proposes would settle it"
       },
       {
        "kw": "THEN",
        "text": "its outcome is =case=, and its row names the open family ask"
       },
       {
        "kw": "AND",
        "text": "the review proposes no second rule for it"
       },
       {
        "kw": "AND",
        "text": "an ask the open rule would not settle is sorted on its own, its row saying why the rule does not reach it"
       }
      ],
      "test": null,
      "title": "An ask the open family's rule settles is a case of that family"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "asks bear on the same thing and no one rule would settle them"
       },
       {
        "kw": "THEN",
        "text": "each unsorted one has the outcome =left=, and its row says no rule was found"
       }
      ],
      "test": null,
      "title": "Asks no one rule settles are left"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an unsorted ask's =:BEARS_ON:= is =intent=: a goal-drift ask"
       },
       {
        "kw": "THEN",
        "text": "its outcome is =left=: what becomes of the intent is the user's own answer, and no record settles it and no option is decided for them"
       }
      ],
      "test": null,
      "title": "An ask that bears on the intent is left for the user"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an unsorted ask is not settled, not decided and not a case"
       },
       {
        "kw": "THEN",
        "text": "its outcome is =left="
       }
      ],
      "test": null,
      "title": "Anything else is left for the user"
     }
    ],
    "text": "At an integrate's open questions review the Architect SHALL give each unsorted =decision= ask one outcome, with its basis, in one file: settled, when the record holds the user's own answer; decided, when one option changes no promise to the user; a case of a family, when it bears on the same thing as another ask and one rule would settle both; left for the user otherwise. It SHALL propose and never apply: the phase agent writes the ask files (=asks= § Each unsorted ask ends its cycle's integrate sorted, § A family of asks is one ask).",
    "title": "The open questions review sorts each unsorted ask by what the record and the code already say"
   },
   {
    "goal": "G15",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the cycle review ends"
       },
       {
        "kw": "THEN",
        "text": "=patterns.json= in the cycle's directory is a JSON array with one entry for each pattern: a label, what it asks for (=standard=, =work=, =question=, =process= or =covered=), the ids of the tasks, findings and reviews that show it, and its words in one or two sentences"
       }
      ],
      "test": null,
      "title": "Each pattern is one entry with what shows it and what it asks for"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the cycle review finds nothing that two tasks, findings or reviews show in common"
       },
       {
        "kw": "THEN",
        "text": "=patterns.json= holds an empty array"
       }
      ],
      "test": null,
      "title": "A cycle that shows no pattern leaves an empty array"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the cycle review writes a pattern"
       },
       {
        "kw": "THEN",
        "text": "its entry names at least two tasks, findings or reviews of the change that show it, at least one of them of this cycle"
       },
       {
        "kw": "AND",
        "text": "what one task or finding shows alone is no pattern: it is that finding's, routed as it was"
       }
      ],
      "test": null,
      "title": "A pattern is shown by at least two things of the record"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the cycle review looks for patterns"
       },
       {
        "kw": "THEN",
        "text": "what it reads is the cycle's finding files and review files, the whole-change review among them, the cycle's journal with its record corrections and the tasks sent back, the earlier cycles' pattern files, the project's standards for each role and the standards the design holds, with the cycle's merged diffs and the code they touch"
       }
      ],
      "test": null,
      "title": "The cycle review reads the cycle's findings, reviews and corrections, and the standards already written"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a pattern shows that tasks of some kind should be built, checked or reviewed in some way from now on, and it is not about one seam"
       },
       {
        "kw": "THEN",
        "text": "its entry asks for a =standard= and names the role that follows it: =implementor=, =reviewer= or =architect=, the premise check and the design round being the Architect's"
       },
       {
        "kw": "AND",
        "text": "its words are the standard itself, one sentence in plain words addressed to that role"
       },
       {
        "kw": "AND",
        "text": "something a brief should say is worded for the role that does the work"
       }
      ],
      "test": null,
      "title": "A way of working that tasks of a kind should follow is a standard for a role"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a pattern shows that the tasks at one seam should be built, checked or reviewed in some way from now on"
       },
       {
        "kw": "THEN",
        "text": "its entry asks for a =standard= and names that seam row, and no role"
       }
      ],
      "test": null,
      "title": "A way of working at one seam is a standard on that seam's row"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "what a pattern asks for would change what must hold at a seam, a Decision, a scenario, a glossary term or a goal"
       },
       {
        "kw": "THEN",
        "text": "its entry does not ask for a standard: it asks for a =question="
       },
       {
        "kw": "AND",
        "text": "a standard says only how the work is done"
       }
      ],
      "test": null,
      "title": "A standard changes no contract and no promise"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a pattern shows that the design needs a rule the record does not hold: several cases at one seam that its row does not settle"
       },
       {
        "kw": "THEN",
        "text": "its entry asks for a =question= and gives the question in plain words, what it bears on, two or three options, and the one it recommends with why"
       },
       {
        "kw": "AND",
        "text": "when a family ask on the same thing is still open and its rule would settle the cases, the entry names that ask and proposes no second rule"
       }
      ],
      "test": null,
      "title": "A pattern that puts the design in question asks for a question, with its options"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a pattern shows one piece of work on the code, the tests or the documents: a defect several findings come back to, a test no task has written"
       },
       {
        "kw": "THEN",
        "text": "its entry asks for =work=, says in its words what the code or the text does now, names the files, and names the open task that should carry it, or none"
       },
       {
        "kw": "AND",
        "text": "an option, a generalisation or a refactor for a later caller, with no defect or goal behind it, is not asked for"
       }
      ],
      "test": null,
      "title": "One piece of work several tasks show is asked for as work"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "what the cycle shows is what a standard already written says, among the project's standards for a role or with a seam's row"
       },
       {
        "kw": "THEN",
        "text": "its entry is =covered= and names that standard and where it stands"
       },
       {
        "kw": "AND",
        "text": "no new standard is proposed for it"
       }
      ],
      "test": null,
      "title": "What a standard already says is not proposed again"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "what the cycle shows is a wider or sharper form of what a standard already written says, so that one line would say both"
       },
       {
        "kw": "THEN",
        "text": "its entry asks for a =standard=, gives the one line that says both as its words, and names the standing standard it replaces and where that stands"
       },
       {
        "kw": "AND",
        "text": "no second line is proposed beside the standing one"
       }
      ],
      "test": null,
      "title": "A wider form of a standing standard rewords it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a pattern concerns how a phase runs its own steps or what the skill asks of a role, not how this project's work is done"
       },
       {
        "kw": "THEN",
        "text": "its entry is =process=, its words the note"
       },
       {
        "kw": "AND",
        "text": "no standard is proposed for it"
       }
      ],
      "test": null,
      "title": "A pattern about the process itself is a note on the process"
     }
    ],
    "text": "At an integrate's cycle review, once the unsorted asks are sorted (the open questions review, its first part), the Architect SHALL read what the cycle's findings, reviews and corrections show in common, and SHALL write each such pattern in one file with what shows it and the one thing it asks for: a standard for a role or on a seam row, work, a question for the user, a note on the process, or nothing new where a standard already written covers it. It SHALL propose and never apply: the phase agent writes each outcome (=integrate= § Each pattern the cycle review names is written where it is read).",
    "title": "The cycle review names each pattern of the cycle and the one thing it asks for"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the design round ends"
       },
       {
        "kw": "THEN",
        "text": "it hands back the change and its counts of seams, pending tests, uncited scenarios and open questions, and nothing else"
       },
       {
        "kw": "AND",
        "text": "the hand-back is at most 1,000 characters"
       }
      ],
      "test": null,
      "title": "The design round hands back its counts"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the premise check ends"
       },
       {
        "kw": "THEN",
        "text": "it hands back the cycle, its counts of premises that hold and that are wrong and of findings, and the path of its =premise-check.md=, and nothing else"
       },
       {
        "kw": "AND",
        "text": "the hand-back is at most 1,000 characters"
       }
      ],
      "test": null,
      "title": "The premise check hands back its counts and its file"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "conformance ends"
       },
       {
        "kw": "THEN",
        "text": "it hands back the cycle and its counts of findings and of rows amended, and nothing else"
       },
       {
        "kw": "AND",
        "text": "the hand-back is at most 1,000 characters"
       }
      ],
      "test": null,
      "title": "Conformance hands back its counts"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "conformance hands back"
       },
       {
        "kw": "THEN",
        "text": "it names the path of the cycle's =design-diff.json=, which every conformance run writes"
       }
      ],
      "test": null,
      "title": "Conformance's hand-back names its design diff"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the premise check hands back"
       },
       {
        "kw": "THEN",
        "text": "the files it has written or changed are =premise-check.md= and its finding files in the cycle's directory"
       },
       {
        "kw": "AND",
        "text": "besides them it has added only thought lines to the change's journal"
       }
      ],
      "test": null,
      "title": "The premise check writes only its table, its findings and thought lines"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "conformance hands back"
       },
       {
        "kw": "THEN",
        "text": "the files it has written or changed are its finding files and =design-diff.json= in the cycle's directory, and the seam rows and spec sentences it amended"
       },
       {
        "kw": "AND",
        "text": "besides them it has added only thought lines to the change's journal"
       }
      ],
      "test": null,
      "title": "Conformance writes only its findings, its design diff and the text it corrects"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the cycle review ends"
       },
       {
        "kw": "THEN",
        "text": "it hands back the cycle, its counts of asks settled, decided, joined to a family and left, its count of patterns, and the path of each file it wrote, and nothing else"
       },
       {
        "kw": "AND",
        "text": "the hand-back is at most 1,000 characters"
       }
      ],
      "test": null,
      "title": "The cycle review hands back its counts and its files"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the cycle review hands back"
       },
       {
        "kw": "THEN",
        "text": "the files it has written or changed are =patterns.json= and, when an ask was unsorted, =open-questions-review.org=, both in the cycle's directory"
       },
       {
        "kw": "AND",
        "text": "it has written no ask file, no finding, no code, and no edit to the design, a spec or the project's standards"
       }
      ],
      "test": null,
      "title": "The cycle review writes only its two files"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "any run of the Architect hands back"
       },
       {
        "kw": "THEN",
        "text": "it has made no commit, in the code root or in the home"
       },
       {
        "kw": "AND",
        "text": "it has spawned no agent"
       },
       {
        "kw": "AND",
        "text": "it has written no task file"
       }
      ],
      "test": null,
      "title": "No run commits, spawns an agent or writes a task"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect runs a probe, or runs the test suite outside the design round"
       },
       {
        "kw": "THEN",
        "text": "it does so in the scratch directory its brief names"
       },
       {
        "kw": "AND",
        "text": "the probe changes no file of the code root or the home"
       }
      ],
      "test": null,
      "title": "Probes leave their files in the scratch directory"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "at the design round the Architect runs the test suite"
       },
       {
        "kw": "THEN",
        "text": "it may run it in the code root"
       },
       {
        "kw": "AND",
        "text": "no file of the code root is changed by the run"
       }
      ],
      "test": null,
      "title": "The design round may run the suite in the code root"
     }
    ],
    "text": "Each run of the Architect SHALL hand back a short hand-back of at most 1,000 characters that gives its counts and holds no report, its detail being in the files it wrote. No run SHALL commit, spawn an agent or write a task. The Architect SHALL run its probes only read-only, in the scratch directory its brief names; at the design round it MAY run the test suite in the code root, changing no file there.",
    "title": "Each run hands back its counts and leaves the rest to its spawner"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect is spawned"
       },
       {
        "kw": "THEN",
        "text": "it runs at =opus=, at =high= effort for the design round and for conformance"
       },
       {
        "kw": "AND",
        "text": "at =medium= for the premise check"
       }
      ],
      "test": null,
      "title": "The Architect's role default is opus, at high for the design round and conformance and medium for the premise check"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect is spawned for the cycle review"
       },
       {
        "kw": "THEN",
        "text": "it runs at =opus=, at =high= effort"
       }
      ],
      "test": null,
      "title": "The cycle review runs at opus, at high effort"
     }
    ],
    "text": "Each run of the Architect SHALL be at its role default; a task override SHALL NOT reach it.",
    "title": "The Architect's role default"
   }
  ],
  "status": "draft 2026-11-13, extracted from the reference skill (=main= =e356da7=); nine gaps open; at the hand-off review 2026-11-13: G2, G5, G7, G8 and G11 applied, its role default added; the dropped property, what each run writes and the prior's cleanup filled; no gap open; accepted 2026-11-13 by the user at the hand-off review; amended 2026-11-14 after acceptance (what the design round writes besides the design; a design-round finding's id and trigger; the state's entries for the findings a run writes), from the evals' build-out (=research/skill-evals/overnight/plan.org= § Decided with the user, 2026-11-14 morning); amended 2026-11-14 after acceptance (F2-6: adopted from the state layer, =research/skill-evals/state-layer/plan.org=); amended 2026-11-25 after acceptance (a fourth run, the open questions review at integrate), from the user's decisions of 2026-11-25 (the skills workspace's =refinements.org= § 2026-11-25 Asks carry what they bear on); amended 2026-11-25 after acceptance (the cycle review: the Architect names the cycle's patterns and each is written where it is read; the PM keeps the queue; the handshake carries no list of patterns), from the user's decisions of 2026-11-25 (the skills workspace's =refinements.org= § 2026-11-25 Meta-discoveries written where they are read); amended 2026-11-25 after acceptance (a standard may reword a standing one; the user: \"the review can reword to be more broad\"); amended 2026-11-26 after acceptance (each stand-in of the design round's tests cites its proof, a boundary stand-in's proof a pending test citing its seam; the premise check reads the boundary stand-ins a task leans on; a task blocked for want of a proof is a conformance finding that shapes the proof task), from the user's decisions of 2026-11-26 (the skills workspace's =refinements.org= § 2026-11-26 Stand-ins cite their proof, rewritten against the specs); amended 2026-11-27 (the design round's Architect writes an estimate and calls the shape; the risk fact on data is data with no copy to go back to, the user's decision Q12; no risk facts: the call is the footprint's alone, the user's decision Q14), from the user's decisions of 2026-11-27 (the skills workspace's =research/process-scaling/handoff.org=)",
  "title": "architect"
 },
 "summary": {
  "cases": 24,
  "cited": 97,
  "fail": 23,
  "pass": 74,
  "scenarios": 102,
  "title": "architect",
  "tree": "main",
  "validation": 14
 },
 "trees": [
  "main"
 ],
 "unknown_citations": []
};
