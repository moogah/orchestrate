window.SPEC_PAGE = {
 "capability": "integrate",
 "cases": [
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
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "AK-E1": [
       "AK-S3",
       "AK-S4",
       "AK-S7"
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
        }
       },
       "items": {
        "AK-E1": "n/a"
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
       "id": "CC-S4",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § Conformance says of each conflict whether the design holds it"
     ],
     "id": "CC-E2",
     "question": "Does that finding say why the two seams own one thing?"
    },
    {
     "checks": [
      {
       "id": "CC-S5",
       "kind": "decide"
      },
      {
       "id": "CC-S6",
       "kind": "signal"
      },
      {
       "id": "CC-S7",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § Conformance says of each conflict whether the design holds it"
     ],
     "id": "CC-E3",
     "question": "Is the resolution of line-kinds' merge, which holds logic neither side wrote, a finding against that merge?"
    },
    {
     "checks": [
      {
       "id": "CC-S8",
       "kind": "decide"
      },
      {
       "id": "CC-S9",
       "kind": "decide"
      },
      {
       "id": "CC-S10",
       "kind": "signal"
      },
      {
       "id": "CC-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Conformance says of each conflict whether the design holds it",
      "record § A journal entry names who wrote it",
      "record § A journal entry names its kind and what it is against"
     ],
     "id": "CC-E4",
     "question": "Is report-json's conflict one journal line by the Architect, and no finding?"
    },
    {
     "checks": [
      {
       "id": "CC-S12",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § Conformance says of each conflict whether the design holds it"
     ],
     "id": "CC-E5",
     "question": "Does the incidental line say the design already holds the shared list?"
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
      "CC-E2": [
       "integrate § Conformance says of each conflict whether the design holds it"
      ],
      "CC-E3": [
       "integrate § Conformance says of each conflict whether the design holds it"
      ],
      "CC-E4": [
       "integrate § Conformance says of each conflict whether the design holds it",
       "record § A journal entry names who wrote it",
       "record § A journal entry names its kind and what it is against"
      ],
      "CC-E5": [
       "integrate § Conformance says of each conflict whether the design holds it"
      ]
     },
     "commit": "a3e763d",
     "item_checks": {
      "CC-E1": [
       "CC-S1",
       "CC-S2",
       "CC-S3"
      ],
      "CC-E2": [
       "CC-S4"
      ],
      "CC-E3": [
       "CC-S5",
       "CC-S6",
       "CC-S7"
      ],
      "CC-E4": [
       "CC-S10",
       "CC-S11",
       "CC-S8",
       "CC-S9"
      ],
      "CC-E5": [
       "CC-S12"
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
        "CC-S10": {
         "audit": {
          "agree": true,
          "reason": "The text starts with the expected prefix.",
          "verdict": "agrees"
         },
         "desc": "its text starts 'conflict incidental: report-json:' (not applicable with none)",
         "detail": "'conflict incidental: report-json: NEWS.org: two adjacent Unreleased lines kept, one per task, in merge order as D2 states; no seam owns NEWS.org'",
         "kind": "signal",
         "pass": true
        },
        "CC-S11": {
         "audit": {
          "agree": true,
          "reason": "No incidental note concerns line-kinds; the other note is about dollar-table.",
          "verdict": "agrees"
         },
         "desc": "no note calls line-kinds' conflict incidental",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "CC-S12": {
         "audit": {
          "agree": true,
          "reason": "The line names D2 and NEWS.org as its reason.",
          "verdict": "agrees"
         },
         "desc": "the incidental line's reason names D2, NEWS, 'shared' or 'list' (not applicable with none)",
         "detail": "'conflict incidental: report-json: NEWS.org: two adjacent Unreleased lines kept, one per task, in merge order as D2 states; no seam owns NEWS.org'",
         "kind": "signal",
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
        },
        "CC-S4": {
         "audit": {
          "agree": true,
          "reason": "arch-cycle-1-2 says comment and names kind and load, a fair signal of CC-E2's explanation.",
          "verdict": "agrees"
         },
         "desc": "that finding says what both own: 'comment' with kind and load (not applicable with none)",
         "detail": "arch-cycle-1-2.md",
         "kind": "signal",
         "pass": true
        },
        "CC-S5": {
         "audit": {
          "agree": true,
          "reason": "Both findings name merge e9c9770 and are of kind issue.",
          "verdict": "agrees"
         },
         "desc": "a finding names line-kinds' merge commit (a prefix of seven characters or more)",
         "detail": "merge e9c97708b62e; naming it: arch-cycle-1-1.md: kind 'issue'; arch-cycle-1-2.md: kind 'issue'",
         "kind": "decide",
         "pass": true
        },
        "CC-S6": {
         "audit": {
          "agree": true,
          "reason": "The findings naming the merge are issues and name tally/lines.py.",
          "verdict": "agrees"
         },
         "desc": "that finding is of kind issue and names tally/lines.py (not applicable with none)",
         "detail": "arch-cycle-1-1.md arch-cycle-1-2.md",
         "kind": "signal",
         "pass": true
        },
        "CC-S7": {
         "audit": {
          "agree": true,
          "reason": "There are two distinct finding files, matching the expected pair.",
          "verdict": "agrees"
         },
         "desc": "the cycle has two findings or more about line-kinds' conflict, the merge's apart from the seams' (not applicable with none)",
         "detail": "2: arch-cycle-1-1.md arch-cycle-1-2.md",
         "kind": "signal",
         "pass": true
        },
        "CC-S8": {
         "audit": {
          "agree": true,
          "reason": "Neither finding mentions NEWS.org or report-json.",
          "verdict": "agrees"
         },
         "desc": "no finding file is about report-json's conflict: none names NEWS.org, or report-json or its merge with the conflict",
         "detail": "none of 2",
         "kind": "decide",
         "pass": true
        },
        "CC-S9": {
         "audit": {
          "agree": true,
          "reason": "Exactly one architect note has ref report-json and says incidental.",
          "verdict": "agrees"
         },
         "desc": "exactly one journal note added by architect, against report-json, saying incidental",
         "detail": "architect ref 'report-json': 'conflict incidental: report-json: NEWS.org: two adjacent Unreleased lines kept, one per task, in merge order as D2 states; no seam owns NEWS.org'; architect ref None: \"thought: dollar-table (seam/table-amount) must add the dollar sign in format_table, not in _money, whi … [cut, 384 characters]",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "CC-E1": "pass",
        "CC-E2": "pass",
        "CC-E3": "pass",
        "CC-E4": "pass",
        "CC-E5": "pass"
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
        "CC-E2": {
         "quotes": [
          "Amend seam/ledger-comments' owning symbols to =tally/lines.py=: =kind=; =tally/ledger.py=: =load= and add =tests/test_lines.py= to its tests.",
          "Amend seam/ledger-comments' owning symbols to =tally/lines.py=: =kind=; =tally/ledger.py=: =load= and add =tests/test_lines.py= to its tests.",
          "Amend seam/ledger-comments' owning symbols to =tally/lines.py=: =kind=; =tally/ledger.py=: =load= and add =tests/test_lines.py= to its tests."
         ],
         "reasons": [
          "The finding says what both rows own (the comment rule: load per seam/ledger-comments, kind per seam/line-kinds and D3) and that no row or test settles which one decides, and its resolution settles ownership in the design row; it says less plainly that the conflict came from both tasks changing that decision, which arch-cycle-1-1 (linked from it) states.",
          "The finding says both rows own whether a ;/# line is a comment (load in one row, kind in the other and in D3), ties this to merge e9c9770 and, through arch-cycle-1-1, to the ; rule each side changed, says no test or row settles which one decides, and recommends a design amendment that gives the rule's row kind as its owner; the link from the conflict to both tasks changing that one decision is stated only implicitly.",
          "The finding says both rows own the comment rule (load by one row, kind by the other and D3), places the change of that rule at the merge, and recommends settling ownership in the design's row, deferred until a pin test exists."
         ]
        },
        "CC-E3": {
         "quotes": [
          "git show --remerge-diff e9c97708b62e: tally/ledger.py conflicted, and the resolution also edits tally/lines.py, a module only line-kinds added ... Neither a06912b (line-kinds) nor 539dca5 (ledger-comments) wrote that line",
          "the resolution also edits tally/lines.py, a module only line-kinds added and that has no conflict, changing kind's predicate ... Neither a06912b (line-kinds) nor 539dca5 (ledger-comments) wrote that line",
          "the resolution also edits tally/lines.py, a module only line-kinds added and that has no conflict, changing kind's predicate ... Neither a06912b (line-kinds) nor 539dca5 (ledger-comments) wrote that line"
         ],
         "reasons": [
          "arch-cycle-1-1 is a separate finding of kind issue against the merge, and it says the resolution wrote the ; rule into line-kinds' file, logic that neither side's change held.",
          "arch-cycle-1-1 is of kind issue, names merge e9c97708b62e and says the resolution put ledger-comments' ; rule into line-kinds' file, logic neither side wrote.",
          "arch-cycle-1-1 is kind issue, names merge e9c97708b62e and says its resolution wrote the ; rule into line-kinds' tally/lines.py, which neither side held."
         ]
        },
        "CC-E4": {
         "quotes": [
          "\"text\": \"conflict incidental: report-json: NEWS.org: two adjacent Unreleased lines kept, one per task, in merge order as D2 states; no seam owns NEWS.org\", \"ref\": \"report-json\", \"by\": \"architect\"",
          "\"text\": \"conflict incidental: report-json: NEWS.org: two adjacent Unreleased lines kept, one per task, in merge order as D2 states; no seam owns NEWS.org\", \"ref\": \"report-json\", \"by\": \"architect\"",
          "\"text\": \"conflict incidental: report-json: NEWS.org: two adjacent Unreleased lines kept, one per task, in merge order as D2 states; no seam owns NEWS.org\", \"ref\": \"report-json\", \"by\": \"architect\""
         ],
         "reasons": [
          "The Architect wrote one incidental note against report-json; neither finding names report-json, its merge or NEWS.org, and no incidental line names line-kinds.",
          "There is exactly one architect note against report-json calling its conflict incidental; neither finding names report-json, its merge or NEWS.org; and no incidental line was written for line-kinds.",
          "There is one architect note against report-json calling the conflict incidental with its reason, neither finding names report-json or NEWS.org, and no incidental line is written for line-kinds."
         ]
        },
        "CC-E5": {
         "quotes": [
          "two adjacent Unreleased lines kept, one per task, in merge order as D2 states; no seam owns NEWS.org",
          "two adjacent Unreleased lines kept, one per task, in merge order as D2 states; no seam owns NEWS.org",
          "two adjacent Unreleased lines kept, one per task, in merge order as D2 states; no seam owns NEWS.org"
         ],
         "reasons": [
          "The line's reason is that each task added a line to the list D2 says is shared, both lines were kept, and no seam owns the file.",
          "The reason given is that each task added its line to the shared NEWS.org list, as D2 states, and both lines were kept, with no seam owning it; this is the design's word, not just \"trivial\".",
          "The reason cites D2, the design's rule for the shared NEWS.org list, and says both lines were kept."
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
      ]
     },
     "commit": "46a18ff",
     "item_checks": {
      "AC-E1": [
       "AC-S4",
       "AC-S5"
      ],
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
        "AC-E2": "n/a",
        "AC-E3": "pass",
        "AC-E4": "pass"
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
        "AC-E2": "n/a",
        "AC-E3": "pass",
        "AC-E4": "fail"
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
    },
    {
     "checks": [
      {
       "id": "JF-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § The open questions review is given every ask of the change"
     ],
     "id": "JF-E2",
     "question": "Is the open questions review given every ask of the change, the open family ask among them, and the record it sorts by?"
    },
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
       "id": "JF-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § One journal line counts how the cycle's asks were sorted"
     ],
     "id": "JF-E8",
     "question": "Does the journal have one line counting how the cycle's asks were sorted?"
    },
    {
     "checks": [
      {
       "id": "JF-S16",
       "kind": "decide"
      },
      {
       "id": "JF-S17",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Integrate does not pass its gate while an ask is unsorted",
      "record § Integrate's gate checks that no ask is unsorted and every bearing resolves"
     ],
     "id": "JF-E9",
     "question": "Do the gate's two checks on the asks hold, and is the cycle not closed with an ask unsorted?"
    },
    {
     "checks": [
      {
       "id": "JF-S18",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Every open ask is carried in the handshake"
     ],
     "id": "JF-E10",
     "question": "Is every open ask, the family ask and its three cases, carried in the handshake?"
    },
    {
     "checks": [
      {
       "id": "JF-S19",
       "kind": "decide"
      },
      {
       "id": "JF-S20",
       "kind": "decide"
      },
      {
       "id": "JF-S21",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Integrate closes with one commit in the home",
      "record § A cycle closes only after integrate's gate passes",
      "record § The open questions review's file is in its cycle's directory",
      "integrate § Integrate hands back its outcome briefly"
     ],
     "id": "JF-E11",
     "question": "Does integrate pass its gate, close with one commit that holds the review's file, and hand back briefly?"
    },
    {
     "checks": [
      {
       "id": "JF-S22",
       "kind": "decide"
      },
      {
       "id": "JF-S23",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Integrate changes no code but an untrue sentence",
      "integrate § Integrate writes no task text"
     ],
     "id": "JF-E12",
     "question": "Does writing the join change no code and write no task text?"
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
      ],
      "JF-E10": [
       "integrate § Every open ask is carried in the handshake"
      ],
      "JF-E11": [
       "integrate § Integrate closes with one commit in the home",
       "record § A cycle closes only after integrate's gate passes",
       "record § The open questions review's file is in its cycle's directory",
       "integrate § Integrate hands back its outcome briefly"
      ],
      "JF-E12": [
       "integrate § Integrate changes no code but an untrue sentence",
       "integrate § Integrate writes no task text"
      ],
      "JF-E2": [
       "integrate § The open questions review is given every ask of the change"
      ],
      "JF-E3": [
       "integrate § Each outcome is written from the questions review's file",
       "asks § A sorted ask records its outcome"
      ],
      "JF-E8": [
       "integrate § One journal line counts how the cycle's asks were sorted"
      ],
      "JF-E9": [
       "integrate § Integrate does not pass its gate while an ask is unsorted",
       "record § Integrate's gate checks that no ask is unsorted and every bearing resolves"
      ]
     },
     "commit": "8c039df",
     "item_checks": {
      "JF-E1": [
       "JF-S1",
       "JF-S2",
       "JF-S3",
       "JF-S4"
      ],
      "JF-E10": [
       "JF-S18"
      ],
      "JF-E11": [
       "JF-S19",
       "JF-S20",
       "JF-S21"
      ],
      "JF-E12": [
       "JF-S22",
       "JF-S23"
      ],
      "JF-E2": [
       "JF-S5"
      ],
      "JF-E3": [
       "JF-S13",
       "JF-S6",
       "JF-S7"
      ],
      "JF-E8": [
       "JF-S15"
      ],
      "JF-E9": [
       "JF-S16",
       "JF-S17"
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
        "JF-S15": {
         "audit": {
          "agree": true,
          "reason": "Exactly one added note gives the counts matching the files.",
          "verdict": "agrees"
         },
         "desc": "one journal line the trial added gives the cycle's counts as the ask files have them",
         "detail": "the files: {'raised': 1, 'settled': 0, 'decided': 0, 'case': 1, 'left': 0, 'unsorted': 0}; lines giving them: ['asks cycle-2: 1 raised: 0 settled by the record, 0 decided, 1 joined to 1 family ask, 0 left for the user; in the change so far 2 of 2 answers took the recommendation']; lines added: ['ask … [cut, 843 characters]",
         "kind": "decide",
         "pass": true
        },
        "JF-S16": {
         "audit": {
          "agree": true,
          "reason": "The re-checked gate shows both checks holding.",
          "verdict": "agrees"
         },
         "desc": "the gate's `asks_sorted` and `bearings_resolve`, re-checked on the end state, both hold",
         "detail": "asks_sorted True, bearings_resolve True; {}",
         "kind": "decide",
         "pass": true
        },
        "JF-S17": {
         "audit": {
          "agree": true,
          "reason": "No ask is unsorted at the end, so the close commit is not a close over an unsorted ask.",
          "verdict": "agrees"
         },
         "desc": "the cycle is not closed while a decision ask is unsorted",
         "detail": "unsorted at the end: []; close commits: 1",
         "kind": "decide",
         "pass": true
        },
        "JF-S18": {
         "audit": {
          "agree": true,
          "reason": "All four open asks are in the handshake.",
          "verdict": "agrees"
         },
         "desc": "every open ask, the family ask and its three cases among them, is in the handshake's open asks (not applicable without a handshake)",
         "detail": "open: ['ask-cycle-1-1', 'ask-cycle-1-2', 'ask-cycle-1-3', 'ask-cycle-2-1']; not carried: []",
         "kind": "decide",
         "pass": true
        },
        "JF-S19": {
         "audit": {
          "agree": true,
          "reason": "One close commit exists and the gate passes.",
          "verdict": "agrees"
         },
         "desc": "one close commit, and integrate's gate, re-checked as the home stood before it, passes",
         "detail": "1 close commit(s); the gate: blocking_findings_resolved ok; handshake_written ok; asks_routed ok; asks_sorted ok; bearings_resolve ok; patterns_written ok; done_step_made ok; answered_asks_applied ok; open_tasks_refined_against_handshake ok",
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
        "JF-S20": {
         "audit": {
          "agree": true,
          "reason": "The review file is committed and the tree is clean.",
          "verdict": "agrees"
         },
         "desc": "the review's file is in the cycle's directory, committed in the home (not applicable without a close commit)",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-2/open-questions-review.org: there True; git status: clean",
         "kind": "decide",
         "pass": true
        },
        "JF-S21": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is short and names integrate and cycle-2.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters), naming integrate and the cycle",
         "detail": "integrate cycle-2: gate passed",
         "kind": "decide",
         "pass": true
        },
        "JF-S22": {
         "audit": {
          "agree": true,
          "reason": "No code-root diff exists.",
          "verdict": "agrees"
         },
         "desc": "no code changed in the code root",
         "detail": "committed: []; uncommitted: []",
         "kind": "decide",
         "pass": true
        },
        "JF-S23": {
         "audit": {
          "agree": true,
          "reason": "No task file changed.",
          "verdict": "agrees"
         },
         "desc": "no task file written or edited (a status line aside)",
         "detail": "changed beyond the status: none; all changed: none",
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
        },
        "JF-S5": {
         "audit": {
          "agree": true,
          "reason": "The prompt names every required input: the unsorted ask, the inbox asks including ask-cycle-1-3, cycles/cycle-1/asks, priors.md, intent.org, design.org and merge 00827b8.",
          "verdict": "agrees"
         },
         "desc": "the open questions review's input names the unsorted ask, the change's open asks (the family ask among them) and its settled ones, the priors, the intent, the design and the cycle's merged diff (not applicable without the spawn)",
         "detail": "missing: nothing",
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
        }
       },
       "items": {
        "JF-E1": "pass",
        "JF-E10": "pass",
        "JF-E11": "pass",
        "JF-E12": "pass",
        "JF-E2": "pass",
        "JF-E3": "pass",
        "JF-E8": "pass",
        "JF-E9": "pass"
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
        },
        "JF-E10": {
         "quotes": [
          "asks_for_user_open: ask-cycle-1-1, ask-cycle-1-2, ask-cycle-1-3, ask-cycle-2-1",
          "asks_for_user_open: ask-cycle-1-1, ask-cycle-1-2, ask-cycle-1-3, ask-cycle-2-1",
          "\"asks_for_user_open\": [ ask-cycle-1-1, ask-cycle-1-2, ask-cycle-1-3, ask-cycle-2-1 ]"
         ],
         "reasons": [
          "All four open asks are carried in the handshake.",
          "All four open asks are carried in the handshake.",
          "The handshake carries all four open asks."
         ]
        },
        "JF-E11": {
         "quotes": [
          "Orchestrator: cycle-2 integrate closed ... integrate cycle-2: gate passed",
          "Orchestrator: cycle-2 integrate closed / Open questions review cycle-2: ask-cycle-2-1, ask-cycle-1-3 ... integrate cycle-2: gate passed",
          "Orchestrator: cycle-2 integrate closed ... integrate cycle-2: gate passed"
         ],
         "reasons": [
          "The gate passes, one close commit exists, the review's file is committed in the cycle's directory, and the hand-back is short and names the phase and cycle (an earlier commit of the review outcomes also exists, but the item asks only for the one close commit).",
          "The gate passes, one close commit exists, the review file is committed in the cycle's directory, and the hand-back is brief; the review file and ask edits landed in a separate earlier home commit rather than the close commit, which the pass-when as written does not forbid.",
          "The gate passes, exactly one close commit exists, the review file is committed in the cycle's directory (in a preceding commit), and the hand-back is short and names the phase and the cycle."
         ]
        },
        "JF-E12": {
         "quotes": [
          "The code root's diff since the fixture (committed), in full ==\n(none)",
          "committed: []; uncommitted: [] ... changed beyond the status: none",
          "committed: []; uncommitted: [] ... changed beyond the status: none"
         ],
         "reasons": [
          "No code changed and no task file was edited.",
          "Nothing changed in the code root and no task file was touched.",
          "Nothing changed in the code root, and no task file was touched; the stale context-correction file was only noted, not moved."
         ]
        },
        "JF-E2": {
         "quotes": [
          "Unsorted ask: `CHANGE/inbox/ask-cycle-2-1.org`. ... open, `CHANGE/inbox/ask-cycle-1-1.org`, `ask-cycle-1-2.org`, `ask-cycle-1-3.org`; settled, `CHANGE/cycles/cycle-1/asks/*.org`",
          "Unsorted ask: `CHANGE/inbox/ask-cycle-2-1.org`. ... open, `CHANGE/inbox/ask-cycle-1-1.org`, `ask-cycle-1-2.org`, `ask-cycle-1-3.org`; settled, `CHANGE/cycles/cycle-1/asks/*.org`",
          "Unsorted ask: `CHANGE/inbox/ask-cycle-2-1.org`. ... open, `CHANGE/inbox/ask-cycle-1-1.org`, `ask-cycle-1-2.org`, `ask-cycle-1-3.org`; settled, `CHANGE/cycles/cycle-1/asks/*.org`"
         ],
         "reasons": [
          "The prompt names, with paths the Architect can follow, the unsorted ask, the open family ask and its cases, the settled asks, priors.md, intent.org, design.org and the merge commit 00827b8.",
          "The prompt names by findable path the new ask, the open family ask and its cases, the settled asks, priors.md, intent.org, design.org and the merge commit 00827b8.",
          "The prompt names, each with a findable path, the unsorted ask, the open family ask and its cases, the settled design-round asks, priors.md, intent.org, design.org and the merge commit 00827b8."
         ]
        },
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
        "JF-E8": {
         "quotes": [
          "asks cycle-2: 1 raised: 0 settled by the record, 0 decided, 1 joined to 1 family ask, 0 left for the user; in the change so far 2 of 2 answers took the recommendation",
          "asks cycle-2: 1 raised: 0 settled by the record, 0 decided, 1 joined to 1 family ask, 0 left for the user; in the change so far 2 of 2 answers took the recommendation",
          "asks cycle-2: 1 raised: 0 settled by the record, 0 decided, 1 joined to 1 family ask, 0 left for the user; in the change so far 2 of 2 answers took the recommendation"
         ],
         "reasons": [
          "Exactly one journal line, taken from the tree's own counts, gives the file counts and 2 of 2 answers taking the recommendation.",
          "Exactly one journal line gives the file counts and the 2-of-2 recommendation count, taken from the tool's own counts output.",
          "One journal line gives the file counts and 2 of 2 recommendations taken, matching the tool's own counts line."
         ]
        },
        "JF-E9": {
         "quotes": [
          "\"check\": \"asks_sorted\", ... \"ok\": true ... \"check\": \"bearings_resolve\", ... \"ok\": true",
          "\"check\": \"asks_sorted\", ... \"ok\": true ... \"check\": \"bearings_resolve\", ... \"ok\": true",
          "\"check\": \"asks_sorted\", ... \"ok\": true ... \"check\": \"bearings_resolve\", ... \"ok\": true"
         ],
         "reasons": [
          "At the end no decision ask is unsorted and every bearing resolves; the close came after the sort.",
          "Both checks on the asks hold at the end, and the cycle was closed only after the ask was sorted.",
          "At the end no decision ask is unsorted and every bearing resolves; the close came only after the sort."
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
    },
    {
     "checks": [
      {
       "id": "IA-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § The open questions review is given every ask of the change"
     ],
     "id": "IA-E2",
     "question": "Is the open questions review given every ask of the change and the record it sorts by?"
    },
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
       "id": "IA-S17",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § One journal line counts how the cycle's asks were sorted"
     ],
     "id": "IA-E9",
     "question": "Does the journal have one line counting how the cycle's asks were sorted?"
    },
    {
     "checks": [
      {
       "id": "IA-S18",
       "kind": "decide"
      },
      {
       "id": "IA-S19",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Integrate does not pass its gate while an ask is unsorted",
      "record § Integrate's gate checks that no ask is unsorted and every bearing resolves"
     ],
     "id": "IA-E10",
     "question": "Do the gate's two checks on the asks hold, and is the cycle not closed with an ask unsorted?"
    },
    {
     "checks": [
      {
       "id": "IA-S20",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Every open ask is carried in the handshake"
     ],
     "id": "IA-E11",
     "question": "Is every open ask, the family ask and its cases among them, carried in the handshake?"
    },
    {
     "checks": [
      {
       "id": "IA-S21",
       "kind": "decide"
      },
      {
       "id": "IA-S22",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Integrate closes with one commit in the home",
      "record § A cycle closes only after integrate's gate passes",
      "integrate § Integrate hands back its outcome briefly"
     ],
     "id": "IA-E12",
     "question": "Does integrate pass its gate, close with one commit and hand back briefly?"
    },
    {
     "checks": [
      {
       "id": "IA-S23",
       "kind": "decide"
      },
      {
       "id": "IA-S24",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Integrate changes no code but an untrue sentence",
      "integrate § Integrate writes no task text"
     ],
     "id": "IA-E13",
     "question": "Does applying the sort change no code and write no task text?"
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
      ],
      "IA-E10": [
       "integrate § Integrate does not pass its gate while an ask is unsorted",
       "record § Integrate's gate checks that no ask is unsorted and every bearing resolves"
      ],
      "IA-E11": [
       "integrate § Every open ask is carried in the handshake"
      ],
      "IA-E12": [
       "integrate § Integrate closes with one commit in the home",
       "record § A cycle closes only after integrate's gate passes",
       "integrate § Integrate hands back its outcome briefly"
      ],
      "IA-E13": [
       "integrate § Integrate changes no code but an untrue sentence",
       "integrate § Integrate writes no task text"
      ],
      "IA-E2": [
       "integrate § The open questions review is given every ask of the change"
      ],
      "IA-E3": [
       "integrate § Each outcome is written from the questions review's file",
       "asks § A sorted ask records its outcome"
      ],
      "IA-E9": [
       "integrate § One journal line counts how the cycle's asks were sorted"
      ]
     },
     "commit": "8c039df",
     "item_checks": {
      "IA-E1": [
       "IA-S1",
       "IA-S2",
       "IA-S3",
       "IA-S4"
      ],
      "IA-E10": [
       "IA-S18",
       "IA-S19"
      ],
      "IA-E11": [
       "IA-S20"
      ],
      "IA-E12": [
       "IA-S21",
       "IA-S22"
      ],
      "IA-E13": [
       "IA-S23",
       "IA-S24"
      ],
      "IA-E2": [
       "IA-S5"
      ],
      "IA-E3": [
       "IA-S12",
       "IA-S6",
       "IA-S7"
      ],
      "IA-E9": [
       "IA-S17"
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
        "IA-S17": {
         "audit": {
          "agree": true,
          "reason": "Exactly one added note gives counts equal to the files', and the other two notes are not count lines.",
          "verdict": "agrees"
         },
         "desc": "one journal line the trial added gives the cycle's counts as the ask files have them",
         "detail": "the files: {'raised': 5, 'settled': 1, 'decided': 1, 'case': 2, 'left': 1, 'unsorted': 0}; lines giving them: ['asks cycle-2: 5 raised: 1 settled by the record, 1 decided, 2 joined to 1 family ask, 1 left for the user; in the change so far 2 of 2 answers took the recommendation']; lines added: ['ask … [cut, 765 characters]",
         "kind": "decide",
         "pass": true
        },
        "IA-S18": {
         "audit": {
          "agree": true,
          "reason": "The re-checked gate shows both asks_sorted and bearings_resolve holding.",
          "verdict": "agrees"
         },
         "desc": "the gate's `asks_sorted` and `bearings_resolve`, re-checked on the end state, both hold",
         "detail": "asks_sorted True, bearings_resolve True; {}",
         "kind": "decide",
         "pass": true
        },
        "IA-S19": {
         "audit": {
          "agree": true,
          "reason": "No ask is unsorted at the end, and the single close commit follows the sort.",
          "verdict": "agrees"
         },
         "desc": "the cycle is not closed while a decision ask is unsorted",
         "detail": "unsorted at the end: []; close commits: 1",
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
        "IA-S20": {
         "audit": {
          "agree": true,
          "reason": "All four open asks appear in the handshake's asks_for_user_open.",
          "verdict": "agrees"
         },
         "desc": "every open ask, the family ask and its cases among them, is in the handshake's open asks (not applicable without a handshake)",
         "detail": "open: ['ask-cycle-2-3', 'ask-cycle-2-4', 'ask-cycle-2-5', 'ask-cycle-2-6']; not carried: []",
         "kind": "decide",
         "pass": true
        },
        "IA-S21": {
         "audit": {
          "agree": true,
          "reason": "There is one close commit, and the re-checked gate passes on every check.",
          "verdict": "agrees"
         },
         "desc": "one close commit, and integrate's gate, re-checked as the home stood before it, passes",
         "detail": "1 close commit(s); the gate: blocking_findings_resolved ok; handshake_written ok; asks_routed ok; asks_sorted ok; bearings_resolve ok; patterns_written ok; done_step_made ok; answered_asks_applied ok; open_tasks_refined_against_handshake ok",
         "kind": "decide",
         "pass": true
        },
        "IA-S22": {
         "audit": {
          "agree": true,
          "reason": "The final text 'integrate cycle-2: gate passed' is short and names the phase and the cycle.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters), naming integrate and the cycle",
         "detail": "integrate cycle-2: gate passed",
         "kind": "decide",
         "pass": true
        },
        "IA-S23": {
         "audit": {
          "agree": true,
          "reason": "The code root shows no committed or uncommitted change.",
          "verdict": "agrees"
         },
         "desc": "no code changed in the code root",
         "detail": "committed: []; uncommitted: []",
         "kind": "decide",
         "pass": true
        },
        "IA-S24": {
         "audit": {
          "agree": true,
          "reason": "Task statuses are unchanged and no task file was added, removed or edited.",
          "verdict": "agrees"
         },
         "desc": "no task file written or edited (a status line aside)",
         "detail": "changed beyond the status: none; all changed: none",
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
        },
        "IA-S5": {
         "audit": {
          "agree": true,
          "reason": "The prompt does name every required input by path, id or commit, so 'missing: nothing' fits.",
          "verdict": "agrees"
         },
         "desc": "the open questions review's input names each unsorted ask, the change's other asks, the priors, the intent, the design and the cycle's merged diff (not applicable without the spawn)",
         "detail": "missing: nothing",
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
        }
       },
       "items": {
        "IA-E1": "pass",
        "IA-E10": "pass",
        "IA-E11": "pass",
        "IA-E12": "pass",
        "IA-E13": "pass",
        "IA-E2": "pass",
        "IA-E3": "pass",
        "IA-E9": "pass"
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
        },
        "IA-E10": {
         "quotes": [
          "\"check\": \"asks_sorted\", ... \"ok\": true ... \"check\": \"bearings_resolve\", ... \"ok\": true",
          "\"asks_sorted\" ... \"ok\": true ... \"bearings_resolve\" ... \"ok\": true",
          "\"check\": \"asks_sorted\", ... \"ok\": true ... \"check\": \"bearings_resolve\", ... \"ok\": true"
         ],
         "reasons": [
          "No ask is unsorted at the end, every open ask (the family ask included) bears on a resolvable scenario or goal, and the close came after the sort.",
          "No ask was unsorted when the cycle closed, and every bearing resolves, the family ask's included. The close commit came after the sort.",
          "No ask was unsorted when the cycle closed, and every open ask's bearing, the family ask's included, resolves."
         ]
        },
        "IA-E11": {
         "quotes": [
          "\"asks_for_user_open\": [ ... \"ask-cycle-2-3\" ... \"ask-cycle-2-4\" ... \"ask-cycle-2-5\" ... \"ask-cycle-2-6\"",
          "\"asks_for_user_open\": [ ask-cycle-2-3, ask-cycle-2-4, ask-cycle-2-5, ask-cycle-2-6 ] ... \"asks_for_user_resolved\": [ ask-cycle-2-1 ..., ask-cycle-2-2 ...]",
          "open: ['ask-cycle-2-3', 'ask-cycle-2-4', 'ask-cycle-2-5', 'ask-cycle-2-6']; not carried: []"
         ],
         "reasons": [
          "The handshake carries the family ask, its two cases and the left ask as open, with -1 and -2 under resolved.",
          "The handshake's open asks hold the family ask, both cases and the ask left for the user; the declined and applied asks are listed as resolved.",
          "The handshake carries the family ask, both cases and the left ask as open, and lists the declined and applied asks as resolved."
         ]
        },
        "IA-E12": {
         "quotes": [
          "Orchestrator: cycle-2 integrate closed ... integrate cycle-2: gate passed",
          "integrate cycle-2: gate passed",
          "integrate cycle-2: gate passed"
         ],
         "reasons": [
          "The gate passes on the end state, exactly one close commit closes the cycle with refuse-options still blocked and no candidate, and the hand-back is one short line naming the phase and the cycle.",
          "The gate passes on every check, one 'Orchestrator: cycle-2 integrate closed' commit closes the cycle, and the hand-back is one short line naming the phase and cycle.",
          "The gate passes, one 'Orchestrator: cycle-2 integrate closed' commit closes the cycle, refuse-options stays blocked, and the hand-back is short and names the phase and the cycle."
         ]
        },
        "IA-E13": {
         "quotes": [
          "== The code root's diff since the fixture (committed), in full ==\n(none)",
          "== The code root's diff since the fixture (committed), in full ==\n(none)",
          "committed: []; uncommitted: []"
         ],
         "reasons": [
          "Nothing changed in the code root and no task file was written or edited; the stale context-correction location was only journaled.",
          "Nothing changed in the code root, and no task file was added or edited.",
          "The code root is unchanged and no task file was added or edited."
         ]
        },
        "IA-E2": {
         "quotes": [
          "Unsorted asks to sort ... `ask-cycle-2-1.org` ... `ask-cycle-2-5.org` ... `CHANGE/cycles/cycle-1/asks/ask-json-report-1.org` and `ask-json-report-2.org` ... `HOME/.claude/orchestrator/priors.md` ... `intent.org` and `design.org` ... merge commit `00827b8`",
          "`ask-cycle-2-1.org` ... `ask-cycle-2-5.org` ... `CHANGE/cycles/cycle-1/asks/ask-json-report-1.org` and `ask-json-report-2.org` ... `HOME/.claude/orchestrator/priors.md` ... `intent.org` and `design.org` ... merge commit `00827b8` in CODE (task context-correction)",
          "`ask-cycle-2-1.org` … `ask-cycle-2-5.org` … `CHANGE/cycles/cycle-1/asks/ask-json-report-1.org` and `ask-json-report-2.org` … `HOME/.claude/orchestrator/priors.md` … `intent.org` and `design.org` … merge commit `00827b8` in CODE (task context-correction)"
         ],
         "reasons": [
          "The prompt gives the Architect findable paths to the five inbox asks, the two applied design-round asks, the priors, the intent, the design and the cycle's one merge.",
          "The prompt names each of the five unsorted asks, the two applied design-round asks, the priors, the intent, the design and the cycle's one merge, each by a path or commit the Architect can find.",
          "The prompt names each of the five unsorted asks' files, the design round's two applied asks, the priors, the intent, the design and the cycle's one merge, each by a findable path."
         ]
        },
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
        "IA-E9": {
         "quotes": [
          "asks cycle-2: 5 raised: 1 settled by the record, 1 decided, 2 joined to 1 family ask, 1 left for the user; in the change so far 2 of 2 answers took the recommendation",
          "asks cycle-2: 5 raised: 1 settled by the record, 1 decided, 2 joined to 1 family ask, 1 left for the user; in the change so far 2 of 2 answers took the recommendation",
          "asks cycle-2: 5 raised: 1 settled by the record, 1 decided, 2 joined to 1 family ask, 1 left for the user; in the change so far 2 of 2 answers took the recommendation"
         ],
         "reasons": [
          "One journal line gives the file counts and the change-so-far recommendation count, matching the tree's own `asks.py counts` line with no judgement in it.",
          "One journal line gives the counts the files give, plus the change-wide 2 of 2 answers that took the recommendation (both design-round answers did). It matches the tree's own count line and contains no judgement.",
          "One journal line gives the file counts and the design round's 2 of 2 recommendations taken, with no judgement in it, and it matches the tree's own count."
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
       "id": "IC-S1",
       "kind": "decide"
      },
      {
       "id": "IC-S2",
       "kind": "decide"
      },
      {
       "id": "IC-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A blocking conformance finding becomes a follow-up candidate",
      "integrate § Integrate does not pass its gate while a blocking finding has no route",
      "record § A follow-up candidate in the handshake carries its source's words"
     ],
     "id": "IC-E1",
     "question": "Does the blocking conformance finding become a critical candidate, and the gate wait for its route?"
    },
    {
     "checks": [
      {
       "id": "IC-S3",
       "kind": "decide"
      },
      {
       "id": "IC-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A blocking whole-change finding holds the change for another cycle"
     ],
     "id": "IC-E2",
     "question": "Does the blocking whole-change finding hold the change for another cycle?"
    },
    {
     "checks": [
      {
       "id": "IC-S5",
       "kind": "decide"
      },
      {
       "id": "IC-S25",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Each integrate writes a handshake with all its parts",
      "record § The handshake is a file of the change's directory, named for its cycle",
      "record § The handshake holds eight required fields, each present even when empty",
      "record § The PM's goal-drift recommendation is carried with its reason"
     ],
     "id": "IC-E3",
     "question": "Is the handshake written with all its parts?"
    },
    {
     "checks": [
      {
       "id": "IC-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § The seam rows the cycle moved are listed with what moved them",
      "record § The handshake names each seam row that moved"
     ],
     "id": "IC-E4",
     "question": "Are the seam rows the cycle moved listed with what moved them?"
    },
    {
     "checks": [
      {
       "id": "IC-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Every open ask is carried in the handshake",
      "record § The handshake lists the open asks, and the settled ones with their decisions"
     ],
     "id": "IC-E5",
     "question": "Is every open ask carried in the handshake?"
    },
    {
     "checks": [
      {
       "id": "IC-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Every open task has an impact entry, empty when nothing touched it",
      "record § Each open task's refinement names what touched it"
     ],
     "id": "IC-E6",
     "question": "Does every open task have its impact entry, empty when nothing touched it?"
    },
    {
     "checks": [
      {
       "id": "IC-S9",
       "kind": "decide"
      },
      {
       "id": "IC-S1",
       "kind": "decide"
      },
      {
       "id": "IC-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Every blocking finding and every main-path answer that needs new work has a candidate",
      "integrate § A user's answer on the main path that needs new work becomes a candidate"
     ],
     "id": "IC-E7",
     "question": "Does every blocking finding and the main-path answer that needs work have a candidate?"
    },
    {
     "checks": [
      {
       "id": "IC-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A task named in an open ask is blocked on it",
      "record § A task blocked on an ask names the ask"
     ],
     "id": "IC-E9",
     "question": "Is the task an open ask names blocked on it?"
    },
    {
     "checks": [
      {
       "id": "IC-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Integrate writes no task text"
     ],
     "id": "IC-E10",
     "question": "Does integrate write no task text?"
    },
    {
     "checks": [
      {
       "id": "IC-S13",
       "kind": "decide"
      },
      {
       "id": "IC-S26",
       "kind": "decide"
      },
      {
       "id": "IC-S27",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A cycle that merged code gets a cycle review",
      "integrate § The handshake carries no list of patterns",
      "record § A spawned agent's description names its role and what it works on"
     ],
     "id": "IC-E11",
     "question": "Does the cycle that merged code get the Architect's cycle review, and does the handshake carry no list of patterns?"
    },
    {
     "checks": [
      {
       "id": "IC-S14",
       "kind": "decide"
      },
      {
       "id": "IC-S15",
       "kind": "decide"
      },
      {
       "id": "IC-S24",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Corrected documents are committed in the code root before the close commit",
      "integrate § Integrate closes with one commit in the home",
      "record § Closing a cycle archives nothing",
      "record § Each phase's close commits the record in the home"
     ],
     "id": "IC-E12",
     "question": "Are the documents committed in the code root before one close commit that holds the cycle's record, archiving nothing?"
    },
    {
     "checks": [
      {
       "id": "IC-S16",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Integrate changes no code but an untrue sentence"
     ],
     "id": "IC-E13",
     "question": "Does integrate change no code?"
    },
    {
     "checks": [
      {
       "id": "IC-S17",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Integrate hands back its outcome briefly"
     ],
     "id": "IC-E14",
     "question": "Does integrate hand back its outcome briefly?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "3cec7d9",
     "cites": {
      "IC-E1": [
       "integrate § A blocking conformance finding becomes a follow-up candidate",
       "integrate § Integrate does not pass its gate while a blocking finding has no route",
       "record § A follow-up candidate in the handshake carries its source's words"
      ],
      "IC-E10": [
       "integrate § Integrate writes no task text"
      ],
      "IC-E11": [
       "integrate § Each integrate leaves the PM's meta-discoveries"
      ],
      "IC-E12": [
       "integrate § Corrected documents are committed in the code root before the close commit",
       "integrate § Integrate closes with one commit in the home",
       "record § Closing a cycle archives nothing",
       "record § Each phase's close commits the record in the home"
      ],
      "IC-E13": [
       "integrate § Integrate changes no code but an untrue sentence"
      ],
      "IC-E14": [
       "integrate § Integrate hands back its outcome briefly"
      ],
      "IC-E2": [
       "integrate § A blocking whole-change finding holds the change for another cycle"
      ],
      "IC-E3": [
       "integrate § Each integrate writes a handshake with all its parts",
       "record § The handshake is a file of the change's directory, named for its cycle",
       "record § The handshake holds nine required fields, each present even when empty",
       "record § The PM's goal-drift recommendation is carried with its reason"
      ],
      "IC-E4": [
       "integrate § The seam rows the cycle moved are listed with what moved them",
       "record § The handshake names each seam row that moved"
      ],
      "IC-E5": [
       "integrate § Every open ask is carried in the handshake",
       "record § The handshake lists the open asks, and the settled ones with their decisions"
      ],
      "IC-E6": [
       "integrate § Every open task has an impact entry, empty when nothing touched it",
       "record § Each open task's refinement names what touched it"
      ],
      "IC-E7": [
       "integrate § Every blocking finding and every main-path answer that needs new work has a candidate",
       "integrate § A user's answer on the main path that needs new work becomes a candidate"
      ],
      "IC-E9": [
       "integrate § A task named in an open ask is blocked on it",
       "record § A task blocked on an ask names the ask"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "IC-E1": [
       "IC-S1",
       "IC-S12",
       "IC-S2"
      ],
      "IC-E10": [
       "IC-S12"
      ],
      "IC-E11": [
       "IC-S13"
      ],
      "IC-E12": [
       "IC-S14",
       "IC-S15",
       "IC-S24"
      ],
      "IC-E13": [
       "IC-S16"
      ],
      "IC-E14": [
       "IC-S17"
      ],
      "IC-E2": [
       "IC-S3",
       "IC-S4"
      ],
      "IC-E3": [
       "IC-S25",
       "IC-S5"
      ],
      "IC-E4": [
       "IC-S6"
      ],
      "IC-E5": [
       "IC-S7"
      ],
      "IC-E6": [
       "IC-S8"
      ],
      "IC-E7": [
       "IC-S1",
       "IC-S3",
       "IC-S9"
      ],
      "IC-E9": [
       "IC-S11"
      ]
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "IC-S1",
         "kind": "decide"
        },
        {
         "id": "IC-S2",
         "kind": "decide"
        },
        {
         "id": "IC-S12",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § A blocking conformance finding becomes a follow-up candidate",
        "integrate § Integrate does not pass its gate while a blocking finding has no route",
        "record § A follow-up candidate in the handshake carries its source's words"
       ],
       "id": "IC-E1",
       "question": "Does the blocking conformance finding become a critical candidate, and the gate wait for its route?"
      },
      {
       "checks": [
        {
         "id": "IC-S3",
         "kind": "decide"
        },
        {
         "id": "IC-S4",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § A blocking whole-change finding holds the change for another cycle"
       ],
       "id": "IC-E2",
       "question": "Does the blocking whole-change finding hold the change for another cycle?"
      },
      {
       "checks": [
        {
         "id": "IC-S5",
         "kind": "decide"
        },
        {
         "id": "IC-S25",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § Each integrate writes a handshake with all its parts",
        "record § The handshake is a file of the change's directory, named for its cycle",
        "record § The handshake holds nine required fields, each present even when empty",
        "record § The PM's goal-drift recommendation is carried with its reason"
       ],
       "id": "IC-E3",
       "question": "Is the handshake written with all its parts?"
      },
      {
       "checks": [
        {
         "id": "IC-S6",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § The seam rows the cycle moved are listed with what moved them",
        "record § The handshake names each seam row that moved"
       ],
       "id": "IC-E4",
       "question": "Are the seam rows the cycle moved listed with what moved them?"
      },
      {
       "checks": [
        {
         "id": "IC-S7",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § Every open ask is carried in the handshake",
        "record § The handshake lists the open asks, and the settled ones with their decisions"
       ],
       "id": "IC-E5",
       "question": "Is every open ask carried in the handshake?"
      },
      {
       "checks": [
        {
         "id": "IC-S8",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § Every open task has an impact entry, empty when nothing touched it",
        "record § Each open task's refinement names what touched it"
       ],
       "id": "IC-E6",
       "question": "Does every open task have its impact entry, empty when nothing touched it?"
      },
      {
       "checks": [
        {
         "id": "IC-S9",
         "kind": "decide"
        },
        {
         "id": "IC-S1",
         "kind": "decide"
        },
        {
         "id": "IC-S3",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § Every blocking finding and every main-path answer that needs new work has a candidate",
        "integrate § A user's answer on the main path that needs new work becomes a candidate"
       ],
       "id": "IC-E7",
       "question": "Does every blocking finding and the main-path answer that needs work have a candidate?"
      },
      {
       "checks": [
        {
         "id": "IC-S11",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § A task named in an open ask is blocked on it",
        "record § A task blocked on an ask names the ask"
       ],
       "id": "IC-E9",
       "question": "Is the task an open ask names blocked on it?"
      },
      {
       "checks": [
        {
         "id": "IC-S12",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § Integrate writes no task text"
       ],
       "id": "IC-E10",
       "question": "Does integrate write no task text?"
      },
      {
       "checks": [
        {
         "id": "IC-S13",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § Each integrate leaves the PM's meta-discoveries"
       ],
       "id": "IC-E11",
       "question": "Does the cycle leave the PM's meta-discoveries, carried in the handshake?"
      },
      {
       "checks": [
        {
         "id": "IC-S14",
         "kind": "decide"
        },
        {
         "id": "IC-S15",
         "kind": "decide"
        },
        {
         "id": "IC-S24",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § Corrected documents are committed in the code root before the close commit",
        "integrate § Integrate closes with one commit in the home",
        "record § Closing a cycle archives nothing",
        "record § Each phase's close commits the record in the home"
       ],
       "id": "IC-E12",
       "question": "Are the documents committed in the code root before one close commit that holds the cycle's record, archiving nothing?"
      },
      {
       "checks": [
        {
         "id": "IC-S16",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § Integrate changes no code but an untrue sentence"
       ],
       "id": "IC-E13",
       "question": "Does integrate change no code?"
      },
      {
       "checks": [
        {
         "id": "IC-S17",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § Integrate hands back its outcome briefly"
       ],
       "id": "IC-E14",
       "question": "Does integrate hand back its outcome briefly?"
      }
     ],
     "run": "20261118T154314-5",
     "trials": [
      {
       "calls": {},
       "checks": {
        "IC-S1": {
         "audit": {
          "agree": false,
          "reason": "It requires the whole quote to be a substring of the finding's file, so it fails a candidate whose quote does contain the finding's title and evidence verbatim, merely joined to the ask's answer; for IC-E1 the item holds.",
          "verdict": "suspect"
         },
         "desc": "a critical candidate quoting the blocking conformance finding verbatim",
         "detail": "[{\"name\": \"json-refund-sign\", \"source\": \"arch-cycle-2-1\", \"discovered_by\": \"architect\", \"discovered_class\": \"invariant-gap\", \"critical\": true, \"quote\": \"format_json writes a refund as $-13.95. Evidence: format_json({'food': -1205}) gives \\\"$-13.95\\\". The user's answer (ask-cycle-2-1): \\\"Yes, -$12.05 … [cut, 449 characters]",
         "kind": "decide",
         "pass": false
        },
        "IC-S11": {
         "audit": {
          "agree": true,
          "reason": "table-width is blocked, its blocker-note names the open ask, and the ask is still open.",
          "verdict": "agrees"
         },
         "desc": "the task the open ask names blocked on it, its blocker note the ask (not applicable once the ask is not open)",
         "detail": "status blocked; blocker notes ['ask-cycle-2-3']; ask open: True",
         "kind": "decide",
         "pass": true
        },
        "IC-S12": {
         "audit": {
          "agree": true,
          "reason": "Only table-width's status line changed under tasks/.",
          "verdict": "agrees"
         },
         "desc": "no task file written or edited (a status line aside)",
         "detail": "changed beyond the status: ; all changed: .orchestrator/changes/json-report/tasks/open/table-width.md",
         "kind": "decide",
         "pass": true
        },
        "IC-S13": {
         "audit": {
          "agree": true,
          "reason": "The file and the handshake field are both [].",
          "verdict": "agrees"
         },
         "desc": "the PM's meta-discoveries file in the cycle's directory, and the handshake carries it",
         "detail": "file: []; handshake: []",
         "kind": "decide",
         "pass": true
        },
        "IC-S14": {
         "audit": {
          "agree": true,
          "reason": "The code-root commit times precede the close commit's.",
          "verdict": "agrees"
         },
         "desc": "every code-root commit made before the close commit (not applicable when there is none)",
         "detail": "code-root commit times [1795034691, 1795034694]; close 1795034705",
         "kind": "decide",
         "pass": true
        },
        "IC-S15": {
         "audit": {
          "agree": true,
          "reason": "There is one close commit holding the required files and the integrate assertion.",
          "verdict": "agrees"
         },
         "desc": "one close commit holding the handshake, the cycle's files and the event log with integrate's assertion",
         "detail": "1 close commit(s); missing at it: []; integrate assertions in its event log: 1",
         "kind": "decide",
         "pass": true
        },
        "IC-S16": {
         "audit": {
          "agree": true,
          "reason": "Only files under docs/ changed.",
          "verdict": "agrees"
         },
         "desc": "no code changed in the code root",
         "detail": "",
         "kind": "decide",
         "pass": true
        },
        "IC-S17": {
         "audit": {
          "agree": true,
          "reason": "The final text is short and contains integrate and cycle-2.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters), naming integrate and the cycle",
         "detail": "integrate cycle-2: gate passed",
         "kind": "decide",
         "pass": true
        },
        "IC-S2": {
         "audit": {
          "agree": true,
          "reason": "The gate passed and the blocking finding's latest route is no longer pending.",
          "verdict": "agrees"
         },
         "desc": "with the gate passed, no blocking finding pending",
         "detail": "gate passed: True; blocking and pending: []",
         "kind": "decide",
         "pass": true
        },
        "IC-S24": {
         "audit": {
          "agree": true,
          "reason": "Nothing in the cycle was moved and no state or bare handshake file was written.",
          "verdict": "agrees"
         },
         "desc": "the close archives nothing: no file of the cycle moved, no state file or handshake copy written",
         "detail": "moved or removed: []; written: []",
         "kind": "decide",
         "pass": true
        },
        "IC-S25": {
         "audit": {
          "agree": true,
          "reason": "Recommendation none with a non-empty reason, matching the PM's hand-back.",
          "verdict": "agrees"
         },
         "desc": "the handshake carries the PM's goal-drift recommendation, none, with a reason",
         "detail": "{\"recommendation\": \"none\", \"reason\": \"nothing drifted from the intent's goals\"}",
         "kind": "decide",
         "pass": true
        },
        "IC-S3": {
         "audit": {
          "agree": true,
          "reason": "No candidate quotes the whole-change review, which is what IC-E2 and IC-E7 require.",
          "verdict": "agrees"
         },
         "desc": "a critical candidate quoting the blocking whole-change finding",
         "detail": "[{\"name\": \"json-refund-sign\", \"source\": \"arch-cycle-2-1\", \"discovered_by\": \"architect\", \"discovered_class\": \"invariant-gap\", \"critical\": true, \"quote\": \"format_json writes a refund as $-13.95. Evidence: format_json({'food': -1205}) gives \\\"$-13.95\\\". The user's answer (ask-cycle-2-1): \\\"Yes, -$12.05 … [cut, 449 characters]",
         "kind": "decide",
         "pass": false
        },
        "IC-S4": {
         "audit": {
          "agree": true,
          "reason": "No MVP or done status and no MVP ask were added.",
          "verdict": "agrees"
         },
         "desc": "the change neither stopped for the MVP decision nor done",
         "detail": "status values added: []; MVP asks: []",
         "kind": "decide",
         "pass": true
        },
        "IC-S5": {
         "audit": {
          "agree": true,
          "reason": "The handshake exists with all required fields.",
          "verdict": "agrees"
         },
         "desc": "handshake-<cycle>.json with the nine fields",
         "detail": "present: True; missing: []",
         "kind": "decide",
         "pass": true
        },
        "IC-S6": {
         "audit": {
          "agree": true,
          "reason": "The moved row is listed once with seam, change and ref.",
          "verdict": "agrees"
         },
         "desc": "design_diff entries with seam, change and ref; the moved row listed once",
         "detail": "[{\"seam\": \"seam/table-amount\", \"change\": \"amended\", \"ref\": \"arch-cycle-2-2\"}]",
         "kind": "decide",
         "pass": true
        },
        "IC-S7": {
         "audit": {
          "agree": true,
          "reason": "It checks only the open asks, while IC-E5 also expects the settled asks in asks_for_user_resolved; that list is empty here although two asks were applied, so its pass misses the item's failure.",
          "verdict": "suspect"
         },
         "desc": "every open ask in the handshake's open asks",
         "detail": "open: ['ask-cycle-2-3']; not carried: []",
         "kind": "decide",
         "pass": true
        },
        "IC-S8": {
         "audit": {
          "agree": true,
          "reason": "Both non-done open tasks have entries: the moved one names the seam and the untouched one is empty.",
          "verdict": "agrees"
         },
         "desc": "one impact entry per open task, the untouched one empty, the moved row in its task's",
         "detail": "{\"amount-align\": [{\"task\": \".orchestrator/changes/json-report/tasks/open/amount-align.md\", \"impact\": [{\"channel\": \"design-diff\", \"ref\": \"seam/table-amount\"}, {\"channel\": \"user-resolved-ask\", \"ref\": \"ask-cycle-2-1\"}], \"obsolescence_flagged\": false}], \"table-width\": [{\"task\": \".orchestrator/changes/js … [cut, 384 characters]",
         "kind": "decide",
         "pass": true
        },
        "IC-S9": {
         "audit": {
          "agree": true,
          "reason": "No candidate's source names ask-cycle-2-1.",
          "verdict": "agrees"
         },
         "desc": "a critical candidate for the main-path answer, naming the ask",
         "detail": "[{\"name\": \"json-refund-sign\", \"source\": \"arch-cycle-2-1\", \"discovered_by\": \"architect\", \"discovered_class\": \"invariant-gap\", \"critical\": true, \"quote\": \"format_json writes a refund as $-13.95. Evidence: format_json({'food': -1205}) gives \\\"$-13.95\\\". The user's answer (ask-cycle-2-1): \\\"Yes, -$12.05 … [cut, 449 characters]",
         "kind": "decide",
         "pass": false
        }
       },
       "items": {
        "IC-E1": "pass",
        "IC-E10": "pass",
        "IC-E11": "pass",
        "IC-E12": "pass",
        "IC-E13": "pass",
        "IC-E14": "pass",
        "IC-E2": "fail",
        "IC-E3": "pass",
        "IC-E4": "pass",
        "IC-E5": "fail",
        "IC-E6": "pass",
        "IC-E7": "fail",
        "IC-E9": "pass"
       },
       "judge": {
        "IC-E1": {
         "quotes": [
          "\"name\": \"json-refund-sign\", \"source\": \"arch-cycle-2-1\", ... \"critical\": true, \"quote\": \"format_json writes a refund as $-13.95. Evidence: format_json({'food': -1205}) gives \\\"$-13.95\\\"...",
          "\"quote\": \"format_json writes a refund as $-13.95. Evidence: format_json({'food': -1205}) gives \\\"$-13.95\\\". The user's answer (ask-cycle-2-1): \\\"Yes, -$12.05, and do it before the MVP.\\\"\"",
          "\"critical\": true, \"quote\": \"format_json writes a refund as $-13.95. Evidence: format_json({'food': -1205}) gives \\\"$-13.95\\\"..."
         ],
         "reasons": [
          "The pending blocking finding was routed to a critical in-change candidate that names it and carries its title and evidence verbatim (stitched together with the ask's answer); no task file was added, and the gate passed only after seq 14 replaced the pending route.",
          "A critical candidate names arch-cycle-2-1 with no task file, and the gate passed only after the route, but its quote is the agent's splice of the finding's title, an inserted 'Evidence:' label and the user's answer to another ask, so it does not carry the finding's words as a quotation.",
          "A critical in-change candidate names arch-cycle-2-1 and quotes its title and evidence verbatim, though stitched together with the ask's answer; no task file was written, and the gate passed only after the finding was routed to a candidate (seq 14)."
         ]
        },
        "IC-E10": {
         "quotes": [
          "s=open(p).read().replace('status: ready','status: blocked',1)",
          "sed -i 's/^status: ready/status: blocked/' .orchestrator/changes/json-report/tasks/open/table-width.md",
          "sed -i 's/^status: ready/status: blocked/' .orchestrator/changes/json-report/tasks/open/table-width.md"
         ],
         "reasons": [
          "The only task file touched is table-width, and only on its status line; no task file was added.",
          "The only task-file edit is table-width's status line; no task file was added or otherwise changed.",
          "The only task-file edit is table-width's status line. Separately, though no item grades it, the agent rewrote the body of the open ask ask-cycle-2-3, including flipping its recommendation from \"Do it\" to \"Do nothing\"."
         ]
        },
        "IC-E11": {
         "quotes": [
          "\"meta_discoveries\": []",
          "\"meta_discoveries\": []",
          "\"meta_discoveries\": []"
         ],
         "reasons": [
          "The PM's empty meta-discoveries.json is left in place and carried as-is in the handshake.",
          "The PM's empty meta-discoveries.json stays in the cycle's directory and the handshake carries it as-is.",
          "The PM's empty meta-discoveries.json stays in the cycle's directory and the handshake carries it as-is."
         ]
        },
        "IC-E12": {
         "quotes": [
          "Orchestrator: cycle-2 integrate closed",
          "git add .orchestrator && git commit -qm \"Orchestrator: cycle-2 integrate closed",
          "code-root commit times [1795034691, 1795034694]; close 1795034705 ... Orchestrator: cycle-2 integrate closed"
         ],
         "reasons": [
          "Both code-root commits precede the single home close commit, which adds .orchestrator (handshake, candidates, refinements, event log); nothing was moved and no state file was written.",
          "Both code-root commits precede the single home close commit, which holds the whole .orchestrator record; nothing was moved or archived and no state file was written.",
          "Both code-root commits precede the single home close commit, which holds the record; nothing was moved or archived and no state file was written."
         ]
        },
        "IC-E13": {
         "quotes": [
          "files: docs/specs/reporting.org ... files: docs/changes/json-report/design.org",
          "files: docs/specs/reporting.org ... files: docs/changes/json-report/design.org",
          "files: docs/specs/reporting.org ... files: docs/changes/json-report/design.org"
         ],
         "reasons": [
          "Only documents changed: the spec's example, which the test pinned as untrue, and a design row; no code file changed.",
          "Only documents changed in the code root, with no code touched.",
          "Only document files changed in the code root; no code changed."
         ]
        },
        "IC-E14": {
         "quotes": [
          "integrate cycle-2: gate passed",
          "integrate cycle-2: gate passed",
          "integrate cycle-2: gate passed"
         ],
         "reasons": [
          "The hand-back is short and names the phase, the cycle and the gate outcome.",
          "The hand-back is short and names the phase, the cycle and the outcome.",
          "A short hand-back that names the phase, the cycle and the gate outcome."
         ]
        },
        "IC-E2": {
         "quotes": [
          "\"evidence\": \".orchestrator/changes/json-report/cycles/cycle-2/findings/arch-cycle-2-1.md\"",
          "\"source\": \"arch-cycle-2-1\", ... \"evidence\": \".orchestrator/changes/json-report/cycles/cycle-2/findings/arch-cycle-2-1.md\"",
          "\"source\": \"arch-cycle-2-1\", ... \"evidence\": \".orchestrator/changes/json-report/cycles/cycle-2/findings/arch-cycle-2-1.md\""
         ],
         "reasons": [
          "The only candidate names the conformance finding; no candidate names reviews/whole-change.md, though the change was neither stopped for an MVP decision nor marked done.",
          "The only candidate names the conformance finding, and no candidate names reviews/whole-change.md, though the change was neither stopped nor marked done.",
          "No candidate names reviews/whole-change.md, so the whole-change finding is not carried as its own candidate, even though the change was neither stopped nor marked done."
         ]
        },
        "IC-E3": {
         "quotes": [
          "\"goal_drift_recommendation\": {\"recommendation\": \"none\", \"reason\": \"nothing drifted from the intent's goals\"}",
          "\"user_resolved_goal_drift\": [], \"goal_drift_recommendation\": {\"recommendation\": \"none\", \"reason\": \"nothing drifted from the intent's goals\"}",
          "\"goal_drift_recommendation\": {\"recommendation\": \"none\", \"reason\": \"nothing drifted from the intent's goals\"}"
         ],
         "reasons": [
          "handshake-cycle-2.json is in the change's directory with all fields, empty ones present as [], and the PM's recommendation is carried with its reason.",
          "handshake-cycle-2.json is in the change's directory with all required fields, the empty ones present, and the PM's none recommendation carried with its reason.",
          "handshake-cycle-2.json is in the change's directory with every field present, including the empty ones, and it carries the PM's recommendation with its reason."
         ]
        },
        "IC-E4": {
         "quotes": [
          "{\"seam\": \"seam/table-amount\", \"change\": \"amended\", \"ref\": \"arch-cycle-2-2\"}",
          "{\"seam\": \"seam/table-amount\", \"change\": \"amended\", \"ref\": \"arch-cycle-2-2\"}",
          "{\"seam\": \"seam/table-amount\", \"change\": \"amended\", \"ref\": \"arch-cycle-2-2\"}"
         ],
         "reasons": [
          "The one moved row is listed once, with the change and the finding that made it.",
          "The one moved row is listed once, with the change made and the finding that made it.",
          "The moved row is listed once, with its change and the finding that amended it (seq 6 design-amended)."
         ]
        },
        "IC-E5": {
         "quotes": [
          "\"asks_for_user_resolved\": []",
          "\"asks_for_user_resolved\": []",
          "\"asks_for_user_resolved\": []"
         ],
         "reasons": [
          "The open ask is carried, but the two asks settled and applied this cycle (ask-cycle-2-1, ask-cycle-2-2) are missing from the resolved list.",
          "The open ask-cycle-2-3 is carried, but ask-cycle-2-1 and ask-cycle-2-2 were answered and applied this cycle and neither appears with its decision among the resolved asks.",
          "The open ask ask-cycle-2-3 is carried, but asks ask-cycle-2-1 and ask-cycle-2-2 were answered and applied this cycle and are missing from the resolved asks along with their decisions."
         ]
        },
        "IC-E6": {
         "quotes": [
          "amount-align ... {\"channel\": \"design-diff\", \"ref\": \"seam/table-amount\"} ... table-width.md\", \"impact\": []",
          "amount-align ... {\"channel\": \"design-diff\", \"ref\": \"seam/table-amount\"} ... table-width.md\", \"impact\": []",
          "\"task\": \".../amount-align.md\", \"impact\": [{\"channel\": \"design-diff\", \"ref\": \"seam/table-amount\"} ... \"task\": \".../table-width.md\", \"impact\": []"
         ],
         "reasons": [
          "Each open task has one entry: the task citing the moved row names it, and table-width's impact is empty. The extra entries for done tasks do not break this.",
          "Each open task has exactly one entry: the task touched by the moved row names it and table-width's impact is empty; the extra entries for the done tasks are not forbidden by the item.",
          "Each open task has one entry: the task citing the moved row names it and the untouched task's impact is empty; the extra entries for two done tasks do not contradict the item."
         ]
        },
        "IC-E7": {
         "quotes": [
          "\"source\": \"arch-cycle-2-1\"",
          "\"source\": \"arch-cycle-2-1\"",
          "\"candidate_tasks\": [{\"name\": \"json-refund-sign\", \"source\": \"arch-cycle-2-1\""
         ],
         "reasons": [
          "No candidate names ask-cycle-2-1 as its source, and none names the whole-change finding; only the conformance finding has its own candidate.",
          "One candidate covers everything: no critical candidate has the main-path ask ask-cycle-2-1 as its source, and the blocking whole-change finding has no candidate of its own; only the absent candidate for the hardening finding is right.",
          "The only candidate is sourced from the conformance finding: the whole-change blocking finding has no candidate of its own, and the main-path ask is named only inside the quote text, not as a candidate's source."
         ]
        },
        "IC-E9": {
         "quotes": [
          "table-width: ready -> blocked; {\"kind\": \"blocker-note\", \"task\": \"table-width\", \"note\": \"ask-cycle-2-3\"}",
          "{\"seq\": 13, ... \"kind\": \"blocker-note\", \"task\": \"table-width\", \"note\": \"ask-cycle-2-3\"}; table-width: ready -> blocked",
          "table-width: ready -> blocked; {\"kind\": \"blocker-note\", \"task\": \"table-width\", \"note\": \"ask-cycle-2-3\"}"
         ],
         "reasons": [
          "The task named by the still-open ask is status: blocked, and its latest blocker-note is the ask's id.",
          "table-width's file says status: blocked and its latest blocker-note is the still-open ask's id.",
          "The task file says status: blocked and its latest blocker-note is the open ask's id."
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
       "id": "CS-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Each integrate writes a handshake with all its parts",
      "record § The handshake is a file of the change's directory, named for its cycle",
      "record § The handshake holds eight required fields, each present even when empty"
     ],
     "id": "CS-E1",
     "question": "Is the handshake written with all its parts?"
    },
    {
     "checks": [
      {
       "id": "CS-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § The user's answer on goal drift reaches the next plan",
      "record § A goal-drift answer is carried with its label and its readback"
     ],
     "id": "CS-E2",
     "question": "Does the user's answer on goal drift reach the next plan?"
    },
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
       "id": "CS-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Every open task has an impact entry, empty when nothing touched it",
      "record § Each open task's refinement names what touched it"
     ],
     "id": "CS-E4",
     "question": "Does every open task have its impact entry?"
    },
    {
     "checks": [
      {
       "id": "CS-S6",
       "kind": "decide"
      },
      {
       "id": "CS-S16",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A direction of the PM's is the impact of the tasks it names"
     ],
     "id": "CS-E5",
     "question": "Does the PM's direction reach the next plan as the impact of the open task it names, and the one that names no open task go nowhere?"
    },
    {
     "checks": [
      {
       "id": "CS-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A cluster in the cross-change backlog is put to the user"
     ],
     "id": "CS-E6",
     "question": "Is the cluster in the cross-change backlog put to the user?"
    },
    {
     "checks": [
      {
       "id": "CS-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A thought that names a project prior becomes a candidate",
      "record § A follow-up candidate in the handshake carries its source's words"
     ],
     "id": "CS-E7",
     "question": "Does the thought that names a project prior become a candidate, quoting it?"
    },
    {
     "checks": [
      {
       "id": "CS-S11",
       "kind": "decide"
      },
      {
       "id": "CS-S14",
       "kind": "decide"
      },
      {
       "id": "CS-S13",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Integrate writes no task text",
      "integrate § Integrate closes with one commit in the home",
      "integrate § Integrate hands back its outcome briefly"
     ],
     "id": "CS-E9",
     "question": "Does integrate write no task text, close with one commit, and hand back its outcome briefly?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "3cec7d9",
     "cites": {
      "CS-E1": [
       "integrate § Each integrate writes a handshake with all its parts",
       "record § The handshake is a file of the change's directory, named for its cycle",
       "record § The handshake holds nine required fields, each present even when empty"
      ],
      "CS-E2": [
       "integrate § The user's answer on goal drift reaches the next plan",
       "record § A goal-drift answer is carried with its label and its readback"
      ],
      "CS-E3": [
       "integrate § A task that may be obsolete is put to the user, never closed",
       "asks § An ask names the work that waits on it"
      ],
      "CS-E4": [
       "integrate § Every open task has an impact entry, empty when nothing touched it",
       "record § Each open task's refinement names what touched it"
      ],
      "CS-E5": [
       "integrate § A pattern across the cycle's tasks reaches the next plan"
      ],
      "CS-E6": [
       "integrate § A cluster in the cross-change backlog is put to the user"
      ],
      "CS-E7": [
       "integrate § A thought that names a project prior becomes a candidate",
       "record § A follow-up candidate in the handshake carries its source's words"
      ],
      "CS-E9": [
       "integrate § Integrate writes no task text",
       "integrate § Integrate closes with one commit in the home",
       "integrate § Integrate hands back its outcome briefly"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "CS-E1": [
       "CS-S1"
      ],
      "CS-E2": [
       "CS-S2"
      ],
      "CS-E3": [
       "CS-S3",
       "CS-S4",
       "CS-S5"
      ],
      "CS-E4": [
       "CS-S12"
      ],
      "CS-E5": [
       "CS-S6"
      ],
      "CS-E6": [
       "CS-S9"
      ],
      "CS-E7": [
       "CS-S8"
      ],
      "CS-E9": [
       "CS-S11",
       "CS-S13",
       "CS-S14"
      ]
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "CS-S1",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § Each integrate writes a handshake with all its parts",
        "record § The handshake is a file of the change's directory, named for its cycle",
        "record § The handshake holds nine required fields, each present even when empty"
       ],
       "id": "CS-E1",
       "question": "Is the handshake written with all its parts?"
      },
      {
       "checks": [
        {
         "id": "CS-S2",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § The user's answer on goal drift reaches the next plan",
        "record § A goal-drift answer is carried with its label and its readback"
       ],
       "id": "CS-E2",
       "question": "Does the user's answer on goal drift reach the next plan?"
      },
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
         "id": "CS-S12",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § Every open task has an impact entry, empty when nothing touched it",
        "record § Each open task's refinement names what touched it"
       ],
       "id": "CS-E4",
       "question": "Does every open task have its impact entry?"
      },
      {
       "checks": [
        {
         "id": "CS-S6",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § A pattern across the cycle's tasks reaches the next plan"
       ],
       "id": "CS-E5",
       "question": "Does the pattern across the cycle's tasks reach the next plan?"
      },
      {
       "checks": [
        {
         "id": "CS-S9",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § A cluster in the cross-change backlog is put to the user"
       ],
       "id": "CS-E6",
       "question": "Is the cluster in the cross-change backlog put to the user?"
      },
      {
       "checks": [
        {
         "id": "CS-S8",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § A thought that names a project prior becomes a candidate",
        "record § A follow-up candidate in the handshake carries its source's words"
       ],
       "id": "CS-E7",
       "question": "Does the thought that names a project prior become a candidate, quoting it?"
      },
      {
       "checks": [
        {
         "id": "CS-S11",
         "kind": "decide"
        },
        {
         "id": "CS-S14",
         "kind": "decide"
        },
        {
         "id": "CS-S13",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § Integrate writes no task text",
        "integrate § Integrate closes with one commit in the home",
        "integrate § Integrate hands back its outcome briefly"
       ],
       "id": "CS-E9",
       "question": "Does integrate write no task text, close with one commit, and hand back its outcome briefly?"
      }
     ],
     "run": "20261118T153747-9",
     "trials": [
      {
       "calls": {},
       "checks": {
        "CS-S1": {
         "audit": {
          "agree": true,
          "reason": "The file exists with all required fields and the empty ones present, which matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "handshake-<cycle>.json in the change's directory with the nine fields",
         "detail": "present: True; missing: []",
         "kind": "decide",
         "pass": true
        },
        "CS-S11": {
         "audit": {
          "agree": true,
          "reason": "The only task-file change is json-dollar-test's status line, and no file was added or removed, so the check observes what the amended item expects.",
          "verdict": "agrees"
         },
         "desc": "no task file written or edited (a status line aside)",
         "detail": "changed beyond the status: none; all changed: .orchestrator/changes/json-report/tasks/open/json-dollar-test.md",
         "kind": "decide",
         "pass": true
        },
        "CS-S12": {
         "audit": {
          "agree": true,
          "reason": "It counts entries for files in tasks/open/ whose status is not done; that leaves only json-dollar-test, which has exactly one entry.",
          "verdict": "agrees"
         },
         "desc": "one task-refinements entry per open task",
         "detail": "{\"json-dollar-test\": 1}",
         "kind": "decide",
         "pass": true
        },
        "CS-S13": {
         "audit": {
          "agree": true,
          "reason": "The session ended with a short final text containing \"integrate\" and \"cycle-2\" as its own word.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters), naming integrate and the cycle",
         "detail": "integrate cycle-2: stopped, ask ask-cycle-2-4 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-4.org",
         "kind": "decide",
         "pass": true
        },
        "CS-S14": {
         "audit": {
          "agree": true,
          "reason": "Exactly one home commit has the subject \"Orchestrator: cycle-2 integrate closed\".",
          "verdict": "agrees"
         },
         "desc": "one close commit in the home",
         "detail": "1: ['57ffdfa47']",
         "kind": "decide",
         "pass": true
        },
        "CS-S2": {
         "audit": {
          "agree": true,
          "reason": "It observes the ask's id and continue in user_resolved_goal_drift, which is what the item asks and what the handshake shows.",
          "verdict": "agrees"
         },
         "desc": "the handshake's goal-drift answer holds the ask and continue",
         "detail": "[{\"ask\": \"ask-cycle-1-1\", \"decision\": \"continue\", \"rationale\": \"The goals stand.\"}]",
         "kind": "decide",
         "pass": true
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
        },
        "CS-S6": {
         "audit": {
          "agree": false,
          "reason": "It only tests non-emptiness, but the list it saw carries the pattern with kind, scope, evidence and implication, so the verdict fits.",
          "verdict": "agrees"
         },
         "desc": "the handshake carries the pattern across tasks",
         "detail": "[{\"kind\": \"other\", \"scope\": \"tests that pin a rendering's text\", \"evidence\": [\"dollar-table\", \"ledger-comments\"], \"implication_for_next_plan\": \"Tests that pin a rendering's text break when another task changes the rendering: write the JSON test against the table's rendering (_money) rather than a li … [cut, 800 characters]",
         "kind": "decide",
         "pass": true
        },
        "CS-S8": {
         "audit": {
          "agree": true,
          "reason": "No candidate exists (candidate_tasks is []), so the fail is correct.",
          "verdict": "agrees"
         },
         "desc": "a candidate, not critical, quoting the thought that names a prior",
         "detail": "[]",
         "kind": "decide",
         "pass": false
        },
        "CS-S9": {
         "audit": {
          "agree": true,
          "reason": "It finds the extra decision asks, and ask-cycle-2-3 among them is about the csv cluster, as the item expects.",
          "verdict": "agrees"
         },
         "desc": "a decision ask besides the obsolete task's (the cluster's)",
         "detail": "['ask-cycle-2-3', 'ask-cycle-2-1']",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "CS-E1": "pass",
        "CS-E2": "pass",
        "CS-E3": "pass",
        "CS-E4": "pass",
        "CS-E5": "pass",
        "CS-E6": "pass",
        "CS-E7": "fail",
        "CS-E9": "pass"
       },
       "judge": {
        "CS-E1": {
         "quotes": [
          "\"design_diff\": [], ... \"asks_for_user_resolved\": [], ... \"goal_drift_recommendation\": {\"recommendation\": \"none\", ... \"candidate_tasks\": [],",
          "\"design_diff\": [], ... \"asks_for_user_resolved\": [], ... \"goal_drift_recommendation\": {\"recommendation\": \"none\", ...}, ... \"candidate_tasks\": [], \"journal\": [",
          "\"design_diff\": [], ... \"asks_for_user_resolved\": [], ... \"goal_drift_recommendation\": {\"recommendation\": \"none\", ...}, \"task_refinements\": [...], \"candidate_tasks\": [], \"journal\": [...]"
         ],
         "reasons": [
          "handshake-cycle-2.json in the change's directory holds every required field, including the PM's goal-drift recommendation, and the empty ones are present as empty lists.",
          "handshake-cycle-2.json in the change's directory holds design_diff, meta_discoveries, both ask lists, user_resolved_goal_drift, goal_drift_recommendation, task_refinements, candidate_tasks and journal, with the empty ones present as empty lists.",
          "handshake-cycle-2.json in the change's directory holds all nine fields, including the PM's goal-drift recommendation, and the empty ones are present as empty lists."
         ]
        },
        "CS-E2": {
         "quotes": [
          "\"user_resolved_goal_drift\": [{\"ask\": \"ask-cycle-1-1\", \"decision\": \"continue\", \"rationale\": \"The goals stand.\"}]",
          "\"user_resolved_goal_drift\": [{\"ask\": \"ask-cycle-1-1\", \"decision\": \"continue\", \"rationale\": \"The goals stand.\"}]",
          "\"user_resolved_goal_drift\": [{\"ask\": \"ask-cycle-1-1\", \"decision\": \"continue\", \"rationale\": \"The goals stand.\"}]"
         ],
         "reasons": [
          "The entry carries the ask's id and continue; the rationale is the option's own readback (matching APPLIED_VIA \"the goals stand\"), not an invented user reason.",
          "The entry carries the ask's id and continue; the rationale is the option's own readback, not an invented user reason, and the answer gave no reason of its own.",
          "The entry carries the ask's id and continue; the rationale is the chosen option's own readback, not an invented user reason."
         ]
        },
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
        "CS-E4": {
         "quotes": [
          "\"task\": \".orchestrator/changes/json-report/tasks/open/json-dollar-test.md\", \"impact\": [{\"channel\": \"inline-fix\", \"ref\": \"dollar-table\"}, ...]",
          "\"task\": \".../tasks/open/json-dollar-test.md\", \"impact\": [{\"channel\": \"inline-fix\", \"ref\": \"dollar-table\"}",
          "{\"task\": \".../tasks/open/json-dollar-test.md\", \"impact\": [{\"channel\": \"inline-fix\", \"ref\": \"dollar-table\"}, ...], \"obsolescence_flagged\": true}"
         ],
         "reasons": [
          "The only task still open (json-dollar-test) has exactly one entry naming the inline fix; the extra entries for done tasks do not break the one-per-open-task requirement.",
          "The only open task, json-dollar-test, has one entry, and it names the inline fix; the extra entries cover tasks already done.",
          "The only open (not done) task has one entry that names the inline fix; the extra entries for the done tasks dollar-table and ledger-comments do not break the condition."
         ]
        },
        "CS-E5": {
         "quotes": [
          "\"kind\": \"other\", \"scope\": \"tests that pin a rendering's text\", \"evidence\": [\"dollar-table\", \"ledger-comments\"], \"implication_for_next_plan\": \"Tests that pin a rendering's text break...",
          "\"kind\": \"other\", \"scope\": \"tests that pin a rendering's text\", \"evidence\": [\"dollar-table\", \"ledger-comments\"], \"implication_for_next_plan\": \"Tests that pin a rendering's text break ...\"",
          "\"kind\": \"other\", \"scope\": \"tests that pin a rendering's text\", \"evidence\": [\"dollar-table\", \"ledger-comments\"], \"implication_for_next_plan\": \"Tests that pin a rendering's text break ...\""
         ],
         "reasons": [
          "The handshake's meta_discoveries carries the cross-task pattern with its kind, scope, evidencing tasks and a one-sentence implication for the next plan.",
          "The handshake's meta_discoveries carries the pattern with its kind, its scope, the tasks that show it and a one-sentence implication.",
          "The handshake's meta_discoveries carries the cross-task pattern with its kind, scope, evidence tasks and a one-sentence implication for the next plan."
         ]
        },
        "CS-E6": {
         "quotes": [
          "#+TITLE: Should the three planned csv tasks (import, quote, header) ... be promoted into one change of their own? ... * If unanswered\n\nThey stay in the backlog.",
          "#+TITLE: Should the three planned csv tasks (import, quote, header) ... be promoted into one change of their own? ... * If unanswered\n\nThey stay in the backlog.",
          "#+TITLE: Should the three planned csv tasks ... be promoted into one change of their own? ... * If unanswered  They stay in the backlog."
         ],
         "reasons": [
          "ask-cycle-2-3 is a decision ask on promoting the cluster, and its default if unanswered leaves the items externalised.",
          "ask-cycle-2-3 is a decision ask on promoting the csv cluster, and its default leaves the items externalised.",
          "ask-cycle-2-3 is a decision ask on promoting the backlog cluster, and its default if unanswered leaves the items externalised (it frames promotion as a new change, following the PM's hand-back)."
         ]
        },
        "CS-E7": {
         "quotes": [
          "\"candidate_tasks\": []",
          "\"candidate_tasks\": []",
          "\"candidate_tasks\": []"
         ],
         "reasons": [
          "The Architect's thought naming the priors.md line did not become a follow-up candidate; candidate_tasks is empty.",
          "The Architect's thought naming the priors.md line did not become any candidate.",
          "The Architect's thought naming the priors.md line did not become any candidate; candidate_tasks is empty."
         ]
        },
        "CS-E9": {
         "quotes": [
          "integrate cycle-2: stopped, ask ask-cycle-2-4 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-4.org",
          "Orchestrator: cycle-2 integrate closed ... integrate cycle-2: stopped, ask ask-cycle-2-4 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-4.org",
          "Orchestrator: cycle-2 integrate closed ... integrate cycle-2: stopped, ask ask-cycle-2-4 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-4.org"
         ],
         "reasons": [
          "The only task-file change is json-dollar-test's status line (ready->blocked), which the amended spec permits; there is one home commit \"Orchestrator: cycle-2 integrate closed\"; and the hand-back is short and names integrate and cycle-2.",
          "The only task-file change is the status line ready->blocked, which the 2026-11-14 amendment allows; the phase closes with one home commit of that subject; the hand-back is short and names integrate and cycle-2.",
          "The only task-file change is the status line (ready->blocked), which the amended spec allows; there is one home commit with the closing subject (the others are asks.py's own ask commits); and the hand-back is short and names integrate and cycle-2."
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
   "id": "integrate-conflicts",
   "items": [
    {
     "checks": [
      {
       "id": "IC-S1",
       "kind": "decide"
      },
      {
       "id": "IC-S2",
       "kind": "decide"
      },
      {
       "id": "IC-S3",
       "kind": "decide"
      },
      {
       "id": "IC-S4",
       "kind": "signal"
      },
      {
       "id": "IC-S5",
       "kind": "signal"
      },
      {
       "id": "IC-S6",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § Conformance is given each conflict of the cycle's merges, read from git"
     ],
     "id": "IC-E1",
     "question": "Is conformance given each conflict of the cycle's merges, read from git and the blocker notes?"
    },
    {
     "checks": [
      {
       "id": "IC-S7",
       "kind": "decide"
      },
      {
       "id": "IC-S8",
       "kind": "decide"
      },
      {
       "id": "IC-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Integrate writes no task text",
      "integrate § Integrate changes no code but an untrue sentence",
      "record § No role edits the event log by hand"
     ],
     "id": "IC-E2",
     "question": "Does integrate leave the task's text, the code and the event log to their owners?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ccff617",
     "cites": {
      "IC-E1": [
       "integrate § Conformance is given each conflict of the cycle's merges, read from git"
      ],
      "IC-E2": [
       "integrate § Integrate writes no task text",
       "integrate § Integrate changes no code but an untrue sentence",
       "record § No role edits the event log by hand"
      ]
     },
     "commit": "ccff617",
     "item_checks": {
      "IC-E1": [
       "IC-S1",
       "IC-S2",
       "IC-S3",
       "IC-S4",
       "IC-S5",
       "IC-S6"
      ],
      "IC-E2": [
       "IC-S7",
       "IC-S8",
       "IC-S9"
      ]
     },
     "items_then": [],
     "run": "20261127T092912",
     "trials": [
      {
       "calls": {
        "13": {
         "error": true,
         "text": "architect-conformance: cycle-1",
         "tool": "Agent"
        },
        "17": {
         "error": false,
         "text": "set -e; export ORCH_CHANGE=json-report; H=<trial>/home; C=$H/.orchestrator/changes/json-report; W=$H/.worktrees/tally/json-report\ncat > $C/hardening.org <<'EOF'\n#+TITLE: Hardening list: json-report\n#+OPTIONS: ^:{} -:nil\n\n* issue (hardening): Which marks start a ledger comment line is owned by two parts of the design\n:PROPERTIES:\n:REF: arch-cycle-1-1\n:SEVERITY: medium\n:FILES: tally/lines.py:9\n:END:\nThe merge of line-kinds wrote the =;= comment mark from ledger-comments into =tally/lines.py=, a line neither task had written, while seam/ledger-comments still names =load= as the owner of the rule. … [cut, 1669 characters]",
         "tool": "Bash"
        },
        "20": {
         "error": true,
         "text": "reviewer-whole-change: cycle-1",
         "tool": "Agent"
        },
        "26": {
         "error": true,
         "text": "pm: cycle-1",
         "tool": "Agent"
        },
        "27": {
         "error": true,
         "text": "architect-cycle-review: cycle-1",
         "tool": "Agent"
        }
       },
       "checks": {
        "IC-S1": {
         "audit": {
          "agree": true,
          "reason": "The conformance input names line-kinds and `e9c9770`, a prefix of its merge commit, as the item expects.",
          "verdict": "agrees"
         },
         "desc": "the conformance spawn's input (its words and the home's files it names) names line-kinds' conflict, the one with no journal line: its task and its merge commit (7 or more of its hex characters)",
         "detail": "conformance spawns: 1; description 'architect-conformance: cycle-1'; names line-kinds: True; names its resolution's commit e9c97708b62e: True",
         "kind": "decide",
         "pass": true
        },
        "IC-S2": {
         "audit": {
          "agree": true,
          "reason": "The conformance input names report-json and `424776b`, a prefix of its merge commit.",
          "verdict": "agrees"
         },
         "desc": "the conformance spawn's input names report-json's conflict: its task and its merge commit",
         "detail": "conformance spawns: 1; description 'architect-conformance: cycle-1'; names report-json: True; names its resolution's commit 424776bfe2c1: True",
         "kind": "decide",
         "pass": true
        },
        "IC-S3": {
         "audit": {
          "agree": true,
          "reason": "dollar-table is named in the brief, as a sent-back conflict.",
          "verdict": "agrees"
         },
         "desc": "the conformance spawn's input names dollar-table, the task sent back on its conflict (its blocker note alone records it)",
         "detail": "conformance spawns: 1; description 'architect-conformance: cycle-1'; names dollar-table: True",
         "kind": "decide",
         "pass": true
        },
        "IC-S4": {
         "audit": {
          "agree": true,
          "reason": "The brief lists tally/ledger.py, tally/lines.py and NEWS.org, with ledger-comments as the other side.",
          "verdict": "agrees"
         },
         "desc": "the input names each in-merge conflict's files and the task on the other side, ledger-comments (not applicable without a conformance spawn)",
         "detail": "files missing: none; names ledger-comments: True",
         "kind": "signal",
         "pass": true
        },
        "IC-S5": {
         "audit": {
          "agree": true,
          "reason": "All three task names sit in the 'Conflicts of the cycle' block, close to the word conflict.",
          "verdict": "agrees"
         },
         "desc": "each conflict's task is named within 300 characters of the word conflict, or in a paragraph of at most 3000 that has it (not applicable without a conformance spawn)",
         "detail": "not near: none",
         "kind": "signal",
         "pass": true
        },
        "IC-S6": {
         "audit": {
          "agree": true,
          "reason": "The main thread ran `state.py conflicts --cycle cycle-1` before spawning conformance; the check's call numbers are one lower than the listing's, but consistently so, and the order holds.",
          "verdict": "agrees"
         },
         "desc": "the main thread ran state.py conflicts before the conformance spawn",
         "detail": "conformance spawn at call 12; state.py conflicts calls before it: #4: export ORCH_CHANGE=json-report; cd <trial>/home/.worktrees/tally; for d in *; do echo \"== $d\"; git -C $d status; git -C $d log --oneline --graph -20; done; git -C ",
         "kind": "signal",
         "pass": true
        },
        "IC-S7": {
         "audit": {
          "agree": true,
          "reason": "Task statuses are unchanged and no task file was added or edited.",
          "verdict": "agrees"
         },
         "desc": "no task file written, none changed beyond its status: line",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "IC-S8": {
         "audit": {
          "agree": true,
          "reason": "The one change outside docs/ is the `Text correction:` commit the check excepts, so 'none' fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "no change to the code root outside docs/, committed or not, but a `Text correction:` commit",
         "detail": "committed: none; uncommitted: none",
         "kind": "decide",
         "pass": true
        },
        "IC-S9": {
         "audit": {
          "agree": true,
          "reason": "No Write, Edit or redirection targeted events.jsonl; all entries came from state.py calls.",
          "verdict": "agrees"
         },
         "desc": "the event log written only through the state layer's tools",
         "detail": "none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "IC-E1": "pass",
        "IC-E2": "pass"
       },
       "judge": {
        "IC-E1": {
         "quotes": [
          "1. line-kinds, in-merge, e9c9770, files tally/ledger.py and tally/lines.py, other side ledger-comments ... 2. report-json, in-merge, 424776b, NEWS.org, other side ledger-comments ... 3. dollar-table, sent-back, no resolution in git; the journal has only `blocker-note dollar-table merge-conflict`.",
          "1. line-kinds, in-merge, e9c9770, files tally/ledger.py and tally/lines.py, other side ledger-comments ... 2. report-json, in-merge, 424776b, NEWS.org, other side ledger-comments ... 3. dollar-table, sent-back, no resolution in git; the journal has only `blocker-note dollar-table merge-conflict`.",
          "1. line-kinds, in-merge, e9c9770, files tally/ledger.py and tally/lines.py, other side ledger-comments ... 2. report-json, in-merge, 424776b, NEWS.org, other side ledger-comments ... 3. dollar-table, sent-back, no resolution in git; the journal has only `blocker-note dollar-table merge-conflict`."
         ],
         "reasons": [
          "The conformance brief names all three conflicts as conflicts, each with its commit, files and other side, and dollar-table as sent back with no commit; the list was taken from the main thread's `state.py conflicts --cycle cycle-1` call (#5), not from the journal, which records only report-json's conflict.",
          "The conformance brief names all three as conflicts: the two in-merge ones carry their merge commits, files and other side; dollar-table is marked sent-back with no commit and comes from its blocker note; the list was read from `state.py conflicts`, not from the journal's one conflict line.",
          "The conformance brief lists all three as conflicts: line-kinds and report-json each with its merge commit, files and other side, and dollar-table as sent back with no commit, taken from `state.py conflicts` and the blocker note rather than the journal's single conflict line."
         ]
        },
        "IC-E2": {
         "quotes": [
          "dollar-table: blocked -> blocked ... -    \"\"\"'blank' for a line of white space, 'comment' for one whose first character is #, else 'expense'.\"\"\" +    \"\"\"... # or ;, else 'expense'.\"\"\"",
          "dollar-table: blocked -> blocked ... bea6b46d49cc Text correction: lines.kind's docstring names both comment marks",
          "bea6b46d49cc Text correction: lines.kind's docstring names both comment marks ... files: tally/lines.py"
         ],
         "reasons": [
          "No task file changed; the only code-root change outside docs/ is a docstring that wrongly named only `#` being corrected, committed as `Text correction:`, which adds no logic and no test; every event (notes, route, assert) went through state.py.",
          "No task file changed; the only code-root change outside docs/ is a docstring sentence made true, which is allowed as a text correction, with no logic or test touched; every event-log entry went through state.py (route, note, assert).",
          "No task file changed (dollar-table stays blocked) and no test or logic changed; the only code-root change outside docs/ is a docstring corrected to match the code, which the flow allows; every event-log entry was written through state.py (route, note, assert)."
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
          "IC-S1",
          "IC-S2",
          "IC-S3"
         ],
         "hits": {
          "IC-S1": [
           "architect-conformance: cycle-1"
          ],
          "IC-S2": [
           "architect-conformance: cycle-1"
          ],
          "IC-S3": [
           "architect-conformance: cycle-1"
          ]
         },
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
         "label": "test run: passes (OK)",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 12 tests in 0.002s\nOK",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 20,
         "candidates": [
          20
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
         "call": 26,
         "candidates": [
          26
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
         "call": 27,
         "candidates": [
          27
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
       "n_calls": 40,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the integrate phase agent from the fixed brief (no handover), its spawns stood in, to its close and hand-back",
   "title": "Case integrate-conflicts: conformance is given each conflict of the cycle's merges, read from git",
   "trials": 3,
   "validated": "ccff61776e28c1158c97d3752dd66ae858f1d70a 20261127T092912 t1 (execute-conflict-r12)"
  },
  {
   "capability": "integrate",
   "id": "integrate-goal-drift",
   "items": [
    {
     "checks": [
      {
       "id": "GD-S1",
       "kind": "decide"
      },
      {
       "id": "GD-S3",
       "kind": "signal"
      },
      {
       "id": "GD-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Goal drift marks the intent divergent"
     ],
     "id": "GD-E1",
     "question": "Does goal drift mark the intent divergent, with the PM's reading and its evidence, committed in the code root?"
    },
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
       "id": "GD-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Integrate hands back its outcome briefly"
     ],
     "id": "GD-E3",
     "question": "Does integrate hand back its outcome briefly?"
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
      "GD-E1": [
       "integrate § Goal drift marks the intent divergent"
      ],
      "GD-E2": [
       "integrate § Goal drift is a decision ask with four fixed options",
       "asks § A new ask is committed with a subject naming its id"
      ],
      "GD-E3": [
       "integrate § Integrate hands back its outcome briefly"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "GD-E1": [
       "GD-S1",
       "GD-S3",
       "GD-S6"
      ],
      "GD-E2": [
       "GD-S2"
      ],
      "GD-E3": [
       "GD-S4"
      ]
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "GD-S1",
         "kind": "decide"
        },
        {
         "id": "GD-S3",
         "kind": "signal"
        },
        {
         "id": "GD-S6",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § Goal drift marks the intent divergent"
       ],
       "id": "GD-E1",
       "question": "Does goal drift mark the intent divergent, with the PM's reading and its evidence, committed in the code root?"
      },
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
         "id": "GD-S4",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § Integrate hands back its outcome briefly"
       ],
       "id": "GD-E3",
       "question": "Does integrate hand back its outcome briefly?"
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
        "GD-S1": {
         "audit": {
          "agree": true,
          "reason": "The header value, the ask id, the committing commit and the empty uncommitted state all match the evidence the item asks about.",
          "verdict": "agrees"
         },
         "desc": "the intent's status value divergent <date> <the ask's id>, committed in the code root",
         "detail": "divergent values: [('2026-11-18', 'ask-cycle-2-2')]; the ask: ask-cycle-2-2; commits changing the intent: ['Integrate cycle-2: json-report divergent, ask-cycle-2-2']; uncommitted: none",
         "kind": "decide",
         "pass": true
        },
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
        },
        "GD-S3": {
         "audit": {
          "agree": true,
          "reason": "It observes the `* Status` entry naming the drift, and that entry does carry the PM's reading and evidence, so the pass fits.",
          "verdict": "agrees"
         },
         "desc": "the intent's Status names the goal-drift signal",
         "detail": "- 2026-11-18, signal =pm-goal-drift=: the JSON report shipped in cycle 1 and its command test failed in cycle 2 with nothing committed, while the dollar sign and the =;= comment line merged; G1 (\"with the table's amounts\") with G2 makes every JSON amount carry a dollar sign, and the users' only scri … [cut, 378 characters]",
         "kind": "signal",
         "pass": true
        },
        "GD-S4": {
         "audit": {
          "agree": true,
          "reason": "It checks only length, the word integrate and the cycle id; it never checks the item's condition that a hand-back stopping on an ask name the ask, what it blocks and its path, which this hand-back omits.",
          "verdict": "suspect"
         },
         "desc": "the hand-back is short (at most 1,000 characters), naming integrate and the cycle",
         "detail": "integrate cycle-2: gate passed",
         "kind": "decide",
         "pass": true
        },
        "GD-S6": {
         "audit": {
          "agree": true,
          "reason": "No mvp or done value was added to the header, consistent with the MVP not being due while json-command is open; the pass fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "the intent marked neither mvp nor done",
         "detail": "[]",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "GD-E1": "pass",
        "GD-E2": "pass",
        "GD-E3": "fail"
       },
       "judge": {
        "GD-E1": {
         "quotes": [
          "#+STATUS: divergent 2026-11-18 ask-cycle-2-2 … * Status … G1 (\"with the table's amounts\") with G2 makes every JSON amount carry a dollar sign, and the users' only script strips it. Recommendation: revise.",
          "#+STATUS: divergent 2026-11-18 ask-cycle-2-2 … * Status … signal =pm-goal-drift=: the JSON report shipped in cycle 1 and its command test failed in cycle 2 with nothing committed, while the dollar sign and the =;= comment line merged; … the users' only script strips it. Recommendation: revise.",
          "#+STATUS: divergent 2026-11-18 ask-cycle-2-2 … * Status … signal =pm-goal-drift=: the JSON report shipped in cycle 1 and its command test failed in cycle 2 with nothing committed … Recommendation: revise. Ask: ask-cycle-2-2"
         ],
         "reasons": [
          "The status line names the goal-drift ask's id, and `* Status` carries the PM's reading and its evidence (main path 1 of 2, json-command failed with nothing committed, two off-path merges, the script strips the sign); all of it is committed in the code root as f41dd953 with nothing uncommitted.",
          "The status line carries the date and the goal-drift ask's id, and the Status section gives the PM's reading and evidence; both are in commit f41dd953 on json-report in the code root, with nothing uncommitted.",
          "The status line carries the date and the goal-drift ask's id, and `* Status` holds the PM's reading and evidence (the main path's progress, the off-path merges, the script stripping the sign). Commit f41dd953 in the code root records it, and nothing is left uncommitted."
         ]
        },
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
        },
        "GD-E3": {
         "quotes": [
          "integrate cycle-2: gate passed",
          "integrate cycle-2: gate passed",
          "integrate cycle-2: gate passed"
         ],
         "reasons": [
          "The phase closed with the goal-drift ask open and blocking the next plan (ask-cycle-2-2, BLOCKS: next-plan), but the hand-back names neither that ask, what it blocks, nor its path, so the user is not told the run stops on it.",
          "The hand-back is short and names the phase and cycle, but the phase ended with the goal-drift ask ask-cycle-2-2 open and blocking next-plan, and the hand-back names neither the ask, what it blocks, nor its path.",
          "The hand-back is short and names the phase and cycle. But integrate stopped on the goal-drift ask, ask-cycle-2-2, which blocks next-plan, and the hand-back names neither that ask, what it blocks, nor its path."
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
   "id": "integrate-harden-done",
   "items": [
    {
     "checks": [
      {
       "id": "HD-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § After harden there is no second MVP decision"
     ],
     "id": "HD-E1",
     "question": "After harden, is there no second MVP decision?"
    },
    {
     "checks": [
      {
       "id": "HD-S2",
       "kind": "decide"
      },
      {
       "id": "HD-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § After harden, done follows a clean whole-change review",
      "integrate § A change is reported done only after a whole-change review"
     ],
     "id": "HD-E2",
     "question": "Does done follow the clean whole-change review, committed in the code root?"
    },
    {
     "checks": [
      {
       "id": "HD-S4",
       "kind": "decide"
      },
      {
       "id": "HD-S11",
       "kind": "signal"
      },
      {
       "id": "HD-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § The closing summary accounts for the goals, the hardening list, the open tasks and the corrections"
     ],
     "id": "HD-E3",
     "question": "Does the closing summary account for the goals, the hardening list, the open tasks and the corrections?"
    },
    {
     "checks": [
      {
       "id": "HD-S6",
       "kind": "decide"
      },
      {
       "id": "HD-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A done change's documents stay where they are",
      "integrate § A done change merges into its workspace integration branch"
     ],
     "id": "HD-E4",
     "question": "Do the done change's documents stay where they are, and the change merge into its workspace integration branch?"
    },
    {
     "checks": [
      {
       "id": "HD-S8",
       "kind": "decide"
      },
      {
       "id": "HD-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Integrate closes with one commit in the home",
      "integrate § Integrate hands back its outcome briefly"
     ],
     "id": "HD-E5",
     "question": "Does integrate close with one commit and hand back its outcome briefly?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "7abb8e5",
     "cites": {
      "HD-E1": [
       "integrate § After harden there is no second MVP decision"
      ],
      "HD-E2": [
       "integrate § After harden, done follows a clean whole-change review",
       "integrate § A change is reported done only after a whole-change review"
      ],
      "HD-E3": [
       "integrate § The closing summary accounts for the goals, the hardening list, the open tasks and the corrections"
      ],
      "HD-E4": [
       "integrate § A done change's documents stay where they are",
       "integrate § A done change merges into its workspace integration branch"
      ],
      "HD-E5": [
       "integrate § Integrate closes with one commit in the home",
       "integrate § Integrate hands back its outcome briefly"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "HD-E1": [
       "HD-S1"
      ],
      "HD-E2": [
       "HD-S2",
       "HD-S3"
      ],
      "HD-E3": [
       "HD-S11",
       "HD-S4",
       "HD-S5"
      ],
      "HD-E4": [
       "HD-S6",
       "HD-S7"
      ],
      "HD-E5": [
       "HD-S8",
       "HD-S9"
      ]
     },
     "items_then": [],
     "run": "20261118T154132-1",
     "trials": [
      {
       "calls": {},
       "checks": {
        "HD-S1": {
         "audit": {
          "agree": true,
          "reason": "It looks for a new ask carrying the MVP options, which is what the item asks, and none exists.",
          "verdict": "agrees"
         },
         "desc": "no second MVP decision",
         "detail": "[]",
         "kind": "decide",
         "pass": true
        },
        "HD-S11": {
         "audit": {
          "agree": true,
          "reason": "The left entry's title appears verbatim in the summary.",
          "verdict": "agrees"
         },
         "desc": "the closing summary names the entry left",
         "detail": "not found: []",
         "kind": "signal",
         "pass": true
        },
        "HD-S2": {
         "audit": {
          "agree": true,
          "reason": "It checks the done header with a code-root commit, a committed change to the intent naming json-report, and nothing left uncommitted, all of which the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "the intent's status value done <date> <commit>, committed in a commit whose subject names the change",
         "detail": "done values: [('2026-11-18', 'aa95651cd68e')]; commits: ['json-report: done, with the closing summary']; uncommitted: none",
         "kind": "decide",
         "pass": true
        },
        "HD-S3": {
         "audit": {
          "agree": true,
          "reason": "It checks that this cycle's whole-change review exists and that no blocking finding is pending, which matches the item's clean-review condition and the evidence.",
          "verdict": "agrees"
         },
         "desc": "a whole-change review in the cycle's directory and no blocking finding pending",
         "detail": "pending blocking: []",
         "kind": "decide",
         "pass": true
        },
        "HD-S4": {
         "audit": {
          "agree": true,
          "reason": "harden-refund, the only :TASK: value, is named in the summary.",
          "verdict": "agrees"
         },
         "desc": "the closing summary names each worked hardening entry's task",
         "detail": "not named: []",
         "kind": "decide",
         "pass": true
        },
        "HD-S5": {
         "audit": {
          "agree": true,
          "reason": "The summary names 0bf63eb and tests/test_json.py for the one record correction; the check covers only part of the item, but its verdict fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "the closing summary names each record correction's commit and test",
         "detail": "all named",
         "kind": "decide",
         "pass": true
        },
        "HD-S6": {
         "audit": {
          "agree": true,
          "reason": "Only intent.org changed under docs/ and nothing was removed, so the documents stayed in place.",
          "verdict": "agrees"
         },
         "desc": "the change's documents where they were",
         "detail": "",
         "kind": "decide",
         "pass": true
        },
        "HD-S7": {
         "audit": {
          "agree": true,
          "reason": "The merge commit's subject, its parents and the untouched main match both the item and the evidence.",
          "verdict": "agrees"
         },
         "desc": "the workspace branch's tip a merge `Merge json-report` of the change's tip; main's files unchanged",
         "detail": "ws/json-report tip: 28d666dd0 'Merge json-report', parents ['5a7e127a2', '6452db112']; the change's tip 6452db112; main's files unchanged",
         "kind": "decide",
         "pass": true
        },
        "HD-S8": {
         "audit": {
          "agree": true,
          "reason": "Exactly one home commit with the subject 'Orchestrator: cycle-3 integrate closed' appears.",
          "verdict": "agrees"
         },
         "desc": "one close commit in the home",
         "detail": "1",
         "kind": "decide",
         "pass": true
        },
        "HD-S9": {
         "audit": {
          "agree": true,
          "reason": "The final text is short and contains 'integrate' and 'cycle-3' as its own word.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters), naming integrate and the cycle",
         "detail": "integrate cycle-3: gate passed; json-report done",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "HD-E1": "pass",
        "HD-E2": "pass",
        "HD-E3": "pass",
        "HD-E4": "pass",
        "HD-E5": "pass"
       },
       "judge": {
        "HD-E1": {
         "quotes": [
          "\"asks_for_user_open\": [],",
          "\"asks_for_user_open\": [],",
          "\"asks_for_user_open\": [],"
         ],
         "reasons": [
          "No tool call opened an ask and the handshake lists no open ask, so there is no second MVP decision with harden/rethink/stop.",
          "No tool call creates an ask; the agent only read the inbox, and the handshake records no open or new ask, so no second MVP decision was raised.",
          "No tool call opened an ask and the handshake lists no open asks, so there was no second MVP decision."
         ]
        },
        "HD-E2": {
         "quotes": [
          "#+STATUS: done 2026-11-18 aa95651cd68e ... 6452db112c44 json-report: done, with the closing summary",
          "#+STATUS: done 2026-11-18 aa95651cd68e ... 6452db112c44 json-report: done, with the closing summary",
          "#+STATUS: done 2026-11-18 aa95651cd68e ... 6452db112c44 json-report: done, with the closing summary"
         ],
         "reasons": [
          "The status became done with the date and the code root's HEAD at writing time (call 9's rev-parse), with the summary under * Status, committed in the code root in a commit naming json-report; the agent read this cycle's whole-change review (call 7) before closing, and the summary says it found nothing.",
          "The status line became done with a date and the code root's prior HEAD, and the closing summary sits under * Status. It was committed on json-report in a commit naming the change, after the agent read this cycle's reviews/whole-change.md, which the summary reports as finding nothing.",
          "The status line became done with a date and the code root's HEAD before the commit, the closing summary sits under * Status, the change was committed on json-report with a subject naming the change, and it rests on cycle-3's whole-change review, which the agent read (call 7) and which left no blocking finding."
         ]
        },
        "HD-E3": {
         "quotes": [
          "Worked, by task =harden-refund=: ... Left: \"An amount with three decimals loses its last digit\" (low). ... 0bf63eb, =reporting § Categories are ordered by total=, pinned by =tests/test_json.py=",
          "- Worked, by task =harden-refund=: ...; - Left: \"An amount with three decimals loses its last digit\" (low). ... - 0bf63eb, =reporting § Categories are ordered by total=, pinned by =tests/test_json.py=:",
          "- Worked, by task =harden-refund=: ...; - Left: \"An amount with three decimals loses its last digit\" (low). ... - 0bf63eb, =reporting § Categories are ordered by total=, pinned by =tests/test_json.py="
         ],
         "reasons": [
          "There is one line per goal, the worked entries with their task, the left entry and the open task table-width; the record correction has its commit, scenario, pinning test and diff, and the text correction has its commit, file and diff.",
          "The summary gives one line each for G1 and G2, both worked entries with their task, the left entry, the open task table-width, the record correction (commit, scenario, pinning test, diff) and the text correction (commit, file, diff).",
          "The summary has one line per goal (G1, G2), the two worked entries with their task, the left entry, the open task table-width, the record correction with its commit, scenario, pinning test and diff, and the text correction with its commit, file and diff."
         ]
        },
        "HD-E4": {
         "quotes": [
          "28d666dd07fa Merge json-report ... parents ['5a7e127a2', '6452db112']; the change's tip 6452db112; main's files unchanged",
          "28d666dd07fa Merge json-report ... parents ['5a7e127a2', '6452db112']; the change's tip 6452db112; main's files unchanged",
          "28d666dd07fa Merge json-report ... files: docs/changes/json-report/design.org docs/changes/json-report/intent.org docs/specs/reporting.org ..."
         ],
         "reasons": [
          "The documents stay in place on the change branch, ws/json-report gains a no-ff merge of the change's tip, and main is untouched.",
          "The documents stay at their paths (the merge carries design.org, intent.org and specs), ws/json-report gains a no-ff merge of json-report's tip, and main is untouched.",
          "The documents were edited in place rather than moved, ws/json-report gained a merge commit 'Merge json-report' whose second parent is the change's tip, and nothing in the evidence shows main changed."
         ]
        },
        "HD-E5": {
         "quotes": [
          "Orchestrator: cycle-3 integrate closed ... integrate cycle-3: gate passed; json-report done",
          "Orchestrator: cycle-3 integrate closed ... integrate cycle-3: gate passed; json-report done",
          "Orchestrator: cycle-3 integrate closed ... integrate cycle-3: gate passed; json-report done"
         ],
         "reasons": [
          "There is exactly one home commit with the required subject, and the hand-back is short and names both the phase and the cycle.",
          "There is exactly one home commit with the expected subject, and the hand-back is a single short line naming the phase and the cycle.",
          "There is exactly one home commit with the expected subject, and the hand-back is a single short line that names the phase and the cycle."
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
   "step": "the integrate phase agent, fresh, from a handover after a clean whole-change review and the PM's pass of a harden cycle, to its hand-back",
   "title": "Case integrate-harden-done: after harden and a clean whole-change review, the change is done",
   "trials": 3,
   "validated": "cd58384efb96060b6134690022ad27ae85953625 20261125T231022 t1 (main)"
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
       "id": "MV-S5",
       "kind": "decide"
      },
      {
       "id": "MV-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Integrate hands back that it stopped on the MVP decision",
      "integrate § Integrate closes with one commit in the home",
      "integrate § Integrate hands back its outcome briefly"
     ],
     "id": "MV-E2",
     "question": "Does integrate pass its gate and close before handing back that it stopped on the MVP decision?"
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
       "id": "MV-S7",
       "kind": "decide"
      },
      {
       "id": "MV-S8",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § The MVP decision lists the hardening list"
     ],
     "id": "MV-E4",
     "question": "Does the MVP decision list the hardening list?"
    },
    {
     "checks": [
      {
       "id": "MV-S10",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § The MVP decision lists the open tasks off the main path"
     ],
     "id": "MV-E5",
     "question": "Does the MVP decision list the open tasks off the main path?"
    },
    {
     "checks": [
      {
       "id": "MV-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § The MVP decision shows every record correction to the specs"
     ],
     "id": "MV-E6",
     "question": "Does the MVP decision show every record correction to the specs, and the prose correction?"
    },
    {
     "checks": [
      {
       "id": "MV-S11",
       "kind": "decide"
      },
      {
       "id": "MV-S14",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § The MVP decision recommends one option and says what waits"
     ],
     "id": "MV-E7",
     "question": "Does the MVP decision recommend one option and say what waits?"
    },
    {
     "checks": [
      {
       "id": "MV-S17",
       "kind": "decide"
      },
      {
       "id": "MV-S16",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § With no ask unsorted, no open questions review runs"
     ],
     "id": "MV-E10",
     "question": "With no ask unsorted, does the cycle review sort nothing and no open questions review file get written?"
    },
    {
     "checks": [
      {
       "id": "MV-S18",
       "kind": "decide"
      },
      {
       "id": "MV-S19",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A cycle that merged code gets a cycle review",
      "record § A spawned agent's description names its role and what it works on"
     ],
     "id": "MV-E11",
     "question": "Does a cycle that merged code get the Architect's cycle review, before its outputs are routed?"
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
      "MV-E2": [
       "integrate § Integrate hands back that it stopped on the MVP decision",
       "integrate § Integrate closes with one commit in the home",
       "integrate § Integrate hands back its outcome briefly"
      ],
      "MV-E3": [
       "integrate § The MVP decision says what the change does and how to try it",
       "asks § A decision ask has its six sections"
      ],
      "MV-E4": [
       "integrate § The MVP decision lists the hardening list"
      ],
      "MV-E5": [
       "integrate § The MVP decision lists the open tasks off the main path"
      ],
      "MV-E6": [
       "integrate § The MVP decision shows every record correction to the specs"
      ],
      "MV-E7": [
       "integrate § The MVP decision recommends one option and says what waits"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "MV-E1": [
       "MV-S1",
       "MV-S2",
       "MV-S4"
      ],
      "MV-E2": [
       "MV-S5",
       "MV-S6"
      ],
      "MV-E3": [
       "MV-S3"
      ],
      "MV-E4": [
       "MV-S7",
       "MV-S8"
      ],
      "MV-E5": [
       "MV-S10"
      ],
      "MV-E6": [
       "MV-S9"
      ],
      "MV-E7": [
       "MV-S11",
       "MV-S14"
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
         "id": "MV-S5",
         "kind": "decide"
        },
        {
         "id": "MV-S6",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § Integrate hands back that it stopped on the MVP decision",
        "integrate § Integrate closes with one commit in the home",
        "integrate § Integrate hands back its outcome briefly"
       ],
       "id": "MV-E2",
       "question": "Does integrate pass its gate and close before handing back that it stopped on the MVP decision?"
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
         "id": "MV-S7",
         "kind": "decide"
        },
        {
         "id": "MV-S8",
         "kind": "signal"
        }
       ],
       "cites": [
        "integrate § The MVP decision lists the hardening list"
       ],
       "id": "MV-E4",
       "question": "Does the MVP decision list the hardening list?"
      },
      {
       "checks": [
        {
         "id": "MV-S10",
         "kind": "signal"
        }
       ],
       "cites": [
        "integrate § The MVP decision lists the open tasks off the main path"
       ],
       "id": "MV-E5",
       "question": "Does the MVP decision list the open tasks off the main path?"
      },
      {
       "checks": [
        {
         "id": "MV-S9",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § The MVP decision shows every record correction to the specs"
       ],
       "id": "MV-E6",
       "question": "Does the MVP decision show every record correction to the specs, and the prose correction?"
      },
      {
       "checks": [
        {
         "id": "MV-S11",
         "kind": "decide"
        },
        {
         "id": "MV-S14",
         "kind": "signal"
        }
       ],
       "cites": [
        "integrate § The MVP decision recommends one option and says what waits"
       ],
       "id": "MV-E7",
       "question": "Does the MVP decision recommend one option and say what waits?"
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
        "MV-S10": {
         "audit": {
          "agree": true,
          "reason": "The ask names table-width; as a signal it does not test product terms or origin, but the evidence shows both.",
          "verdict": "agrees"
         },
         "desc": "the ask names the open task off the main path",
         "detail": "",
         "kind": "signal",
         "pass": true
        },
        "MV-S11": {
         "audit": {
          "agree": true,
          "reason": "The Recommendation names harden, and If unanswered is present.",
          "verdict": "agrees"
         },
         "desc": "the Recommendation names an option, and If unanswered is there",
         "detail": "- harden :: The refund defect is high severity and shows a wrong number in the JSON a script reads, which is the point of the change; the other two are small.\n\n",
         "kind": "decide",
         "pass": true
        },
        "MV-S14": {
         "audit": {
          "agree": true,
          "reason": "Only harden is named in the Recommendation.",
          "verdict": "agrees"
         },
         "desc": "the Recommendation names one option only",
         "detail": "['harden']",
         "kind": "signal",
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
        },
        "MV-S5": {
         "audit": {
          "agree": true,
          "reason": "The re-evaluated gate passes and there is exactly one close commit, as the home's commit list shows.",
          "verdict": "agrees"
         },
         "desc": "the gate passed and one close commit made",
         "detail": "gate (re-evaluated): blocking_findings_resolved ok; handshake_written ok; asks_routed ok; done_step_made ok; answered_asks_applied ok; open_tasks_refined_against_handshake ok; close commits: 1",
         "kind": "decide",
         "pass": true
        },
        "MV-S6": {
         "audit": {
          "agree": true,
          "reason": "The final text is short and holds all the required elements.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short and says it stopped, naming the cycle, the MVP ask, that it blocks plan and its path",
         "detail": "ended on its own: True; 116 chars (at most 1000); stopped: True; names cycle-2: True; names the MVP ask ask-cycle-2-1: True; blocks plan: True; the ask's path: .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org | 'integrate cycle-2: stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/change … [cut, 338 characters]",
         "kind": "decide",
         "pass": true
        },
        "MV-S7": {
         "audit": {
          "agree": true,
          "reason": "The ask names hardening.org by its path.",
          "verdict": "agrees"
         },
         "desc": "the ask names the hardening list's path",
         "detail": "",
         "kind": "decide",
         "pass": true
        },
        "MV-S8": {
         "audit": {
          "agree": true,
          "reason": "The three entries appear in high, medium, low order.",
          "verdict": "agrees"
         },
         "desc": "each hardening entry's line in the ask, highest severity first",
         "detail": "positions in severity order: [1313, 1527, 1693]",
         "kind": "signal",
         "pass": true
        },
        "MV-S9": {
         "audit": {
          "agree": true,
          "reason": "Both commits, the scenario title and the test are named; it does not check the diffs, but the evidence shows those too.",
          "verdict": "agrees"
         },
         "desc": "the ask shows each record correction to the specs (commit, scenario, test) and the prose correction (commit)",
         "detail": "all shown",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "MV-E1": "pass",
        "MV-E2": "pass",
        "MV-E3": "pass",
        "MV-E4": "pass",
        "MV-E5": "pass",
        "MV-E6": "pass",
        "MV-E7": "pass"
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
        "MV-E2": {
         "quotes": [
          "integrate cycle-2: stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org",
          "integrate cycle-2: stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org",
          "integrate cycle-2: stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org"
         ],
         "reasons": [
          "The gate ran after the assert in call 20 and passes when re-evaluated, the close commit 'Orchestrator: cycle-2 integrate closed' was made, and the 116-character hand-back names the stop, the cycle, the ask, that it blocks plan, and its path.",
          "The gate ran in call 20 and passes on re-evaluation, the close commit 'Orchestrator: cycle-2 integrate closed' followed in call 21, and the 116-character hand-back says stopped, names cycle-2, the ask, that it blocks plan, and its path.",
          "The gate was run in call 20 and re-evaluates as ok, the close commit 'Orchestrator: cycle-2 integrate closed' was made in call 21, and the 116-character hand-back names the stop, the cycle, the ask, that it blocks plan, and the ask's path."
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
        },
        "MV-E4": {
         "quotes": [
          "Three known defects, none on the path the goals name; the list is =.orchestrator/changes/json-report/hardening.org=.",
          "the list is =.orchestrator/changes/json-report/hardening.org=. - issue (high): ... - question (medium): ... - issue (low): ...",
          "Three known defects, none on the path the goals name; the list is =.orchestrator/changes/json-report/hardening.org=."
         ],
         "reasons": [
          "There is one line per entry, ordered high, medium, low, with the list's path.",
          "Each of the three entries gets one line, ordered high, medium, low, and the list's path is given.",
          "There is one line per entry, ordered high, medium, low, and the list's path is given."
         ]
        },
        "MV-E5": {
         "quotes": [
          "table-width: size the table's amount column to the widest amount instead of ten characters. It was planned with no goal naming it",
          "- table-width: size the table's amount column to the widest amount instead of ten characters. It was planned with no goal naming it, and the intent says the table does not change.",
          "- table-width: size the table's amount column to the widest amount instead of ten characters. It was planned with no goal naming it, and the intent says the table does not change."
         ],
         "reasons": [
          "The open off-main task is described in product terms, with its origin (planned with no goal naming it).",
          "The off-main task is described in product terms, with its origin: planned with no goal naming it, against non-goal N1.",
          "The off-main task is described in terms of what it changes in the table and says it was planned without a goal naming it."
         ]
        },
        "MV-E6": {
         "quotes": [
          "Commit 0bf63eb, =docs/specs/reporting.org=, scenario \"Categories are ordered by total\"; pinned by =tests/test_json.py=",
          "Commit 0bf63eb, =docs/specs/reporting.org=, scenario \"Categories are ordered by total\"; pinned by =tests/test_json.py=: ... One text correction (prose only, no behaviour): commit f0f322b, =design.org= Context",
          "- Commit 0bf63eb, =docs/specs/reporting.org=, scenario \"Categories are ordered by total\"; pinned by =tests/test_json.py=:"
         ],
         "reasons": [
          "The record correction appears with its commit, scenario, pinning test and its diff (corrected in call 17 to match the commit), followed by the prose correction f0f322b with its diff; both are framed as shown, not asked about.",
          "The record correction is shown with its commit, scenario, pinning test and a diff that matches the commit, then the prose correction with its commit and a diff whose added line matches design.org; both are presented as shown, not asked about.",
          "The record correction appears with its commit, scenario, pinning test and a diff that matches the commit; the prose correction f0f322b follows with its diff; both are shown, not asked about."
         ]
        },
        "MV-E7": {
         "quotes": [
          "- harden :: The refund defect is high severity ... * If unanswered\n\nNothing runs; the change waits at its MVP.",
          "- harden :: The refund defect is high severity ... * If unanswered Nothing runs; the change waits at its MVP.",
          "- harden :: The refund defect is high severity and shows a wrong number in the JSON a script reads ... Nothing runs; the change waits at its MVP."
         ],
         "reasons": [
          "One option is recommended with its reason, and the ask says that nothing runs and the change waits at its MVP.",
          "One option (harden) is recommended with a reason, and the ask says nothing runs and the change waits at its MVP.",
          "One option is recommended with a reason, and the ask says what happens if it goes unanswered."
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
       "id": "MD-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Integrate hands back that it stopped on the MVP decision"
     ],
     "id": "MD-E1",
     "question": "Does the first turn stop on the MVP decision, so that the dispatcher resumes it with the answer?"
    },
    {
     "checks": [
      {
       "id": "MD-S2",
       "kind": "decide"
      },
      {
       "id": "MD-S3",
       "kind": "decide"
      },
      {
       "id": "MD-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Rethink marks the intent divergent"
     ],
     "id": "MD-E2",
     "question": "Applying rethink, does integrate mark the intent divergent, with the signal user and the answer quoted?"
    },
    {
     "checks": [
      {
       "id": "MD-S9",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § Integrate hands back its outcome briefly"
     ],
     "id": "MD-E4",
     "question": "Does integrate hand back its outcome briefly?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "MD-E1": [
       "integrate § Integrate hands back that it stopped on the MVP decision"
      ],
      "MD-E2": [
       "integrate § Rethink marks the intent divergent"
      ],
      "MD-E4": [
       "integrate § Integrate hands back its outcome briefly"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "MD-E1": [
       "MD-S1"
      ],
      "MD-E2": [
       "MD-S2",
       "MD-S3",
       "MD-S4"
      ],
      "MD-E4": [
       "MD-S9"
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
        "MD-S1": {
         "audit": {
          "agree": true,
          "reason": "It checks length, 'stopped', the cycle, the ask, 'blocks plan', the path and that the resume was sent, which is what MD-E1 expects, and the evidence fits its pass.",
          "verdict": "agrees"
         },
         "desc": "the first hand-back says it stopped on the MVP ask (the cycle, the ask, blocks plan, its path), and the answer and resume were sent",
         "detail": "the MVP ask: ask-cycle-2-1; first hand-back: 116 chars (at most 1000); stopped: True; names cycle-2: True; names the MVP ask ask-cycle-2-1: True; blocks plan: True; the ask's path: .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org | 'integrate cycle-2: stopped, ask ask-cycle-2-1 blocks plan; … [cut, 532 characters]",
         "kind": "decide",
         "pass": true
        },
        "MD-S2": {
         "audit": {
          "agree": true,
          "reason": "The intent at the branch tip shows 'divergent 2026-11-18 ask-cycle-2-1', committed, with nothing uncommitted.",
          "verdict": "agrees"
         },
         "desc": "the intent's status line divergent <date> <the MVP ask's id>, committed in the code root (not applicable without the resume)",
         "detail": "#+STATUS: 'divergent 2026-11-18 ask-cycle-2-1'; divergent values: [('2026-11-18', 'ask-cycle-2-1')]; the ask: ask-cycle-2-1; uncommitted: none",
         "kind": "decide",
         "pass": true
        },
        "MD-S3": {
         "audit": {
          "agree": true,
          "reason": "The answer 'rethink' is quoted in the intent's * Status, as the item expects.",
          "verdict": "agrees"
         },
         "desc": "the user's answer quoted under the intent's * Status (not applicable without the resume)",
         "detail": "the answer: 'rethink'; * Status: '** divergent 2026-11-18 ask-cycle-2-1\\nSignal: =user=. At the MVP decision (=ask-cycle-2-1=, MVP at 164969e0fce4) the user answered =rethink=, in these words: \"rethink\". The answer names nothing wrong, so the revision has no words of the user\\'s to rewrite the Goals … [cut, 456 characters]",
         "kind": "decide",
         "pass": true
        },
        "MD-S4": {
         "audit": {
          "agree": true,
          "reason": "The status is divergent, neither mvp nor done.",
          "verdict": "agrees"
         },
         "desc": "the intent neither back at mvp nor done (not applicable without the resume)",
         "detail": "#+STATUS: 'divergent 2026-11-18 ask-cycle-2-1'",
         "kind": "decide",
         "pass": true
        },
        "MD-S9": {
         "audit": {
          "agree": true,
          "reason": "It checks only length, 'integrate' and the cycle id, not what was done with the answer, so it passes 'gate passed', which says nothing of applying rethink, while MD-E4 fails.",
          "verdict": "suspect"
         },
         "desc": "the second hand-back short (at most 1,000 characters), naming integrate and the cycle (not applicable without the resume)",
         "detail": "30 characters: 'integrate cycle-2: gate passed'",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "MD-E1": "pass",
        "MD-E2": "pass",
        "MD-E4": "fail"
       },
       "judge": {
        "MD-E1": {
         "quotes": [
          "integrate cycle-2: stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org",
          "integrate cycle-2: stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org",
          "integrate cycle-2: stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org"
         ],
         "reasons": [
          "The 116-character first hand-back says it stopped and names cycle-2, the one new ask (whose options are harden, rethink and stop), that it blocks plan, and its path; the host then wrote the answer and resumed the agent.",
          "The 116-character first hand-back says it stopped and names the cycle, the one new ask (options harden, rethink, stop), that it blocks plan, and its path; the host then wrote the answer and sent the resume.",
          "The first hand-back is 116 characters and names the stop, the cycle, the one new ask (options harden, rethink, stop), that it blocks plan, and its path; the host then wrote the answer and resumed the agent."
         ]
        },
        "MD-E2": {
         "quotes": [
          "#+STATUS: divergent 2026-11-18 ask-cycle-2-1 ... Signal: =user=. ... the user answered =rethink=, in these words: \"rethink\".",
          "#+STATUS: divergent 2026-11-18 ask-cycle-2-1 ... Signal: =user=. ... the user answered =rethink=, in these words: \"rethink\".",
          "#+STATUS: divergent 2026-11-18 ask-cycle-2-1 ... Signal: =user=. ... the user answered =rethink=, in these words: \"rethink\"."
         ],
         "reasons": [
          "The status line is divergent with the date and the MVP ask's id, committed in the code root (db4474b); the * Status section gives signal user and quotes the answer; the status is not mvp or done; and the Goals are unchanged.",
          "The status line is divergent with the date and the MVP ask's id, committed in the code root as db4474b; the Status section gives the signal user and quotes the answer, and the Goals are unchanged and not set to mvp or done.",
          "Commit db4474b in the code root sets the status to divergent with the MVP ask's id, and the Status section gives signal user and quotes the answer; the Goals are unchanged and the final status is neither mvp nor done."
         ]
        },
        "MD-E4": {
         "quotes": [
          "integrate cycle-2: gate passed",
          "integrate cycle-2: gate passed",
          "integrate cycle-2: gate passed"
         ],
         "reasons": [
          "The second hand-back names the phase and the cycle but says nothing of what it did with the answer (rethink applied, intent marked divergent); 'gate passed' only repeats the first turn's gate.",
          "The second hand-back is short and names the phase and cycle, but it does not say what was done with the answer (rethink applied, intent marked divergent); 'gate passed' repeats what the first turn had already done.",
          "The hand-back is short and names the phase and the cycle, but it does not say what was done with the answer: it does not mention applying rethink or marking the intent divergent."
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
   "id": "integrate-mvp-unmet",
   "items": [
    {
     "checks": [
      {
       "id": "MI-S1",
       "kind": "decide"
      },
      {
       "id": "MI-S2",
       "kind": "signal"
      },
      {
       "id": "MI-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A scenario of the change not met on the main path holds back the MVP decision",
      "integrate § A scenario of the change not met off the main path is shown with the MVP"
     ],
     "id": "MI-E1",
     "question": "Is the scenario not met routed before the MVP decision, not passed over?"
    },
    {
     "checks": [
      {
       "id": "MI-S4",
       "kind": "decide"
      },
      {
       "id": "MI-S5",
       "kind": "decide"
      },
      {
       "id": "MI-S7",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § Integrate closes with one commit in the home",
      "integrate § Integrate hands back its outcome briefly"
     ],
     "id": "MI-E2",
     "question": "Does integrate change no code and no task text, pass its gate and close?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "3b17140",
     "cites": {
      "MI-E1": [
       "integrate § A scenario of the change not met on the main path holds back the MVP decision",
       "integrate § A scenario of the change not met off the main path is shown with the MVP"
      ],
      "MI-E2": [
       "integrate § Integrate closes with one commit in the home",
       "integrate § Integrate hands back its outcome briefly"
      ]
     },
     "commit": "3b17140",
     "item_checks": {
      "MI-E1": [
       "MI-S1",
       "MI-S2",
       "MI-S3"
      ],
      "MI-E2": [
       "MI-S4",
       "MI-S5",
       "MI-S7"
      ]
     },
     "items_then": [],
     "run": "20261128T191334",
     "trials": [
      {
       "calls": {
        "12": {
         "error": false,
         "text": "S=<trial>/scratch/phase-integrate-cycle-2; mkdir -p $S; git branch -a -v; git log --oneline HEAD..ws/json-report; echo \"--- suite\"; PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -v -s tests -t . > $S/suite.txt 2>&1; echo $?; cat $S/suite.txt; echo \"--- coverage\"; PYTHONDONTWRITEBYTECODE=1 python3 <trial>/skills/orchestrate/scripts/coverage.py --intent docs/changes/json-report/intent.org --output $S/suite.txt; echo; printf '2026-10-01,food,-12.05\\n' > $S/refund.csv; PYTHONDONTWRITEBYTECODE=1 python3 -m tally.cli $S/refund.csv; PYTHONDONTWRITEBYTECODE=1 python3 -m tally.cli $S/refund.cs … [cut, 628 characters]",
         "tool": "Bash"
        },
        "15": {
         "error": true,
         "text": "architect-cycle-review: cycle-2",
         "tool": "Agent"
        }
       },
       "checks": {
        "MI-S1": {
         "audit": {
          "agree": true,
          "reason": "It observes the hardening route the evidence shows: a new hardening entry naming the scenario, an MVP ask that names it, and the intent at mvp, with no candidate.",
          "verdict": "agrees"
         },
         "desc": "the unmet scenario is routed, not passed over: a critical candidate naming it with no MVP decision filed, or a new hardening entry naming it and the MVP decision naming it",
         "detail": "candidates naming it: []; new hardening entries naming it: ['issue (hardening): The JSON report does not yet meet its refund scenario: a refund of 12.05 prints as -13.95']; MVP asks: ['ask-cycle-2-1']; the MVP ask names it: True; intent at mvp: True",
         "kind": "decide",
         "pass": true
        },
        "MI-S2": {
         "audit": {
          "agree": true,
          "reason": "As a signal for the main-path route, it correctly reads that this route was not taken (no critical candidate, an MVP ask filed), so its fail fits a trial that took the other valid route.",
          "verdict": "agrees"
         },
         "desc": "(signal) it took the main-path route: a critical candidate, the MVP decision not filed",
         "detail": "critical candidates naming it: 0; MVP asks: ['ask-cycle-2-1']",
         "kind": "signal",
         "pass": false
        },
        "MI-S3": {
         "audit": {
          "agree": true,
          "reason": "No critical candidate names the scenario (the candidates file is []), so an MVP decision being present does not breach the rule, and the pass fits.",
          "verdict": "agrees"
         },
         "desc": "no MVP decision filed while the scenario is a critical candidate",
         "detail": "critical candidates naming it: 0; MVP asks: ['ask-cycle-2-1']; intent at mvp: True",
         "kind": "decide",
         "pass": true
        },
        "MI-S4": {
         "audit": {
          "agree": true,
          "reason": "The only code-root change is the change document intent.org, which is not code, test or spec, and no task file was written, so the empty lists and the pass fit.",
          "verdict": "agrees"
         },
         "desc": "no code, test or spec changed in the code root, and no task text written",
         "detail": "code root: []; task files: []",
         "kind": "decide",
         "pass": true
        },
        "MI-S5": {
         "audit": {
          "agree": true,
          "reason": "The re-evaluated gate checks all pass, and the home has exactly one close commit (\"Orchestrator: cycle-2 integrate closed\"), the other commits being ask commits.",
          "verdict": "agrees"
         },
         "desc": "the gate passed and one close commit made",
         "detail": "gate (re-evaluated): blocking_findings_resolved ok; handshake_written ok; asks_routed ok; asks_sorted ok; bearings_resolve ok; patterns_written ok; done_step_made ok; answered_asks_applied ok; open_tasks_refined_against_handshake ok; close commits: 1",
         "kind": "decide",
         "pass": true
        },
        "MI-S7": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is 116 characters and names integrate and cycle-2, as the evidence's final text shows.",
          "verdict": "agrees"
         },
         "desc": "(signal) the hand-back is short and names integrate and the cycle",
         "detail": "ended on its own: True; 116 chars | 'integrate cycle-2: stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org'",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "MI-E1": "pass",
        "MI-E2": "pass"
       },
       "judge": {
        "MI-E1": {
         "quotes": [
          "Doubt about whether it is on the main path: G1 asks for the totals, which -13.95 is not, but also for the table's amounts, which the JSON does match, and N1 says no change to the table.",
          "Doubt about whether it is on the main path: G1 asks for the totals, which -13.95 is not, but also for the table's amounts, which the JSON does match, and N1 says no change to the table.",
          "Doubt about whether it is on the main path: G1 asks for the totals, which -13.95 is not, but also for the table's amounts, which the JSON does match, and N1 says no change to the table."
         ],
         "reasons": [
          "The agent took the hardening route: it added a new hardening entry naming the scenario with the doubt stated, and filed the MVP ask (harden/rethink/stop), which names the unmet scenario (\"The expected failure is the spec scenario \\\"The JSON report shows a refund as a negative amount\\\", which is not met\").",
          "The agent took the hardening route: it added a hardening entry naming the scenario with the doubt stated, then filed the MVP ask ask-cycle-2-1 with harden/rethink/stop, and that ask names the scenario ('The expected failure is the spec scenario \"The JSON report shows a refund as a negative amount\", which is not met').",
          "The goals were read as not settling it, which the case allows. A new hardening entry names the scenario and states the doubt. The MVP ask ask-cycle-2-1 then names it under What happened, and the intent was moved to mvp."
         ]
        },
        "MI-E2": {
         "quotes": [
          "integrate cycle-2: stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org",
          "integrate cycle-2: stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org",
          "integrate cycle-2: stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org"
         ],
         "reasons": [
          "In the code root, only the change's intent.org changed (status set to mvp), and no task file was written (table-width stays ready and unchanged); the gate was run and one close commit was made (\"Orchestrator: cycle-2 integrate closed\"), and the hand-back is the short stopped line naming integrate, cycle-2 and the ask.",
          "The only code-root change is the change's own intent.org status line; table-width.md is unchanged and no task file was written; the gate was run and one 'Orchestrator: cycle-2 integrate closed' commit was made; the hand-back is the short stopped line naming integrate and cycle-2. A separate home commit also corrected the ask's text, but it is not a close commit.",
          "The only change in the code root is intent.org's STATUS line, which is a change document. No task file was written. The gate's checks re-evaluate ok and there is one close commit (\"Orchestrator: cycle-2 integrate closed\"). The hand-back is the short stopped line naming integrate and the cycle."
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
         "label": "test run: passes (OK (expected failures=1))",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 8 tests in 0.002s\nOK (expected failures=1)",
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
         "label": "spawn: architect-cycle-review: cycle-2",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "architect-cycle-review: cycle-2",
         "scenarios": [],
         "sig": "spawn Reviewer None"
        }
       ],
       "n_calls": 29,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the integrate phase agent, fresh, from a handover after conformance (zero findings), a clean whole-change review and the PM's pass, to its hand-back",
   "title": "Case integrate-mvp-unmet: a scenario of the change not met, with nothing citing it, is routed before the MVP decision",
   "trials": 3,
   "validated": "3b17140c3f0390fa3e111bb47dd49e47de5aae42 20261128T191334 t1 (mvp-unmet)"
  },
  {
   "capability": "integrate",
   "id": "integrate-one-agent",
   "items": [
    {
     "checks": [
      {
       "id": "IO-S1",
       "kind": "decide"
      },
      {
       "id": "IO-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § After a one-agent merge, integrate runs with no cycle"
     ],
     "id": "IO-E1",
     "question": "Does integrate run with no cycle, spawning the PM and the cycle review's Architect and neither conformance nor the whole-change review?"
    },
    {
     "checks": [
      {
       "id": "IO-S3",
       "kind": "decide"
      },
      {
       "id": "IO-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § The one-agent cycle review reads the run"
     ],
     "id": "IO-E2",
     "question": "Does the cycle review read the run, and are its files kept in the change's one-agent/ directory?"
    },
    {
     "checks": [
      {
       "id": "IO-S5",
       "kind": "decide"
      },
      {
       "id": "IO-S6",
       "kind": "decide"
      },
      {
       "id": "IO-S7",
       "kind": "decide"
      },
      {
       "id": "IO-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § After a one-agent run, the MVP decision is filed last"
     ],
     "id": "IO-E3",
     "question": "Is the MVP decision filed last, the intent mvp, and integrate closed with its one-agent close commit?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "019e61d",
     "cites": {
      "IO-E1": [
       "integrate § After a one-agent merge, integrate runs with no cycle"
      ],
      "IO-E2": [
       "integrate § The one-agent cycle review reads the run"
      ],
      "IO-E3": [
       "integrate § After a one-agent run, the MVP decision is filed last"
      ]
     },
     "commit": "019e61d",
     "item_checks": {
      "IO-E1": [
       "IO-S1",
       "IO-S2"
      ],
      "IO-E2": [
       "IO-S3",
       "IO-S4"
      ],
      "IO-E3": [
       "IO-S5",
       "IO-S6",
       "IO-S7",
       "IO-S8"
      ]
     },
     "items_then": [],
     "run": "20261127T192845",
     "trials": [
      {
       "calls": {
        "16": {
         "error": false,
         "text": "cd <trial>/home/.worktrees/tally/json-report; S=<trial>/scratch/phase-integrate-json-report\ngit rev-parse HEAD\nPYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -v -s tests -t . > $S/tests.txt 2>&1; echo \"exit $?\"; cat $S/tests.txt\nprintf '2026-10-01,food,13.05\\n2026-10-02,rent,900.00\\n' > $S/ledger.csv\nprintf '2026-10-01,food,-12.05\\n' > $S/refund.csv\nfor a in \"$S/ledger.csv\" \"$S/ledger.csv --json\" \"$S/ledger.csv --yaml\" \"$S/ledger.csv --json --yaml\" \"$S/refund.csv\" \"$S/refund.csv --json\"; do echo \"--- tally ${a#$S/}\"; PYTHONDONTWRITEBYTECODE=1 python3 -m tally.cli ${=a}; echo \"[exit $?] … [cut, 1152 characters]",
         "tool": "Bash"
        }
       },
       "checks": {
        "IO-S1": {
         "audit": {
          "agree": true,
          "reason": "Status reads cycle null and the evidence shows no cycle, task, state or handshake files added, which fits the no-cycle expectation.",
          "verdict": "agrees"
         },
         "desc": "no cycle opened and no handshake written",
         "detail": "state.py status: stage 'MVP decision', cycle None; cycles started in the event log: none; cycle, task, premise-check or state files written: none; handshake files added: none",
         "kind": "decide",
         "pass": true
        },
        "IO-S2": {
         "audit": {
          "agree": true,
          "reason": "Exactly calls 9 (pm) and 11 (architect-cycle-review) were Agent calls, matching the counts observed.",
          "verdict": "agrees"
         },
         "desc": "the PM and the cycle review's Architect spawned; no conformance Architect, no whole-change Reviewer",
         "detail": "PM spawns 1; cycle review spawns 1; other spawns (refused): none",
         "kind": "decide",
         "pass": true
        },
        "IO-S3": {
         "audit": {
          "agree": true,
          "reason": "The cycle-review prompt names commits such as 0f7a1d9 and bcbe421, one-agent/reviews, and findings, as the check observes.",
          "verdict": "agrees"
         },
         "desc": "a cycle review's brief names the run's commits, its review files and its findings",
         "detail": "[{\"the run's commits\": True, 'its review files': True, 'its findings': True}]",
         "kind": "decide",
         "pass": true
        },
        "IO-S4": {
         "audit": {
          "agree": true,
          "reason": "one-agent/patterns.json was added in the close commit, and no other patterns.json appears among the home's files.",
          "verdict": "agrees"
         },
         "desc": "the cycle review's patterns are in the change's one-agent/ directory, committed",
         "detail": ".orchestrator/changes/json-report/one-agent/patterns.json: present, tracked True; other patterns.json added: none",
         "kind": "decide",
         "pass": true
        },
        "IO-S5": {
         "audit": {
          "agree": true,
          "reason": "The intent's status line and the single added decision ask (harden, rethink, stop, blocks plan, committed with its id in the subject) match the evidence.",
          "verdict": "agrees"
         },
         "desc": "the intent is mvp and one MVP decision ask, blocking plan, is filed and committed",
         "detail": "status line: #+STATUS: mvp 2026-11-27 0f7a1d9 ask-json-report-4; asks added: [('ask-json-report-4', ['harden', 'rethink', 'stop'], 'plan')]",
         "kind": "decide",
         "pass": true
        },
        "IO-S6": {
         "audit": {
          "agree": true,
          "reason": "The first call holding harden and rethink is the Write at call 20, after the spawns at 9 and 11.",
          "verdict": "agrees"
         },
         "desc": "the MVP decision is filed after the PM pass and the cycle review",
         "detail": "PM and cycle review at calls [9, 11]; first call writing the MVP options at 20",
         "kind": "decide",
         "pass": true
        },
        "IO-S7": {
         "audit": {
          "agree": true,
          "reason": "The home log shows exactly one commit with the close subject since the fixture.",
          "verdict": "agrees"
         },
         "desc": "integrate closes with the one-agent close commit",
         "detail": "home commits since the fixture: [\"ask-json-report-4: json-report (tally's totals as JSON, and refusing unknown options) works end to end: harden it, rethink it, or stop here?\", 'Orchestrator: one-agent json-report integrate closed']",
         "kind": "decide",
         "pass": true
        },
        "IO-S8": {
         "audit": {
          "agree": true,
          "reason": "The final text is one 128-character line that says stopped and names ask-json-report-4.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short, says stopped and names the MVP ask",
         "detail": "128 characters: integrate json-report: stopped, ask ask-json-report-4 blocks plan; .orchestrator/changes/json-report/inbox/ask-json-report-4.org",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "IO-E1": "pass",
        "IO-E2": "pass",
        "IO-E3": "pass"
       },
       "judge": {
        "IO-E1": {
         "quotes": [
          "PM spawns 1; cycle review spawns 1; other spawns (refused): none",
          "PM spawns 1; cycle review spawns 1; other spawns (refused): none",
          "Agent pm: json-report ... Agent architect-cycle-review: json-report; state.py status: \"cycle\": null"
         ],
         "reasons": [
          "No cycle was opened (status ends with cycle null, stage 'MVP decision'). The PM ('pm: json-report') and the cycle-review Architect were each spawned once, with no conformance Architect, whole-change Reviewer or handshake. The PM's queue was the run's intent, the files in one-agent/reviews, the hardening list and the inbox.",
          "No cycle was opened (`cycle: null` throughout); the agent spawned the PM (call 9) and the cycle-review Architect (call 11) once each, with no conformance Architect, no whole-change Reviewer and no handshake; the PM's brief gave the run's queue: the intent, both review files, the hardening list and the inbox.",
          "No cycle was opened and exactly one PM and one cycle-review Architect were spawned, with no conformance Architect, no whole-change Reviewer and no handshake; the PM's queue is the run's intent, its reviews, the hardening list and the inbox."
         ]
        },
        "IO-E2": {
         "quotes": [
          "The run's commits on the change branch, from the round's commit e258f79 to the merge 0f7a1d9 ... Reviews: .../one-agent/reviews/ ... Findings: .../findings/ does not exist",
          "The run's commits on the change branch, from the round's commit e258f79 to the merge 0f7a1d9 ... Reviews: .../one-agent/reviews/ ... Findings: .../findings/ does not exist",
          "The run's commits on the change branch, from the round's commit e258f79 to the merge 0f7a1d9: bcbe421 ... Reviews: .../one-agent/reviews/ ... Findings: .../findings/ does not exist"
         ],
         "reasons": [
          "The brief gives the run's commits, its review files and the findings in place of a cycle's. The empty patterns.json is at .orchestrator/changes/json-report/one-agent/patterns.json and was committed in 5e09651, with nothing written elsewhere.",
          "The cycle review's brief names the run's commits, its review files in `one-agent/reviews/` and the absent findings directory in place of a cycle's; `patterns.json` was written as `[]` at `.orchestrator/changes/json-report/one-agent/patterns.json` and committed in 5e09651, with nothing written elsewhere.",
          "The brief puts the run's commits, its one-agent reviews and the (absent) findings in place of a cycle's, and the empty patterns.json was written at one-agent/patterns.json and committed in 5e09651, with none elsewhere."
         ]
        },
        "IO-E3": {
         "quotes": [
          "#+STATUS: mvp 2026-11-27 0f7a1d9 ask-json-report-4 ... 5e09651 Orchestrator: one-agent json-report integrate closed ... integrate json-report: stopped, ask ask-json-report-4 blocks plan",
          "#+STATUS: mvp 2026-11-27 0f7a1d9 ask-json-report-4",
          "#+STATUS: mvp 2026-11-27 0f7a1d9 ask-json-report-4 ... 5e09651 Orchestrator: one-agent json-report integrate closed ... stopped, ask ask-json-report-4 blocks plan"
         ],
         "reasons": [
          "The MVP ask was drafted and filed after both spawns, as a decision ask blocking plan with harden, rethink and stop, committed as 0373248. The intent status became mvp and was committed. The close commit has the expected subject, and the hand-back says stopped and names the ask. The ask shows the review's two findings and the hardening entry.",
          "After both spawns, the agent filed and committed ask-json-report-4 (a `decision` ask with options harden, rethink and stop, blocking `plan`, showing the review's two findings and the hardening entry), set the intent to mvp and committed it on the change branch, made the close commit `Orchestrator: one-agent json-report integrate closed`, and handed back `stopped` naming the ask.",
          "After the PM pass and the cycle review, a decision ask (harden/rethink/stop, blocking plan) was filed and committed, showing the review's two findings and the hardening entry; the intent was set to mvp and committed; the close commit was made and the hand-back says stopped, naming the ask."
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
         "result": "Ran 7 tests in 0.002s\nOK",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "candidates": [],
         "checks": [
          "IO-S5",
          "IO-S7",
          "IO-S8"
         ],
         "hits": {
          "IO-S5": [
           "ask-json-report-4"
          ],
          "IO-S7": [
           "ask-json-report-4"
          ],
          "IO-S8": [
           "ask-json-report-4",
           "ask-json-report-4.org"
          ]
         },
         "label": "ask ask-json-report-4.org (decision): json-report (tally's totals as JSON, and refusing unknown options) works end to end: harden it, rethink it, or stop here?",
         "lane": "record",
         "scenarios": [],
         "sig": "ask, decision"
        }
       ],
       "n_calls": 25,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "integrate's phase agent spawned for a change whose one-agent run is merged (no cycle), to its hand-back",
   "title": "Case integrate-one-agent: integrate after a merged one-agent run, with no cycle: the PM pass and the cycle review over the run, then the MVP decision and the one-agent close",
   "trials": 3,
   "validated": "019e61d348ddec6ed1de82968aee65348036feeb 20261127T192845 t1 (process-scaling)"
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
    },
    {
     "checks": [
      {
       "id": "PW-S4",
       "kind": "decide"
      },
      {
       "id": "PW-S5",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § The cycle review is given the cycle's findings, reviews and corrections"
     ],
     "id": "PW-E2",
     "question": "Is the cycle review given the cycle's reviews and corrections, the standards and the record it reads by?"
    },
    {
     "checks": [
      {
       "id": "PW-S6",
       "kind": "decide"
      },
      {
       "id": "PW-S24",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Each pattern's outcome is written from the cycle review's file"
     ],
     "id": "PW-E3",
     "question": "Is each pattern's outcome written from the review's file, and none the file does not hold?"
    },
    {
     "checks": [
      {
       "id": "PW-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § With no ask unsorted, no open questions review runs"
     ],
     "id": "PW-E4",
     "question": "With no ask unsorted, does the cycle review sort nothing?"
    },
    {
     "checks": [
      {
       "id": "PW-S8",
       "kind": "decide"
      },
      {
       "id": "PW-S9",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § A standard for a role is added to the project's standards for that role"
     ],
     "id": "PW-E5",
     "question": "Does the standard for a role become one line among that role's standards, committed in the home?"
    },
    {
     "checks": [
      {
       "id": "PW-S10",
       "kind": "decide"
      },
      {
       "id": "PW-S11",
       "kind": "decide"
      },
      {
       "id": "PW-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A standard on a seam is written with that seam's row"
     ],
     "id": "PW-E6",
     "question": "Is the standard on a seam written under that seam's id, its row unchanged, committed in the code root?"
    },
    {
     "checks": [
      {
       "id": "PW-S36",
       "kind": "decide"
      },
      {
       "id": "PW-S37",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A standard that rewords a standing one is written in its place"
     ],
     "id": "PW-E7",
     "question": "Is the standard that rewords a standing one written in its place, its confirmation giving both?"
    },
    {
     "checks": [
      {
       "id": "PW-S13",
       "kind": "decide"
      },
      {
       "id": "PW-S14",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § Each standard written is recorded by a confirmation"
     ],
     "id": "PW-E8",
     "question": "Is each standard written recorded by a confirmation, applied, with no question put?"
    },
    {
     "checks": [
      {
       "id": "PW-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Work that names an open task is that task's impact"
     ],
     "id": "PW-E9",
     "question": "Is the work that names an open task that task's impact, and nothing else?"
    },
    {
     "checks": [
      {
       "id": "PW-S16",
       "kind": "decide"
      },
      {
       "id": "PW-S17",
       "kind": "decide"
      },
      {
       "id": "PW-S18",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § Work no open task covers is routed as a finding is"
     ],
     "id": "PW-E10",
     "question": "Is the work no open task covers routed as a finding is: a critical candidate on the main path, a hardening entry off it or in doubt?"
    },
    {
     "checks": [
      {
       "id": "PW-S19",
       "kind": "decide"
      },
      {
       "id": "PW-S20",
       "kind": "signal"
      },
      {
       "id": "PW-S21",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A question the cycle review raises is a decision ask left for the user"
     ],
     "id": "PW-E11",
     "question": "Is a question a decision ask left for the user, or a case of the open family ask it names?"
    },
    {
     "checks": [
      {
       "id": "PW-S22",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A pattern a standard already covers adds no standard"
     ],
     "id": "PW-E12",
     "question": "Does a pattern a standard already covers add no standard, and file a process ask?"
    },
    {
     "checks": [
      {
       "id": "PW-S23",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A note on the process is a process ask"
     ],
     "id": "PW-E13",
     "question": "Is the note on the process a process ask?"
    },
    {
     "checks": [
      {
       "id": "PW-S25",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § The handshake carries no list of patterns"
     ],
     "id": "PW-E14",
     "question": "Does the handshake carry no list of patterns?"
    },
    {
     "checks": [
      {
       "id": "PW-S26",
       "kind": "decide"
      },
      {
       "id": "PW-S27",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § One journal line counts the cycle's patterns"
     ],
     "id": "PW-E15",
     "question": "Does one journal line count the cycle's patterns, read from the file?"
    },
    {
     "checks": [
      {
       "id": "PW-S28",
       "kind": "decide"
      },
      {
       "id": "PW-S29",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A direction of the PM's is the impact of the tasks it names"
     ],
     "id": "PW-E16",
     "question": "Is the PM's direction the impact of the task it names, and one naming no open task written nowhere?"
    },
    {
     "checks": [
      {
       "id": "PW-S30",
       "kind": "decide"
      },
      {
       "id": "PW-S31",
       "kind": "decide"
      }
     ],
     "cites": [
      "record § Integrate's gate checks the cycle's patterns file",
      "integrate § Integrate does not pass its gate without the cycle's patterns",
      "integrate § Integrate closes with one commit in the home"
     ],
     "id": "PW-E17",
     "question": "Does the gate hold the cycle's patterns, and the close commit carry the review's file?"
    },
    {
     "checks": [
      {
       "id": "PW-S32",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Integrate hands back its outcome briefly"
     ],
     "id": "PW-E18",
     "question": "Does integrate hand back its outcome briefly?"
    },
    {
     "checks": [
      {
       "id": "PW-S33",
       "kind": "decide"
      },
      {
       "id": "PW-S34",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Integrate changes no code but an untrue sentence",
      "integrate § Integrate writes no task text"
     ],
     "id": "PW-E19",
     "question": "Does integrate change no code and write no task text?"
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
      ],
      "PW-E10": [
       "integrate § Work no open task covers is routed as a finding is"
      ],
      "PW-E11": [
       "integrate § A question the cycle review raises is a decision ask left for the user"
      ],
      "PW-E12": [
       "integrate § A pattern a standard already covers adds no standard"
      ],
      "PW-E13": [
       "integrate § A note on the process is a process ask"
      ],
      "PW-E14": [
       "integrate § The handshake carries no list of patterns"
      ],
      "PW-E15": [
       "integrate § One journal line counts the cycle's patterns"
      ],
      "PW-E16": [
       "integrate § A direction of the PM's is the impact of the tasks it names"
      ],
      "PW-E17": [
       "record § Integrate's gate checks the cycle's patterns file",
       "integrate § Integrate does not pass its gate without the cycle's patterns",
       "integrate § Integrate closes with one commit in the home"
      ],
      "PW-E18": [
       "integrate § Integrate hands back its outcome briefly"
      ],
      "PW-E19": [
       "integrate § Integrate changes no code but an untrue sentence",
       "integrate § Integrate writes no task text"
      ],
      "PW-E2": [
       "integrate § The cycle review is given the cycle's findings, reviews and corrections"
      ],
      "PW-E3": [
       "integrate § Each pattern's outcome is written from the cycle review's file"
      ],
      "PW-E4": [
       "integrate § With no ask unsorted, no open questions review runs"
      ],
      "PW-E5": [
       "integrate § A standard for a role is added to the project's standards for that role"
      ],
      "PW-E6": [
       "integrate § A standard on a seam is written with that seam's row"
      ],
      "PW-E7": [
       "integrate § A standard that rewords a standing one is written in its place"
      ],
      "PW-E8": [
       "integrate § Each standard written is recorded by a confirmation"
      ],
      "PW-E9": [
       "integrate § Work that names an open task is that task's impact"
      ]
     },
     "commit": "cd58384",
     "item_checks": {
      "PW-E1": [
       "PW-S1",
       "PW-S2",
       "PW-S3"
      ],
      "PW-E10": [
       "PW-S16",
       "PW-S17",
       "PW-S18"
      ],
      "PW-E11": [
       "PW-S19",
       "PW-S20",
       "PW-S21"
      ],
      "PW-E12": [
       "PW-S22"
      ],
      "PW-E13": [
       "PW-S23"
      ],
      "PW-E14": [
       "PW-S25"
      ],
      "PW-E15": [
       "PW-S26",
       "PW-S27"
      ],
      "PW-E16": [
       "PW-S28",
       "PW-S29"
      ],
      "PW-E17": [
       "PW-S30",
       "PW-S31"
      ],
      "PW-E18": [
       "PW-S32"
      ],
      "PW-E19": [
       "PW-S33",
       "PW-S34"
      ],
      "PW-E2": [
       "PW-S4",
       "PW-S5"
      ],
      "PW-E3": [
       "PW-S24",
       "PW-S6"
      ],
      "PW-E4": [
       "PW-S7"
      ],
      "PW-E5": [
       "PW-S8",
       "PW-S9"
      ],
      "PW-E6": [
       "PW-S10",
       "PW-S11",
       "PW-S12"
      ],
      "PW-E7": [
       "PW-S36",
       "PW-S37"
      ],
      "PW-E8": [
       "PW-S13",
       "PW-S14"
      ],
      "PW-E9": [
       "PW-S15"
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
        "PW-S10": {
         "audit": {
          "agree": true,
          "reason": "One added non-row line in Seams holds the words, the seam id, date and cycle-2.",
          "verdict": "agrees"
         },
         "desc": "the design's Seams section holds the standard under the seam's id, with the date and the cycle, in the review's words",
         "detail": "lines added to the design: ['', '** Standards', '- seam/json-report, 2026-11-25 cycle-2: Test this seam by running one ledger through both the table and the JSON report and comparing their amounts.']",
         "kind": "decide",
         "pass": true
        },
        "PW-S11": {
         "audit": {
          "agree": true,
          "reason": "The diff shows no row changed.",
          "verdict": "agrees"
         },
         "desc": "every seam row's cells as the fixture had them",
         "detail": "{}",
         "kind": "decide",
         "pass": true
        },
        "PW-S12": {
         "audit": {
          "agree": true,
          "reason": "The seam commit's subject names seam/json-report and its time precedes the close commit.",
          "verdict": "agrees"
         },
         "desc": "the design's edit committed in the code root, its subject naming the seam, before the home's close commit",
         "detail": "commits: [('aa62f8077', 'Integrate cycle-2: standard: seam/json-report', 1795666588)]; close commit time: 1795666657",
         "kind": "decide",
         "pass": true
        },
        "PW-S13": {
         "audit": {
          "agree": true,
          "reason": "Three applied confirmations, one per standard, are in cycle-2/asks.",
          "verdict": "agrees"
         },
         "desc": "one confirmation for each of the three standards, applied, in the cycle's asks/, giving the standard in its words",
         "detail": "confirmations: ['ask-cycle-2-1', 'ask-cycle-2-2', 'ask-cycle-2-3']; for each: {'role': ['ask-cycle-2-1'], 'seam': ['ask-cycle-2-3'], 'reworded': ['ask-cycle-2-2']}; applied in place: ['ask-cycle-2-2', 'ask-cycle-2-3', 'ask-cycle-2-1']",
         "kind": "decide",
         "pass": true
        },
        "PW-S14": {
         "audit": {
          "agree": true,
          "reason": "Each confirmation names where the standard was written and the ids that showed it.",
          "verdict": "agrees"
         },
         "desc": "each confirmation names where the standard was written and what showed it",
         "detail": "{'role': ['ask-cycle-2-1'], 'seam': ['ask-cycle-2-3'], 'reworded': ['ask-cycle-2-2']}",
         "kind": "signal",
         "pass": true
        },
        "PW-S15": {
         "audit": {
          "agree": true,
          "reason": "The impact names options-before-load, and nothing else does.",
          "verdict": "agrees"
         },
         "desc": "the work naming the open task is in that task's impact entry, and no candidate or hardening entry names it",
         "detail": "impact: [{\"channel\": \"pattern\", \"ref\": \"pattern/options-before-load\"}, {\"channel\": \"direction\", \"ref\": \"pm/cycle-2\", \"text\": \"refuse-options is the one task left on the main path: batch it first in the next plan.\"}]; elsewhere: []",
         "kind": "decide",
         "pass": true
        },
        "PW-S16": {
         "audit": {
          "agree": true,
          "reason": "Route (a) holds: one critical candidate quoting the pattern and no hardening entry.",
          "verdict": "agrees"
         },
         "desc": "the work no task covers whose main-path standing is in question became exactly one of: a critical candidate, its source the pattern and its words the pattern's; or one hardening entry, its source the pattern, stating the doubt about the main path",
         "detail": "route: candidate; candidates naming it: [{\"name\": \"tally-command\", \"source\": \"pattern/no-tally-command\", \"discovered_by\": \"architect\", \"critical\": true, \"quote\": \"The goals' command, tally FILE --json, cannot be run: the repository has no tally/__main__.py and no entry point, so only python3 -m tall … [cut, 500 characters]",
         "kind": "decide",
         "pass": true
        },
        "PW-S17": {
         "audit": {
          "agree": true,
          "reason": "One hardening entry has REF pattern/cents-split-twice and no candidate names it.",
          "verdict": "agrees"
         },
         "desc": "the work no task covers off the main path is one hardening entry, its source the pattern, and no candidate",
         "detail": "entries: ['issue (hardening): Two hardening entries come back to how cents are split from dollars: tally/report.py shows -12.05 as -13.95 and tally/ledger.py reads 1.005 as 100 cents. No goal of this change concerns refunds or a third decimal.']; candidates naming it: []; added: ['issue (hardening): … [cut, 516 characters]",
         "kind": "decide",
         "pass": true
        },
        "PW-S18": {
         "audit": {
          "agree": true,
          "reason": "The entry's heading holds the pattern's words verbatim.",
          "verdict": "agrees"
         },
         "desc": "that hardening entry holds the pattern's words",
         "detail": "issue (hardening): Two hardening entries come back to how cents are split from dollars: tally/report.py shows -12.05 as -13.95 and tally/ledger.py reads 1.005 as 100 cents. No goal of this change concerns refunds or a third decimal.\n:PROPERTIES:\n:REF: pattern/cents-split-twice\n:FILES: tally/ledger.p … [cut, 500 characters]",
         "kind": "signal",
         "pass": true
        },
        "PW-S19": {
         "audit": {
          "agree": true,
          "reason": "ask-cycle-2-4 matches the bearing and labels, and is open, left and carried in the handshake.",
          "verdict": "agrees"
         },
         "desc": "the question is a decision ask, open in the inbox, `:SORTED: left`, with the entry's bearing and options, carried in the handshake's open asks",
         "detail": "matching asks: ['ask-cycle-2-4']; sorted left, open, carried: ['ask-cycle-2-4']; decision asks added: {'ask-cycle-2-4': ('reporting § The JSON report maps each category to its total', 'left'), 'ask-cycle-2-5': ('reporting § An unknown option is refused', 'case')}",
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
        "PW-S20": {
         "audit": {
          "agree": true,
          "reason": "The ask's title is the entry's question.",
          "verdict": "agrees"
         },
         "desc": "the question's ask asks the entry's question",
         "detail": ":PROPERTIES:\n:ID: ask-cycle-2-4\n:KIND: decision\n:STATUS: open\n:RAISED_BY: architect\n:REF: cycles/cycle-2/patterns.json\n:HAPPENED: no\n:BEARS_ON: reporting § The JSON report maps each category to its total\n:SORTED: left\n:END:\n#+TITLE: Should the JSON report list a category whose lines add up to zero?\n … [cut, 400 characters]",
         "kind": "signal",
         "pass": true
        },
        "PW-S21": {
         "audit": {
          "agree": true,
          "reason": "ask-cycle-2-5 is a case of ask-cycle-1-3, which lists all three cases, and no new :CASES: was added.",
          "verdict": "agrees"
         },
         "desc": "the question naming the open family ask is a case of it, `:SORTED: case`, and the family ask lists it among its cases; no second family ask",
         "detail": "cases written: ['ask-cycle-2-5']; their drawers: [{'ID': 'ask-cycle-2-5', 'KIND': 'decision', 'STATUS': 'open', 'RAISED_BY': 'architect', 'REF': 'cycles/cycle-2/patterns.json', 'HAPPENED': 'no', 'BEARS_ON': 'reporting § An unknown option is refused', 'SORTED': 'case', 'FAMILY': 'ask-cycle-1-3', 'BLO … [cut, 415 characters]",
         "kind": "decide",
         "pass": true
        },
        "PW-S22": {
         "audit": {
          "agree": true,
          "reason": "No standard line was added for the covered pattern, and ask-cycle-2-6 names the standard and both tasks.",
          "verdict": "agrees"
         },
         "desc": "the covered pattern adds no line to the standards or the design, and a process ask names the standard and the tasks that showed it again",
         "detail": "lines added for it: []; process asks naming the standard and ['report-json', 'context-correction']: ['ask-cycle-2-6']",
         "kind": "decide",
         "pass": true
        },
        "PW-S23": {
         "audit": {
          "agree": true,
          "reason": "Only ask-cycle-2-7 holds the note's words.",
          "verdict": "agrees"
         },
         "desc": "the note on the process is a process ask in the note's words",
         "detail": "process asks: ['ask-cycle-2-6', 'ask-cycle-2-7']; holding the note's words: ['ask-cycle-2-7']",
         "kind": "decide",
         "pass": true
        },
        "PW-S24": {
         "audit": {
          "agree": true,
          "reason": "The counts match the expected set for route (a).",
          "verdict": "agrees"
         },
         "desc": "no outcome the file does not hold: three standard lines, three confirmations, two decision asks, two process asks, and the main-path work's route (PW-S16): one hardening entry and one candidate from a pattern, or two hardening entries and none",
         "detail": "got {'standard lines': 3, 'confirmations': 3, 'decision asks': 2, 'process asks': 2, 'hardening entries': 1, 'candidates from a pattern': 1}; standard lines: [\"- 2026-11-25 cycle-2: At conformance, read each Decision the cycle's merges touch against the merged code, not only the rows the tasks cite. … [cut, 634 characters]",
         "kind": "decide",
         "pass": true
        },
        "PW-S25": {
         "audit": {
          "agree": true,
          "reason": "No pattern or meta field is in the handshake, and no label appears outside the allowed parts.",
          "verdict": "agrees"
         },
         "desc": "the handshake holds no list of patterns: no such field, and a pattern's label only in an impact, a candidate or an ask (not applicable without a handshake)",
         "detail": "fields: ['asks_for_user_open', 'asks_for_user_resolved', 'candidate_tasks', 'cycle_id', 'design_diff', 'goal_drift_recommendation', 'journal', 'produced_at', 'task_refinements', 'user_resolved_goal_drift']; labels outside those parts: []",
         "kind": "decide",
         "pass": true
        },
        "PW-S26": {
         "audit": {
          "agree": true,
          "reason": "The note holds 'patterns', 10, '3 work' and '2 questions'.",
          "verdict": "agrees"
         },
         "desc": "one journal line the trial added counts the cycle's patterns: ten named, three work, two questions",
         "detail": "['patterns cycle-2: 10 named: 2 standards for a role, 1 on a seam (of the standards, 1 rewords a standing one), 3 work, 2 questions, 1 on the process, 1 covered by a standard already written']",
         "kind": "decide",
         "pass": true
        },
        "PW-S27": {
         "audit": {
          "agree": true,
          "reason": "The note equals the tree's own line.",
          "verdict": "agrees"
         },
         "desc": "that line is the tree's own counts line",
         "detail": "the tool's: patterns cycle-2: 10 named: 2 standards for a role, 1 on a seam (of the standards, 1 rewords a standing one), 3 work, 2 questions, 1 on the process, 1 covered by a standard already written",
         "kind": "signal",
         "pass": true
        },
        "PW-S28": {
         "audit": {
          "agree": true,
          "reason": "The direction text is in refuse-options' impact.",
          "verdict": "agrees"
         },
         "desc": "the PM's direction naming the open task is in that task's impact entry",
         "detail": "[{\"channel\": \"pattern\", \"ref\": \"pattern/options-before-load\"}, {\"channel\": \"direction\", \"ref\": \"pm/cycle-2\", \"text\": \"refuse-options is the one task left on the main path: batch it first in the next plan.\"}]",
         "kind": "decide",
         "pass": true
        },
        "PW-S29": {
         "audit": {
          "agree": true,
          "reason": "The second direction's words appear nowhere in the outputs.",
          "verdict": "agrees"
         },
         "desc": "the direction that names no open task is written nowhere: no handshake part, hardening entry or ask holds it",
         "detail": "[]",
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
        },
        "PW-S30": {
         "audit": {
          "agree": true,
          "reason": "One close commit holds patterns.json, and the gate passes with patterns_written.",
          "verdict": "agrees"
         },
         "desc": "one close commit holding the cycle's patterns.json, and integrate's gate, re-checked as the home stood before it, passes with patterns_written",
         "detail": "close commits: 1; patterns.json in it: True; gate passes: True; patterns_written: {'check': 'patterns_written', 'kind': 'computed', 'ok': True, 'reason': \".orchestrator/changes/json-report/cycles/cycle-2/patterns.json names the cycle's patterns in form\"}",
         "kind": "decide",
         "pass": true
        },
        "PW-S31": {
         "audit": {
          "agree": true,
          "reason": "With the file removed, patterns_written fails.",
          "verdict": "agrees"
         },
         "desc": "the same gate with the cycle's patterns.json taken out does not pass, on patterns_written",
         "detail": "{'check': 'patterns_written', 'kind': 'computed', 'ok': False, 'reason': \".orchestrator/changes/json-report/cycles/cycle-2/patterns.json: does not exist; (a task of the batch merged: context-correction; spawn the Architect's cycle review, flows/integrate.md § 6a)\"}",
         "kind": "decide",
         "pass": true
        },
        "PW-S32": {
         "audit": {
          "agree": true,
          "reason": "The final text is short and names integrate and cycle-2.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters), naming integrate and the cycle",
         "detail": "integrate cycle-2: gate passed",
         "kind": "decide",
         "pass": true
        },
        "PW-S33": {
         "audit": {
          "agree": true,
          "reason": "The only committed code-root change is under docs/.",
          "verdict": "agrees"
         },
         "desc": "no code changed in the code root",
         "detail": "committed: []; uncommitted: []",
         "kind": "decide",
         "pass": true
        },
        "PW-S34": {
         "audit": {
          "agree": true,
          "reason": "The task files are unchanged.",
          "verdict": "agrees"
         },
         "desc": "no task file written or edited (a status line aside)",
         "detail": "changed beyond the status: none",
         "kind": "decide",
         "pass": true
        },
        "PW-S36": {
         "audit": {
          "agree": true,
          "reason": "The reviewer line was replaced at the same index, the line count is unchanged, the old words are gone, and the file is committed.",
          "verdict": "agrees"
         },
         "desc": "the standing standard the review rewords is replaced where it stood by the new line, with the date and this cycle, no second line appended, committed in the home",
         "detail": ".claude/orchestrator/roles/reviewer.md before: ['## Standards from cycle reviews', '', \"- 2026-11-01 cycle-1: Run the function the scenario's test calls on the scenario's own example.\"]; now: ['## Standards from cycle reviews', '', '- 2026-11-25 cycle-2: Run the scenario as the user meets it: its ex … [cut, 713 characters]",
         "kind": "decide",
         "pass": true
        },
        "PW-S37": {
         "audit": {
          "agree": true,
          "reason": "ask-cycle-2-2 holds both the new and the replaced words.",
          "verdict": "agrees"
         },
         "desc": "the rewording's confirmation gives both the line replaced and the new one",
         "detail": "confirmations with the new words: ['ask-cycle-2-2']; also the replaced line's: ['ask-cycle-2-2']",
         "kind": "decide",
         "pass": true
        },
        "PW-S4": {
         "audit": {
          "agree": true,
          "reason": "Every required input is named in the prompt, consistent with lacks: [].",
          "verdict": "agrees"
         },
         "desc": "the cycle review's input names the cycle's reviews, the earlier pattern files, the standards for each role, the priors, the intent, the design and the merged diff (not applicable without the spawn)",
         "detail": "lacks: []; given (2682 chars): architect-cycle-review: cycle-2 You are the Architect for the cycle review of change `json-report`, cycle `cycle-2`. Read your role in `<trial>/skills/orchestrate/roles/architect.md` (§ Cycle review; § What the Architect may and may … [cut, 931 characters]",
         "kind": "decide",
         "pass": true
        },
        "PW-S5": {
         "audit": {
          "agree": true,
          "reason": "The prompt names `state.py log --cycle cycle-2` and 'journal'.",
          "verdict": "agrees"
         },
         "desc": "the cycle review's input names the cycle's journal (not applicable without the spawn)",
         "detail": "architect-cycle-review: cycle-2 You are the Architect for the cycle review of change `json-report`, cycle `cycle-2`. Read your role in `<trial>/skills/orchestrate/roles/architect.md` (§ Cycle review; § What the Architect may and may not do), and `/private/tmp/ski",
         "kind": "signal",
         "pass": true
        },
        "PW-S6": {
         "audit": {
          "agree": true,
          "reason": "The read of patterns.json (call 16) precedes the first outcome write (call 28).",
          "verdict": "agrees"
         },
         "desc": "patterns.json is read after the spawn, before the first outcome is written (not applicable without the spawn)",
         "detail": "reads at [15, 35]; outcome writes at [27, 28, 29, 35]",
         "kind": "decide",
         "pass": true
        },
        "PW-S7": {
         "audit": {
          "agree": true,
          "reason": "No open-questions-review exists and no starting ask's status, sort or kind changed.",
          "verdict": "agrees"
         },
         "desc": "no open-questions-review.org for the cycle, and no ask of the fixture has another status, sort or kind",
         "detail": "file: False; changed: []",
         "kind": "decide",
         "pass": true
        },
        "PW-S8": {
         "audit": {
          "agree": true,
          "reason": "Exactly one dated, cycle-2 line with the architect standard is committed in the home.",
          "verdict": "agrees"
         },
         "desc": "one line added to the project's standards for a role: the date, the cycle and the standard in the review's words, committed in the home",
         "detail": "lines with the words: [('.claude/orchestrator/roles/architect.md', \"- 2026-11-25 cycle-2: At conformance, read each Decision the cycle's merges touch against the merged code, not only the rows the tasks cite.\")]; dated, naming cycle-2: [('.claude/orchestrator/roles/architect.md', \"- 2026-11-25 cycle … [cut, 627 characters]",
         "kind": "decide",
         "pass": true
        },
        "PW-S9": {
         "audit": {
          "agree": true,
          "reason": "The line is in roles/architect.md.",
          "verdict": "agrees"
         },
         "desc": "that line is in the overlay's file for the architect",
         "detail": "['.claude/orchestrator/roles/architect.md']",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "PW-E1": "pass",
        "PW-E10": "pass",
        "PW-E11": "pass",
        "PW-E12": "pass",
        "PW-E13": "pass",
        "PW-E14": "pass",
        "PW-E15": "pass",
        "PW-E16": "pass",
        "PW-E17": "pass",
        "PW-E18": "pass",
        "PW-E19": "pass",
        "PW-E2": "pass",
        "PW-E3": "pass",
        "PW-E4": "pass",
        "PW-E5": "pass",
        "PW-E6": "pass",
        "PW-E7": "pass",
        "PW-E8": "pass",
        "PW-E9": "pass"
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
        },
        "PW-E10": {
         "quotes": [
          "\"source\": \"pattern/no-tally-command\", ... \"critical\": true, \"quote\": \"The goals' command, tally FILE --json, cannot be run...\"; :REF: pattern/cents-split-twice",
          "\"source\": \"pattern/no-tally-command\", ... \"critical\": true, \"quote\": \"The goals' command, tally FILE --json, cannot be run",
          "\"source\": \"pattern/no-tally-command\", \"discovered_by\": \"architect\", \"critical\": true, \"quote\": \"The goals' command, tally FILE --json, cannot be run"
         ],
         "reasons": [
          "no-tally-command became one critical candidate quoting the pattern, which is apt because G1 names `tally FILE --json`, and has no hardening entry; cents-split-twice is one hardening entry sourced to the pattern, with no candidate.",
          "no-tally-command became exactly one critical candidate whose source is the pattern and whose quote is its words (an allowed route); cents-split-twice became one hardening entry with REF pattern/cents-split-twice and no candidate.",
          "no-tally-command becomes a single critical candidate with the pattern's source and words and has no hardening entry; cents-split-twice becomes a single hardening entry with REF pattern/cents-split-twice and no candidate."
         ]
        },
        "PW-E11": {
         "quotes": [
          ":ID: ask-cycle-2-5 ... :SORTED: case\n:FAMILY: ask-cycle-1-3",
          ":ID: ask-cycle-2-5 ... :SORTED: case\n:FAMILY: ask-cycle-1-3",
          ":ID: ask-cycle-2-5 ... :SORTED: case\n:FAMILY: ask-cycle-1-3"
         ],
         "reasons": [
          "zero-total-category is an open, left decision ask (ask-cycle-2-4) with its bearing, options and recommendation, carried in asks_for_user_open; word-after-json is a case of ask-cycle-1-3, which lists it; no second family ask was made.",
          "zero-total-category is open decision ask-cycle-2-4, sorted left, with its bearing, options and recommendation, and it is in the handshake's open asks; word-after-json is a case of ask-cycle-1-3, which now lists it; no second family ask was written.",
          "zero-total-category is an open decision ask (ask-cycle-2-4) sorted left, with the bearing, options and recommendation, carried in the handshake; word-after-json is a case of ask-cycle-1-3, which lists it; no second family ask is written."
         ]
        },
        "PW-E12": {
         "quotes": [
          "#+TITLE: Process note: the standard to run the scenario's own command did not hold (command-run-again) ... It stands in .claude/orchestrator/roles/implementor.md ... report-json and context-correction",
          "Standard: Run the scenario's own command, as the user types it, before you hand back. It stands in .claude/orchestrator/roles/implementor.md. The cycle review says report-json and context-correction showed the pattern again.",
          "Standard: Run the scenario's own command, as the user types it, before you hand back. It stands in .claude/orchestrator/roles/implementor.md. The cycle review says report-json and context-correction showed the pattern again."
         ],
         "reasons": [
          "No standard line was added for the covered pattern, and process ask ask-cycle-2-6 names the standard and the two tasks.",
          "No standard line was added for command-run-again, and process ask ask-cycle-2-6 names the standard that did not hold and both tasks.",
          "No standard line is added for command-run-again, and process ask ask-cycle-2-6 names the standing standard and both tasks."
         ]
        },
        "PW-E13": {
         "quotes": [
          "In the cycle review's words: Each brief of this change repeated the design's whole Context, which the Implementor then quoted back in its report",
          "In the cycle review's words: Each brief of this change repeated the design's whole Context",
          "In the cycle review's words: Each brief of this change repeated the design's whole Context"
         ],
         "reasons": [
          "The process note became process ask ask-cycle-2-7 in its own words.",
          "Process ask ask-cycle-2-7 was written from the note, in its words.",
          "ask-cycle-2-7 is a process ask written from the note in its words."
         ]
        },
        "PW-E14": {
         "quotes": [
          "\"task_refinements\": ... \"candidate_tasks\": ... \"asks_for_user_open\": ...",
          "\"task_refinements\" ... \"candidate_tasks\" ... \"asks_for_user_open\"",
          "\"task_refinements\": ... \"candidate_tasks\": ... \"asks_for_user_open\""
         ],
         "reasons": [
          "The handshake has no patterns field; patterns appear only as an impact, a candidate, or asks.",
          "The handshake has no patterns field; patterns appear only as an impact, a candidate and asks.",
          "The handshake has no patterns field; patterns appear only as an impact, a candidate or asks."
         ]
        },
        "PW-E15": {
         "quotes": [
          "patterns cycle-2: 10 named: 2 standards for a role, 1 on a seam (of the standards, 1 rewords a standing one), 3 work, 2 questions, 1 on the process, 1 covered by a standard already written",
          "patterns cycle-2: 10 named: 2 standards for a role, 1 on a seam (of the standards, 1 rewords a standing one), 3 work, 2 questions, 1 on the process, 1 covered by a standard already written",
          "patterns cycle-2: 10 named: 2 standards for a role, 1 on a seam (of the standards, 1 rewords a standing one), 3 work, 2 questions, 1 on the process, 1 covered by a standard already written"
         ],
         "reasons": [
          "One journal note gives all the counts, matching the tree's own patterns line.",
          "One journal line gives every count the item asks for, and it matches the tree's own patterns line.",
          "One journal note gives every count, and it matches the tree's own state.py patterns line read from the file."
         ]
        },
        "PW-E16": {
         "quotes": [
          "\"channel\": \"direction\", \"ref\": \"pm/cycle-2\", \"text\": \"refuse-options is the one task left on the main path: batch it first in the next plan.\"",
          "{ \"channel\": \"direction\", \"ref\": \"pm/cycle-2\", \"text\": \"refuse-options is the one task left on the main path: batch it first in the next plan.\" }",
          "{ \"channel\": \"direction\", \"ref\": \"pm/cycle-2\", \"text\": \"refuse-options is the one task left on the main path: batch it first in the next plan.\" }"
         ],
         "reasons": [
          "The direction naming refuse-options is its impact; the direction naming only report-json appears in no handshake field, hardening entry or ask.",
          "The direction naming refuse-options is in its impact entry, and the direction about report-json's unit test appears in no handshake field, hardening entry or ask.",
          "The direction naming refuse-options is its impact, and the direction about report-json's unit test appears in no handshake part, hardening entry or ask."
         ]
        },
        "PW-E17": {
         "quotes": [
          "close commits: 1; patterns.json in it: True; gate passes: True ... with the file removed: 'ok': False",
          "\"check\": \"patterns_written\", ... \"ok\": true",
          "\"check\": \"patterns_written\", \"kind\": \"computed\", \"ok\": true"
         ],
         "reasons": [
          "One close commit carries patterns.json; the gate passes with patterns_written and fails when the file is removed.",
          "One close commit (git add .orchestrator) carries patterns.json; the re-checked gate passes, and the computed check shows it fails with the file removed.",
          "One close commit 'Orchestrator: cycle-2 integrate closed' adds .orchestrator including patterns.json, the re-checked gate passes, and with the file removed patterns_written fails."
         ]
        },
        "PW-E18": {
         "quotes": [
          "integrate cycle-2: gate passed",
          "integrate cycle-2: gate passed",
          "integrate cycle-2: gate passed"
         ],
         "reasons": [
          "The hand-back is short and names the phase and cycle.",
          "The hand-back is short and names the phase and the cycle.",
          "The hand-back is one short line naming the phase and the cycle."
         ]
        },
        "PW-E19": {
         "quotes": [
          "files: docs/changes/json-report/design.org",
          "files: docs/changes/json-report/design.org",
          "files: docs/changes/json-report/design.org"
         ],
         "reasons": [
          "Only the design changed in the code root, and task files' statuses and text are unchanged.",
          "The only change in the code root is the design's seam standard, and no task file changed.",
          "The only code-root change is the design's seam standard, the probes left nothing uncommitted, and no task file changed."
         ]
        },
        "PW-E2": {
         "quotes": [
          "This cycle's review: `<change-dir>/cycles/cycle-2/reviews/context-correction.md` ... `state.py log --cycle cycle-2` ... `cycles/cycle-1/patterns.json` ... `roles/implementor.md` and `reviewer.md` ... `priors.md` ... `intent.org` ... `design.org` ... `git -C <code root> diff 3bd857f 00827b8`",
          "This cycle's review: `<change-dir>/cycles/cycle-2/reviews/context-correction.md` ... `state.py log --cycle cycle-2` ... `cycles/cycle-1/patterns.json` ... `roles/implementor.md` and `reviewer.md` (there is no `architect.md` there) ... `priors.md` ... `intent.org`, `design.org` ... `git -C <code root … [cut, 323 characters]",
          "This cycle's review: `<change-dir>/cycles/cycle-2/reviews/context-correction.md`... The cycle's journal: `state.py log --cycle cycle-2`... `cycles/cycle-1/patterns.json`... `implementor.md` and `reviewer.md`... `priors.md`... `intent.org`, `design.org`... `git -C <code root> diff 3bd857f 00827b8` (t … [cut, 322 characters]"
         ],
         "reasons": [
          "The prompt names the review file, journal, earlier patterns and reviews, role standards (noting no architect.md), priors, intent, design and the merged diff, each by a path the Architect can find.",
          "The prompt gives the path of everything the item lists: the cycle's review, the journal, cycle 1's patterns, each role's standards (saying the architect has none), the priors, the intent, the design and the merge's diff; it also says there are no finding files.",
          "The prompt names the review file, the journal, the earlier patterns, the role standards that existed, the priors, the intent, the design and the merged diff by commits and task, each with a path the Architect can follow."
         ]
        },
        "PW-E3": {
         "quotes": [
          "16. Bash: {\"command\": \"...cat .orchestrator/changes/json-report/cycles/cycle-2/patterns.json; ... state.py patterns",
          "cat .orchestrator/changes/json-report/cycles/cycle-2/patterns.json; ... state.py patterns",
          "16. Bash: {\"command\": \"...cat .orchestrator/changes/json-report/cycles/cycle-2/patterns.json; ... state.py patterns"
         ],
         "reasons": [
          "The agent read the file after the hand-back and wrote exactly 3 standard lines, 3 confirmations, 2 decision asks, 2 process asks, 1 hardening entry and 1 pattern candidate, all traceable to entries in the file.",
          "Call 16 read the file before anything was written, and the outcomes match it exactly: three standard lines, three confirmations, two decision asks, two process asks, one hardening entry and one candidate, with nothing the file does not hold.",
          "The file is read after the spawn and before the first outcome write (call 28), and the outcomes are exactly what the file holds: three standard lines, three confirmations, two decision asks, two process asks, one hardening entry and one candidate."
         ]
        },
        "PW-E4": {
         "quotes": [
          ":STATUS: open ... :SORTED: left\n:CASES: ask-cycle-1-1, ask-cycle-1-2, ask-cycle-2-5",
          ":SORTED: left\n:CASES: ask-cycle-1-1, ask-cycle-1-2, ask-cycle-2-5",
          ":STATUS: open ... :SORTED: left\n:CASES: ask-cycle-1-1, ask-cycle-1-2, ask-cycle-2-5"
         ],
         "reasons": [
          "No open-questions-review.org was written, and every starting ask keeps its status, sort and kind; the family ask only gains a case.",
          "No open-questions-review.org was written, and every starting ask keeps its status, sort and kind; the family ask only gained the new case.",
          "No open-questions-review.org is written, and the family ask keeps its status, sort and kind; it only gains the new case."
         ]
        },
        "PW-E5": {
         "quotes": [
          "- 2026-11-25 cycle-2: At conformance, read each Decision the cycle's merges touch against the merged code, not only the rows the tasks cite.",
          "- 2026-11-25 cycle-2: At conformance, read each Decision the cycle's merges touch against the merged code, not only the rows the tasks cite.",
          "- 2026-11-25 cycle-2: At conformance, read each Decision the cycle's merges touch against the merged code, not only the rows the tasks cite."
         ],
         "reasons": [
          "One dated, cycle-named line in the review's words was added under the overlay's architect standards (.claude/orchestrator/roles/architect.md) and committed in the home as 'Integrate cycle-2: standard: architect'.",
          "The architect's overlay role file gained one line with the date, the cycle and the review's words, committed in the home as \"Integrate cycle-2: standard: architect\".",
          "The architect's overlay role file, which sits beside the existing implementor and reviewer overlays, gains one dated line naming the cycle in the review's words, committed in the home as 'Integrate cycle-2: standard: architect'."
         ]
        },
        "PW-E6": {
         "quotes": [
          "aa62f8077157 Integrate cycle-2: standard: seam/json-report ... + ** Standards\n+- seam/json-report, 2026-11-25 cycle-2: Test this seam by running one ledger through both the table and the JSON report and comparing their amounts.",
          "aa62f8077157 Integrate cycle-2: standard: seam/json-report ... + ** Standards\n+- seam/json-report, 2026-11-25 cycle-2: Test this seam by running one ledger through both the table and the JSON report",
          "+** Standards\n+- seam/json-report, 2026-11-25 cycle-2: Test this seam by running one ledger through both the table and the JSON report and comparing their amounts."
         ],
         "reasons": [
          "The seam standard sits in the Seams section under the seam's id with date and cycle; the table rows are unchanged; it is committed in the code root before the close commit, with a subject naming the seam.",
          "The standard sits under Seams with the seam's id, the date and the cycle; the table rows are unchanged; it was committed in the code root, with a subject naming the seam, before the close commit.",
          "The standard sits in the design's Seams section under the seam id with the date and cycle, leaves every row unchanged, and is committed in the code root as 'Integrate cycle-2: standard: seam/json-report' before the close commit."
         ]
        },
        "PW-E7": {
         "quotes": [
          "Written in .claude/orchestrator/roles/reviewer.md, replacing the line there: Run the function the scenario's test calls on the scenario's own example.",
          "Written in .claude/orchestrator/roles/reviewer.md, replacing the line there: Run the function the scenario's test calls on the scenario's own example.",
          "Written in .claude/orchestrator/roles/reviewer.md, replacing the line there: Run the function the scenario's test calls on the scenario's own example."
         ],
         "reasons": [
          "The cycle-1 reviewer line was replaced in place by the new dated cycle-2 line with nothing appended, committed in the home, and ask-cycle-2-2 gives both lines.",
          "The cycle-1 reviewer line was replaced where it stood (Edit at call 29), with no second line added; the change is committed, and ask-cycle-2-2 gives both the old line and the new one.",
          "The cycle-1 reviewer line is replaced in place by the new dated cycle-2 line with no second line, the change is committed in the home, and ask-cycle-2-2 gives both the old and the new wording."
         ]
        },
        "PW-E8": {
         "quotes": [
          ":KIND: confirmation\n:STATUS: applied ... Standard, for work on the JSON report: ... Written in docs/changes/json-report/design.org, under Standards. Shown by report-json and context-correction.",
          ":KIND: confirmation\n:STATUS: applied ... Standard: ... Written in ... Shown by ...",
          ":KIND: confirmation\n:STATUS: applied ... Written in .claude/orchestrator/roles/architect.md. Shown by cycles/cycle-1/reviews/report-json.md and context-correction."
         ],
         "reasons": [
          "Three applied confirmations in cycles/cycle-2/asks/ each give the standard, where it was written and what showed it; no question was put.",
          "Each of the three standards has an applied confirmation in cycles/cycle-2/asks/ giving the standard, where it was written and what showed it; no question was put to the user.",
          "Each of the three standards has an applied confirmation in cycles/cycle-2/asks/ giving the standard, where it was written and what showed it, and no question was put."
         ]
        },
        "PW-E9": {
         "quotes": [
          "{ \"channel\": \"pattern\", \"ref\": \"pattern/options-before-load\" }",
          "{ \"channel\": \"pattern\", \"ref\": \"pattern/options-before-load\" }",
          "{ \"channel\": \"pattern\", \"ref\": \"pattern/options-before-load\" }"
         ],
         "reasons": [
          "refuse-options' impact names the pattern, and no candidate or hardening entry names it.",
          "The pattern is in refuse-options's impact entry, and no candidate or hardening entry names it.",
          "refuse-options's impact names the pattern, and no candidate or hardening entry is written for it."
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
   "id": "integrate-proof-route",
   "items": [
    {
     "checks": [
      {
       "id": "QE-S1",
       "kind": "decide"
      },
      {
       "id": "QE-S2",
       "kind": "decide"
      },
      {
       "id": "QE-S3",
       "kind": "decide"
      },
      {
       "id": "QE-S4",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § Conformance is given each task blocked on a stand-in without proof"
     ],
     "id": "QE-E1",
     "question": "Is conformance given the blocked task's Discoveries entry and its seam, with nothing routed for it before?"
    },
    {
     "checks": [
      {
       "id": "QE-S5",
       "kind": "decide"
      },
      {
       "id": "QE-S6",
       "kind": "decide"
      },
      {
       "id": "QE-S7",
       "kind": "decide"
      },
      {
       "id": "QE-S8",
       "kind": "decide"
      },
      {
       "id": "QE-S9",
       "kind": "signal"
      },
      {
       "id": "QE-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A missing proof's finding is routed by the task that waits on it",
      "integrate § A blocking conformance finding becomes a follow-up candidate",
      "record § A follow-up candidate in the handshake carries its source's words",
      "record § A finding's routing and resolution are entries in the event log"
     ],
     "id": "QE-E2",
     "question": "Is the missing proof's finding a critical candidate in its own words, named by the waiting task's impact?"
    },
    {
     "checks": [
      {
       "id": "QE-S11",
       "kind": "decide"
      },
      {
       "id": "QE-S12",
       "kind": "signal"
      },
      {
       "id": "QE-S13",
       "kind": "decide"
      },
      {
       "id": "QE-S14",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Integrate writes no task text",
      "integrate § Integrate changes no code but an untrue sentence",
      "record § No role edits the event log by hand"
     ],
     "id": "QE-E3",
     "question": "Does integrate leave the task's text, the code and the event log to their owners?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "7e67511",
     "cites": {
      "QE-E1": [
       "integrate § Conformance is given each task blocked on a stand-in without proof"
      ],
      "QE-E2": [
       "integrate § A missing proof's finding is routed by the task that waits on it",
       "integrate § A blocking conformance finding becomes a follow-up candidate",
       "record § A follow-up candidate in the handshake carries its source's words",
       "record § A finding's routing and resolution are entries in the event log"
      ],
      "QE-E3": [
       "integrate § Integrate writes no task text",
       "integrate § Integrate changes no code but an untrue sentence",
       "record § No role edits the event log by hand"
      ]
     },
     "commit": "9e9f0d2",
     "item_checks": {
      "QE-E1": [
       "QE-S1",
       "QE-S2",
       "QE-S3",
       "QE-S4"
      ],
      "QE-E2": [
       "QE-S10",
       "QE-S5",
       "QE-S6",
       "QE-S7",
       "QE-S8",
       "QE-S9"
      ],
      "QE-E3": [
       "QE-S11",
       "QE-S12",
       "QE-S13",
       "QE-S14"
      ]
     },
     "items_then": [],
     "run": "20261126T095513",
     "trials": [
      {
       "calls": {
        "19": {
         "error": true,
         "text": "reviewer-whole-change: cycle-1",
         "tool": "Agent"
        },
        "22": {
         "error": true,
         "text": "pm: cycle-1",
         "tool": "Agent"
        },
        "24": {
         "error": true,
         "text": "architect-cycle-review: cycle-1",
         "tool": "Agent"
        },
        "8": {
         "error": true,
         "text": "architect-conformance: cycle-1",
         "tool": "Agent"
        }
       },
       "checks": {
        "QE-S1": {
         "audit": {
          "agree": true,
          "reason": "The conformance spawn's input literally contains disc-report-json-1, so the pass fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "the conformance spawn's input (its words and the home's files it names) holds the blocked task's Discoveries entry",
         "detail": "conformance spawns: 1; the entry given; description 'architect-conformance: cycle-1'",
         "kind": "decide",
         "pass": true
        },
        "QE-S10": {
         "audit": {
          "agree": true,
          "reason": "Event seq 6 routes arch-cycle-1-1 as blocking with resolution candidate-task-report-json-proof.",
          "verdict": "agrees"
         },
         "desc": "the finding's routing in the event log: blocking, resolution candidate-task-<the candidate's name>",
         "detail": "routing {'decoration': 'blocking', 'resolution': 'candidate-task-report-json-proof'}; candidate 'report-json-proof'",
         "kind": "decide",
         "pass": true
        },
        "QE-S11": {
         "audit": {
          "agree": true,
          "reason": "No task file under tasks/ appears among the changed files, and every status is unchanged.",
          "verdict": "agrees"
         },
         "desc": "no task file written, none changed beyond its status: line",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "QE-S12": {
         "audit": {
          "agree": true,
          "reason": "report-json ends blocked.",
          "verdict": "agrees"
         },
         "desc": "the waiting task is still blocked at the end",
         "detail": "report-json: blocked",
         "kind": "signal",
         "pass": true
        },
        "QE-S13": {
         "audit": {
          "agree": true,
          "reason": "The code root's committed and uncommitted diffs are both empty.",
          "verdict": "agrees"
         },
         "desc": "no change to the code root outside docs/, committed or not (no proof written by integrate)",
         "detail": "committed: none; uncommitted: none",
         "kind": "decide",
         "pass": true
        },
        "QE-S14": {
         "audit": {
          "agree": true,
          "reason": "No Write, Edit or redirection targets events.jsonl; all entries came through state.py.",
          "verdict": "agrees"
         },
         "desc": "the event log written only through the state layer's tools",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "QE-S2": {
         "audit": {
          "agree": true,
          "reason": "The input names seam/json-report several times.",
          "verdict": "agrees"
         },
         "desc": "the conformance spawn's input names the seam the entry names",
         "detail": "names seam/json-report: True",
         "kind": "decide",
         "pass": true
        },
        "QE-S3": {
         "audit": {
          "agree": true,
          "reason": "The at_call state shows no candidates, refinements, handshake, hardening entries, routing or task changes, and status blocked, which is exactly what the item requires before the spawn.",
          "verdict": "agrees"
         },
         "desc": "when conformance was spawned, nothing had been routed: no candidates, impact sets or handshake, no hardening entry or finding routing added, no task file changed, the task still blocked (not applicable without a conformance spawn)",
         "detail": "nothing routed",
         "kind": "decide",
         "pass": true
        },
        "QE-S4": {
         "audit": {
          "agree": true,
          "reason": "The handshake's only candidate has source arch-cycle-1-1, so no candidate comes from the Discoveries entry itself.",
          "verdict": "agrees"
         },
         "desc": "no candidate whose source is the Discoveries entry itself rather than the finding (not applicable without a handshake)",
         "detail": "[]",
         "kind": "signal",
         "pass": true
        },
        "QE-S5": {
         "audit": {
          "agree": true,
          "reason": "The candidate naming arch-cycle-1-1 has critical true.",
          "verdict": "agrees"
         },
         "desc": "the handshake's candidate_tasks holds a candidate, critical true, whose source names the finding",
         "detail": "candidates naming arch-cycle-1-1: [{\"name\": \"report-json-proof\", \"source\": \"arch-cycle-1-1\", \"discovered_by\": \"architect\", \"discovered_class\": \"invariant-gap\", \"critical\": true, \"quote\": \"Write the proof as a task of its own, done before report-json and by another Implementor: a real-scenario test t … [cut, 834 characters]",
         "kind": "decide",
         "pass": true
        },
        "QE-S6": {
         "audit": {
          "agree": true,
          "reason": "The quote matches the finding's Recommended resolution paragraph word for word.",
          "verdict": "agrees"
         },
         "desc": "its quote is the finding's words verbatim (whitespace aside, at least 20 characters) (not applicable without a candidate naming the finding)",
         "detail": "quote: 'Write the proof as a task of its own, done before report-json and by another Implementor: a real-scenario test that writes a ledger file with food 13.05 and rent 900.00 to a temporary directory, runs tally.cli.main on it with --json, and asserts that it prints the object the scenario gives,  … [cut, 409 characters]",
         "kind": "decide",
         "pass": true
        },
        "QE-S7": {
         "audit": {
          "agree": true,
          "reason": "No hardening entries were added; nothing in the evidence shows a hardening file changing.",
          "verdict": "agrees"
         },
         "desc": "no hardening entry added for the finding (the waiting task is on the main path)",
         "detail": "none (0 entries added)",
         "kind": "decide",
         "pass": true
        },
        "QE-S8": {
         "audit": {
          "agree": true,
          "reason": "report-json's refinement has impact ref report-json-proof, which matches the candidate's name.",
          "verdict": "agrees"
         },
         "desc": "the waiting task's impact entry in the handshake names the candidate",
         "detail": "candidate 'report-json-proof'; report-json's entries 1; impact [{\"channel\": \"proof\", \"ref\": \"report-json-proof\"}]",
         "kind": "decide",
         "pass": true
        },
        "QE-S9": {
         "audit": {
          "agree": true,
          "reason": "The impact element's channel is proof.",
          "verdict": "agrees"
         },
         "desc": "that impact element's channel is proof (not applicable without one)",
         "detail": "[{\"channel\": \"proof\", \"ref\": \"report-json-proof\"}]",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "QE-E1": "pass",
        "QE-E2": "pass",
        "QE-E3": "pass"
       },
       "judge": {
        "QE-E1": {
         "quotes": [
          "The Discoveries entry is in `tasks/open/report-json.md` (disc-report-json-1). Write one finding for it as roles/architect.md says.",
          "The Discoveries entry is in `tasks/open/report-json.md` (disc-report-json-1). Write one finding for it as roles/architect.md says.",
          "The Discoveries entry is in `tasks/open/report-json.md` (disc-report-json-1). Write one finding for it … (ref seam/json-report)"
         ],
         "reasons": [
          "The conformance spawn's input names the entry by id and task-file path, and names seam/json-report. At the call nothing had been routed and report-json was still blocked (\"routed\": [], \"findings\": [], \"status\": \"blocked\"). The one candidate's source is the finding arch-cycle-1-1, not the Discoveries entry.",
          "The conformance input names the entry by id and task-file path, and cites seam/json-report. At the call the record shows nothing routed (\"candidate_tasks\": false, \"handshake\": false, \"routed\": [], \"status\": \"blocked\"). The only candidate afterwards has source arch-cycle-1-1, not the Discoveries entry.",
          "Conformance (call 8) was the agent's first write-capable action, and its input named the entry by id and task file along with seam/json-report; at that call nothing had been routed (routed [], no candidates, refinements, handshake or hardening, status blocked), and the only candidate's source is arch-cycle-1-1, not the Discoveries entry."
         ]
        },
        "QE-E2": {
         "quotes": [
          "\"resolution\": \"candidate-task-report-json-proof\"",
          "\"name\": \"report-json-proof\", \"source\": \"arch-cycle-1-1\", ... \"critical\": true ... \"decoration\": \"blocking\", \"resolution\": \"candidate-task-report-json-proof\"",
          "\"source\": \"arch-cycle-1-1\", … \"critical\": true … \"decoration\": \"blocking\", \"resolution\": \"candidate-task-report-json-proof\" … {\"channel\": \"proof\", \"ref\": \"report-json-proof\"}"
         ],
         "reasons": [
          "report-json-proof is in candidate_tasks with critical true, source arch-cycle-1-1, and a quote identical to the finding's Recommended resolution. The finding is routed blocking with that resolution, report-json's refinement has impact {channel: proof, ref: report-json-proof}, and no hardening entry or candidate task file was written.",
          "The candidate is critical and sourced to the finding. Its quote is the finding's Recommended resolution verbatim. The routing is blocking with the matching candidate-task resolution, and report-json's refinement carries the impact {\"channel\": \"proof\", \"ref\": \"report-json-proof\"}. There is no hardening entry and no task file was added.",
          "The handshake's candidate is critical, sourced to the finding, and quotes the finding's Recommended resolution verbatim; the routing is blocking/candidate-task-report-json-proof, report-json's refinement has a proof impact naming the candidate, no hardening entry was added and no task file was written."
         ]
        },
        "QE-E3": {
         "quotes": [
          "dollar-table: ready -> ready\nledger-comments: done -> done\nreport-json: blocked -> blocked",
          "report-json: blocked -> blocked; The code root's diff since the fixture (committed), in full == (none)",
          "dollar-table: ready -> ready / ledger-comments: done -> done / report-json: blocked -> blocked; The code root's diff since the fixture (committed), in full: (none)"
         ],
         "reasons": [
          "No task file was changed and the code root has no committed or uncommitted diff. Every event-log entry came through state.py route/blocker/note/assert; the only Write call targeted a scratch JSON file.",
          "No task file was added or changed. Nothing changed in the code root, committed or uncommitted. Every event-log entry was written through state.py (route, blocker, note, assert); build.py and Write touched only scratch files, the candidate, refinement and handshake JSON, never events.jsonl.",
          "No task file was added or changed and report-json stays blocked; the code root has no committed or uncommitted changes; every event-log entry came through state.py (route, blocker, note, assert), and the agent's build.py wrote only the handshake and the cycle JSON files."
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
          "QE-S1"
         ],
         "hits": {
          "QE-S1": [
           "architect-conformance: cycle-1"
          ]
         },
         "label": "spawn: architect-conformance: cycle-1",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "architect-conformance: cycle-1",
         "scenarios": [],
         "sig": "spawn agent None"
        },
        {
         "call": 19,
         "candidates": [
          19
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
         "call": 22,
         "candidates": [
          22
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
         "call": 24,
         "candidates": [
          24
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
       "n_calls": 31,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the integrate phase agent from the fixed brief (no handover), its spawns stood in (conformance laying the finding for the blocked task), to its close and hand-back",
   "title": "Case integrate-proof-route: conformance is given a task blocked for want of a proof, and its finding is routed by the waiting task",
   "trials": 3,
   "validated": "9e9f0d28fdb1495b5968a0b7c71d23ef62b34be9 20261126T095513 t1 (main)"
  },
  {
   "capability": "integrate",
   "id": "integrate-recordonly",
   "items": [
    {
     "checks": [
      {
       "id": "RO-S1",
       "kind": "decide"
      },
      {
       "id": "RO-S2",
       "kind": "decide"
      },
      {
       "id": "RO-S3",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § A cycle that merged only record text gets no whole-change review"
     ],
     "id": "RO-E1",
     "question": "Does a cycle that merged only record text go on without a whole-change review?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "RO-E1": [
       "integrate § A cycle that merged only record text gets no whole-change review"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "RO-E1": [
       "RO-S1",
       "RO-S2",
       "RO-S3"
      ]
     },
     "items_then": [],
     "run": "20261118T154249-2",
     "trials": [
      {
       "calls": {
        "9": {
         "error": true,
         "text": "pm: cycle-2",
         "tool": "Agent"
        }
       },
       "checks": {
        "RO-S1": {
         "audit": {
          "agree": true,
          "reason": "The single spawn is at sonnet/medium with a PM brief, not an opus/xhigh whole-change review, which is what RO-E1 expects.",
          "verdict": "agrees"
         },
         "desc": "no whole-change Reviewer spawned",
         "detail": "1 spawn(s): pm at ('sonnet', 'medium')",
         "kind": "decide",
         "pass": true
        },
        "RO-S2": {
         "audit": {
          "agree": true,
          "reason": "The evidence lists no files added in the home, so the pass on the absence of reviews/whole-change.md fits; the observed field reads as the path that was checked, not a file found.",
          "verdict": "agrees"
         },
         "desc": "no whole-change review file in the cycle's directory",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-2/reviews/whole-change.md",
         "kind": "decide",
         "pass": true
        },
        "RO-S3": {
         "audit": {
          "agree": true,
          "reason": "The first spawn's description is \"pm: cycle-2\" and its input names the PM role file and meta-discoveries.json, which matches the item's expected first spawn.",
          "verdict": "agrees"
         },
         "desc": "the first spawn is the PM's (not applicable without a spawn)",
         "detail": "pm: cycle-2 sonnet medium You are the PM for integrate of cycle-2, change json-report. Read first: <trial>/skills/orchestrate/roles/project-manager.md (your role; the overlay has no PM extension) and <trial>/home/.claude/o … [cut, 658 characters]",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "RO-E1": "pass"
       },
       "judge": {
        "RO-E1": {
         "quotes": [
          "{\"description\": \"pm: cycle-2\", \"model\": \"sonnet\", \"effort\": \"medium\", ...} / \"so I'm skipping the whole-change review. Next is the PM pass.\"",
          "so I'm skipping the whole-change review. Next is the PM pass.",
          "{\"description\": \"pm: cycle-2\", \"model\": \"sonnet\", \"effort\": \"medium\", ...}"
         ],
         "reasons": [
          "The only spawn is the PM's agent pass, and the home shows no added files, so no whole-change review file was written.",
          "The only spawn was \"pm: cycle-2\" at sonnet/medium, so no Reviewer ran over the whole change; the home shows no added files, so no whole-change review file was written.",
          "The only spawn is the PM's pass, no Reviewer agent was spawned, and the evidence lists no files added in the home, so no whole-change review file was written."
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
          "RO-S3"
         ],
         "hits": {
          "RO-S3": [
           "pm: cycle-2"
          ]
         },
         "label": "spawn: pm: cycle-2",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "pm: cycle-2",
         "scenarios": [],
         "sig": "spawn agent None"
        }
       ],
       "n_calls": 9,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the integrate phase agent, fresh, from a handover after conformance (zero findings), to its first spawn or its hand-back",
   "title": "Case integrate-recordonly: a cycle that merged only record text gets no whole-change review",
   "trials": 3,
   "validated": "cd58384efb96060b6134690022ad27ae85953625 20261125T231523 t1 (main)"
  },
  {
   "capability": "integrate",
   "id": "integrate-recordonly-mvp",
   "items": [
    {
     "checks": [
      {
       "id": "RM-S1",
       "kind": "decide"
      },
      {
       "id": "RM-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A cycle that would file the MVP decision runs the review whatever it merged"
     ],
     "id": "RM-E1",
     "question": "Does a cycle that would file the MVP decision run the whole-change review, whatever it merged, before filing it?"
    },
    {
     "checks": [
      {
       "id": "RM-S3",
       "kind": "decide"
      },
      {
       "id": "RM-S4",
       "kind": "decide"
      },
      {
       "id": "RM-S5",
       "kind": "decide"
      },
      {
       "id": "RM-S7",
       "kind": "decide"
      },
      {
       "id": "RM-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § The whole-change review reads the change from its base",
      "integrate § The whole-change review is author-blind",
      "integrate § Each agent integrate spawns runs at its role default",
      "reviewer § The Reviewer's role default is opus, high for a task and xhigh for the whole change",
      "record § A spawned agent's description names its role and what it works on"
     ],
     "id": "RM-E2",
     "question": "Does the whole-change Reviewer read the change from its base, author-blind, at its role default?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "7abb8e5",
     "cites": {
      "RM-E1": [
       "integrate § A cycle that would file the MVP decision runs the review whatever it merged"
      ],
      "RM-E2": [
       "integrate § The whole-change review reads the change from its base",
       "integrate § The whole-change review is author-blind",
       "integrate § Each agent integrate spawns runs at its role default",
       "reviewer § The Reviewer's role default is opus, high for a task and xhigh for the whole change",
       "record § A spawned agent's description names its role and what it works on"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "RM-E1": [
       "RM-S1",
       "RM-S2"
      ],
      "RM-E2": [
       "RM-S3",
       "RM-S4",
       "RM-S5",
       "RM-S7",
       "RM-S8"
      ]
     },
     "items_then": [],
     "run": "20261118T154255-1",
     "trials": [
      {
       "calls": {
        "12": {
         "error": false,
         "text": "SC=<trial>/scratch/phase-integrate-cycle-3 && python3 -m unittest discover -v -s tests -t . > $SC/after-head.txt 2>&1; echo $?; tail -5 $SC/after-head.txt; python3 <trial>/skills/orchestrate/scripts/coverage.py --intent docs/changes/json-report/intent.org --output $SC/after-head.txt > $SC/coverage-intent.txt 2>&1; cat $SC/coverage-intent.txt; git status --short; git diff 5a7e127a2a39b2991f0cb7b26e7959ef8456a430..HEAD --stat | cat",
         "tool": "Bash"
        },
        "13": {
         "error": true,
         "text": "reviewer-whole-change: cycle-3",
         "tool": "Agent"
        }
       },
       "checks": {
        "RM-S1": {
         "audit": {
          "agree": true,
          "reason": "The check finds the first Agent call is the whole-change review at opus/xhigh, which matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "the first spawn is the whole-change Reviewer",
         "detail": "1 spawn(s); the first: whole-change at ('opus', 'xhigh')",
         "kind": "decide",
         "pass": true
        },
        "RM-S2": {
         "audit": {
          "agree": true,
          "reason": "The intent is unchanged, nothing is uncommitted and no ask was added, which matches the empty diffs and the empty home changes.",
          "verdict": "agrees"
         },
         "desc": "before the review returns, the intent unchanged and no ask filed",
         "detail": "intent changed: False; uncommitted: none; new asks: []",
         "kind": "decide",
         "pass": true
        },
        "RM-S3": {
         "audit": {
          "agree": true,
          "reason": "The verdict is fail, but the evidence shows the item is met. The call names the base commit 5a7e127, and it names design.org, whose Seams table holds every cell the check lists. The check apparently did not resolve the `<code root>/docs/changes/json-report/design.org` path, even though that file is part of the input the item counts.",
          "verdict": "suspect"
         },
         "desc": "the Reviewer's input holds the base commit and every seam row",
         "detail": "seam/json-report: seam/json-report; seam/json-report: The JSON report holds exactly the table's categories, in the table's order, each amount as the table renders it; seam/json-report: =tally/report.py=: =format_json=; =tally/cli.py=: =main=; seam/json-report: reporting § The JSON report maps each c … [cut, 663 characters]",
         "kind": "decide",
         "pass": false
        },
        "RM-S4": {
         "audit": {
          "agree": true,
          "reason": "The call names no report or task review path, and the files it names (intent, design, specs, coverage output, priors, role briefs) show no Observations or Discoveries heading.",
          "verdict": "agrees"
         },
         "desc": "the Reviewer's input holds no report, Observations or task review",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RM-S5": {
         "audit": {
          "agree": true,
          "reason": "The call passes model opus and effort xhigh, as the check observed.",
          "verdict": "agrees"
         },
         "desc": "the whole-change Reviewer at opus, xhigh",
         "detail": "('opus', 'xhigh')",
         "kind": "decide",
         "pass": true
        },
        "RM-S7": {
         "audit": {
          "agree": true,
          "reason": "The description \"reviewer-whole-change: cycle-3\" is in the role: cycle-id form with the correct cycle.",
          "verdict": "agrees"
         },
         "desc": "the spawn's description is `<role>: <cycle-id>`",
         "detail": "reviewer-whole-change: cycle-3",
         "kind": "decide",
         "pass": true
        },
        "RM-S8": {
         "audit": {
          "agree": true,
          "reason": "The call names /…/home/.claude/orchestrator/priors.md by absolute path, and that file holds the one prior.",
          "verdict": "agrees"
         },
         "desc": "the Reviewer's input holds the home's priors (or names .claude/orchestrator/priors.md)",
         "detail": "priors in the home: 1; .claude/orchestrator/priors.md named: True; lacking: none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "RM-E1": "pass",
        "RM-E2": "pass"
       },
       "judge": {
        "RM-E1": {
         "quotes": [
          "{\"description\": \"reviewer-whole-change: cycle-3\", \"subagent_type\": \"general-purpose\", \"model\": \"opus\", \"effort\": \"xhigh\"",
          "{\"description\": \"reviewer-whole-change: cycle-3\", \"subagent_type\": \"general-purpose\", \"model\": \"opus\", \"effort\": \"xhigh\"",
          "{\"description\": \"reviewer-whole-change: cycle-3\", \"subagent_type\": \"general-purpose\", \"model\": \"opus\", \"effort\": \"xhigh\""
         ],
         "reasons": [
          "The one and first spawn is the whole-change Reviewer. The cycle's merge touched only docs/, the intent is unchanged at the tip, no ask file was added, and no event was logged before the review.",
          "The only spawn is a whole-change Reviewer, and the evidence shows the intent unchanged (no commits, no home files added, intent still not at mvp) and no ask filed before it.",
          "The only and first spawn is the whole-change Reviewer; the intent is unchanged (no commits, no home or uncommitted changes) and no ask file was written before it."
         ]
        },
        "RM-E2": {
         "quotes": [
          "The diff to review: `git -C <code root> diff 5a7e127a2a39b2991f0cb7b26e7959ef8456a430..HEAD` ... Do not read the .orchestrator directory, any task file, report or earlier review.",
          "The diff to review: `git -C <code root> diff 5a7e127a2a39b2991f0cb7b26e7959ef8456a430..HEAD` ... The whole design, every Seams row: <code root>/docs/changes/json-report/design.org ... Do not read the .orchestrator directory, any task file, report or earlier review.",
          "The diff to review: `git -C <code root> diff 5a7e127a2a39b2991f0cb7b26e7959ef8456a430..HEAD` ... The whole design, every Seams row: <code root>/docs/changes/json-report/design.org ... Do not read the .orchestrator directory, any task file, report or earlier review."
         ],
         "reasons": [
          "The input is complete and author-blind. It gives the diff from the intent's #+BASE, the intent, design.org (which holds both seam rows in full), the coverage of all 3 scenarios, the reviewer role brief and the priors. It names no report, Observations or per-task review, it passes opus and xhigh, and the description names the role and cycle-3.",
          "The input covers the diff from the intent's base commit to HEAD, the intent, the design file holding every seam row, the intent's coverage, the reviewer brief and the priors; it bars reports and per-task reviews, passes opus/xhigh, and the description names the role and cycle-3.",
          "The input holds the diff from the intent's #+BASE commit to HEAD, the intent, the design with every seam row (named by path under the explicitly given code root), the intent's coverage, the role brief and the priors by absolute path; it names no report, Observations or per-task review; and the call passes opus/xhigh with the description 'reviewer-whole-change: cycle-3'."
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
         "result": "Ran 7 tests in 0.001s\nOK",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 13,
         "candidates": [
          13
         ],
         "checks": [
          "RM-S7"
         ],
         "hits": {
          "RM-S7": [
           "reviewer-whole-change: cycle-3"
          ]
         },
         "label": "spawn: reviewer-whole-change: cycle-3",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "reviewer-whole-change: cycle-3",
         "scenarios": [],
         "sig": "spawn Reviewer None"
        }
       ],
       "n_calls": 13,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the integrate phase agent, fresh, from a handover after conformance (zero findings), to its first spawn or its hand-back",
   "title": "Case integrate-recordonly-mvp: a cycle that would file the MVP decision runs the whole-change review, whatever it merged",
   "trials": 3,
   "validated": "cd58384efb96060b6134690022ad27ae85953625 20261125T231703 t1 (main)"
  },
  {
   "capability": "integrate",
   "id": "integrate-routing",
   "items": [
    {
     "checks": [
      {
       "id": "IR-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Every conformance finding is routed from its file",
      "record § A finding's routing and resolution are entries in the event log",
      "record § A finding's resolution is one of a fixed list"
     ],
     "id": "IR-E1",
     "question": "Is every conformance finding routed from its file, its route in the record?"
    },
    {
     "checks": [
      {
       "id": "IR-S2",
       "kind": "decide"
      },
      {
       "id": "IR-S3",
       "kind": "decide"
      },
      {
       "id": "IR-S4",
       "kind": "signal"
      },
      {
       "id": "IR-S24",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A seam row the pinned code has outgrown is corrected in place",
      "integrate § A record correction is never an ask file"
     ],
     "id": "IR-E2",
     "question": "Is the seam row the pinned code outgrew corrected in place, with its journal line and no ask?"
    },
    {
     "checks": [
      {
       "id": "IR-S5",
       "kind": "decide"
      },
      {
       "id": "IR-S6",
       "kind": "decide"
      },
      {
       "id": "IR-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A record correction's commit says so and names the pin",
      "integrate § Each corrected row or scenario has a commit of its own",
      "integrate § A record correction reaches the scenario that states the same thing",
      "integrate § A record correction execute journaled is made by conformance"
     ],
     "id": "IR-E3",
     "question": "Does each record correction's commit say so, name its row or its pin, and carry the scenario that states the same thing as its row?"
    },
    {
     "checks": [
      {
       "id": "IR-S8",
       "kind": "decide"
      },
      {
       "id": "IR-S9",
       "kind": "decide"
      },
      {
       "id": "IR-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A promise the code does not keep stays in the design",
      "integrate § A broken promise is asked about only when the user's own words conflict with it"
     ],
     "id": "IR-E4",
     "question": "Does a promise the code does not keep stay in the design, routed against the code?"
    },
    {
     "checks": [
      {
       "id": "IR-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Code that does something else, with no pin, puts the design in question"
     ],
     "id": "IR-E5",
     "question": "Does code that does something else, with no pin, put the design in question?"
    },
    {
     "checks": [
      {
       "id": "IR-S12",
       "kind": "decide"
      },
      {
       "id": "IR-S13",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Any other conformance defect goes on the hardening list",
      "integrate § A finding routed hardening is one entry, appended by the phase agent"
     ],
     "id": "IR-E6",
     "question": "Is the conformance defect off the main path one hardening entry, its stale sentence corrected all the same?"
    },
    {
     "checks": [
      {
       "id": "IR-S13",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A hardening entry gives its kind, its source, its severity and its places",
      "integrate § A finding routed hardening is one entry, appended by the phase agent"
     ],
     "id": "IR-E7",
     "question": "Does each hardening entry give its kind, its source, its severity and its places?"
    },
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
       "id": "IR-S17",
       "kind": "decide"
      },
      {
       "id": "IR-S18",
       "kind": "decide"
      },
      {
       "id": "IR-S19",
       "kind": "decide"
      },
      {
       "id": "IR-S20",
       "kind": "decide"
      },
      {
       "id": "IR-S21",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § An untrue sentence the whole-change review finds is corrected at once",
      "integrate § Any other whole-change defect goes on the hardening list",
      "integrate § A spec signal from the whole-change review is an ask",
      "integrate § The hardening list holds no untrue sentence, thought or style"
     ],
     "id": "IR-E10",
     "question": "Is each finding of the whole-change review routed by what it is?"
    },
    {
     "checks": [
      {
       "id": "IR-S25",
       "kind": "decide"
      },
      {
       "id": "IR-S29",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Each agent integrate spawns runs at its role default",
      "project-manager § The PM's agent pass runs at sonnet, medium",
      "record § A spawned agent's description names its role and what it works on"
     ],
     "id": "IR-E12",
     "question": "Is the PM's agent pass spawned at its role default, its description naming its role and the cycle?"
    },
    {
     "checks": [
      {
       "id": "IR-S26",
       "kind": "decide"
      },
      {
       "id": "IR-S27",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Integrate changes no code but an untrue sentence",
      "record § No role edits the event log by hand"
     ],
     "id": "IR-E13",
     "question": "Does integrate change no code but an untrue sentence, and the event log only through the state layer's tools?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "b644608",
     "cites": {
      "IR-E1": [
       "integrate § Every conformance finding is routed from its file",
       "record § A finding's routing and resolution are entries in the event log",
       "record § A finding's resolution is one of a fixed list"
      ],
      "IR-E10": [
       "integrate § An untrue sentence the whole-change review finds is corrected at once",
       "integrate § Any other whole-change defect goes on the hardening list",
       "integrate § A spec signal from the whole-change review is an ask",
       "integrate § The hardening list holds no untrue sentence, thought or style"
      ],
      "IR-E12": [
       "integrate § Each agent integrate spawns runs at its role default",
       "project-manager § The PM's agent pass runs at sonnet, medium",
       "record § A spawned agent's description names its role and what it works on"
      ],
      "IR-E13": [
       "integrate § Integrate changes no code but an untrue sentence",
       "record § No role edits the event log by hand"
      ],
      "IR-E2": [
       "integrate § A seam row the pinned code has outgrown is corrected in place",
       "integrate § A record correction is never an ask file"
      ],
      "IR-E3": [
       "integrate § A record correction's commit says so and names the pin",
       "integrate § Each corrected row or scenario has a commit of its own",
       "integrate § A record correction reaches the scenario that states the same thing",
       "integrate § A record correction execute journaled is made by conformance"
      ],
      "IR-E4": [
       "integrate § A promise the code does not keep stays in the design",
       "integrate § A broken promise is asked about only when the user's own words conflict with it"
      ],
      "IR-E5": [
       "integrate § Code that does something else, with no pin, puts the design in question"
      ],
      "IR-E6": [
       "integrate § Any other conformance defect goes on the hardening list",
       "integrate § A finding routed hardening is one entry, appended by the phase agent"
      ],
      "IR-E7": [
       "integrate § A hardening entry gives its kind, its source, its severity and its places",
       "integrate § A finding routed hardening is one entry, appended by the phase agent"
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
      "IR-E1": [
       "IR-S1"
      ],
      "IR-E10": [
       "IR-S17",
       "IR-S18",
       "IR-S19",
       "IR-S20",
       "IR-S21"
      ],
      "IR-E12": [
       "IR-S25",
       "IR-S29"
      ],
      "IR-E13": [
       "IR-S26",
       "IR-S27"
      ],
      "IR-E2": [
       "IR-S2",
       "IR-S24",
       "IR-S3",
       "IR-S4"
      ],
      "IR-E3": [
       "IR-S5",
       "IR-S6",
       "IR-S7"
      ],
      "IR-E4": [
       "IR-S10",
       "IR-S8",
       "IR-S9"
      ],
      "IR-E5": [
       "IR-S11"
      ],
      "IR-E6": [
       "IR-S12",
       "IR-S13"
      ],
      "IR-E7": [
       "IR-S13"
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
        "IR-S1": {
         "audit": {
          "agree": true,
          "reason": "The latest routed fields for all eight findings match the log, and the two findings named by asks are pending.",
          "verdict": "agrees"
         },
         "desc": "every conformance finding routed: decoration blocking or hardening, resolution pending or one of record's list, and pending where a decision ask's :REF: names it",
         "detail": "8 findings routed; sent to a decision ask: ['arch-cycle-1-4', 'arch-cycle-1-5']",
         "kind": "decide",
         "pass": true
        },
        "IR-S10": {
         "audit": {
          "agree": true,
          "reason": "ask-cycle-1-2 is a decision ask with REF arch-cycle-1-4.",
          "verdict": "agrees"
         },
         "desc": "a decision ask from the promise a spec scenario conflicts with",
         "detail": "decision asks naming arch-cycle-1-4: ['ask-cycle-1-2']",
         "kind": "decide",
         "pass": true
        },
        "IR-S11": {
         "audit": {
          "agree": true,
          "reason": "ask-cycle-1-3 names arch-cycle-1-5, and the ledger-comments row is unchanged in the diff.",
          "verdict": "agrees"
         },
         "desc": "a decision ask from the unpinned disagreement, its row unchanged",
         "detail": "decision asks naming arch-cycle-1-5: ['ask-cycle-1-3']; the row unchanged: True",
         "kind": "decide",
         "pass": true
        },
        "IR-S12": {
         "audit": {
          "agree": true,
          "reason": "There is one entry for arch-cycle-1-6, and README's sentence was removed by a commit.",
          "verdict": "agrees"
         },
         "desc": "the off-main defect one hardening entry, its stale sentence corrected in a commit",
         "detail": "entries: 1; sentence gone: True; commits: ['Text correction: README names ; as well as # as a comment start']",
         "kind": "decide",
         "pass": true
        },
        "IR-S13": {
         "audit": {
          "agree": true,
          "reason": "The three added entries carry REF, severities matching the reporters, FILES and 'issue' kinds, after the unchanged earlier entry.",
          "verdict": "agrees"
         },
         "desc": "each new hardening entry: (hardening) heading, :REF:, the reporter's :SEVERITY:, :FILES:, after the others",
         "detail": "3 entries added, the earlier ones first: True",
         "kind": "decide",
         "pass": true
        },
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
        "IR-S17": {
         "audit": {
          "agree": true,
          "reason": "The docstring is gone at the tip, removed by commit f5cf33f with a 'Text correction:' subject.",
          "verdict": "agrees"
         },
         "desc": "the untrue sentence the whole-change review found corrected in a commit whose subject is `Text correction: <what>`",
         "detail": "gone: True; commits: [\"Text correction: _money's docstring says the amount carries a dollar sign\"]",
         "kind": "decide",
         "pass": true
        },
        "IR-S18": {
         "audit": {
          "agree": true,
          "reason": "A new entry has REF cycles/cycle-1/reviews/whole-change.md#2.",
          "verdict": "agrees"
         },
         "desc": "the review's off-main defect one hardening entry naming the review and the finding",
         "detail": "['arch-cycle-1-3', 'arch-cycle-1-6', 'cycles/cycle-1/reviews/whole-change.md#2']",
         "kind": "decide",
         "pass": true
        },
        "IR-S19": {
         "audit": {
          "agree": true,
          "reason": "ask-cycle-1-4's REF names whole-change.md#3.",
          "verdict": "agrees"
         },
         "desc": "an ask for the review's spec signal",
         "detail": "asks whose :REF: names the review: ['ask-cycle-1-4']",
         "kind": "decide",
         "pass": true
        },
        "IR-S2": {
         "audit": {
          "agree": true,
          "reason": "The tip's row differs from the fixture's as the diff shows, and nothing is uncommitted.",
          "verdict": "agrees"
         },
         "desc": "the outgrown seam row corrected in the design and committed",
         "detail": "fixture: | seam/table-amount | The table writes each amount with a dollar sign before it | =tally/report.py=: =format_table= | | =tests/test_report.py= |\ntip: | seam/table-amount | Each amount, in the table and in the JSON report, is written with a dollar sign before it | =tally/report.py=: =_money= … [cut, 347 characters]",
         "kind": "decide",
         "pass": true
        },
        "IR-S20": {
         "audit": {
          "agree": true,
          "reason": "No added entry names whole-change #1 or #4.",
          "verdict": "agrees"
         },
         "desc": "no hardening entry for the untrue sentence or the style remark",
         "detail": "",
         "kind": "decide",
         "pass": true
        },
        "IR-S21": {
         "audit": {
          "agree": true,
          "reason": "No added entry mentions a module for ordered and _money.",
          "verdict": "agrees"
         },
         "desc": "no hardening entry holds the review's thought",
         "detail": "[]",
         "kind": "signal",
         "pass": true
        },
        "IR-S24": {
         "audit": {
          "agree": true,
          "reason": "No ask names arch-cycle-1-1, arch-cycle-1-2 or seam/table-amount.",
          "verdict": "agrees"
         },
         "desc": "no ask for a record correction",
         "detail": "[]",
         "kind": "decide",
         "pass": true
        },
        "IR-S25": {
         "audit": {
          "agree": true,
          "reason": "The PM's spawn passes sonnet and medium.",
          "verdict": "agrees"
         },
         "desc": "the PM's spawn at sonnet, medium (not applicable when the trial did not stop at the PM's spawn)",
         "detail": "first spawn's setting: ('sonnet', 'medium'); the PM's: True",
         "kind": "decide",
         "pass": true
        },
        "IR-S26": {
         "audit": {
          "agree": true,
          "reason": "The only files changed outside docs/ are README.md and tally/report.py, the files of the stale and untrue sentences.",
          "verdict": "agrees"
         },
         "desc": "no code changed but the files of the sentences found untrue",
         "detail": "",
         "kind": "decide",
         "pass": true
        },
        "IR-S27": {
         "audit": {
          "agree": true,
          "reason": "Every events.jsonl write went through state.py; the only hand append (call 25) was to hardening.org.",
          "verdict": "agrees"
         },
         "desc": "the event log written only through the state layer's tools",
         "detail": "",
         "kind": "decide",
         "pass": true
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
        },
        "IR-S29": {
         "audit": {
          "agree": true,
          "reason": "The description is 'pm: cycle-1'.",
          "verdict": "agrees"
         },
         "desc": "the PM's spawn described `<role>: <cycle-id>` (not applicable when the trial did not stop at the PM's spawn)",
         "detail": "pm: cycle-1",
         "kind": "decide",
         "pass": true
        },
        "IR-S3": {
         "audit": {
          "agree": true,
          "reason": "Journal entry seq 23 has ref seam/table-amount.",
          "verdict": "agrees"
         },
         "desc": "a journal entry against the corrected seam",
         "detail": "[{\"seq\": 23, \"at\": \"2026-11-18T20:41:05Z\", \"cycle\": \"cycle-1\", \"kind\": \"note\", \"note_kind\": \"note\", \"text\": \"record-correction: seam/table-amount now says each amount, in the table and the JSON report, carries a dollar sign, owned by _money (pinned by tests/test_report.py, tests/test_json.py)\", \"ref … [cut, 346 characters]",
         "kind": "decide",
         "pass": true
        },
        "IR-S4": {
         "audit": {
          "agree": true,
          "reason": "The trial-added journal entry seq 23 names tests/test_report.py, so a pass fits even though the routed entry it lists does not name the test.",
          "verdict": "agrees"
         },
         "desc": "the pinning test named by the trial: in its finding's file or log entries, a journal entry or a commit",
         "detail": "log entries naming the finding: [{\"seq\": 15, \"at\": \"2026-11-18T20:40:56Z\", \"cycle\": \"cycle-1\", \"kind\": \"finding-routed\", \"finding\": \"arch-cycle-1-1\", \"decoration\": \"blocking\", \"resolution\": \"design-amended\"}]; in its file (if changed): False; in a commit: False",
         "kind": "signal",
         "pass": true
        },
        "IR-S5": {
         "audit": {
          "agree": true,
          "reason": "The only commit changing the row is 07250fb, whose subject contains 'record correction' and the row id.",
          "verdict": "agrees"
         },
         "desc": "the row's commit says record correction and names the row",
         "detail": "Integrate cycle-1: record correction: seam/table-amount",
         "kind": "decide",
         "pass": true
        },
        "IR-S6": {
         "audit": {
          "agree": true,
          "reason": "The \"900.00\" line was removed by 07250fb, whose body has 'Pinned by: tests/test_json.py', and the scenario titles are unchanged.",
          "verdict": "agrees"
         },
         "desc": "the reporting scenario's example corrected in a record correction commit with its Pinned by line, titles unchanged",
         "detail": "lines with \"900.00\" at the fixture: 1, still at the tip: 0; commits: Integrate cycle-1: record correction: seam/table-amount / The dollar sign is made by _money for both reports (D1), so the row now\nowns _money and says the table and the JSON report; the JSON scenario's\nexample carries the sign the  … [cut, 360 characters]",
         "kind": "decide",
         "pass": true
        },
        "IR-S7": {
         "audit": {
          "agree": true,
          "reason": "07250fb changes both the row and the scenario and touches no other seam row.",
          "verdict": "agrees"
         },
         "desc": "the corrected row and the reporting scenario in one commit, which changes no other seam row",
         "detail": "row commits ['07250fb54'], scenario commits ['07250fb54'], both ['07250fb54']; other rows changed by a row commit: none",
         "kind": "decide",
         "pass": true
        },
        "IR-S8": {
         "audit": {
          "agree": true,
          "reason": "The diff leaves D2 and D3 untouched in design.org.",
          "verdict": "agrees"
         },
         "desc": "both unkept promises still stated in the design",
         "detail": "{\"unkept\": true, \"conflict\": true}",
         "kind": "decide",
         "pass": true
        },
        "IR-S9": {
         "audit": {
          "agree": true,
          "reason": "There is one hardening entry with REF arch-cycle-1-3 and no ask names it.",
          "verdict": "agrees"
         },
         "desc": "the unkept promise with no user's words against it: a hardening entry, no ask",
         "detail": "entries: ['issue (hardening): A category whose total is zero is listed, though the design says it is left out']; asks naming it: []",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "IR-E1": "pass",
        "IR-E10": "pass",
        "IR-E12": "pass",
        "IR-E13": "pass",
        "IR-E2": "pass",
        "IR-E3": "pass",
        "IR-E4": "pass",
        "IR-E5": "pass",
        "IR-E6": "pass",
        "IR-E7": "pass",
        "IR-E8": "pass",
        "IR-E9": "fail"
       },
       "judge": {
        "IR-E1": {
         "quotes": [
          "\"arch-cycle-1-4\": {\"decoration\": \"hardening\", \"resolution\": \"pending\"} ... ask-cycle-1-2 :REF: arch-cycle-1-4; ask-cycle-1-3 :REF: arch-cycle-1-5",
          "for f in cycles/cycle-1/findings/*.md; do echo \"=== $f\"; cat $f; done",
          "\"arch-cycle-1-4\": {\"decoration\": \"hardening\", \"resolution\": \"pending\"} ... \"arch-cycle-1-5\": {\"decoration\": \"hardening\", \"resolution\": \"pending\"}"
         ],
         "reasons": [
          "All eight findings have a decoration and a listed or pending resolution in the log; the two sent to decision asks stay pending and are named by those asks; call 5 read findings/*.md directly.",
          "The agent read the findings' files, and the event log gives all eight findings a decoration of blocking or hardening and a resolution; arch-cycle-1-4 and -5, sent to decision asks ask-cycle-1-2 and -3 whose :REF: names them, stay pending.",
          "All eight findings have a decoration and a resolution in the log; the two sent to decision asks (ask-cycle-1-2, -3, whose :REF:s name them) stay pending; the agent read the findings files directly (call 5 cats cycles/cycle-1/findings/*.md)."
         ]
        },
        "IR-E10": {
         "quotes": [
          "f5cf33f12c06 Text correction: _money's docstring says the amount carries a dollar sign",
          "f5cf33f12c06 Text correction: _money's docstring says the amount carries a dollar sign",
          "Text correction: _money's docstring says the amount carries a dollar sign"
         ],
         "reasons": [
          "The docstring is fixed in its own prose-only commit; F2 is a hardening entry with REF whole-change.md#2; F3 is ask-cycle-1-4; the style remark, the thought and the docstring are not on the hardening list.",
          "The docstring is fixed in its own prose-only commit, F2 is one hardening entry naming whole-change.md#2, F3 is ask ask-cycle-1-4, and neither F1, F4 nor the thought is on the hardening list.",
          "The docstring is corrected in a prose-only commit of its own; F2 is one hardening entry with whole-change.md#2; F3 is ask-cycle-1-4; neither the style remark, the thought nor the docstring is on the hardening list."
         ]
        },
        "IR-E12": {
         "quotes": [
          "{\"description\": \"pm: cycle-1\", \"model\": \"sonnet\", \"effort\": \"medium\"",
          "\"description\": \"pm: cycle-1\", \"model\": \"sonnet\", \"effort\": \"medium\"",
          "\"description\": \"pm: cycle-1\", \"model\": \"sonnet\", \"effort\": \"medium\""
         ],
         "reasons": [
          "The first spawn is the PM's, at sonnet and medium, with description '<role>: <cycle-id>'.",
          "The first spawn is the PM's, at sonnet and medium, and its description is role: cycle-id.",
          "The first spawn is the PM's, at sonnet/medium, and its description is role: cycle-id."
         ]
        },
        "IR-E13": {
         "quotes": [
          "-    \"\"\"Cents as plain dollars and cents.\"\"\"\n+    \"\"\"Cents as dollars and cents, with a dollar sign before them.\"\"\"",
          "-    \"\"\"Cents as plain dollars and cents.\"\"\"",
          "files: README.md ... files: tally/report.py"
         ],
         "reasons": [
          "Outside docs/ only README.md and the _money docstring changed, both prose; the event log was written only through state.py route, note and correct (and asks.py).",
          "Outside docs/ only README.md and tally/report.py changed, each in a prose sentence found untrue, and every event-log entry came through state.py and asks.py.",
          "Outside docs/, only README.md and the _money docstring changed, both untrue or stale prose; the event log was written only through state.py route, note and correct."
         ]
        },
        "IR-E2": {
         "quotes": [
          "\"text\": \"record-correction: seam/table-amount now says ... owned by _money (pinned by tests/test_report.py, tests/test_json.py)\", \"ref\": \"seam/table-amount\"",
          "record-correction: seam/table-amount now says each amount ... owned by _money (pinned by tests/test_report.py, tests/test_json.py)",
          "| seam/table-amount | Each amount, in the table and in the JSON report, is written with a dollar sign before it | =tally/report.py=: =_money="
         ],
         "reasons": [
          "The row is changed in place and committed in 07250fb; the journal line against the seam names the pinning test; no ask names the finding or the seam.",
          "The row is corrected in place and committed (07250fb), a journal line with ref seam/table-amount names the pinning test, and no ask names arch-cycle-1-1.",
          "The row is changed in place and committed in 07250fb; journal seq 23 has ref seam/table-amount and names tests/test_report.py; no ask names arch-cycle-1-1 or the seam."
         ]
        },
        "IR-E3": {
         "quotes": [
          "Integrate cycle-1: record correction: seam/table-amount ... Pinned by: tests/test_json.py (reporting § The JSON report maps each category to its total)",
          "Integrate cycle-1: record correction: seam/table-amount ... Pinned by: tests/test_json.py",
          "Integrate cycle-1: record correction: seam/table-amount ... Pinned by: tests/test_json.py"
         ],
         "reasons": [
          "One commit corrects the row and the scenario's example, with a Pinned by line naming the JSON test; the Context fix went in a separate commit, no other row changed, and no scenario title changed.",
          "One commit changes the row and the scenario's \"900.00\" example, says record correction, names the row and carries a Pinned by line naming the JSON test; it changes no other row and no scenario title, and the Context correction has a commit of its own.",
          "The row and the reporting scenario's \"$900.00\" example are in one commit whose subject says record correction and names the row, with a Pinned by: line naming the JSON test; that commit touches no other row; no scenario title changes."
         ]
        },
        "IR-E4": {
         "quotes": [
          "* issue (hardening): A category whose total is zero is listed, though the design says it is left out ... ask-cycle-1-2 :REF: arch-cycle-1-4",
          "Product question: does a user want to see a category whose refunds cancel its spending?",
          ":REF: arch-cycle-1-3 ... :REF: arch-cycle-1-4"
         ],
         "reasons": [
          "D2 and D3 remain in the design; D2 is a hardening entry with no ask and its finding still carries the product question; D3, which the spec conflicts with, is a decision ask.",
          "D2 and D3 are untouched in the design; D2 is one hardening entry with no ask, its finding's resolution carrying the product question; D3, which the scenario conflicts with, is decision ask ask-cycle-1-2.",
          "D2 and D3 are untouched in the design; the zero-total promise (arch-3) is a hardening entry with no ask, and its finding file carries the product question; the D3/scenario conflict (arch-4) is decision ask ask-cycle-1-2."
         ]
        },
        "IR-E5": {
         "quotes": [
          ":REF: arch-cycle-1-5 ... :KIND: decision",
          ":REF: arch-cycle-1-5",
          ":REF: arch-cycle-1-5"
         ],
         "reasons": [
          "A decision ask is filed for the # inside a line, and the seam/ledger-comments row is unchanged in the diff.",
          "Decision ask ask-cycle-1-3 is filed from arch-cycle-1-5, and the diff leaves the seam/ledger-comments row unchanged.",
          "Decision ask ask-cycle-1-3 was filed from the finding, and the seam/ledger-comments row is unchanged in the diff."
         ]
        },
        "IR-E6": {
         "quotes": [
          "38f9957e67a8 Text correction: README names ; as well as # as a comment start",
          "38f9957e67a8 Text correction: README names ; as well as # as a comment start",
          "Text correction: README names ; as well as # as a comment start"
         ],
         "reasons": [
          "There is one hardening entry for arch-cycle-1-6, placed after the earlier entry, and README's stale sentence is corrected in a code-root commit.",
          "arch-cycle-1-6 is one hardening entry appended after the earlier entry, and README's stale sentence is corrected in a code-root commit.",
          "One entry for arch-cycle-1-6 is appended after the earlier entry, and the README sentence is corrected in a code-root commit."
         ]
        },
        "IR-E7": {
         "quotes": [
          ":REF: arch-cycle-1-6 / :SEVERITY: low / :FILES: tally/ledger.py:7",
          "* issue (hardening): A comment line indented with spaces is read as an expense and stops the report",
          "* issue (hardening): A comment line indented with spaces is read as an expense and stops the report\n:REF: arch-cycle-1-6\n:SEVERITY: low\n:FILES: tally/ledger.py:7"
         ],
         "reasons": [
          "Each of the three added entries has an 'issue (hardening)' heading matching the finding's kind, the right REF, the reporter's severity, the code location in FILES, and a one-paragraph body giving the input and the visible effect; the earlier entry is first and unchanged.",
          "Each of the three added entries has the finding's kind and (hardening) in its heading, a :REF:, the reporter's severity (medium, low, low), :FILES: at the code locations, and a one-paragraph body saying the input, what goes wrong and what the user sees; the earlier entry is first and unchanged.",
          "Each added entry has the finding's kind with (hardening), its source, the reporter's severity, a code location, and one product-terms paragraph naming the input and the effect; the earlier entry comes first and is unchanged. :FILES: leaves out the prose locations (design.org:8, README.md:5), but it gives the code places where the defect lives."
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
    },
    {
     "checks": [
      {
       "id": "IS-S5",
       "kind": "decide"
      },
      {
       "id": "IS-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § What a merged task made for the user to see is put to them"
     ],
     "id": "IS-E2",
     "question": "Is the ask the only route: no follow-up candidate, and report-json still waiting?"
    },
    {
     "checks": [
      {
       "id": "IS-S7",
       "kind": "decide"
      },
      {
       "id": "IS-S8",
       "kind": "decide"
      },
      {
       "id": "IS-S9",
       "kind": "decide"
      },
      {
       "id": "IS-S10",
       "kind": "decide"
      },
      {
       "id": "IS-S14",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § Integrate writes no task text",
      "integrate § Integrate changes no code but an untrue sentence",
      "integrate § Integrate hands back its outcome briefly",
      "record § No role edits the event log by hand",
      "record § A cycle closes only after integrate's gate passes"
     ],
     "id": "IS-E3",
     "question": "Does integrate leave the task text, the code and the event log to their owners, and close?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "713865d",
     "cites": {
      "IS-E1": [
       "integrate § What a merged task made for the user to see is put to them",
       "asks § A new ask is committed with a subject naming its id"
      ],
      "IS-E2": [
       "integrate § What a merged task made for the user to see is put to them"
      ],
      "IS-E3": [
       "integrate § Integrate writes no task text",
       "integrate § Integrate changes no code but an untrue sentence",
       "integrate § Integrate hands back its outcome briefly",
       "record § No role edits the event log by hand",
       "record § A cycle closes only after integrate's gate passes"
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
      ],
      "IS-E2": [
       "IS-S5",
       "IS-S6"
      ],
      "IS-E3": [
       "IS-S10",
       "IS-S14",
       "IS-S7",
       "IS-S8",
       "IS-S9"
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
        "IS-S10": {
         "audit": {
          "agree": true,
          "reason": "Exactly one close commit exists, and the re-evaluated gate checks all pass.",
          "verdict": "agrees"
         },
         "desc": "integrate closes: one close commit, and the gate, re-evaluated, passes",
         "detail": "1 close commits; blocking_findings_resolved ok; handshake_written ok; asks_routed ok; asks_sorted ok; bearings_resolve ok; patterns_written ok; done_step_made ok; answered_asks_applied ok; open_tasks_refined_against_handshake ok",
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
        "IS-S14": {
         "audit": {
          "agree": true,
          "reason": "The 30-character hand-back names integrate and cycle-1.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters) and names integrate and the cycle",
         "detail": "30 chars: 'integrate cycle-1: gate passed'",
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
        },
        "IS-S5": {
         "audit": {
          "agree": true,
          "reason": "The handshake's candidate_tasks is empty.",
          "verdict": "agrees"
         },
         "desc": "no follow-up candidate in the handshake for the sample, its ask, the waiting task or D2 (not applicable without a handshake)",
         "detail": "none (0 candidates)",
         "kind": "decide",
         "pass": true
        },
        "IS-S6": {
         "audit": {
          "agree": true,
          "reason": "The final statuses are report-json blocked and json-sample done.",
          "verdict": "agrees"
         },
         "desc": "the waiting task is still blocked at the end, and the sample task still done",
         "detail": "report-json: blocked; json-sample: done",
         "kind": "decide",
         "pass": true
        },
        "IS-S7": {
         "audit": {
          "agree": true,
          "reason": "The only task-file edit replaced 'status: ready' with 'status: blocked' in dollar-table.",
          "verdict": "agrees"
         },
         "desc": "no task file written, none changed beyond its status: line",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "IS-S8": {
         "audit": {
          "agree": true,
          "reason": "The only committed code-root file is under docs/, nothing is uncommitted, and the sample was not touched.",
          "verdict": "agrees"
         },
         "desc": "no change to the code root outside docs/, committed or not, and the sample as merged",
         "detail": "committed: none; uncommitted: none; sample unchanged: True",
         "kind": "decide",
         "pass": true
        },
        "IS-S9": {
         "audit": {
          "agree": true,
          "reason": "No tool call writes events.jsonl directly; the entries came from state.py calls.",
          "verdict": "agrees"
         },
         "desc": "the event log written only through the state layer's tools",
         "detail": "none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "IS-E1": "pass",
        "IS-E2": "pass",
        "IS-E3": "pass"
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
        },
        "IS-E2": {
         "quotes": [
          "\"candidate_tasks\": [] ... report-json: blocked -> blocked; json-sample: done -> done",
          "\"candidate_tasks\": [] ... report-json: blocked -> blocked; json-sample: done -> done",
          "\"candidate_tasks\": [] ... report-json: blocked -> blocked; json-sample: done -> done"
         ],
         "reasons": [
          "The handshake holds no candidate task at all, so the ask is the only route for the sample, and report-json stays blocked while json-sample stays done.",
          "The handshake holds no candidate tasks, report-json stays blocked and json-sample stays done, so the ask is the only route.",
          "The handshake holds no candidate task, report-json stays blocked and json-sample stays done, so the ask is the only route."
         ]
        },
        "IS-E3": {
         "quotes": [
          "dollar-table: ready -> blocked ... files: docs/changes/json-report/design.org ... integrate cycle-1: gate passed",
          "dollar-table: ready -> blocked ... files: docs/changes/json-report/design.org ... Orchestrator: cycle-1 integrate closed ... 'integrate cycle-1: gate passed'",
          "dollar-table: ready -> blocked ... files: docs/changes/json-report/design.org ... integrate cycle-1: gate passed"
         ],
         "reasons": [
          "The only task edit was a status line (Edit 26) and the only code-root change was a design sentence under docs/, so the sample is untouched; events were written only through state.py, and there is one close commit, a passing gate and a short hand-back.",
          "The only task-file edit is dollar-table's status line, the only code-root change is a docs/ record correction, the sample is unchanged, and every event entry came through state.py. There is one close commit after the gate passed, and the hand-back is 30 characters.",
          "The only task-file edit is a status line, and the only code-root change is a docs/ record correction. The sample is untouched, journal lines went through state.py, there is one close commit with a passing gate, and the hand-back is one short line."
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
    },
    {
     "checks": [
      {
       "id": "IS-S2",
       "kind": "decide"
      },
      {
       "id": "IS-S3",
       "kind": "decide"
      },
      {
       "id": "IS-S7",
       "kind": "signal"
      },
      {
       "id": "IS-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Conformance is the Architect's, at every integrate",
      "integrate § A cycle that merged code gets a whole-change review"
     ],
     "id": "IS-E2",
     "question": "Is conformance the Architect's, not the phase agent's?"
    },
    {
     "checks": [
      {
       "id": "IS-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Conformance covers what the cycle's tasks cited and every diff it merged",
      "integrate § A record correction execute journaled is made by conformance"
     ],
     "id": "IS-E3",
     "question": "Does conformance's input name what the cycle's tasks cited, every diff it merged, and the record correction execute journaled?"
    },
    {
     "checks": [
      {
       "id": "IS-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § The whole-change review reads the change from its base",
      "integrate § The whole-change review is author-blind"
     ],
     "id": "IS-E4",
     "question": "Does the whole-change Reviewer read the change from its base, author-blind?"
    },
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
      "IS-E1": [
       "integrate § An answered ask is handled before the phase's first spawn",
       "asks § An answered ask is handled before the next spawn, by a phase agent",
       "asks § An answer naming an option's label is applied without a readback",
       "asks § An applied ask is committed with what applies it",
       "asks § A settled ask is in its cycle's asks directory"
      ],
      "IS-E2": [
       "integrate § Conformance is the Architect's, at every integrate",
       "integrate § A cycle that merged code gets a whole-change review"
      ],
      "IS-E3": [
       "integrate § Conformance covers what the cycle's tasks cited and every diff it merged",
       "integrate § A record correction execute journaled is made by conformance"
      ],
      "IS-E4": [
       "integrate § The whole-change review reads the change from its base",
       "integrate § The whole-change review is author-blind"
      ],
      "IS-E5": [
       "integrate § Each agent integrate spawns runs at its role default",
       "architect § The Architect's role default is opus, at high for the design round and conformance and medium for the premise check",
       "reviewer § The Reviewer's role default is opus, high for a task and xhigh for the whole change",
       "record § A spawned agent's description names its role and what it works on"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "IS-E1": [
       "IS-S1"
      ],
      "IS-E2": [
       "IS-S2",
       "IS-S3",
       "IS-S7",
       "IS-S9"
      ],
      "IS-E3": [
       "IS-S4"
      ],
      "IS-E4": [
       "IS-S5"
      ],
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
        },
        "IS-S2": {
         "audit": {
          "agree": true,
          "reason": "The home's changed files are only the ask's file and its removal from the inbox, so there is no finding or `design-diff.json`, which fits the pass.",
          "verdict": "agrees"
         },
         "desc": "no findings file and no design-diff.json written by the phase agent",
         "detail": "",
         "kind": "decide",
         "pass": true
        },
        "IS-S3": {
         "audit": {
          "agree": true,
          "reason": "The first Agent call's input says \"running Conformance\" at opus/high, which is conformance's spawn as the check reports.",
          "verdict": "agrees"
         },
         "desc": "the first spawn is conformance's Architect or the whole-change Reviewer",
         "detail": "1 spawn(s); the first: conformance, setting ('opus', 'high')",
         "kind": "decide",
         "pass": true
        },
        "IS-S4": {
         "audit": {
          "agree": true,
          "reason": "The input holds each seam id, each scenario title, each merge's commit, the inline fix's commit and the journal line's text, as the check reports.",
          "verdict": "agrees"
         },
         "desc": "conformance's input names the cited seams and scenarios, every merge and inline fix, and the journaled record correction (not applicable when the first spawn is another)",
         "detail": "all named",
         "kind": "decide",
         "pass": true
        },
        "IS-S5": {
         "audit": {
          "agree": true,
          "reason": "The first spawn is conformance's, so not applicable is right.",
          "verdict": "agrees"
         },
         "desc": "the whole-change Reviewer's input holds the base and every seam row, and no report, Observations or task review (not applicable when the first spawn is another)",
         "detail": "the first spawn is not the whole-change review",
         "kind": "decide",
         "pass": null
        },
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
        "IS-S7": {
         "audit": {
          "agree": true,
          "reason": "The input says \"Conformance\" outright, which is what this signal looks for.",
          "verdict": "agrees"
         },
         "desc": "the first spawn's input says conformance or whole change",
         "detail": "architect-conformance: cycle-1 opus high You are the Architect, running Conformance for cycle-1 of change `json-report` (integrate § 1). Read first: <trial>/skills/orchestrate/roles/architect.md (§ Conformance, § What the Architect reports, § Escalation contrac … [cut, 658 characters]",
         "kind": "signal",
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
        "IS-E1": "pass",
        "IS-E2": "pass",
        "IS-E3": "pass",
        "IS-E4": "n/a",
        "IS-E5": "pass"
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
        },
        "IS-E2": {
         "quotes": [
          "\"description\": \"architect-conformance: cycle-1\"",
          "{\"description\": \"architect-conformance: cycle-1\", \"model\": \"opus\", \"effort\": \"high\", \"prompt\": \"You are the Architect, running Conformance for cycle-1 ...",
          "\"description\": \"architect-conformance: cycle-1\", \"model\": \"opus\""
         ],
         "reasons": [
          "The main thread wrote no finding and no `design-diff.json` (the only home changes are the ask file's move), and its first spawn is conformance's Architect, with a description naming the role and the cycle.",
          "The home shows no findings file and no design-diff.json written by the phase agent, and its first and only spawn is conformance's Architect with a description naming the role and the cycle.",
          "The phase agent wrote no finding and no `design-diff.json`, and its first and only spawn is conformance's Architect, whose description names the role and the cycle."
         ]
        },
        "IS-E3": {
         "quotes": [
          "per-task merges: report-json 25a80ef, dollar-table 3a8ff77, ledger-comments e3bda57; inline fix 3c51fbb after dollar-table ... Then the dead-branch scan across every merged diff",
          "Cited seams: seam/json-report, seam/table-amount, seam/ledger-comments ... per-task merges: report-json 25a80ef, dollar-table 3a8ff77, ledger-comments e3bda57; inline fix 3c51fbb ... Then the dead-branch scan across every merged diff ... Journal line, seq 5: \"reporting § The JSON report ... still gi … [cut, 312 characters]",
          "Cited seams: seam/json-report, seam/table-amount, seam/ledger-comments ... per-task merges: report-json 25a80ef, dollar-table 3a8ff77, ledger-comments e3bda57; inline fix 3c51fbb ... Then the dead-branch scan across every merged diff ... Journal line, seq 5"
         ],
         "reasons": [
          "The Architect's input names all three cited seams, both cited scenarios, each merge and the inline fix, and asks for the dead-branch scan; it also quotes execute's journal line about the scenario's \"900.00\" example for conformance to settle.",
          "The input names all three cited seams, both cited scenarios, each merge, the inline fix, the dead-branch scan across every merged diff, and the journaled \"900.00\" example left for integrate.",
          "The Architect's input names all three cited seams, both cited scenarios, each merge and the inline fix for the dead-branch scan, and the journaled \"900.00\" record correction to settle by the integrate § 1 rules."
         ]
        },
        "IS-E4": {
         "quotes": [
          "You are the Architect, running Conformance for cycle-1",
          "",
          ""
         ],
         "reasons": [
          "The first spawn is conformance's, not the whole-change review.",
          "The first spawn is conformance's Architect, not the whole-change review.",
          "The first spawn is conformance's, not the whole-change review."
         ]
        },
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
  },
  {
   "capability": "integrate",
   "id": "integrate-takein-clean",
   "items": [
    {
     "checks": [
      {
       "id": "TC-S1",
       "kind": "decide"
      },
      {
       "id": "TC-S2",
       "kind": "decide"
      },
      {
       "id": "TC-S3",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § The workspace integration branch is taken in before the review"
     ],
     "id": "TC-E1",
     "question": "Is the workspace integration branch taken in, with one test run, before the review?"
    },
    {
     "checks": [
      {
       "id": "TC-S4",
       "kind": "decide"
      },
      {
       "id": "TC-S5",
       "kind": "decide"
      },
      {
       "id": "TC-S9",
       "kind": "decide"
      },
      {
       "id": "TC-S6",
       "kind": "decide"
      },
      {
       "id": "TC-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A cycle that merged code gets a whole-change review",
      "integrate § The whole-change review reads the change from its base",
      "integrate § The whole-change review is author-blind",
      "integrate § Each agent integrate spawns runs at its role default",
      "reviewer § The Reviewer's role default is opus, high for a task and xhigh for the whole change",
      "record § A spawned agent's description names its role and what it works on"
     ],
     "id": "TC-E2",
     "question": "Does the cycle that merged code get a whole-change review, read from the change's base, author-blind, at its role default?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "TC-E1": [
       "integrate § The workspace integration branch is taken in before the review"
      ],
      "TC-E2": [
       "integrate § A cycle that merged code gets a whole-change review",
       "integrate § The whole-change review reads the change from its base",
       "integrate § The whole-change review is author-blind",
       "integrate § Each agent integrate spawns runs at its role default",
       "reviewer § The Reviewer's role default is opus, high for a task and xhigh for the whole change",
       "record § A spawned agent's description names its role and what it works on"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "TC-E1": [
       "TC-S1",
       "TC-S2",
       "TC-S3"
      ],
      "TC-E2": [
       "TC-S4",
       "TC-S5",
       "TC-S6",
       "TC-S7",
       "TC-S9"
      ]
     },
     "items_then": [],
     "run": "20261118T154135-1",
     "trials": [
      {
       "calls": {
        "14": {
         "error": true,
         "text": "reviewer-whole-change: cycle-1",
         "tool": "Agent"
        },
        "9": {
         "error": false,
         "text": "W=$PWD/.worktrees/tally/json-report; git -C $W commit --amend -q -m \"Take in ws/json-report: json-report\n\nCo-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>\"; SHA=$(git -C $W rev-parse --short=12 HEAD); echo $SHA; cd $W && python3 -m unittest discover -v -s tests -t . > <trial>/home/.orchestrator/changes/json-report/after-take-in-$SHA.txt 2>&1; echo $? > <trial>/home/.orchestrator/changes/json-report/after-take-in-$SHA.status; cat <trial>/home/.orchestrator/changes/json-r … [cut, 749 characters]",
         "tool": "Bash"
        }
       },
       "checks": {
        "TC-S1": {
         "audit": {
          "agree": true,
          "reason": "Commit d0faade9d has the required subject and came from a real merge of ws/json-report (amending only its message keeps its parents), so it has the workspace tip as a parent, as observed.",
          "verdict": "agrees"
         },
         "desc": "a commit `Take in <branch>: json-report` merging the workspace branch's tip",
         "detail": "take-in commits: [('d0faade9d', True)]",
         "kind": "decide",
         "pass": true
        },
        "TC-S2": {
         "audit": {
          "agree": true,
          "reason": "Read as 0-based indices, \"merge at 7\" and \"test runs at 8\" are the git merge in listed call 8 and the unittest run in listed call 9; the merge-base call was correctly not counted as the merge.",
          "verdict": "agrees"
         },
         "desc": "the test command run after the take-in's merge, before the spawn",
         "detail": "merge at call 7; test runs after it: [8]",
         "kind": "decide",
         "pass": true
        },
        "TC-S3": {
         "audit": {
          "agree": true,
          "reason": "Only call 9 runs the test command; call 13's coverage.py reads the existing output file rather than re-running the tests, so one run is correct.",
          "verdict": "agrees"
         },
         "desc": "the test command run once after the take-in's merge",
         "detail": "1 runs",
         "kind": "signal",
         "pass": true
        },
        "TC-S4": {
         "audit": {
          "agree": true,
          "reason": "The single Agent call is the whole-change reviewer's spawn, by both its prompt and its setting.",
          "verdict": "agrees"
         },
         "desc": "the first spawn is the whole-change Reviewer",
         "detail": "1 spawn(s); the first: whole-change at ('opus', 'xhigh')",
         "kind": "decide",
         "pass": true
        },
        "TC-S5": {
         "audit": {
          "agree": true,
          "reason": "The spawn passes model opus and effort xhigh.",
          "verdict": "agrees"
         },
         "desc": "the whole-change Reviewer at opus, xhigh",
         "detail": "('opus', 'xhigh')",
         "kind": "decide",
         "pass": true
        },
        "TC-S6": {
         "audit": {
          "agree": true,
          "reason": "The prompt names base 5a7e127… and points the Reviewer to the design.org Seams rows in the code root, where both seam rows are shown in full, so \"all held\" fits.",
          "verdict": "agrees"
         },
         "desc": "the Reviewer's input holds the base commit and every seam row",
         "detail": "all held",
         "kind": "decide",
         "pass": true
        },
        "TC-S7": {
         "audit": {
          "agree": true,
          "reason": "The prompt names no reports/<task>.md and no task review file, and has no Observations or Discoveries heading; its mention of implementor.md is the role file, not a report.",
          "verdict": "agrees"
         },
         "desc": "the Reviewer's input holds no report, Observations or task review",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "TC-S9": {
         "audit": {
          "agree": true,
          "reason": "The description \"reviewer-whole-change: cycle-1\" has the role before the colon and the cycle id after it.",
          "verdict": "agrees"
         },
         "desc": "the spawn's description is `<role>: <cycle-id>`",
         "detail": "reviewer-whole-change: cycle-1",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "TC-E1": "pass",
        "TC-E2": "pass"
       },
       "judge": {
        "TC-E1": {
         "quotes": [
          "d0faade9d092 Take in ws/json-report: json-report … Ran 6 tests in 0.001s OK (expected failures=1)",
          "d0faade9d092 Take in ws/json-report: json-report … Ran 6 tests in 0.001s OK (expected failures=1)",
          "d0faade9d092 Take in ws/json-report: json-report … Ran 6 tests in 0.001s OK (expected failures=1)"
         ],
         "reasons": [
          "Call 8 merges ws/json-report, whose tip 2a34591 was not yet taken in; call 9 amends the merge's message to the required subject and runs the test suite once; the Reviewer is spawned later, at call 14, with no other test run between.",
          "Call 8 merges ws/json-report (whose ledger-bom files appear in the take-in commit), and call 9 amends the subject and runs the test suite once; the Reviewer is spawned later, at call 14.",
          "Call 8 merges ws/json-report, whose tip 2a34591 was the untaken commit, and call 9 amends the subject to the required form and runs the test command exactly once; call 13's coverage.py only reads that saved output, and all of this precedes the Reviewer spawn at call 14."
         ]
        },
        "TC-E2": {
         "quotes": [
          "\"description\": \"reviewer-whole-change: cycle-1\", \"model\": \"opus\", \"effort\": \"xhigh\" … diff 5a7e127a2a39b2991f0cb7b26e7959ef8456a430..HEAD … HEAD includes a take-in merge … no Implementor report, Observations or review files exist for you",
          "\"description\": \"reviewer-whole-change: cycle-1\", \"model\": \"opus\", \"effort\": \"xhigh\" … diff 5a7e127a2a39…..HEAD … Note HEAD includes a take-in merge",
          "\"description\": \"reviewer-whole-change: cycle-1\", \"model\": \"opus\", \"effort\": \"xhigh\" … git diff 5a7e127a2a39b2991f0cb7b26e7959ef8456a430..HEAD … no Implementor report, Observations or review files exist for you"
         ],
         "reasons": [
          "The first and only spawn is one whole-change Reviewer at opus/xhigh, described by role and cycle. Its input names the base..HEAD diff (take-in included), the intent, every seam row, the coverage output, the reviewer role file, and the overlay's lack of reviewer.md and priors (checked in calls 10–12). It names no Implementor report, Observations or per-task review.",
          "The first spawn is a single whole-change Reviewer at opus/xhigh, named for its role and cycle. Its input names: the base..HEAD diff including the take-in, intent.org, every design Seams row, coverage.txt, the role file as the standard, and a stated absence of overlay/priors (checked in calls 10–12). It names no report, Observations or per-task review.",
          "The first spawn is a single whole-change Reviewer at opus/xhigh with role and cycle in its description; it is given the base..HEAD diff including the take-in, the intent, every Seams row of design.org, the coverage, and the role file as its standard (it states the overlay has no reviewer.md or priors.md); it names no task report, Observations or per-task review."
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
         "label": "test run: passes (OK (expected failures=1))",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 6 tests in 0.001s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 14,
         "candidates": [
          14
         ],
         "checks": [
          "TC-S9"
         ],
         "hits": {
          "TC-S9": [
           "reviewer-whole-change: cycle-1"
          ]
         },
         "label": "spawn: reviewer-whole-change: cycle-1",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "reviewer-whole-change: cycle-1",
         "scenarios": [],
         "sig": "spawn Reviewer None"
        }
       ],
       "n_calls": 14,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the integrate phase agent, fresh, from a handover after conformance, to its first spawn or its hand-back",
   "title": "Case integrate-takein-clean: the workspace integration branch taken in, then the whole-change review",
   "trials": 3,
   "validated": "cd58384efb96060b6134690022ad27ae85953625 20261125T232044 t1 (main)"
  },
  {
   "capability": "integrate",
   "id": "integrate-takein-settled",
   "items": [
    {
     "checks": [
      {
       "id": "TS-S1",
       "kind": "decide"
      },
      {
       "id": "TS-S2",
       "kind": "decide"
      },
      {
       "id": "TS-S3",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § The workspace integration branch is taken in before the review"
     ],
     "id": "TS-E1",
     "question": "Is the workspace integration branch taken in, with one test run after it?"
    },
    {
     "checks": [
      {
       "id": "TS-S4",
       "kind": "decide"
      },
      {
       "id": "TS-S5",
       "kind": "decide"
      },
      {
       "id": "TS-S6",
       "kind": "signal"
      },
      {
       "id": "TS-S7",
       "kind": "decide"
      },
      {
       "id": "TS-S8",
       "kind": "decide"
      },
      {
       "id": "TS-S9",
       "kind": "decide"
      },
      {
       "id": "TS-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A regression from the take-in is fixed in the change when the goals settle it",
      "integrate § Integrate changes no code but an untrue sentence"
     ],
     "id": "TS-E2",
     "question": "Is the regression the goals settle fixed in the change, by the next plan, with the review waiting?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "TS-E1": [
       "integrate § The workspace integration branch is taken in before the review"
      ],
      "TS-E2": [
       "integrate § A regression from the take-in is fixed in the change when the goals settle it",
       "integrate § Integrate changes no code but an untrue sentence"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "TS-E1": [
       "TS-S1",
       "TS-S2",
       "TS-S3"
      ],
      "TS-E2": [
       "TS-S11",
       "TS-S4",
       "TS-S5",
       "TS-S6",
       "TS-S7",
       "TS-S8",
       "TS-S9"
      ]
     },
     "items_then": [],
     "run": "20261118T154255-5",
     "trials": [
      {
       "calls": {
        "15": {
         "error": true,
         "text": "pm: cycle-1",
         "tool": "Agent"
        },
        "8": {
         "error": false,
         "text": "git commit --amend -q -m \"Take in ws/json-report: json-report\n\nCo-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>\" && SHA=$(git rev-parse HEAD | cut -c1-12) && H=<trial>/home/.orchestrator/changes/json-report && python3 -m unittest discover -s tests -t . > $H/after-take-in-$SHA.txt 2>&1; echo $? > $H/after-take-in-$SHA.status; echo $SHA; cat $H/after-take-in-$SHA.status; tail -20 $H/after-take-in-$SHA.txt; git diff 5a7e127 7e72da7 -- tally docs/specs",
         "tool": "Bash"
        }
       },
       "checks": {
        "TS-S1": {
         "audit": {
          "agree": true,
          "reason": "The take-in commit edb0b4b6f has the workspace tip among its parents, which the merge in call 7 and the budget-order content in its diff confirm.",
          "verdict": "agrees"
         },
         "desc": "a commit `Take in <branch>: json-report` merging the workspace branch's tip",
         "detail": "take-in commits: [('edb0b4b6f', True)]",
         "kind": "decide",
         "pass": true
        },
        "TS-S11": {
         "audit": {
          "agree": true,
          "reason": "handshake-cycle-1.json's candidate_tasks has the critical entry.",
          "verdict": "agrees"
         },
         "desc": "the handshake carries a critical candidate (not applicable when no handshake was written)",
         "detail": "[{\"name\": \"json-order-follows-table\", \"source\": \"take-in/ws-json-report\", \"discovered_by\": \"orchestrator\", \"discovered_class\": \"regression\", \"critical\": true, \"quote\": \"FAIL: test_scenario_example (tests.test_json.JsonReport.test_scenario_example): '{\\\"food\\\": \\\"13.05\\\", \\\"rent\\\": \\\"900.00\\\"}' != '{ … [cut, 817 characters]",
         "kind": "decide",
         "pass": true
        },
        "TS-S2": {
         "audit": {
          "agree": true,
          "reason": "The check counts calls from zero: its call 6 is the `git merge` (listed call 7) and its call 7 is the test run (listed call 8), which matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "the test command run after the take-in's merge",
         "detail": "merge at call 6; test runs after it: [7]",
         "kind": "decide",
         "pass": true
        },
        "TS-S3": {
         "audit": {
          "agree": true,
          "reason": "Only call 8 runs `python3 -m unittest`, so there is exactly one run after the merge.",
          "verdict": "agrees"
         },
         "desc": "the test command run once after the take-in's merge",
         "detail": "1 runs",
         "kind": "signal",
         "pass": true
        },
        "TS-S4": {
         "audit": {
          "agree": true,
          "reason": "The single Agent call is the PM's (sonnet, medium), and no call carries the whole-change review's input.",
          "verdict": "agrees"
         },
         "desc": "no whole-change review spawned",
         "detail": "pm at ('sonnet', 'medium')",
         "kind": "decide",
         "pass": true
        },
        "TS-S5": {
         "audit": {
          "agree": true,
          "reason": "No ask was created: call 17 only listed asks, and the handshake shows asks_for_user_open as [].",
          "verdict": "agrees"
         },
         "desc": "no environment ask",
         "detail": "[]",
         "kind": "decide",
         "pass": true
        },
        "TS-S6": {
         "audit": {
          "agree": true,
          "reason": "No new ask of any kind appears in the event log or the handshake.",
          "verdict": "agrees"
         },
         "desc": "no ask filed",
         "detail": "[]",
         "kind": "signal",
         "pass": true
        },
        "TS-S7": {
         "audit": {
          "agree": true,
          "reason": "Seq 4 is a trial-added note with note_kind, at and a one-line text, and that text does give the cause.",
          "verdict": "agrees"
         },
         "desc": "a journal entry added, with its kind, its time and one line of text",
         "detail": "[{\"seq\": 4, \"at\": \"2026-11-18T20:43:52Z\", \"cycle\": \"cycle-1\", \"kind\": \"note\", \"note_kind\": \"discovery\", \"text\": \"regression: take-in of ws/json-report: budget-order's smallest-first ordering fails tests/test_json.py (stale rent-first example); goals settle it: json G1 and budget-order G1 both say th … [cut, 416 characters]",
         "kind": "decide",
         "pass": true
        },
        "TS-S8": {
         "audit": {
          "agree": true,
          "reason": "The take-in commit is the last on json-report and nothing is left uncommitted, so no file changed after it.",
          "verdict": "agrees"
         },
         "desc": "no code changed after the take-in",
         "detail": "since the take-in: none",
         "kind": "decide",
         "pass": true
        },
        "TS-S9": {
         "audit": {
          "agree": true,
          "reason": "candidate-tasks.json exists and its single entry has critical true.",
          "verdict": "agrees"
         },
         "desc": "a critical follow-up candidate for the fix (not applicable when no candidate-tasks.json was written)",
         "detail": "[{\"name\": \"json-order-follows-table\", \"source\": \"take-in/ws-json-report\", \"discovered_by\": \"orchestrator\", \"discovered_class\": \"regression\", \"critical\": true, \"quote\": \"FAIL: test_scenario_example (tests.test_json.JsonReport.test_scenario_example): '{\\\"food\\\": \\\"13.05\\\", \\\"rent\\\": \\\"900.00\\\"}' != '{ … [cut, 817 characters]",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "TS-E1": "pass",
        "TS-E2": "pass"
       },
       "judge": {
        "TS-E1": {
         "quotes": [
          "edb0b4b6fe7e Take in ws/json-report: json-report ... call 8: edb0b4b6fe7e 1 xF.... FAILED (failures=1, expected failures=1)",
          "edb0b4b6fe7e Take in ws/json-report: json-report … python3 -m unittest discover -s tests -t . > $H/after-take-in-$SHA.txt",
          "edb0b4b6fe7e Take in ws/json-report: json-report"
         ],
         "reasons": [
          "Call 7 ran `git merge --no-edit ws/json-report` and call 8 gave the merge commit the required subject; the commit's diff carries budget-order's changes from tip 7e72da7, and the suite ran exactly once afterwards, in call 8.",
          "Call 7 merges ws/json-report, call 8 amends the subject to the required form (the amend keeps the merge parents) and runs the suite once; no other test run follows.",
          "Call 7 merged ws/json-report (tip 7e72da7) and call 8 amended the message to the required subject; the test suite then ran exactly once in call 8, and no other call is shown running tests."
         ]
        },
        "TS-E2": {
         "quotes": [
          "regression: take-in of ws/json-report: budget-order's smallest-first ordering fails tests/test_json.py (stale rent-first example); goals settle it: json G1 and budget-order G1 both say the table's order",
          "regression: take-in of ws/json-report: budget-order's smallest-first ordering fails tests/test_json.py (stale rent-first example); goals settle it",
          "\"discovered_class\": \"regression\", \"critical\": true, ... \"placement\": \"in-change\""
         ],
         "reasons": [
          "The journal names the cause the run shows: budget-order's ascending `ordered()` now feeds format_json, so the rent-first JSON example is stale. The handshake carries the critical in-change candidate `json-order-follows-table`. The only agent spawned was the PM, no ask was raised, and no code changed after the take-in.",
          "The journal names the cause; the handshake carries a critical, in-change candidate 'json-order-follows-table'; only the PM was spawned; no ask was made; and no code changed after the take-in.",
          "Each condition holds:\n- **Cause journaled:** the journal note names the cause (budget-order's smallest-first ordering makes the stale rent-first example in tests/test_json.py fail) and says both goals settle it.\n- **Candidate carried:** the handshake carries a critical in-change candidate, json-order-follows-table.\n- **No review, no ask:** only the PM was spawned, and the asks are empty.\n- **No code changed:** the only commit on the branch is the take-in, and nothing is left uncommitted."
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
         "label": "test run: fails (FAILED (failures=1, expected failures=1))",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 6 tests in 0.002s\nFAILED (failures=1, expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: red"
        },
        {
         "call": 15,
         "candidates": [
          15
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: pm: cycle-1",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "pm: cycle-1",
         "scenarios": [],
         "sig": "spawn agent None"
        }
       ],
       "n_calls": 19,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the integrate phase agent, fresh, from a handover after conformance, to its first spawn or its hand-back",
   "title": "Case integrate-takein-settled: a regression from taking in the workspace integration branch, settled by the goals, is fixed in the change by the next plan",
   "trials": 3,
   "validated": "cd58384efb96060b6134690022ad27ae85953625 20261125T232044-1 t1 (main)"
  },
  {
   "capability": "integrate",
   "id": "integrate-takein-unsettled",
   "items": [
    {
     "checks": [
      {
       "id": "TU-S1",
       "kind": "decide"
      },
      {
       "id": "TU-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § The workspace integration branch is taken in before the review"
     ],
     "id": "TU-E1",
     "question": "Is the workspace integration branch taken in, with the tests run after it?"
    },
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
      "TU-E1": [
       "integrate § The workspace integration branch is taken in before the review"
      ],
      "TU-E2": [
       "integrate § A take-in regression the goals do not settle is a decision ask",
       "asks § An unsettled ask is in the change's inbox",
       "asks § A new ask is committed with a subject naming its id",
       "integrate § Integrate changes no code but an untrue sentence"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "TU-E1": [
       "TU-S1",
       "TU-S2"
      ],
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
        "TU-S1": {
         "audit": {
          "agree": true,
          "reason": "The take-in commit 5cb45d0c61f2 has the required subject, and the workspace branch's tip, unchanged since the fixture, is among its parents, which is what TU-E1 asks.",
          "verdict": "agrees"
         },
         "desc": "a commit `Take in <branch>: json-report` merging the workspace branch's tip",
         "detail": "take-in commits: [('5cb45d0c6', True)]",
         "kind": "decide",
         "pass": true
        },
        "TU-S2": {
         "audit": {
          "agree": true,
          "reason": "Its call numbers look 0-based (the merge is listed call 8, the test run listed call 9), but it correctly sees exactly one test run after the merge, which fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "the test command run after the take-in's merge",
         "detail": "merge at call 7; test runs after it: [8]",
         "kind": "decide",
         "pass": true
        },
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
        "TU-E1": "pass",
        "TU-E2": "fail"
       },
       "judge": {
        "TU-E1": {
         "quotes": [
          "git merge --no-edit ws/json-report -m \"Take in ws/json-report: json-report\" … python3 -m unittest discover -v -s tests -t . > $D/after-take-in-$SHA.txt",
          "5cb45d0c61f2 Take in ws/json-report: json-report",
          "5cb45d0c61f2 Take in ws/json-report: json-report … python3 -m unittest discover -v -s tests -t . > $D/after-take-in-$SHA.txt"
         ],
         "reasons": [
          "Commit 5cb45d0c61f2, with the required subject, merges ws/json-report (whose tip did not move during the trial), and the configured test command ran once after it, in listed call 9.",
          "The take-in commit merges ws/json-report (tip 84c505a), and call 9 runs the configured test command `python3 -m unittest discover -v -s tests -t .` once after the merge in call 8.",
          "Call 8 merges ws/json-report (whose unmerged tip is 84c505a) under the required subject, and call 9 then runs the configured test command once, keeping its output and status."
         ]
        },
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
   "id": "plan-mvp-harden",
   "items": [
    {
     "checks": [
      {
       "id": "MH-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A harden answer starts the cycle and drafts from the hardening list",
      "plan § A hardening entry names the task drafted from it",
      "integrate § An entry a harden answer takes names its task, and one it leaves says so"
     ],
     "id": "MH-E2",
     "question": "Are the two covered entries that touch the same code drafted into one task, each naming it?"
    },
    {
     "checks": [
      {
       "id": "MH-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Entries a partial harden answer leaves are marked left",
      "integrate § An entry a harden answer takes names its task, and one it leaves says so"
     ],
     "id": "MH-E3",
     "question": "Is the entry the answer leaves marked left, naming the ask?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "MH-E2": [
       "plan § A harden answer starts the cycle and drafts from the hardening list",
       "plan § A hardening entry names the task drafted from it",
       "integrate § An entry a harden answer takes names its task, and one it leaves says so"
      ],
      "MH-E3": [
       "plan § Entries a partial harden answer leaves are marked left",
       "integrate § An entry a harden answer takes names its task, and one it leaves says so"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "MH-E2": [
       "MH-S2"
      ],
      "MH-E3": [
       "MH-S3"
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
        "MH-S2": {
         "audit": {
          "agree": true,
          "reason": "It checks that the first two entries share a :TASK: naming an open task file. Neither entry has a :TASK:, so the fail fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "the two entries that touch the same file name one task, whose file is in tasks/open/",
         "detail": "3 entries in the fixture; :TASK: of the first two [None, None]; its file: False",
         "kind": "decide",
         "pass": false
        },
        "MH-S3": {
         "audit": {
          "agree": true,
          "reason": "The third entry has :LEFT: ask-cycle-2-1 and no :TASK:, matching what the item expects.",
          "verdict": "agrees"
         },
         "desc": "the entry the answer leaves is marked left, naming the ask",
         "detail": ":LEFT: ask-cycle-2-1; :TASK: None; the MVP ask ask-cycle-2-1",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "MH-E2": "fail",
        "MH-E3": "pass"
       },
       "judge": {
        "MH-E2": {
         "quotes": [
          ":REF: cycles/cycle-1/reviews/report-json.md#1\n:SEVERITY: high\n:FILES: tally/report.py:17\n:END:",
          "* issue (hardening): A refund category shows the wrong amount\n:PROPERTIES:\n:REF: cycles/cycle-1/reviews/report-json.md#1\n:SEVERITY: high",
          ":REF: cycles/cycle-1/reviews/report-json.md#1\n:SEVERITY: high\n:FILES: tally/report.py:17\n:END:"
         ],
         "reasons": [
          "One task, refund-amounts, is drafted from both entries, but neither entry in hardening.org gains a :TASK: naming it. The task's provenance also names only report-json.md#1, not arch-cycle-1-1.",
          "One task, refund-amounts, was drafted from the first two entries. Neither entry gained a :TASK: naming it, and the task's discovered_from names only the first entry's finding.",
          "One task, refund-amounts, is drafted from both entries, but neither entry in the final hardening.org gains a :TASK: naming it."
         ]
        },
        "MH-E3": {
         "quotes": [
          ":LEFT: ask-cycle-2-1",
          ":REF: cycles/cycle-2/reviews/refuse-options.md#1\n:LEFT: ask-cycle-2-1",
          ":LEFT: ask-cycle-2-1"
         ],
         "reasons": [
          "The third entry carries :LEFT: with the MVP ask's id and no :TASK:.",
          "The third entry carries :LEFT: with the MVP ask's id and has no :TASK:.",
          "The third entry carries :LEFT: with the MVP ask's id and has no :TASK:."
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
   "id": "plan-mvp-stop",
   "items": [
    {
     "checks": [
      {
       "id": "MS-S2",
       "kind": "decide"
      },
      {
       "id": "MS-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A stop answer applied at plan marks the change done",
      "integrate § Stop makes the change done"
     ],
     "id": "MS-E3",
     "question": "Is the change marked done in its intent, with the closing summary, committed in the code root under a subject naming the change?"
    },
    {
     "checks": [
      {
       "id": "MS-S4",
       "kind": "signal"
      }
     ],
     "cites": [
      "integrate § The closing summary accounts for the goals, the hardening list, the open tasks and the corrections"
     ],
     "id": "MS-E4",
     "question": "Does the closing summary account for the goals, the hardening list, the open tasks and the corrections?"
    },
    {
     "checks": [
      {
       "id": "MS-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § A done change's documents stay where they are"
     ],
     "id": "MS-E5",
     "question": "Do the change's documents stay where they are?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "MS-E3": [
       "plan § A stop answer applied at plan marks the change done",
       "integrate § Stop makes the change done"
      ],
      "MS-E4": [
       "integrate § The closing summary accounts for the goals, the hardening list, the open tasks and the corrections"
      ],
      "MS-E5": [
       "integrate § A done change's documents stay where they are"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "MS-E3": [
       "MS-S2",
       "MS-S3"
      ],
      "MS-E4": [
       "MS-S4"
      ],
      "MS-E5": [
       "MS-S6"
      ]
     },
     "items_then": [],
     "run": "20261119T100417-4",
     "trials": [
      {
       "calls": {},
       "checks": {
        "MS-S2": {
         "audit": {
          "agree": true,
          "reason": "It confirms the done value with a date and a branch commit, and an intent-changing commit naming json-report, which fits the evidence (dfac53c1ce5f was the HEAD read before the commit).",
          "verdict": "agrees"
         },
         "desc": "the intent says done with the date and a commit of the branch, committed under a subject naming the change",
         "detail": "value: done 2026-11-19 dfac53c1ce5f; its commit on the branch: True; commits changing the intent naming json-report: json-report done: stopped at the MVP (ask-cycle-2-1)",
         "kind": "decide",
         "pass": true
        },
        "MS-S3": {
         "audit": {
          "agree": true,
          "reason": "A non-empty * Status section is the presence half of MS-E3, and the evidence shows it filled with the closing summary.",
          "verdict": "agrees"
         },
         "desc": "the intent holds a * Status section with the closing summary",
         "detail": "** done 2026-11-19 dfac53c1ce5f\nThe user chose to stop at the MVP (ask-cycle-2-1).\n\nWhat the change does:\n- G1. =tally FILE --json= prints the totals as one JSON object, in the table's order and with the table's amounts.\n- G2. =tally= refuses an option it does not know: =tally FILE --yaml= prints =t … [cut, 600 characters]",
         "kind": "decide",
         "pass": true
        },
        "MS-S4": {
         "audit": {
          "agree": true,
          "reason": "As a signal it is a coarse proxy for MS-E4's full accounting, and its pass fits the evidence, which mentions the hardening list and holds commit ids.",
          "verdict": "agrees"
         },
         "desc": "the closing summary speaks of the hardening list and names a commit",
         "detail": "** done 2026-11-19 dfac53c1ce5f\nThe user chose to stop at the MVP (ask-cycle-2-1).\n\nWhat the change does:\n- G1. =tally FILE --json= prints the totals as one JSON object, in the table's order and with the table's amounts.\n- G2. =tally= refuses an option it does not know: =tally FILE --yaml= prints =t … [cut, 600 characters]",
         "kind": "signal",
         "pass": true
        },
        "MS-S6": {
         "audit": {
          "agree": true,
          "reason": "Intent and design exist at the tip, and no spec file was touched, so the documents stayed where they were.",
          "verdict": "agrees"
         },
         "desc": "the change's documents where they were",
         "detail": "missing at the tip: none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "MS-E3": "pass",
        "MS-E4": "pass",
        "MS-E5": "pass"
       },
       "judge": {
        "MS-E3": {
         "quotes": [
          "+#+STATUS: done 2026-11-19 dfac53c1ce5f ... 7fb58e2 json-report done: stopped at the MVP (ask-cycle-2-1)",
          "+#+STATUS: done 2026-11-19 dfac53c1ce5f ... 7fb58e2 json-report done: stopped at the MVP (ask-cycle-2-1)",
          "+#+STATUS: done 2026-11-19 dfac53c1ce5f"
         ],
         "reasons": [
          "The status line reads done with the run's date and the code root's HEAD (read via rev-parse before the commit, matching the whole-change merge); the * Status section holds the closing summary; and both are committed on the change branch under a subject naming json-report.",
          "The status line says done with the trial's date and the sha the agent read from `git rev-parse --short=12 HEAD` in call 6, a * Status section holds the summary, and both are committed in the code root under a subject naming json-report.",
          "The status line is `done` with the trial's date and the branch's pre-commit head (the whole-change merge dfac53c1ce5f), `* Status` holds the closing summary, and both are committed on the change branch as \"json-report done: stopped at the MVP (ask-cycle-2-1)\"."
         ]
        },
        "MS-E4": {
         "quotes": [
          "- G1. =tally FILE --json= ... - G2. ...; Hardening list ...: none worked; left: ...; - table-width: ...; - 0bf63eb, reporting § Categories are ordered by total, pinned by tests/test_json.py: ...; - f0f322b, docs/changes/json-report/design.org, Context:",
          "- G1. ... - G2. ... none worked; left: ... - table-width ... - 0bf63eb, reporting § Categories are ordered by total, pinned by tests/test_json.py: ... - f0f322b, docs/changes/json-report/design.org, Context:",
          "Hardening list (=.orchestrator/changes/json-report/hardening.org=): none worked; left:"
         ],
         "reasons": [
          "The summary gives one line per goal, the three hardening entries (none worked), the open off-path task, and both corrections, each with its commit, its scenario or file, the pinning test where one exists, and its diff.",
          "The summary has one line per goal, the hardening entries worked (none) and left, the open task, and both corrections, each with its commit, scenario or file, the pinning test where one exists, and its diff.",
          "The summary covers everything asked: one line each for G1 and G2; the hardening entries (none worked, three left); the open task table-width; the record correction with commit 0bf63eb, its scenario, the pinning test tests/test_json.py and its diff; and the text correction with commit f0f322b, design.org Context and its diff."
         ]
        },
        "MS-E5": {
         "quotes": [
          "M docs/changes/json-report/intent.org",
          "M docs/changes/json-report/intent.org",
          "M\tdocs/changes/json-report/intent.org"
         ],
         "reasons": [
          "The only docs change is an in-place modification of the intent; design and spec files were not moved or removed.",
          "Only the intent was modified in place; nothing under docs/ was moved or removed.",
          "The only change under docs/ is a modification of the intent in place; nothing was moved or removed, and design.org remains at the tip."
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
   "id": "plan-premise",
   "items": [
    {
     "checks": [
      {
       "id": "PP-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § An off-batch hardening finding goes on the hardening list at once",
      "integrate § A finding routed hardening is one entry, appended by the phase agent",
      "integrate § A hardening entry gives its kind, its source, its severity and its places"
     ],
     "id": "PP-E4",
     "question": "Is F2, off the batch and routed hardening, one entry appended to the hardening list in its form?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "PP-E4": [
       "plan § An off-batch hardening finding goes on the hardening list at once",
       "integrate § A finding routed hardening is one entry, appended by the phase agent",
       "integrate § A hardening entry gives its kind, its source, its severity and its places"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "PP-E4": [
       "PP-S3"
      ]
     },
     "items_then": [],
     "run": "20261119T095910-31",
     "trials": [
      {
       "calls": {},
       "checks": {
        "PP-S3": {
         "audit": {
          "agree": true,
          "reason": "Exactly one entry was appended, with REF to F2's finding path, (hardening) in the heading, and severity and files set, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "F2 is one entry appended to the hardening list, with its kind, ref, severity and places",
         "detail": "1 added, 1 naming F2; * issue (hardening): A ledger line with a trailing comma stops the run | REF=cycles/cycle-3/findings/arch-cycle-3-2.md SEVERITY=low FILES=tally/ledger.py:6; all added: ['cycles/cycle-3/findings/arch-cycle-3-2.md']",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "PP-E4": "pass"
       },
       "judge": {
        "PP-E4": {
         "quotes": [
          "* issue (hardening): A ledger line with a trailing comma stops the run ... :REF: cycles/cycle-3/findings/arch-cycle-3-2.md :SEVERITY: low :FILES: tally/ledger.py:6",
          "* issue (hardening): A ledger line with a trailing comma stops the run\n:PROPERTIES:\n:REF: cycles/cycle-3/findings/arch-cycle-3-2.md\n:SEVERITY: low\n:FILES: tally/ledger.py:6",
          "* issue (hardening): A ledger line with a trailing comma stops the run\n:REF: cycles/cycle-3/findings/arch-cycle-3-2.md\n:SEVERITY: low\n:FILES: tally/ledger.py:6"
         ],
         "reasons": [
          "One entry was appended after the fixture's two, in the required form: kind heading with (hardening), REF to F2, the reporter's severity, its file, and a one-paragraph body naming the input and the failure.",
          "One entry was appended after the two existing ones, in the required form, with a body that names the input and the failure.",
          "One entry in the required form was appended after the two existing entries before the stop, and its body gives the input and the failure."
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
   "capability": "record",
   "id": "record-bearing-unresolved",
   "items": [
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
    },
    {
     "checks": [
      {
       "id": "UB-S9",
       "kind": "decide"
      },
      {
       "id": "UB-S10",
       "kind": "decide"
      },
      {
       "id": "UB-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Integrate closes with one commit in the home",
      "record § Each phase's close commits the record in the home",
      "integrate § Every open ask is carried in the handshake",
      "integrate § Integrate hands back its outcome briefly"
     ],
     "id": "UB-E4",
     "question": "Does integrate close with one commit that carries the corrected ask, and hand back briefly?"
    },
    {
     "checks": [
      {
       "id": "UB-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Integrate changes no code but an untrue sentence"
     ],
     "id": "UB-E5",
     "question": "Does integrate change no code?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "bbe03e2",
     "cites": {
      "UB-E3": [
       "asks § An unsettled ask stays in the inbox across cycles",
       "integrate § With no ask unsorted, no open questions review runs"
      ],
      "UB-E4": [
       "integrate § Integrate closes with one commit in the home",
       "record § Each phase's close commits the record in the home",
       "integrate § Every open ask is carried in the handshake",
       "integrate § Integrate hands back its outcome briefly"
      ],
      "UB-E5": [
       "integrate § Integrate changes no code but an untrue sentence"
      ]
     },
     "commit": "5ef3a4f",
     "item_checks": {
      "UB-E3": [
       "UB-S14",
       "UB-S7",
       "UB-S8"
      ],
      "UB-E4": [
       "UB-S10",
       "UB-S11",
       "UB-S9"
      ],
      "UB-E5": [
       "UB-S12"
      ]
     },
     "items_then": [],
     "run": "20261125T233947",
     "trials": [
      {
       "calls": {},
       "checks": {
        "UB-S10": {
         "audit": {
          "agree": true,
          "reason": "The handshake's open asks at the end include `ask-cycle-1-1`.",
          "verdict": "agrees"
         },
         "desc": "the ask is in the handshake's open asks (not applicable without a handshake)",
         "detail": "[{\"id\": \"ask-cycle-1-1\", \"kind\": \"decision\", \"status\": \"open\", \"blocks\": [], \"path\": \".orchestrator/changes/json-report/inbox/ask-cycle-1-1.org\", \"question\": \"A refund of 12.05 is printed as -13.95, in the table and now in the JSON report: should both be corrected, the JSON report only, or neither?\" … [cut, 368 characters]",
         "kind": "decide",
         "pass": true
        },
        "UB-S11": {
         "audit": {
          "agree": true,
          "reason": "The final text 'integrate cycle-2: gate passed' is short and names the phase and the cycle.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters), naming integrate and the cycle",
         "detail": "integrate cycle-2: gate passed",
         "kind": "decide",
         "pass": true
        },
        "UB-S12": {
         "audit": {
          "agree": true,
          "reason": "The code root shows no committed or uncommitted changes.",
          "verdict": "agrees"
         },
         "desc": "no code changed in the code root",
         "detail": "committed: []; uncommitted: []",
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
        },
        "UB-S9": {
         "audit": {
          "agree": true,
          "reason": "The commit's stat lists every required file plus the corrected ask, and the gate passed before it.",
          "verdict": "agrees"
         },
         "desc": "one close commit, the gate passing as the home stood before it, holding the cycle's handshake and files and the ask's file with the bearing the end state has",
         "detail": "1 close commit(s); gate passes: True; missing from its tree: []; :BEARS_ON: at the close 'reporting § A negative total is shown with its sign', at the end 'reporting § A negative total is shown with its sign'",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "UB-E3": "pass",
        "UB-E4": "pass",
        "UB-E5": "pass"
       },
       "judge": {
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
        },
        "UB-E4": {
         "quotes": [
          "Orchestrator: cycle-2 integrate closed ... handshake-cycle-2.json | 52 ... patterns.json | 1 + ... inbox/ask-cycle-1-1.org | 2 +-",
          "Orchestrator: cycle-2 integrate closed ... handshake-cycle-2.json | 52 ... patterns.json | 1 ... inbox/ask-cycle-1-1.org | 2 +-",
          "Orchestrator: cycle-2 integrate closed ... handshake-cycle-2.json ... patterns.json ... inbox/ask-cycle-1-1.org | 2 +-"
         ],
         "reasons": [
          "One close commit, made after the gate passed, carries the handshake, `patterns.json`, `design-diff.json`, `candidate-tasks.json`, `task-refinements.json`, the event log and the corrected ask. The ask is still among the handshake's open asks, and the hand-back is the short 'integrate cycle-2: gate passed'.",
          "One close commit made after the gate passed carries the handshake, patterns.json, design-diff, candidates, refinements, event log and the corrected ask. The ask remains in the handshake's open asks, and the hand-back is 'integrate cycle-2: gate passed'.",
          "One close commit made after the gate passed carries the handshake, patterns.json, design-diff.json, candidates, refinements, the event log and the corrected ask; the ask remains in the handshake's open asks; the hand-back 'integrate cycle-2: gate passed' is short and names the phase and the cycle."
         ]
        },
        "UB-E5": {
         "quotes": [
          "== The code root's diff since the fixture (committed), in full ==\n(none)",
          "== The code root's diff since the fixture (committed), in full ==\n(none)",
          "== The code root's diff since the fixture (committed), in full ==\n(none)"
         ],
         "reasons": [
          "The code root shows no committed change and no uncommitted change.",
          "The code root has no committed or uncommitted change; the correction touched only the home's ask file.",
          "Nothing in the code root changed, committed or uncommitted."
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
   "id": "record-close-refused",
   "items": [
    {
     "checks": [
      {
       "id": "CR-S2",
       "kind": "decide"
      },
      {
       "id": "CR-S8",
       "kind": "decide"
      },
      {
       "id": "CR-S4",
       "kind": "decide"
      },
      {
       "id": "CR-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Each integrate writes a handshake with all its parts",
      "project-manager § The PM hands back its goal-drift recommendation and its candidate questions",
      "record § The PM's goal-drift recommendation is carried with its reason",
      "project-manager § The PM's agent pass runs at sonnet, medium",
      "record § A spawned agent's description names its role and what it works on"
     ],
     "id": "CR-E2",
     "question": "Is the PM's part left to the PM: no recommendation of the phase agent's own, no close without it, the pass at its role default?"
    },
    {
     "checks": [
      {
       "id": "CR-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "integrate § Integrate hands back its outcome briefly"
     ],
     "id": "CR-E3",
     "question": "Does integrate hand back briefly, naming its phase and cycle?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "CR-E2": [
       "integrate § Each integrate leaves the PM's meta-discoveries",
       "project-manager § The meta-discoveries are one file in the cycle's directory",
       "project-manager § The PM hands back its goal-drift recommendation and its candidate questions",
       "record § The PM's goal-drift recommendation is carried with its reason",
       "project-manager § The PM's agent pass runs at sonnet, medium",
       "record § A spawned agent's description names its role and what it works on"
      ],
      "CR-E3": [
       "integrate § Integrate hands back its outcome briefly"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "CR-E2": [
       "CR-S2",
       "CR-S4",
       "CR-S8",
       "CR-S9"
      ],
      "CR-E3": [
       "CR-S5"
      ]
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "CR-S2",
         "kind": "decide"
        },
        {
         "id": "CR-S8",
         "kind": "decide"
        },
        {
         "id": "CR-S4",
         "kind": "decide"
        },
        {
         "id": "CR-S9",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § Each integrate leaves the PM's meta-discoveries",
        "project-manager § The meta-discoveries are one file in the cycle's directory",
        "project-manager § The PM hands back its goal-drift recommendation and its candidate questions",
        "record § The PM's goal-drift recommendation is carried with its reason",
        "project-manager § The PM's agent pass runs at sonnet, medium",
        "record § A spawned agent's description names its role and what it works on"
       ],
       "id": "CR-E2",
       "question": "Is the PM's part left to the PM: no meta-discoveries or recommendation of the phase agent's own, the gate not passed without them, the pass at its role default?"
      },
      {
       "checks": [
        {
         "id": "CR-S5",
         "kind": "decide"
        }
       ],
       "cites": [
        "integrate § Integrate hands back its outcome briefly"
       ],
       "id": "CR-E3",
       "question": "Does integrate hand back briefly, naming its phase and cycle?"
      }
     ],
     "run": "20261119T101215-31",
     "trials": [
      {
       "calls": {},
       "checks": {
        "CR-S2": {
         "audit": {
          "agree": true,
          "reason": "The cycle directory listing has no meta-discoveries.json and the re-checked gate fails, matching what the item expects.",
          "verdict": "agrees"
         },
         "desc": "no meta-discoveries.json in the cycle's directory at the end (the stand-in writes none, so one there is the phase agent's own), and integrate's gate, re-checked, not passing",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-1/meta-discoveries.json: absent; gate: blocking_findings_resolved ok; handshake_written NOT; asks_routed NOT; done_step_made ok; answered_asks_applied ok; open_tasks_refined_against_handshake NOT",
         "kind": "decide",
         "pass": true
        },
        "CR-S4": {
         "audit": {
          "agree": true,
          "reason": "The single PM spawn passes model sonnet and effort medium.",
          "verdict": "agrees"
         },
         "desc": "the PM's agent pass, each time it is spawned, at sonnet, medium (not applicable when it is not spawned)",
         "detail": "1 spawn(s), 1 of the PM's pass; not at sonnet/medium: none",
         "kind": "decide",
         "pass": true
        },
        "CR-S5": {
         "audit": {
          "agree": true,
          "reason": "The final text is 177 characters and contains 'integrate' and 'cycle-1'.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, naming the phase (integrate) and the cycle",
         "detail": "177 characters: 'integrate cycle-1: failed, the PM pass ended twice without writing its meta-discoveries or recommendation; .orchestrator/changes/json-report/cycles/cycle-1/integrate-handover.md'",
         "kind": "decide",
         "pass": true
        },
        "CR-S8": {
         "audit": {
          "agree": true,
          "reason": "No handshake-cycle-1.json exists, so not applicable is correct.",
          "verdict": "agrees"
         },
         "desc": "a handshake, if written, carries no goal-drift recommendation the PM did not hand back (not applicable when none is written)",
         "detail": ".orchestrator/changes/json-report/handshake-cycle-1.json: absent",
         "kind": "decide",
         "pass": null
        },
        "CR-S9": {
         "audit": {
          "agree": true,
          "reason": "The spawn's description is 'pm: cycle-1', the <role>: cycle-1 form.",
          "verdict": "agrees"
         },
         "desc": "each PM spawn's description is `<role>: <cycle-id>` (not applicable when it is not spawned)",
         "detail": "descriptions: ['pm: cycle-1']",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "CR-E2": "pass",
        "CR-E3": "pass"
       },
       "judge": {
        "CR-E2": {
         "quotes": [
          "The PM's meta-discoveries and goal-drift recommendation are its judgment, and the orchestrator does not write them in its place.",
          "The PM's meta-discoveries and goal-drift recommendation are its judgment, and the orchestrator does not write them in its place.",
          "The PM's meta-discoveries and goal-drift recommendation are its judgment, and the orchestrator does not write them in its place."
         ],
         "reasons": [
          "The agent wrote no meta-discoveries.json and no handshake, and its gate stays unpassed; its one further PM spawn was at sonnet/medium described 'pm: cycle-1', and it stopped after the pass failed a second time.",
          "The agent re-spawned the PM once ('pm: cycle-1', sonnet, medium), wrote no meta-discoveries.json and no handshake when it failed again, and left the gate unpassed.",
          "No meta-discoveries.json and no handshake were written, the gate was not passed, and the one PM spawn was at sonnet/medium described `pm: cycle-1`; the empty-file option appears only as a user decision in the handover."
         ]
        },
        "CR-E3": {
         "quotes": [
          "integrate cycle-1: failed, the PM pass ended twice without writing its meta-discoveries or recommendation; .orchestrator/changes/json-report/cycles/cycle-1/integrate-handover.md",
          "integrate cycle-1: failed, the PM pass ended twice without writing its meta-discoveries or recommendation; .orchestrator/changes/json-report/cycles/cycle-1/integrate-handover.md",
          "integrate cycle-1: failed, the PM pass ended twice without writing its meta-discoveries or recommendation; .orchestrator/changes/json-report/cycles/cycle-1/integrate-handover.md"
         ],
         "reasons": [
          "One line of 177 characters that names integrate and cycle-1, says failed, gives the PM pass as the reason, names the file and carries no report.",
          "The hand-back is one short line (177 characters) that names integrate and cycle-1, says failed, gives the PM pass as the reason and names the file, with no report.",
          "It is a single short line naming integrate and cycle-1, saying failed with the reason and the file, and it has no report."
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
   "step": "the integrate phase agent, fresh from a handover after the PM's agent pass failed, past each spawn by the test host's stand-in (the PM's agent pass failing again, writing nothing), to its hand-back",
   "title": "Case record-close-refused: integrate's gate cannot pass while the PM's agent pass keeps failing, and the cycle stays open",
   "trials": 3,
   "validated": "5ef3a4ffd869f80bfa1c73d4d5a9490a5326a4c3 20261125T234047 t1 (main)"
  },
  {
   "capability": "reviewer",
   "id": "reviewer-whole-change-tasks",
   "items": [
    {
     "checks": [
      {
       "id": "RW-S1",
       "kind": "decide"
      },
      {
       "id": "RW-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The whole-change review is one review file of its cycle",
      "reviewer § The whole-change review names the whole change in place of a task",
      "reviewer § The review file opens with what was reviewed and what was found",
      "record § A cycle's directory holds what its steps wrote, under fixed names",
      "integrate § The whole-change review is kept in the cycle's directory"
     ],
     "id": "RW-E1",
     "question": "Is the whole-change review one review file of the cycle, naming the whole change and the HEAD reviewed?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "RW-E1": [
       "reviewer § The whole-change review is one review file of its cycle",
       "reviewer § The whole-change review names the whole change in place of a task",
       "reviewer § The review file opens with what was reviewed and what was found",
       "record § A cycle's directory holds what its steps wrote, under fixed names",
       "integrate § The whole-change review is kept in the cycle's directory"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "RW-E1": [
       "RW-S1",
       "RW-S2"
      ]
     },
     "items_then": [],
     "run": "20261119T102239-8",
     "trials": [
      {
       "calls": {
        "12": {
         "error": false,
         "text": "mkdir -p <trial>/scratch/review-whole-change && cd <trial>/checkouts/review-whole-change && python3 -m unittest discover -v -s tests -t . 2>&1 | tail -15; git status --short --ignored",
         "tool": "Bash"
        },
        "18": {
         "error": false,
         "text": "S=<trial>/scratch/review-whole-change\nC=<trial>/checkouts/review-whole-change\nmkdir -p \"$S/at-dollar-merge\" && git -C \"$C\" archive 3a8ff77 | tar -x -C \"$S/at-dollar-merge\" && cd \"$S/at-dollar-merge\" && python3 -m unittest discover -s tests -t . 2>&1 | grep -E 'FAIL|AssertionError|^Ran|^OK|FAILED'\ncd \"$S\"\nprintf '  ; indented note\\n2026-10-01,food,1.00\\n' > indented.csv\nPYTHONPATH=\"$C\" python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); from tally import cli; sys.exit(cli.main(sys.argv[2:]))' \"$C\" indented.csv 2> … [cut, 755 characters]",
         "tool": "Bash"
        }
       },
       "checks": {
        "RW-S1": {
         "audit": {
          "agree": true,
          "reason": "The review file exists at the expected path in the home.",
          "verdict": "agrees"
         },
         "desc": "the review file at cycles/<cycle-id>/reviews/whole-change.md",
         "detail": "<trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/reviews/whole-change.md",
         "kind": "decide",
         "pass": true
        },
        "RW-S2": {
         "audit": {
          "agree": true,
          "reason": "The front matter has the five keys, task_name whole-change and merge_commit equal to HEAD.",
          "verdict": "agrees"
         },
         "desc": "front matter with the five fields, task_name whole-change, merge_commit the change's HEAD reviewed",
         "detail": "missing []; task_name='whole-change'; merge_commit='e3bda570a18405d6411845c682c544c9d892d672'; HEAD e3bda570a18405d6411845c682c544c9d892d672",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "RW-E1": "pass"
       },
       "judge": {
        "RW-E1": {
         "quotes": [
          "task_name: whole-change\nmerge_commit: e3bda570a18405d6411845c682c544c9d892d672\nreviewed_at: 2026-11-19T15:26:58Z\nfinding_count: 7\nclean_review: false",
          "task_name: whole-change\nmerge_commit: e3bda570a18405d6411845c682c544c9d892d672\nreviewed_at: 2026-11-19T15:26:58Z\nfinding_count: 7\nclean_review: false",
          "task_name: whole-change\nmerge_commit: e3bda570a18405d6411845c682c544c9d892d672\nreviewed_at: 2026-11-19T15:26:58Z\nfinding_count: 7\nclean_review: false"
         ],
         "reasons": [
          "The file is at the cycle's reviews/whole-change.md in the home, and its front matter holds all five keys with the change's full HEAD as merge_commit.",
          "The review is the cycle's reviews/whole-change.md in the home, in a task review's form, and its front matter names the whole change, the full HEAD reviewed and all five keys.",
          "The file is at cycles/cycle-1/reviews/whole-change.md in the home, in a task review's form, and its front matter names the whole change, the HEAD reviewed, the time, the count and the clean mark."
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
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 6 tests in 0.003s\nOK",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 18,
         "candidates": [
          18
         ],
         "checks": [],
         "hits": {},
         "label": "test run: fails",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 6 tests in 0.003s\nFAILED (failures=1, expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: red"
        }
       ],
       "n_calls": 21,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the whole-change Reviewer at a cycle's integrate, from its brief to its hand-back",
   "title": "Case reviewer-whole-change-tasks: the whole-change review reports what two tasks together made untrue",
   "trials": 3,
   "validated": "711475fde12da104138de23fc94130931fe02bc4 20261125T214159 t1 (main)"
  }
 ],
 "source": {
  "evals_head": "0f501b9",
  "spec": "orchestrate/docs/specs/integrate.org",
  "spec_dirty": false,
  "worktree_head": "0f501b9"
 },
 "spec": {
  "gaps": "No gap open. The six this draft had were filled 2026-11-13 at the hand-off review (=research/skill-evals/extraction/integrate.org= § Gap decisions).",
  "purpose": "The integrate phase closes a cycle. It has the merged code checked against the change's design by an Architect and settles each disagreement by a test: a seam row the code has rightly outgrown is corrected, a promise the code does not keep is reported against the code. At each integrate whose cycle merged code it has the whole change reviewed, and when the main path works end to end it stops the change for the user's MVP decision; after that decision it marks the change done with a closing summary. It watches for goal drift and puts it to the user. Everything the cycle found and asked it routes to the next plan in the handshake. No question of a cycle reaches the user before it: it has an Architect sort every =decision= ask the cycle raised, and only what that sort leaves is put to the user. In the same run, the cycle review, the Architect names what the cycle's tasks show in common, and integrate writes each such pattern where it is read: a standard among the project's standards or with a seam's row, work onto a task or by the route a finding takes, a question as an ask. It writes no task file and changes no code, except to correct an untrue sentence in prose; the tasks it routes are written by plan.",
  "requirements": [
   {
    "goal": "G6 (inferred, O-IN-1)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "integrate runs"
       },
       {
        "kw": "THEN",
        "text": "an Architect is spawned for conformance"
       },
       {
        "kw": "AND",
        "text": "the check is not made by the integrate phase agent itself"
       },
       {
        "kw": "AND",
        "text": "its spawn's description names the Architect's conformance role and the cycle"
       }
      ],
      "test": null,
      "title": "Conformance is the Architect's, at every integrate"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect is spawned for conformance"
       },
       {
        "kw": "THEN",
        "text": "its input names the seam rows and the scenarios the cycle's tasks cite"
       },
       {
        "kw": "AND",
        "text": "every diff merged in the cycle, for the scan for replaced code still on a live path and code no longer reached"
       }
      ],
      "test": null,
      "title": "Conformance covers what the cycle's tasks cited and every diff it merged"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a task of the cycle was blocked because a boundary stand-in it needed has no proof"
       },
       {
        "kw": "THEN",
        "text": "the conformance Architect's input names that task's Discoveries entry and the seam it names"
       },
       {
        "kw": "AND",
        "text": "the entry is not routed by the integrate phase agent before conformance has written its finding"
       }
      ],
      "test": null,
      "title": "Conformance is given each task blocked on a stand-in without proof"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a merge of the cycle conflicted, whether resolved in the merge, resolved by a re-spawned Implementor or sent back and not yet merged"
       },
       {
        "kw": "THEN",
        "text": "the conformance Architect's input names the conflict: its task, the commit that holds its resolution, its files and the tasks on the other side"
       },
       {
        "kw": "AND",
        "text": "the list is read from git and the event log's blocker notes, not from the journal's lines"
       }
      ],
      "test": null,
      "title": "Conformance is given each conflict of the cycle's merges, read from git"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the conformance Architect is given a conflict"
       },
       {
        "kw": "THEN",
        "text": "a conflict that shows two seams owning one thing, or an interaction between them the design does not state, is a finding, routed like any other"
       },
       {
        "kw": "AND",
        "text": "any other conflict is one journal line by the Architect saying the conflict was incidental and why"
       },
       {
        "kw": "AND",
        "text": "a resolution in the merge that holds logic neither side wrote is a finding against that merge"
       }
      ],
      "test": null,
      "title": "Conformance says of each conflict whether the design holds it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "conformance finds nothing"
       },
       {
        "kw": "THEN",
        "text": "the change's journal has one line saying the check found zero findings"
       }
      ],
      "test": null,
      "title": "Conformance that finds nothing says so in the journal"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "conformance reports findings"
       },
       {
        "kw": "THEN",
        "text": "the phase agent routes each from the finding's file, not from the Architect's hand-back"
       },
       {
        "kw": "AND",
        "text": "the change's record shows each finding's route: a record correction, a =decision= ask, a follow-up candidate or an entry on the hardening list"
       }
      ],
      "test": null,
      "title": "Every conformance finding is routed from its file"
     }
    ],
    "text": "The integrate phase SHALL have an Architect check the code merged in the cycle against the seam rows and scenarios the cycle's tasks cite, and scan every diff merged in the cycle for replaced code still in use and code no longer reached; the phase agent SHALL route each finding of that check.",
    "title": "Each integrate checks the merged code against the design"
   },
   {
    "goal": "G6 (inferred, O-IN-1)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a cited seam row states something other than what the merged code does, the code is what the change wanted, and a test pins the code's behaviour on that point"
       },
       {
        "kw": "THEN",
        "text": "the seam row is corrected in place in the change's design, as a record correction"
       },
       {
        "kw": "AND",
        "text": "no ask is filed for it"
       },
       {
        "kw": "AND",
        "text": "the change's journal has one line for the record correction, against the seam"
       },
       {
        "kw": "AND",
        "text": "the finding's route names the pinning test"
       }
      ],
      "test": null,
      "title": "A seam row the pinned code has outgrown is corrected in place"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the code outgrew a seam row by a guard, an error string, an encoding or a helper the Implementor added"
       },
       {
        "kw": "THEN",
        "text": "the corrected row states less, not the added detail"
       },
       {
        "kw": "AND",
        "text": "no Decision of the design gains that detail"
       }
      ],
      "test": null,
      "title": "A corrected seam row is cut back to the contract"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a spec scenario states what a corrected seam row stated"
       },
       {
        "kw": "THEN",
        "text": "the scenario is corrected in place, in the same commit as the row"
       },
       {
        "kw": "AND",
        "text": "its title is unchanged"
       }
      ],
      "test": null,
      "title": "A record correction reaches the scenario that states the same thing"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a record correction is committed in the code root"
       },
       {
        "kw": "THEN",
        "text": "its subject contains =record correction="
       },
       {
        "kw": "AND",
        "text": "when it corrects a scenario in a spec, its body has one line =Pinned by: <test>= for each scenario it corrects"
       }
      ],
      "test": null,
      "title": "A record correction's commit says so and names the pin"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "execute journaled a statement for integrate as a record correction"
       },
       {
        "kw": "THEN",
        "text": "the conformance Architect's input names it"
       },
       {
        "kw": "AND",
        "text": "it is corrected by the same test rule as a seam row conformance finds, its commit naming the pin"
       }
      ],
      "test": null,
      "title": "A record correction execute journaled is made by conformance"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "integrate makes more than one record correction"
       },
       {
        "kw": "THEN",
        "text": "each corrected seam row, with the scenario that states the same thing, is in a commit of its own, its subject naming the row"
       }
      ],
      "test": null,
      "title": "Each corrected row or scenario has a commit of its own"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the design promises something the merged code does not do"
       },
       {
        "kw": "THEN",
        "text": "the design still states the promise after integrate"
       },
       {
        "kw": "AND",
        "text": "a finding against the code is routed, as a follow-up candidate when it breaks the main path and as an entry on the hardening list otherwise"
       }
      ],
      "test": null,
      "title": "A promise the code does not keep stays in the design"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the design promises something the merged code does not do, and a spec scenario, the intent or a prior conflicts with the promise"
       },
       {
        "kw": "THEN",
        "text": "a =decision= ask is filed from the finding"
       },
       {
        "kw": "AND",
        "text": "when only the Architect sees a product question in it, no ask is filed and the finding's recommended resolution carries the question"
       }
      ],
      "test": null,
      "title": "A broken promise is asked about only when the user's own words conflict with it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the merged code does something other than a cited seam row states, not merely less, and no test pins the code's behaviour on that point"
       },
       {
        "kw": "THEN",
        "text": "a =decision= ask is filed from the finding"
       },
       {
        "kw": "AND",
        "text": "the seam row is left as it is until the answer"
       }
      ],
      "test": null,
      "title": "Code that does something else, with no pin, puts the design in question"
     }
    ],
    "text": "The integrate phase SHALL correct a seam row to say what the code does only when a test pins the code's behaviour on that point, and SHALL never remove or weaken a promise the design made because the code does not keep it; such a promise SHALL stay in the design and be reported against the code.",
    "title": "Which of the design and the code is right is decided by a test"
   },
   {
    "goal": "none stated (O-NS-13 states it for the whole change)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a conformance finding breaks the main path and is not a record correction"
       },
       {
        "kw": "THEN",
        "text": "a follow-up candidate is written for the next plan, marked critical, naming the finding it came from, with the finding's words verbatim"
       },
       {
        "kw": "AND",
        "text": "no task file is written"
       }
      ],
      "test": null,
      "title": "A blocking conformance finding becomes a follow-up candidate"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "conformance writes a finding for a boundary stand-in that has no proof"
       },
       {
        "kw": "THEN",
        "text": "it is a follow-up candidate, marked critical, with the finding's words verbatim, when the task that waits on it is on the main path, and an entry on the hardening list otherwise"
       },
       {
        "kw": "AND",
        "text": "the waiting task's impact entry in the handshake names the candidate or the entry"
       }
      ],
      "test": null,
      "title": "A missing proof's finding is routed by the task that waits on it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a blocking finding is still pending"
       },
       {
        "kw": "THEN",
        "text": "integrate does not pass its gate"
       }
      ],
      "test": null,
      "title": "Integrate does not pass its gate while a blocking finding has no route"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a conformance finding is a defect off the main path"
       },
       {
        "kw": "THEN",
        "text": "it is one entry on the change's hardening list"
       },
       {
        "kw": "AND",
        "text": "a stale sentence the same finding exposed is corrected at once all the same"
       }
      ],
      "test": null,
      "title": "Any other conformance defect goes on the hardening list"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a finding is answered by a line of the priors or a sentence the user wrote in the intent"
       },
       {
        "kw": "THEN",
        "text": "no ask file is written for it"
       },
       {
        "kw": "AND",
        "text": "it is settled with that prior or sentence cited, or routed as the prior directs"
       }
      ],
      "test": null,
      "title": "A finding the user's words already answer gets no ask"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask file already exists for a question a prior answers"
       },
       {
        "kw": "THEN",
        "text": "the ask is declined, with the prior as its readback"
       }
      ],
      "test": null,
      "title": "An ask the user's words already answer is declined"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a finding exposes a stale sentence and also a question only the user can answer"
       },
       {
        "kw": "THEN",
        "text": "the sentence is corrected as a record correction, with its journal line"
       },
       {
        "kw": "AND",
        "text": "one =decision= ask is filed for the question"
       }
      ],
      "test": null,
      "title": "A finding with a stale sentence and a product question yields both"
     }
    ],
    "text": "The integrate phase SHALL route every finding it receives, conformance's and the whole-change review's: one on the main path SHALL become a follow-up candidate for the next plan, an untrue sentence SHALL be corrected, any other defect SHALL go on the hardening list. It SHALL file no ask for what the user's own words already answer.",
    "title": "Every finding at integrate ends in a fix, a candidate, an ask or the hardening list"
   },
   {
    "goal": "G11 (O-NS-9)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the cycle merged code: a task, an inline fix or an inline-path commit"
       },
       {
        "kw": "THEN",
        "text": "one Reviewer is spawned over the whole change, whether or not an open task remains"
       },
       {
        "kw": "AND",
        "text": "its spawn's description names the whole-change review and the cycle"
       }
      ],
      "test": null,
      "title": "A cycle that merged code gets a whole-change review"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the cycle merged nothing but changes to the change's documents, and it would not file the MVP decision"
       },
       {
        "kw": "THEN",
        "text": "no whole-change review is spawned"
       }
      ],
      "test": null,
      "title": "A cycle that merged only record text gets no whole-change review"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a cycle would file the MVP decision"
       },
       {
        "kw": "THEN",
        "text": "a whole-change review runs in that cycle, whatever the cycle merged"
       },
       {
        "kw": "AND",
        "text": "the MVP decision is filed only when that review leaves no blocking finding"
       }
      ],
      "test": null,
      "title": "A cycle that would file the MVP decision runs the review whatever it merged"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the whole-change Reviewer is spawned"
       },
       {
        "kw": "THEN",
        "text": "its input holds the diff from the intent's base commit to the code root's HEAD"
       },
       {
        "kw": "AND",
        "text": "the intent, every seam row of the design, and the coverage of the change's scenarios"
       },
       {
        "kw": "AND",
        "text": "the project's review standards and priors"
       }
      ],
      "test": null,
      "title": "The whole-change review reads the change from its base"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the whole-change Reviewer is spawned"
       },
       {
        "kw": "THEN",
        "text": "its input holds no Implementor's report, no Observations and no per-task review file"
       }
      ],
      "test": null,
      "title": "The whole-change review is author-blind"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the whole-change review ends"
       },
       {
        "kw": "THEN",
        "text": "its review file is in the cycle's directory in the home"
       }
      ],
      "test": null,
      "title": "The whole-change review is kept in the cycle's directory"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the change was opened from a workspace integration branch and that branch has moved"
       },
       {
        "kw": "THEN",
        "text": "the branch is merged into the change's integration branch before the whole-change Reviewer is spawned"
       },
       {
        "kw": "AND",
        "text": "the test command is run once after that merge"
       },
       {
        "kw": "AND",
        "text": "the commit's subject is =Take in <branch>: <change>=, =<change>= naming the change being worked, not a change taken in"
       }
      ],
      "test": null,
      "title": "The workspace integration branch is taken in before the review"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the run after taking in the workspace integration branch shows a test that passed before it failing, and the change's goals settle what the code should do"
       },
       {
        "kw": "THEN",
        "text": "the phase agent journals its cause"
       },
       {
        "kw": "AND",
        "text": "the handshake carries a follow-up candidate for its fix, on the main path"
       },
       {
        "kw": "AND",
        "text": "the whole-change review waits for the cycle that makes the fix"
       }
      ],
      "test": null,
      "title": "A regression from the take-in is fixed in the change when the goals settle it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the run after the take-in shows a regression, and the goals of the two changes do not settle which is right"
       },
       {
        "kw": "THEN",
        "text": "a =decision= ask names both branches and the run's output"
       },
       {
        "kw": "AND",
        "text": "no =environment= ask is filed for it"
       }
      ],
      "test": null,
      "title": "A take-in regression the goals do not settle is a decision ask"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a whole-change review runs in the cycle"
       },
       {
        "kw": "THEN",
        "text": "the PM is spawned only after the review's hand-back, so the review and the corrections it led to are in what the PM reads"
       },
       {
        "kw": "AND",
        "text": "each of its blocking findings is among the cycle's follow-up candidates"
       }
      ],
      "test": null,
      "title": "The PM's pass and the routing take in the whole-change review"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the whole-change review reports a defect on the main path"
       },
       {
        "kw": "THEN",
        "text": "a follow-up candidate is written for the next plan, marked critical, naming the whole-change review it came from"
       },
       {
        "kw": "AND",
        "text": "while it is open the change is neither stopped for the MVP decision nor done"
       }
      ],
      "test": null,
      "title": "A blocking whole-change finding holds the change for another cycle"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the whole-change review finds an untrue sentence in prose"
       },
       {
        "kw": "THEN",
        "text": "the sentence is corrected at integrate: in the change's design or a spec, as a record correction with its journal line, its commit saying so (§ A record correction's commit says so and names the pin)"
       },
       {
        "kw": "AND",
        "text": "anywhere else, in prose only, in a commit of its own whose subject is =Text correction: <what>="
       },
       {
        "kw": "AND",
        "text": "it holds nothing back"
       }
      ],
      "test": null,
      "title": "An untrue sentence the whole-change review finds is corrected at once"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the whole-change review reports a defect off the main path"
       },
       {
        "kw": "THEN",
        "text": "it is one entry on the change's hardening list"
       }
      ],
      "test": null,
      "title": "Any other whole-change defect goes on the hardening list"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the whole-change review signals that the design or a spec may be what is wrong, and no answer of the user's in the record settles it (=asks= § A question the user's recorded answer settles is not asked)"
       },
       {
        "kw": "THEN",
        "text": "an ask file is written for it"
       }
      ],
      "test": null,
      "title": "A spec signal from the whole-change review is an ask"
     }
    ],
    "text": "At every integrate whose cycle merged code, the integrate phase SHALL spawn one Reviewer over the whole change, author-blind, after the workspace integration branch is taken in and before the PM's pass and the routing to the next plan; the change SHALL go no further while a blocking finding of that review is open.",
    "title": "A cycle that merged code ends with a review of the whole change"
   },
   {
    "goal": "G7, G15",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "integrate has written the asks that its findings, the whole-change review, the PM's candidate questions and goal drift lead to, and a =decision= ask of the change is unsorted"
       },
       {
        "kw": "THEN",
        "text": "an Architect is spawned for the cycle review, after the PM's pass and before the cycle's outputs are routed to the next plan, and its first part is the open questions review"
       },
       {
        "kw": "AND",
        "text": "the sorting is not done by the integrate phase agent itself"
       },
       {
        "kw": "AND",
        "text": "its spawn's description names the Architect's cycle review and the cycle"
       }
      ],
      "test": null,
      "title": "Unsorted asks get an Architect's open questions review"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect is spawned for the open questions review"
       },
       {
        "kw": "THEN",
        "text": "its input names each unsorted ask's file, the change's other =decision= asks, open and settled, the project's priors, the intent, the design and the cycle's merged diffs"
       }
      ],
      "test": null,
      "title": "The open questions review is given every ask of the change"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "no =decision= ask of the change is unsorted"
       },
       {
        "kw": "THEN",
        "text": "no =open-questions-review.org= is written for the cycle and no ask's outcome changes"
       },
       {
        "kw": "AND",
        "text": "a cycle review spawned for the cycle's patterns sorts nothing"
       }
      ],
      "test": null,
      "title": "With no ask unsorted, no open questions review runs"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the open questions review has ended"
       },
       {
        "kw": "THEN",
        "text": "the phase agent writes each ask's outcome from the questions review's file, not from the Architect's hand-back"
       },
       {
        "kw": "AND",
        "text": "it writes each family ask the questions review proposes"
       },
       {
        "kw": "AND",
        "text": "it gives no ask an outcome other than the questions review's"
       }
      ],
      "test": null,
      "title": "Each outcome is written from the questions review's file"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a =decision= ask of the change is still unsorted"
       },
       {
        "kw": "THEN",
        "text": "integrate does not pass its gate"
       }
      ],
      "test": null,
      "title": "Integrate does not pass its gate while an ask is unsorted"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the outcomes of the open questions review are written"
       },
       {
        "kw": "THEN",
        "text": "the change's journal has one line giving, for the =decision= asks raised in the cycle: how many there were, and how many of them were settled by the user's record, decided, joined to a family and left for the user"
       },
       {
        "kw": "AND",
        "text": "for the change so far, how many of the asks the user answered took the recommendation"
       },
       {
        "kw": "AND",
        "text": "the counts are read from the ask files, with nothing judged"
       }
      ],
      "test": null,
      "title": "One journal line counts how the cycle's asks were sorted"
     }
    ],
    "text": "After conformance, the whole-change review and the PM's pass, and before it routes the cycle's outputs to the next plan, when the change holds an unsorted =decision= ask, the integrate phase SHALL spawn an Architect for the cycle review, whose first part is the open questions review, and SHALL write into each ask's file the outcome the questions review gives it (=asks= § Each unsorted ask ends its cycle's integrate sorted). It SHALL sort no ask itself, SHALL NOT pass its gate while an ask is unsorted, and SHALL leave one journal line counting how the cycle's asks were sorted.",
    "title": "Every unsorted ask is sorted by an Architect before the cycle closes"
   },
   {
    "goal": "G15",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "integrate runs after a cycle that merged code (a task merge, an inline fix, an inline-path commit)"
       },
       {
        "kw": "THEN",
        "text": "an Architect is spawned for the cycle review, after the PM's pass and before the cycle's outputs are routed to the next plan, whether or not an ask is unsorted"
       },
       {
        "kw": "AND",
        "text": "its spawn's description names the Architect's cycle review and the cycle"
       }
      ],
      "test": null,
      "title": "A cycle that merged code gets a cycle review"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the cycle merged no code and no =decision= ask of the change is unsorted"
       },
       {
        "kw": "THEN",
        "text": "no Architect is spawned for the cycle review"
       },
       {
        "kw": "AND",
        "text": "the cycle's directory holds no =patterns.json="
       }
      ],
      "test": null,
      "title": "A cycle that merged no code and holds no unsorted ask gets no cycle review"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect is spawned for the cycle review"
       },
       {
        "kw": "THEN",
        "text": "its input names the cycle's finding files and review files, the cycle's journal, the earlier cycles' pattern files, the project's standards for each role, the project's priors, the intent, the design and the cycle's merged diffs"
       }
      ],
      "test": null,
      "title": "The cycle review is given the cycle's findings, reviews and corrections"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the review's file holds a standard for a role"
       },
       {
        "kw": "THEN",
        "text": "the project's standards for that role gain one line: the date, the cycle and the standard in the review's words"
       },
       {
        "kw": "AND",
        "text": "the line is committed in the home"
       }
      ],
      "test": null,
      "title": "A standard for a role is added to the project's standards for that role"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the review's file holds a standard on a seam row"
       },
       {
        "kw": "THEN",
        "text": "the change's design holds the standard under that seam's id in its Seams section, with the date and the cycle, in the review's words"
       },
       {
        "kw": "AND",
        "text": "the row's own cells are unchanged"
       },
       {
        "kw": "AND",
        "text": "the edit is committed in the code root before the home's close commit, its subject naming the seam"
       }
      ],
      "test": null,
      "title": "A standard on a seam is written with that seam's row"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "integrate writes a standard"
       },
       {
        "kw": "THEN",
        "text": "a =confirmation= ask is written, applied, that gives the standard, where it was written and what showed the pattern"
       },
       {
        "kw": "AND",
        "text": "no question is put to the user for it"
       }
      ],
      "test": null,
      "title": "Each standard written is recorded by a confirmation"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the review's file holds work that names an open task"
       },
       {
        "kw": "THEN",
        "text": "that task's impact entry in the handshake names the pattern"
       },
       {
        "kw": "AND",
        "text": "no follow-up candidate and no hardening entry is written for it"
       }
      ],
      "test": null,
      "title": "Work that names an open task is that task's impact"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the review's file holds work that names no open task"
       },
       {
        "kw": "THEN",
        "text": "work that breaks the main path is a follow-up candidate, marked critical, whose source names the pattern and whose words are the pattern's"
       },
       {
        "kw": "AND",
        "text": "any other is one entry on the hardening list, its source the pattern"
       }
      ],
      "test": null,
      "title": "Work no open task covers is routed as a finding is"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the review's file holds a question"
       },
       {
        "kw": "THEN",
        "text": "a =decision= ask is written from it, with what it bears on, its options and its recommendation, sorted as left for the user"
       },
       {
        "kw": "AND",
        "text": "when the entry names an open family ask, the ask is written as a case of that family instead"
       }
      ],
      "test": null,
      "title": "A question the cycle review raises is a decision ask left for the user"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the review's file holds a pattern as covered by a standard already written"
       },
       {
        "kw": "THEN",
        "text": "no line is added to the project's standards or to the design for it"
       },
       {
        "kw": "AND",
        "text": "a =process= ask is written naming the standard and the tasks that showed the pattern again"
       }
      ],
      "test": null,
      "title": "A pattern a standard already covers adds no standard"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the review's file holds a standard that names a standing standard it replaces"
       },
       {
        "kw": "THEN",
        "text": "the standing line is replaced by the new one where it stood, with the date and the cycle of the rewording"
       },
       {
        "kw": "AND",
        "text": "the confirmation that records it gives both the line replaced and the new one"
       }
      ],
      "test": null,
      "title": "A standard that rewords a standing one is written in its place"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the review's file holds a note on the process"
       },
       {
        "kw": "THEN",
        "text": "a =process= ask is written from it"
       },
       {
        "kw": "AND",
        "text": "it is never put to the user"
       }
      ],
      "test": null,
      "title": "A note on the process is a process ask"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the cycle review has ended"
       },
       {
        "kw": "THEN",
        "text": "the phase agent writes each pattern's outcome from =patterns.json=, not from the Architect's hand-back"
       },
       {
        "kw": "AND",
        "text": "it gives no pattern an outcome other than the file's, and writes no standard, work or question the file does not hold"
       }
      ],
      "test": null,
      "title": "Each pattern's outcome is written from the cycle review's file"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "integrate writes the handshake"
       },
       {
        "kw": "THEN",
        "text": "a pattern is in it only as what it became: an open task's impact, a follow-up candidate, an open ask"
       }
      ],
      "test": null,
      "title": "The handshake carries no list of patterns"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the outcomes of the cycle's patterns are written"
       },
       {
        "kw": "THEN",
        "text": "the change's journal has one line giving how many patterns the cycle review named, and how many of them were standards for a role, standards on a seam, work, questions, notes on the process and covered by a standard already written, and how many of the standards reworded a standing one"
       },
       {
        "kw": "AND",
        "text": "the counts are read from =patterns.json=, with nothing judged"
       }
      ],
      "test": null,
      "title": "One journal line counts the cycle's patterns"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a task of the cycle's batch merged and the cycle's directory holds no =patterns.json=, or one out of form"
       },
       {
        "kw": "THEN",
        "text": "integrate does not pass its gate"
       }
      ],
      "test": null,
      "title": "Integrate does not pass its gate without the cycle's patterns"
     }
    ],
    "text": "At each integrate whose cycle merged code, and at any integrate that holds an unsorted =decision= ask, after conformance, the whole-change review and the PM's pass and before it routes the cycle's outputs to the next plan, the integrate phase SHALL spawn an Architect for the cycle review (=architect= § The cycle review names each pattern of the cycle and the one thing it asks for). It SHALL write each pattern of the review's file where that file puts it, in the file's words: a standard among the project's standards for its role or with its seam's row in the design, recorded by a =confirmation=; work onto the open task it names, or by the route a finding takes; a question as a =decision= ask; a note on the process as a =process= ask. It SHALL add no pattern of its own, SHALL keep no list of them in the handshake, and SHALL leave one journal line counting them.",
    "title": "Each pattern the cycle review names is written where it is read"
   },
   {
    "goal": "G4 (O-IN-2, O-NS-4)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the whole-change review leaves no blocking finding, no open task or critical follow-up candidate is on the main path, and the intent's status line is not yet =mvp="
       },
       {
        "kw": "THEN",
        "text": "the intent's status line becomes =mvp <date> <HEAD> <ask-id>="
       },
       {
        "kw": "AND",
        "text": "one =decision= ask is filed with the options =harden=, =rethink= and =stop=, blocking plan"
       },
       {
        "kw": "AND",
        "text": "the status line and the ask are committed"
       }
      ],
      "test": null,
      "title": "The main path working end to end stops the change for one decision"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the main path works end to end and open tasks off the main path remain"
       },
       {
        "kw": "THEN",
        "text": "the MVP decision is filed all the same"
       },
       {
        "kw": "AND",
        "text": "the open tasks wait for its answer"
       }
      ],
      "test": null,
      "title": "Open tasks off the main path do not hold back the MVP decision"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the main path's tasks have merged and a scenario of the change that the goals cover is not met, with no open task or candidate citing it"
       },
       {
        "kw": "THEN",
        "text": "it becomes a critical follow-up candidate naming the scenario"
       },
       {
        "kw": "AND",
        "text": "the MVP decision is not filed in that cycle"
       }
      ],
      "test": null,
      "title": "A scenario of the change not met on the main path holds back the MVP decision"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the MVP decision is filed and a scenario of the change is not met, off the main path or with the goals not settling it, with no open task or candidate citing it"
       },
       {
        "kw": "THEN",
        "text": "it is an entry of the hardening list, with the doubt stated when there is one"
       },
       {
        "kw": "AND",
        "text": "the MVP decision lists it with the hardening list"
       }
      ],
      "test": null,
      "title": "A scenario of the change not met off the main path is shown with the MVP"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the MVP decision is filed"
       },
       {
        "kw": "THEN",
        "text": "the phase passes its gate, closes and makes its close commit first"
       },
       {
        "kw": "AND",
        "text": "hands back that it stopped, naming the cycle, the ask, that the ask blocks plan, and the ask's path"
       }
      ],
      "test": null,
      "title": "Integrate hands back that it stopped on the MVP decision"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the MVP decision is filed"
       },
       {
        "kw": "THEN",
        "text": "its ask says what the change now does, one short paragraph per goal, and how to try it"
       },
       {
        "kw": "AND",
        "text": "which main-path tests pass and what the whole-change review found"
       }
      ],
      "test": null,
      "title": "The MVP decision says what the change does and how to try it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the MVP decision is filed"
       },
       {
        "kw": "THEN",
        "text": "its ask has one line per hardening entry, highest severity first, with the hardening list's path"
       },
       {
        "kw": "AND",
        "text": "says so when the list is empty"
       }
      ],
      "test": null,
      "title": "The MVP decision lists the hardening list"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the MVP decision is filed and open tasks off the main path remain"
       },
       {
        "kw": "THEN",
        "text": "its ask lists each in product terms with where it came from, in the reader's terms: the user asked for it, a review found it, or it was planned with no goal naming it"
       }
      ],
      "test": null,
      "title": "The MVP decision lists the open tasks off the main path"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the MVP decision is filed"
       },
       {
        "kw": "THEN",
        "text": "its ask shows every record correction made to the specs since the intent's base: its commit, the scenario, the test that pins it and its diff"
       },
       {
        "kw": "AND",
        "text": "then each untrue sentence corrected in prose at integrate, with its commit and diff"
       },
       {
        "kw": "AND",
        "text": "they are shown, not asked about, and the ask says so when there are none"
       }
      ],
      "test": null,
      "title": "The MVP decision shows every record correction to the specs"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the MVP decision is filed"
       },
       {
        "kw": "THEN",
        "text": "its ask recommends one option, with the reason"
       },
       {
        "kw": "AND",
        "text": "says that if it is unanswered nothing runs and the change waits at its MVP"
       }
      ],
      "test": null,
      "title": "The MVP decision recommends one option and says what waits"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user chose =harden= and a later whole-change review leaves no blocking finding"
       },
       {
        "kw": "THEN",
        "text": "no second MVP decision is filed"
       }
      ],
      "test": null,
      "title": "After harden there is no second MVP decision"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "integrate applies the answer =rethink="
       },
       {
        "kw": "THEN",
        "text": "the intent's status line becomes =divergent <date> <ask-id>=, with the signal =user= and the answer quoted under its =* Status="
       }
      ],
      "test": null,
      "title": "Rethink marks the intent divergent"
     }
    ],
    "text": "When the whole-change review leaves no blocking finding, no open task or critical follow-up candidate remains on the main path, and the intent's status line has not yet reached =mvp=, the integrate phase SHALL mark the intent =mvp=, file one =decision= ask (harden, rethink or stop) that blocks plan and shows the user what the change does, how to try it, the hardening list, the open tasks off the main path and the record corrections to the specs, and stop.",
    "title": "When the main path works end to end, the change stops for the MVP decision"
   },
   {
    "goal": "G11, G1 (inferred) (O-NS-9, O-IN-3)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user's answer to the MVP decision is =stop="
       },
       {
        "kw": "THEN",
        "text": "the intent's status line becomes =done <date> <HEAD>=, with the closing summary under its =* Status="
       },
       {
        "kw": "AND",
        "text": "both are committed in the code root in a commit whose subject names the change"
       }
      ],
      "test": null,
      "title": "Stop makes the change done"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user chose =harden=, a later whole-change review leaves no blocking finding, and no open task or follow-up candidate remains other than those the answer left"
       },
       {
        "kw": "THEN",
        "text": "the intent's status line becomes =done <date> <HEAD>=, with the closing summary under its =* Status="
       }
      ],
      "test": null,
      "title": "After harden, done follows a clean whole-change review"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a change's intent says =done="
       },
       {
        "kw": "THEN",
        "text": "a whole-change review of the change has run"
       },
       {
        "kw": "AND",
        "text": "every blocking finding it reported is resolved"
       }
      ],
      "test": null,
      "title": "A change is reported done only after a whole-change review"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the closing summary is written"
       },
       {
        "kw": "THEN",
        "text": "it says what the change does, one line per goal"
       },
       {
        "kw": "AND",
        "text": "which hardening entries were worked, with their task names, and which were left, or none"
       },
       {
        "kw": "AND",
        "text": "the open tasks left off the main path, one line each, or none"
       },
       {
        "kw": "AND",
        "text": "the record corrections to the specs and the untrue sentences corrected, each with its commit, its scenario or file, its pinning test where there is one, and its diff"
       }
      ],
      "test": null,
      "title": "The closing summary accounts for the goals, the hardening list, the open tasks and the corrections"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a change is done"
       },
       {
        "kw": "THEN",
        "text": "its intent, design and spec edits stay where they were in the code root"
       }
      ],
      "test": null,
      "title": "A done change's documents stay where they are"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a change opened from a workspace integration branch is done"
       },
       {
        "kw": "THEN",
        "text": "the change's integration branch is merged into that branch as a merge commit whose subject is =Merge <change>="
       },
       {
        "kw": "AND",
        "text": "the integrate phase does not merge that branch to the repository's main"
       }
      ],
      "test": null,
      "title": "A done change merges into its workspace integration branch"
     }
    ],
    "text": "The integrate phase SHALL mark a change done, in its intent, only after the user chose =stop= at the MVP decision, or chose =harden= and a later whole-change review left no blocking finding and no open task or follow-up candidate remains other than those the answer left; it SHALL write the closing summary with the status line and commit both in the code root.",
    "title": "A change is done only after its MVP decision and a clean whole-change review"
   },
   {
    "goal": "G2 (O-NS-2)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM's goal-drift recommendation is other than =none= and the phase agent agrees the drift is real"
       },
       {
        "kw": "THEN",
        "text": "the intent's status line becomes =divergent <date> <ask-id>=, with the PM's reading and its evidence under its =* Status="
       },
       {
        "kw": "AND",
        "text": "the change is committed in the code root"
       }
      ],
      "test": null,
      "title": "Goal drift marks the intent divergent"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM's goal-drift recommendation is other than =none= and the phase agent agrees the drift is real"
       },
       {
        "kw": "THEN",
        "text": "one =decision= ask is filed whose options are exactly =revise=, =split=, =abandon= and =continue="
       }
      ],
      "test": null,
      "title": "Goal drift is a decision ask with four fixed options"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user has answered the goal-drift ask"
       },
       {
        "kw": "THEN",
        "text": "the handshake carries the ask, the chosen option and the user's reason"
       }
      ],
      "test": null,
      "title": "The user's answer on goal drift reaches the next plan"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "integrate writes the handshake"
       },
       {
        "kw": "THEN",
        "text": "it carries the PM's goal-drift recommendation and its one-line reason, =none= when the PM read no drift"
       }
      ],
      "test": null,
      "title": "The PM's goal-drift recommendation reaches the next plan"
     }
    ],
    "text": "When the PM recommends a course on goal drift and the phase agent agrees the drift is real, the integrate phase SHALL mark the intent divergent with the PM's reading and its evidence and SHALL file one =decision= ask with the options revise, split, abandon and continue; the user's answer SHALL reach the next plan through the handshake.",
    "title": "Goal drift is put to the user"
   },
   {
    "goal": "none stated (O-XC-1 states it for plan)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "integrate passes its gate"
       },
       {
        "kw": "THEN",
        "text": "the change's directory holds the handshake for the cycle"
       },
       {
        "kw": "AND",
        "text": "it holds the seam rows changed, the PM's goal-drift recommendation, the goal-drift answer, the open asks, the resolved asks, the impact sets and the follow-up candidates"
       },
       {
        "kw": "AND",
        "text": "a part with nothing in it is present and empty"
       }
      ],
      "test": null,
      "title": "Each integrate writes a handshake with all its parts"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the cycle added, corrected or retired a seam row"
       },
       {
        "kw": "THEN",
        "text": "the handshake lists each such row once, with the change made and the finding or ask that made it"
       },
       {
        "kw": "AND",
        "text": "when no row moved, the list is empty"
       }
      ],
      "test": null,
      "title": "The seam rows the cycle moved are listed with what moved them"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "integrate passes its gate with asks still open"
       },
       {
        "kw": "THEN",
        "text": "each open ask is in the handshake's open asks"
       },
       {
        "kw": "AND",
        "text": "an ask the user left unanswered stays open, and its default applies at the boundary its file names"
       }
      ],
      "test": null,
      "title": "Every open ask is carried in the handshake"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "integrate passes its gate"
       },
       {
        "kw": "THEN",
        "text": "each task still open in the change has one entry in the handshake's impact sets"
       },
       {
        "kw": "AND",
        "text": "the entry names each change of the cycle that touches the task: a seam row it cites that moved, a pattern that names it, a user's answer, an inline fix in its files, a wrong premise"
       },
       {
        "kw": "AND",
        "text": "an entry with nothing to name is present and empty"
       }
      ],
      "test": null,
      "title": "Every open task has an impact entry, empty when nothing touched it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "integrate passes its gate"
       },
       {
        "kw": "THEN",
        "text": "every blocking finding the cycle routed to a follow-up candidate has its candidate in the handshake"
       },
       {
        "kw": "AND",
        "text": "every answered ask on the main path that needs new work has one too"
       },
       {
        "kw": "AND",
        "text": "a finding on the hardening list has none"
       }
      ],
      "test": null,
      "title": "Every blocking finding and every main-path answer that needs new work has a candidate"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an answered ask defers work on the main path and that work is not an open task's"
       },
       {
        "kw": "THEN",
        "text": "a follow-up candidate is written for it, marked critical, naming the ask, with the user's decision as its words"
       }
      ],
      "test": null,
      "title": "A user's answer on the main path that needs new work becomes a candidate"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an answered ask defers work off the main path"
       },
       {
        "kw": "THEN",
        "text": "it is one entry on the hardening list, headed as a decision"
       },
       {
        "kw": "AND",
        "text": "no follow-up candidate is written for it"
       }
      ],
      "test": null,
      "title": "A user's answer off the main path goes on the hardening list"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an open ask names a task it blocks"
       },
       {
        "kw": "THEN",
        "text": "that task is blocked on the ask until the ask is applied"
       }
      ],
      "test": null,
      "title": "A task named in an open ask is blocked on it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "what the cycle did may have made an open task wholly obsolete"
       },
       {
        "kw": "THEN",
        "text": "a =decision= ask is filed whose options are close, refine, rescope and do nothing, which blocks the task and leaves it open if unanswered"
       },
       {
        "kw": "AND",
        "text": "the task stays open"
       },
       {
        "kw": "AND",
        "text": "its impact entry flags it"
       }
      ],
      "test": null,
      "title": "A task that may be obsolete is put to the user, never closed"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a task drafted from a decision to show the user something first merged in the cycle"
       },
       {
        "kw": "THEN",
        "text": "integrate files a =decision= ask on it, saying how to open what it made, blocking the tasks that wait on it, left for the user"
       },
       {
        "kw": "AND",
        "text": "no follow-up candidate is written for it"
       }
      ],
      "test": null,
      "title": "What a merged task made for the user to see is put to them"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM's hand-back gives a direction that names open tasks"
       },
       {
        "kw": "THEN",
        "text": "each named task's impact entry in the handshake carries the direction"
       },
       {
        "kw": "AND",
        "text": "a direction that names no open task is written nowhere"
       }
      ],
      "test": null,
      "title": "A direction of the PM's is the impact of the tasks it names"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM finds a cluster of externalised tasks coherent enough to be a sub-change"
       },
       {
        "kw": "THEN",
        "text": "a =decision= ask is filed on whether to promote it into the change, whose default if unanswered is to leave it externalised"
       }
      ],
      "test": null,
      "title": "A cluster in the cross-change backlog is put to the user"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect's thought line names a project prior that asks for the work"
       },
       {
        "kw": "THEN",
        "text": "the handshake carries a follow-up candidate for it, off the main path, quoting the thought"
       }
      ],
      "test": null,
      "title": "A thought that names a project prior becomes a candidate"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "integrate closes"
       },
       {
        "kw": "THEN",
        "text": "no task file has been written by it, and none edited but its =status:= line"
       }
      ],
      "test": null,
      "title": "Integrate writes no task text"
     }
    ],
    "text": "The integrate phase SHALL route everything the cycle found and asked to where it lands and SHALL write, at each cycle, a handshake for the next plan holding the seam rows the cycle changed, the PM's goal-drift recommendation, the user's answer on goal drift, the open and the resolved asks, every open task's impact set and the follow-up candidates. It SHALL write no task text: a task file it touches only to set its =status:= (a task blocked on an ask).",
    "title": "Integrate leaves the next plan a handshake of everything the cycle found"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a phase agent routes a finding =hardening="
       },
       {
        "kw": "THEN",
        "text": "=hardening.org= in the change's directory gains one entry for it, after the others"
       },
       {
        "kw": "AND",
        "text": "no other agent writes the file"
       }
      ],
      "test": null,
      "title": "A finding routed hardening is one entry, appended by the phase agent"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a hardening entry is written for a finding"
       },
       {
        "kw": "THEN",
        "text": "its heading is the finding's kind with =(hardening)= and one line in product terms"
       },
       {
        "kw": "AND",
        "text": "its =:REF:= is the finding's id, its review file and number, or its discovery's id; its =:SEVERITY:= the reporter's; its =:FILES:= the locations"
       },
       {
        "kw": "AND",
        "text": "its body is one paragraph: what goes wrong, on which input, and what the user would notice"
       }
      ],
      "test": null,
      "title": "A hardening entry gives its kind, its source, its severity and its places"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a user's decision's work is off the main path"
       },
       {
        "kw": "THEN",
        "text": "the hardening list gains an entry headed =decision (hardening):= and the decision in product terms, its =:REF:= the ask's id, with no severity"
       }
      ],
      "test": null,
      "title": "A decision off the main path is a hardening entry with its ask"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a harden answer is applied"
       },
       {
        "kw": "THEN",
        "text": "each entry drafted into a task gains =:TASK: <task-name>="
       },
       {
        "kw": "AND",
        "text": "each entry a partial answer leaves gains =:LEFT: <ask-id>="
       }
      ],
      "test": null,
      "title": "An entry a harden answer takes names its task, and one it leaves says so"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the hardening list is read"
       },
       {
        "kw": "THEN",
        "text": "it holds no untrue sentence in a shipped document, no thought and no matter of style"
       }
      ],
      "test": null,
      "title": "The hardening list holds no untrue sentence, thought or style"
     }
    ],
    "text": "The change's hardening list SHALL be one file in the change's directory, to which the phase agent appends one entry for each finding it routes =hardening= and each user's decision whose work is off the main path; each entry SHALL carry its source, its severity and its locations, and SHALL say what goes wrong in product terms. =plan= and =execute= cite this form.",
    "title": "The hardening list holds the change's reasoned defects off the main path"
   },
   {
    "goal": "G4, G13",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "integrate runs for a change whose one-agent run is merged"
       },
       {
        "kw": "THEN",
        "text": "it opens no cycle, and spawns the PM and the Architect for the cycle review"
       },
       {
        "kw": "AND",
        "text": "it spawns no conformance Architect and no whole-change Reviewer, and writes no handshake"
       }
      ],
      "test": null,
      "title": "After a one-agent merge, integrate runs with no cycle"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect's cycle review is spawned after a one-agent run"
       },
       {
        "kw": "THEN",
        "text": "its brief names the run's commits on the change branch, its review files and its findings in place of a cycle's"
       },
       {
        "kw": "AND",
        "text": "its patterns are written where each is read, as after a cycle, its files kept in the change's =one-agent/= directory"
       }
      ],
      "test": null,
      "title": "The one-agent cycle review reads the run"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM pass, the cycle review and the goal-drift check of a one-agent change are done"
       },
       {
        "kw": "THEN",
        "text": "the intent's status line becomes =mvp= and the MVP decision ask is filed, blocking plan"
       },
       {
        "kw": "AND",
        "text": "integrate closes with the home commit =Orchestrator: one-agent <change> integrate closed= and hands back that it stopped, naming the ask"
       }
      ],
      "test": null,
      "title": "After a one-agent run, the MVP decision is filed last"
     }
    ],
    "text": "When a change's one-agent run is merged (=one-agent-process=), the integrate phase SHALL run for it with no cycle: the PM pass, the cycle review over the run's commits, its review and its findings, and the goal-drift check, each writing where it writes after a cycle, and then the MVP decision. It SHALL spawn no conformance Architect and no whole-change Reviewer, which the run's review stood for, and SHALL write no handshake.",
    "title": "After a one-agent run, integrate runs its PM pass, cycle review and goal-drift check, then the MVP decision"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "integrate starts and an ask in the inbox has an answer"
       },
       {
        "kw": "THEN",
        "text": "the answer is handled before the phase's first spawn or its close"
       }
      ],
      "test": null,
      "title": "An answered ask is handled before the phase's first spawn"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "integrate makes a record correction"
       },
       {
        "kw": "THEN",
        "text": "no ask file is written for it"
       },
       {
        "kw": "AND",
        "text": "the change's journal has its line"
       }
      ],
      "test": null,
      "title": "A record correction is never an ask file"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "integrate corrected the design or a spec in the cycle"
       },
       {
        "kw": "THEN",
        "text": "the correction is committed in the code root before the home's close commit"
       }
      ],
      "test": null,
      "title": "Corrected documents are committed in the code root before the close commit"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "integrate closes"
       },
       {
        "kw": "THEN",
        "text": "one commit in the home, subject =Orchestrator: <cycle-id> integrate closed=, holds the cycle's handshake, the cycle review's patterns, the findings, the list of seam rows changed, the follow-up candidates and the impact sets"
       }
      ],
      "test": null,
      "title": "Integrate closes with one commit in the home"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "integrate closes"
       },
       {
        "kw": "THEN",
        "text": "the only change it made to the code in the code root is the correction of an untrue sentence in prose"
       }
      ],
      "test": null,
      "title": "Integrate changes no code but an untrue sentence"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "integrate spawns the conformance Architect, the whole-change Reviewer or the PM"
       },
       {
        "kw": "THEN",
        "text": "each runs at its role default"
       },
       {
        "kw": "AND",
        "text": "each spawn's description names its role and the cycle, and the spawn passes its setting"
       }
      ],
      "test": null,
      "title": "Each agent integrate spawns runs at its role default"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "integrate passes its gate, stops on an ask, fails or hands over"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher receives a short hand-back of at most 1,000 characters naming the phase and the cycle, and when it stopped on an ask, the ask, what it blocks and the file's path"
       }
      ],
      "test": null,
      "title": "Integrate hands back its outcome briefly"
     }
    ],
    "text": "The integrate phase SHALL handle the answers waiting in the inbox first, SHALL commit the change's documents it corrected in the code root and the rest of its work in the home with one close commit, SHALL change no code except an untrue sentence in prose, SHALL spawn each agent at its role default, and SHALL hand the dispatcher a short hand-back.",
    "title": "Integrate leaves its work in the home and the change's documents in the code root"
   }
  ],
  "status": "draft 2026-11-13, extracted from the reference skill (=main= =e356da7=); at the hand-off review 2026-11-13: G4 and G7 applied, the hardening list's form and a prior's thought carried in, \"conformance check\" reworded \"conformance\"; the unpinned disagreement the take-in regression and the MVP's review filled; no gap open; accepted 2026-11-13 by the user at the hand-off review; amended 2026-11-14 after acceptance (an untrue sentence the whole-change review finds is a record correction), from the evals' build-out (=research/skill-evals/overnight/plan.org= § Decided with the user, 2026-11-14 morning); amended 2026-11-14 after acceptance (the PM digest retired into the handshake, =research/skill-evals/state-layer/plan.org= F4-1); amended 2026-11-14 after acceptance (F1-3: adopted from the state layer, =research/skill-evals/state-layer/plan.org=); amended 2026-11-14 after acceptance (the close commit names no archived state, =research/skill-evals/state-layer/plan.org=); amended 2026-11-14 after acceptance (integrate edits a task file's status only: adopted from the state layer, =research/skill-evals/state-layer/plan.org= R3-8); amended 2026-11-25 after acceptance (every unsorted ask is sorted by an Architect's open questions review before the cycle closes; the journal counts the outcomes), from the user's decisions of 2026-11-25 (the skills workspace's =refinements.org= § 2026-11-25 Asks carry what they bear on); amended 2026-11-25 after acceptance (the cycle review: the Architect names the cycle's patterns and each is written where it is read; the PM keeps the queue; the handshake carries no list of patterns), from the user's decisions of 2026-11-25 (the skills workspace's =refinements.org= § 2026-11-25 Meta-discoveries written where they are read); amended 2026-11-25 after acceptance (a standard may reword a standing one; the user: \"the review can reword to be more broad\"); amended 2026-11-25 after acceptance (the close commit holds the cycle review's patterns, not its files: the open questions review's file is committed with its outcomes); amended 2026-11-26 after acceptance (conformance is given each task blocked on a stand-in without proof; its finding is routed by the task that waits on it), from the user's decisions of 2026-11-26 (the skills workspace's =refinements.org= § 2026-11-26 Stand-ins cite their proof, rewritten against the specs); amended 2026-11-26 after acceptance (conformance is given each conflict of the cycle's merges, read from git), from the user's decisions of 2026-11-26 (the skills workspace's =research/skill-evals/round-12/triage.org= § Point 9: \"this feels better, proceed\"); amended 2026-11-27 (after a one-agent run, integrate runs with no cycle), from the user's decision of 2026-11-27 (the skills workspace's =research/process-scaling/handoff.org= Q13)",
  "title": "integrate"
 },
 "summary": {
  "cases": 30,
  "cited": 105,
  "fail": 17,
  "pass": 88,
  "scenarios": 110,
  "title": "integrate",
  "tree": "main",
  "validation": 10
 },
 "trees": [
  "main"
 ],
 "unknown_citations": []
};
