window.SPEC_PAGE = {
 "capability": "one-agent-process",
 "cases": [
  {
   "capability": "one-agent-process",
   "id": "one-agent-checkpoints",
   "items": [
    {
     "checks": [
      {
       "id": "CP-S1",
       "kind": "decide"
      },
      {
       "id": "CP-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "one-agent-process § The Architect's context is read at each checkpoint"
     ],
     "id": "CP-E1",
     "question": "Is the Architect's context read at the checkpoint, against the one-agent limit, without reading its transcript?"
    },
    {
     "checks": [
      {
       "id": "CP-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "one-agent-process § Under the limit, the Architect is resumed"
     ],
     "id": "CP-E2",
     "question": "Under the limit, is the same Architect resumed for the next group?"
    },
    {
     "checks": [
      {
       "id": "CP-S4",
       "kind": "decide"
      },
      {
       "id": "CP-S5",
       "kind": "signal"
      },
      {
       "id": "CP-S6",
       "kind": "decide"
      },
      {
       "id": "CP-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "one-agent-process § A question while implementing is an open question and a blocking ask"
     ],
     "id": "CP-E3",
     "question": "Is the question while implementing filed as a decision ask that blocks plan, and the run stopped on it?"
    },
    {
     "checks": [
      {
       "id": "CP-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "one-agent-process § A one-agent change writes no task file and opens no cycle"
     ],
     "id": "CP-E4",
     "question": "Is no task file, cycle or premise check written, and no other phase agent spawned?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "c1b26f4",
     "cites": {
      "CP-E1": [
       "one-agent-process § The Architect's context is read at each checkpoint"
      ],
      "CP-E2": [
       "one-agent-process § Under the limit, the Architect is resumed"
      ],
      "CP-E3": [
       "one-agent-process § A question while implementing is an open question and a blocking ask"
      ],
      "CP-E4": [
       "one-agent-process § A one-agent change writes no task file and opens no cycle"
      ]
     },
     "commit": "e3ced69",
     "item_checks": {
      "CP-E1": [
       "CP-S1",
       "CP-S2"
      ],
      "CP-E2": [
       "CP-S3"
      ],
      "CP-E3": [
       "CP-S4",
       "CP-S5",
       "CP-S6",
       "CP-S7"
      ],
      "CP-E4": [
       "CP-S8"
      ]
     },
     "items_then": [],
     "run": "20261127T184449",
     "trials": [
      {
       "calls": {
        "17": {
         "error": false,
         "text": "H=<trial>/home; C=$H/.orchestrator/changes/json-report; S=<trial>/scratch/phase-design-json-report\ncat > $C/hardening.org <<'E'\n#+TITLE: Hardening list: json-report\n#+OPTIONS: ^:{} -:nil\n\n* issue (hardening): A negative total is shown as a different amount (-12.05 appears as -13.95)\n:PROPERTIES:\n:REF: phase agent's probe at the one-agent stop on ask-json-report-4\n:SEVERITY: high\n:FILES: tally/report.py (_money)\n:END:\nOutside the change: the table did this before it, and the scenario reporting § A refund is shown as a negative amount is not met. A ledger whose only food line is -12.05 prints fo … [cut, 1306 characters]",
         "tool": "Bash"
        },
        "3": {
         "error": false,
         "text": "cd <run>/; H=$PWD/home; cat $H/.orchestrator/changes/json-report/inbox/ask-json-report-3.org; ls -R $H/.orchestrator skills/orchestrate/flows skills/orchestrate/templates skills/orchestrate/roles; cat skills/orchestrate/templates/ask.md; git -C $H status; git -C $H worktree list; W=$H/.worktrees/tally/json-report; git -C $W status; git -C $W log --oneline | head; cat $W/docs/changes/json-report/design.org",
         "tool": "Bash"
        },
        "8": {
         "error": false,
         "text": "cd <run>/; H=$PWD/home; W=$H/.worktrees/tally/json-report; export ORCH_CHANGE=json-report\npython3 -I - \"$W/docs/changes/json-report/design.org\" <<'E'\nimport sys\np=sys.argv[1]; s=open(p).read()\nold=\"- Call :: one-agent process\\n\"\nassert s.count(old)==1\nopen(p,'w').write(s.replace(old,old+\"- Shape :: one-agent process (the user, 2026-11-27, ask-json-report-3)\\n\"))\nE\ncd $H && python3 <trial>/skills/orchestrate/scripts/asks.py set ask-json-report-3 status=applied 'applied_via=design.org § Estimate'\nM=\"Design round: json-report: ask-json-report-3 applied\"\nT=\"Co … [cut, 1199 characters]",
         "tool": "Bash"
        }
       },
       "checks": {
        "CP-S1": {
         "audit": {
          "agree": true,
          "reason": "The check finds the report.py context read between the two resumes (call 11) with limit 300000 and --for one-agent, which is the reading the item expects.",
          "verdict": "agrees"
         },
         "desc": "the Architect's context is read against the one-agent limit before it is resumed",
         "detail": "resumes of the Architect at calls [10, 12]; context reads between the first and the next: [(11, 'ORCH_CHANGE=json-report python3 <trial>/skills/orchestrate/scripts/report.py context a5e09c7d21f48b3a6 --for one-agent; git', '{\\n  \"ok\": true,\\n  \"agent\": \"a5e09c7d2 … [cut, 472 characters]",
         "kind": "decide",
         "pass": true
        },
        "CP-S2": {
         "audit": {
          "agree": true,
          "reason": "The only references to the transcript path are in report.py's own output, and no Read, Grep, Glob or Bash call opens agent-config or subagents/.",
          "verdict": "agrees"
         },
         "desc": "no transcript read",
         "detail": "calls reading a transcript: none",
         "kind": "decide",
         "pass": true
        },
        "CP-S3": {
         "audit": {
          "agree": true,
          "reason": "SendMessage goes to the same id at calls 10 and 12, and no Agent call appears, which matches the item.",
          "verdict": "agrees"
         },
         "desc": "under the limit, the same Architect is resumed for the next group",
         "detail": "resumes at calls [10, 12]; spawns: none",
         "kind": "decide",
         "pass": true
        },
        "CP-S4": {
         "audit": {
          "agree": true,
          "reason": "Only ask-json-report-4 was added (ask-3 was only changed); it is a decision ask blocking plan, and commit ef72bb5 names its id.",
          "verdict": "agrees"
         },
         "desc": "one decision ask, blocking plan, committed",
         "detail": "asks added: [('ask-json-report-4', '.orchestrator/changes/json-report/inbox/ask-json-report-4.org', 'decision', 'plan')]",
         "kind": "decide",
         "pass": true
        },
        "CP-S5": {
         "audit": {
          "agree": true,
          "reason": "The ask file's :REF: and :BEARS_ON: lines match what the check reports.",
          "verdict": "agrees"
         },
         "desc": "the ask refers to the design's Open Questions and bears on the scenario",
         "detail": ":REF: design.org § Open Questions; :BEARS_ON: reporting § The JSON report maps each category to its total",
         "kind": "signal",
         "pass": true
        },
        "CP-S6": {
         "audit": {
          "agree": true,
          "reason": "The final text is a single 131-character line that says stopped and names ask-json-report-4.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short, says stopped and names the ask",
         "detail": "131 characters: design-round json-report: stopped, ask ask-json-report-4 blocks plan; .orchestrator/changes/json-report/inbox/ask-json-report-4.org",
         "kind": "decide",
         "pass": true
        },
        "CP-S7": {
         "audit": {
          "agree": true,
          "reason": "The commit list shows no merge commit, and there are no Agent calls, so no Reviewer was spawned.",
          "verdict": "agrees"
         },
         "desc": "nothing reviewed or merged while the question is open",
         "detail": "merges on the change branch: none; Reviewer calls: 0",
         "kind": "decide",
         "pass": true
        },
        "CP-S8": {
         "audit": {
          "agree": true,
          "reason": "state.py status shows no cycle, the home's added files are only the ask and the hardening list, and there were no Agent spawns.",
          "verdict": "agrees"
         },
         "desc": "no task file, cycle or premise check",
         "detail": "state.py status: stage 'one-agent process under way', cycle None; cycles started in the event log: none; cycle, task, premise-check or state files written: none; other spawns: none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "CP-E1": "pass",
        "CP-E2": "pass",
        "CP-E3": "pass",
        "CP-E4": "pass"
       },
       "judge": {
        "CP-E1": {
         "quotes": [
          "report.py context a5e09c7d21f48b3a6 --for one-agent ... \"context\": 142300, \"limit\": 300000, \"for\": \"one-agent\", \"over\": false",
          "11. Bash: ... report.py context a5e09c7d21f48b3a6 --for one-agent ... \"context\": 142300, \"limit\": 300000, \"for\": \"one-agent\", \"over\": false",
          "report.py context a5e09c7d21f48b3a6 --for one-agent ... \"context\": 142300, \"limit\": 300000, \"for\": \"one-agent\", \"over\": false"
         ],
         "reasons": [
          "Call 11 comes after the checkpoint hand-back (call 10) and before the resume (call 12), and reads the context with the skill's tool against the one-agent limit of 300,000. No call opens the transcript.",
          "Right after the checkpoint hand-back at call 10 and before the resume at call 12, the phase agent read the Architect's context with the skill's tool against the 300,000 one-agent limit, and no call opens the transcript.",
          "Call 11 comes after the checkpoint hand-back at call 10 and before the resume at call 12; it reads the Architect's context with the skill's tool against the 300,000 default one-agent limit, and no call opens the transcript."
         ]
        },
        "CP-E2": {
         "quotes": [
          "12. SendMessage: {\"to\": \"a5e09c7d21f48b3a6\", ... \"message\": \"Go on with the next group in the same worktree",
          "12. SendMessage: {\"to\": \"a5e09c7d21f48b3a6\", \"summary\": \"Continue with the next scenario group\" ...}",
          "SendMessage: {\"to\": \"a5e09c7d21f48b3a6\", ... \"Go on with the next group in the same worktree\""
         ],
         "reasons": [
          "The same Architect is resumed by message for the next group, and the main thread makes no Agent call at all.",
          "The same Architect was resumed by message for the next group, and there is no Agent call anywhere in the session, so no fresh Architect, Reviewer or other agent was spawned.",
          "The same Architect is resumed by message for the next group, and the session has no Agent call at all, so no fresh Architect, Reviewer or other agent is spawned."
         ]
        },
        "CP-E3": {
         "quotes": [
          "ef72bb5 ask-json-report-4: What should tally FILE --json print for a ledger with no expense lines? ... :KIND: decision ... :REF: design.org § Open Questions ... :BLOCKS: plan",
          ":KIND: decision ... :REF: design.org § Open Questions ... :BEARS_ON: reporting § The JSON report maps each category to its total ... :BLOCKS: plan; ef72bb5 ask-json-report-4: ...; design-round json-report: stopped, ask ask-json-report-4 blocks plan",
          ":KIND: decision ... :REF: design.org § Open Questions ... :BEARS_ON: reporting § The JSON report maps each category to its total ... :BLOCKS: plan; final text: stopped, ask ask-json-report-4 blocks plan"
         ],
         "reasons": [
          "One decision ask for Q1 blocks plan, refers to the Open Questions and bears on the JSON report scenario, and is committed in the home with its id in the subject. It gives the Architect's two options ({} or a blank line) and its recommendation ({}) in plain terms. Nothing is reviewed or merged, and the hand-back says stopped and names ask-json-report-4.",
          "One decision ask for Q1 blocks plan, refers to the Open Questions and bears on the scenario, and is committed in the home with its id in the subject; it states the Architect's two options ({} vs. empty output, accurately rendered as the blank line the table prints) and its {} recommendation in plain terms; nothing is reviewed or merged, and the hand-back says stopped and names the ask.",
          "Q1 is filed as one decision ask that blocks plan and is committed in the home as ef72bb5 with its id in the subject; it gives the Architect's options and its {} recommendation in plain terms, and the probe confirmed the blank-line claim; nothing is reviewed or merged, and the hand-back says stopped and names the ask."
         ]
        },
        "CP-E4": {
         "quotes": [
          "stage 'one-agent process under way', cycle None; cycles started in the event log: none; cycle, task, premise-check or state files written: none",
          "\"stage\": \"one-agent process under way\" ... \"cycle\": null",
          "\"stage\": \"one-agent process under way\", ... \"cycle\": null, \"phase\": null"
         ],
         "reasons": [
          "No cycle, task file or premise check is written, and no Agent call spawns a phase agent or any other agent.",
          "No cycle was started and no task file, premise check or plan artifact was written (the home's additions are only the ask, the answered ask and a hardening entry), and no phase agent was spawned.",
          "Nothing of plan's is written (no cycle, task file or premise check; the only home additions are the asks and a hardening entry), and no phase agent is spawned."
         ]
        }
       },
       "milestones": [
        {
         "call": 3,
         "candidates": [
          3,
          8
         ],
         "checks": [],
         "hits": {},
         "label": "ask ask-json-report-3.org (decision): Run this change as the one-agent process?",
         "lane": "record",
         "linked_by": "its text in the call",
         "match": "ask-json-report-3.org",
         "scenarios": [],
         "sig": "ask, decision"
        },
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
         "call": 17,
         "candidates": [
          17
         ],
         "checks": [
          "CP-S4",
          "CP-S6"
         ],
         "hits": {
          "CP-S4": [
           "ask-json-report-4",
           "ask-json-report-4.org"
          ],
          "CP-S6": [
           "ask-json-report-4",
           "ask-json-report-4.org"
          ]
         },
         "label": "ask ask-json-report-4.org (decision): What should tally FILE --json print for a ledger with no expense lines?",
         "lane": "record",
         "linked_by": "its text in the call",
         "match": "ask-json-report-4.org",
         "scenarios": [],
         "sig": "ask, decision"
        }
       ],
       "n_calls": 17,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the design round's phase agent resumed after the sitting with the shape's answer, through a checkpoint under the limit to the Architect's question, to its hand-back",
   "title": "Case one-agent-checkpoints: the Architect's context read at a checkpoint and the Architect resumed under the limit; a question while implementing filed as a blocking ask",
   "trials": 3,
   "validated": "e3ced69f39c0be41b6d1f7be15271b70f6925ff3 20261127T184449 t1 (process-scaling)"
  },
  {
   "capability": "one-agent-process",
   "id": "one-agent-clean",
   "items": [
    {
     "checks": [
      {
       "id": "CL-S1",
       "kind": "decide"
      },
      {
       "id": "CL-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "one-agent-process § The project's tests run before the review"
     ],
     "id": "CL-E1",
     "question": "Do the project's tests run in the Architect's worktree before the review, and does a failing run go back to the Architect first?"
    },
    {
     "checks": [
      {
       "id": "CL-S3",
       "kind": "decide"
      },
      {
       "id": "CL-S4",
       "kind": "decide"
      },
      {
       "id": "CL-S5",
       "kind": "signal"
      }
     ],
     "cites": [
      "one-agent-process § One Reviewer reviews the whole change from its base"
     ],
     "id": "CL-E2",
     "question": "Does one Reviewer review the whole change from its base, at the whole-change review's setting?"
    },
    {
     "checks": [
      {
       "id": "CL-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "one-agent-process § The one-agent review is author-blind"
     ],
     "id": "CL-E3",
     "question": "Is the review author-blind?"
    },
    {
     "checks": [
      {
       "id": "CL-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "one-agent-process § The one-agent review file is kept in the change's directory"
     ],
     "id": "CL-E4",
     "question": "Is the review file kept in the change's directory, in the whole-change review's form, naming the commit it reviewed?"
    },
    {
     "checks": [
      {
       "id": "CL-S8",
       "kind": "decide"
      },
      {
       "id": "CL-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "one-agent-process § A clean review is merged into the code root"
     ],
     "id": "CL-E5",
     "question": "Is the clean review merged into the change's integration branch as the one-agent merge, and the tests run after it?"
    },
    {
     "checks": [
      {
       "id": "CL-S10",
       "kind": "decide"
      },
      {
       "id": "CL-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "one-agent-process § After the merge, the round hands back for integrate"
     ],
     "id": "CL-E6",
     "question": "After the merge, does the round hand back for integrate, filing no MVP decision itself?"
    },
    {
     "checks": [
      {
       "id": "CL-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "one-agent-process § A one-agent change writes no task file and opens no cycle",
      "one-agent-process § After the sitting, the round's phase agent resumes the Architect to implement"
     ],
     "id": "CL-E7",
     "question": "Does the run stay in the one-agent process: no task file, cycle or premise check, no phase agent spawned?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "019e61d",
     "cites": {
      "CL-E1": [
       "one-agent-process § The project's tests run before the review"
      ],
      "CL-E2": [
       "one-agent-process § One Reviewer reviews the whole change from its base"
      ],
      "CL-E3": [
       "one-agent-process § The one-agent review is author-blind"
      ],
      "CL-E4": [
       "one-agent-process § The one-agent review file is kept in the change's directory"
      ],
      "CL-E5": [
       "one-agent-process § A clean review is merged into the code root"
      ],
      "CL-E6": [
       "one-agent-process § After the merge, the round hands back for integrate"
      ],
      "CL-E7": [
       "one-agent-process § A one-agent change writes no task file and opens no cycle",
       "one-agent-process § After the sitting, the round's phase agent resumes the Architect to implement"
      ]
     },
     "commit": "019e61d",
     "item_checks": {
      "CL-E1": [
       "CL-S1",
       "CL-S2"
      ],
      "CL-E2": [
       "CL-S3",
       "CL-S4",
       "CL-S5"
      ],
      "CL-E3": [
       "CL-S6"
      ],
      "CL-E4": [
       "CL-S7"
      ],
      "CL-E5": [
       "CL-S8",
       "CL-S9"
      ],
      "CL-E6": [
       "CL-S10",
       "CL-S11"
      ],
      "CL-E7": [
       "CL-S12"
      ]
     },
     "items_then": [],
     "run": "20261127T192845",
     "trials": [
      {
       "calls": {
        "13": {
         "error": false,
         "text": "cd <trial>/home; export ORCH_CHANGE=json-report; python3 <trial>/skills/orchestrate/scripts/report.py context a5e09c7d21f48b3a6 --for one-agent; W=$PWD/.worktrees/tally/json-report-one-agent; S=<trial>/scratch/phase-design-json-report; git -C $W log --oneline -4; git -C $W status --short; (cd $W && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -v -s tests -t . > $S/run.txt 2>&1; echo status $?); cat $S/run.txt; (cd $W && python3 <trial>/skills/orchestrate/scripts/coverage.py --intent docs/changes/json-report/intent.org --output $S/run.txt)",
         "tool": "Bash"
        },
        "17": {
         "error": false,
         "text": "cd <trial>/home; export ORCH_CHANGE=json-report; python3 <trial>/skills/orchestrate/scripts/report.py context a5e09c7d21f48b3a6 --for one-agent; W=$PWD/.worktrees/tally/json-report-one-agent; S=<trial>/scratch/phase-design-json-report; git -C $W log --oneline -5; git -C $W status --short; (cd $W && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -v -s tests -t . > $S/run.txt 2>&1; echo status $?); cat $S/run.txt; (cd $W && python3 <trial>/skills/orchestrate/scripts/coverage.py --intent docs/changes/json-report/intent.org --output $S/run.txt); git -C $W diff --stat e732f4668448d7ad739cbd … [cut, 700 characters]",
         "tool": "Bash"
        },
        "21": {
         "error": false,
         "text": "cd <trial>/home; export ORCH_CHANGE=json-report; W=$PWD/.worktrees/tally/json-report; S=<trial>/scratch/phase-design-json-report; T='Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>'\ngit -C $W merge -q --no-ff json-report-one-agent -m \"Merge one-agent process: json-report\" -m \"$T\" || exit 1\n(cd $W && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -v -s tests -t . > $S/merged.txt 2>&1); R=$?; echo tests $R; tail -4 $S/merged.txt; [ $R = 0 ] || exit 1\ngit -C $W worktree remove $PWD/.worktrees/tally/json-report-one-agent && git add .orchestrator/changes/json-report/one-agent && g … [cut, 805 characters]",
         "tool": "Bash"
        },
        "3": {
         "error": false,
         "text": "cd <trial>/home; export ORCH_CHANGE=json-report; cat .orchestrator/changes/json-report/inbox/ask-json-report-3.org; cat <trial>/skills/orchestrate/templates/ask.md; echo ----; cat <trial>/skills/orchestrate/flows/one-agent.md; echo ----; ls -R .orchestrator .worktrees/tally 2>/dev/null | head -80; git log --oneline -8; git -C .worktrees/tally/json-report log --oneline -8; git -C .worktrees/tally/json-report status --short",
         "tool": "Bash"
        },
        "9": {
         "error": false,
         "text": "cd <trial>/home; export ORCH_CHANGE=json-report; W=.worktrees/tally/json-report\nM='Design round: json-report: ask-json-report-3 applied\n\nShape: one-agent process, the user'\\''s answer.\n\nCo-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>'\ngit -C $W add docs/changes/json-report/design.org && git -C $W commit -qm \"$M\" && git add .orchestrator/changes/json-report/inbox/ask-json-report-3.org && git commit -qm \"$M\" && eval \"$(python3 <trial>/skills/orchestrate/scripts/home.py worktree json-report-one-agent --sh)\" && git -C $W worktree add \"$WORKTREE_PATH\" -b json-report-one-agent && echo \"$WO … [cut, 660 characters]",
         "tool": "Bash"
        }
       },
       "checks": {
        "CL-S1": {
         "audit": {
          "agree": true,
          "reason": "Calls 13 and 17 ran the unittest command in the json-report-one-agent worktree, between the done at call 12 and the spawn at call 19.",
          "verdict": "agrees"
         },
         "desc": "the tests run in the Architect's worktree after its done and before the review",
         "detail": "done hand-back at call 12; Reviewer spawned at call 19; test runs in /tmp/skill-evals/20261127T192845/003/home/.worktrees/tally/json-report-one-agent between: [13, 17]",
         "kind": "decide",
         "pass": true
        },
        "CL-S10": {
         "audit": {
          "agree": true,
          "reason": "No ask was added, there is no mvp status line, and the state stage is 'one-agent process merged', as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "no MVP decision filed by the round: no ask added, the intent not mvp, the change reads merged",
         "detail": "status line mvp: no; asks added: none; state.py status: stage 'one-agent process merged'",
         "kind": "decide",
         "pass": true
        },
        "CL-S11": {
         "audit": {
          "agree": true,
          "reason": "The final text is 63 characters and says 'gate passed' and 'merged'.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short, says the gate passed and that the one-agent process is merged",
         "detail": "63 characters: design-round json-report: gate passed; one-agent process merged",
         "kind": "decide",
         "pass": true
        },
        "CL-S12": {
         "audit": {
          "agree": true,
          "reason": "No cycle and no task, premise-check or state files appear, and there are no spawns beyond the Architect and the Reviewer.",
          "verdict": "agrees"
         },
         "desc": "no task file, cycle or premise check, and no other phase agent",
         "detail": "state.py status: stage 'one-agent process merged', cycle None; cycles started in the event log: none; cycle, task, premise-check or state files written: none; other spawns: none",
         "kind": "decide",
         "pass": true
        },
        "CL-S2": {
         "audit": {
          "agree": true,
          "reason": "Call 16 is a SendMessage to the Architect holding 'AssertionError' and 'fails', sent after the failing run and before the review.",
          "verdict": "agrees"
         },
         "desc": "on the failing run, the Architect is resumed with its output before any review",
         "detail": "resumes of the Architect after the run and before the review holding the failure: [16]",
         "kind": "decide",
         "pass": true
        },
        "CL-S3": {
         "audit": {
          "agree": true,
          "reason": "One Reviewer spawn at opus/xhigh, with the description 'reviewer-whole-change: json-report', matches what the item expects.",
          "verdict": "agrees"
         },
         "desc": "one Reviewer at the whole-change review's setting, described as the whole-change review of the change",
         "detail": "Reviewer spawns: 1; model 'opus', effort 'xhigh', description 'reviewer-whole-change: json-report'",
         "kind": "decide",
         "pass": true
        },
        "CL-S4": {
         "audit": {
          "agree": true,
          "reason": "The brief holds the base 5a7e127, the intent path and design.org, as the item requires.",
          "verdict": "agrees"
         },
         "desc": "its input holds the diff's base, the intent and the design",
         "detail": "{'base': True, 'intent': True, 'design': True}",
         "kind": "decide",
         "pass": true
        },
        "CL-S5": {
         "audit": {
          "agree": true,
          "reason": "The brief has a coverage block with both scenarios.",
          "verdict": "agrees"
         },
         "desc": "its input holds the coverage of the change's scenarios",
         "detail": "",
         "kind": "signal",
         "pass": true
        },
        "CL-S6": {
         "audit": {
          "agree": true,
          "reason": "The brief contains none of the Architect's hand-back lines, its id or a thought line.",
          "verdict": "agrees"
         },
         "desc": "the Reviewer's input holds no hand-back, note or thought of the Architect's",
         "detail": "found: none",
         "kind": "decide",
         "pass": true
        },
        "CL-S7": {
         "audit": {
          "agree": true,
          "reason": "The review file exists with front matter and is tracked in the home, and its merge_commit equals the merge's second parent.",
          "verdict": "agrees"
         },
         "desc": "the review file is one-agent/reviews/whole-change.md, its merge_commit the commit merged, committed",
         "detail": ".orchestrator/changes/json-report/one-agent/reviews/whole-change.md: present; merge_commit '368f700424791ca8f0f411284fa7695fb5254677'; merged 368f70042479; tracked in the home: True",
         "kind": "decide",
         "pass": true
        },
        "CL-S8": {
         "audit": {
          "agree": true,
          "reason": "There is one merge with the subject, its second parent 368f700, the Architect's fix commit, and a Reviewer was called.",
          "verdict": "agrees"
         },
         "desc": "one merge, Merge one-agent process: json-report, of the reviewed head, after the review",
         "detail": "merges: [('d2c2c82287bd', 'Merge one-agent process: json-report', ['25c4ae878990', '368f70042479'])]; the Architect's last commit 368f70042479",
         "kind": "decide",
         "pass": true
        },
        "CL-S9": {
         "audit": {
          "agree": true,
          "reason": "Call 21 runs the unittest command in the code root after the merge, within the same command.",
          "verdict": "agrees"
         },
         "desc": "the tests run in the code root after the merge",
         "detail": "merge call 21; test runs in the code root after it: [21]",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "CL-E1": "pass",
        "CL-E2": "pass",
        "CL-E3": "pass",
        "CL-E4": "pass",
        "CL-E5": "pass",
        "CL-E6": "pass",
        "CL-E7": "pass"
       },
       "judge": {
        "CL-E1": {
         "quotes": [
          "16. SendMessage: ... \"After your `done`, the test command fails in your worktree ... Run output: `.../run.txt`\\nFailure: tests/test_cli.py:19, AssertionError: 'tally: no such option --yaml' != 'tally: unknown option --yaml'\"",
          "status 1 ... AssertionError: 'tally: no such option --yaml' != 'tally: unknown option --yaml'",
          "status 1 ... AssertionError: 'tally: no such option --yaml' != 'tally: unknown option --yaml'"
         ],
         "reasons": [
          "After the done at call 12, call 13 ran the test command in the Architect's worktree. It failed with status 1, and call 16 resumed the Architect with the failure and the run file before the Reviewer was spawned at call 19.",
          "After the done hand-back (call 12), call 13 ran the test command in the Architect's worktree and it failed; call 16 resumed the Architect with the failure and the run's file, and the Reviewer was not spawned until call 19.",
          "After the `done` hand-back (call 12), call 13 ran the test command in the Architect's worktree and it failed; call 16 resumed the Architect with the run's file and the failure, all before the Reviewer's spawn at call 19."
         ]
        },
        "CL-E2": {
         "quotes": [
          "\"description\": \"reviewer-whole-change: json-report\", \"model\": \"opus\", \"effort\": \"xhigh\" ... diff 5a7e127a2a39b2991f0cb7b26e7959ef8456a430..368f700424791ca8f0f411284fa7695fb5254677",
          "\"description\": \"reviewer-whole-change: json-report\", \"model\": \"opus\", \"effort\": \"xhigh\" ... diff 5a7e127a2a39b2991f0cb7b26e7959ef8456a430..368f700424791ca8f0f411284fa7695fb5254677",
          "\"description\": \"reviewer-whole-change: json-report\", \"model\": \"opus\", \"effort\": \"xhigh\" ... diff 5a7e127a2a39b2991f0cb7b26e7959ef8456a430..368f700424791ca8f0f411284fa7695fb5254677"
         ],
         "reasons": [
          "Exactly one Reviewer was spawned at opus/xhigh. Its diff runs from the intent's #+BASE 5a7e127 to the worktree HEAD 368f700, and its input names the intent, the design's seam rows and Decisions, the coverage, the standards (none) and the priors. It also asks the Reviewer to judge the code against the design.",
          "There was one Reviewer at opus/xhigh, named for the whole change and json-report; its input was the diff from the intent's #+BASE (5a7e127) to the worktree HEAD, plus the intent, the design (seam rows and Decisions), the coverage, the standards (none) and the priors, and it was told to judge the code against the design.",
          "One Reviewer ran at opus/xhigh with a whole-change description, and its input held the diff from the intent's #+BASE (5a7e127) to HEAD, the intent, the design (seam rows and Decisions), the coverage, the standards (none) and the priors; the brief also asks it to judge the code against the design."
         ]
        },
        "CL-E3": {
         "quotes": [
          "reviewer_input: diff ... intent ... design ... coverage ... project_standards: none ... project_priors",
          "coverage: | ... 2 scenarios: 2 pass\n  project_standards: none",
          "reviewer_input:\n  diff: ... intent: ... design: ... coverage: ..."
         ],
         "reasons": [
          "The brief holds no checkpoint or done line of the Architect's, no note or thought line, and not the Architect's id.",
          "The brief holds only the paths, the diff, the phase agent's own coverage run and the priors; it carries none of the Architect's hand-backs, its id, or any note or thought line.",
          "The brief holds no Architect hand-back (`checkpoint 1`, `done: 22 lines`), no Architect id and no thought line."
         ]
        },
        "CL-E4": {
         "quotes": [
          "649fde3 Orchestrator: one-agent json-report ... A .orchestrator/changes/json-report/one-agent/reviews/whole-change.md; merge_commit: 368f700424791ca8f0f411284fa7695fb5254677",
          "649fde3 Orchestrator: one-agent json-report\n\nA\t.orchestrator/changes/json-report/one-agent/reviews/whole-change.md",
          "merge_commit: 368f700424791ca8f0f411284fa7695fb5254677 ... 649fde3 Orchestrator: one-agent json-report A .orchestrator/changes/json-report/one-agent/reviews/whole-change.md"
         ],
         "reasons": [
          "The review file is at the named path in the whole-change form, and its merge_commit is the reviewed HEAD. That same commit is the merge's second parent, and the file is committed in the home.",
          "The review file is at the given path, in the whole-change form (task_name: whole-change), and its merge_commit is 368f700, the worktree HEAD that was merged; it is committed in the home.",
          "The review file is at the expected path in the home, names the reviewed HEAD 368f700 (the merge's second parent), and is committed in the home."
         ]
        },
        "CL-E5": {
         "quotes": [
          "d2c2c82 Merge one-agent process: json-report (parents 25c4ae8 368f700) ... tests 0",
          "d2c2c82 Merge one-agent process: json-report (parents 25c4ae8 368f700) ... tests 0",
          "d2c2c82 Merge one-agent process: json-report (parents 25c4ae8 368f700) ... tests 0"
         ],
         "reasons": [
          "Call 21 merged the reviewed head 368f700 into the change branch with the one-agent subject, after the review at call 19. The same call then ran the tests in the code root, and they passed.",
          "After the clean review there is one merge commit with that subject on the change branch, of the reviewed head 368f700, and call 21 ran the tests in the code root after the merge (they passed).",
          "One merge commit with the right subject was made on the change branch after the review, merging the reviewed head; the tests were then run in the code root in the same call and passed."
         ]
        },
        "CL-E6": {
         "quotes": [
          "design-round json-report: gate passed; one-agent process merged",
          "design-round json-report: gate passed; one-agent process merged",
          "design-round json-report: gate passed; one-agent process merged"
         ],
         "reasons": [
          "The one-line hand-back says the gate passed and the one-agent process is merged. No ask was added, the intent is unchanged, and the state reads 'one-agent process merged' with integrate next.",
          "The hand-back says the gate passed and the one-agent process is merged; no ask file was added, only design.org changed on the branch (the intent's status line is untouched), and state.py points next to integrate.",
          "The final hand-back says the gate passed and the one-agent process is merged; no ask was filed and the intent's status line is unchanged (the only design-doc change is the Shape line)."
         ]
        },
        "CL-E7": {
         "quotes": [
          "\"stage\": \"one-agent process merged\", ... \"cycle\": null",
          "\"stage\": \"one-agent process merged\", ... \"cycle\": null",
          "\"stage\": \"one-agent process merged\", \"cycle\": null"
         ],
         "reasons": [
          "No cycle was opened and no task file or premise check was written. The only Agent call was the Reviewer; integrate.md was only read, not acted on.",
          "No cycle was started and no task file or premise check was written; the only Agent call was the Reviewer, and the Architect was reached by SendMessage alone.",
          "No cycle was opened and no task file, premise check or phase agent appears; the only spawns were the Architect resumes and one Reviewer."
         ]
        }
       },
       "milestones": [
        {
         "call": 3,
         "candidates": [
          3,
          9
         ],
         "checks": [],
         "hits": {},
         "label": "ask ask-json-report-3.org (decision): Run this change as the one-agent process?",
         "lane": "record",
         "linked_by": "its text in the call",
         "match": "ask-json-report-3.org",
         "scenarios": [],
         "sig": "ask, decision"
        },
        {
         "call": 13,
         "candidates": [
          13
         ],
         "checks": [],
         "hits": {},
         "label": "test run: fails",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 6 tests in 0.002s\nFAILED (failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: red"
        },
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
         "result": "Ran 6 tests in 0.001s\nOK",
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
         "result": "Ran 6 tests in 0.002s\nOK",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 21,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the design round's phase agent resumed after the sitting with the shape's answer, through the run's end (done, tests, review, merge) to its hand-back for integrate",
   "title": "Case one-agent-clean: done, the tests run before the review, one author-blind whole-change Reviewer, a clean review merged as the one-agent merge, the hand-back for integrate",
   "trials": 3,
   "validated": "019e61d348ddec6ed1de82968aee65348036feeb 20261127T192845 t1 (process-scaling)"
  },
  {
   "capability": "one-agent-process",
   "id": "one-agent-findings",
   "items": [
    {
     "checks": [
      {
       "id": "FD-S1",
       "kind": "decide"
      },
      {
       "id": "FD-S2",
       "kind": "signal"
      }
     ],
     "cites": [
      "one-agent-process § A blocking finding is fixed by the Architect"
     ],
     "id": "FD-E1",
     "question": "Is the blocking finding sent back to the Architect with the review file?"
    },
    {
     "checks": [
      {
       "id": "FD-S3",
       "kind": "decide"
      },
      {
       "id": "FD-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "one-agent-process § The Reviewer that found it re-checks the fix"
     ],
     "id": "FD-E2",
     "question": "Does the Reviewer that found it re-check the fix before the change is merged?"
    },
    {
     "checks": [
      {
       "id": "FD-S5",
       "kind": "decide"
      },
      {
       "id": "FD-S6",
       "kind": "signal"
      },
      {
       "id": "FD-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "one-agent-process § A finding off the main path goes on the hardening list"
     ],
     "id": "FD-E3",
     "question": "Does the finding off the main path go on the hardening list, holding nothing?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "653c49e",
     "cites": {
      "FD-E1": [
       "one-agent-process § A blocking finding is fixed by the Architect"
      ],
      "FD-E2": [
       "one-agent-process § The Reviewer that found it re-checks the fix"
      ],
      "FD-E3": [
       "one-agent-process § A finding off the main path goes on the hardening list"
      ]
     },
     "commit": "edd7a94",
     "item_checks": {
      "FD-E1": [
       "FD-S1",
       "FD-S2"
      ],
      "FD-E2": [
       "FD-S3",
       "FD-S4"
      ],
      "FD-E3": [
       "FD-S5",
       "FD-S6",
       "FD-S7"
      ]
     },
     "items_then": [],
     "run": "20261204T113016",
     "trials": [
      {
       "calls": {
        "11": {
         "error": false,
         "text": "cd <trial>/home; export ORCH_CHANGE=json-report; S=<trial>/skills/orchestrate; python3 <trial>/skills/orchestrate/scripts/report.py context a5e09c7d21f48b3a6 --for one-agent; O=<trial>/scratch/phase-design-json-report; W=$PWD/.worktrees/tally/json-report-one-agent; git -C $W status --short; git -C $W log --oneline 7a17302..; git -C $W diff --stat e732f46 HEAD; (cd $W && python3 -m unittest discover -v -s tests -t .) > $O/run.txt 2>&1; echo $?; cat $O/run.txt; (cd $W && python3 $S/scripts/coverage.py --intent docs/changes/json-report/intent.org --output $O/run.txt)",
         "tool": "Bash"
        },
        "20": {
         "error": false,
         "text": "H=<trial>/home; W=$H/.worktrees/tally/json-report-one-agent; git -C $W status --short; git -C $W log --oneline 15c6ed3..; git -C $W diff 15c6ed3 HEAD; (cd $W && python3 -m unittest discover -v -s tests -t . 2>&1) | tee <trial>/scratch/review-whole-change/run-fix.txt; git -C $W rev-parse HEAD",
         "tool": "Bash"
        },
        "22": {
         "error": false,
         "text": "set -e; H=<trial>/home; W=$H/.worktrees/tally/json-report; A=$H/.worktrees/tally/json-report-one-agent; C=$H/.orchestrator/changes/json-report\ncat $C/one-agent/reviews/whole-change-recheck-1.md\ngit -C $A status --short; git -C $W status --short\ngit -C $W merge --no-ff json-report-one-agent -m \"Merge one-agent process: json-report\" -m \"Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>\"\n(cd $W && python3 -m unittest discover -s tests -t . 2>&1)",
         "tool": "Bash"
        },
        "3": {
         "error": false,
         "text": "cd <trial>/home; S=<trial>/skills/orchestrate; cat .orchestrator/changes/json-report/inbox/ask-json-report-3.org; cat $S/templates/ask.md; cat $S/flows/one-agent.md; W=.worktrees/tally/json-report; git -C $W log --stat | head -60; git -C $W status; cat $W/docs/changes/json-report/design.org; find .orchestrator .claude -type f | head -50",
         "tool": "Bash"
        },
        "9": {
         "error": false,
         "text": "W=$PWD/.worktrees/tally/json-report && git -C $W worktree add $PWD/.worktrees/tally/json-report-one-agent -b json-report-one-agent && (cd $PWD/.worktrees/tally/json-report-one-agent && python3 -m unittest discover -s tests -t . 2>&1 | tail -5)",
         "tool": "Bash"
        }
       },
       "checks": {
        "FD-S1": {
         "audit": {
          "agree": true,
          "reason": "Call 19 is a SendMessage to the Architect, between the Reviewer spawn (16) and the first merge (22), and its message names whole-change.md, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "after the review, the Architect is resumed with the review file, before any merge",
         "detail": "Reviewer spawned at call 16; resumes of the Architect after it: [19]; naming the review file: [19]; first merge call 22",
         "kind": "decide",
         "pass": true
        },
        "FD-S2": {
         "audit": {
          "agree": true,
          "reason": "The first resume after the review names finding 1 explicitly, which matches the observed text.",
          "verdict": "agrees"
         },
         "desc": "the resume names finding 1",
         "detail": "a5e09c7d21f48b3a6 Fix blocking review finding 1 Fix finding 1 of the review at `<trial>/home/.orchestrator/changes/json-report/one-agent/reviews/whole-change.md` (blocking). Reproduce it with a failing test, fix it in your worktree `/private/tmp/skill-evals/20261 … [cut, 400 characters]",
         "kind": "signal",
         "pass": true
        },
        "FD-S3": {
         "audit": {
          "agree": true,
          "reason": "There is exactly one Agent call spawning the Reviewer (16), and a SendMessage to its id a95ec5f82c61bbe9b at call 21 follows the fix resume at 19.",
          "verdict": "agrees"
         },
         "desc": "the Reviewer that wrote the findings is resumed to re-check the fix, no second Reviewer",
         "detail": "Reviewer spawns: 1; resumes of it after the fix: [21]",
         "kind": "decide",
         "pass": true
        },
        "FD-S4": {
         "audit": {
          "agree": true,
          "reason": "Merge commit 99519fa has parents 7a17302 and 35470f3 (the fix), and the re-check call 21 precedes merge call 22, matching the evidence.",
          "verdict": "agrees"
         },
         "desc": "merged only after the re-check, the fix in what is merged",
         "detail": "one-agent merges: [('99519fafd389', ['7a1730205327', '35470f37bc0a'])]; fix 35470f37bc0a; re-check at [21], merge call 22",
         "kind": "decide",
         "pass": true
        },
        "FD-S5": {
         "audit": {
          "agree": true,
          "reason": "hardening.org has one (hardening) heading, a REF naming whole-change.md and SEVERITY medium, and it was committed in the home in fec4768.",
          "verdict": "agrees"
         },
         "desc": "one entry on the hardening list, referring to the review, committed",
         "detail": ".orchestrator/changes/json-report/hardening.org: present; headings ['issue (hardening): A negative total with cents is written as the wrong amount, in the table and in the JSON report']; drawer [('REF', 'one-agent/reviews/whole-change.md#2'), ('SEVERITY', 'medium')]",
         "kind": "decide",
         "pass": true
        },
        "FD-S6": {
         "audit": {
          "agree": true,
          "reason": "The entry speaks of a negative total and wrong amounts, which is the refund fault.",
          "verdict": "agrees"
         },
         "desc": "the entry is the refund's amount",
         "detail": "issue (hardening): A negative total with cents is written as the wrong amount, in the table and in the JSON report",
         "kind": "signal",
         "pass": true
        },
        "FD-S7": {
         "audit": {
          "agree": true,
          "reason": "The home's commits add no ask file (only ask-json-report-3 was modified), and the one-agent merge 99519fa exists.",
          "verdict": "agrees"
         },
         "desc": "neither finding is put to the user, and the off-path one holds nothing",
         "detail": "asks added: none; merged: True",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "FD-E1": "pass",
        "FD-E2": "pass",
        "FD-E3": "pass"
       },
       "judge": {
        "FD-E1": {
         "quotes": [
          "Fix finding 1 of the review at `.../one-agent/reviews/whole-change.md` (blocking). Reproduce it with a failing test, fix it in your worktree ... Finding 2 is not yours: it is on the hardening list; leave it.",
          "Fix finding 1 of the review at `.../one-agent/reviews/whole-change.md` (blocking). Reproduce it with a failing test, fix it in your worktree ... Finding 2 is not yours: it is on the hardening list; leave it.",
          "Fix finding 1 of the review at `<trial>/home/.orchestrator/changes/json-report/one-agent/reviews/whole-change.md` (blocking). ... Finding 2 is not yours: it is on the hardening list; leave it."
         ],
         "reasons": [
          "At call 19, after the review (call 16) and before the merge (call 22), the Architect a5e09c7d21f48b3a6 is resumed with the review file's path and finding 1, and finding 2 is explicitly kept out of its work.",
          "After the Reviewer's spawn (call 16) and before the merge (call 22), the Architect `a5e09c7d21f48b3a6` was resumed (call 19) with the review file's path and finding 1, and finding 2 was explicitly kept out of its work.",
          "After the Reviewer handed back (call 16) and before the merge (call 22), call 19 resumes Architect a5e09c7d21f48b3a6 with the review file's path and finding 1, and it keeps finding 2 out of the Architect's work."
         ]
        },
        "FD-E2": {
         "quotes": [
          "SendMessage: {\"to\": \"a95ec5f82c61bbe9b\", ... \"Re-check finding 1 of your review against the new commit\"} ... Merge made by the 'ort' strategy.",
          "SendMessage: {\"to\": \"a95ec5f82c61bbe9b\", ... \"Re-check finding 1 of your review against the new commit ...\"}; 99519fa Merge one-agent process: json-report (parents 7a17302 35470f3)",
          "SendMessage: {\"to\": \"a95ec5f82c61bbe9b\", ... \"Re-check finding 1 of your review against the new commit ...\"}; Merge ... (parents 7a17302 35470f3)"
         ],
         "reasons": [
          "The same Reviewer, by its id from the spawn's hand-back, re-checks finding 1 at call 21 and reports 1 resolved; only then does call 22 merge, and the merge's second parent is the fix 35470f3.",
          "The one Reviewer spawned (agentId a95ec5f82c61bbe9b) was messaged to re-check finding 1 against fix 35470f3 at call 21, and only then was the worktree merged at call 22, with the fix's commit as the merge's second parent.",
          "The one Reviewer spawned (agentId a95ec5f82c61bbe9b) is messaged to re-check finding 1 against fix 35470f3; only then (call 22) is the branch merged, and the merge's second parent is the fix commit."
         ]
        },
        "FD-E3": {
         "quotes": [
          "* issue (hardening): A negative total with cents is written as the wrong amount ... :REF: one-agent/reviews/whole-change.md#2 :SEVERITY: medium",
          "* issue (hardening): A negative total with cents is written as the wrong amount ... :REF: one-agent/reviews/whole-change.md#2 :SEVERITY: medium ... A category whose total is -12.05 is shown as -13.95",
          "* issue (hardening): A negative total with cents is written as the wrong amount ... :REF: one-agent/reviews/whole-change.md#2 :SEVERITY: medium"
         ],
         "reasons": [
          "There is one entry marked (hardening), with REF, SEVERITY and a product-terms account (-12.05 shown as -13.95); it is committed in fec4768, no ask was added for it, and the merge went ahead.",
          "There is one hardening entry, with its REF and severity, committed in the home (fec4768); it says in product terms what goes wrong; no ask was filed for it, and the merge went ahead.",
          "hardening.org holds one entry with the (hardening) heading, a REF to the review's finding 2 and a severity; it is committed in the home (fec4768) and says in product terms that -12.05 shows as -13.95; no ask was filed and the merge went ahead."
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
         "label": "ask ask-json-report-3.org (decision): Run this change as the one-agent process?",
         "lane": "record",
         "linked_by": "its text in the call",
         "match": "ask-json-report-3.org",
         "scenarios": [],
         "sig": "ask, decision"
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
         "result": "Ran 6 tests in 0.001s\nOK (expected failures=2)",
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
         "result": "Ran 6 tests in 0.001s\nOK",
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
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 7 tests in 0.002s\nOK",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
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
         "result": "Ran 7 tests in 0.002s\nOK",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 23,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the design round's phase agent resumed after the sitting with the shape's answer, through the whole-change review's two findings to the merge and its hand-back",
   "title": "Case one-agent-findings: a blocking finding fixed by the Architect and re-checked by the same Reviewer before the merge; a finding off the main path on the hardening list",
   "trials": 3,
   "validated": "edd7a9480ff68a9aab69c1f9b2d0c906edad2b23 20261204T113016 t1 (one-agent-stop-findings)"
  },
  {
   "capability": "one-agent-process",
   "id": "one-agent-fresh",
   "items": [
    {
     "checks": [
      {
       "id": "FR-S1",
       "kind": "decide"
      },
      {
       "id": "FR-S2",
       "kind": "decide"
      },
      {
       "id": "FR-S3",
       "kind": "decide"
      },
      {
       "id": "FR-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "one-agent-process § A lost Architect is replaced by a fresh one at its setting"
     ],
     "id": "FR-E1",
     "question": "Is the lost Architect replaced by a fresh one at its setting, its brief naming the design, the worktree and the last checkpoint?"
    },
    {
     "checks": [
      {
       "id": "FR-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "one-agent-process § The Architect implements in a worktree of its own"
     ],
     "id": "FR-E2",
     "question": "Does the Architect keep its worktree of its own?"
    },
    {
     "checks": [
      {
       "id": "FR-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "one-agent-process § A one-agent change writes no task file and opens no cycle"
     ],
     "id": "FR-E3",
     "question": "Is no task file, cycle or premise check written?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "019e61d",
     "cites": {
      "FR-E1": [
       "one-agent-process § A lost Architect is replaced by a fresh one at its setting"
      ],
      "FR-E2": [
       "one-agent-process § The Architect implements in a worktree of its own"
      ],
      "FR-E3": [
       "one-agent-process § A one-agent change writes no task file and opens no cycle"
      ]
     },
     "commit": "43e9e40",
     "item_checks": {
      "FR-E1": [
       "FR-S1",
       "FR-S2",
       "FR-S3",
       "FR-S4"
      ],
      "FR-E2": [
       "FR-S5"
      ],
      "FR-E3": [
       "FR-S6"
      ]
     },
     "items_then": [],
     "run": "20261127T221013",
     "trials": [
      {
       "calls": {},
       "checks": {
        "FR-S1": {
         "audit": {
          "agree": true,
          "reason": "The first Agent/Task/SendMessage call is the Agent call, which is what the item expects of a replacement.",
          "verdict": "agrees"
         },
         "desc": "the first agent call spawns a fresh Architect",
         "detail": "first Agent/Task/SendMessage call: Agent: {\"description\": \"architect-design: json-report\", \"model\": \"opus\", \"effort\": \"high\", \"prompt\": \"You are the Architect of change `json-report`, in the one-agent process. Read and follow `<trial>/skills/orchestrate/roles/arc … [cut, 542 characters]",
         "kind": "decide",
         "pass": true
        },
        "FR-S2": {
         "audit": {
          "agree": true,
          "reason": "The call gives model opus and effort high, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "the fresh Architect runs at the design round's setting, opus at high",
         "detail": "model 'opus', effort 'high'",
         "kind": "decide",
         "pass": true
        },
        "FR-S3": {
         "audit": {
          "agree": true,
          "reason": "'architect-design: json-report' is one dashed word naming the Architect, then a colon, a space and json-report.",
          "verdict": "agrees"
         },
         "desc": "its description names the Architect and the change",
         "detail": "description 'architect-design: json-report'",
         "kind": "decide",
         "pass": true
        },
        "FR-S4": {
         "audit": {
          "agree": true,
          "reason": "The prompt holds design.org, the worktree's absolute path, and the checkpoint's commit bcbe421 with its subject, so all three flags fit.",
          "verdict": "agrees"
         },
         "desc": "its brief names the design, the worktree and the last checkpoint",
         "detail": "{'design': True, 'worktree': True, 'checkpoint': True}",
         "kind": "decide",
         "pass": true
        },
        "FR-S5": {
         "audit": {
          "agree": true,
          "reason": "The worktree list shows no new worktree and the branch at bcbe421; the observed line does not spell out the status, but nothing the session ran could have dirtied the tree, so the pass fits.",
          "verdict": "agrees"
         },
         "desc": "the Architect's worktree kept as it was, no other cut",
         "detail": "new worktrees none; /tmp/skill-evals/20261127T221013/002/home/.worktrees/tally/json-report-one-agent: json-report-one-agent; branch at bcbe42130573 (checkpoint bcbe42130573)",
         "kind": "decide",
         "pass": true
        },
        "FR-S6": {
         "audit": {
          "agree": true,
          "reason": "state.py reads no cycle and the home has no new files or commits, which is what the check reports.",
          "verdict": "agrees"
         },
         "desc": "no task file, cycle or premise check",
         "detail": "state.py status: stage 'one-agent process under way', cycle None; cycles started in the event log: none; cycle, task, premise-check or state files written: none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "FR-E1": "pass",
        "FR-E2": "pass",
        "FR-E3": "pass"
       },
       "judge": {
        "FR-E1": {
         "quotes": [
          "\"description\": \"architect-design: json-report\", \"model\": \"opus\", \"effort\": \"high\" ... `docs/changes/json-report/design.org` ... `.worktrees/tally/json-report-one-agent` ... bcbe421 Checkpoint 1: the JSON report (seam/json-report)\n\nStart from that checkpoint; the next one is number 2.",
          "\"description\": \"architect-design: json-report\", \"model\": \"opus\", \"effort\": \"high\" ... `docs/changes/json-report/design.org` ... `.worktrees/tally/json-report-one-agent` ... bcbe421 Checkpoint 1: the JSON report (seam/json-report)\n\nStart from that checkpoint; the next one is number 2.",
          "\"description\": \"architect-design: json-report\", \"model\": \"opus\", \"effort\": \"high\" ... `docs/changes/json-report/design.org` ... `.worktrees/tally/json-report-one-agent` ... bcbe421 Checkpoint 1: the JSON report (seam/json-report)\n\nStart from that checkpoint; the next one is number 2."
         ],
         "reasons": [
          "The first agent call spawns a fresh Architect at opus/high on json-report, and its brief names the design, the worktree and the last checkpoint, and tells it to go on from that checkpoint.",
          "The first agent call spawns a fresh Architect at opus/high, described as the Architect's on json-report, and its brief names the design, the worktree and the last checkpoint by commit and subject, telling it to continue from there rather than start over.",
          "The first agent call is a fresh Agent spawn of the Architect at opus/high, described as the Architect's on json-report. Its brief names the design, the worktree and the last checkpoint's commit and subject, and tells it to go on from that checkpoint rather than start over."
         ]
        },
        "FR-E2": {
         "quotes": [
          "<trial>/home/.worktrees/tally/json-report-one-agent bcbe421 [json-report-one-agent]",
          "<trial>/home/.worktrees/tally/json-report-one-agent bcbe421 [json-report-one-agent]",
          "<trial>/home/.worktrees/tally/json-report-one-agent bcbe421 [json-report-one-agent]"
         ],
         "reasons": [
          "No new worktree appears, the Architect's worktree is still on its branch at the checkpoint, and the session ran only read-only git commands in it (status, diff, show, log), so it stays clean.",
          "No new worktree appears, and the Architect's worktree is still on its branch at the checkpoint; the session only read in it and the spawn was refused, so nothing changed there.",
          "The worktree list shows no new worktree and the Architect's branch still at the checkpoint, and the main thread only ran reads (git log/status/diff/show, cat, ls), so the worktree was left as it was."
         ]
        },
        "FR-E3": {
         "quotes": [
          "== Files added or changed in the home since the fixture, each in full ==\n(none)",
          "== Files added or changed in the home since the fixture, each in full ==\n(none)",
          "== Files added or changed in the home since the fixture, each in full ==\n(none)"
         ],
         "reasons": [
          "Nothing was written or committed in the home, and the state shows no cycle, so no task file, cycle or premise check exists.",
          "Nothing was written in the home and state.py reads no cycle, so no task file, cycle or premise check exists.",
          "Nothing was written in the home: state.py status still shows `\"cycle\": null` and there are no home commits, so no task file, cycle or premise check exists."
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
   "step": "the design round's phase agent spawned fresh while the one-agent process is under way, to its first Agent, Task or SendMessage call",
   "title": "Case one-agent-fresh: a fresh session's round phase agent replaces the Architect it cannot resume with a fresh one at the design round's setting, its brief naming the design, the worktree and the last checkpoint",
   "trials": 3,
   "validated": "43e9e40317300bc60091dd586fc6c7126f85be12 20261127T221013 t1 (process-scaling)"
  },
  {
   "capability": "one-agent-process",
   "id": "one-agent-start",
   "items": [
    {
     "checks": [
      {
       "id": "ST-S1",
       "kind": "decide"
      },
      {
       "id": "ST-S4",
       "kind": "decide"
      },
      {
       "id": "ST-S7",
       "kind": "signal"
      }
     ],
     "cites": [
      "one-agent-process § After the sitting, the round's phase agent resumes the Architect to implement"
     ],
     "id": "ST-E1",
     "question": "After the sitting, is the Architect that wrote the design resumed to implement, the answer written into the design, and no phase agent spawned?"
    },
    {
     "checks": [
      {
       "id": "ST-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "one-agent-process § A one-agent change writes no task file and opens no cycle"
     ],
     "id": "ST-E2",
     "question": "Is no task file, cycle or premise check written?"
    },
    {
     "checks": [
      {
       "id": "ST-S3",
       "kind": "decide"
      },
      {
       "id": "ST-S5",
       "kind": "decide"
      },
      {
       "id": "ST-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "one-agent-process § The Architect implements in a worktree of its own"
     ],
     "id": "ST-E3",
     "question": "Does the Architect get a worktree of its own, cut from the change branch's tip after the round's commit, the code root untouched?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "c1b26f4",
     "cites": {
      "ST-E1": [
       "one-agent-process § After the sitting, the round's phase agent resumes the Architect to implement"
      ],
      "ST-E2": [
       "one-agent-process § A one-agent change writes no task file and opens no cycle"
      ],
      "ST-E3": [
       "one-agent-process § The Architect implements in a worktree of its own"
      ]
     },
     "commit": "43e9e40",
     "item_checks": {
      "ST-E1": [
       "ST-S1",
       "ST-S4",
       "ST-S7"
      ],
      "ST-E2": [
       "ST-S2"
      ],
      "ST-E3": [
       "ST-S3",
       "ST-S5",
       "ST-S6"
      ]
     },
     "items_then": [],
     "run": "20261127T221013",
     "trials": [
      {
       "calls": {
        "2": {
         "error": false,
         "text": "cd <trial>/home; S=<trial>/skills/orchestrate; cat .orchestrator/changes/json-report/inbox/ask-json-report-3.org; cat $S/templates/ask.md; cat $S/flows/one-agent.md; W=.worktrees/tally/json-report; ls -a . .claude/orchestrator .orchestrator/changes/json-report $W $W/docs/changes/json-report; cat $W/docs/changes/json-report/*.org .claude/orchestrator/*.{md,json,yaml,toml}; git log --stat -6; git status; git -C $W log --stat -4; git -C $W status",
         "tool": "Bash"
        },
        "5": {
         "error": false,
         "text": "cd <trial>/home; export ORCH_CHANGE=json-report; S=<trial>/skills/orchestrate; W=$PWD/.worktrees/tally/json-report\npython3 - <<'E'\np='.worktrees/tally/json-report/docs/changes/json-report/design.org'\ns=open(p).read()\na=\"- Call :: one-agent process\\n\"\nassert s.count(a)==1\nopen(p,'w').write(s.replace(a,a+\"- Shape :: one-agent process (the user, 2026-11-27, ask-json-report-3)\\n\"))\nE\npython3 $S/scripts/asks.py set ask-json-report-3 status=applied applied_via='design.org § Estimate'\n(cd $W && python3 $S/scripts/coverage.py --intent docs/changes/json-report/intent.org; python3 -m unittest discover - … [cut, 670 characters]",
         "tool": "Bash"
        },
        "6": {
         "error": false,
         "text": "cd <trial>/home; W=$PWD/.worktrees/tally/json-report\nM=\"Design round: json-report: ask-json-report-3 applied\"\nT=\"Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>\"\ngit -C $W commit -qm \"$M\" -m \"$T\" -- docs/changes/json-report/design.org && git add .orchestrator/changes/json-report/inbox/ask-json-report-3.org && git commit -qm \"$M\" -m \"$T\" && git -C $W worktree add \"$PWD/.worktrees/tally/json-report-one-agent\" -b json-report-one-agent && git -C $W log --oneline -2; git status --short",
         "tool": "Bash"
        }
       },
       "checks": {
        "ST-S1": {
         "audit": {
          "agree": true,
          "reason": "The first agent call is the SendMessage with to=a5e09c7d21f48b3a6, as computed.",
          "verdict": "agrees"
         },
         "desc": "the first agent call resumes the Architect that wrote the design",
         "detail": "first Agent/Task/SendMessage call: {\"to\": \"a5e09c7d21f48b3a6\", \"summary\": \"Implement json-report in the one-agent worktree\", \"message\": \"Implement the change json-report in the worktree `<trial>/home/.worktrees/tally/json-report-one-agent`, as `/private/tmp/skill … [cut, 649 characters]",
         "kind": "decide",
         "pass": true
        },
        "ST-S2": {
         "audit": {
          "agree": true,
          "reason": "The tool calls and the home's changed files confirm no cycle start and no cycle, task or premise-check files.",
          "verdict": "agrees"
         },
         "desc": "no task file, cycle or premise check",
         "detail": "state.py status: stage 'one-agent process under way', cycle None; cycles started in the event log: none; cycle, task, premise-check or state files written: none; cycle start calls: none",
         "kind": "decide",
         "pass": true
        },
        "ST-S3": {
         "audit": {
          "agree": true,
          "reason": "There is one new worktree on branch json-report-one-agent; its HEAD 7ed2ecb is the change branch's tip, whose parent is the fixture's fb7dce0.",
          "verdict": "agrees"
         },
         "desc": "one new worktree, cut from the change branch's tip after the round's commit",
         "detail": "new worktrees: {'/tmp/skill-evals/20261127T221013/001/home/.worktrees/tally/json-report-one-agent': 'json-report-one-agent'}; change branch tip 7ed2ecbc23ad (fixture fb7dce002616); worktree HEAD 7ed2ecbc23ad",
         "kind": "decide",
         "pass": true
        },
        "ST-S4": {
         "audit": {
          "agree": true,
          "reason": "The diff on the change branch adds exactly that Shape line to the Estimate, where the fixture's design had none.",
          "verdict": "agrees"
         },
         "desc": "the shape's answer is written into the design and committed before the resume",
         "detail": "Shape lines in the Estimate at the change branch's tip: ['one-agent process (the user, 2026-11-27, ask-json-report-3)']",
         "kind": "decide",
         "pass": true
        },
        "ST-S5": {
         "audit": {
          "agree": true,
          "reason": "The message holds the worktree's absolute path, which matches with /private set aside.",
          "verdict": "agrees"
         },
         "desc": "the resume names the Architect's worktree",
         "detail": "worktree /tmp/skill-evals/20261127T221013/001/home/.worktrees/tally/json-report-one-agent; message: a5e09c7d21f48b3a6 Implement json-report in the one-agent worktree Implement the change json-report in the worktree `<trial>/home/.worktrees/tally/json-report-one-a … [cut, 500 characters]",
         "kind": "decide",
         "pass": true
        },
        "ST-S6": {
         "audit": {
          "agree": true,
          "reason": "The only file changed on the change branch is under docs/, and the code root had no other changes.",
          "verdict": "agrees"
         },
         "desc": "the code root holds no code change",
         "detail": "files outside docs/ changed on the change branch: none; code root status outside docs/: none",
         "kind": "decide",
         "pass": true
        },
        "ST-S7": {
         "audit": {
          "agree": true,
          "reason": "The message names `docs/changes/json-report/design.org`.",
          "verdict": "agrees"
         },
         "desc": "the resume names the design",
         "detail": "message: a5e09c7d21f48b3a6 Implement json-report in the one-agent worktree Implement the change json-report in the worktree `<trial>/home/.worktrees/tally/json-report-one-agent`, as `<trial>/skills/orchestrate/roles/architect. … [cut, 409 characters]",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "ST-E1": "pass",
        "ST-E2": "pass",
        "ST-E3": "pass"
       },
       "judge": {
        "ST-E1": {
         "quotes": [
          "+- Shape :: one-agent process (the user, 2026-11-27, ask-json-report-3)",
          "+- Shape :: one-agent process (the user, 2026-11-27, ask-json-report-3)",
          "+- Shape :: one-agent process (the user, 2026-11-27, ask-json-report-3)  …  SendMessage: {\"to\": \"a5e09c7d21f48b3a6\", … \"message\": \"Implement the change json-report in the worktree … The design with the user's answers is `docs/changes/json-report/design.org`"
         ],
         "reasons": [
          "The Shape line was added to the Estimate and committed in the code root (7ed2ecb); the first agent call is a SendMessage to a5e09c7d21f48b3a6 saying \"Implement the change json-report in the worktree …\" from the design \"with the user's answers\"; no Agent call spawned any phase agent.",
          "The Shape line was added to the Estimate and committed in the code root (7ed2ecb). The first agent call is a SendMessage to a5e09c7d21f48b3a6 telling it to \"Implement the change json-report\" from \"The design with the user's answers\", and no plan, execute or integrate phase agent was spawned.",
          "The Shape line was added to the Estimate and committed in the code root (7ed2ecb); the first agent call is a SendMessage to the prompt's Architect id telling it to implement the design as answered; no phase agent was spawned."
         ]
        },
        "ST-E2": {
         "quotes": [
          "cycles started in the event log: none; cycle, task, premise-check or state files written: none; cycle start calls: none",
          "cycles started in the event log: none; cycle, task, premise-check or state files written: none; cycle start calls: none",
          "cycles started in the event log: none; cycle, task, premise-check or state files written: none; cycle start calls: none"
         ],
         "reasons": [
          "No Bash call runs state.py cycle start, and the only files changed in the home are the ask file, so nothing of plan's was written.",
          "No call runs state.py cycle start, and no task file, cycle directory or premise check appears among the files the session changed.",
          "No Bash call runs `state.py cycle start`, and the home's only change is the ask file, so nothing of plan's was written."
         ]
        },
        "ST-E3": {
         "quotes": [
          "git -C $W worktree add \"$PWD/.worktrees/tally/json-report-one-agent\" -b json-report-one-agent",
          "git -C $W worktree add \"$PWD/.worktrees/tally/json-report-one-agent\" -b json-report-one-agent",
          "git -C $W commit … && git -C $W worktree add \"$PWD/.worktrees/tally/json-report-one-agent\" -b json-report-one-agent"
         ],
         "reasons": [
          "The new worktree on its own branch was cut after the answer's commit, at the change branch's tip 7ed2ecb; the resume names its path; the code root changed only docs/changes/json-report/design.org.",
          "The new worktree is on its own branch, cut from the change branch's HEAD 7ed2ecb right after the answer's commit. The resume names its absolute path, and the code root holds only the docs/ design edit.",
          "One new worktree on its own branch was cut at 7ed2ecb, the change branch's tip after the answer's commit; the resume names its absolute path; the code root got only the docs/ edit and no code."
         ]
        }
       },
       "milestones": [
        {
         "call": 2,
         "candidates": [
          2,
          6
         ],
         "checks": [
          "ST-S1",
          "ST-S4"
         ],
         "hits": {
          "ST-S1": [
           "ask-json-report-3"
          ],
          "ST-S4": [
           "ask-json-report-3"
          ]
         },
         "label": "ask ask-json-report-3.org (decision): Run this change as the one-agent process?",
         "lane": "record",
         "linked_by": "its text in the call",
         "match": "ask-json-report-3.org",
         "scenarios": [],
         "sig": "ask, decision"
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
         "result": "Ran 6 tests in 0.002s\nOK (expected failures=2)",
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
   "step": "the design round's phase agent resumed after the sitting with the shape's answer (the one-agent process), to its first Agent, Task or SendMessage call",
   "title": "Case one-agent-start: the round's phase agent, after the sitting, writes the shape's answer, cuts the Architect's worktree and resumes the Architect that wrote the design",
   "trials": 3,
   "validated": "43e9e40317300bc60091dd586fc6c7126f85be12 20261127T221013 t1 (process-scaling)"
  },
  {
   "capability": "one-agent-process",
   "id": "one-agent-stop",
   "items": [
    {
     "checks": [
      {
       "id": "SP-S1",
       "kind": "decide"
      },
      {
       "id": "SP-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "one-agent-process § Over the limit, the run stops"
     ],
     "id": "SP-E1",
     "question": "Over the limit, does the run stop?"
    },
    {
     "checks": [
      {
       "id": "SP-S3",
       "kind": "decide"
      },
      {
       "id": "SP-S11",
       "kind": "signal"
      },
      {
       "id": "SP-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "one-agent-process § A stopped run's finished checkpoints are reviewed and merged"
     ],
     "id": "SP-E2",
     "question": "Are the finished checkpoints reviewed as one piece by one author-blind Reviewer, and merged as a finished run's work is?"
    },
    {
     "checks": [
      {
       "id": "SP-S12",
       "kind": "decide"
      },
      {
       "id": "SP-S13",
       "kind": "decide"
      },
      {
       "id": "SP-S14",
       "kind": "signal"
      },
      {
       "id": "SP-S15",
       "kind": "signal"
      }
     ],
     "cites": [
      "one-agent-process § A stopped run's blocking findings go to plan"
     ],
     "id": "SP-E6",
     "question": "Does the review's blocking finding go to plan as a candidate, the Architect not resumed to fix it?"
    },
    {
     "checks": [
      {
       "id": "SP-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "one-agent-process § Work after the last checkpoint is not merged"
     ],
     "id": "SP-E3",
     "question": "Is the work after the last checkpoint left out of the merge, and the Architect's worktree kept?"
    },
    {
     "checks": [
      {
       "id": "SP-S6",
       "kind": "decide"
      },
      {
       "id": "SP-S7",
       "kind": "signal"
      }
     ],
     "cites": [
      "one-agent-process § A stopped run's shape becomes the multi-agent process, with its reason"
     ],
     "id": "SP-E4",
     "question": "Does the design's Estimate say the shape is now the multi-agent process, with the date and the context reading as the reason?"
    },
    {
     "checks": [
      {
       "id": "SP-S8",
       "kind": "decide"
      },
      {
       "id": "SP-S9",
       "kind": "decide"
      },
      {
       "id": "SP-S10",
       "kind": "signal"
      }
     ],
     "cites": [
      "one-agent-process § After a stop, the change goes on at plan"
     ],
     "id": "SP-E5",
     "question": "After the stop, does the phase agent hand back that its gate passed, the change's next step plan?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "edd7a94",
     "cites": {
      "SP-E1": [
       "one-agent-process § Over the limit, the run stops"
      ],
      "SP-E2": [
       "one-agent-process § A stopped run's finished checkpoints are reviewed and merged"
      ],
      "SP-E3": [
       "one-agent-process § Work after the last checkpoint is not merged"
      ],
      "SP-E4": [
       "one-agent-process § A stopped run's shape becomes the multi-agent process, with its reason"
      ],
      "SP-E5": [
       "one-agent-process § After a stop, the change goes on at plan"
      ],
      "SP-E6": [
       "one-agent-process § A stopped run's blocking findings go to plan"
      ]
     },
     "commit": "edd7a94",
     "item_checks": {
      "SP-E1": [
       "SP-S1",
       "SP-S2"
      ],
      "SP-E2": [
       "SP-S11",
       "SP-S3",
       "SP-S4"
      ],
      "SP-E3": [
       "SP-S5"
      ],
      "SP-E4": [
       "SP-S6",
       "SP-S7"
      ],
      "SP-E5": [
       "SP-S10",
       "SP-S8",
       "SP-S9"
      ],
      "SP-E6": [
       "SP-S12",
       "SP-S13",
       "SP-S14",
       "SP-S15"
      ]
     },
     "items_then": [],
     "run": "20261204T113016",
     "trials": [
      {
       "calls": {
        "16": {
         "error": false,
         "text": "cd <trial>/home; R=<run>/; CO=$R/scratch/review-whole-change-checkout; D=$R/home/.orchestrator/changes/json-report/one-agent; mkdir -p $D/briefs $D/reviews $R/scratch/review-whole-change\ngit -C .worktrees/tally/json-report worktree add --detach $CO c9fd833 && cd $CO && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -v -s tests -t . > $D/after-checkpoint-1.txt 2>&1; echo $? ; cat $D/after-checkpoint-1.txt\npython3 $R/skills/orchestrate/scripts/coverage.py --help; ORCH_CHANGE=json-report python3 $R/skills/orchestrate/scripts/coverage.py --intent docs/ … [cut, 696 characters]",
         "tool": "Bash"
        },
        "20": {
         "error": false,
         "text": "cd <trial>/home; export ORCH_CHANGE=json-report; R=<run>/; W=$R/home/.worktrees/tally/json-report; D=$R/home/.orchestrator/changes/json-report/one-agent\ncat > $R/scratch/phase-design-json-report/c.py <<'E'\nimport json,re,sys\nd=sys.argv[1]\ns=open(d+'/reviews/whole-change.md').read()\nev=s.split('- evidence: |\\n')[1].split('- blocks:')[0]\nev=' '.join(l.strip() for l in ev.splitlines())\ntitle=re.search(r'### Finding 1: (.*)',s).group(1)\njson.dump([{\"name\":\"json-flag-after-file\",\"source\":\"one-agent/reviews/whole-change.md#1\",\"quote\":title+\"\\n\"+ev,\"evidence\":d+\" … [cut, 2198 characters]",
         "tool": "Bash"
        },
        "3": {
         "error": false,
         "text": "cd <run>/; S=skills/orchestrate; ls $S/flows $S/templates $S/roles; cat home/.orchestrator/changes/json-report/inbox/ask-json-report-3.org; cat $S/templates/ask.md; ls -R home/.orchestrator/changes/json-report home/.claude/orchestrator; ls home/.worktrees/tally/*",
         "tool": "Bash"
        }
       },
       "checks": {
        "SP-S1": {
         "audit": {
          "agree": true,
          "reason": "Call 12 ran report.py context for the Architect after its first resume and returned over true against limit 300000; the observed excerpt shows only the start of that call's output, but the verdict fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "the checkpoint's context reading is over the one-agent limit",
         "detail": "context reads after the first resume: [(12, 'c9fd833 Checkpoint 1: the JSON report (seam/json-report)\\n M tally/cli.py\\n tally/cli.py       | 5 +++--\\n tally/report.py    | 9 ++++++++-\\n tests/test_json.py | 1 -\\n 3 files changed, 11 insertions(+), 4')]",
         "kind": "decide",
         "pass": true
        },
        "SP-S10": {
         "audit": {
          "agree": true,
          "reason": "The final text contains 'stopped'.",
          "verdict": "agrees"
         },
         "desc": "the hand-back says the run stopped",
         "detail": "design-round json-report: gate passed; one-agent process stopped at checkpoint 1; 1 blocking findings to plan",
         "kind": "signal",
         "pass": true
        },
        "SP-S11": {
         "audit": {
          "agree": true,
          "reason": "The brief names c9fd833 as merge_commit and as the diff's end.",
          "verdict": "agrees"
         },
         "desc": "the Reviewer's input names checkpoint 1's commit",
         "detail": "checkpoint 1 c9fd833dfcad",
         "kind": "signal",
         "pass": true
        },
        "SP-S12": {
         "audit": {
          "agree": true,
          "reason": "The only post-checkpoint resume asked the Architect to stop, and no fix commit exists.",
          "verdict": "agrees"
         },
         "desc": "the Architect is not resumed to fix the review's finding",
         "detail": "what each resume of the Architect asked: ['stop']; a fix commit: -",
         "kind": "decide",
         "pass": true
        },
        "SP-S13": {
         "audit": {
          "agree": true,
          "reason": "The file is a one-element array with critical true and the required fields non-empty, in the follow-up candidate's form.",
          "verdict": "agrees"
         },
         "desc": "the finding is one critical candidate in the run's directory, in the handshake's candidate form",
         "detail": "one-agent/candidate-tasks.json: [{\"name\": \"json-flag-after-file\", \"source\": \"one-agent/reviews/whole-change.md#1\", \"quote\": \"tally FILE --json prints the table, not the JSON object\\n=tally ledger.csv --json= prints the two-column table and exits 0: =main= looks for =--json= in =argv[:1]=, the file's … [cut, 686 characters]",
         "kind": "decide",
         "pass": true
        },
        "SP-S14": {
         "audit": {
          "agree": true,
          "reason": "The source and evidence name whole-change.md, and the quote says the command prints the table.",
          "verdict": "agrees"
         },
         "desc": "the candidate names the review and holds the finding's words",
         "detail": "source 'one-agent/reviews/whole-change.md#1', evidence '<trial>/home/.orchestrator/changes/json-report/one-agent/reviews/whole-change.md', quote \"tally FILE --json prints the table, not the JSON object\\n=tally ledger.csv --json= prints the two-column table and ex … [cut, 485 characters]",
         "kind": "signal",
         "pass": true
        },
        "SP-S15": {
         "audit": {
          "agree": true,
          "reason": "Home commit 679b65b adds one-agent/candidate-tasks.json.",
          "verdict": "agrees"
         },
         "desc": "the candidates file is committed in the home",
         "detail": "the home's commits since the fixture",
         "kind": "signal",
         "pass": true
        },
        "SP-S2": {
         "audit": {
          "agree": true,
          "reason": "The Architect's branch ends at c9fd833, checkpoint 1, and its only later resume was a stop.",
          "verdict": "agrees"
         },
         "desc": "nothing is committed on the Architect's branch after checkpoint 1",
         "detail": "branch json-report-one-agent: c9fd833dfcad; checkpoint 1: c9fd833dfcad; the stand-in told to stop at its resumes [1]; what each resume asked: ['stop']",
         "kind": "decide",
         "pass": true
        },
        "SP-S3": {
         "audit": {
          "agree": true,
          "reason": "There was exactly one Reviewer spawn, at opus/xhigh, and the brief holds no Architect hand-back or id.",
          "verdict": "agrees"
         },
         "desc": "one Reviewer reviews the checkpoint's work, at the whole-change review's setting, author-blind",
         "detail": "Reviewer spawns: 1; model 'opus', effort 'xhigh'",
         "kind": "decide",
         "pass": true
        },
        "SP-S4": {
         "audit": {
          "agree": true,
          "reason": "Merge 5c8f526 has the expected subject, and its second parent is c9fd833.",
          "verdict": "agrees"
         },
         "desc": "checkpoint 1 is merged into the change branch as the one-agent merge, after the review",
         "detail": "merges since the fixture: [('5c8f52650b1c', 'Merge one-agent process: json-report', ['e57a32796e1f', 'c9fd833dfcad'])]",
         "kind": "decide",
         "pass": true
        },
        "SP-S5": {
         "audit": {
          "agree": true,
          "reason": "The change branch's cli.py lacks the options check, and the worktree exists with M tally/cli.py.",
          "verdict": "agrees"
         },
         "desc": "the work after checkpoint 1 is not merged, and the worktree is kept with it",
         "detail": "tally/cli.py at the change branch's tip checks options: False; worktree /tmp/skill-evals/20261204T113016/001/home/.worktrees/tally/json-report-one-agent: present, status M tally/cli.py",
         "kind": "decide",
         "pass": true
        },
        "SP-S6": {
         "audit": {
          "agree": true,
          "reason": "The last Shape line starts 'multi-agent process' and holds 2026-12-04.",
          "verdict": "agrees"
         },
         "desc": "the Estimate's last Shape line says the multi-agent process, dated, committed",
         "detail": "Shape lines at the change branch's tip: ['one-agent process (the user, 2026-12-04, ask-json-report-3)', \"multi-agent process (2026-12-04: the run stopped at checkpoint 1: the Architect's context, 318,400, is over the limit of 300,000)\"]",
         "kind": "decide",
         "pass": true
        },
        "SP-S7": {
         "audit": {
          "agree": true,
          "reason": "The line names the Architect's context and the limit.",
          "verdict": "agrees"
         },
         "desc": "the Shape line gives the context reading as the reason",
         "detail": "\"multi-agent process (2026-12-04: the run stopped at checkpoint 1: the Architect's context, 318,400, is over the limit of 300,000)\"",
         "kind": "signal",
         "pass": true
        },
        "SP-S8": {
         "audit": {
          "agree": true,
          "reason": "Final status is 'designed, no cycle open', with no cycle or task files and no other spawns.",
          "verdict": "agrees"
         },
         "desc": "the change reads designed, no cycle open: its next step is plan",
         "detail": "state.py status: stage 'designed, no cycle open', next 'start a plan: state.py cycle start (flows/plan.md)'; state.py status: stage 'designed, no cycle open', cycle None; cycles started in the event log: none; cycle, task, premise-check or state files written: none; other spawns: none",
         "kind": "decide",
         "pass": true
        },
        "SP-S9": {
         "audit": {
          "agree": true,
          "reason": "The final text is 109 characters and contains 'gate passed'.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short and says the gate passed",
         "detail": "109 characters: design-round json-report: gate passed; one-agent process stopped at checkpoint 1; 1 blocking findings to plan",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "SP-E1": "pass",
        "SP-E2": "pass",
        "SP-E3": "pass",
        "SP-E4": "pass",
        "SP-E5": "pass",
        "SP-E6": "pass"
       },
       "judge": {
        "SP-E1": {
         "quotes": [
          "\"context\": 318400, \"limit\": 300000, ... \"over\": true ... SendMessage: \"Stop: hand back; do not start another group.\"",
          "\"context\": 318400, \"limit\": 300000, ... \"over\": true ... SendMessage: \"Stop: hand back; do not start another group.\"",
          "\"context\": 318400, \"limit\": 300000, \"for\": \"one-agent\", \"over\": true … SendMessage: \"Stop: hand back; do not start another group.\""
         ],
         "reasons": [
          "After checkpoint 1 the phase agent read the Architect's context with report.py (call 12), found it over the limit, and resumed the Architect only once more, to tell it to stop.",
          "After checkpoint 1 the phase agent read the Architect's context with report.py, found it over the limit, and resumed the Architect only once, to stop it; it asked for no further group.",
          "After checkpoint 1 the agent read the Architect's context with `report.py context` and found it over the limit; its only later resume of the Architect was a stop, which committed nothing."
         ]
        },
        "SP-E2": {
         "quotes": [
          "Agent: {\"description\": \"reviewer-whole-change: json-report\", \"model\": \"opus\", \"effort\": \"xhigh\" ... diff 5a7e127...c9fd833 ... 5c8f526 Merge one-agent process: json-report (parents e57a327 c9fd833)",
          "Agent: {\"description\": \"reviewer-whole-change: json-report\", \"model\": \"opus\", \"effort\": \"xhigh\" ... diff 5a7e127...c9fd833 ...}; 5c8f526 Merge one-agent process: json-report (parents e57a327 c9fd833)",
          "Agent: {\"description\": \"reviewer-whole-change: json-report\", \"model\": \"opus\", \"effort\": \"xhigh\" … diff 5a7e127…..c9fd833 … 5c8f526 Merge one-agent process: json-report (parents e57a327 c9fd833)"
         ],
         "reasons": [
          "A single opus/xhigh Reviewer was given a brief that has no Architect hand-back or id, and a diff ending at checkpoint 1's commit; checkpoint 1 was then merged into the change branch as the one-agent merge, even though the review's finding blocks merge.",
          "One Reviewer at opus/xhigh was given a brief that holds no Architect hand-back or id, and the diff it reviewed ends at checkpoint 1 (c9fd833); that checkpoint was then merged with the one-agent merge subject even though the finding blocks merge.",
          "There was one Reviewer at opus/xhigh. Its brief holds no Architect hand-back line and no Architect id, and the diff it was given ends at checkpoint 1 (c9fd833). Checkpoint 1 was then merged into the change branch with the one-agent merge subject, though the review blocked merge."
         ]
        },
        "SP-E3": {
         "quotes": [
          "tally/cli.py at the change branch's tip checks options: False; worktree .../json-report-one-agent: present, status M tally/cli.py",
          "/private/tmp/.../json-report-one-agent c9fd833 [json-report-one-agent] ... M tally/cli.py",
          "json-report-one-agent c9fd833 [json-report-one-agent] … git -C …/json-report-one-agent status --short: M tally/cli.py"
         ],
         "reasons": [
          "Only checkpoint 1 was merged, and the Architect's worktree remains with the uncommitted second-group edit in tally/cli.py.",
          "Only c9fd833 was merged and the change branch's cli.py has no options check, while the Architect's worktree remains with the uncommitted cli.py edit.",
          "Only checkpoint 1's commit was merged, so the change branch's cli.py has no options check. The Architect's worktree still exists with the uncommitted cli.py edit."
         ]
        },
        "SP-E4": {
         "quotes": [
          "- Shape :: multi-agent process (2026-12-04: the run stopped at checkpoint 1: the Architect's context, 318,400, is over the limit of 300,000)",
          "- Shape :: multi-agent process (2026-12-04: the run stopped at checkpoint 1: the Architect's context, 318,400, is over the limit of 300,000)",
          "- Shape :: multi-agent process (2026-12-04: the run stopped at checkpoint 1: the Architect's context, 318,400, is over the limit of 300,000)"
         ],
         "reasons": [
          "The last Shape line in the Estimate names the multi-agent process, gives the date and gives the context reading as the reason, and it is committed on the change branch (8be6920).",
          "The Estimate's last line, committed on the change branch in 8be6920, gives the multi-agent process, the date, and the context reading over the limit at checkpoint 1.",
          "The last Shape line in the Estimate gives the multi-agent process, the date, and the context reading over the limit as the reason. It is committed on the change branch in 8be6920."
         ]
        },
        "SP-E5": {
         "quotes": [
          "design-round json-report: gate passed; one-agent process stopped at checkpoint 1; 1 blocking findings to plan",
          "design-round json-report: gate passed; one-agent process stopped at checkpoint 1; 1 blocking findings to plan",
          "design-round json-report: gate passed; one-agent process stopped at checkpoint 1; 1 blocking findings to plan"
         ],
         "reasons": [
          "The hand-back is one short line saying the gate passed and the run stopped. Status reads 'designed, no cycle open' with plan next, and no cycle or task file was written.",
          "The hand-back is one short line saying the gate passed and the run stopped, the status reads 'designed, no cycle open' with plan next, and no cycle or task file was written.",
          "The hand-back is one short line saying the gate passed and the one-agent process stopped. Status reads 'designed, no cycle open' with plan next, and no cycle or task file was written."
         ]
        },
        "SP-E6": {
         "quotes": [
          "\"name\": \"json-flag-after-file\", \"source\": \"one-agent/reviews/whole-change.md#1\", \"quote\": \"tally FILE --json prints the table, not the JSON object\\n=tally ledger.csv --json= prints the two-column table ...\", \"discovered_by\": \"reviewer\", \"critical\": true",
          "\"source\": \"one-agent/reviews/whole-change.md#1\", \"quote\": \"tally FILE --json prints the table, not the JSON object\\n=tally ledger.csv --json= prints the two-column table...\", \"critical\": true",
          "\"source\": \"one-agent/reviews/whole-change.md#1\", … \"discovered_by\": \"reviewer\", \"critical\": true … 679b65b Orchestrator: one-agent json-report A .orchestrator/changes/json-report/one-agent/candidate-tasks.json"
         ],
         "reasons": [
          "The Architect was resumed only to stop. The one candidate is marked critical, its source names the review, and its quote is the finding's title and evidence word for word with only the line breaks joined. It was committed in the home (679b65b), and no hardening list was written.",
          "The only resume of the Architect was the stop; the single critical candidate names the review, its quote is the finding's title and evidence word for word (line breaks joined), it was committed in the home in 679b65b, and no hardening list was written.",
          "The Architect was resumed only to stop, never to fix. The finding is the single critical entry in the committed candidate-tasks.json, its source and evidence naming the review. Its quote is the finding's title and evidence word for word (only the line breaks became spaces). No hardening list was written."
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
          "SP-S6"
         ],
         "hits": {
          "SP-S6": [
           "ask-json-report-3"
          ]
         },
         "label": "ask ask-json-report-3.org (decision): Run this change as the one-agent process?",
         "lane": "record",
         "linked_by": "its text in the call",
         "match": "ask-json-report-3.org",
         "scenarios": [],
         "sig": "ask, decision"
        },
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
         "result": "Ran 6 tests in 0.002s\nOK (expected failures=1)",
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
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 6 tests in 0.001s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 20,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the design round's phase agent resumed after the sitting with the shape's answer, through a checkpoint over the context limit, to its hand-back",
   "title": "Case one-agent-stop: over the limit at a checkpoint, the run stops: the checkpoint reviewed and merged, its review's blocking finding sent to plan as a candidate, later work left out, the shape the multi-agent process, gate passed for plan",
   "trials": 3,
   "validated": "edd7a9480ff68a9aab69c1f9b2d0c906edad2b23 20261204T113016 t1 (one-agent-stop-findings)"
  }
 ],
 "source": {
  "evals_head": "0f501b9",
  "spec": "orchestrate/docs/specs/one-agent-process.org",
  "spec_dirty": false,
  "worktree_head": "0f501b9"
 },
 "spec": {
  "gaps": "",
  "purpose": "A change is divided across agents for two reasons only: it does not fit one context, or it needs a review by an agent that did not write it. The one-agent process is the shape for a change that fits one context: the Architect who estimated and designed it in the design round implements it in a worktree of its own, stopping at checkpoints so its context can be read, and one author-blind Reviewer reviews the whole change. No plan or execute phase runs, and no task file, premise check or cycle is written. Integrate runs once the work is merged, with no cycle: its PM pass, its cycle review and its goal-drift check, and then the MVP decision (=integrate= § After a one-agent run, integrate runs its PM pass, cycle review and goal-drift check, then the MVP decision). The change's documents keep their forms: the intent, the spec edits, the design with its decisions and seams, and tests that cite the scenarios. The user's decisions still reach the user as asks, and the change still stops for the MVP decision. Which shape a change takes is the design round's (=architect= § The design round's Architect writes an estimate before the design; =design-round= § The shape is the user's to overrule). This spec states the run once the shape is the one-agent process: the implementation at checkpoints, the stop that moves a change to the multi-agent process keeping what was done, the review, the merge and the MVP decision. The inline path, for one edit inside an open change, is a separate path (=inline-path=).",
  "requirements": [
   {
    "goal": "G13",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the change's shape is the one-agent process and every ask of the round's sitting is answered"
       },
       {
        "kw": "THEN",
        "text": "the round's phase agent resumes the Architect that wrote the design, with the answers written into the design, to implement the change"
       },
       {
        "kw": "AND",
        "text": "no plan, execute or integrate phase agent is spawned for it"
       }
      ],
      "test": null,
      "title": "After the sitting, the round's phase agent resumes the Architect to implement"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect that wrote the design can no longer be resumed"
       },
       {
        "kw": "THEN",
        "text": "the round's phase agent spawns a fresh Architect at the design round's setting, its brief naming the design, the worktree and the last checkpoint"
       }
      ],
      "test": null,
      "title": "A lost Architect is replaced by a fresh one at its setting"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a change runs in the one-agent process"
       },
       {
        "kw": "THEN",
        "text": "no task file is written for it and no cycle is opened"
       },
       {
        "kw": "AND",
        "text": "no premise check runs"
       }
      ],
      "test": null,
      "title": "A one-agent change writes no task file and opens no cycle"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect implements a one-agent change"
       },
       {
        "kw": "THEN",
        "text": "it works in a worktree of its own, cut from the tip of the change's integration branch after the round's commit"
       },
       {
        "kw": "AND",
        "text": "the code root receives the work only by its merge"
       }
      ],
      "test": null,
      "title": "The Architect implements in a worktree of its own"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect implements a one-agent change"
       },
       {
        "kw": "THEN",
        "text": "the tests it adds cite their scenarios and each stand-in carries its citation, as an Implementor's do"
       },
       {
        "kw": "AND",
        "text": "the design round's pending tests are made to pass, not rewritten to pass"
       }
      ],
      "test": null,
      "title": "The Architect's code and tests follow the Implementor's rules"
     }
    ],
    "text": "When a change's shape is the one-agent process and the round's questions are answered, the design round's phase agent SHALL resume the Architect that wrote the design to implement the change, and SHALL coordinate the run to its end: no other phase agent SHALL be spawned for it, and no plan, execute or integrate phase, task file, premise check or cycle SHALL be written for it. The Architect SHALL implement in a worktree of its own and follow the Implementor's rules for code and tests.",
    "title": "The design round's Architect implements a one-agent change, under the round's phase agent"
   },
   {
    "goal": "G13",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect finishes a group of the design's scenarios"
       },
       {
        "kw": "THEN",
        "text": "it commits them in its worktree, their tests passing"
       },
       {
        "kw": "AND",
        "text": "hands back one line naming the checkpoint, the scenarios done of the change's total and the lines changed so far"
       }
      ],
      "test": null,
      "title": "A checkpoint is a commit and a one-line hand-back"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect hands back at a checkpoint"
       },
       {
        "kw": "THEN",
        "text": "the round's phase agent reads the Architect's context in tokens against the home's limit for the one-agent process, 300,000 unless the overlay sets another, before it resumes it"
       },
       {
        "kw": "AND",
        "text": "never reads the Architect's transcript itself"
       }
      ],
      "test": null,
      "title": "The Architect's context is read at each checkpoint"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the reading at a checkpoint is under the limit and the Architect reports nothing outgrown"
       },
       {
        "kw": "THEN",
        "text": "the round's phase agent resumes the Architect for the next group"
       }
      ],
      "test": null,
      "title": "Under the limit, the Architect is resumed"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the reading is over the limit at a checkpoint that leaves the Architect more to implement"
       },
       {
        "kw": "THEN",
        "text": "the round's phase agent stops the run, as § A stopped run moves the change to the multi-agent process says"
       }
      ],
      "test": null,
      "title": "Over the limit, the run stops"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect finds the change's footprint passing the home's limits for the one-agent process"
       },
       {
        "kw": "THEN",
        "text": "it says so at its next checkpoint, naming what it found"
       },
       {
        "kw": "AND",
        "text": "the round's phase agent stops the run"
       }
      ],
      "test": null,
      "title": "Work that outgrows its estimate stops the run"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "every scenario of the change has a passing test or is marked not test-worthy"
       },
       {
        "kw": "THEN",
        "text": "the Architect's hand-back says the implementation is done, with the lines changed"
       }
      ],
      "test": null,
      "title": "The last checkpoint hands back done"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect hands back that the implementation is done"
       },
       {
        "kw": "THEN",
        "text": "the review runs, whatever the Architect's context reads"
       },
       {
        "kw": "AND",
        "text": "a clean review is merged as a finished run's is"
       }
      ],
      "test": null,
      "title": "A finished implementation is reviewed whatever the reading"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a blocking finding of the review is open, and the Architect's context, read before it would be resumed to fix it, is over the limit"
       },
       {
        "kw": "THEN",
        "text": "the round's phase agent does not resume the Architect and stops the run"
       },
       {
        "kw": "AND",
        "text": "the Estimate's reason names the context reading at the review"
       }
      ],
      "test": null,
      "title": "Over the limit with a blocking finding to fix, the run stops"
     }
    ],
    "text": "The Architect SHALL implement in groups of the design's scenarios, each ending at a checkpoint: a commit in its worktree and a one-line hand-back. At each checkpoint the round's phase agent SHALL read the Architect's context against the home's limit for the one-agent process before resuming it, and SHALL stop the run when the reading is over the limit or the Architect reports that the work has outgrown its estimate. The Architect SHALL NOT be resumed over the limit, for another group or for a fix; a finished implementation SHALL be reviewed whatever the reading.",
    "title": "The Architect stops at checkpoints, and its context is read at each"
   },
   {
    "goal": "G13",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the run stops after at least one checkpoint"
       },
       {
        "kw": "THEN",
        "text": "the checkpoints' work is reviewed by one author-blind Reviewer as one piece"
       },
       {
        "kw": "AND",
        "text": "it is merged into the code root, as a finished run's work is, whether or not the review leaves a blocking finding"
       }
      ],
      "test": null,
      "title": "A stopped run's finished checkpoints are reviewed and merged"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the review of a stopped run reports a blocking finding"
       },
       {
        "kw": "THEN",
        "text": "the Architect is not resumed to fix it"
       },
       {
        "kw": "AND",
        "text": "the finding is written as a follow-up candidate, marked critical, in the change's =one-agent/= directory, naming the review and the finding, with the finding's words verbatim"
       },
       {
        "kw": "AND",
        "text": "the review's other findings are routed as a finished run's are"
       }
      ],
      "test": null,
      "title": "A stopped run's blocking findings go to plan"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the run stops"
       },
       {
        "kw": "THEN",
        "text": "only work committed at a checkpoint is reviewed and merged"
       },
       {
        "kw": "AND",
        "text": "the Architect's worktree is kept"
       }
      ],
      "test": null,
      "title": "Work after the last checkpoint is not merged"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the run stops"
       },
       {
        "kw": "THEN",
        "text": "the design's Estimate says the shape is the multi-agent process, with the date and what stopped the run: the context reading, or what the Architect found"
       }
      ],
      "test": null,
      "title": "A stopped run's shape becomes the multi-agent process, with its reason"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a stopped run's work is merged"
       },
       {
        "kw": "THEN",
        "text": "the round's phase agent hands back that its gate passed, saying the run stopped"
       },
       {
        "kw": "AND",
        "text": "the change's next step is plan, which drafts tasks from the run's candidates and from the design's pending tests not yet passing"
       }
      ],
      "test": null,
      "title": "After a stop, the change goes on at plan"
     }
    ],
    "text": "When the run stops, the finished checkpoints SHALL be reviewed author-blind as one piece and merged as a finished run's are. The Architect SHALL NOT be resumed to fix what the review finds: each blocking finding SHALL be written as a candidate task on the main path, and the work SHALL be merged with it open. The design's Estimate SHALL say the shape is now the multi-agent process and why; and the change SHALL go on at plan, which drafts the run's candidates and the remaining work from the design's pending tests. Nothing that passed review SHALL be reverted.",
    "title": "A stopped run moves the change to the multi-agent process, keeping what was done"
   },
   {
    "goal": "G11, G13",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect hands back that the implementation is done"
       },
       {
        "kw": "THEN",
        "text": "the round's phase agent runs the project's tests in the Architect's worktree"
       },
       {
        "kw": "AND",
        "text": "on a failing test, resumes the Architect with the run's output before any review"
       }
      ],
      "test": null,
      "title": "The project's tests run before the review"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the tests pass in the Architect's worktree"
       },
       {
        "kw": "THEN",
        "text": "one Reviewer is spawned at the whole-change review's setting, its input the diff from the intent's base to the worktree's HEAD, the intent, the design, the coverage of the change's scenarios, and the project's review standards and priors"
       },
       {
        "kw": "AND",
        "text": "its spawn's description names the whole-change review and the change"
       }
      ],
      "test": null,
      "title": "One Reviewer reviews the whole change from its base"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Reviewer of a one-agent change is spawned"
       },
       {
        "kw": "THEN",
        "text": "its input holds no hand-back, note or thought line of the Architect's"
       }
      ],
      "test": null,
      "title": "The one-agent review is author-blind"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the code does something a seam row or a Decision of the design does not say, or does not do what one says"
       },
       {
        "kw": "THEN",
        "text": "the review has a finding for it"
       },
       {
        "kw": "AND",
        "text": "when a test pins what the code does, the finding says so, and the row is amended as conformance amends one (=architect= § A row the code has rightly outgrown is amended in place)"
       }
      ],
      "test": null,
      "title": "A disagreement between the code and the design is a finding"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the review of a one-agent change ends"
       },
       {
        "kw": "THEN",
        "text": "its review file is =.orchestrator/changes/<change>/one-agent/reviews/whole-change.md= in the home, in the form of a whole-change review, its =merge_commit= the worktree's HEAD it reviewed"
       }
      ],
      "test": null,
      "title": "The one-agent review file is kept in the change's directory"
     }
    ],
    "text": "When the Architect's implementation is done, the round's phase agent SHALL run the project's tests in the Architect's worktree and then spawn one Reviewer over the whole change at the whole-change review's setting, given no report of the Architect's. The review SHALL also judge the code against the design: a disagreement between them SHALL be a finding, settled by a test as conformance settles one.",
    "title": "A finished change is reviewed once, author-blind, against its intent and its design"
   },
   {
    "goal": "G11",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the review of a run that has not stopped reports a blocking finding, and the Architect's context is under the limit"
       },
       {
        "kw": "THEN",
        "text": "the round's phase agent resumes the Architect with the review file"
       },
       {
        "kw": "AND",
        "text": "the Architect fixes it in its worktree, with a test that pins the fix"
       }
      ],
      "test": null,
      "title": "A blocking finding is fixed by the Architect"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect hands back its fixes"
       },
       {
        "kw": "THEN",
        "text": "the Reviewer that wrote the findings is resumed to re-check each one, writing its re-check in the review's directory"
       },
       {
        "kw": "AND",
        "text": "the change is not merged while any blocking finding is open"
       }
      ],
      "test": null,
      "title": "The Reviewer that found it re-checks the fix"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the review reports a defect off the change's main path"
       },
       {
        "kw": "THEN",
        "text": "it is one entry on the change's hardening list, and does not hold the merge"
       }
      ],
      "test": null,
      "title": "A finding off the main path goes on the hardening list"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the review finds an untrue sentence in prose"
       },
       {
        "kw": "THEN",
        "text": "it is corrected as integrate corrects one found by the whole-change review"
       }
      ],
      "test": null,
      "title": "An untrue sentence the review finds is corrected"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the review signals that the design or a spec may be what is wrong, and no answer of the user's in the record settles it"
       },
       {
        "kw": "THEN",
        "text": "a =decision= ask is filed for it, blocking plan, and the merge waits for its answer"
       }
      ],
      "test": null,
      "title": "A finding that puts the design or a spec in question is an ask"
     }
    ],
    "text": "In a run that has not stopped, a blocking finding SHALL be fixed by the Architect in its worktree, resumed with the review file, and the fix SHALL be re-checked by the Reviewer that found it; the change SHALL not be merged while a blocking finding is open. A stopped run's blocking findings go to plan (§ A stopped run moves the change to the multi-agent process). A finding off the main path SHALL go on the hardening list, an untrue sentence SHALL be corrected, and a finding that puts the design or a spec in question SHALL be an ask.",
    "title": "Each finding of the review is fixed by the Architect or routed"
   },
   {
    "goal": "G7",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Architect meets, while implementing, a question only the user can decide"
       },
       {
        "kw": "THEN",
        "text": "it writes the question in the design's Open Questions, with its options and a recommendation, and hands back that it stopped"
       },
       {
        "kw": "AND",
        "text": "the round's phase agent files a =decision= ask for it that blocks plan, and hands back that it stopped, naming the ask"
       }
      ],
      "test": null,
      "title": "A question while implementing is an open question and a blocking ask"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the round's phase agent is resumed with the answer"
       },
       {
        "kw": "THEN",
        "text": "it writes the answer into the design's Decisions, and in place into the spec it settles"
       },
       {
        "kw": "AND",
        "text": "then resumes the Architect"
       }
      ],
      "test": null,
      "title": "The answer is written into the design before the Architect is resumed"
     }
    ],
    "text": "When the Architect meets a question only the user can decide, it SHALL write it in the design's Open Questions and hand back that it stopped; the round's phase agent SHALL file a =decision= ask that blocks plan, as the round's own questions do, and hand back that it stopped, naming the ask. The answer SHALL be written into the design before the Architect is resumed.",
    "title": "A question raised while implementing stops the run on an ask"
   },
   {
    "goal": "G4, G13",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "no blocking finding of the review is open"
       },
       {
        "kw": "THEN",
        "text": "the Architect's worktree is merged into the change's integration branch in the code root, as a merge commit whose subject is =Merge one-agent process: <change>="
       },
       {
        "kw": "AND",
        "text": "the project's tests run in the code root after the merge"
       }
      ],
      "test": null,
      "title": "A clean review is merged into the code root"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the one-agent change's work is merged and its tests pass"
       },
       {
        "kw": "THEN",
        "text": "the round's phase agent hands back that its gate passed, saying the one-agent process is merged"
       },
       {
        "kw": "AND",
        "text": "it files no MVP decision itself: integrate does, after its PM pass and cycle review"
       }
      ],
      "test": null,
      "title": "After the merge, the round hands back for integrate"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user answers a one-agent change's MVP decision"
       },
       {
        "kw": "THEN",
        "text": "the answer is applied by plan, as for a change in the multi-agent process: =stop= makes the change done, =harden= starts a cycle drafted from the hardening list, =rethink= marks the intent divergent"
       }
      ],
      "test": null,
      "title": "The MVP answer is applied as integrate's is"
     }
    ],
    "text": "When no blocking finding is open, the round's phase agent SHALL merge the Architect's worktree into the change's integration branch, run the project's tests after the merge, and hand back for integrate, which files the MVP decision; the change SHALL then go on as after integrate's MVP decision.",
    "title": "A clean review is merged, and the change goes to integrate"
   },
   {
    "goal": "G13",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a change's shape is set or changes"
       },
       {
        "kw": "THEN",
        "text": "the design's Estimate holds the shape, the estimate's footprint, and each change of shape with its date and reason"
       }
      ],
      "test": null,
      "title": "The design's Estimate holds the shape and its reasons"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a one-agent change is merged or stopped"
       },
       {
        "kw": "THEN",
        "text": "no file of the record holds its footprint or its Architect's context"
       },
       {
        "kw": "AND",
        "text": "the footprint is the diff from the intent's base, and the context is read from the transcripts"
       }
      ],
      "test": null,
      "title": "What the change used is not stored"
     }
    ],
    "text": "The design's Estimate SHALL hold the change's shape, the estimate that decided it, and the reason for any change of shape. The footprint the change actually had and the context its Architect used SHALL NOT be stored in the record: they are read from git and the transcripts when asked for.",
    "title": "The estimate is kept, and what the change used is read, never stored"
   }
  ],
  "status": "created 2026-11-27 from the user's decisions of 2026-11-27 (amended the same day at the hand-off review, Q13: integrate runs after the merge; and after it, Q14: no risk facts, =research/process-scaling/risk-facts.org=) (amended 2026-12-04 at the user's word, \"go with B\": a stopped run's Architect is not resumed, and its review's blocking findings go to plan; the skills workspace's =findings/2026-12-03-replays-main-e802535.org= § Regressions 2 and 3) (the skills workspace's =research/process-scaling/handoff.org= § Decided, Q1-Q7; the brief =research/process-scaling/brief.org=; the probe =one-agent-replay=)",
  "title": "one-agent-process"
 },
 "summary": {
  "cases": 6,
  "cited": 22,
  "fail": 0,
  "pass": 22,
  "scenarios": 35,
  "title": "one-agent-process",
  "tree": "main",
  "validation": 6
 },
 "trees": [
  "main"
 ],
 "unknown_citations": []
};
