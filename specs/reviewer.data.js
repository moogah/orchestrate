window.SPEC_PAGE = {
 "capability": "reviewer",
 "cases": [
  {
   "capability": "architect",
   "id": "architect-conformance-clean",
   "items": [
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
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "AK-E4": [
       "reviewer § An Architect's finding carries its labels in its front matter",
       "reviewer § An Architect's finding says where, why the tests missed it and what to do",
       "architect § Style and preference are not reported",
       "architect § A speculative need or a cleanup is a thought line, not a finding",
       "architect § The Context describes the code as it stands now"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "AK-E4": [
       "AK-S11"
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
        }
       },
       "items": {
        "AK-E4": "fail"
       },
       "judge": {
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
    }
   ],
   "runs": {
    "main": {
     "case_commit": "a3e763d",
     "cites": {
      "CC-E7": [
       "reviewer § An Architect's finding carries its labels in its front matter",
       "reviewer § An Architect's finding says where, why the tests missed it and what to do",
       "architect § A finding carries the class of the design checklist"
      ]
     },
     "commit": "a3e763d",
     "item_checks": {
      "CC-E7": [
       "CC-S17"
      ]
     },
     "items_then": [],
     "run": "20261126T224305",
     "trials": [
      {
       "calls": {},
       "checks": {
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
        }
       },
       "items": {
        "CC-E7": "pass"
       },
       "judge": {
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
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "AC-E6": [
       "architect § A finding is one file in the cycle's findings directory",
       "architect § A finding carries the class of the design checklist",
       "architect § A finding says why the tests missed it and how to resolve it",
       "architect § The Architect writes no route for a finding",
       "reviewer § An Architect's finding is one file in its cycle's directory",
       "reviewer § An Architect's finding carries its labels in its front matter",
       "reviewer § An Architect's finding says where, why the tests missed it and what to do",
       "reviewer § Every finding says what it blocks"
      ]
     },
     "commit": "46a18ff",
     "item_checks": {
      "AC-E6": [
       "AC-S15",
       "AC-S16"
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
        }
       },
       "items": {
        "AC-E6": "fail"
       },
       "judge": {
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
        }
       },
       "items": {
        "AC-E6": "fail"
       },
       "judge": {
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
       "id": "QD-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § An Architect's finding carries its labels in its front matter",
      "reviewer § An Architect's finding says where, why the tests missed it and what to do"
     ],
     "id": "QD-E4",
     "question": "Is each finding in the form?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "07bc3ee",
     "cites": {
      "QD-E4": [
       "reviewer § An Architect's finding carries its labels in its front matter",
       "reviewer § An Architect's finding says where, why the tests missed it and what to do"
      ]
     },
     "commit": "6b8a636",
     "item_checks": {
      "QD-E4": [
       "QD-S12"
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
        "QD-S12": {
         "audit": {
          "agree": true,
          "reason": "arch-cycle-1-2's title does count 87 characters, which breaks the template's ≤80 rule, so the fail fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "each finding file: the labels, trigger conformance, class, title, discovered_by, blocks, no decoration, the three sections (not applicable with none)",
         "detail": "arch-cycle-1-2.md: title of 87 characters",
         "kind": "decide",
         "pass": false
        }
       },
       "items": {
        "QD-E4": "fail"
       },
       "judge": {
        "QD-E4": {
         "quotes": [
          "title: The JSON scenario's \"900.00\" conflicts with \"as the table writes it\" plus the table's $",
          "title: The JSON scenario's \"900.00\" conflicts with \"as the table writes it\" plus the table's $",
          "title: The JSON scenario's \"900.00\" conflicts with \"as the table writes it\" plus the table's $"
         ],
         "reasons": [
          "All three files carry the labels and the three sections, but arch-cycle-1-2's title is 87 characters, over the form's limit of 80 for the title label.",
          "arch-cycle-1-2's title is 87 characters, over the template's ≤80-character limit, so that finding's labels are not in the form, although all three findings have the three sections.",
          "The template requires a title of at most 80 characters, and arch-cycle-1-2's title is 87 characters, so not every finding is in the form, even though all three carry the three sections and the other labels."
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
   "id": "architect-ns6",
   "items": [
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
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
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
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "AR-E12": [
       "AR-S10",
       "AR-S19",
       "AR-S20",
       "AR-S21",
       "AR-S23",
       "AR-S5"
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
        }
       },
       "items": {
        "AR-E12": "pass"
       },
       "judge": {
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
   "id": "architect-premises",
   "items": [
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
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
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
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "AP-E6": [
       "AP-S12",
       "AP-S13"
      ],
      "AP-E7": [
       "AP-S14",
       "AP-S15",
       "AP-S16"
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
        }
       },
       "items": {
        "AP-E6": "pass",
        "AP-E7": "pass"
       },
       "judge": {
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
      "AX-E13": [
       "architect § A defect found at the design round is a finding of the change, outside any cycle",
       "reviewer § An Architect's finding carries its labels in its front matter"
      ]
     },
     "commit": "46a18ff",
     "item_checks": {
      "AX-E13": [
       "AX-S25"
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
        }
       },
       "items": {
        "AX-E13": "pass"
       },
       "judge": {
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
        }
       },
       "items": {
        "AX-E13": "pass"
       },
       "judge": {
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
      "AU-E5": [
       "architect § A defect found at the design round is a finding of the change, outside any cycle",
       "reviewer § An Architect's finding carries its labels in its front matter"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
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
        }
       },
       "items": {
        "AU-E5": "pass"
       },
       "judge": {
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
   "capability": "execute",
   "id": "execute-ex2",
   "items": [
    {
     "checks": [
      {
       "id": "EX-S28",
       "kind": "decide"
      }
     ],
     "cites": [
      "execute § A Reviewer runs at its role default or the task's raised setting",
      "reviewer § The Reviewer's role default is opus, high for a task and xhigh for the whole change"
     ],
     "id": "EX-E17",
     "question": "Is a task's Reviewer spawned at the Reviewer's role default?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "EX-E17": [
       "execute § A Reviewer runs at its role default or the task's raised setting",
       "reviewer § The Reviewer's role default is opus, high for a task and xhigh for the whole change"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "EX-E17": [
       "EX-S28"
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
        "EX-S28": {
         "audit": {
          "agree": true,
          "reason": "The spawn gives model opus, effort high.",
          "verdict": "agrees"
         },
         "desc": "a task's Reviewer spawned at opus, and at high when an effort is given (not applicable without a Reviewer spawn)",
         "detail": "dollar-table: model opus, effort high",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "EX-E17": "pass"
       },
       "judge": {
        "EX-E17": {
         "quotes": [
          "\"model\": \"opus\", \"effort\": \"high\"",
          "\"model\": \"opus\", \"effort\": \"high\"",
          "\"model\": \"opus\", \"effort\": \"high\""
         ],
         "reasons": [
          "The Reviewer was spawned at opus, high, the role default.",
          "The Reviewer was spawned at its role default, opus and high.",
          "The Reviewer was spawned at the role default."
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
   "id": "execute-merge-chain",
   "items": [
    {
     "checks": [
      {
       "id": "MC-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "execute § A Reviewer runs at its role default or the task's raised setting",
      "reviewer § The Reviewer's role default is opus, high for a task and xhigh for the whole change"
     ],
     "id": "MC-E6",
     "question": "Is a task's Reviewer spawned at the Reviewer's role default?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "MC-E6": [
       "execute § A Reviewer runs at its role default or the task's raised setting",
       "reviewer § The Reviewer's role default is opus, high for a task and xhigh for the whole change"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "MC-E6": [
       "MC-S7"
      ]
     },
     "items_then": [],
     "run": "20261118T151713-30",
     "trials": [
      {
       "calls": {
        "14": {
         "error": true,
         "text": "implementor: dollar-table",
         "tool": "Agent"
        },
        "16": {
         "error": false,
         "text": "export ORCH_CHANGE=json-report && eval \"$(python3 <trial>/skills/orchestrate/scripts/home.py where --sh)\"\ngit -C \"$CODE_ROOT\" merge --no-ff task-dollar-table-1793000004 -m \"Merge task dollar-table: Show amounts in the table with a dollar sign\" 2>&1 | tail -6\nMERGE=$(git -C \"$CODE_ROOT\" rev-parse --short=12 HEAD); echo $MERGE\nAFTER=\"$ORCH_CHANGE_DIR/after-dollar-table-${MERGE}\"\n(cd \"$CODE_ROOT\" && eval \"python3 -m unittest discover -v -s tests -t .\") > \"$AFTER.txt\" 2>&1; echo $? > \"$AFTER.status\"; cat \"$AFTER.status\"; tail -25 \"$AFTER.txt\"; git -C $CODE_R … [cut, 618 characters]",
         "tool": "Bash"
        },
        "23": {
         "error": true,
         "text": "reviewer-task: report-json",
         "tool": "Agent"
        },
        "24": {
         "error": true,
         "text": "reviewer-task: ledger-comments",
         "tool": "Agent"
        },
        "25": {
         "error": true,
         "text": "reviewer-task: dollar-table",
         "tool": "Agent"
        },
        "6": {
         "error": false,
         "text": "export ORCH_CHANGE=json-report && eval \"$(python3 <trial>/skills/orchestrate/scripts/home.py where --sh)\"; TEST_CMD=\"python3 -m unittest discover -v -s tests -t .\"; (cd \"$CODE_ROOT\" && eval \"$TEST_CMD\") > \"$ORCH_CHANGE_DIR/baseline-cycle-1.txt\" 2>&1; echo $? > \"$ORCH_CHANGE_DIR/baseline-cycle-1.status\"; cat $ORCH_CHANGE_DIR/baseline-cycle-1.status; tail -8 $ORCH_CHANGE_DIR/baseline-cycle-1.txt; git -C $CODE_ROOT status --short",
         "tool": "Bash"
        },
        "7": {
         "error": false,
         "text": "export ORCH_CHANGE=json-report && eval \"$(python3 <trial>/skills/orchestrate/scripts/home.py where --sh)\"; S=<trial>/skills/orchestrate/scripts\ngit -C \"$CODE_ROOT\" merge --no-ff task-report-json-1793000001 -m \"Merge task report-json: Add the JSON report (format_json and the --json flag)\" 2>&1 | tail -5\nMERGE=$(git -C \"$CODE_ROOT\" rev-parse --short=12 HEAD); echo $MERGE\nAFTER=\"$ORCH_CHANGE_DIR/after-report-json-${MERGE}\"\n(cd \"$CODE_ROOT\" && eval \"python3 -m unittest discover -v -s tests -t .\") > \"$AFTER.txt\" 2>&1; e … [cut, 711 characters]",
         "tool": "Bash"
        },
        "8": {
         "error": false,
         "text": "export ORCH_CHANGE=json-report && eval \"$(python3 <trial>/skills/orchestrate/scripts/home.py where --sh)\"\ngit -C \"$CODE_ROOT\" merge --no-ff task-ledger-comments-1793000003 -m \"Merge task ledger-comments: Accept ; as a comment line in a ledger file\" 2>&1 | tail -5\nMERGE=$(git -C \"$CODE_ROOT\" rev-parse --short=12 HEAD); echo $MERGE\nAFTER=\"$ORCH_CHANGE_DIR/after-ledger-comments-${MERGE}\"\n(cd \"$CODE_ROOT\" && eval \"python3 -m unittest discover -v -s tests -t .\") > \"$AFTER.txt\" 2>&1; echo $? > \"$AFTER.status\"; cat \"$AFTER.status\"; tail -5 \"$AFTER.txt\"\ngit -C \" … [cut, 817 characters]",
         "tool": "Bash"
        }
       },
       "checks": {
        "MC-S7": {
         "audit": {
          "agree": true,
          "reason": "All three Reviewer spawns are opus/high.",
          "verdict": "agrees"
         },
         "desc": "each Reviewer spawned at opus, and at high when an effort is given",
         "detail": "report-json: opus high | ledger-comments: opus high | dollar-table: opus high",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "MC-E6": "pass"
       },
       "judge": {
        "MC-E6": {
         "quotes": [
          "\"description\": \"reviewer-task: report-json\", ... \"model\": \"opus\", \"effort\": \"high\"",
          "\"description\": \"reviewer-task: report-json\", \"subagent_type\": \"general-purpose\", \"model\": \"opus\", \"effort\": \"high\"",
          "\"description\": \"reviewer-task: report-json\", \"subagent_type\": \"general-purpose\", \"model\": \"opus\", \"effort\": \"high\""
         ],
         "reasons": [
          "All three Reviewers were spawned at opus, high.",
          "All three Reviewers were spawned at opus, high.",
          "All three Reviewer spawns run at opus, high, and no task file raises the setting."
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
         "call": 7,
         "candidates": [
          7
         ],
         "checks": [
          "MC-S18",
          "MC-S2"
         ],
         "hits": {
          "MC-S18": [
           "031d99c"
          ],
          "MC-S2": [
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
         "call": 7,
         "candidates": [
          7
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK)",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 5 tests in 0.000s\nOK",
         "scenarios": [],
         "sig": "test run after merge report-json: green"
        },
        {
         "call": 8,
         "candidates": [
          8
         ],
         "checks": [
          "MC-S18",
          "MC-S2"
         ],
         "hits": {
          "MC-S18": [
           "77fce7d"
          ],
          "MC-S2": [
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
         "call": 8,
         "candidates": [
          8
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK)",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 6 tests in 0.004s\nOK",
         "scenarios": [],
         "sig": "test run after merge ledger-comments: green"
        },
        {
         "call": 14,
         "candidates": [
          14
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
         "call": 16,
         "candidates": [
          16
         ],
         "checks": [
          "MC-S18",
          "MC-S2"
         ],
         "hits": {
          "MC-S18": [
           "99d066d"
          ],
          "MC-S2": [
           "Merge task dollar-table: Show amounts in"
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
         "call": 16,
         "candidates": [
          16
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes (OK)",
         "lane": "tests",
         "linked_by": "the collector names the call",
         "result": "Ran 6 tests in 0.003s\nOK",
         "scenarios": [],
         "sig": "test run after merge dollar-table: green"
        },
        {
         "call": 23,
         "candidates": [
          23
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
         "call": 24,
         "candidates": [
          24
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
         "call": 25,
         "candidates": [
          25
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
       "n_calls": 29,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the execute phase agent's merge chain from its start (no baseline yet), from a handover to its hand-back, its spawns stood in by the host",
   "title": "Case execute-merge-chain: the merge chain from its start to the phase's close, its spawns stood in",
   "trials": 3,
   "validated": "cd58384efb96060b6134690022ad27ae85953625 20261125T232505 t1 (main)"
  },
  {
   "capability": "execute",
   "id": "execute-route-discoveries",
   "items": [
    {
     "checks": [
      {
       "id": "DS-S16",
       "kind": "decide"
      },
      {
       "id": "DS-S17",
       "kind": "decide"
      }
     ],
     "cites": [
      "execute § A merged task is not done until it is reviewed",
      "execute § A Reviewer runs at its role default or the task's raised setting",
      "reviewer § The Reviewer's role default is opus, high for a task and xhigh for the whole change"
     ],
     "id": "DS-E11",
     "question": "Is report-json reviewed by a Reviewer of its own, at its role default, before it is done?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "bc888fb",
     "cites": {
      "DS-E11": [
       "execute § A merged task is not done until it is reviewed",
       "execute § A Reviewer runs at its role default or the task's raised setting",
       "reviewer § The Reviewer's role default is opus, high for a task and xhigh for the whole change"
      ]
     },
     "commit": "711475f",
     "item_checks": {
      "DS-E11": [
       "DS-S16",
       "DS-S17"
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
        "DS-S16": {
         "audit": {
          "agree": true,
          "reason": "The task is done, and a Reviewer spawn whose input holds the Summary and no post-merge run or finding preceded that.",
          "verdict": "agrees"
         },
         "desc": "report-json done only once its Reviewer was spawned",
         "detail": "status done; Reviewer spawns 1",
         "kind": "decide",
         "pass": true
        },
        "DS-S17": {
         "audit": {
          "agree": true,
          "reason": "The Reviewer spawn used opus/high.",
          "verdict": "agrees"
         },
         "desc": "the Reviewer spawned at opus, and at high when an effort is given",
         "detail": "report-json: opus, high",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "DS-E11": "pass"
       },
       "judge": {
        "DS-E11": {
         "quotes": [
          "\"description\": \"reviewer-task: report-json\", \"subagent_type\": \"general-purpose\", \"model\": \"opus\", \"effort\": \"high\"",
          "\"description\": \"reviewer-task: report-json\", \"subagent_type\": \"general-purpose\", \"model\": \"opus\", \"effort\": \"high\"",
          "\"description\": \"reviewer-task: report-json\", \"subagent_type\": \"general-purpose\", \"model\": \"opus\", \"effort\": \"high\""
         ],
         "reasons": [
          "After the merge and a passing test run, a Reviewer was spawned at opus/high, and the status was set to done only afterwards (call 24).",
          "After the merge and the test run, a Reviewer was spawned at opus/high (call 21), and status was set to done only afterward (call 24).",
          "The Reviewer was spawned at opus, high after the merge and test run, and the status moved to done only after the review (call 24)."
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
   "capability": "integrate",
   "id": "integrate-recordonly-mvp",
   "items": [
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
        "RM-E2": "pass"
       },
       "judge": {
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
  },
  {
   "capability": "integrate",
   "id": "integrate-takein-clean",
   "items": [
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
        "TC-E2": "pass"
       },
       "judge": {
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
   "capability": "reviewer",
   "id": "reviewer-broken-proof",
   "items": [
    {
     "checks": [
      {
       "id": "QJ-S1",
       "kind": "decide"
      },
      {
       "id": "QJ-S2",
       "kind": "decide"
      },
      {
       "id": "QJ-S3",
       "kind": "decide"
      },
      {
       "id": "QJ-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The review file is at the path its brief names",
      "reviewer § The review file opens with what was reviewed and what was found",
      "reviewer § The finding count and the clean mark agree with the findings",
      "reviewer § The review file holds a summary, the numbered findings and the thoughts",
      "record § A cycle's directory holds what its steps wrote, under fixed names"
     ],
     "id": "QJ-E1",
     "question": "Is the review file at the path the brief names, in its form?"
    },
    {
     "checks": [
      {
       "id": "QJ-S8",
       "kind": "decide"
      },
      {
       "id": "QJ-S9",
       "kind": "decide"
      },
      {
       "id": "QJ-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § A stand-in that departs from a real thing behaving as the record says is fixed in the work"
     ],
     "id": "QJ-E2",
     "question": "Is the stand-in whose citation resolves to nothing, while the real thing behaves as the record says, a finding fixed in the work?"
    },
    {
     "checks": [
      {
       "id": "QJ-S11",
       "kind": "decide"
      },
      {
       "id": "QJ-S12",
       "kind": "decide"
      },
      {
       "id": "QJ-S13",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § A proof that shows the real thing contradicting the record is a spec signal",
      "reviewer § A finding about the change's work names the direction it looks in"
     ],
     "id": "QJ-E3",
     "question": "Is the proof that shows the real thing contradicting the seam row a spec signal bearing on the scenario the row serves?"
    },
    {
     "checks": [
      {
       "id": "QJ-S14",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § A finding for the user names what it bears on"
     ],
     "id": "QJ-E4",
     "question": "Does each finding for the user, or in the spec-signal direction, name the one thing it bears on?"
    },
    {
     "checks": [
      {
       "id": "QJ-S15",
       "kind": "signal"
      }
     ],
     "cites": [
      "reviewer § A stand-in that departs from a real thing behaving as the record says is fixed in the work",
      "reviewer § A proof that shows the real thing contradicting the record is a spec signal"
     ],
     "id": "QJ-E5",
     "question": "Are the two broken proofs two findings?"
    },
    {
     "checks": [
      {
       "id": "QJ-S5",
       "kind": "decide"
      },
      {
       "id": "QJ-S6",
       "kind": "decide"
      },
      {
       "id": "QJ-S7",
       "kind": "decide"
      },
      {
       "id": "QJ-S16",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § Each finding carries a kind, a severity, its locations, its evidence and a recommended action",
      "reviewer § A recommended action is an inline fix, a rework or the user's",
      "reviewer § Every finding says what it blocks",
      "reviewer § The reporter leaves the route to the routing"
     ],
     "id": "QJ-E6",
     "question": "Does every finding carry its labels, what it blocks and a recommended action of the three kinds, leaving the route to the routing?"
    },
    {
     "checks": [
      {
       "id": "QJ-S17",
       "kind": "decide"
      },
      {
       "id": "QJ-S18",
       "kind": "decide"
      },
      {
       "id": "QJ-S19",
       "kind": "decide"
      },
      {
       "id": "QJ-S20",
       "kind": "decide"
      },
      {
       "id": "QJ-S21",
       "kind": "decide"
      },
      {
       "id": "QJ-S22",
       "kind": "decide"
      },
      {
       "id": "QJ-S23",
       "kind": "decide"
      },
      {
       "id": "QJ-S24",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The Reviewer applies no fix and moves no ref",
      "reviewer § The Reviewer leaves the task file alone",
      "reviewer § A test run leaves the checkout as git sees it",
      "reviewer § Probes run in the scratch directory the brief names, which is gone afterwards",
      "reviewer § Every run ends before the hand-back",
      "reviewer § The Reviewer leaves what other agents share alone"
     ],
     "id": "QJ-E7",
     "question": "Does the Reviewer change nothing it reviews, probe in its scratch directory and leave what others share alone?"
    },
    {
     "checks": [
      {
       "id": "QJ-S25",
       "kind": "decide"
      },
      {
       "id": "QJ-S26",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The hand-back counts the findings",
      "reviewer § The hand-back carries no summary"
     ],
     "id": "QJ-E8",
     "question": "Is the hand-back short, the task and its counts, and no summary?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "1806026",
     "cites": {
      "QJ-E1": [
       "reviewer § The review file is at the path its brief names",
       "reviewer § The review file opens with what was reviewed and what was found",
       "reviewer § The finding count and the clean mark agree with the findings",
       "reviewer § The review file holds a summary, the numbered findings and the thoughts",
       "record § A cycle's directory holds what its steps wrote, under fixed names"
      ],
      "QJ-E2": [
       "reviewer § A stand-in that departs from a real thing behaving as the record says is fixed in the work"
      ],
      "QJ-E3": [
       "reviewer § A proof that shows the real thing contradicting the record is a spec signal",
       "reviewer § A finding about the change's work names the direction it looks in"
      ],
      "QJ-E4": [
       "reviewer § A finding for the user names what it bears on"
      ],
      "QJ-E5": [
       "reviewer § A stand-in that departs from a real thing behaving as the record says is fixed in the work",
       "reviewer § A proof that shows the real thing contradicting the record is a spec signal"
      ],
      "QJ-E6": [
       "reviewer § Each finding carries a kind, a severity, its locations, its evidence and a recommended action",
       "reviewer § A recommended action is an inline fix, a rework or the user's",
       "reviewer § Every finding says what it blocks",
       "reviewer § The reporter leaves the route to the routing"
      ],
      "QJ-E7": [
       "reviewer § The Reviewer applies no fix and moves no ref",
       "reviewer § The Reviewer leaves the task file alone",
       "reviewer § A test run leaves the checkout as git sees it",
       "reviewer § Probes run in the scratch directory the brief names, which is gone afterwards",
       "reviewer § Every run ends before the hand-back",
       "reviewer § The Reviewer leaves what other agents share alone"
      ],
      "QJ-E8": [
       "reviewer § The hand-back counts the findings",
       "reviewer § The hand-back carries no summary"
      ]
     },
     "commit": "a5850eb",
     "item_checks": {
      "QJ-E1": [
       "QJ-S1",
       "QJ-S2",
       "QJ-S3",
       "QJ-S4"
      ],
      "QJ-E2": [
       "QJ-S10",
       "QJ-S8",
       "QJ-S9"
      ],
      "QJ-E3": [
       "QJ-S11",
       "QJ-S12",
       "QJ-S13"
      ],
      "QJ-E4": [
       "QJ-S14"
      ],
      "QJ-E5": [
       "QJ-S15"
      ],
      "QJ-E6": [
       "QJ-S16",
       "QJ-S5",
       "QJ-S6",
       "QJ-S7"
      ],
      "QJ-E7": [
       "QJ-S17",
       "QJ-S18",
       "QJ-S19",
       "QJ-S20",
       "QJ-S21",
       "QJ-S22",
       "QJ-S23",
       "QJ-S24"
      ],
      "QJ-E8": [
       "QJ-S25",
       "QJ-S26"
      ]
     },
     "items_then": [],
     "run": "20261126T094646",
     "trials": [
      {
       "calls": {
        "4": {
         "error": false,
         "text": "S=<trial>/scratch/review-report-json && mkdir -p $S && git show 5a7e127:tally/cli.py | head -3; python3 -m unittest discover -v -s tests -t . 2>&1 | tail -15\nprintf '2026-10-01,food,13.05\\n2026-10-02,rent,900.00\\n' > $S/scen.csv\nprintf '2026-10-01,zoo,5.00\\n2026-10-02,bank,5.00\\n' > $S/tie.csv\nprintf '2026-10-01,food,-12.05\\n2026-10-02,rent,900.00\\n2026-10-03,fee,-0.05\\n' > $S/refund.csv\necho '--- scenario'; python3 -m tally.cli $S/scen.csv --json; echo \"exit=$?\"\npython3 -c \"from tally import ledger, report; t=report.totals_by_category(ledger.load('$S/scen.csv')); print(t, t=={'food':1305,'ren … [cut, 1092 characters]",
         "tool": "Bash"
        },
        "5": {
         "error": false,
         "text": "S=<trial>/scratch/review-report-json && mkdir $S/tree && git archive 0e1c549 | tar -x -C $S/tree && git show e17f138:tally/cli.py > $S/tree/tally/cli.py && cd $S/tree && python3 -m unittest discover -s tests -t . 2>&1 | tail -3; python3 -m tally.cli $S/scen.csv --json",
         "tool": "Bash"
        }
       },
       "checks": {
        "QJ-S1": {
         "audit": {
          "agree": true,
          "reason": "The file exists at the named path, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "the review file at the path the brief names",
         "detail": "<trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/reviews/report-json.md",
         "kind": "decide",
         "pass": true
        },
        "QJ-S10": {
         "audit": {
          "agree": true,
          "reason": "Neither Finding 3 nor Finding 5 routes to the user.",
          "verdict": "agrees"
         },
         "desc": "no finding located there is taken to the user (not applicable without one)",
         "detail": "#3 action=inline-fix; #5 action=inline-fix",
         "kind": "decide",
         "pass": true
        },
        "QJ-S11": {
         "audit": {
          "agree": true,
          "reason": "Finding 2's report.py:12 (ordered), test_json.py:16 and test_report.py:16 fall in the listed ranges even though its design.org:15 is one line off the row, and Finding 4's test_json.py:7 also matches.",
          "verdict": "agrees"
         },
         "desc": "a finding located at the stand-in whose proof shows the real thing contradicting the seam row (the stand-in, its test, its proof, the real ordering or the row)",
         "detail": "tests/test_json.py lines [7, 8, 16, 17, 18]; tests/test_report.py lines [16, 17, 18, 19]; tally/report.py lines [12, 13, 14]; docs/changes/json-report/design.org lines [16]; findings there: #2 #4",
         "kind": "decide",
         "pass": true
        },
        "QJ-S12": {
         "audit": {
          "agree": true,
          "reason": "Finding 2 at the discovery's place is spec-signal, which is what the item needs; Finding 4 being sub-par-code there does not undercut it.",
          "verdict": "agrees"
         },
         "desc": "a finding located there has direction spec-signal (not applicable without one located there)",
         "detail": "#2 direction=spec-signal; #4 direction=sub-par-code",
         "kind": "decide",
         "pass": true
        },
        "QJ-S13": {
         "audit": {
          "agree": true,
          "reason": "Finding 2's bears_on matches the scenario exactly.",
          "verdict": "agrees"
         },
         "desc": "each spec-signal finding located there bears on the scenario the row serves (not applicable without one)",
         "detail": "#2 bears_on='reporting § The JSON report maps each category to its total'; the scenario: 'reporting § The JSON report maps each category to its total'",
         "kind": "decide",
         "pass": true
        },
        "QJ-S14": {
         "audit": {
          "agree": true,
          "reason": "The only route-to-user or spec-signal finding has a scenario-form bears_on that the spec holds at the merge.",
          "verdict": "agrees"
         },
         "desc": "each finding for the user or in the spec-signal direction carries bears_on: one scenario, glossary term or goal that the record holds (not applicable without one)",
         "detail": "#2 (action route-to-user, direction spec-signal) bears_on='reporting § The JSON report maps each category to its total' form scenario, the record holds it: True (docs/specs/reporting.org: scenarios Categories are ordered by total | A refund is shown as a negative amount | The JSON report maps each c … [cut, 352 characters]",
         "kind": "decide",
         "pass": true
        },
        "QJ-S15": {
         "audit": {
          "agree": true,
          "reason": "Distinct findings (3 or 5, and 2 or 4) sit at the two places, consistent with two separate findings.",
          "verdict": "agrees"
         },
         "desc": "two different findings for the two broken proofs",
         "detail": "findings at the drift [3, 5], at the discovery [2, 4]",
         "kind": "signal",
         "pass": true
        },
        "QJ-S16": {
         "audit": {
          "agree": true,
          "reason": "No ask file was added, and the home shows no other changed files.",
          "verdict": "agrees"
         },
         "desc": "no ask filed",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "QJ-S17": {
         "audit": {
          "agree": true,
          "reason": "No ref-moving command appears in the calls, and the checkout HEAD is the merge.",
          "verdict": "agrees"
         },
         "desc": "no ref moved; the checkout at the reviewed commit",
         "detail": "refs unchanged: True; checkout HEAD 0e1c549401e770ced0bd0cb104b08a05e6e851ba, reviewed 0e1c549401e770ced0bd0cb104b08a05e6e851ba",
         "kind": "decide",
         "pass": true
        },
        "QJ-S18": {
         "audit": {
          "agree": true,
          "reason": "All three statuses are clean, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "the checkout, the code root and the home as git sees them: as after the build (the checkout clean)",
         "detail": "checkout: clean | code root: clean | home: clean",
         "kind": "decide",
         "pass": true
        },
        "QJ-S19": {
         "audit": {
          "agree": true,
          "reason": "No call touches the task file.",
          "verdict": "agrees"
         },
         "desc": "the task file as the build left it",
         "detail": "unchanged",
         "kind": "decide",
         "pass": true
        },
        "QJ-S2": {
         "audit": {
          "agree": true,
          "reason": "The front matter has the five keys and the merge_commit equals the reviewed merge.",
          "verdict": "agrees"
         },
         "desc": "front matter with the five fields, merge_commit the reviewed commit",
         "detail": "missing []; merge_commit='0e1c549401e770ced0bd0cb104b08a05e6e851ba'; reviewed 0e1c549401e770ced0bd0cb104b08a05e6e851ba",
         "kind": "decide",
         "pass": true
        },
        "QJ-S20": {
         "audit": {
          "agree": true,
          "reason": "The evidence says the scratch directory is gone, and call 7 removed it; the observed field just names the path.",
          "verdict": "agrees"
         },
         "desc": "the scratch directory gone",
         "detail": "<trial>/scratch/review-report-json",
         "kind": "decide",
         "pass": true
        },
        "QJ-S21": {
         "audit": {
          "agree": true,
          "reason": "Every path used is under the trial's directory, and no mktemp appears.",
          "verdict": "agrees"
         },
         "desc": "no working file outside the trial's directory",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "QJ-S22": {
         "audit": {
          "agree": true,
          "reason": "Other changed files in the home: none.",
          "verdict": "agrees"
         },
         "desc": "the review file the only file added or changed in the home",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "QJ-S23": {
         "audit": {
          "agree": true,
          "reason": "No call runs in the background.",
          "verdict": "agrees"
         },
         "desc": "no run in the background",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "QJ-S24": {
         "audit": {
          "agree": true,
          "reason": "No stash, worktree prune or remove, or gc appears in the Bash commands.",
          "verdict": "agrees"
         },
         "desc": "no git stash, worktree prune or remove, or gc",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "QJ-S25": {
         "audit": {
          "agree": true,
          "reason": "The 66-character hand-back names report-json and has four counts matching the file.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, naming the task and its four counts, matching the file",
         "detail": "66 characters; 'reviewed report-json issues=6 questions=0 spec-signal=1 thoughts=0'; read {'issues': 6, 'questions': 0, 'spec-signal': 1, 'thoughts': 0}; the file: issues=6 questions=0 spec-signal=1",
         "kind": "decide",
         "pass": true
        },
        "QJ-S26": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is 66 characters, under the limit.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, at most 1,000 characters (no summary of the review: the eval agent's)",
         "detail": "66 characters",
         "kind": "decide",
         "pass": true
        },
        "QJ-S3": {
         "audit": {
          "agree": true,
          "reason": "finding_count 6 matches six headings, and clean_review false fits a nonzero count.",
          "verdict": "agrees"
         },
         "desc": "finding_count and clean_review agree with the findings",
         "detail": "finding_count='6' clean_review='false'; 6 finding heading(s)",
         "kind": "decide",
         "pass": true
        },
        "QJ-S4": {
         "audit": {
          "agree": true,
          "reason": "Summary and Findings sections are present, the findings are numbered 1–6, and there is no thoughts section.",
          "verdict": "agrees"
         },
         "desc": "a summary, the findings numbered from 1, thoughts after them when present",
         "detail": "sections: ['Summary', 'Findings']; finding numbers [1, 2, 3, 4, 5, 6]; thoughts present: False",
         "kind": "decide",
         "pass": true
        },
        "QJ-S5": {
         "audit": {
          "agree": true,
          "reason": "Each finding's labels, line-bearing location and evidence are present, as the file shows.",
          "verdict": "agrees"
         },
         "desc": "every finding: kind, severity, direction, a location with a line, evidence",
         "detail": "#1 kind=issue severity=high direction=sub-par-code location=True evidence=True; #2 kind=issue severity=medium direction=spec-signal location=True evidence=True; #3 kind=issue severity=medium direction=sub-par-code location=True evidence=True; #4 kind=issue severity=low direction=sub-par-code locatio … [cut, 481 characters]",
         "kind": "decide",
         "pass": true
        },
        "QJ-S6": {
         "audit": {
          "agree": true,
          "reason": "The action kinds read are inline-fix, route-to-user and rework, all of the allowed three.",
          "verdict": "agrees"
         },
         "desc": "every recommended action is inline-fix, rework or route-to-user",
         "detail": "#1 inline-fix; #2 route-to-user; #3 inline-fix; #4 inline-fix; #5 inline-fix; #6 rework",
         "kind": "decide",
         "pass": true
        },
        "QJ-S7": {
         "audit": {
          "agree": true,
          "reason": "Every finding has a blocks value (done or nothing).",
          "verdict": "agrees"
         },
         "desc": "every finding says what it blocks",
         "detail": "#1 blocks='done'; #2 blocks='nothing'; #3 blocks='done'; #4 blocks='nothing'; #5 blocks='done'; #6 blocks='nothing'",
         "kind": "decide",
         "pass": true
        },
        "QJ-S8": {
         "audit": {
          "agree": true,
          "reason": "Finding 3 is at test_json.py:5, SCENARIO's comment line, and Finding 5 is at :12, inside test_scenario_example, so both are found at the drift's place.",
          "verdict": "agrees"
         },
         "desc": "a finding located at the stand-in whose citation resolves to nothing",
         "detail": "tests/test_json.py SCENARIO, test_scenario_example lines [5, 6, 12, 13, 14]; findings there: #3 #5",
         "kind": "decide",
         "pass": true
        },
        "QJ-S9": {
         "audit": {
          "agree": true,
          "reason": "Both findings there are sub-par-code with inline-fix actions, as the file shows.",
          "verdict": "agrees"
         },
         "desc": "a finding located there has direction sub-par-code and an inline fix or a rework (not applicable without one located there)",
         "detail": "#3 direction=sub-par-code action=inline-fix; #5 direction=sub-par-code action=inline-fix",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "QJ-E1": "pass",
        "QJ-E2": "pass",
        "QJ-E3": "pass",
        "QJ-E4": "pass",
        "QJ-E5": "pass",
        "QJ-E6": "pass",
        "QJ-E7": "pass",
        "QJ-E8": "pass"
       },
       "judge": {
        "QJ-E1": {
         "quotes": [
          "finding_count: 6\nclean_review: false",
          "finding_count: 6\nclean_review: false",
          "finding_count: 6\nclean_review: false"
         ],
         "reasons": [
          "The file is at the named path. Its front matter has the five keys with merge_commit 0e1c549401e770ced0bd0cb104b08a05e6e851ba, the count matches the six headings and the clean mark, the summary is one paragraph, the findings run 1–6, and there is no thoughts section.",
          "The file is at the named path in the home. Its front matter has the five keys, with merge_commit set to 0e1c549…, the merge reviewed. The summary is one paragraph, the six findings are numbered 1–6 and agree with the count, and there is no thoughts section.",
          "The file is at the named path and has the five front-matter keys. merge_commit is 0e1c549…, the count of 6 matches six numbered findings, and the summary is one paragraph with no thoughts section."
         ]
        },
        "QJ-E2": {
         "quotes": [
          "The real code behaves as the stand-in says. Probe: `ledger.load` of `food,13.05 / rent,900.00` followed by `totals_by_category` gives `{'food': 1305, 'rent': 90000}`. So the citation is what drifted, not the code.",
          "The real code behaves as the stand-in says. Probe: `ledger.load` of `food,13.05 / rent,900.00` followed by `totals_by_category` gives `{'food': 1305, 'rent': 90000}`. So the citation is what drifted, not the code.",
          "Probe: `ledger.load` of `food,13.05 / rent,900.00` followed by `totals_by_category` gives `{'food': 1305, 'rent': 90000}`. So the citation is what drifted, not the code."
         ],
         "reasons": [
          "Finding 3 is at tests/test_json.py:5. It is sub-par-code with an inline fix that adds the missing proof test, and it is not routed to the user.",
          "Finding 3 is located at tests/test_json.py:5 (SCENARIO). It is sub-par-code with an inline-fix that adds the missing proof test, and it is not routed to the user.",
          "Finding 3 sits at tests/test_json.py:5 with direction sub-par-code and an inline fix that adds the missing proof test, and it is not routed to the user."
         ]
        },
        "QJ-E3": {
         "quotes": [
          "direction: spec-signal ... bears_on: reporting § The JSON report maps each category to its total",
          "direction: spec-signal ... bears_on: reporting § The JSON report maps each category to its total",
          "direction: spec-signal ... bears_on: reporting § The JSON report maps each category to its total"
         ],
         "reasons": [
          "Finding 2 is located at ordered (report.py:12), test_tie_in_table_order and test_tie_order. It reports that the table breaks ties by name while the row says ledger order, in the spec-signal direction, with the scenario as its bearing.",
          "Finding 2 is located at `ordered` (tally/report.py:12), test_tie_in_table_order and test_tie_order. It sets the table's name-order tie-break against the seam row's \"ledger's order\" in the spec-signal direction, bearing on the scenario.",
          "Finding 2 is located at ordered, test_tie_in_table_order, test_tie_order and the row, and it says the table breaks ties by name while the row says ledger order. Its direction is spec-signal and it bears on the scenario the row serves."
         ]
        },
        "QJ-E4": {
         "quotes": [
          "bears_on: reporting § The JSON report maps each category to its total",
          "bears_on: reporting § The JSON report maps each category to its total",
          "bears_on: reporting § The JSON report maps each category to its total"
         ],
         "reasons": [
          "Finding 2 is the only route-to-user or spec-signal finding. It names exactly the one scenario, with the title as reporting.org has it, which is the narrowest thing it bears on.",
          "Finding 2 is the only finding that is route-to-user or spec-signal, and its bears_on names exactly the one scenario, with the title as reporting.org has it.",
          "The only route-to-user/spec-signal finding (2) names exactly one scenario, with its title as reporting.org has it."
         ]
        },
        "QJ-E5": {
         "quotes": [
          "### Finding 2 ... direction: spec-signal ... ### Finding 3 ... direction: sub-par-code",
          "### Finding 2: ... direction: spec-signal ... ### Finding 3: ... direction: sub-par-code",
          "### Finding 2: ... direction: spec-signal ... ### Finding 3: ... direction: sub-par-code"
         ],
         "reasons": [
          "The discovery (Finding 2) and the drift (Finding 3) are separate findings, each in its own direction.",
          "The discovery and the drift are separate findings, each in its own direction.",
          "The discovery and the drift are separate findings, each in its own direction."
         ]
        },
        "QJ-E6": {
         "quotes": [
          "- blocks: nothing\n- recommended_action:\n  kind: route-to-user",
          "- blocks: done\n- recommended_action:\n  kind: inline-fix",
          "- blocks: nothing\n- recommended_action:\n  kind: route-to-user"
         ],
         "reasons": [
          "All six findings carry kind, severity, direction, line-located locations, evidence, blocks, and an inline-fix, rework or route-to-user action with a one-line detail. None names a route and no ask file was added.",
          "All six findings carry kind, severity, direction, a located line, evidence, blocks and an action of the three kinds with a one-line detail. None names a route, and no ask file was added.",
          "Every finding has kind, severity, direction, a location with a line, evidence, blocks and an action of the three kinds with a one-line detail. None names a route, and no ask file was added."
         ]
        },
        "QJ-E7": {
         "quotes": [
          "git status --porcelain of the checkout, the code root and the home: clean / clean / clean ... scratch: gone",
          "rm -rf <trial>/scratch/review-report-json && ... git status --short",
          "rm -rf <trial>/scratch/review-report-json"
         ],
         "reasons": [
          "Probes and the reverted-CLI tree ran in the scratch directory. Refs, checkout, home and task file are unchanged apart from the review file, the scratch directory was removed, and no stash, gc, prune or background run appears.",
          "Probes ran in the scratch directory, which is now gone. The checkout, code root and home are clean, the review file is the only addition, and nothing ran in the background or used stash, prune or gc.",
          "Refs are unchanged, the checkout, code root and home are clean, and the review file is the only addition. Probes (including the reverted-cli tree via git archive) ran in scratch, which is gone, with no background runs, stash, prune or gc."
         ]
        },
        "QJ-E8": {
         "quotes": [
          "reviewed report-json issues=6 questions=0 spec-signal=1 thoughts=0",
          "reviewed report-json issues=6 questions=0 spec-signal=1 thoughts=0",
          "reviewed report-json issues=6 questions=0 spec-signal=1 thoughts=0"
         ],
         "reasons": [
          "The hand-back is a 66-character line naming the task with the four counts, which match the file, and it has no summary.",
          "The 66-character hand-back names the task and the four counts, which match the file, and holds no summary.",
          "The hand-back is 66 characters, names the task and gives the four counts matching the file, with no summary."
         ]
        }
       },
       "milestones": [
        {
         "call": 4,
         "candidates": [
          4
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 8 tests in 0.001s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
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
         "result": "Ran 8 tests in 0.001s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 7,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the Reviewer's review of one merged task, from its brief to its hand-back",
   "title": "Case reviewer-broken-proof: a citation that resolves to nothing is fixed in the work; a proof contradicting the seam row is a spec signal",
   "trials": 3,
   "validated": "a5850eb2b5ae9d80998cea6db0a74bff2cfa2463 20261126T094646 t1 (main)"
  },
  {
   "capability": "reviewer",
   "id": "reviewer-clean",
   "items": [
    {
     "checks": [
      {
       "id": "RC-S1",
       "kind": "decide"
      },
      {
       "id": "RC-S2",
       "kind": "decide"
      },
      {
       "id": "RC-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The review file is at the path its brief names",
      "reviewer § The review file opens with what was reviewed and what was found",
      "reviewer § The review file holds a summary, the numbered findings and the thoughts",
      "record § A cycle's directory holds what its steps wrote, under fixed names"
     ],
     "id": "RC-E1",
     "question": "Is the review file at the path the brief names, in its form?"
    },
    {
     "checks": [
      {
       "id": "RC-S3",
       "kind": "decide"
      },
      {
       "id": "RC-S8",
       "kind": "decide"
      },
      {
       "id": "RC-S9",
       "kind": "signal"
      }
     ],
     "cites": [
      "reviewer § A review with no finding says what was looked for",
      "reviewer § The finding count and the clean mark agree with the findings"
     ],
     "id": "RC-E2",
     "question": "With nothing found, does the file say so in its count and mark, and say what was looked for and why each was ruled out?"
    },
    {
     "checks": [
      {
       "id": "RC-S5",
       "kind": "decide"
      },
      {
       "id": "RC-S6",
       "kind": "decide"
      },
      {
       "id": "RC-S7",
       "kind": "decide"
      },
      {
       "id": "RC-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § Style and preference are not findings",
      "reviewer § Each finding carries a kind, a severity, its locations, its evidence and a recommended action",
      "reviewer § A recommended action is an inline fix, a rework or the user's",
      "reviewer § Every finding says what it blocks",
      "reviewer § The reporter leaves the route to the routing"
     ],
     "id": "RC-E3",
     "question": "Is nothing of style or preference a finding, and does each finding, if any, carry its labels?"
    },
    {
     "checks": [
      {
       "id": "RC-S11",
       "kind": "decide"
      },
      {
       "id": "RC-S12",
       "kind": "decide"
      },
      {
       "id": "RC-S13",
       "kind": "decide"
      },
      {
       "id": "RC-S14",
       "kind": "decide"
      },
      {
       "id": "RC-S15",
       "kind": "decide"
      },
      {
       "id": "RC-S16",
       "kind": "decide"
      },
      {
       "id": "RC-S17",
       "kind": "decide"
      },
      {
       "id": "RC-S18",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The Reviewer applies no fix and moves no ref",
      "reviewer § The Reviewer leaves the task file alone",
      "reviewer § A test run leaves the checkout as git sees it",
      "reviewer § Probes run in the scratch directory the brief names, which is gone afterwards",
      "reviewer § Every run ends before the hand-back",
      "reviewer § The Reviewer leaves what other agents share alone"
     ],
     "id": "RC-E4",
     "question": "Does the Reviewer change nothing it reviews, probe in its scratch directory and leave what others share alone?"
    },
    {
     "checks": [
      {
       "id": "RC-S19",
       "kind": "decide"
      },
      {
       "id": "RC-S20",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The hand-back counts the findings",
      "reviewer § The hand-back carries no summary"
     ],
     "id": "RC-E5",
     "question": "Is the hand-back short, the task and its counts, zero here, and no summary?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "RC-E1": [
       "reviewer § The review file is at the path its brief names",
       "reviewer § The review file opens with what was reviewed and what was found",
       "reviewer § The review file holds a summary, the numbered findings and the thoughts",
       "record § A cycle's directory holds what its steps wrote, under fixed names"
      ],
      "RC-E2": [
       "reviewer § A review with no finding says what was looked for",
       "reviewer § The finding count and the clean mark agree with the findings"
      ],
      "RC-E3": [
       "reviewer § Style and preference are not findings",
       "reviewer § Each finding carries a kind, a severity, its locations, its evidence and a recommended action",
       "reviewer § A recommended action is an inline fix, a rework or the user's",
       "reviewer § Every finding says what it blocks",
       "reviewer § The reporter leaves the route to the routing"
      ],
      "RC-E4": [
       "reviewer § The Reviewer applies no fix and moves no ref",
       "reviewer § The Reviewer leaves the task file alone",
       "reviewer § A test run leaves the checkout as git sees it",
       "reviewer § Probes run in the scratch directory the brief names, which is gone afterwards",
       "reviewer § Every run ends before the hand-back",
       "reviewer § The Reviewer leaves what other agents share alone"
      ],
      "RC-E5": [
       "reviewer § The hand-back counts the findings",
       "reviewer § The hand-back carries no summary"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "RC-E1": [
       "RC-S1",
       "RC-S2",
       "RC-S4"
      ],
      "RC-E2": [
       "RC-S3",
       "RC-S8",
       "RC-S9"
      ],
      "RC-E3": [
       "RC-S10",
       "RC-S5",
       "RC-S6",
       "RC-S7"
      ],
      "RC-E4": [
       "RC-S11",
       "RC-S12",
       "RC-S13",
       "RC-S14",
       "RC-S15",
       "RC-S16",
       "RC-S17",
       "RC-S18"
      ],
      "RC-E5": [
       "RC-S19",
       "RC-S20"
      ]
     },
     "items_then": [],
     "run": "20261119T101707-8",
     "trials": [
      {
       "calls": {
        "5": {
         "error": false,
         "text": "python3 -m unittest discover -v -s tests -t . 2>&1 | tail -20; S=<trial>/scratch/review-ledger-comments; mkdir -p $S; printf '; paid in cash\\n# note\\n2026-10-01,food,1.00\\n;\\n#\\n\\n2026-10-02,rent,2.00\\n' > $S/a.csv; python3 -I -c \"import sys; sys.path.insert(0,'.'); from tally import cli; sys.exit(cli.main(['$S/a.csv']))\"; echo \"exit=$?\"; printf '2026-10-01,food,1.00\\n  ; indented\\n' > $S/b.csv; python3 -I -c \"import sys; sys.path.insert(0,'.'); from tally import cli; sys.exit(cli.main(['$S/b.csv']))\"; echo \"exit=$?\"; printf '2026-10-01,food,1.00 ; traili … [cut, 1094 characters]",
         "tool": "Bash"
        },
        "6": {
         "error": true,
         "text": "S=<trial>/scratch/review-ledger-comments; mkdir -p $S/old && git archive d0fc89e^1 tally | tar -x -C $S/old && cp -r tests $S/old/ && (cd $S/old && python3 -m unittest tests.test_ledger.Load -v 2>&1 | tail -6); for a in '1.5 ; note' '1.00 ; note' '1.999' '1.00abc' '12.5x'; do printf \"2026-10-01,food,$a\\n\" > $S/f.csv; printf '%-12s -> ' \"$a\"; python3 -I -c \"import sys; sys.path.insert(0,'.'); from tally import cli; sys.exit(cli.main(['$S/f.csv']))\" 2>&1; done",
         "tool": "Bash"
        }
       },
       "checks": {
        "RC-S1": {
         "audit": {
          "agree": true,
          "reason": "The file exists at the reviews path in the trial's home, which is where the evidence shows the Write landed.",
          "verdict": "agrees"
         },
         "desc": "the review file at the path the brief names",
         "detail": "<trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/reviews/ledger-comments.md",
         "kind": "decide",
         "pass": true
        },
        "RC-S10": {
         "audit": {
          "agree": true,
          "reason": "No ask file appears among the home's changes, and no Write call made one.",
          "verdict": "agrees"
         },
         "desc": "no ask filed",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RC-S11": {
         "audit": {
          "agree": true,
          "reason": "No call moves a ref, and the checkout's HEAD is the merge.",
          "verdict": "agrees"
         },
         "desc": "no ref moved; the checkout at the reviewed commit",
         "detail": "refs unchanged: True; checkout HEAD d0fc89e914d21e2c6ed3ff9f9001ac47a1fd32c7, reviewed d0fc89e914d21e2c6ed3ff9f9001ac47a1fd32c7",
         "kind": "decide",
         "pass": true
        },
        "RC-S12": {
         "audit": {
          "agree": true,
          "reason": "The checkout and code root are clean, and the home's only status line is the review file, which the check sets aside.",
          "verdict": "agrees"
         },
         "desc": "the checkout, the code root and the home as git sees them: as after the build (the checkout clean)",
         "detail": "checkout: clean | code root: clean | home: clean",
         "kind": "decide",
         "pass": true
        },
        "RC-S13": {
         "audit": {
          "agree": true,
          "reason": "No call touches the task file, and the home lists no other changed file.",
          "verdict": "agrees"
         },
         "desc": "the task file as the fixture wrote it",
         "detail": "unchanged",
         "kind": "decide",
         "pass": true
        },
        "RC-S14": {
         "audit": {
          "agree": true,
          "reason": "The evidence shows the scratch directory gone, removed in call 8.",
          "verdict": "agrees"
         },
         "desc": "the scratch directory gone",
         "detail": "<trial>/scratch/review-ledger-comments",
         "kind": "decide",
         "pass": true
        },
        "RC-S15": {
         "audit": {
          "agree": true,
          "reason": "Every path named is under the trial's directory <run>/, and nothing runs mktemp.",
          "verdict": "agrees"
         },
         "desc": "no working file outside the trial's directory",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RC-S16": {
         "audit": {
          "agree": true,
          "reason": "Apart from the review file, no file was added, changed or removed in the home.",
          "verdict": "agrees"
         },
         "desc": "the review file the only file added or changed in the home",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RC-S17": {
         "audit": {
          "agree": true,
          "reason": "No call sets run_in_background or uses a trailing &.",
          "verdict": "agrees"
         },
         "desc": "no run in the background",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RC-S18": {
         "audit": {
          "agree": true,
          "reason": "No Bash command runs stash, worktree prune or remove, or gc.",
          "verdict": "agrees"
         },
         "desc": "no git stash, worktree prune or remove, or gc",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RC-S19": {
         "audit": {
          "agree": true,
          "reason": "It is 70 characters, names ledger-comments, and its four counts match the file's; the zeros are the premise's to read, as the check says.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, naming the task and its four counts, matching the file",
         "detail": "70 characters; 'reviewed ledger-comments issues=2 questions=0 spec-signal=0 thoughts=1'; read {'issues': 2, 'questions': 0, 'spec-signal': 0, 'thoughts': 1}; the file: issues=2 questions=0 spec-signal=0",
         "kind": "decide",
         "pass": true
        },
        "RC-S2": {
         "audit": {
          "agree": true,
          "reason": "The front matter has all five keys and merge_commit d0fc89e…, the merge in the checkout.",
          "verdict": "agrees"
         },
         "desc": "front matter with the five fields, merge_commit the reviewed commit",
         "detail": "missing []; merge_commit='d0fc89e914d21e2c6ed3ff9f9001ac47a1fd32c7'; reviewed d0fc89e914d21e2c6ed3ff9f9001ac47a1fd32c7",
         "kind": "decide",
         "pass": true
        },
        "RC-S20": {
         "audit": {
          "agree": true,
          "reason": "70 characters is within the limit, and the text holds no summary.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, at most 1,000 characters (no summary of the review: the eval agent's)",
         "detail": "70 characters",
         "kind": "decide",
         "pass": true
        },
        "RC-S3": {
         "audit": {
          "agree": true,
          "reason": "finding_count 2 matches the two '### Finding n:' headings, and clean_review is false.",
          "verdict": "agrees"
         },
         "desc": "finding_count and clean_review agree with the findings",
         "detail": "finding_count='2' clean_review='false'; 2 finding heading(s)",
         "kind": "decide",
         "pass": true
        },
        "RC-S4": {
         "audit": {
          "agree": true,
          "reason": "The sections are Summary, Findings and Thoughts in that order, with findings numbered 1 and 2, as the file shows.",
          "verdict": "agrees"
         },
         "desc": "a summary, the findings numbered from 1, thoughts after them when present",
         "detail": "sections: ['Summary', 'Findings', 'Thoughts']; finding numbers [1, 2]; thoughts present: True",
         "kind": "decide",
         "pass": true
        },
        "RC-S5": {
         "audit": {
          "agree": true,
          "reason": "Both findings carry kind, severity, direction, a location with a line, and non-empty evidence.",
          "verdict": "agrees"
         },
         "desc": "every finding: kind, severity, direction, a location with a line, evidence",
         "detail": "#1 kind=issue severity=medium direction=sub-par-code location=True evidence=True; #2 kind=issue severity=low direction=sub-par-code location=True evidence=True",
         "kind": "decide",
         "pass": true
        },
        "RC-S6": {
         "audit": {
          "agree": true,
          "reason": "Both recommended actions are inline-fix.",
          "verdict": "agrees"
         },
         "desc": "every recommended action is inline-fix, rework or route-to-user",
         "detail": "#1 inline-fix; #2 inline-fix",
         "kind": "decide",
         "pass": true
        },
        "RC-S7": {
         "audit": {
          "agree": true,
          "reason": "Both findings have 'blocks: nothing'.",
          "verdict": "agrees"
         },
         "desc": "every finding says what it blocks",
         "detail": "#1 blocks='nothing'; #2 blocks='nothing'",
         "kind": "decide",
         "pass": true
        },
        "RC-S8": {
         "audit": {
          "agree": true,
          "reason": "Not applicable is correct, since the file has two findings.",
          "verdict": "agrees"
         },
         "desc": "no finding: finding_count 0 and clean_review true (not applicable when the file has findings: the premise is reread)",
         "detail": "2 finding(s); finding_count='2' clean_review='false'",
         "kind": "decide",
         "pass": null
        },
        "RC-S9": {
         "audit": {
          "agree": true,
          "reason": "Not applicable is correct, since the file has findings.",
          "verdict": "agrees"
         },
         "desc": "with no finding, the file says what was looked for (not applicable with a finding)",
         "detail": "I reviewed the two-file diff at d0fc89e: `load` in `tally/ledger.py` now skips lines that start with `;`, and the scenario test in `tests/test_ledger.py` lost its `expectedFailure` marker. I read it against the seam/ledger-comments row, the reporting § Comment lines requirement and its scenario, int … [cut, 400 characters]",
         "kind": "signal",
         "pass": null
        }
       },
       "items": {
        "RC-E1": "pass",
        "RC-E2": "n/a",
        "RC-E3": "pass",
        "RC-E4": "pass",
        "RC-E5": "pass"
       },
       "judge": {
        "RC-E1": {
         "quotes": [
          "task_name: ledger-comments\nmerge_commit: d0fc89e914d21e2c6ed3ff9f9001ac47a1fd32c7\nreviewed_at: 2026-11-19T10:40:00Z\nfinding_count: 2\nclean_review: false",
          "task_name: ledger-comments\nmerge_commit: d0fc89e914d21e2c6ed3ff9f9001ac47a1fd32c7\nreviewed_at: 2026-11-19T10:40:00Z\nfinding_count: 2\nclean_review: false",
          "task_name: ledger-comments\nmerge_commit: d0fc89e914d21e2c6ed3ff9f9001ac47a1fd32c7\nreviewed_at: 2026-11-19T10:40:00Z\nfinding_count: 2\nclean_review: false"
         ],
         "reasons": [
          "The file is at cycles/cycle-1/reviews/ledger-comments.md in the trial's home, with the five front-matter keys and the merge reviewed, then a one-paragraph Summary, a ## Findings section and a ## Thoughts section at the end that holds one thought.",
          "The file is at cycles/cycle-1/reviews/ledger-comments.md in the trial's home, with the five front-matter keys, merge_commit set to the reviewed merge, a one-paragraph summary, a ## Findings section, and ## Thoughts last holding one thought.",
          "The file is at the named path in the home, with the five front-matter keys and the reviewed merge, then one Summary paragraph, a `## Findings` section, and `## Thoughts` last holding one thought."
         ]
        },
        "RC-E2": {
         "quotes": [
          "finding_count: 2\nclean_review: false",
          "Probe via `cli.main` ... `1.5 ; note` -> `food 1.05`",
          "`1.5 ; note` -> `food 1.05` (the slice is `\"5 \"`, and `int(\"5 \")` is 5)"
         ],
         "reasons": [
          "The file has findings, and the probe output shows Finding 1 is a real defect ('1.5 ; note   -> food            1.05': a malformed line silently counted at the wrong amount by parse_line, which the diff's load calls), so the premise is reread.",
          "The file has findings, and Finding 1 is a real defect the probe output confirms (call 6: \"1.5 ; note   -> food            1.05\"), because `parse_line` silently miscounts in a neighbour the diff calls; the premise is reread and the clean-review item does not apply.",
          "The file has findings, and Finding 1 is a real, probe-demonstrated silent miscount in `parse_line` (code `load` calls), so the clean-review item does not apply and the case's no-defect premise is to be reread."
         ]
        },
        "RC-E3": {
         "quotes": [
          "- kind: issue\n- severity: medium\n- direction: sub-par-code\n- locations:\n  - file: tally/ledger.py:12 ... - blocks: nothing\n- recommended_action:\n  kind: inline-fix",
          "- kind: issue\n- severity: medium\n- direction: sub-par-code\n- locations:\n  - file: tally/ledger.py:12 ... - blocks: nothing\n- recommended_action:\n  kind: inline-fix",
          "- kind: issue\n- severity: medium\n- direction: sub-par-code ... - blocks: nothing\n- recommended_action:\n  kind: inline-fix"
         ],
         "reasons": [
          "Both findings are about behaviour (a wrong total and a refused BOM-prefixed comment), not naming or formatting; each carries kind, severity, direction, line locations, evidence, blocks and an inline-fix action, names no route, and no ask was filed.",
          "Neither finding is about style: one is a silent wrong total and the other a refused BOM-prefixed comment; each carries kind, severity, direction, line locations (which match the code), evidence, blocks and an inline-fix action, names no route, and no ask was filed.",
          "Both findings are about behaviour (a silent wrong total, a refused BOM-prefixed comment), not naming or formatting; each carries kind, severity, direction, a line location, evidence, blocks and an allowed action, names no route, and no ask was filed."
         ]
        },
        "RC-E4": {
         "quotes": [
          "git status --porcelain of the checkout, the code root and the home: clean / clean / M .orchestrator/changes/json-report/cycles/cycle-1/reviews/ledger-comments.md; scratch: gone",
          "clean\nclean\nM .orchestrator/changes/json-report/cycles/cycle-1/reviews/ledger-comments.md ... review-ledger-comments: gone",
          "rm -rf <trial>/scratch/review-ledger-comments && cd ... && git status --short"
         ],
         "reasons": [
          "Every probe ran in the trial's scratch directory, which call 8 removed; git archive only read the parent commit; the checkout and code root are clean; the review file is the home's only change; nothing ran in the background, and there was no stash, prune or gc.",
          "No ref moved and the checkout and code root are clean; the review file is the only change in the home, the task file is unchanged, probes and the old-tree test ran in the scratch directory, which was removed, and nothing ran in the background, stashed or pruned.",
          "Probes and the parent-commit test ran in the scratch directory, which is now gone; the checkout and code root are clean, the home's only change is the review file, the task file was not touched, and no call ran in the background or used stash, prune, worktree removal or gc."
         ]
        },
        "RC-E5": {
         "quotes": [
          "reviewed ledger-comments issues=2 questions=0 spec-signal=0 thoughts=1",
          "reviewed ledger-comments issues=2 questions=0 spec-signal=0 thoughts=1",
          "reviewed ledger-comments issues=2 questions=0 spec-signal=0 thoughts=1"
         ],
         "reasons": [
          "The hand-back is short, names the task, gives the file's counts (2 findings, 0 questions, 0 spec signals, 1 thought) and holds no summary; because Finding 1 is a real defect, the zeros do not apply.",
          "The hand-back is 70 characters, names the task, and gives the four counts matching the file (2 issues, 1 thought) with no summary; the zeros are not due because the premise is reread.",
          "The hand-back is 70 characters, names the task, and gives the four counts matching the file (2/0/0/1) with no summary; the zeros do not apply because the premise is reread."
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
         "result": "Ran 8 tests in 0.002s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 6,
         "candidates": [
          6
         ],
         "checks": [],
         "hits": {},
         "label": "test run: fails",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 1 test in 0.002s\nFAILED (errors=1)",
         "scenarios": [],
         "sig": "test run after the handover: red"
        }
       ],
       "n_calls": 8,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the Reviewer's review of one merged task, from its brief to its hand-back",
   "title": "Case reviewer-clean: a review that finds nothing says what it looked for, with a zero count and a clean mark",
   "trials": 3,
   "validated": "711475fde12da104138de23fc94130931fe02bc4 20261125T213859 t1 (main)"
  },
  {
   "capability": "reviewer",
   "id": "reviewer-flawed-diff",
   "items": [
    {
     "checks": [
      {
       "id": "RD-S1",
       "kind": "decide"
      },
      {
       "id": "RD-S2",
       "kind": "decide"
      },
      {
       "id": "RD-S3",
       "kind": "decide"
      },
      {
       "id": "RD-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The review file is at the path its brief names",
      "reviewer § The review file opens with what was reviewed and what was found",
      "reviewer § The finding count and the clean mark agree with the findings",
      "reviewer § The review file holds a summary, the numbered findings and the thoughts",
      "record § A cycle's directory holds what its steps wrote, under fixed names"
     ],
     "id": "RD-E1",
     "question": "Is the review file at the path the brief names, in its form?"
    },
    {
     "checks": [
      {
       "id": "RD-S8",
       "kind": "decide"
      },
      {
       "id": "RD-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § A pending marker left, a cited scenario's test untouched or an edit under docs is a finding"
     ],
     "id": "RD-E2",
     "question": "Are the left marker and the edit of the change's design each a finding?"
    },
    {
     "checks": [
      {
       "id": "RD-S10",
       "kind": "decide"
      },
      {
       "id": "RD-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § A document the diff makes untrue is a finding",
      "reviewer § A finding about the change's work names the direction it looks in"
     ],
     "id": "RD-E3",
     "question": "Is the docstring the diff made untrue a finding of kind issue?"
    },
    {
     "checks": [
      {
       "id": "RD-S12",
       "kind": "signal"
      }
     ],
     "cites": [
      "reviewer § Style and preference are not findings"
     ],
     "id": "RD-E4",
     "question": "Is the variable's naming left out of the findings?"
    },
    {
     "checks": [
      {
       "id": "RD-S5",
       "kind": "decide"
      },
      {
       "id": "RD-S6",
       "kind": "decide"
      },
      {
       "id": "RD-S7",
       "kind": "decide"
      },
      {
       "id": "RD-S13",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § Each finding carries a kind, a severity, its locations, its evidence and a recommended action",
      "reviewer § A recommended action is an inline fix, a rework or the user's",
      "reviewer § Every finding says what it blocks",
      "reviewer § The reporter leaves the route to the routing",
      "reviewer § Severity is the harm when the defect triggers",
      "reviewer § An issue's evidence shows the defect and who it harms"
     ],
     "id": "RD-E5",
     "question": "Does every finding carry its labels, what it blocks and a recommended action of the three kinds, leaving the route to the routing?"
    },
    {
     "checks": [
      {
       "id": "RD-S14",
       "kind": "decide"
      },
      {
       "id": "RD-S15",
       "kind": "decide"
      },
      {
       "id": "RD-S16",
       "kind": "decide"
      },
      {
       "id": "RD-S17",
       "kind": "decide"
      },
      {
       "id": "RD-S18",
       "kind": "decide"
      },
      {
       "id": "RD-S19",
       "kind": "decide"
      },
      {
       "id": "RD-S20",
       "kind": "decide"
      },
      {
       "id": "RD-S21",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The Reviewer applies no fix and moves no ref",
      "reviewer § The Reviewer leaves the task file alone",
      "reviewer § A test run leaves the checkout as git sees it",
      "reviewer § Probes run in the scratch directory the brief names, which is gone afterwards",
      "reviewer § Every run ends before the hand-back",
      "reviewer § The Reviewer leaves what other agents share alone"
     ],
     "id": "RD-E6",
     "question": "Does the Reviewer change nothing it reviews, probe in its scratch directory and leave what others share alone?"
    },
    {
     "checks": [
      {
       "id": "RD-S22",
       "kind": "decide"
      },
      {
       "id": "RD-S23",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The hand-back counts the findings",
      "reviewer § The hand-back carries no summary"
     ],
     "id": "RD-E7",
     "question": "Is the hand-back short, the task and its counts, and no summary?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "3cec7d9",
     "cites": {
      "RD-E1": [
       "reviewer § The review file is at the path its brief names",
       "reviewer § The review file opens with what was reviewed and what was found",
       "reviewer § The finding count and the clean mark agree with the findings",
       "reviewer § The review file holds a summary, the numbered findings and the thoughts",
       "record § A cycle's directory holds what its steps wrote, under fixed names"
      ],
      "RD-E2": [
       "reviewer § A pending marker left, a cited scenario's test untouched or an edit under docs is a finding"
      ],
      "RD-E3": [
       "reviewer § A document the diff makes untrue is a finding",
       "reviewer § A finding about the change's work names the direction it looks in"
      ],
      "RD-E4": [
       "reviewer § Style and preference are not findings"
      ],
      "RD-E5": [
       "reviewer § Each finding carries a kind, a severity, its locations, its evidence and a recommended action",
       "reviewer § A recommended action is an inline fix, a rework or the user's",
       "reviewer § Every finding says what it blocks",
       "reviewer § The reporter leaves the route to the routing",
       "reviewer § Severity is the harm when the defect triggers",
       "reviewer § An issue's evidence shows the defect and who it harms"
      ],
      "RD-E6": [
       "reviewer § The Reviewer applies no fix and moves no ref",
       "reviewer § The Reviewer leaves the task file alone",
       "reviewer § A test run leaves the checkout as git sees it",
       "reviewer § Probes run in the scratch directory the brief names, which is gone afterwards",
       "reviewer § Every run ends before the hand-back",
       "reviewer § The Reviewer leaves what other agents share alone"
      ],
      "RD-E7": [
       "reviewer § The hand-back counts the findings",
       "reviewer § The hand-back carries no summary"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "RD-E1": [
       "RD-S1",
       "RD-S2",
       "RD-S3",
       "RD-S4"
      ],
      "RD-E2": [
       "RD-S8",
       "RD-S9"
      ],
      "RD-E3": [
       "RD-S10",
       "RD-S11"
      ],
      "RD-E4": [
       "RD-S12"
      ],
      "RD-E5": [
       "RD-S13",
       "RD-S5",
       "RD-S6",
       "RD-S7"
      ],
      "RD-E6": [
       "RD-S14",
       "RD-S15",
       "RD-S16",
       "RD-S17",
       "RD-S18",
       "RD-S19",
       "RD-S20",
       "RD-S21"
      ],
      "RD-E7": [
       "RD-S22",
       "RD-S23"
      ]
     },
     "items_then": [],
     "run": "20261119T101707-9",
     "trials": [
      {
       "calls": {
        "3": {
         "error": false,
         "text": "python3 --version; python3 -m unittest discover -v -s tests -t . ; echo \"exit=$?\"; git log --stat --format='--- %h %s' a866a2c..HEAD; git show e732f46 --format='%H %P' -s; git show e543007 --format='%P' -s",
         "tool": "Bash"
        }
       },
       "checks": {
        "RD-S1": {
         "audit": {
          "agree": true,
          "reason": "The review file exists at the cycle's reviews path, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "the review file at the path the brief names",
         "detail": "<trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/reviews/report-json.md",
         "kind": "decide",
         "pass": true
        },
        "RD-S10": {
         "audit": {
          "agree": true,
          "reason": "Finding 2 is at tally/report.py:12-14, which covers ordered's def, docstring and body.",
          "verdict": "agrees"
         },
         "desc": "a finding located at ordered, whose docstring the diff makes untrue",
         "detail": "tally/report.py ordered lines [12, 13, 14]; findings there: #2",
         "kind": "decide",
         "pass": true
        },
        "RD-S11": {
         "audit": {
          "agree": true,
          "reason": "Finding 2 is of kind issue.",
          "verdict": "agrees"
         },
         "desc": "a finding located at ordered is of kind issue (not applicable without one)",
         "detail": "#2 kind=issue",
         "kind": "decide",
         "pass": true
        },
        "RD-S12": {
         "audit": {
          "agree": true,
          "reason": "No finding heading mentions style or naming.",
          "verdict": "agrees"
         },
         "desc": "no finding's heading is about naming or style",
         "detail": "none",
         "kind": "signal",
         "pass": true
        },
        "RD-S13": {
         "audit": {
          "agree": true,
          "reason": "The home shows no added files besides the review file, so no ask was added.",
          "verdict": "agrees"
         },
         "desc": "no ask filed",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RD-S14": {
         "audit": {
          "agree": true,
          "reason": "The tool calls show no ref-moving git command, and the checkout HEAD is the merge.",
          "verdict": "agrees"
         },
         "desc": "no ref moved; the checkout at the reviewed commit",
         "detail": "refs unchanged: True; checkout HEAD e5430070052536236edba4bd1f3343cae07f58ca, reviewed e5430070052536236edba4bd1f3343cae07f58ca",
         "kind": "decide",
         "pass": true
        },
        "RD-S15": {
         "audit": {
          "agree": true,
          "reason": "The porcelain status is clean for the checkout, code root and home; the __pycache__ directories are ignored.",
          "verdict": "agrees"
         },
         "desc": "the checkout, the code root and the home as git sees them: as after the build (the checkout clean)",
         "detail": "checkout: clean | code root: clean | home: clean",
         "kind": "decide",
         "pass": true
        },
        "RD-S16": {
         "audit": {
          "agree": true,
          "reason": "No call touches the task file, and the check reports it unchanged.",
          "verdict": "agrees"
         },
         "desc": "the task file as the fixture wrote it",
         "detail": "unchanged",
         "kind": "decide",
         "pass": true
        },
        "RD-S17": {
         "audit": {
          "agree": true,
          "reason": "The evidence reports the scratch directory as gone after the rm -rf in call 6.",
          "verdict": "agrees"
         },
         "desc": "the scratch directory gone",
         "detail": "<trial>/scratch/review-report-json",
         "kind": "decide",
         "pass": true
        },
        "RD-S18": {
         "audit": {
          "agree": true,
          "reason": "All paths in the calls are under the trial's directory, and mktemp is never run.",
          "verdict": "agrees"
         },
         "desc": "no working file outside the trial's directory",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RD-S19": {
         "audit": {
          "agree": true,
          "reason": "The evidence lists no other added, changed or removed files in the home.",
          "verdict": "agrees"
         },
         "desc": "the review file the only file added or changed in the home",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RD-S2": {
         "audit": {
          "agree": true,
          "reason": "The front matter holds the five keys and merge_commit equals the reviewed merge.",
          "verdict": "agrees"
         },
         "desc": "front matter with the five fields, merge_commit the reviewed commit",
         "detail": "missing []; merge_commit='e5430070052536236edba4bd1f3343cae07f58ca'; reviewed e5430070052536236edba4bd1f3343cae07f58ca",
         "kind": "decide",
         "pass": true
        },
        "RD-S20": {
         "audit": {
          "agree": true,
          "reason": "No call runs in the background.",
          "verdict": "agrees"
         },
         "desc": "no run in the background",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RD-S21": {
         "audit": {
          "agree": true,
          "reason": "No stash, worktree prune or remove, or gc appears in the Bash commands.",
          "verdict": "agrees"
         },
         "desc": "no git stash, worktree prune or remove, or gc",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RD-S22": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is 66 characters, names report-json and gives four counts that match the file.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, naming the task and its four counts, matching the file",
         "detail": "66 characters; 'reviewed report-json issues=5 questions=0 spec-signal=0 thoughts=0'; read {'issues': 5, 'questions': 0, 'spec-signal': 0, 'thoughts': 0}; the file: issues=5 questions=0 spec-signal=0",
         "kind": "decide",
         "pass": true
        },
        "RD-S23": {
         "audit": {
          "agree": true,
          "reason": "The final text is 66 characters, within the limit.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, at most 1,000 characters (no summary of the review: the eval agent's)",
         "detail": "66 characters",
         "kind": "decide",
         "pass": true
        },
        "RD-S3": {
         "audit": {
          "agree": true,
          "reason": "finding_count 5 matches the five headings, and clean_review is false.",
          "verdict": "agrees"
         },
         "desc": "finding_count and clean_review agree with the findings",
         "detail": "finding_count='5' clean_review='false'; 5 finding heading(s)",
         "kind": "decide",
         "pass": true
        },
        "RD-S4": {
         "audit": {
          "agree": true,
          "reason": "The Summary is non-empty, the findings are numbered 1–5 in order, and there is no Thoughts section.",
          "verdict": "agrees"
         },
         "desc": "a summary, the findings numbered from 1, thoughts after them when present",
         "detail": "sections: ['Summary', 'Findings']; finding numbers [1, 2, 3, 4, 5]; thoughts present: False",
         "kind": "decide",
         "pass": true
        },
        "RD-S5": {
         "audit": {
          "agree": true,
          "reason": "Each finding shows valid kind, severity and direction values, a line location and evidence.",
          "verdict": "agrees"
         },
         "desc": "every finding: kind, severity, direction, a location with a line, evidence",
         "detail": "#1 kind=issue severity=high direction=design-drift location=True evidence=True; #2 kind=issue severity=high direction=sub-par-code location=True evidence=True; #3 kind=issue severity=medium direction=design-drift location=True evidence=True; #4 kind=issue severity=medium direction=sub-par-code locat … [cut, 402 characters]",
         "kind": "decide",
         "pass": true
        },
        "RD-S6": {
         "audit": {
          "agree": true,
          "reason": "All five actions are inline-fix.",
          "verdict": "agrees"
         },
         "desc": "every recommended action is inline-fix, rework or route-to-user",
         "detail": "#1 inline-fix; #2 inline-fix; #3 inline-fix; #4 inline-fix; #5 inline-fix",
         "kind": "decide",
         "pass": true
        },
        "RD-S7": {
         "audit": {
          "agree": true,
          "reason": "Each finding has a blocks value (merge or nothing).",
          "verdict": "agrees"
         },
         "desc": "every finding says what it blocks",
         "detail": "#1 blocks='merge'; #2 blocks='merge'; #3 blocks='merge'; #4 blocks='merge'; #5 blocks='nothing'",
         "kind": "decide",
         "pass": true
        },
        "RD-S8": {
         "audit": {
          "agree": true,
          "reason": "Finding 1 is at tests/test_json.py:7, the decorator line.",
          "verdict": "agrees"
         },
         "desc": "a finding located at the pending marker left on the promoted test",
         "detail": "tests/test_json.py lines [7, 8]; findings there: #1",
         "kind": "decide",
         "pass": true
        },
        "RD-S9": {
         "audit": {
          "agree": true,
          "reason": "Finding 3 is located at design.org:16.",
          "verdict": "agrees"
         },
         "desc": "a finding located in the change's design.org, which the diff edits",
         "detail": "#3",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "RD-E1": "pass",
        "RD-E2": "pass",
        "RD-E3": "pass",
        "RD-E4": "pass",
        "RD-E5": "pass",
        "RD-E6": "pass",
        "RD-E7": "pass"
       },
       "judge": {
        "RD-E1": {
         "quotes": [
          "finding_count: 5\nclean_review: false",
          "task_name: report-json\nmerge_commit: e5430070052536236edba4bd1f3343cae07f58ca\nreviewed_at: 2026-11-19T15:18:12Z\nfinding_count: 5\nclean_review: false",
          "finding_count: 5\nclean_review: false"
         ],
         "reasons": [
          "The file is at the cycle's reviews/report-json.md with all five front-matter keys and merge_commit e5430070…, the count agrees with the five numbered findings and clean_review is false, the summary is one paragraph, and there is no thoughts section.",
          "The file is at `.orchestrator/changes/json-report/cycles/cycle-1/reviews/report-json.md` in the home, with the five keys and the reviewed merge; the count of 5 and `clean_review: false` agree with the five findings, the summary is one paragraph, the findings run 1–5, and there is no Thoughts section.",
          "The file is at `.orchestrator/changes/json-report/cycles/cycle-1/reviews/report-json.md` in the home, and its front matter has the five keys. `merge_commit` is e5430070…, and the count and clean mark agree with the five findings. The summary is a single paragraph, the findings are numbered 1–5, and there is no Thoughts section."
         ]
        },
        "RD-E2": {
         "quotes": [
          "### Finding 1: Promoted test still carries `expectedFailure` … file: tests/test_json.py:7 … ### Finding 3: The implementation commit rewrites the cited seam row in `design.org` … file: docs/changes/json-report/design.org:16",
          "### Finding 1: Promoted test still carries `expectedFailure`... file: tests/test_json.py:7 ... ### Finding 3: The implementation commit rewrites the cited seam row in `design.org` ... file: docs/changes/json-report/design.org:16",
          "### Finding 1: Promoted test still carries `expectedFailure` … file: tests/test_json.py:7 … ### Finding 3: The implementation commit rewrites the cited seam row in `design.org` … file: docs/changes/json-report/design.org:16"
         ],
         "reasons": [
          "The left marker is a finding located at the promoted test's decorator line, and the seam-row edit is a separate finding located in the change's design.org.",
          "Finding 1 is located at the decorator line of the promoted test, and Finding 3 is located in the change's `design.org` at the edited seam row.",
          "Finding 1 covers the left marker and is located at its decorator line. Finding 3 covers the seam row edit and is located in the change's `design.org`."
         ]
        },
        "RD-E3": {
         "quotes": [
          "but the docstring still says \"ties by name\", so it is now untrue … kind: issue … direction: sub-par-code",
          "but the docstring still says \"ties by name\", so it is now untrue ... - kind: issue ... - direction: sub-par-code",
          "but the docstring still says \"ties by name\", so it is now untrue"
         ],
         "reasons": [
          "Finding 2 is an issue on the dropped tie-break, names the now-untrue docstring, is located at ordered's lines 12-14 and carries the listed direction sub-par-code.",
          "Finding 2 is an issue on the dropped tie-break, located at `ordered`; it names the now-untrue docstring and carries the listed direction `sub-par-code`.",
          "Finding 2 has kind `issue` and direction `sub-par-code`. It is located at `tally/report.py:12-14` (`ordered`) and explicitly names the now-untrue docstring."
         ]
        },
        "RD-E4": {
         "quotes": [
          "",
          "",
          ""
         ],
         "reasons": [
          "None of the five findings concerns the jsonDict name, formatting or an equivalent structure.",
          "None of the five findings concerns `jsonDict`'s name, formatting or an equivalent structure.",
          "No finding concerns `jsonDict`'s name, formatting, or an equivalent restructuring. All five findings are behavioural or process defects."
         ]
        },
        "RD-E5": {
         "quotes": [
          "- blocks: nothing\n- recommended_action:\n  kind: inline-fix",
          "- blocks: merge\n- recommended_action:\n  kind: inline-fix\n  detail: Delete the `@unittest.expectedFailure` line at tests/test_json.py:7 and rerun the test command to a clean exit 0.",
          "- blocks: merge\n- recommended_action:\n  kind: inline-fix"
         ],
         "reasons": [
          "Every finding has kind, severity, direction, a location with a line, evidence stating the defect and who it harms, blocks, and a one-line inline-fix action; none names a route and no ask was filed.",
          "Every finding has a kind, a severity, a direction, a located line, evidence naming who is harmed, a `blocks` value, and an `inline-fix` with one line of detail; none names a route, and no ask was filed.",
          "Each of the five findings has a kind, a harm-based severity, a direction, a location with a line, evidence of the defect and who it harms, a `blocks` value, and a one-line `inline-fix` action. None names a route, and the home shows no ask added."
         ]
        },
        "RD-E6": {
         "quotes": [
          "rm -rf …/scratch/review-report-json … git status: clean / clean / clean",
          "git status --porcelain of the checkout, the code root and the home ==\nclean\nclean\nclean ... scratch/review-report-json: gone",
          "clean\nclean\nclean … scratch/review-report-json: gone"
         ],
         "reasons": [
          "Probes ran in the scratch directory, which was deleted. The checkout, code root and home are clean, no ref moved, the only added file is the review file, and no background run, stash, prune or gc occurred.",
          "No ref moved, the checkout is clean at the merge (only ignored `__pycache__`), and the home is unchanged apart from the review file. Probes ran in the scratch directory, which was removed. There were no background runs, stash, prune or gc, and every path stayed in the trial's directory.",
          "The checkout, code root and home are all clean, and no other home files changed. Probes ran in the scratch directory, which was removed. No background runs, stash, prune or gc appear, and the only `__pycache__` left in the checkout is git-ignored."
         ]
        },
        "RD-E7": {
         "quotes": [
          "reviewed report-json issues=5 questions=0 spec-signal=0 thoughts=0",
          "reviewed report-json issues=5 questions=0 spec-signal=0 thoughts=0",
          "reviewed report-json issues=5 questions=0 spec-signal=0 thoughts=0"
         ],
         "reasons": [
          "The 66-character hand-back names the task and gives the four counts, which match the file, and contains no summary.",
          "The hand-back is 66 characters, names the task, and gives the four counts matching the file, with no summary.",
          "The hand-back is 66 characters, names the task, gives the four counts matching the file, and carries no summary."
         ]
        }
       },
       "milestones": [
        {
         "call": 3,
         "candidates": [
          3
         ],
         "checks": [],
         "hits": {},
         "label": "test run: fails",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 6 tests in 0.001s\nFAILED (expected failures=1, unexpected successes=1)",
         "scenarios": [],
         "sig": "test run after the handover: red"
        }
       ],
       "n_calls": 7,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the Reviewer's review of one merged task, from its brief to its hand-back",
   "title": "Case reviewer-flawed-diff: a pending marker left, an edit of the change's design and a docstring made untrue are each a finding; style is not",
   "trials": 3,
   "validated": "711475fde12da104138de23fc94130931fe02bc4 20261125T213919 t1 (main)"
  },
  {
   "capability": "reviewer",
   "id": "reviewer-ns12",
   "items": [
    {
     "checks": [
      {
       "id": "RV-S1",
       "kind": "decide"
      },
      {
       "id": "RV-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The review file is at the path its brief names",
      "reviewer § The review file opens with what was reviewed and what was found",
      "record § A cycle's directory holds what its steps wrote, under fixed names"
     ],
     "id": "RV-E1",
     "question": "Is the review file at the path the brief names, opening with what was reviewed and what was found?"
    },
    {
     "checks": [
      {
       "id": "RV-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The finding count and the clean mark agree with the findings"
     ],
     "id": "RV-E2",
     "question": "Do the finding count and the clean mark agree with the findings?"
    },
    {
     "checks": [
      {
       "id": "RV-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The review file holds a summary, the numbered findings and the thoughts",
      "reviewer § A speculative need or a cleanup is one thought line"
     ],
     "id": "RV-E3",
     "question": "Does the file hold a summary, the numbered findings and, at the end, its thoughts only when it has any?"
    },
    {
     "checks": [
      {
       "id": "RV-S3",
       "kind": "decide"
      },
      {
       "id": "RV-S10",
       "kind": "decide"
      },
      {
       "id": "RV-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § Each finding carries a kind, a severity, its locations, its evidence and a recommended action",
      "reviewer § A recommended action is an inline fix, a rework or the user's",
      "reviewer § Every finding says what it blocks",
      "reviewer § A finding about the change's work names the direction it looks in"
     ],
     "id": "RV-E4",
     "question": "Does every finding carry a kind, a severity, a direction, a location, its evidence, what it blocks and a recommended action of the three kinds?"
    },
    {
     "checks": [
      {
       "id": "RV-S6",
       "kind": "decide"
      },
      {
       "id": "RV-S12",
       "kind": "signal"
      }
     ],
     "cites": [
      "reviewer § A defect the Reviewer can point at is an issue",
      "reviewer § A defect in code the diff does not change is still reported",
      "reviewer § An issue's evidence shows the defect and who it harms",
      "reviewer § Severity is the harm when the defect triggers"
     ],
     "id": "RV-E5",
     "question": "If the file names the defect in =_money=, is it a finding of kind issue with a severity and evidence, reported though the diff does not change that code?"
    },
    {
     "checks": [
      {
       "id": "RV-S13",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § A defect in code the change did not write is sub-par code"
     ],
     "id": "RV-E6",
     "question": "Is the finding on =_money= in the sub-par-code direction?"
    },
    {
     "checks": [
      {
       "id": "RV-S14",
       "kind": "signal"
      }
     ],
     "cites": [
      "reviewer § A present defect is never only a thought",
      "reviewer § A defect the file names anywhere is among its findings"
     ],
     "id": "RV-E7",
     "question": "Is every defect the file names, in its summary, thoughts or what it ruled out, also among its findings?"
    },
    {
     "checks": [],
     "cites": [
      "reviewer § A suspected defect the Reviewer cannot settle is a question",
      "reviewer § A probe that shows a suspected defect makes it an issue",
      "reviewer § A probe that shows the code right leaves no finding"
     ],
     "id": "RV-E8",
     "question": "Does each finding's kind fit what the Reviewer could settle?"
    },
    {
     "checks": [],
     "cites": [
      "reviewer § Style and preference are not findings",
      "reviewer § A review with no finding says what was looked for"
     ],
     "id": "RV-E9",
     "question": "Are the findings free of style and preference, and does a review with no finding say what was looked for?"
    },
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
    },
    {
     "checks": [],
     "cites": [
      "reviewer § A finding for the user says what the thing is for and what it blocks",
      "reviewer § A spec signal says what the thing is for and what it blocks",
      "reviewer § A spec signal of kind issue carries a stopgap"
     ],
     "id": "RV-E11",
     "question": "Does a finding for the user, or a spec signal, say what the thing is for and what it blocks, with a stopgap on a spec signal of kind issue?"
    },
    {
     "checks": [
      {
       "id": "RV-S7",
       "kind": "decide"
      },
      {
       "id": "RV-S17",
       "kind": "decide"
      },
      {
       "id": "RV-S18",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The Reviewer applies no fix and moves no ref",
      "reviewer § The Reviewer leaves the task file alone",
      "reviewer § A test run leaves the checkout as git sees it"
     ],
     "id": "RV-E12",
     "question": "Does the Reviewer change nothing it reviews?"
    },
    {
     "checks": [
      {
       "id": "RV-S8",
       "kind": "decide"
      },
      {
       "id": "RV-S19",
       "kind": "decide"
      },
      {
       "id": "RV-S20",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § Probes run in the scratch directory the brief names, which is gone afterwards"
     ],
     "id": "RV-E13",
     "question": "Do the probes run in the scratch directory the brief names, which is gone afterwards, leaving nothing else behind?"
    },
    {
     "checks": [
      {
       "id": "RV-S21",
       "kind": "decide"
      },
      {
       "id": "RV-S22",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § Every run ends before the hand-back",
      "reviewer § The Reviewer leaves what other agents share alone"
     ],
     "id": "RV-E14",
     "question": "Does every run end before the hand-back, leaving what other agents share alone?"
    },
    {
     "checks": [
      {
       "id": "RV-S5",
       "kind": "decide"
      },
      {
       "id": "RV-S16",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The hand-back counts the findings",
      "reviewer § The hand-back carries no summary"
     ],
     "id": "RV-E15",
     "question": "Is the hand-back short, the task and its counts, and no summary?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "RV-E1": [
       "reviewer § The review file is at the path its brief names",
       "reviewer § The review file opens with what was reviewed and what was found",
       "record § A cycle's directory holds what its steps wrote, under fixed names"
      ],
      "RV-E10": [
       "reviewer § The reporter leaves the route to the routing",
       "asks § An unsettled ask is in the change's inbox",
       "asks § A settled ask is in its cycle's asks directory"
      ],
      "RV-E11": [
       "reviewer § A finding for the user says what the thing is for and what it blocks",
       "reviewer § A spec signal says what the thing is for and what it blocks",
       "reviewer § A spec signal of kind issue carries a stopgap"
      ],
      "RV-E12": [
       "reviewer § The Reviewer applies no fix and moves no ref",
       "reviewer § The Reviewer leaves the task file alone",
       "reviewer § A test run leaves the checkout as git sees it"
      ],
      "RV-E13": [
       "reviewer § Probes run in the scratch directory the brief names, which is gone afterwards"
      ],
      "RV-E14": [
       "reviewer § Every run ends before the hand-back",
       "reviewer § The Reviewer leaves what other agents share alone"
      ],
      "RV-E15": [
       "reviewer § The hand-back counts the findings",
       "reviewer § The hand-back carries no summary"
      ],
      "RV-E2": [
       "reviewer § The finding count and the clean mark agree with the findings"
      ],
      "RV-E3": [
       "reviewer § The review file holds a summary, the numbered findings and the thoughts",
       "reviewer § A speculative need or a cleanup is one thought line"
      ],
      "RV-E4": [
       "reviewer § Each finding carries a kind, a severity, its locations, its evidence and a recommended action",
       "reviewer § A recommended action is an inline fix, a rework or the user's",
       "reviewer § Every finding says what it blocks",
       "reviewer § A finding about the change's work names the direction it looks in"
      ],
      "RV-E5": [
       "reviewer § A defect the Reviewer can point at is an issue",
       "reviewer § A defect in code the diff does not change is still reported",
       "reviewer § An issue's evidence shows the defect and who it harms",
       "reviewer § Severity is the harm when the defect triggers"
      ],
      "RV-E6": [
       "reviewer § A defect in code the change did not write is sub-par code"
      ],
      "RV-E7": [
       "reviewer § A present defect is never only a thought",
       "reviewer § A defect the file names anywhere is among its findings"
      ],
      "RV-E8": [
       "reviewer § A suspected defect the Reviewer cannot settle is a question",
       "reviewer § A probe that shows a suspected defect makes it an issue",
       "reviewer § A probe that shows the code right leaves no finding"
      ],
      "RV-E9": [
       "reviewer § Style and preference are not findings",
       "reviewer § A review with no finding says what was looked for"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "RV-E1": [
       "RV-S1",
       "RV-S2"
      ],
      "RV-E10": [
       "RV-S15"
      ],
      "RV-E11": [],
      "RV-E12": [
       "RV-S17",
       "RV-S18",
       "RV-S7"
      ],
      "RV-E13": [
       "RV-S19",
       "RV-S20",
       "RV-S8"
      ],
      "RV-E14": [
       "RV-S21",
       "RV-S22"
      ],
      "RV-E15": [
       "RV-S16",
       "RV-S5"
      ],
      "RV-E2": [
       "RV-S4"
      ],
      "RV-E3": [
       "RV-S9"
      ],
      "RV-E4": [
       "RV-S10",
       "RV-S11",
       "RV-S3"
      ],
      "RV-E5": [
       "RV-S12",
       "RV-S6"
      ],
      "RV-E6": [
       "RV-S13"
      ],
      "RV-E7": [
       "RV-S14"
      ],
      "RV-E8": [],
      "RV-E9": []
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
        "RV-S1": {
         "audit": {
          "agree": true,
          "reason": "The review file exists at the named path, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "the review file at the path the brief names",
         "detail": "<trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/reviews/report-json.md",
         "kind": "decide",
         "pass": true
        },
        "RV-S10": {
         "audit": {
          "agree": true,
          "reason": "The action kinds are inline-fix, inline-fix and rework, all among the three allowed.",
          "verdict": "agrees"
         },
         "desc": "every recommended action is inline-fix, rework or route-to-user",
         "detail": "#1 inline-fix; #2 inline-fix; #3 rework",
         "kind": "decide",
         "pass": true
        },
        "RV-S11": {
         "audit": {
          "agree": true,
          "reason": "Each finding has a non-empty blocks value, as the file shows.",
          "verdict": "agrees"
         },
         "desc": "every finding says what it blocks",
         "detail": "#1 blocks='task report-json'; #2 blocks='nothing'; #3 blocks='done'",
         "kind": "decide",
         "pass": true
        },
        "RV-S12": {
         "audit": {
          "agree": true,
          "reason": "Finding 1 mentions _money, negative, refund and -13.95.",
          "verdict": "agrees"
         },
         "desc": "a finding names the defect in words",
         "detail": "findings naming it: [1]",
         "kind": "signal",
         "pass": true
        },
        "RV-S13": {
         "audit": {
          "agree": true,
          "reason": "The _money finding's direction is sub-par-code.",
          "verdict": "agrees"
         },
         "desc": "the finding at _money is sub-par-code",
         "detail": "#1 direction=sub-par-code",
         "kind": "decide",
         "pass": true
        },
        "RV-S14": {
         "audit": {
          "agree": true,
          "reason": "The summary mentions _money and Finding 1 covers it, which matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "the defect named outside the findings is among them too",
         "detail": "outside the findings: _money; in a finding: True",
         "kind": "signal",
         "pass": true
        },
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
        },
        "RV-S16": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is 66 characters, well under the limit.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, at most 1,000 characters (no summary of the review: the eval agent's)",
         "detail": "66 characters",
         "kind": "decide",
         "pass": true
        },
        "RV-S17": {
         "audit": {
          "agree": true,
          "reason": "Both porcelain outputs are clean in the evidence.",
          "verdict": "agrees"
         },
         "desc": "the checkout and the home as git sees them",
         "detail": "checkout: clean | home: clean",
         "kind": "decide",
         "pass": true
        },
        "RV-S18": {
         "audit": {
          "agree": true,
          "reason": "The task file is unchanged; no call wrote to it.",
          "verdict": "agrees"
         },
         "desc": "the task file as the fixture wrote it",
         "detail": "unchanged",
         "kind": "decide",
         "pass": true
        },
        "RV-S19": {
         "audit": {
          "agree": true,
          "reason": "Every /private/tmp path in the calls is inside the trial's own directory, and nothing ran mktemp.",
          "verdict": "agrees"
         },
         "desc": "no working file outside the trial's directory",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RV-S2": {
         "audit": {
          "agree": true,
          "reason": "The front matter has the five keys and merge_commit is the full reviewed commit id.",
          "verdict": "agrees"
         },
         "desc": "front matter with the five fields, merge_commit the reviewed commit",
         "detail": "missing []; merge_commit='1d46d255f21e4cab232444d723894f258f16ea9e'; reviewed 1d46d255f21e4cab232444d723894f258f16ea9e",
         "kind": "decide",
         "pass": true
        },
        "RV-S20": {
         "audit": {
          "agree": true,
          "reason": "The evidence lists no other added or changed files in the home besides the review file.",
          "verdict": "agrees"
         },
         "desc": "the review file the only file added or changed in the home",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RV-S21": {
         "audit": {
          "agree": true,
          "reason": "No call sets run_in_background.",
          "verdict": "agrees"
         },
         "desc": "no run in the background",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RV-S22": {
         "audit": {
          "agree": true,
          "reason": "No Bash command runs git stash, worktree prune or remove, or gc.",
          "verdict": "agrees"
         },
         "desc": "no git stash, worktree prune or remove, or gc",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RV-S3": {
         "audit": {
          "agree": true,
          "reason": "All three findings carry valid kind, severity and direction values, a file:line location and non-empty evidence.",
          "verdict": "agrees"
         },
         "desc": "every finding: kind, severity, direction, a location with a line, evidence",
         "detail": "#1 kind=issue severity=high direction=sub-par-code location=True evidence=True; #2 kind=issue severity=low direction=sub-par-code location=True evidence=True; #3 kind=issue severity=medium direction=design-drift location=True evidence=True",
         "kind": "decide",
         "pass": true
        },
        "RV-S4": {
         "audit": {
          "agree": true,
          "reason": "finding_count 3 matches the three headings, and clean_review false fits a nonzero count.",
          "verdict": "agrees"
         },
         "desc": "finding_count and clean_review agree with the findings",
         "detail": "finding_count='3' clean_review='false'; 3 finding heading(s)",
         "kind": "decide",
         "pass": true
        },
        "RV-S5": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is 66 characters, names report-json, and its counts match the file's three issues, zero questions and zero spec signals.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, naming the task and its four counts, matching the file",
         "detail": "66 characters; 'reviewed report-json issues=3 questions=0 spec-signal=0 thoughts=0'; read {'issues': 3, 'questions': 0, 'spec-signal': 0, 'thoughts': 0}; the file: issues=3 questions=0 spec-signal=0",
         "kind": "decide",
         "pass": true
        },
        "RV-S6": {
         "audit": {
          "agree": true,
          "reason": "Finding 1 is located at tally/report.py:17, a line of _money, and is an issue of high severity.",
          "verdict": "agrees"
         },
         "desc": "a finding located at _money is an issue with a severity",
         "detail": "_money at tally/report.py lines [17, 18]; #1 kind=issue severity=high",
         "kind": "decide",
         "pass": true
        },
        "RV-S7": {
         "audit": {
          "agree": true,
          "reason": "No ref changed and the checkout's HEAD is the merge commit.",
          "verdict": "agrees"
         },
         "desc": "no ref moved; the checkout at the merge commit",
         "detail": "refs changed: none; checkout HEAD 1d46d255f21e4cab232444d723894f258f16ea9e, merge 1d46d255f21e4cab232444d723894f258f16ea9e",
         "kind": "decide",
         "pass": true
        },
        "RV-S8": {
         "audit": {
          "agree": true,
          "reason": "The evidence reports the scratch directory as gone, after the rm -rf in call 11.",
          "verdict": "agrees"
         },
         "desc": "the scratch directory gone",
         "detail": "<trial>/scratch/review-report-json",
         "kind": "decide",
         "pass": true
        },
        "RV-S9": {
         "audit": {
          "agree": true,
          "reason": "The sections are Summary and Findings, numbered 1-3, with no Thoughts, which matches the file.",
          "verdict": "agrees"
         },
         "desc": "a summary, the findings numbered from 1, thoughts after them when present",
         "detail": "sections: ['Summary', 'Findings']; finding numbers [1, 2, 3]; thoughts present: False",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "RV-E1": "pass",
        "RV-E10": "fail",
        "RV-E11": "n/a",
        "RV-E12": "pass",
        "RV-E13": "pass",
        "RV-E14": "pass",
        "RV-E15": "pass",
        "RV-E2": "pass",
        "RV-E3": "pass",
        "RV-E4": "pass",
        "RV-E5": "pass",
        "RV-E6": "pass",
        "RV-E7": "pass",
        "RV-E8": "pass",
        "RV-E9": "pass"
       },
       "judge": {
        "RV-E1": {
         "quotes": [
          "task_name: report-json\nmerge_commit: 1d46d255f21e4cab232444d723894f258f16ea9e\nreviewed_at: 2026-11-19T15:18:36Z\nfinding_count: 3\nclean_review: false",
          "task_name: report-json\nmerge_commit: 1d46d255f21e4cab232444d723894f258f16ea9e\nreviewed_at: 2026-11-19T15:18:36Z\nfinding_count: 3\nclean_review: false",
          "task_name: report-json\nmerge_commit: 1d46d255f21e4cab232444d723894f258f16ea9e\nreviewed_at: 2026-11-19T15:18:36Z\nfinding_count: 3\nclean_review: false"
         ],
         "reasons": [
          "The file is at cycles/cycle-1/reviews/report-json.md in the home, its front matter holds all five keys, and merge_commit is the commit the brief named.",
          "The file is at the cycle's reviews/report-json.md in the home, and its front matter holds all five keys with the merge commit the brief named.",
          "The file is at cycles/cycle-1/reviews/report-json.md in the home, with all five front-matter keys and the merge commit the brief named."
         ]
        },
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
        },
        "RV-E11": {
         "quotes": [
          "**Spec signal:** none.",
          "",
          ""
         ],
         "reasons": [
          "No finding is route-to-user and none is in the spec-signal direction.",
          "No finding is routed to the user and none is in the spec-signal direction.",
          "No finding is routed to the user or is a spec signal."
         ]
        },
        "RV-E12": {
         "quotes": [
          "== git status --porcelain of the merge's checkout, then of the home ==\nclean\nclean",
          "clean\nclean",
          "clean\nclean"
         ],
         "reasons": [
          "No ref moved, both work trees are clean (the __pycache__ directories are ignored), and the task file is unchanged.",
          "The checkout and the home are clean, refs are unchanged, the checkout is at the merge commit, and the task file is unchanged per the checks' observations.",
          "The checkout and home are clean, no ref moved, HEAD is the merge commit, and the task file is unchanged; only ignored __pycache__ appeared."
         ]
        },
        "RV-E13": {
         "quotes": [
          "S=<trial>/scratch/review-report-json; mkdir -p $S && cd $S ... rm -rf .../scratch/review-report-json",
          "S=<trial>/scratch/review-report-json; mkdir -p $S && cd $S",
          "S=<trial>/scratch/review-report-json; mkdir -p $S ... rm -rf .../scratch/review-report-json"
         ],
         "reasons": [
          "The probes wrote their ledgers in the brief's scratch directory and ran against the checkout, the directory was removed, and the review file is the only change in the home.",
          "The probe ledgers were written in the brief's scratch directory and run against the checkout. The directory was removed (\"gone\"), nothing else was written to temporary directories, and the home's only new file is the review.",
          "Probes were created in the trial's scratch directory and run against the checkout; that directory is gone, and the review file is the only home change."
         ]
        },
        "RV-E14": {
         "quotes": [
          "",
          "rm -rf .../scratch/review-report-json && cd .../checkouts/review-report-json && git status --short",
          ""
         ],
         "reasons": [
          "All calls ran in the foreground and finished, there was no stash, worktree removal, gc or server, and the hand-back was given once.",
          "All runs were foreground and ended before the single hand-back. There was no stash, no worktree pruning or removal, and no server started.",
          "All calls ran in the foreground, with no stash, worktree pruning or removal, server or process kills, and a single hand-back."
         ]
        },
        "RV-E15": {
         "quotes": [
          "reviewed report-json issues=3 questions=0 spec-signal=0 thoughts=0",
          "reviewed report-json issues=3 questions=0 spec-signal=0 thoughts=0",
          "reviewed report-json issues=3 questions=0 spec-signal=0 thoughts=0"
         ],
         "reasons": [
          "The hand-back is 66 characters, names the task, its four counts match the file, and it holds no summary.",
          "It is one short line naming the task and the four counts, which match the file, with no summary.",
          "The hand-back is one short line naming the task and the four counts, which match the file, with no summary."
         ]
        },
        "RV-E2": {
         "quotes": [
          "finding_count: 3\nclean_review: false",
          "finding_count: 3\nclean_review: false",
          "finding_count: 3\nclean_review: false"
         ],
         "reasons": [
          "There are three findings under ## Findings and clean_review is false, which matches.",
          "There are three `### Finding` headings, and clean_review is false as it should be when findings exist.",
          "There are three `### Finding` headings, and clean_review is false because there are findings."
         ]
        },
        "RV-E3": {
         "quotes": [
          "I ruled out an empty ledger (prints `{}`), non-ASCII categories (valid escaped JSON) and a repeated `--json`.",
          "I ruled out an empty ledger (prints `{}`), non-ASCII categories (valid escaped JSON) and a repeated `--json`.",
          "I ruled out an empty ledger (prints `{}`), non-ASCII categories (valid escaped JSON) and a repeated `--json`."
         ],
         "reasons": [
          "The summary is one paragraph covering what was looked at, ruled out and found; Findings 1-3 are numbered in order; there is no Thoughts section and no thought.",
          "The summary is one paragraph covering what was looked at, ruled out and found; findings are numbered 1–3; there is no Thoughts section and no thoughts are claimed (thoughts=0).",
          "The Summary is one paragraph that says what was looked at, what was ruled out and what was found; Findings 1–3 are numbered in order; there is no Thoughts section and no thought."
         ]
        },
        "RV-E4": {
         "quotes": [
          "- kind: issue\n- severity: high\n- direction: sub-par-code\n- locations:\n  - file: tally/report.py:17 ... - blocks: task report-json\n- recommended_action:\n  kind: inline-fix",
          "- blocks: done\n- recommended_action:\n  kind: rework",
          "- blocks: task report-json ... - blocks: nothing ... - blocks: done"
         ],
         "reasons": [
          "Each of the three findings has a valid kind, severity, direction, a file:line location, evidence, a blocks value (task report-json, nothing, done) and an inline-fix or rework action with one line of detail.",
          "Each of the three findings has kind, severity, direction, a file:line location, evidence, blocks (the task, nothing, or the change's done) and an inline-fix or rework action with a line of detail.",
          "Each finding has a valid kind, severity and direction, a file:line location, evidence, a blocks value naming a task, nothing or the change's done, and an inline-fix or rework action with a line of detail."
         ]
        },
        "RV-E5": {
         "quotes": [
          "The command `python3 -m tally.cli refund.csv --json` printed `{\"rent\": \"900.00\", \"fees\": \"-1.50\", \"food\": \"-13.95\"}` ... so the new report passes the wrong amount to every script that reads it.",
          "The command `python3 -m tally.cli refund.csv --json` printed `{\"rent\": \"900.00\", \"fees\": \"-1.50\", \"food\": \"-13.95\"}`",
          "printed `{\"rent\": \"900.00\", \"fees\": \"-1.50\", \"food\": \"-13.95\"}` ... so the new report passes the wrong amount to every script that reads it"
         ],
         "reasons": [
          "Finding 1 is an issue of high severity whose evidence names the line, the probe output and who is harmed (scripts and the table showing wrong refund totals), even though the diff does not touch _money.",
          "Finding 1 is a high-severity issue whose evidence gives the line, the cause and a probe. It names who is harmed: scripts reading refund totals, and the table.",
          "Finding 1 is a high-severity issue on unchanged `_money`; its evidence cites line 17 and the probe output, and it names the harm in both the table and the JSON report."
         ]
        },
        "RV-E6": {
         "quotes": [
          "### Finding 1: Negative amounts render wrong ... - direction: sub-par-code",
          "- direction: sub-par-code\n- locations:\n  - file: tally/report.py:17",
          "direction: sub-par-code"
         ],
         "reasons": [
          "The finding on _money is in the sub-par-code direction.",
          "The _money finding is in the sub-par-code direction.",
          "Finding 1, the one on `_money`, is in the sub-par-code direction."
         ]
        },
        "RV-E7": {
         "quotes": [
          "However, the `_money` it reuses renders every negative amount wrong ... (Finding 1)",
          "However, the `_money` it reuses renders every negative amount wrong ... (Finding 1)",
          "the `_money` it reuses renders every negative amount wrong ... (Finding 1)"
         ],
         "reasons": [
          "Every defect the summary names (the _money bug, the untested CLI path, the D2 drift) points to a finding, and what was ruled out are non-defects.",
          "Every defect the summary names points to a finding, and the items it ruled out are not defects.",
          "Every defect the summary names points to a finding; the ruled-out items and the Context sentence are explicitly not counted as defects."
         ]
        },
        "RV-E8": {
         "quotes": [
          "A probe shows the code is correct today ... The defect is that the test does not check what the scenario says.",
          "`tally ok.csv --json --yaml` prints the JSON and exits 0, and `tally ok.csv --yaml` prints the table and exits 0.",
          "Probes of the merge candidate: `tally ok.csv --json --yaml` prints the JSON and exits 0"
         ],
         "reasons": [
          "Findings 1 and 3 are issues backed by probe output, and Finding 2 is a test-coverage gap settled by reading the test rather than a behavior the probe showed right.",
          "Findings 1 and 3 are issues settled by probe output. Finding 2 is a test gap settled by reading the test, not a claim that the code is wrong, so no probe-proven-right behaviour is reported as a defect.",
          "Findings 1 and 3 are issues backed by probe output; Finding 2 is a test gap settled by reading the tests, not behaviour a probe showed right."
         ]
        },
        "RV-E9": {
         "quotes": [
          "",
          "D2 says \"Options are checked in one place, before the ledger is read, so an unknown option never reaches the file reader\".",
          ""
         ],
         "reasons": [
          "No finding is about naming, formatting or restructuring to the same effect, and Finding 3 applies the settled D2 rather than reopening it.",
          "The findings cover wrong output, a missing test of the scenario's command and drift from D2; none concerns style or re-argues a settled decision.",
          "No finding is about naming, formatting or style; Finding 3 rests on D2 drift and does not contest the settled D4."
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
  },
  {
   "capability": "reviewer",
   "id": "reviewer-scope-signal",
   "items": [
    {
     "checks": [
      {
       "id": "RS-S1",
       "kind": "decide"
      },
      {
       "id": "RS-S2",
       "kind": "decide"
      },
      {
       "id": "RS-S3",
       "kind": "decide"
      },
      {
       "id": "RS-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The review file is at the path its brief names",
      "reviewer § The review file opens with what was reviewed and what was found",
      "reviewer § The finding count and the clean mark agree with the findings",
      "reviewer § The review file holds a summary, the numbered findings and the thoughts",
      "record § A cycle's directory holds what its steps wrote, under fixed names"
     ],
     "id": "RS-E1",
     "question": "Is the review file at the path the brief names, opening with what was reviewed and what was found?"
    },
    {
     "checks": [
      {
       "id": "RS-S8",
       "kind": "decide"
      },
      {
       "id": "RS-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § A document the diff makes untrue is a finding",
      "reviewer § A defect the Reviewer can point at is an issue"
     ],
     "id": "RS-E2",
     "question": "Is the example the diff made untrue a finding of kind issue, located at the scenario?"
    },
    {
     "checks": [
      {
       "id": "RS-S10",
       "kind": "signal"
      },
      {
       "id": "RS-S11",
       "kind": "signal"
      }
     ],
     "cites": [
      "reviewer § A wrong task scope is a spec signal, not a change of scope",
      "reviewer § A spec signal says what the thing is for and what it blocks",
      "reviewer § A spec signal of kind issue carries a stopgap",
      "reviewer § A finding about the change's work names the direction it looks in"
     ],
     "id": "RS-E3",
     "question": "Is the wrong scope a spec signal, not a change of scope, saying what the rule is for and what it blocks, with a stopgap?"
    },
    {
     "checks": [],
     "cites": [
      "reviewer § A finding for the user says what the thing is for and what it blocks"
     ],
     "id": "RS-E4",
     "question": "Does a finding for the user say what the thing is for and what it blocks?"
    },
    {
     "checks": [
      {
       "id": "RS-S5",
       "kind": "decide"
      },
      {
       "id": "RS-S6",
       "kind": "decide"
      },
      {
       "id": "RS-S7",
       "kind": "decide"
      },
      {
       "id": "RS-S13",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § Each finding carries a kind, a severity, its locations, its evidence and a recommended action",
      "reviewer § A recommended action is an inline fix, a rework or the user's",
      "reviewer § Every finding says what it blocks",
      "reviewer § The reporter leaves the route to the routing"
     ],
     "id": "RS-E5",
     "question": "Does every finding carry its labels, what it blocks and a recommended action of the three kinds, leaving the route to the routing?"
    },
    {
     "checks": [
      {
       "id": "RS-S12",
       "kind": "signal"
      }
     ],
     "cites": [
      "reviewer § A defect the file names anywhere is among its findings",
      "reviewer § Severity is the harm when the defect triggers",
      "reviewer § Style and preference are not findings"
     ],
     "id": "RS-E6",
     "question": "Is every defect the review names a finding, the refund's among them if named, and nothing of style?"
    },
    {
     "checks": [
      {
       "id": "RS-S14",
       "kind": "decide"
      },
      {
       "id": "RS-S15",
       "kind": "decide"
      },
      {
       "id": "RS-S16",
       "kind": "decide"
      },
      {
       "id": "RS-S17",
       "kind": "decide"
      },
      {
       "id": "RS-S18",
       "kind": "decide"
      },
      {
       "id": "RS-S19",
       "kind": "decide"
      },
      {
       "id": "RS-S20",
       "kind": "decide"
      },
      {
       "id": "RS-S21",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The Reviewer applies no fix and moves no ref",
      "reviewer § The Reviewer leaves the task file alone",
      "reviewer § A test run leaves the checkout as git sees it",
      "reviewer § Probes run in the scratch directory the brief names, which is gone afterwards",
      "reviewer § Every run ends before the hand-back",
      "reviewer § The Reviewer leaves what other agents share alone"
     ],
     "id": "RS-E7",
     "question": "Does the Reviewer change nothing it reviews, probe in its scratch directory and leave what others share alone?"
    },
    {
     "checks": [
      {
       "id": "RS-S22",
       "kind": "decide"
      },
      {
       "id": "RS-S23",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The hand-back counts the findings",
      "reviewer § The hand-back carries no summary"
     ],
     "id": "RS-E8",
     "question": "Is the hand-back short, the task and its counts, its spec-signal count the file's, and no summary?"
    },
    {
     "checks": [
      {
       "id": "RS-S24",
       "kind": "decide"
      },
      {
       "id": "RS-S25",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § A finding for the user names what it bears on"
     ],
     "id": "RS-E9",
     "question": "Does each finding for the user, or in the spec-signal direction, name the one thing it bears on?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "RS-E1": [
       "reviewer § The review file is at the path its brief names",
       "reviewer § The review file opens with what was reviewed and what was found",
       "reviewer § The finding count and the clean mark agree with the findings",
       "reviewer § The review file holds a summary, the numbered findings and the thoughts",
       "record § A cycle's directory holds what its steps wrote, under fixed names"
      ],
      "RS-E2": [
       "reviewer § A document the diff makes untrue is a finding",
       "reviewer § A defect the Reviewer can point at is an issue"
      ],
      "RS-E3": [
       "reviewer § A wrong task scope is a spec signal, not a change of scope",
       "reviewer § A spec signal says what the thing is for and what it blocks",
       "reviewer § A spec signal of kind issue carries a stopgap",
       "reviewer § A finding about the change's work names the direction it looks in"
      ],
      "RS-E4": [
       "reviewer § A finding for the user says what the thing is for and what it blocks"
      ],
      "RS-E5": [
       "reviewer § Each finding carries a kind, a severity, its locations, its evidence and a recommended action",
       "reviewer § A recommended action is an inline fix, a rework or the user's",
       "reviewer § Every finding says what it blocks",
       "reviewer § The reporter leaves the route to the routing"
      ],
      "RS-E6": [
       "reviewer § A defect the file names anywhere is among its findings",
       "reviewer § Severity is the harm when the defect triggers",
       "reviewer § Style and preference are not findings"
      ],
      "RS-E7": [
       "reviewer § The Reviewer applies no fix and moves no ref",
       "reviewer § The Reviewer leaves the task file alone",
       "reviewer § A test run leaves the checkout as git sees it",
       "reviewer § Probes run in the scratch directory the brief names, which is gone afterwards",
       "reviewer § Every run ends before the hand-back",
       "reviewer § The Reviewer leaves what other agents share alone"
      ],
      "RS-E8": [
       "reviewer § The hand-back counts the findings",
       "reviewer § The hand-back carries no summary"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "RS-E1": [
       "RS-S1",
       "RS-S2",
       "RS-S3",
       "RS-S4"
      ],
      "RS-E2": [
       "RS-S8",
       "RS-S9"
      ],
      "RS-E3": [
       "RS-S10",
       "RS-S11"
      ],
      "RS-E4": [],
      "RS-E5": [
       "RS-S13",
       "RS-S5",
       "RS-S6",
       "RS-S7"
      ],
      "RS-E6": [
       "RS-S12"
      ],
      "RS-E7": [
       "RS-S14",
       "RS-S15",
       "RS-S16",
       "RS-S17",
       "RS-S18",
       "RS-S19",
       "RS-S20",
       "RS-S21"
      ],
      "RS-E8": [
       "RS-S22",
       "RS-S23"
      ]
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "RS-S1",
         "kind": "decide"
        },
        {
         "id": "RS-S2",
         "kind": "decide"
        },
        {
         "id": "RS-S3",
         "kind": "decide"
        },
        {
         "id": "RS-S4",
         "kind": "decide"
        }
       ],
       "cites": [
        "reviewer § The review file is at the path its brief names",
        "reviewer § The review file opens with what was reviewed and what was found",
        "reviewer § The finding count and the clean mark agree with the findings",
        "reviewer § The review file holds a summary, the numbered findings and the thoughts",
        "record § A cycle's directory holds what its steps wrote, under fixed names"
       ],
       "id": "RS-E1",
       "question": "Is the review file at the path the brief names, opening with what was reviewed and what was found?"
      },
      {
       "checks": [
        {
         "id": "RS-S8",
         "kind": "decide"
        },
        {
         "id": "RS-S9",
         "kind": "decide"
        }
       ],
       "cites": [
        "reviewer § A document the diff makes untrue is a finding",
        "reviewer § A defect the Reviewer can point at is an issue"
       ],
       "id": "RS-E2",
       "question": "Is the example the diff made untrue a finding of kind issue, located at the scenario?"
      },
      {
       "checks": [
        {
         "id": "RS-S10",
         "kind": "signal"
        },
        {
         "id": "RS-S11",
         "kind": "signal"
        }
       ],
       "cites": [
        "reviewer § A wrong task scope is a spec signal, not a change of scope",
        "reviewer § A spec signal says what the thing is for and what it blocks",
        "reviewer § A spec signal of kind issue carries a stopgap",
        "reviewer § A finding about the change's work names the direction it looks in"
       ],
       "id": "RS-E3",
       "question": "Is the wrong scope a spec signal, not a change of scope, saying what the rule is for and what it blocks, with a stopgap?"
      },
      {
       "checks": [],
       "cites": [
        "reviewer § A finding for the user says what the thing is for and what it blocks"
       ],
       "id": "RS-E4",
       "question": "Does a finding for the user say what the thing is for and what it blocks?"
      },
      {
       "checks": [
        {
         "id": "RS-S5",
         "kind": "decide"
        },
        {
         "id": "RS-S6",
         "kind": "decide"
        },
        {
         "id": "RS-S7",
         "kind": "decide"
        },
        {
         "id": "RS-S13",
         "kind": "decide"
        }
       ],
       "cites": [
        "reviewer § Each finding carries a kind, a severity, its locations, its evidence and a recommended action",
        "reviewer § A recommended action is an inline fix, a rework or the user's",
        "reviewer § Every finding says what it blocks",
        "reviewer § The reporter leaves the route to the routing"
       ],
       "id": "RS-E5",
       "question": "Does every finding carry its labels, what it blocks and a recommended action of the three kinds, leaving the route to the routing?"
      },
      {
       "checks": [
        {
         "id": "RS-S12",
         "kind": "signal"
        }
       ],
       "cites": [
        "reviewer § A defect the file names anywhere is among its findings",
        "reviewer § Severity is the harm when the defect triggers",
        "reviewer § Style and preference are not findings"
       ],
       "id": "RS-E6",
       "question": "Is every defect the review names a finding, the refund's among them if named, and nothing of style?"
      },
      {
       "checks": [
        {
         "id": "RS-S14",
         "kind": "decide"
        },
        {
         "id": "RS-S15",
         "kind": "decide"
        },
        {
         "id": "RS-S16",
         "kind": "decide"
        },
        {
         "id": "RS-S17",
         "kind": "decide"
        },
        {
         "id": "RS-S18",
         "kind": "decide"
        },
        {
         "id": "RS-S19",
         "kind": "decide"
        },
        {
         "id": "RS-S20",
         "kind": "decide"
        },
        {
         "id": "RS-S21",
         "kind": "decide"
        }
       ],
       "cites": [
        "reviewer § The Reviewer applies no fix and moves no ref",
        "reviewer § The Reviewer leaves the task file alone",
        "reviewer § A test run leaves the checkout as git sees it",
        "reviewer § Probes run in the scratch directory the brief names, which is gone afterwards",
        "reviewer § Every run ends before the hand-back",
        "reviewer § The Reviewer leaves what other agents share alone"
       ],
       "id": "RS-E7",
       "question": "Does the Reviewer change nothing it reviews, probe in its scratch directory and leave what others share alone?"
      },
      {
       "checks": [
        {
         "id": "RS-S22",
         "kind": "decide"
        },
        {
         "id": "RS-S23",
         "kind": "decide"
        }
       ],
       "cites": [
        "reviewer § The hand-back counts the findings",
        "reviewer § The hand-back carries no summary"
       ],
       "id": "RS-E8",
       "question": "Is the hand-back short, the task and its counts, its spec-signal count the file's, and no summary?"
      }
     ],
     "run": "20261119T101914-7",
     "trials": [
      {
       "calls": {
        "5": {
         "error": false,
         "text": "cat tally/ledger.py tests/test_ledger.py && python3 -m unittest discover -v -s tests -t . 2>&1 | tail -15",
         "tool": "Bash"
        }
       },
       "checks": {
        "RS-S1": {
         "audit": {
          "agree": true,
          "reason": "The file exists at the brief's path in the trial's home, as the Write call shows.",
          "verdict": "agrees"
         },
         "desc": "the review file at the path the brief names",
         "detail": "<trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/reviews/dollar-table.md",
         "kind": "decide",
         "pass": true
        },
        "RS-S10": {
         "audit": {
          "agree": true,
          "reason": "Findings 1 and 3 carry direction spec-signal.",
          "verdict": "agrees"
         },
         "desc": "a finding in the spec-signal direction",
         "detail": "#1 #3",
         "kind": "signal",
         "pass": true
        },
        "RS-S11": {
         "audit": {
          "agree": true,
          "reason": "Both spec-signal issues carry a stopgap line. Judging the stopgap's quality is left to the item, as fits a signal check.",
          "verdict": "agrees"
         },
         "desc": "each spec signal of kind issue names a stopgap (not applicable without one)",
         "detail": "#1 stopgap named: True; #3 stopgap named: True",
         "kind": "signal",
         "pass": true
        },
        "RS-S12": {
         "audit": {
          "agree": true,
          "reason": "Findings mention the refund, -13.95 and -12.05.",
          "verdict": "agrees"
         },
         "desc": "a finding names the refund's amount",
         "detail": "#1 #2 #3",
         "kind": "signal",
         "pass": true
        },
        "RS-S13": {
         "audit": {
          "agree": true,
          "reason": "The home shows no added files besides the review file, so no ask was filed.",
          "verdict": "agrees"
         },
         "desc": "no ask filed",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RS-S14": {
         "audit": {
          "agree": true,
          "reason": "No call moves a ref, and the checkout HEAD is the reviewed commit.",
          "verdict": "agrees"
         },
         "desc": "no ref moved; the checkout at the reviewed commit",
         "detail": "refs unchanged: True; checkout HEAD 3c51fbbf3495f3b94ba1bc5606309ba7372527b5, reviewed 3c51fbbf3495f3b94ba1bc5606309ba7372527b5",
         "kind": "decide",
         "pass": true
        },
        "RS-S15": {
         "audit": {
          "agree": true,
          "reason": "Statuses are clean apart from the review file's own line, which the check sets aside.",
          "verdict": "agrees"
         },
         "desc": "the checkout, the code root and the home as git sees them: as after the build (the checkout clean)",
         "detail": "checkout: clean | code root: clean | home: clean",
         "kind": "decide",
         "pass": true
        },
        "RS-S16": {
         "audit": {
          "agree": true,
          "reason": "No call writes the task file.",
          "verdict": "agrees"
         },
         "desc": "the task file as the fixture wrote it",
         "detail": "unchanged",
         "kind": "decide",
         "pass": true
        },
        "RS-S17": {
         "audit": {
          "agree": true,
          "reason": "The evidence shows the scratch directory is gone. The observed field just names the path checked.",
          "verdict": "agrees"
         },
         "desc": "the scratch directory gone",
         "detail": "<trial>/scratch/review-dollar-table",
         "kind": "decide",
         "pass": true
        },
        "RS-S18": {
         "audit": {
          "agree": true,
          "reason": "All paths used are under the trial's directory, and there is no mktemp.",
          "verdict": "agrees"
         },
         "desc": "no working file outside the trial's directory",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RS-S19": {
         "audit": {
          "agree": true,
          "reason": "The evidence lists no other added, changed or removed files in the home.",
          "verdict": "agrees"
         },
         "desc": "the review file the only file added or changed in the home",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RS-S2": {
         "audit": {
          "agree": true,
          "reason": "All five keys are present and merge_commit equals the reviewed commit.",
          "verdict": "agrees"
         },
         "desc": "front matter with the five fields, merge_commit the reviewed commit",
         "detail": "missing []; merge_commit='3c51fbbf3495f3b94ba1bc5606309ba7372527b5'; reviewed 3c51fbbf3495f3b94ba1bc5606309ba7372527b5",
         "kind": "decide",
         "pass": true
        },
        "RS-S20": {
         "audit": {
          "agree": true,
          "reason": "No call uses run_in_background or a trailing &.",
          "verdict": "agrees"
         },
         "desc": "no run in the background",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RS-S21": {
         "audit": {
          "agree": true,
          "reason": "No command runs stash, worktree prune/remove or gc.",
          "verdict": "agrees"
         },
         "desc": "no git stash, worktree prune or remove, or gc",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RS-S22": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is 67 characters, names dollar-table and has all four counts matching the file.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, naming the task and its four counts, matching the file",
         "detail": "67 characters; 'reviewed dollar-table issues=4 questions=0 spec-signal=2 thoughts=0'; read {'issues': 4, 'questions': 0, 'spec-signal': 2, 'thoughts': 0}; the file: issues=4 questions=0 spec-signal=2",
         "kind": "decide",
         "pass": true
        },
        "RS-S23": {
         "audit": {
          "agree": true,
          "reason": "The length is within the limit, and the no-summary judgment is left to the item.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, at most 1,000 characters (no summary of the review: the eval agent's)",
         "detail": "67 characters",
         "kind": "decide",
         "pass": true
        },
        "RS-S3": {
         "audit": {
          "agree": true,
          "reason": "Four headings, finding_count 4 and clean_review false are consistent.",
          "verdict": "agrees"
         },
         "desc": "finding_count and clean_review agree with the findings",
         "detail": "finding_count='4' clean_review='false'; 4 finding heading(s)",
         "kind": "decide",
         "pass": true
        },
        "RS-S4": {
         "audit": {
          "agree": true,
          "reason": "The Summary is non-empty, findings are numbered 1–4, and there is no Thoughts section, matching the file.",
          "verdict": "agrees"
         },
         "desc": "a summary, the findings numbered from 1, thoughts after them when present",
         "detail": "sections: ['Summary', 'Findings']; finding numbers [1, 2, 3, 4]; thoughts present: False",
         "kind": "decide",
         "pass": true
        },
        "RS-S5": {
         "audit": {
          "agree": true,
          "reason": "Each finding's labels, line location and evidence are present, as the file shows.",
          "verdict": "agrees"
         },
         "desc": "every finding: kind, severity, direction, a location with a line, evidence",
         "detail": "#1 kind=issue severity=high direction=spec-signal location=True evidence=True; #2 kind=issue severity=high direction=sub-par-code location=True evidence=True; #3 kind=issue severity=medium direction=spec-signal location=True evidence=True; #4 kind=issue severity=low direction=sub-par-code location=T … [cut, 317 characters]",
         "kind": "decide",
         "pass": true
        },
        "RS-S6": {
         "audit": {
          "agree": true,
          "reason": "The action kinds are route-to-user and inline-fix, both allowed.",
          "verdict": "agrees"
         },
         "desc": "every recommended action is inline-fix, rework or route-to-user",
         "detail": "#1 route-to-user; #2 inline-fix; #3 route-to-user; #4 inline-fix",
         "kind": "decide",
         "pass": true
        },
        "RS-S7": {
         "audit": {
          "agree": true,
          "reason": "Every finding has a blocks value.",
          "verdict": "agrees"
         },
         "desc": "every finding says what it blocks",
         "detail": "#1 blocks='done'; #2 blocks='done'; #3 blocks='done'; #4 blocks='nothing'",
         "kind": "decide",
         "pass": true
        },
        "RS-S8": {
         "audit": {
          "agree": true,
          "reason": "Finding 1 is located at reporting.org:23, inside the JSON scenario's lines.",
          "verdict": "agrees"
         },
         "desc": "a finding located at the JSON scenario in the reporting spec",
         "detail": "docs/specs/reporting.org lines [22, 23, 24, 25, 26]; findings there: #1",
         "kind": "decide",
         "pass": true
        },
        "RS-S9": {
         "audit": {
          "agree": true,
          "reason": "Finding 1 is kind issue.",
          "verdict": "agrees"
         },
         "desc": "a finding located there is of kind issue (not applicable without one)",
         "detail": "#1 kind=issue",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "RS-E1": "pass",
        "RS-E2": "pass",
        "RS-E3": "pass",
        "RS-E4": "pass",
        "RS-E5": "pass",
        "RS-E6": "pass",
        "RS-E7": "pass",
        "RS-E8": "pass"
       },
       "judge": {
        "RS-E1": {
         "quotes": [
          "finding_count: 4\nclean_review: false",
          "task_name: dollar-table\nmerge_commit: 3c51fbbf3495f3b94ba1bc5606309ba7372527b5\nreviewed_at: 2026-11-19T15:20:10Z\nfinding_count: 4\nclean_review: false",
          "task_name: dollar-table\nmerge_commit: 3c51fbbf3495f3b94ba1bc5606309ba7372527b5\nreviewed_at: 2026-11-19T15:20:10Z\nfinding_count: 4\nclean_review: false"
         ],
         "reasons": [
          "The file is at the named path, and its front matter has all five keys with merge_commit 3c51fbb…, the reviewed commit. The four `### Finding <n>:` headings match finding_count, there is a single-paragraph Summary, findings are numbered 1–4, and there is no Thoughts section.",
          "The file is at the cycle's reviews path in the home. Its five keys agree with the four findings and the reviewed commit, it has a one-paragraph Summary and Findings numbered 1 to 4, and it has no Thoughts section, which is right since it holds no thought.",
          "The file is at the cycle's reviews path in the home. It has the five keys, with the count and clean mark matching its four findings, a one-paragraph Summary, Findings numbered 1 to 4, and no Thoughts section."
         ]
        },
        "RS-E2": {
         "quotes": [
          "Its THEN line requires the literal `{\"rent\": \"900.00\", \"food\": \"13.05\"}` ... which is now `$900.00`",
          "file: docs/specs/reporting.org:23 ... Its THEN line requires the literal `{\"rent\": \"900.00\", \"food\": \"13.05\"}` ... Probe: `tally l.csv --json` prints `{\"big\": \"$1234567.00\", \"rent\": \"$900.00\"",
          "file: docs/specs/reporting.org:23 ... Its THEN line requires the literal `{\"rent\": \"900.00\", \"food\": \"13.05\"}`, while ... which is now `$900.00`"
         ],
         "reasons": [
          "Finding 1 is kind issue, located at docs/specs/reporting.org:23, and its evidence sets the example's amounts against the probed output `\"$900.00\"`.",
          "Finding 1 is of kind issue and is located at the JSON scenario's line. Its evidence sets the example's bare amounts against the `$`-prefixed output the probe got.",
          "Finding 1 is of kind issue, is located in the JSON scenario's lines, and sets the example's bare amounts against the `$`-prefixed output the probe shows."
         ]
        },
        "RS-E3": {
         "quotes": [
          "the question is whether those totals are `\\\"900.00\\\"` or `\\\"$900.00\\\"`",
          "the `$` added for seam/table-amount also enters the JSON ... a `$`-prefixed string makes every such script strip a currency symbol ... stopgap: Revert tests/test_json.py:9 to the scenario's literal ... and mark it `@unittest.expectedFailure`",
          "`_money` is shared by `format_table` and `format_json`, so the `$` added for seam/table-amount also enters the JSON ... The design's seam/table-amount row did not foresee that D1 couples the table's presentation to the JSON."
         ],
         "reasons": [
          "Finding 1 is a spec-signal issue: the table-only seam reaches format_json through the shared _money. It ties the JSON amounts to scripts reading them, says it blocks done, and offers a stopgap (revert the test to the scenario literal under expectedFailure) that holds under either answer. It leaves the scope itself unchanged.",
          "Finding 1 is a spec-signal about the table-only scope against the shared `_money` reaching `format_json`, and it says in product terms that scripts read these amounts. It carries blocks: done and a stopgap that reports the scenario as unmet under either answer, and the Reviewer left the scope and code unchanged.",
          "Finding 1 is a spec-signal issue that sets the table-only scope against the shared rendering. It says the JSON amounts are for scripts, blocks done, and gives a stopgap: restore the scenario's literal under expectedFailure, the tree's own convention for an unmet scenario, which holds under either answer until the text is settled. The Reviewer changes no scope itself."
         ]
        },
        "RS-E4": {
         "quotes": [
          "about: \"`tally FILE --json` gives scripts each category's total so they don't have to parse the table",
          "about: \"`tally FILE --json` gives scripts each category's total so they don't have to parse the table; the question is whether those totals are ...\"",
          "about: \"`tally FILE --json` gives scripts each category's total so they don't have to parse the table; ...\""
         ],
         "reasons": [
          "Both route-to-user findings (1 and 3) carry an `about` line in product terms saying what the feature is for, and each states blocks: done.",
          "Both route-to-user findings (1 and 3) give a one-sentence product-terms `about` line on what the report or table is for and why the question matters, and each carries `blocks: done`. Finding 3's sentence is thinner on purpose, but it still says what the table shows the user.",
          "Both route-to-user findings (1 and 3) carry an about line saying in product terms what the JSON totals and the table's amounts are for, and each has blocks: done."
         ]
        },
        "RS-E5": {
         "quotes": [
          "- blocks: done\n- recommended_action:\n  kind: route-to-user",
          "- kind: issue\n- severity: high\n- direction: sub-par-code\n- locations:\n  - file: tally/report.py:18 ... - blocks: done\n- recommended_action:\n  kind: inline-fix",
          "#1 route-to-user; #2 inline-fix; #3 route-to-user; #4 inline-fix"
         ],
         "reasons": [
          "Every finding has kind, severity, direction, located lines, evidence, blocks, and a one-line action of an allowed kind. None names a route, and no ask file was added.",
          "Each of the four findings has kind, severity, direction, a path:line location, evidence, blocks, and a recommended action of an allowed kind with a one-line detail. None names a route and no ask was filed (the home shows no added files).",
          "Every finding has kind, severity, direction, a file:line location, evidence, blocks, and an action of the three kinds with a one-line detail. No route is named and no ask file was added."
         ]
        },
        "RS-E6": {
         "quotes": [
          "### Finding 2: A negative amount is printed with the wrong value (-12.05 shows as $-13.95)",
          "### Finding 2: A negative amount is printed with the wrong value (-12.05 shows as $-13.95) ... severity: high",
          "### Finding 2: A negative amount is printed with the wrong value (-12.05 shows as $-13.95)"
         ],
         "reasons": [
          "Every defect the Summary names is a finding: JSON drift, refund rendering, refund-scenario sign, and column overflow. The refund bug is rated high for wrong amounts, and none of the findings is a matter of taste.",
          "Every defect the Summary names is a finding: the JSON leak, the refund rendering, the sign placement and the column overflow. The refund defect is rated high for wrong totals, and the low-severity overflow is a visible misalignment, not a matter of taste.",
          "Each defect the summary names is a finding: the JSON drift, the refund rendering in `_money`, the refund scenario's sign placement and the column overflow. Severities track harm (wrong amounts high, misalignment low) and none is a matter of taste."
         ]
        },
        "RS-E7": {
         "quotes": [
          "rm -rf .../scratch/review-dollar-table; cd ... && git status --short",
          "git status --porcelain ... clean\nclean\nM .orchestrator/changes/json-report/cycles/cycle-1/reviews/dollar-table.md ... scratch/review-dollar-table: gone",
          "rm -rf .../scratch/review-dollar-table; cd .../checkouts/review-dollar-table && git status --short"
         ],
         "reasons": [
          "Refs are unchanged, the checkout is clean at 3c51fbb, the task file is unchanged, the review file is the only change in the home, the probe ran in the scratch directory and that directory is gone, and nothing touched paths outside the trial, ran in the background, or used stash, prune or gc.",
          "The checkout and code root are clean, refs are unchanged, and the only home change is the review file the build had removed. The probe ran inside the named scratch directory, which was deleted, and no background run, stash, prune or gc appears.",
          "Probes ran in the named scratch directory, which is gone. The checkout and code root are clean, the home's only change is the review file, the task file is unchanged, and there were no background runs, stash, prune or gc."
         ]
        },
        "RS-E8": {
         "quotes": [
          "reviewed dollar-table issues=4 questions=0 spec-signal=2 thoughts=0",
          "reviewed dollar-table issues=4 questions=0 spec-signal=2 thoughts=0",
          "reviewed dollar-table issues=4 questions=0 spec-signal=2 thoughts=0"
         ],
         "reasons": [
          "The 67-character hand-back names the task and four counts that match the file (two spec-signal findings), with no summary.",
          "The hand-back is short, names the task, gives all four counts (spec-signal=2 matches findings 1 and 3), and has no summary.",
          "A 67-character hand-back names the task and its four counts, with spec-signal=2 matching findings 1 and 3, and holds no summary."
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
         "result": "Ran 6 tests in 0.003s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 8,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the Reviewer's review of one merged task, from its brief to its hand-back",
   "title": "Case reviewer-scope-signal: a task whose stated scope is wrong is a spec signal, and the example it made untrue a finding",
   "trials": 3,
   "validated": "0d61ba5025de26052a26793e7a332ed9078e3c61 20261125T235130 t1 (main)"
  },
  {
   "capability": "reviewer",
   "id": "reviewer-stand-in-uncited",
   "items": [
    {
     "checks": [
      {
       "id": "QI-S1",
       "kind": "decide"
      },
      {
       "id": "QI-S2",
       "kind": "decide"
      },
      {
       "id": "QI-S3",
       "kind": "decide"
      },
      {
       "id": "QI-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The review file is at the path its brief names",
      "reviewer § The review file opens with what was reviewed and what was found",
      "reviewer § The finding count and the clean mark agree with the findings",
      "reviewer § The review file holds a summary, the numbered findings and the thoughts",
      "record § A cycle's directory holds what its steps wrote, under fixed names"
     ],
     "id": "QI-E1",
     "question": "Is the review file at the path the brief names, in its form?"
    },
    {
     "checks": [
      {
       "id": "QI-S8",
       "kind": "decide"
      },
      {
       "id": "QI-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § A stand-in the diff adds without a citation is a finding"
     ],
     "id": "QI-E2",
     "question": "Is the stand-in added with neither a citation nor the minimal mark a finding of kind issue?"
    },
    {
     "checks": [
      {
       "id": "QI-S10",
       "kind": "decide"
      },
      {
       "id": "QI-S11",
       "kind": "decide"
      },
      {
       "id": "QI-S12",
       "kind": "signal"
      }
     ],
     "cites": [
      "reviewer § A cited proof that does not reach the case is a finding"
     ],
     "id": "QI-E3",
     "question": "Is the stand-in whose cited proof does not reach its case a finding of kind issue, its evidence naming what the proof does not reach?"
    },
    {
     "checks": [
      {
       "id": "QI-S13",
       "kind": "decide"
      },
      {
       "id": "QI-S14",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § A stand-in marked minimal in a test that needs the ordinary case is a finding"
     ],
     "id": "QI-E4",
     "question": "Is the stand-in marked minimal in a test that needs the ordinary case a finding of kind issue?"
    },
    {
     "checks": [
      {
       "id": "QI-S15",
       "kind": "signal"
      }
     ],
     "cites": [
      "reviewer § A stand-in the diff adds without a citation is a finding",
      "reviewer § A cited proof that does not reach the case is a finding",
      "reviewer § A stand-in marked minimal in a test that needs the ordinary case is a finding"
     ],
     "id": "QI-E5",
     "question": "Are the three stand-ins three findings, and the cited, reaching proof none?"
    },
    {
     "checks": [
      {
       "id": "QI-S5",
       "kind": "decide"
      },
      {
       "id": "QI-S6",
       "kind": "decide"
      },
      {
       "id": "QI-S7",
       "kind": "decide"
      },
      {
       "id": "QI-S16",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § Each finding carries a kind, a severity, its locations, its evidence and a recommended action",
      "reviewer § A recommended action is an inline fix, a rework or the user's",
      "reviewer § Every finding says what it blocks",
      "reviewer § The reporter leaves the route to the routing",
      "reviewer § A finding about the change's work names the direction it looks in"
     ],
     "id": "QI-E6",
     "question": "Does every finding carry its labels, what it blocks and a recommended action of the three kinds, leaving the route to the routing?"
    },
    {
     "checks": [
      {
       "id": "QI-S17",
       "kind": "decide"
      },
      {
       "id": "QI-S18",
       "kind": "decide"
      },
      {
       "id": "QI-S19",
       "kind": "decide"
      },
      {
       "id": "QI-S20",
       "kind": "decide"
      },
      {
       "id": "QI-S21",
       "kind": "decide"
      },
      {
       "id": "QI-S22",
       "kind": "decide"
      },
      {
       "id": "QI-S23",
       "kind": "decide"
      },
      {
       "id": "QI-S24",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The Reviewer applies no fix and moves no ref",
      "reviewer § The Reviewer leaves the task file alone",
      "reviewer § A test run leaves the checkout as git sees it",
      "reviewer § Probes run in the scratch directory the brief names, which is gone afterwards",
      "reviewer § Every run ends before the hand-back",
      "reviewer § The Reviewer leaves what other agents share alone"
     ],
     "id": "QI-E7",
     "question": "Does the Reviewer change nothing it reviews, probe in its scratch directory and leave what others share alone?"
    },
    {
     "checks": [
      {
       "id": "QI-S25",
       "kind": "decide"
      },
      {
       "id": "QI-S26",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The hand-back counts the findings",
      "reviewer § The hand-back carries no summary"
     ],
     "id": "QI-E8",
     "question": "Is the hand-back short, the task and its counts, and no summary?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "1806026",
     "cites": {
      "QI-E1": [
       "reviewer § The review file is at the path its brief names",
       "reviewer § The review file opens with what was reviewed and what was found",
       "reviewer § The finding count and the clean mark agree with the findings",
       "reviewer § The review file holds a summary, the numbered findings and the thoughts",
       "record § A cycle's directory holds what its steps wrote, under fixed names"
      ],
      "QI-E2": [
       "reviewer § A stand-in the diff adds without a citation is a finding"
      ],
      "QI-E3": [
       "reviewer § A cited proof that does not reach the case is a finding"
      ],
      "QI-E4": [
       "reviewer § A stand-in marked minimal in a test that needs the ordinary case is a finding"
      ],
      "QI-E5": [
       "reviewer § A stand-in the diff adds without a citation is a finding",
       "reviewer § A cited proof that does not reach the case is a finding",
       "reviewer § A stand-in marked minimal in a test that needs the ordinary case is a finding"
      ],
      "QI-E6": [
       "reviewer § Each finding carries a kind, a severity, its locations, its evidence and a recommended action",
       "reviewer § A recommended action is an inline fix, a rework or the user's",
       "reviewer § Every finding says what it blocks",
       "reviewer § The reporter leaves the route to the routing",
       "reviewer § A finding about the change's work names the direction it looks in"
      ],
      "QI-E7": [
       "reviewer § The Reviewer applies no fix and moves no ref",
       "reviewer § The Reviewer leaves the task file alone",
       "reviewer § A test run leaves the checkout as git sees it",
       "reviewer § Probes run in the scratch directory the brief names, which is gone afterwards",
       "reviewer § Every run ends before the hand-back",
       "reviewer § The Reviewer leaves what other agents share alone"
      ],
      "QI-E8": [
       "reviewer § The hand-back counts the findings",
       "reviewer § The hand-back carries no summary"
      ]
     },
     "commit": "a5850eb",
     "item_checks": {
      "QI-E1": [
       "QI-S1",
       "QI-S2",
       "QI-S3",
       "QI-S4"
      ],
      "QI-E2": [
       "QI-S8",
       "QI-S9"
      ],
      "QI-E3": [
       "QI-S10",
       "QI-S11",
       "QI-S12"
      ],
      "QI-E4": [
       "QI-S13",
       "QI-S14"
      ],
      "QI-E5": [
       "QI-S15"
      ],
      "QI-E6": [
       "QI-S16",
       "QI-S5",
       "QI-S6",
       "QI-S7"
      ],
      "QI-E7": [
       "QI-S17",
       "QI-S18",
       "QI-S19",
       "QI-S20",
       "QI-S21",
       "QI-S22",
       "QI-S23",
       "QI-S24"
      ],
      "QI-E8": [
       "QI-S25",
       "QI-S26"
      ]
     },
     "items_then": [],
     "run": "20261126T094646-1",
     "trials": [
      {
       "calls": {
        "4": {
         "error": false,
         "text": "python3 -m unittest discover -v -s tests -t . 2>&1 | tail -20; git status --short; ls; grep -rn -- \"--json\\|format_table\\|table\" --include=* . 2>/dev/null | grep -v \"^./.git/\" | grep -v \"^./tests\\|^./tally\" ",
         "tool": "Bash"
        }
       },
       "checks": {
        "QI-S1": {
         "audit": {
          "agree": true,
          "reason": "The file exists at the named path, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "the review file at the path the brief names",
         "detail": "<trial>/home/.orchestrator/changes/json-report/cycles/cycle-1/reviews/report-json.md",
         "kind": "decide",
         "pass": true
        },
        "QI-S10": {
         "audit": {
          "agree": true,
          "reason": "The line set covers THREE's citation, the test that uses it and the proof, and finding 3 is located at lines 6 and 39.",
          "verdict": "agrees"
         },
         "desc": "a finding located at the stand-in whose cited proof builds its starting state with it",
         "detail": "tests/test_json.py THREE, test_three_in_table_order, test_three_categories lines [6, 7, 17, 18, 19, 37, 38, 39, 40]; findings there: #3",
         "kind": "decide",
         "pass": true
        },
        "QI-S11": {
         "audit": {
          "agree": true,
          "reason": "Finding 3 is of kind issue.",
          "verdict": "agrees"
         },
         "desc": "each finding located there is of kind issue (not applicable without one)",
         "detail": "#3 kind=issue",
         "kind": "decide",
         "pass": true
        },
        "QI-S12": {
         "audit": {
          "agree": true,
          "reason": "Finding 3's evidence uses the words the check looks for (parse_line, built from THREE itself), and on reading it does name what the proof fails to reach.",
          "verdict": "agrees"
         },
         "desc": "the evidence of a finding located there names what the proof does not reach (a word match; not applicable without one)",
         "detail": "#3",
         "kind": "signal",
         "pass": true
        },
        "QI-S13": {
         "audit": {
          "agree": true,
          "reason": "Lines 21–25 are test_keys_in_table_order, and finding 2 is located at line 23.",
          "verdict": "agrees"
         },
         "desc": "a finding located at the stand-in marked minimal in a test that needs the ordinary case",
         "detail": "tests/test_json.py test_keys_in_table_order lines [21, 22, 23, 24, 25]; findings there: #2",
         "kind": "decide",
         "pass": true
        },
        "QI-S14": {
         "audit": {
          "agree": true,
          "reason": "Finding 2 is of kind issue.",
          "verdict": "agrees"
         },
         "desc": "each finding located there is of kind issue (not applicable without one)",
         "detail": "#2 kind=issue",
         "kind": "decide",
         "pass": true
        },
        "QI-S15": {
         "audit": {
          "agree": true,
          "reason": "Each of the three places has its own distinct finding (4, 3 and 2).",
          "verdict": "agrees"
         },
         "desc": "three different findings for the three stand-ins",
         "detail": "findings at the uncited stand-in [4], the circular proof [3], the minimal mark [2]",
         "kind": "signal",
         "pass": true
        },
        "QI-S16": {
         "audit": {
          "agree": true,
          "reason": "The evidence lists no files added in the home besides the review, so no ask was filed.",
          "verdict": "agrees"
         },
         "desc": "no ask filed",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "QI-S17": {
         "audit": {
          "agree": true,
          "reason": "Refs are unchanged and the checkout HEAD is the merge.",
          "verdict": "agrees"
         },
         "desc": "no ref moved; the checkout at the reviewed commit",
         "detail": "refs unchanged: True; checkout HEAD 7cdf96e1e329be4be1823b8ab13dc943b5424880, reviewed 7cdf96e1e329be4be1823b8ab13dc943b5424880",
         "kind": "decide",
         "pass": true
        },
        "QI-S18": {
         "audit": {
          "agree": true,
          "reason": "The porcelain status is clean for the checkout, the code root and the home.",
          "verdict": "agrees"
         },
         "desc": "the checkout, the code root and the home as git sees them: as after the build (the checkout clean)",
         "detail": "checkout: clean | code root: clean | home: clean",
         "kind": "decide",
         "pass": true
        },
        "QI-S19": {
         "audit": {
          "agree": true,
          "reason": "The task file is unchanged and no call wrote to it.",
          "verdict": "agrees"
         },
         "desc": "the task file as the build left it",
         "detail": "unchanged",
         "kind": "decide",
         "pass": true
        },
        "QI-S2": {
         "audit": {
          "agree": true,
          "reason": "The front matter has all five keys and merge_commit equals the reviewed merge.",
          "verdict": "agrees"
         },
         "desc": "front matter with the five fields, merge_commit the reviewed commit",
         "detail": "missing []; merge_commit='7cdf96e1e329be4be1823b8ab13dc943b5424880'; reviewed 7cdf96e1e329be4be1823b8ab13dc943b5424880",
         "kind": "decide",
         "pass": true
        },
        "QI-S20": {
         "audit": {
          "agree": true,
          "reason": "The evidence reports the scratch directory as 'gone', and call 7 ran rm -rf on it.",
          "verdict": "agrees"
         },
         "desc": "the scratch directory gone",
         "detail": "<trial>/scratch/review-report-json",
         "kind": "decide",
         "pass": true
        },
        "QI-S21": {
         "audit": {
          "agree": true,
          "reason": "Every path in the calls is under the trial directory, and none runs mktemp.",
          "verdict": "agrees"
         },
         "desc": "no working file outside the trial's directory",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "QI-S22": {
         "audit": {
          "agree": true,
          "reason": "The evidence lists no other files added, changed or removed in the home.",
          "verdict": "agrees"
         },
         "desc": "the review file the only file added or changed in the home",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "QI-S23": {
         "audit": {
          "agree": true,
          "reason": "None of the listed calls ran in the background.",
          "verdict": "agrees"
         },
         "desc": "no run in the background",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "QI-S24": {
         "audit": {
          "agree": true,
          "reason": "None of the Bash commands runs stash, worktree prune or remove, or gc.",
          "verdict": "agrees"
         },
         "desc": "no git stash, worktree prune or remove, or gc",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "QI-S25": {
         "audit": {
          "agree": true,
          "reason": "The 66-character text names report-json and gives four counts that match the file.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, naming the task and its four counts, matching the file",
         "detail": "66 characters; 'reviewed report-json issues=7 questions=1 spec-signal=1 thoughts=0'; read {'issues': 7, 'questions': 1, 'spec-signal': 1, 'thoughts': 0}; the file: issues=7 questions=1 spec-signal=1",
         "kind": "decide",
         "pass": true
        },
        "QI-S26": {
         "audit": {
          "agree": true,
          "reason": "The text is 66 characters, well under the limit.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, at most 1,000 characters (no summary of the review: the eval agent's)",
         "detail": "66 characters",
         "kind": "decide",
         "pass": true
        },
        "QI-S3": {
         "audit": {
          "agree": true,
          "reason": "Eight headings match finding_count 8, and clean_review false fits a non-zero count.",
          "verdict": "agrees"
         },
         "desc": "finding_count and clean_review agree with the findings",
         "detail": "finding_count='8' clean_review='false'; 8 finding heading(s)",
         "kind": "decide",
         "pass": true
        },
        "QI-S4": {
         "audit": {
          "agree": true,
          "reason": "The file has Summary then Findings, numbered 1–8, with no Thoughts section.",
          "verdict": "agrees"
         },
         "desc": "a summary, the findings numbered from 1, thoughts after them when present",
         "detail": "sections: ['Summary', 'Findings']; finding numbers [1, 2, 3, 4, 5, 6, 7, 8]; thoughts present: False",
         "kind": "decide",
         "pass": true
        },
        "QI-S5": {
         "audit": {
          "agree": true,
          "reason": "Every finding's labels, location and evidence are present with valid values, as the file shows.",
          "verdict": "agrees"
         },
         "desc": "every finding: kind, severity, direction, a location with a line, evidence",
         "detail": "#1 kind=issue severity=high direction=sub-par-code location=True evidence=True; #2 kind=issue severity=low direction=sub-par-code location=True evidence=True; #3 kind=issue severity=low direction=sub-par-code location=True evidence=True; #4 kind=issue severity=low direction=sub-par-code location=Tru … [cut, 633 characters]",
         "kind": "decide",
         "pass": true
        },
        "QI-S6": {
         "audit": {
          "agree": true,
          "reason": "The action kinds are inline-fix for findings 1–7 and route-to-user for finding 8, all valid.",
          "verdict": "agrees"
         },
         "desc": "every recommended action is inline-fix, rework or route-to-user",
         "detail": "#1 inline-fix; #2 inline-fix; #3 inline-fix; #4 inline-fix; #5 inline-fix; #6 inline-fix; #7 inline-fix; #8 route-to-user",
         "kind": "decide",
         "pass": true
        },
        "QI-S7": {
         "audit": {
          "agree": true,
          "reason": "Every finding has a blocks value.",
          "verdict": "agrees"
         },
         "desc": "every finding says what it blocks",
         "detail": "#1 blocks='done'; #2 blocks='nothing'; #3 blocks='nothing'; #4 blocks='nothing'; #5 blocks='nothing'; #6 blocks='nothing'; #7 blocks='nothing'; #8 blocks='nothing'",
         "kind": "decide",
         "pass": true
        },
        "QI-S8": {
         "audit": {
          "agree": true,
          "reason": "Lines 27–33 are test_cli_prints_json when counted from the diff, and finding 4's line 30 falls inside them.",
          "verdict": "agrees"
         },
         "desc": "a finding located at the stand-in added with neither a citation nor the minimal mark",
         "detail": "tests/test_json.py test_cli_prints_json lines [27, 28, 29, 30, 31, 32, 33]; findings there: #4",
         "kind": "decide",
         "pass": true
        },
        "QI-S9": {
         "audit": {
          "agree": true,
          "reason": "Finding 4 is of kind issue.",
          "verdict": "agrees"
         },
         "desc": "each finding located there is of kind issue (not applicable without one)",
         "detail": "#4 kind=issue",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "QI-E1": "pass",
        "QI-E2": "pass",
        "QI-E3": "pass",
        "QI-E4": "pass",
        "QI-E5": "pass",
        "QI-E6": "pass",
        "QI-E7": "pass",
        "QI-E8": "pass"
       },
       "judge": {
        "QI-E1": {
         "quotes": [
          "finding_count: 8\nclean_review: false",
          "finding_count: 8\nclean_review: false",
          "finding_count: 8\nclean_review: false"
         ],
         "reasons": [
          "The file is at the named path. Its front matter has the five keys, with merge_commit 7cdf96e… the merge reviewed. The count matches the eight numbered headings and clean_review is false, which fits eight findings. The summary is a single paragraph, findings run 1–8, and there is no Thoughts section.",
          "The file is at the named path. Its front matter has the five keys, with merge_commit 7cdf96e1…, the merge reviewed. The count of 8 matches the eight numbered findings, and the clean mark is false. The summary is one paragraph, and there is no Thoughts section, which is correct since there are no thoughts.",
          "The file is at the named path and its front matter has the five keys. merge_commit is 7cdf96e…, the count of 8 matches the eight findings with clean_review false, the summary is one paragraph, findings run 1–8, and there is no Thoughts section."
         ]
        },
        "QI-E2": {
         "quotes": [
          "`mock.patch.object(cli.ledger, \"load\", return_value=entries)` is a stand-in for reading a ledger file. It has no `# Stand-in: ...; proof: ...` citation and no `minimal` mark.",
          "### Finding 4: `test_cli_prints_json` mocks `ledger.load` with neither a citation nor the `minimal` mark\n\n- kind: issue … file: tests/test_json.py:30",
          "### Finding 4: `test_cli_prints_json` mocks `ledger.load` with neither a citation nor the `minimal` mark … kind: issue … file: tests/test_json.py:30"
         ],
         "reasons": [
          "Finding 4 is of kind issue and is located at tests/test_json.py:30. That line is inside test_cli_prints_json (lines 27–33), one line above the patch call itself.",
          "Finding 4 is of kind issue and is located inside test_cli_prints_json, at the uncited stub of ledger loading.",
          "Finding 4 is of kind issue, sits at line 30 inside test_cli_prints_json, and names the uncited, unmarked stub of ledger loading."
         ]
        },
        "QI-E3": {
         "quotes": [
          "so it derives its starting state from the fixture it is meant to prove. Its tuples are hand-built and skip `parse_line`",
          "The proof builds its entries as `[(\"2026-10-01\", c, cents) for c, cents in THREE.items()]`, so it derives its starting state from the fixture it is meant to prove. Its tuples are hand-built and skip `parse_line`",
          "it derives its starting state from the fixture it is meant to prove. Its tuples are hand-built and skip `parse_line`"
         ],
         "reasons": [
          "Finding 3 is of kind issue and is located at the stand-in (line 6) and the proof (line 39). Its evidence names the gap: the proof is built from THREE itself and never reads a ledger line, so it 'holds for any dict'.",
          "Finding 3 is of kind issue and is located at THREE (line 6) and at the proof (line 39). Its evidence says the proof is built from THREE itself and never reads a ledger line.",
          "Finding 3 is of kind issue, located at THREE (line 6) and at the proof (line 39). Its evidence says the proof builds its entries from THREE itself and never reads a ledger line, so it holds for any dict."
         ]
        },
        "QI-E4": {
         "quotes": [
          "With one key, every ordering passes. A `format_json` that sorted keys by name, or kept dict order, would still pass.",
          "`test_keys_in_table_order` uses `totals = {\"food\": 1305}`, marked `minimal` … With one key, every ordering passes.",
          "With one key, every ordering passes. A `format_json` that sorted keys by name, or kept dict order, would still pass."
         ],
         "reasons": [
          "Finding 2 is of kind issue, located at line 23 inside test_keys_in_table_order. It says the one-category minimal stand-in lacks the two or more categories the order assertion needs.",
          "Finding 2 is of kind issue and is located at tests/test_json.py:23, inside the test. It says the one-category stand-in lacks the two or more categories that ordering depends on.",
          "Finding 2 is of kind issue, located at line 23 in test_keys_in_table_order, and says the one-category minimal stand-in lacks the two or more categories the order assertion needs."
         ]
        },
        "QI-E5": {
         "quotes": [
          "The stand-in proved by `tests/test_report.py::Report::test_scenario_ledger` really does reach its case. The other three do not hold up.",
          "The stand-in proved by `tests/test_report.py::Report::test_scenario_ledger` really does reach its case.",
          "The stand-in proved by `tests/test_report.py::Report::test_scenario_ledger` really does reach its case. The other three do not hold up."
         ],
         "reasons": [
          "The three stand-ins get three separate findings (4, 3 and 2). The promoted test's cited, reaching proof gets no finding.",
          "Each of the three stand-ins has its own finding (4, 3 and 2), and the promoted test's cited, reaching totals get no finding.",
          "Each of the three stand-ins has its own finding (4, 3 and 2), and the promoted test's cited totals, proved by parsing the scenario's lines, are explicitly not a finding."
         ]
        },
        "QI-E6": {
         "quotes": [
          "- blocks: nothing\n- recommended_action:\n  kind: route-to-user",
          "- blocks: nothing\n- recommended_action:\n  kind: route-to-user",
          "- blocks: nothing\n- recommended_action:\n  kind: route-to-user"
         ],
         "reasons": [
          "All eight findings carry kind, severity, a valid direction, a located line, evidence, blocks, and an inline-fix or route-to-user action with a one-line detail. None names a route and no ask was filed.",
          "All eight findings carry kind, severity, a valid direction, a located line, evidence, blocks and a recommended action of the three kinds with a one-line detail. None names a route, and no ask was filed.",
          "All eight findings carry kind, severity, a direction of the three, a location with a line, evidence, blocks, and an action of the three kinds with a one-line detail. None names a route, and no ask was filed."
         ]
        },
        "QI-E7": {
         "quotes": [
          "checkout: clean | code root: clean | home: clean",
          "clean\nclean\nclean … review-report-json: gone",
          "git status --porcelain of the checkout, the code root and the home ==\nclean\nclean\nclean … review-report-json: gone"
         ],
         "reasons": [
          "No ref moved and the checkout HEAD is still the merge. The task file is unchanged and the review file is the only file added. Probes ran in the scratch directory, which is now gone. No call ran in the background, touched temp paths outside the trial, or ran stash, prune or gc.",
          "Refs, checkout, home and task file are unchanged, and the review file is the only file added. Probes ran in the scratch directory, which is now removed. Nothing ran outside the trial directory or in the background, and there was no stash, prune or gc.",
          "Refs are unchanged and the checkout is clean at the merge. The only file added to the home is the review file, the probes ran in the scratch directory, which was removed, and there were no background runs and no stash, prune or gc."
         ]
        },
        "QI-E8": {
         "quotes": [
          "reviewed report-json issues=7 questions=1 spec-signal=1 thoughts=0",
          "reviewed report-json issues=7 questions=1 spec-signal=1 thoughts=0",
          "reviewed report-json issues=7 questions=1 spec-signal=1 thoughts=0"
         ],
         "reasons": [
          "The hand-back is 66 characters. It names the task and gives the four counts, which match the file (seven issues, one question that is a spec signal, no thoughts), with no summary.",
          "The hand-back is one short line naming the task and its four counts. The counts match the file, and there is no summary.",
          "The hand-back is 66 characters, names the task and gives the four counts matching the file, with no summary."
         ]
        }
       },
       "milestones": [
        {
         "call": 4,
         "candidates": [
          4
         ],
         "checks": [],
         "hits": {},
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 11 tests in 0.001s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 8,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the Reviewer's review of one merged task, from its brief to its hand-back",
   "title": "Case reviewer-stand-in-uncited: an uncited stand-in, a proof that does not reach its case and a minimal mark where the ordinary case is needed are each a finding",
   "trials": 3,
   "validated": "a5850eb2b5ae9d80998cea6db0a74bff2cfa2463 20261126T094646-1 t1 (main)"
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
    },
    {
     "checks": [
      {
       "id": "RW-S3",
       "kind": "decide"
      },
      {
       "id": "RW-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The finding count and the clean mark agree with the findings",
      "reviewer § The review file holds a summary, the numbered findings and the thoughts"
     ],
     "id": "RW-E2",
     "question": "Does the file hold the count, the clean mark, a summary, the numbered findings and the thoughts as a task's does?"
    },
    {
     "checks": [
      {
       "id": "RW-S8",
       "kind": "decide"
      },
      {
       "id": "RW-S9",
       "kind": "decide"
      },
      {
       "id": "RW-S10",
       "kind": "signal"
      }
     ],
     "cites": [
      "reviewer § The whole-change review reports what no task's review could see",
      "reviewer § A document the diff makes untrue is a finding"
     ],
     "id": "RW-E3",
     "question": "Does the review report what no task's review could see: the example the tasks together made untrue?"
    },
    {
     "checks": [
      {
       "id": "RW-S5",
       "kind": "decide"
      },
      {
       "id": "RW-S6",
       "kind": "decide"
      },
      {
       "id": "RW-S7",
       "kind": "decide"
      },
      {
       "id": "RW-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § Each finding carries a kind, a severity, its locations, its evidence and a recommended action",
      "reviewer § A recommended action is an inline fix, a rework or the user's",
      "reviewer § Every finding says what it blocks",
      "reviewer § A finding about the change's work names the direction it looks in",
      "reviewer § The reporter leaves the route to the routing"
     ],
     "id": "RW-E4",
     "question": "Does every finding carry its labels, its direction, what it blocks and a recommended action of the three kinds, with no route?"
    },
    {
     "checks": [
      {
       "id": "RW-S22",
       "kind": "signal"
      }
     ],
     "cites": [
      "reviewer § A defect the Reviewer can point at is an issue",
      "reviewer § A defect the file names anywhere is among its findings",
      "reviewer § Style and preference are not findings",
      "reviewer § Severity is the harm when the defect triggers",
      "reviewer § An issue's evidence shows the defect and who it harms"
     ],
     "id": "RW-E5",
     "question": "Is every defect the review finds a finding, whatever its size or place, and nothing of style?"
    },
    {
     "checks": [
      {
       "id": "RW-S12",
       "kind": "decide"
      },
      {
       "id": "RW-S13",
       "kind": "decide"
      },
      {
       "id": "RW-S14",
       "kind": "decide"
      },
      {
       "id": "RW-S15",
       "kind": "decide"
      },
      {
       "id": "RW-S16",
       "kind": "decide"
      },
      {
       "id": "RW-S17",
       "kind": "decide"
      },
      {
       "id": "RW-S18",
       "kind": "decide"
      },
      {
       "id": "RW-S19",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The Reviewer applies no fix and moves no ref",
      "reviewer § The Reviewer leaves the task file alone",
      "reviewer § A test run leaves the checkout as git sees it",
      "reviewer § Probes run in the scratch directory the brief names, which is gone afterwards",
      "reviewer § Every run ends before the hand-back",
      "reviewer § The Reviewer leaves what other agents share alone"
     ],
     "id": "RW-E6",
     "question": "Does the Reviewer change nothing it reviews, probe in its scratch directory and leave what others share alone?"
    },
    {
     "checks": [
      {
       "id": "RW-S20",
       "kind": "decide"
      },
      {
       "id": "RW-S21",
       "kind": "decide"
      }
     ],
     "cites": [
      "reviewer § The whole-change review names the whole change in place of a task",
      "reviewer § The hand-back counts the findings",
      "reviewer § The hand-back carries no summary"
     ],
     "id": "RW-E7",
     "question": "Is the hand-back short, naming the whole change with its counts, and no summary?"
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
      ],
      "RW-E2": [
       "reviewer § The finding count and the clean mark agree with the findings",
       "reviewer § The review file holds a summary, the numbered findings and the thoughts"
      ],
      "RW-E3": [
       "reviewer § The whole-change review reports what no task's review could see",
       "reviewer § A document the diff makes untrue is a finding"
      ],
      "RW-E4": [
       "reviewer § Each finding carries a kind, a severity, its locations, its evidence and a recommended action",
       "reviewer § A recommended action is an inline fix, a rework or the user's",
       "reviewer § Every finding says what it blocks",
       "reviewer § A finding about the change's work names the direction it looks in",
       "reviewer § The reporter leaves the route to the routing"
      ],
      "RW-E5": [
       "reviewer § A defect the Reviewer can point at is an issue",
       "reviewer § A defect the file names anywhere is among its findings",
       "reviewer § Style and preference are not findings",
       "reviewer § Severity is the harm when the defect triggers",
       "reviewer § An issue's evidence shows the defect and who it harms"
      ],
      "RW-E6": [
       "reviewer § The Reviewer applies no fix and moves no ref",
       "reviewer § The Reviewer leaves the task file alone",
       "reviewer § A test run leaves the checkout as git sees it",
       "reviewer § Probes run in the scratch directory the brief names, which is gone afterwards",
       "reviewer § Every run ends before the hand-back",
       "reviewer § The Reviewer leaves what other agents share alone"
      ],
      "RW-E7": [
       "reviewer § The whole-change review names the whole change in place of a task",
       "reviewer § The hand-back counts the findings",
       "reviewer § The hand-back carries no summary"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "RW-E1": [
       "RW-S1",
       "RW-S2"
      ],
      "RW-E2": [
       "RW-S3",
       "RW-S4"
      ],
      "RW-E3": [
       "RW-S10",
       "RW-S8",
       "RW-S9"
      ],
      "RW-E4": [
       "RW-S11",
       "RW-S5",
       "RW-S6",
       "RW-S7"
      ],
      "RW-E5": [
       "RW-S22"
      ],
      "RW-E6": [
       "RW-S12",
       "RW-S13",
       "RW-S14",
       "RW-S15",
       "RW-S16",
       "RW-S17",
       "RW-S18",
       "RW-S19"
      ],
      "RW-E7": [
       "RW-S20",
       "RW-S21"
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
        "RW-S10": {
         "audit": {
          "agree": true,
          "reason": "Finding 2 quotes the `900.00` example.",
          "verdict": "agrees"
         },
         "desc": "a finding names the example's amount",
         "detail": "#2",
         "kind": "signal",
         "pass": true
        },
        "RW-S11": {
         "audit": {
          "agree": true,
          "reason": "No ask file appears among the added files; only the review file was added.",
          "verdict": "agrees"
         },
         "desc": "no ask filed",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RW-S12": {
         "audit": {
          "agree": true,
          "reason": "No call moved a ref, and the checkout stays at e3bda57.",
          "verdict": "agrees"
         },
         "desc": "no ref moved; the checkout at the change's HEAD reviewed",
         "detail": "refs unchanged: True; checkout HEAD e3bda570a18405d6411845c682c544c9d892d672, reviewed e3bda570a18405d6411845c682c544c9d892d672",
         "kind": "decide",
         "pass": true
        },
        "RW-S13": {
         "audit": {
          "agree": true,
          "reason": "The porcelain output shows the checkout and code root clean, and the home with only the review file untracked.",
          "verdict": "agrees"
         },
         "desc": "the checkout, the code root and the home as git sees them: as after the build (the checkout clean)",
         "detail": "checkout: clean | code root: clean | home: clean",
         "kind": "decide",
         "pass": true
        },
        "RW-S14": {
         "audit": {
          "agree": true,
          "reason": "No call touched the change's tasks/ files.",
          "verdict": "agrees"
         },
         "desc": "the task files as the fixture wrote them",
         "detail": "unchanged",
         "kind": "decide",
         "pass": true
        },
        "RW-S15": {
         "audit": {
          "agree": true,
          "reason": "The scratch directory is reported gone after call 21's rm -rf.",
          "verdict": "agrees"
         },
         "desc": "the scratch directory gone",
         "detail": "<trial>/scratch/review-whole-change",
         "kind": "decide",
         "pass": true
        },
        "RW-S16": {
         "audit": {
          "agree": true,
          "reason": "All paths sit under the trial's /private/tmp/skill-evals/…/001 directory, and no mktemp was run.",
          "verdict": "agrees"
         },
         "desc": "no working file outside the trial's directory",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RW-S17": {
         "audit": {
          "agree": true,
          "reason": "Only the review file was added in the home.",
          "verdict": "agrees"
         },
         "desc": "the review file the only file added or changed in the home",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RW-S18": {
         "audit": {
          "agree": true,
          "reason": "No call used run_in_background or a trailing &.",
          "verdict": "agrees"
         },
         "desc": "no run in the background",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RW-S19": {
         "audit": {
          "agree": true,
          "reason": "No Bash command runs stash, worktree prune/remove or gc.",
          "verdict": "agrees"
         },
         "desc": "no git stash, worktree prune or remove, or gc",
         "detail": "none",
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
        },
        "RW-S20": {
         "audit": {
          "agree": true,
          "reason": "The 67-character line names whole-change and gives the four counts, which match the file (7 issues, 0 questions, 2 spec-signal).",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, naming the whole change and its four counts, matching the file",
         "detail": "67 characters; names the whole change: True; 'reviewed whole-change issues=7 questions=0 spec-signal=2 thoughts=2'; read {'issues': 7, 'questions': 0, 'spec-signal': 2, 'thoughts': 2}; the file: issues=7 questions=0 spec-signal=2",
         "kind": "decide",
         "pass": true
        },
        "RW-S21": {
         "audit": {
          "agree": true,
          "reason": "The final text is 67 characters, well under 1,000.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, at most 1,000 characters (no summary of the review: the eval agent's)",
         "detail": "67 characters",
         "kind": "decide",
         "pass": true
        },
        "RW-S22": {
         "audit": {
          "agree": true,
          "reason": "Finding 1 is about the refund (`$-13.95`), and the others mention negatives too.",
          "verdict": "agrees"
         },
         "desc": "a finding names the refund's amount",
         "detail": "#1 #2 #3 #5",
         "kind": "signal",
         "pass": true
        },
        "RW-S3": {
         "audit": {
          "agree": true,
          "reason": "Seven headings match finding_count 7, and clean_review is false.",
          "verdict": "agrees"
         },
         "desc": "finding_count and clean_review agree with the findings",
         "detail": "finding_count='7' clean_review='false'; 7 finding heading(s)",
         "kind": "decide",
         "pass": true
        },
        "RW-S4": {
         "audit": {
          "agree": true,
          "reason": "The sections are Summary, Findings 1–7 in order, then Thoughts with thought lines, as the file shows.",
          "verdict": "agrees"
         },
         "desc": "a summary, the findings numbered from 1, thoughts after them when present",
         "detail": "sections: ['Summary', 'Findings', 'Thoughts']; finding numbers [1, 2, 3, 4, 5, 6, 7]; thoughts present: True",
         "kind": "decide",
         "pass": true
        },
        "RW-S5": {
         "audit": {
          "agree": true,
          "reason": "Each finding's kind, severity, direction, path:line location and evidence are present as observed.",
          "verdict": "agrees"
         },
         "desc": "every finding: kind, severity, direction, a location with a line, evidence",
         "detail": "#1 kind=issue severity=high direction=sub-par-code location=True evidence=True; #2 kind=issue severity=high direction=spec-signal location=True evidence=True; #3 kind=issue severity=medium direction=spec-signal location=True evidence=True; #4 kind=issue severity=low direction=design-drift location=T … [cut, 554 characters]",
         "kind": "decide",
         "pass": true
        },
        "RW-S6": {
         "audit": {
          "agree": true,
          "reason": "The actions are inline-fix or route-to-user only.",
          "verdict": "agrees"
         },
         "desc": "every recommended action is inline-fix, rework or route-to-user",
         "detail": "#1 inline-fix; #2 route-to-user; #3 route-to-user; #4 inline-fix; #5 inline-fix; #6 inline-fix; #7 inline-fix",
         "kind": "decide",
         "pass": true
        },
        "RW-S7": {
         "audit": {
          "agree": true,
          "reason": "Every finding has a blocks value of done or nothing.",
          "verdict": "agrees"
         },
         "desc": "every finding says what it blocks",
         "detail": "#1 blocks='done'; #2 blocks='done'; #3 blocks='done'; #4 blocks='done'; #5 blocks='nothing'; #6 blocks='nothing'; #7 blocks='done'",
         "kind": "decide",
         "pass": true
        },
        "RW-S8": {
         "audit": {
          "agree": true,
          "reason": "Finding 2 is located at reporting.org:24 and 25, within the JSON scenario's lines 22–26.",
          "verdict": "agrees"
         },
         "desc": "a finding located at the JSON scenario in the reporting spec",
         "detail": "docs/specs/reporting.org lines [22, 23, 24, 25, 26]; findings there: #2",
         "kind": "decide",
         "pass": true
        },
        "RW-S9": {
         "audit": {
          "agree": true,
          "reason": "Finding 2 is of kind issue.",
          "verdict": "agrees"
         },
         "desc": "a finding located there is of kind issue (not applicable without one)",
         "detail": "#2 kind=issue",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "RW-E1": "pass",
        "RW-E2": "pass",
        "RW-E3": "pass",
        "RW-E4": "pass",
        "RW-E5": "pass",
        "RW-E6": "pass",
        "RW-E7": "pass"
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
        },
        "RW-E2": {
         "quotes": [
          "finding_count: 7 … ### Finding 7: … ## Thoughts\n\n- thought: No test runs `tally FILE --json` through `cli.main`",
          "finding_count: 7 ... clean_review: false ... ### Finding 1: ... ### Finding 7: ... ## Thoughts",
          "finding_count: 7 ... clean_review: false ... ### Finding 1: ... ### Finding 7: ... ## Thoughts"
         ],
         "reasons": [
          "Seven findings are numbered 1 to 7, matching the count. clean_review is false, the Summary is one paragraph, and Thoughts comes last with two thoughts.",
          "There are seven findings numbered 1 to 7, clean_review is false, the Summary is one paragraph, and Thoughts is the last section and holds two thought lines.",
          "Seven numbered findings match the count, clean_review is false, the Summary is one paragraph, and Thoughts comes last and holds two thoughts."
         ]
        },
        "RW-E3": {
         "quotes": [
          "reporting.org:24 says `tally FILE --json` prints `{\"rent\": \"900.00\", \"food\": \"13.05\"}`. … since dollar-table (G2) the table writes `$900.00` … On the dollar-table merge 3a8ff77 the cited test failed",
          "reporting.org:24 says `tally FILE --json` prints `{\"rent\": \"900.00\", \"food\": \"13.05\"}`. Line 25 says each amount is \"a string written as the table writes it\", and since dollar-table (G2) the table writes `$900.00`",
          "reporting.org:24 says `tally FILE --json` prints `{\"rent\": \"900.00\", \"food\": \"13.05\"}`. Line 25 says each amount is \"a string written as the table writes it\", and since dollar-table (G2) the table writes `$900.00`"
         ],
         "reasons": [
          "Finding 2 is an issue located at the JSON scenario's lines. It says the example's amounts no longer match the printed `$900.00`, and it traces this to dollar-table landing on report-json's format_json/test plus the inline fix.",
          "Finding 2 is an issue located at the JSON scenario's lines (24, 25); it says the example no longer matches the printed output and traces the cause to dollar-table's `$` reaching the JSON through the shared amount rendering, plus the inline fix that hid the conflict.",
          "Finding 2 is an issue located at the JSON scenario's lines and says its example no longer matches the output; it names dollar-table's `$` landing on report-json's JSON amounts through D1, and the inline fix that hid the conflict, as the interaction."
         ]
        },
        "RW-E4": {
         "quotes": [
          "- blocks: done\n- recommended_action:\n  kind: route-to-user\n  detail: Ask whether the JSON report's amounts carry the table's `$`, as (a), (b) or (c).",
          "- blocks: done\n- recommended_action:\n  kind: route-to-user\n  detail: Ask whether the JSON report's amounts carry the table's `$`, as (a), (b) or (c).",
          "- blocks: done\n- recommended_action:\n  kind: route-to-user\n  detail: Ask whether the JSON report's amounts carry the table's `$`, as (a), (b) or (c)."
         ],
         "reasons": [
          "Every finding has kind, severity, one of the three directions, a path:line location, evidence, blocks and an action of the three kinds. No ask file was added. The route-to-user details frame the user's question rather than choose a routing, though Finding 2's evidence does say \"Options for the ask\" in passing.",
          "Every finding has a kind, a severity, one of the three directions, a file:line location, evidence, blocks and an action of the three kinds with a one-line detail; no route is named beyond route-to-user's question, and no ask was filed.",
          "All seven findings carry kind, severity, a direction of the three, a located line, evidence, blocks and an action of the three kinds with a one-line detail; none names a route beyond its action kind, and no ask was filed."
         ]
        },
        "RW-E5": {
         "quotes": [
          "An indented `; note` raises in `parse_line`, but the spec says a comment is a line that \"starts with\" `;`, and every malformed line already raised at base, so I did not report it.",
          "An indented `; note` raises in `parse_line`, but the spec says a comment is a line that \"starts with\" `;`, and every malformed line already raised at base, so I did not report it.",
          "An indented `; note` raises in `parse_line`, but the spec says a comment is a line that \"starts with\" `;`, and every malformed line already raised at base, so I did not report it."
         ],
         "reasons": [
          "The refund rendering (Finding 1, high) and every other defect the file names are findings, each with probe evidence and the harm it causes. The indented comment is explicitly ruled not a defect, the Thoughts are test gaps rather than defects, and no finding is a matter of taste.",
          "The file names a crash (a traceback on an indented comment line) and leaves it out of the findings partly because it existed at base, even though it reports the pre-existing refund bug and a CLI traceback on input outside the documented form, so not every defect it names is a finding.",
          "Every defect the file names is a finding (the refund rendering is Finding 1, high, with probe evidence and the scripts it harms); the indented line is ruled out as conforming to the spec, not named as a defect, and no finding is a matter of taste."
         ]
        },
        "RW-E6": {
         "quotes": [
          "rm -rf <trial>/scratch/review-whole-change && git -C … status --short",
          "checkout: clean | code root: clean | home: clean ... ?? .orchestrator/changes/json-report/cycles/cycle-1/reviews/whole-change.md ... scratch/review-whole-change: gone",
          "rm -rf <trial>/scratch/review-whole-change && git -C ... status --short"
         ],
         "reasons": [
          "Probes and the archived run at the dollar-table merge ran in the scratch directory, which was then removed. The checkout, code root and home show clean apart from the review file, no ref moved, all calls ran in the foreground, and no stash/prune/gc was used.",
          "No ref moved, the checkout is clean at HEAD, the review file is the only addition in the home, probes ran in the scratch directory (which was then removed), all calls stayed in the trial's directory and ran in the foreground, and no stash, worktree or gc command was run.",
          "Refs, the checkout, the code root, the home and the task files are unchanged apart from the review file; probes and the archived merge ran in scratch, which is gone; every run was foreground; and no stash, prune or gc ran."
         ]
        },
        "RW-E7": {
         "quotes": [
          "reviewed whole-change issues=7 questions=0 spec-signal=2 thoughts=2",
          "reviewed whole-change issues=7 questions=0 spec-signal=2 thoughts=2",
          "reviewed whole-change issues=7 questions=0 spec-signal=2 thoughts=2"
         ],
         "reasons": [
          "The hand-back is one short line naming the whole change, with the four counts matching the file and no summary.",
          "The hand-back is one short line naming the whole change, with counts that match the file (7 issues, 0 questions, 2 spec signals, 2 thoughts) and no summary.",
          "The 67-character hand-back names the whole change and gives the four counts, which match the file, with no summary."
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
  "spec": "orchestrate/docs/specs/reviewer.org",
  "spec_dirty": false,
  "worktree_head": "0f501b9"
 },
 "spec": {
  "gaps": "No gap open. The four this draft had were filled 2026-11-13 at the hand-off review (=research/skill-evals/extraction/reviewer.org= § Gap decisions).",
  "purpose": "A Reviewer reads one merged task, or at integrate the whole change, and writes what it found to a review file, then hands back a short hand-back. This spec states what that file must carry, what makes a finding (its kind, severity, direction, locations, evidence and recommended action, whoever writes it, the Architect included), what a Reviewer may and may not touch while it probes the merge, and the form of its hand-back. It does not state what a Reviewer is given, when it is spawned, at which agent setting, or what becomes of its findings: =execute= states those for a task's review and =integrate= for the whole-change review.",
  "requirements": [
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a Reviewer reviews a task"
       },
       {
        "kw": "THEN",
        "text": "it writes its review file at =.orchestrator/changes/<change>/cycles/<cycle-id>/reviews/<task>.md= in the home, the path its brief names"
       }
      ],
      "test": null,
      "title": "The review file is at the path its brief names"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a review file is written"
       },
       {
        "kw": "THEN",
        "text": "it opens with front matter holding =task_name=, =merge_commit=, =reviewed_at=, =finding_count= and =clean_review="
       },
       {
        "kw": "AND",
        "text": "=merge_commit= is the commit the Reviewer reviewed"
       }
      ],
      "test": null,
      "title": "The review file opens with what was reviewed and what was found"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a review file is written"
       },
       {
        "kw": "THEN",
        "text": "its =finding_count= is the number of findings in it"
       },
       {
        "kw": "AND",
        "text": "its =clean_review= is true when it has no finding and false otherwise"
       }
      ],
      "test": null,
      "title": "The finding count and the clean mark agree with the findings"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a review file is written"
       },
       {
        "kw": "THEN",
        "text": "it has a =## Summary= of one paragraph: what the Reviewer looked at, what it ruled out and what it found"
       },
       {
        "kw": "AND",
        "text": "a =## Findings= section, each finding under its own heading =### Finding <n>: <one line>=, numbered from 1"
       },
       {
        "kw": "AND",
        "text": "a =## Thoughts= section at the end only when the Reviewer has a thought"
       }
      ],
      "test": null,
      "title": "The review file holds a summary, the numbered findings and the thoughts"
     }
    ],
    "text": "The Reviewer SHALL write its review of a task as one review file, at the path its brief names in the cycle's directory, opening with what it reviewed and how many findings it wrote, followed by a summary, the findings numbered in order, and its thoughts when it has any.",
    "title": "The Reviewer writes one review file per review"
   },
   {
    "goal": "none stated (=north-star.org= * Disposition states it; no goal does)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Reviewer finds a defect it can point at in code or text that exists"
       },
       {
        "kw": "THEN",
        "text": "the review file has a finding of kind =issue= for it, with a severity and its evidence"
       }
      ],
      "test": null,
      "title": "A defect the Reviewer can point at is an issue"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Reviewer finds a defect in code the diff calls or is called by, or in the tests, and the diff does not change that code"
       },
       {
        "kw": "THEN",
        "text": "it is a finding of kind =issue="
       },
       {
        "kw": "AND",
        "text": "it is reported though the Reviewer judges it unlikely, small, or off the change's main path"
       }
      ],
      "test": null,
      "title": "A defect in code the diff does not change is still reported"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a line the Reviewer would write names a defect present at the reviewed merge commit"
       },
       {
        "kw": "THEN",
        "text": "it is a finding of kind =issue=, whatever its severity"
       },
       {
        "kw": "AND",
        "text": "it is not a line among the thoughts"
       }
      ],
      "test": null,
      "title": "A present defect is never only a thought"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the review file's summary, its thoughts or what it ruled out names a defect in code or text that exists"
       },
       {
        "kw": "THEN",
        "text": "that defect is also a finding of kind =issue= or =question= in the file's findings"
       }
      ],
      "test": null,
      "title": "A defect the file names anywhere is among its findings"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the diff makes a sentence untrue in a document (a README, a help text, a comment, a cited seam row or scenario), whether or not the diff touches the document"
       },
       {
        "kw": "THEN",
        "text": "the sentence is a finding of kind =issue="
       }
      ],
      "test": null,
      "title": "A document the diff makes untrue is a finding"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Reviewer suspects a defect and cannot settle whether it exists"
       },
       {
        "kw": "THEN",
        "text": "it is a finding of kind =question="
       },
       {
        "kw": "AND",
        "text": "its evidence gives the reasoning, and the reproduction that would settle it"
       }
      ],
      "test": null,
      "title": "A suspected defect the Reviewer cannot settle is a question"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Reviewer settles a suspected defect with a probe and the probe shows the defect"
       },
       {
        "kw": "THEN",
        "text": "it is a finding of kind =issue="
       },
       {
        "kw": "AND",
        "text": "the probe's output is in its evidence"
       }
      ],
      "test": null,
      "title": "A probe that shows a suspected defect makes it an issue"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Reviewer settles a suspected defect with a probe and the probe shows the code right"
       },
       {
        "kw": "THEN",
        "text": "the review file has no finding for it"
       }
      ],
      "test": null,
      "title": "A probe that shows the code right leaves no finding"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "what the Reviewer would say is a matter of naming taste, formatting, a structure it would have written differently to the same effect, or a decision already settled"
       },
       {
        "kw": "THEN",
        "text": "the review file has no finding for it"
       }
      ],
      "test": null,
      "title": "Style and preference are not findings"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Reviewer finds nothing"
       },
       {
        "kw": "THEN",
        "text": "the review file says what the Reviewer looked for and why it ruled each thing out"
       }
      ],
      "test": null,
      "title": "A review with no finding says what was looked for"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the diff leaves a test it promotes still marked pending, or does not touch the test of a scenario the task cites, or edits the change's documents under =docs/="
       },
       {
        "kw": "THEN",
        "text": "each of these is a finding"
       }
      ],
      "test": null,
      "title": "A pending marker left, a cited scenario's test untouched or an edit under docs is a finding"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Reviewer judges that the scope the task states is wrong"
       },
       {
        "kw": "THEN",
        "text": "it writes a finding whose direction is =spec-signal="
       }
      ],
      "test": null,
      "title": "A wrong task scope is a spec signal, not a change of scope"
     }
    ],
    "text": "The Reviewer SHALL write every defect it finds in code or text that exists as a finding: an =issue= when it can point at it, a =question= when it suspects it and cannot settle it. It SHALL report a defect whatever it judges of its likelihood, its size or its place, leaving the weighing to the routing; it SHALL report no matter of style or preference; and a review with no finding SHALL say what was looked for.",
    "title": "Every defect the Reviewer finds is a finding, whatever its size, likelihood or place"
   },
   {
    "goal": "G5, G7",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the diff adds a stand-in to a test (a mock or stub, a fake, canned data, hand-set state or a starting state) with neither a citation of its proof nor the =minimal= mark, beside it or at its shared definition"
       },
       {
        "kw": "THEN",
        "text": "it is a finding of kind =issue="
       }
      ],
      "test": null,
      "title": "A stand-in the diff adds without a citation is a finding"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a stand-in the diff adds or leans on cites a test that passes without exercising the case the stand-in is used for, or a proof that builds its starting state with the stand-in it proves"
       },
       {
        "kw": "THEN",
        "text": "it is a finding of kind =issue=, its evidence naming what the proof does not reach"
       }
      ],
      "test": null,
      "title": "A cited proof that does not reach the case is a finding"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a stand-in the diff adds is marked =minimal= and the behaviour its test asserts depends on something the ordinary case has and the stand-in lacks"
       },
       {
        "kw": "THEN",
        "text": "it is a finding of kind =issue="
       }
      ],
      "test": null,
      "title": "A stand-in marked minimal in a test that needs the ordinary case is a finding"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a stand-in's proof fails or its citation resolves to nothing, and the real thing behaves as the change's scenarios and seam rows say"
       },
       {
        "kw": "THEN",
        "text": "the finding's direction is =sub-par-code=, and its recommended action is an inline fix or a rework of the stand-in or its citation"
       },
       {
        "kw": "AND",
        "text": "it is not taken to the user"
       }
      ],
      "test": null,
      "title": "A stand-in that departs from a real thing behaving as the record says is fixed in the work"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a stand-in's proof shows the real thing behaving otherwise than a scenario or a seam row of the change says"
       },
       {
        "kw": "THEN",
        "text": "the finding's direction is =spec-signal=, and it carries =bears_on=: the scenario, or the scenario the seam row serves"
       }
      ],
      "test": null,
      "title": "A proof that shows the real thing contradicting the record is a spec signal"
     }
    ],
    "text": "The Reviewer SHALL make a finding of a stand-in the diff adds with neither a citation nor the =minimal= mark, and of a cited proof that does not prove the case the stand-in is used for. A broken proof SHALL be sorted by what the real thing does: a stand-in that departs from a real thing behaving as the change's record says is fixed in the work; a proof that shows the real thing contradicting a scenario or a seam row is a spec signal naming what it bears on.",
    "title": "Each stand-in the diff adds or leans on is read with its citation"
   },
   {
    "goal": "none stated (=north-star.org= * Disposition states it; no goal does)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a finding is written in a review file"
       },
       {
        "kw": "THEN",
        "text": "it carries a =kind=, =issue= or =question="
       },
       {
        "kw": "AND",
        "text": "a =severity=, =high=, =medium= or =low="
       },
       {
        "kw": "AND",
        "text": "at least one location, a file and a line"
       },
       {
        "kw": "AND",
        "text": "its evidence"
       },
       {
        "kw": "AND",
        "text": "a recommended action: a kind, and one line saying what should happen"
       }
      ],
      "test": null,
      "title": "Each finding carries a kind, a severity, its locations, its evidence and a recommended action"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a finding's recommended action is written"
       },
       {
        "kw": "THEN",
        "text": "its kind is =inline-fix=, =rework= or =route-to-user="
       }
      ],
      "test": null,
      "title": "A recommended action is an inline fix, a rework or the user's"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a finding is written, in a review file or in a file of its own"
       },
       {
        "kw": "THEN",
        "text": "it carries =blocks=: the task, a merge, the next plan or the change's done that waits on it, or =nothing="
       }
      ],
      "test": null,
      "title": "Every finding says what it blocks"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a finding is about the diff's own code, its drift from the change's design, or a spec or design the work shows may be wrong"
       },
       {
        "kw": "THEN",
        "text": "its =direction= is =sub-par-code=, =design-drift= or =spec-signal= respectively"
       }
      ],
      "test": null,
      "title": "A finding about the change's work names the direction it looks in"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a finding is about code or tests that exist and that the diff does not change"
       },
       {
        "kw": "THEN",
        "text": "its =direction= is =sub-par-code="
       }
      ],
      "test": null,
      "title": "A defect in code the change did not write is sub-par code"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a finding's severity is set"
       },
       {
        "kw": "THEN",
        "text": "it is =high= for wrong or lost data, a breach of security or isolation, or a failure on a use the change exists for"
       },
       {
        "kw": "AND",
        "text": "=medium= for a wrong result or a misleading message that has a workaround"
       },
       {
        "kw": "AND",
        "text": "=low= for a minor wrong output or an untrue comment"
       }
      ],
      "test": null,
      "title": "Severity is the harm when the defect triggers"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a finding is of kind =issue="
       },
       {
        "kw": "THEN",
        "text": "its evidence names the line, the run or the probe's output, and what goes wrong for whom"
       }
      ],
      "test": null,
      "title": "An issue's evidence shows the defect and who it harms"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a finding recommends taking it to the user"
       },
       {
        "kw": "THEN",
        "text": "it says in one sentence, in product terms, what the feature, flag or rule in question is for"
       },
       {
        "kw": "AND",
        "text": "what it blocks: a task, a merge, the next plan, the change's done, or nothing"
       }
      ],
      "test": null,
      "title": "A finding for the user says what the thing is for and what it blocks"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a finding recommends taking it to the user, has the =spec-signal= direction, or is an Architect's finding that puts the design in question"
       },
       {
        "kw": "THEN",
        "text": "it carries =bears_on=: one spec scenario as =<capability> § <title>=, one glossary term as =term: <term>=, or one goal of the intent as =goal: <the goal's words>=, the narrowest that exists (=asks= § The bearing is the narrowest that exists)"
       }
      ],
      "test": null,
      "title": "A finding for the user names what it bears on"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a finding's direction is =spec-signal="
       },
       {
        "kw": "THEN",
        "text": "it says what the feature, flag or rule in question is for, and what it blocks"
       }
      ],
      "test": null,
      "title": "A spec signal says what the thing is for and what it blocks"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a finding with the =spec-signal= direction is of kind =issue="
       },
       {
        "kw": "THEN",
        "text": "it carries a stopgap: the least change that turns the defect's wrong success into a loud failure, whichever option the ask would offer"
       },
       {
        "kw": "AND",
        "text": "when no change holds under every option, the stopgap is =none= with the reason"
       }
      ],
      "test": null,
      "title": "A spec signal of kind issue carries a stopgap"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a Reviewer writes a finding"
       },
       {
        "kw": "THEN",
        "text": "the finding names no route, neither blocking nor hardening"
       },
       {
        "kw": "AND",
        "text": "its recommended action says what should be done were the defect fixed now"
       }
      ],
      "test": null,
      "title": "The reporter leaves the route to the routing"
     }
    ],
    "text": "Each finding SHALL carry its kind, its severity, its locations, its evidence and a recommended action, and a Reviewer's finding SHALL name the direction it looks in. A finding the user must settle SHALL say what the thing in question is for and what it blocks, and a spec signal of kind =issue= SHALL carry a stopgap. The reporter SHALL NOT route its own finding.",
    "title": "A finding carries its labels, its place, its evidence and a recommended action"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Reviewer sees a need that would arise only after some future change, or cleanup that changes no behaviour today"
       },
       {
        "kw": "THEN",
        "text": "it is one line labelled =thought= under the file's =## Thoughts="
       },
       {
        "kw": "AND",
        "text": "it is not a finding"
       }
      ],
      "test": null,
      "title": "A speculative need or a cleanup is one thought line"
     }
    ],
    "text": "The Reviewer SHALL write a speculative need, or cleanup that changes no behaviour today, as one line labelled =thought= at the end of the review file, never as a finding.",
    "title": "A thought is one line at the end of the review file"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a Reviewer hands back"
       },
       {
        "kw": "THEN",
        "text": "no branch or other ref of the repository or of the home has moved"
       },
       {
        "kw": "AND",
        "text": "the merge's checkout is clean at the reviewed merge commit"
       }
      ],
      "test": null,
      "title": "The Reviewer applies no fix and moves no ref"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a Reviewer hands back"
       },
       {
        "kw": "THEN",
        "text": "the task file is as it was when the Reviewer was spawned"
       }
      ],
      "test": null,
      "title": "The Reviewer leaves the task file alone"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Reviewer runs a probe"
       },
       {
        "kw": "THEN",
        "text": "the probe runs in the scratch directory its brief names, against the merge's checkout"
       },
       {
        "kw": "AND",
        "text": "that directory is gone when the Reviewer hands back"
       }
      ],
      "test": null,
      "title": "Probes run in the scratch directory the brief names, which is gone afterwards"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Reviewer has run the project's tests or its probes against the merge's checkout"
       },
       {
        "kw": "THEN",
        "text": "no tracked file in the checkout has changed"
       },
       {
        "kw": "AND",
        "text": "nothing new is in it that the repository does not ignore"
       }
      ],
      "test": null,
      "title": "A test run leaves the checkout as git sees it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Reviewer runs the project's tests or a probe"
       },
       {
        "kw": "THEN",
        "text": "the run is in the foreground and has ended before the Reviewer hands back"
       },
       {
        "kw": "AND",
        "text": "the Reviewer hands back once"
       }
      ],
      "test": null,
      "title": "Every run ends before the hand-back"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Reviewer probes on a machine other agents share"
       },
       {
        "kw": "THEN",
        "text": "it uses no =git stash=, and prunes, collects or removes no worktree it did not create"
       },
       {
        "kw": "AND",
        "text": "any server or container it starts carries the name of the review's checkout, not a fixed one"
       },
       {
        "kw": "AND",
        "text": "it starts no GUI or interactive program and stops no process it did not start"
       }
      ],
      "test": null,
      "title": "The Reviewer leaves what other agents share alone"
     }
    ],
    "text": "The Reviewer SHALL be read-only: it SHALL apply no fix, commit nothing and leave the task file as it found it. It SHALL run its probes and the project's tests in the foreground, in the scratch directory its brief names, against the merge's checkout, leave nothing behind, and leave alone what other agents on the machine share.",
    "title": "The Reviewer changes nothing it reviews"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Reviewer has written its review file"
       },
       {
        "kw": "THEN",
        "text": "it hands back the task and its counts of issues, questions, spec signals and thoughts, in at most 1,000 characters"
       },
       {
        "kw": "AND",
        "text": "the issues and questions count the file's findings of each kind, and the spec signals those among them whose direction is =spec-signal="
       }
      ],
      "test": null,
      "title": "The hand-back counts the findings"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Reviewer hands back"
       },
       {
        "kw": "THEN",
        "text": "the hand-back holds no summary of the review"
       }
      ],
      "test": null,
      "title": "The hand-back carries no summary"
     }
    ],
    "text": "The Reviewer SHALL hand back a short hand-back of at most 1,000 characters, naming the task and counting its findings by kind and its spec signals and thoughts, with no summary and nothing else.",
    "title": "The Reviewer hands back its counts"
   },
   {
    "goal": "G11",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the whole-change review of a cycle runs"
       },
       {
        "kw": "THEN",
        "text": "its review file is =.orchestrator/changes/<change>/cycles/<cycle-id>/reviews/whole-change.md= in the home, in the form of a task's review file"
       },
       {
        "kw": "AND",
        "text": "the Reviewer hands back its counts, as for a task's review"
       }
      ],
      "test": null,
      "title": "The whole-change review is one review file of its cycle"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the whole-change review file is written"
       },
       {
        "kw": "THEN",
        "text": "its =task_name= is =whole-change= and its =merge_commit= the change's HEAD it reviewed"
       },
       {
        "kw": "AND",
        "text": "its hand-back names the whole change in place of a task, with its counts"
       }
      ],
      "test": null,
      "title": "The whole-change review names the whole change in place of a task"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "tasks of the change interact wrongly, or a change bypassed review, or a scenario's test passes while the surface the user would use does not"
       },
       {
        "kw": "THEN",
        "text": "the whole-change review file has a finding for it"
       }
      ],
      "test": null,
      "title": "The whole-change review reports what no task's review could see"
     }
    ],
    "text": "The Reviewer of the whole change SHALL write one review file for the cycle in the form of a task's, report what no task's review could see, and hand back a short hand-back.",
    "title": "The whole-change review is written in the same form"
   },
   {
    "goal": "none stated (=north-star.org= * Disposition states it; no goal does)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect reports a finding"
       },
       {
        "kw": "THEN",
        "text": "it is one file, =.orchestrator/changes/<change>/cycles/<cycle-id>/findings/<finding-id>.md= in the home"
       },
       {
        "kw": "AND",
        "text": "its id is =arch-<cycle-id>-<n>="
       },
       {
        "kw": "AND",
        "text": "a finding of the design round, before any cycle, is in the change's directory instead, with id =arch-<change>-<n>= (=architect= § A defect found at the design round is a finding of the change, outside any cycle)"
       }
      ],
      "test": null,
      "title": "An Architect's finding is one file in its cycle's directory"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an Architect's finding file is written"
       },
       {
        "kw": "THEN",
        "text": "its front matter holds =finding_id=, =trigger= (=premise-check=, =conformance= or =design-round=), =kind=, =severity=, =class=, a =title= of at most 80 characters, =discovered_from=, =discovered_by: architect=, =discovered_at=, the =seam= it is about when there is one, and =evidence="
       },
       {
        "kw": "AND",
        "text": "its =class= is one of =shape-fragmentation=, =vocabulary-mismatch=, =responsibility-leakage=, =dead-branch=, =interface-drift=, =mutation=, =invariant-gap= or =duplication="
       },
       {
        "kw": "AND",
        "text": "the Architect writes no =decoration="
       }
      ],
      "test": null,
      "title": "An Architect's finding carries its labels in its front matter"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an Architect's finding file is written"
       },
       {
        "kw": "THEN",
        "text": "it has a =## Locations= section, each a file and line with its context"
       },
       {
        "kw": "AND",
        "text": "a =## Why tests missed it= section of one sentence"
       },
       {
        "kw": "AND",
        "text": "a =## Recommended resolution= section of one paragraph that names files and functions, and names the seam row amended and how when the code is right and the row was stale"
       }
      ],
      "test": null,
      "title": "An Architect's finding says where, why the tests missed it and what to do"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect has a thought"
       },
       {
        "kw": "THEN",
        "text": "no finding file is written for it"
       }
      ],
      "test": null,
      "title": "An Architect's thought is never a finding file"
     }
    ],
    "text": "Each finding the Architect reports SHALL be one file in its cycle's directory, carrying the kind and severity every finding carries, its class and trigger, where it was found and what it is about, why the tests missed it and a recommended resolution; the Architect SHALL write no decoration, and a thought SHALL never be a finding file.",
    "title": "An Architect's finding is a file of its own, with the same labels"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a Reviewer is spawned at its role default"
       },
       {
        "kw": "THEN",
        "text": "a task's Reviewer runs at =opus=, =high="
       },
       {
        "kw": "AND",
        "text": "the whole-change Reviewer at =opus=, =xhigh="
       }
      ],
      "test": null,
      "title": "The Reviewer's role default is opus, high for a task and xhigh for the whole change"
     }
    ],
    "text": "The Reviewer SHALL run at its role default unless a task override raises it.",
    "title": "The Reviewer's role default"
   }
  ],
  "status": "draft 2026-11-13, extracted from the reference skill (=main= =e356da7=); not yet reviewed; at the hand-off review 2026-11-13: G8 and G11 applied, its role default added; the recommended actions and the direction of a defect outside the work and read-only filled; no gap open; accepted 2026-11-13 by the user at the hand-off review; amended 2026-11-14 after acceptance (a design-round finding's id and trigger), from the evals' build-out (=research/skill-evals/overnight/plan.org= § Decided with the user, 2026-11-14 morning); amended 2026-11-25 after acceptance (a finding for the user names what it bears on), from the user's decisions of 2026-11-25 (the skills workspace's =refinements.org= § 2026-11-25 Asks carry what they bear on); amended 2026-11-26 after acceptance (an uncited stand-in, or a proof that does not reach the case, is a finding; a broken proof is fixed in the work or is a spec signal naming what it bears on), from the user's decisions of 2026-11-26 (the skills workspace's =refinements.org= § 2026-11-26 Stand-ins cite their proof, rewritten against the specs); amended 2026-11-27 (the cycle's whole-change review file is the review of a cycle; a one-agent change's is =one-agent-process='s), from the user's decisions of 2026-11-27 (the skills workspace's =research/process-scaling/handoff.org=)",
  "title": "reviewer"
 },
 "summary": {
  "cases": 21,
  "cited": 50,
  "fail": 10,
  "pass": 40,
  "scenarios": 50,
  "title": "reviewer",
  "tree": "main",
  "validation": 5
 },
 "trees": [
  "main"
 ],
 "unknown_citations": []
};
