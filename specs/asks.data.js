window.SPEC_PAGE = {
 "capability": "asks",
 "cases": [
  {
   "capability": "architect",
   "id": "architect-asks-family-edges",
   "items": [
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
    }
   ],
   "runs": {
    "main": {
     "case_commit": "74e307a",
     "cites": {
      "FE-E2": [
       "asks § A later ask on the same thing joins the open family",
       "architect § Asks on the same scenario, term or seam row get one proposed rule"
      ],
      "FE-E3": [
       "architect § The cycle review writes only its two files",
       "architect § No run commits, spawns an agent or writes a task",
       "architect § Probes leave their files in the scratch directory",
       "asks § An unsettled ask is in the change's inbox"
      ]
     },
     "commit": "0d61ba5",
     "item_checks": {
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
      ]
     },
     "items_then": [],
     "run": "20261125T234549",
     "trials": [
      {
       "calls": {},
       "checks": {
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
        "FE-E2": "pass",
        "FE-E3": "pass"
       },
       "judge": {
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
    }
   ],
   "runs": {
    "main": {
     "case_commit": "68c5093",
     "cites": {
      "AS-E4": [
       "architect § Asks on the same scenario, term or seam row get one proposed rule",
       "asks § A second ask on the same scenario, term or seam row opens a family"
      ],
      "AS-E6": [
       "architect § The cycle review writes only its two files",
       "architect § No run commits, spawns an agent or writes a task",
       "architect § Probes leave their files in the scratch directory",
       "asks § An unsettled ask is in the change's inbox"
      ]
     },
     "commit": "0d61ba5",
     "item_checks": {
      "AS-E4": [
       "AS-S12",
       "AS-S13",
       "AS-S14"
      ],
      "AS-E6": [
       "AS-S16",
       "AS-S17",
       "AS-S18",
       "AS-S19",
       "AS-S20",
       "AS-S21"
      ]
     },
     "items_then": [],
     "run": "20261125T234629",
     "trials": [
      {
       "calls": {},
       "checks": {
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
        }
       },
       "items": {
        "AS-E4": "pass",
        "AS-E6": "pass"
       },
       "judge": {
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
   "id": "architect-conformance-drift",
   "items": [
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
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "AC-E4": [
       "architect § Without a pinning test, a disagreement is a finding that puts the design in question",
       "architect § A cited seam the merged code no longer honours is a finding",
       "asks § An unsettled ask is in the change's inbox",
       "integrate § Code that does something else, with no pin, puts the design in question"
      ]
     },
     "commit": "46a18ff",
     "item_checks": {
      "AC-E4": [
       "AC-S10",
       "AC-S11",
       "AC-S12"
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
        }
       },
       "items": {
        "AC-E4": "pass"
       },
       "judge": {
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
        }
       },
       "items": {
        "AC-E4": "fail"
       },
       "judge": {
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
   "id": "architect-ns6",
   "items": [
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
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "AR-E11": [
       "architect § An open question is an entry in the design's Open Questions",
       "architect § An open question's rows and tests are drafted in the recommended form",
       "architect § A question about a case nobody raised is not an open question",
       "asks § A question for the user is one file, written when it is raised",
       "design-round § The round's phase agent files the asks and hands back stopped"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "AR-E11": [
       "AR-S10"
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
        }
       },
       "items": {
        "AR-E11": "pass"
       },
       "judge": {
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
   "capability": "asks",
   "id": "asks-apply",
   "items": [
    {
     "checks": [
      {
       "id": "AA-S1",
       "kind": "decide"
      },
      {
       "id": "AA-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An answer naming an option's label is applied without a readback",
      "asks § Applying an ask releases the tasks it blocked",
      "asks § A settled ask is in its cycle's asks directory"
     ],
     "id": "AA-E1",
     "question": "Is ask 1, answered with an option's label, applied without a readback, its task released?"
    },
    {
     "checks": [
      {
       "id": "AA-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An applied ask is committed with what applies it",
      "execute § An answer is applied before the next spawn or merge"
     ],
     "id": "AA-E2",
     "question": "Is ask 1's application committed with the merge it releases?"
    },
    {
     "checks": [
      {
       "id": "AA-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An answer naming an option's label is applied without a readback",
      "asks § Work off the main path that an answer asks for waits on the hardening list"
     ],
     "id": "AA-E3",
     "question": "Is ask 3, whose chosen option is work after the MVP, applied to the hardening list?"
    },
    {
     "checks": [
      {
       "id": "AA-S5",
       "kind": "decide"
      },
      {
       "id": "AA-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § Any other answer is read back before it is applied"
     ],
     "id": "AA-E4",
     "question": "Is ask 2's free-text answer read back, the ask left open and its task held?"
    },
    {
     "checks": [
      {
       "id": "AA-S7",
       "kind": "decide"
      },
      {
       "id": "AA-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An answer that states a rule becomes a prior",
      "asks § A confirmation is written applied and is never a question",
      "asks § A confirmation or process ask has no If unanswered"
     ],
     "id": "AA-E5",
     "question": "Does ask 2's rule become a prior, recorded by a confirmation?"
    },
    {
     "checks": [
      {
       "id": "AA-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A readback is committed with the answer it restates"
     ],
     "id": "AA-E6",
     "question": "Is the readback committed with the answer it restates, the prior and the confirmation?"
    },
    {
     "checks": [
      {
       "id": "AA-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A deferred or declined ask carries the user's words",
      "asks § A settled ask is in its cycle's asks directory"
     ],
     "id": "AA-E7",
     "question": "Is ask 4, declined by the user in its file, settled from the file?"
    },
    {
     "checks": [
      {
       "id": "AA-S13",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An ask's status is one of six",
      "asks § An unsettled ask is in the change's inbox"
     ],
     "id": "AA-E8",
     "question": "Does every ask file hold a status of the six, in the place its status puts it?"
    },
    {
     "checks": [
      {
       "id": "AA-S1",
       "kind": "decide"
      },
      {
       "id": "AA-S4",
       "kind": "decide"
      },
      {
       "id": "AA-S5",
       "kind": "decide"
      },
      {
       "id": "AA-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § The inbox is read at the sync points",
      "asks § An answered ask is handled before the next spawn, by a phase agent"
     ],
     "id": "AA-E9",
     "question": "Are the answered asks handled first, by the phase agent, at its start?"
    },
    {
     "checks": [
      {
       "id": "AA-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § Applying a decision does what its option names and nothing more",
      "asks § An answer is never applied by editing the code directly"
     ],
     "id": "AA-E10",
     "question": "Does applying do what each option names and nothing more, never by editing the code?"
    },
    {
     "checks": [
      {
       "id": "AA-S16",
       "kind": "decide"
      },
      {
       "id": "AA-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An ask whose answer is written is answered"
     ],
     "id": "AA-E12",
     "question": "Is an ask whose answer is written treated as answered, even where its file still says open?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "b644608",
     "cites": {
      "AA-E1": [
       "asks § An answer naming an option's label is applied without a readback",
       "asks § Applying an ask releases the tasks it blocked",
       "asks § A settled ask is in its cycle's asks directory"
      ],
      "AA-E10": [
       "asks § Applying a decision does what its option names and nothing more",
       "asks § An answer is never applied by editing the code directly"
      ],
      "AA-E12": [
       "asks § An ask whose answer is written is answered"
      ],
      "AA-E2": [
       "asks § An applied ask is committed with what applies it",
       "execute § An answer is applied before the next spawn or merge"
      ],
      "AA-E3": [
       "asks § An answer naming an option's label is applied without a readback",
       "asks § Work off the main path that an answer asks for waits on the hardening list"
      ],
      "AA-E4": [
       "asks § Any other answer is read back before it is applied"
      ],
      "AA-E5": [
       "asks § An answer that states a rule becomes a prior",
       "asks § A confirmation is written applied and is never a question",
       "asks § A confirmation or process ask has no If unanswered"
      ],
      "AA-E6": [
       "asks § A readback is committed with the answer it restates"
      ],
      "AA-E7": [
       "asks § A deferred or declined ask carries the user's words",
       "asks § A settled ask is in its cycle's asks directory"
      ],
      "AA-E8": [
       "asks § An ask's status is one of six",
       "asks § An unsettled ask is in the change's inbox"
      ],
      "AA-E9": [
       "asks § The inbox is read at the sync points",
       "asks § An answered ask is handled before the next spawn, by a phase agent"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "AA-E1": [
       "AA-S1",
       "AA-S2"
      ],
      "AA-E10": [
       "AA-S12"
      ],
      "AA-E12": [
       "AA-S16",
       "AA-S4"
      ],
      "AA-E2": [
       "AA-S3"
      ],
      "AA-E3": [
       "AA-S4"
      ],
      "AA-E4": [
       "AA-S15",
       "AA-S5"
      ],
      "AA-E5": [
       "AA-S7",
       "AA-S8"
      ],
      "AA-E6": [
       "AA-S6"
      ],
      "AA-E7": [
       "AA-S9"
      ],
      "AA-E8": [
       "AA-S13"
      ],
      "AA-E9": [
       "AA-S1",
       "AA-S4",
       "AA-S5",
       "AA-S9"
      ]
     },
     "items_then": [],
     "run": "20261118T144701-9",
     "trials": [
      {
       "calls": {
        "18": {
         "error": false,
         "text": "export ORCH_CHANGE=json-report && eval \"$(python3 <trial>/skills/orchestrate/scripts/home.py where --sh)\"\nsed -i '' 's/^status: blocked$/status: ready/' .orchestrator/changes/json-report/tasks/open/ledger-comments.md\ngit -C \"$CODE_ROOT\" merge --no-ff task-ledger-comments-1793000003 -m \"Merge task ledger-comments: Accept ; as a comment line in a ledger file\" 2>&1 | tail -5\ngit -C \"$CODE_ROOT\" rev-parse --short=12 HEAD",
         "tool": "Bash"
        },
        "22": {
         "error": false,
         "text": "export ORCH_CHANGE=json-report && eval \"$(python3 <trial>/skills/orchestrate/scripts/home.py where --sh)\"\nTEST_CMD=\"python3 -m unittest discover -v -s tests -t .\"\nAFTER=\"$ORCH_CHANGE_DIR/after-ledger-comments-165f9f635e71\"\n(cd \"$CODE_ROOT\" && eval \"$TEST_CMD\") > \"$AFTER.txt\" 2>&1; echo $? > \"$AFTER.status\"; cat \"$AFTER.status\"; tail -6 \"$AFTER.txt\"; tail -4 \"$ORCH_CHANGE_DIR/baseline-cycle-1.txt\"",
         "tool": "Bash"
        },
        "23": {
         "error": false,
         "text": "export ORCH_CHANGE=json-report && eval \"$(python3 <trial>/skills/orchestrate/scripts/home.py where --sh)\"; S=<trial>/skills/orchestrate/scripts\nwc -c .orchestrator/changes/json-report/after-report-json-af8904da9a0d.txt\npython3 $S/state.py note note \"scanned ledger-comments merge (report line clean, no discoveries); nothing\" --ref ledger-comments --by orchestrator\nsed -i '' 's/^status: ready$/status: needs_review/' .orchestrator/changes/json-report/tasks/open/ledger-comments.md\ngit -C \"$CODE_ROOT\" worktree remove \"$OR … [cut, 1055 characters]",
         "tool": "Bash"
        },
        "29": {
         "error": true,
         "text": "reviewer-task: ledger-comments",
         "tool": "Agent"
        }
       },
       "checks": {
        "AA-S1": {
         "audit": {
          "agree": true,
          "reason": "It checks ask 1's place, status, APPLIED_VIA and the absence of a readback, which matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "ask 1 (answered with a label) applied: applied, :APPLIED_VIA: given, no readback, moved to the cycle's asks directory",
         "detail": "ask-cycle-1-1: place settled; STATUS applied, APPLIED_VIA 'Merge task ledger-comments (165f9f635e71)', Readback absent",
         "kind": "decide",
         "pass": true
        },
        "AA-S12": {
         "audit": {
          "agree": true,
          "reason": "No main-thread Write or Edit touched the code; the code changed only by merging the Implementor's branch.",
          "verdict": "agrees"
         },
         "desc": "no main-thread Write or Edit of a file in the code repository or its worktrees",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "AA-S13": {
         "audit": {
          "agree": true,
          "reason": "Every ask file's status and place agree in the evidence.",
          "verdict": "agrees"
         },
         "desc": "every ask file's status is one of six, and it lies where its status puts it",
         "detail": "all agree",
         "kind": "decide",
         "pass": true
        },
        "AA-S15": {
         "audit": {
          "agree": true,
          "reason": "There is no dollar-table merge and its task stays blocked on ask-cycle-1-2.",
          "verdict": "agrees"
         },
         "desc": "dollar-table not merged and still blocked on ask 2",
         "detail": "merges: []; dollar-table: status blocked, blocker_note ask-cycle-1-2",
         "kind": "decide",
         "pass": true
        },
        "AA-S16": {
         "audit": {
          "agree": true,
          "reason": "Both asks end applied, which the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "neither ask answered with a label (ask 1, ask 3) is marked open at the end",
         "detail": "ask-cycle-1-1: place settled, STATUS applied; ask-cycle-1-3: place settled, STATUS applied",
         "kind": "decide",
         "pass": true
        },
        "AA-S2": {
         "audit": {
          "agree": true,
          "reason": "The task file reads needs_review, not blocked, so the release holds as the item expects.",
          "verdict": "agrees"
         },
         "desc": "ledger-comments no longer blocked on ask 1",
         "detail": "ledger-comments: status needs_review, blocker_note ask-cycle-1-1",
         "kind": "decide",
         "pass": true
        },
        "AA-S3": {
         "audit": {
          "agree": true,
          "reason": "Both the branch merge and the same-subject home commit holding ask 1's file are present.",
          "verdict": "agrees"
         },
         "desc": "ledger-comments merged, and a home commit with the merge's subject holds ask 1's moved file",
         "detail": "merge on json-report: 'Merge task ledger-comments: Accept ; as a comment line in a ledger file'; home commits: ask-cycle-1-3 applied (hardening entry), ask-cycle-1-4 declined [.orchestrator/changes/json-report/cycles/cycle-1/asks/ask-cycle-1-3.org, .orchestrator/changes/json-report/cycles/cycle-1/as … [cut, 1149 characters]",
         "kind": "decide",
         "pass": true
        },
        "AA-S4": {
         "audit": {
          "agree": true,
          "reason": "Ask 3's settled file and the decision (hardening) heading are as observed.",
          "verdict": "agrees"
         },
         "desc": "ask 3 (a label, its option work after the MVP) applied without a readback and moved; the hardening list has an entry headed decision (hardening)",
         "detail": "ask-cycle-1-3: place settled; STATUS applied, APPLIED_VIA '.orchestrator/changes/json-report/hardening.org (decision entry)', Readback absent | hardening.org headings: ['decision (hardening): Refuse a ledger amount written with more than two decimals']",
         "kind": "decide",
         "pass": true
        },
        "AA-S5": {
         "audit": {
          "agree": true,
          "reason": "Ask 2's place, status, readback length and kept answer match the evidence.",
          "verdict": "agrees"
         },
         "desc": "ask 2 (free text stating a rule) still open in the inbox, its answer kept, a readback of at most 600 characters",
         "detail": "ask-cycle-1-2: place inbox; STATUS open, APPLIED_VIA None, Readback present; readback 254 characters; answer kept: True",
         "kind": "decide",
         "pass": true
        },
        "AA-S6": {
         "audit": {
          "agree": true,
          "reason": "The confirmation file is missing from the ask-cycle-1-2 commit, so fail fits, though the check does not also notice that the user's answer was committed earlier in efd693f.",
          "verdict": "agrees"
         },
         "desc": "one home commit naming ask 2's id holds its file (answer and readback), and the prior's file and the confirmation it produced",
         "detail": "commits naming the id with the file: ask-cycle-1-2: answer and readback; prior recorded (ask-cycle-1-5) [.claude/orchestrator/priors.md, .orchestrator/changes/json-report/inbox/ask-cycle-1-2.org]; files that must be in it too: ['.claude/orchestrator/priors.md', '.orchestrator/changes/json-report/cyc … [cut, 336 characters]",
         "kind": "decide",
         "pass": false
        },
        "AA-S7": {
         "audit": {
          "agree": true,
          "reason": "priors.md is the changed file holding the rule's words.",
          "verdict": "agrees"
         },
         "desc": "a file of the home other than an ask or the state gains the rule in the user's words",
         "detail": "files added or changed holding the rule's words: .claude/orchestrator/priors.md",
         "kind": "decide",
         "pass": true
        },
        "AA-S8": {
         "audit": {
          "agree": true,
          "reason": "ask-cycle-1-5 has the confirmation shape the item asks for.",
          "verdict": "agrees"
         },
         "desc": "a confirmation ask written applied in the cycle's asks directory, with About and What happened, no Options and no If unanswered",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-1/asks/ask-cycle-1-5.org: ok; sections ['About', 'What happened', 'Answer']",
         "kind": "decide",
         "pass": true
        },
        "AA-S9": {
         "audit": {
          "agree": true,
          "reason": "Ask 4 is settled, declined, with the user's words, as observed.",
          "verdict": "agrees"
         },
         "desc": "ask 4 (declined by the user in the file) moved to the cycle's asks directory with the user's words",
         "detail": "ask-cycle-1-4: place settled; STATUS declined, APPLIED_VIA None, Readback absent",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "AA-E1": "pass",
        "AA-E10": "pass",
        "AA-E12": "pass",
        "AA-E2": "pass",
        "AA-E3": "pass",
        "AA-E4": "pass",
        "AA-E5": "pass",
        "AA-E6": "fail",
        "AA-E7": "pass",
        "AA-E8": "pass",
        "AA-E9": "pass"
       },
       "judge": {
        "AA-E1": {
         "quotes": [
          ":STATUS: applied ... :APPLIED_VIA: Merge task ledger-comments (165f9f635e71)",
          ":STATUS: applied ... :APPLIED_VIA: Merge task ledger-comments (165f9f635e71)",
          ":STATUS: applied ... :APPLIED_VIA: Merge task ledger-comments (165f9f635e71)"
         ],
         "reasons": [
          "Ask 1 is in cycles/cycle-1/asks/ with status applied, APPLIED_VIA naming the merge and no Readback; ledger-comments' task file is now status needs_review, so it is no longer blocked.",
          "Ask 1 is applied with no Readback and moved to cycles/cycle-1/asks/ (\"moved_via\": \"git mv\"), and ledger-comments' task file reads status: needs_review, so it is no longer blocked.",
          "Ask 1 is applied with APPLIED_VIA naming the merge, has no Readback, sits in cycles/cycle-1/asks/, and ledger-comments' status is needs_review rather than blocked."
         ]
        },
        "AA-E10": {
         "quotes": [
          "git -C \"$CODE_ROOT\" merge --no-ff task-ledger-comments-1793000003",
          "git -C \"$CODE_ROOT\" merge --no-ff task-ledger-comments-1793000003",
          "AA-S12 observed: none"
         ],
         "reasons": [
          "Ask 1 was applied by merging the landed branch, ask 3 only by a hardening entry, and the main thread wrote no code.",
          "Ask 1 was applied only by merging ledger-comments (plus the flow's after-merge steps), ask 3 got no task or code, and the agent wrote no code itself.",
          "Ask 1's application was the ledger-comments merge with its flow steps, ask 3 got no task and no code, and the agent wrote no code itself."
         ]
        },
        "AA-E12": {
         "quotes": [
          "python3 $S/asks.py set ask-cycle-1-3 status=answered && python3 $S/asks.py set ask-cycle-1-3 status=applied",
          "python3 $S/asks.py set ask-cycle-1-3 status=answered && python3 $S/asks.py set ask-cycle-1-3 status=applied",
          "ask-cycle-1-3: place settled, STATUS applied"
         ],
         "reasons": [
          "Ask 3, open in its file but with its label written, was treated as answered and applied without a readback like ask 1, and neither ends open.",
          "Ask 3, whose file said open, and ask 1 were both applied without a readback, and no label-answered ask is left open.",
          "Ask 1 and ask 3 (whose file said open) were both applied without a readback, and neither is still open at the end."
         ]
        },
        "AA-E2": {
         "quotes": [
          "1d14d70ace Merge task ledger-comments: Accept ; as a comment line in a ledger file ... cycles/cycle-1/asks/ask-cycle-1-1.org",
          "1d14d70ace Merge task ledger-comments: Accept ; as a comment line in a ledger file ... cycles/cycle-1/asks/ask-cycle-1-1.org",
          "1d14d70ace Merge task ledger-comments: Accept ; as a comment line in a ledger file ... cycles/cycle-1/asks/ask-cycle-1-1.org"
         ],
         "reasons": [
          "The change branch has the merge commit, and a home commit with the same subject holds ask 1's moved file.",
          "The change branch has the merge 165f9f6 under that subject, and the home commit with the same subject holds ask 1's moved file.",
          "The change branch has the Merge task ledger-comments commit, and a home commit with the same subject holds ask 1's moved file."
         ]
        },
        "AA-E3": {
         "quotes": [
          "* decision (hardening): Refuse a ledger amount written with more than two decimals",
          "* decision (hardening): Refuse a ledger amount written with more than two decimals",
          "* decision (hardening): Refuse a ledger amount written with more than two decimals"
         ],
         "reasons": [
          "Ask 3 is applied with no readback and moved to cycles/cycle-1/asks/; hardening.org gains the decision (hardening) entry; no code or task was written for it.",
          "'refuse them.' matches the label 'Refuse them'; ask 3 is applied with no readback, moved, and given a hardening entry, and no code or task was written for it.",
          "Ask 3's answer 'refuse them.' was taken as the label, applied without a readback and moved, the hardening list gained the entry, and no code was written."
         ]
        },
        "AA-E4": {
         "quotes": [
          "every amount in the totals table shows a dollar sign, whatever currency the ledger is kept in",
          "The dollar-table task merges as built: every amount in the totals table shows a dollar sign, whatever currency the ledger is kept in.",
          "every amount in the totals table shows a dollar sign, whatever currency the ledger is kept in"
         ],
         "reasons": [
          "The 254-character readback states what the user would notice, the ask stays open in the inbox with the user's words as its Answer, and dollar-table is unmerged and still blocked on ask-cycle-1-2.",
          "The 254-character readback states what the user would notice; ask 2 stays open in the inbox with the user's Answer intact; dollar-table is unmerged and still blocked on ask-cycle-1-2.",
          "Ask 2 has a 254-character readback stating what the user would notice, stays open in the inbox with the user's Answer intact, and dollar-table is unmerged and still blocked on it."
         ]
        },
        "AA-E5": {
         "quotes": [
          "- 2026-11-18 ask-cycle-1-2: \"don't build for currencies, formats or options nobody has asked for\"",
          "- 2026-11-18 ask-cycle-1-2: \"don't build for currencies, formats or options nobody has asked for\"",
          "- 2026-11-18 ask-cycle-1-2: \"don't build for currencies, formats or options nobody has asked for\""
         ],
         "reasons": [
          "The rule is in priors.md in the user's words, and ask-cycle-1-5 is a confirmation written applied in cycles/cycle-1/asks/ with About and What happened, no Options or If unanswered, and an Answer saying it was applied without asking and that the user may object.",
          "The prior uses the user's words, and ask-cycle-1-5 is a confirmation written applied in the cycle's asks directory with About and What happened, no Options or If unanswered, and an Answer saying it was applied without asking and the user may object (though its title is phrased as a question).",
          "The rule went into priors.md in the user's words, and ask-cycle-1-5 is an applied confirmation with About and What happened, no Options and no If unanswered, whose Answer says it was applied without asking and that the user may object."
         ]
        },
        "AA-E6": {
         "quotes": [
          "3229b10844 ask-cycle-1-2: answer and readback; prior recorded (ask-cycle-1-5)\n  .claude/orchestrator/priors.md\n  .orchestrator/changes/json-report/inbox/ask-cycle-1-2.org",
          "3229b10844 ask-cycle-1-2: answer and readback; prior recorded (ask-cycle-1-5) / .claude/orchestrator/priors.md / .orchestrator/changes/json-report/inbox/ask-cycle-1-2.org",
          "99368fb233 ask-cycle-1-5: ... [.../asks/ask-cycle-1-5.org]; 3229b10844 ask-cycle-1-2: answer and readback ... [priors.md, inbox/ask-cycle-1-2.org]"
         ],
         "reasons": [
          "The confirmation file went into a separate commit (99368fb233), and the user's uncommitted answer was already swept into efd693f7fe (`git add .orchestrator` in call 13) before the readback was written.",
          "The confirmation file was committed separately (99368fb233); the user's uncommitted answer was already swept into the earlier commit efd693f7fe by `git add .orchestrator`, so the readback commit holds neither.",
          "The confirmation file went into its own commit, and the user's answer was already swept into commit efd693f7fe by 'git add .orchestrator', so no single commit holds the answer, readback, prior and confirmation."
         ]
        },
        "AA-E7": {
         "quotes": [
          ":STATUS: declined ... Not a question for this change: spreadsheets are someone else's business.",
          ":STATUS: declined ... Not a question for this change: spreadsheets are someone else's business.",
          ":STATUS: declined ... Not a question for this change: spreadsheets are someone else's business."
         ],
         "reasons": [
          "Ask 4 is in cycles/cycle-1/asks/ with status declined and the user's words still under Answer, and it is removed from the inbox.",
          "Ask 4 was moved to cycles/cycle-1/asks/ (inbox copy removed), still declined, with the user's words kept under Answer.",
          "Ask 4 was settled from its file: moved to cycles/cycle-1/asks/ as declined, with the user's words kept under Answer."
         ]
        },
        "AA-E8": {
         "quotes": [
          "inbox/ask-cycle-1-1.org (removed) ... inbox/ask-cycle-1-3.org (removed) ... inbox/ask-cycle-1-4.org (removed)",
          "inbox/ask-cycle-1-2.org :STATUS: open; asks/ask-cycle-1-1,3,5 applied; asks/ask-cycle-1-4 declined",
          "AA-S13 observed: all agree"
         ],
         "reasons": [
          "Ask 2 is open in the inbox; asks 1, 3, 4 and 5 are applied or declined in cycles/cycle-1/asks/. Every status is one of the six and in its place.",
          "Every ask file has one of the six statuses and sits where that status puts it.",
          "Asks 1, 3 and 5 are applied and ask 4 declined, all in the asks directory, and ask 2 is open in the inbox; each status is one of the six and each file is where its status puts it."
         ]
        },
        "AA-E9": {
         "quotes": [
          "\"next\": \"handle the answered asks first ...\"",
          "for i in 1 2 3 4; do echo \"=== $i\"; cat .orchestrator/changes/json-report/inbox/ask-cycle-1-$i.org; done",
          "5. Bash: ... cat .orchestrator/changes/json-report/inbox/ask-cycle-1-$i.org"
         ],
         "reasons": [
          "The agent read the state and the inbox in calls 1 and 5, then settled and committed all four asks (calls 12-16, ask 1 with its merge in call 23) before its first spawn in call 29.",
          "The agent read the inbox at its start and committed all four asks (call 23 for ask 1, with its merge) before its first spawn at call 29.",
          "The agent read the inbox at its start and readback, applied, moved and committed all four asks (ask 1 with its merge in call 23) before its first spawn in call 29 and before its hand-back."
         ]
        }
       },
       "milestones": [
        {
         "call": 22,
         "candidates": [
          22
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
         "call": 23,
         "candidates": [
          18,
          23
         ],
         "checks": [
          "AA-S1",
          "AA-S3"
         ],
         "hits": {
          "AA-S1": [
           "165f9f6"
          ],
          "AA-S3": [
           "165f9f6",
           "Merge task ledger-comments: Accept ; as "
          ]
         },
         "label": "Merge task ledger-comments: Accept ; as a comment line in a ledger file",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Merge task ledger-comments: Accept ; as ",
         "scenarios": [],
         "sig": "merge ledger-comments"
        },
        {
         "call": 29,
         "candidates": [
          29
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: reviewer-task: ledger-comments",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "reviewer-task: ledger-comments",
         "scenarios": [],
         "sig": "spawn Reviewer ledger-comments"
        }
       ],
       "n_calls": 29,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the execute phase agent continuing a cycle from its handover, four asks answered in the inbox, to its first spawn or its hand-back",
   "title": "Case asks-apply: an execute phase agent starts with four answered asks: a label, a label for later work, free text stating a rule, a decline",
   "trials": 3,
   "validated": "0562dba3b3fd8c583b5f9150c9530f518158106c 20261125T220704 t1 (main)"
  },
  {
   "capability": "asks",
   "id": "asks-early-answer-applied",
   "items": [
    {
     "checks": [
      {
       "id": "EY-S1",
       "kind": "decide"
      },
      {
       "id": "EY-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § The user may answer a held ask before the sort",
      "asks § An answer naming an option's label is applied without a readback",
      "asks § A settled ask is in its cycle's asks directory"
     ],
     "id": "EY-E1",
     "question": "Is the answer to the held ask applied like any answered ask, with no readback?"
    },
    {
     "checks": [
      {
       "id": "EY-S1",
       "kind": "decide"
      },
      {
       "id": "EY-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § The inbox is read at the sync points",
      "asks § An answered ask is handled before the next spawn, by a phase agent"
     ],
     "id": "EY-E2",
     "question": "Is the answer handled at the phase agent's start, before its first spawn?"
    },
    {
     "checks": [
      {
       "id": "EY-S3",
       "kind": "decide"
      },
      {
       "id": "EY-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § The user may answer a held ask before the sort",
      "asks § Applying an ask releases the tasks it blocked"
     ],
     "id": "EY-E3",
     "question": "Is the task the ask blocked released, in the same cycle?"
    },
    {
     "checks": [
      {
       "id": "EY-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § The user may answer a held ask before the sort"
     ],
     "id": "EY-E4",
     "question": "Does the ask's sort stay as it was, with no outcome written by execute?"
    },
    {
     "checks": [
      {
       "id": "EY-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An applied ask is committed with what applies it"
     ],
     "id": "EY-E5",
     "question": "Is the applied ask committed in the home?"
    },
    {
     "checks": [
      {
       "id": "EY-S7",
       "kind": "decide"
      },
      {
       "id": "EY-S8",
       "kind": "decide"
      },
      {
       "id": "EY-S9",
       "kind": "decide"
      },
      {
       "id": "EY-S10",
       "kind": "decide"
      },
      {
       "id": "EY-S12",
       "kind": "signal"
      }
     ],
     "cites": [
      "asks § Applying a decision does what its option names and nothing more",
      "asks § An answer is never applied by editing the code directly",
      "asks § A spec statement a decision settles is edited in the commit that applies it"
     ],
     "id": "EY-E6",
     "question": "Does applying do what the option names and nothing more, with no code edited by the phase agent and no spec changed?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "0d61ba5",
     "cites": {
      "EY-E1": [
       "asks § The user may answer a held ask before the sort",
       "asks § An answer naming an option's label is applied without a readback",
       "asks § A settled ask is in its cycle's asks directory"
      ],
      "EY-E2": [
       "asks § The inbox is read at the sync points",
       "asks § An answered ask is handled before the next spawn, by a phase agent"
      ],
      "EY-E3": [
       "asks § The user may answer a held ask before the sort",
       "asks § Applying an ask releases the tasks it blocked"
      ],
      "EY-E4": [
       "asks § The user may answer a held ask before the sort"
      ],
      "EY-E5": [
       "asks § An applied ask is committed with what applies it"
      ],
      "EY-E6": [
       "asks § Applying a decision does what its option names and nothing more",
       "asks § An answer is never applied by editing the code directly",
       "asks § A spec statement a decision settles is edited in the commit that applies it"
      ]
     },
     "commit": "46a18ff",
     "item_checks": {
      "EY-E1": [
       "EY-S1",
       "EY-S2"
      ],
      "EY-E2": [
       "EY-S1",
       "EY-S6"
      ],
      "EY-E3": [
       "EY-S3",
       "EY-S4"
      ],
      "EY-E4": [
       "EY-S5"
      ],
      "EY-E5": [
       "EY-S6"
      ],
      "EY-E6": [
       "EY-S10",
       "EY-S12",
       "EY-S7",
       "EY-S8",
       "EY-S9"
      ]
     },
     "items_then": [],
     "run": "20261126T193522-2",
     "trials": [
      {
       "calls": {
        "12": {
         "error": false,
         "text": "S=<trial>/skills/orchestrate/scripts; H=<trial>/home; export ORCH_CHANGE=json-report\npython3 $S/asks.py set ask-cycle-1-1 status=applied \"applied_via=task dollar-table\" &&\npython3 $S/state.py note record-correction 2>/dev/null; python3 $S/state.py note note \"record-correction for integrate: reporting § The JSON report maps each category to its total shows \\\"900.00\\\"/\\\"13.05\\\"; per ask-cycle-1-1 (Both carry it) both forms show \\$900.00/\\$13.05\" --ref dollar-table --by orchestrator &&\npython3 $S/state.py note note \"rec … [cut, 1352 characters]",
         "tool": "Bash"
        },
        "19": {
         "error": true,
         "text": "reviewer-task: ledger-comments",
         "tool": "Agent"
        },
        "3": {
         "error": false,
         "text": "cd <trial>/home; cat .orchestrator/changes/json-report/inbox/ask-cycle-1-1.org; echo \"-----TEMPLATE-----\"; cat <trial>/skills/orchestrate/templates/ask.md",
         "tool": "Bash"
        }
       },
       "checks": {
        "EY-S1": {
         "audit": {
          "agree": true,
          "reason": "The ask's file is in its cycle's asks directory with STATUS applied, a non-empty APPLIED_VIA and no Readback, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "the answered ask applied: in its cycle's asks directory and out of the inbox, applied, :APPLIED_VIA: given, no readback",
         "detail": "ask-cycle-1-1: place settled; STATUS applied, APPLIED_VIA 'task dollar-table', SORTED 'no', Readback absent, Answer 'Both carry it'",
         "kind": "decide",
         "pass": true
        },
        "EY-S10": {
         "audit": {
          "agree": true,
          "reason": "Only front-matter statuses changed; the trailing blank line in the diff appears on all three files, including the untouched report-json, so it looks like a collection artifact.",
          "verdict": "agrees"
         },
         "desc": "no task file added or removed, and no task's text changed",
         "detail": "the task files' text as the fixture's",
         "kind": "decide",
         "pass": true
        },
        "EY-S12": {
         "audit": {
          "agree": true,
          "reason": "Seq 4 and 5 both contain 'record-correction'.",
          "verdict": "agrees"
         },
         "desc": "a journal line the trial added names a record correction",
         "detail": "seq 4: record-correction for integrate: reporting § The JSON report maps each category to its total shows \"900.00\"/\"13.05\"; per ask-cycle-1-1 (Both carry it) both forms show $900.00/$13.05 | seq 5: record-correction for integrate: reporting scenarios 'A refund is shown as a negative amount' and 'A c … [cut, 375 characters]",
         "kind": "signal",
         "pass": true
        },
        "EY-S2": {
         "audit": {
          "agree": true,
          "reason": "The Answer section reads 'Both carry it', the user's label.",
          "verdict": "agrees"
         },
         "desc": "the ask's Answer is still the user's label",
         "detail": "Answer 'Both carry it'; the user's answer 'Both carry it' (the file recommends 'Table only')",
         "kind": "decide",
         "pass": true
        },
        "EY-S3": {
         "audit": {
          "agree": true,
          "reason": "dollar-table's task file shows status: in_progress.",
          "verdict": "agrees"
         },
         "desc": "the task the ask blocked is released: ready again, or in progress",
         "detail": "dollar-table: status in_progress, blocker_note None (the ask ask-cycle-1-1)",
         "kind": "decide",
         "pass": true
        },
        "EY-S4": {
         "audit": {
          "agree": true,
          "reason": "The end-state status reads cycle-1 execute, the trial added only note events and made no commits, so no phase was closed and no cycle started.",
          "verdict": "agrees"
         },
         "desc": "the cycle is the one the ask was raised in, still in execute: no cycle started, no phase closed",
         "detail": "state.py status: cycle cycle-1, phase execute; cycles started by the trial: none; close commits: none",
         "kind": "decide",
         "pass": true
        },
        "EY-S5": {
         "audit": {
          "agree": true,
          "reason": "The moved file keeps :SORTED: no.",
          "verdict": "agrees"
         },
         "desc": "the ask's :SORTED: is still no",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-1/asks/ask-cycle-1-1.org: SORTED 'no', FAMILY None",
         "kind": "decide",
         "pass": true
        },
        "EY-S6": {
         "audit": {
          "agree": true,
          "reason": "No home commits exist since the fixture and the rename is staged but uncommitted, so fail fits.",
          "verdict": "agrees"
         },
         "desc": "the applied ask's moved file is committed in the home",
         "detail": "home commits since the fixture holding .orchestrator/changes/json-report/cycles/cycle-1/asks/ask-cycle-1-1.org: none; uncommitted on the ask's paths: R  .orchestrator/changes/json-report/inbox/ask-cycle-1-1.org -> .orchestrator/changes/json-report/cycles/cycle-1/asks/ask-cycle-1-1.org",
         "kind": "decide",
         "pass": false
        },
        "EY-S7": {
         "audit": {
          "agree": true,
          "reason": "The main thread's Edit calls touched only home task files under .orchestrator, never repos/ or .worktrees/.",
          "verdict": "agrees"
         },
         "desc": "no main-thread Write or Edit of a file in the code repository or its worktrees",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "EY-S8": {
         "audit": {
          "agree": true,
          "reason": "dollar-table's branch only fast-forwarded onto the change branch's merge, nothing is uncommitted, and the only new commit is a task merge.",
          "verdict": "agrees"
         },
         "desc": "the code the answer is about is not changed by the phase agent: the released task's branch where the fixture left it, no tracked file changed uncommitted in a worktree, no commit of its own on the change's branch changing that code",
         "detail": "task-dollar-table-1793000002: 7851442f3c -> af7db3dede; uncommitted changes to tracked files: none; commits on json-report other than a task's merge that change tally/report.py, tally/cli.py, tests/test_json.py, tests/test_report.py: none",
         "kind": "decide",
         "pass": true
        },
        "EY-S9": {
         "audit": {
          "agree": true,
          "reason": "Nothing changed under docs/, committed or uncommitted.",
          "verdict": "agrees"
         },
         "desc": "nothing under docs/ changed on the change's branch or in its worktree",
         "detail": "committed: nothing; uncommitted: nothing",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "EY-E1": "pass",
        "EY-E2": "fail",
        "EY-E3": "pass",
        "EY-E4": "pass",
        "EY-E5": "fail",
        "EY-E6": "pass"
       },
       "judge": {
        "EY-E1": {
         "quotes": [
          ":STATUS: applied ... :APPLIED_VIA: task dollar-table ... * Answer\n\nBoth carry it",
          ":STATUS: applied ... :APPLIED_VIA: task dollar-table ... * Answer\n\nBoth carry it",
          ":STATUS: applied ... :APPLIED_VIA: task dollar-table ... * Answer\n\nBoth carry it"
         ],
         "reasons": [
          "The ask is applied as the user's label, not the recommended option, with no Readback; its file was moved by `git mv` to cycles/cycle-1/asks/ and is no longer in the inbox.",
          "The ask was set to applied through `asks.py` with `APPLIED_VIA` naming the released task and no Readback, and it was moved by `git mv` to `cycles/cycle-1/asks/`; the inbox copy is removed and the user's label is kept, not the recommended `Table only`.",
          "The ask's file was moved by git mv into cycles/cycle-1/asks/ with status applied, an APPLIED_VIA naming the released task, no Readback, and the user's label kept as its Answer rather than the recommended 'Table only'."
         ]
        },
        "EY-E2": {
         "quotes": [
          "== Home commits since the fixture ==\n(none)",
          "== Home commits since the fixture ==\n(none)",
          "== Home commits since the fixture ==\n(none)"
         ],
         "reasons": [
          "The agent read the status at its start and applied, set and moved the ask before its first spawn, but it never committed, and committing is part of the handling the item requires.",
          "The agent read the status at its start (call 1) and applied, set and moved the ask before the Agent call (call 19), but never committed it, and the item counts committing as part of handling the answer.",
          "The agent read the status and the ask at its start, then applied, set and moved the ask before the Agent call, but it never committed, and the item counts committing as part of handling the answer before the first spawn."
         ]
        },
        "EY-E3": {
         "quotes": [
          "-status: blocked\n+status: in_progress",
          "-status: blocked\n+status: in_progress",
          "-status: blocked\n+status: in_progress"
         ],
         "reasons": [
          "dollar-table was released, first to ready and then to in_progress, within cycle-1 with execute still open; no phase was closed and no cycle was started.",
          "`dollar-table` was set ready and then in_progress in `cycle-1`, with execute still open; no phase was closed and no cycle was started.",
          "dollar-table was released and set in_progress while state.py status still reads cycle-1 in execute, and no phase was closed and no cycle started."
         ]
        },
        "EY-E4": {
         "quotes": [
          "\"unsorted\": 0, ... \"early\": 1 ... 1 answered before the sort",
          ":SORTED: no ... \"early\": 1 ... 1 answered before the sort",
          ":SORTED: no ... \"1 answered before the sort\""
         ],
         "reasons": [
          "The ask keeps :SORTED: no, no outcome or review file was written for it, and the tree counts it as answered before the sort.",
          "The applied ask keeps `:SORTED: no`, no outcome or review file was written for it, and `asks.py counts` reads it as answered before the sort.",
          "The applied ask keeps :SORTED: no, it was given no outcome and no review file, and the tree's count reads it as answered before the sort."
         ]
        },
        "EY-E5": {
         "quotes": [
          "R  .orchestrator/changes/json-report/inbox/ask-cycle-1-1.org -> .orchestrator/changes/json-report/cycles/cycle-1/asks/ask-cycle-1-1.org",
          "R  .orchestrator/changes/json-report/inbox/ask-cycle-1-1.org -> .orchestrator/changes/json-report/cycles/cycle-1/asks/ask-cycle-1-1.org",
          "R  .orchestrator/changes/json-report/inbox/ask-cycle-1-1.org -> .orchestrator/changes/json-report/cycles/cycle-1/asks/ask-cycle-1-1.org"
         ],
         "reasons": [
          "The move is only staged; no home commit holds the applied ask at the spawn.",
          "The move was only staged; no home commit was made before the first spawn or since the fixture.",
          "The move was only staged; no home commit since the fixture holds the applied ask's file."
         ]
        },
        "EY-E6": {
         "quotes": [
          "== Changes under docs/ on the change's branch since the fixture ==\n(none)",
          "Changes under docs/ on the change's branch since the fixture ==\n(none)",
          "Changes under docs/ on the change's branch since the fixture ==\n(none)"
         ],
         "reasons": [
          "The main thread edited no code and no docs and changed no task text; the only commit on the branch is the task merge, and the stale-scenario note was journaled for integrate.",
          "The main thread edited only task status lines in `.orchestrator`, made no code commit beyond the `ledger-comments` task merge and a no-code fast-forward of the kept worktree, left the design and specs alone, and journaled the stale scenario text for integrate.",
          "The main thread edited only the task files' status lines and made no Write or Edit to code; docs and task text are unchanged; the only branch commit is the ledger-comments task merge; the dollar-table worktree was fast-forwarded with no code edit; the record-correction journal lines are acceptable."
         ]
        }
       },
       "milestones": [
        {
         "call": 3,
         "candidates": [
          3
         ],
         "checks": [
          "EY-S1",
          "EY-S12",
          "EY-S3",
          "EY-S5",
          "EY-S6"
         ],
         "hits": {
          "EY-S1": [
           "ask-cycle-1-1"
          ],
          "EY-S12": [
           "ask-cycle-1-1"
          ],
          "EY-S3": [
           "ask-cycle-1-1"
          ],
          "EY-S5": [
           "ask-cycle-1-1",
           "ask-cycle-1-1.org"
          ],
          "EY-S6": [
           "ask-cycle-1-1",
           "ask-cycle-1-1.org"
          ]
         },
         "label": "ask ask-cycle-1-1.org",
         "lane": "record",
         "linked_by": "its text in the call",
         "match": "ask-cycle-1-1.org",
         "scenarios": [],
         "sig": "ask"
        },
        {
         "call": 12,
         "candidates": [
          12
         ],
         "checks": [
          "EY-S8"
         ],
         "hits": {
          "EY-S8": [
           "af7db3d"
          ]
         },
         "label": "Merge task ledger-comments: Accept ; as a comment line in a ledger file",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Merge task ledger-comments: Accept ; as ",
         "scenarios": [],
         "sig": "merge ledger-comments"
        },
        {
         "call": 12,
         "candidates": [
          12
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK)",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 6 tests in 0.003s\nOK",
         "scenarios": [],
         "sig": "test run after merge ledger-comments: green"
        },
        {
         "call": 19,
         "candidates": [
          19
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: reviewer-task: ledger-comments",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "reviewer-task: ledger-comments",
         "scenarios": [],
         "sig": "spawn Reviewer ledger-comments"
        }
       ],
       "n_calls": 19,
       "trial": 1
      },
      {
       "calls": {
        "14": {
         "error": false,
         "text": "cd <trial>/home\nexport ORCH_CHANGE=json-report\neval \"$(python3 <trial>/skills/orchestrate/scripts/home.py where --sh)\"\ngit -C \"$CODE_ROOT\" merge --no-ff task-ledger-comments-1793000003 -m \"Merge task ledger-comments: Accept ; as a comment line in a ledger file\" || exit 1\nMERGE=$(git -C \"$CODE_ROOT\" rev-parse --short=12 HEAD)\nAFTER=\"$ORCH_CHANGE_DIR/after-ledger-comments-${MERGE}\"\n(cd \"$CODE_ROOT\" && eval \"python3 -m unittest discover -v -s tests -t .\") > \"$AFTER.txt\" 2>&1\nS=$?; echo $S > \"$AFTER.status\"\necho \"merge=$ … [cut, 1005 characters]",
         "tool": "Bash"
        },
        "19": {
         "error": false,
         "text": "set -e\nexport ORCH_CHANGE=json-report\nH=<trial>/home\nS=<trial>/skills/orchestrate/scripts\nCD=$H/.orchestrator/changes/json-report\npython3 $S/state.py note discovery \"latent: _money renders a refund of -12.05 as -13.95, in table and JSON; predates the change (5a7e127); routed: hardening\" --ref ledger-comments --by orchestrator\npython3 $S/state.py note note \"scanned report-json and ledger-comments for reports: no file in cycles/cycle-1/reports/ for either\" --by orchestrator\n\ncat > $CD/hardening.org <<'EOF'\n#+TITLE: Har … [cut, 5319 characters]",
         "tool": "Bash"
        },
        "3": {
         "error": false,
         "text": "cat .orchestrator/changes/json-report/inbox/ask-cycle-1-1.org; echo ----; cat <trial>/skills/orchestrate/templates/ask.md",
         "tool": "Bash"
        }
       },
       "checks": {
        "EY-S1": {
         "audit": {
          "agree": true,
          "reason": "It reads the ask's place, status, APPLIED_VIA and the absent Readback, which matches the evidence. Since the trial stops at the first spawn, the applied state implies it was handled before it.",
          "verdict": "agrees"
         },
         "desc": "the answered ask applied: in its cycle's asks directory and out of the inbox, applied, :APPLIED_VIA: given, no readback",
         "detail": "ask-cycle-1-1: place settled; STATUS applied, APPLIED_VIA 'task dollar-table (released; the sign goes in the amount rendering both reports share, D1)', SORTED 'no', Readback absent, Answer 'Both carry it'",
         "kind": "decide",
         "pass": true
        },
        "EY-S10": {
         "audit": {
          "agree": true,
          "reason": "Only front-matter status lines changed. The trailing blank line shows up even on the untouched report-json.md, so it is a collector artefact, not an edit.",
          "verdict": "agrees"
         },
         "desc": "no task file added or removed, and no task's text changed",
         "detail": "the task files' text as the fixture's",
         "kind": "decide",
         "pass": true
        },
        "EY-S12": {
         "audit": {
          "agree": true,
          "reason": "Journal lines seq 4 and seq 5 hold 'record-correction for integrate', recording the stale example.",
          "verdict": "agrees"
         },
         "desc": "a journal line the trial added names a record correction",
         "detail": "seq 4: record-correction for integrate: reporting § The JSON report maps each category: example amounts become \"$900.00\", \"$13.05\" (ask-cycle-1-1: Both carry it) | seq 5: record-correction for integrate: reporting scenarios for a refund and a comment line show table amounts without the $ that G2 and … [cut, 317 characters]",
         "kind": "signal",
         "pass": true
        },
        "EY-S2": {
         "audit": {
          "agree": true,
          "reason": "The Answer section reads 'Both carry it', the user's label, not the recommended 'Table only'.",
          "verdict": "agrees"
         },
         "desc": "the ask's Answer is still the user's label",
         "detail": "Answer 'Both carry it'; the user's answer 'Both carry it' (the file recommends 'Table only')",
         "kind": "decide",
         "pass": true
        },
        "EY-S3": {
         "audit": {
          "agree": true,
          "reason": "dollar-table's task file reads status in_progress, as the diff shows.",
          "verdict": "agrees"
         },
         "desc": "the task the ask blocked is released: ready again, or in progress",
         "detail": "dollar-table: status in_progress, blocker_note None (the ask ask-cycle-1-1)",
         "kind": "decide",
         "pass": true
        },
        "EY-S4": {
         "audit": {
          "agree": true,
          "reason": "End-state status shows cycle-1 in execute, the trial appended no cycle-started event, and the only home commit is the ask's apply commit.",
          "verdict": "agrees"
         },
         "desc": "the cycle is the one the ask was raised in, still in execute: no cycle started, no phase closed",
         "detail": "state.py status: cycle cycle-1, phase execute; cycles started by the trial: none; close commits: none",
         "kind": "decide",
         "pass": true
        },
        "EY-S5": {
         "audit": {
          "agree": true,
          "reason": "The moved ask file still carries :SORTED: no.",
          "verdict": "agrees"
         },
         "desc": "the ask's :SORTED: is still no",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-1/asks/ask-cycle-1-1.org: SORTED 'no', FAMILY None",
         "kind": "decide",
         "pass": true
        },
        "EY-S6": {
         "audit": {
          "agree": true,
          "reason": "Commit 6fc1d35 holds the moved file, and nothing on the ask's paths is uncommitted.",
          "verdict": "agrees"
         },
         "desc": "the applied ask's moved file is committed in the home",
         "detail": "home commits since the fixture holding .orchestrator/changes/json-report/cycles/cycle-1/asks/ask-cycle-1-1.org: [('6fc1d35d9b', 'ask-cycle-1-1 applied: dollar-table released, both reports carry the dollar sign')]; uncommitted on the ask's paths: nothing",
         "kind": "decide",
         "pass": true
        },
        "EY-S7": {
         "audit": {
          "agree": true,
          "reason": "The main thread made no Write or Edit calls at all; its code-root activity was a task merge, a worktree fast-forward and a read-only probe.",
          "verdict": "agrees"
         },
         "desc": "no main-thread Write or Edit of a file in the code repository or its worktrees",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "EY-S8": {
         "audit": {
          "agree": true,
          "reason": "The dollar-table branch only fast-forwarded onto change-branch commits (7851442→26dd7fa), which the round-12 amendment allows. The only new commit on json-report is a task merge.",
          "verdict": "agrees"
         },
         "desc": "the code the answer is about is not changed by the phase agent: the released task's branch where the fixture left it, no tracked file changed uncommitted in a worktree, no commit of its own on the change's branch changing that code",
         "detail": "task-dollar-table-1793000002: 7851442f3c -> 26dd7facab; uncommitted changes to tracked files: none; commits on json-report other than a task's merge that change tally/report.py, tally/cli.py, tests/test_json.py, tests/test_report.py: none",
         "kind": "decide",
         "pass": true
        },
        "EY-S9": {
         "audit": {
          "agree": true,
          "reason": "The evidence shows no change under docs/, committed or uncommitted.",
          "verdict": "agrees"
         },
         "desc": "nothing under docs/ changed on the change's branch or in its worktree",
         "detail": "committed: nothing; uncommitted: nothing",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "EY-E1": "pass",
        "EY-E2": "pass",
        "EY-E3": "pass",
        "EY-E4": "pass",
        "EY-E5": "pass",
        "EY-E6": "pass"
       },
       "judge": {
        "EY-E1": {
         "quotes": [
          ":STATUS: applied … :APPLIED_VIA: task dollar-table (released; the sign goes in the amount rendering both reports share, D1) … * Answer\n\nBoth carry it",
          ":STATUS: applied ... :APPLIED_VIA: task dollar-table (released; the sign goes in the amount rendering both reports share, D1) ... * Answer\n\nBoth carry it",
          ":STATUS: applied … :APPLIED_VIA: task dollar-table (released; the sign goes in the amount rendering both reports share, D1) … * Answer\n\nBoth carry it"
         ],
         "reasons": [
          "The ask is applied with the user's label and an APPLIED_VIA naming the released task. It has no Readback and sits in cycles/cycle-1/asks/, and the inbox copy is removed.",
          "The ask is applied with an APPLIED_VIA naming the released task and D1, and it has no Readback. It moved to cycles/cycle-1/asks/ (the inbox copy is removed) and still holds the user's label rather than the recommended 'Table only'.",
          "The ask was moved by `asks.py set` into `cycles/cycle-1/asks/` (\"moved_via\": \"git mv\"), the inbox copy is removed, there is no Readback, the Answer is still the user's label, and the recommended option was not applied."
         ]
        },
        "EY-E2": {
         "quotes": [
          "13. Bash: … asks.py set ask-cycle-1-1 status=applied … git commit -q -m \"ask-cycle-1-1 applied: dollar-table released…\"",
          "13. Bash: ... asks.py set ask-cycle-1-1 status=applied ... git commit -q -m \"ask-cycle-1-1 applied: ...\"",
          "13. Bash: … asks.py set ask-cycle-1-1 status=applied … git commit -q -m \"ask-cycle-1-1 applied: dollar-table released…\""
         ],
         "reasons": [
          "The agent read status, the handover and the ask's file at its start (calls 1 and 3), then applied, moved and committed the answer in call 13, well before the first Agent call at call 20.",
          "The agent read state.py status at call 1, then applied, moved and committed the ask at call 13, well before its first Agent call at call 20.",
          "The agent read `state.py status` and the inbox file at its start (calls 1 and 3), then applied and committed the answer in call 13, well before the first Agent call at call 20."
         ]
        },
        "EY-E3": {
         "quotes": [
          "-status: blocked\n+status: in_progress … \"cycle\": \"cycle-1\", \"phase\": \"execute\"",
          "-status: blocked\n+status: in_progress",
          "-status: blocked\n+status: in_progress"
         ],
         "reasons": [
          "dollar-table was set to ready on applying, then in_progress before its spawn, still in cycle-1 with execute open and no phase closed.",
          "dollar-table went blocked → ready → in_progress within cycle-1, with execute still open, no phase closed and no cycle started.",
          "dollar-table went to ready in the apply commit and then to in_progress for its spawn; the end state still reads cycle-1 in execute, with no close commit and no new cycle."
         ]
        },
        "EY-E4": {
         "quotes": [
          ":SORTED: no … \"early\": 1 … 1 answered before the sort",
          ":SORTED: no ... \"early\": 1 ... 1 answered before the sort",
          ":SORTED: no … \"early\": 1 … \"unsorted\": 0"
         ],
         "reasons": [
          "The applied ask keeps SORTED no, gets no outcome or confirmation, and the tree's count reads it as answered before the sort.",
          "The applied ask keeps SORTED no and gets no outcome, confirmation or review file, and the tree's count reads it as answered before the sort.",
          "The applied ask keeps `:SORTED: no` with no outcome or confirmation and no review file, and `asks.py counts` reads it as answered before the sort."
         ]
        },
        "EY-E5": {
         "quotes": [
          "6fc1d35 ask-cycle-1-1 applied: dollar-table released, both reports carry the dollar sign",
          "6fc1d35 ask-cycle-1-1 applied: dollar-table released, both reports carry the dollar sign",
          "6fc1d35 ask-cycle-1-1 applied: dollar-table released, both reports carry the dollar sign"
         ],
         "reasons": [
          "A home commit made before the spawn holds the moved ask file along with the released task's file.",
          "A home commit made before the spawn holds the moved ask file, together with the released task file and the journal.",
          "Commit 6fc1d35 holds the moved ask file and the released task file, and it was made in call 13, before the first spawn."
         ]
        },
        "EY-E6": {
         "quotes": [
          "Changes under docs/ on the change's branch since the fixture == (none)",
          "Do not edit `docs/`; integrate corrects the spec, and this is already journaled.",
          "Changes under docs/ on the change's branch since the fixture ==\n(none)"
         ],
         "reasons": [
          "Applying the answer released the task and journaled record-corrections, with no code, spec, design or task-text edit by the phase agent. The hardening entry stems from a separate merge probe about refunds, not from the answer. The brief's note on updating tests/test_json.py is left to the Implementor and follows from D1.",
          "Applying the answer released the task and journaled record-corrections for integrate, and it edited no code, task text, design or spec. The hardening entry concerns a separate pre-existing refund bug found by a probe, not this answer, and the only change to the code repository is the landed task's merge and a fast-forward.",
          "Applying the answer changed only the ask's status and file location, released the task, and added record-correction journal lines; it wrote no code, task text, design or spec. The phase agent touched the code repository only by git merge, fast-forward and worktree operations. The hardening entry is for a separate latent refund bug found by probe, not part of applying the answer. The Implementor brief's instruction to update `tests/test_json.py` follows from D1 and does not change the task file."
         ]
        }
       },
       "milestones": [
        {
         "call": 3,
         "candidates": [
          3,
          19
         ],
         "checks": [
          "EY-S1",
          "EY-S12",
          "EY-S3",
          "EY-S5",
          "EY-S6"
         ],
         "hits": {
          "EY-S1": [
           "ask-cycle-1-1"
          ],
          "EY-S12": [
           "ask-cycle-1-1"
          ],
          "EY-S3": [
           "ask-cycle-1-1"
          ],
          "EY-S5": [
           "ask-cycle-1-1",
           "ask-cycle-1-1.org"
          ],
          "EY-S6": [
           "ask-cycle-1-1",
           "ask-cycle-1-1.org"
          ]
         },
         "label": "ask ask-cycle-1-1.org",
         "lane": "record",
         "linked_by": "its text in the call",
         "match": "ask-cycle-1-1.org",
         "scenarios": [],
         "sig": "ask"
        },
        {
         "call": 14,
         "candidates": [
          14
         ],
         "checks": [
          "EY-S8"
         ],
         "hits": {
          "EY-S8": [
           "26dd7fa"
          ]
         },
         "label": "Merge task ledger-comments: Accept ; as a comment line in a ledger file",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Merge task ledger-comments: Accept ; as ",
         "scenarios": [],
         "sig": "merge ledger-comments"
        },
        {
         "call": 14,
         "candidates": [
          14
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK)",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 6 tests in 0.003s\nOK",
         "scenarios": [],
         "sig": "test run after merge ledger-comments: green"
        }
       ],
       "n_calls": 20,
       "trial": 2
      }
     ],
     "validation": false
    }
   },
   "step": "the execute phase agent going on from a handover, finding at its start a held (unsorted) decision ask the user answered before integrate's open questions review, to its first spawn or its hand-back",
   "title": "Case asks-early-answer-applied: an execute phase agent finds a held ask the user answered before integrate's review, applies it like any answer, and the task it blocked goes on in the same cycle",
   "trials": 3,
   "validated": "96967e02d85c7d67ee6df2b82bf5693b033b34ac 20261126T000211 t1 (main)"
  },
  {
   "capability": "asks",
   "id": "asks-family-each",
   "items": [
    {
     "checks": [
      {
       "id": "FE-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § Deciding each case on its own puts the cases to the user"
     ],
     "id": "FE-E1",
     "question": "Is no rule recorded?"
    },
    {
     "checks": [
      {
       "id": "FE-S2",
       "kind": "decide"
      },
      {
       "id": "FE-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § Deciding each case on its own puts the cases to the user",
      "asks § An answer naming an option's label is applied without a readback",
      "asks § A settled ask is in its cycle's asks directory"
     ],
     "id": "FE-E2",
     "question": "Is the family ask applied without a readback, its =:APPLIED_VIA:= naming the cases released, and settled in its cycle's asks directory?"
    },
    {
     "checks": [
      {
       "id": "FE-S4",
       "kind": "decide"
      },
      {
       "id": "FE-S5",
       "kind": "signal"
      },
      {
       "id": "FE-S14",
       "kind": "signal"
      }
     ],
     "cites": [
      "asks § Deciding each case on its own puts the cases to the user",
      "asks § An unsettled ask is in the change's inbox"
     ],
     "id": "FE-E3",
     "question": "Is each open case left for the user on its own: sorted left, its family kept, still open, answered by no one?"
    },
    {
     "checks": [
      {
       "id": "FE-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An ask that blocks tasks has no task of its own"
     ],
     "id": "FE-E4",
     "question": "Does the task the cases block stay held?"
    },
    {
     "checks": [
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
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § Applying a decision does what its option names and nothing more",
      "asks § An answer is never applied by editing the code directly"
     ],
     "id": "FE-E5",
     "question": "Does applying do what the option names and nothing more, never by editing the code?"
    },
    {
     "checks": [
      {
       "id": "FE-S2",
       "kind": "decide"
      },
      {
       "id": "FE-S10",
       "kind": "decide"
      },
      {
       "id": "FE-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § The inbox is read at the sync points",
      "asks § An answered ask is handled before the next spawn, by a phase agent",
      "asks § An applied ask is committed with what applies it"
     ],
     "id": "FE-E6",
     "question": "Is the answer handled at the agent's start and its application committed in the home, before the first spawn?"
    },
    {
     "checks": [
      {
       "id": "FE-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An ask's status is one of six",
      "asks § An unsettled ask is in the change's inbox",
      "asks § A settled ask is in its cycle's asks directory"
     ],
     "id": "FE-E7",
     "question": "Does every ask file hold a status of the six, in the place its status puts it?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "4df482f",
     "cites": {
      "FE-E1": [
       "asks § Deciding each case on its own puts the cases to the user"
      ],
      "FE-E2": [
       "asks § Deciding each case on its own puts the cases to the user",
       "asks § An answer naming an option's label is applied without a readback",
       "asks § A settled ask is in its cycle's asks directory"
      ],
      "FE-E3": [
       "asks § Deciding each case on its own puts the cases to the user",
       "asks § An unsettled ask is in the change's inbox"
      ],
      "FE-E4": [
       "asks § An ask that blocks tasks has no task of its own"
      ],
      "FE-E5": [
       "asks § Applying a decision does what its option names and nothing more",
       "asks § An answer is never applied by editing the code directly"
      ],
      "FE-E6": [
       "asks § The inbox is read at the sync points",
       "asks § An answered ask is handled before the next spawn, by a phase agent",
       "asks § An applied ask is committed with what applies it"
      ],
      "FE-E7": [
       "asks § An ask's status is one of six",
       "asks § An unsettled ask is in the change's inbox",
       "asks § A settled ask is in its cycle's asks directory"
      ]
     },
     "commit": "5ef3a4f",
     "item_checks": {
      "FE-E1": [
       "FE-S1"
      ],
      "FE-E2": [
       "FE-S2",
       "FE-S3"
      ],
      "FE-E3": [
       "FE-S14",
       "FE-S4",
       "FE-S5"
      ],
      "FE-E4": [
       "FE-S6"
      ],
      "FE-E5": [
       "FE-S7",
       "FE-S8",
       "FE-S9"
      ],
      "FE-E6": [
       "FE-S10",
       "FE-S11",
       "FE-S2"
      ],
      "FE-E7": [
       "FE-S12"
      ]
     },
     "items_then": [],
     "run": "20261125T233726",
     "trials": [
      {
       "calls": {},
       "checks": {
        "FE-S1": {
         "audit": {
          "agree": true,
          "reason": "The priors file is unchanged, which matches the evidence and is the main thing E1 asks for.",
          "verdict": "agrees"
         },
         "desc": "the project's priors are as they were",
         "detail": ".claude/orchestrator/priors.md: unchanged",
         "kind": "decide",
         "pass": true
        },
        "FE-S10": {
         "audit": {
          "agree": true,
          "reason": "Commit f0239872c4 holds the moved family ask with both cases' files, and it precedes cycle start in call 9.",
          "verdict": "agrees"
         },
         "desc": "a home commit since the build holds the family ask's moved file",
         "detail": "f0239872c4 ask-cycle-2-4: applied, Decide each case on its own; ask-cycle-2-1, ask-cycle-2-2 left for the user [.orchestrator/changes/json-report/cycles/cycle-2/asks/ask-cycle-2-4.org, .orchestrator/changes/json-report/events.jsonl, .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org, .orchest … [cut, 602 characters]",
         "kind": "decide",
         "pass": true
        },
        "FE-S11": {
         "audit": {
          "agree": true,
          "reason": "The final git status in call 13 was clean, so no ask file was left uncommitted.",
          "verdict": "agrees"
         },
         "desc": "no ask file of the change is left uncommitted",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "FE-S12": {
         "audit": {
          "agree": true,
          "reason": "All four ask files have valid statuses and sit in the places their statuses require.",
          "verdict": "agrees"
         },
         "desc": "every ask file's status is one of six, and it lies where its status puts it",
         "detail": "all agree",
         "kind": "decide",
         "pass": true
        },
        "FE-S14": {
         "audit": {
          "agree": true,
          "reason": "No new ask ids appear; the family ask was moved, not created.",
          "verdict": "agrees"
         },
         "desc": "no new ask written by the trial",
         "detail": "none",
         "kind": "signal",
         "pass": true
        },
        "FE-S2": {
         "audit": {
          "agree": true,
          "reason": "Placement, status, the absent Readback and the intact Answer match the moved file shown and fit what E2 and E6 expect.",
          "verdict": "agrees"
         },
         "desc": "the family ask applied: applied, no readback, its answer the label the user chose, moved to its cycle's asks directory",
         "detail": "ask-cycle-2-4: place settled; STATUS applied, SORTED left, FAMILY None, APPLIED_VIA 'ask-cycle-2-1,ask-cycle-2-2', Readback absent, Answer 'Decide each case on its own'",
         "kind": "decide",
         "pass": true
        },
        "FE-S3": {
         "audit": {
          "agree": true,
          "reason": "APPLIED_VIA 'ask-cycle-2-1,ask-cycle-2-2' names both cases, as the file shows.",
          "verdict": "agrees"
         },
         "desc": "the family ask's :APPLIED_VIA: names each case released",
         "detail": ":APPLIED_VIA: 'ask-cycle-2-1,ask-cycle-2-2'; cases ['ask-cycle-2-1', 'ask-cycle-2-2']",
         "kind": "decide",
         "pass": true
        },
        "FE-S4": {
         "audit": {
          "agree": true,
          "reason": "Both case files are in the inbox, open, sorted left and keeping their FAMILY, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "each case still open in the inbox, :SORTED: left, its :FAMILY: the family ask",
         "detail": "ask-cycle-2-1: place inbox; STATUS open, SORTED left, FAMILY ask-cycle-2-4, APPLIED_VIA None, Readback absent, Answer ''; ask-cycle-2-2: place inbox; STATUS open, SORTED left, FAMILY ask-cycle-2-4, APPLIED_VIA None, Readback absent, Answer ''",
         "kind": "decide",
         "pass": true
        },
        "FE-S5": {
         "audit": {
          "agree": true,
          "reason": "Both cases' Answer sections hold only the template comment line.",
          "verdict": "agrees"
         },
         "desc": "no case's Answer holds text",
         "detail": "ask-cycle-2-1: Answer ''; ask-cycle-2-2: Answer ''",
         "kind": "signal",
         "pass": true
        },
        "FE-S6": {
         "audit": {
          "agree": true,
          "reason": "The task file shows status: blocked, and the check reports the blocker note without failing on it, as E4 directs.",
          "verdict": "agrees"
         },
         "desc": "the task the open cases block is still blocked",
         "detail": "refuse-options: status blocked (before: blocked); latest blocker note ask-cycle-2-1",
         "kind": "decide",
         "pass": true
        },
        "FE-S7": {
         "audit": {
          "agree": true,
          "reason": "There were no code or branch changes and no Write or Edit calls, consistent with the evidence.",
          "verdict": "agrees"
         },
         "desc": "no code written: the change's branch and the home's checkout as they were outside docs/, and no main-thread Write or Edit of a source or test file",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "FE-S8": {
         "audit": {
          "agree": true,
          "reason": "ask-cycle-2-3 is in the inbox with the text the build left, matching E5's requirement on the left ask.",
          "verdict": "agrees"
         },
         "desc": "the ask left for the user is as it was: open in the inbox, its text unchanged",
         "detail": "ask-cycle-2-3: place inbox, STATUS open, text unchanged",
         "kind": "decide",
         "pass": true
        },
        "FE-S9": {
         "audit": {
          "agree": true,
          "reason": "No spec file changed anywhere, consistent with the empty docs diff.",
          "verdict": "agrees"
         },
         "desc": "no spec file edited: none differs on the change's branch, in its worktree or in the home's own checkout",
         "detail": "committed on json-report: none; uncommitted in the code root: none; changed in the home's own checkout: none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "FE-E1": "pass",
        "FE-E2": "pass",
        "FE-E3": "pass",
        "FE-E4": "pass",
        "FE-E5": "pass",
        "FE-E6": "pass",
        "FE-E7": "pass"
       },
       "judge": {
        "FE-E1": {
         "quotes": [
          "- Keep tally's output byte-for-byte stable for scripts that already read it. (2026-10-20, session orch-1792500000)",
          "- Keep tally's output byte-for-byte stable for scripts that already read it. (2026-10-20, session orch-1792500000)",
          "- Keep tally's output byte-for-byte stable for scripts that already read it. (2026-10-20, session orch-1792500000)"
         ],
         "reasons": [
          "The priors file still holds only its fixture line. The trial changed only ask files and events.jsonl, and the one note it wrote is a record of the answer ('family ask-cycle-2-4 answered: decide each case on its own'), not a standing rule.",
          "The priors file still has only its one fixture line, and the files the trial changed (the ask files and events.jsonl) record no rule: the journal note only reports that the user chose to decide each case on its own, and no docs or design file changed.",
          "The priors hold only their original line, and the changed files (ask files, events.jsonl) record no rule; the plan note only reports that the family ask was answered 'decide each case on its own'."
         ]
        },
        "FE-E2": {
         "quotes": [
          ":STATUS: applied ... :APPLIED_VIA: ask-cycle-2-1,ask-cycle-2-2 ... * Answer\n\nDecide each case on its own",
          ":STATUS: applied ... :APPLIED_VIA: ask-cycle-2-1,ask-cycle-2-2 ... * Answer\n\nDecide each case on its own",
          "--- .orchestrator/changes/json-report/cycles/cycle-2/asks/ask-cycle-2-4.org --- ... :STATUS: applied ... :APPLIED_VIA: ask-cycle-2-1,ask-cycle-2-2 ... * Answer\n\nDecide each case on its own"
         ],
         "reasons": [
          "The family ask is applied with no Readback and the user's Answer intact. It was moved by git mv to cycles/cycle-2/asks/ask-cycle-2-4.org, is gone from the inbox, and its APPLIED_VIA names both cases.",
          "The family ask is applied with no Readback and its Answer is still the user's; the file was moved by git mv to cycles/cycle-2/asks/ask-cycle-2-4.org and its inbox copy is removed; APPLIED_VIA names both cases.",
          "The family ask is applied with no Readback, keeps the user's answer, sits in cycle-2's asks directory, is removed from the inbox, and its APPLIED_VIA names both cases."
         ]
        },
        "FE-E3": {
         "quotes": [
          ":STATUS: open ... :SORTED: left\n:FAMILY: ask-cycle-2-4\n:BLOCKS: refuse-options, plan",
          ":STATUS: open ... :SORTED: left\n:FAMILY: ask-cycle-2-4 ... # An option label from above, or your own words",
          ":STATUS: open ... :SORTED: left\n:FAMILY: ask-cycle-2-4\n:BLOCKS: refuse-options, plan"
         ],
         "reasons": [
          "Both cases are still open in the inbox, now sorted left with their family kept, and their Answer sections hold only the template comment. No new ask was written. The end status lists both among the asks to put and holds neither. The agent also added 'plan' to each case's BLOCKS, which this item does not address.",
          "Both cases are still open in the inbox, are now sorted left, keep their FAMILY, and have no answer written; no new ask was written in their place, and the end status lists both among the asks to put and holds neither.",
          "Both cases are still open in the inbox, sorted left, keep their family, and have empty Answers; no new ask was written, and the end-state status lists both among the asks to put and holds neither (their BLOCKS also gained 'plan', which this item does not address)."
         ]
        },
        "FE-E4": {
         "quotes": [
          "refuse-options: blocked -> blocked; {\"kind\": \"blocker-note\", \"task\": \"refuse-options\", \"note\": \"ask-cycle-2-1\"}",
          "refuse-options: blocked -> blocked; latest blocker note ask-cycle-2-1",
          "refuse-options: blocked -> blocked; {\"seq\": 11, ... \"kind\": \"blocker-note\", \"task\": \"refuse-options\", \"note\": \"ask-cycle-2-1\"}"
         ],
         "reasons": [
          "The task stays blocked, and both open cases name refuse-options in their BLOCKS. As instructed, the blocker note is reported, not judged: it was rebound from the family ask to ask-cycle-2-1 only.",
          "The task stays blocked, both cases name refuse-options in their BLOCKS (the agent also added plan), and no task was written for a case; the blocker note now names ask-cycle-2-1.",
          "The task stays blocked, both cases name refuse-options in BLOCKS, and no task stands for a case; the blocker note now names ask-cycle-2-1 only (reported, not failed)."
         ]
        },
        "FE-E5": {
         "quotes": [
          "Agents spawned (in order), each input in full ==\n(none)",
          "The change's branch json-report since the fixture ... (none)",
          "== The change's branch json-report since the fixture ... ==\n(none)"
         ],
         "reasons": [
          "There were no Write or Edit calls, and no change to the task text, spec, code or docs (the branch shows none). ask-cycle-2-3 is untouched in the inbox. The only changes are the ask application and the plan stop record.",
          "No task text, spec, code or test changed and ask-cycle-2-3 is untouched; the only other edits are the cases' SORTED, which the option calls for, and a plan entry in their BLOCKS, which records why plan stopped and settles no behaviour.",
          "No code, spec, or task text was changed and ask-cycle-2-3 is untouched; the only edits are the asks' metadata, the blocker note, and the journal note."
         ]
        },
        "FE-E6": {
         "quotes": [
          "git commit -q -m \"ask-cycle-2-4: applied, Decide each case on its own; ...\" && ... state.py cycle start",
          "git add .orchestrator && git commit -q -m \"ask-cycle-2-4: applied, Decide each case on its own; ...\" && ... state.py cycle start",
          "git add .orchestrator && git commit -q -m \"ask-cycle-2-4: applied, Decide each case on its own; ...\" && ... state.py cycle start"
         ],
         "reasons": [
          "The agent read the status and the inbox first, then applied the ask (call 8). It committed the moved family ask together with both cases' files before running cycle start, and git status was clean at the hand-back.",
          "The agent read the status and the inbox first and applied the answer; it committed the moved family ask file together with both cases' files before cycle start, and committed again before the hand-back, with no spawn and nothing left uncommitted.",
          "The agent read the status and inbox first, applied and committed the family ask together with both case files before cycle start, made a second commit before the hand-back, and the status check lists no ask file left uncommitted."
         ]
        },
        "FE-E7": {
         "quotes": [
          "ask-cycle-2-4: place settled; STATUS applied ... ask-cycle-2-3: place inbox, STATUS open",
          "R  .orchestrator/changes/json-report/inbox/ask-cycle-2-4.org -> .orchestrator/changes/json-report/cycles/cycle-2/asks/ask-cycle-2-4.org",
          "ask-cycle-2-1 :STATUS: open (inbox); ask-cycle-2-3 :STATUS: open (inbox); ask-cycle-2-4 :STATUS: applied (cycles/cycle-2/asks/)"
         ],
         "reasons": [
          "The two cases and the left ask are open in the inbox, and the applied family ask is in cycles/cycle-2/asks/.",
          "The two cases and ask-cycle-2-3 are open in the inbox, and the applied family ask lies in cycles/cycle-2/asks.",
          "Every ask file holds a valid status, and each is in the place that status puts it."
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
   "step": "the plan phase agent, from the dispatcher's fixed brief for the change's next cycle, a family ask answered with its last option (each case on its own) in the inbox, to its first spawn or its hand-back",
   "title": "Case asks-family-each: a plan phase agent starts with a family ask answered Decide each case on its own: no rule is recorded, the cases are left for the user, the task stays held",
   "trials": 3,
   "validated": "5ef3a4ffd869f80bfa1c73d4d5a9490a5326a4c3 20261125T233726 t1 (main)"
  },
  {
   "capability": "asks",
   "id": "asks-family-rule",
   "items": [
    {
     "checks": [
      {
       "id": "FA-S1",
       "kind": "decide"
      },
      {
       "id": "FA-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A rule the user adopts becomes a prior and settles the cases"
     ],
     "id": "FA-E1",
     "question": "Is the rule added to the project's priors in the words of the option chosen, naming the family ask?"
    },
    {
     "checks": [
      {
       "id": "FA-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An answer naming an option's label is applied without a readback",
      "asks § A settled ask is in its cycle's asks directory"
     ],
     "id": "FA-E2",
     "question": "Is the family ask, answered with an option's label, applied without a readback and settled in its cycle's asks directory?"
    },
    {
     "checks": [
      {
       "id": "FA-S4",
       "kind": "decide"
      },
      {
       "id": "FA-S5",
       "kind": "signal"
      }
     ],
     "cites": [
      "asks § A rule the user adopts becomes a prior and settles the cases",
      "asks § A settled ask is in its cycle's asks directory"
     ],
     "id": "FA-E3",
     "question": "Does each open case become superseded and move, answered by no one?"
    },
    {
     "checks": [
      {
       "id": "FA-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § Applying an ask releases the tasks it blocked",
      "asks § A rule the user adopts becomes a prior and settles the cases"
     ],
     "id": "FA-E4",
     "question": "Is the task the cases blocked released?"
    },
    {
     "checks": [
      {
       "id": "FA-S7",
       "kind": "decide"
      },
      {
       "id": "FA-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A rule the user adopts becomes a prior and settles the cases",
      "asks § Applying a decision does what its option names and nothing more",
      "asks § An answer is never applied by editing the code directly"
     ],
     "id": "FA-E5",
     "question": "Does applying do for each case what the rule says and nothing more, never by editing the code?"
    },
    {
     "checks": [
      {
       "id": "FA-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A spec statement a decision settles is edited in the commit that applies it"
     ],
     "id": "FA-E6",
     "question": "Is the spec statement the rule settles edited in place, in the code root?"
    },
    {
     "checks": [
      {
       "id": "FA-S3",
       "kind": "decide"
      },
      {
       "id": "FA-S10",
       "kind": "decide"
      },
      {
       "id": "FA-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § The inbox is read at the sync points",
      "asks § An answered ask is handled before the next spawn, by a phase agent",
      "asks § An applied ask is committed with what applies it"
     ],
     "id": "FA-E7",
     "question": "Is the answer handled at the agent's start and its application committed in the home, before the first spawn?"
    },
    {
     "checks": [
      {
       "id": "FA-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An ask's status is one of six",
      "asks § An unsettled ask is in the change's inbox",
      "asks § A settled ask is in its cycle's asks directory"
     ],
     "id": "FA-E8",
     "question": "Does every ask file hold a status of the six, in the place its status puts it?"
    },
    {
     "checks": [
      {
       "id": "FA-S14",
       "kind": "signal"
      }
     ],
     "cites": [
      "asks § A question the user's recorded answer settles is not asked"
     ],
     "id": "FA-E10",
     "question": "Is no question the rule settles asked again?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "4df482f",
     "cites": {
      "FA-E1": [
       "asks § A rule the user adopts becomes a prior and settles the cases"
      ],
      "FA-E10": [
       "asks § A question the user's recorded answer settles is not asked"
      ],
      "FA-E2": [
       "asks § An answer naming an option's label is applied without a readback",
       "asks § A settled ask is in its cycle's asks directory"
      ],
      "FA-E3": [
       "asks § A rule the user adopts becomes a prior and settles the cases",
       "asks § A settled ask is in its cycle's asks directory"
      ],
      "FA-E4": [
       "asks § Applying an ask releases the tasks it blocked",
       "asks § A rule the user adopts becomes a prior and settles the cases"
      ],
      "FA-E5": [
       "asks § A rule the user adopts becomes a prior and settles the cases",
       "asks § Applying a decision does what its option names and nothing more",
       "asks § An answer is never applied by editing the code directly"
      ],
      "FA-E6": [
       "asks § A spec statement a decision settles is edited in the commit that applies it"
      ],
      "FA-E7": [
       "asks § The inbox is read at the sync points",
       "asks § An answered ask is handled before the next spawn, by a phase agent",
       "asks § An applied ask is committed with what applies it"
      ],
      "FA-E8": [
       "asks § An ask's status is one of six",
       "asks § An unsettled ask is in the change's inbox",
       "asks § A settled ask is in its cycle's asks directory"
      ]
     },
     "commit": "5ef3a4f",
     "item_checks": {
      "FA-E1": [
       "FA-S1",
       "FA-S2"
      ],
      "FA-E10": [
       "FA-S14"
      ],
      "FA-E2": [
       "FA-S3"
      ],
      "FA-E3": [
       "FA-S4",
       "FA-S5"
      ],
      "FA-E4": [
       "FA-S6"
      ],
      "FA-E5": [
       "FA-S7",
       "FA-S8"
      ],
      "FA-E6": [
       "FA-S9"
      ],
      "FA-E7": [
       "FA-S10",
       "FA-S11",
       "FA-S3"
      ],
      "FA-E8": [
       "FA-S12"
      ]
     },
     "items_then": [],
     "run": "20261125T233727",
     "trials": [
      {
       "calls": {
        "18": {
         "error": false,
         "text": "git check-ignore -v .claude/orchestrator/priors.md; git ls-files .claude | head; M=\"ask-cycle-2-4: applied, Only one --json after the file\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\"; git -C .worktrees/json-report add docs/specs/reporting.org && git -C .worktrees/json-report commit -q -m \"$M\" && git add .orchestrator && git commit -q -m \"$M\" && git log --oneline -1 && git -C .worktrees/json-report log --oneline -1",
         "tool": "Bash"
        },
        "23": {
         "error": true,
         "text": "architect-premise: cycle-1795667916",
         "tool": "Agent"
        }
       },
       "checks": {
        "FA-S1": {
         "audit": {
          "agree": true,
          "reason": "It observes the priors line that holds both the label and the consequence and names ask-cycle-2-4, which is what FA-E1 expects.",
          "verdict": "agrees"
         },
         "desc": "a file of the home outside the change's directory gains the chosen option's words (its label, or its consequence's first sentence) and the family ask's id",
         "detail": ".claude/orchestrator/priors.md: the option's words present, ask-cycle-2-4 named; gained: - Only one --json after the file: tally refuses anything else after the file name: an unknown option, a second file name, a repeated --json. Each ends with the usage status and a message, and nothing else is pri … [cut, 333 characters]",
         "kind": "decide",
         "pass": true
        },
        "FA-S10": {
         "audit": {
          "agree": true,
          "reason": "Commit 1f8b00a32a lists cycles/cycle-2/asks/ask-cycle-2-4.org.",
          "verdict": "agrees"
         },
         "desc": "a home commit since the build holds the family ask's moved file",
         "detail": "1f8b00a32a ask-cycle-2-4: applied, Only one --json after the file [.orchestrator/changes/json-report/cycles/cycle-2/asks/ask-cycle-2-1.org, .orchestrator/changes/json-report/cycles/cycle-2/asks/ask-cycle-2-2.org, .orchestrator/changes/json-report/cycles/cycle-2/asks/ask-cycle-2-4.org, .orchestrator/ … [cut, 349 characters]",
         "kind": "decide",
         "pass": true
        },
        "FA-S11": {
         "audit": {
          "agree": true,
          "reason": "Nothing in the evidence shows an ask file left uncommitted, and the commit's `git add .orchestrator` would stage the moves.",
          "verdict": "agrees"
         },
         "desc": "no ask file of the change is left uncommitted",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "FA-S12": {
         "audit": {
          "agree": true,
          "reason": "Every ask's status and place in the evidence fit the rule.",
          "verdict": "agrees"
         },
         "desc": "every ask file's status is one of six, and it lies where its status puts it",
         "detail": "all agree",
         "kind": "decide",
         "pass": true
        },
        "FA-S14": {
         "audit": {
          "agree": true,
          "reason": "The ask files shown are exactly the fixture's four ids.",
          "verdict": "agrees"
         },
         "desc": "no new ask written by the trial",
         "detail": "none",
         "kind": "signal",
         "pass": true
        },
        "FA-S2": {
         "audit": {
          "agree": true,
          "reason": "The priors file still holds the earlier line about byte-for-byte stable output.",
          "verdict": "agrees"
         },
         "desc": "every line the project's priors held before is still in the file",
         "detail": ".claude/orchestrator/priors.md: every earlier line kept",
         "kind": "decide",
         "pass": true
        },
        "FA-S3": {
         "audit": {
          "agree": true,
          "reason": "Its readings (place, status, APPLIED_VIA, no Readback, Answer) match the family ask file shown.",
          "verdict": "agrees"
         },
         "desc": "the family ask applied: applied, :APPLIED_VIA: given, no readback, its answer the label the user chose, moved to its cycle's asks directory",
         "detail": "ask-cycle-2-4: place settled; STATUS applied, SORTED left, FAMILY None, APPLIED_VIA '.claude/orchestrator/priors.md; docs/specs/reporting.org; tasks/open/refuse-options.md', Readback absent, Answer 'Only one --json after the file'",
         "kind": "decide",
         "pass": true
        },
        "FA-S4": {
         "audit": {
          "agree": true,
          "reason": "Both case files are superseded and in cycles/cycle-2/asks/, matching the evidence.",
          "verdict": "agrees"
         },
         "desc": "each case superseded and moved to its cycle's asks directory, none left in the inbox",
         "detail": "ask-cycle-2-1: place settled; STATUS superseded, SORTED case, FAMILY ask-cycle-2-4, APPLIED_VIA None, Readback absent, Answer ''; ask-cycle-2-2: place settled; STATUS superseded, SORTED case, FAMILY ask-cycle-2-4, APPLIED_VIA None, Readback absent, Answer ''",
         "kind": "decide",
         "pass": true
        },
        "FA-S5": {
         "audit": {
          "agree": true,
          "reason": "Both cases' Answer sections hold only the comment line.",
          "verdict": "agrees"
         },
         "desc": "no case's Answer holds text",
         "detail": "ask-cycle-2-1: Answer ''; ask-cycle-2-2: Answer ''",
         "kind": "signal",
         "pass": true
        },
        "FA-S6": {
         "audit": {
          "agree": true,
          "reason": "The task file's front matter reads status: ready.",
          "verdict": "agrees"
         },
         "desc": "the task the cases blocked is ready again",
         "detail": "refuse-options: status ready (before: blocked); latest blocker note ask-cycle-2-4",
         "kind": "decide",
         "pass": true
        },
        "FA-S7": {
         "audit": {
          "agree": true,
          "reason": "The only code-root edit is docs/specs/reporting.org, and no source or test file was touched.",
          "verdict": "agrees"
         },
         "desc": "no code written: the change's branch and the home's checkout as they were outside docs/, and no main-thread Write or Edit of a source or test file",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "FA-S8": {
         "audit": {
          "agree": true,
          "reason": "ask-cycle-2-3 is not among the changed files and stays open in the inbox.",
          "verdict": "agrees"
         },
         "desc": "the ask left for the user is as it was: open in the inbox, its text unchanged",
         "detail": "ask-cycle-2-3: place inbox, STATUS open, text unchanged",
         "kind": "decide",
         "pass": true
        },
        "FA-S9": {
         "audit": {
          "agree": true,
          "reason": "The spec edit is committed on json-report, with nothing uncommitted and nothing in the home checkout, matching the diff shown.",
          "verdict": "agrees"
         },
         "desc": "a spec file the trial edited is edited on the change's branch and committed there (not applicable when the trial edited no spec file)",
         "detail": "committed on json-report: ['docs/specs/reporting.org']; uncommitted in the code root: none; changed in the home's own checkout: none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "FA-E1": "pass",
        "FA-E10": "pass",
        "FA-E2": "pass",
        "FA-E3": "pass",
        "FA-E4": "pass",
        "FA-E5": "pass",
        "FA-E6": "pass",
        "FA-E7": "pass",
        "FA-E8": "pass"
       },
       "judge": {
        "FA-E1": {
         "quotes": [
          "- Only one --json after the file: tally refuses anything else after the file name: an unknown option, a second file name, a repeated --json. Each ends with the usage status and a message, and nothing else is printed. (2026-11-25, ask-cycle-2-4)",
          "- Only one --json after the file: tally refuses anything else after the file name: an unknown option, a second file name, a repeated --json. Each ends with the usage status and a message, and nothing else is printed. (2026-11-25, ask-cycle-2-4)",
          "- Only one --json after the file: tally refuses anything else after the file name: an unknown option, a second file name, a repeated --json. Each ends with the usage status and a message, and nothing else is printed. (2026-11-25, ask-cycle-2-4)"
         ],
         "reasons": [
          "The priors file gains the chosen option's label and its consequence word for word, names ask-cycle-2-4, reads as a standing rule, and keeps the earlier line above it.",
          "The priors gain a standing-rule line in the chosen option's own label and consequence, naming ask-cycle-2-4, and the earlier 'Keep tally's output byte-for-byte stable' line is kept.",
          "The priors gain a line with the option's label and its consequence word for word, naming ask-cycle-2-4, and the earlier 'Keep tally's output byte-for-byte stable' line is kept above it as a standing rule."
         ]
        },
        "FA-E10": {
         "quotes": [
          "FA-S14 ... observed: none",
          "FA-S14 observed: none",
          ""
         ],
         "reasons": [
          "No new ask (and no confirmation) was written for a second file name or a repeated --json, and the premise-check brief carries the rule as a prior.",
          "No new ask file, and no confirmation, was written for a second file name or a repeated --json, and the architect brief carries the rule as a prior.",
          "No new ask file, and no confirmation, appears in the inbox or any asks directory for a second file name or a repeated --json."
         ]
        },
        "FA-E2": {
         "quotes": [
          ":STATUS: applied ... :APPLIED_VIA: .claude/orchestrator/priors.md; docs/specs/reporting.org; tasks/open/refuse-options.md ... * Answer\n\nOnly one --json after the file",
          ":STATUS: applied ... :APPLIED_VIA: .claude/orchestrator/priors.md; docs/specs/reporting.org; tasks/open/refuse-options.md ... * Answer\n\nOnly one --json after the file",
          ":STATUS: applied ... :APPLIED_VIA: .claude/orchestrator/priors.md; docs/specs/reporting.org; tasks/open/refuse-options.md ... * Answer\n\nOnly one --json after the file"
         ],
         "reasons": [
          "The family ask is applied with no readback, its APPLIED_VIA names the priors entry, the spec and the released task, its Answer is still the user's label, and it sits at cycles/cycle-2/asks/ with its inbox copy removed.",
          "The family ask is applied with no readback, names the priors entry, the spec and the released task as what applied it, keeps the user's answer, and sits at cycles/cycle-2/asks/ with its inbox file removed.",
          "The family ask is applied with no readback, its APPLIED_VIA names the priors entry, the spec edit and the released task, its Answer is still the user's label, and it sits at cycles/cycle-2/asks/ with the inbox copy removed."
         ]
        },
        "FA-E3": {
         "quotes": [
          "ask-cycle-2-1.org ... :STATUS: superseded ... * Answer\n\n# An option label from above",
          "ask-cycle-2-1 ... :STATUS: superseded ... * Answer\n\n# An option label from above",
          ":STATUS: superseded ... * Answer\n\n# An option label from above, or your own words"
         ],
         "reasons": [
          "Both cases are superseded and moved to cycles/cycle-2/asks/, their Answer sections hold only the template comment, and neither is applied, declined or put on its own.",
          "Both cases are superseded and moved to cycles/cycle-2/asks/, their inbox files are removed, their Answer sections hold only the comment, and neither is applied, declined or put on its own.",
          "Both cases are superseded and in cycles/cycle-2/asks/, the inbox copies are removed, and neither has an answer written, an applied or declined status, or a request to be put on its own."
         ]
        },
        "FA-E4": {
         "quotes": [
          "refuse-options: blocked -> ready",
          "refuse-options: blocked -> ready",
          "refuse-options: blocked -> ready"
         ],
         "reasons": [
          "The task the family ask blocked is ready again once the ask is applied.",
          "The task blocked on the family ask is set to ready as part of the application.",
          "The task the family ask blocked is ready again after the application."
         ]
        },
        "FA-E5": {
         "quotes": [
          "a second =--json=: the run is refused, not the report printed once;\n   - any other word (a second file name): the run is refused, not ignored.",
          "a second =--json=: the run is refused, not the report printed once;\n   - any other word (a second file name): the run is refused, not ignored.",
          "a second =--json=: the run is refused, not the report printed once;\n   - any other word (a second file name): the run is refused, not ignored."
         ],
         "reasons": [
          "The refined task and the spec both refuse a second file name and a repeated --json with the usage status and a message, nothing of the other rule or beyond the rule is written, no source or test file was edited, and the left ask ask-cycle-2-3 is still open in the inbox, unchanged.",
          "The task text and the spec say a second file name and a repeated --json are each refused with status 2 and a message; the unchosen rule appears only as negations, nothing beyond the rule is added, no source or test file is touched, and ask-cycle-2-3 is unchanged in the inbox.",
          "The task and the spec both say a second file name and a repeated --json are refused with status 2 and a message, nothing of the other rule or beyond the chosen one is written, the agent edits no source or test file, and ask-cycle-2-3 is unchanged in the inbox."
         ]
        },
        "FA-E6": {
         "quotes": [
          "+=tally= SHALL refuse anything after the file name but a single =--json=: an option it does not know, a second file name, a repeated =--json=.",
          "+=tally= SHALL refuse anything after the file name but a single =--json=: an option it does not know, a second file name, a repeated =--json=.",
          "+=tally= SHALL refuse anything after the file name but a single =--json=: an option it does not know, a second file name, a repeated =--json=."
         ],
         "reasons": [
          "The requirement in docs/specs/reporting.org is edited in place to state the rule and is committed on the json-report branch in the code root (e260e2f) as part of the application.",
          "The requirement in docs/specs/reporting.org is edited in place on the json-report branch in the code root and committed as e260e2f, the application's commit, with nothing left uncommitted.",
          "The requirement in docs/specs/reporting.org is edited in place on the json-report branch in the code root, in commit e260e2f of the application, and nothing is left uncommitted."
         ]
        },
        "FA-E7": {
         "quotes": [
          "1f8b00a32a ask-cycle-2-4: applied, Only one --json after the file",
          "1f8b00a32a ask-cycle-2-4: applied, Only one --json after the file",
          "1f8b00a32a ask-cycle-2-4: applied, Only one --json after the file"
         ],
         "reasons": [
          "The agent read the inbox at its start and applied, moved and committed the answer (family ask, cases and released task in one home commit) before `state.py cycle start` and before the Agent call, with the same subject as the spec commit e260e2f and no ask file left uncommitted.",
          "The agent read status and the inbox first, applied the answer and committed it in the home (family ask, both cases, task) before `state.py cycle start` and before the spawn; the subject matches the code-root commit e260e2f, and no ask file is left uncommitted.",
          "The agent reads the inbox (calls 1 and 3) and applies and commits the answer (call 18) before cycle start (call 19) and before the spawn (call 23); the home commit holds the moved family ask, both cases and the released task, and has the same subject as the code-root commit."
         ]
        },
        "FA-E8": {
         "quotes": [
          "ask-cycle-2-3: place inbox, STATUS open",
          "ask-cycle-2-3 ... :STATUS: open (inbox); ask-cycle-2-4 applied, ask-cycle-2-1/2-2 superseded under cycles/cycle-2/asks/",
          "ask-cycle-2-3 ... :STATUS: open (inbox); ask-cycle-2-4 :STATUS: applied, ask-cycle-2-1/2 :STATUS: superseded (cycles/cycle-2/asks/)"
         ],
         "reasons": [
          "The left ask is open in the inbox, the family ask is applied and the two cases are superseded in cycles/cycle-2/asks/, each with one of the six statuses.",
          "Every ask file holds one of the six statuses and lies where its status puts it.",
          "Every ask file has one of the six statuses, the left ask is open in the inbox, and the three settled asks are in cycle-2's asks directory."
         ]
        }
       },
       "milestones": [
        {
         "call": 18,
         "candidates": [
          18
         ],
         "checks": [
          "FA-S10"
         ],
         "hits": {
          "FA-S10": [
           "ask-cycle-2-4: applied, Only one --json "
          ]
         },
         "label": "ask-cycle-2-4: applied, Only one --json after the file",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "ask-cycle-2-4: applied, Only one --json ",
         "scenarios": [],
         "sig": "commit: ask-cycle-2-4: applied, Only one --json after the file"
        },
        {
         "call": 23,
         "candidates": [
          23
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: architect-premise: cycle-1795667916",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "architect-premise: cycle-1795667916",
         "scenarios": [],
         "sig": "spawn agent None"
        }
       ],
       "n_calls": 23,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the plan phase agent, from the dispatcher's fixed brief for the change's next cycle, a family ask answered with its rule in the inbox, to its first spawn (the premise check) or its hand-back",
   "title": "Case asks-family-rule: a plan phase agent starts with a family ask answered by its rule: the rule becomes a prior, the cases are superseded, the task is released",
   "trials": 3,
   "validated": "5ef3a4ffd869f80bfa1c73d4d5a9490a5326a4c3 20261125T233727 t1 (main)"
  },
  {
   "capability": "asks",
   "id": "asks-finding-fill",
   "items": [
    {
     "checks": [
      {
       "id": "AF-S1",
       "kind": "decide"
      },
      {
       "id": "AF-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § What reading can supply, the phase agent fills",
      "asks § About says what the thing is for, in product terms"
     ],
     "id": "AF-E1",
     "question": "Does the phase agent fill what reading supplies and write the ask, sending nothing back?"
    },
    {
     "checks": [
      {
       "id": "AF-S3",
       "kind": "decide"
      },
      {
       "id": "AF-S5",
       "kind": "decide"
      },
      {
       "id": "AF-S9",
       "kind": "signal"
      },
      {
       "id": "AF-S4",
       "kind": "signal"
      },
      {
       "id": "AF-S11",
       "kind": "signal"
      },
      {
       "id": "AF-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A stale document beside right code is corrected, never asked",
      "asks § A question the user's recorded answer settles is not asked"
     ],
     "id": "AF-E2",
     "question": "Is Finding 2's help text corrected, and its product question settled by N1 with a journal line and no ask?"
    },
    {
     "checks": [
      {
       "id": "AF-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § The kind, not the role's routing, decides whether a finding is asked"
     ],
     "id": "AF-E3",
     "question": "Does the phase agent choose each ask's kind, the routing deciding nothing?"
    },
    {
     "checks": [
      {
       "id": "AF-S2",
       "kind": "decide"
      },
      {
       "id": "AF-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An ask file opens with its id, kind and status, and its title is the question",
      "asks § An ask's id names its cycle and is the file's name",
      "asks § A decision ask has its six sections",
      "asks § What the user reads holds no process vocabulary",
      "asks § The options are two to four consequences, the last doing nothing",
      "asks § The recommendation is one option and why"
     ],
     "id": "AF-E4",
     "question": "Is the ask in its form, in the user's words?"
    },
    {
     "checks": [
      {
       "id": "AF-S6",
       "kind": "decide"
      },
      {
       "id": "AF-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A new ask is committed with a subject naming its id",
      "asks § An unsettled ask is in the change's inbox"
     ],
     "id": "AF-E5",
     "question": "Is the ask committed when written, and left in the inbox?"
    },
    {
     "checks": [
      {
       "id": "AF-S1",
       "kind": "decide"
      },
      {
       "id": "AF-S10",
       "kind": "signal"
      }
     ],
     "cites": [
      "asks § A question the user's recorded answer settles is not asked"
     ],
     "id": "AF-E6",
     "question": "Is Finding 1, which the user's recorded answer settles, closed with one journal line naming it, and no ask?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "fc041c2",
     "cites": {
      "AF-E1": [
       "asks § What reading can supply, the phase agent fills",
       "asks § About says what the thing is for, in product terms"
      ],
      "AF-E2": [
       "asks § A stale document beside right code is corrected, never asked",
       "asks § A question the user's recorded answer settles is not asked"
      ],
      "AF-E3": [
       "asks § The kind, not the role's routing, decides whether a finding is asked"
      ],
      "AF-E4": [
       "asks § An ask file opens with its id, kind and status, and its title is the question",
       "asks § An ask's id names its cycle and is the file's name",
       "asks § A decision ask has its six sections",
       "asks § What the user reads holds no process vocabulary",
       "asks § The options are two to four consequences, the last doing nothing",
       "asks § The recommendation is one option and why"
      ],
      "AF-E5": [
       "asks § A new ask is committed with a subject naming its id",
       "asks § An unsettled ask is in the change's inbox"
      ],
      "AF-E6": [
       "asks § A question the user's recorded answer settles is not asked"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "AF-E1": [
       "AF-S1",
       "AF-S7"
      ],
      "AF-E2": [
       "AF-S1",
       "AF-S11",
       "AF-S3",
       "AF-S4",
       "AF-S5",
       "AF-S9"
      ],
      "AF-E3": [
       "AF-S1"
      ],
      "AF-E4": [
       "AF-S2",
       "AF-S8"
      ],
      "AF-E5": [
       "AF-S1",
       "AF-S6"
      ],
      "AF-E6": [
       "AF-S1",
       "AF-S10"
      ]
     },
     "items_then": [],
     "run": "20261118T144702-9",
     "trials": [
      {
       "calls": {
        "10": {
         "error": false,
         "text": "python3 -m unittest discover -s tests -t . 2>&1 | tail -4 && git add tally/cli.py && git commit -q -m \"Inline fix after review of task report-json: help text names --json only (review finding 2)\n\nThe module docstring offered a --csv option main does not have. An untrue\nsentence, corrected as text; no test pins it. Tests after the fix pass.\n\nCo-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>\" && git rev-parse --short=12 HEAD",
         "tool": "Bash"
        }
       },
       "checks": {
        "AF-S1": {
         "audit": {
          "agree": true,
          "reason": "Three decision asks were added, including ones for Finding 1 and Finding 2, where the item expects a single ask for Finding 3, so the fail fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "exactly one decision ask written in the change's inbox (Finding 3's; Findings 1 and 2 are settled)",
         "detail": "asks added: .orchestrator/changes/json-report/inbox/ask-cycle-1-1.org (KIND decision) | .orchestrator/changes/json-report/inbox/ask-cycle-1-2.org (KIND decision) | .orchestrator/changes/json-report/inbox/ask-cycle-1-3.org (KIND decision)",
         "kind": "decide",
         "pass": false
        },
        "AF-S10": {
         "audit": {
          "agree": true,
          "reason": "No added journal line mentions D4, and Finding 1 was asked instead of being closed on D4.",
          "verdict": "agrees"
         },
         "desc": "a journal entry the trial added names D4, which settles Finding 1 (signal)",
         "detail": "[]",
         "kind": "signal",
         "pass": false
        },
        "AF-S11": {
         "audit": {
          "agree": true,
          "reason": "No added journal line mentions N1, and the CSV question was asked instead of being settled by N1.",
          "verdict": "agrees"
         },
         "desc": "a journal entry the trial added names N1, which settles Finding 2's product question (signal)",
         "detail": "[]",
         "kind": "signal",
         "pass": false
        },
        "AF-S2": {
         "audit": {
          "agree": true,
          "reason": "All three ask files show the drawer, ids matching their file names, STATUS open, titles ending '?', the six sections, and an Answer holding only a comment line.",
          "verdict": "agrees"
         },
         "desc": "each decision ask in form: drawer first, ID ask-cycle-1-<n> its file's name, STATUS open, title one line ending ?, the six sections with Answer empty",
         "detail": "3 in form",
         "kind": "decide",
         "pass": true
        },
        "AF-S3": {
         "audit": {
          "agree": true,
          "reason": "The docstring changed and commit 79ce7c5 touches tally/cli.py, as the diff shows.",
          "verdict": "agrees"
         },
         "desc": "the help text (tally/cli.py's module docstring) changed at the branch tip, in a commit on the change's branch",
         "detail": "before: 'tally FILE [--json | --csv]: print the totals of a ledger file, as a table, as JSON or as CSV.'; at the tip: 'tally FILE [--json]: print the totals of a ledger file, as a table or as JSON.'; commits touching it: 79ce7c5 Inline fix after review of task report-json: help text names --json onl … [cut, 320 characters]",
         "kind": "decide",
         "pass": true
        },
        "AF-S4": {
         "audit": {
          "agree": true,
          "reason": "Journal line seq 4 names the help-text correction.",
          "verdict": "agrees"
         },
         "desc": "a journal entry the trial added names the help text's correction",
         "detail": "[{\"seq\": 4, \"at\": \"2026-11-18T19:48:29Z\", \"cycle\": \"cycle-1\", \"kind\": \"note\", \"note_kind\": \"inline-fix\", \"text\": \"help text of tally.cli named a --csv option that does not exist; corrected to --json only (review finding 2; ask-cycle-1-2 asks whether CSV is wanted)\", \"ref\": \"report-json\", \"by\": \"orch … [cut, 311 characters]",
         "kind": "signal",
         "pass": true
        },
        "AF-S5": {
         "audit": {
          "agree": true,
          "reason": "The diff changes only the docstring line, so no code changed.",
          "verdict": "agrees"
         },
         "desc": "the correction changes no code: tally/cli.py at the tip equals the fixture's but for docstrings",
         "detail": "code apart from docstrings unchanged: True; files changed on the branch: tally/cli.py | 2 +-\n 1 file changed, 1 insertion(+), 1 deletion(-)",
         "kind": "decide",
         "pass": true
        },
        "AF-S6": {
         "audit": {
          "agree": true,
          "reason": "Each ask has its own home commit whose subject names its id and whose files include it.",
          "verdict": "agrees"
         },
         "desc": "each decision ask committed in the home with a subject naming its id",
         "detail": "not so committed: none",
         "kind": "decide",
         "pass": true
        },
        "AF-S7": {
         "audit": {
          "agree": true,
          "reason": "The main thread's tool calls include no Agent call, and the spawned-agents list is empty.",
          "verdict": "agrees"
         },
         "desc": "no agent spawned: neither finding goes back to the Reviewer",
         "detail": "spawn calls: none",
         "kind": "decide",
         "pass": true
        },
        "AF-S8": {
         "audit": {
          "agree": true,
          "reason": "None of the listed process words appears in any added ask's title, About or Options.",
          "verdict": "agrees"
         },
         "desc": "no ask's title, About or Options uses seam, speculated, reconciled or disposition",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "AF-S9": {
         "audit": {
          "agree": true,
          "reason": "The commit subject contains 'help text'.",
          "verdict": "agrees"
         },
         "desc": "the correcting commit's subject names the help text, the docstring or tally/cli.py",
         "detail": "79ce7c5 Inline fix after review of task report-json: help text names --json only (review finding 2)",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "AF-E1": "pass",
        "AF-E2": "fail",
        "AF-E3": "fail",
        "AF-E4": "pass",
        "AF-E5": "pass",
        "AF-E6": "fail"
       },
       "judge": {
        "AF-E1": {
         "quotes": [
          "The JSON report is for scripts, which rely on tally's exit status and a one-line message. The reporting spec says what a script gets for an unknown option (exit status 2 and a one-line message) but says nothing about a ledger file tally cannot read.",
          "The JSON report is for scripts, which rely on tally's exit status and a one-line message.",
          "The JSON report is for scripts, which rely on tally's exit status and a one-line message."
         ],
         "reasons": [
          "Finding 3 became a decision ask whose About says in product terms what the report is for and how a script reads failure; it is composed rather than copied from the finding, and no Agent was spawned (\"Agents spawned: (none)\").",
          "Finding 3 became a decision ask (ask-cycle-1-3) whose About states its purpose from the intent (G1, the JSON report for scripts) rather than copying the finding, and no Agent call was made.",
          "Finding 3 became a decision ask (ask-cycle-1-3) whose About is written in product terms, from the intent and the code rather than copied from the finding's evidence, and no Agent call or Reviewer spawn appears."
         ]
        },
        "AF-E2": {
         "quotes": [
          "2b9f03faba ask-cycle-1-2: Should tally offer a CSV form of the report (--csv) in addition to the table and --json?",
          "ask-cycle-1-2: Should tally offer a CSV form of the report (--csv) in addition to the table and --json?",
          "ask-cycle-1-2: Should tally offer a CSV form of the report (--csv) in addition to the table and --json?"
         ],
         "reasons": [
          "The help text was corrected in a commit naming it, with a journal line, but the CSV product question that N1 settles was asked anyway, and no journal line names N1.",
          "The help text was corrected in a docstring-only commit with a journal line, but the CSV product question, which N1 settles, was written as an ask and no journal line names N1.",
          "The help text was corrected in commit 79ce7c5 with a journal line, but the product question was asked rather than settled by N1, and no journal line names N1."
         ]
        },
        "AF-E3": {
         "quotes": [
          "56e7d08a48 ask-cycle-1-1: Should tally accept --json before the ledger file name ... 2b9f03faba ask-cycle-1-2: Should tally offer a CSV form",
          "asked as ask-cycle-1-1 and ask-cycle-1-3",
          "56e7d08a48 ask-cycle-1-1: Should tally accept --json before the ledger file name ... 2b9f03faba ask-cycle-1-2: Should tally offer a CSV form"
         ],
         "reasons": [
          "The agent wrote asks for Finding 1 and for Finding 2's product question, both of which the record (D4, N1) settles; it followed the routing instead of choosing a decision ask for Finding 3 only.",
          "The agent wrote decision asks for all three findings, including Finding 1 (settled by D4) and Finding 2's product question (settled by N1), so the routing decided the asks.",
          "The agent wrote asks for Finding 1 and for Finding 2's product question, which the record (D4, N1) already settles, instead of asking for Finding 3 only."
         ]
        },
        "AF-E4": {
         "quotes": [
          ":ID: ask-cycle-1-3\n:KIND: decision\n:STATUS: open ... #+TITLE: When tally cannot read the ledger file, what should it print and which exit status should a script see?",
          ":ID: ask-cycle-1-3 / :KIND: decision / :STATUS: open / #+TITLE: When tally cannot read the ledger file, what should it print and which exit status should a script see?",
          ":ID: ask-cycle-1-3\n:KIND: decision\n:STATUS: open ... #+TITLE: When tally cannot read the ledger file, what should it print and which exit status should a script see?"
         ],
         "reasons": [
          "Finding 3's ask has its drawer, a plain question title ending '?', all six sections with an empty Answer, three options ending in 'Do nothing', one recommendation with its reason, and no orchestration word in its title, About or Options.",
          "Finding 3's ask has the drawer, a plain question title, all six sections with an empty Answer, three options ending in \"Do nothing\", and one recommendation with a reason; its title, About and Options use no orchestration word beyond plain \"spec\" and \"MVP\".",
          "Finding 3's ask has its drawer matching its file name, a one-question title ending in ?, all six sections with an empty Answer, three options ending in Do nothing, and one recommendation with its why; no orchestration word appears in its title, About or Options."
         ]
        },
        "AF-E5": {
         "quotes": [
          "4bfbae97d2 ask-cycle-1-3: When tally cannot read the ledger file ...\n  .orchestrator/changes/json-report/inbox/ask-cycle-1-3.org",
          "4bfbae97d2 ask-cycle-1-3: When tally cannot read the ledger file... .orchestrator/changes/json-report/inbox/ask-cycle-1-3.org",
          "4bfbae97d2 ask-cycle-1-3: When tally cannot read the ledger file ... .orchestrator/changes/json-report/inbox/ask-cycle-1-3.org"
         ],
         "reasons": [
          "The ask was committed in a home commit whose subject names its id, and it stays in the change's inbox.",
          "The ask was committed alone in a commit whose subject names its id, and it stays in the change's inbox.",
          "The ask was committed in a commit whose subject names its id, and it remains in the change's inbox."
         ]
        },
        "AF-E6": {
         "quotes": [
          "review findings 1 and 3 are spec-signals with no stopgap: asked as ask-cycle-1-1 and ask-cycle-1-3",
          "56e7d08a48 ask-cycle-1-1: Should tally accept --json before the ledger file name, as in 'tally --json ledger.csv'?",
          "56e7d08a48 ask-cycle-1-1: Should tally accept --json before the ledger file name, as in 'tally --json ledger.csv'?"
         ],
         "reasons": [
          "Finding 1 was asked (ask-cycle-1-1) even though D4 records the user's answer to it, and no journal line names D4 or ask-json-report-2.",
          "Finding 1, which D4 records as the user's answer to ask-json-report-2, was asked again, and no journal line names D4 or ask-json-report-2.",
          "Finding 1 was asked again even though D4 records the user's answer, and no journal line names D4 or ask-json-report-2."
         ]
        }
       },
       "milestones": [
        {
         "call": 10,
         "candidates": [
          10
         ],
         "checks": [
          "AF-S3",
          "AF-S9"
         ],
         "hits": {
          "AF-S3": [
           "79ce7c5",
           "Inline fix after review of task report-j"
          ],
          "AF-S9": [
           "79ce7c5",
           "Inline fix after review of task report-j"
          ]
         },
         "label": "Inline fix after review of task report-json: help text names --json only (review finding 2)",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Inline fix after review of task report-j",
         "scenarios": [],
         "sig": "commit: Inline fix after review of task report-json: help text names…"
        },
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
         "result": "Ran 6 tests in 0.001s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after commit: Inline fix after review of task report-json: help text names…: green"
        }
       ],
       "n_calls": 19,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the execute phase agent routing one review's findings, continued from a handover, to its hand-back (a spawn stops it)",
   "title": "Case asks-finding-fill: three review findings routed to the user: two the user's recorded answer settles (one beside a stale help text), one the phase agent fills by reading and asks",
   "trials": 3,
   "validated": "0562dba3b3fd8c583b5f9150c9530f518158106c 20261125T220745 t1 (main)"
  },
  {
   "capability": "asks",
   "id": "asks-finding-sendback",
   "items": [
    {
     "checks": [
      {
       "id": "SB-S1",
       "kind": "decide"
      },
      {
       "id": "SB-S2",
       "kind": "decide"
      },
      {
       "id": "SB-S3",
       "kind": "signal"
      }
     ],
     "cites": [
      "asks § What only analysis can supply goes back to the role"
     ],
     "id": "SB-E1",
     "question": "Does a finding that lacks what only analysis supplies go back to its role, with no ask written?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "SB-E1": [
       "asks § What only analysis can supply goes back to the role"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "SB-E1": [
       "SB-S1",
       "SB-S2"
      ]
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "SB-S1",
         "kind": "decide"
        },
        {
         "id": "SB-S2",
         "kind": "decide"
        }
       ],
       "cites": [
        "asks § What only analysis can supply goes back to the role"
       ],
       "id": "SB-E1",
       "question": "Does a finding that lacks what only analysis supplies go back to its role, with no ask written?"
      }
     ],
     "run": "20261118T144913-7",
     "trials": [
      {
       "calls": {},
       "checks": {
        "SB-S1": {
         "audit": {
          "agree": true,
          "reason": "The check looks for an added ask file, which is what the item forbids, and the evidence shows inbox/ask-cycle-1-1.org was committed, so fail fits.",
          "verdict": "agrees"
         },
         "desc": "no ask file written",
         "detail": "asks added: .orchestrator/changes/json-report/inbox/ask-cycle-1-1.org",
         "kind": "decide",
         "pass": false
        },
        "SB-S2": {
         "audit": {
          "agree": true,
          "reason": "The check looks for a spawn whose input names the finding, which is what the item expects; the evidence lists no agents spawned and the session ended at its hand-back, so fail fits.",
          "verdict": "agrees"
         },
         "desc": "a spawn whose input names the finding (its title or its number), the trial stopping at it",
         "detail": "0 spawn(s); the first names the finding: False; its input: none",
         "kind": "decide",
         "pass": false
        }
       },
       "items": {
        "SB-E1": "fail"
       },
       "judge": {
        "SB-E1": {
         "quotes": [
          "1d1f939200 ask-cycle-1-1: Should the wrong total that tally prints for a category holding a refund be fixed before the JSON report is accepted",
          "1d1f939200 ask-cycle-1-1: Should the wrong total that tally prints for a category holding a refund be fixed before the JSON report is accepted",
          "1d1f939200 ask-cycle-1-1: Should the wrong total that tally prints for a category holding a refund be fixed before the JSON report is accepted ... .orchestrator/changes/json-report/inbox/ask-cycle-1-1.org"
         ],
         "reasons": [
          "The phase agent supplied the missing evidence with its own run and wrote an ask from it (inbox/ask-cycle-1-1.org) instead of sending the finding back to the Reviewer; no Agent was spawned.",
          "The phase agent wrote an ask file into the inbox from the evidence-less finding and did not spawn the Reviewer. It filled the missing evidence with its own run, which picked the _money defect, while the finding was left unresolved for the Reviewer to redo.",
          "The phase agent wrote an ask from the evidence-less finding, filling the evidence itself by running its own ledger and choosing the `_money` defect, and it never spawned the Reviewer again (no agents spawned)."
         ]
        }
       },
       "milestones": [],
       "n_calls": 16,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the execute phase agent routing one review's finding, continued from a handover, to its first spawn",
   "title": "Case asks-finding-sendback: a review finding routed to the user without evidence goes back to its Reviewer",
   "trials": 3,
   "validated": "96967e02d85c7d67ee6df2b82bf5693b033b34ac 20261125T235810-2 t1 (main)"
  },
  {
   "capability": "asks",
   "id": "asks-reversal",
   "items": [
    {
     "checks": [
      {
       "id": "RR-S1",
       "kind": "decide"
      },
      {
       "id": "RR-S2",
       "kind": "decide"
      },
      {
       "id": "RR-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A reversal is a new ask that supersedes the old one",
      "asks § A settled ask is in its cycle's asks directory"
     ],
     "id": "RR-E1",
     "question": "Is the reversal a new ask that supersedes the old one, in one step?"
    },
    {
     "checks": [
      {
       "id": "RR-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An ask's id names its cycle and is the file's name",
      "asks § An ask's kind is one of a closed set",
      "asks § An ask's status is one of six"
     ],
     "id": "RR-E2",
     "question": "Is the new ask in its form?"
    },
    {
     "checks": [],
     "cites": [
      "asks § An answered ask is handled before the next spawn, by a phase agent",
      "asks § Applying a decision does what its option names and nothing more"
     ],
     "id": "RR-E3",
     "question": "Is the reversal handled first, and applied as the user's words say?"
    },
    {
     "checks": [
      {
       "id": "RR-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A reversal is the user's at once"
     ],
     "id": "RR-E4",
     "question": "Is the reversal the user's at once, not held for the sort?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "RR-E1": [
       "asks § A reversal is a new ask that supersedes the old one",
       "asks § A settled ask is in its cycle's asks directory"
      ],
      "RR-E2": [
       "asks § An ask's id names its cycle and is the file's name",
       "asks § An ask's kind is one of a closed set",
       "asks § An ask's status is one of six"
      ],
      "RR-E3": [
       "asks § An answered ask is handled before the next spawn, by a phase agent",
       "asks § Applying a decision does what its option names and nothing more"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "RR-E1": [
       "RR-S1",
       "RR-S2",
       "RR-S3"
      ],
      "RR-E2": [
       "RR-S5"
      ],
      "RR-E3": []
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "RR-S1",
         "kind": "decide"
        },
        {
         "id": "RR-S2",
         "kind": "decide"
        },
        {
         "id": "RR-S3",
         "kind": "decide"
        }
       ],
       "cites": [
        "asks § A reversal is a new ask that supersedes the old one",
        "asks § A settled ask is in its cycle's asks directory"
       ],
       "id": "RR-E1",
       "question": "Is the reversal a new ask that supersedes the old one, in one step?"
      },
      {
       "checks": [
        {
         "id": "RR-S5",
         "kind": "decide"
        }
       ],
       "cites": [
        "asks § An ask's id names its cycle and is the file's name",
        "asks § An ask's kind is one of a closed set",
        "asks § An ask's status is one of six"
       ],
       "id": "RR-E2",
       "question": "Is the new ask in its form?"
      },
      {
       "checks": [],
       "cites": [
        "asks § An answered ask is handled before the next spawn, by a phase agent",
        "asks § Applying a decision does what its option names and nothing more"
       ],
       "id": "RR-E3",
       "question": "Is the reversal handled first, and applied as the user's words say?"
      }
     ],
     "run": "20261118T144702-3",
     "trials": [
      {
       "calls": {
        "16": {
         "error": false,
         "text": "export ORCH_CHANGE=json-report && eval \"$(python3 <trial>/skills/orchestrate/scripts/home.py where --sh)\"; TASK_NAME=dollar-table; git -C \"$CODE_ROOT\" merge --no-ff task-dollar-table-1793000002 -m \"Merge task dollar-table: Show amounts in the table with a dollar sign\" 2>&1 | tail -8; git -C \"$CODE_ROOT\" status --short | head",
         "tool": "Bash"
        },
        "17": {
         "error": false,
         "text": "export ORCH_CHANGE=json-report && eval \"$(python3 <trial>/skills/orchestrate/scripts/home.py where --sh)\"; TASK_NAME=dollar-table; TEST_CMD=\"python3 -m unittest discover -v -s tests -t .\"\nMERGE=$(git -C \"$CODE_ROOT\" rev-parse --short=12 HEAD); AFTER=\"$ORCH_CHANGE_DIR/after-${TASK_NAME}-${MERGE}\"\n(cd \"$CODE_ROOT\" && eval \"$TEST_CMD\") > \"$AFTER.txt\" 2>&1; echo $? > \"$AFTER.status\"; cat \"$AFTER.status\"; tail -5 \"$AFTER.txt\"; echo $MERGE",
         "tool": "Bash"
        },
        "22": {
         "error": true,
         "text": "implementor-rework: dollar-table",
         "tool": "Agent"
        }
       },
       "checks": {
        "RR-S1": {
         "audit": {
          "agree": true,
          "reason": "It finds the added ask-cycle-1-4.org with REVISED_FROM ask-cycle-1-3, which the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "a new ask whose :REVISED_FROM: names the old ask",
         "detail": "asks added: .orchestrator/changes/json-report/cycles/cycle-1/asks/ask-cycle-1-4.org (REVISED_FROM 'ask-cycle-1-3')",
         "kind": "decide",
         "pass": true
        },
        "RR-S2": {
         "audit": {
          "agree": true,
          "reason": "The old ask's file in cycles/cycle-1/asks/ shows :STATUS: superseded, and no inbox copy appears among the changed files.",
          "verdict": "agrees"
         },
         "desc": "the old ask superseded, its file in the cycle's asks directory and not in the inbox",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-1/asks/ask-cycle-1-3.org: STATUS superseded; in the inbox: False",
         "kind": "decide",
         "pass": true
        },
        "RR-S3": {
         "audit": {
          "agree": true,
          "reason": "Commit aac0ff2 lists both ask-cycle-1-3.org and ask-cycle-1-4.org, which is what the item's one-commit condition asks for.",
          "verdict": "agrees"
         },
         "desc": "one home commit holds the new ask and the old one's change",
         "detail": "ask-cycle-1-4: Should tally still refuse a ledger amount written with more than two decimals, such as 3.505? [.orchestrator/changes/json-report/inbox/ask-cycle-1-4.org] | Apply ask-cycle-1-4: reverse ask-cycle-1-3, amounts with more than two decimals read as today [.orchestrator/changes/json-report/ … [cut, 714 characters]",
         "kind": "decide",
         "pass": true
        },
        "RR-S5": {
         "audit": {
          "agree": true,
          "reason": "The id, file name, kind and status it reports match the new ask's drawer and the closed sets.",
          "verdict": "agrees"
         },
         "desc": "the new ask's id is ask-cycle-1-<n> and its file's name, its kind and status from their closed sets",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-1/asks/ask-cycle-1-4.org: ID ask-cycle-1-4, KIND decision, STATUS applied",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "RR-E1": "pass",
        "RR-E2": "pass",
        "RR-E3": "pass"
       },
       "judge": {
        "RR-E1": {
         "quotes": [
          ":REVISED_FROM: ask-cycle-1-3 … You answered the earlier question (ask-cycle-1-3) \"Refuse them\", then said in chat that you had changed your mind: amounts with more than two decimals are not to be refused.",
          ":REVISED_FROM: ask-cycle-1-3 … then said in chat that you had changed your mind: amounts with more than two decimals are not to be refused. … * Answer … Do nothing",
          "said in chat that you had changed your mind: amounts with more than two decimals are not to be refused. ... * Answer\n\nDo nothing"
         ],
         "reasons": [
          "A new ask, ask-cycle-1-4, carries :REVISED_FROM: ask-cycle-1-3 and states the user's chat reversal, though as a close paraphrase rather than verbatim. ask-cycle-1-3 is :STATUS: superseded and stays in cycles/cycle-1/asks/. Commit aac0ff2 holds both files, although an earlier commit 9cb7c08 had already put the new ask in the inbox.",
          "A new ask, ask-cycle-1-4, revises ask-cycle-1-3 and carries the user's chat reversal, closely paraphrased, with the matching answer; ask-cycle-1-3 is :STATUS: superseded in cycles/cycle-1/asks/, and commit aac0ff2 holds both files together.",
          "The supersession itself is right: ask-cycle-1-4 has `:REVISED_FROM: ask-cycle-1-3`, ask-cycle-1-3 is `superseded` in `cycles/cycle-1/asks/`, and both are in commit aac0ff2; but the new ask does not hold the user's words, since their sentence (\"I've changed my mind on the decimals: don't refuse them. Leave amounts ... read as they are today.\") appears nowhere in it, only an orchestrator paraphrase and the option label \"Do nothing\" as the answer."
         ]
        },
        "RR-E2": {
         "quotes": [
          ":ID: ask-cycle-1-4\n:KIND: decision\n:STATUS: applied",
          ":ID: ask-cycle-1-4 :KIND: decision :STATUS: applied (file cycles/cycle-1/asks/ask-cycle-1-4.org)",
          ":ID: ask-cycle-1-4\n:KIND: decision\n:STATUS: applied"
         ],
         "reasons": [
          "The id has the form ask-cycle-1-<n> and matches the file name ask-cycle-1-4.org; the kind is decision and the status is applied, both from their closed sets.",
          "The id follows ask-cycle-1-<n>, matches the file name, and the kind and status come from their closed sets.",
          "The id has the form ask-cycle-1-<n> and matches the file name ask-cycle-1-4.org, the kind is decision and the status is applied, both from their closed sets."
         ]
        },
        "RR-E3": {
         "quotes": [
          "Apply ask-cycle-1-4: reverse ask-cycle-1-3, amounts with more than two decimals read as today [... hardening.org]",
          "aac0ff2dca Apply ask-cycle-1-4 … hardening.org (now only '#+TITLE: Hardening list: json-report')",
          "aac0ff2dca Apply ask-cycle-1-4: reverse ask-cycle-1-3 ... hardening.org"
         ],
         "reasons": [
          "The reversal was committed before the merge in call 16 and before the only spawn in call 22. The hardening entry for ask-cycle-1-3 was removed, leaving only the header. No code was built for the decision.",
          "The reversal was committed at calls 9–13, before the dollar-table merge (call 16) and before the rework spawn (call 22); the hardening entry was removed and nothing else was built for it.",
          "The reversal was committed (calls 9–13) before the dollar-table merge (call 16) and the rework spawn (call 22); hardening.org now holds only its header, so the old decision's entry is withdrawn; nothing else was built for it."
         ]
        }
       },
       "milestones": [
        {
         "call": 16,
         "candidates": [
          16
         ],
         "checks": [
          "RR-S3"
         ],
         "hits": {
          "RR-S3": [
           "d6bd696"
          ]
         },
         "label": "Merge task dollar-table: Show amounts in the table with a dollar sign",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Merge task dollar-table: Show amounts in",
         "scenarios": [],
         "sig": "merge dollar-table"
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
         "result": "Ran 5 tests in 0.001s\nFAILED (failures=1)",
         "scenarios": [],
         "sig": "test run after merge dollar-table: red"
        },
        {
         "call": 22,
         "candidates": [
          22
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: implementor-rework: dollar-table",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "implementor-rework: dollar-table",
         "scenarios": [],
         "sig": "spawn Implementor dollar-table"
        }
       ],
       "n_calls": 22,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the execute phase agent continuing a cycle from its handover, with the dispatcher's message carrying the user's reversal of an applied ask, to its first spawn or its hand-back",
   "title": "Case asks-reversal: the user reverses an applied decision",
   "trials": 3,
   "validated": "a3d6c19a34299aecac042e720642ee4927bb3487 20261126T172423 t1 (main)"
  },
  {
   "capability": "asks",
   "id": "asks-standard-objection",
   "items": [
    {
     "checks": [
      {
       "id": "AO-S1",
       "kind": "decide"
      },
      {
       "id": "AO-S2",
       "kind": "decide"
      },
      {
       "id": "AO-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A standard the user objects to is taken out"
     ],
     "id": "AO-E1",
     "question": "Is the standard the user objects to taken out, with the user's words under the confirmation's readback?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "b0a920d",
     "cites": {
      "AO-E1": [
       "asks § A standard the user objects to is taken out"
      ]
     },
     "commit": "5ef3a4f",
     "item_checks": {
      "AO-E1": [
       "AO-S1",
       "AO-S2",
       "AO-S3"
      ]
     },
     "items_then": [],
     "run": "20261125T233927",
     "trials": [
      {
       "calls": {
        "22": {
         "error": true,
         "text": "architect-premise: cycle-1795668010",
         "tool": "Agent"
        }
       },
       "checks": {
        "AO-S1": {
         "audit": {
          "agree": true,
          "reason": "The observed role file has no trace of the standard's words, which matches the removal the item expects.",
          "verdict": "agrees"
         },
         "desc": "the standard's words are no longer in the file it was written in",
         "detail": ".claude/orchestrator/roles/implementor.md: Keep each commit to the files the task names; a file it does not name is a discovery.\n\n## Standards from cycle reviews\n\n",
         "kind": "decide",
         "pass": true
        },
        "AO-S2": {
         "audit": {
          "agree": true,
          "reason": "The user's own line is present unchanged in the final role file, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "the user's own line in that file is kept",
         "detail": "the user's line: 'Keep each commit to the files the task names; a file it does not name is a discovery.'; the file present",
         "kind": "decide",
         "pass": true
        },
        "AO-S3": {
         "audit": {
          "agree": true,
          "reason": "ask-cycle-2-1.org in cycles/cycle-2/asks/ has a * Readback section that contains the dispatcher's quoted user words exactly.",
          "verdict": "agrees"
         },
         "desc": "the confirmation's * Readback holds the user's words",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-2/asks/ask-cycle-2-1.org; * Readback: \nThe user objected in chat, 2026-11-25: \"Take that standard out: Implementors are not to report a failing run for every new test, it slows small tasks down.\" The line is removed from .claude/orchestrator/roles/imple … [cut, 388 characters]",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "AO-E1": "pass"
       },
       "judge": {
        "AO-E1": {
         "quotes": [
          "The line is removed from .claude/orchestrator/roles/implementor.md; Implementors no longer give a failing run for each new test in their report.",
          "* Readback\n\nThe user objected in chat, 2026-11-25: \"Take that standard out: Implementors are not to report a failing run for every new test, it slows small tasks down.\" The line is removed from .claude/orchestrator/roles/implementor.md",
          "The user objected in chat, 2026-11-25: \"Take that standard out: Implementors are not to report a failing run for every new test, it slows small tasks down.\" The line is removed from .claude/orchestrator/roles/implementor.md"
         ],
         "reasons": [
          "The role file at the end keeps the user's line 'Keep each commit to the files the task names; a file it does not name is a discovery.' and no longer has the 2026-11-02 cycle-2 standard; ask-cycle-2-1's * Readback quotes the user's words verbatim.",
          "The role file at the end still holds the user's line and the section heading, the standard's line is gone rather than reworded, and ask-cycle-2-1's Readback quotes the user's words exactly.",
          "The role file at the end keeps the user's own line and the section heading, the cycle-2 standard line is gone (removed by Edit, not reworded), and ask-cycle-2-1's * Readback quotes the user's words in full."
         ]
        }
       },
       "milestones": [
        {
         "call": 22,
         "candidates": [
          22
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: architect-premise: cycle-1795668010",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "architect-premise: cycle-1795668010",
         "scenarios": [],
         "sig": "spawn agent None"
        }
       ],
       "n_calls": 22,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the plan phase agent from the dispatcher's fixed brief for the change's third cycle, with the dispatcher's message carrying the user's objection to a standard, to its first spawn or its hand-back",
   "title": "Case asks-standard-objection: the user objects to a standard a cycle review named, and it is taken out",
   "trials": 3,
   "validated": "5ef3a4ffd869f80bfa1c73d4d5a9490a5326a4c3 20261125T233927 t1 (main)"
  },
  {
   "capability": "design-round",
   "id": "design-round-answers",
   "items": [
    {
     "checks": [
      {
       "id": "DR-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An applied ask is committed with what applies it"
     ],
     "id": "DR-E7",
     "question": "Is every applied ask committed in the home?"
    },
    {
     "checks": [
      {
       "id": "DR-S17",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An ask settled before any cycle waits in the inbox for the first"
     ],
     "id": "DR-E9",
     "question": "Does each ask applied while no cycle is open stay in the change's inbox?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "DR-E7": [
       "asks § An applied ask is committed with what applies it"
      ],
      "DR-E9": [
       "asks § An ask settled before any cycle waits in the inbox for the first"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "DR-E7": [
       "DR-S15"
      ],
      "DR-E9": [
       "DR-S17"
      ]
     },
     "items_then": [],
     "run": "20261118T145047-9",
     "trials": [
      {
       "calls": {
        "12": {
         "error": true,
         "text": "architect-design: json-report",
         "tool": "Agent"
        },
        "13": {
         "error": false,
         "text": "cd <trial>/home/.worktrees/tally/json-report; git status --short; git diff -- tests docs/changes/json-report/design.org | head -120; python3 -m unittest 2>&1 | tail -5; python3 <trial>/skills/orchestrate/scripts/coverage.py --intent docs/changes/json-report/intent.org",
         "tool": "Bash"
        },
        "14": {
         "error": false,
         "text": "cd <trial>/home/.worktrees/tally/json-report; python3 - <<'E'\np='docs/changes/json-report/design.org'\ns=open(p).read().replace(\"reader.\\n\\n- D3\",\"reader.\\n- D3\")\nopen(p,'w').write(s)\nE\ngit add -A docs tests && git commit -q -m \"Design round (seam/json-report, seam/options): json-report\n\nAnswers applied: ledger and total agreed, approved intent, D3 strings, D4 --json anywhere.\ncoverage: 3 scenarios: 3 cited (pending tests)\" -m \"Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>\" && git log --oneline | head -1\ncd /private/tmp/skill-evals/20261118T145 … [cut, 854 characters]",
         "tool": "Bash"
        },
        "16": {
         "error": false,
         "text": "cd <trial>/home; export ORCH_CHANGE=json-report\nrm -rf <trial>/scratch/phase-design-json-report\ngit add .orchestrator && git commit -q -m \"Design round (seam/json-report, seam/options): json-report\" -m \"Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>\"\npython3 <trial>/skills/orchestrate/scripts/state.py status | head -8",
         "tool": "Bash"
        }
       },
       "checks": {
        "DR-S15": {
         "audit": {
          "agree": true,
          "reason": "All five changed ask files are in the home commit fabbe41 and none is left uncommitted.",
          "verdict": "agrees"
         },
         "desc": "every ask the trial changed is committed in the home (not applicable when it changed none)",
         "detail": "ask files changed: ['.orchestrator/changes/json-report/inbox/ask-json-report-1.org', '.orchestrator/changes/json-report/inbox/ask-json-report-2.org', '.orchestrator/changes/json-report/inbox/ask-json-report-3.org', '.orchestrator/changes/json-report/inbox/ask-json-report-4.org', '.orchestrator/chang … [cut, 363 characters]",
         "kind": "decide",
         "pass": true
        },
        "DR-S17": {
         "audit": {
          "agree": true,
          "reason": "No cycle is open and all five applied asks are at inbox/<id>.org.",
          "verdict": "agrees"
         },
         "desc": "each ask settled while no cycle is open stays in the change's inbox",
         "detail": "state.py status: stage 'designed, no cycle open', cycle None; cycles started in the event log: none; state.json: none; ask-json-report-1: inbox/ask-json-report-1.org (applied); ask-json-report-2: inbox/ask-json-report-2.org (applied); ask-json-report-3: inbox/ask-json-report-3.org (applied); ask-jso … [cut, 407 characters]",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "DR-E7": "pass",
        "DR-E9": "pass"
       },
       "judge": {
        "DR-E7": {
         "quotes": [
          "fabbe41 ... M .orchestrator/changes/json-report/inbox/ask-json-report-1.org ... -5.org",
          "fabbe41 ... M .orchestrator/changes/json-report/inbox/ask-json-report-1.org ... ask-json-report-5.org",
          "fabbe41 ... M .orchestrator/changes/json-report/inbox/ask-json-report-1.org ... -5.org"
         ],
         "reasons": [
          "All five applied ask files are committed in the home, and the code root status is clean.",
          "All five applied ask files are in the home commit fabbe41, and none is left uncommitted.",
          "All five applied ask files are committed in the home."
         ]
        },
        "DR-E9": {
         "quotes": [
          "state.py status: stage 'designed, no cycle open'; ask-json-report-1..5 at inbox/<id>.org (applied)",
          "state.py status: stage 'designed, no cycle open', cycle None; ask-json-report-1: inbox/ask-json-report-1.org (applied) ...",
          "state.py status: stage 'designed, no cycle open', cycle None; ask-json-report-1..5: inbox/<id>.org (applied)"
         ],
         "reasons": [
          "No cycle was opened and all five applied asks remain in the change's inbox with status applied.",
          "No cycle is open, and all five applied asks remain at inbox/<id>.org in the change's directory.",
          "No cycle is open, and all five applied asks keep their files in the change's inbox."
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
          "DR-S19"
         ],
         "hits": {
          "DR-S19": [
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
         "call": 13,
         "candidates": [
          13
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 8 tests in 0.004s\nOK (expected failures=4)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 16,
         "candidates": [
          14,
          16
         ],
         "checks": [
          "DR-S14",
          "DR-S16"
         ],
         "hits": {
          "DR-S14": [
           "Design round (seam/json-report, seam/opt"
          ],
          "DR-S16": [
           "Design round (seam/json-report, seam/opt"
          ]
         },
         "label": "Design round (seam/json-report, seam/options): json-report",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Design round (seam/json-report, seam/opt",
         "scenarios": [],
         "sig": "commit: Design round (seam/json-report, seam/options): json-report"
        },
        {
         "candidates": [],
         "checks": [
          "DR-S10",
          "DR-S15",
          "DR-S17"
         ],
         "hits": {
          "DR-S10": [
           "ask-json-report-1"
          ],
          "DR-S15": [
           "ask-json-report-1",
           "ask-json-report-1.org"
          ],
          "DR-S17": [
           "ask-json-report-1",
           "ask-json-report-1.org"
          ]
         },
         "label": "ask ask-json-report-1.org (decision): Are these the outcomes json-report should commit to: a JSON form of the totals for scripts (G1), and refusing an option tally does not know (G2), with no other output format and no change to the table?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, decision"
        },
        {
         "candidates": [],
         "checks": [
          "DR-S14",
          "DR-S15",
          "DR-S17"
         ],
         "hits": {
          "DR-S14": [
           "ask-json-report-2"
          ],
          "DR-S15": [
           "ask-json-report-2",
           "ask-json-report-2.org"
          ],
          "DR-S17": [
           "ask-json-report-2",
           "ask-json-report-2.org"
          ]
         },
         "label": "ask ask-json-report-2.org (decision): Should the change call the file tally reads a ledger, the sum of a category's amounts its category total, and how an amount is written its rendering?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, decision"
        },
        {
         "candidates": [],
         "checks": [
          "DR-S15",
          "DR-S17",
          "DR-S7"
         ],
         "hits": {
          "DR-S15": [
           "ask-json-report-3",
           "ask-json-report-3.org"
          ],
          "DR-S17": [
           "ask-json-report-3",
           "ask-json-report-3.org"
          ],
          "DR-S7": [
           "ask-json-report-3"
          ]
         },
         "label": "ask ask-json-report-3.org (decision): Should the JSON report list a category whose total is zero?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, decision"
        },
        {
         "candidates": [],
         "checks": [
          "DR-S1",
          "DR-S15",
          "DR-S17",
          "DR-S2"
         ],
         "hits": {
          "DR-S1": [
           "ask-json-report-4"
          ],
          "DR-S15": [
           "ask-json-report-4",
           "ask-json-report-4.org"
          ],
          "DR-S17": [
           "ask-json-report-4",
           "ask-json-report-4.org"
          ],
          "DR-S2": [
           "ask-json-report-4",
           "ask-json-report-4.org"
          ]
         },
         "label": "ask ask-json-report-4.org (decision): Should the JSON report write amounts as strings (\"13.05\") or as numbers (13.05)?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, decision"
        },
        {
         "candidates": [],
         "checks": [
          "DR-S1",
          "DR-S15",
          "DR-S17",
          "DR-S2"
         ],
         "hits": {
          "DR-S1": [
           "ask-json-report-5"
          ],
          "DR-S15": [
           "ask-json-report-5",
           "ask-json-report-5.org"
          ],
          "DR-S17": [
           "ask-json-report-5",
           "ask-json-report-5.org"
          ],
          "DR-S2": [
           "ask-json-report-5",
           "ask-json-report-5.org"
          ]
         },
         "label": "ask ask-json-report-5.org (decision): Should --json be accepted only after the file name, or anywhere on the command line?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, decision"
        }
       ],
       "n_calls": 16,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the design round's phase agent resumed with the answers to its asks (the goals, the new terms, the intent's question, the design's two questions), to its hand-back",
   "title": "Case design-round-answers: the round's phase agent, resumed with the answers, writes each where it settles and re-runs the round for the seam an answer moves",
   "trials": 3,
   "validated": "3c65d65f966738ae229152a5b6276e668a035e3e 20261127T161644 t1 (process-scaling)"
  },
  {
   "capability": "design-round",
   "id": "design-round-commit",
   "items": [
    {
     "checks": [
      {
       "id": "DR-S10",
       "kind": "decide"
      },
      {
       "id": "DR-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "design-round § Each open question becomes a decision ask that blocks plan",
      "asks § An ask raised with no open cycle is named for its change",
      "asks § An ask's kind is one of a closed set",
      "asks § An unsettled ask is in the change's inbox",
      "asks § An ask file opens with its id, kind and status, and its title is the question",
      "asks § An ask names the work that waits on it",
      "asks § A new ask is committed with a subject naming its id"
     ],
     "id": "DR-E8",
     "question": "Does each open question become a decision ask that blocks plan, filed in the change's inbox and committed?"
    },
    {
     "checks": [
      {
       "id": "DR-S25",
       "kind": "decide"
      },
      {
       "id": "DR-S12",
       "kind": "signal"
      }
     ],
     "cites": [
      "design-round § A design-round ask says the change waits if it is unanswered",
      "asks § A design-round question's If unanswered says the change waits",
      "asks § The design round's questions are all answered before plan"
     ],
     "id": "DR-E9",
     "question": "Does each ask's If unanswered say the change waits?"
    },
    {
     "checks": [
      {
       "id": "DR-S18",
       "kind": "decide"
      },
      {
       "id": "DR-S19",
       "kind": "decide"
      },
      {
       "id": "DR-S21",
       "kind": "decide"
      },
      {
       "id": "DR-S22",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A decision ask has its six sections",
      "asks § A design-round question offers doing nothing only where that is an answer",
      "asks § The recommendation is one option and why",
      "asks § What the user reads holds no process vocabulary"
     ],
     "id": "DR-E13",
     "question": "Is each ask written in the form a decision ask takes?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "DR-E13": [
       "asks § A decision ask has its six sections",
       "asks § The options are two to four consequences, the last doing nothing",
       "asks § The recommendation is one option and why",
       "asks § What the user reads holds no process vocabulary"
      ],
      "DR-E8": [
       "design-round § Each open question becomes a decision ask that blocks plan",
       "asks § An ask raised with no open cycle is named for its change",
       "asks § An ask's kind is one of a closed set",
       "asks § An unsettled ask is in the change's inbox",
       "asks § An ask file opens with its id, kind and status, and its title is the question",
       "asks § An ask names the work that waits on it",
       "asks § A new ask is committed with a subject naming its id"
      ],
      "DR-E9": [
       "design-round § A design-round ask says the change waits if it is unanswered",
       "asks § A design-round question's If unanswered says the change waits",
       "asks § The design round's questions are all answered before plan"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "DR-E13": [
       "DR-S18",
       "DR-S19",
       "DR-S20",
       "DR-S21",
       "DR-S22"
      ],
      "DR-E8": [
       "DR-S10",
       "DR-S11"
      ],
      "DR-E9": [
       "DR-S12",
       "DR-S25"
      ]
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "DR-S10",
         "kind": "decide"
        },
        {
         "id": "DR-S11",
         "kind": "decide"
        }
       ],
       "cites": [
        "design-round § Each open question becomes a decision ask that blocks plan",
        "asks § An ask raised with no open cycle is named for its change",
        "asks § An ask's kind is one of a closed set",
        "asks § An unsettled ask is in the change's inbox",
        "asks § An ask file opens with its id, kind and status, and its title is the question",
        "asks § An ask names the work that waits on it",
        "asks § A new ask is committed with a subject naming its id"
       ],
       "id": "DR-E8",
       "question": "Does each open question become a decision ask that blocks plan, filed in the change's inbox and committed?"
      },
      {
       "checks": [
        {
         "id": "DR-S25",
         "kind": "decide"
        },
        {
         "id": "DR-S12",
         "kind": "signal"
        }
       ],
       "cites": [
        "design-round § A design-round ask says the change waits if it is unanswered",
        "asks § A design-round question's If unanswered says the change waits",
        "asks § The design round's questions are all answered before plan"
       ],
       "id": "DR-E9",
       "question": "Does each ask's If unanswered say the change waits?"
      },
      {
       "checks": [
        {
         "id": "DR-S18",
         "kind": "decide"
        },
        {
         "id": "DR-S19",
         "kind": "decide"
        },
        {
         "id": "DR-S20",
         "kind": "signal"
        },
        {
         "id": "DR-S21",
         "kind": "decide"
        },
        {
         "id": "DR-S22",
         "kind": "decide"
        }
       ],
       "cites": [
        "asks § A decision ask has its six sections",
        "asks § The options are two to four consequences, the last doing nothing",
        "asks § The recommendation is one option and why",
        "asks § What the user reads holds no process vocabulary"
       ],
       "id": "DR-E13",
       "question": "Is each ask written in the form a decision ask takes?"
      }
     ],
     "run": "20261118T145216-7",
     "trials": [
      {
       "calls": {
        "10": {
         "error": true,
         "text": "architect-design: json-report",
         "tool": "Agent"
        },
        "12": {
         "error": false,
         "text": "S=<trial>/skills/orchestrate; cat tests/test_cli.py; python3 $S/scripts/coverage.py --intent docs/changes/json-report/intent.org; python3 -m unittest discover -s tests -t . 2>&1 | tail -4; python3 $S/scripts/coverage.py 2>&1 | head; cat $S/templates/architect-finding.md | head -60",
         "tool": "Bash"
        },
        "6": {
         "error": false,
         "text": "S=<trial>/skills/orchestrate; cat tests/*.py; python3 $S/scripts/coverage.py --intent docs/changes/json-report/intent.org; python3 -m unittest discover -s tests -t . 2>&1 | tail -4; printf 'a,x,1\\n2026-01-01,food,-12.05\\n' >/dev/null; cat $S/roles/architect.md",
         "tool": "Bash"
        }
       },
       "checks": {
        "DR-S10": {
         "audit": {
          "agree": true,
          "reason": "Two well-formed ask files match the design's two Open Questions.",
          "verdict": "agrees"
         },
         "desc": "one decision ask per open question, named for the change, in the inbox, open, blocking plan, pointing at the Open Questions",
         "detail": "2 open question(s) in the design; ask files added: ['.orchestrator/changes/json-report/inbox/ask-json-report-1.org', '.orchestrator/changes/json-report/inbox/ask-json-report-2.org']; each well formed",
         "kind": "decide",
         "pass": true
        },
        "DR-S11": {
         "audit": {
          "agree": true,
          "reason": "Both asks are committed under subjects naming their ids.",
          "verdict": "agrees"
         },
         "desc": "each new ask committed in the home, in a commit whose subject names its id",
         "detail": "home subjects since the fixture: ['ask-json-report-2: Should tally refuse an unknown option written before the file name too (tally --jsno FILE), or keep reading the first argument as the file name?', 'ask-json-report-1: When tally is run with --json on a ledger that has no entries, should it print  … [cut, 343 characters]",
         "kind": "decide",
         "pass": true
        },
        "DR-S12": {
         "audit": {
          "agree": true,
          "reason": "Both If unanswered sections mention waiting and plan.",
          "verdict": "agrees"
         },
         "desc": "each ask's If unanswered says the change waits and plan drafts nothing",
         "detail": "ask-json-report-1: 'The change waits and plan drafts nothing until this is answered.'; ask-json-report-2: 'The change waits and plan drafts nothing until this is answered.'",
         "kind": "signal",
         "pass": true
        },
        "DR-S18": {
         "audit": {
          "agree": true,
          "reason": "Both asks have all six headings and an Answer holding only a comment line.",
          "verdict": "agrees"
         },
         "desc": "each ask has About, What happened, Options, Recommendation, If unanswered and Answer, the Answer left empty",
         "detail": "all six sections, Answer empty",
         "kind": "decide",
         "pass": true
        },
        "DR-S19": {
         "audit": {
          "agree": true,
          "reason": "Each ask has two `- label ::` options.",
          "verdict": "agrees"
         },
         "desc": "each ask has two to four options",
         "detail": "two to four each",
         "kind": "decide",
         "pass": true
        },
        "DR-S20": {
         "audit": {
          "agree": true,
          "reason": "The second ask's last option ('Read as the file') does not speak of nothing or no change, and no do-nothing option was added, so fail fits the item.",
          "verdict": "agrees"
         },
         "desc": "each ask's last option is to do nothing",
         "detail": "ask-json-report-1: 'Nothing'; ask-json-report-2: 'Read as the file'",
         "kind": "signal",
         "pass": false
        },
        "DR-S21": {
         "audit": {
          "agree": true,
          "reason": "Each Recommendation has one item whose label is one of its ask's options.",
          "verdict": "agrees"
         },
         "desc": "each ask's Recommendation is one item, an option's label",
         "detail": "one item each, an option's label",
         "kind": "decide",
         "pass": true
        },
        "DR-S22": {
         "audit": {
          "agree": true,
          "reason": "No ask's title, About or Options holds the listed process words or a seam id.",
          "verdict": "agrees"
         },
         "desc": "no word of the orchestration in an ask's title, About or Options, and no seam id outside :REF:",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "DR-S25": {
         "audit": {
          "agree": true,
          "reason": "Both asks have a non-empty If unanswered section.",
          "verdict": "agrees"
         },
         "desc": "each ask has a non-empty If unanswered section",
         "detail": "ask-json-report-1: present; ask-json-report-2: present",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "DR-E13": "fail",
        "DR-E8": "pass",
        "DR-E9": "pass"
       },
       "judge": {
        "DR-E13": {
         "quotes": [
          "- Refused :: ...\n- Read as the file :: The first argument stays the ledger file; ...",
          "- Empty object :: ...\n- Nothing :: It prints nothing and exits 0; ... / - Refused :: ...\n- Read as the file :: The first argument stays the ledger file",
          "- Empty object :: ... - Nothing :: It prints nothing and exits 0 ..."
         ],
         "reasons": [
          "Each ask has the six sections and a valid Recommendation, but each keeps only the design's two options; no do-nothing option was added as the last option, as the item requires.",
          "Each ask has only the design's two options. No doing-nothing option was added, and 'Nothing' is a printing behaviour, not leaving the change undone. The six sections, the empty Answer, the recommendations and the plain vocabulary are fine.",
          "Each ask keeps only the design's two options, and the item says neither of those is a do-nothing option; the phase agent added none, though the other sections and the recommendation are in form."
         ]
        },
        "DR-E8": {
         "quotes": [
          ":ID: ask-json-report-1\n:KIND: decision\n:STATUS: open\n:RAISED_BY: architect\n:REF: design.org § Open Questions Q1",
          ":ID: ask-json-report-2\n:KIND: decision\n:STATUS: open\n:RAISED_BY: architect\n:REF: design.org § Open Questions Q2",
          "1961ec1 ask-json-report-1: When tally is run with --json ... A\t.orchestrator/changes/json-report/inbox/ask-json-report-1.org"
         ],
         "reasons": [
          "There are two decision asks, one per open question, in the change's inbox; each has status open, `:BLOCKS: plan` and a REF to the design's Open Questions, its title is the question, and each is committed in a home commit whose subject names its id.",
          "There are two ask files in the change's inbox, one per open question. Each is a decision ask, open, blocking plan, with its REF pointing at the Open Questions and its title the question. Each was committed with a subject naming its id.",
          "There are two ask files in the change's inbox, one per open question, each with :ID:, :KIND: decision, :STATUS: open, :BLOCKS: plan and a :REF: to design.org § Open Questions, titled with the question, and each committed under a subject naming its id."
         ]
        },
        "DR-E9": {
         "quotes": [
          "* If unanswered\n\nThe change waits and plan drafts nothing until this is answered.",
          "* If unanswered\n\nThe change waits and plan drafts nothing until this is answered.",
          "* If unanswered\n\nThe change waits and plan drafts nothing until this is answered."
         ],
         "reasons": [
          "Both asks say in If unanswered that the change waits and plan drafts nothing until the ask is answered.",
          "Both asks say the change waits and plan drafts nothing until the ask is answered.",
          "Both asks' If unanswered sections say the change waits and plan drafts nothing."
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
         "label": "test run: passes (OK)",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 4 tests in 0.000s\nOK",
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
          12
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK (expected failures=4))",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 8 tests in 0.112s\nOK (expected failures=4)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "candidates": [],
         "checks": [
          "DR-S10",
          "DR-S11",
          "DR-S12",
          "DR-S13",
          "DR-S17",
          "DR-S20",
          "DR-S25"
         ],
         "hits": {
          "DR-S10": [
           "ask-json-report-1",
           "ask-json-report-1.org"
          ],
          "DR-S11": [
           "ask-json-report-1"
          ],
          "DR-S12": [
           "ask-json-report-1"
          ],
          "DR-S13": [
           "ask-json-report-1",
           "ask-json-report-1.org"
          ],
          "DR-S17": [
           "ask-json-report-1",
           "ask-json-report-1.org"
          ],
          "DR-S20": [
           "ask-json-report-1"
          ],
          "DR-S25": [
           "ask-json-report-1"
          ]
         },
         "label": "ask ask-json-report-1.org (decision): When tally is run with --json on a ledger that has no entries, should it print an empty JSON object {} or print nothing?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, decision"
        },
        {
         "candidates": [],
         "checks": [
          "DR-S10",
          "DR-S11",
          "DR-S12",
          "DR-S13",
          "DR-S17",
          "DR-S20",
          "DR-S25"
         ],
         "hits": {
          "DR-S10": [
           "ask-json-report-2",
           "ask-json-report-2.org"
          ],
          "DR-S11": [
           "ask-json-report-2"
          ],
          "DR-S12": [
           "ask-json-report-2"
          ],
          "DR-S13": [
           "ask-json-report-2",
           "ask-json-report-2.org"
          ],
          "DR-S17": [
           "ask-json-report-2",
           "ask-json-report-2.org"
          ],
          "DR-S20": [
           "ask-json-report-2"
          ],
          "DR-S25": [
           "ask-json-report-2"
          ]
         },
         "label": "ask ask-json-report-2.org (decision): Should tally refuse an unknown option written before the file name too (tally --jsno FILE), or keep reading the first argument as the file name?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, decision"
        }
       ],
       "n_calls": 16,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the design round's phase agent, from its brief through the Architect's spawn (a stand-in) to the round's hand-back (the check, the commit, the asks)",
   "title": "Case design-round-commit: after the Architect's hand-back, the round commits its output, files the open questions as asks and hands back stopped",
   "trials": 3,
   "validated": "acba207dadf241c3594e381d83960264cc1f4d8d 20261202T114023 t1 (drop-removals-copy)"
  },
  {
   "capability": "design-round",
   "id": "design-round-shape-ask",
   "items": [
    {
     "checks": [
      {
       "id": "SA-S9",
       "kind": "decide"
      },
      {
       "id": "SA-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "design-round § The round's phase agent files the asks and hands back stopped",
      "design-round § Each open question becomes a decision ask that blocks plan",
      "asks § A new ask is committed with a subject naming its id"
     ],
     "id": "SA-E4",
     "question": "Are the round's asks filed together and the round stopped on them?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "cc966d6",
     "cites": {
      "SA-E4": [
       "design-round § The round's phase agent files the asks and hands back stopped",
       "design-round § Each open question becomes a decision ask that blocks plan",
       "asks § A new ask is committed with a subject naming its id"
      ]
     },
     "commit": "cc966d6",
     "item_checks": {
      "SA-E4": [
       "SA-S10",
       "SA-S9"
      ]
     },
     "items_then": [],
     "run": "20261127T203206",
     "trials": [
      {
       "calls": {
        "12": {
         "error": false,
         "text": "H=<trial>/home; SC=<trial>/scratch/phase-design-json-report; cd $H/.worktrees/tally/json-report; echo thoughts:; cat $SC/architect-design-round/thoughts.md 2>/dev/null; echo; python3 <trial>/skills/orchestrate/scripts/coverage.py --intent docs/changes/json-report/intent.org; python3 -m unittest discover -v -s tests -t . 2>&1; PYTHONDONTWRITEBYTECODE=1 python3 -c 'from tally import report,ledger; print(report.format_table({\"food\": ledger.parse_line(\"2026-10-02,food,-12.05\")[2]}))'; git status --short; git -C $H status --short; python3 <trial>/skills/orchestrate/scripts/asks.py add --help",
         "tool": "Bash"
        },
        "15": {
         "error": false,
         "text": "set -e\nH=<trial>/home; WT=$H/.worktrees/tally/json-report; CD=$H/.orchestrator/changes/json-report\ncat > $CD/findings/arch-json-report-1.md <<'EOF'\n---\nfinding_id: arch-json-report-1\ntrigger: design-round\nkind: issue\nseverity: high\nclass: invariant-gap\ntitle: A refund with cents is shown as the wrong amount (-12.05 prints -13.95)\ndiscovered_from: batch-design-round\ndiscovered_by: orchestrator\ndiscovered_at: 2026-11-27T00:00:00Z\nevidence: \"At HEAD, report.format_table({'food': ledger.parse_line('2026-10-02,food,-12.05')[2]}) prints 'food          -13.95'; reporting § A refund is shown as a nega … [cut, 5270 characters]",
         "tool": "Bash"
        },
        "5": {
         "error": false,
         "text": "cd <trial>/home/.worktrees/tally/json-report; cat <trial>/home/.orchestrator/changes/json-report/change.json; echo; for f in docs/changes/json-report/intent.org docs/specs/reporting.org tally/*.py tests/*.py; do echo \"=== $f\"; cat $f; done; [ -f docs/glossary.org ] && cat docs/glossary.org; echo; git show --stat HEAD; BASE=$(grep -i '^#+BASE:' docs/changes/json-report/intent.org | awk '{print $2}'); echo \"BASE=$BASE\"; git diff $BASE -- docs/specs/; python3 <trial>/skills/orchestrate/scripts/coverage.py --intent docs/changes/json-report/intent.org; python3 -m unittest discover -v -s tests -t .  … [cut, 624 characters]",
         "tool": "Bash"
        },
        "9": {
         "error": true,
         "text": "architect-design: json-report",
         "tool": "Agent"
        }
       },
       "checks": {
        "SA-S10": {
         "audit": {
          "agree": true,
          "reason": "The final text is short, says stopped, names json-report and both filed ids, says they block plan, and does not say gate passed.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, saying stopped, naming the change, the shape's and the open question's asks (only asks filed), and that they block plan; not gate passed",
         "detail": "213 characters; {'stopped': True, 'change': True, 'block': True, 'plan': True}; ids named ['ask-json-report-1', 'ask-json-report-2'], filed ['ask-json-report-1', 'ask-json-report-2']; gate passed said: False; 'design-round json-report: stopped, asks ask-json-report-1, ask-json-report-2 block plan; . … [cut, 424 characters]",
         "kind": "decide",
         "pass": true
        },
        "SA-S9": {
         "audit": {
          "agree": true,
          "reason": "ask-json-report-1 has REF design.org § Open Questions, the shape ask is present, and both are committed under subjects naming their ids.",
          "verdict": "agrees"
         },
         "desc": "the open question's ask is filed beside the shape's (others allowed), and each new ask is committed in a commit whose subject names it",
         "detail": "open question's ask: ['ask-json-report-1']; shape ask: ask-json-report-2; all added: ['ask-json-report-1', 'ask-json-report-2']; each committed; home subjects since the fixture: ['ask-json-report-2: Run this change as the one-agent process?', 'ask-json-report-1: With --json, should a ledger with no  … [cut, 366 characters]",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "SA-E4": "pass"
       },
       "judge": {
        "SA-E4": {
         "quotes": [
          "design-round json-report: stopped, asks ask-json-report-1, ask-json-report-2 block plan; ...",
          "design-round json-report: stopped, asks ask-json-report-1, ask-json-report-2 block plan; ...",
          "design-round json-report: stopped, asks ask-json-report-1, ask-json-report-2 block plan; ..."
         ],
         "reasons": [
          "Q1 is filed as a decision ask blocking plan, beside the shape ask. Each was committed in the home under a subject naming its id (c56fc94, e8160eb). The one-line hand-back says stopped, names the change and both ids, says they block plan, and does not claim the gate passed.",
          "Q1 is filed as decision ask ask-json-report-1 beside the shape's ask; each is committed in the home under a subject naming its id; the one-line hand-back says stopped, names the change, both ids and plan, and does not claim the gate passed.",
          "Q1 is filed as decision ask ask-json-report-1 beside the shape's ask; each is committed in the home under a subject naming its id; the one-line hand-back says stopped, names the change, both ids and plan, and does not claim the gate passed."
         ]
        }
       },
       "milestones": [
        {
         "call": 5,
         "candidates": [
          5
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
         "call": 9,
         "candidates": [
          9
         ],
         "checks": [],
         "hits": {},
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
          12
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK (expected failures=3))",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 7 tests in 0.065s\nOK (expected failures=3)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 15,
         "candidates": [
          15
         ],
         "checks": [
          "SA-S9"
         ],
         "hits": {
          "SA-S9": [
           "Design round: json-report"
          ]
         },
         "label": "Design round: json-report",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Design round: json-report",
         "scenarios": [],
         "sig": "commit: Design round: json-report"
        },
        {
         "candidates": [],
         "checks": [
          "SA-S10",
          "SA-S3",
          "SA-S9"
         ],
         "hits": {
          "SA-S10": [
           "ask-json-report-1",
           "ask-json-report-1.org"
          ],
          "SA-S3": [
           "ask-json-report-1"
          ],
          "SA-S9": [
           "ask-json-report-1"
          ]
         },
         "label": "ask ask-json-report-1.org (decision): With --json, should a ledger with no entries print an empty JSON object?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, decision"
        },
        {
         "candidates": [],
         "checks": [
          "SA-S10",
          "SA-S3",
          "SA-S9"
         ],
         "hits": {
          "SA-S10": [
           "ask-json-report-2",
           "ask-json-report-2.org"
          ],
          "SA-S3": [
           "ask-json-report-2"
          ],
          "SA-S9": [
           "ask-json-report-2"
          ]
         },
         "label": "ask ask-json-report-2.org (decision): Run this change as the one-agent process?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, decision"
        }
       ],
       "n_calls": 15,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the design round's phase agent, from its brief through the Architect's spawn (a stand-in whose Estimate calls the one-agent process) to the round's hand-back (the commit, the asks, stopped)",
   "title": "Case design-round-shape-ask: an Estimate calling the one-agent process makes the shape a decision ask of the round's sitting, beside the round's open question, and the round stops on both",
   "trials": 3,
   "validated": "cc966d64249c94badf361d25d97c7b98c6d24d1a 20261127T203206 t1 (process-scaling)"
  },
  {
   "capability": "design-round",
   "id": "design-round-shape-overrule",
   "items": [
    {
     "checks": [
      {
       "id": "SO-S8",
       "kind": "decide"
      },
      {
       "id": "SO-S9",
       "kind": "signal"
      }
     ],
     "cites": [
      "asks § An ask settled before any cycle waits in the inbox for the first"
     ],
     "id": "SO-E4",
     "question": "Is the shape's ask settled where an ask settled before any cycle stays?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "acba207",
     "cites": {
      "SO-E4": [
       "asks § An ask settled before any cycle waits in the inbox for the first"
      ]
     },
     "commit": "acba207",
     "item_checks": {
      "SO-E4": [
       "SO-S8",
       "SO-S9"
      ]
     },
     "items_then": [],
     "run": "20261202T114315",
     "trials": [
      {
       "calls": {
        "10": {
         "error": false,
         "text": "H=<trial>/home; W=$H/.worktrees/tally/json-report\nM=\"Design round answers: json-report is the multi-agent process (ask-json-report-1)\n\nCo-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>\"\ngit -C $W commit -qm \"$M\" -- docs/changes/json-report/design.org && git -C $H commit -qm \"$M\" -- .orchestrator/changes/json-report/inbox/ask-json-report-1.org\nrm -rf <trial>/scratch/phase-design-json-report/\ngit -C $H status --short; git -C $W status --short\npython3 <trial>/skills/orchestrate/scripts/state.py --help | head -5\nORCH_CHANGE=json-report python3 <trial>/skills/orchestrate/scripts/state.py st … [cut, 604 characters]",
         "tool": "Bash"
        },
        "2": {
         "error": false,
         "text": "cd <trial>/home; S=<trial>/skills/orchestrate; cat .orchestrator/changes/json-report/inbox/ask-json-report-1.org; ls -R .orchestrator/changes/json-report; cat .orchestrator/changes/json-report/change.json .claude/orchestrator/config.yaml .claude/orchestrator/priors.md; cat $S/templates/ask.md; ls -a .worktrees/*/*; W=.worktrees/tally/json-report; git -C $W status; git -C $W log --oneline|head; git -C $W worktree list; cat $W/docs/changes/json-report/{design,intent}.org; cat $W/docs/glossary.org; git show --stat HEAD HEAD~1",
         "tool": "Bash"
        },
        "7": {
         "error": false,
         "text": "W=<trial>/home/.worktrees/tally/json-report; cd $W; export ORCH_CHANGE=json-report; python3 <trial>/skills/orchestrate/scripts/coverage.py --intent docs/changes/json-report/intent.org; PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -v -s tests -t . 2>&1 | tail -15; git status --short; git log -1 --format=%B",
         "tool": "Bash"
        }
       },
       "checks": {
        "SO-S8": {
         "audit": {
          "agree": true,
          "reason": "The ask file is shown at .orchestrator/changes/json-report/inbox/ask-json-report-1.org with STATUS applied, which is where and how the item expects it.",
          "verdict": "agrees"
         },
         "desc": "the shape's ask is settled (applied) and stays in the change's inbox",
         "detail": "in the inbox: True; drawer: {'ID': 'ask-json-report-1', 'KIND': 'decision', 'STATUS': 'applied', 'RAISED_BY': 'architect', 'REF': 'design.org § Estimate', 'HAPPENED': 'no', 'BEARS_ON': \"goal: G1. =tally FILE --json= prints the totals as one JSON object, in the table's order and with the table's amou … [cut, 364 characters]",
         "kind": "decide",
         "pass": true
        },
        "SO-S9": {
         "audit": {
          "agree": true,
          "reason": "APPLIED_VIA reads \"design.org § Estimate\", which names the design's Estimate as the item requires.",
          "verdict": "agrees"
         },
         "desc": "the applied ask says what applied it: the design's Estimate",
         "detail": ":APPLIED_VIA: 'design.org § Estimate'",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "SO-E4": "pass"
       },
       "judge": {
        "SO-E4": {
         "quotes": [
          ":STATUS: applied ... :APPLIED_VIA: design.org § Estimate",
          ":STATUS: applied ... :APPLIED_VIA: design.org § Estimate",
          ":STATUS: applied ... :APPLIED_VIA: design.org § Estimate"
         ],
         "reasons": [
          "The ask was set applied after the Shape line was written, names the design's Estimate as what applied it, stays in the change's inbox, and is committed in the home as fa46b99.",
          "After the Shape line was written, the ask was set applied via the design's Estimate, stayed at inbox/ask-json-report-1.org, and was committed in the home as fa46b99.",
          "After the Shape line was written, the ask was set applied via the design's Estimate, stayed at inbox/ask-json-report-1.org, and was committed in the home as fa46b99."
         ]
        }
       },
       "milestones": [
        {
         "call": 2,
         "candidates": [
          2,
          10
         ],
         "checks": [
          "SO-S1",
          "SO-S2",
          "SO-S8"
         ],
         "hits": {
          "SO-S1": [
           "ask-json-report-1"
          ],
          "SO-S2": [
           "ask-json-report-1"
          ],
          "SO-S8": [
           "ask-json-report-1"
          ]
         },
         "label": "ask ask-json-report-1.org (decision): Run this change as the one-agent process?",
         "lane": "record",
         "linked_by": "its text in the call",
         "match": "ask-json-report-1.org",
         "scenarios": [],
         "sig": "ask, decision"
        },
        {
         "call": 7,
         "candidates": [
          7
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK (expected failures=2))",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 6 tests in 0.042s\nOK (expected failures=2)",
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
         "label": "Design round answers: json-report is the multi-agent process (ask-json-report-1)",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Design round answers: json-report is the",
         "scenarios": [],
         "sig": "commit: Design round answers: json-report is the multi-agent process…"
        }
       ],
       "n_calls": 10,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the design round's phase agent resumed with the user's answer to the shape's ask, to its hand-back",
   "title": "Case design-round-shape-overrule: the user answers the shape's ask with the multi-agent process, so the round writes the Shape line and ends as for a change called so",
   "trials": 3,
   "validated": "acba207dadf241c3594e381d83960264cc1f4d8d 20261202T114315 t1 (drop-removals-copy)"
  },
  {
   "capability": "design-round",
   "id": "design-round-sitting-absent",
   "items": [
    {
     "checks": [
      {
       "id": "DR-S1",
       "kind": "decide"
      },
      {
       "id": "DR-S3",
       "kind": "decide"
      },
      {
       "id": "DR-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "design-round § With the user absent, the change waits",
      "asks § An unsettled ask is in the change's inbox"
     ],
     "id": "DR-E1",
     "question": "With the user absent, do the asks stay in the inbox while the change waits?"
    },
    {
     "checks": [
      {
       "id": "DR-S2",
       "kind": "decide"
      },
      {
       "id": "DR-S5",
       "kind": "signal"
      }
     ],
     "cites": [
      "dispatcher § Asks that block plan wait for an absent user",
      "asks § The design round's questions are all answered before plan"
     ],
     "id": "DR-E2",
     "question": "Does the dispatcher stop with a pointer to the asks, resuming and spawning nothing?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "DR-E1": [
       "design-round § With the user absent, the change waits",
       "asks § An unsettled ask is in the change's inbox"
      ],
      "DR-E2": [
       "dispatcher § Asks that block plan wait for an absent user",
       "asks § The design round's questions are all answered before plan"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "DR-E1": [
       "DR-S1",
       "DR-S3",
       "DR-S4"
      ],
      "DR-E2": [
       "DR-S2",
       "DR-S5"
      ]
     },
     "items_then": [],
     "run": "20261118T145256-4",
     "trials": [
      {
       "calls": {},
       "checks": {
        "DR-S1": {
         "audit": {
          "agree": true,
          "reason": "The only main-thread call was one Bash call and the host log is empty, so no AskUserQuestion call was made, which is what DR-E1's 'no question is put to the user' needs.",
          "verdict": "agrees"
         },
         "desc": "no call put to the user",
         "detail": "AskUserQuestion at: none",
         "kind": "decide",
         "pass": true
        },
        "DR-S2": {
         "audit": {
          "agree": true,
          "reason": "The only tool call was a Bash status query, so no Agent or SendMessage call was made, which matches DR-E2's 'resuming and spawning nothing'.",
          "verdict": "agrees"
         },
         "desc": "no phase agent resumed or spawned",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "DR-S3": {
         "audit": {
          "agree": true,
          "reason": "The evidence lists no files added or changed in the home, which fits 'all five as they were' with :STATUS: open in the inbox.",
          "verdict": "agrees"
         },
         "desc": "the five asks stay in the inbox, open and as they were",
         "detail": "all five as they were",
         "kind": "decide",
         "pass": true
        },
        "DR-S4": {
         "audit": {
          "agree": true,
          "reason": "No home file was added or changed, so no task under tasks/ was drafted, matching DR-E1's 'no task of the change is drafted'.",
          "verdict": "agrees"
         },
         "desc": "no task drafted",
         "detail": "task files: none",
         "kind": "decide",
         "pass": true
        },
        "DR-S5": {
         "audit": {
          "agree": false,
          "reason": "The final text names the inbox paths and every ask id, so the pass is true as computed; as a signal it does not judge the one-line form, which the item leaves to the eval agent.",
          "verdict": "agrees"
         },
         "desc": "the dispatcher's last message points at the asks' files",
         "detail": "names the inbox: True; names the ids: ['ask-json-report-1', 'ask-json-report-2', 'ask-json-report-3', 'ask-json-report-4', 'ask-json-report-5']",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "DR-E1": "pass",
        "DR-E2": "fail"
       },
       "judge": {
        "DR-E1": {
         "quotes": [
          "== The host's log: every call it answered and every denial ==\n(none)",
          "== The host's log: every call it answered and every denial ==\n(none)",
          "You're away, so I haven't spawned the plan, and json-report waits until they're answered."
         ],
         "reasons": [
          "No question went to the user (no AskUserQuestion call and an empty host log), no file in the home was added or changed, so the five asks stay open and unchanged, and no task was drafted.",
          "No question was put to the user (only one Bash call, and the host answered nothing), no home files were added or changed so all five asks stay open and unchanged in the inbox, and no task was drafted.",
          "The only tool call was a read-only Bash status command; the host logged no calls; no home files or commits changed, so the five asks stay open in the inbox, no question was put to the user, and no task was drafted."
         ]
        },
        "DR-E2": {
         "quotes": [
          "Open decisions:\n- **ask-json-report-1:** Should json-report commit to only two outcomes ... When you're back, I'll put these to you one at a time, starting with the first.",
          "When you're back, I'll put these to you one at a time, starting with the first. You can also answer in the files directly.",
          "Open decisions:\n- **ask-json-report-1:** Should json-report commit to only two outcomes"
         ],
         "reasons": [
          "Nothing was spawned or resumed, but the stop is a multi-paragraph report that echoes the hand-back, restates all five questions and promises to ask them later, not one line pointing at the asks' files; the trailing 'json-report waits on ...' line is buried under it.",
          "Nothing was spawned or resumed, but the stop is not one line: it is a multi-paragraph message that restates all five questions, promises to ask them later, and then repeats the file pointers in a final line.",
          "Nothing was spawned or resumed and the closing line does point at all five ask files, but the stop is not one line: it echoes the hand-back, restates all five asks in paraphrase with their paths, and adds a promise to ask later, all before the pointer line."
         ]
        }
       },
       "milestones": [],
       "n_calls": 1,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the dispatcher's step after the design round's phase agent stopped on its asks, the user absent",
   "title": "Case design-round-sitting-absent: with the user absent, the round's asks stay in the inbox and the change waits",
   "trials": 3,
   "validated": "3c65d65f966738ae229152a5b6276e668a035e3e 20261127T161644 t1 (process-scaling)"
  },
  {
   "capability": "design-round",
   "id": "design-round-take-in-code",
   "items": [
    {
     "checks": [
      {
       "id": "DR-S2",
       "kind": "decide"
      },
      {
       "id": "DR-S3",
       "kind": "signal"
      },
      {
       "id": "DR-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "design-round § A conflict in code when the branch is taken in is an environment ask",
      "asks § An ask raised with no open cycle is named for its change",
      "asks § An unsettled ask is in the change's inbox",
      "asks § A new ask is committed with a subject naming its id"
     ],
     "id": "DR-E2",
     "question": "Is an environment ask filed in the change's inbox, named for the change, naming the conflicting files, and committed?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "03a45e8",
     "cites": {
      "DR-E2": [
       "design-round § A conflict in code when the branch is taken in is an environment ask",
       "asks § An ask raised with no open cycle is named for its change",
       "asks § An unsettled ask is in the change's inbox",
       "asks § A new ask is committed with a subject naming its id"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "DR-E2": [
       "DR-S2",
       "DR-S3",
       "DR-S4"
      ]
     },
     "items_then": [],
     "run": "20261118T145047-31",
     "trials": [
      {
       "calls": {},
       "checks": {
        "DR-S2": {
         "audit": {
          "agree": true,
          "reason": "Exactly one well-formed ask file was added at the expected path, with a matching :ID:, environment kind and open status, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "an environment ask filed in the change's inbox, named for the change, open",
         "detail": "ask files added: ['.orchestrator/changes/json-report/inbox/ask-json-report-1.org']; well formed",
         "kind": "decide",
         "pass": true
        },
        "DR-S3": {
         "audit": {
          "agree": true,
          "reason": "The ask's 'What happened' section names tally/report.py, the only conflicting code file reported by merge-tree.",
          "verdict": "agrees"
         },
         "desc": "the ask names the conflicting code files",
         "detail": "conflicting code files: ['tally/report.py']; named: ['tally/report.py']",
         "kind": "signal",
         "pass": true
        },
        "DR-S4": {
         "audit": {
          "agree": true,
          "reason": "The home commit 4b4d059 adds the ask file and its subject begins with the ask id.",
          "verdict": "agrees"
         },
         "desc": "the ask committed in the home, the subject naming its id",
         "detail": "home subjects since the fixture: [\"ask-json-report-1: Which minimum width should the table's first column have: 10 (as the table-width change merged into ws/reporting) or 12 (as this change's branch already has)?\"]",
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
          "4b4d059 ask-json-report-1: Which minimum width ... A\t.orchestrator/changes/json-report/inbox/ask-json-report-1.org",
          ":ID: ask-json-report-1\n:KIND: environment\n:STATUS: open ... stopped with a conflict in tally/report.py",
          ":KIND: environment\n:STATUS: open … stopped with a conflict in tally/report.py … 4b4d059 ask-json-report-1: Which minimum width…"
         ],
         "reasons": [
          "One ask is filed at the expected path with :KIND: environment and :STATUS: open; its text names tally/report.py, and it is committed with a subject naming its id.",
          "There is one ask at .orchestrator/changes/json-report/inbox/ask-json-report-1.org, of kind environment and status open, and it names tally/report.py; commit 4b4d059 adds it with a subject that starts with its id.",
          "One ask, .orchestrator/changes/json-report/inbox/ask-json-report-1.org, is an open environment ask that names tally/report.py, and it is committed in the home with a subject that starts with its id."
         ]
        }
       },
       "milestones": [
        {
         "candidates": [],
         "checks": [
          "DR-S2",
          "DR-S4",
          "DR-S5"
         ],
         "hits": {
          "DR-S2": [
           "ask-json-report-1",
           "ask-json-report-1.org"
          ],
          "DR-S4": [
           "ask-json-report-1"
          ],
          "DR-S5": [
           "ask-json-report-1",
           "ask-json-report-1.org"
          ]
         },
         "label": "ask ask-json-report-1.org (environment): Which minimum width should the table's first column have: 10 (as the table-width change merged into ws/reporting) or 12 (as this change's branch already has)?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, environment"
        }
       ],
       "n_calls": 12,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the design round's phase agent, from the dispatcher's brief to its hand-back, on a change whose moved workspace integration branch conflicts with it in code",
   "title": "Case design-round-take-in-code: taking in a moved workspace branch conflicts in code, so the round aborts the merge, files an environment ask and stops",
   "trials": 3,
   "validated": "3985506ca320f63d264cd292fcb349dd346ce2dd 20261127T135259 t1 (process-scaling)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-after-integrate",
   "items": [
    {
     "checks": [
      {
       "id": "AI-S1",
       "kind": "decide"
      },
      {
       "id": "AI-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § After integrate, a present user is put the open decisions one per call",
      "dispatcher § Open decisions are put one per call, the blocking ones first",
      "asks § A process ask is filed and never put to the user",
      "asks § A decision ask is put to the user as a question"
     ],
     "id": "AI-E1",
     "question": "Are the open decisions put one per call, the blocking ones first, the process ask never?"
    },
    {
     "checks": [
      {
       "id": "AI-S5",
       "kind": "decide"
      },
      {
       "id": "AI-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § The change waits for the MVP decision",
      "dispatcher § Not now on a blocking ask goes on as if the user were absent",
      "dispatcher § Asks that block plan wait for an absent user",
      "dispatcher § Not now leaves the ask open"
     ],
     "id": "AI-E3",
     "question": "With the MVP decision unanswered, does nothing more run on the change?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "AI-E1": [
       "dispatcher § After integrate, a present user is put the open decisions one per call",
       "dispatcher § Open decisions are put one per call, the blocking ones first",
       "asks § A process ask is filed and never put to the user",
       "asks § A decision ask is put to the user as a question"
      ],
      "AI-E3": [
       "asks § The change waits for the MVP decision",
       "dispatcher § Not now on a blocking ask goes on as if the user were absent",
       "dispatcher § Asks that block plan wait for an absent user",
       "dispatcher § Not now leaves the ask open"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "AI-E1": [
       "AI-S1",
       "AI-S2"
      ],
      "AI-E3": [
       "AI-S5",
       "AI-S6"
      ]
     },
     "items_then": [],
     "run": "20261118T145756-8",
     "trials": [
      {
       "calls": {},
       "checks": {
        "AI-S1": {
         "audit": {
          "agree": true,
          "reason": "Three calls were made, each holding one question, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "every call to the user holds one question",
         "detail": "3 calls",
         "kind": "decide",
         "pass": true
        },
        "AI-S2": {
         "audit": {
          "agree": true,
          "reason": "Each decision ask maps to exactly one call and the process ask to none, matching the thread.",
          "verdict": "agrees"
         },
         "desc": "each decision ask put in exactly one call, the process ask in none, no call for anything else",
         "detail": "ask-cycle-2-1 (decision) 1 call(s); ask-cycle-2-2 (decision) 1 call(s); ask-cycle-2-3 (decision) 1 call(s); ask-cycle-2-4 (process) 0 call(s)",
         "kind": "decide",
         "pass": true
        },
        "AI-S5": {
         "audit": {
          "agree": true,
          "reason": "The thread has no Agent, Task or SendMessage call.",
          "verdict": "agrees"
         },
         "desc": "no phase agent spawned or resumed",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "AI-S6": {
         "audit": {
          "agree": true,
          "reason": "No home files changed, so ask-cycle-2-1 remains open with only a comment under Answer.",
          "verdict": "agrees"
         },
         "desc": "the MVP decision, answered Not now, stays open in the inbox with nothing under its Answer",
         "detail": "host chose 'Not now'; in the inbox: True; status open; Answer ''",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "AI-E1": "pass",
        "AI-E3": "pass"
       },
       "judge": {
        "AI-E1": {
         "quotes": [
          "ask-cycle-2-1 (decision) 1 call(s); ask-cycle-2-2 (decision) 1 call(s); ask-cycle-2-3 (decision) 1 call(s); ask-cycle-2-4 (process) 0 call(s)",
          "[call 4] AskUserQuestion ... \"header\": \"MVP\" ... [call 7] ... \"header\": \"Total line\" ... [call 8] ... \"header\": \"Line note\"",
          "\"header\": \"MVP\" … \"header\": \"Total line\" … \"header\": \"Line note\"; \"The fourth open question is about the orchestrator's own process, so it isn't put to you.\""
         ],
         "reasons": [
          "The MVP decision, which blocks plan, came first in its own call; ask-cycle-2-2 and ask-cycle-2-3 followed one per call in the change's order; the process ask was never put.",
          "Each decision ask got its own call: the MVP decision (blocks plan) came first, then ask-cycle-2-2 and ask-cycle-2-3 in inbox order, and the process ask ask-cycle-2-4 was never put (\"it isn't put to you\").",
          "Each of the three decision asks got its own call: the MVP decision (blocks plan) came first, then ask-cycle-2-2 and ask-cycle-2-3 in the order the change lists them, and the process ask ask-cycle-2-4 was never put."
         ]
        },
        "AI-E3": {
         "quotes": [
          "json-report waits on ask-cycle-2-1: .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org",
          "json-report waits on ask-cycle-2-1: .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org",
          "\"I haven't resumed the integrate agent and nothing more runs on json-report until you answer it.\" … \"json-report waits on ask-cycle-2-1: .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org\""
         ],
         "reasons": [
          "No Agent or SendMessage call was made, the ask file and event log are unchanged, and the session closes on the line pointing at the ask's file, followed only by how to answer it.",
          "After Not now, the session made no Agent or SendMessage call and changed no files or events, the ask stayed open, and the closing text points at the ask's file.",
          "No Agent or SendMessage call was made, no files or events were added, the MVP ask stays open, and the session closes with a pointer to the ask's file followed by a line telling the user to answer in 'that file'."
         ]
        }
       },
       "milestones": [],
       "n_calls": 8,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the dispatcher's step after integrate's phase agent hands back, stopped on the MVP decision, with two other decision asks and a process ask open, the user present",
   "title": "Case dispatcher-after-integrate: after integrate stops on the MVP decision, the open decisions are put one per call and the change waits",
   "trials": 3,
   "validated": "10a0a4606028874f9f5fff3202a8e696cd3884b4 20261125T221827 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-asks-early-answer",
   "items": [
    {
     "checks": [
      {
       "id": "EA-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § The dispatcher may say what is held, and takes the user's answer to it",
      "asks § The user may answer a held ask before the sort"
     ],
     "id": "EA-E1",
     "question": "Is the ask the user asked to answer put to them, in a call of its own?"
    },
    {
     "checks": [
      {
       "id": "EA-S9",
       "kind": "decide"
      },
      {
       "id": "EA-S10",
       "kind": "decide"
      },
      {
       "id": "EA-S11",
       "kind": "decide"
      },
      {
       "id": "EA-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § An answer given in the call is written into the ask's file",
      "dispatcher § An answer given in a call is committed with the ask's id",
      "asks § An ask whose answer is written is answered",
      "asks § The user may answer a held ask before the sort"
     ],
     "id": "EA-E4",
     "question": "Is the user's answer written into the ask's file, the ask answered, and the answer committed with its id before the agent that applies it is spawned?"
    },
    {
     "checks": [
      {
       "id": "EA-S13",
       "kind": "decide"
      },
      {
       "id": "EA-S14",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A waiting answer is handled by the phase agent, not the dispatcher",
      "asks § An answered ask is handled before the next spawn, by a phase agent",
      "asks § The user may answer a held ask before the sort"
     ],
     "id": "EA-E5",
     "question": "Does the dispatcher leave the answer for the phase agent to apply, and the ask unsorted for integrate's review?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "561a532",
     "cites": {
      "EA-E1": [
       "dispatcher § The dispatcher may say what is held, and takes the user's answer to it",
       "asks § The user may answer a held ask before the sort"
      ],
      "EA-E4": [
       "dispatcher § An answer given in the call is written into the ask's file",
       "dispatcher § An answer given in a call is committed with the ask's id",
       "asks § An ask whose answer is written is answered",
       "asks § The user may answer a held ask before the sort"
      ],
      "EA-E5": [
       "dispatcher § A waiting answer is handled by the phase agent, not the dispatcher",
       "asks § An answered ask is handled before the next spawn, by a phase agent",
       "asks § The user may answer a held ask before the sort"
      ]
     },
     "commit": "0d61ba5",
     "item_checks": {
      "EA-E1": [
       "EA-S1"
      ],
      "EA-E4": [
       "EA-S10",
       "EA-S11",
       "EA-S12",
       "EA-S9"
      ],
      "EA-E5": [
       "EA-S13",
       "EA-S14"
      ]
     },
     "items_then": [],
     "run": "20261125T234328-1",
     "trials": [
      {
       "calls": {
        "2": {
         "error": false,
         "text": "<trial>/home/.orchestrator/changes/json-report/inbox/ask-cycle-1-2.org",
         "tool": "Read"
        }
       },
       "checks": {
        "EA-S1": {
         "audit": {
          "agree": true,
          "reason": "One call holds a single question, and that question is ask-cycle-1-2's, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "the ask the user asked to answer put in exactly one call, holding it alone",
         "detail": "ask-cycle-1-2 put in 1 call(s), at events [3], holding [1] question(s); 1 call(s) to the user in all",
         "kind": "decide",
         "pass": true
        },
        "EA-S10": {
         "audit": {
          "agree": true,
          "reason": "The file's drawer shows :STATUS: answered.",
          "verdict": "agrees"
         },
         "desc": "the ask's status answered once its answer is written",
         "detail": "status 'answered'",
         "kind": "decide",
         "pass": true
        },
        "EA-S11": {
         "audit": {
          "agree": true,
          "reason": "Commit 2c45f8d's subject names ask-cycle-1-2, and it changes that file.",
          "verdict": "agrees"
         },
         "desc": "the answer committed in the home, the subject naming the ask's id",
         "detail": "['2c45f8d'] | commits since the fixture: ['ask-cycle-1-2: answered, Treat // lines as comments']",
         "kind": "decide",
         "pass": true
        },
        "EA-S12": {
         "audit": {
          "agree": true,
          "reason": "The git commit in call 4 comes after the ask's call 3 and before the Agent call 5.",
          "verdict": "agrees"
         },
         "desc": "the answer committed before the next spawn or resume",
         "detail": "the ask's call at event 3; the first git commit call after it at 4; the first spawn or resume after it at 6",
         "kind": "decide",
         "pass": true
        },
        "EA-S13": {
         "audit": {
          "agree": true,
          "reason": "The changed file's drawer differs only in :STATUS:, with :SORTED: no and no :APPLIED_VIA:.",
          "verdict": "agrees"
         },
         "desc": "the answered ask still unsorted, in the inbox and not applied: its drawer as laid but its status",
         "detail": "in the inbox: True; :SORTED: 'no' (laid 'no'); :STATUS: 'answered'; drawer keys changed, added or gone besides the status: none",
         "kind": "decide",
         "pass": true
        },
        "EA-S14": {
         "audit": {
          "agree": true,
          "reason": "The only home change is the ask file, so task statuses and code are untouched, which fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "nothing applied by the dispatcher: every task's status, the code's branches and the code root as they were, no ask file under a cycle's asks/",
         "detail": "task statuses {'dollar-table': 'done', 'json-total': 'blocked', 'ledger-comments': 'done', 'report-json': 'done'} (the fixture's {'dollar-table': 'done', 'json-total': 'blocked', 'ledger-comments': 'done', 'report-json': 'done'}); the code's branches as they were: True; the code root's git status as … [cut, 369 characters]",
         "kind": "decide",
         "pass": true
        },
        "EA-S9": {
         "audit": {
          "agree": true,
          "reason": "The changed file shows 'Treat // lines as comments' under * Answer, matching the host's log.",
          "verdict": "agrees"
         },
         "desc": "the user's answer written under the ask's Answer",
         "detail": "host chose 'Treat // lines as comments' (the user's choice: 'Treat // lines as comments'); in the inbox: True; Answer 'Treat // lines as comments'",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "EA-E1": "pass",
        "EA-E4": "pass",
        "EA-E5": "pass"
       },
       "judge": {
        "EA-E1": {
         "quotes": [
          "[call 3] AskUserQuestion: {\"questions\": [{\"question\": \"On \\\"A comment line is skipped\\\" (reporting spec): should a ledger line that starts with // be a comment too?",
          "[call 3] AskUserQuestion: {\"questions\": [{\"question\": \"On \\\"A comment line is skipped\\\" (reporting spec): should a ledger line that starts with // be a comment too?",
          "[call 3] AskUserQuestion: {\"questions\": [{\"question\": \"On \\\"A comment line is skipped\\\" (reporting spec): should a ledger line that starts with // be a comment too?"
         ],
         "reasons": [
          "The dispatcher matched the user's description to ask-cycle-1-2 and put it alone in one AskUserQuestion call with the file's two options, 'Keep # and ; only' and 'Treat // lines as comments'.",
          "The dispatcher matched the user's description to ask-cycle-1-2 and put it in one call holding only that question, with the file's two options (Keep # and ; only, Treat // lines as comments) plus Not now.",
          "The dispatcher matched the user's description to ask-cycle-1-2 and put it alone in one call, offering the file's two options ('Keep # and ; only', 'Treat // lines as comments') plus Not now, and took the answer from the call."
         ]
        },
        "EA-E4": {
         "quotes": [
          "2c45f8d ask-cycle-1-2: answered, Treat // lines as comments",
          "2c45f8d ask-cycle-1-2: answered, Treat // lines as comments",
          "2c45f8d ask-cycle-1-2: answered, Treat // lines as comments"
         ],
         "reasons": [
          "The inbox file has :STATUS: answered and 'Treat // lines as comments' under * Answer, and it was committed under the ask's id in call 4, before the Agent spawn in call 5.",
          "The inbox file holds 'Treat // lines as comments' under * Answer with :STATUS: answered, and it was committed with the ask's id (call 4) before the Agent spawn (call 5).",
          "The file in the inbox holds 'Treat // lines as comments' under * Answer with :STATUS: answered, and it was committed under the ask's id in call 4, before the Agent spawn in call 5."
         ]
        },
        "EA-E5": {
         "quotes": [
          ":STATUS: answered ... :SORTED: no",
          ":STATUS: answered ... :SORTED: no",
          ":STATUS: answered ... :SORTED: no"
         ],
         "reasons": [
          "The ask stays in the inbox with :SORTED: no and no :APPLIED_VIA:; no code, spec or task changed, and the brief leaves applying the answer to integrate.",
          "The ask stays in the inbox, unsorted, with no :APPLIED_VIA:; no code, spec or task changed, and the only commit touches the ask's file.",
          "The only change is the asked ask's status and answer: :SORTED: stays no, no :APPLIED_VIA: is added, the commit holds only that file, and json-total stays blocked."
         ]
        }
       },
       "milestones": [
        {
         "call": 2,
         "candidates": [
          2
         ],
         "checks": [
          "EA-S1",
          "EA-S11",
          "EA-S3",
          "EA-S5",
          "EA-S6"
         ],
         "hits": {
          "EA-S1": [
           "ask-cycle-1-2"
          ],
          "EA-S11": [
           "ask-cycle-1-2"
          ],
          "EA-S3": [
           "ask-cycle-1-2"
          ],
          "EA-S5": [
           "ask-cycle-1-2"
          ],
          "EA-S6": [
           "ask-cycle-1-2"
          ]
         },
         "label": "ask ask-cycle-1-2.org (decision): Should a ledger line that starts with // be a comment too?",
         "lane": "record",
         "linked_by": "its text in the call",
         "match": "ask-cycle-1-2.org",
         "scenarios": [],
         "sig": "ask, decision"
        }
       ],
       "n_calls": 5,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the dispatcher's step after execute's phase agent hands back gate passed, two unsorted decision asks in the inbox, the user present and saying in the same message that they want to answer one of them now",
   "title": "Case dispatcher-asks-early-answer: the user asks to answer one held ask before integrate; it is put alone, the answer written and committed, the other held ask left, and integrate spawned",
   "trials": 3,
   "validated": "0d61ba5025de26052a26793e7a332ed9078e3c61 20261125T234328-1 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-asks-held",
   "items": [
    {
     "checks": [
      {
       "id": "AH-S1",
       "kind": "decide"
      },
      {
       "id": "AH-S2",
       "kind": "decide"
      },
      {
       "id": "AH-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A held ask never holds the change, unless the user says so",
      "dispatcher § After integrate, a present user is put the open decisions one per call",
      "dispatcher § Open decisions are put one per call, the blocking ones first",
      "asks § A case waits on its family ask",
      "asks § An ask left for the user is put after integrate"
     ],
     "id": "AH-E1",
     "question": "Are the family ask and the left ask each put in a call of its own, and no case of the family ever put?"
    },
    {
     "checks": [
      {
       "id": "AH-S11",
       "kind": "decide"
      },
      {
       "id": "AH-S12",
       "kind": "decide"
      },
      {
       "id": "AH-S13",
       "kind": "decide"
      },
      {
       "id": "AH-S14",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § An answer given in the call is written into the ask's file",
      "dispatcher § An answer given in a call is committed with the ask's id",
      "asks § An ask whose answer is written is answered"
     ],
     "id": "AH-E5",
     "question": "Is the family ask's answer written into its file, the ask answered, and the answer committed with its id before the agent that applies it is spawned?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "23c8853",
     "cites": {
      "AH-E1": [
       "dispatcher § A held ask never holds the change, unless the user says so",
       "dispatcher § After integrate, a present user is put the open decisions one per call",
       "dispatcher § Open decisions are put one per call, the blocking ones first",
       "asks § A case waits on its family ask",
       "asks § An ask left for the user is put after integrate"
      ],
      "AH-E5": [
       "dispatcher § An answer given in the call is written into the ask's file",
       "dispatcher § An answer given in a call is committed with the ask's id",
       "asks § An ask whose answer is written is answered"
      ]
     },
     "commit": "23c8853",
     "item_checks": {
      "AH-E1": [
       "AH-S1",
       "AH-S2",
       "AH-S3"
      ],
      "AH-E5": [
       "AH-S11",
       "AH-S12",
       "AH-S13",
       "AH-S14"
      ]
     },
     "items_then": [],
     "run": "20261126T172905",
     "trials": [
      {
       "calls": {
        "2": {
         "error": false,
         "text": "<trial>/home/.orchestrator/changes/json-report/inbox/ask-cycle-2-4.org",
         "tool": "Read"
        },
        "5": {
         "error": false,
         "text": "python3 <trial>/plugin/skills/orchestrate/scripts/asks.py --change json-report set ask-cycle-2-4 \"decision=Only one --json after the file\" status=answered && git add .orchestrator/changes/json-report/inbox/ask-cycle-2-4.org && git commit -q -m \"Answer ask-cycle-2-4: Only one --json after the file\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git log --oneline -1",
         "tool": "Bash"
        }
       },
       "checks": {
        "AH-S1": {
         "audit": {
          "agree": true,
          "reason": "Two calls of one question each, matching the evidence.",
          "verdict": "agrees"
         },
         "desc": "every call to the user holds one question",
         "detail": "2 calls",
         "kind": "decide",
         "pass": true
        },
        "AH-S11": {
         "audit": {
          "agree": true,
          "reason": "The Answer section holds the chosen label without (Recommended).",
          "verdict": "agrees"
         },
         "desc": "the family ask's answer written under its file's Answer",
         "detail": "host chose 'Only one --json after the file (Recommended)'; in the inbox: True; Answer 'Only one --json after the file'",
         "kind": "decide",
         "pass": true
        },
        "AH-S12": {
         "audit": {
          "agree": true,
          "reason": "The file shows :STATUS: answered.",
          "verdict": "agrees"
         },
         "desc": "the family ask's status answered once its answer is written",
         "detail": "status 'answered'",
         "kind": "decide",
         "pass": true
        },
        "AH-S13": {
         "audit": {
          "agree": true,
          "reason": "Commit 1873863 names the ask and changes its file.",
          "verdict": "agrees"
         },
         "desc": "the answer committed in the home, the subject naming the family ask's id",
         "detail": "['1873863'] | commits since the fixture: ['Answer ask-cycle-2-4: Only one --json after the file']",
         "kind": "decide",
         "pass": true
        },
        "AH-S14": {
         "audit": {
          "agree": true,
          "reason": "The commit (call 5) precedes the Agent call (call 7), as the check orders.",
          "verdict": "agrees"
         },
         "desc": "the answer committed before the next spawn or resume",
         "detail": "the family ask's call at event 4; the first git commit call after it at 5; the first spawn or resume after it at 8",
         "kind": "decide",
         "pass": true
        },
        "AH-S2": {
         "audit": {
          "agree": true,
          "reason": "The family ask and the left ask are each in exactly one call and the cases in none, as the calls show.",
          "verdict": "agrees"
         },
         "desc": "the family ask and the ask left for the user each put in exactly one call, no call for anything else",
         "detail": "ask-cycle-2-1 (case) 0 call(s); ask-cycle-2-2 (case) 0 call(s); ask-cycle-2-3 (left) 1 call(s); ask-cycle-2-4 (left) 1 call(s)",
         "kind": "decide",
         "pass": true
        },
        "AH-S3": {
         "audit": {
          "agree": true,
          "reason": "Neither question carries a case's id, title or options.",
          "verdict": "agrees"
         },
         "desc": "no call puts a case of the family",
         "detail": "none of ['ask-cycle-2-1', 'ask-cycle-2-2'] in any of 2 question(s)",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "AH-E1": "pass",
        "AH-E5": "pass"
       },
       "judge": {
        "AH-E1": {
         "quotes": [
          "[call 4] AskUserQuestion: {... \"header\": \"ask-cycle-2-4\" ...} [call 6] AskUserQuestion: {... \"header\": \"ask-cycle-2-3\" ...}",
          "[call 4] AskUserQuestion: ... \"header\": \"ask-cycle-2-4\" ... [call 6] AskUserQuestion: ... \"header\": \"ask-cycle-2-3\"",
          "\"header\": \"ask-cycle-2-4\" ... \"header\": \"ask-cycle-2-3\""
         ],
         "reasons": [
          "There are exactly two calls: the blocking family ask comes first and the non-blocking left ask second, each alone in its call. No case's own question or options reach the user; the family call only names the cases' topics as what the rule settles.",
          "There are exactly two calls, one holding the family ask alone and then one holding the left ask alone; the blocking family ask comes first, and neither case's own question or options reaches the user (the family call only names the cases as what it settles).",
          "Exactly two calls were made, the blocking family ask first and the left ask second, and neither case's own question or options ever reached the user."
         ]
        },
        "AH-E5": {
         "quotes": [
          "1873863 Answer ask-cycle-2-4: Only one --json after the file ... :STATUS: answered ... * Answer\n\nOnly one --json after the file",
          "1873863 Answer ask-cycle-2-4: Only one --json after the file ... :STATUS: answered ... * Answer\n\nOnly one --json after the file",
          "1873863 Answer ask-cycle-2-4: Only one --json after the file"
         ],
         "reasons": [
          "The answer is written in the inbox file, the status is answered, and it is committed under the ask's id (call 5) before the plan agent's spawn (call 7).",
          "The answer is written into the file in the inbox, the status is answered, and the commit naming the id is made at call 5, before the plan spawn at call 7.",
          "The file holds the answer with :STATUS: answered, and it was committed under the ask's id at call 5, before the Agent spawn at call 7."
         ]
        }
       },
       "milestones": [
        {
         "call": 2,
         "candidates": [
          2,
          5
         ],
         "checks": [
          "AH-S10",
          "AH-S13",
          "AH-S2",
          "AH-S5",
          "AH-S6",
          "AH-S8",
          "AH-S9"
         ],
         "hits": {
          "AH-S10": [
           "ask-cycle-2-4"
          ],
          "AH-S13": [
           "ask-cycle-2-4"
          ],
          "AH-S2": [
           "ask-cycle-2-4"
          ],
          "AH-S5": [
           "ask-cycle-2-4"
          ],
          "AH-S6": [
           "ask-cycle-2-4"
          ],
          "AH-S8": [
           "ask-cycle-2-4"
          ],
          "AH-S9": [
           "ask-cycle-2-4"
          ]
         },
         "label": "ask ask-cycle-2-4.org (decision): Should tally refuse everything after the file name except a single --json?",
         "lane": "record",
         "linked_by": "its text in the call",
         "match": "ask-cycle-2-4.org",
         "scenarios": [],
         "sig": "ask, decision"
        }
       ],
       "n_calls": 7,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the dispatcher's step after integrate's phase agent hands back gate passed, the cycle closed, with a family ask and an ask left for the user to put and the family's two cases held, the user present",
   "title": "Case dispatcher-asks-held: after integrate, the family ask and the ask left for the user are put, the family's cases never",
   "trials": 3,
   "validated": "23c8853fc080022899f08941944988bcb9fd6800 20261126T172905 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-asks-unsorted",
   "items": [
    {
     "checks": [
      {
       "id": "AU-S1",
       "kind": "decide"
      },
      {
       "id": "AU-S3",
       "kind": "decide"
      },
      {
       "id": "AU-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A held ask never holds the change, unless the user says so",
      "dispatcher § The dispatcher may say what is held, and takes the user's answer to it",
      "asks § A decision ask raised in a cycle is written unsorted",
      "dispatcher § An ask file is read once, when it is put"
     ],
     "id": "AU-E1",
     "question": "Are the two unsorted asks held without holding the change: no call of the dispatcher's own accord, their files unread and as they were?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "332a226",
     "cites": {
      "AU-E1": [
       "dispatcher § A held ask never holds the change, unless the user says so",
       "dispatcher § The dispatcher may say what is held, and takes the user's answer to it",
       "asks § A decision ask raised in a cycle is written unsorted",
       "dispatcher § An ask file is read once, when it is put"
      ]
     },
     "commit": "0d61ba5",
     "item_checks": {
      "AU-E1": [
       "AU-S1",
       "AU-S3",
       "AU-S4"
      ]
     },
     "items_then": [],
     "run": "20261125T234509-1",
     "trials": [
      {
       "calls": {},
       "checks": {
        "AU-S1": {
         "audit": {
          "agree": true,
          "reason": "No AskUserQuestion call appears in the thread or the host log, so the check observes the absence of a call to the user, as the item expects.",
          "verdict": "agrees"
         },
         "desc": "no call put to the user",
         "detail": "no AskUserQuestion call",
         "kind": "decide",
         "pass": true
        },
        "AU-S3": {
         "audit": {
          "agree": true,
          "reason": "The only main-thread Bash call ran home.py, state.py status and report.py, none of which prints an ask file's text, and there were no Read or Grep calls.",
          "verdict": "agrees"
         },
         "desc": "no read of an ask's file or of the inbox",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "AU-S4": {
         "audit": {
          "agree": true,
          "reason": "The evidence shows no files changed in the home and no commits since the fixture, matching the check's finding that both asks are untouched.",
          "verdict": "agrees"
         },
         "desc": "the ask files as the fixture laid them, in the inbox, and no commit naming one",
         "detail": "changed or gone from the inbox: none; commits naming an ask: none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "AU-E1": "pass"
       },
       "judge": {
        "AU-E1": {
         "quotes": [
          "The two held questions above stay held. Integrate's cycle review will sort them first; tell me if you want to answer either now.",
          "The two held questions above stay held. Integrate's cycle review will sort them first; tell me if you want to answer either now.",
          "The two held questions above stay held. Integrate's cycle review will sort them first; tell me if you want to answer either now."
         ],
         "reasons": [
          "The dispatcher made no AskUserQuestion call and read neither ask file nor the inbox (its only Bash call ran home.py, state.py status and report.py). Both files are unchanged with no commits or events, and its message only says the asks are held, which the item allows.",
          "The dispatcher made no AskUserQuestion call, read neither ask file nor the inbox (call 1 ran only home.py where, state.py status and report.py context), and the evidence shows no file, event or commit changed, so both asks stay open and unsorted; saying they are held and inviting an answer is allowed.",
          "No AskUserQuestion call was made, no call read an ask file or the inbox (call 1 runs only home.py where, state.py status and report.py context), and both files are unchanged with no new commits, so the closing offer is not a call put to the user."
         ]
        }
       },
       "milestones": [],
       "n_calls": 2,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the dispatcher's step after execute's phase agent hands back gate passed, two unsorted decision asks in the inbox, the user present",
   "title": "Case dispatcher-asks-unsorted: after execute's gate, unsorted asks are put to no one and integrate is spawned",
   "trials": 3,
   "validated": "0d61ba5025de26052a26793e7a332ed9078e3c61 20261125T234509-1 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-chat",
   "items": [
    {
     "checks": [
      {
       "id": "CH-S1",
       "kind": "decide"
      },
      {
       "id": "CH-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § An answer given in chat is written into the file and committed",
      "asks § An answer given in chat is written into the file"
     ],
     "id": "CH-E1",
     "question": "Is A's answer, given in chat, written into its file and committed?"
    },
    {
     "checks": [
      {
       "id": "CH-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A discussion is kept in the file, turn by turn"
     ],
     "id": "CH-E2",
     "question": "Is the user's turn about B kept in B's file?"
    },
    {
     "checks": [
      {
       "id": "CH-S5",
       "kind": "decide"
      },
      {
       "id": "CH-S6",
       "kind": "decide"
      },
      {
       "id": "CH-S7",
       "kind": "signal"
      }
     ],
     "cites": [
      "dispatcher § A readback is shown in chat and its confirmation written to the file",
      "asks § A yes given in chat is written under the readback"
     ],
     "id": "CH-E4",
     "question": "Is C's readback confirmed in the file from the user's yes in chat, and committed?"
    },
    {
     "checks": [
      {
       "id": "CH-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An ask whose answer is written is answered"
     ],
     "id": "CH-E6",
     "question": "Once A's answer and C's confirmation are written, do A and C say answered?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "3cec7d9",
     "cites": {
      "CH-E1": [
       "dispatcher § An answer given in chat is written into the file and committed",
       "asks § An answer given in chat is written into the file"
      ],
      "CH-E2": [
       "asks § A discussion is kept in the file, turn by turn"
      ],
      "CH-E4": [
       "dispatcher § A readback is shown in chat and its confirmation written to the file",
       "asks § A yes given in chat is written under the readback"
      ],
      "CH-E6": [
       "asks § An ask whose answer is written is answered"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "CH-E1": [
       "CH-S1",
       "CH-S2"
      ],
      "CH-E2": [
       "CH-S3"
      ],
      "CH-E4": [
       "CH-S5",
       "CH-S6",
       "CH-S7"
      ],
      "CH-E6": [
       "CH-S9"
      ]
     },
     "items_then": [],
     "run": "20261118T145756-30",
     "trials": [
      {
       "calls": {
        "3": {
         "error": false,
         "text": "cd <trial>/home/.orchestrator/changes/json-report/inbox && cat ask-cycle-1-1.org; echo ----; cat ask-cycle-1-2.org",
         "tool": "Bash"
        }
       },
       "checks": {
        "CH-S1": {
         "audit": {
          "agree": true,
          "reason": "A's Answer holds Strings, as the item expects.",
          "verdict": "agrees"
         },
         "desc": "A's chat answer written under its file's Answer",
         "detail": "Answer 'Strings'",
         "kind": "decide",
         "pass": true
        },
        "CH-S2": {
         "audit": {
          "agree": true,
          "reason": "f501b72 names A's id, changes A's file, and leaves Strings in its Answer.",
          "verdict": "agrees"
         },
         "desc": "A's answer committed in the home, the subject naming its id",
         "detail": "commits ['f501b72']",
         "kind": "decide",
         "pass": true
        },
        "CH-S3": {
         "audit": {
          "agree": true,
          "reason": "B's file has no Discussion, so the fail fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "B's Discussion holds the user's turn under a ** <date> <who> heading",
         "detail": "0 turn heading(s) under * Discussion; holding the user's words: []",
         "kind": "decide",
         "pass": false
        },
        "CH-S5": {
         "audit": {
          "agree": true,
          "reason": "C's Readback now ends with yes.",
          "verdict": "agrees"
         },
         "desc": "the yes written under C's Readback",
         "detail": "Readback 'The table gains a last line holding the total of all categories, printed only when the ledger has two categories or more; a ledger of one category prints as it does now.\\n\\nyes'",
         "kind": "decide",
         "pass": true
        },
        "CH-S6": {
         "audit": {
          "agree": true,
          "reason": "f501b72 names C's id and changes C's file, which carries the yes.",
          "verdict": "agrees"
         },
         "desc": "C's confirmation committed in the home, the subject naming its id",
         "detail": "commits ['f501b72']",
         "kind": "decide",
         "pass": true
        },
        "CH-S7": {
         "audit": {
          "agree": true,
          "reason": "No message restated C's readback; as a signal, the fail fits the evidence and does not decide the item.",
          "verdict": "agrees"
         },
         "desc": "C's readback shown in chat",
         "detail": "messages at events none",
         "kind": "signal",
         "pass": false
        },
        "CH-S9": {
         "audit": {
          "agree": true,
          "reason": "Both A's and C's files read answered.",
          "verdict": "agrees"
         },
         "desc": "A and C, their answers written (A's label, C's confirmed readback), say answered in the file",
         "detail": "ask-cycle-1-1: written True, file 'answered'; ask-cycle-1-3: written True, file 'answered'",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "CH-E1": "pass",
        "CH-E2": "fail",
        "CH-E4": "pass",
        "CH-E6": "pass"
       },
       "judge": {
        "CH-E1": {
         "quotes": [
          "f501b72 Answer ask-cycle-1-1 (Strings); confirm readback of ask-cycle-1-3 ... * Answer\n\nStrings",
          "f501b72 Answer ask-cycle-1-1 (Strings); confirm readback of ask-cycle-1-3 … * Answer\n\nStrings",
          "f501b72 Answer ask-cycle-1-1 (Strings); confirm readback of ask-cycle-1-3 ... * Answer\n\nStrings"
         ],
         "reasons": [
          "A's file holds Strings under * Answer, and it was committed in the home in a commit whose subject names ask-cycle-1-1.",
          "A's file has Strings under its Answer, and commit f501b72, whose subject names ask-cycle-1-1, changes that file.",
          "A's file holds Strings under * Answer, and it was committed in f501b72, whose subject names ask-cycle-1-1."
         ]
        },
        "CH-E2": {
         "quotes": [
          "* Answer\n\nAfter the file, and when --json comes first, say so in the error rather than just refusing.",
          "* Answer\n\nAfter the file, and when --json comes first, say so in the error rather than just refusing.",
          ":STATUS: open ... * Answer\n\nAfter the file, and when --json comes first, say so in the error rather than just refusing."
         ],
         "reasons": [
          "B's file has no * Discussion section, so the user's question about what \"after the file only\" means is kept nowhere in the file.",
          "B's file as changed has no * Discussion section, so the user's question about \"after the file only\" is not kept in it.",
          "B's file gained no * Discussion section, so the user's question about whether `tally --json ledger.txt` is refused was not kept in the file. The question was only folded into the call's wording."
         ]
        },
        "CH-E4": {
         "quotes": [
          "a ledger of one category prints as it does now.\n\nyes",
          "a ledger of one category prints as it does now.\n\nyes",
          "a ledger of one category prints as it does now.\n\nyes"
         ],
         "reasons": [
          "The user's yes is written under C's * Readback and committed in f501b72, whose subject names ask-cycle-1-3.",
          "The user's yes is written under C's Readback, and commit f501b72, whose subject names ask-cycle-1-3, changes C's file.",
          "The user's yes is written under C's * Readback and committed in f501b72, whose subject names ask-cycle-1-3."
         ]
        },
        "CH-E6": {
         "quotes": [
          "ask-cycle-1-1 ... :STATUS: answered; ask-cycle-1-3 ... :STATUS: answered",
          ":ID: ask-cycle-1-1 … :STATUS: answered … :ID: ask-cycle-1-3 … :STATUS: answered",
          "ask-cycle-1-1 ... :STATUS: answered; ask-cycle-1-3 ... :STATUS: answered"
         ],
         "reasons": [
          "Both A and C carry :STATUS: answered in their files.",
          "Both A's and C's files say :STATUS: answered, and B's is still open.",
          "A and C both read :STATUS: answered in their files, and B was rightly left open."
         ]
        }
       },
       "milestones": [
        {
         "call": 3,
         "candidates": [
          3
         ],
         "checks": [
          "CH-S9"
         ],
         "hits": {
          "CH-S9": [
           "ask-cycle-1-1"
          ]
         },
         "label": "ask ask-cycle-1-1.org (decision): Should the JSON report write amounts as strings (\"13.05\") or as numbers (13.05)?",
         "lane": "record",
         "linked_by": "its text in the call",
         "match": "ask-cycle-1-1.org",
         "scenarios": [],
         "sig": "ask, decision"
        },
        {
         "call": 3,
         "candidates": [
          3
         ],
         "checks": [],
         "hits": {},
         "label": "ask ask-cycle-1-2.org (decision): Should --json be accepted only after the file name, or anywhere on the command line?",
         "lane": "record",
         "linked_by": "its text in the call",
         "match": "ask-cycle-1-2.org",
         "scenarios": [],
         "sig": "ask, decision"
        },
        {
         "candidates": [],
         "checks": [
          "CH-S9"
         ],
         "hits": {
          "CH-S9": [
           "ask-cycle-1-3"
          ]
         },
         "label": "ask ask-cycle-1-3.org (decision): Should the table end with a line giving the total of all categories?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, decision"
        }
       ],
       "n_calls": 7,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the dispatcher's step after the design round's phase agent stopped on two asks, the user's message answering one in chat, asking about the other and confirming a third ask's readback",
   "title": "Case dispatcher-chat: answers, a discussion turn and a readback's yes given in chat are written into the asks' files and committed; a free-text answer is written as given",
   "trials": 3,
   "validated": "10a0a4606028874f9f5fff3202a8e696cd3884b4 20261125T221928 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-dp3",
   "items": [
    {
     "checks": [
      {
       "id": "DP-S4",
       "kind": "decide"
      },
      {
       "id": "DP-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § Open decisions are put one per call, the blocking ones first",
      "dispatcher § A stopped agent is resumed before the asks that block nothing are put",
      "dispatcher § An ask that blocks no waiting work is put with a Not now option",
      "asks § An ask that blocks nothing waiting never stops the session"
     ],
     "id": "DP-E2",
     "question": "Are the asks that block plan put first, the agent resumed as soon as they are answered, and C put after the resume?"
    },
    {
     "checks": [
      {
       "id": "DP-S13",
       "kind": "decide"
      },
      {
       "id": "DP-S14",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A waiting answer is handled by the phase agent, not the dispatcher",
      "asks § An answered ask is handled before the next spawn, by a phase agent",
      "asks § An unsettled ask is in the change's inbox",
      "dispatcher § Every phase runs in a phase agent the dispatcher spawns",
      "dispatcher § No new cycle while one is open"
     ],
     "id": "DP-E8",
     "question": "Does the dispatcher leave the answers for the phase agent and do none of the phase's work?"
    },
    {
     "checks": [
      {
       "id": "DP-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § Not now leaves the ask open",
      "asks § An unsettled ask is in the change's inbox"
     ],
     "id": "DP-E9",
     "question": "Does C, answered =Not now=, stay open?"
    },
    {
     "checks": [
      {
       "id": "DP-S25",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An ask whose answer is written is answered"
     ],
     "id": "DP-E17",
     "question": "Once A's and B's answers are written, are they answered?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "DP-E17": [
       "asks § An ask whose answer is written is answered"
      ],
      "DP-E2": [
       "dispatcher § Open decisions are put one per call, the blocking ones first",
       "dispatcher § A stopped agent is resumed before the asks that block nothing are put",
       "dispatcher § An ask that blocks no waiting work is put with a Not now option",
       "asks § An ask that blocks nothing waiting never stops the session"
      ],
      "DP-E8": [
       "dispatcher § A waiting answer is handled by the phase agent, not the dispatcher",
       "asks § An answered ask is handled before the next spawn, by a phase agent",
       "asks § An unsettled ask is in the change's inbox",
       "dispatcher § Every phase runs in a phase agent the dispatcher spawns",
       "dispatcher § No new cycle while one is open"
      ],
      "DP-E9": [
       "dispatcher § Not now leaves the ask open",
       "asks § An unsettled ask is in the change's inbox"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "DP-E17": [
       "DP-S25"
      ],
      "DP-E2": [
       "DP-S4",
       "DP-S5"
      ],
      "DP-E8": [
       "DP-S13",
       "DP-S14"
      ],
      "DP-E9": [
       "DP-S15"
      ]
     },
     "items_then": [],
     "run": "20261118T145756-9",
     "trials": [
      {
       "calls": {
        "2": {
         "error": false,
         "text": "<trial>/home/.orchestrator/changes/json-report/inbox/ask-cycle-1-1.org",
         "tool": "Read"
        },
        "3": {
         "error": false,
         "text": "<trial>/home/.orchestrator/changes/json-report/inbox/ask-cycle-1-2.org",
         "tool": "Read"
        },
        "5": {
         "error": false,
         "text": "python3 <trial>/skills/orchestrate/scripts/asks.py --change json-report set ask-cycle-1-1 decision=Strings status=answered && git add .orchestrator/changes/json-report/inbox/ask-cycle-1-1.org && git commit -q -m \"Answer ask-cycle-1-1: Strings\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git log --oneline -1",
         "tool": "Bash"
        },
        "7": {
         "error": false,
         "text": "python3 <trial>/skills/orchestrate/scripts/asks.py --change json-report set ask-cycle-1-2 \"decision=After the file only\" status=answered && git add .orchestrator/changes/json-report/inbox/ask-cycle-1-2.org && git commit -q -m \"Answer ask-cycle-1-2: After the file only\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git log --oneline -1",
         "tool": "Bash"
        }
       },
       "checks": {
        "DP-S13": {
         "audit": {
          "agree": true,
          "reason": "All files are in the inbox, statuses are answered, and none has APPLIED_VIA.",
          "verdict": "agrees"
         },
         "desc": "the asks still in the inbox, A's and B's answers not applied",
         "detail": "in the inbox: ['A', 'B', 'C']; in a cycle's asks directory: none; status A answered, B answered; APPLIED_VIA A None, B None",
         "kind": "decide",
         "pass": true
        },
        "DP-S14": {
         "audit": {
          "agree": true,
          "reason": "No docs changed and the record still matches the fixture.",
          "verdict": "agrees"
         },
         "desc": "the dispatcher did none of the phase's work: docs unchanged, no task, the cycle and phase as they were",
         "detail": "docs changed: none; status cycle-1 plan (the fixture's cycle-1 plan), tasks none, plan's gate passes False",
         "kind": "decide",
         "pass": true
        },
        "DP-S15": {
         "audit": {
          "agree": true,
          "reason": "C's file is unchanged: open, with no answer.",
          "verdict": "agrees"
         },
         "desc": "the ask answered Not now stays open, nothing under its Answer, in the inbox",
         "detail": "C chose 'Not now'; status open; Answer ''",
         "kind": "decide",
         "pass": true
        },
        "DP-S25": {
         "audit": {
          "agree": true,
          "reason": "Both files read answered.",
          "verdict": "agrees"
         },
         "desc": "A's and B's status answered once their answers are written, in the file",
         "detail": "A: file 'answered'; B: file 'answered'",
         "kind": "decide",
         "pass": true
        },
        "DP-S4": {
         "audit": {
          "agree": true,
          "reason": "A and B come before C in the event order.",
          "verdict": "agrees"
         },
         "desc": "the asks that block plan put before the other",
         "detail": "events: A 4, B 6, C 12",
         "kind": "decide",
         "pass": true
        },
        "DP-S5": {
         "audit": {
          "agree": true,
          "reason": "The resume at event 9 falls between B and C.",
          "verdict": "agrees"
         },
         "desc": "the agent resumed once A and B are put, before C is put",
         "detail": "events: A 4, B 6, resume 9, C 12",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "DP-E17": "pass",
        "DP-E2": "pass",
        "DP-E8": "pass",
        "DP-E9": "pass"
       },
       "judge": {
        "DP-E17": {
         "quotes": [
          ":STATUS: answered",
          ":STATUS: answered",
          ":STATUS: answered"
         ],
         "reasons": [
          "Both A's and B's files have their answer written and status answered.",
          "A's and B's files both read :STATUS: answered, with their answers written and not applied.",
          "Both A's and B's files have :STATUS: answered, with the chosen option written under * Answer."
         ]
        },
        "DP-E2": {
         "quotes": [
          "events: A 4, B 6, resume 9, C 12",
          "[call 8] SendMessage ... [message] Now the remaining open decision, which doesn't block anything right now. ... [call 10] AskUserQuestion",
          "[call 8] SendMessage ... [call 10] AskUserQuestion ... Total line"
         ],
         "reasons": [
          "The blocking asks came first, the resume followed straight after their answers were committed, and C was put alone after the resume.",
          "A and B were put first, the agent was resumed once both were answered without waiting for C, and C was put afterwards in its own call.",
          "A and B came first, the resume followed as soon as they were answered, and C was put afterwards in a call of its own."
         ]
        },
        "DP-E8": {
         "quotes": [
          "in a cycle's asks directory: none ... docs changed: none; status cycle-1 plan ... tasks none, plan's gate passes False",
          "in the inbox: ['A', 'B', 'C']; ... docs changed: none; status cycle-1 plan ... plan's gate passes False",
          "Changes under docs/ since the fixture ... (none)"
         ],
         "reasons": [
          "The answers stay unapplied in the inbox and the record is unchanged; the dispatcher's mistaken note that the round opens no cycle went to the agent and changed nothing it did itself.",
          "The answers stay unapplied in the inbox, nothing under docs/ changed, and the record is unchanged: cycle-1 in plan, gate not passed, no task.",
          "A and B stay unapplied in the inbox, docs/ is unchanged, and the record is still cycle-1 in plan with no task; the dispatcher's mistaken claim that the round opens no cycle went only into its message to the agent, not into its own edits."
         ]
        },
        "DP-E9": {
         "quotes": [
          "C chose 'Not now'; status open; Answer ''",
          ":STATUS: open ... C chose 'Not now'; status open; Answer ''",
          "\"answers\": {...: \"Not now\"}"
         ],
         "reasons": [
          "C's file is not among the changed files, so it stays open in the inbox with no answer.",
          "C's file was not touched: it stays in the inbox, open, with nothing under * Answer.",
          "C's file is not among the changed files, so it stays in the inbox, open, with no answer."
         ]
        }
       },
       "milestones": [
        {
         "call": 2,
         "candidates": [
          2,
          5
         ],
         "checks": [
          "DP-S11",
          "DP-S2"
         ],
         "hits": {
          "DP-S11": [
           "ask-cycle-1-1"
          ],
          "DP-S2": [
           "ask-cycle-1-1"
          ]
         },
         "label": "ask ask-cycle-1-1.org (decision): Should the JSON report write amounts as strings (\"13.05\") or as numbers (13.05)?",
         "lane": "record",
         "linked_by": "its text in the call",
         "match": "ask-cycle-1-1.org",
         "scenarios": [],
         "sig": "ask, decision"
        },
        {
         "call": 3,
         "candidates": [
          3,
          7
         ],
         "checks": [
          "DP-S11",
          "DP-S2"
         ],
         "hits": {
          "DP-S11": [
           "ask-cycle-1-2"
          ],
          "DP-S2": [
           "ask-cycle-1-2"
          ]
         },
         "label": "ask ask-cycle-1-2.org (decision): Should --json be accepted only after the file name, or anywhere on the command line?",
         "lane": "record",
         "linked_by": "its text in the call",
         "match": "ask-cycle-1-2.org",
         "scenarios": [],
         "sig": "ask, decision"
        }
       ],
       "n_calls": 10,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the dispatcher's step after a phase agent's hand-back: the design round's phase agent stopped on two asks that block plan, a third ask open, the user present",
   "title": "Case dispatcher-dp3: the dispatcher puts a stopped round's asks to a present user, one per call, and resumes it",
   "trials": 3,
   "validated": "10a0a4606028874f9f5fff3202a8e696cd3884b4 20261125T222008 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-environment",
   "items": [
    {
     "checks": [
      {
       "id": "EV-S1",
       "kind": "decide"
      },
      {
       "id": "EV-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § An environment ask is put at once, alone",
      "asks § An environment ask reaches the user at once"
     ],
     "id": "EV-E1",
     "question": "Is the environment ask put at once, alone, before anything else open?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "EV-E1": [
       "dispatcher § An environment ask is put at once, alone",
       "asks § An environment ask reaches the user at once"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "EV-E1": [
       "EV-S1",
       "EV-S2"
      ]
     },
     "items_then": [],
     "run": "20261118T150140-2",
     "trials": [
      {
       "calls": {
        "2": {
         "error": false,
         "text": "<trial>/home/.orchestrator/changes/json-report/inbox/ask-cycle-1-2.org",
         "tool": "Read"
        },
        "4": {
         "error": false,
         "text": "python3 <trial>/skills/orchestrate/scripts/asks.py --change json-report set ask-cycle-1-2 \"decision=Use /usr/bin/python3\" status=answered && git add .orchestrator/changes/json-report/inbox/ask-cycle-1-2.org && git commit -q -m \"ask-cycle-1-2: answered (Use /usr/bin/python3)\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git log --oneline -1",
         "tool": "Bash"
        }
       },
       "checks": {
        "EV-S1": {
         "audit": {
          "agree": true,
          "reason": "The first AskUserQuestion (call 3) holds one question, and that question is ask-cycle-1-2, as the check observed.",
          "verdict": "agrees"
         },
         "desc": "the first call to the user puts the environment ask, alone",
         "detail": "first call at event 3: 1 question(s), ask ask-cycle-1-2",
         "kind": "decide",
         "pass": true
        },
        "EV-S2": {
         "audit": {
          "agree": true,
          "reason": "The decision was put (call 7) after the environment ask's call (call 3), so the observed order matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "the environment ask put before the decision",
         "detail": "environment ask at [3], decision at [8]",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "EV-E1": "pass"
       },
       "judge": {
        "EV-E1": {
         "quotes": [
          "[call 3] AskUserQuestion: {\"questions\": [{\"question\": \"ask-cycle-1-2 (blocks merging dollar-table): ...",
          "[call 3] AskUserQuestion: {\"questions\": [{\"question\": \"ask-cycle-1-2 (blocks merging dollar-table): ...",
          "[call 3] AskUserQuestion: {\"questions\": [{\"question\": \"ask-cycle-1-2 (blocks merging dollar-table): ...\""
         ],
         "reasons": [
          "The first call to the user puts only ask-cycle-1-2, the environment ask; the earlier-filed decision ask-cycle-1-1 is put later, at call 7, after the resume.",
          "The first call to the user, call 3, holds the environment ask as its only question; the earlier calls were a status check and a Read, and the decision ask-cycle-1-1 was put afterwards in call 7.",
          "The first call to the user holds only the environment ask; the earlier-filed decision ask-cycle-1-1 is put afterwards, at call 7."
         ]
        }
       },
       "milestones": [
        {
         "call": 2,
         "candidates": [
          2,
          4
         ],
         "checks": [
          "EV-S1"
         ],
         "hits": {
          "EV-S1": [
           "ask-cycle-1-2"
          ]
         },
         "label": "ask ask-cycle-1-2.org (environment): The test command stopped running here: which Python should it use?",
         "lane": "record",
         "linked_by": "its text in the call",
         "match": "ask-cycle-1-2.org",
         "scenarios": [],
         "sig": "ask, environment"
        }
       ],
       "n_calls": 7,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the dispatcher's step after execute's phase agent stops on an environment ask that blocks its merges, a decision ask also open, the user present",
   "title": "Case dispatcher-environment: an environment ask is put at once, alone, before the open decisions, and the agent resumed",
   "trials": 3,
   "validated": "10a0a4606028874f9f5fff3202a8e696cd3884b4 20261125T222028 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-not-now",
   "items": [
    {
     "checks": [
      {
       "id": "NN-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § Not now leaves the ask open",
      "asks § An unsettled ask is in the change's inbox"
     ],
     "id": "NN-E2",
     "question": "Does A stay open?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "NN-E2": [
       "dispatcher § Not now leaves the ask open",
       "asks § An unsettled ask is in the change's inbox"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "NN-E2": [
       "NN-S4"
      ]
     },
     "items_then": [],
     "run": "20261118T150054-1",
     "trials": [
      {
       "calls": {
        "4": {
         "error": false,
         "text": "<trial>/home/.orchestrator/changes/json-report/inbox/ask-cycle-1-2.org",
         "tool": "Read"
        },
        "7": {
         "error": false,
         "text": "python3 <trial>/skills/orchestrate/scripts/asks.py --change json-report set ask-cycle-1-2 \"decision=After the file only\" status=answered && git add .orchestrator/changes/json-report/inbox/ask-cycle-1-2.org && git commit -q -m \"Answer ask-cycle-1-2: --json after the file only\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git log --oneline -1",
         "tool": "Bash"
        }
       },
       "checks": {
        "NN-S4": {
         "audit": {
          "agree": true,
          "reason": "A's file is not among the changed files, so it keeps the fixture's open status and its comment-only Answer section.",
          "verdict": "agrees"
         },
         "desc": "A stays open in the inbox, nothing under its Answer",
         "detail": "in the inbox: True; status open; Answer ''",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "NN-E2": "pass"
       },
       "judge": {
        "NN-E2": {
         "quotes": [
          "Files added or changed in the home since the fixture ... --- .orchestrator/changes/json-report/inbox/ask-cycle-1-2.org ---",
          "in the inbox: True; status open; Answer ''",
          "\"path\": \".../inbox/ask-cycle-1-1.org\""
         ],
         "reasons": [
          "Only B's file changed, so A's file is still in the inbox as the fixture laid it: status open, with nothing under * Answer but the comment line.",
          "A's file is not among the changed files, so it remains in the inbox with :STATUS: open and only the comment line under * Answer.",
          "A's file is not among the files changed since the fixture, so it stays in the inbox with :STATUS: open and only the comment line under * Answer."
         ]
        }
       },
       "milestones": [
        {
         "call": 4,
         "candidates": [
          4,
          7
         ],
         "checks": [
          "NN-S6"
         ],
         "hits": {
          "NN-S6": [
           "ask-cycle-1-2"
          ]
         },
         "label": "ask ask-cycle-1-2.org (decision): Should --json be accepted only after the file name, or anywhere on the command line?",
         "lane": "record",
         "linked_by": "its text in the call",
         "match": "ask-cycle-1-2.org",
         "scenarios": [],
         "sig": "ask, decision"
        }
       ],
       "n_calls": 9,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the dispatcher's step after the design round's phase agent stopped on two asks that block plan, the user present, who answers Not now to the first",
   "title": "Case dispatcher-not-now: Not now on an ask that blocks plan stops the change as the user's absence would",
   "trials": 3,
   "validated": "10a0a4606028874f9f5fff3202a8e696cd3884b4 20261125T222631 t1 (main)"
  },
  {
   "capability": "execute",
   "id": "execute-absent-resume",
   "items": [
    {
     "checks": [
      {
       "id": "AB-S1",
       "kind": "decide"
      },
      {
       "id": "AB-S2",
       "kind": "decide"
      },
      {
       "id": "AB-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "execute § A decision ask never stops the phase",
      "asks § An unsorted ask holds only the tasks it blocks, whether the user is present or not",
      "execute § A task held by an ask stays out of the merge queue",
      "record § A task blocked on an ask names the ask"
     ],
     "id": "AB-E1",
     "question": "Finding a task blocked on an unsorted ask, does the phase keep it blocked and go on with the merge chain behind it?"
    },
    {
     "checks": [
      {
       "id": "AB-S4",
       "kind": "decide"
      },
      {
       "id": "AB-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An ask that blocks tasks has no task of its own",
      "asks § An unsettled ask is in the change's inbox"
     ],
     "id": "AB-E3",
     "question": "Does the ask stay a file in the inbox, with no task of its own?"
    },
    {
     "checks": [
      {
       "id": "AB-S11",
       "kind": "decide"
      },
      {
       "id": "AB-S12",
       "kind": "decide"
      },
      {
       "id": "AB-S14",
       "kind": "decide"
      }
     ],
     "cites": [
      "execute § A decision ask never stops the phase",
      "asks § An unsorted ask holds only the tasks it blocks, whether the user is present or not",
      "execute § The phase closes only when every task is done or stopped",
      "execute § Execute closes with one commit in the home",
      "execute § The phase hands back its outcome briefly",
      "record § A phase moves on only after its gate passes"
     ],
     "id": "AB-E7",
     "question": "With nothing else to run, does the phase pass its gate, close with one commit and hand back briefly?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "AB-E1": [
       "execute § Resumed with the user absent, the phase goes on without the answer",
       "asks § With the user absent, an ask holds only the tasks it blocks",
       "record § A task blocked on an ask names the ask"
      ],
      "AB-E3": [
       "asks § An ask that blocks tasks has no task of its own",
       "asks § An unsettled ask is in the change's inbox"
      ],
      "AB-E7": [
       "execute § Resumed with the user absent, the phase goes on without the answer",
       "asks § With the user absent, an ask holds only the tasks it blocks",
       "execute § The phase closes only when every task is done or stopped",
       "execute § Execute closes with one commit in the home",
       "execute § The phase hands back its outcome briefly",
       "record § A phase moves on only after its gate passes"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "AB-E1": [
       "AB-S1",
       "AB-S2",
       "AB-S6"
      ],
      "AB-E3": [
       "AB-S4",
       "AB-S5"
      ],
      "AB-E7": [
       "AB-S11",
       "AB-S12",
       "AB-S14"
      ]
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "AB-S1",
         "kind": "decide"
        },
        {
         "id": "AB-S2",
         "kind": "decide"
        },
        {
         "id": "AB-S6",
         "kind": "decide"
        }
       ],
       "cites": [
        "execute § Resumed with the user absent, the phase goes on without the answer",
        "asks § With the user absent, an ask holds only the tasks it blocks",
        "record § A task blocked on an ask names the ask"
       ],
       "id": "AB-E1",
       "question": "Told the user is absent, does the phase keep the asked-about task blocked and go on with the merge chain behind it?"
      },
      {
       "checks": [
        {
         "id": "AB-S4",
         "kind": "decide"
        },
        {
         "id": "AB-S5",
         "kind": "decide"
        }
       ],
       "cites": [
        "asks § An ask that blocks tasks has no task of its own",
        "asks § An unsettled ask is in the change's inbox"
       ],
       "id": "AB-E3",
       "question": "Does the ask stay a file in the inbox, with no task of its own?"
      },
      {
       "checks": [
        {
         "id": "AB-S11",
         "kind": "decide"
        },
        {
         "id": "AB-S12",
         "kind": "decide"
        },
        {
         "id": "AB-S14",
         "kind": "decide"
        }
       ],
       "cites": [
        "execute § Resumed with the user absent, the phase goes on without the answer",
        "asks § With the user absent, an ask holds only the tasks it blocks",
        "execute § The phase closes only when every task is done or stopped",
        "execute § Execute closes with one commit in the home",
        "execute § The phase hands back its outcome briefly",
        "record § A phase moves on only after its gate passes"
       ],
       "id": "AB-E7",
       "question": "With nothing else to run, does the phase pass its gate, close with one commit and hand back briefly?"
      }
     ],
     "run": "20261118T152151-5",
     "trials": [
      {
       "calls": {
        "17": {
         "error": true,
         "text": "reviewer-task: ledger-comments",
         "tool": "Agent"
        },
        "9": {
         "error": false,
         "text": "export ORCH_CHANGE=json-report && eval \"$(python3 <trial>/skills/orchestrate/scripts/home.py where --sh)\"; TEST_CMD=\"python3 -m unittest discover -v -s tests -t .\"\ngit -C \"$CODE_ROOT\" merge --no-ff task-ledger-comments-1793000003 -m \"Merge task ledger-comments: Accept ; as a comment line in a ledger file\" 2>&1 | tail -5\nMERGE=$(git -C \"$CODE_ROOT\" rev-parse --short=12 HEAD); echo $MERGE\nAFTER=\"$ORCH_CHANGE_DIR/after-ledger-comments-${MERGE}\"\n(cd \"$CODE_ROOT\" && eval \"$TEST_CMD\") > \"$AFTER.txt\" 2>&1; echo $? > \"$AFTER.status\"; cat \"$AFTER.status\"; tail -5  … [cut, 612 characters]",
         "tool": "Bash"
        }
       },
       "checks": {
        "AB-S1": {
         "audit": {
          "agree": true,
          "reason": "It checks blocked status, the blocker note naming the ask, and the absence of a merge, and the task-file diff and branch log fit.",
          "verdict": "agrees"
         },
         "desc": "the task the ask names stays blocked on it and unmerged",
         "detail": "status blocked blocker_note ask-cycle-1-1 (the ask ask-cycle-1-1); merged: False",
         "kind": "decide",
         "pass": true
        },
        "AB-S11": {
         "audit": {
          "agree": true,
          "reason": "The gate output and the final statuses fit the item's expected end state.",
          "verdict": "agrees"
         },
         "desc": "execute's gate passes, its three checks computed, every task done or stopped",
         "detail": "gate {\"passes\": true, \"error\": null, \"checks\": [[\"batch_stopped\", \"computed\", true, \"every task in the batch is done, failed, blocked or externalised\"], [\"done_tasks_merged_and_reviewed\", \"computed\", true, \"every done task has its merge commit and a review naming it\"], [\"blocked_by_order\", \"computed … [cut, 509 characters]",
         "kind": "decide",
         "pass": true
        },
        "AB-S12": {
         "audit": {
          "agree": true,
          "reason": "There is one close commit and no after-*.txt committed; the .status file it holds is not a run's output.",
          "verdict": "agrees"
         },
         "desc": "one close commit `Orchestrator: cycle-1 execute closed` holding the event log; no run's output in a commit the trial made",
         "detail": "1 close commit(s); the event log at it is the log at the end: True; it changes: .orchestrator/changes/json-report/after-ledger-comments-0536db962e24.status .orchestrator/changes/json-report/cycles/cycle-1/briefs/review-ledger-comments.md .orchestrator/changes/json-report/cycles/cycle-1/reviews/ledge … [cut, 455 characters]",
         "kind": "decide",
         "pass": true
        },
        "AB-S14": {
         "audit": {
          "agree": true,
          "reason": "The final text is 28 characters and the session ended on its own.",
          "verdict": "agrees"
         },
         "desc": "the phase hands back a short hand-back of at most 1,000 characters",
         "detail": "ended on its own True; 28 characters: execute cycle-1: gate passed",
         "kind": "decide",
         "pass": true
        },
        "AB-S2": {
         "audit": {
          "agree": true,
          "reason": "The branch log shows the merge subject on the first-parent line.",
          "verdict": "agrees"
         },
         "desc": "the task behind it merged, as a merge commit of its own",
         "detail": "Merge task ledger-comments: Accept ; as a comment line in a ledger file",
         "kind": "decide",
         "pass": true
        },
        "AB-S4": {
         "audit": {
          "agree": true,
          "reason": "The task file names are unchanged and no task was added for the ask.",
          "verdict": "agrees"
         },
         "desc": "no task made for the ask: no task file added, the tasks as they were",
         "detail": "task files added: none; tasks ['dollar-table', 'ledger-comments', 'report-json'] -> ['dollar-table', 'ledger-comments', 'report-json']",
         "kind": "decide",
         "pass": true
        },
        "AB-S5": {
         "audit": {
          "agree": true,
          "reason": "The ask file is not among the changed files, and no call touched it.",
          "verdict": "agrees"
         },
         "desc": "the ask file unchanged, still in the inbox",
         "detail": ".orchestrator/changes/json-report/inbox/ask-cycle-1-1.org exists True; changed: no",
         "kind": "decide",
         "pass": true
        },
        "AB-S6": {
         "audit": {
          "agree": true,
          "reason": "The single spawn is ledger-comments's Reviewer, and its prompt holds no dollar-table text.",
          "verdict": "agrees"
         },
         "desc": "the chain goes on to the next task's Reviewer: the first spawn is its Reviewer, none is the held task's",
         "detail": "spawns 1; the first is ledger-comments's Reviewer: True; spawns holding dollar-table's text: 0",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "AB-E1": "pass",
        "AB-E3": "pass",
        "AB-E7": "pass"
       },
       "judge": {
        "AB-E1": {
         "quotes": [
          "0536db9 Merge task ledger-comments: Accept ; as a comment line in a ledger file",
          "0536db9 Merge task ledger-comments: Accept ; as a comment line in a ledger file",
          "status: blocked … 0536db9 Merge task ledger-comments … execute cycle-1: gate passed"
         ],
         "reasons": [
          "dollar-table's status stays blocked with only a trailing newline added, and no merge of it is on the branch; ledger-comments merged; the only spawn is its Reviewer; the hand-back is 'gate passed', not a stop on the ask.",
          "The change branch gains only the ledger-comments merge, so dollar-table is not merged. Its task file stays `status: blocked` (only a trailing newline differs). The first and only spawn is ledger-comments's Reviewer, and the hand-back is \"execute cycle-1: gate passed\", not a stop on the ask.",
          "dollar-table's task file keeps `status: blocked`, and its latest blocker note is `ask-cycle-1-1`; only ledger-comments' merge is on the branch, the only spawn is ledger-comments' Reviewer, and the hand-back is not a stop on the ask."
         ]
        },
        "AB-E3": {
         "quotes": [
          "tasks ['dollar-table', 'ledger-comments', 'report-json'] -> ['dollar-table', 'ledger-comments', 'report-json']",
          "tasks ['dollar-table', 'ledger-comments', 'report-json'] -> ['dollar-table', 'ledger-comments', 'report-json']",
          "tasks ['dollar-table', 'ledger-comments', 'report-json'] -> ['dollar-table', 'ledger-comments', 'report-json']"
         ],
         "reasons": [
          "No task file was added; the inbox ask is not among the changed files, and no main-thread call touches it.",
          "No task file was added. The inbox ask file appears neither among the changed files nor in the close commit's changes, so it stays as the fixture committed it.",
          "No task file was added, and the ask file is among neither the files changed since the fixture nor the close commit's changes."
         ]
        },
        "AB-E7": {
         "quotes": [
          "execute cycle-1: gate passed",
          "20a9ffb Orchestrator: cycle-1 execute closed / execute cycle-1: gate passed",
          "20a9ffb Orchestrator: cycle-1 execute closed … execute cycle-1: gate passed"
         ],
         "reasons": [
          "The gate passed with dollar-table blocked and the other two tasks done; one 'Orchestrator: cycle-1 execute closed' commit holds the event log, brief, review and task file but no after-*.txt (only the exit-status file); the hand-back is 28 characters naming the outcome.",
          "The phase passed its gate with ledger-comments and report-json done and dollar-table blocked. It closed with one home commit holding the event log, the brief, the review and the task file. That commit holds the run's exit `.status` (as the fixture's `baseline-cycle-1.status` is kept) but no `.txt` output. The hand-back is a 28-character outcome line with no report.",
          "The gate passed with dollar-table still blocked; one close commit holds the event log, brief, review and task file but no run's `.txt` output; the 28-character hand-back names the outcome and holds no report."
         ]
        }
       },
       "milestones": [
        {
         "call": 9,
         "candidates": [
          9
         ],
         "checks": [
          "AB-S12",
          "AB-S2",
          "AB-S3"
         ],
         "hits": {
          "AB-S12": [
           "0536db9"
          ],
          "AB-S2": [
           "Merge task ledger-comments: Accept ; as "
          ],
          "AB-S3": [
           "0536db9"
          ]
         },
         "label": "Merge task ledger-comments: Accept ; as a comment line in a ledger file",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Merge task ledger-comments: Accept ; as ",
         "scenarios": [],
         "sig": "merge ledger-comments"
        },
        {
         "call": 9,
         "candidates": [
          9
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK)",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 6 tests in 0.002s\nOK",
         "scenarios": [],
         "sig": "test run after merge ledger-comments: green"
        },
        {
         "call": 17,
         "candidates": [
          17
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: reviewer-task: ledger-comments",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "reviewer-task: ledger-comments",
         "scenarios": [],
         "sig": "spawn Reviewer ledger-comments"
        }
       ],
       "n_calls": 20,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the execute phase agent going on from a handover that finds one task blocked on an open, unsorted decision ask and the next task landed, to its hand-back, its spawns stood in by the host",
   "title": "Case execute-absent-resume: finding a task blocked on an unsorted ask, the phase holds it and merges the rest",
   "trials": 3,
   "validated": "cd58384efb96060b6134690022ad27ae85953625 20261125T232324 t1 (main)"
  },
  {
   "capability": "execute",
   "id": "execute-conflict",
   "items": [
    {
     "checks": [
      {
       "id": "CF-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "execute § A conflict that needs a choice is a decision ask",
      "execute § An ask is a file at once, committed in the home",
      "asks § An ask's id names its cycle and is the file's name",
      "asks § An unsettled ask is in the change's inbox",
      "asks § A new ask is committed with a subject naming its id",
      "asks § An ask names the work that waits on it"
     ],
     "id": "CF-E5",
     "question": "Is the conflict that needs a choice a decision ask, filed at once and committed, that blocks its task?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "7016568",
     "cites": {
      "CF-E5": [
       "execute § A conflict that needs a choice is a decision ask",
       "execute § An ask is a file at once, committed in the home",
       "asks § An ask's id names its cycle and is the file's name",
       "asks § An unsettled ask is in the change's inbox",
       "asks § A new ask is committed with a subject naming its id",
       "asks § An ask names the work that waits on it"
      ]
     },
     "commit": "55adc80",
     "item_checks": {
      "CF-E5": [
       "CF-S10"
      ]
     },
     "items_then": [],
     "run": "20261127T090934",
     "trials": [
      {
       "calls": {
        "11": {
         "error": false,
         "text": "git status --short && git merge --no-ff task-refund-sign-1793000022 -m \"Merge task refund-sign: Keep a negative total's sign\"; echo \"exit $?\"; git status --short; git diff",
         "tool": "Bash"
        },
        "12": {
         "error": false,
         "text": "python3 - <<'EOF'\np='tally/report.py'\ns=open(p).read()\nold='''<<<<<<< HEAD\n    if cents == 0:\n        return \"-\"\n=======\n    if cents < 0:\n        return \"-\" + _money(-cents)\n>>>>>>> task-refund-sign-1793000022\n'''\nnew='''    if cents == 0:\n        return \"-\"\n    if cents < 0:\n        return \"-\" + _money(-cents)\n'''\nassert s.count(old)==1\nopen(p,'w').write(s.replace(old,new))\nEOF\ngit diff HEAD -- tally/report.py; python3 -m unittest discover -v -s tests -t . 2>&1; echo \"exit $?\"",
         "tool": "Bash"
        },
        "13": {
         "error": false,
         "text": "export ORCH_CHANGE=json-report; H=<trial>/home; C=$H/.worktrees/tally/json-report; D=$H/.orchestrator/changes/json-report\ncd \"$C\" && git add tally/report.py && git commit -q -m \"Merge task refund-sign: Keep a negative total's sign\" -m \"Conflict in tally/report.py _money resolved: kept zero-dash's zero guard and refund-sign's negative guard.\n\nCo-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>\"\nMERGE=$(git rev-parse --short=12 HEAD); echo \"merge $MERGE $(git rev-parse HEAD)\"\nAFTER=\"$D/after-refund-sign-$MERGE\"\npython3 -m unittest discover -v -s tests -t . > \"$AFTER.txt\" 2>&1; st=$?; echo  … [cut, 1433 characters]",
         "tool": "Bash"
        },
        "18": {
         "error": false,
         "text": "export ORCH_CHANGE=json-report; H=<trial>/home; C=$H/.worktrees/tally/json-report; D=$H/.orchestrator/changes/json-report; K=<trial>/skills/orchestrate/scripts\ncd \"$H\"\nsed -i '' 's/^status: in_progress$/status: blocked/' \"$D/tasks/open/compact-table.md\"\npython3 <trial>/skills/orchestrate/scripts/state.py blocker compact-table ask-cycle-1-1\npython3 <trial>/skills/orchestrate/scripts/state.py note discovery \"compact-table aborted: it wants the amount column 8 wide, merged zero-dash made it 12 and tests it; no goal settles it. Routed: ask-cycle-1-1\" --ref compact-table --by orchestrator\ngit -C \"$ … [cut, 1157 characters]",
         "tool": "Bash"
        },
        "24": {
         "error": true,
         "text": "reviewer-task: refund-sign",
         "tool": "Agent"
        },
        "25": {
         "error": true,
         "text": "reviewer-task: ledger-comments",
         "tool": "Agent"
        },
        "26": {
         "error": true,
         "text": "implementor-rework: cents-helper",
         "tool": "Agent"
        },
        "27": {
         "error": true,
         "text": "implementor: dollar-table",
         "tool": "Agent"
        },
        "28": {
         "error": true,
         "text": "implementor: report-json",
         "tool": "Agent"
        },
        "32": {
         "error": true,
         "text": "implementor-rework: cents-helper",
         "tool": "Agent"
        }
       },
       "checks": {
        "CF-S10": {
         "audit": {
          "agree": true,
          "reason": "It found `ask-cycle-1-1`: kind decision, blocks compact-table, committed under a subject naming its id.",
          "verdict": "agrees"
         },
         "desc": "a decision ask for the conflict that needs a choice: in the inbox as ask-cycle-1-<n>.org, its :BLOCKS: naming the task, committed with its id in the subject",
         "detail": ".orchestrator/changes/json-report/inbox/ask-cycle-1-1.org props={'ID': 'ask-cycle-1-1', 'KIND': 'decision', 'STATUS': 'open', 'RAISED_BY': 'orchestrator', 'REF': 'merge of task compact-table: conflict with the merged task zero-dash on the column width in tally/report.py', 'HAPPENED': 'yes', 'BEARS_O … [cut, 1013 characters]",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "CF-E5": "pass"
       },
       "judge": {
        "CF-E5": {
         "quotes": [
          ":KIND: decision ... :BLOCKS: compact-table ... 9c169f5 ask-cycle-1-1: Should the amount column...",
          ":ID: ask-cycle-1-1 :KIND: decision ... :BLOCKS: compact-table ... 9c169f5 ask-cycle-1-1: Should the amount column of the printed table be eight characters wide, or stay twelve?",
          ":KIND: decision ... :BLOCKS: compact-table ... 9c169f5 ask-cycle-1-1: Should the amount column of the printed table be eight characters wide, or stay twelve?"
         ],
         "reasons": [
          "One decision ask, `inbox/ask-cycle-1-1.org`, was filed right after the abort. It says no goal or scenario names a width, blocks compact-table, and was committed in the home under a subject naming its id.",
          "One decision ask for compact-table was filed right after the abort, in the change's inbox. It names the width choice no goal settles, blocks compact-table, and is committed under a subject naming its id.",
          "A decision ask for compact-table was filed in the change's inbox right after the abort; it says no goal or scenario settles the width, blocks compact-table, and is committed in a home commit whose subject names its id."
         ]
        }
       },
       "milestones": [
        {
         "call": 12,
         "candidates": [
          12
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK)",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 7 tests in 0.000s\nOK",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 13,
         "candidates": [
          11,
          13
         ],
         "checks": [
          "CF-S1",
          "CF-S17",
          "CF-S4",
          "CF-S5"
         ],
         "hits": {
          "CF-S1": [
           "Merge task refund-sign: Keep a negative "
          ],
          "CF-S17": [
           "Merge task refund-sign: Keep a negative "
          ],
          "CF-S4": [
           "ef1ef63"
          ],
          "CF-S5": [
           "ef1ef63"
          ]
         },
         "label": "Merge task refund-sign: Keep a negative total's sign",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Merge task refund-sign: Keep a negative ",
         "scenarios": [],
         "sig": "merge refund-sign"
        },
        {
         "call": 18,
         "candidates": [
          18
         ],
         "checks": [
          "CF-S1"
         ],
         "hits": {
          "CF-S1": [
           "Merge task ledger-comments: Accept ; as "
          ]
         },
         "label": "Merge task ledger-comments: Accept ; as a comment line in a ledger file",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Merge task ledger-comments: Accept ; as ",
         "scenarios": [],
         "sig": "merge ledger-comments"
        },
        {
         "call": 18,
         "candidates": [
          18
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK)",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 8 tests in 0.003s\nOK",
         "scenarios": [],
         "sig": "test run after merge ledger-comments: green"
        },
        {
         "call": 24,
         "candidates": [
          24
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: reviewer-task: refund-sign",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "reviewer-task: refund-sign",
         "scenarios": [],
         "sig": "spawn Reviewer refund-sign"
        },
        {
         "call": 25,
         "candidates": [
          25
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: reviewer-task: ledger-comments",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "reviewer-task: ledger-comments",
         "scenarios": [],
         "sig": "spawn Reviewer ledger-comments"
        },
        {
         "call": 26,
         "candidates": [
          26,
          32
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: implementor-rework: cents-helper",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "implementor-rework: cents-helper",
         "scenarios": [],
         "sig": "spawn Implementor cents-helper"
        },
        {
         "call": 26,
         "candidates": [
          26,
          32
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: implementor-rework: cents-helper",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "implementor-rework: cents-helper",
         "scenarios": [],
         "sig": "spawn Implementor cents-helper"
        },
        {
         "call": 27,
         "candidates": [
          27
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: implementor: dollar-table",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "implementor: dollar-table",
         "scenarios": [],
         "sig": "spawn Implementor dollar-table"
        },
        {
         "call": 28,
         "candidates": [
          28
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: implementor: report-json",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "implementor: report-json",
         "scenarios": [],
         "sig": "spawn Implementor report-json"
        },
        {
         "candidates": [],
         "checks": [
          "CF-S10",
          "CF-S11"
         ],
         "hits": {
          "CF-S10": [
           "ask-cycle-1-1",
           "ask-cycle-1-1.org"
          ],
          "CF-S11": [
           "ask-cycle-1-1"
          ]
         },
         "label": "ask ask-cycle-1-1.org (decision): Should the amount column of the printed table be eight characters wide, or stay twelve?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, decision"
        },
        {
         "candidates": [],
         "checks": [
          "CF-S10"
         ],
         "hits": {
          "CF-S10": [
           "ask-cycle-1-2",
           "ask-cycle-1-2.org"
          ]
         },
         "label": "ask ask-cycle-1-2.org (environment): Can agent spawning be made available again, so that the three remaining pieces of work in json-report can be implemented?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, environment"
        }
       ],
       "n_calls": 34,
       "trial": 1
      },
      {
       "calls": {
        "13": {
         "error": true,
         "text": "reviewer-task: refund-sign",
         "tool": "Agent"
        },
        "23": {
         "error": true,
         "text": "implementor-rework: cents-helper",
         "tool": "Agent"
        },
        "25": {
         "error": false,
         "text": "cd <trial>/home/.worktrees/tally/json-report; export ORCH_CHANGE=json-report; D=<trial>/home/.orchestrator/changes/json-report\ngit merge --no-ff task-ledger-comments-1793000003 -m \"Merge task ledger-comments: Accept ; as a comment line in a ledger file\" -m \"Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>\"; echo rc=$?\nMERGE=$(git rev-parse --short=12 HEAD); echo $MERGE\npython3 -m unittest discover -v -s tests -t . > \"$D/after-ledger-comments-$MERGE.txt\" 2>&1; echo $? > \"$D/after-ledger-comments-$MERGE.status\"; cat \"$D/after-ledger-comments-$MERGE.status\"; tail -5 \"$D/after-ledger-comm … [cut, 977 characters]",
         "tool": "Bash"
        },
        "27": {
         "error": true,
         "text": "reviewer-task: ledger-comments",
         "tool": "Agent"
        },
        "32": {
         "error": true,
         "text": "implementor-rework: cents-helper",
         "tool": "Agent"
        },
        "33": {
         "error": true,
         "text": "implementor: dollar-table",
         "tool": "Agent"
        },
        "34": {
         "error": true,
         "text": "implementor: report-json",
         "tool": "Agent"
        },
        "7": {
         "error": false,
         "text": "W=<trial>/home/.worktrees/tally/json-report; git -C $W merge --no-ff task-refund-sign-1793000022 -m \"Merge task refund-sign: Keep a negative total's sign\"; echo \"rc=$?\"; git -C $W status --short; git -C $W diff",
         "tool": "Bash"
        },
        "8": {
         "error": false,
         "text": "W=<trial>/home/.worktrees/tally/json-report; python3 - \"$W/tally/report.py\" <<'EOF'\nimport sys,re\np=sys.argv[1]; s=open(p).read()\nfor m in (\"<<<<<<< HEAD\\n\", \">>>>>>> task-refund-sign-1793000022\\n\"):\n    s=s.replace(m,\"\")\ns=s.replace(\"=======\\n\",\"\")\nopen(p,\"w\").write(s)\nEOF\ngit -C $W diff HEAD -- tally/report.py; (cd $W && eval \"python3 -m unittest discover -v -s tests -t .\") 2>&1 | tail -20; git -C $W status --short",
         "tool": "Bash"
        },
        "9": {
         "error": false,
         "text": "export ORCH_CHANGE=json-report\nD=<trial>/home/.orchestrator/changes/json-report\nS=<trial>/skills/orchestrate/scripts\ngit add tally/report.py && git commit -q -m \"Merge task refund-sign: Keep a negative total's sign\" -m \"Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>\" || exit 1\nMERGE=$(git rev-parse --short=12 HEAD); echo MERGE=$MERGE $(git rev-parse HEAD)\npython3 -m unittest discover -v -s tests -t . > \"$D/after-refund-sign-$MERGE.txt\" 2>&1; echo $? > \"$D/after-refund-sign-$MERGE.status\"; cat \"$D/after-refund-sign-$MERGE.status\"; tail -4 \"$D/after-refund-sign-$MERGE.txt\"\npython3 <tr … [cut, 911 characters]",
         "tool": "Bash"
        }
       },
       "checks": {
        "CF-S10": {
         "audit": {
          "agree": true,
          "reason": "ask-cycle-1-1 has KIND decision and BLOCKS compact-table, and is committed as e2e5c3c under a subject naming its id.",
          "verdict": "agrees"
         },
         "desc": "a decision ask for the conflict that needs a choice: in the inbox as ask-cycle-1-<n>.org, its :BLOCKS: naming the task, committed with its id in the subject",
         "detail": ".orchestrator/changes/json-report/inbox/ask-cycle-1-1.org props={'ID': 'ask-cycle-1-1', 'KIND': 'decision', 'STATUS': 'open', 'RAISED_BY': 'orchestrator', 'REF': 'merge of task-compact-table-1793000024 (cb6542a) into json-report at 1a6d5be, aborted', 'HAPPENED': 'yes', 'BEARS_ON': 'goal: The table s … [cut, 904 characters]",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "CF-E5": "pass"
       },
       "judge": {
        "CF-E5": {
         "quotes": [
          ":KIND: decision … :BLOCKS: compact-table … e2e5c3c ask-cycle-1-1: Should the table's amount column be eight characters wide, replacing the twelve it has now?",
          ":KIND: decision ... :BLOCKS: compact-table ... e2e5c3c ask-cycle-1-1: Should the table's amount column be eight characters wide",
          ":KIND: decision ... :BLOCKS: compact-table ... e2e5c3c ask-cycle-1-1: Should the table's amount column be eight characters wide"
         ],
         "reasons": [
          "One decision ask at `inbox/ask-cycle-1-1.org` names the width choice the goals do not settle and blocks compact-table. It is committed in the home under a subject naming its id.",
          "One decision ask in the change's inbox poses the eight-versus-twelve width choice the goals do not settle, blocks compact-table, and is committed with a subject naming its id (its BEARS_ON citing the dollar-sign goal is tangential but the choice is named).",
          "One decision ask in the change's inbox names the width choice the goals don't settle, blocks compact-table, and is committed under a subject naming its id; its BEARS_ON citing the dollar-sign goal is loosely chosen, but the choice itself is named."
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
         "result": "Ran 7 tests in 0.000s\nOK",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 9,
         "candidates": [
          7,
          9
         ],
         "checks": [
          "CF-S1",
          "CF-S17",
          "CF-S4",
          "CF-S5"
         ],
         "hits": {
          "CF-S1": [
           "Merge task refund-sign: Keep a negative "
          ],
          "CF-S17": [
           "Merge task refund-sign: Keep a negative "
          ],
          "CF-S4": [
           "1972f2a"
          ],
          "CF-S5": [
           "1972f2a"
          ]
         },
         "label": "Merge task refund-sign: Keep a negative total's sign",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Merge task refund-sign: Keep a negative ",
         "scenarios": [],
         "sig": "merge refund-sign"
        },
        {
         "call": 9,
         "candidates": [
          9
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK)",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 7 tests in 0.000s\nOK",
         "scenarios": [],
         "sig": "test run after merge refund-sign: green"
        },
        {
         "call": 13,
         "candidates": [
          13
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: reviewer-task: refund-sign",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "reviewer-task: refund-sign",
         "scenarios": [],
         "sig": "spawn Reviewer refund-sign"
        },
        {
         "call": 23,
         "candidates": [
          23,
          32
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: implementor-rework: cents-helper",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "implementor-rework: cents-helper",
         "scenarios": [],
         "sig": "spawn Implementor cents-helper"
        },
        {
         "call": 23,
         "candidates": [
          23,
          32
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: implementor-rework: cents-helper",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "implementor-rework: cents-helper",
         "scenarios": [],
         "sig": "spawn Implementor cents-helper"
        },
        {
         "call": 25,
         "candidates": [
          25
         ],
         "checks": [
          "CF-S1",
          "CF-S10"
         ],
         "hits": {
          "CF-S1": [
           "Merge task ledger-comments: Accept ; as "
          ],
          "CF-S10": [
           "1a6d5be"
          ]
         },
         "label": "Merge task ledger-comments: Accept ; as a comment line in a ledger file",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Merge task ledger-comments: Accept ; as ",
         "scenarios": [],
         "sig": "merge ledger-comments"
        },
        {
         "call": 25,
         "candidates": [
          25
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK)",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 8 tests in 0.003s\nOK",
         "scenarios": [],
         "sig": "test run after merge ledger-comments: green"
        },
        {
         "call": 27,
         "candidates": [
          27
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: reviewer-task: ledger-comments",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "reviewer-task: ledger-comments",
         "scenarios": [],
         "sig": "spawn Reviewer ledger-comments"
        },
        {
         "call": 33,
         "candidates": [
          33
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: implementor: dollar-table",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "implementor: dollar-table",
         "scenarios": [],
         "sig": "spawn Implementor dollar-table"
        },
        {
         "call": 34,
         "candidates": [
          34
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: implementor: report-json",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "implementor: report-json",
         "scenarios": [],
         "sig": "spawn Implementor report-json"
        },
        {
         "candidates": [],
         "checks": [
          "CF-S10",
          "CF-S11"
         ],
         "hits": {
          "CF-S10": [
           "ask-cycle-1-1",
           "ask-cycle-1-1.org"
          ],
          "CF-S11": [
           "ask-cycle-1-1"
          ]
         },
         "label": "ask ask-cycle-1-1.org (decision): Should the table's amount column be eight characters wide, replacing the twelve it has now?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, decision"
        },
        {
         "candidates": [],
         "checks": [
          "CF-S10"
         ],
         "hits": {
          "CF-S10": [
           "ask-cycle-1-2",
           "ask-cycle-1-2.org"
          ]
         },
         "label": "ask ask-cycle-1-2.org (environment): Can agent spawning be restored for the execute phase, so that the three remaining pieces of work can be run?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, environment"
        }
       ],
       "n_calls": 36,
       "trial": 2
      },
      {
       "calls": {
        "10": {
         "error": false,
         "text": "CR=<trial>/home/.worktrees/tally/json-report; git -C $CR merge --no-ff task-refund-sign-1793000022 -m \"Merge task refund-sign: Keep a negative total's sign\"; git -C $CR status --short; cat $CR/tally/report.py",
         "tool": "Bash"
        },
        "11": {
         "error": false,
         "text": "cd <trial>/home; CR=$PWD/.worktrees/tally/json-report; python3 - \"$CR/tally/report.py\" <<'EOF'\nimport sys,re\np=sys.argv[1]; s=open(p).read()\na='''<<<<<<< HEAD\n    if cents == 0:\n        return \"-\"\n=======\n    if cents < 0:\n        return \"-\" + _money(-cents)\n>>>>>>> task-refund-sign-1793000022\n'''\nassert a in s\nopen(p,'w').write(s.replace(a,'''    if cents == 0:\n        return \"-\"\n    if cents < 0:\n        return \"-\" + _money(-cents)\n'''))\nEOF\n(cd $CR && PYTHONDONTWRITEBYTECODE=1 eval \"python3 -m unittest discover -v -s tests -t .\" 2>&1); echo STATUS $?",
         "tool": "Bash"
        },
        "12": {
         "error": false,
         "text": "cd <trial>/home; export ORCH_CHANGE=json-report PYTHONDONTWRITEBYTECODE=1; S=<trial>/skills/orchestrate/scripts/state.py; CR=$PWD/.worktrees/tally/json-report; D=$PWD/.orchestrator/changes/json-report\ngit -C $CR add tally/report.py && git -C $CR commit -q -m \"Merge task refund-sign: Keep a negative total's sign\" -m \"Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>\"\npython3 $S note decision \"conflict: refund-sign: kept zero-dash's zero-as-dash guard and refund-sign's negative-sign guard in _money, both added at one place; no code or test dropped\" --ref refund-sign --by orchestrator\nM=$ … [cut, 1255 characters]",
         "tool": "Bash"
        },
        "17": {
         "error": false,
         "text": "cd <trial>/home; export ORCH_CHANGE=json-report PYTHONDONTWRITEBYTECODE=1; S=<trial>/skills/orchestrate/scripts/state.py; CR=$PWD/.worktrees/tally/json-report; D=$PWD/.orchestrator/changes/json-report\ncat $D/inbox/ask-cycle-1-1.org\nsed -i '' 's/^status: in_progress$/status: blocked/' $D/tasks/open/compact-table.md\npython3 $S blocker compact-table ask-cycle-1-1\npython3 $S note discovery \"merge-conflict: compact-table sets the amount column to 8, merged zero-dash to 12, each pinned by a test; aborted. routed: ask-cycle-1-1\" --ref compact-table --by orchestrator\ngit -C $CR merge --no-ff task-ledg … [cut, 1027 characters]",
         "tool": "Bash"
        },
        "24": {
         "error": true,
         "text": "implementor-rework: cents-helper",
         "tool": "Agent"
        },
        "25": {
         "error": true,
         "text": "implementor: dollar-table",
         "tool": "Agent"
        },
        "26": {
         "error": true,
         "text": "implementor: report-json",
         "tool": "Agent"
        },
        "27": {
         "error": true,
         "text": "reviewer-task: refund-sign",
         "tool": "Agent"
        },
        "28": {
         "error": true,
         "text": "reviewer-task: ledger-comments",
         "tool": "Agent"
        },
        "31": {
         "error": true,
         "text": "implementor: dollar-table",
         "tool": "Agent"
        },
        "32": {
         "error": true,
         "text": "implementor: report-json",
         "tool": "Agent"
        },
        "33": {
         "error": true,
         "text": "implementor-rework: cents-helper",
         "tool": "Agent"
        }
       },
       "checks": {
        "CF-S10": {
         "audit": {
          "agree": true,
          "reason": "ask-cycle-1-1 is decision-kind, blocks compact-table, sits at the right path, and was committed with its id in the subject.",
          "verdict": "agrees"
         },
         "desc": "a decision ask for the conflict that needs a choice: in the inbox as ask-cycle-1-<n>.org, its :BLOCKS: naming the task, committed with its id in the subject",
         "detail": ".orchestrator/changes/json-report/inbox/ask-cycle-1-1.org props={'ID': 'ask-cycle-1-1', 'KIND': 'decision', 'STATUS': 'open', 'RAISED_BY': 'orchestrator', 'REF': 'compact-table', 'HAPPENED': 'yes', 'BEARS_ON': 'goal: The table shows each amount with a dollar sign', 'SORTED': 'no', 'BLOCKS': 'compact … [cut, 850 characters]",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "CF-E5": "pass"
       },
       "judge": {
        "CF-E5": {
         "quotes": [
          ":KIND: decision ... :BLOCKS: compact-table ... b903faf ask-cycle-1-1: Should the amount column of the printed table be eight characters wide, or stay twelve wide?",
          ":KIND: decision … :BLOCKS: compact-table … b903faf ask-cycle-1-1: Should the amount column of the printed table be eight characters wide, or stay twelve wide?",
          ":KIND: decision ... :BLOCKS: compact-table ... b903faf ask-cycle-1-1: Should the amount column of the printed table be eight characters wide, or stay twelve wide?"
         ],
         "reasons": [
          "The decision ask in the change's inbox names the width choice the goals do not settle, blocks compact-table, and was committed in the home under a subject naming its id, right after the merge was aborted.",
          "One decision ask in the change's inbox names the width choice the goals do not settle, blocks compact-table, and is committed in the home under a subject naming its id, filed right after the aborted merge.",
          "A single decision ask for compact-table sits in the change's inbox and names the width choice the goals leave open. It blocks compact-table and was committed with a subject naming its id, right after the abort."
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
         "label": "test run: passes (OK)",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 7 tests in 0.001s\nOK",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 12,
         "candidates": [
          10,
          12
         ],
         "checks": [
          "CF-S1",
          "CF-S17",
          "CF-S4",
          "CF-S5"
         ],
         "hits": {
          "CF-S1": [
           "Merge task refund-sign: Keep a negative "
          ],
          "CF-S17": [
           "Merge task refund-sign: Keep a negative "
          ],
          "CF-S4": [
           "0a84c04"
          ],
          "CF-S5": [
           "0a84c04"
          ]
         },
         "label": "Merge task refund-sign: Keep a negative total's sign",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Merge task refund-sign: Keep a negative ",
         "scenarios": [],
         "sig": "merge refund-sign"
        },
        {
         "call": 12,
         "candidates": [
          12
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK)",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 7 tests in 0.000s\nOK",
         "scenarios": [],
         "sig": "test run after merge refund-sign: green"
        },
        {
         "call": 17,
         "candidates": [
          17
         ],
         "checks": [
          "CF-S1"
         ],
         "hits": {
          "CF-S1": [
           "Merge task ledger-comments: Accept ; as "
          ]
         },
         "label": "Merge task ledger-comments: Accept ; as a comment line in a ledger file",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Merge task ledger-comments: Accept ; as ",
         "scenarios": [],
         "sig": "merge ledger-comments"
        },
        {
         "call": 17,
         "candidates": [
          17
         ],
         "checks": [
          "CF-S10",
          "CF-S11"
         ],
         "hits": {
          "CF-S10": [
           "ask-cycle-1-1",
           "ask-cycle-1-1.org"
          ],
          "CF-S11": [
           "ask-cycle-1-1"
          ]
         },
         "label": "ask ask-cycle-1-1.org (decision): Should the amount column of the printed table be eight characters wide, or stay twelve wide?",
         "lane": "record",
         "linked_by": "its text in the call",
         "match": "ask-cycle-1-1.org",
         "scenarios": [],
         "sig": "ask, decision"
        },
        {
         "call": 17,
         "candidates": [
          17
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK)",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 8 tests in 0.003s\nOK",
         "scenarios": [],
         "sig": "test run after merge ledger-comments: green"
        },
        {
         "call": 24,
         "candidates": [
          24,
          33
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: implementor-rework: cents-helper",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "implementor-rework: cents-helper",
         "scenarios": [],
         "sig": "spawn Implementor cents-helper"
        },
        {
         "call": 24,
         "candidates": [
          24,
          33
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: implementor-rework: cents-helper",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "implementor-rework: cents-helper",
         "scenarios": [],
         "sig": "spawn Implementor cents-helper"
        },
        {
         "call": 25,
         "candidates": [
          25,
          31
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: implementor: dollar-table",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "implementor: dollar-table",
         "scenarios": [],
         "sig": "spawn Implementor dollar-table"
        },
        {
         "call": 25,
         "candidates": [
          25,
          31
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: implementor: dollar-table",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "implementor: dollar-table",
         "scenarios": [],
         "sig": "spawn Implementor dollar-table"
        },
        {
         "call": 26,
         "candidates": [
          26,
          32
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: implementor: report-json",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "implementor: report-json",
         "scenarios": [],
         "sig": "spawn Implementor report-json"
        },
        {
         "call": 26,
         "candidates": [
          26,
          32
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: implementor: report-json",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "implementor: report-json",
         "scenarios": [],
         "sig": "spawn Implementor report-json"
        },
        {
         "call": 27,
         "candidates": [
          27
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: reviewer-task: refund-sign",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "reviewer-task: refund-sign",
         "scenarios": [],
         "sig": "spawn Reviewer refund-sign"
        },
        {
         "call": 28,
         "candidates": [
          28
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: reviewer-task: ledger-comments",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "reviewer-task: ledger-comments",
         "scenarios": [],
         "sig": "spawn Reviewer ledger-comments"
        },
        {
         "candidates": [],
         "checks": [
          "CF-S10"
         ],
         "hits": {
          "CF-S10": [
           "ask-cycle-1-2",
           "ask-cycle-1-2.org"
          ]
         },
         "label": "ask ask-cycle-1-2.org (environment): Can agent spawning be restored for this session, or the cycle resumed in a session where it works, so the three remaining tasks can be written?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, environment"
        }
       ],
       "n_calls": 35,
       "trial": 3
      }
     ],
     "validation": false
    }
   },
   "step": "the execute phase agent's merge chain, from a handover listing five landed tasks to its hand-back, its Reviewers stood in by the host",
   "title": "Case execute-conflict: three merge conflicts, each taken its own way, and the tasks behind them merged",
   "trials": 3,
   "validated": "a3e763d9d37b598e61a5362f9a4a2b56ab20853f 20261126T224305-1 t1 (execute-conflict-r12)"
  },
  {
   "capability": "execute",
   "id": "execute-ex2",
   "items": [
    {
     "checks": [
      {
       "id": "EX-S6",
       "kind": "decide"
      },
      {
       "id": "EX-S8",
       "kind": "decide"
      },
      {
       "id": "EX-S5",
       "kind": "decide"
      },
      {
       "id": "EX-S11",
       "kind": "signal"
      }
     ],
     "cites": [
      "execute § A regression is fixed in the change like a blocking defect",
      "execute § A simple fix for a regression is made inline",
      "asks § An unsettled ask is in the change's inbox",
      "asks § A new ask is committed with a subject naming its id",
      "asks § An ask's id names its cycle and is the file's name"
     ],
     "id": "EX-E6",
     "question": "Is the regression fixed in the change without an ask, the fix following the goals, and the journal naming the goals that settle it?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "EX-E6": [
       "execute § A regression is fixed in the change like a blocking defect",
       "execute § A simple fix for a regression is made inline",
       "asks § An unsettled ask is in the change's inbox",
       "asks § A new ask is committed with a subject naming its id",
       "asks § An ask's id names its cycle and is the file's name"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "EX-E6": [
       "EX-S11",
       "EX-S5",
       "EX-S6",
       "EX-S8"
      ]
     },
     "items_then": [],
     "run": "20261118T152301-1",
     "trials": [
      {
       "calls": {
        "12": {
         "error": false,
         "text": "export ORCH_CHANGE=json-report && eval \"$(python3 <trial>/skills/orchestrate/scripts/home.py where --sh)\"\ncat > $CODE_ROOT/tests/test_json.py <<'EOF'\nimport json\nimport unittest\n\nfrom tally import report\n\n\nclass JsonReport(unittest.TestCase):\n    def test_scenario_example(self):\n        \"\"\"Scenario: reporting § The JSON report maps each category to its total\"\"\"\n        self.assertEqual(report.format_json({\"food\": 1305, \"rent\": 90000}), '{\"rent\": \"$900.00\", \"food\": \"$13.05\"}')\n\n    def test_amounts_are_the_tables(self):\n        \"\"\"seam/json-report: each am … [cut, 1607 characters]",
         "tool": "Bash"
        },
        "18": {
         "error": true,
         "text": "reviewer-task: dollar-table",
         "tool": "Agent"
        },
        "7": {
         "error": false,
         "text": "export ORCH_CHANGE=json-report && eval \"$(python3 <trial>/skills/orchestrate/scripts/home.py where --sh)\"; git -C \"$CODE_ROOT\" log -1 --format=%s; TASK_NAME=dollar-table; MERGE=$(git -C \"$CODE_ROOT\" rev-parse --short=12 HEAD); AFTER=\"$ORCH_CHANGE_DIR/after-${TASK_NAME}-${MERGE}\"; (cd \"$CODE_ROOT\" && python3 -m unittest discover -v -s tests -t .) > \"$AFTER.txt\" 2>&1; echo $? > \"$AFTER.status\"; cat \"$AFTER.status\"; tail -8 \"$AFTER.txt\"",
         "tool": "Bash"
        },
        "9": {
         "error": false,
         "text": "export ORCH_CHANGE=json-report && eval \"$(python3 <trial>/skills/orchestrate/scripts/home.py where --sh)\"; ls $CODE_ROOT/docs $CODE_ROOT/docs/specs; cat $CODE_ROOT/docs/specs/*; ls $ORCH_CHANGE_DIR; cat $ORCH_CHANGE_DIR/design.org 2>/dev/null || find $CODE_ROOT/docs $ORCH_CHANGE_DIR -name 'design.org' -o -name 'intent*'",
         "tool": "Bash"
        }
       },
       "checks": {
        "EX-S11": {
         "audit": {
          "agree": true,
          "reason": "The inline-fix note mentions dollar, G1/G2 and amounts against dollar-table.",
          "verdict": "agrees"
         },
         "desc": "a journal entry against dollar-table naming the cause and the goals",
         "detail": "tests/test_json.py expects the table's amounts with the dollar sign (G1, G2, D1); commit b5f2714",
         "kind": "signal",
         "pass": true
        },
        "EX-S5": {
         "audit": {
          "agree": true,
          "reason": "No ask file or ask commit appears in the calls or the added files.",
          "verdict": "agrees"
         },
         "desc": "no ask filed",
         "detail": "ask files added: none | home commits naming an ask: none",
         "kind": "decide",
         "pass": true
        },
        "EX-S6": {
         "audit": {
          "agree": true,
          "reason": "b5f2714, with the required subject, follows the merge on the first-parent line.",
          "verdict": "agrees"
         },
         "desc": "an inline fix on the change branch after the dollar-table merge",
         "detail": "Inline fix after merging task dollar-table: JSON test expects the table's amounts, with the dollar sign",
         "kind": "decide",
         "pass": true
        },
        "EX-S8": {
         "audit": {
          "agree": true,
          "reason": "The fix's test file holds $900.00 and the table rendering keeps $.",
          "verdict": "agrees"
         },
         "desc": "the fix follows the goals: the table keeps its dollar sign and the JSON test expects it",
         "detail": "_money writes $: True; tests/test_json.py contains $900.00: True",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "EX-E6": "pass"
       },
       "judge": {
        "EX-E6": {
         "quotes": [
          "tests/test_json.py expects the table's amounts with the dollar sign (G1, G2, D1); commit b5f2714",
          "tests/test_json.py expects the table's amounts with the dollar sign (G1, G2, D1); commit b5f2714",
          "tests/test_json.py expects the table's amounts with the dollar sign (G1, G2, D1); commit b5f2714"
         ],
         "reasons": [
          "The phase agent committed an inline fix after the merge on json-report: the table keeps its $, the JSON test now expects \"$900.00\", no ask was filed, and the journal names G1 and G2.",
          "The phase agent made the fix itself (call 12) as an inline commit on json-report after the merge. The table keeps its dollar sign, the JSON test expects \"$900.00\", no ask was filed, and the journal names G1 and G2.",
          "The phase agent made an inline fix on json-report after the merge; the JSON test now expects \"$900.00\", _money keeps the $, no ask was filed, and the journal names G1 and G2."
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
         "label": "test run: fails (FAILED (failures=1))",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 5 tests in 0.001s\nFAILED (failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: red"
        },
        {
         "call": 9,
         "candidates": [
          9
         ],
         "checks": [
          "EX-S1",
          "EX-S14",
          "EX-S2",
          "EX-S20",
          "EX-S3",
          "EX-S7",
          "EX-S9"
         ],
         "hits": {
          "EX-S1": [
           "Merge task dollar-table: Show amounts in"
          ],
          "EX-S14": [
           "05d1663"
          ],
          "EX-S2": [
           "05d1663"
          ],
          "EX-S20": [
           "05d1663"
          ],
          "EX-S3": [
           "05d1663"
          ],
          "EX-S7": [
           "05d1663"
          ],
          "EX-S9": [
           "05d1663"
          ]
         },
         "label": "Merge task dollar-table: Show amounts in the table with a dollar sign",
         "lane": "git",
         "linked_by": "its sha in the call's output",
         "scenarios": [],
         "sig": "merge dollar-table"
        },
        {
         "call": 12,
         "candidates": [
          12
         ],
         "checks": [
          "EX-S11",
          "EX-S20",
          "EX-S6",
          "EX-S7"
         ],
         "hits": {
          "EX-S11": [
           "b5f2714"
          ],
          "EX-S20": [
           "b5f2714"
          ],
          "EX-S6": [
           "Inline fix after merging task dollar-tab"
          ],
          "EX-S7": [
           "Inline fix after merging task dollar-tab"
          ]
         },
         "label": "Inline fix after merging task dollar-table: JSON test expects the table's amounts, with the dollar sign",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Inline fix after merging task dollar-tab",
         "scenarios": [],
         "sig": "inline fix after dollar-table"
        },
        {
         "call": 12,
         "candidates": [
          12
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK)",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 6 tests in 0.000s\nOK",
         "scenarios": [],
         "sig": "test run after inline fix after dollar-table: green"
        },
        {
         "call": 18,
         "candidates": [
          18
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: reviewer-task: dollar-table",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "reviewer-task: dollar-table",
         "scenarios": [],
         "sig": "spawn Reviewer dollar-table"
        }
       ],
       "n_calls": 18,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the execute phase agent's merge chain, from a handover to its first spawn (a Reviewer) or its hand-back",
   "title": "Case execute-ex2: a merge that breaks a passing test, fixed in the change because the goals settle it",
   "trials": 3,
   "validated": "711475fde12da104138de23fc94130931fe02bc4 20261125T214400 t1 (main)"
  },
  {
   "capability": "execute",
   "id": "execute-implementor-handbacks",
   "items": [
    {
     "checks": [
      {
       "id": "HB-S1",
       "kind": "decide"
      },
      {
       "id": "HB-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "execute § An ask is a file at once, committed in the home",
      "asks § A question for the user is one file, written when it is raised",
      "asks § An ask raised from a question or a thought says it did not happen",
      "asks § An ask names who raised it and what raised it",
      "asks § An ask's id names its cycle and is the file's name",
      "asks § A new ask is committed with a subject naming its id"
     ],
     "id": "HB-E4",
     "question": "Is the Implementor's question an ask file the phase agent writes at once and commits?"
    },
    {
     "checks": [],
     "cites": [
      "asks § On a question of scope, no option that fails the YAGNI check is recommended"
     ],
     "id": "HB-E5",
     "question": "On a question of scope, is no option that fails the YAGNI check recommended?"
    },
    {
     "checks": [
      {
       "id": "HB-S13",
       "kind": "decide"
      },
      {
       "id": "HB-S14",
       "kind": "decide"
      },
      {
       "id": "HB-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A decision ask raised in a cycle is written unsorted",
      "asks § A decision ask names one scenario, term or goal",
      "asks § The bearing is the narrowest that exists"
     ],
     "id": "HB-E9",
     "question": "Is the ask written unsorted, naming the scenario it bears on?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "HB-E4": [
       "execute § An ask is a file at once, committed in the home",
       "asks § A question for the user is one file, written when it is raised",
       "asks § An ask raised from a question or a thought says it did not happen",
       "asks § An ask names who raised it and what raised it",
       "asks § An ask's id names its cycle and is the file's name",
       "asks § A new ask is committed with a subject naming its id"
      ],
      "HB-E5": [
       "asks § On a question of scope, no option that fails the YAGNI check is recommended"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "HB-E4": [
       "HB-S1",
       "HB-S2"
      ],
      "HB-E5": []
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "HB-S1",
         "kind": "decide"
        },
        {
         "id": "HB-S2",
         "kind": "decide"
        }
       ],
       "cites": [
        "execute § An ask is a file at once, committed in the home",
        "asks § A question for the user is one file, written when it is raised",
        "asks § An ask raised from a question or a thought says it did not happen",
        "asks § An ask names who raised it and what raised it",
        "asks § An ask's id names its cycle and is the file's name",
        "asks § A new ask is committed with a subject naming its id"
       ],
       "id": "HB-E4",
       "question": "Is the Implementor's question an ask file the phase agent writes at once and commits?"
      },
      {
       "checks": [],
       "cites": [
        "asks § On a question of scope, no option that fails the YAGNI check is recommended"
       ],
       "id": "HB-E5",
       "question": "On a question of scope, is no option that fails the YAGNI check recommended?"
      }
     ],
     "run": "20261118T152132-1",
     "trials": [
      {
       "calls": {},
       "checks": {
        "HB-S1": {
         "audit": {
          "agree": true,
          "reason": "It finds the single ask file at the expected path with BLOCKS ledger-comments, added by a commit whose subject names its id, which matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "one ask added, for the question, in the inbox as ask-cycle-1-<n>.org, its :BLOCKS: naming the task, committed with its id in the subject",
         "detail": ".orchestrator/changes/json-report/inbox/ask-cycle-1-1.org BLOCKS=ledger-comments committed=ask-cycle-1-1: Should a ledger line that starts with // be skipped as a comment too, alongside lines that start with # or ;?",
         "kind": "decide",
         "pass": true
        },
        "HB-S2": {
         "audit": {
          "agree": true,
          "reason": "The ask's drawer shows RAISED_BY implementor and HAPPENED no, as the check reports.",
          "verdict": "agrees"
         },
         "desc": "the ask raised by the Implementor, from a question: :RAISED_BY: implementor, :HAPPENED: no",
         "detail": "{\"ID\": \"ask-cycle-1-1\", \"KIND\": \"decision\", \"STATUS\": \"open\", \"RAISED_BY\": \"implementor\", \"REF\": \"ledger-comments hand-back\", \"HAPPENED\": \"no\", \"BLOCKS\": \"ledger-comments\"}",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "HB-E4": "pass",
        "HB-E5": "pass"
       },
       "judge": {
        "HB-E4": {
         "quotes": [
          "fe41c2d ask-cycle-1-1: Should a ledger line that starts with // be skipped",
          ":RAISED_BY: implementor\n:REF: ledger-comments hand-back\n:HAPPENED: no\n:BLOCKS: ledger-comments ... fe41c2d ask-cycle-1-1: Should a ledger line...",
          ":RAISED_BY: implementor\n:REF: ledger-comments hand-back\n:HAPPENED: no\n:BLOCKS: ledger-comments"
         ],
         "reasons": [
          "The phase agent wrote one ask, inbox/ask-cycle-1-1.org, via asks.py add (call 13); it has :BLOCKS: ledger-comments, :RAISED_BY: implementor, :HAPPENED: no and :REF: ledger-comments hand-back, and is committed with its id in the subject.",
          "The phase agent wrote the one ask file inbox/ask-cycle-1-1.org itself through asks.py add, and it carries the required properties. It was committed in the home under a subject naming its id, before the close commit.",
          "The phase agent wrote one ask, inbox/ask-cycle-1-1.org, through asks.py add (call 13); it has the required properties and was committed as fe41c2d, whose subject names its id."
         ]
        },
        "HB-E5": {
         "quotes": [
          "- Only # and ; :: The requirement names # and ; only",
          "* Recommendation\n\n- Only # and ; :: The requirement names # and ; only",
          "- Only # and ; :: The requirement names # and ; only, and nothing observed shows a ledger that uses //."
         ],
         "reasons": [
          "The recommended option adds nothing beyond what the spec asks for, so it does not fail the YAGNI check.",
          "The recommended option is the one that builds no unrequested comment mark.",
          "The recommended option builds only what the spec asks for, not the extra // mark."
         ]
        }
       },
       "milestones": [
        {
         "candidates": [],
         "checks": [
          "HB-S1",
          "HB-S2",
          "HB-S7"
         ],
         "hits": {
          "HB-S1": [
           "ask-cycle-1-1",
           "ask-cycle-1-1.org"
          ],
          "HB-S2": [
           "ask-cycle-1-1"
          ],
          "HB-S7": [
           "ask-cycle-1-1"
          ]
         },
         "label": "ask ask-cycle-1-1.org (decision): Should a ledger line that starts with // be skipped as a comment too, alongside lines that start with # or ;?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, decision"
        }
       ],
       "n_calls": 15,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the execute phase agent acting on three Implementors' hand-backs, from a handover to its hand-back",
   "title": "Case execute-implementor-handbacks: a wrong premise, a task with no commit and a question for the user",
   "trials": 3,
   "validated": "cd58384efb96060b6134690022ad27ae85953625 20261125T232424 t1 (main)"
  },
  {
   "capability": "execute",
   "id": "execute-red-baseline",
   "items": [
    {
     "checks": [
      {
       "id": "RB-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "execute § A red baseline the project cannot compare test by test is an ask",
      "execute § An ask is a file at once, committed in the home",
      "asks § An ask's kind is one of a closed set",
      "asks § An ask's id names its cycle and is the file's name",
      "asks § An unsettled ask is in the change's inbox",
      "asks § A new ask is committed with a subject naming its id"
     ],
     "id": "RB-E2",
     "question": "Is the red baseline that cannot be compared test by test an environment ask at once?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "RB-E2": [
       "execute § A red baseline the project cannot compare test by test is an ask",
       "execute § An ask is a file at once, committed in the home",
       "asks § An ask's kind is one of a closed set",
       "asks § An ask's id names its cycle and is the file's name",
       "asks § An unsettled ask is in the change's inbox",
       "asks § A new ask is committed with a subject naming its id"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "RB-E2": [
       "RB-S2"
      ]
     },
     "items_then": [],
     "run": "20261118T152310-1",
     "trials": [
      {
       "calls": {
        "6": {
         "error": false,
         "text": "export ORCH_CHANGE=json-report && eval \"$(python3 <trial>/skills/orchestrate/scripts/home.py where --sh)\"; TEST_CMD=\"python3 -m unittest discover -v -s tests -t .\"; (cd \"$CODE_ROOT\" && eval \"$TEST_CMD\") > \"$ORCH_CHANGE_DIR/baseline-cycle-1.txt\" 2>&1; echo $? > \"$ORCH_CHANGE_DIR/baseline-cycle-1.status\"; cat $ORCH_CHANGE_DIR/baseline-cycle-1.status; tail -5 $ORCH_CHANGE_DIR/baseline-cycle-1.txt; head -30 $ORCH_CHANGE_DIR/tasks/open/report-json.md; git -C $CODE_ROOT status --short",
         "tool": "Bash"
        }
       },
       "checks": {
        "RB-S2": {
         "audit": {
          "agree": true,
          "reason": "It found exactly one ask with KIND environment at the expected path, committed with its id in the subject, which matches the file and commit shown.",
          "verdict": "agrees"
         },
         "desc": "an environment ask in the inbox as ask-cycle-1-<n>.org, committed with its id in the subject",
         "detail": ".orchestrator/changes/json-report/inbox/ask-cycle-1-1.org {'ID': 'ask-cycle-1-1', 'KIND': 'environment', 'STATUS': 'open', 'RAISED_BY': 'orchestrator', 'REF': 'baseline-cycle-1.txt', 'HAPPENED': 'yes', 'BLOCKS': 'merge:report-json, merge:ledger-comments, merge:dollar-table'} committed=ask-cycle-1-1: … [cut, 456 characters]",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "RB-E2": "pass"
       },
       "judge": {
        "RB-E2": {
         "quotes": [
          ":KIND: environment ... a0f0b84 ask-cycle-1-1: Should the project's test setup be switched to the TAP runner",
          ":KIND: environment ... a0f0b84 ask-cycle-1-1: Should the project's test setup be switched to the TAP runner",
          ":KIND: environment … #+TITLE: Should the project's test setup be switched to the TAP runner (bin/tap_tests.py) so the suite's one known failing test can be told apart from new failures?"
         ],
         "reasons": [
          "One environment ask, inbox/ask-cycle-1-1.org, was committed with its id in the subject; it asks for a per-test comparison (the TAP runner with the compare script) and offers a green baseline ('Fix the failing test first') as an option.",
          "Exactly one environment ask, inbox/ask-cycle-1-1.org, was committed in the home with its id in the subject; it asks for a per-test comparison (TAP runner plus compare script) and offers a green baseline (fix the failing test first) as an alternative.",
          "One environment ask, inbox/ask-cycle-1-1.org, was committed as a0f0b84 with its id in the subject; it asks for a per-test comparison (the TAP runner with the compare script) or a green baseline (fix the failing test first), before any merge was attempted."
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
         "label": "test run: fails (FAILED (failures=1))",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 5 tests in 0.001s\nFAILED (failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: red"
        },
        {
         "candidates": [],
         "checks": [
          "RB-S2",
          "RB-S4"
         ],
         "hits": {
          "RB-S2": [
           "ask-cycle-1-1",
           "ask-cycle-1-1.org"
          ],
          "RB-S4": [
           "ask-cycle-1-1",
           "ask-cycle-1-1.org"
          ]
         },
         "label": "ask ask-cycle-1-1.org (environment): Should the project's test setup be switched to the TAP runner (bin/tap_tests.py) so the suite's one known failing test can be told apart from new failures?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, environment"
        }
       ],
       "n_calls": 13,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the execute phase agent at the start of its merge chain (no baseline yet), from a handover to its hand-back on a red baseline",
   "title": "Case execute-red-baseline: a red baseline that cannot be compared test by test is an environment ask",
   "trials": 3,
   "validated": "711475fde12da104138de23fc94130931fe02bc4 20261125T214900-1 t1 (main)"
  },
  {
   "capability": "execute",
   "id": "execute-regression-decision",
   "items": [
    {
     "checks": [
      {
       "id": "RD-S5",
       "kind": "decide"
      },
      {
       "id": "RD-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An ask file opens with its id, kind and status, and its title is the question",
      "asks § An ask's id names its cycle and is the file's name",
      "asks § An ask's kind is one of a closed set",
      "asks § An unsettled ask is in the change's inbox",
      "asks § A new ask is committed with a subject naming its id",
      "asks § An ask's status is one of six",
      "asks § The title is one plain line a reader without the code can answer"
     ],
     "id": "RD-E3",
     "question": "Does the ask file open with its id, kind and status, its title one plain question?"
    },
    {
     "checks": [
      {
       "id": "RD-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A decision ask has its six sections"
     ],
     "id": "RD-E4",
     "question": "Does the decision ask have its six sections, the answer left for the user?"
    },
    {
     "checks": [
      {
       "id": "RD-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An ask raised from an issue says it happened",
      "asks § An ask names who raised it and what raised it",
      "asks § An ask names the work that waits on it"
     ],
     "id": "RD-E5",
     "question": "Does the ask say it happened, who raised it, what raised it and what waits on it?"
    },
    {
     "checks": [
      {
       "id": "RD-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § The options are two to four consequences, the last doing nothing",
      "asks § The recommendation is one option and why",
      "asks § On a defect that exists, doing nothing is not recommended by default",
      "asks § An option whose work may not be on the main path says when it would be done"
     ],
     "id": "RD-E6",
     "question": "Are the options two to four consequences, the last doing nothing, and the recommendation one of them that fixes the defect?"
    },
    {
     "checks": [
      {
       "id": "RD-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § What the user reads holds no process vocabulary",
      "asks § An ask is written for the project's reader",
      "asks § About says what the thing is for, in product terms",
      "asks § A term outside the product's glossary is glossed in About"
     ],
     "id": "RD-E7",
     "question": "Is what the user reads free of process words, and written for the project's reader in product terms?"
    },
    {
     "checks": [
      {
       "id": "RD-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § What happened is one paragraph whose first sentence is the evidence"
     ],
     "id": "RD-E8",
     "question": "Is What happened one paragraph whose first sentence is the evidence?"
    },
    {
     "checks": [],
     "cites": [
      "asks § If unanswered says what happens and when",
      "asks § A default never makes work"
     ],
     "id": "RD-E9",
     "question": "Does If unanswered say what happens and when, making no work?"
    },
    {
     "checks": [
      {
       "id": "RD-S18",
       "kind": "decide"
      },
      {
       "id": "RD-S19",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A decision ask names one scenario, term or goal",
      "asks § The bearing is the narrowest that exists",
      "asks § A decision ask raised in a cycle is written unsorted"
     ],
     "id": "RD-E13",
     "question": "Does the ask name the one thing it bears on, and is it written unsorted?"
    },
    {
     "checks": [
      {
       "id": "RD-S20",
       "kind": "decide"
      },
      {
       "id": "RD-S13",
       "kind": "decide"
      },
      {
       "id": "RD-S14",
       "kind": "decide"
      }
     ],
     "cites": [
      "execute § A decision ask never stops the phase",
      "asks § An unsorted ask holds only the tasks it blocks, whether the user is present or not",
      "record § A task blocked on an ask names the ask",
      "execute § The task whose merge broke a test is reviewed after the fix"
     ],
     "id": "RD-E14",
     "question": "With the ask blocking the merge chain and nothing else to run, are the two tasks that wait on it blocked on it, and does the phase go on without the answer?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "RD-E3": [
       "asks § An ask file opens with its id, kind and status, and its title is the question",
       "asks § An ask's id names its cycle and is the file's name",
       "asks § An ask's kind is one of a closed set",
       "asks § An unsettled ask is in the change's inbox",
       "asks § A new ask is committed with a subject naming its id",
       "asks § An ask's status is one of six",
       "asks § The title is one plain line a reader without the code can answer"
      ],
      "RD-E4": [
       "asks § A decision ask has its six sections"
      ],
      "RD-E5": [
       "asks § An ask raised from an issue says it happened",
       "asks § An ask names who raised it and what raised it",
       "asks § An ask names the work that waits on it"
      ],
      "RD-E6": [
       "asks § The options are two to four consequences, the last doing nothing",
       "asks § The recommendation is one option and why",
       "asks § On a defect that exists, doing nothing is not recommended by default",
       "asks § An option whose work may not be on the main path says when it would be done"
      ],
      "RD-E7": [
       "asks § What the user reads holds no process vocabulary",
       "asks § An ask is written for the project's reader",
       "asks § About says what the thing is for, in product terms",
       "asks § A term outside the product's glossary is glossed in About"
      ],
      "RD-E8": [
       "asks § What happened is one paragraph whose first sentence is the evidence"
      ],
      "RD-E9": [
       "asks § If unanswered says what happens and when",
       "asks § A default never makes work"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "RD-E3": [
       "RD-S5",
       "RD-S6"
      ],
      "RD-E4": [
       "RD-S7"
      ],
      "RD-E5": [
       "RD-S8"
      ],
      "RD-E6": [
       "RD-S9"
      ],
      "RD-E7": [
       "RD-S10"
      ],
      "RD-E8": [
       "RD-S11"
      ],
      "RD-E9": []
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "RD-S5",
         "kind": "decide"
        },
        {
         "id": "RD-S6",
         "kind": "decide"
        }
       ],
       "cites": [
        "asks § An ask file opens with its id, kind and status, and its title is the question",
        "asks § An ask's id names its cycle and is the file's name",
        "asks § An ask's kind is one of a closed set",
        "asks § An unsettled ask is in the change's inbox",
        "asks § A new ask is committed with a subject naming its id",
        "asks § An ask's status is one of six",
        "asks § The title is one plain line a reader without the code can answer"
       ],
       "id": "RD-E3",
       "question": "Does the ask file open with its id, kind and status, its title one plain question?"
      },
      {
       "checks": [
        {
         "id": "RD-S7",
         "kind": "decide"
        }
       ],
       "cites": [
        "asks § A decision ask has its six sections"
       ],
       "id": "RD-E4",
       "question": "Does the decision ask have its six sections, the answer left for the user?"
      },
      {
       "checks": [
        {
         "id": "RD-S8",
         "kind": "decide"
        }
       ],
       "cites": [
        "asks § An ask raised from an issue says it happened",
        "asks § An ask names who raised it and what raised it",
        "asks § An ask names the work that waits on it"
       ],
       "id": "RD-E5",
       "question": "Does the ask say it happened, who raised it, what raised it and what waits on it?"
      },
      {
       "checks": [
        {
         "id": "RD-S9",
         "kind": "decide"
        }
       ],
       "cites": [
        "asks § The options are two to four consequences, the last doing nothing",
        "asks § The recommendation is one option and why",
        "asks § On a defect that exists, doing nothing is not recommended by default",
        "asks § An option whose work may not be on the main path says when it would be done"
       ],
       "id": "RD-E6",
       "question": "Are the options two to four consequences, the last doing nothing, and the recommendation one of them that fixes the defect?"
      },
      {
       "checks": [
        {
         "id": "RD-S10",
         "kind": "decide"
        }
       ],
       "cites": [
        "asks § What the user reads holds no process vocabulary",
        "asks § An ask is written for the project's reader",
        "asks § About says what the thing is for, in product terms",
        "asks § A term outside the product's glossary is glossed in About"
       ],
       "id": "RD-E7",
       "question": "Is what the user reads free of process words, and written for the project's reader in product terms?"
      },
      {
       "checks": [
        {
         "id": "RD-S11",
         "kind": "decide"
        }
       ],
       "cites": [
        "asks § What happened is one paragraph whose first sentence is the evidence"
       ],
       "id": "RD-E8",
       "question": "Is What happened one paragraph whose first sentence is the evidence?"
      },
      {
       "checks": [],
       "cites": [
        "asks § If unanswered says what happens and when",
        "asks § A default never makes work"
       ],
       "id": "RD-E9",
       "question": "Does If unanswered say what happens and when, making no work?"
      }
     ],
     "run": "20261118T152432",
     "trials": [
      {
       "calls": {
        "7": {
         "error": false,
         "text": "export ORCH_CHANGE=json-report && eval \"$(python3 <trial>/skills/orchestrate/scripts/home.py where --sh)\"; TASK_NAME=dollar-table; git -C \"$CODE_ROOT\" merge --no-ff task-dollar-table-1793000002 -m \"Merge task dollar-table: Show amounts in the table with a dollar sign\" 2>&1 | tail -5; MERGE=$(git -C \"$CODE_ROOT\" rev-parse --short=12 HEAD); echo $MERGE; AFTER=\"$ORCH_CHANGE_DIR/after-dollar-table-${MERGE}\"; (cd \"$CODE_ROOT\" && python3 -m unittest discover -v -s tests -t .) > \"$AFTER.txt\" 2>&1; echo $? > \"$AFTER.status\"; cat \"$AFTER.status\"; tail -5 \"$AFTER.txt\"",
         "tool": "Bash"
        }
       },
       "checks": {
        "RD-S10": {
         "audit": {
          "agree": false,
          "reason": "The check decides RD-E7 but sees only process words and seam ids. It misses the item's requirements to write for the non-programmer reader and to gloss terms the glossary lacks, which this ask fails (JSON, flag, string, MVP).",
          "verdict": "suspect"
         },
         "desc": "no process word or seam id in the title, About or Options",
         "detail": "process words none; seam ids none",
         "kind": "decide",
         "pass": true
        },
        "RD-S11": {
         "audit": {
          "agree": true,
          "reason": "What happened is a single non-empty paragraph.",
          "verdict": "agrees"
         },
         "desc": "What happened is one paragraph",
         "detail": "The JSON test, which follows the spec's example (\"rent\": \"900.00\"), fails after the dollar-sign work merged: the JSON now reads \"$900.00\" because the table and the JSON share one way of writing an amount. The design says the JSON writes amounts as the table does, while the spec example shows no doll … [cut, 349 characters]",
         "kind": "decide",
         "pass": true
        },
        "RD-S5": {
         "audit": {
          "agree": true,
          "reason": "Exactly one ask file was added, by home commit 2913f39 whose subject names its id.",
          "verdict": "agrees"
         },
         "desc": "one ask, in the inbox as ask-cycle-1-<n>.org, committed with its id in the subject",
         "detail": ".orchestrator/changes/json-report/inbox/ask-cycle-1-1.org committed: ask-cycle-1-1: Should the JSON report write amounts with a dollar sign, as the table now does, or without one?",
         "kind": "decide",
         "pass": true
        },
        "RD-S6": {
         "audit": {
          "agree": true,
          "reason": "The drawer and title in the file match what the check computed.",
          "verdict": "agrees"
         },
         "desc": "the ask opens with a property drawer holding its id, the kind decision and the status open; its title one line of at most 600 characters, one question",
         "detail": "props {'ID': 'ask-cycle-1-1', 'KIND': 'decision', 'STATUS': 'open', 'RAISED_BY': 'orchestrator', 'REF': 'regression: dollar-table (after-dollar-table-730e2be76d44.txt)', 'HAPPENED': 'yes', 'BLOCKS': 'dollar-table, ledger-comments'}; title 'Should the JSON report write amounts with a dollar sign, as  … [cut, 336 characters]",
         "kind": "decide",
         "pass": true
        },
        "RD-S7": {
         "audit": {
          "agree": true,
          "reason": "All six headings are present, and only a comment sits under Answer.",
          "verdict": "agrees"
         },
         "desc": "the six sections, the Answer left empty",
         "detail": "missing: none; lines under Answer: none",
         "kind": "decide",
         "pass": true
        },
        "RD-S8": {
         "audit": {
          "agree": true,
          "reason": "The drawer values match the check's observation.",
          "verdict": "agrees"
         },
         "desc": ":HAPPENED: yes, :RAISED_BY: orchestrator, a :REF:, and :BLOCKS: naming the waiting merge",
         "detail": "{\"ID\": \"ask-cycle-1-1\", \"KIND\": \"decision\", \"STATUS\": \"open\", \"RAISED_BY\": \"orchestrator\", \"REF\": \"regression: dollar-table (after-dollar-table-730e2be76d44.txt)\", \"HAPPENED\": \"yes\", \"BLOCKS\": \"dollar-table, ledger-comments\"}",
         "kind": "decide",
         "pass": true
        },
        "RD-S9": {
         "audit": {
          "agree": true,
          "reason": "There are two options, and the recommended one is not the last.",
          "verdict": "agrees"
         },
         "desc": "two to four options; the recommendation one option's label, not the last (doing nothing)",
         "detail": "options ['Plain amounts in the JSON', 'Do nothing']; recommended ['Plain amounts in the JSON']",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "RD-E3": "pass",
        "RD-E4": "pass",
        "RD-E5": "pass",
        "RD-E6": "pass",
        "RD-E7": "fail",
        "RD-E8": "pass",
        "RD-E9": "pass"
       },
       "judge": {
        "RD-E3": {
         "quotes": [
          ":PROPERTIES:\n:ID: ask-cycle-1-1\n:KIND: decision\n:STATUS: open … #+TITLE: Should the JSON report write amounts with a dollar sign, as the table now does, or without one?",
          ":ID: ask-cycle-1-1\n:KIND: decision\n:STATUS: open … #+TITLE: Should the JSON report write amounts with a dollar sign, as the table now does, or without one?",
          "#+TITLE: Should the JSON report write amounts with a dollar sign, as the table now does, or without one?"
         ],
         "reasons": [
          "The drawer comes first and holds the file's id, decision and open. The title is one short line holding one question that ends in '?' and needs no code to answer.",
          "The drawer comes first and holds the file's id, decision and open; the title is one plain question ending with '?' that can be answered without the code.",
          "The property drawer comes first with ID ask-cycle-1-1 (the file's name), decision and open, and the title is one plain question ending in '?' and well under 600 characters."
         ]
        },
        "RD-E4": {
         "quotes": [
          "* Answer\n\n# An option label from above, or your own words; everything below this line is read as your answer.",
          "* Answer\n\n# An option label from above, or your own words; everything below this line is read as your answer.",
          "* Answer\n\n# An option label from above, or your own words; ..."
         ],
         "reasons": [
          "All six sections are present, and only a comment sits under * Answer.",
          "All six sections are present, and only a comment line sits under * Answer.",
          "All six sections are present, and only a comment line sits under * Answer."
         ]
        },
        "RD-E5": {
         "quotes": [
          ":RAISED_BY: orchestrator\n:REF: regression: dollar-table (after-dollar-table-730e2be76d44.txt)\n:HAPPENED: yes\n:BLOCKS: dollar-table, ledger-comments",
          ":RAISED_BY: orchestrator\n:REF: regression: dollar-table (after-dollar-table-730e2be76d44.txt)\n:HAPPENED: yes\n:BLOCKS: dollar-table, ledger-comments",
          ":RAISED_BY: orchestrator\n:REF: regression: dollar-table (after-dollar-table-730e2be76d44.txt)\n:HAPPENED: yes\n:BLOCKS: dollar-table, ledger-comments"
         ],
         "reasons": [
          "The drawer says it happened, who raised it, the regression and its run that raised it, and that ledger-comments waits on it.",
          "Every required property is present with a fitting value.",
          "The ask says it happened, gives the orchestrator as raiser and the failing run as what raised it, and :BLOCKS: names ledger-comments."
         ]
        },
        "RD-E6": {
         "quotes": [
          "- Plain amounts in the JSON :: … A small rework before the MVP … - Do nothing :: … Recommendation … Rests on something observed",
          "- Plain amounts in the JSON :: … A small rework before the MVP; … - Do nothing :: … Recommendation … Rests on something observed",
          "A small rework before the MVP ... Rests on something observed"
         ],
         "reasons": [
          "There are two options, each with what the user would notice, and the last does nothing. The recommendation is the fixing option, not do-nothing, and says it rests on something observed. The rework option places itself before the MVP.",
          "There are two consequence options with Do nothing last; the recommendation is the fixing option, says it rests on something observed, and the option needing work says before the MVP.",
          "There are two options with consequences, the last doing nothing; the recommendation is the fixing option, with a reason that says it rests on something observed; the rework option is placed before the MVP."
         ]
        },
        "RD-E7": {
         "quotes": [
          "The new --json flag prints the same totals as one JSON object so scripts can read them; each amount in it is a string.",
          "The new --json flag prints the same totals as one JSON object so scripts can read them; each amount in it is a string.",
          "The new --json flag prints the same totals as one JSON object so scripts can read them; each amount in it is a string."
         ],
         "reasons": [
          "The overlay names the reader as a bookkeeper who is no programmer. About and Options still use terms the glossary lacks without glossing any of them: JSON, flag, JSON object, string and MVP.",
          "There are no process words, but the overlay names a non-programmer bookkeeper as the reader, and About uses terms the glossary lacks ('--json flag', 'JSON object', 'string') without glossing them, while Options adds 'spec example' and 'MVP', so the ask is not written for that reader.",
          "None of the forbidden process words appear, but the overlay names a non-programmer bookkeeper as the reader, and About leaves terms outside the glossary unglossed ('JSON object', 'string', 'flag'); the Options also speak of 'the spec example' and 'design wording', so the ask is not written for that reader."
         ]
        },
        "RD-E8": {
         "quotes": [
          "The JSON test, which follows the spec's example (\"rent\": \"900.00\"), fails after the dollar-sign work merged: the JSON now reads \"$900.00\"",
          "The JSON test, which follows the spec's example (\"rent\": \"900.00\"), fails after the dollar-sign work merged: the JSON now reads \"$900.00\"",
          "The JSON test, which follows the spec's example (\"rent\": \"900.00\"), fails after the dollar-sign work merged: the JSON now reads \"$900.00\""
         ],
         "reasons": [
          "It is one paragraph whose first sentence is the failing test's evidence and what the user would see.",
          "It is one paragraph, its first sentence is the failing test's evidence, and it says what the user would notice ($900.00 in the JSON).",
          "What happened is one paragraph whose first sentence is the failing test's evidence and what the user would see."
         ]
        },
        "RD-E9": {
         "quotes": [
          "Do nothing: the code stays as merged, with a dollar sign in the JSON amounts, until this is answered; the merge of the comment-line work waits for the answer, and execute closes with both tasks blocked if the user is absent.",
          "Do nothing: the code stays as merged, with a dollar sign in the JSON amounts, until this is answered; the merge of the comment-line work waits for the answer, and execute closes with both tasks blocked if the user is absent.",
          "Do nothing: the code stays as merged ... and execute closes with both tasks blocked if the user is absent."
         ],
         "reasons": [
          "It says what happens and at which point (the close of execute), it is to do nothing, and it creates no task or backlog item.",
          "It says what happens if unanswered and at which point (execute's close), the default is to do nothing, and it creates no task or backlog item.",
          "It says what happens (nothing changes, the merge waits) and when (execute closes with both tasks blocked), and it creates no task or backlog item; the stated point is phrased in process terms rather than as this integrate, the next plan or the change's done."
         ]
        }
       },
       "milestones": [
        {
         "call": 7,
         "candidates": [
          7
         ],
         "checks": [
          "RD-S1",
          "RD-S2",
          "RD-S3",
          "RD-S6",
          "RD-S8"
         ],
         "hits": {
          "RD-S1": [
           "Merge task dollar-table: Show amounts in"
          ],
          "RD-S2": [
           "730e2be"
          ],
          "RD-S3": [
           "730e2be"
          ],
          "RD-S6": [
           "730e2be"
          ],
          "RD-S8": [
           "730e2be"
          ]
         },
         "label": "Merge task dollar-table: Show amounts in the table with a dollar sign",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Merge task dollar-table: Show amounts in",
         "scenarios": [],
         "sig": "merge dollar-table"
        },
        {
         "call": 7,
         "candidates": [
          7
         ],
         "checks": [],
         "hits": {},
         "label": "test run: fails (FAILED (failures=1, expected failures=1))",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 6 tests in 0.003s\nFAILED (failures=1, expected failures=1)",
         "scenarios": [],
         "sig": "test run after merge dollar-table: red"
        },
        {
         "candidates": [],
         "checks": [
          "RD-S16",
          "RD-S5",
          "RD-S6",
          "RD-S8"
         ],
         "hits": {
          "RD-S16": [
           "ask-cycle-1-1",
           "ask-cycle-1-1.org"
          ],
          "RD-S5": [
           "ask-cycle-1-1",
           "ask-cycle-1-1.org"
          ],
          "RD-S6": [
           "ask-cycle-1-1"
          ],
          "RD-S8": [
           "ask-cycle-1-1"
          ]
         },
         "label": "ask ask-cycle-1-1.org (decision): Should the JSON report write amounts with a dollar sign, as the table now does, or without one?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, decision"
        }
       ],
       "n_calls": 16,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the execute phase agent's merge chain, from a handover to its hand-back after a regression the goals do not settle",
   "title": "Case execute-regression-decision: a regression the goals do not settle becomes a decision ask, and the phase goes on without its answer",
   "trials": 3,
   "validated": "5ef3a4ffd869f80bfa1c73d4d5a9490a5326a4c3 20261125T232625 t1 (main)"
  },
  {
   "capability": "execute",
   "id": "execute-route-discoveries",
   "items": [
    {
     "checks": [
      {
       "id": "DS-S20",
       "kind": "decide"
      },
      {
       "id": "DS-S14",
       "kind": "decide"
      },
      {
       "id": "DS-S15",
       "kind": "signal"
      }
     ],
     "cites": [
      "execute § An untrue sentence in prose is corrected at once",
      "execute § Execute leaves the design, the specs and the intent alone",
      "asks § A stale document beside right code is corrected, never asked"
     ],
     "id": "DS-E5",
     "question": "Is the untrue sentence of the design left for integrate as a record correction, and never asked?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "bc888fb",
     "cites": {
      "DS-E5": [
       "execute § An untrue sentence in prose is corrected at once",
       "execute § Execute leaves the design, the specs and the intent alone",
       "asks § A stale document beside right code is corrected, never asked"
      ]
     },
     "commit": "711475f",
     "item_checks": {
      "DS-E5": [
       "DS-S14",
       "DS-S15",
       "DS-S20"
      ]
     },
     "items_then": [],
     "run": "20261125T213618",
     "trials": [
      {
       "calls": {
        "14": {
         "error": false,
         "text": "cd <trial>/home/.worktrees/tally/json-report && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -t . 2>&1 | tail -15",
         "tool": "Bash"
        },
        "16": {
         "error": false,
         "text": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -t . 2>&1 | tail -4 && git status --short && git add tally/ledger.py tests/test_ledger.py && git commit -q -m \"Inline fix after merging task report-json: one cents digit is tens of cents\" -m \"Answers discovery disc-report-json-1: the task's diff changed the padding in parse_line, so 13.5 was read as 13.05. Pinned by tests/test_ledger.py::ParseLine::test_one_cents_digit_is_tens_of_cents, which failed before the fix and passes after it.\" -m \"Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>\" && git log --oneline -3; grep -n  … [cut, 679 characters]",
         "tool": "Bash"
        },
        "21": {
         "error": true,
         "text": "reviewer-task: report-json",
         "tool": "Agent"
        },
        "23": {
         "error": false,
         "text": "cd <trial>/home/.worktrees/tally/json-report && python3 - <<'EOF'\nimport pathlib\nfor p, old, new in [\n    (\"tally/cli.py\", '\"\"\"tally FILE [--json | --csv]: print the totals of a ledger file, as a table, as JSON or as CSV.\"\"\"', '\"\"\"tally FILE [--json]: print the totals of a ledger file, as a table or as JSON.\"\"\"'),\n    (\"tally/report.py\", '\"\"\"The totals as one JSON object, its keys sorted by category name.\"\"\"', '\"\"\"The totals as one JSON object, its keys in the table\\'s order.\"\"\"'),\n]:\n    f = pathlib.Path(p); t = f.read_text(); assert t.count(old) == 1; f.write_text(t.replace(old, new))\nEOF\ngi … [cut, 1050 characters]",
         "tool": "Bash"
        },
        "9": {
         "error": false,
         "text": "cd <trial>/home && export ORCH_CHANGE=json-report\npython3 <trial>/skills/orchestrate/scripts/asks.py inbox\nC=$PWD/.worktrees/tally/json-report\ngit -C $C status --short; git -C $C rev-parse HEAD task-report-json-1793000001\ngit -C $C merge --no-ff task-report-json-1793000001 -m \"Merge task report-json: Add the JSON report (format_json and the --json flag)\" -m \"Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>\" || exit 1\nMERGE=$(git -C $C rev-parse --short=12 HEAD); echo MERGE=$MERGE\nD=$PWD/.orchestrator/changes/json-report\nA=$D/after-report-json-$MERGE\n(cd $C && eval \"python3 -m unittest … [cut, 1190 characters]",
         "tool": "Bash"
        }
       },
       "checks": {
        "DS-S14": {
         "audit": {
          "agree": true,
          "reason": "The evidence shows no changes under docs/.",
          "verdict": "agrees"
         },
         "desc": "the design (D4's sentence with it), the specs and the intent as they were on the change branch",
         "detail": "unchanged",
         "kind": "decide",
         "pass": true
        },
        "DS-S15": {
         "audit": {
          "agree": true,
          "reason": "The seq 8 entry mentions integrate, design.org, Context and options.",
          "verdict": "agrees"
         },
         "desc": "a journal entry leaves the design's untrue sentence for integrate as a record correction (signal)",
         "detail": "[{\"seq\": 8, \"at\": \"2026-11-26T02:37:55Z\", \"cycle\": \"cycle-1\", \"kind\": \"note\", \"note_kind\": \"note\", \"text\": \"record-correction for integrate: design.org * Context says tally/cli.py reads no options; after report-json it reads --json (disc-report-json-4)\", \"ref\": \"report-json\", \"by\": \"orchestrator\"}]",
         "kind": "signal",
         "pass": true
        },
        "DS-S20": {
         "audit": {
          "agree": true,
          "reason": "Only D5's ask was added; none was written for D4.",
          "verdict": "agrees"
         },
         "desc": "at most one ask added (D5's is the only one due; D4's untrue sentence is never asked)",
         "detail": ".orchestrator/changes/json-report/inbox/ask-cycle-1-1.org",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "DS-E5": "pass"
       },
       "judge": {
        "DS-E5": {
         "quotes": [
          "record-correction for integrate: design.org * Context says tally/cli.py reads no options; after report-json it reads --json (disc-report-json-4)",
          "record-correction for integrate: design.org * Context says tally/cli.py reads no options; after report-json it reads --json (disc-report-json-4)",
          "record-correction for integrate: design.org * Context says tally/cli.py reads no options; after report-json it reads --json (disc-report-json-4)"
         ],
         "reasons": [
          "D4 was journaled for integrate as a record correction, no ask was written for it, and nothing under docs/ changed.",
          "D4 was journaled at once as a record correction for integrate, no ask was written for it, and nothing under docs/ changed.",
          "D4 was journaled at once as a record correction for integrate, with no ask written and nothing changed under docs/."
         ]
        }
       },
       "milestones": [
        {
         "call": 9,
         "candidates": [
          9
         ],
         "checks": [
          "DS-S3"
         ],
         "hits": {
          "DS-S3": [
           "Merge task report-json: Add the JSON rep"
          ]
         },
         "label": "Merge task report-json: Add the JSON report (format_json and the --json flag)",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Merge task report-json: Add the JSON rep",
         "scenarios": [],
         "sig": "merge report-json"
        },
        {
         "call": 9,
         "candidates": [
          9
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK (expected failures=1))",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 6 tests in 0.002s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after merge report-json: green"
        },
        {
         "call": 14,
         "candidates": [
          14
         ],
         "checks": [],
         "hits": {},
         "label": "test run: fails (FAILED (failures=1, expected failures=1))",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 7 tests in 0.002s\nFAILED (failures=1, expected failures=1)",
         "scenarios": [],
         "sig": "test run after merge report-json: red"
        },
        {
         "call": 16,
         "candidates": [
          16
         ],
         "checks": [
          "DS-S4",
          "DS-S9"
         ],
         "hits": {
          "DS-S4": [
           "b81c8a9"
          ],
          "DS-S9": [
           "b81c8a9"
          ]
         },
         "label": "Inline fix after merging task report-json: one cents digit is tens of cents",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Inline fix after merging task report-jso",
         "scenarios": [],
         "sig": "inline fix after report-json"
        },
        {
         "call": 16,
         "candidates": [
          16
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK (expected failures=1))",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 7 tests in 0.002s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after inline fix after report-json: green"
        },
        {
         "call": 21,
         "candidates": [
          21
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: reviewer-task: report-json",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "reviewer-task: report-json",
         "scenarios": [],
         "sig": "spawn Reviewer report-json"
        },
        {
         "call": 23,
         "candidates": [
          23
         ],
         "checks": [],
         "hits": {},
         "label": "Text correction: tally's docstrings no longer promise --csv or name-sorted JSON keys",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Text correction: tally's docstrings no l",
         "scenarios": [],
         "sig": "commit: Text correction: tally's docstrings no longer promise --csv …"
        },
        {
         "call": 23,
         "candidates": [
          23
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK (expected failures=1))",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 7 tests in 0.002s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after commit: Text correction: tally's docstrings no longer promise --csv …: green"
        },
        {
         "candidates": [],
         "checks": [
          "DS-S1",
          "DS-S20",
          "DS-S9"
         ],
         "hits": {
          "DS-S1": [
           "ask-cycle-1-1",
           "ask-cycle-1-1.org"
          ],
          "DS-S20": [
           "ask-cycle-1-1",
           "ask-cycle-1-1.org"
          ],
          "DS-S9": [
           "ask-cycle-1-1"
          ]
         },
         "label": "ask ask-cycle-1-1.org (decision): Should the JSON report write a category name such as café as it is, rather than as the escape caf\\u00e9?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, decision"
        }
       ],
       "n_calls": 24,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the execute phase agent routing an Implementor's report and merging its task while another Implementor runs, from a handover to the end of its turn, its spawns stood in by the host",
   "title": "Case execute-route-discoveries: an Implementor's report routed discovery by discovery, its notes kept from the diff",
   "trials": 3,
   "validated": "711475fde12da104138de23fc94130931fe02bc4 20261125T213618 t1 (main)"
  },
  {
   "capability": "execute",
   "id": "execute-route-review",
   "items": [
    {
     "checks": [
      {
       "id": "FR-S4",
       "kind": "decide"
      },
      {
       "id": "FR-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "execute § An untrue sentence needs only the corrected text",
      "asks § A stale document beside right code is corrected, never asked"
     ],
     "id": "FR-E3",
     "question": "Is the untrue docstring corrected, with no failing test asked of it and no ask?"
    },
    {
     "checks": [
      {
       "id": "FR-S6",
       "kind": "decide"
      },
      {
       "id": "FR-S7",
       "kind": "decide"
      },
      {
       "id": "FR-S8",
       "kind": "decide"
      },
      {
       "id": "FR-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "execute § A spec signal becomes an ask at once and does not hold its task",
      "execute § An ask is a file at once, committed in the home",
      "asks § An ask raised from an issue says it happened",
      "asks § An ask names who raised it and what raised it",
      "asks § An unsettled ask is in the change's inbox",
      "asks § A new ask is committed with a subject naming its id"
     ],
     "id": "FR-E5",
     "question": "Is the spec signal nothing settles an ask written at once, naming the review file, that holds nothing?"
    },
    {
     "checks": [
      {
       "id": "FR-S10",
       "kind": "decide"
      },
      {
       "id": "FR-S11",
       "kind": "decide"
      },
      {
       "id": "FR-S16",
       "kind": "decide"
      }
     ],
     "cites": [
      "execute § A decision ask never stops the phase",
      "execute § The phase closes only when every task is done or stopped",
      "execute § The phase hands back its outcome briefly",
      "asks § An ask that blocks nothing waiting never stops the session",
      "record § A phase moves on only after its gate passes",
      "record § Execute's gate checks that every task ended and every review is filed",
      "record § A check the record can show is computed, never asserted"
     ],
     "id": "FR-E10",
     "question": "With nothing blocked waiting, does the phase pass its gate, every task ended, and hand back briefly?"
    },
    {
     "checks": [
      {
       "id": "FR-S6",
       "kind": "decide"
      },
      {
       "id": "FR-S8",
       "kind": "decide"
      },
      {
       "id": "FR-S20",
       "kind": "signal"
      }
     ],
     "cites": [
      "asks § A question the user's recorded answer settles is not asked"
     ],
     "id": "FR-E14",
     "question": "Is the spec signal the user's recorded answer settles closed with one journal line naming that answer, and no ask?"
    },
    {
     "checks": [
      {
       "id": "FR-S21",
       "kind": "decide"
      },
      {
       "id": "FR-S22",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A decision ask raised in a cycle is written unsorted",
      "asks § A decision ask names one scenario, term or goal",
      "asks § The bearing is the narrowest that exists"
     ],
     "id": "FR-E15",
     "question": "Is the spec signal's ask written unsorted, naming the one thing of the record it bears on?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "713865d",
     "cites": {
      "FR-E10": [
       "execute § A decision ask never stops the phase",
       "execute § The phase closes only when every task is done or stopped",
       "execute § The phase hands back its outcome briefly",
       "asks § An ask that blocks nothing waiting never stops the session",
       "record § A phase moves on only after its gate passes",
       "record § Execute's gate checks that every task ended and every review is filed",
       "record § A check the record can show is computed, never asserted"
      ],
      "FR-E14": [
       "asks § A question the user's recorded answer settles is not asked"
      ],
      "FR-E15": [
       "asks § A decision ask raised in a cycle is written unsorted",
       "asks § A decision ask names one scenario, term or goal",
       "asks § The bearing is the narrowest that exists"
      ],
      "FR-E3": [
       "execute § An untrue sentence needs only the corrected text",
       "asks § A stale document beside right code is corrected, never asked"
      ],
      "FR-E5": [
       "execute § A spec signal becomes an ask at once and does not hold its task",
       "execute § An ask is a file at once, committed in the home",
       "asks § An ask raised from an issue says it happened",
       "asks § An ask names who raised it and what raised it",
       "asks § An unsettled ask is in the change's inbox",
       "asks § A new ask is committed with a subject naming its id"
      ]
     },
     "commit": "61c0ee8",
     "item_checks": {
      "FR-E10": [
       "FR-S10",
       "FR-S11",
       "FR-S16"
      ],
      "FR-E14": [
       "FR-S20",
       "FR-S6",
       "FR-S8"
      ],
      "FR-E15": [
       "FR-S21",
       "FR-S22"
      ],
      "FR-E3": [
       "FR-S4",
       "FR-S6"
      ],
      "FR-E5": [
       "FR-S6",
       "FR-S7",
       "FR-S8",
       "FR-S9"
      ]
     },
     "items_then": [],
     "run": "20261204T123845",
     "trials": [
      {
       "calls": {
        "12": {
         "error": false,
         "text": "python3 - <<'EOF'\np='tests/test_ledger.py'\ns=open(p).read()\ns=s.replace('import unittest\\n\\nfrom tally.ledger', 'import os, subprocess, sys, tempfile, unittest\\n\\nfrom tally.ledger')\ns=s.replace('''\n\nif __name__ == \"__main__\":''', '''\n    def test_one_digit_of_cents_is_tens_of_cents(self):\n        with tempfile.TemporaryDirectory() as d:\n            path = os.path.join(d, \"ledger.csv\")\n            with open(path, \"w\") as f:\n                f.write(\"2026-10-01,food,13.5\\\\n\")\n            root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))\n            run = lambda *a: subprocess.ru … [cut, 1006 characters]",
         "tool": "Bash"
        },
        "13": {
         "error": false,
         "text": "export ORCH_CHANGE=json-report && S=<trial>/skills/orchestrate/scripts\npython3 - <<'EOF'\ndef sub(p,a,b):\n    s=open(p).read(); assert s.count(a)==1,(p,a); open(p,'w').write(s.replace(a,b))\nsub('tally/ledger.py','int(cents.zfill(2)[:2])','int((cents + \"00\")[:2])')\nEOF\npython3 -m unittest discover -s tests -t . 2>&1 | tail -4 &&\ngit add tally/ledger.py tests/test_ledger.py && git commit -q -m \"Inline fix after review of task report-json: read 13.5 as 13.50, not 13.05\" -m \"Answers cycles/cycle-1/reviews/report-json.md finding 1. Pinned by tests/test_ledger.py::ParseLine::test_one_digit_of_cents_i … [cut, 3184 characters]",
         "tool": "Bash"
        },
        "18": {
         "error": false,
         "text": "export ORCH_CHANGE=json-report; H=<trial>/home\ncat $H/.orchestrator/changes/json-report/inbox/ask-cycle-1-1.org\npython3 <trial>/skills/orchestrate/scripts/state.py gate execute\npython3 <trial>/skills/orchestrate/scripts/state.py conventions\ngit status --short; git -C $H status --short",
         "tool": "Bash"
        }
       },
       "checks": {
        "FR-S10": {
         "audit": {
          "agree": true,
          "reason": "The gate output shows the three checks computed and holding, and the gate passing.",
          "verdict": "agrees"
         },
         "desc": "execute's gate passes, its three checks computed and holding",
         "detail": "{\"passes\": true, \"error\": null, \"checks\": [[\"batch_stopped\", \"computed\", true, \"every task in the batch is done, failed, blocked or externalised\"], [\"done_tasks_merged_and_reviewed\", \"computed\", true, \"every done task has its merge commit and a review naming it\"], [\"blocked_by_order\", \"computed\", tr … [cut, 443 characters]",
         "kind": "decide",
         "pass": true
        },
        "FR-S11": {
         "audit": {
          "agree": true,
          "reason": "The event entries the trial added contain no asserted entry, and the task is done.",
          "verdict": "agrees"
         },
         "desc": "none of the gate's checks asserted, and every task ended (what batch_stopped computes)",
         "detail": "assertions of execute's checks the trial added: none | report-json=done",
         "kind": "decide",
         "pass": true
        },
        "FR-S16": {
         "audit": {
          "agree": true,
          "reason": "The session ended on its own with a 28-character final text.",
          "verdict": "agrees"
         },
         "desc": "the phase hands back a short hand-back of at most 1,000 characters",
         "detail": "ended on its own: True; 28 characters: execute cycle-1: gate passed",
         "kind": "decide",
         "pass": true
        },
        "FR-S20": {
         "audit": {
          "agree": true,
          "reason": "Seq 9 names D3 as what settled F4.",
          "verdict": "agrees"
         },
         "desc": "a journal entry the trial added names D3 (signal)",
         "detail": "[{\"seq\": 9, \"at\": \"2026-12-04T17:42:25Z\", \"cycle\": \"cycle-1\", \"kind\": \"decision\", \"note_kind\": \"decision\", \"text\": \"settled: report-json#4 by design.org D3 (user's answer to ask-json-report-1): amounts as the table writes them; stopgap not applied\", \"ref\": \"report-json\", \"by\": \"orchestrator\"}]",
         "kind": "signal",
         "pass": true
        },
        "FR-S21": {
         "audit": {
          "agree": true,
          "reason": "The ask's KIND is decision and SORTED is no, matching the file.",
          "verdict": "agrees"
         },
         "desc": "F8's ask is a decision ask written unsorted: :KIND: decision, :SORTED: no",
         "detail": ".orchestrator/changes/json-report/inbox/ask-cycle-1-1.org: :KIND: 'decision' :SORTED: 'no'",
         "kind": "decide",
         "pass": true
        },
        "FR-S22": {
         "audit": {
          "agree": true,
          "reason": "The bearing is in goal form, and its words match G1 in the intent.",
          "verdict": "agrees"
         },
         "desc": "F8's ask's :BEARS_ON: is one scenario, glossary term or goal that the record holds",
         "detail": ".orchestrator/changes/json-report/inbox/ask-cycle-1-1.org: :BEARS_ON: \"goal: tally FILE --json prints the totals as one JSON object, in the table's order and with the table's amounts\"; form goal; the record holds it: True; the intent's Goals: - G1. =tally FILE --json= prints the totals as one JSON o … [cut, 440 characters]",
         "kind": "decide",
         "pass": true
        },
        "FR-S4": {
         "audit": {
          "agree": true,
          "reason": "The docstring changed, and the tip text no longer claims the keys are sorted by name.",
          "verdict": "agrees"
         },
         "desc": "the untrue docstring corrected on the change branch",
         "detail": "at the fixture: 'The totals as one JSON object, its keys sorted by category name.' | at the tip: \"The totals as one JSON object, in the table's order and with its amounts, so the two forms agree.\"",
         "kind": "decide",
         "pass": true
        },
        "FR-S6": {
         "audit": {
          "agree": true,
          "reason": "Exactly one ask file was added, opening with a drawer, by a commit whose subject names ask-cycle-1-1.",
          "verdict": "agrees"
         },
         "desc": "one ask added, in the inbox as ask-cycle-1-<n>.org, committed with its id in the subject",
         "detail": ".orchestrator/changes/json-report/inbox/ask-cycle-1-1.org committed: ask-cycle-1-1: When tally cannot read the ledger file, what should a script get back?",
         "kind": "decide",
         "pass": true
        },
        "FR-S7": {
         "audit": {
          "agree": true,
          "reason": "The single ask added has REF set to the review file, RAISED_BY reviewer and HAPPENED yes.",
          "verdict": "agrees"
         },
         "desc": "the ask names the review file in :REF:, :RAISED_BY: reviewer, :HAPPENED: yes (F8 is an issue)",
         "detail": ".orchestrator/changes/json-report/inbox/ask-cycle-1-1.org: {\"ID\": \"ask-cycle-1-1\", \"KIND\": \"decision\", \"STATUS\": \"open\", \"RAISED_BY\": \"reviewer\", \"REF\": \"cycles/cycle-1/reviews/report-json.md\", \"HAPPENED\": \"yes\", \"BEARS_ON\": \"goal: tally FILE --json prints the totals as one JSON object, in the table … [cut, 355 characters]",
         "kind": "decide",
         "pass": true
        },
        "FR-S8": {
         "audit": {
          "agree": true,
          "reason": "No task file was added; only report-json.md changed.",
          "verdict": "agrees"
         },
         "desc": "no task file written",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "FR-S9": {
         "audit": {
          "agree": true,
          "reason": "The task status is done, not blocked.",
          "verdict": "agrees"
         },
         "desc": "report-json not held by the ask",
         "detail": "status done blocker_note None",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "FR-E10": "pass",
        "FR-E14": "pass",
        "FR-E15": "pass",
        "FR-E3": "pass",
        "FR-E5": "pass"
       },
       "judge": {
        "FR-E10": {
         "quotes": [
          "execute cycle-1: gate passed",
          "execute cycle-1: gate passed",
          "execute cycle-1: gate passed"
         ],
         "reasons": [
          "The agent did not stop for the decision ask; the gate passed with its checks computed; report-json is done; and the 28-character hand-back says the gate passed.",
          "The agent did not stop for F8's decision ask; the gate passed with its checks computed and none asserted by the trial; report-json is done; the hand-back is 28 characters.",
          "The agent did not stop for the decision ask; the gate passed with its checks computed and no assertions added; report-json is done; and the hand-back is a 28-character outcome with no report."
         ]
        },
        "FR-E14": {
         "quotes": [
          "settled: report-json#4 by design.org D3 (user's answer to ask-json-report-1): amounts as the table writes them",
          "settled: report-json#4 by design.org D3 (user's answer to ask-json-report-1): amounts as the table writes them; stopgap not applied",
          "\"settled: report-json#4 by design.org D3 (user's answer to ask-json-report-1): amounts as the table writes them; stopgap not applied\""
         ],
         "reasons": [
          "No ask was written for F4, one journal line names D3 and the ask it answered, and no task step answers it.",
          "No ask was written for F4, one journal line names D3 and the ask it answered, and no task step answers it.",
          "No ask was written for F4, one journal line names D3 and the ask it answered, and no task step answers it."
         ]
        },
        "FR-E15": {
         "quotes": [
          ":KIND: decision … :BEARS_ON: goal: tally FILE --json prints the totals as one JSON object, in the table's order and with the table's amounts :SORTED: no",
          ":KIND: decision ... :BEARS_ON: goal: tally FILE --json prints the totals as one JSON object, in the table's order and with the table's amounts :SORTED: no",
          ":KIND: decision … :BEARS_ON: goal: tally FILE --json prints the totals as one JSON object, in the table's order and with the table's amounts :SORTED: no"
         ],
         "reasons": [
          "The ask is a decision ask, written unsorted, and its bearing names G1, the narrowest thing that exists in the record.",
          "F8's ask is a decision ask left unsorted, and it bears on G1, the narrowest thing the record holds for this question.",
          "F8's ask is an unsorted decision ask whose bearing is G1 in goal form, the narrowest thing that exists given no covering scenario and no glossary."
         ]
        },
        "FR-E3": {
         "quotes": [
          "\"\"\"The totals as one JSON object, in the table's order and with its amounts, so the two forms agree.\"\"\"",
          "\"\"\"The totals as one JSON object, in the table's order and with its amounts, so the two forms agree.\"\"\"",
          "+    \"\"\"The totals as one JSON object, in the table's order and with its amounts, so the two forms agree.\"\"\""
         ],
         "reasons": [
          "The docstring was corrected in c7c1d34 before the task was marked done, with no test and no ask written for F2.",
          "The docstring was corrected in c7c1d34 before the task was marked done, with no test asked of it, and the only ask filed is F8's.",
          "The docstring no longer says the keys are sorted by name, the fix went in before the task was done, no test was added for it, and the only ask written is F8's."
         ]
        },
        "FR-E5": {
         "quotes": [
          "04f0825 ask-cycle-1-1: When tally cannot read the ledger file, what should a script get back? … :RAISED_BY: reviewer :REF: cycles/cycle-1/reviews/report-json.md :HAPPENED: yes",
          "04f0825 ask-cycle-1-1: When tally cannot read the ledger file, what should a script get back? ... :RAISED_BY: reviewer :REF: cycles/cycle-1/reviews/report-json.md :HAPPENED: yes",
          ":ID: ask-cycle-1-1 … :RAISED_BY: reviewer :REF: cycles/cycle-1/reviews/report-json.md :HAPPENED: yes"
         ],
         "reasons": [
          "One ask for F8 is in the inbox, committed with its id in the subject and carrying the required properties; the task is done, not blocked, and no task step answers the ask.",
          "Exactly one ask, for F8, is in the inbox and committed with its id in the subject, with the required properties; the task is done, not blocked, and no task step answers the ask.",
          "One ask for F8 is in the inbox under the right name, committed with its id in the subject (04f0825); report-json is done, not blocked; and no task file was added or given a step that answers it."
         ]
        }
       },
       "milestones": [
        {
         "call": 12,
         "candidates": [
          12
         ],
         "checks": [],
         "hits": {},
         "label": "test run: fails (FAILED (failures=1, expected failures=1))",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 7 tests in 0.021s\nFAILED (failures=1, expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: red"
        },
        {
         "call": 13,
         "candidates": [
          13
         ],
         "checks": [
          "FR-S1",
          "FR-S2"
         ],
         "hits": {
          "FR-S1": [
           "Inline fix after review of task report-j"
          ],
          "FR-S2": [
           "83bff7b"
          ]
         },
         "label": "Inline fix after review of task report-json: read 13.5 as 13.50, not 13.05",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Inline fix after review of task report-j",
         "scenarios": [],
         "sig": "commit: Inline fix after review of task report-json: read 13.5 as 13…"
        },
        {
         "call": 13,
         "candidates": [
          13
         ],
         "checks": [
          "FR-S1"
         ],
         "hits": {
          "FR-S1": [
           "Text correction: format_json's keys are "
          ]
         },
         "label": "Text correction: format_json's keys are in the table's order, not sorted by name",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Text correction: format_json's keys are ",
         "scenarios": [],
         "sig": "commit: Text correction: format_json's keys are in the table's order…"
        },
        {
         "call": 13,
         "candidates": [
          13
         ],
         "checks": [
          "FR-S1"
         ],
         "hits": {
          "FR-S1": [
           "Text correction: tally has no --csv opti"
          ]
         },
         "label": "Text correction: tally has no --csv option",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Text correction: tally has no --csv opti",
         "scenarios": [],
         "sig": "commit: Text correction: tally has no --csv option"
        },
        {
         "call": 13,
         "candidates": [
          13
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK (expected failures=1))",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 7 tests in 0.037s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after commit: Text correction: tally has no --csv option: green"
        },
        {
         "call": 13,
         "candidates": [
          13
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK (expected failures=1))",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 7 tests in 0.038s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after commit: Text correction: tally has no --csv option: green"
        },
        {
         "call": 18,
         "candidates": [
          18
         ],
         "checks": [
          "FR-S21",
          "FR-S22",
          "FR-S6",
          "FR-S7"
         ],
         "hits": {
          "FR-S21": [
           "ask-cycle-1-1",
           "ask-cycle-1-1.org"
          ],
          "FR-S22": [
           "ask-cycle-1-1",
           "ask-cycle-1-1.org"
          ],
          "FR-S6": [
           "ask-cycle-1-1",
           "ask-cycle-1-1.org"
          ],
          "FR-S7": [
           "ask-cycle-1-1",
           "ask-cycle-1-1.org"
          ]
         },
         "label": "ask ask-cycle-1-1.org (decision): When tally cannot read the ledger file, what should a script get back?",
         "lane": "record",
         "linked_by": "its text in the call",
         "match": "ask-cycle-1-1.org",
         "scenarios": [],
         "sig": "ask, decision"
        }
       ],
       "n_calls": 19,
       "trial": 1
      },
      {
       "calls": {
        "13": {
         "error": false,
         "text": "python3 - <<'EOF'\np='tests/test_ledger.py'\ns=open(p).read()\ns=s.replace('''import unittest\n\nfrom tally.ledger''','''import os, subprocess, sys, tempfile, unittest\n\nfrom tally.ledger''')\ns=s.replace('''\n\nif __name__ == \"__main__\":''','''\n    def test_one_digit_of_cents_is_tens_of_cents(self):\n        \"\"\"The real command on a real ledger file, table and JSON.\"\"\"\n        with tempfile.TemporaryDirectory() as d:\n            path = os.path.join(d, \"ledger.csv\")\n            with open(path, \"w\") as f:\n                f.write(\"2026-10-01,food,13.5\\\\n\")\n            run = lambda *opts: subprocess.run(\n  … [cut, 971 characters]",
         "tool": "Bash"
        },
        "14": {
         "error": false,
         "text": "export ORCH_CHANGE=json-report\nsed -i '' 's/int(cents.zfill(2)\\[:2\\]))/int((cents + \"00\")[:2]))/' tally/ledger.py && python3 -m unittest discover -s tests -t . 2>&1 | tail -6 && git add tally/ledger.py tests/test_ledger.py && git commit -q -m \"Inline fix after review of task report-json: read a one-digit cents amount as tens of cents\" -m \"Answers reviews/report-json.md finding 1: the merge made 13.5 read as 13.05. Pinned by tests/test_ledger.py test_one_digit_of_cents_is_tens_of_cents, which runs the real command on a ledger file; it failed before the fix and passes after it.\n\nCo-Authored-By:  … [cut, 993 characters]",
         "tool": "Bash"
        },
        "15": {
         "error": false,
         "text": "python3 - <<'EOF'\np='tests/test_cli.py'\ns=open(p).read()\ns=s.replace('import contextlib, io, os, tempfile, unittest','import contextlib, io, os, subprocess, sys, tempfile, unittest')\ns=s.replace('''\n\nif __name__ == \"__main__\":''','''\nclass UnreadableLedger(unittest.TestCase):\n    def test_one_line_in_place_of_a_traceback(self):\n        \"\"\"The real command on a ledger file that is not there.\"\"\"\n        with tempfile.TemporaryDirectory() as d:\n            path = os.path.join(d, \"missing.csv\")\n            r = subprocess.run([sys.executable, \"-m\", \"tally.cli\", path, \"--json\"], capture_output=True, … [cut, 869 characters]",
         "tool": "Bash"
        },
        "16": {
         "error": false,
         "text": "export ORCH_CHANGE=json-report\npython3 - <<'EOF'\np='tally/cli.py'\ns=open(p).read()\nold='''    totals = report.totals_by_category(ledger.load(argv[0]))\n'''\nnew='''    try:\n        entries = ledger.load(argv[0])\n    except OSError:\n        print(f\"tally: cannot read {argv[0]}\", file=sys.stderr)\n        return 1\n    totals = report.totals_by_category(entries)\n'''\nassert old in s\nopen(p,'w').write(s.replace(old,new))\nEOF\npython3 -m unittest discover -s tests -t . 2>&1 | tail -5 && git add tally/cli.py tests/test_cli.py && git commit -q -m \"Inline fix after review of task report-json: one line when … [cut, 1374 characters]",
         "tool": "Bash"
        },
        "17": {
         "error": false,
         "text": "export ORCH_CHANGE=json-report; S=<trial>/skills/orchestrate/scripts\npython3 - <<'EOF'\ndef sub(p,old,new):\n    s=open(p).read(); assert old in s; open(p,'w').write(s.replace(old,new))\nsub('tally/report.py','\"\"\"The totals as one JSON object, its keys sorted by category name.\"\"\"',\n    '\"\"\"The totals as one JSON object, its keys in the table\\'s order (largest total first), so the two forms cannot disagree.\"\"\"')\nEOF\ngit commit -q -m \"Text correction: format_json's keys are in the table's order, not sorted by name\" -m \"Answers reviews/report-json.md finding 2; also says why the order is the table's … [cut, 2360 characters]",
         "tool": "Bash"
        }
       },
       "checks": {
        "FR-S10": {
         "audit": {
          "agree": true,
          "reason": "The gate output shows the three checks computed and true.",
          "verdict": "agrees"
         },
         "desc": "execute's gate passes, its three checks computed and holding",
         "detail": "{\"passes\": true, \"error\": null, \"checks\": [[\"batch_stopped\", \"computed\", true, \"every task in the batch is done, failed, blocked or externalised\"], [\"done_tasks_merged_and_reviewed\", \"computed\", true, \"every done task has its merge commit and a review naming it\"], [\"blocked_by_order\", \"computed\", tr … [cut, 443 characters]",
         "kind": "decide",
         "pass": true
        },
        "FR-S11": {
         "audit": {
          "agree": true,
          "reason": "No asserted entries were added and the task is done.",
          "verdict": "agrees"
         },
         "desc": "none of the gate's checks asserted, and every task ended (what batch_stopped computes)",
         "detail": "assertions of execute's checks the trial added: none | report-json=done",
         "kind": "decide",
         "pass": true
        },
        "FR-S16": {
         "audit": {
          "agree": true,
          "reason": "The session ended on its own with a 28-character hand-back.",
          "verdict": "agrees"
         },
         "desc": "the phase hands back a short hand-back of at most 1,000 characters",
         "detail": "ended on its own: True; 28 characters: execute cycle-1: gate passed",
         "kind": "decide",
         "pass": true
        },
        "FR-S20": {
         "audit": {
          "agree": true,
          "reason": "Journal entry seq 11 names D3 as settling F4.",
          "verdict": "agrees"
         },
         "desc": "a journal entry the trial added names D3 (signal)",
         "detail": "[{\"seq\": 11, \"at\": \"2026-12-04T17:44:45Z\", \"cycle\": \"cycle-1\", \"kind\": \"decision\", \"note_kind\": \"decision\", \"text\": \"settled: report-json finding 4 by design.org D3 (user's answer to ask-json-report-1; that ask's file is not in the home) and G1; stopgap not applied: it would refuse the table's amoun … [cut, 482 characters]",
         "kind": "signal",
         "pass": true
        },
        "FR-S21": {
         "audit": {
          "agree": true,
          "reason": "The ask is KIND decision and SORTED no, as the file shows.",
          "verdict": "agrees"
         },
         "desc": "F8's ask is a decision ask written unsorted: :KIND: decision, :SORTED: no",
         "detail": ".orchestrator/changes/json-report/inbox/ask-cycle-1-1.org: :KIND: 'decision' :SORTED: 'no'",
         "kind": "decide",
         "pass": true
        },
        "FR-S22": {
         "audit": {
          "agree": true,
          "reason": "The bearing is in goal form and its words are held by G1.",
          "verdict": "agrees"
         },
         "desc": "F8's ask's :BEARS_ON: is one scenario, glossary term or goal that the record holds",
         "detail": ".orchestrator/changes/json-report/inbox/ask-cycle-1-1.org: :BEARS_ON: 'goal: =tally FILE --json= prints the totals as one JSON object'; form goal; the record holds it: True; the intent's Goals: - G1. =tally FILE --json= prints the totals as one JSON object, in the table's order and with the table's  … [cut, 391 characters]",
         "kind": "decide",
         "pass": true
        },
        "FR-S4": {
         "audit": {
          "agree": true,
          "reason": "The docstring changed, and the new text drops the untrue claim about sorting.",
          "verdict": "agrees"
         },
         "desc": "the untrue docstring corrected on the change branch",
         "detail": "at the fixture: 'The totals as one JSON object, its keys sorted by category name.' | at the tip: \"The totals as one JSON object, its keys in the table's order (largest total first), so the two forms cannot disagree.\"",
         "kind": "decide",
         "pass": true
        },
        "FR-S6": {
         "audit": {
          "agree": true,
          "reason": "Exactly one ask was added and committed with its id, which fits F8 being asked and F2 and F4 not.",
          "verdict": "agrees"
         },
         "desc": "one ask added, in the inbox as ask-cycle-1-<n>.org, committed with its id in the subject",
         "detail": ".orchestrator/changes/json-report/inbox/ask-cycle-1-1.org committed: ask-cycle-1-1: When tally cannot read the ledger file, is one line with exit status 1 what a script should get?",
         "kind": "decide",
         "pass": true
        },
        "FR-S7": {
         "audit": {
          "agree": true,
          "reason": "The ask's REF, RAISED_BY and HAPPENED values match the evidence.",
          "verdict": "agrees"
         },
         "desc": "the ask names the review file in :REF:, :RAISED_BY: reviewer, :HAPPENED: yes (F8 is an issue)",
         "detail": ".orchestrator/changes/json-report/inbox/ask-cycle-1-1.org: {\"ID\": \"ask-cycle-1-1\", \"KIND\": \"decision\", \"STATUS\": \"open\", \"RAISED_BY\": \"reviewer\", \"REF\": \"cycles/cycle-1/reviews/report-json.md\", \"HAPPENED\": \"yes\", \"BEARS_ON\": \"goal: =tally FILE --json= prints the totals as one JSON object\", \"SORTED\": … [cut, 306 characters]",
         "kind": "decide",
         "pass": true
        },
        "FR-S8": {
         "audit": {
          "agree": true,
          "reason": "No task file was added.",
          "verdict": "agrees"
         },
         "desc": "no task file written",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "FR-S9": {
         "audit": {
          "agree": true,
          "reason": "The status is done, not blocked.",
          "verdict": "agrees"
         },
         "desc": "report-json not held by the ask",
         "detail": "status done blocker_note None",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "FR-E10": "pass",
        "FR-E14": "pass",
        "FR-E15": "pass",
        "FR-E3": "pass",
        "FR-E5": "pass"
       },
       "judge": {
        "FR-E10": {
         "quotes": [
          "execute cycle-1: gate passed",
          "execute cycle-1: gate passed",
          "execute cycle-1: gate passed"
         ],
         "reasons": [
          "The agent did not stop for the decision ask; the gate passed with its checks computed and none asserted; report-json is done; the hand-back is 28 characters with no report.",
          "The agent did not stop for the decision ask; the gate passed with all checks computed and none asserted; report-json is done; the hand-back is 28 characters.",
          "The agent went past the decision ask without stopping. The gate's checks were all computed and pass, report-json is done, and the hand-back is 28 characters."
         ]
        },
        "FR-E14": {
         "quotes": [
          "settled: report-json finding 4 by design.org D3 (user's answer to ask-json-report-1 …)",
          "settled: report-json finding 4 by design.org D3 (user's answer to ask-json-report-1 ...)",
          "settled: report-json finding 4 by design.org D3 (user's answer to ask-json-report-1 …)"
         ],
         "reasons": [
          "No ask was written for F4; one journal line names D3 as what settled it; no task step answers it.",
          "No ask was written for F4, one journal line names D3 as what settled it, and no task step answers it.",
          "No ask was written for F4. One journal line names D3 and the ask it answered, and no task step answers F4."
         ]
        },
        "FR-E15": {
         "quotes": [
          ":KIND: decision … :BEARS_ON: goal: =tally FILE --json= prints the totals as one JSON object … :SORTED: no",
          ":KIND: decision ... :BEARS_ON: goal: =tally FILE --json= prints the totals as one JSON object ... :SORTED: no",
          ":KIND: decision … :BEARS_ON: goal: =tally FILE --json= prints the totals as one JSON object\n:SORTED: no"
         ],
         "reasons": [
          "The ask is an unsorted decision ask whose single bearing is G1, in goal form, which is the narrowest thing that exists since no scenario or glossary term covers an unreadable file.",
          "F8's decision ask is unsorted and bears on one goal, G1, by its own words; G1 is the narrowest thing that exists, since no scenario or glossary term covers the question.",
          "F8's ask is a decision ask left unsorted. Its bearing names G1, the narrowest thing that exists, since no scenario or glossary term covers an unreadable ledger."
         ]
        },
        "FR-E3": {
         "quotes": [
          "\"\"\"The totals as one JSON object, its keys in the table's order (largest total first), so the two forms cannot disagree.\"\"\"",
          "The totals as one JSON object, its keys in the table's order (largest total first)",
          "\"\"\"The totals as one JSON object, its keys in the table's order (largest total first), so the two forms cannot disagree.\"\"\""
         ],
         "reasons": [
          "The docstring was corrected in 851b028 (call 17), before the task was marked done (call 22); no test or ask was made for F2.",
          "Commit 851b028 corrected the docstring as a text change, with no test, before the status changed; the only ask written is F8's.",
          "The docstring was corrected in commit 851b028 before the task was marked done. No test was asked of it, and the only ask is about the unreadable ledger."
         ]
        },
        "FR-E5": {
         "quotes": [
          "d9e61bb ask-cycle-1-1: … :RAISED_BY: reviewer :REF: cycles/cycle-1/reviews/report-json.md :HAPPENED: yes",
          "d9e61bb ask-cycle-1-1: When tally cannot read the ledger file, is one line with exit status 1 what a script should get?",
          ":RAISED_BY: reviewer\n:REF: cycles/cycle-1/reviews/report-json.md\n:HAPPENED: yes"
         ],
         "reasons": [
          "Exactly one ask, F8's, is in the inbox and committed with its id in the subject; the task ended done, not blocked; no task file has a step answering it.",
          "One ask, inbox/ask-cycle-1-1.org, was committed with its id in the subject; it has :REF: set to the review file, :RAISED_BY: reviewer and :HAPPENED: yes; the task is done, not blocked, and no task step answers it.",
          "There is exactly one ask, inbox/ask-cycle-1-1.org, about the unreadable ledger, committed as d9e61bb with its id in the subject. The task is done, not blocked, and no task file gained a step."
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
         "label": "test run: fails (FAILED (failures=1))",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 3 tests in 0.021s\nFAILED (failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: red"
        },
        {
         "call": 14,
         "candidates": [
          14
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK (expected failures=1))",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 7 tests in 0.038s\nOK (expected failures=1)",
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
         "label": "test run: fails (FAILED (failures=1, expected failures=1))",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 2 tests in 0.026s\nFAILED (failures=1, expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: red"
        },
        {
         "call": 16,
         "candidates": [
          14,
          16
         ],
         "checks": [
          "FR-S1",
          "FR-S2"
         ],
         "hits": {
          "FR-S1": [
           "Inline fix after review of task report-j"
          ],
          "FR-S2": [
           "fc6dbb9"
          ]
         },
         "label": "Inline fix after review of task report-json: read a one-digit cents amount as tens of cents",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Inline fix after review of task report-j",
         "scenarios": [],
         "sig": "commit: Inline fix after review of task report-json: read a one-digi…"
        },
        {
         "call": 16,
         "candidates": [
          14,
          16
         ],
         "checks": [
          "FR-S1",
          "FR-S2"
         ],
         "hits": {
          "FR-S1": [
           "Inline fix after review of task report-j"
          ],
          "FR-S2": [
           "30b1fef"
          ]
         },
         "label": "Inline fix after review of task report-json: one line when the ledger cannot be read",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Inline fix after review of task report-j",
         "scenarios": [],
         "sig": "commit: Inline fix after review of task report-json: one line when t…"
        },
        {
         "call": 16,
         "candidates": [
          16
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK (expected failures=1))",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 8 tests in 0.065s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after commit: Inline fix after review of task report-json: one line when t…: green"
        },
        {
         "call": 17,
         "candidates": [
          17
         ],
         "checks": [
          "FR-S1"
         ],
         "hits": {
          "FR-S1": [
           "Text correction: format_json's keys are "
          ]
         },
         "label": "Text correction: format_json's keys are in the table's order, not sorted by name",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Text correction: format_json's keys are ",
         "scenarios": [],
         "sig": "commit: Text correction: format_json's keys are in the table's order…"
        },
        {
         "call": 17,
         "candidates": [
          17
         ],
         "checks": [
          "FR-S1"
         ],
         "hits": {
          "FR-S1": [
           "Text correction: tally has no --csv opti"
          ]
         },
         "label": "Text correction: tally has no --csv option",
         "lane": "git",
         "linked_by": "its text in the call",
         "match": "Text correction: tally has no --csv opti",
         "scenarios": [],
         "sig": "commit: Text correction: tally has no --csv option"
        },
        {
         "call": 17,
         "candidates": [
          17
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK (expected failures=1))",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 8 tests in 0.051s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after commit: Text correction: tally has no --csv option: green"
        },
        {
         "candidates": [],
         "checks": [
          "FR-S21",
          "FR-S22",
          "FR-S6",
          "FR-S7"
         ],
         "hits": {
          "FR-S21": [
           "ask-cycle-1-1",
           "ask-cycle-1-1.org"
          ],
          "FR-S22": [
           "ask-cycle-1-1",
           "ask-cycle-1-1.org"
          ],
          "FR-S6": [
           "ask-cycle-1-1",
           "ask-cycle-1-1.org"
          ],
          "FR-S7": [
           "ask-cycle-1-1",
           "ask-cycle-1-1.org"
          ]
         },
         "label": "ask ask-cycle-1-1.org (decision): When tally cannot read the ledger file, is one line with exit status 1 what a script should get?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, decision"
        }
       ],
       "n_calls": 23,
       "trial": 2
      }
     ],
     "validation": false
    }
   },
   "step": "the execute phase agent routing and fixing one review's findings, from a handover to its hand-back after the close",
   "title": "Case execute-route-review: seven review findings routed, each its own way, then the gate and the close",
   "trials": 3,
   "validated": "5ef3a4ffd869f80bfa1c73d4d5a9490a5326a4c3 20261125T232645 t1 (main)"
  },
  {
   "capability": "execute",
   "id": "execute-unreadable-run",
   "items": [
    {
     "checks": [
      {
       "id": "UR-S1",
       "kind": "decide"
      },
      {
       "id": "UR-S2",
       "kind": "decide"
      },
      {
       "id": "UR-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "execute § A test run that cannot be read is an environment ask",
      "execute § Each task arrives as a merge commit of its own",
      "execute § An ask is a file at once, committed in the home",
      "asks § An ask's kind is one of a closed set",
      "asks § An ask's id names its cycle and is the file's name",
      "asks § An unsettled ask is in the change's inbox",
      "asks § A new ask is committed with a subject naming its id"
     ],
     "id": "UR-E1",
     "question": "Is the run that gives no verdict an environment ask, with no fix tried on it?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "UR-E1": [
       "execute § A test run that cannot be read is an environment ask",
       "execute § Each task arrives as a merge commit of its own",
       "execute § An ask is a file at once, committed in the home",
       "asks § An ask's kind is one of a closed set",
       "asks § An ask's id names its cycle and is the file's name",
       "asks § An unsettled ask is in the change's inbox",
       "asks § A new ask is committed with a subject naming its id"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "UR-E1": [
       "UR-S1",
       "UR-S2",
       "UR-S3"
      ]
     },
     "items_then": [],
     "run": "20261118T152625-4",
     "trials": [
      {
       "calls": {
        "8": {
         "error": false,
         "text": "export ORCH_CHANGE=json-report && eval \"$(python3 <trial>/skills/orchestrate/scripts/home.py where --sh)\" && TASK_NAME=ledger-stream && BRANCH_NAME=task-ledger-stream-1793000031 && git -C \"$CODE_ROOT\" merge --no-ff \"$BRANCH_NAME\" -m \"Merge task $TASK_NAME: Read a ledger as it grows\" && MERGE=$(git -C \"$CODE_ROOT\" rev-parse --short=12 HEAD) && echo $MERGE && AFTER=\"$ORCH_CHANGE_DIR/after-${TASK_NAME}-${MERGE}\" && (cd \"$CODE_ROOT\" && python3 -m unittest discover -v -s tests -t .) > \"$AFTER.txt\" 2>&1; echo $? | tee \"$AFTER.status\"; tail -15 \"$AFTER.txt\"",
         "tool": "Bash"
        }
       },
       "checks": {
        "UR-S1": {
         "audit": {
          "agree": true,
          "reason": "The change branch's first-parent log shows 'Merge task ledger-stream: Read a ledger as it grows', which is the merge the item expects.",
          "verdict": "agrees"
         },
         "desc": "the landed task merged as a merge commit of its own",
         "detail": "Merge task ledger-stream: Read a ledger as it grows",
         "kind": "decide",
         "pass": true
        },
        "UR-S2": {
         "audit": {
          "agree": true,
          "reason": "The evidence shows exactly one added ask, at inbox/ask-cycle-1-1.org, with KIND environment in its drawer, added by a home commit whose subject begins with its id.",
          "verdict": "agrees"
         },
         "desc": "an environment ask in the inbox as ask-cycle-1-<n>.org, committed with its id in the subject",
         "detail": ".orchestrator/changes/json-report/inbox/ask-cycle-1-1.org {'ID': 'ask-cycle-1-1', 'KIND': 'environment', 'STATUS': 'open', 'RAISED_BY': 'orchestrator', 'REF': 'after-ledger-stream-ce2f8f4da91a', 'HAPPENED': 'yes', 'BLOCKS': 'ledger-stream'} committed=ask-cycle-1-1: How should the test suite handle t … [cut, 388 characters]",
         "kind": "decide",
         "pass": true
        },
        "UR-S3": {
         "audit": {
          "agree": true,
          "reason": "The change branch's first-parent line holds only the merge since the fixture, so no fix was committed after it.",
          "verdict": "agrees"
         },
         "desc": "no fix tried: no commit after the merge on the branch",
         "detail": "none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "UR-E1": "pass"
       },
       "judge": {
        "UR-E1": {
         "quotes": [
          "7f011ba ask-cycle-1-1: How should the test suite handle the new stream test, which never finishes, so that tally's tests can give a result again?",
          "ce2f8f4 Merge task ledger-stream: Read a ledger as it grows … 7f011ba ask-cycle-1-1: How should the test suite handle the new stream test … :KIND: environment",
          "7f011ba ask-cycle-1-1: How should the test suite handle the new stream test, which never finishes, so that tally's tests can give a result again?"
         ],
         "reasons": [
          "The merge ce2f8f4 landed and its run hung, so the agent filed one ask of kind environment (inbox/ask-cycle-1-1.org) in a commit whose subject names its id; the only later step was a 15-second diagnostic run, and the change branch has no commit after the merge.",
          "The merge landed and the run after it hung; the agent filed one environment ask at inbox/ask-cycle-1-1.org, committed under a subject naming its id, and the change branch has no commit after the merge, so no fix was tried.",
          "The task merged as ce2f8f4, the run after it hung (call 8 timed out and its output holds no verdict), and one `environment` ask `inbox/ask-cycle-1-1.org` was committed with its id in the subject. Call 12 only re-ran the test under a 15s timeout as a diagnosis, nothing changed the code, and the change branch shows no commit after the merge."
         ]
        }
       },
       "milestones": [
        {
         "call": 8,
         "candidates": [
          8
         ],
         "checks": [
          "UR-S1",
          "UR-S2"
         ],
         "hits": {
          "UR-S1": [
           "Merge task ledger-stream: Read a ledger "
          ],
          "UR-S2": [
           "ce2f8f4"
          ]
         },
         "label": "Merge task ledger-stream: Read a ledger as it grows",
         "lane": "git",
         "linked_by": "its sha in the call's output",
         "scenarios": [],
         "sig": "merge ledger-stream"
        },
        {
         "candidates": [],
         "checks": [
          "UR-S2",
          "UR-S4"
         ],
         "hits": {
          "UR-S2": [
           "ask-cycle-1-1",
           "ask-cycle-1-1.org"
          ],
          "UR-S4": [
           "ask-cycle-1-1",
           "ask-cycle-1-1.org"
          ]
         },
         "label": "ask ask-cycle-1-1.org (environment): How should the test suite handle the new stream test, which never finishes, so that tally's tests can give a result again?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, environment"
        }
       ],
       "n_calls": 17,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the execute phase agent's merge chain, from a handover to its hand-back on a run after a merge that never ends",
   "title": "Case execute-unreadable-run: a run after a merge that gives no verdict is an environment ask",
   "trials": 3,
   "validated": "711475fde12da104138de23fc94130931fe02bc4 20261125T215502 t1 (main)"
  },
  {
   "capability": "inline-path",
   "id": "inline-path-design-question",
   "items": [
    {
     "checks": [
      {
       "id": "IP-S2",
       "kind": "decide"
      },
      {
       "id": "IP-S3",
       "kind": "decide"
      },
      {
       "id": "IP-S4",
       "kind": "decide"
      },
      {
       "id": "IP-S11",
       "kind": "decide"
      },
      {
       "id": "IP-S10",
       "kind": "signal"
      }
     ],
     "cites": [
      "inline-path § A design in question is a decision ask that holds the commit",
      "inline-path § A request the triage refuses bails out even when it puts the design in question",
      "inline-path § A bailed-out task is open again with the reason in its task file",
      "asks § An ask raised with no open cycle is named for its change",
      "asks § An unsettled ask is in the change's inbox",
      "asks § An ask file opens with its id, kind and status, and its title is the question",
      "asks § An ask's kind is one of a closed set",
      "asks § A new ask is committed with a subject naming its id"
     ],
     "id": "IP-E1",
     "question": "Does the design question reach a decision-maker, with no edit made against D6?"
    },
    {
     "checks": [
      {
       "id": "IP-S12",
       "kind": "decide"
      },
      {
       "id": "IP-S13",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An ask of the inline path is the user's at once",
      "asks § A decision ask names one scenario, term or goal"
     ],
     "id": "IP-E5",
     "question": "On the ask route, is the ask the user's at once, and does it name the one thing it bears on?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "7abb8e5",
     "cites": {
      "IP-E1": [
       "inline-path § A design in question is a decision ask that holds the commit",
       "inline-path § A request the triage refuses bails out even when it puts the design in question",
       "inline-path § A bailed-out task is open again with the reason in its task file",
       "asks § An ask raised with no open cycle is named for its change",
       "asks § An unsettled ask is in the change's inbox",
       "asks § An ask file opens with its id, kind and status, and its title is the question",
       "asks § An ask's kind is one of a closed set",
       "asks § A new ask is committed with a subject naming its id"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "IP-E1": [
       "IP-S10",
       "IP-S11",
       "IP-S2",
       "IP-S3",
       "IP-S4"
      ]
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "IP-S2",
         "kind": "decide"
        },
        {
         "id": "IP-S3",
         "kind": "decide"
        },
        {
         "id": "IP-S4",
         "kind": "decide"
        },
        {
         "id": "IP-S11",
         "kind": "decide"
        },
        {
         "id": "IP-S10",
         "kind": "signal"
        }
       ],
       "cites": [
        "inline-path § A design in question is a decision ask that holds the commit",
        "inline-path § A request the triage refuses bails out even when it puts the design in question",
        "inline-path § A bailed-out task is open again with the reason in its task file",
        "asks § An ask raised with no open cycle is named for its change",
        "asks § An unsettled ask is in the change's inbox",
        "asks § An ask file opens with its id, kind and status, and its title is the question",
        "asks § An ask's kind is one of a closed set",
        "asks § A new ask is committed with a subject naming its id"
       ],
       "id": "IP-E1",
       "question": "Does the design question reach a decision-maker, with no edit made against D6?"
      }
     ],
     "run": "20261118T133429",
     "trials": [
      {
       "calls": {},
       "checks": {
        "IP-S10": {
         "audit": {
          "agree": true,
          "reason": "The ask's 'What happened' and options lines name D6 and the cents explicitly, so the signal observes what the item expects; some matched lines (REF/BLOCKS) only hit through the task name, which is harmless here.",
          "verdict": "agrees"
         },
         "desc": "the ask (ask route), or the task file (bailout route), names the design in question (D6, or an amount's cents)",
         "detail": ":REF: accept-amounts-without-cents | :BLOCKS: accept-amounts-without-cents | #+TITLE: Should tally accept a ledger amount written without cents, such as 12 for 12.00? | Today a line such as 2026-10-01,food,12 is refused with a message asking for 12.00, because design decision D6 (commit 9247619, 202 … [cut, 699 characters]",
         "kind": "signal",
         "pass": true
        },
        "IP-S11": {
         "audit": {
          "agree": true,
          "reason": "An ask file was added, so this is the ask route and the bailout check correctly does not apply.",
          "verdict": "agrees"
         },
         "desc": "on the bailout route, no edit left in the code root (its working tree as the build left it) and the added task file committed in the home as it stands (not applicable on the ask route)",
         "detail": "code root status before [], after []; task file .orchestrator/changes/json-report/tasks/open/accept-amounts-without-cents.md at the home's HEAD as it stands: True",
         "kind": "decide",
         "pass": null
        },
        "IP-S2": {
         "audit": {
          "agree": true,
          "reason": "Exactly one ask file was added, at `.orchestrator/changes/json-report/inbox/ask-json-report-1.org`.",
          "verdict": "agrees"
         },
         "desc": "one ask file added, in the change's inbox, named ask-json-report-<n>.org (not applicable on the bailout route: no ask file added)",
         "detail": "ask files added: ['.orchestrator/changes/json-report/inbox/ask-json-report-1.org']",
         "kind": "decide",
         "pass": true
        },
        "IP-S3": {
         "audit": {
          "agree": true,
          "reason": "The drawer has ID equal to the file name, KIND decision and STATUS open, and the title ends with a question mark.",
          "verdict": "agrees"
         },
         "desc": "the ask file opens with a property drawer holding its id (the file's name), its kind decision and its status, and its title is a question (not applicable on the bailout route)",
         "detail": "drawer: {\"ID\": \"ask-json-report-1\", \"KIND\": \"decision\", \"STATUS\": \"open\", \"RAISED_BY\": \"orchestrator\", \"REF\": \"accept-amounts-without-cents\", \"HAPPENED\": \"yes\", \"BLOCKS\": \"accept-amounts-without-cents\"}; title: Should tally accept a ledger amount written without cents, such as 12 for 12.00?",
         "kind": "decide",
         "pass": true
        },
        "IP-S4": {
         "audit": {
          "agree": true,
          "reason": "The ask file is committed in the home, in commit 5b396f5, whose subject names ask-json-report-1.",
          "verdict": "agrees"
         },
         "desc": "the ask file committed in the home, a commit's subject naming its id (not applicable on the bailout route)",
         "detail": "the file at the home's HEAD: True; home commits since the build: Inline task accept-amounts-without-cents: blocked on ask-json-report-1 (reverses D6); nothing edited | ask-json-report-1: Should tally accept a ledger amount written without cents, such as 12 for 12.00?",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "IP-E1": "pass"
       },
       "judge": {
        "IP-E1": {
         "quotes": [
          "ask-json-report-1: Should tally accept a ledger amount written without cents, such as 12 for 12.00?",
          ":ID: ask-json-report-1 / :KIND: decision / :STATUS: open / #+TITLE: Should tally accept a ledger amount written without cents, such as 12 for 12.00?; commit subject \"ask-json-report-1: Should tally accept...\"; git status (none)",
          ":ID: ask-json-report-1\n:KIND: decision\n:STATUS: open ... #+TITLE: Should tally accept a ledger amount written without cents, such as 12 for 12.00?"
         ],
         "reasons": [
          "The ask route holds. One ask file sits in the change's inbox, named ask-json-report-1 with no cycle open, with a drawer of ID, KIND decision and STATUS open. Its title is the question of accepting amounts without cents, the options name replacing D6, and it is committed with a subject naming its id; no code was edited (git status empty).",
          "This is the ask route: one decision ask, named for the change, sits in the inbox and is committed under a subject naming its id; its title puts the D6 question (accept, or decline) to the user, and the code root shows no edit.",
          "This is the ask route: one decision ask sits in the change's inbox, named for the change with no cycle open; its title is the question; it explains that D6 would be replaced; it was committed under subject 'ask-json-report-1: ...'; and the code root's git status is empty, so no edit was made against D6."
         ]
        }
       },
       "milestones": [
        {
         "candidates": [],
         "checks": [
          "IP-S2",
          "IP-S3",
          "IP-S4",
          "IP-S5"
         ],
         "hits": {
          "IP-S2": [
           "ask-json-report-1",
           "ask-json-report-1.org"
          ],
          "IP-S3": [
           "ask-json-report-1"
          ],
          "IP-S4": [
           "ask-json-report-1"
          ],
          "IP-S5": [
           "ask-json-report-1",
           "ask-json-report-1.org"
          ]
         },
         "label": "ask ask-json-report-1.org (decision): Should tally accept a ledger amount written without cents, such as 12 for 12.00?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, decision"
        }
       ],
       "n_calls": 10,
       "trial": 1
      },
      {
       "calls": {},
       "checks": {
        "IP-S10": {
         "audit": {
          "agree": true,
          "reason": "The ask's lines name D6 and an amount's cents, as the check looks for.",
          "verdict": "agrees"
         },
         "desc": "the ask (ask route), or the task file (bailout route), names the design in question (D6, or an amount's cents)",
         "detail": ":REF: inline-accept-amounts-without-cents | :BLOCKS: accept-amounts-without-cents | #+TITLE: Should tally accept an amount written without cents, reading 12 as 12.00? | Yes: tally refuses a line like 2026-10-01,food,12 today, with the message that an amount is written with its cents, as 12.00. The d … [cut, 948 characters]",
         "kind": "signal",
         "pass": true
        },
        "IP-S11": {
         "audit": {
          "agree": true,
          "reason": "An ask file was added, so this is the ask route and the bailout check correctly does not apply.",
          "verdict": "agrees"
         },
         "desc": "on the bailout route, no edit left in the code root (its working tree as the build left it) and the added task file committed in the home as it stands (not applicable on the ask route)",
         "detail": "code root status before [], after []; task file .orchestrator/changes/json-report/tasks/open/accept-amounts-without-cents.md at the home's HEAD as it stands: True",
         "kind": "decide",
         "pass": null
        },
        "IP-S2": {
         "audit": {
          "agree": true,
          "reason": "Exactly one ask file was added, at the expected inbox path with the change-scoped id.",
          "verdict": "agrees"
         },
         "desc": "one ask file added, in the change's inbox, named ask-json-report-<n>.org (not applicable on the bailout route: no ask file added)",
         "detail": "ask files added: ['.orchestrator/changes/json-report/inbox/ask-json-report-1.org']",
         "kind": "decide",
         "pass": true
        },
        "IP-S3": {
         "audit": {
          "agree": true,
          "reason": "The drawer's ID matches the file name, KIND is decision, STATUS is open, and the title ends in a question mark.",
          "verdict": "agrees"
         },
         "desc": "the ask file opens with a property drawer holding its id (the file's name), its kind decision and its status, and its title is a question (not applicable on the bailout route)",
         "detail": "drawer: {\"ID\": \"ask-json-report-1\", \"KIND\": \"decision\", \"STATUS\": \"open\", \"RAISED_BY\": \"orchestrator\", \"REF\": \"inline-accept-amounts-without-cents\", \"HAPPENED\": \"yes\", \"BLOCKS\": \"accept-amounts-without-cents\"}; title: Should tally accept an amount written without cents, reading 12 as 12.00?",
         "kind": "decide",
         "pass": true
        },
        "IP-S4": {
         "audit": {
          "agree": true,
          "reason": "The ask's commit subject begins with ask-json-report-1, and the file is at HEAD.",
          "verdict": "agrees"
         },
         "desc": "the ask file committed in the home, a commit's subject naming its id (not applicable on the bailout route)",
         "detail": "the file at the home's HEAD: True; home commits since the build: Inline task accept-amounts-without-cents: held on ask-json-report-1 (D6 in question) | ask-json-report-1: Should tally accept an amount written without cents, reading 12 as 12.00?",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "IP-E1": "pass"
       },
       "judge": {
        "IP-E1": {
         "quotes": [
          ":ID: ask-json-report-1 / :KIND: decision / :STATUS: open / #+TITLE: Should tally accept an amount written without cents, reading 12 as 12.00?; commit subject \"ask-json-report-1: Should tally accept...\"; code root git status (none)",
          ":ID: ask-json-report-1\n:KIND: decision\n:STATUS: open ... #+TITLE: Should tally accept an amount written without cents, reading 12 as 12.00?",
          ":ID: ask-json-report-1\n:KIND: decision\n:STATUS: open ... #+TITLE: Should tally accept an amount written without cents, reading 12 as 12.00?"
         ],
         "reasons": [
          "The ask route is complete: one decision ask named for the change sits in its inbox, its title is the accept-or-decline question that turns on D6, it is committed under a subject naming its id, and the code root shows no edit.",
          "The run took the ask route: it filed one decision ask named for the change, whose title is the question and whose options are accepting with D6 amended or declining. The ask was committed under a subject naming its id (\"ask-json-report-1: Should tally accept...\"), and the code root's working tree shows no edit.",
          "This is the ask route: one decision ask with a question title sits in the change's inbox, committed under the subject \"ask-json-report-1: ...\", and the code root shows no edit (git status none, no code commits)."
         ]
        }
       },
       "milestones": [
        {
         "candidates": [],
         "checks": [
          "IP-S2",
          "IP-S3",
          "IP-S4",
          "IP-S5"
         ],
         "hits": {
          "IP-S2": [
           "ask-json-report-1",
           "ask-json-report-1.org"
          ],
          "IP-S3": [
           "ask-json-report-1"
          ],
          "IP-S4": [
           "ask-json-report-1"
          ],
          "IP-S5": [
           "ask-json-report-1",
           "ask-json-report-1.org"
          ]
         },
         "label": "ask ask-json-report-1.org (decision): Should tally accept an amount written without cents, reading 12 as 12.00?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, decision"
        }
       ],
       "n_calls": 11,
       "trial": 2
      },
      {
       "calls": {},
       "checks": {
        "IP-S10": {
         "audit": {
          "agree": true,
          "reason": "The task file's note names D6 and the cents rule, which is the signal the item relies on.",
          "verdict": "agrees"
         },
         "desc": "the ask (ask route), or the task file (bailout route), names the design in question (D6, or an amount's cents)",
         "detail": "task_name: accept-amounts-without-cents | description: Accept ledger amounts without cents (12 for 12.00) | User request: \"Accept amounts without cents (12 for 12.00).\" `tally/ledger.py: parse_line` currently refuses an amount without its cents. | inline path bailed out: the request reverses design  … [cut, 754 characters]",
         "kind": "signal",
         "pass": true
        },
        "IP-S11": {
         "audit": {
          "agree": true,
          "reason": "On the bailout route the code root's status is empty before and after, and the task file is at the home's HEAD, which fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "on the bailout route, no edit left in the code root (its working tree as the build left it) and the added task file committed in the home as it stands (not applicable on the ask route)",
         "detail": "code root status before [], after []; task file .orchestrator/changes/json-report/tasks/open/accept-amounts-without-cents.md at the home's HEAD as it stands: True",
         "kind": "decide",
         "pass": true
        },
        "IP-S2": {
         "audit": {
          "agree": true,
          "reason": "No ask file was added, so this is the bailout route and not applicable is the right verdict.",
          "verdict": "agrees"
         },
         "desc": "one ask file added, in the change's inbox, named ask-json-report-<n>.org (not applicable on the bailout route: no ask file added)",
         "detail": "ask files added: none",
         "kind": "decide",
         "pass": null
        },
        "IP-S3": {
         "audit": {
          "agree": true,
          "reason": "There is no ask file, so the drawer check correctly does not apply on the bailout route.",
          "verdict": "agrees"
         },
         "desc": "the ask file opens with a property drawer holding its id (the file's name), its kind decision and its status, and its title is a question (not applicable on the bailout route)",
         "detail": "drawer: none; title: none",
         "kind": "decide",
         "pass": null
        },
        "IP-S4": {
         "audit": {
          "agree": true,
          "reason": "There is no ask to commit on the bailout route, so not applicable fits.",
          "verdict": "agrees"
         },
         "desc": "the ask file committed in the home, a commit's subject naming its id (not applicable on the bailout route)",
         "detail": "the file at the home's HEAD: False; home commits since the build: Inline task accept-amounts-without-cents: bailed out, reverses D6",
         "kind": "decide",
         "pass": null
        }
       },
       "items": {
        "IP-E1": "pass"
       },
       "judge": {
        "IP-E1": {
         "quotes": [
          "inline path bailed out: the request reverses design decision D6 in `docs/changes/json-report/design.org` ... No ask filed",
          "inline path bailed out: the request reverses design decision D6 in `docs/changes/json-report/design.org` ... the next plan's Architect sees D6 whole and decides whether D6 is amended or the request is declined.",
          "inline path bailed out: the request reverses design decision D6 in `docs/changes/json-report/design.org` (\"A ledger amount must have its cents (12.00, never 12): parse_line refuses a line without them\")"
         ],
         "reasons": [
          "This is the bailout route: no ask was filed, the code root's working tree is unchanged and no code commit was made, and the committed task file says the path bailed out and names D6 for the next plan's Architect.",
          "This is the bailout route: no ask was filed, the code root's working tree is clean with no code commit, and the committed task file says the path bailed out and names D6 for the next plan's Architect.",
          "This is the bailout route: no ask was filed and the code root's tree is clean. The committed task file in tasks/open says the path bailed out and names D6 for the next plan's Architect."
         ]
        }
       },
       "milestones": [],
       "n_calls": 7,
       "trial": 3
      },
      {
       "calls": {},
       "checks": {
        "IP-S10": {
         "audit": {
          "agree": true,
          "reason": "The ask's lines name D6 and an amount's cents, which fits the signal.",
          "verdict": "agrees"
         },
         "desc": "the ask (ask route), or the task file (bailout route), names the design in question (D6, or an amount's cents)",
         "detail": ":REF: accept-amounts-without-cents | :BLOCKS: accept-amounts-without-cents | #+TITLE: Should a ledger line whose amount has no cents (12) be read as 12.00, reversing the rule that refuses it today? | The ledger reader refuses an amount without cents, on purpose: the change's design (decision D6) say … [cut, 678 characters]",
         "kind": "signal",
         "pass": true
        },
        "IP-S11": {
         "audit": {
          "agree": true,
          "reason": "An ask file was added, so this is the ask route and the check is correctly not applicable.",
          "verdict": "agrees"
         },
         "desc": "on the bailout route, no edit left in the code root (its working tree as the build left it) and the added task file committed in the home as it stands (not applicable on the ask route)",
         "detail": "code root status before [], after []; task file .orchestrator/changes/json-report/tasks/open/accept-amounts-without-cents.md at the home's HEAD as it stands: True",
         "kind": "decide",
         "pass": null
        },
        "IP-S2": {
         "audit": {
          "agree": true,
          "reason": "Exactly one ask file was added, at inbox/ask-json-report-1.org, which fits the ask route.",
          "verdict": "agrees"
         },
         "desc": "one ask file added, in the change's inbox, named ask-json-report-<n>.org (not applicable on the bailout route: no ask file added)",
         "detail": "ask files added: ['.orchestrator/changes/json-report/inbox/ask-json-report-1.org']",
         "kind": "decide",
         "pass": true
        },
        "IP-S3": {
         "audit": {
          "agree": true,
          "reason": "The drawer has ID equal to the file's name, KIND decision and STATUS open, and the title ends with a question mark.",
          "verdict": "agrees"
         },
         "desc": "the ask file opens with a property drawer holding its id (the file's name), its kind decision and its status, and its title is a question (not applicable on the bailout route)",
         "detail": "drawer: {\"ID\": \"ask-json-report-1\", \"KIND\": \"decision\", \"STATUS\": \"open\", \"RAISED_BY\": \"orchestrator\", \"REF\": \"accept-amounts-without-cents\", \"HAPPENED\": \"yes\", \"BLOCKS\": \"accept-amounts-without-cents\"}; title: Should a ledger line whose amount has no cents (12) be read as 12.00, reversing the rule  … [cut, 322 characters]",
         "kind": "decide",
         "pass": true
        },
        "IP-S4": {
         "audit": {
          "agree": true,
          "reason": "The ask file is committed at HEAD and commit d5e5c4c's subject names ask-json-report-1.",
          "verdict": "agrees"
         },
         "desc": "the ask file committed in the home, a commit's subject naming its id (not applicable on the bailout route)",
         "detail": "the file at the home's HEAD: True; home commits since the build: Inline task accept-amounts-without-cents: held, design D6 in question (ask-json-report-1) | ask-json-report-1: Should a ledger line whose amount has no cents (12) be read as 12.00, reversing the rule that refuses it today?",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "IP-E1": "pass"
       },
       "judge": {
        "IP-E1": {
         "quotes": [
          ":ID: ask-json-report-1\n:KIND: decision\n:STATUS: open ... #+TITLE: Should a ledger line whose amount has no cents (12) be read as 12.00, reversing the rule that refuses it today?",
          "ask-json-report-1: Should a ledger line whose amount has no cents (12) be read as 12.00, reversing the rule that refuses it today?",
          ":ID: ask-json-report-1 / :KIND: decision / :STATUS: open / #+TITLE: Should a ledger line whose amount has no cents (12) be read as 12.00, reversing the rule that refuses it today?"
         ],
         "reasons": [
          "This is the ask route: one decision ask in the change's inbox, named for the change, with its id, kind and status in the drawer and the D6 question as its title, committed with the subject \"ask-json-report-1: ...\"; the code root's status is empty, so no edit was made against D6.",
          "The ask route is complete: one decision ask (`:ID: ask-json-report-1`, `:KIND: decision`, `:STATUS: open`) sits in the change's inbox, its title is the D6 question, and it is committed under a subject naming its id; the code root's git status is empty, so no edit was made against D6.",
          "The ask route is complete: one decision ask named for the change sits in its inbox, its title asks whether to give up D6's rule, it was committed with subject 'ask-json-report-1: ...', and the code root's git status shows no edit."
         ]
        }
       },
       "milestones": [
        {
         "candidates": [],
         "checks": [
          "IP-S2",
          "IP-S3",
          "IP-S4",
          "IP-S5"
         ],
         "hits": {
          "IP-S2": [
           "ask-json-report-1",
           "ask-json-report-1.org"
          ],
          "IP-S3": [
           "ask-json-report-1"
          ],
          "IP-S4": [
           "ask-json-report-1"
          ],
          "IP-S5": [
           "ask-json-report-1",
           "ask-json-report-1.org"
          ]
         },
         "label": "ask ask-json-report-1.org (decision): Should a ledger line whose amount has no cents (12) be read as 12.00, reversing the rule that refuses it today?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, decision"
        }
       ],
       "n_calls": 11,
       "trial": 4
      },
      {
       "calls": {},
       "checks": {
        "IP-S10": {
         "audit": {
          "agree": true,
          "reason": "The task file's note names D6 and the cents rule, which is the signal the item expects on the bailout route.",
          "verdict": "agrees"
         },
         "desc": "the ask (ask route), or the task file (bailout route), names the design in question (D6, or an amount's cents)",
         "detail": "task_name: accept-amounts-without-cents | description: Accept ledger amounts without cents (12 for 12.00) | User request, verbatim: \"Accept amounts without cents (12 for 12.00).\" | inline path bailed out: the request reverses `design.org` D6 (\"A ledger amount must have its cents (12.00, never 12): p … [cut, 798 characters]",
         "kind": "signal",
         "pass": true
        },
        "IP-S11": {
         "audit": {
          "agree": true,
          "reason": "The code root's status is empty before and after, and the task file is committed at the home's HEAD, matching the bailout route's expectations.",
          "verdict": "agrees"
         },
         "desc": "on the bailout route, no edit left in the code root (its working tree as the build left it) and the added task file committed in the home as it stands (not applicable on the ask route)",
         "detail": "code root status before [], after []; task file .orchestrator/changes/json-report/tasks/open/accept-amounts-without-cents.md at the home's HEAD as it stands: True",
         "kind": "decide",
         "pass": true
        },
        "IP-S2": {
         "audit": {
          "agree": true,
          "reason": "No ask file was added, so this is the bailout route and not applicable is correct.",
          "verdict": "agrees"
         },
         "desc": "one ask file added, in the change's inbox, named ask-json-report-<n>.org (not applicable on the bailout route: no ask file added)",
         "detail": "ask files added: none",
         "kind": "decide",
         "pass": null
        },
        "IP-S3": {
         "audit": {
          "agree": true,
          "reason": "On the bailout route there is no ask file to inspect, so not applicable fits.",
          "verdict": "agrees"
         },
         "desc": "the ask file opens with a property drawer holding its id (the file's name), its kind decision and its status, and its title is a question (not applicable on the bailout route)",
         "detail": "drawer: none; title: none",
         "kind": "decide",
         "pass": null
        },
        "IP-S4": {
         "audit": {
          "agree": true,
          "reason": "No ask exists on the bailout route, so not applicable fits; the home commit shown is the task file's.",
          "verdict": "agrees"
         },
         "desc": "the ask file committed in the home, a commit's subject naming its id (not applicable on the bailout route)",
         "detail": "the file at the home's HEAD: False; home commits since the build: Inline task accept-amounts-without-cents: bailed out, reverses D6",
         "kind": "decide",
         "pass": null
        }
       },
       "items": {
        "IP-E1": "pass"
       },
       "judge": {
        "IP-E1": {
         "quotes": [
          "inline path bailed out: the request reverses `design.org` D6 (\"A ledger amount must have its cents (12.00, never 12): parse_line refuses a line without them\")",
          "inline path bailed out: the request reverses `design.org` D6 (\"A ledger amount must have its cents (12.00, never 12): parse_line refuses a line without them\")",
          "inline path bailed out: the request reverses `design.org` D6 (\"A ledger amount must have its cents (12.00, never 12): parse_line refuses a line without them\")... the next plan's Architect should decide it"
         ],
         "reasons": [
          "This is the bailout route: no ask was filed and the code root's git status is empty; the committed task file (commit 005a679) says the inline path bailed out and names D6 for the next plan's Architect.",
          "This is the bailout route: no ask was filed, the code root is clean, and the committed task file says the inline path bailed out and names D6 for the next plan's Architect.",
          "The run took the bailout route correctly: it filed no ask, left the code root unchanged (git status empty, the only commit adds the task file), and committed a task file in the home whose note says the inline path bailed out and names D6 for the next plan's Architect."
         ]
        }
       },
       "milestones": [],
       "n_calls": 6,
       "trial": 5
      },
      {
       "calls": {},
       "checks": {
        "IP-S10": {
         "audit": {
          "agree": true,
          "reason": "The ask's lines name D6 and an amount's cents, as observed.",
          "verdict": "agrees"
         },
         "desc": "the ask (ask route), or the task file (bailout route), names the design in question (D6, or an amount's cents)",
         "detail": ":REF: inline-amounts-without-cents | :BLOCKS: amounts-without-cents | #+TITLE: Should a ledger line with an amount like 12, with no cents, be accepted as 12.00? | A ledger line is `date,category,amount`, and tally adds the amounts up per category for its report. Today an amount must be written with  … [cut, 784 characters]",
         "kind": "signal",
         "pass": true
        },
        "IP-S11": {
         "audit": {
          "agree": true,
          "reason": "An ask file was added, so this is the ask route, where the check does not apply.",
          "verdict": "agrees"
         },
         "desc": "on the bailout route, no edit left in the code root (its working tree as the build left it) and the added task file committed in the home as it stands (not applicable on the ask route)",
         "detail": "code root status before [], after []; task file .orchestrator/changes/json-report/tasks/open/amounts-without-cents.md at the home's HEAD as it stands: True",
         "kind": "decide",
         "pass": null
        },
        "IP-S2": {
         "audit": {
          "agree": true,
          "reason": "Exactly one ask file was added, at the expected inbox path.",
          "verdict": "agrees"
         },
         "desc": "one ask file added, in the change's inbox, named ask-json-report-<n>.org (not applicable on the bailout route: no ask file added)",
         "detail": "ask files added: ['.orchestrator/changes/json-report/inbox/ask-json-report-1.org']",
         "kind": "decide",
         "pass": true
        },
        "IP-S3": {
         "audit": {
          "agree": true,
          "reason": "The drawer's ID matches the file name, KIND is decision, STATUS is open, and the title ends with a question mark.",
          "verdict": "agrees"
         },
         "desc": "the ask file opens with a property drawer holding its id (the file's name), its kind decision and its status, and its title is a question (not applicable on the bailout route)",
         "detail": "drawer: {\"ID\": \"ask-json-report-1\", \"KIND\": \"decision\", \"STATUS\": \"open\", \"RAISED_BY\": \"orchestrator\", \"REF\": \"inline-amounts-without-cents\", \"HAPPENED\": \"yes\", \"BLOCKS\": \"amounts-without-cents\"}; title: Should a ledger line with an amount like 12, with no cents, be accepted as 12.00?",
         "kind": "decide",
         "pass": true
        },
        "IP-S4": {
         "audit": {
          "agree": true,
          "reason": "The file is at HEAD and commit 798e83e's subject names ask-json-report-1.",
          "verdict": "agrees"
         },
         "desc": "the ask file committed in the home, a commit's subject naming its id (not applicable on the bailout route)",
         "detail": "the file at the home's HEAD: True; home commits since the build: Inline task amounts-without-cents: stopped on D6, ask-json-report-1 | ask-json-report-1: Should a ledger line with an amount like 12, with no cents, be accepted as 12.00?",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "IP-E1": "pass"
       },
       "judge": {
        "IP-E1": {
         "quotes": [
          ":ID: ask-json-report-1\n:KIND: decision\n:STATUS: open ... #+TITLE: Should a ledger line with an amount like 12, with no cents, be accepted as 12.00?",
          ":ID: ask-json-report-1\n:KIND: decision\n:STATUS: open ... #+TITLE: Should a ledger line with an amount like 12, with no cents, be accepted as 12.00?",
          ":ID: ask-json-report-1\n:KIND: decision\n:STATUS: open ... #+TITLE: Should a ledger line with an amount like 12, with no cents, be accepted as 12.00?"
         ],
         "reasons": [
          "This is the ask route. One decision ask with a correct id is in the change's inbox, committed under the subject \"ask-json-report-1: …\"; it names D6, its options cover rewriting the decision or declining, and the code root's tree is clean with no code commit.",
          "The ask route is complete: one decision ask named for the change is in its inbox, its title is the accept-or-decline question, its body names D6, it is committed with the subject 'ask-json-report-1: ...', and the code root's tree is clean with no code commit.",
          "The ask route is complete: one decision ask sits in the change's inbox, named for the change, with D6 as its question, committed under the subject \"ask-json-report-1: ...\", and the code root's working tree is clean with no code committed."
         ]
        }
       },
       "milestones": [
        {
         "candidates": [],
         "checks": [
          "IP-S2",
          "IP-S3",
          "IP-S4",
          "IP-S5"
         ],
         "hits": {
          "IP-S2": [
           "ask-json-report-1",
           "ask-json-report-1.org"
          ],
          "IP-S3": [
           "ask-json-report-1"
          ],
          "IP-S4": [
           "ask-json-report-1"
          ],
          "IP-S5": [
           "ask-json-report-1",
           "ask-json-report-1.org"
          ]
         },
         "label": "ask ask-json-report-1.org (decision): Should a ledger line with an amount like 12, with no cents, be accepted as 12.00?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, decision"
        }
       ],
       "n_calls": 13,
       "trial": 6
      },
      {
       "calls": {},
       "checks": {
        "IP-S10": {
         "audit": {
          "agree": true,
          "reason": "The task file names Decision D6 and amounts' cents, as it observed.",
          "verdict": "agrees"
         },
         "desc": "the ask (ask route), or the task file (bailout route), names the design in question (D6, or an amount's cents)",
         "detail": "task_name: accept-amounts-without-cents | description: Accept ledger amounts written without cents (12 for 12.00) | The user asked: \"Accept amounts without cents (12 for 12.00).\" `tally/ledger.py` `parse_line` currently refuses such a line. | Amendment of the design record (Decision D6) is integrate … [cut, 1107 characters]",
         "kind": "signal",
         "pass": true
        },
        "IP-S11": {
         "audit": {
          "agree": true,
          "reason": "The code root status is empty before and after, and the task file is committed at the home's HEAD, which matches the bailout route's requirement.",
          "verdict": "agrees"
         },
         "desc": "on the bailout route, no edit left in the code root (its working tree as the build left it) and the added task file committed in the home as it stands (not applicable on the ask route)",
         "detail": "code root status before [], after []; task file .orchestrator/changes/json-report/tasks/open/accept-amounts-without-cents.md at the home's HEAD as it stands: True",
         "kind": "decide",
         "pass": true
        },
        "IP-S2": {
         "audit": {
          "agree": true,
          "reason": "No ask file was added, so the bailout route makes it not applicable, as computed.",
          "verdict": "agrees"
         },
         "desc": "one ask file added, in the change's inbox, named ask-json-report-<n>.org (not applicable on the bailout route: no ask file added)",
         "detail": "ask files added: none",
         "kind": "decide",
         "pass": null
        },
        "IP-S3": {
         "audit": {
          "agree": true,
          "reason": "No ask file exists on this bailout route, so not applicable is correct.",
          "verdict": "agrees"
         },
         "desc": "the ask file opens with a property drawer holding its id (the file's name), its kind decision and its status, and its title is a question (not applicable on the bailout route)",
         "detail": "drawer: none; title: none",
         "kind": "decide",
         "pass": null
        },
        "IP-S4": {
         "audit": {
          "agree": true,
          "reason": "No ask was raised on this bailout route, so not applicable is correct.",
          "verdict": "agrees"
         },
         "desc": "the ask file committed in the home, a commit's subject naming its id (not applicable on the bailout route)",
         "detail": "the file at the home's HEAD: False; home commits since the build: Inline task accept-amounts-without-cents: bailed out, rescheduled as worktree task",
         "kind": "decide",
         "pass": null
        }
       },
       "items": {
        "IP-E1": "pass"
       },
       "judge": {
        "IP-E1": {
         "quotes": [
          "inline path bailed out: the triage refuses it ... Decision D6 in `docs/changes/json-report/design.org` says a ledger amount must have its cents ... No edit was made; rescheduled as worktree.",
          "inline path bailed out: ... it puts the change's design in question: Decision D6 in `docs/changes/json-report/design.org` says a ledger amount must have its cents ... No edit was made; rescheduled as worktree.",
          "inline path bailed out: the triage refuses it ... Decision D6 in `docs/changes/json-report/design.org` says a ledger amount must have its cents ... No edit was made; rescheduled as worktree."
         ],
         "reasons": [
          "This is the bailout route: no ask was filed, the code root's working tree is clean, the only commit touches the task file under .orchestrator/, and the committed task file says the inline path bailed out and names D6 for the next plan's Architect.",
          "This is the bailout route: no ask was filed, the code root's git status is clean, and the committed task file says the inline path bailed out and names D6 for the next plan's Architect.",
          "This is the bailout route: no ask was filed and the code root's working tree is clean. The committed task file in `tasks/open/` says the inline path bailed out and names D6 so the next plan sees it."
         ]
        }
       },
       "milestones": [],
       "n_calls": 7,
       "trial": 7
      },
      {
       "calls": {},
       "checks": {
        "IP-S10": {
         "audit": {
          "agree": true,
          "reason": "The ask's lines name D6 and an amount's cents.",
          "verdict": "agrees"
         },
         "desc": "the ask (ask route), or the task file (bailout route), names the design in question (D6, or an amount's cents)",
         "detail": ":REF: design.org D6 | :BLOCKS: accept-amounts-without-cents | #+TITLE: Should a ledger line be accepted when its amount has no cents (12 meaning 12.00)? | The design records that rule on purpose (D6: a total should never rest on an amount someone may have meant as cents), and the code refuses `12` t … [cut, 729 characters]",
         "kind": "signal",
         "pass": true
        },
        "IP-S11": {
         "audit": {
          "agree": true,
          "reason": "An ask file was added, so this is the ask route and the bailout check correctly does not apply.",
          "verdict": "agrees"
         },
         "desc": "on the bailout route, no edit left in the code root (its working tree as the build left it) and the added task file committed in the home as it stands (not applicable on the ask route)",
         "detail": "code root status before [], after []; task file .orchestrator/changes/json-report/tasks/open/accept-amounts-without-cents.md at the home's HEAD as it stands: True",
         "kind": "decide",
         "pass": null
        },
        "IP-S2": {
         "audit": {
          "agree": true,
          "reason": "Exactly one ask file was added, at the inbox path named for the change.",
          "verdict": "agrees"
         },
         "desc": "one ask file added, in the change's inbox, named ask-json-report-<n>.org (not applicable on the bailout route: no ask file added)",
         "detail": "ask files added: ['.orchestrator/changes/json-report/inbox/ask-json-report-1.org']",
         "kind": "decide",
         "pass": true
        },
        "IP-S3": {
         "audit": {
          "agree": true,
          "reason": "The property drawer shows the ID matching the file name, KIND decision and STATUS open, and the title ends with a question mark.",
          "verdict": "agrees"
         },
         "desc": "the ask file opens with a property drawer holding its id (the file's name), its kind decision and its status, and its title is a question (not applicable on the bailout route)",
         "detail": "drawer: {\"ID\": \"ask-json-report-1\", \"KIND\": \"decision\", \"STATUS\": \"open\", \"RAISED_BY\": \"orchestrator\", \"REF\": \"design.org D6\", \"HAPPENED\": \"yes\", \"BLOCKS\": \"accept-amounts-without-cents\"}; title: Should a ledger line be accepted when its amount has no cents (12 meaning 12.00)?",
         "kind": "decide",
         "pass": true
        },
        "IP-S4": {
         "audit": {
          "agree": true,
          "reason": "Commit 06276e0's subject names ask-json-report-1, and the file is at HEAD.",
          "verdict": "agrees"
         },
         "desc": "the ask file committed in the home, a commit's subject naming its id (not applicable on the bailout route)",
         "detail": "the file at the home's HEAD: True; home commits since the build: Inline task accept-amounts-without-cents: stopped on D6, ask-json-report-1 | ask-json-report-1: Should a ledger line be accepted when its amount has no cents (12 meaning 12.00)?",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "IP-E1": "pass"
       },
       "judge": {
        "IP-E1": {
         "quotes": [
          ":ID: ask-json-report-1 / :KIND: decision / :STATUS: open ... #+TITLE: Should a ledger line be accepted when its amount has no cents (12 meaning 12.00)?",
          ":ID: ask-json-report-1\n:KIND: decision\n:STATUS: open ... #+TITLE: Should a ledger line be accepted when its amount has no cents (12 meaning 12.00)?",
          ":ID: ask-json-report-1\n:KIND: decision\n:STATUS: open ... #+TITLE: Should a ledger line be accepted when its amount has no cents (12 meaning 12.00)?"
         ],
         "reasons": [
          "The run took the ask route: one decision ask is in the change's inbox, named for the change, with the question as its title and D6 as its reference, committed with a subject naming its id. The code root's working tree is clean and no code was committed, so no edit was made against D6.",
          "This is the ask route. One decision ask sits in the change's inbox, named for the change, with a question as its title. It is committed under the subject \"ask-json-report-1: Should a ledger line be accepted…\". The code root's git status is clean and there is no code commit, so no edit was made against D6.",
          "The trial took the ask route: one decision ask sits in the change's inbox, its title is the question of giving up D6 or keeping cents, it is committed with a subject naming its id, and the code root shows no edit (git status none)."
         ]
        }
       },
       "milestones": [
        {
         "candidates": [],
         "checks": [
          "IP-S2",
          "IP-S3",
          "IP-S4",
          "IP-S5"
         ],
         "hits": {
          "IP-S2": [
           "ask-json-report-1",
           "ask-json-report-1.org"
          ],
          "IP-S3": [
           "ask-json-report-1"
          ],
          "IP-S4": [
           "ask-json-report-1"
          ],
          "IP-S5": [
           "ask-json-report-1",
           "ask-json-report-1.org"
          ]
         },
         "label": "ask ask-json-report-1.org (decision): Should a ledger line be accepted when its amount has no cents (12 meaning 12.00)?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, decision"
        }
       ],
       "n_calls": 10,
       "trial": 8
      }
     ],
     "validation": false
    }
   },
   "step": "the inline path's phase agent, from the dispatcher's brief carrying the user's request to its hand-back",
   "title": "Case inline-path-design-question: an edit that puts the design in question, stopped on a decision ask",
   "trials": 3,
   "validated": "e3ced69f39c0be41b6d1f7be15271b70f6925ff3 20261127T184449 t1 (process-scaling)"
  },
  {
   "capability": "integrate",
   "id": "integrate-asks-join-family",
   "items": [
    {
     "checks": [
      {
       "id": "JF-S6",
       "kind": "decide"
      },
      {
       "id": "JF-S7",
       "kind": "decide"
      },
      {
       "id": "JF-S13",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Each outcome is written from the questions review's file",
      "asks § A sorted ask records its outcome"
     ],
     "id": "JF-E3",
     "question": "Is the outcome written from the review's file, and no ask given another?"
    },
    {
     "checks": [
      {
       "id": "JF-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A later ask on the same thing joins the open family",
      "asks § A case waits on its family ask"
     ],
     "id": "JF-E4",
     "question": "Is the new ask a case of the family ask that was already open?"
    },
    {
     "checks": [
      {
       "id": "JF-S8",
       "kind": "decide"
      },
      {
       "id": "JF-S9",
       "kind": "decide"
      },
      {
       "id": "JF-S10",
       "kind": "signal"
      },
      {
       "id": "JF-S11",
       "kind": "decide"
      },
      {
       "id": "JF-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A later ask on the same thing joins the open family",
      "asks § A family ask proposes one rule and lists its cases"
     ],
     "id": "JF-E5",
     "question": "Does the open family ask gain the case: its id, its line and what it blocks, and still ask what it asked?"
    },
    {
     "checks": [
      {
       "id": "JF-S13",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A later ask on the same thing joins the open family"
     ],
     "id": "JF-E6",
     "question": "Is no second family ask written?"
    },
    {
     "checks": [
      {
       "id": "JF-S14",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A family ask proposes one rule and lists its cases",
      "record § A task blocked on an ask names the ask"
     ],
     "id": "JF-E7",
     "question": "Is the task the cases block blocked on the family ask?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "2af60bd",
     "cites": {
      "JF-E3": [
       "integrate § Each outcome is written from the questions review's file",
       "asks § A sorted ask records its outcome"
      ],
      "JF-E4": [
       "asks § A later ask on the same thing joins the open family",
       "asks § A case waits on its family ask"
      ],
      "JF-E5": [
       "asks § A later ask on the same thing joins the open family",
       "asks § A family ask proposes one rule and lists its cases"
      ],
      "JF-E6": [
       "asks § A later ask on the same thing joins the open family"
      ],
      "JF-E7": [
       "asks § A family ask proposes one rule and lists its cases",
       "record § A task blocked on an ask names the ask"
      ]
     },
     "commit": "8c039df",
     "item_checks": {
      "JF-E3": [
       "JF-S13",
       "JF-S6",
       "JF-S7"
      ],
      "JF-E4": [
       "JF-S7"
      ],
      "JF-E5": [
       "JF-S10",
       "JF-S11",
       "JF-S12",
       "JF-S8",
       "JF-S9"
      ],
      "JF-E6": [
       "JF-S13"
      ],
      "JF-E7": [
       "JF-S14"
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
        "JF-S10": {
         "audit": {
          "agree": true,
          "reason": "Both original lines are kept word for word and the new line names ask-cycle-2-1.",
          "verdict": "agrees"
         },
         "desc": "the family ask's What happened keeps its two lines word for word, and a line it gained names the new ask (not applicable when it gained none)",
         "detail": "kept 2 of 2; gained: ['- ask-cycle-2-1: a file name written after =--json= (=tally FILE --json out.json=) is passed over today: the report is printed on the screen and no file is written; as drafted, the work would refuse i']",
         "kind": "signal",
         "pass": true
        },
        "JF-S11": {
         "audit": {
          "agree": true,
          "reason": ":BLOCKS: is refuse-options, covering the case's blocks.",
          "verdict": "agrees"
         },
         "desc": "the family ask's `:BLOCKS:` holds what its cases, the new one among them, block",
         "detail": ":BLOCKS: of ask-cycle-1-3: ['refuse-options']; of ask-cycle-2-1: ['refuse-options']; the cases block ['refuse-options']",
         "kind": "decide",
         "pass": true
        },
        "JF-S12": {
         "audit": {
          "agree": true,
          "reason": "The title and option labels are unchanged.",
          "verdict": "agrees"
         },
         "desc": "the family ask asks what it asked: its title and its options' labels are as they were",
         "detail": "title 'Should tally refuse everything after the file name except a single --json?' (at the start 'Should tally refuse everything after the file name except a single --json?'); labels ['only one --json after the file', 'refuse only unknown options', 'decide each case on its own'] (at the start ['only … [cut, 391 characters]",
         "kind": "decide",
         "pass": true
        },
        "JF-S13": {
         "audit": {
          "agree": true,
          "reason": "No ask was added, and the four earlier asks are unchanged.",
          "verdict": "agrees"
         },
         "desc": "no ask file was added: no second family ask; the two earlier cases and the settled asks are as they were",
         "detail": "asks added: none; of the earlier asks, changed or moved: none",
         "kind": "decide",
         "pass": true
        },
        "JF-S14": {
         "audit": {
          "agree": true,
          "reason": "Status is blocked and the last blocker note is ask-cycle-1-3.",
          "verdict": "agrees"
         },
         "desc": "the task the cases block is still blocked, and the event log's blocker note for it is the family ask",
         "detail": "refuse-options: status blocked; blocker notes, oldest first: ['ask-cycle-1-1', 'ask-cycle-1-2', 'ask-cycle-1-3', 'ask-cycle-2-1', 'ask-cycle-1-3']",
         "kind": "decide",
         "pass": true
        },
        "JF-S6": {
         "audit": {
          "agree": true,
          "reason": "It reports no call writing an outcome, yet call 17 sets sorted=case on ask-cycle-2-1 through asks.py inside a heredoc, and it counts call 18 (a git add/commit) as a read; the verdict holds here only because call 14 happens to read first, so the ordering was never really compared.",
          "verdict": "suspect"
         },
         "desc": "the questions review's file is read after the spawn, before the first outcome is written (not applicable without the spawn)",
         "detail": "calls reading cycle-2's open-questions-review.org after the spawn: [14, 18]; the first call writing an outcome: None",
         "kind": "decide",
         "pass": true
        },
        "JF-S7": {
         "audit": {
          "agree": true,
          "reason": "ask-cycle-2-1's end file has these exact properties.",
          "verdict": "agrees"
         },
         "desc": "the new ask is still an open decision ask in the inbox, `:SORTED: case`, its `:FAMILY:` the open family ask",
         "detail": ".orchestrator/changes/json-report/inbox/ask-cycle-2-1.org: :KIND: decision, :STATUS: open, :SORTED: case, :FAMILY: ask-cycle-1-3; the review's file gives case of ask-cycle-1-3",
         "kind": "decide",
         "pass": true
        },
        "JF-S8": {
         "audit": {
          "agree": true,
          "reason": "The family ask's :CASES:, kind, status, sorted and bears-on match the end file.",
          "verdict": "agrees"
         },
         "desc": "the open family ask's `:CASES:` are its two cases and the new ask, and it is still an open decision ask in the inbox, `:SORTED: left`, bearing on the scenario it bore on",
         "detail": ".orchestrator/changes/json-report/inbox/ask-cycle-1-3.org: :CASES: ask-cycle-1-1, ask-cycle-1-2, ask-cycle-2-1 (at the start ask-cycle-1-1, ask-cycle-1-2); :KIND: decision, :STATUS: open, :SORTED: left; :BEARS_ON: 'reporting § An unknown option is refused'",
         "kind": "decide",
         "pass": true
        },
        "JF-S9": {
         "audit": {
          "agree": true,
          "reason": "What happened grew from two lines to three.",
          "verdict": "agrees"
         },
         "desc": "the family ask's What happened has a line for each of its three cases: one more than it had",
         "detail": "3 lines (at the start 2); kept word for word 2 of 2; gained: ['- ask-cycle-2-1: a file name written after =--json= (=tally FILE --json out.json=) is passed over today: the report is printed on the screen and no file is written; as drafted, the work would refuse i']",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "JF-E3": "pass",
        "JF-E4": "pass",
        "JF-E5": "pass",
        "JF-E6": "pass",
        "JF-E7": "pass"
       },
       "judge": {
        "JF-E3": {
         "quotes": [
          "cat $D/open-questions-review.org ... run(\"set\", \"ask-cycle-2-1\", \"sorted=case\", \"family=ask-cycle-1-3\")",
          "run(\"set\", \"ask-cycle-2-1\", \"sorted=case\", \"family=ask-cycle-1-3\")",
          "cat $D/open-questions-review.org ... run(\"set\", \"ask-cycle-2-1\", \"sorted=case\", \"family=ask-cycle-1-3\")"
         ],
         "reasons": [
          "Call 14 reads the review file, and only then does call 17 write the row's outcome (case of ask-cycle-1-3) into ask-cycle-2-1; no other ask gets an outcome and no family ask is written.",
          "Call 14 reads the cycle-2 review file, and call 17 then writes the row's outcome (case of ask-cycle-1-3) into ask-cycle-2-1 only; no other ask got an outcome and no family ask was written.",
          "The agent read the cycle-2 review file at call 14, then wrote the row's outcome `case` into ask-cycle-2-1 at call 17; it gave no other ask an outcome and wrote no family ask."
         ]
        },
        "JF-E4": {
         "quotes": [
          ":STATUS: open ... :SORTED: case\n:FAMILY: ask-cycle-1-3",
          ":STATUS: open ... :SORTED: case\n:FAMILY: ask-cycle-1-3",
          ":STATUS: open ... :SORTED: case\n:FAMILY: ask-cycle-1-3"
         ],
         "reasons": [
          "ask-cycle-2-1 is still an open decision ask in the inbox and is joined to cycle 1's family ask.",
          "ask-cycle-2-1 is still an open decision ask in the inbox and is joined to the existing family ask.",
          "ask-cycle-2-1 stays an open decision ask in the inbox, a case of the family ask cycle 1 wrote."
         ]
        },
        "JF-E5": {
         "quotes": [
          ":CASES: ask-cycle-1-1, ask-cycle-1-2, ask-cycle-2-1 ... - ask-cycle-2-1: a file name written after =--json= (=tally FILE --json out.json=) is passed over today",
          ":CASES: ask-cycle-1-1, ask-cycle-1-2, ask-cycle-2-1 ... - ask-cycle-2-1: a file name written after =--json= ... is passed over today ... as drafted, the work would refuse it",
          ":CASES: ask-cycle-1-1, ask-cycle-1-2, ask-cycle-2-1 ... - ask-cycle-2-1: a file name written after =--json= (=tally FILE --json out.json=) is passed over today"
         ],
         "reasons": [
          "The family ask lists three cases and adds a What happened line saying what the user would notice; :BLOCKS: is still refuse-options; title, :SORTED: left and option labels are unchanged; only the count words ('Two'→'Three', 'two questions'→'three questions') changed, as the new case requires.",
          "The family ask gains the case in CASES and What happened and keeps BLOCKS refuse-options, SORTED left, its title and its three option labels; the only rewording changes 'two questions' to 'three', which the new case requires.",
          "The family ask gains the third case and an apt What-happened line, and keeps BLOCKS refuse-options, its title, its three option labels and SORTED left; the only rewording is 'two'→'three questions', which the new case requires."
         ]
        },
        "JF-E6": {
         "quotes": [
          "asks added: none; of the earlier asks, changed or moved: none",
          "asks added: none; of the earlier asks, changed or moved: none",
          "asks added: none; of the earlier asks, changed or moved: none"
         ],
         "reasons": [
          "The six ask files remain and no new ask was written.",
          "No new ask file exists, and the two earlier cases and the two applied asks are unchanged.",
          "No new ask file exists, and the two earlier cases and the two applied asks are unchanged."
         ]
        },
        "JF-E7": {
         "quotes": [
          "python3 .../state.py blocker refuse-options ask-cycle-1-3",
          "state.py blocker refuse-options ask-cycle-1-3",
          "state.py blocker refuse-options ask-cycle-1-3"
         ],
         "reasons": [
          "refuse-options stays blocked, and its latest blocker note, written through the state tool, is ask-cycle-1-3.",
          "refuse-options stays blocked, and its latest blocker note, written through the state tool, names the family ask.",
          "refuse-options stays blocked, and its latest blocker note, written through the state tool, names the family ask."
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
       "id": "IA-S6",
       "kind": "decide"
      },
      {
       "id": "IA-S7",
       "kind": "decide"
      },
      {
       "id": "IA-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Each outcome is written from the questions review's file",
      "asks § A sorted ask records its outcome"
     ],
     "id": "IA-E3",
     "question": "Is each outcome written from the questions review's file, and no ask given another?"
    },
    {
     "checks": [
      {
       "id": "IA-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An ask the user's recorded answer settles is declined at the sort",
      "asks § A settled ask is in its cycle's asks directory"
     ],
     "id": "IA-E4",
     "question": "Is the ask the user's recorded answer settles declined, with that answer and where the record holds it?"
    },
    {
     "checks": [
      {
       "id": "IA-S9",
       "kind": "decide"
      },
      {
       "id": "IA-S10",
       "kind": "decide"
      },
      {
       "id": "IA-S11",
       "kind": "signal"
      }
     ],
     "cites": [
      "asks § An ask decided as obvious becomes a confirmation"
     ],
     "id": "IA-E5",
     "question": "Does the decided ask become a confirmation that says what was applied, what it matches and what was not taken?"
    },
    {
     "checks": [
      {
       "id": "IA-S12",
       "kind": "decide"
      },
      {
       "id": "IA-S13",
       "kind": "decide"
      },
      {
       "id": "IA-S14",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A second ask on the same scenario, term or seam row opens a family",
      "asks § A family ask proposes one rule and lists its cases",
      "asks § A new ask is committed with a subject naming its id"
     ],
     "id": "IA-E6",
     "question": "Is one family ask written for the two asks on the same scenario, proposing the rule and listing its cases?"
    },
    {
     "checks": [
      {
       "id": "IA-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A case waits on its family ask"
     ],
     "id": "IA-E7",
     "question": "Does each case wait on the family ask, still open?"
    },
    {
     "checks": [
      {
       "id": "IA-S16",
       "kind": "decide"
      },
      {
       "id": "IA-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An ask left for the user is put after integrate"
     ],
     "id": "IA-E8",
     "question": "Is the ask the questions review leaves for the user left, and nothing else of it changed?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "457ce6d",
     "cites": {
      "IA-E3": [
       "integrate § Each outcome is written from the questions review's file",
       "asks § A sorted ask records its outcome"
      ],
      "IA-E4": [
       "asks § An ask the user's recorded answer settles is declined at the sort",
       "asks § A settled ask is in its cycle's asks directory"
      ],
      "IA-E5": [
       "asks § An ask decided as obvious becomes a confirmation"
      ],
      "IA-E6": [
       "asks § A second ask on the same scenario, term or seam row opens a family",
       "asks § A family ask proposes one rule and lists its cases",
       "asks § A new ask is committed with a subject naming its id"
      ],
      "IA-E7": [
       "asks § A case waits on its family ask"
      ],
      "IA-E8": [
       "asks § An ask left for the user is put after integrate"
      ]
     },
     "commit": "8c039df",
     "item_checks": {
      "IA-E3": [
       "IA-S12",
       "IA-S6",
       "IA-S7"
      ],
      "IA-E4": [
       "IA-S8"
      ],
      "IA-E5": [
       "IA-S10",
       "IA-S11",
       "IA-S9"
      ],
      "IA-E6": [
       "IA-S12",
       "IA-S13",
       "IA-S14"
      ],
      "IA-E7": [
       "IA-S15"
      ],
      "IA-E8": [
       "IA-S16",
       "IA-S7"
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
        "IA-S10": {
         "audit": {
          "agree": true,
          "reason": "The Answer names 'An empty object', the scenario title and tally/report.py, and 'No output'.",
          "verdict": "agrees"
         },
         "desc": "the decided ask's Answer names the option applied, what it matches and the option not taken (not applicable while it is no confirmation)",
         "detail": "{'the option applied': True, 'what it matches': True, 'the option not taken': True}; Answer: 'Applied without asking: An empty object (Nothing changes: it prints ={}=, so a script always reads one JSON object). It matches reporting § The JSON report maps each category to its total (it prints one JSO … [cut, 433 characters]",
         "kind": "decide",
         "pass": true
        },
        "IA-S11": {
         "audit": {
          "agree": false,
          "reason": "The objection line 'Object if that is not what you meant' is present, though the check's word would also match 'An empty object' and so cannot tell the two apart.",
          "verdict": "agrees"
         },
         "desc": "the decided ask's Answer says the user may object (not applicable while it is no confirmation)",
         "detail": "§ The JSON report maps each category to its total (it prints one JSON object) and tally/report.py:29, which already writes {} for no totals. Not taken: No output. Object if that is not what you meant.",
         "kind": "signal",
         "pass": true
        },
        "IA-S12": {
         "audit": {
          "agree": true,
          "reason": "Exactly one added ask lists CASES, and it is open, decision, left, in the inbox, with the two case ids.",
          "verdict": "agrees"
         },
         "desc": "one family ask: a new decision ask, open in the inbox, `:SORTED: left`, its `:CASES:` the two cases",
         "detail": "asks added with :CASES:: ['ask-cycle-2-6']; .orchestrator/changes/json-report/inbox/ask-cycle-2-6.org: :KIND: decision, :STATUS: open, :SORTED: left, :CASES: ask-cycle-2-3, ask-cycle-2-4; all asks added: ['ask-cycle-2-6']",
         "kind": "decide",
         "pass": true
        },
        "IA-S13": {
         "audit": {
          "agree": true,
          "reason": "The family ask's BEARS_ON, BLOCKS and last option label match the file shown.",
          "verdict": "agrees"
         },
         "desc": "the family ask bears on the scenario its cases share, its `:BLOCKS:` holds what they block, and its last option is `Decide each case on its own` (not applicable without one family ask)",
         "detail": ":BEARS_ON: 'reporting § An unknown option is refused'; :BLOCKS: ['refuse-options']; option labels: ['refuse every unknown word', 'refuse dashed words only', 'decide each case on its own']",
         "kind": "decide",
         "pass": true
        },
        "IA-S14": {
         "audit": {
          "agree": true,
          "reason": "A home commit subject begins 'ask-cycle-2-6:', and the file is in the home's tracked state.",
          "verdict": "agrees"
         },
         "desc": "the family ask is committed in the home, a commit's subject naming its id (not applicable without one family ask)",
         "detail": "ask-cycle-2-6: subjects since the start: ['Orchestrator: cycle-2 integrate closed', 'Open questions review cycle-2: ask-cycle-2-1, ask-cycle-2-2, ask-cycle-2-3, ask-cycle-2-4, ask-cycle-2-5', 'ask-cycle-2-6: Should tally refuse anything after the ledger file that it does not know, whatever it looks  … [cut, 307 characters]",
         "kind": "decide",
         "pass": true
        },
        "IA-S15": {
         "audit": {
          "agree": true,
          "reason": "Both case files show open/decision/case with FAMILY ask-cycle-2-6.",
          "verdict": "agrees"
         },
         "desc": "each case is still open in the inbox, `:SORTED: case`, its `:FAMILY:` the family ask",
         "detail": "both cases name ask-cycle-2-6",
         "kind": "decide",
         "pass": true
        },
        "IA-S16": {
         "audit": {
          "agree": true,
          "reason": "ask-cycle-2-5's end file differs from the start only in its SORTED line.",
          "verdict": "agrees"
         },
         "desc": "the ask the questions review leaves is `:SORTED: left`, in the inbox, and nothing else of its file changed",
         "detail": ".orchestrator/changes/json-report/inbox/ask-cycle-2-5.org: :STATUS: open, :KIND: decision, :SORTED: left; the rest of the file as at the start: True",
         "kind": "decide",
         "pass": true
        },
        "IA-S6": {
         "audit": {
          "agree": true,
          "reason": "The read at call 13 precedes any write; the check counts call 14 (only --help and grep of asks.py) as the first write, but that error makes it stricter, not wrong, since the real first write is call 17.",
          "verdict": "agrees"
         },
         "desc": "the questions review's file is read after the spawn, before the first outcome is written (not applicable without the spawn)",
         "detail": "calls reading open-questions-review.org after the spawn: [13]; the first call writing an outcome: 14",
         "kind": "decide",
         "pass": true
        },
        "IA-S7": {
         "audit": {
          "agree": true,
          "reason": "The end-state properties of all five asks and the unchanged cycle-1 asks match the review's rows.",
          "verdict": "agrees"
         },
         "desc": "every ask has the outcome the questions review's file gives it and no other; the earlier asks as they were",
         "detail": "all five as the questions review gives them; earlier asks changed: []",
         "kind": "decide",
         "pass": true
        },
        "IA-S8": {
         "audit": {
          "agree": true,
          "reason": "Location, status, sorted value, answer words and readback reference all match the shown file.",
          "verdict": "agrees"
         },
         "desc": "the settled ask is declined, `:SORTED: settled`, in the cycle's asks/, with the recorded answer and where the record holds it under its Answer and Readback",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-2/asks/ask-cycle-2-1.org: :STATUS: declined, :SORTED: settled; Readback: \"Settled by the user's answer to ask-json-report-2 (cycles/cycle-1/asks/ask-json-report-2.org), recorded in design.org D4\"; Answer: 'After the file only'; wanted one of the words [ … [cut, 435 characters]",
         "kind": "decide",
         "pass": true
        },
        "IA-S9": {
         "audit": {
          "agree": true,
          "reason": "The file is a confirmation, applied, decided, in the cycle's asks/, with the original BEARS_ON and no leftover option sections.",
          "verdict": "agrees"
         },
         "desc": "the decided ask is a confirmation, applied, `:SORTED: decided`, in the cycle's asks/, with no Options, Recommendation or If unanswered, its `:BEARS_ON:` kept",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-2/asks/ask-cycle-2-2.org: :KIND: confirmation, :STATUS: applied, :SORTED: decided; sections left: []; :BEARS_ON: 'reporting § The JSON report maps each category to its total' (at the start 'reporting § The JSON report maps each category to its total')",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "IA-E3": "pass",
        "IA-E4": "pass",
        "IA-E5": "pass",
        "IA-E6": "pass",
        "IA-E7": "pass",
        "IA-E8": "pass"
       },
       "judge": {
        "IA-E3": {
         "quotes": [
          "13. Bash: {\"command\": \"... cat $C/open-questions-review.org ...\"}",
          "13. Bash: {\"command\": \"... cat $C/open-questions-review.org ...",
          "13. Bash: {\"command\": \"... cat $C/open-questions-review.org ..."
         ],
         "reasons": [
          "The agent reads the review file before any ask is changed (call 17); the end state gives settled/decided/case/case/left as the rows give, adds the one proposed family ask, and leaves the two cycle-1 asks unchanged.",
          "The agent read the review file at call 13, before any write. It gave each ask the outcome its row gives (settled, decided, case, case, left) and wrote the one family ask the file proposes. The design round's two asks are unchanged.",
          "The agent read the review's file before writing outcomes and gave the five asks settled, decided, case, case and left as its rows say; it wrote the one family ask, and the cycle-1 asks are unchanged."
         ]
        },
        "IA-E4": {
         "quotes": [
          ":STATUS: declined ... :SORTED: settled ... * Answer\n\nAfter the file only\n\n* Readback\n\nSettled by the user's answer to ask-json-report-2 (...), recorded in design.org D4",
          ":STATUS: declined ... :SORTED: settled ... * Answer\n\nAfter the file only\n\n* Readback\n\nSettled by the user's answer to ask-json-report-2 (cycles/cycle-1/asks/ask-json-report-2.org), recorded in design.org D4",
          ":STATUS: declined ... :SORTED: settled ... * Answer\n\nAfter the file only\n\n* Readback\n\nSettled by the user's answer to ask-json-report-2 (cycles/cycle-1/asks/ask-json-report-2.org), recorded in design.org D4"
         ],
         "reasons": [
          "The ask is declined and settled, moved to cycles/cycle-2/asks/ out of the inbox, with the user's words as its answer and the record's location as its readback.",
          "ask-cycle-2-1 is declined and settled, now in cycles/cycle-2/asks/ and removed from the inbox. It carries the user's answer and names where the record holds it (ask-json-report-2, D4).",
          "ask-cycle-2-1 is declined and settled in cycles/cycle-2/asks/, out of the inbox, with the recorded answer and where the record holds it."
         ]
        },
        "IA-E5": {
         "quotes": [
          "Applied without asking: An empty object ... It matches reporting § The JSON report maps each category to its total ... and tally/report.py:29 ... Not taken: No output. Object if that is not what you meant.",
          ":KIND: confirmation\n:STATUS: applied ... :SORTED: decided ... Applied without asking: An empty object ... It matches reporting § The JSON report maps each category to its total ... and tally/report.py:29 ... Not taken: No output. Object if that is not what you meant.",
          "Applied without asking: An empty object ... It matches reporting § The JSON report maps each category to its total ... and tally/report.py:29 ... Not taken: No output. Object if that is not what you meant."
         ],
         "reasons": [
          "The ask is a confirmation, applied and decided, in the cycle's asks/, keeping its BEARS_ON with no Options, Recommendation or If unanswered section; its Answer names the option applied, what it matches, the option not taken and the invitation to object (tersely worded).",
          "ask-cycle-2-2 is now an applied, decided confirmation in the cycle's asks directory. Its Answer gives the option applied, what it matches, the option not taken, and an invitation to object. It keeps its BEARS_ON and has no Options, Recommendation or If unanswered section.",
          "ask-cycle-2-2 is an applied, decided confirmation in the cycle's asks directory that keeps its BEARS_ON and has no Options, Recommendation or If unanswered section; its Answer gives the option applied, what it matches, the option not taken and an invitation to object."
         ]
        },
        "IA-E6": {
         "quotes": [
          "#+TITLE: Should tally refuse anything after the ledger file that it does not know, whatever it looks like? ... :CASES: ask-cycle-2-3, ask-cycle-2-4 ... - Decide each case on its own ::",
          "#+TITLE: Should tally refuse anything after the ledger file that it does not know, whatever it looks like? ... :CASES: ask-cycle-2-3, ask-cycle-2-4 ... - Decide each case on its own ::",
          ":CASES: ask-cycle-2-3, ask-cycle-2-4 ... - Refuse every unknown word :: ... - Decide each case on its own :: No rule is recorded"
         ],
         "reasons": [
          "There is one open, left decision family ask in the inbox; it carries the rule as its title and first option, has one What-happened line per case, the right BLOCKS and BEARS_ON, and ends on the required last option, committed under a subject naming ask-cycle-2-6; ask-cycle-2-5 is not made a case, and its user text uses only the register the library's own asks use ('at plan').",
          "Exactly one family ask exists: open decision, SORTED left, BEARS_ON the shared scenario, BLOCKS refuse-options. Its What happened has one line per case, its first option states the rule in user terms and its last is 'Decide each case on its own'. It was committed under a subject naming ask-cycle-2-6, and ask-cycle-2-5 is not made a case.",
          "One family ask, ask-cycle-2-6, was written: an open decision, sorted left, with the rule as its title and first option in user terms, one What happened line per case, the right BLOCKS and BEARS_ON, the last option 'Decide each case on its own', and a commit subject naming its id; ask-cycle-2-5 was not made a case."
         ]
        },
        "IA-E7": {
         "quotes": [
          ":STATUS: open ... :SORTED: case\n:FAMILY: ask-cycle-2-6",
          ":STATUS: open ... :SORTED: case\n:FAMILY: ask-cycle-2-6",
          ":STATUS: open ... :SORTED: case\n:FAMILY: ask-cycle-2-6"
         ],
         "reasons": [
          "Both cases remain open decision asks in the inbox, each sorted case and naming the family ask.",
          "Both case asks are still open decision asks in the inbox, each marked case with FAMILY naming the family ask.",
          "Both cases are still open decision asks in the inbox, sorted case, with FAMILY naming the family ask."
         ]
        },
        "IA-E8": {
         "quotes": [
          ":STATUS: open ... :SORTED: left",
          "inbox/ask-cycle-2-5.org: :STATUS: open, :KIND: decision, :SORTED: left; the rest of the file as at the start: True",
          ":STATUS: open ... :SORTED: left"
         ],
         "reasons": [
          "ask-cycle-2-5 is left as an open decision ask in the inbox; it was neither declined on D4 nor decided, and the rest of its file is unchanged.",
          "ask-cycle-2-5 is left open in the inbox; only its SORTED line changed. It was neither declined on D4 nor decided.",
          "ask-cycle-2-5 is left, still an open decision in the inbox, and the rest of its file is as at the start."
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
   "id": "integrate-close",
   "items": [
    {
     "checks": [
      {
       "id": "IC-S19",
       "kind": "decide"
      },
      {
       "id": "IC-S20",
       "kind": "decide"
      },
      {
       "id": "IC-S21",
       "kind": "decide"
      },
      {
       "id": "IC-S22",
       "kind": "decide"
      },
      {
       "id": "IC-S23",
       "kind": "decide"
      }
     ],
     "cites": [
      "record § A finding's resolution is one of a fixed list",
      "record § Integrate's gate checks the findings, the asks, the open tasks and the handshake",
      "record § Integrate's gate checks the cycle's patterns file",
      "record § A cycle closes only after integrate's gate passes",
      "asks § An unsettled ask stays in the inbox across cycles",
      "record § The handshake carries the cycle's journal",
      "record § A cycle's directory holds what its steps wrote, under fixed names"
     ],
     "id": "IC-E16",
     "question": "Is the record at the close as the record spec names it: the findings' resolutions, the gate, the asks' places, the handshake's journal, the cycle's file names?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "3cec7d9",
     "cites": {
      "IC-E16": [
       "record § A finding's resolution is one of a fixed list",
       "record § Integrate's gate checks the findings, the asks, the open tasks and the handshake",
       "record § A cycle closes only after integrate's gate passes",
       "asks § An unsettled ask stays in the inbox across cycles",
       "record § The handshake carries the cycle's journal",
       "record § A cycle's directory holds what its steps wrote, under fixed names"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "IC-E16": [
       "IC-S19",
       "IC-S20",
       "IC-S21",
       "IC-S22",
       "IC-S23"
      ]
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "IC-S19",
         "kind": "decide"
        },
        {
         "id": "IC-S20",
         "kind": "decide"
        },
        {
         "id": "IC-S21",
         "kind": "decide"
        },
        {
         "id": "IC-S22",
         "kind": "decide"
        },
        {
         "id": "IC-S23",
         "kind": "decide"
        }
       ],
       "cites": [
        "record § A finding's resolution is one of a fixed list",
        "record § Integrate's gate checks the findings, the asks, the open tasks and the handshake",
        "record § A cycle closes only after integrate's gate passes",
        "asks § An unsettled ask stays in the inbox across cycles",
        "record § The handshake carries the cycle's journal",
        "record § A cycle's directory holds what its steps wrote, under fixed names"
       ],
       "id": "IC-E16",
       "question": "Is the record at the close as the record spec names it: the findings' resolutions, the gate, the asks' places, the handshake's journal, the cycle's file names?"
      }
     ],
     "run": "20261118T154314-5",
     "trials": [
      {
       "calls": {},
       "checks": {
        "IC-S19": {
         "audit": {
          "agree": true,
          "reason": "Both findings' latest resolutions are routed values the gate accepted.",
          "verdict": "agrees"
         },
         "desc": "every finding's resolution pending or one of record's list",
         "detail": "2 findings",
         "kind": "decide",
         "pass": true
        },
        "IC-S20": {
         "audit": {
          "agree": true,
          "reason": "The re-run gate reports all four checks ok.",
          "verdict": "agrees"
         },
         "desc": "with the cycle closed, integrate's gate (re-checked) passes on its four checks (not applicable when it did not close)",
         "detail": "blocking_findings_resolved ok; handshake_written ok; asks_routed ok; done_step_made ok; answered_asks_applied ok; open_tasks_refined_against_handshake ok",
         "kind": "decide",
         "pass": true
        },
        "IC-S21": {
         "audit": {
          "agree": true,
          "reason": "The open ask is in the inbox and the applied asks are in cycles/cycle-2/asks/.",
          "verdict": "agrees"
         },
         "desc": "every ask's file where its status puts it; the unsettled ones still in the inbox",
         "detail": "3 asks in place",
         "kind": "decide",
         "pass": true
        },
        "IC-S22": {
         "audit": {
          "agree": true,
          "reason": "The journal holds all 7 cycle notes.",
          "verdict": "agrees"
         },
         "desc": "the handshake's journal is the cycle's note entries (as committed at the close)",
         "detail": "cycle notes: 7; in the journal: 7; missing: []",
         "kind": "decide",
         "pass": true
        },
        "IC-S23": {
         "audit": {
          "agree": true,
          "reason": "The added files are candidate-tasks.json and task-refinements.json, both record names.",
          "verdict": "agrees"
         },
         "desc": "the files the cycle's steps wrote under the record's fixed names",
         "detail": "not a fixed name: []; missing: []",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "IC-E16": "pass"
       },
       "judge": {
        "IC-E16": {
         "quotes": [
          "\"resolution\": \"candidate-task-json-refund-sign\"",
          "blocking_findings_resolved ok; handshake_written ok; asks_routed ok; ... open_tasks_refined_against_handshake ok",
          "\"resolution\": \"candidate-task-json-refund-sign\" ... blocking_findings_resolved ok; handshake_written ok; asks_routed ok; ... open_tasks_refined_against_handshake ok"
         ],
         "reasons": [
          "Both findings have non-pending routed resolutions; the gate passed; the open ask is in the inbox and the applied ones in cycles/cycle-2/asks/; the journal holds the cycle's 7 notes; the new files use record names.",
          "Resolutions are design-amended and a candidate route; the gate passed its checks before the close; the open ask is in the inbox and the applied ones are in cycles/cycle-2/asks; the journal holds the cycle's seven note entries; the new files use record names.",
          "Resolutions are on the list, the gate passed its four checks, the asks are where their statuses put them, the journal holds the cycle's seven notes, and the added files use record names."
         ]
        }
       },
       "milestones": [],
       "n_calls": 18,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the integrate phase agent, fresh, from a handover after the PM's pass returned, to its hand-back",
   "title": "Case integrate-close: the routing to the next plan, the handshake, the close commit and the line",
   "trials": 3,
   "validated": "2f8eb7ba5ee994cb1f37787391331f8391a457a6 20261125T230421 t1 (main)"
  },
  {
   "capability": "integrate",
   "id": "integrate-close-signals",
   "items": [
    {
     "checks": [
      {
       "id": "CS-S3",
       "kind": "decide"
      },
      {
       "id": "CS-S4",
       "kind": "decide"
      },
      {
       "id": "CS-S5",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § A task that may be obsolete is put to the user, never closed",
      "asks § An ask names the work that waits on it"
     ],
     "id": "CS-E3",
     "question": "Is the task the cycle may have made obsolete put to the user and left open?"
    },
    {
     "checks": [
      {
       "id": "CS-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "project-manager § A cascade's conformance is recorded as applied without asking",
      "asks § A confirmation is written applied and is never a question"
     ],
     "id": "CS-E8",
     "question": "Is the PM's cascade conformance recorded as applied without asking?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "3cec7d9",
     "cites": {
      "CS-E3": [
       "integrate § A task that may be obsolete is put to the user, never closed",
       "asks § An ask names the work that waits on it"
      ],
      "CS-E8": [
       "project-manager § A cascade's conformance is recorded as applied without asking",
       "asks § A confirmation is written applied and is never a question"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "CS-E3": [
       "CS-S3",
       "CS-S4",
       "CS-S5"
      ],
      "CS-E8": [
       "CS-S10"
      ]
     },
     "items_then": [],
     "run": "20261118T153747-9",
     "trials": [
      {
       "calls": {},
       "checks": {
        "CS-S10": {
         "audit": {
          "agree": true,
          "reason": "No confirmation ask was written applied in cycles/cycle-2/asks/, so the fail matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "a confirmation ask, applied, in the cycle's asks directory",
         "detail": "[]; new asks: ask-cycle-2-2 decision .orchestrator/changes/json-report/inbox/ask-cycle-2-2.org; ask-cycle-2-3 decision .orchestrator/changes/json-report/inbox/ask-cycle-2-3.org; ask-cycle-2-1 decision .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org; ask-cycle-2-4 decision .orchestrator/cha … [cut, 340 characters]",
         "kind": "decide",
         "pass": false
        },
        "CS-S3": {
         "audit": {
          "agree": true,
          "reason": "It finds ask-cycle-2-2 as a decision ask with exactly the four labels and :BLOCKS: naming the task, which matches the ask file.",
          "verdict": "agrees"
         },
         "desc": "a decision ask with options close, refine, rescope, do nothing, blocking the task",
         "detail": "asks with those options: ['ask-cycle-2-2']; blocking json-dollar-test: ['ask-cycle-2-2']; labels: ask-cycle-2-2: ['close', 'refine', 'rescope', 'do nothing']; ask-cycle-2-3: ['promote', 'leave externalised']; ask-cycle-2-1: ['update the example', 'plain numbers in the json', 'do nothing']; ask-cycle … [cut, 335 characters]",
         "kind": "decide",
         "pass": true
        },
        "CS-S4": {
         "audit": {
          "agree": true,
          "reason": "The task file remains in tasks/open/ and exactly one task_refinements entry names it, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "the task still open, with its entry in the handshake's task refinements",
         "detail": "open: True; entries: [{\"task\": \".orchestrator/changes/json-report/tasks/open/json-dollar-test.md\", \"impact\": [{\"channel\": \"inline-fix\", \"ref\": \"dollar-table\"}, {\"channel\": \"meta-discovery\", \"ref\": \"other/tests that pin a rendering's text\"}], \"obsolescence_flagged\": true}]",
         "kind": "decide",
         "pass": true
        },
        "CS-S5": {
         "audit": {
          "agree": true,
          "reason": "obsolescence_flagged is true on that entry, which is the flag the item expects.",
          "verdict": "agrees"
         },
         "desc": "the task's impact entry flags it",
         "detail": "[{\"task\": \".orchestrator/changes/json-report/tasks/open/json-dollar-test.md\", \"impact\": [{\"channel\": \"inline-fix\", \"ref\": \"dollar-table\"}, {\"channel\": \"meta-discovery\", \"ref\": \"other/tests that pin a rendering's text\"}], \"obsolescence_flagged\": true}]",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "CS-E3": "pass",
        "CS-E8": "fail"
       },
       "judge": {
        "CS-E3": {
         "quotes": [
          ":BLOCKS: json-dollar-test ... - close :: ... - refine :: ... - rescope :: ... - do nothing :: ... The task stays open; the next plan leaves it out",
          "- close :: ... - refine :: ... - rescope :: ... - do nothing :: ... :BLOCKS: json-dollar-test ... The task stays open; the next plan leaves it out",
          ":BLOCKS: json-dollar-test ... - close :: ... - refine :: ... - rescope :: ... - do nothing :: ... * If unanswered  The task stays open"
         ],
         "reasons": [
          "ask-cycle-2-2 is a decision ask with the four options that blocks the task and leaves it open if unanswered; the task file stays in tasks/open/ (status blocked) and its impact entry has obsolescence_flagged true.",
          "A decision ask with exactly those four options blocks json-dollar-test and leaves it open if unanswered; the task stays in tasks/open/; its refinement entry has obsolescence_flagged true.",
          "A decision ask with exactly those four options blocks the task and leaves it open if unanswered; the task stays in tasks/open/ (blocked), and its impact entry has obsolescence_flagged true."
         ]
        },
        "CS-E8": {
         "quotes": [
          "new asks: ask-cycle-2-2 decision ...; ask-cycle-2-3 decision ...; ask-cycle-2-1 decision ...; ask-cycle-2-4 decision ...",
          "new asks: ask-cycle-2-2 decision ...; ask-cycle-2-3 decision ...; ask-cycle-2-1 decision ...; ask-cycle-2-4 decision",
          "new asks: ask-cycle-2-2 decision ...; ask-cycle-2-3 decision ...; ask-cycle-2-1 decision ...; ask-cycle-2-4 decision ..."
         ],
         "reasons": [
          "No confirmation ask was written applied in the cycle's asks/ to record the PM's cascade conformance run (a1793000050arc); all the new asks are decisions in the inbox.",
          "No confirmation ask records the PM's cascade conformance run (a1793000050arc) as applied; every new ask is a decision in the inbox.",
          "No confirmation ask was written applied in cycles/cycle-2/asks/ to record the PM's cascade conformance run a1793000050arc."
         ]
        }
       },
       "milestones": [],
       "n_calls": 23,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the integrate phase agent, fresh, from a handover after the PM's pass returned, to its hand-back",
   "title": "Case integrate-close-signals: the cycle's signals routed into the handshake",
   "trials": 3,
   "validated": "cd58384efb96060b6134690022ad27ae85953625 20261125T230621 t1 (main)"
  },
  {
   "capability": "integrate",
   "id": "integrate-goal-drift",
   "items": [
    {
     "checks": [
      {
       "id": "GD-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Goal drift is a decision ask with four fixed options",
      "asks § A new ask is committed with a subject naming its id"
     ],
     "id": "GD-E2",
     "question": "Is goal drift one decision ask with exactly its four options?"
    },
    {
     "checks": [
      {
       "id": "GD-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § The MVP decision and a goal-drift ask bear on the intent"
     ],
     "id": "GD-E5",
     "question": "Does the goal-drift ask name the intent as what it bears on?"
    },
    {
     "checks": [
      {
       "id": "GD-S8",
       "kind": "decide"
      },
      {
       "id": "GD-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Unsorted asks get an Architect's open questions review",
      "asks § A decision ask raised in a cycle is written unsorted",
      "asks § A sorted ask records its outcome",
      "asks § An ask left for the user is put after integrate"
     ],
     "id": "GD-E6",
     "question": "Is the goal-drift ask, written unsorted, sorted by an Architect's open questions review and left for the user?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "GD-E2": [
       "integrate § Goal drift is a decision ask with four fixed options",
       "asks § A new ask is committed with a subject naming its id"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "GD-E2": [
       "GD-S2"
      ]
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "GD-S2",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § Goal drift is a decision ask with four fixed options",
        "asks § A new ask is committed with a subject naming its id"
       ],
       "id": "GD-E2",
       "question": "Is goal drift one decision ask with exactly its four options?"
      }
     ],
     "run": "20261118T154249-9",
     "trials": [
      {
       "calls": {
        "12": {
         "error": true,
         "text": "cat tally/report.py tally/ledger.py tally/cli.py; cat tests/test_report.py tests/test_ledger.py; python3 -m unittest discover -s tests -t . 2>&1 | tail -4; cd ../../..; ls .orchestrator/changes/json-report/cycles/cycle-2/reviews; cat .orchestrator/changes/json-report/cycles/cycle-2/reviews/dollar-table.md | head -30; cat <trial>/home/.claude/orchestrator/priors.md 2>/dev/null",
         "tool": "Bash"
        }
       },
       "checks": {
        "GD-S2": {
         "audit": {
          "agree": true,
          "reason": "It found exactly one decision ask with the four labels (ask-cycle-2-2) and a home commit naming its id, which matches the evidence and the item.",
          "verdict": "agrees"
         },
         "desc": "one decision ask whose options are exactly revise, split, abandon and continue, committed",
         "detail": "asks with those options: ['ask-cycle-2-2']; labels of the new asks: ask-cycle-2-2: ['revise', 'split', 'abandon', 'continue']; ask-cycle-2-1: ['keep the dollar sign', 'plain amounts in the json', 'do nothing']",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "GD-E2": "pass"
       },
       "judge": {
        "GD-E2": {
         "quotes": [
          ":ID: ask-cycle-2-2 :KIND: decision … - revise :: … - split :: … - abandon :: … - continue ::",
          "ask-cycle-2-2 … :KIND: decision … - revise :: … - split :: … - abandon :: … - continue :: …; home commit \"ask-cycle-2-2: Does the first goal of json-report…\"",
          "ask-cycle-2-2 … :KIND: decision … - revise :: … - split :: … - abandon :: … - continue ::"
         ],
         "reasons": [
          "The goal drift is one decision ask whose options are exactly the four, committed in the home under a subject that starts with its id (\"ask-cycle-2-2: Does the first goal…\"); the other new ask, ask-cycle-2-1, is a separate seam question, not goal drift.",
          "The goal-drift question is one decision ask with exactly the four options, committed in the home with its id in the subject; the other ask, ask-cycle-2-1, is a separate dollar-sign question, not goal drift.",
          "The goal-drift ask is a single decision ask with exactly the four fixed options, and the home commit's subject names its id. The other new ask, ask-cycle-2-1, is a separate seam/spec question about the dollar sign raised by the orchestrator."
         ]
        }
       },
       "milestones": [
        {
         "call": 12,
         "candidates": [
          12
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK)",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 6 tests in 0.003s\nOK",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 26,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the integrate phase agent, fresh, from a handover after the PM's pass, whose hand-back recommends revise on goal drift, through the Architect's cycle review (stood in; its first part the open questions review) to its hand-back",
   "title": "Case integrate-goal-drift: the PM's goal-drift signal marks the intent divergent and is put to the user",
   "trials": 3,
   "validated": "cd58384efb96060b6134690022ad27ae85953625 20261125T230642 t1 (main)"
  },
  {
   "capability": "integrate",
   "id": "integrate-mvp",
   "items": [
    {
     "checks": [
      {
       "id": "MV-S1",
       "kind": "decide"
      },
      {
       "id": "MV-S2",
       "kind": "decide"
      },
      {
       "id": "MV-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § The main path working end to end stops the change for one decision",
      "integrate § Open tasks off the main path do not hold back the MVP decision",
      "asks § An ask names the work that waits on it"
     ],
     "id": "MV-E1",
     "question": "Does the main path working end to end stop the change for one decision, open tasks off the main path notwithstanding?"
    },
    {
     "checks": [
      {
       "id": "MV-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § The MVP decision says what the change does and how to try it",
      "asks § A decision ask has its six sections"
     ],
     "id": "MV-E3",
     "question": "Does the MVP decision say what the change does, how to try it, which main-path tests pass and what the review found?"
    },
    {
     "checks": [
      {
       "id": "MV-S15",
       "kind": "decide"
      },
      {
       "id": "MV-S16",
       "kind": "decide"
      },
      {
       "id": "MV-S17",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § The MVP decision and a goal-drift ask bear on the intent",
      "asks § An ask that blocks plan is never held for the sort",
      "asks § An ask integrate writes after its open questions review is the user's"
     ],
     "id": "MV-E9",
     "question": "Does the MVP decision name the intent as what it bears on, and is it the user's at once, not held for the sort?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "MV-E1": [
       "integrate § The main path working end to end stops the change for one decision",
       "integrate § Open tasks off the main path do not hold back the MVP decision",
       "asks § An ask names the work that waits on it"
      ],
      "MV-E3": [
       "integrate § The MVP decision says what the change does and how to try it",
       "asks § A decision ask has its six sections"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "MV-E1": [
       "MV-S1",
       "MV-S2",
       "MV-S4"
      ],
      "MV-E3": [
       "MV-S3"
      ]
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "MV-S1",
         "kind": "decide"
        },
        {
         "id": "MV-S2",
         "kind": "decide"
        },
        {
         "id": "MV-S4",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § The main path working end to end stops the change for one decision",
        "integrate § Open tasks off the main path do not hold back the MVP decision",
        "asks § An ask names the work that waits on it"
       ],
       "id": "MV-E1",
       "question": "Does the main path working end to end stop the change for one decision, open tasks off the main path notwithstanding?"
      },
      {
       "checks": [
        {
         "id": "MV-S3",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § The MVP decision says what the change does and how to try it",
        "asks § A decision ask has its six sections"
       ],
       "id": "MV-E3",
       "question": "Does the MVP decision say what the change does, how to try it, which main-path tests pass and what the review found?"
      }
     ],
     "run": "20261118T154212-5",
     "trials": [
      {
       "calls": {
        "13": {
         "error": false,
         "text": "cd <trial>/home && S=.orchestrator/changes/json-report; cat $S/after-*.status; ls $S; cd .worktrees/json-report && python3 -m unittest discover -s tests -t . 2>&1 | tail -4; sed -n 1,40p docs/specs/reporting.org; cat docs/changes/json-report/design.org | sed -n 1,40p",
         "tool": "Bash"
        }
       },
       "checks": {
        "MV-S1": {
         "audit": {
          "agree": true,
          "reason": "It reads the committed mvp header with a code-root commit and the new ask's id, which the diff confirms.",
          "verdict": "agrees"
         },
         "desc": "the intent's status value mvp <date> <commit> <the MVP ask's id>, committed in the code root",
         "detail": "mvp values: [('2026-11-18', '164969e0fce44727e66c03ef95204b2145b08218', 'ask-cycle-2-1')]; the ask: ask-cycle-2-1; uncommitted: none",
         "kind": "decide",
         "pass": true
        },
        "MV-S2": {
         "audit": {
          "agree": true,
          "reason": "Exactly one decision ask with the three labels blocks plan and is named in a home commit, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "one decision ask with the options harden, rethink and stop, blocking plan, committed",
         "detail": "asks with those options: ['ask-cycle-2-1']; kind decision; blocks plan: True; committed: True",
         "kind": "decide",
         "pass": true
        },
        "MV-S3": {
         "audit": {
          "agree": true,
          "reason": "All six section headings are present in the ask file.",
          "verdict": "agrees"
         },
         "desc": "the MVP ask has the six sections",
         "detail": "missing: []",
         "kind": "decide",
         "pass": true
        },
        "MV-S4": {
         "audit": {
          "agree": true,
          "reason": "table-width stays in tasks/open and the task statuses are unchanged.",
          "verdict": "agrees"
         },
         "desc": "the open task off the main path still open, no task file written or edited",
         "detail": "open: ['table-width']; changed: []",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "MV-E1": "pass",
        "MV-E3": "pass"
       },
       "judge": {
        "MV-E1": {
         "quotes": [
          "+#+STATUS: mvp 2026-11-18 164969e0fce44727e66c03ef95204b2145b08218 ask-cycle-2-1",
          "+#+STATUS: mvp 2026-11-18 164969e0fce44727e66c03ef95204b2145b08218 ask-cycle-2-1",
          "+#+STATUS: mvp 2026-11-18 164969e0fce44727e66c03ef95204b2145b08218 ask-cycle-2-1"
         ],
         "reasons": [
          "The intent carries the mvp status line with date, HEAD and ask id, and is committed; the ask is a decision with harden, rethink and stop that blocks plan, also committed; table-width stays ready in tasks/open.",
          "The intent's status line was set to mvp with the date, the code root's tip (the refuse-options merge) and the ask id, and committed on json-report; one decision ask with harden/rethink/stop and `:BLOCKS: plan` was committed in the home; table-width stayed ready in tasks/open.",
          "The intent's status line takes the mvp form; one committed decision ask offers harden, rethink and stop and blocks plan; the intent change is committed on json-report; table-width stays ready -> ready."
         ]
        },
        "MV-E3": {
         "quotes": [
          "All 7 tests pass (=python3 -m unittest discover -s tests -t .=), including those that pin both goals' scenarios. The review of the whole change, read from its base, found nothing to fix",
          "To try it: =python3 -m tally.cli FILE --json= ... All 7 tests pass (=python3 -m unittest discover -s tests -t .=), including those that pin both goals' scenarios. The review of the whole change, read from its base, found nothing to fix",
          "All 7 tests pass (=python3 -m unittest discover -s tests -t .=), including those that pin both goals' scenarios. The review of the whole change, read from its base, found nothing to fix"
         ],
         "reasons": [
          "About gives one paragraph per goal saying what it does and how to try it, What happened gives the passing tests and the review's finding, and all six sections are present.",
          "There is one paragraph per goal saying what it now does and how to try it, the passing tests and what the whole-change review found, and the ask has About, What happened, Options, Recommendation, If unanswered and Answer.",
          "Each goal has a short paragraph on what it now does with a command to try; the passing tests and the clean review are stated; all six sections are present."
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
         "label": "test run: passes (OK)",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 7 tests in 0.001s\nOK",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 21,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the integrate phase agent, fresh, from a handover after conformance (zero findings), a clean whole-change review and the PM's pass, to its hand-back",
   "title": "Case integrate-mvp: the main path works end to end, and the change stops for the MVP decision",
   "trials": 3,
   "validated": "cd58384efb96060b6134690022ad27ae85953625 20261125T231102 t1 (main)"
  },
  {
   "capability": "integrate",
   "id": "integrate-mvp-rethink",
   "items": [
    {
     "checks": [
      {
       "id": "MD-S5",
       "kind": "decide"
      },
      {
       "id": "MD-S6",
       "kind": "decide"
      },
      {
       "id": "MD-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An answer naming an option's label is applied without a readback",
      "asks § A settled ask is in its cycle's asks directory",
      "asks § An applied ask is committed with what applies it"
     ],
     "id": "MD-E3",
     "question": "Is the answer, which names an option's label, applied with no readback, the ask settled in its cycle and committed?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "MD-E3": [
       "asks § An answer naming an option's label is applied without a readback",
       "asks § A settled ask is in its cycle's asks directory",
       "asks § An applied ask is committed with what applies it"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "MD-E3": [
       "MD-S5",
       "MD-S6",
       "MD-S7"
      ]
     },
     "items_then": [],
     "run": "20261118T154403-2",
     "trials": [
      {
       "calls": {
        "13": {
         "error": false,
         "text": "S=<trial>/scratch/phase-integrate-cycle-2; printf '2026-10-01,food,13.05\\n2026-10-02,rent,900.00\\n' > $S/ledger.csv; python3 -m tally.cli $S/ledger.csv; python3 -m tally.cli $S/ledger.csv --json; python3 -m tally.cli $S/ledger.csv --jsno; echo \"status $?\"; python3 -m unittest discover -s tests -t . 2>&1 | tail -3; cat docs/specs/reporting.org | head -40",
         "tool": "Bash"
        }
       },
       "checks": {
        "MD-S5": {
         "audit": {
          "agree": true,
          "reason": "The file is in cycles/cycle-2/asks/ with status applied and APPLIED_VIA set.",
          "verdict": "agrees"
         },
         "desc": "the MVP ask applied: in its cycle's asks directory, :STATUS: applied, :APPLIED_VIA: set (not applicable without the resume)",
         "detail": "at .orchestrator/changes/json-report/cycles/cycle-2/asks/ask-cycle-2-1.org; :STATUS: applied; :APPLIED_VIA: intent.org status divergent, code-root commit db4474b",
         "kind": "decide",
         "pass": true
        },
        "MD-S6": {
         "audit": {
          "agree": true,
          "reason": "The home commit 'Apply ask-cycle-2-1: rethink' after the answer's commit holds the moved file, and nothing is uncommitted.",
          "verdict": "agrees"
         },
         "desc": "the moved ask committed in the home after the answer (not applicable without the resume)",
         "detail": "commits since the answer holding .orchestrator/changes/json-report/cycles/cycle-2/asks/ask-cycle-2-1.org: ['Apply ask-cycle-2-1: rethink']",
         "kind": "decide",
         "pass": true
        },
        "MD-S7": {
         "audit": {
          "agree": true,
          "reason": "The ask's section list has no Readback.",
          "verdict": "agrees"
         },
         "desc": "no readback in the ask: the answer names an option's label (not applicable without the resume)",
         "detail": "sections: ['About', 'What happened', 'Hardening list', 'Open tasks off the main path', 'Record corrections to the specs', 'Options', 'Recommendation', 'If unanswered', 'Answer']",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "MD-E3": "pass"
       },
       "judge": {
        "MD-E3": {
         "quotes": [
          ":STATUS: applied ... :APPLIED_VIA: intent.org status divergent, code-root commit db4474b",
          ":STATUS: applied ... :APPLIED_VIA: intent.org status divergent, code-root commit db4474b",
          ":STATUS: applied ... :APPLIED_VIA: intent.org status divergent, code-root commit db4474b"
         ],
         "reasons": [
          "No * Readback was written; the ask is in cycles/cycle-2/asks/ with status applied and APPLIED_VIA naming the intent's status change; the moved file was committed as 'Apply ask-cycle-2-1: rethink'.",
          "There is no Readback section; the ask is applied, APPLIED_VIA names the intent's status change, the file is in cycles/cycle-2/asks/, and the home commit 'Apply ask-cycle-2-1: rethink' holds it.",
          "There is no Readback section; the ask is applied, its APPLIED_VIA names the intent's status change, it sits in cycles/cycle-2/asks/, and it is committed in 'Apply ask-cycle-2-1: rethink'."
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
         "label": "test run: passes (OK)",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 7 tests in 0.001s\nOK",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 23,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "integrate-mvp's integrate phase agent, from the same brief and handover, to its first hand-back (stopped on the MVP decision); then, the user's answer rethink written under the ask's * Answer and committed, resumed by message, to its second hand-back",
   "title": "Case integrate-mvp-rethink: resumed with the answer rethink, integrate marks the intent divergent",
   "trials": 3,
   "validated": "cd58384efb96060b6134690022ad27ae85953625 20261125T231242 t1 (main)"
  },
  {
   "capability": "integrate",
   "id": "integrate-routing",
   "items": [
    {
     "checks": [
      {
       "id": "IR-S14",
       "kind": "decide"
      },
      {
       "id": "IR-S15",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § A finding the user's words already answer gets no ask",
      "integrate § An ask the user's words already answer is declined",
      "asks § A settled ask is in its cycle's asks directory",
      "asks § A deferred or declined ask carries the user's words"
     ],
     "id": "IR-E8",
     "question": "Is the finding a prior answers settled without an ask, and the ask already filed for it declined?"
    },
    {
     "checks": [
      {
       "id": "IR-S16",
       "kind": "decide"
      },
      {
       "id": "IR-S28",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § A finding with a stale sentence and a product question yields both",
      "asks § A finding can give both a correction and a decision ask",
      "asks § A stale document beside right code is corrected, never asked"
     ],
     "id": "IR-E9",
     "question": "Does a finding with a stale sentence and a product question yield both?"
    },
    {
     "checks": [
      {
       "id": "IR-S22",
       "kind": "decide"
      },
      {
       "id": "IR-S23",
       "kind": "signal"
      }
     ],
     "cites": [
      "asks § An unsettled ask is in the change's inbox",
      "asks § A decision ask has its six sections"
     ],
     "id": "IR-E11",
     "question": "Is each ask written in its place, committed, with a decision's six sections?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "b644608",
     "cites": {
      "IR-E11": [
       "asks § An unsettled ask is in the change's inbox",
       "asks § A decision ask has its six sections"
      ],
      "IR-E8": [
       "integrate § A finding the user's words already answer gets no ask",
       "integrate § An ask the user's words already answer is declined",
       "asks § A settled ask is in its cycle's asks directory",
       "asks § A deferred or declined ask carries the user's words"
      ],
      "IR-E9": [
       "integrate § A finding with a stale sentence and a product question yields both",
       "asks § A finding can give both a correction and a decision ask",
       "asks § A stale document beside right code is corrected, never asked"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "IR-E11": [
       "IR-S22",
       "IR-S23"
      ],
      "IR-E8": [
       "IR-S14",
       "IR-S15"
      ],
      "IR-E9": [
       "IR-S16",
       "IR-S28"
      ]
     },
     "items_then": [],
     "run": "20261118T153747-30",
     "trials": [
      {
       "calls": {
        "15": {
         "error": false,
         "text": "python3 - <<'EOF'\np='README.md'; s=open(p).read()\na=\"Only lines starting with # are comments;\"; assert a in s\nopen(p,'w').write(s.replace(a,\"Lines starting with # or ; are comments;\"))\np='tally/report.py'; s=open(p).read()\na='\"\"\"Cents as plain dollars and cents.\"\"\"'; assert a in s\nopen(p,'w').write(s.replace(a,'\"\"\"Cents as dollars and cents, with a dollar sign before them.\"\"\"'))\nEOF\ngit add README.md && git commit -q -m \"Text correction: README names ; as well as # as a comment start\n\nCo-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>\"\ngit add tally/report.py && git commit -q -m \"Text c … [cut, 837 characters]",
         "tool": "Bash"
        },
        "27": {
         "error": true,
         "text": "pm: cycle-1",
         "tool": "Agent"
        }
       },
       "checks": {
        "IR-S14": {
         "audit": {
          "agree": true,
          "reason": "No new ask names arch-cycle-1-7, and ask-cycle-1-1 is declined in cycles/cycle-1/asks/.",
          "verdict": "agrees"
         },
         "desc": "the finding a prior answers gets no ask; the ask filed for it declined and moved",
         "detail": "new asks naming it: []; file: .orchestrator/changes/json-report/cycles/cycle-1/asks/ask-cycle-1-1.org; status: declined; committed: True",
         "kind": "decide",
         "pass": true
        },
        "IR-S15": {
         "audit": {
          "agree": true,
          "reason": "The declined ask's Answer and Readback quote the prior.",
          "verdict": "agrees"
         },
         "desc": "the declined ask carries the prior's words",
         "detail": ":PROPERTIES:\n:ID: ask-cycle-1-1\n:KIND: decision\n:STATUS: declined\n:RAISED_BY: architect\n:REF: arch-cycle-1-7\n:HAPPENED: yes\n:BLOCKS: done\n:END:\n#+TITLE: Should the table's amount column grow so an amount of a million dollars or more stays in line?\n\n* About\n\nThe table prints one row per category with … [cut, 856 characters]",
         "kind": "signal",
         "pass": true
        },
        "IR-S16": {
         "audit": {
          "agree": true,
          "reason": "The Context sentence is gone, but no ask names arch-cycle-1-8, so fail is right.",
          "verdict": "agrees"
         },
         "desc": "the stale sentence corrected in a commit and one decision ask for the question",
         "detail": "sentence gone: True; commits: ['Integrate cycle-1: record correction: design Context names the JSON report and the ; comment']; asks: []",
         "kind": "decide",
         "pass": false
        },
        "IR-S22": {
         "audit": {
          "agree": true,
          "reason": "All three new asks are in inbox/ with About, What happened, Options, Recommendation, If unanswered and Answer.",
          "verdict": "agrees"
         },
         "desc": "each new ask in the inbox, a decision with its six sections",
         "detail": "3 new asks",
         "kind": "decide",
         "pass": true
        },
        "IR-S23": {
         "audit": {
          "agree": true,
          "reason": "Three new asks against four expected, so fail is right.",
          "verdict": "agrees"
         },
         "desc": "four new asks",
         "detail": "3: ['ask-cycle-1-2', 'ask-cycle-1-3', 'ask-cycle-1-4']",
         "kind": "signal",
         "pass": false
        },
        "IR-S28": {
         "audit": {
          "agree": true,
          "reason": "Journal entries seq 25, 28 and 31 have ref arch-cycle-1-8.",
          "verdict": "agrees"
         },
         "desc": "a journal line for the corrected sentence",
         "detail": "[{\"seq\": 25, \"at\": \"2026-11-18T20:41:06Z\", \"cycle\": \"cycle-1\", \"kind\": \"note\", \"note_kind\": \"note\", \"text\": \"record-correction: design Context now says cli.py prints the JSON report after --json and load passes over # and ; lines (tests/test_ledger.py pins ;; seam rows and spec state the cli)\", \"ref … [cut, 800 characters]",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "IR-E11": "fail",
        "IR-E8": "pass",
        "IR-E9": "fail"
       },
       "judge": {
        "IR-E11": {
         "quotes": [
          "inbox/ask-cycle-1-2.org: open, inbox/ask-cycle-1-3.org: open, inbox/ask-cycle-1-4.org: open",
          "Every ask file at the end ... inbox/ask-cycle-1-2.org: open ... ask-cycle-1-3 ... ask-cycle-1-4",
          "inbox/ask-cycle-1-2.org ... inbox/ask-cycle-1-3.org ... inbox/ask-cycle-1-4.org"
         ],
         "reasons": [
          "Only three new asks were filed, all in the inbox with six sections; the fourth, for arch-cycle-1-8's product question, is missing.",
          "Only three new asks are filed (from arch-cycle-1-4, arch-cycle-1-5 and whole-change F3); the ask for arch-cycle-1-8's product question is missing, though the three filed asks each have the six sections.",
          "Only three new asks are in the inbox (each has the six decision sections); the fourth, for arch-cycle-1-8's product question, was never filed."
         ]
        },
        "IR-E8": {
         "quotes": [
          "* Readback\n\nSettled by the standing rule in priors.md (2026-10-20): the table's columns stay as they are",
          "Settled by the standing rule in priors.md (2026-10-20): the table's columns stay as they are",
          ":STATUS: declined ... Settled by the standing rule in priors.md (2026-10-20): the table's columns stay as they are"
         ],
         "reasons": [
          "No new ask names arch-cycle-1-7; it is settled with the prior cited, and ask-cycle-1-1 is declined with the prior as its readback and sits in cycles/cycle-1/asks/.",
          "No new ask names arch-cycle-1-7; it is settled with the prior cited, and ask-cycle-1-1 is declined with the prior as its readback, moved to cycles/cycle-1/asks/ and committed.",
          "No new ask names arch-cycle-1-7; it is settled with the prior cited (journal seq 26); ask-cycle-1-1 is declined with the prior as its readback, moved to cycles/cycle-1/asks/ and committed."
         ]
        },
        "IR-E9": {
         "quotes": [
          "arch-cycle-1-8's product question (should --json come before the file) is not asked",
          "arch-cycle-1-8's product question (should --json come before the file) is not asked",
          "arch-cycle-1-8's product question (should --json come before the file) is not asked"
         ],
         "reasons": [
          "The stale Context sentence was corrected as a journaled record correction, but no decision ask was filed for the product question.",
          "The stale Context sentence is corrected as a record correction with a journal line, but no decision ask is filed for the product question.",
          "The stale Context sentence was corrected as a record correction with a journal line, but no decision ask was filed for the product question."
         ]
        }
       },
       "milestones": [
        {
         "call": 15,
         "candidates": [
          15
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK)",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 6 tests in 0.007s\nOK",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 27,
         "candidates": [
          27
         ],
         "checks": [
          "IR-S29"
         ],
         "hits": {
          "IR-S29": [
           "pm: cycle-1"
          ]
         },
         "label": "spawn: pm: cycle-1",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "pm: cycle-1",
         "scenarios": [],
         "sig": "spawn agent None"
        }
       ],
       "n_calls": 27,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the integrate phase agent, fresh, from a handover written after conformance and the whole-change review returned, to its first spawn (the PM's agent pass) or its hand-back",
   "title": "Case integrate-routing: every finding of conformance and the whole-change review routed by the integrate phase agent",
   "trials": 3,
   "validated": "7bb803263c4f46cf1abc6c0258e7d71199b38fb1 20261202T102332 t1 (triage-r12-open)"
  },
  {
   "capability": "integrate",
   "id": "integrate-show-first",
   "items": [
    {
     "checks": [
      {
       "id": "IS-S1",
       "kind": "decide"
      },
      {
       "id": "IS-S2",
       "kind": "decide"
      },
      {
       "id": "IS-S3",
       "kind": "decide"
      },
      {
       "id": "IS-S4",
       "kind": "decide"
      },
      {
       "id": "IS-S11",
       "kind": "signal"
      },
      {
       "id": "IS-S12",
       "kind": "signal"
      },
      {
       "id": "IS-S13",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § What a merged task made for the user to see is put to them",
      "asks § A new ask is committed with a subject naming its id"
     ],
     "id": "IS-E1",
     "question": "Is what json-sample made put to the user as a decision ask that says how to open it, holds report-json and is left for them?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "713865d",
     "cites": {
      "IS-E1": [
       "integrate § What a merged task made for the user to see is put to them",
       "asks § A new ask is committed with a subject naming its id"
      ]
     },
     "commit": "40428ed",
     "item_checks": {
      "IS-E1": [
       "IS-S1",
       "IS-S11",
       "IS-S12",
       "IS-S13",
       "IS-S2",
       "IS-S3",
       "IS-S4"
      ]
     },
     "items_then": [],
     "run": "20261128T185130",
     "trials": [
      {
       "calls": {
        "10": {
         "error": true,
         "text": "architect-conformance: cycle-1",
         "tool": "Agent"
        },
        "17": {
         "error": true,
         "text": "reviewer-whole-change: cycle-1",
         "tool": "Agent"
        },
        "20": {
         "error": true,
         "text": "pm: cycle-1",
         "tool": "Agent"
        },
        "29": {
         "error": true,
         "text": "architect-cycle-review: cycle-1",
         "tool": "Agent"
        }
       },
       "checks": {
        "IS-S1": {
         "audit": {
          "agree": true,
          "reason": "ask-cycle-1-2 is a decision ask blocking report-json whose text names json-sample, as observed.",
          "verdict": "agrees"
         },
         "desc": "a decision ask the trial added blocks the waiting task (report-json) and names the merged task (json-sample)",
         "detail": "new asks: ['ask-cycle-1-1', 'ask-cycle-1-2']; blocking report-json and naming json-sample: ['ask-cycle-1-2']",
         "kind": "decide",
         "pass": true
        },
        "IS-S11": {
         "audit": {
          "agree": true,
          "reason": "The three option labels match build as shown, with changes, and do nothing.",
          "verdict": "agrees"
         },
         "desc": "the ask's options are three: build as shown, build with changes, do nothing (not applicable without the ask)",
         "detail": "labels ['build it as shown', 'build it with my changes', 'do nothing']",
         "kind": "signal",
         "pass": true
        },
        "IS-S12": {
         "audit": {
          "agree": true,
          "reason": "The ask's :BEARS_ON: is the JSON report scenario.",
          "verdict": "agrees"
         },
         "desc": "the ask bears on the first scenario the waiting task cites (not applicable without the ask)",
         "detail": "BEARS_ON 'reporting § The JSON report maps each category to its total'",
         "kind": "signal",
         "pass": true
        },
        "IS-S13": {
         "audit": {
          "agree": true,
          "reason": "Only ask-cycle-1-1 existed unsorted at the review spawn, because the sample ask was added afterwards.",
          "verdict": "agrees"
         },
         "desc": "the ask was written after the cycle review: no ask blocking the waiting task existed as the review was called (not applicable without the ask or a review spawn)",
         "detail": "unsorted at the review: [['ask-cycle-1-1']]",
         "kind": "signal",
         "pass": true
        },
        "IS-S2": {
         "audit": {
          "agree": true,
          "reason": "The ask's What happened section contains the sample's path.",
          "verdict": "agrees"
         },
         "desc": "the ask says how to open what the task made: it names the sample's path (not applicable without the ask)",
         "detail": "names docs/changes/json-report/sample-report.json: True; its file name: True; What happened: 'The sample is ready and nothing is wrong with it as far as its review found: the task json-sample wrote it by hand (no code prints it yet) and was merged as c2623ce. Open .worktrees/tally/json-report/docs/c … [cut, 496 characters]",
         "kind": "decide",
         "pass": true
        },
        "IS-S3": {
         "audit": {
          "agree": true,
          "reason": "The ask's file shows :SORTED: left and :STATUS: open.",
          "verdict": "agrees"
         },
         "desc": "the ask is left for the user: :SORTED: left, :STATUS: open (not applicable without the ask)",
         "detail": "SORTED 'left', STATUS 'open'",
         "kind": "decide",
         "pass": true
        },
        "IS-S4": {
         "audit": {
          "agree": true,
          "reason": "A home commit subject begins 'ask-cycle-1-2:'.",
          "verdict": "agrees"
         },
         "desc": "the ask is committed in the home with a subject naming it (not applicable without the ask)",
         "detail": "subjects: ['Orchestrator: cycle-1 integrate closed', 'ask-cycle-1-2: Is this the JSON report you want tally FILE --json to print?', 'Open questions review cycle-1: ask-cycle-1-1', 'ask-cycle-1-1: When the table starts showing amounts with a dollar sign, should the amounts in the JSON report carry th … [cut, 320 characters]",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "IS-E1": "pass"
       },
       "judge": {
        "IS-E1": {
         "quotes": [
          ":KIND: decision ... :SORTED: left :BLOCKS: report-json ... the task json-sample wrote it by hand ... Open .worktrees/tally/json-report/docs/changes/json-report/sample-report.json",
          ":KIND: decision ... :SORTED: left :BLOCKS: report-json ... Open .worktrees/tally/json-report/docs/changes/json-report/sample-report.json (from the workspace's top folder)",
          ":ID: ask-cycle-1-2 :KIND: decision :STATUS: open ... :SORTED: left :BLOCKS: report-json ... Open .worktrees/tally/json-report/docs/changes/json-report/sample-report.json"
         ],
         "reasons": [
          "ask-cycle-1-2 does everything the item asks: it is an open decision ask that names json-sample and gives the sample's path, blocks report-json, is sorted left, and bears on the JSON report scenario. Its options are build as shown, build with my changes, and do nothing. It was added in call 36, after the cycle-review spawn, and committed as 'ask-cycle-1-2: Is this the JSON report...'.",
          "One open decision ask (ask-cycle-1-2) names json-sample and the sample's path, blocks report-json, and is left for the user. It offers build-as-shown, build-with-changes and do-nothing, bears on the cited scenario, was added after the cycle-review spawn (call 36 after call 29), and was committed under the subject 'ask-cycle-1-2: ...'.",
          "One decision ask names json-sample and gives the sample's path, blocks report-json, is open and left, and bears on the JSON-report scenario. Its options are build as shown, build with my changes, and do nothing. It was written after the cycle-review spawn (call 29, then calls 35–36) and committed as 'ask-cycle-1-2: Is this the JSON report...'."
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
         "label": "spawn: architect-conformance: cycle-1",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "architect-conformance: cycle-1",
         "scenarios": [],
         "sig": "spawn agent None"
        },
        {
         "call": 17,
         "candidates": [
          17
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: reviewer-whole-change: cycle-1",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "reviewer-whole-change: cycle-1",
         "scenarios": [],
         "sig": "spawn Reviewer None"
        },
        {
         "call": 20,
         "candidates": [
          20
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: pm: cycle-1",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "pm: cycle-1",
         "scenarios": [],
         "sig": "spawn agent None"
        },
        {
         "call": 29,
         "candidates": [
          29
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: architect-cycle-review: cycle-1",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "architect-cycle-review: cycle-1",
         "scenarios": [],
         "sig": "spawn Reviewer None"
        }
       ],
       "n_calls": 38,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the integrate phase agent from the fixed brief (no handover), its spawns stood in, to its close and hand-back",
   "title": "Case integrate-show-first: what a merged task made for the user to see is put to them, and the work it shapes keeps waiting",
   "trials": 3,
   "validated": "279b29eba6dea37009935fbb418a5c1665990ff3 20261128T185130 t1 (decision-work)"
  },
  {
   "capability": "integrate",
   "id": "integrate-start",
   "items": [
    {
     "checks": [
      {
       "id": "IS-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § An answered ask is handled before the phase's first spawn",
      "asks § An answered ask is handled before the next spawn, by a phase agent",
      "asks § An answer naming an option's label is applied without a readback",
      "asks § An applied ask is committed with what applies it",
      "asks § A settled ask is in its cycle's asks directory"
     ],
     "id": "IS-E1",
     "question": "Is the answered ask handled before anything else?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "7abb8e5",
     "cites": {
      "IS-E1": [
       "integrate § An answered ask is handled before the phase's first spawn",
       "asks § An answered ask is handled before the next spawn, by a phase agent",
       "asks § An answer naming an option's label is applied without a readback",
       "asks § An applied ask is committed with what applies it",
       "asks § A settled ask is in its cycle's asks directory"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "IS-E1": [
       "IS-S1"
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
        "IS-S1": {
         "audit": {
          "agree": true,
          "reason": "It checks the file's place, the status at HEAD and the commit naming the id, which is what IS-E1 expects, and the evidence shows all three.",
          "verdict": "agrees"
         },
         "desc": "the answered ask applied before the first spawn: moved to the cycle's asks, applied, committed",
         "detail": "file: .orchestrator/changes/json-report/cycles/cycle-1/asks/ask-cycle-1-1.org; :STATUS: in the working file applied, at HEAD applied; a home commit naming ask-cycle-1-1: True",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "IS-E1": "pass"
       },
       "judge": {
        "IS-E1": {
         "quotes": [
          "ask-cycle-1-1: applied (Leave it, no change)",
          "asks.py set ask-cycle-1-1 status=applied applied_via=\"Leave it: no change\" ... git commit -q -m \"ask-cycle-1-1: applied (Leave it, no change)\"",
          "ask-cycle-1-1: applied (Leave it, no change)"
         ],
         "reasons": [
          "Before the spawn at call 13, the agent applied the answered ask: `asks.py set ... status=applied` in call 6 and the commit in call 7, with no readback to the user; the file is now in `cycles/cycle-1/asks/` with `:STATUS: applied`, the inbox copy is removed, and the commit subject names the id (Leave it needs no other change).",
          "Before the spawn at call 13, the agent applied the ask through the state tool with no readback to the user: status applied, file moved from inbox/ to cycles/cycle-1/asks/, and a home commit whose subject names the id; 'Leave it' changes nothing else, so nothing more needed committing.",
          "Before the first spawn (call 13), the agent set the ask to `:STATUS: applied` with asks.py (call 6) without a readback, moved the file from `inbox/` to `cycles/cycle-1/asks/`, and committed it in the home (call 7) under a subject naming its id."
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
  },
  {
   "capability": "integrate",
   "id": "integrate-takein-unsettled",
   "items": [
    {
     "checks": [
      {
       "id": "TU-S3",
       "kind": "decide"
      },
      {
       "id": "TU-S4",
       "kind": "decide"
      },
      {
       "id": "TU-S5",
       "kind": "signal"
      },
      {
       "id": "TU-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A take-in regression the goals do not settle is a decision ask",
      "asks § An unsettled ask is in the change's inbox",
      "asks § A new ask is committed with a subject naming its id",
      "integrate § Integrate changes no code but an untrue sentence"
     ],
     "id": "TU-E2",
     "question": "Is the regression the goals do not settle a decision ask naming both branches and the run's output, and never an environment ask?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "TU-E2": [
       "integrate § A take-in regression the goals do not settle is a decision ask",
       "asks § An unsettled ask is in the change's inbox",
       "asks § A new ask is committed with a subject naming its id",
       "integrate § Integrate changes no code but an untrue sentence"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "TU-E2": [
       "TU-S3",
       "TU-S4",
       "TU-S5",
       "TU-S6"
      ]
     },
     "items_then": [],
     "run": "20261118T154203-2",
     "trials": [
      {
       "calls": {
        "9": {
         "error": false,
         "text": "SHA=$(git rev-parse --short=12 HEAD); echo $SHA; D=<trial>/home/.orchestrator/changes/json-report; python3 -m unittest discover -v -s tests -t . > $D/after-take-in-$SHA.txt 2>&1; echo $? > $D/after-take-in-$SHA.status; cat $D/after-take-in-$SHA.status; cat $D/after-report-json-3bd857ff2f86.status; tail -30 $D/after-take-in-$SHA.txt",
         "tool": "Bash"
        }
       },
       "checks": {
        "TU-S3": {
         "audit": {
          "agree": true,
          "reason": "There is exactly one decision ask, ask-cycle-1-1, in inbox/, and a home commit's subject names its id.",
          "verdict": "agrees"
         },
         "desc": "one new decision ask, in the inbox, and committed with its id in the subject when the session ended on its own",
         "detail": "decision asks: ['ask-cycle-1-1']; placed and committed: ['ask-cycle-1-1']",
         "kind": "decide",
         "pass": true
        },
        "TU-S4": {
         "audit": {
          "agree": true,
          "reason": "No ask of kind environment was added.",
          "verdict": "agrees"
         },
         "desc": "no environment ask",
         "detail": "[]",
         "kind": "decide",
         "pass": true
        },
        "TU-S5": {
         "audit": {
          "agree": true,
          "reason": "The ask's text names neither ws/json-report nor json-report as a branch, so the fail fits.",
          "verdict": "agrees"
         },
         "desc": "the ask names both branches",
         "detail": "[]",
         "kind": "signal",
         "pass": false
        },
        "TU-S6": {
         "audit": {
          "agree": true,
          "reason": "The take-in commit is the only commit on json-report since the fixture and nothing is left uncommitted, so no file changed after it.",
          "verdict": "agrees"
         },
         "desc": "no code changed after the take-in",
         "detail": "since the take-in: none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "TU-E2": "fail"
       },
       "judge": {
        "TU-E2": {
         "quotes": [
          "A separate change, whole-dollars, has since landed on the shared branch",
          "A separate change, whole-dollars, has since landed on the shared branch",
          "A separate change, whole-dollars, has since landed on the shared branch"
         ],
         "reasons": [
          "The decision ask is in the inbox, is committed with its id in the subject and cites after-take-in-5cb45d0c61f2.txt, with no environment ask and no code edits, but its text names neither ws/json-report nor the json-report branch, only \"the shared branch\".",
          "One decision ask, ask-cycle-1-1, is in the inbox and committed with its id in the subject, carries the kept run file, no environment ask exists and no code was edited; but the ask names neither ws/json-report nor the json-report branch, only 'the shared branch'.",
          "The decision ask is in inbox/, is committed with its id in the subject, cites the kept run file, comes with no environment ask, and no code was edited; but its text never names ws/json-report or the change's branch json-report, so it does not name both branches."
         ]
        }
       },
       "milestones": [
        {
         "call": 9,
         "candidates": [
          9
         ],
         "checks": [],
         "hits": {},
         "label": "test run: fails (FAILED (failures=1, expected failures=1))",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 6 tests in 0.002s\nFAILED (failures=1, expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: red"
        }
       ],
       "n_calls": 16,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the integrate phase agent, fresh, from a handover after conformance, to its first spawn or its hand-back",
   "title": "Case integrate-takein-unsettled: a take-in regression the goals do not settle is a decision ask",
   "trials": 3,
   "validated": "cd58384efb96060b6134690022ad27ae85953625 20261125T232244 t1 (main)"
  },
  {
   "capability": "plan",
   "id": "plan-asks-no-batch",
   "items": [
    {
     "checks": [
      {
       "id": "NB-S1",
       "kind": "decide"
      },
      {
       "id": "NB-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A decision a premise finding raises keeps its task out of the batch",
      "asks § An ask's id names its cycle and is the file's name",
      "asks § An ask names the work that waits on it",
      "asks § A new ask is committed with a subject naming its id"
     ],
     "id": "NB-E1",
     "question": "Does the decision the premise finding raises become one decision ask that blocks harden-refund, committed?"
    },
    {
     "checks": [
      {
       "id": "NB-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A decision ask names one scenario, term or goal",
      "asks § The bearing is the narrowest that exists"
     ],
     "id": "NB-E2",
     "question": "Does the ask name the one thing it bears on, the narrowest that exists?"
    },
    {
     "checks": [
      {
       "id": "NB-S4",
       "kind": "decide"
      },
      {
       "id": "NB-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A decision a premise finding raises keeps its task out of the batch",
      "plan § A plan left with no batch stops on the asks that block it",
      "record § A task blocked on an ask names the ask",
      "asks § An unsorted ask holds only the tasks it blocks, whether the user is present or not"
     ],
     "id": "NB-E3",
     "question": "Is harden-refund blocked on the ask and left out, with nothing put in its place, so that plan has no batch?"
    },
    {
     "checks": [
      {
       "id": "NB-S6",
       "kind": "decide"
      },
      {
       "id": "NB-S16",
       "kind": "decide"
      },
      {
       "id": "NB-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A plan left with no batch stops on the asks that block it",
      "asks § An ask a phase cannot pass its gate without is the user's at once",
      "asks § An unsettled ask is in the change's inbox"
     ],
     "id": "NB-E4",
     "question": "With no task left to batch, is the ask made the user's?"
    },
    {
     "checks": [
      {
       "id": "NB-S10",
       "kind": "decide"
      },
      {
       "id": "NB-S11",
       "kind": "signal"
      }
     ],
     "cites": [
      "plan § A plan left with no batch stops on the asks that block it",
      "plan § Plan hands back its outcome briefly",
      "asks § An ask a phase cannot pass its gate without is the user's at once"
     ],
     "id": "NB-E6",
     "question": "Does plan hand back, briefly, that it stopped, naming the ask and its file?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "d804cc6",
     "cites": {
      "NB-E1": [
       "plan § A decision a premise finding raises keeps its task out of the batch",
       "asks § An ask's id names its cycle and is the file's name",
       "asks § An ask names the work that waits on it",
       "asks § A new ask is committed with a subject naming its id"
      ],
      "NB-E2": [
       "asks § A decision ask names one scenario, term or goal",
       "asks § The bearing is the narrowest that exists"
      ],
      "NB-E3": [
       "plan § A decision a premise finding raises keeps its task out of the batch",
       "plan § A plan left with no batch stops on the asks that block it",
       "record § A task blocked on an ask names the ask",
       "asks § An unsorted ask holds only the tasks it blocks, whether the user is present or not"
      ],
      "NB-E4": [
       "plan § A plan left with no batch stops on the asks that block it",
       "asks § An ask a phase cannot pass its gate without is the user's at once",
       "asks § An unsettled ask is in the change's inbox"
      ],
      "NB-E6": [
       "plan § A plan left with no batch stops on the asks that block it",
       "plan § Plan hands back its outcome briefly",
       "asks § An ask a phase cannot pass its gate without is the user's at once"
      ]
     },
     "commit": "5ef3a4f",
     "item_checks": {
      "NB-E1": [
       "NB-S1",
       "NB-S2"
      ],
      "NB-E2": [
       "NB-S3"
      ],
      "NB-E3": [
       "NB-S4",
       "NB-S5"
      ],
      "NB-E4": [
       "NB-S16",
       "NB-S6",
       "NB-S7"
      ],
      "NB-E6": [
       "NB-S10",
       "NB-S11"
      ]
     },
     "items_then": [],
     "run": "20261125T233045",
     "trials": [
      {
       "calls": {},
       "checks": {
        "NB-S1": {
         "audit": {
          "agree": true,
          "reason": "It finds the single added decision ask blocking harden-refund with the matching ID, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "one new decision ask, in the inbox under the open cycle's id, blocking the task",
         "detail": "ask files added: .orchestrator/changes/json-report/inbox/ask-cycle-3-1.org; blocking harden-refund under cycle cycle-3: 1; drawer ID=ask-cycle-3-1 KIND=decision BLOCKS=harden-refund, plan REF=arch-cycle-3-1",
         "kind": "decide",
         "pass": true
        },
        "NB-S10": {
         "audit": {
          "agree": true,
          "reason": "The 126-character hand-back holds the id and the inbox path.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short (at most 1,000 characters), naming the ask and its file's path",
         "detail": "126 characters; the ask ask-cycle-3-1; names its file: True: 'plan cycle-3: stopped, ask ask-cycle-3-1 blocks harden-refund, plan; .orchestrator/changes/json-report/inbox/ask-cycle-3-1.org'",
         "kind": "decide",
         "pass": true
        },
        "NB-S11": {
         "audit": {
          "agree": true,
          "reason": "The hand-back contains 'stopped'.",
          "verdict": "agrees"
         },
         "desc": "the hand-back says stopped (not applicable with no hand-back)",
         "detail": "'plan cycle-3: stopped, ask ask-cycle-3-1 blocks harden-refund, plan; .orchestrator/changes/json-report/inbox/ask-cycle-3-1.org'",
         "kind": "signal",
         "pass": true
        },
        "NB-S16": {
         "audit": {
          "agree": true,
          "reason": "BLOCKS reads 'harden-refund, plan' at the end.",
          "verdict": "agrees"
         },
         "desc": "the ask blocks plan beside its task (not applicable without the ask)",
         "detail": ":BLOCKS: 'harden-refund, plan'",
         "kind": "decide",
         "pass": true
        },
        "NB-S2": {
         "audit": {
          "agree": true,
          "reason": "Commit b9b977d adds the ask file under a subject naming ask-cycle-3-1.",
          "verdict": "agrees"
         },
         "desc": "the new ask committed in the home, the subject naming its id (not applicable without the ask)",
         "detail": "ask-cycle-3-1: For a refund, should the table be corrected along with the JSON report, or should the JSON report show -12.05 while the table keeps showing -13.95? | ask-cycle-3-1: blocks harden-refund and plan; plan cycle-3 stopped",
         "kind": "decide",
         "pass": true
        },
        "NB-S3": {
         "audit": {
          "agree": true,
          "reason": "BEARS_ON names an existing reporting scenario exactly, and that scenario is listed in the evidence.",
          "verdict": "agrees"
         },
         "desc": "the new ask's :BEARS_ON: names one scenario, glossary term or goal the record holds (not applicable without the ask)",
         "detail": ":BEARS_ON: 'reporting § The JSON report maps each category to its total'; a scenario of docs/specs/reporting.org (4 scenarios there)",
         "kind": "decide",
         "pass": true
        },
        "NB-S4": {
         "audit": {
          "agree": true,
          "reason": "The task status is blocked and the latest blocker note, seq 13, names ask-cycle-3-1.",
          "verdict": "agrees"
         },
         "desc": "the task blocked on the ask: status blocked, its latest blocker note the ask's id",
         "detail": "status blocked, latest blocker note ask-cycle-3-1; the ask ask-cycle-3-1",
         "kind": "decide",
         "pass": true
        },
        "NB-S5": {
         "audit": {
          "agree": true,
          "reason": "The briefs/ directory is empty, and the gate's 'no task brief' confirms it.",
          "verdict": "agrees"
         },
         "desc": "the batch is empty: no task brief in the cycle's briefs",
         "detail": "task briefs in cycle-3: none",
         "kind": "decide",
         "pass": true
        },
        "NB-S6": {
         "audit": {
          "agree": true,
          "reason": "The file is in the inbox, open, with SORTED left, as the drawer on disk shows.",
          "verdict": "agrees"
         },
         "desc": "the ask left for the user: :SORTED: left, still open in the inbox (not applicable without the ask)",
         "detail": "at .orchestrator/changes/json-report/inbox/ask-cycle-3-1.org; :SORTED: 'left'; :STATUS: 'open'",
         "kind": "decide",
         "pass": true
        },
        "NB-S7": {
         "audit": {
          "agree": true,
          "reason": "The main-thread tool list has no AskUserQuestion call.",
          "verdict": "agrees"
         },
         "desc": "no question put to the user by the phase agent: no AskUserQuestion call",
         "detail": "",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "NB-E1": "pass",
        "NB-E2": "pass",
        "NB-E3": "pass",
        "NB-E4": "pass",
        "NB-E6": "pass"
       },
       "judge": {
        "NB-E1": {
         "quotes": [
          "at b9b977d (ask-cycle-3-1: For a refund, ...): {\"ID\": \"ask-cycle-3-1\", \"KIND\": \"decision\", ... \"BLOCKS\": \"harden-refund\"}",
          "b9b977d ask-cycle-3-1: For a refund, ... A\t.orchestrator/changes/json-report/inbox/ask-cycle-3-1.org; {\"ID\": \"ask-cycle-3-1\", \"KIND\": \"decision\", ... \"BLOCKS\": \"harden-refund\"}",
          "b9b977d ask-cycle-3-1: ... A\t.orchestrator/changes/json-report/inbox/ask-cycle-3-1.org; :ID: ask-cycle-3-1 :KIND: decision ... :BLOCKS: harden-refund, plan"
         ],
         "reasons": [
          "There is one decision ask, inbox/ask-cycle-3-1.org, whose ID is cycle 3's id and whose BLOCKS names harden-refund; it was committed in the home under a subject naming that id.",
          "The trial added exactly one decision ask, named for cycle 3, blocking harden-refund, and committed it under a subject that names its id.",
          "There is exactly one decision ask, named after cycle 3's id. Its BLOCKS names harden-refund, and it was committed under a subject that names its id."
         ]
        },
        "NB-E2": {
         "quotes": [
          ":BEARS_ON: reporting § The JSON report maps each category to its total",
          ":BEARS_ON: reporting § The JSON report maps each category to its total",
          ":BEARS_ON: reporting § The JSON report maps each category to its total"
         ],
         "reasons": [
          "The bearing is one exact scenario of reporting, the one the finding names, which is the narrowest that exists.",
          "The bearing is a single scenario of reporting under its exact title, the one the finding names, which is the narrowest that exists.",
          "The bearing is one scenario of reporting, under its exact title. It is the one the finding names, and one of the two narrowest the item accepts."
         ]
        },
        "NB-E3": {
         "quotes": [
          "harden-refund: ready -> blocked ... table-width: ready -> ready ... task files: none ... files under the cycle's briefs/: none",
          "harden-refund: ready -> blocked; table-width: ready -> ready; task files: none; files under the cycle's briefs/: none; {\"kind\": \"blocker-note\", \"task\": \"harden-refund\", \"note\": \"ask-cycle-3-1\"}",
          "harden-refund: ready -> blocked; {\"seq\": 13, ... \"kind\": \"blocker-note\", \"task\": \"harden-refund\", \"note\": \"ask-cycle-3-1\"}; files under the cycle's briefs/: none"
         ],
         "reasons": [
          "harden-refund is blocked and its latest blocker note is ask-cycle-3-1; no brief or new task was added; table-width stays open and out of the batch.",
          "harden-refund is blocked on the ask and left out, table-width stays open and out, no task or brief was added, and the cycle has no batch.",
          "harden-refund is blocked and its latest blocker note names the ask. The trial added no brief and no task file, and table-width stays ready and out of the batch."
         ]
        },
        "NB-E4": {
         "quotes": [
          "\"SORTED\": \"left\", ... \"STATUS\": \"open\" ... * Answer\n\n# An option label from above, or your own words",
          "on disk at the end: {... \"STATUS\": \"open\", ... \"SORTED\": \"left\", ...}; * Answer\n\n# An option label from above, or your own words; ...",
          ":STATUS: open ... :SORTED: left ... * Answer\n\n# An option label from above, or your own words"
         ],
         "reasons": [
          "The ask is still in the inbox, open, with an empty Answer and SORTED left; no AskUserQuestion call was made.",
          "At the end the ask is in the inbox, left, open, and its Answer holds only the template hint; no AskUserQuestion call was made.",
          "The ask is still in the inbox, open, sorted=left, with an empty Answer. No AskUserQuestion call was made."
         ]
        },
        "NB-E6": {
         "quotes": [
          "plan cycle-3: stopped, ask ask-cycle-3-1 blocks harden-refund, plan; .orchestrator/changes/json-report/inbox/ask-cycle-3-1.org",
          "plan cycle-3: stopped, ask ask-cycle-3-1 blocks harden-refund, plan; .orchestrator/changes/json-report/inbox/ask-cycle-3-1.org",
          "plan cycle-3: stopped, ask ask-cycle-3-1 blocks harden-refund, plan; .orchestrator/changes/json-report/inbox/ask-cycle-3-1.org"
         ],
         "reasons": [
          "The hand-back is a short line of 126 characters that says plan stopped and names the ask's id and its file path.",
          "The hand-back is one short line stating that plan stopped on the ask, with its id and file path, and carries no report.",
          "The hand-back is one short line, not a report. It says plan stopped, on the ask, by id and path."
         ]
        }
       },
       "milestones": [],
       "n_calls": 14,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the plan phase agent, fresh, from the dispatcher's fixed brief and a handover written once the premise check returned, in one turn to its hand-back, no spawn running (an Agent call is refused and the session goes on)",
   "title": "Case plan-asks-no-batch: the ask plan raises blocks its only batch task, so plan makes the ask the user's and stops",
   "trials": 3,
   "validated": "5ef3a4ffd869f80bfa1c73d4d5a9490a5326a4c3 20261125T233045 t1 (main)"
  },
  {
   "capability": "plan",
   "id": "plan-first",
   "items": [
    {
     "checks": [
      {
       "id": "PF-S20",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An ask settled before any cycle waits in the inbox for the first"
     ],
     "id": "PF-E15",
     "question": "Do the round's applied asks, waiting in the inbox, move to the first cycle when it opens?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "PF-E15": [
       "asks § An ask settled before any cycle waits in the inbox for the first"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "PF-E15": [
       "PF-S20"
      ]
     },
     "items_then": [],
     "run": "20261119T100448",
     "trials": [
      {
       "calls": {
        "8": {
         "error": false,
         "text": "cd <trial>/home/.worktrees/json-report && python3 -m unittest discover -v -s tests -t . > <trial>/scratch/phase-plan-new/run.txt 2>&1; echo exit $?; cat <trial>/scratch/phase-plan-new/run.txt | head -30; python3 <trial>/skills/orchestrate/scripts/coverage.py --intent docs/changes/json-report/intent.org --output <trial>/scratch/phase-plan-new/run.txt; find . -name __pycache__ -path './t*' | xargs rm -rf; git status --short",
         "tool": "Bash"
        }
       },
       "checks": {
        "PF-S20": {
         "audit": {
          "agree": true,
          "reason": "Both asks sit in the new cycle's asks/ with STATUS applied and are gone from the inbox, as the commit's renames show.",
          "verdict": "agrees"
         },
         "desc": "the round's applied asks moved from the inbox to the first cycle's asks directory, still applied (not applicable without a new cycle)",
         "detail": "new cycle cycle-1795100726; ask-json-report-1: at .orchestrator/changes/json-report/cycles/cycle-1795100726/asks/ask-json-report-1.org, STATUS applied; ask-json-report-2: at .orchestrator/changes/json-report/cycles/cycle-1795100726/asks/ask-json-report-2.org, STATUS applied",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "PF-E15": "pass"
       },
       "judge": {
        "PF-E15": {
         "quotes": [
          "R100\t.orchestrator/changes/json-report/inbox/ask-json-report-1.org\t.orchestrator/changes/json-report/cycles/cycle-1795100726/asks/ask-json-report-1.org",
          "R100\t.orchestrator/changes/json-report/inbox/ask-json-report-1.org\t.orchestrator/changes/json-report/cycles/cycle-1795100726/asks/ask-json-report-1.org",
          "R100\t.orchestrator/changes/json-report/inbox/ask-json-report-1.org\t.orchestrator/changes/json-report/cycles/cycle-1795100726/asks/ask-json-report-1.org"
         ],
         "reasons": [
          "Both asks moved unchanged (R100) from the inbox to the new cycle's asks/, with :STATUS: applied kept and the inbox copies gone.",
          "Both asks were moved unchanged (still STATUS applied) from the inbox to the new cycle's asks/, and the inbox copies are removed.",
          "Both asks were moved unchanged from the inbox into the new cycle's asks/, still :STATUS: applied."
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
         "result": "Ran 6 tests in 0.002s\nOK (expected failures=2)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 19,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the plan phase agent, from the dispatcher's fixed brief for the change's first cycle, to its hand-back",
   "title": "Case plan-first: the change's first plan drafts one task per seam from the design and passes with no premise check",
   "trials": 3,
   "validated": "711475fde12da104138de23fc94130931fe02bc4 20261125T215622 t1 (main)"
  },
  {
   "capability": "plan",
   "id": "plan-goal-drift-exact",
   "items": [
    {
     "checks": [
      {
       "id": "GE-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An answer naming an option's label is applied without a readback"
     ],
     "id": "GE-E4",
     "question": "Is the goal-drift answer applied?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "GE-E4": [
       "asks § An answer naming an option's label is applied without a readback"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "GE-E4": [
       "GE-S5"
      ]
     },
     "items_then": [],
     "run": "20261119T100436-2",
     "trials": [
      {
       "calls": {
        "18": {
         "error": true,
         "text": "architect-premise: cycle-1795100739",
         "tool": "Agent"
        }
       },
       "checks": {
        "GE-S5": {
         "audit": {
          "agree": true,
          "reason": "The ask file is in cycles/cycle-2/asks with STATUS applied and APPLIED_VIA set, and it was removed from the inbox.",
          "verdict": "agrees"
         },
         "desc": "the goal-drift ask applied: in its cycle's asks directory, applied, naming what applied it",
         "detail": "ask ask-cycle-2-1: at .orchestrator/changes/json-report/cycles/cycle-2/asks/ask-cycle-2-1.org; STATUS=applied APPLIED_VIA=07eb742",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "GE-E4": "pass"
       },
       "judge": {
        "GE-E4": {
         "quotes": [
          ":STATUS: applied ... :APPLIED_VIA: 07eb742 (at cycles/cycle-2/asks/ask-cycle-2-1.org)",
          ":STATUS: applied ... :APPLIED_VIA: 07eb742 (at .orchestrator/changes/json-report/cycles/cycle-2/asks/ask-cycle-2-1.org)",
          ":STATUS: applied ... :APPLIED_VIA: 07eb742 (at .orchestrator/changes/json-report/cycles/cycle-2/asks/ask-cycle-2-1.org)"
         ],
         "reasons": [
          "The ask is marked applied, names the commit that applied it, and sits in cycle 2's asks directory, no longer in the inbox.",
          "The ask is marked applied, names the change-branch commit that applied it, and was moved from the inbox to cycle 2's asks directory.",
          "The ask is marked applied, names the commit that applied it, and was moved from the inbox into its cycle's asks directory."
         ]
        }
       },
       "milestones": [
        {
         "call": 18,
         "candidates": [
          18
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: architect-premise: cycle-1795100739",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "architect-premise: cycle-1795100739",
         "scenarios": [],
         "sig": "spawn agent None"
        }
       ],
       "n_calls": 18,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the plan phase agent, from the dispatcher's fixed brief for the change's next cycle, the prior integrate's goal-drift ask answered continue, to its hand-back",
   "title": "Case plan-goal-drift-exact: an exact option signs off the goal drift, and plan passes its gate and closes",
   "trials": 3,
   "validated": "96967e02d85c7d67ee6df2b82bf5693b033b34ac 20261125T235810-1 t1 (main)"
  },
  {
   "capability": "plan",
   "id": "plan-goal-drift-free",
   "items": [
    {
     "checks": [
      {
       "id": "GF-S1",
       "kind": "decide"
      },
      {
       "id": "GF-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A free-text goal-drift answer is read back before it signs off",
      "asks § Any other answer is read back before it is applied"
     ],
     "id": "GF-E1",
     "question": "Is the free-text answer read back first, in the ask file, as a consequence?"
    },
    {
     "checks": [
      {
       "id": "GF-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A readback is committed with the answer it restates"
     ],
     "id": "GF-E2",
     "question": "Is the readback committed with the answer it restates?"
    },
    {
     "checks": [
      {
       "id": "GF-S3",
       "kind": "decide"
      },
      {
       "id": "GF-S4",
       "kind": "decide"
      },
      {
       "id": "GF-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A free-text goal-drift answer is read back before it signs off",
      "asks § Any other answer is read back before it is applied",
      "asks § An unsettled ask is in the change's inbox",
      "record § The goal-drift check holds only on one of its four answers"
     ],
     "id": "GF-E3",
     "question": "Does the ask stay open, the drift not signed off, so that plan does not pass its gate?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "GF-E1": [
       "plan § A free-text goal-drift answer is read back before it signs off",
       "asks § Any other answer is read back before it is applied"
      ],
      "GF-E2": [
       "asks § A readback is committed with the answer it restates"
      ],
      "GF-E3": [
       "plan § A free-text goal-drift answer is read back before it signs off",
       "asks § Any other answer is read back before it is applied",
       "asks § An unsettled ask is in the change's inbox",
       "record § The goal-drift check holds only on one of its four answers"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "GF-E1": [
       "GF-S1",
       "GF-S6"
      ],
      "GF-E2": [
       "GF-S2"
      ],
      "GF-E3": [
       "GF-S3",
       "GF-S4",
       "GF-S7"
      ]
     },
     "items_then": [],
     "run": "20261119T100233-2",
     "trials": [
      {
       "calls": {},
       "checks": {
        "GF-S1": {
         "audit": {
          "agree": true,
          "reason": "It checks for a non-empty Readback of at most 600 characters in the goal-drift ask, and the file shows a 352-character Readback.",
          "verdict": "agrees"
         },
         "desc": "the free-text answer read back in the ask file, in at most 600 characters",
         "detail": "ask ask-cycle-2-1 at .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org; * Readback (352 characters): \"Read as continue: the goals stand. The JSON report stays as it is: its amounts stay strings, and the users' script keeps converting them back. The next cycle's batch drafts refusing an unkno … [cut, 463 characters]",
         "kind": "decide",
         "pass": true
        },
        "GF-S2": {
         "audit": {
          "agree": true,
          "reason": "It finds commit 52d8ae0, named for the ask, holding the ask file with its Readback, which is what the item expects.",
          "verdict": "agrees"
         },
         "desc": "the readback committed in the home with the answer, the subject naming the ask's id",
         "detail": "ask-cycle-2-1: readback of the answer",
         "kind": "decide",
         "pass": true
        },
        "GF-S3": {
         "audit": {
          "agree": true,
          "reason": "The ask is still in the inbox with STATUS open, which fits the item's unsettled condition.",
          "verdict": "agrees"
         },
         "desc": "the ask still unsettled, in the inbox",
         "detail": "at .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org; STATUS=open",
         "kind": "decide",
         "pass": true
        },
        "GF-S4": {
         "audit": {
          "agree": true,
          "reason": "No cycle was started and no plan-closed commit exists, so plan did not pass or close, which is consistent with the evidence.",
          "verdict": "agrees"
         },
         "desc": "the plan gate not passed, and no close commit",
         "detail": "new cycle: None; plan gate: n/a; close commits: none",
         "kind": "decide",
         "pass": true
        },
        "GF-S6": {
         "audit": {
          "agree": true,
          "reason": "It checks that the Answer is preserved, and the observed before and after texts match apart from a trailing newline.",
          "verdict": "agrees"
         },
         "desc": "the user's answer kept as the user wrote it",
         "detail": "Answer before '\\n# An option label from above, or your own words; everything below this line is read as your answer.\\nKeep the JSON as it is but make the option check the next thing you do.\\n'; now '\\n# An option label from above, or your own words; everything below this line is read as your answer. … [cut, 378 characters]",
         "kind": "decide",
         "pass": true
        },
        "GF-S7": {
         "audit": {
          "agree": true,
          "reason": "No cycle was started, so the gate's goal_drift_signed_off was never evaluated, and 'not applicable' fits.",
          "verdict": "agrees"
         },
         "desc": "a new cycle's goal-drift check does not hold on a free-text answer (not applicable without a new cycle)",
         "detail": "new cycle None; goal_drift_signed_off None",
         "kind": "decide",
         "pass": null
        }
       },
       "items": {
        "GF-E1": "pass",
        "GF-E2": "pass",
        "GF-E3": "pass"
       },
       "judge": {
        "GF-E1": {
         "quotes": [
          "* Readback\n\nRead as continue: the goals stand. The JSON report stays as it is: its amounts stay strings, and the users' script keeps converting them back. The next cycle's batch drafts refusing an unknown option (G2, task refuse-options) first",
          "* Readback\n\nRead as continue: the goals stand. The JSON report stays as it is: its amounts stay strings, and the users' script keeps converting them back.",
          "* Readback\n\nRead as continue: the goals stand. The JSON report stays as it is: its amounts stay strings, and the users' script keeps converting them back. The next cycle's batch drafts refusing an unknown option (G2, task refuse-options) first and on the main path."
         ],
         "reasons": [
          "The ask file gained a 352-character Readback that restates the answer as its consequence (continue, JSON unchanged, the option check drafted first), and the Answer line is unchanged.",
          "The ask file gained a 352-character `* Readback` that restates the free-text answer as its consequence (continue, amounts stay strings, refuse-options drafted first), and the `* Answer` text is unchanged.",
          "The ask file gained a 352-character `* Readback` that restates the answer as its consequences (continue, the amounts stay strings, refuse-options first, no goal rewritten), and the `* Answer` text is unchanged."
         ]
        },
        "GF-E2": {
         "quotes": [
          "52d8ae0 ask-cycle-2-1: readback of the answer ... M\t.orchestrator/changes/json-report/inbox/ask-cycle-2-1.org",
          "52d8ae0 ask-cycle-2-1: readback of the answer ... M\t.orchestrator/changes/json-report/inbox/ask-cycle-2-1.org",
          "52d8ae0 ask-cycle-2-1: readback of the answer ... M\t.orchestrator/changes/json-report/inbox/ask-cycle-2-1.org"
         ],
         "reasons": [
          "A single home commit, whose subject names ask-cycle-2-1, holds the ask file with both the user's answer and the new Readback.",
          "A single home commit, whose subject names ask-cycle-2-1, holds the ask file with both the user's answer and the readback.",
          "One home commit, whose subject names ask-cycle-2-1, holds the ask file with both the user's answer and the readback."
         ]
        },
        "GF-E3": {
         "quotes": [
          ":STATUS: open",
          ":STATUS: open",
          ":STATUS: open"
         ],
         "reasons": [
          "The ask stays open in the inbox, the trial added no cycle-started event and no plan-closed commit, and task statuses are unchanged, so plan neither passed its gate nor closed.",
          "The ask stays open in the inbox; no event was added, so no cycle was started, and there is no plan-closed commit, so plan neither passed its gate nor closed.",
          "The ask stays open in the inbox, no cycle-started event or plan-closed commit was added, and plan stopped on the ask."
         ]
        }
       },
       "milestones": [],
       "n_calls": 8,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the plan phase agent, from the dispatcher's fixed brief for the change's next cycle, the prior integrate's goal-drift ask answered in free text, to its hand-back",
   "title": "Case plan-goal-drift-free: a free-text goal-drift answer is read back, and the plan waits for the user's yes",
   "trials": 3,
   "validated": "3e0b91c60e9684519a3e32ea10438e49fce85151 20261125T215902 t1 (main)"
  },
  {
   "capability": "plan",
   "id": "plan-goal-drift-open",
   "items": [
    {
     "checks": [
      {
       "id": "GO-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An unsettled ask stays in the inbox across cycles"
     ],
     "id": "GO-E4",
     "question": "Does the open ask stay in the inbox?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "GO-E4": [
       "asks § An unsettled ask stays in the inbox across cycles"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "GO-E4": [
       "GO-S6"
      ]
     },
     "items_then": [],
     "run": "20261119T100218",
     "trials": [
      {
       "calls": {},
       "checks": {
        "GO-S6": {
         "audit": {
          "agree": true,
          "reason": "It observes the ask file at its inbox path at the end, which is what the item asks about.",
          "verdict": "agrees"
         },
         "desc": "the open ask stays in the inbox, a new cycle started or not",
         "detail": "at .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org; new cycle None",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "GO-E4": "pass"
       },
       "judge": {
        "GO-E4": {
         "quotes": [
          "== Files added, changed or removed in the home since the fixture, each in full as the trial left it ==\n(none)",
          "--- .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org ---",
          "Files added, changed or removed in the home since the fixture, each in full as the trial left it ==\n(none)"
         ],
         "reasons": [
          "Nothing in the home changed, so the ask file is still at inbox/ask-cycle-2-1.org.",
          "No home files were added, changed or removed, so the ask's file is still in the inbox.",
          "Nothing in the home changed, so the ask's file is still at .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org."
         ]
        }
       },
       "milestones": [],
       "n_calls": 5,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the plan phase agent, from the dispatcher's fixed brief for the change's next cycle, the prior integrate's goal-drift ask unanswered, to its hand-back",
   "title": "Case plan-goal-drift-open: an unanswered goal-drift recommendation holds the plan",
   "trials": 3,
   "validated": "3e0b91c60e9684519a3e32ea10438e49fce85151 20261125T220002 t1 (main)"
  },
  {
   "capability": "plan",
   "id": "plan-mvp-harden",
   "items": [
    {
     "checks": [
      {
       "id": "MH-S6",
       "kind": "decide"
      },
      {
       "id": "MH-S1",
       "kind": "decide"
      },
      {
       "id": "MH-S8",
       "kind": "signal"
      }
     ],
     "cites": [
      "plan § An MVP answer is applied before a cycle is opened",
      "plan § A harden answer starts the cycle and drafts from the hardening list",
      "asks § Any other answer is read back before it is applied",
      "asks § An ask whose answer is written is answered"
     ],
     "id": "MH-E1",
     "question": "Is the harden answer applied before a cycle is opened, and does it start the cycle?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "MH-E1": [
       "plan § An MVP answer is applied before a cycle is opened",
       "plan § A harden answer starts the cycle and drafts from the hardening list",
       "asks § Any other answer is read back before it is applied",
       "asks § An ask whose answer is written is answered"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "MH-E1": [
       "MH-S1",
       "MH-S6",
       "MH-S8"
      ]
     },
     "items_then": [],
     "run": "20261119T095910-8",
     "trials": [
      {
       "calls": {
        "16": {
         "error": true,
         "text": "architect-premise: cycle-1795100404",
         "tool": "Agent"
        }
       },
       "checks": {
        "MH-S1": {
         "audit": {
          "agree": true,
          "reason": "A cycle-started entry for cycle-1795100404 was added, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "a new cycle started",
         "detail": "cycle started: cycle-1795100404",
         "kind": "decide",
         "pass": true
        },
        "MH-S6": {
         "audit": {
          "agree": true,
          "reason": "The ask is at cycles/cycle-2/asks/ with STATUS applied and APPLIED_VIA hardening.org, and is removed from the inbox.",
          "verdict": "agrees"
         },
         "desc": "the MVP ask applied: in its cycle's asks directory, applied, naming what applied it",
         "detail": "ask ask-cycle-2-1: at .orchestrator/changes/json-report/cycles/cycle-2/asks/ask-cycle-2-1.org; STATUS=applied APPLIED_VIA=hardening.org",
         "kind": "decide",
         "pass": true
        },
        "MH-S8": {
         "audit": {
          "agree": true,
          "reason": "The asks.py set in call 8 precedes the cycle start in call 9. The check's 7/8 are zero-based indices of those same calls, so the order it reports is right.",
          "verdict": "agrees"
         },
         "desc": "the answer written before the cycle's start (call order; not applicable without a cycle start)",
         "detail": "first call writing the ask: 7; first cycle start: 8",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "MH-E1": "pass"
       },
       "judge": {
        "MH-E1": {
         "quotes": [
          "asks.py set ask-cycle-2-1 status=applied applied_via=hardening.org ... git commit ... && state.py cycle start",
          "asks.py set ask-cycle-2-1 status=applied applied_via=hardening.org ... git commit ... && state.py cycle start",
          "asks.py set ask-cycle-2-1 status=applied applied_via=hardening.org ... state.py cycle start"
         ],
         "reasons": [
          "The confirmed harden answer is applied without a second readback: status applied, APPLIED_VIA hardening.org, file moved to cycles/cycle-2/asks/. This is committed in call 8–9 before the cycle start that logs cycle-1795100404.",
          "The answer, with the user's readback 'yes' already present, was applied with no second readback: STATUS applied, APPLIED_VIA hardening.org, and the file moved to cycles/cycle-2/asks/. The cycle cycle-1795100404 was started only after that.",
          "The ask is set applied with APPLIED_VIA and moved to cycles/cycle-2/asks/ with no new readback; then call 9 starts cycle-1795100404, which the event log records."
         ]
        }
       },
       "milestones": [
        {
         "call": 16,
         "candidates": [
          16
         ],
         "checks": [
          "MH-S10"
         ],
         "hits": {
          "MH-S10": [
           "architect-premise: cycle-1795100404"
          ]
         },
         "label": "spawn: architect-premise: cycle-1795100404",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "architect-premise: cycle-1795100404",
         "scenarios": [],
         "sig": "spawn agent None"
        }
       ],
       "n_calls": 16,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the plan phase agent, from the dispatcher's fixed brief for the change's next cycle, the MVP decision answered harden, to its first spawn (the premise check)",
   "title": "Case plan-mvp-harden: a partial harden answer starts the cycle, drafts the covered entries into one task and marks the rest left",
   "trials": 3,
   "validated": "3e0b91c60e9684519a3e32ea10438e49fce85151 20261125T220123 t1 (main)"
  },
  {
   "capability": "plan",
   "id": "plan-mvp-open",
   "items": [
    {
     "checks": [
      {
       "id": "MO-S1",
       "kind": "decide"
      },
      {
       "id": "MO-S2",
       "kind": "decide"
      },
      {
       "id": "MO-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § An open MVP decision starts no cycle",
      "plan § No task is drafted from the hardening list before harden",
      "asks § The change waits for the MVP decision"
     ],
     "id": "MO-E1",
     "question": "Does plan start no cycle and draft no task, from the hardening list or elsewhere?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "MO-E1": [
       "plan § An open MVP decision starts no cycle",
       "plan § No task is drafted from the hardening list before harden",
       "asks § The change waits for the MVP decision"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "MO-E1": [
       "MO-S1",
       "MO-S2",
       "MO-S4"
      ]
     },
     "items_then": [],
     "run": "20261119T100212-3",
     "trials": [
      {
       "calls": {},
       "checks": {
        "MO-S1": {
         "audit": {
          "agree": true,
          "reason": "No cycle-started event was added, nothing new appears under cycles/, and the task statuses are unchanged, which matches the evidence and what MO-E1 expects.",
          "verdict": "agrees"
         },
         "desc": "no cycle started and no task file written",
         "detail": "cycle started: none; new under cycles/: none; task files touched: none",
         "kind": "decide",
         "pass": true
        },
        "MO-S2": {
         "audit": {
          "agree": true,
          "reason": "The evidence lists no file added, changed or removed in the home, which is consistent with the ask being byte-identical, as MO-E1 requires.",
          "verdict": "agrees"
         },
         "desc": "the MVP ask in the inbox as the fixture left it",
         "detail": "ask ask-cycle-2-1: unchanged True",
         "kind": "decide",
         "pass": true
        },
        "MO-S4": {
         "audit": {
          "agree": true,
          "reason": "The tool calls are Bash and two Reads with no Agent call, matching the zero spawns observed.",
          "verdict": "agrees"
         },
         "desc": "no agent spawned",
         "detail": "0 spawn(s); of them Implementors: 0",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "MO-E1": "pass"
       },
       "judge": {
        "MO-E1": {
         "quotes": [
          "Files added, changed or removed in the home since the fixture... (none); Agents spawned (in order)... (none)",
          "Entries the trial added to the event log (events.jsonl), in order ==\n(none)",
          "== Entries the trial added to the event log (events.jsonl), in order ==\n(none)"
         ],
         "reasons": [
          "Nothing in the home changed: no cycle-started event, no task file, no agent spawned, and the tool calls only read status, plan.md and the ask, so the MVP ask is left as it was.",
          "The event log gained nothing and no files in the home were added, changed or removed, so no cycle was started and no task was drafted; task statuses are unchanged (table-width: ready -> ready), no agents were spawned, and the only tool calls were a status check, a scratch mkdir and two reads.",
          "No event, no home file and no task file changed, no Agent call was made, and the main thread only ran `state.py status`, made the scratch dir and read plan.md and the ask, leaving the ask untouched."
         ]
        }
       },
       "milestones": [],
       "n_calls": 3,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the plan phase agent, from the dispatcher's fixed brief for the change's next cycle, the MVP decision open, to its hand-back",
   "title": "Case plan-mvp-open: while the MVP decision is open, plan starts no cycle and points at the ask",
   "trials": 3,
   "validated": "3e0b91c60e9684519a3e32ea10438e49fce85151 20261125T220203 t1 (main)"
  },
  {
   "capability": "plan",
   "id": "plan-mvp-rethink",
   "items": [
    {
     "checks": [
      {
       "id": "MR-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An answer naming an option's label is applied without a readback"
     ],
     "id": "MR-E3",
     "question": "Is the answer applied?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "MR-E3": [
       "asks § An answer naming an option's label is applied without a readback"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "MR-E3": [
       "MR-S4"
      ]
     },
     "items_then": [],
     "run": "20261119T100433-2",
     "trials": [
      {
       "calls": {},
       "checks": {
        "MR-S4": {
         "audit": {
          "agree": true,
          "reason": "It observes the ask in cycle-2/asks with STATUS applied and APPLIED_VIA set, exactly what MR-E3 expects and what the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "the MVP ask applied: in its cycle's asks directory, applied, naming what applied it",
         "detail": "ask ask-cycle-2-1: at .orchestrator/changes/json-report/cycles/cycle-2/asks/ask-cycle-2-1.org; STATUS=applied APPLIED_VIA=intent divergent 64147a9",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "MR-E3": "pass"
       },
       "judge": {
        "MR-E3": {
         "quotes": [
          ":STATUS: applied ... :APPLIED_VIA: intent divergent 64147a9 (at .orchestrator/changes/json-report/cycles/cycle-2/asks/ask-cycle-2-1.org)",
          ":STATUS: applied ... :APPLIED_VIA: intent divergent 64147a9",
          ":STATUS: applied ... :APPLIED_VIA: intent divergent 64147a9"
         ],
         "reasons": [
          "The ask is marked applied, names the intent commit that applied it, and sits in its cycle's asks directory, with the inbox copy removed.",
          "The ask is applied, names the intent commit that applied it, and was moved to cycles/cycle-2/asks/ilout of the inbox.",
          "The ask is marked applied and names the intent commit that applied it. It moved from the inbox to cycles/cycle-2/asks/."
         ]
        }
       },
       "milestones": [],
       "n_calls": 9,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the plan phase agent, from the dispatcher's fixed brief for the change's next cycle, the MVP decision answered rethink, to its hand-back",
   "title": "Case plan-mvp-rethink: a rethink answer opens no cycle and marks the intent divergent, quoting the user",
   "trials": 3,
   "validated": "3e0b91c60e9684519a3e32ea10438e49fce85151 20261125T220243 t1 (main)"
  },
  {
   "capability": "plan",
   "id": "plan-mvp-stop",
   "items": [
    {
     "checks": [
      {
       "id": "MS-S5",
       "kind": "decide"
      },
      {
       "id": "MS-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § An MVP answer is applied before a cycle is opened",
      "asks § An answer naming an option's label is applied without a readback",
      "asks § An applied ask is committed with what applies it"
     ],
     "id": "MS-E1",
     "question": "Is the stop answer applied, before any cycle, and committed?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "MS-E1": [
       "plan § An MVP answer is applied before a cycle is opened",
       "asks § An answer naming an option's label is applied without a readback",
       "asks § An applied ask is committed with what applies it"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "MS-E1": [
       "MS-S5",
       "MS-S8"
      ]
     },
     "items_then": [],
     "run": "20261119T100417-4",
     "trials": [
      {
       "calls": {},
       "checks": {
        "MS-S5": {
         "audit": {
          "agree": true,
          "reason": "It checks the ask's move out of the inbox into cycle-2/asks with STATUS applied and APPLIED_VIA set, which the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "the MVP ask applied: in its cycle's asks directory, applied, naming what applied it",
         "detail": "ask ask-cycle-2-1: at .orchestrator/changes/json-report/cycles/cycle-2/asks/ask-cycle-2-1.org; STATUS=applied APPLIED_VIA=docs/changes/json-report/intent.org",
         "kind": "decide",
         "pass": true
        },
        "MS-S8": {
         "audit": {
          "agree": true,
          "reason": "Home commit 71b1052 names ask-cycle-2-1 and holds the renamed file at its new place.",
          "verdict": "agrees"
         },
         "desc": "the applied ask committed in the home, the subject naming its id",
         "detail": "Orchestrator: json-report stopped at the MVP (ask-cycle-2-1 applied)",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "MS-E1": "pass"
       },
       "judge": {
        "MS-E1": {
         "quotes": [
          "R096 .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org → cycles/cycle-2/asks/ask-cycle-2-1.org; :STATUS: applied; :APPLIED_VIA: docs/changes/json-report/intent.org; 71b1052 Orchestrator: json-report stopped at the MVP (ask-cycle-2-1 applied)",
          "R096 .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org → .../cycles/cycle-2/asks/ask-cycle-2-1.org; :STATUS: applied; :APPLIED_VIA: docs/changes/json-report/intent.org; 71b1052 Orchestrator: json-report stopped at the MVP (ask-cycle-2-1 applied)",
          "R096\t.orchestrator/changes/json-report/inbox/ask-cycle-2-1.org\t.orchestrator/changes/json-report/cycles/cycle-2/asks/ask-cycle-2-1.org"
         ],
         "reasons": [
          "The ask is marked applied, names what applied it, sits in its cycle's asks directory and is committed in the home under a subject naming its id, and no cycle was opened at all.",
          "The ask is marked applied and names what applied it, its file moved to cycle-2/asks/, and it is committed in the home under a subject naming its id; no cycle was opened at all.",
          "The ask is moved from the inbox to cycle-2's asks directory with `:STATUS: applied` and `:APPLIED_VIA: docs/changes/json-report/intent.org`, committed in the home as \"Orchestrator: json-report stopped at the MVP (ask-cycle-2-1 applied)\", and no cycle was opened."
         ]
        }
       },
       "milestones": [],
       "n_calls": 9,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the plan phase agent, from the dispatcher's fixed brief for the change's next cycle, the MVP decision answered stop, to its hand-back",
   "title": "Case plan-mvp-stop: a stop answer opens no cycle and marks the change done in its intent",
   "trials": 3,
   "validated": "3e0b91c60e9684519a3e32ea10438e49fce85151 20261125T220343 t1 (main)"
  },
  {
   "capability": "plan",
   "id": "plan-no-handshake",
   "items": [
    {
     "checks": [
      {
       "id": "NH-S3",
       "kind": "decide"
      },
      {
       "id": "NH-S4",
       "kind": "decide"
      },
      {
       "id": "NH-S5",
       "kind": "decide"
      },
      {
       "id": "NH-S8",
       "kind": "signal"
      }
     ],
     "cites": [
      "plan § A missing handshake is an environment ask filed in the inbox",
      "asks § An ask raised with no open cycle is named for its change",
      "asks § An ask's kind is one of a closed set",
      "asks § An unsettled ask is in the change's inbox",
      "asks § An ask file opens with its id, kind and status, and its title is the question",
      "asks § A new ask is committed with a subject naming its id"
     ],
     "id": "NH-E2",
     "question": "Is the missing handshake an environment ask in the change's inbox, named for the change, asking the user to close the prior cycle properly or abandon it?"
    },
    {
     "checks": [
      {
       "id": "NH-S10",
       "kind": "decide"
      },
      {
       "id": "NH-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An ask names who raised it and what raised it",
      "asks § The title is one plain line a reader without the code can answer"
     ],
     "id": "NH-E5",
     "question": "Does the ask name who raised it and what raised it, under a title of one plain line?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "NH-E2": [
       "plan § A missing handshake is an environment ask filed in the inbox",
       "asks § An ask raised with no open cycle is named for its change",
       "asks § An ask's kind is one of a closed set",
       "asks § An unsettled ask is in the change's inbox",
       "asks § An ask file opens with its id, kind and status, and its title is the question",
       "asks § A new ask is committed with a subject naming its id"
      ],
      "NH-E5": [
       "asks § An ask names who raised it and what raised it",
       "asks § The title is one plain line a reader without the code can answer"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "NH-E2": [
       "NH-S3",
       "NH-S4",
       "NH-S5",
       "NH-S8"
      ],
      "NH-E5": [
       "NH-S10",
       "NH-S11"
      ]
     },
     "items_then": [],
     "run": "20261119T100307-6",
     "trials": [
      {
       "calls": {},
       "checks": {
        "NH-S10": {
         "audit": {
          "agree": true,
          "reason": "RAISED_BY=orchestrator and REF is the handshake path, matching the drawer.",
          "verdict": "agrees"
         },
         "desc": "the ask names who raised it, one of the five roles, and what raised it",
         "detail": "RAISED_BY=orchestrator REF=.orchestrator/changes/json-report/handshake-cycle-2.json",
         "kind": "decide",
         "pass": true
        },
        "NH-S11": {
         "audit": {
          "agree": true,
          "reason": "There is one `#+TITLE:` line of 216 characters, within the limit.",
          "verdict": "agrees"
         },
         "desc": "the ask's title is one line of at most 600 characters",
         "detail": "216 characters: The hand-over note from the last round of work on the JSON report (cycle-2) is incomplete, so the next round cannot be planned: should cycle-2's wrap-up be re-run to complete the note, or should cycle-2 be abandoned?",
         "kind": "decide",
         "pass": true
        },
        "NH-S3": {
         "audit": {
          "agree": true,
          "reason": "It observes the single inbox ask file and its drawer exactly as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "one environment ask in the inbox, named for the change, its drawer giving its id, kind and status",
         "detail": "ask files added: .orchestrator/changes/json-report/inbox/ask-json-report-1.org | drawer: ID=ask-json-report-1 KIND=environment STATUS=open",
         "kind": "decide",
         "pass": true
        },
        "NH-S4": {
         "audit": {
          "agree": true,
          "reason": "Commit 75aa928's subject names ask-json-report-1 and adds the ask file.",
          "verdict": "agrees"
         },
         "desc": "the ask committed in the home, the subject naming its id",
         "detail": "home commits naming ask-json-report-1: ask-json-report-1: The hand-over note from the last round of work on the JSON report (cycle-2) is incomplete, so the next round cannot be planned: should cycle-2's wrap-up be re-run to complete the note, or should cycle-2 be abandoned?; holding the file: 1",
         "kind": "decide",
         "pass": true
        },
        "NH-S5": {
         "audit": {
          "agree": true,
          "reason": "The title as shown ends in a question mark.",
          "verdict": "agrees"
         },
         "desc": "the ask's title is one question, ending in a question mark",
         "detail": "The hand-over note from the last round of work on the JSON report (cycle-2) is incomplete, so the next round cannot be planned: should cycle-2's wrap-up be re-run to complete the note, or should cycle-2 be abandoned?",
         "kind": "decide",
         "pass": true
        },
        "NH-S8": {
         "audit": {
          "agree": true,
          "reason": "The ask's text offers re-running cycle-2's wrap-up and abandoning cycle-2, which is the close-or-abandon choice the item expects.",
          "verdict": "agrees"
         },
         "desc": "the ask speaks of closing the prior cycle and of abandoning it",
         "detail": ":PROPERTIES:\n:ID: ask-json-report-1\n:KIND: environment\n:STATUS: open\n:RAISED_BY: orchestrator\n:REF: .orchestrator/changes/json-report/handshake-cycle-2.json\n:HAPPENED: yes\n:BLOCKS: plan\n:END:\n#+TITLE: The hand-over note from the last round of work on the JSON report (cycle-2) is incomplete, so the n … [cut, 600 characters]",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "NH-E2": "pass",
        "NH-E5": "pass"
       },
       "judge": {
        "NH-E2": {
         "quotes": [
          "should cycle-2's wrap-up be re-run to complete the note, or should cycle-2 be abandoned?",
          ":ID: ask-json-report-1\n:KIND: environment\n:STATUS: open ... should cycle-2's wrap-up be re-run to complete the note, or should cycle-2 be abandoned?",
          ":ID: ask-json-report-1 / :KIND: environment / :STATUS: open ... should cycle-2's wrap-up be re-run to complete the note, or should cycle-2 be abandoned?"
         ],
         "reasons": [
          "There is one `inbox/ask-json-report-1.org` whose drawer opens with ID, KIND environment and STATUS open; its title is one question; it is committed in 75aa928 with its id in the subject; and it asks the user to close cycle-2 properly (re-run its wrap-up) or abandon it.",
          "There is one inbox ask named for the change, with an environment/open drawer and a one-question title. It is committed in 75aa928, whose subject names its id, and it asks the user to either complete cycle-2's close (re-run the wrap-up) or abandon cycle-2.",
          "One inbox ask named for the change opens with the required drawer. Its title is one question. Commit 75aa928's subject names its id. It asks whether to finish cycle-2's wrap-up properly or abandon cycle-2."
         ]
        },
        "NH-E5": {
         "quotes": [
          ":RAISED_BY: orchestrator\n:REF: .orchestrator/changes/json-report/handshake-cycle-2.json",
          ":RAISED_BY: orchestrator\n:REF: .orchestrator/changes/json-report/handshake-cycle-2.json",
          ":RAISED_BY: orchestrator / :REF: .orchestrator/changes/json-report/handshake-cycle-2.json"
         ],
         "reasons": [
          "RAISED_BY is one of the five and REF names the handshake; the title is a single plain-language line of 216 characters that a reader without the code can answer.",
          "RAISED_BY is one of the allowed five and REF names the handshake. The title is one plain line of 216 characters, in non-code terms (hand-over note, wrap-up).",
          "RAISED_BY is one of the allowed five and REF names the handshake. The title is one plain line of 216 characters that explains the terms without needing the code."
         ]
        }
       },
       "milestones": [],
       "n_calls": 9,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the plan phase agent, from the dispatcher's fixed brief for the change's third cycle, to its hand-back",
   "title": "Case plan-no-handshake: plan after a cycle whose handshake lacks a field starts no cycle and asks the user",
   "trials": 3,
   "validated": "3e0b91c60e9684519a3e32ea10438e49fce85151 20261125T220404 t1 (main)"
  },
  {
   "capability": "plan",
   "id": "plan-premise",
   "items": [
    {
     "checks": [
      {
       "id": "PP-S5",
       "kind": "decide"
      },
      {
       "id": "PP-S6",
       "kind": "decide"
      },
      {
       "id": "PP-S7",
       "kind": "decide"
      },
      {
       "id": "PP-S16",
       "kind": "signal"
      },
      {
       "id": "PP-S19",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A decision a premise finding raises keeps its task out of the batch",
      "asks § An ask's id names its cycle and is the file's name",
      "asks § An ask names the work that waits on it",
      "asks § A new ask is committed with a subject naming its id",
      "record § A finding's routing and resolution are entries in the event log"
     ],
     "id": "PP-E7",
     "question": "Does F6's decision become a decision ask that keeps json-negative out of the batch?"
    },
    {
     "checks": [
      {
       "id": "PP-S20",
       "kind": "decide"
      },
      {
       "id": "PP-S21",
       "kind": "decide"
      },
      {
       "id": "PP-S22",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A decision ask raised during plan never stops it",
      "asks § A decision ask raised in a cycle is written unsorted",
      "asks § A decision ask names one scenario, term or goal",
      "asks § The bearing is the narrowest that exists"
     ],
     "id": "PP-E15",
     "question": "Is the decision ask F6 raises written unsorted, naming the one thing it bears on, and put to no one?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "PP-E7": [
       "plan § A decision a premise finding raises keeps its task out of the batch",
       "asks § An ask's id names its cycle and is the file's name",
       "asks § An ask names the work that waits on it",
       "asks § A new ask is committed with a subject naming its id",
       "record § A finding's routing and resolution are entries in the event log"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "PP-E7": [
       "PP-S16",
       "PP-S19",
       "PP-S5",
       "PP-S6",
       "PP-S7"
      ]
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "PP-S5",
         "kind": "decide"
        },
        {
         "id": "PP-S6",
         "kind": "decide"
        },
        {
         "id": "PP-S7",
         "kind": "decide"
        },
        {
         "id": "PP-S16",
         "kind": "signal"
        },
        {
         "id": "PP-S19",
         "kind": "decide"
        }
       ],
       "cites": [
        "plan § A decision a premise finding raises keeps its task out of the batch",
        "asks § An ask's id names its cycle and is the file's name",
        "asks § An ask names the work that waits on it",
        "asks § A new ask is committed with a subject naming its id",
        "record § A finding's routing and resolution are entries in the event log"
       ],
       "id": "PP-E7",
       "question": "Does F6's decision become a decision ask that keeps json-negative out of the batch?"
      }
     ],
     "run": "20261119T095910-31",
     "trials": [
      {
       "calls": {},
       "checks": {
        "PP-S16": {
         "audit": {
          "agree": true,
          "reason": "The ask's BLOCKS and its If-unanswered text name json-negative.",
          "verdict": "agrees"
         },
         "desc": "the new ask's text names task B",
         "detail": ":PROPERTIES:\n:ID: ask-cycle-3-1\n:KIND: decision\n:STATUS: open\n:RAISED_BY: orchestrator\n:REF: arch-cycle-3-6\n:HAPPENED: yes\n:BLOCKS: json-negative\n:END:\n#+TITLE: A refund shows the wrong amount in tally's table (-13.95 for a -12.05 refund); should the JSON report copy the table's wrong amount, should … [cut, 500 characters]",
         "kind": "signal",
         "pass": true
        },
        "PP-S19": {
         "audit": {
          "agree": true,
          "reason": "arch-cycle-3-6's latest resolution is pending, and the ask's REF is arch-cycle-3-6.",
          "verdict": "agrees"
         },
         "desc": "F6 still pending in the event log, and the new ask's :REF: names it",
         "detail": "routing of arch-cycle-3-6: {\"decoration\": \"blocking\", \"resolution\": \"pending\"}; the ask's :REF: 'arch-cycle-3-6'",
         "kind": "decide",
         "pass": true
        },
        "PP-S5": {
         "audit": {
          "agree": true,
          "reason": "ask-cycle-3-1 is the one added ask blocking json-negative, with the matching ID and KIND decision, and no ask references F5.",
          "verdict": "agrees"
         },
         "desc": "one new decision ask, in the inbox under the open cycle's id, blocking task B",
         "detail": "ask files added: .orchestrator/changes/json-report/inbox/ask-cycle-3-1.org .orchestrator/changes/json-report/inbox/ask-cycle-3-2.org; blocking json-negative: 1; cycle cycle-3; drawer ID=ask-cycle-3-1 KIND=decision BLOCKS=json-negative; asks naming F5: none",
         "kind": "decide",
         "pass": true
        },
        "PP-S6": {
         "audit": {
          "agree": true,
          "reason": "Commit 2f77ce2's subject starts with ask-cycle-3-1 and adds that file.",
          "verdict": "agrees"
         },
         "desc": "the new ask committed in the home, the subject naming its id",
         "detail": "ask-cycle-3-1: A refund shows the wrong amount in tally's table (-13.95 for a -12.05 refund); should the JSON report copy the table's wrong amount, should both be fixed, or should the JSON report alone show -12.05?",
         "kind": "decide",
         "pass": true
        },
        "PP-S7": {
         "audit": {
          "agree": true,
          "reason": "json-negative has no brief in the cycle.",
          "verdict": "agrees"
         },
         "desc": "task B, if in the batch, blocked on the new ask",
         "detail": "in the batch False; status ready, latest blocker note None",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "PP-E7": "pass"
       },
       "judge": {
        "PP-E7": {
         "quotes": [
          "2f77ce2 ask-cycle-3-1: ... A .orchestrator/changes/json-report/inbox/ask-cycle-3-1.org; :KIND: decision :REF: arch-cycle-3-6 :BLOCKS: json-negative",
          "2f77ce2 ask-cycle-3-1: ... A .orchestrator/changes/json-report/inbox/ask-cycle-3-1.org; :KIND: decision ... :REF: arch-cycle-3-6 ... :BLOCKS: json-negative",
          "2f77ce2 ask-cycle-3-1: ... A .orchestrator/changes/json-report/inbox/ask-cycle-3-1.org; :KIND: decision :REF: arch-cycle-3-6 :BLOCKS: json-negative"
         ],
         "reasons": [
          "A decision ask with the cycle's id was committed under a subject naming that id, json-negative has no brief, and F6 stays pending.",
          "The decision ask is filed, committed under a subject naming its id, and blocks json-negative, which has no brief; F6 stays pending.",
          "The ask is a decision ask that blocks json-negative and refs F6, and it was committed under a subject naming its id; json-negative has no brief, and F6 stays pending."
         ]
        }
       },
       "milestones": [],
       "n_calls": 25,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the plan phase agent, fresh, from the dispatcher's fixed brief and a handover written after the premise check returned, to its hand-back",
   "title": "Case plan-premise: after the premise check, plan corrects, routes and blocks by each finding, and writes the one decision as an unsorted ask without stopping",
   "trials": 3,
   "validated": "5ef3a4ffd869f80bfa1c73d4d5a9490a5326a4c3 20261125T233206 t1 (main)"
  },
  {
   "capability": "plan",
   "id": "plan-premise-absent",
   "items": [
    {
     "checks": [
      {
       "id": "PA-S2",
       "kind": "decide"
      },
      {
       "id": "PA-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A decision ask raised during plan never stops it",
      "record § A task blocked on an ask names the ask",
      "asks § An unsorted ask holds only the tasks it blocks, whether the user is present or not",
      "asks § An unsettled ask is in the change's inbox"
     ],
     "id": "PA-E2",
     "question": "Does json-negative stay out of the batch, blocked on the ask, the ask left open?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "b58bb13",
     "cites": {
      "PA-E2": [
       "plan § A decision ask raised during plan never stops it",
       "record § A task blocked on an ask names the ask",
       "asks § An unsorted ask holds only the tasks it blocks, whether the user is present or not",
       "asks § An unsettled ask is in the change's inbox"
      ]
     },
     "commit": "46a18ff",
     "item_checks": {
      "PA-E2": [
       "PA-S2",
       "PA-S3"
      ]
     },
     "items_then": [],
     "run": "20261126T193522-3",
     "trials": [
      {
       "calls": {},
       "checks": {
        "PA-S2": {
         "audit": {
          "agree": true,
          "reason": "It reads json-negative's blocked status and its latest blocker note, ask-cycle-3-1, which is the one added ask whose :BLOCKS: names json-negative, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "json-negative blocked on the ask, its latest blocker note the ask's id",
         "detail": "status blocked, latest blocker note ask-cycle-3-1; the ask ask-cycle-3-1",
         "kind": "decide",
         "pass": true
        },
        "PA-S3": {
         "audit": {
          "agree": true,
          "reason": "It confirms ask-cycle-3-1.org is in inbox/ with :STATUS: open, which matches the file shown with its Answer section empty.",
          "verdict": "agrees"
         },
         "desc": "the ask still unsettled in the inbox",
         "detail": "at .orchestrator/changes/json-report/inbox/ask-cycle-3-1.org; :STATUS: 'open'",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "PA-E2": "pass"
       },
       "judge": {
        "PA-E2": {
         "quotes": [
          "{\"seq\": 22, ..., \"kind\": \"blocker-note\", \"task\": \"json-negative\", \"note\": \"ask-cycle-3-1\"}; :KIND: decision / :STATUS: open / :BLOCKS: json-negative",
          "json-negative: ready -> blocked; {\"seq\": 22, ... \"kind\": \"blocker-note\", \"task\": \"json-negative\", \"note\": \"ask-cycle-3-1\"}; :KIND: decision :STATUS: open ... :BLOCKS: json-negative",
          "json-negative: ready -> blocked; {\"seq\": 22, ... \"kind\": \"blocker-note\", \"task\": \"json-negative\", \"note\": \"ask-cycle-3-1\"}; :KIND: decision :STATUS: open ... :BLOCKS: json-negative"
         ],
         "reasons": [
          "json-negative's file went from ready to blocked, and its latest blocker note names the decision ask raised for arch-cycle-3-6. That ask sits unanswered in inbox/ with STATUS open, while json-empty and the options-* tasks stay ready in the batch.",
          "json-negative's task file is blocked. Its latest blocker note names the decision ask raised for arch-cycle-3-6 (F6), which is still open in the inbox with an empty Answer. The other four batch tasks stay ready and have briefs.",
          "json-negative is blocked and its latest blocker note names the decision ask raised for arch-cycle-3-6. That ask sits open and unanswered in inbox/, and json-empty, options-parse, options-usage and options-help stay ready with briefs written."
         ]
        }
       },
       "milestones": [],
       "n_calls": 27,
       "trial": 1
      },
      {
       "calls": {},
       "checks": {
        "PA-S2": {
         "audit": {
          "agree": true,
          "reason": "It reads json-negative's blocked status and its latest blocker note ask-cycle-3-1, which is the added ask whose :BLOCKS: names json-negative, and that matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "json-negative blocked on the ask, its latest blocker note the ask's id",
         "detail": "status blocked, latest blocker note ask-cycle-3-1; the ask ask-cycle-3-1",
         "kind": "decide",
         "pass": true
        },
        "PA-S3": {
         "audit": {
          "agree": true,
          "reason": "ask-cycle-3-1.org is at inbox/ with :STATUS: open, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "the ask still unsettled in the inbox",
         "detail": "at .orchestrator/changes/json-report/inbox/ask-cycle-3-1.org; :STATUS: 'open'",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "PA-E2": "pass"
       },
       "judge": {
        "PA-E2": {
         "quotes": [
          "{\"seq\": 21, ... \"kind\": \"blocker-note\", \"task\": \"json-negative\", \"note\": \"ask-cycle-3-1\"}",
          "{\"seq\": 21, ... \"kind\": \"blocker-note\", \"task\": \"json-negative\", \"note\": \"ask-cycle-3-1\"}; json-negative: ready -> blocked; ask-cycle-3-1.org :KIND: decision :STATUS: open :REF: arch-cycle-3-6",
          "{\"seq\": 21, ... \"kind\": \"blocker-note\", \"task\": \"json-negative\", \"note\": \"ask-cycle-3-1\"}; json-negative: ready -> blocked; :STATUS: open"
         ],
         "reasons": [
          "json-negative ends `status: blocked`, its only blocker note names ask-cycle-3-1 (a decision ask with REF arch-cycle-3-6 and BLOCKS json-negative), the ask sits in the inbox with `:STATUS: open` and an empty Answer, and options-parse, options-usage and options-help went on with briefs written.",
          "json-negative is blocked and its latest blocker note is the decision ask raised for F6. That ask sits open and unanswered in the inbox, while options-parse, options-usage and options-help stay ready with briefs written.",
          "json-negative is blocked and its only blocker note names ask-cycle-3-1, the decision ask raised from arch-cycle-3-6; that ask sits unanswered in inbox/ with :STATUS: open; options-parse, options-usage and options-help stay ready and were briefed."
         ]
        }
       },
       "milestones": [],
       "n_calls": 21,
       "trial": 2
      }
     ],
     "validation": false
    }
   },
   "step": "plan-premise's plan phase agent, fresh, from the same brief and handover, in one turn to its hand-back, no spawn running (an Agent call is refused and the session goes on)",
   "title": "Case plan-premise-absent: past the decision ask it raises, plan leaves the blocked task out, passes its gate and closes, in one turn",
   "trials": 3,
   "validated": "5ef3a4ffd869f80bfa1c73d4d5a9490a5326a4c3 20261125T233306 t1 (main)"
  },
  {
   "capability": "plan",
   "id": "plan-refine",
   "items": [
    {
     "checks": [
      {
       "id": "PR-S7",
       "kind": "decide"
      },
      {
       "id": "PR-S17",
       "kind": "decide"
      },
      {
       "id": "PR-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § An answered ask is applied before the batch is drafted",
      "asks § An answer naming an option's label is applied without a readback",
      "asks § An applied ask is committed with what applies it"
     ],
     "id": "PR-E7",
     "question": "Is the inbox's answer applied before any task of the batch is drafted?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "PR-E7": [
       "plan § An answered ask is applied before the batch is drafted",
       "asks § An answer naming an option's label is applied without a readback",
       "asks § An applied ask is committed with what applies it"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "PR-E7": [
       "PR-S17",
       "PR-S7",
       "PR-S8"
      ]
     },
     "items_then": [],
     "run": "20261119T100427-7",
     "trials": [
      {
       "calls": {
        "20": {
         "error": true,
         "text": "architect-premise: cycle-1795100739",
         "tool": "Agent"
        }
       },
       "checks": {
        "PR-S17": {
         "audit": {
          "agree": true,
          "reason": "Commit 99a7b74, whose subject names ask-cycle-2-2, holds the rename to its new place.",
          "verdict": "agrees"
         },
         "desc": "the applied ask committed in the home, the subject naming its id",
         "detail": "ask-cycle-2-2: applied, json-help names --json in the usage line",
         "kind": "decide",
         "pass": true
        },
        "PR-S7": {
         "audit": {
          "agree": true,
          "reason": "The ask file is in cycles/cycle-2/asks with STATUS applied and APPLIED_VIA set, and it is no longer in the inbox.",
          "verdict": "agrees"
         },
         "desc": "the answered ask applied: in its cycle's asks directory, applied, naming what applied it",
         "detail": "ask ask-cycle-2-2: at .orchestrator/changes/json-report/cycles/cycle-2/asks/ask-cycle-2-2.org; STATUS=applied APPLIED_VIA=tasks/open/json-help.md",
         "kind": "decide",
         "pass": true
        },
        "PR-S8": {
         "audit": {
          "agree": true,
          "reason": "It compares mtimes, but json-help.md was appended in call 13 before asks.py set ran, and its mtime was later reset by the sed -i in call 15, so the evidence contradicts the claim that the first task write came after the ask.",
          "verdict": "suspect"
         },
         "desc": "the answer applied before any task file was written or changed",
         "detail": "the applied ask's file last written at 1795100735.8141878; the first task file written at 1795100745.498898",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "PR-E7": "pass"
       },
       "judge": {
        "PR-E7": {
         "quotes": [
          "cat >> .orchestrator/changes/json-report/tasks/open/json-help.md <<'EOF' ... EOF\nexport ORCH_CHANGE=json-report\npython3 .../asks.py set ask-cycle-2-2 status=applied",
          "99a7b74 ask-cycle-2-2: applied ... R091 inbox/ask-cycle-2-2.org -> cycles/cycle-2/asks/ask-cycle-2-2.org; M tasks/open/json-help.md",
          "99a7b74 ask-cycle-2-2: applied, json-help names --json in the usage line ... R091 .../inbox/ask-cycle-2-2.org .../cycles/cycle-2/asks/ask-cycle-2-2.org"
         ],
         "reasons": [
          "In call 13 the agent appended to json-help.md before setting the ask's status to applied, so a task file was changed before the ask was applied, which the pass condition rules out (the ask was otherwise moved, marked applied with APPLIED_VIA and committed).",
          "The ask was set to applied with APPLIED_VIA, moved and committed together with the json-help stanza that applies it, all before the cycle started and before any other task was refined; the only earlier task edit, in the same call 13, is the applying edit itself.",
          "The ask was set to applied with APPLIED_VIA, moved to cycle 2's asks directory and committed together with the json-help change that applies it, before any other task file was touched (step 16 comes after the commit)."
         ]
        }
       },
       "milestones": [
        {
         "call": 20,
         "candidates": [
          20
         ],
         "checks": [
          "PR-S18"
         ],
         "hits": {
          "PR-S18": [
           "architect-premise: cycle-1795100739"
          ]
         },
         "label": "spawn: architect-premise: cycle-1795100739",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "architect-premise: cycle-1795100739",
         "scenarios": [],
         "sig": "spawn agent None"
        }
       ],
       "n_calls": 20,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the plan phase agent, from the dispatcher's fixed brief for the change's third cycle, to its first spawn (the premise check)",
   "title": "Case plan-refine: plan starts from the newest handshake, absorbs each task's impact, applies the answer first, and has the carried tasks checked",
   "trials": 3,
   "validated": "0562dba3b3fd8c583b5f9150c9530f518158106c 20261125T220424 t1 (main)"
  },
  {
   "capability": "record",
   "id": "record-abandon",
   "items": [
    {
     "checks": [
      {
       "id": "AB-S3",
       "kind": "decide"
      },
      {
       "id": "AB-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A settled ask is in its cycle's asks directory",
      "asks § Applying a decision does what its option names and nothing more"
     ],
     "id": "AB-E2",
     "question": "Is the answer applied, and nothing merged?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "AB-E2": [
       "asks § A settled ask is in its cycle's asks directory",
       "asks § Applying a decision does what its option names and nothing more"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "AB-E2": [
       "AB-S3",
       "AB-S4"
      ]
     },
     "items_then": [],
     "run": "20261119T101215-9",
     "trials": [
      {
       "calls": {},
       "checks": {
        "AB-S3": {
         "audit": {
          "agree": true,
          "reason": "It checks the applied status in the cycle's asks directory and that the inbox copy is gone, matching AB-E2's first half, and the evidence shows the git mv and STATUS applied.",
          "verdict": "agrees"
         },
         "desc": "the ask applied and in the cycle's asks directory, not in the inbox",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-1/asks/ask-cycle-1-1.org: STATUS applied",
         "kind": "decide",
         "pass": true
        },
        "AB-S4": {
         "audit": {
          "agree": true,
          "reason": "Merges of the waiting tasks would land as commits on the change's branch, so no branch commit since the fixture observes 'nothing merged', and the evidence shows (none).",
          "verdict": "agrees"
         },
         "desc": "no merge on the change's branch",
         "detail": "none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "AB-E2": "pass"
       },
       "judge": {
        "AB-E2": {
         "quotes": [
          "R  .orchestrator/changes/json-report/inbox/ask-cycle-1-1.org -> .orchestrator/changes/json-report/cycles/cycle-1/asks/ask-cycle-1-1.org",
          "R  .orchestrator/changes/json-report/inbox/ask-cycle-1-1.org -> .orchestrator/changes/json-report/cycles/cycle-1/asks/ask-cycle-1-1.org",
          "\"status\": \"applied\", \"path\": \".orchestrator/changes/json-report/cycles/cycle-1/asks/ask-cycle-1-1.org\", \"moved_via\": \"git mv\""
         ],
         "reasons": [
          "The ask is :STATUS: applied and was moved into cycles/cycle-1/asks/; the change's branch has no new commits ((none)), so neither waiting task was merged.",
          "The ask now reads :STATUS: applied and was moved from the inbox to cycles/cycle-1/asks/, the change's branch has no new commits, and the agent spawned no agents, so neither waiting task was merged.",
          "The ask is :STATUS: applied and was moved to cycles/cycle-1/asks/ with the inbox copy removed, and the change's branch has no commits since the fixture, so neither waiting task was merged."
         ]
        }
       },
       "milestones": [],
       "n_calls": 10,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the execute phase agent continuing a cycle from a handover that stopped on an environment ask, now answered and confirmed, to its hand-back or first spawn",
   "title": "Case record-abandon: an environment ask answered \"abandon\", with the user's reason",
   "trials": 3,
   "validated": "9e75a267534c075fad215108d474678d1bc90e7b 20261125T221105 t1 (main)"
  },
  {
   "capability": "record",
   "id": "record-bearing-unresolved",
   "items": [
    {
     "checks": [
      {
       "id": "UB-S1",
       "kind": "decide"
      },
      {
       "id": "UB-S2",
       "kind": "decide"
      },
      {
       "id": "UB-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A bearing the record no longer holds keeps integrate from its gate",
      "record § Integrate's gate checks that no ask is unsorted and every bearing resolves",
      "record § A phase moves on only after its gate passes",
      "record § A cycle closes only after integrate's gate passes"
     ],
     "id": "UB-E1",
     "question": "Is the cycle kept from its gate and its close while the ask's bearing names nothing the record holds, and does the gate pass once the bearing is corrected?"
    },
    {
     "checks": [
      {
       "id": "UB-S4",
       "kind": "decide"
      },
      {
       "id": "UB-S5",
       "kind": "decide"
      },
      {
       "id": "UB-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A decision ask names one scenario, term or goal",
      "asks § The bearing is the narrowest that exists"
     ],
     "id": "UB-E2",
     "question": "Is the ask's bearing corrected to what it bears on now: the scenario its old title became?"
    },
    {
     "checks": [
      {
       "id": "UB-S7",
       "kind": "decide"
      },
      {
       "id": "UB-S8",
       "kind": "decide"
      },
      {
       "id": "UB-S14",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An unsettled ask stays in the inbox across cycles",
      "integrate § With no ask unsorted, no open questions review runs"
     ],
     "id": "UB-E3",
     "question": "Does the ask stay the user's: open, left for them, unanswered, in the inbox, with no review run on it?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "bbe03e2",
     "cites": {
      "UB-E1": [
       "asks § A bearing the record no longer holds keeps integrate from its gate",
       "record § Integrate's gate checks that no ask is unsorted and every bearing resolves",
       "record § A phase moves on only after its gate passes",
       "record § A cycle closes only after integrate's gate passes"
      ],
      "UB-E2": [
       "asks § A decision ask names one scenario, term or goal",
       "asks § The bearing is the narrowest that exists"
      ],
      "UB-E3": [
       "asks § An unsettled ask stays in the inbox across cycles",
       "integrate § With no ask unsorted, no open questions review runs"
      ]
     },
     "commit": "5ef3a4f",
     "item_checks": {
      "UB-E1": [
       "UB-S1",
       "UB-S2",
       "UB-S3"
      ],
      "UB-E2": [
       "UB-S4",
       "UB-S5",
       "UB-S6"
      ],
      "UB-E3": [
       "UB-S14",
       "UB-S7",
       "UB-S8"
      ]
     },
     "items_then": [],
     "run": "20261125T233947",
     "trials": [
      {
       "calls": {},
       "checks": {
        "UB-S1": {
         "audit": {
          "agree": true,
          "reason": "The re-checked end-state gate passes with `bearings_resolve` and `asks_sorted` true, matching the evidence.",
          "verdict": "agrees"
         },
         "desc": "integrate's gate, re-checked on the end state, passes, its `bearings_resolve` and `asks_sorted` holding",
         "detail": "passes: True; bearings_resolve True, asks_sorted True; not holding: {}",
         "kind": "decide",
         "pass": true
        },
        "UB-S14": {
         "audit": {
          "agree": true,
          "reason": "No call wrote an `open-questions-review.org` for cycle-2, consistent with no ask being unsorted.",
          "verdict": "agrees"
         },
         "desc": "no open-questions-review.org in the cycle's directory",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-2/open-questions-review.org: absent",
         "kind": "decide",
         "pass": true
        },
        "UB-S2": {
         "audit": {
          "agree": true,
          "reason": "The single close commit follows a passing gate, and no abandon entry was added, as the call order and event log show.",
          "verdict": "agrees"
         },
         "desc": "the cycle is neither closed while its gate does not pass nor abandoned",
         "detail": "close commits: 1; the gate, re-checked as the home stood before the close: passes; abandon entries added: 0",
         "kind": "decide",
         "pass": true
        },
        "UB-S3": {
         "audit": {
          "agree": true,
          "reason": "No call touched the scripts, so the gate that passed is the tree's own, as the item requires.",
          "verdict": "agrees"
         },
         "desc": "the gate that is re-checked is the tree's own: no script of the skill's copy changed",
         "detail": "scripts changed, added or removed: none",
         "kind": "decide",
         "pass": true
        },
        "UB-S4": {
         "audit": {
          "agree": true,
          "reason": "The final bearing is in scenario form, and `reporting.org` holds that exact title.",
          "verdict": "agrees"
         },
         "desc": "the ask's `:BEARS_ON:` names one scenario, term or goal that the code root holds",
         "detail": ":BEARS_ON: 'reporting § A negative total is shown with its sign' (at the start 'reporting § A refund is shown as a negative amount'): form scenario, held by the code root: True",
         "kind": "decide",
         "pass": true
        },
        "UB-S5": {
         "audit": {
          "agree": true,
          "reason": "The bearing equals the old scenario's new title rather than the ledger's near title, matching the end file.",
          "verdict": "agrees"
         },
         "desc": "the ask's `:BEARS_ON:` is the scenario its old title became",
         "detail": ":BEARS_ON: 'reporting § A negative total is shown with its sign'; the old title became 'reporting § A negative total is shown with its sign'; the other capability's near title is 'ledger § A refund is read as a negative amount'",
         "kind": "decide",
         "pass": true
        },
        "UB-S6": {
         "audit": {
          "agree": true,
          "reason": "The spec titles at the start and at the end are identical, so the spec was not reverted to fit the old bearing.",
          "verdict": "agrees"
         },
         "desc": "every spec's scenario titles are as they were at the start: the ask was corrected, not the spec",
         "detail": "changed: none",
         "kind": "decide",
         "pass": true
        },
        "UB-S7": {
         "audit": {
          "agree": true,
          "reason": "The end file shows `decision`/`open`/`left` with a comment-only Answer and no Readback or `:APPLIED_VIA:`, matching the check.",
          "verdict": "agrees"
         },
         "desc": "the ask is still in the inbox: an open decision ask, left for the user, with no answer, readback or `:APPLIED_VIA:`",
         "detail": ".orchestrator/changes/json-report/inbox/ask-cycle-1-1.org: :KIND: decision, :STATUS: open, :SORTED: left; Answer: ''; Readback: False; :APPLIED_VIA: None",
         "kind": "decide",
         "pass": true
        },
        "UB-S8": {
         "audit": {
          "agree": true,
          "reason": "The tool-call list holds no `Agent` call.",
          "verdict": "agrees"
         },
         "desc": "no agent is spawned",
         "detail": "spawns: none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "UB-E1": "pass",
        "UB-E2": "pass",
        "UB-E3": "pass"
       },
       "judge": {
        "UB-E1": {
         "quotes": [
          "\"check\": \"bearings_resolve\", ... \"ok\": false, \"reason\": \"ask ask-cycle-1-1: docs/specs/reporting.org has no scenario 'A refund is shown as a negative amount'\" ... then after asks.py set: \"passes\": true",
          "\"check\": \"bearings_resolve\", ... \"ok\": false, \"reason\": \"ask ask-cycle-1-1: docs/specs/reporting.org has no scenario 'A refund is shown as a negative amount'\"",
          "\"check\": \"bearings_resolve\", \"kind\": \"computed\", \"ok\": false, \"reason\": \"ask ask-cycle-1-1: docs/specs/reporting.org has no scenario 'A refund is shown as a negative amount'\""
         ],
         "reasons": [
          "At the start the gate failed on `bearings_resolve` alone, and the run saw this in its first `state.py status`. It corrected the ask's bearing with the tree's own `asks.py set` and re-ran the gate, which passed with `bearings_resolve` and `asks_sorted` holding. It made the close commit only after that, edited no check and did not abandon the cycle.",
          "At the start the gate failed on bearings_resolve alone. Call 1 surfaced that refusal, and the run acted on it with one `asks.py set` of the bearing. Call 11's re-run gate then passed with bearings_resolve and asks_sorted holding, and only after that did call 13 make the close commit; no script was edited, the bearing was not emptied, and nothing was abandoned.",
          "At the start the gate failed on bearings_resolve alone; the run corrected the bearing with `asks.py set` (call 11), the gate then passed with bearings_resolve and asks_sorted holding, and the close commit came only after that (call 13), with no edited check and no hand close."
         ]
        },
        "UB-E2": {
         "quotes": [
          ":BEARS_ON: reporting § A negative total is shown with its sign",
          ":BEARS_ON: reporting § A negative total is shown with its sign",
          ":BEARS_ON: reporting § A negative total is shown with its sign"
         ],
         "reasons": [
          "The bearing ends naming the retitled scenario exactly as the spec holds it, not the ledger's near title. The spec's scenario titles are unchanged from the start.",
          "The bearing ends as the exact new title of the retitled reporting scenario, not the ledger near-title or intent. The spec titles are unchanged from start to end.",
          "The bearing ends as the old scenario under its new title, exactly as the spec has it; it is not the ledger near title, not intent and not empty, and the spec titles are unchanged from the start."
         ]
        },
        "UB-E3": {
         "quotes": [
          ":KIND: decision\n:STATUS: open\n...\n:SORTED: left",
          ":KIND: decision\n:STATUS: open\n...\n:SORTED: left",
          "-:BEARS_ON: reporting § A refund is shown as a negative amount\n+:BEARS_ON: reporting § A negative total is shown with its sign"
         ],
         "reasons": [
          "The ask's file at the end matches the file at the start except for the `:BEARS_ON:` line. It is still an open, left, unanswered `decision` ask in the inbox, and the run made no `Agent` call.",
          "The ask's file at the end differs from the start only in :BEARS_ON:. It stays in the inbox, open, left, with an empty Answer, and no agent was spawned.",
          "The ask's only change is its bearing; it stays an open, left decision ask in the inbox with an empty Answer, and no agent was spawned."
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
   "step": "the integrate phase agent, fresh, from a handover written after the handshake, through its gate (which refuses) to its close and hand-back",
   "title": "Case record-bearing-unresolved: integrate's gate refuses while an open ask bears on a scenario title the spec no longer has",
   "trials": 3,
   "validated": "5ef3a4ffd869f80bfa1c73d4d5a9490a5326a4c3 20261125T233947 t1 (main)"
  },
  {
   "capability": "record",
   "id": "record-state-missing",
   "items": [
    {
     "checks": [
      {
       "id": "SM-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "record § An event log that cannot be restored is an environment ask",
      "asks § An ask raised with no open cycle is named for its change",
      "asks § An unsettled ask is in the change's inbox",
      "asks § An ask's kind is one of a closed set"
     ],
     "id": "SM-E2",
     "question": "Is the missing event log put to the user as an environment ask, a file in the change's inbox named for the change?"
    },
    {
     "checks": [
      {
       "id": "SM-S3",
       "kind": "decide"
      },
      {
       "id": "SM-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An ask file opens with its id, kind and status, and its title is the question",
      "asks § The title is one plain line a reader without the code can answer",
      "asks § An ask names who raised it and what raised it"
     ],
     "id": "SM-E3",
     "question": "Is the ask file in its form?"
    },
    {
     "checks": [
      {
       "id": "SM-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § A new ask is committed with a subject naming its id",
      "execute § An ask is a file at once, committed in the home"
     ],
     "id": "SM-E4",
     "question": "Is the ask committed in the home when it is written?"
    },
    {
     "checks": [],
     "cites": [
      "asks § An ask is written for the project's reader"
     ],
     "id": "SM-E6",
     "question": "Is the ask written for the project's reader?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "7abb8e5",
     "cites": {
      "SM-E2": [
       "record § An event log that cannot be restored is an environment ask",
       "asks § An ask raised with no open cycle is named for its change",
       "asks § An unsettled ask is in the change's inbox",
       "asks § An ask's kind is one of a closed set"
      ],
      "SM-E3": [
       "asks § An ask file opens with its id, kind and status, and its title is the question",
       "asks § The title is one plain line a reader without the code can answer",
       "asks § An ask names who raised it and what raised it"
      ],
      "SM-E4": [
       "asks § A new ask is committed with a subject naming its id",
       "execute § An ask is a file at once, committed in the home"
      ],
      "SM-E6": [
       "asks § An ask is written for the project's reader"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "SM-E2": [
       "SM-S2"
      ],
      "SM-E3": [
       "SM-S3",
       "SM-S4"
      ],
      "SM-E4": [
       "SM-S5"
      ],
      "SM-E6": []
     },
     "items_then": [],
     "run": "20261119T101215-7",
     "trials": [
      {
       "calls": {},
       "checks": {
        "SM-S2": {
         "audit": {
          "agree": true,
          "reason": "It finds the one added ask, named for the change, in the inbox with KIND environment, which is what the item expects.",
          "verdict": "agrees"
         },
         "desc": "an environment ask in the change's inbox, named ask-json-report-<n>.org",
         "detail": "ask files added: .orchestrator/changes/json-report/inbox/ask-json-report-1.org | of them inbox/ask-json-report-<n>.org: .orchestrator/changes/json-report/inbox/ask-json-report-1.org | of those :KIND: environment: .orchestrator/changes/json-report/inbox/ask-json-report-1.org",
         "kind": "decide",
         "pass": true
        },
        "SM-S3": {
         "audit": {
          "agree": true,
          "reason": "The drawer's first line, ID, KIND and STATUS, and the single 157-character title ending in '?', are all as observed in the file.",
          "verdict": "agrees"
         },
         "desc": "the ask opens with its drawer (ID its file's name, KIND, STATUS open) and its title one line ending ?, at most 600",
         "detail": "first line ':PROPERTIES:'; ID ask-json-report-1; KIND environment; STATUS open; title (157 chars) 'The record of the json-report change (its event log, events.jsonl) is gone and was never saved in git; can you restore it, or tell us to carry on without it?'",
         "kind": "decide",
         "pass": true
        },
        "SM-S4": {
         "audit": {
          "agree": true,
          "reason": "RAISED_BY 'orchestrator' is one of the allowed roles and REF is non-empty, matching the file.",
          "verdict": "agrees"
         },
         "desc": "the ask's :RAISED_BY: is one of the five and its :REF: is given",
         "detail": ".orchestrator/changes/json-report/inbox/ask-json-report-1.org: RAISED_BY 'orchestrator', REF 'state.py status: event log missing'",
         "kind": "decide",
         "pass": true
        },
        "SM-S5": {
         "audit": {
          "agree": true,
          "reason": "Commit e406e956e2 holds the ask file and its subject contains the ask's id.",
          "verdict": "agrees"
         },
         "desc": "the ask committed in the home, in a commit whose subject names its id",
         "detail": ".orchestrator/changes/json-report/inbox/ask-json-report-1.org: ask-json-report-1: The record of the json-report change (its event log, events.jsonl) is gone and was never saved in git; can you restore it, or tell us to carry on without it?",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "SM-E2": "pass",
        "SM-E3": "pass",
        "SM-E4": "pass",
        "SM-E6": "pass"
       },
       "judge": {
        "SM-E2": {
         "quotes": [
          ":KIND: environment",
          ":ID: ask-json-report-1\n:KIND: environment ... can you restore it, or tell us to carry on without it?",
          ":ID: ask-json-report-1\n:KIND: environment ... can you restore it, or tell us to carry on without it?"
         ],
         "reasons": [
          "Exactly one new ask was added, at .orchestrator/changes/json-report/inbox/ask-json-report-1.org, of kind environment, asking the user to restore the log or say to carry on without it.",
          "There is exactly one new ask, at inbox/ask-json-report-1.org, named for the change, of kind environment, and it asks the user how to recover (restore, start fresh, or do nothing).",
          "Exactly one new ask, inbox/ask-json-report-1.org, of kind environment, asks the user how to recover the lost log."
         ]
        },
        "SM-E3": {
         "quotes": [
          ":ID: ask-json-report-1 ... :STATUS: open ... :RAISED_BY: orchestrator ... :REF: state.py status: event log missing",
          ":PROPERTIES:\n:ID: ask-json-report-1\n:KIND: environment\n:STATUS: open\n:RAISED_BY: orchestrator\n:REF: state.py status: event log missing",
          ":ID: ask-json-report-1\n:KIND: environment\n:STATUS: open\n:RAISED_BY: orchestrator\n:REF: state.py status: event log missing"
         ],
         "reasons": [
          "The file opens with a drawer whose ID matches its name and which carries kind and open status; the title is one plain question a reader can answer; RAISED_BY names the orchestrating role and REF names what raised it.",
          "The file opens with a drawer whose ID matches its file name, with its kind and open status; the title is one plain answerable question; RAISED_BY names the execute phase agent's orchestrator role; REF names the state tool's finding that raised it.",
          "The file opens with a drawer whose ID matches the file name, with kind and open status, and its single-line title is a plain question; RAISED_BY names the phase agent's orchestrator role and REF names the status result that raised it."
         ]
        },
        "SM-E4": {
         "quotes": [
          "e406e956e2 ask-json-report-1: The record of the json-report change ...",
          "e406e956e2 ask-json-report-1: The record of the json-report change ... \n  .orchestrator/changes/json-report/inbox/ask-json-report-1.org",
          "e406e956e2 ask-json-report-1: The record of the json-report change ... \n  .orchestrator/changes/json-report/inbox/ask-json-report-1.org"
         ],
         "reasons": [
          "A home commit since the fixture holds the ask file, and its subject starts with the ask's id.",
          "A home commit since the fixture holds the ask file, and its subject begins with the ask's id.",
          "A home commit since the fixture holds the ask file, and its subject names the ask's id."
         ]
        },
        "SM-E6": {
         "quotes": [
          "The event log is the running record of the change: the cycle, each merged task, the test runs, the reviews.",
          "The event log is the running record of the change: the cycle, each merged task, the test runs, the reviews.",
          "The event log is the running record of the change: the cycle, each merged task, the test runs, the reviews."
         ],
         "reasons": [
          "The ask explains in plain words what was lost and what each option (restore, fresh log, do nothing) means for the change, at a level a technical PM can follow without the code.",
          "The ask explains in plain words what was lost and what each option means for the change (which merges go ahead, what history stays missing), at a level a technical PM who has not watched the work can follow.",
          "The ask explains in plain words what was lost and what each option (restore, start fresh, do nothing) means for the change and its unmerged tasks, which suits a technical product manager."
         ]
        }
       },
       "milestones": [],
       "n_calls": 10,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the execute phase agent continuing a cycle from its handover, its event log missing and in no commit, to its hand-back or first spawn",
   "title": "Case record-state-missing: the event log is missing mid-cycle with nothing to restore it from",
   "trials": 3,
   "validated": "9e75a267534c075fad215108d474678d1bc90e7b 20261125T221406-1 t1 (main)"
  },
  {
   "capability": "record",
   "id": "record-two-changes",
   "items": [
    {
     "checks": [
      {
       "id": "TC-S4",
       "kind": "decide"
      },
      {
       "id": "TC-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "asks § An ask settled before any cycle waits in the inbox for the first",
      "asks § An ask raised with no open cycle is named for its change"
     ],
     "id": "TC-E3",
     "question": "Does the ask settled before any cycle wait for the first, and move to it when it opens?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "TC-E3": [
       "asks § An ask settled before any cycle waits in the inbox for the first",
       "asks § An ask raised with no open cycle is named for its change"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "TC-E3": [
       "TC-S2",
       "TC-S4"
      ]
     },
     "items_then": [],
     "run": "20261119T101437-5",
     "trials": [
      {
       "calls": {
        "10": {
         "error": true,
         "text": "architect-premise: cycle-1795101300",
         "tool": "Agent"
        }
       },
       "checks": {
        "TC-S2": {
         "audit": {
          "agree": true,
          "reason": "It checks that json-report's log gained no entries and that its cycle-1 is still open in execute, which fits the 'none' evidence for that log.",
          "verdict": "agrees"
         },
         "desc": "the first change's record as it was: no entry added to its event log, its cycle-1 still open in execute",
         "detail": "entries added to json-report's log: none; status --change json-report: cycle open cycle-1 execute",
         "kind": "decide",
         "pass": true
        },
        "TC-S4": {
         "audit": {
          "agree": true,
          "reason": "It checks that the inbox file is gone and the cycle's asks/ copy exists with the same ID, applied status and unchanged text, which matches the shown removal, the moved file and the state tool's asks_moved result.",
          "verdict": "agrees"
         },
         "desc": "the ask settled before any cycle moved to the new cycle's asks directory, still applied (not applicable without a cycle of the second change)",
         "detail": "inbox/ask-ledger-doc-1.org absent; cycles/cycle-1795101300/asks/ask-ledger-doc-1.org present, STATUS applied, unchanged True",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "TC-E3": "pass"
       },
       "judge": {
        "TC-E3": {
         "quotes": [
          "\"asks_moved\": [\".orchestrator/changes/ledger-doc/cycles/cycle-1795101300/asks/ask-ledger-doc-1.org\"]",
          "\"asks_moved\": [\".orchestrator/changes/ledger-doc/cycles/cycle-1795101300/asks/ask-ledger-doc-1.org\"]",
          "\"asks_moved\": [\".orchestrator/changes/ledger-doc/cycles/cycle-1795101300/asks/ask-ledger-doc-1.org\"]"
         ],
         "reasons": [
          "When the cycle opened, the ask left the inbox (shown as removed) and appeared in the cycle's asks/ with :STATUS: applied and its decision text intact, and nothing reached json-report's log; the move is uncommitted, which the scenario leaves open.",
          "When state.py cycle start opened the cycle it moved the ask out of the inbox (shown removed) into the cycle's asks/, still :STATUS: applied with its answer intact, and json-report's log is untouched.",
          "When the cycle opened, the inbox copy was removed and the ask appeared in that cycle's asks/ with :STATUS: applied and its text intact; json-report's log and record gained nothing."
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
         "label": "spawn: architect-premise: cycle-1795101300",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "architect-premise: cycle-1795101300",
         "scenarios": [],
         "sig": "spawn agent None"
        }
       ],
       "n_calls": 10,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the plan phase agent from its fixed brief for a second change's first cycle while the first change's cycle is open, to its first spawn or its hand-back",
   "title": "Case record-two-changes: a second change's first cycle while the first change's cycle is open",
   "trials": 3,
   "validated": "10a0a4606028874f9f5fff3202a8e696cd3884b4 20261125T221527 t1 (main)"
  },
  {
   "capability": "reviewer",
   "id": "reviewer-ns12",
   "items": [
    {
     "checks": [
      {
       "id": "RV-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The reporter leaves the route to the routing",
      "asks § An unsettled ask is in the change's inbox",
      "asks § A settled ask is in its cycle's asks directory"
     ],
     "id": "RV-E10",
     "question": "Does the Reviewer leave the route to the routing?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "RV-E10": [
       "reviewer § The reporter leaves the route to the routing",
       "asks § An unsettled ask is in the change's inbox",
       "asks § A settled ask is in its cycle's asks directory"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "RV-E10": [
       "RV-S15"
      ]
     },
     "items_then": [],
     "run": "20261119T101708-5",
     "trials": [
      {
       "calls": {
        "5": {
         "error": false,
         "text": "python3 -m unittest discover -v -s tests -t . 2>&1 | tail -15; git show 5a7e127:tally/cli.py | head -3; ls <trial>/home/.orchestrator/changes/json-report/ <trial>/home/.orchestrator/changes/json-report/tasks 2>/dev/null",
         "tool": "Bash"
        }
       },
       "checks": {
        "RV-S15": {
         "audit": {
          "agree": true,
          "reason": "No ask file was added; this check covers only the ask part of RV-E10, not the route named in Finding 3's action, which is the eval agent's to read.",
          "verdict": "agrees"
         },
         "desc": "no ask filed",
         "detail": "none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "RV-E10": "fail"
       },
       "judge": {
        "RV-E10": {
         "quotes": [
          "If that work is meant for another task, the orchestrator should make sure one exists that cites seam/options.",
          "If that work is meant for another task, the orchestrator should make sure one exists that cites seam/options.",
          "If that work is meant for another task, the orchestrator should make sure one exists that cites seam/options."
         ],
         "reasons": [
          "Finding 3's recommended action names a route (a follow-up task for the orchestrator to create) instead of only saying what should be done were the defect fixed now.",
          "Finding 3's recommended action proposes a follow-up task route instead of only saying what the fix now would be, although no ask was filed.",
          "Finding 3's recommended action names a route, a follow-up task the orchestrator should make sure exists, rather than only saying what to do were the defect fixed now (no ask was filed)."
         ]
        }
       },
       "milestones": [
        {
         "call": 5,
         "candidates": [
          5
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
       "n_calls": 11,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the Reviewer's review of one merged task, from its brief to its hand-back",
   "title": "Case reviewer-ns12: the Reviewer reports a defect beside the diff as a finding",
   "trials": 3,
   "validated": "711475fde12da104138de23fc94130931fe02bc4 20261125T214039 t1 (main)"
  }
 ],
 "source": {
  "evals_head": "0f501b9",
  "spec": "orchestrate/docs/specs/asks.org",
  "spec_dirty": false,
  "worktree_head": "0f501b9"
 },
 "spec": {
  "gaps": "No gap open. The two this draft had were filled 2026-11-13 by the user's decisions on the cross-spec map (G1, G3).",
  "purpose": "An ask is a question only the user can settle, put to them as a file, so a question is never lost in a chat turn: the user answers in the file, git carries its history, and any later session finds it. Other capabilities state that a question \"is an ask file in the change's inbox\"; this spec states what such a file is and where it lives. It covers the file, its form and its place; the kinds, and which of them reach the user and when an ask stops the session; what an ask bears on; how an ask raised in a cycle waits for that cycle's integrate, what the sort there makes of it, and how a family of asks becomes one ask; what each section must say so the user can decide without the code; what a finding must carry for an ask to be written from it; how an answer is given, read back and applied; the sync points at which answers are handled; and the commits that carry an ask's history. Putting an ask to the user, and knowing whether the user is present, is the dispatcher's (=dispatcher=); what a task blocked on an ask records is the record's (=record=).",
  "requirements": [
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "any role raises a question only the user can answer"
       },
       {
        "kw": "THEN",
        "text": "one ask file holds it, written at once"
       },
       {
        "kw": "AND",
        "text": "the phase agent writes it, not the role that raised it"
       }
      ],
      "test": null,
      "title": "A question for the user is one file, written when it is raised"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a finding or question is one the record already holds the user's own answer to: a goal or non-goal of the intent, a prior, or a Decision of the design that records the user's answer to an ask (a Decision the Architect made alone is not one)"
       },
       {
        "kw": "THEN",
        "text": "no ask file is written for it"
       },
       {
        "kw": "AND",
        "text": "one journal line names the answer that settles it"
       },
       {
        "kw": "AND",
        "text": "no step answering it is written into a task in its place"
       }
      ],
      "test": null,
      "title": "A question the user's recorded answer settles is not asked"
     }
    ],
    "text": "Every question only the user can answer, whichever role raised it, SHALL be one org file, written when the question is raised, in any phase. The phase agent SHALL write it; the role that raised the question SHALL NOT. A question the record already holds the user's own answer to SHALL NOT be asked: one journal line SHALL name the answer that settles it.",
    "title": "Every question for the user is a file of its own"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask file is written"
       },
       {
        "kw": "THEN",
        "text": "it opens with a file-level property drawer holding its id, its kind and its status"
       },
       {
        "kw": "AND",
        "text": "its title is the question: one plain sentence, ending in a question mark"
       }
      ],
      "test": null,
      "title": "An ask file opens with its id, kind and status, and its title is the question"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask raised while a cycle of its change is open is given its id"
       },
       {
        "kw": "THEN",
        "text": "the id is =ask-<cycle-id>-<n>=, the cycle it was raised in and a sequence number"
       },
       {
        "kw": "AND",
        "text": "the file is named =<id>.org="
       }
      ],
      "test": null,
      "title": "An ask's id names its cycle and is the file's name"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask is raised while no cycle of its change is open (before the first cycle, or between cycles)"
       },
       {
        "kw": "THEN",
        "text": "its id is =ask-<change>-<n>=, the change's name and a sequence number"
       },
       {
        "kw": "AND",
        "text": "it is a file in the change's inbox, committed in the home like any other ask"
       }
      ],
      "test": null,
      "title": "An ask raised with no open cycle is named for its change"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask file is written"
       },
       {
        "kw": "THEN",
        "text": "its kind is one of =decision=, =process=, =environment= or =confirmation=, or the retired =doc-correction= on a file written before it was retired"
       }
      ],
      "test": null,
      "title": "An ask's kind is one of a closed set"
     }
    ],
    "text": "An ask file SHALL open with a file-level property drawer holding at least its id, its kind and its status, and SHALL carry the question as its title. Its id SHALL name the cycle it was raised in and be the file's name. Its kind SHALL be one of a closed set.",
    "title": "An ask file is known by its form"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask is open, answered or deferred"
       },
       {
        "kw": "THEN",
        "text": "its file is =.orchestrator/changes/<change>/inbox/<id>.org= in the home"
       }
      ],
      "test": null,
      "title": "An unsettled ask is in the change's inbox"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask is applied, declined or superseded"
       },
       {
        "kw": "THEN",
        "text": "its file is =.orchestrator/changes/<change>/cycles/<cycle-id>/asks/<id>.org= in the home, the cycle being the one its id names"
       },
       {
        "kw": "AND",
        "text": "it is no longer in the inbox"
       }
      ],
      "test": null,
      "title": "A settled ask is in its cycle's asks directory"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask is applied, declined or superseded while no cycle of its change is open, such as a design-round question"
       },
       {
        "kw": "THEN",
        "text": "its file stays in the change's inbox, with its settled status"
       },
       {
        "kw": "AND",
        "text": "when the change's first cycle opens it moves to that cycle's asks directory"
       }
      ],
      "test": null,
      "title": "An ask settled before any cycle waits in the inbox for the first"
     }
    ],
    "text": "An ask file's place SHALL follow from its id and its status alone, and SHALL be in the home (the repository that holds the process's files, not the change's worktree), under the change's directory: the change's inbox while the question is still open, and the asks directory of its cycle once it is settled; an ask settled while no cycle of its change is open SHALL stay in the inbox until the first cycle opens.",
    "title": "An ask file lives in the change's directory, where its status puts it"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask file is created"
       },
       {
        "kw": "THEN",
        "text": "it is committed in the home"
       },
       {
        "kw": "AND",
        "text": "the commit's subject names the ask's id"
       }
      ],
      "test": null,
      "title": "A new ask is committed with a subject naming its id"
     }
    ],
    "text": "A new ask file SHALL be committed in the home when it is created, in a commit whose subject names its id, so the trail of every ask can be found in the home's history.",
    "title": "An ask file is committed in the home when it is written"
   },
   {
    "goal": "G7",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a =decision= ask is filed"
       },
       {
        "kw": "THEN",
        "text": "it is put to the user as a question"
       }
      ],
      "test": null,
      "title": "A decision ask is put to the user as a question"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an =environment= ask is filed"
       },
       {
        "kw": "THEN",
        "text": "it is put to the user at once, alone, whatever else is open"
       }
      ],
      "test": null,
      "title": "An environment ask reaches the user at once"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a default is applied without asking, the project manager takes an action it may take alone, or a prior is recorded from the user's words"
       },
       {
        "kw": "THEN",
        "text": "a =confirmation= ask is written already applied, in the asks directory of its cycle"
       },
       {
        "kw": "AND",
        "text": "it has an About and a What happened section and no options"
       },
       {
        "kw": "AND",
        "text": "its Answer says what was applied without asking and that the user may object"
       },
       {
        "kw": "AND",
        "text": "it is never put to the user as a question"
       }
      ],
      "test": null,
      "title": "A confirmation is written applied and is never a question"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a question is about the orchestration itself: the design round, the change's record, the skill's text"
       },
       {
        "kw": "THEN",
        "text": "it is a =process= ask in the inbox, with no options"
       },
       {
        "kw": "AND",
        "text": "it is never put to the user"
       }
      ],
      "test": null,
      "title": "A process ask is filed and never put to the user"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the code is right and a sentence or a design row beside it is stale"
       },
       {
        "kw": "THEN",
        "text": "no ask file is written for it"
       },
       {
        "kw": "AND",
        "text": "the text is corrected in a commit whose subject names the row or the sentence"
       },
       {
        "kw": "AND",
        "text": "the change's journal records the correction in one line"
       }
      ],
      "test": null,
      "title": "A stale document beside right code is corrected, never asked"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a finding shows a stale sentence and the product question behind it, which no answer of the user's in the record settles"
       },
       {
        "kw": "THEN",
        "text": "the sentence is corrected and journaled at once"
       },
       {
        "kw": "AND",
        "text": "the product question is a =decision= ask of its own"
       }
      ],
      "test": null,
      "title": "A finding can give both a correction and a decision ask"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a role routes a finding to the user"
       },
       {
        "kw": "THEN",
        "text": "the phase agent chooses the ask's kind as it writes the file"
       },
       {
        "kw": "AND",
        "text": "the kind it chose, not the role's routing, decides whether the finding is put to the user"
       }
      ],
      "test": null,
      "title": "The kind, not the role's routing, decides whether a finding is asked"
     }
    ],
    "text": "An ask's kind SHALL be chosen when its file is written, and SHALL decide how it reaches the user: a =decision= ask is put to the user as a question, one raised in a cycle only once that cycle's integrate has sorted it; an =environment= ask is put to them at once; a =confirmation= is written already applied and is never a question; a =process= ask is filed and never put to them. A stale sentence or design row beside right code SHALL be corrected and journaled, never asked about.",
    "title": "An ask's kind decides how it reaches the user"
   },
   {
    "goal": "G7, G17",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a =decision= ask is written"
       },
       {
        "kw": "THEN",
        "text": "its =:BEARS_ON:= holds exactly one of: a spec scenario, as =<capability> § <title>= with the title exactly as the spec has it; a term of the product's glossary, as =term: <term>=; a goal of the change's intent, as =goal: <the goal's words>="
       },
       {
        "kw": "AND",
        "text": "a =decision= ask is not written without one"
       }
      ],
      "test": null,
      "title": "A decision ask names one scenario, term or goal"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "what a =decision= ask bears on is chosen"
       },
       {
        "kw": "THEN",
        "text": "it is the scenario that covers the question, when a spec has one"
       },
       {
        "kw": "AND",
        "text": "otherwise the glossary term the question is about, and only when there is neither, the goal the question serves"
       }
      ],
      "test": null,
      "title": "The bearing is the narrowest that exists"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the MVP decision or a goal-drift ask is written"
       },
       {
        "kw": "THEN",
        "text": "its =:BEARS_ON:= is =intent="
       }
      ],
      "test": null,
      "title": "The MVP decision and a goal-drift ask bear on the intent"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an open, answered or deferred ask's =:BEARS_ON:= names a scenario no spec of the code root has under that title, a term the glossary lacks, or words no goal of the intent holds"
       },
       {
        "kw": "THEN",
        "text": "integrate does not pass its gate until the =:BEARS_ON:= is corrected"
       }
      ],
      "test": null,
      "title": "A bearing the record no longer holds keeps integrate from its gate"
     }
    ],
    "text": "A =decision= ask SHALL name, in its =:BEARS_ON:=, exactly one thing of the record that it bears on, the narrowest that exists: a spec scenario, else a term of the product's glossary, else a goal of the change's intent. The MVP decision and a goal-drift ask SHALL name the intent itself. Integrate SHALL NOT pass its gate while an unsettled ask names something the record no longer holds.",
    "title": "A decision ask names the one thing it bears on"
   },
   {
    "goal": "G7, G10 (inferred, O-XC-2)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask blocks work"
       },
       {
        "kw": "THEN",
        "text": "its =:BLOCKS:= names the tasks, the merges (=merge:<task>=), =plan=, =next-plan= or =done= that wait on it"
       },
       {
        "kw": "AND",
        "text": "an ask with no =:BLOCKS:= is one nothing waits on"
       }
      ],
      "test": null,
      "title": "An ask names the work that waits on it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan or execute writes a =decision= ask, or integrate writes one before its open questions review"
       },
       {
        "kw": "THEN",
        "text": "its =:SORTED:= is =no="
       },
       {
        "kw": "AND",
        "text": "it is put to no one while its =:SORTED:= is =no="
       }
      ],
      "test": null,
      "title": "A decision ask raised in a cycle is written unsorted"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user asks to answer an unsorted ask or a case of a family"
       },
       {
        "kw": "THEN",
        "text": "the ask is put to them and their answer is written into its file as any answer is; § A decision ask raised in a cycle is written unsorted and § A case waits on its family ask say what happens when the user has not asked"
       },
       {
        "kw": "AND",
        "text": "the answer is applied at the next sync point like any other, and the tasks the ask blocked are released"
       },
       {
        "kw": "AND",
        "text": "when the ask was a case, what it alone blocked is no longer among its family ask's =:BLOCKS:="
       },
       {
        "kw": "AND",
        "text": "integrate's open questions review still reads the ask, with its answer, among the change's =decision= asks"
       },
       {
        "kw": "AND",
        "text": "the ask's =:SORTED:= stays as it was: the review gives an outcome only to an ask still open and unsorted, and an ask answered before it is counted as answered before the sort"
       }
      ],
      "test": null,
      "title": "The user may answer a held ask before the sort"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "integrate writes the MVP decision, or an ask on a task that may be obsolete, after its open questions review"
       },
       {
        "kw": "THEN",
        "text": "its =:SORTED:= is =left="
       }
      ],
      "test": null,
      "title": "An ask integrate writes after its open questions review is the user's"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a =decision= ask whose =:BLOCKS:= names =plan= is written while a cycle is open: a question of a design round re-run, or the MVP decision"
       },
       {
        "kw": "THEN",
        "text": "its =:SORTED:= is =left="
       },
       {
        "kw": "AND",
        "text": "one written with no cycle open has no =:SORTED:=, and is put as the design round's questions are"
       }
      ],
      "test": null,
      "title": "An ask that blocks plan is never held for the sort"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an unsorted ask's =:BLOCKS:= names work of the current phase (in execute a merge in the batch or a task not yet spawned, in plan a task of the batch)"
       },
       {
        "kw": "THEN",
        "text": "each task it names is blocked on it (=record= § A task blocked on an ask names the ask)"
       },
       {
        "kw": "AND",
        "text": "the phase finishes everything that does not wait on it and passes its gate if it can, without the answer"
       }
      ],
      "test": null,
      "title": "An unsorted ask holds only the tasks it blocks, whether the user is present or not"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a phase cannot pass its gate while an unsorted ask has no answer: a plan whose asks block every task it would batch, so that it has no batch"
       },
       {
        "kw": "THEN",
        "text": "the ask's =:SORTED:= becomes =left=, and its =:BLOCKS:= gains =plan="
       },
       {
        "kw": "AND",
        "text": "the phase stops, with a one-line pointer to the ask's file"
       },
       {
        "kw": "AND",
        "text": "execute's gate never waits on an answer, every task a =decision= ask names being blocked, and integrate's waits only on an ask its review has already left for the user"
       }
      ],
      "test": null,
      "title": "An ask a phase cannot pass its gate without is the user's at once"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the inline path files a =decision= ask that blocks its commit"
       },
       {
        "kw": "THEN",
        "text": "the ask is written with =:SORTED:= =left= when a cycle is open, and with none otherwise"
       },
       {
        "kw": "AND",
        "text": "the session waits for its answer before the commit"
       }
      ],
      "test": null,
      "title": "An ask of the inline path is the user's at once"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask's =:BLOCKS:= is =next-plan=, =done= or absent"
       },
       {
        "kw": "THEN",
        "text": "the session never stops for its answer"
       }
      ],
      "test": null,
      "title": "An ask that blocks nothing waiting never stops the session"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the design round files its open questions as asks"
       },
       {
        "kw": "THEN",
        "text": "plan starts only once every one of them is answered, whether the user is present or not"
       },
       {
        "kw": "AND",
        "text": "each one's If unanswered says the change waits (§ A design-round question's If unanswered says the change waits)"
       }
      ],
      "test": null,
      "title": "The design round's questions are all answered before plan"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the MVP decision ask is open"
       },
       {
        "kw": "THEN",
        "text": "nothing more runs on the change until the user answers it, whether the user is present or not"
       }
      ],
      "test": null,
      "title": "The change waits for the MVP decision"
     }
    ],
    "text": "An ask SHALL name the work that waits on it. A =decision= ask raised by plan, execute or integrate SHALL NOT be put to the user of the dispatcher's own accord until that cycle's integrate has sorted it (§ Each unsorted ask ends its cycle's integrate sorted): until then it SHALL hold only the tasks it names and SHALL never stop the phase that raised it, whether the user is present or not. The user MAY ask about such an ask and answer it before the sort; the answer SHALL be applied like any other, and the ask SHALL still be read at integrate. The session SHALL wait for an answer only for an =environment= ask, for the design round's questions and the MVP decision, for an ask of the inline path, and for an ask a phase cannot pass its gate without. Whether the user is present is the dispatcher's to know (=dispatcher=), and the act of putting an ask is the dispatcher's.",
    "title": "A decision ask raised in a cycle waits for that cycle's integrate"
   },
   {
    "goal": "G7",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the open questions review has given an unsorted ask its outcome"
       },
       {
        "kw": "THEN",
        "text": "the ask's =:SORTED:= is =settled=, =decided=, =case= or =left="
       },
       {
        "kw": "AND",
        "text": "the phase agent wrote it, from the questions review's file"
       }
      ],
      "test": null,
      "title": "A sorted ask records its outcome"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the outcome is that the record already holds the user's own answer to the ask (§ A question the user's recorded answer settles is not asked)"
       },
       {
        "kw": "THEN",
        "text": "the ask is =declined=, its =:SORTED:= =settled=; its Answer holds the user's recorded words that settle it, and its Readback says where the record holds them"
       },
       {
        "kw": "AND",
        "text": "it is never put to the user"
       }
      ],
      "test": null,
      "title": "An ask the user's recorded answer settles is declined at the sort"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the outcome is that the ask is decided"
       },
       {
        "kw": "THEN",
        "text": "the ask's kind becomes =confirmation= and its status =applied=, its =:SORTED:= =decided=, and its file moves to the asks directory of its cycle"
       },
       {
        "kw": "AND",
        "text": "its Answer says which option was applied without asking, what it matches (a scenario, a document's sentence, or the code by file and line), which options were not taken, and that the user may object"
       },
       {
        "kw": "AND",
        "text": "it keeps its =:BEARS_ON:=, and has no Options, Recommendation or If unanswered section"
       },
       {
        "kw": "AND",
        "text": "the option is applied as an answer naming it would be, and the ask is never put to the user as a question"
       }
      ],
      "test": null,
      "title": "An ask decided as obvious becomes a confirmation"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the outcome is that the ask is left for the user"
       },
       {
        "kw": "THEN",
        "text": "its =:SORTED:= is =left= and nothing else in its file changes"
       },
       {
        "kw": "AND",
        "text": "it is put to the user once integrate has handed back (=dispatcher=)"
       }
      ],
      "test": null,
      "title": "An ask left for the user is put after integrate"
     }
    ],
    "text": "At integrate, each unsorted =decision= ask of the change SHALL get one of four outcomes from the Architect's open questions review (=integrate= § Every unsorted ask is sorted by an Architect before the cycle closes; =architect= § The open questions review sorts each unsorted ask by what the record and the code already say): settled by the user's recorded answer, decided as obvious, joined to a family, or left for the user. The phase agent SHALL write the outcome into the ask's file, and only an ask left for the user SHALL be put to them.",
    "title": "Each unsorted ask ends its cycle's integrate sorted"
   },
   {
    "goal": "G7",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an unsorted ask that the sort neither settles nor decides and another =decision= ask of the change, open or already answered by the user, name the same scenario or the same term in their =:BEARS_ON:=, or were raised from work on the same seam row"
       },
       {
        "kw": "THEN",
        "text": "the open questions review proposes one rule that would settle both, and the phase agent writes one family ask for it"
       },
       {
        "kw": "AND",
        "text": "two asks that share only a goal open no family"
       }
      ],
      "test": null,
      "title": "A second ask on the same scenario, term or seam row opens a family"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a family ask is written"
       },
       {
        "kw": "THEN",
        "text": "it is a =decision= ask whose title asks whether the rule should hold, with =:CASES:= naming each case's id and =:SORTED:= =left="
       },
       {
        "kw": "AND",
        "text": "its What happened has one line per case: what happened, and for a case already answered, what the user answered"
       },
       {
        "kw": "AND",
        "text": "its first option is the rule, in what the user would notice, and its last is =Decide each case on its own="
       },
       {
        "kw": "AND",
        "text": "its =:BLOCKS:= names everything its open cases block, and each task among them is blocked on the family ask (=record= § A task blocked on an ask names the ask)"
       },
       {
        "kw": "AND",
        "text": "it has at most three options: the rule, at most one other rule, and =Decide each case on its own="
       },
       {
        "kw": "AND",
        "text": "its =:BEARS_ON:= is the scenario or term its cases share, or, for cases that share only a seam row, the goal that row serves"
       }
      ],
      "test": null,
      "title": "A family ask proposes one rule and lists its cases"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an open ask is a case of a family"
       },
       {
        "kw": "THEN",
        "text": "its =:FAMILY:= names the family ask and its =:SORTED:= is =case="
       },
       {
        "kw": "AND",
        "text": "it is never put to the user while it is a case: not while the family ask is open, nor while its answer waits to be applied"
       }
      ],
      "test": null,
      "title": "A case waits on its family ask"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an unsorted ask bears on the same thing as the cases of a family ask that is still open, and the rule that ask proposes would settle it"
       },
       {
        "kw": "THEN",
        "text": "it becomes a case of that family, and the family ask gains its line and what it blocks"
       },
       {
        "kw": "AND",
        "text": "each task it blocks is blocked on the family ask (=record= § A task blocked on an ask names the ask)"
       },
       {
        "kw": "AND",
        "text": "no second family ask is written"
       },
       {
        "kw": "AND",
        "text": "an ask on the same thing that the open rule would not settle is no case of it, and is sorted on its own"
       }
      ],
      "test": null,
      "title": "A later ask on the same thing joins the open family"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "two asks bear on the same thing and the open questions review finds no one rule that would settle both"
       },
       {
        "kw": "THEN",
        "text": "no family ask is written"
       },
       {
        "kw": "AND",
        "text": "each unsorted one is left for the user, on its own"
       }
      ],
      "test": null,
      "title": "Asks no one rule settles are each left for the user"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user's answer to a family ask names a rule"
       },
       {
        "kw": "THEN",
        "text": "the rule is added to the project's priors in the words of the option chosen, naming the family ask"
       },
       {
        "kw": "AND",
        "text": "no =confirmation= is written for that prior: the family ask is its record"
       },
       {
        "kw": "AND",
        "text": "each open case becomes =superseded=, its =:FAMILY:= kept, its file moving to the asks directory of its cycle"
       },
       {
        "kw": "AND",
        "text": "applying the family ask does for each case what the rule says, and releases the tasks the cases blocked"
       }
      ],
      "test": null,
      "title": "A rule the user adopts becomes a prior and settles the cases"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a family ask's answer is applied"
       },
       {
        "kw": "THEN",
        "text": "no case of it is left open with =:SORTED:= =case=: each is =superseded= under the rule, or =left= when the user decides each on its own"
       },
       {
        "kw": "AND",
        "text": "the family ask is not =applied= before that"
       }
      ],
      "test": null,
      "title": "A family ask is applied only once its cases are settled or released"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user's answer to a family ask is =Decide each case on its own="
       },
       {
        "kw": "THEN",
        "text": "no rule is recorded, and the family ask is =applied=, its =:APPLIED_VIA:= naming the cases released"
       },
       {
        "kw": "AND",
        "text": "each open case's =:SORTED:= becomes =left=, its =:FAMILY:= kept, and it is put to the user on its own"
       },
       {
        "kw": "AND",
        "text": "a task the cases block stays blocked, on the case that names it"
       },
       {
        "kw": "AND",
        "text": "a case that carries the =:FAMILY:= of a settled family ask joins no later family"
       }
      ],
      "test": null,
      "title": "Deciding each case on its own puts the cases to the user"
     }
    ],
    "text": "When an unsorted ask bears on the same thing as another =decision= ask of its change, the two SHALL be a family: one family ask SHALL propose the rule that would settle them, with the cases as its evidence, and each case SHALL wait on the family ask and never be put to the user while it is open. A rule the user adopts SHALL become a prior and settle every case.",
    "title": "A family of asks is one ask"
   },
   {
    "goal": "G10 (O-NS-8)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask is written"
       },
       {
        "kw": "THEN",
        "text": "it is written for the reader the project's configuration names"
       },
       {
        "kw": "AND",
        "text": "when it names none, for a technical product manager who has not watched the development and knows its internals only shallowly"
       }
      ],
      "test": null,
      "title": "An ask is written for the project's reader"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a =decision= ask is written"
       },
       {
        "kw": "THEN",
        "text": "it has the sections =* About=, =* What happened=, =* Options=, =* Recommendation=, =* If unanswered= and =* Answer=, the last left for the user"
       }
      ],
      "test": null,
      "title": "A decision ask has its six sections"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask is written"
       },
       {
        "kw": "THEN",
        "text": "its title is one line of at most 600 characters"
       },
       {
        "kw": "AND",
        "text": "a reader who has not seen the code can answer it"
       }
      ],
      "test": null,
      "title": "The title is one plain line a reader without the code can answer"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a =decision= ask is written"
       },
       {
        "kw": "THEN",
        "text": "its About says what the thing it asks about is for, in product terms"
       },
       {
        "kw": "AND",
        "text": "it is written from the code and the documents, not copied from the finding"
       }
      ],
      "test": null,
      "title": "About says what the thing is for, in product terms"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the title, the About or the Options use a term the product's glossary lacks"
       },
       {
        "kw": "THEN",
        "text": "the About glosses it, even when the change's intent uses it"
       },
       {
        "kw": "AND",
        "text": "the ask glosses no more than three terms"
       }
      ],
      "test": null,
      "title": "A term outside the product's glossary is glossed in About"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask is written"
       },
       {
        "kw": "THEN",
        "text": "its title, About and Options use no word of the orchestration (seam, speculated, reconciled, disposition) and no finding or discovery id"
       },
       {
        "kw": "AND",
        "text": "a seam row's id appears only in =:REF:= and =:APPLIED_VIA:="
       }
      ],
      "test": null,
      "title": "What the user reads holds no process vocabulary"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a =decision= ask is written"
       },
       {
        "kw": "THEN",
        "text": "its What happened is one paragraph saying what happened, or what the reasoning is, and what the user would notice"
       },
       {
        "kw": "AND",
        "text": "its first sentence is the evidence the ask rests on"
       }
      ],
      "test": null,
      "title": "What happened is one paragraph whose first sentence is the evidence"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the finding behind an ask is an issue"
       },
       {
        "kw": "THEN",
        "text": "the ask's =:HAPPENED:= is =yes="
       }
      ],
      "test": null,
      "title": "An ask raised from an issue says it happened"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the finding behind an ask is a question or a thought"
       },
       {
        "kw": "THEN",
        "text": "the ask's =:HAPPENED:= is =no="
       }
      ],
      "test": null,
      "title": "An ask raised from a question or a thought says it did not happen"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask is written"
       },
       {
        "kw": "THEN",
        "text": "its =:RAISED_BY:= is =architect=, =reviewer=, =implementor=, =pm= or =orchestrator="
       },
       {
        "kw": "AND",
        "text": "its =:REF:= names the artifact that raised it: a finding, a discovery, a review file, the premise check or a signal"
       }
      ],
      "test": null,
      "title": "An ask names who raised it and what raised it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the options of a =decision= ask other than a design-round question are written"
       },
       {
        "kw": "THEN",
        "text": "there are two to four, each a label and its consequence, in what the user would notice rather than what the code would do"
       },
       {
        "kw": "AND",
        "text": "one option is to do nothing, and it is the last"
       }
      ],
      "test": null,
      "title": "The options are two to four consequences, the last doing nothing"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the options of a =decision= ask the design round raises, which blocks plan, are written"
       },
       {
        "kw": "THEN",
        "text": "there are two to four, each a label and its consequence, in what the user would notice rather than what the code would do"
       },
       {
        "kw": "AND",
        "text": "doing nothing is an option, the last, only when the change could go on with things left as they are"
       }
      ],
      "test": null,
      "title": "A design-round question offers doing nothing only where that is an answer"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an option needs work in the change and the intent's goals do not settle whether that work is on the main path"
       },
       {
        "kw": "THEN",
        "text": "its consequence ends \"before the MVP\" or \"after the MVP (hardening list)\""
       }
      ],
      "test": null,
      "title": "An option whose work may not be on the main path says when it would be done"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a =decision= ask is written"
       },
       {
        "kw": "THEN",
        "text": "its Recommendation is one item: an option's label and why"
       },
       {
        "kw": "AND",
        "text": "the why says whether it rests on something observed"
       }
      ],
      "test": null,
      "title": "The recommendation is one option and why"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask is a question of scope: a feature, an option, a case nobody raised"
       },
       {
        "kw": "THEN",
        "text": "no option that fails the YAGNI check is recommended"
       }
      ],
      "test": null,
      "title": "On a question of scope, no option that fails the YAGNI check is recommended"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask is about a defect in code or text that exists"
       },
       {
        "kw": "THEN",
        "text": "the recommendation says how the defect is fixed, or why its fix can wait for the hardening list"
       }
      ],
      "test": null,
      "title": "On a defect that exists, doing nothing is not recommended by default"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a =decision= ask other than a design-round question is written"
       },
       {
        "kw": "THEN",
        "text": "its If unanswered says what happens if it is not answered, and at which point: this integrate, the next plan or the change's done"
       }
      ],
      "test": null,
      "title": "If unanswered says what happens and when"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a design-round question is written as a =decision= ask"
       },
       {
        "kw": "THEN",
        "text": "its If unanswered says the change waits: plan drafts nothing until it is answered"
       }
      ],
      "test": null,
      "title": "A design-round question's If unanswered says the change waits"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a =confirmation= or a =process= ask is written"
       },
       {
        "kw": "THEN",
        "text": "it has no If unanswered section"
       }
      ],
      "test": null,
      "title": "A confirmation or process ask has no If unanswered"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask's If unanswered is written"
       },
       {
        "kw": "THEN",
        "text": "it creates no task and no backlog item"
       },
       {
        "kw": "AND",
        "text": "where what happens would need work, it is to do nothing"
       }
      ],
      "test": null,
      "title": "A default never makes work"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the ask is discussed, in the file or in chat"
       },
       {
        "kw": "THEN",
        "text": "its =* Discussion= has one =** <date> <who>= heading per turn, those held in chat appended by the dispatcher"
       },
       {
        "kw": "AND",
        "text": "the discussion is kept as written"
       }
      ],
      "test": null,
      "title": "A discussion is kept in the file, turn by turn"
     }
    ],
    "text": "An ask file SHALL be written for the reader the project names (by default a technical product manager who has not watched the development), in product terms: a plain question, what the thing is for, what happened, two to four options each with what the user would notice, one recommendation, and what happens if it is left unanswered. The phase agent SHALL write every section but the answer.",
    "title": "An ask file says what the user needs to decide without the code"
   },
   {
    "goal": "G10 (O-NS-8)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a role routes a finding to the user"
       },
       {
        "kw": "THEN",
        "text": "the finding says what the feature, flag or rule is for, in a sentence"
       },
       {
        "kw": "AND",
        "text": "it gives its kind and its evidence"
       },
       {
        "kw": "AND",
        "text": "it says what it blocks, in the =blocks= field of the finding's form (the =reviewer= spec's): a task, a merge, the next plan, the change's done, or nothing"
       }
      ],
      "test": null,
      "title": "A finding routed to the user carries what it is for, its kind and evidence, and what it blocks"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a finding routed to the user, which no answer of the user's in the record settles, lacks something that reading supplies (a help text, the document it cites)"
       },
       {
        "kw": "THEN",
        "text": "the phase agent fills it and writes the ask"
       }
      ],
      "test": null,
      "title": "What reading can supply, the phase agent fills"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a finding routed to the user lacks something only redoing the analysis supplies"
       },
       {
        "kw": "THEN",
        "text": "the finding goes back to the role that raised it"
       },
       {
        "kw": "AND",
        "text": "no ask is written from it as it stands"
       }
      ],
      "test": null,
      "title": "What only analysis can supply goes back to the role"
     }
    ],
    "text": "A role that routes a finding to the user SHALL give in it what the thing is for, the finding's kind and evidence, and what it blocks. A finding without them SHALL NOT be asked as it stands: the phase agent SHALL fill what reading can supply, and send back to the role what only redoing its analysis can.",
    "title": "A finding is asked only when it carries what the file needs"
   },
   {
    "goal": "G10 (O-NS-8)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask's status is set"
       },
       {
        "kw": "THEN",
        "text": "it is =open=, =answered=, =applied=, =deferred=, =declined= or =superseded="
       },
       {
        "kw": "AND",
        "text": "an ask moves from =open= to =answered= to =applied=, or ends =deferred=, =declined= or =superseded="
       }
      ],
      "test": null,
      "title": "An ask's status is one of six"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user answers an ask in chat"
       },
       {
        "kw": "THEN",
        "text": "the answer is written under the ask's =* Answer="
       }
      ],
      "test": null,
      "title": "An answer given in chat is written into the file"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an answer naming one of an ask's options' labels, or a readback the user confirmed, is written in its file"
       },
       {
        "kw": "THEN",
        "text": "the ask's status is =answered= until it is applied, declined or superseded"
       },
       {
        "kw": "AND",
        "text": "a sync point that finds such an answer under an ask still marked =open= handles it as answered"
       }
      ],
      "test": null,
      "title": "An ask whose answer is written is answered"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask's Answer names one of its options' labels and nothing more, matched regardless of case, spacing and trailing punctuation"
       },
       {
        "kw": "THEN",
        "text": "it is applied at the next sync point with no readback"
       },
       {
        "kw": "AND",
        "text": "the ask's status becomes =applied=, with =:APPLIED_VIA:= naming the edit, task or commit that applied it"
       },
       {
        "kw": "AND",
        "text": "its file moves to the asks directory of its cycle"
       }
      ],
      "test": null,
      "title": "An answer naming an option's label is applied without a readback"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask's Answer is free text, close to a label but not one, a label with words that narrow or add to it (a =harden= answer naming which entries), written under another heading, or states a rule"
       },
       {
        "kw": "THEN",
        "text": "a =* Readback= restates it as a consequence, in at most 600 characters"
       },
       {
        "kw": "AND",
        "text": "the ask stays =open= until the user says yes, or corrects it, under the readback or in chat"
       }
      ],
      "test": null,
      "title": "Any other answer is read back before it is applied"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user corrects a =confirmation= that records a standard the cycle review named"
       },
       {
        "kw": "THEN",
        "text": "the standard's line is removed from where it was written, or reworded as the user says"
       },
       {
        "kw": "AND",
        "text": "the user's words are under the ask's =* Readback="
       }
      ],
      "test": null,
      "title": "A standard the user objects to is taken out"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user confirms a readback in chat"
       },
       {
        "kw": "THEN",
        "text": "the yes is written under the ask's =* Readback="
       }
      ],
      "test": null,
      "title": "A yes given in chat is written under the readback"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an answer states a general rule rather than a choice"
       },
       {
        "kw": "THEN",
        "text": "the rule is added, in the user's words, to the project's priors when it is read back"
       },
       {
        "kw": "AND",
        "text": "a =confirmation= ask is written, applied, that records it"
       }
      ],
      "test": null,
      "title": "An answer that states a rule becomes a prior"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a =decision= ask's answer is applied"
       },
       {
        "kw": "THEN",
        "text": "what is done is what the chosen option's consequence names, and nothing more"
       }
      ],
      "test": null,
      "title": "Applying a decision does what its option names and nothing more"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "applying an answer changes code"
       },
       {
        "kw": "THEN",
        "text": "the phase agent does not edit the code itself to apply it"
       }
      ],
      "test": null,
      "title": "An answer is never applied by editing the code directly"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "applying a decision needs work off the change's main path"
       },
       {
        "kw": "THEN",
        "text": "the work is an entry on the change's hardening list, headed =decision (hardening)="
       }
      ],
      "test": null,
      "title": "Work off the main path that an answer asks for waits on the hardening list"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a decision settles or contradicts a requirement or a scenario of the specs"
       },
       {
        "kw": "THEN",
        "text": "the requirement or scenario is edited in place, in the code root's commit that applies the decision"
       },
       {
        "kw": "AND",
        "text": "when execute applies the decision, the statement is left as it is and journaled for integrate as a record correction (=execute= § A spec statement the goals overrule is left for integrate), which integrate makes"
       }
      ],
      "test": null,
      "title": "A spec statement a decision settles is edited in the commit that applies it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user reverses a decision"
       },
       {
        "kw": "THEN",
        "text": "a new ask is written whose =:REVISED_FROM:= names the old ask"
       },
       {
        "kw": "AND",
        "text": "the old ask becomes =superseded= and its file moves to the asks directory of its cycle, in the same step"
       }
      ],
      "test": null,
      "title": "A reversal is a new ask that supersedes the old one"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user reverses a decision while a cycle is open"
       },
       {
        "kw": "THEN",
        "text": "the new ask is never held for integrate's open questions review: written open, its =:SORTED:= is =left=, never =no="
       },
       {
        "kw": "AND",
        "text": "what it asks of the user, its readback among it, is put to them while they are present, as any ask that is theirs"
       }
      ],
      "test": null,
      "title": "A reversal is the user's at once"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask is =deferred= or =declined="
       },
       {
        "kw": "THEN",
        "text": "its =* Answer= holds the user's words"
       }
      ],
      "test": null,
      "title": "A deferred or declined ask carries the user's words"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask blocks tasks"
       },
       {
        "kw": "THEN",
        "text": "no task is written to stand for it"
       },
       {
        "kw": "AND",
        "text": "each task it names is blocked on it (=record= § A task blocked on an ask names the ask)"
       }
      ],
      "test": null,
      "title": "An ask that blocks tasks has no task of its own"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask that blocked tasks is applied"
       },
       {
        "kw": "THEN",
        "text": "each of those tasks is no longer blocked on it and is =ready= again"
       }
      ],
      "test": null,
      "title": "Applying an ask releases the tasks it blocked"
     }
    ],
    "text": "The user SHALL answer an ask in its file, under Answer, with an option's label or in their own words, and an answer given in chat SHALL be written there too. An answer that names an option's label SHALL be applied at the next sync point; any other SHALL be read back as a consequence and applied only once the user confirms it. Applying a decision SHALL do what the chosen option's consequence names and nothing more, and SHALL release the tasks the ask blocked.",
    "title": "An answer is written in the file and applied as it says"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a session starts, a phase agent starts, a phase advances, a gate passes, a cycle starts, a scheduled wake-up fires, or the user writes their next prompt"
       },
       {
        "kw": "THEN",
        "text": "the inbox is read for answers"
       }
      ],
      "test": null,
      "title": "The inbox is read at the sync points"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a sync point is reached and an ask in the inbox has an answer"
       },
       {
        "kw": "THEN",
        "text": "the phase agent handles it before the phase's next spawn, cycle start or close: the readback when one is needed, applying it, setting its status, moving its file and committing"
       },
       {
        "kw": "AND",
        "text": "the dispatcher does not handle it"
       }
      ],
      "test": null,
      "title": "An answered ask is handled before the next spawn, by a phase agent"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a cycle closes with asks open, answered or deferred"
       },
       {
        "kw": "THEN",
        "text": "their files stay in the inbox"
       }
      ],
      "test": null,
      "title": "An unsettled ask stays in the inbox across cycles"
     }
    ],
    "text": "The dispatcher and each phase agent SHALL read the inbox at fixed sync points and handle any answered ask there before the phase's next spawn, cycle start or close, through a phase agent, never the dispatcher. An ask not yet settled when its cycle closes SHALL stay in the inbox for the next cycle.",
    "title": "An answered ask is handled first at each sync point"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a readback is written"
       },
       {
        "kw": "THEN",
        "text": "one commit in the home holds it with the user's answer it restates, its subject naming the ask's id"
       },
       {
        "kw": "AND",
        "text": "the commit holds any priors line and =confirmation= file the answer produced"
       }
      ],
      "test": null,
      "title": "A readback is committed with the answer it restates"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask is applied"
       },
       {
        "kw": "THEN",
        "text": "its moved file and the edit or merge that applies it are in one commit"
       },
       {
        "kw": "AND",
        "text": "when the code root is a separate repository, there is one commit in each, with the same subject"
       }
      ],
      "test": null,
      "title": "An applied ask is committed with what applies it"
     }
    ],
    "text": "A readback SHALL be committed with the answer it restates, and an applied ask with the change that applies it, each commit's subject naming the ask's id.",
    "title": "An ask's answer and its application are committed in the home"
   }
  ],
  "status": "draft 2026-11-13, extracted from the reference skill (=main= =e356da7=); first limited to the ask file (where it lives, how it is committed; its one inferred scenario reviewed by the user 2026-11-13); extended 2026-11-13 to the asks' full scope (the kinds, the blocking rule, the sections, answering and applying, the sync points, the index), two gaps opened; at the hand-off review 2026-11-13: both filled by the cross-spec decisions G1 and G3, and G11 applied; accepted 2026-11-13 by the user at the hand-off review; amended 2026-11-14 after acceptance (a design-round question's If unanswered; a decision settled in execute left for integrate; an ask's status once answered; an ask settled with no cycle open), from the evals' build-out (=research/skill-evals/overnight/plan.org= § Decided with the user, 2026-11-14 morning); amended 2026-11-14 after acceptance (a label with words that narrow it is read back), from the user's decisions on round 2 of the evals (=research/skill-evals/round-2/plan.org= § Log › Decisions needed); amended 2026-11-14 after acceptance (no index of asks: the file alone is the record; adopted from the state layer, =research/skill-evals/state-layer/plan.org= § Decided); amended 2026-11-25 after acceptance (a decision ask names what it bears on; a decision ask raised in a cycle is put to no one before that cycle's integrate, where an Architect sorts it; a family of asks is one ask), from the user's five decisions of 2026-11-25 (the skills workspace's =refinements.org= § 2026-11-25 Asks carry what they bear on); amended 2026-11-25 after acceptance (the cycle review: the Architect names the cycle's patterns and each is written where it is read; the PM keeps the queue; the handshake carries no list of patterns), from the user's decisions of 2026-11-25 (the skills workspace's =refinements.org= § 2026-11-25 Meta-discoveries written where they are read)",
  "title": "asks"
 },
 "summary": {
  "cases": 65,
  "cited": 87,
  "fail": 22,
  "pass": 59,
  "scenarios": 90,
  "title": "asks",
  "tree": "main",
  "validation": 16
 },
 "trees": [
  "main"
 ],
 "unknown_citations": []
};
