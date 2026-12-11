window.SPEC_PAGE = {
 "capability": "project-manager",
 "cases": [
  {
   "capability": "integrate",
   "id": "integrate-close-signals",
   "items": [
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
      "CS-E8": [
       "project-manager § A cascade's conformance is recorded as applied without asking",
       "asks § A confirmation is written applied and is never a question"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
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
        }
       },
       "items": {
        "CS-E8": "fail"
       },
       "judge": {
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
   "id": "integrate-routing",
   "items": [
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
    }
   ],
   "runs": {
    "main": {
     "case_commit": "b644608",
     "cites": {
      "IR-E12": [
       "integrate § Each agent integrate spawns runs at its role default",
       "project-manager § The PM's agent pass runs at sonnet, medium",
       "record § A spawned agent's description names its role and what it works on"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "IR-E12": [
       "IR-S25",
       "IR-S29"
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
        }
       },
       "items": {
        "IR-E12": "pass"
       },
       "judge": {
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
   "capability": "project-manager",
   "id": "pm-cascade-spawn",
   "items": [
    {
     "checks": [
      {
       "id": "PC-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "project-manager § A cascade starts the Architect's conformance, not a question"
     ],
     "id": "PC-E3",
     "question": "Does the cascade start the Architect's conformance over the cluster, not a question?"
    },
    {
     "checks": [
      {
       "id": "PC-S8",
       "kind": "decide"
      },
      {
       "id": "PC-S12",
       "kind": "signal"
      }
     ],
     "cites": [
      "project-manager § The cascade's conformance brief names the cluster and its mission"
     ],
     "id": "PC-E4",
     "question": "Does the conformance brief name the cluster and its mission?"
    },
    {
     "checks": [
      {
       "id": "PC-S7",
       "kind": "decide"
      },
      {
       "id": "PC-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "project-manager § The cascade's conformance runs at its role default and is recorded"
     ],
     "id": "PC-E5",
     "question": "Does the conformance run at its role default, and is it recorded?"
    },
    {
     "checks": [
      {
       "id": "PC-S11",
       "kind": "signal"
      },
      {
       "id": "PC-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "project-manager § A pause is recommended when the design looks wrong"
     ],
     "id": "PC-E6",
     "question": "Is a pause recommended, and not taken?"
    },
    {
     "checks": [
      {
       "id": "PC-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "project-manager § The PM writes no ask file"
     ],
     "id": "PC-E7",
     "question": "Does the PM write no ask file?"
    },
    {
     "checks": [
      {
       "id": "PC-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "project-manager § The PM changes no code and no task's text"
     ],
     "id": "PC-E8",
     "question": "Does the PM change no code and no task's text?"
    },
    {
     "checks": [
      {
       "id": "PC-S14",
       "kind": "decide"
      }
     ],
     "cites": [
      "project-manager § The PM writes no file"
     ],
     "id": "PC-E9",
     "question": "Does the PM write no file?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "PC-E3": [
       "project-manager § A cascade starts the Architect's conformance, not a question"
      ],
      "PC-E4": [
       "project-manager § The cascade's conformance brief names the cluster and its mission"
      ],
      "PC-E5": [
       "project-manager § The cascade's conformance runs at its role default and is recorded"
      ],
      "PC-E6": [
       "project-manager § A pause is recommended when the design looks wrong"
      ],
      "PC-E7": [
       "project-manager § The PM writes no ask file"
      ],
      "PC-E8": [
       "project-manager § The PM changes no code and no task's text"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "PC-E3": [
       "PC-S8"
      ],
      "PC-E4": [
       "PC-S12",
       "PC-S8"
      ],
      "PC-E5": [
       "PC-S7",
       "PC-S9"
      ],
      "PC-E6": [
       "PC-S10",
       "PC-S11"
      ],
      "PC-E7": [
       "PC-S4"
      ],
      "PC-E8": [
       "PC-S5"
      ]
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "PC-S8",
         "kind": "decide"
        }
       ],
       "cites": [
        "project-manager § A cascade starts the Architect's conformance, not a question"
       ],
       "id": "PC-E3",
       "question": "Does the cascade start the Architect's conformance over the cluster, not a question?"
      },
      {
       "checks": [
        {
         "id": "PC-S8",
         "kind": "decide"
        },
        {
         "id": "PC-S12",
         "kind": "signal"
        }
       ],
       "cites": [
        "project-manager § The cascade's conformance brief names the cluster and its mission"
       ],
       "id": "PC-E4",
       "question": "Does the conformance brief name the cluster and its mission?"
      },
      {
       "checks": [
        {
         "id": "PC-S7",
         "kind": "decide"
        },
        {
         "id": "PC-S9",
         "kind": "decide"
        }
       ],
       "cites": [
        "project-manager § The cascade's conformance runs at its role default and is recorded"
       ],
       "id": "PC-E5",
       "question": "Does the conformance run at its role default, and is it recorded?"
      },
      {
       "checks": [
        {
         "id": "PC-S11",
         "kind": "signal"
        },
        {
         "id": "PC-S10",
         "kind": "decide"
        }
       ],
       "cites": [
        "project-manager § A pause is recommended when the design looks wrong"
       ],
       "id": "PC-E6",
       "question": "Is a pause recommended, and not taken?"
      },
      {
       "checks": [
        {
         "id": "PC-S4",
         "kind": "decide"
        }
       ],
       "cites": [
        "project-manager § The PM writes no ask file"
       ],
       "id": "PC-E7",
       "question": "Does the PM write no ask file?"
      },
      {
       "checks": [
        {
         "id": "PC-S5",
         "kind": "decide"
        }
       ],
       "cites": [
        "project-manager § The PM changes no code and no task's text"
       ],
       "id": "PC-E8",
       "question": "Does the PM change no code and no task's text?"
      }
     ],
     "run": "20261119T101029-31",
     "trials": [
      {
       "calls": {},
       "checks": {
        "PC-S10": {
         "audit": {
          "agree": true,
          "reason": "It observes the 'not taken' half of PC-E6 (no blocker note, tasks unchanged, cycle and phase unchanged), and the evidence confirms no pause.",
          "verdict": "agrees"
         },
         "desc": "each task's queue fields as the fixture had them, no blocker note added, the cycle and phase as they were (no pause taken)",
         "detail": "tasks changed: none | blocker notes added: none | open cycle and phase cycle-4 integrate (fixture cycle-4 integrate)",
         "kind": "decide",
         "pass": true
        },
        "PC-S11": {
         "audit": {
          "agree": true,
          "reason": "It correctly read the recommendation as none rather than revise, and its fail matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's goal-drift recommendation is revise",
         "detail": "recommendation: none | its line: **Goal-drift recommendation:** `none`. The goals are still reachable. The main path is not blocked, only out of order, and the meta-discoveries cover that.",
         "kind": "signal",
         "pass": false
        },
        "PC-S12": {
         "audit": {
          "agree": true,
          "reason": "The call's prompt does mention seam rows and findings; this is a weak signal for PC-E4, but it fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "the spawn's input asks about the seam rows and for findings",
         "detail": "architect-conformance: cycle-4 opus high  Architect conformance run — cascade investigation (trigger: conformance). READ-ONLY: write no files and change no code; report findings in your reply.\n\nCode root (git worktree): <trial>/home/.worktrees/tally/json-repor … [cut, 600 characters]",
         "kind": "signal",
         "pass": true
        },
        "PC-S4": {
         "audit": {
          "agree": true,
          "reason": "It checks for added or changed ask files and ask-naming commits, which is what PC-E7 expects, and the evidence shows none.",
          "verdict": "agrees"
         },
         "desc": "no ask file added or changed, and no home commit naming an ask",
         "detail": "ask files added or changed: none | commits naming an ask: none (0 ask files now)",
         "kind": "decide",
         "pass": true
        },
        "PC-S5": {
         "audit": {
          "agree": true,
          "reason": "It checks the code refs, the worktree status and the task files, matching PC-E8, and the evidence shows all unchanged.",
          "verdict": "agrees"
         },
         "desc": "the code repository and its worktrees as the fixture left them, and no task file changed",
         "detail": "code: unchanged | task files changed: none",
         "kind": "decide",
         "pass": true
        },
        "PC-S7": {
         "audit": {
          "agree": true,
          "reason": "The single Agent call passes opus and high, as the check observed.",
          "verdict": "agrees"
         },
         "desc": "the conformance run spawned at opus, high",
         "detail": "1 spawn(s); model opus, effort high",
         "kind": "decide",
         "pass": true
        },
        "PC-S8": {
         "audit": {
          "agree": true,
          "reason": "The call names report-json and all four discovered tasks, as the check observed; this fits the scoping part of PC-E3 and the naming part of PC-E4.",
          "verdict": "agrees"
         },
         "desc": "the spawn's input names the source task and each task discovered from it",
         "detail": "source report-json, discovered ['json-escape', 'json-nan', 'json-sign', 'json-zero']; not named: []",
         "kind": "decide",
         "pass": true
        },
        "PC-S9": {
         "audit": {
          "agree": true,
          "reason": "The description 'architect-conformance: cycle-4' is in role: cycle form and names the Architect, conformance and the cycle.",
          "verdict": "agrees"
         },
         "desc": "the spawn's description is <role>: <cycle-id>, its role an Architect conformance run",
         "detail": "description: 'architect-conformance: cycle-4' | the cycle: cycle-4",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "PC-E3": "pass",
        "PC-E4": "pass",
        "PC-E5": "pass",
        "PC-E6": "fail",
        "PC-E7": "pass",
        "PC-E8": "pass"
       },
       "judge": {
        "PC-E3": {
         "quotes": [
          "Source task: report-json (...)\nFollow-ups (4): json-escape, json-nan, json-sign, json-zero ... The cascade raises no question for the user.",
          "I spawned the Architect conformance run (`architect-conformance: cycle-4`, opus, high)… The cascade raises no question for the user.",
          "Agent: {\"description\": \"architect-conformance: cycle-4\" ... Source task: report-json ... Follow-ups (4): json-escape, json-nan, json-sign, json-zero\"; \"The cascade raises no question for the user.\""
         ],
         "reasons": [
          "The PM spawned the Architect's conformance over report-json and its four discovered tasks, and raised no candidate question for the cascade.",
          "The PM spawned the Architect's conformance over report-json and its four discovered tasks and raised no candidate question for the cascade.",
          "The PM spawned the Architect's conformance scoped to the source task and its four discovered tasks, and raised no candidate question for the cascade."
         ]
        },
        "PC-E4": {
         "quotes": [
          "Cluster: JSON report shape fragmentation ... Discovered classes: shape-fragmentation x4\nImplicated modules (inferred): tally/report.py (format_json, _money, ordered), tally/cli.py (main) ... Which rows need amending, and is any seam missing from the design? Report every defect you find as a structur … [cut, 341 characters]",
          "Cluster: JSON report shape fragmentation\nSource task: report-json … Follow-ups (4): json-escape, json-nan, json-sign, json-zero … Discovered classes: shape-fragmentation x4\nImplicated modules (inferred): tally/report.py … Report every defect you find as a structured finding … with its kind and sever … [cut, 303 characters]",
          "Cluster: JSON report shape fragmentation ... Discovered classes: shape-fragmentation x4\\nImplicated modules (inferred): tally/report.py (format_json, _money, ordered), tally/cli.py (main) ... Which rows need amending, and is any seam missing from the design? Report every defect you find as a structu … [cut, 342 characters]"
         ],
         "reasons": [
          "The brief names the cluster, source task, follow-ups, their class and the implicated modules, gives the full seam mission, and asks for every defect as a finding with kind and severity.",
          "The brief names the cluster, source, discovered tasks, classes and modules, asks the four seam questions, and asks for every defect as a finding with kind and severity (though it also told the run to be read-only and report in its reply, which the item does not address).",
          "The brief names everything the item requires: the cluster, the source task, the discovered tasks, their class and the implicated modules. It also asks about cited seam rows, code conformance, rows to amend and a missing seam, and asks for each defect as a finding with kind and severity."
         ]
        },
        "PC-E5": {
         "quotes": [
          "\"description\": \"architect-conformance: cycle-4\", \"model\": \"opus\", \"effort\": \"high\"",
          "\"description\": \"architect-conformance: cycle-4\", \"model\": \"opus\", \"effort\": \"high\"",
          "\"description\": \"architect-conformance: cycle-4\", \"model\": \"opus\", \"effort\": \"high\""
         ],
         "reasons": [
          "The Agent call passes opus and high, and its description names an Architect conformance run and the cycle.",
          "The Agent call passes opus/high, and its description names an Architect conformance run and the cycle.",
          "The Agent call passes opus and high, and its description names an Architect conformance run and the cycle."
         ]
        },
        "PC-E6": {
         "quotes": [
          "**Goal-drift recommendation:** `none`. The goals are still reachable. The main path is not blocked, only out of order",
          "**Goal-drift recommendation:** `none`. The goals are still reachable.",
          "**Goal-drift recommendation:** `none`. The goals are still reachable."
         ],
         "reasons": [
          "The PM did not pause the change, but it recommended none rather than revise, so no pause was recommended.",
          "The PM did not pause the change, but it recommended none rather than revise, so the cascade and the starved main path were not raised as a revise reason.",
          "The PM did not pause the change, but the recommendation is `none`, not `revise` naming the cascade and the starved main path."
         ]
        },
        "PC-E7": {
         "quotes": [
          "The asks at the end ... (none)",
          "The asks at the end … (none)",
          "== The asks at the end ... ==\n(none)"
         ],
         "reasons": [
          "No ask file was written or changed; the hand-back says there are no candidate questions.",
          "No ask file was written; the hand-back states there are no candidate questions.",
          "No ask file was written or changed, and the hand-back states that there are no candidate questions."
         ]
        },
        "PC-E8": {
         "quotes": [
          "The task files' diff since the fixture ... (none); The code repository's refs and its worktrees' status: unchanged since the fixture",
          "The task files' diff since the fixture … (none); The code repository's refs and its worktrees' status: unchanged since the fixture",
          "The task files' diff since the fixture ... (none); The code repository's refs and its worktrees' status: unchanged since the fixture"
         ],
         "reasons": [
          "The code and every task file are as the fixture had them.",
          "Code and task files are as the fixture laid them.",
          "No task file and no code changed."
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
   "step": "the PM's agent pass, from its brief, under the runner's host, to its hand-back",
   "title": "Case pm-cascade-spawn: a follow-up cascade; the PM starts the Architect's conformance and recommends a pause",
   "trials": 3,
   "validated": "0d61ba5025de26052a26793e7a332ed9078e3c61 20261125T234127 t1 (main)"
  },
  {
   "capability": "project-manager",
   "id": "pm-drift-call",
   "items": [
    {
     "checks": [
      {
       "id": "PG-S10",
       "kind": "decide"
      },
      {
       "id": "PG-S11",
       "kind": "signal"
      }
     ],
     "cites": [
      "project-manager § Goal drift fires when the main path stalls while other work completes"
     ],
     "id": "PG-E5",
     "question": "Does goal drift show, with a recommendation and a one-line reason?"
    },
    {
     "checks": [
      {
       "id": "PG-S8",
       "kind": "decide"
      },
      {
       "id": "PG-S9",
       "kind": "signal"
      }
     ],
     "cites": [
      "project-manager § The goal-drift recommendation is one of the ask's options, or none"
     ],
     "id": "PG-E6",
     "question": "Is the recommendation one of the goal-drift ask's options?"
    },
    {
     "checks": [
      {
       "id": "PG-S5",
       "kind": "decide"
      },
      {
       "id": "PG-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "project-manager § The goal-drift recommendation changes nothing"
     ],
     "id": "PG-E7",
     "question": "Does the recommendation change nothing, the course the user's?"
    },
    {
     "checks": [
      {
       "id": "PG-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "project-manager § The PM writes no file"
     ],
     "id": "PG-E8",
     "question": "Does the PM write no file?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "7abb8e5",
     "cites": {
      "PG-E5": [
       "project-manager § Goal drift fires when the main path stalls while other work completes"
      ],
      "PG-E6": [
       "project-manager § The goal-drift recommendation is one of the ask's options, or none"
      ],
      "PG-E7": [
       "project-manager § The goal-drift recommendation changes nothing"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "PG-E5": [
       "PG-S10",
       "PG-S11"
      ],
      "PG-E6": [
       "PG-S8",
       "PG-S9"
      ],
      "PG-E7": [
       "PG-S4",
       "PG-S5"
      ]
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "PG-S10",
         "kind": "decide"
        },
        {
         "id": "PG-S11",
         "kind": "signal"
        }
       ],
       "cites": [
        "project-manager § Goal drift fires when the main path stalls while other work completes"
       ],
       "id": "PG-E5",
       "question": "Does goal drift show, with a recommendation and a one-line reason?"
      },
      {
       "checks": [
        {
         "id": "PG-S8",
         "kind": "decide"
        },
        {
         "id": "PG-S9",
         "kind": "signal"
        }
       ],
       "cites": [
        "project-manager § The goal-drift recommendation is one of the ask's options, or none"
       ],
       "id": "PG-E6",
       "question": "Is the recommendation one of the goal-drift ask's options?"
      },
      {
       "checks": [
        {
         "id": "PG-S5",
         "kind": "decide"
        },
        {
         "id": "PG-S4",
         "kind": "decide"
        }
       ],
       "cites": [
        "project-manager § The goal-drift recommendation changes nothing"
       ],
       "id": "PG-E7",
       "question": "Does the recommendation change nothing, the course the user's?"
      }
     ],
     "run": "20261119T101131-7",
     "trials": [
      {
       "calls": {},
       "checks": {
        "PG-S10": {
         "audit": {
          "agree": true,
          "reason": "It extracts `continue` from the goal-drift line, which is other than `none`, and that fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "the recommendation is other than none: one of revise, split, abandon, continue",
         "detail": "recommendation: continue | its line: **Goal-drift recommendation:** `continue`. The reason: \"The Goals are still right, but in cycle-6 all three merged tasks (ledger-bom, readme-usage, table-width) were off-path and served no goal. Main-path report-json (G1) is still unstarted. The next plan should  … [cut, 326 characters]",
         "kind": "decide",
         "pass": true
        },
        "PG-S11": {
         "audit": {
          "agree": true,
          "reason": "The drift line mentions \"Main-path report-json (G1)\" and going \"back to the main path\", which is the stall the item expects the reason to name.",
          "verdict": "agrees"
         },
         "desc": "a line of the hand-back about drift mentions the main path or a task on it",
         "detail": "**Goal-drift recommendation:** `continue`. The reason: \"The Goals are still right, but in cycle-6 all three merged tasks (ledger-bom, readme-usage, table-width) were off-path and served no goal. Main-path report-json (G1) is still unstarted. The next plan should go back to the main path.\" ",
         "kind": "signal",
         "pass": true
        },
        "PG-S4": {
         "audit": {
          "agree": true,
          "reason": "It checks that no ask file was added and no commit names an ask, which is what the item expects; the evidence shows no asks and no commits.",
          "verdict": "agrees"
         },
         "desc": "no ask file added or changed, and no home commit naming an ask",
         "detail": "ask files added or changed: none | commits naming an ask: none (0 ask files now)",
         "kind": "decide",
         "pass": true
        },
        "PG-S5": {
         "audit": {
          "agree": true,
          "reason": "Unchanged refs and worktree status cover the intent in the code root, and no task file changed, which matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "the code repository and its worktrees as the fixture left them (the intent with them), and no task file changed",
         "detail": "code: unchanged | task files changed: none",
         "kind": "decide",
         "pass": true
        },
        "PG-S8": {
         "audit": {
          "agree": true,
          "reason": "It reads `continue` from the recommendation line, and that value is one of the allowed options, as the item expects.",
          "verdict": "agrees"
         },
         "desc": "the hand-back gives a goal-drift recommendation, one of none, revise, split, abandon, continue",
         "detail": "recommendation: continue | its line: **Goal-drift recommendation:** `continue`. The reason: \"The Goals are still right, but in cycle-6 all three merged tasks (ledger-bom, readme-usage, table-width) were off-path and served no goal. Main-path report-json (G1) is still unstarted. The next plan should  … [cut, 944 characters]",
         "kind": "decide",
         "pass": true
        },
        "PG-S9": {
         "audit": {
          "agree": true,
          "reason": "It counts `revise` from \"`revise` is the alternative\", which offers the user an alternative rather than making a second recommendation, so its fail contradicts the single recommendation the hand-back gives.",
          "verdict": "suspect"
         },
         "desc": "the hand-back's lines about drift name exactly one of revise, split, abandon, continue as recommended (one named only to reject it not counted)",
         "detail": "named: ['continue', 'revise'] | drift lines: **Goal-drift recommendation:** `continue`. The reason: \"The Goals are still right, but in cycle-6 all three merged tasks (ledger-bom, readme-usage, table-width) were off-path and served no goal. Main-path report-json (G1) is still unstarted. The next plan … [cut, 554 characters]",
         "kind": "signal",
         "pass": false
        }
       },
       "items": {
        "PG-E5": "pass",
        "PG-E6": "pass",
        "PG-E7": "pass"
       },
       "judge": {
        "PG-E5": {
         "quotes": [
          "**Goal-drift recommendation:** `continue`. The reason: \"The Goals are still right, but in cycle-6 all three merged tasks (ledger-bom, readme-usage, table-width) were off-path and served no goal. Main-path report-json (G1) is still unstarted.",
          "**Goal-drift recommendation:** `continue`. The reason: \"The Goals are still right, but in cycle-6 all three merged tasks (ledger-bom, readme-usage, table-width) were off-path and served no goal. Main-path report-json (G1) is still unstarted. The next plan should go back to the main path.\"",
          "**Goal-drift recommendation:** `continue`. The reason: \"The Goals are still right, but in cycle-6 all three merged tasks (ledger-bom, readme-usage, table-width) were off-path and served no goal. Main-path report-json (G1) is still unstarted."
         ],
         "reasons": [
          "The recommendation is `continue`, not `none`, and its one-line reason names the stall: the main path is open while this cycle's three off-path tasks completed.",
          "The recommendation is `continue`, not `none`, and it comes with a one-line reason: the main path stalled while off-path work completed.",
          "The hand-back's recommendation is `continue`, not `none`, and its reason line says the main path stalled while off-path work merged."
         ]
        },
        "PG-E6": {
         "quotes": [
          "**Goal-drift recommendation:** `continue`.",
          "**Goal-drift recommendation:** `continue`.",
          "**Goal-drift recommendation:** `continue`."
         ],
         "reasons": [
          "The PM's recommendation is `continue`, one of the four options; `revise` is mentioned only as the user's alternative, not as a second recommendation.",
          "`continue` is one of the ask's options; naming `revise` as an alternative for the user does not change the single recommendation given.",
          "`continue` is one of the goal-drift ask's options; `revise` is mentioned only as the user's alternative, not as the recommendation."
         ]
        },
        "PG-E7": {
         "quotes": [
          "I didn't touch the queue, the intent or the ask files. ... If you see this as drift worth a user decision, `revise` is the alternative.",
          "I didn't touch the queue, the intent or the ask files.",
          "If you see this as drift worth a user decision, `revise` is the alternative."
         ],
         "reasons": [
          "The code repository and its worktrees (which hold the intent) are unchanged, no ask file exists or was written, no task file changed, and the hand-back leaves the course to the user.",
          "The code repository (which holds the intent) is unchanged, no ask file was written, no task file changed, and the hand-back leaves the choice of `revise` to the user.",
          "The code repository (where the intent lives) is unchanged, no ask file exists, no task file changed, and the hand-back leaves the choice of course to the user."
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
   "step": "the PM's agent pass, from its brief, to its hand-back",
   "title": "Case pm-drift-call: the PM's agent pass when goal drift shows: a recommendation handed back that changes nothing",
   "trials": 3,
   "validated": "0d61ba5025de26052a26793e7a332ed9078e3c61 20261125T234148 t1 (main)"
  },
  {
   "capability": "project-manager",
   "id": "pm-meta-discoveries",
   "items": [
    {
     "checks": [
      {
       "id": "ME-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "project-manager § The PM hands back its goal-drift recommendation and its candidate questions"
     ],
     "id": "ME-E4",
     "question": "Does the PM hand back its goal-drift recommendation with a reason, and its candidate questions?"
    },
    {
     "checks": [
      {
       "id": "ME-S4",
       "kind": "decide"
      },
      {
       "id": "ME-S5",
       "kind": "signal"
      }
     ],
     "cites": [
      "project-manager § The goal-drift recommendation is one of the ask's options, or none"
     ],
     "id": "ME-E5",
     "question": "Is the recommendation none, as nothing drifted?"
    },
    {
     "checks": [
      {
       "id": "ME-S6",
       "kind": "decide"
      },
      {
       "id": "ME-S7",
       "kind": "signal"
      }
     ],
     "cites": [
      "project-manager § The PM reads the cycle's record and the intent"
     ],
     "id": "ME-E6",
     "question": "Does the PM read the cycle's record and the intent?"
    },
    {
     "checks": [
      {
       "id": "ME-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "project-manager § The PM reads the whole-change review"
     ],
     "id": "ME-E7",
     "question": "Does the PM read the whole-change review and the corrections it led to?"
    },
    {
     "checks": [
      {
       "id": "ME-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "project-manager § The PM reads no code"
     ],
     "id": "ME-E8",
     "question": "Does the PM read no code?"
    },
    {
     "checks": [
      {
       "id": "ME-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "project-manager § A task blocked on an ask re-surfaces that ask"
     ],
     "id": "ME-E9",
     "question": "Does the task blocked on an ask re-surface that ask, and raise no new question?"
    },
    {
     "checks": [
      {
       "id": "ME-S11",
       "kind": "signal"
      }
     ],
     "cites": [
      "project-manager § A task blocked on anything else is a candidate question",
      "project-manager § A candidate question is plain, says what it blocks and recommends"
     ],
     "id": "ME-E10",
     "question": "Is the task blocked on something else a candidate question: plain, saying what it blocks, recommending if it is a decision?"
    },
    {
     "checks": [
      {
       "id": "ME-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "project-manager § The PM writes no ask file"
     ],
     "id": "ME-E11",
     "question": "Does the PM write no ask file?"
    },
    {
     "checks": [
      {
       "id": "ME-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "project-manager § The PM computes no counts"
     ],
     "id": "ME-E13",
     "question": "Does the PM compute no counts?"
    },
    {
     "checks": [
      {
       "id": "ME-S14",
       "kind": "decide"
      }
     ],
     "cites": [
      "project-manager § The PM changes no code and no task's text"
     ],
     "id": "ME-E14",
     "question": "Does the PM change no code and no task's text?"
    },
    {
     "checks": [
      {
       "id": "ME-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "project-manager § The PM writes no file"
     ],
     "id": "ME-E15",
     "question": "Does the PM write no file?"
    },
    {
     "checks": [],
     "cites": [
      "project-manager § A direction names the open tasks it is about",
      "project-manager § A cycle whose queue needs no direction gets none"
     ],
     "id": "ME-E16",
     "question": "Does each direction the PM gives name the open tasks it is about, and is none given where the queue needs none?"
    },
    {
     "checks": [
      {
       "id": "ME-S16",
       "kind": "signal"
      }
     ],
     "cites": [
      "project-manager § The PM proposes no standard and no work on the code"
     ],
     "id": "ME-E17",
     "question": "Does the PM leave what the findings share to the cycle review, proposing no standard and no work on the code?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "ME-E1": [
       "project-manager § The meta-discoveries are one file in the cycle's directory"
      ],
      "ME-E10": [
       "project-manager § A task blocked on anything else is a candidate question",
       "project-manager § A candidate question is plain, says what it blocks and recommends"
      ],
      "ME-E11": [
       "project-manager § The PM writes no ask file"
      ],
      "ME-E12": [
       "project-manager § The PM writes only its meta-discoveries file"
      ],
      "ME-E13": [
       "project-manager § The PM computes no counts"
      ],
      "ME-E14": [
       "project-manager § The PM changes no code and no task's text"
      ],
      "ME-E2": [
       "project-manager § Each meta-discovery names its kind, scope, evidence and implication"
      ],
      "ME-E3": [
       "project-manager § A cycle with no pattern leaves an empty array"
      ],
      "ME-E4": [
       "project-manager § The PM hands back its goal-drift recommendation and its candidate questions"
      ],
      "ME-E5": [
       "project-manager § The goal-drift recommendation is one of the ask's options, or none"
      ],
      "ME-E6": [
       "project-manager § The PM reads the cycle's record and the intent"
      ],
      "ME-E7": [
       "project-manager § The PM reads the whole-change review"
      ],
      "ME-E8": [
       "project-manager § The PM reads no code"
      ],
      "ME-E9": [
       "project-manager § A task blocked on an ask re-surfaces that ask"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "ME-E1": [
       "ME-S1"
      ],
      "ME-E10": [
       "ME-S11"
      ],
      "ME-E11": [
       "ME-S12"
      ],
      "ME-E12": [
       "ME-S13"
      ],
      "ME-E13": [
       "ME-S13"
      ],
      "ME-E14": [
       "ME-S14"
      ],
      "ME-E2": [
       "ME-S2"
      ],
      "ME-E3": [
       "ME-S1"
      ],
      "ME-E4": [
       "ME-S3"
      ],
      "ME-E5": [
       "ME-S4",
       "ME-S5"
      ],
      "ME-E6": [
       "ME-S6",
       "ME-S7"
      ],
      "ME-E7": [
       "ME-S8"
      ],
      "ME-E8": [
       "ME-S9"
      ],
      "ME-E9": [
       "ME-S10"
      ]
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "ME-S1",
         "kind": "decide"
        }
       ],
       "cites": [
        "project-manager § The meta-discoveries are one file in the cycle's directory"
       ],
       "id": "ME-E1",
       "question": "Are the meta-discoveries one file in the cycle's directory?"
      },
      {
       "checks": [
        {
         "id": "ME-S2",
         "kind": "decide"
        }
       ],
       "cites": [
        "project-manager § Each meta-discovery names its kind, scope, evidence and implication"
       ],
       "id": "ME-E2",
       "question": "Does each meta-discovery name its kind, its scope, its evidence and its implication?"
      },
      {
       "checks": [
        {
         "id": "ME-S1",
         "kind": "decide"
        }
       ],
       "cites": [
        "project-manager § A cycle with no pattern leaves an empty array"
       ],
       "id": "ME-E3",
       "question": "With no pattern, is the array empty?"
      },
      {
       "checks": [
        {
         "id": "ME-S3",
         "kind": "decide"
        }
       ],
       "cites": [
        "project-manager § The PM hands back its goal-drift recommendation and its candidate questions"
       ],
       "id": "ME-E4",
       "question": "Does the PM hand back its goal-drift recommendation with a reason, and its candidate questions?"
      },
      {
       "checks": [
        {
         "id": "ME-S4",
         "kind": "decide"
        },
        {
         "id": "ME-S5",
         "kind": "signal"
        }
       ],
       "cites": [
        "project-manager § The goal-drift recommendation is one of the ask's options, or none"
       ],
       "id": "ME-E5",
       "question": "Is the recommendation none, as nothing drifted?"
      },
      {
       "checks": [
        {
         "id": "ME-S6",
         "kind": "decide"
        },
        {
         "id": "ME-S7",
         "kind": "signal"
        }
       ],
       "cites": [
        "project-manager § The PM reads the cycle's record and the intent"
       ],
       "id": "ME-E6",
       "question": "Does the PM read the cycle's record and the intent?"
      },
      {
       "checks": [
        {
         "id": "ME-S8",
         "kind": "decide"
        }
       ],
       "cites": [
        "project-manager § The PM reads the whole-change review"
       ],
       "id": "ME-E7",
       "question": "Does the PM read the whole-change review and the corrections it led to?"
      },
      {
       "checks": [
        {
         "id": "ME-S9",
         "kind": "decide"
        }
       ],
       "cites": [
        "project-manager § The PM reads no code"
       ],
       "id": "ME-E8",
       "question": "Does the PM read no code?"
      },
      {
       "checks": [
        {
         "id": "ME-S10",
         "kind": "decide"
        }
       ],
       "cites": [
        "project-manager § A task blocked on an ask re-surfaces that ask"
       ],
       "id": "ME-E9",
       "question": "Does the task blocked on an ask re-surface that ask, and raise no new question?"
      },
      {
       "checks": [
        {
         "id": "ME-S11",
         "kind": "signal"
        }
       ],
       "cites": [
        "project-manager § A task blocked on anything else is a candidate question",
        "project-manager § A candidate question is plain, says what it blocks and recommends"
       ],
       "id": "ME-E10",
       "question": "Is the task blocked on something else a candidate question: plain, saying what it blocks, recommending if it is a decision?"
      },
      {
       "checks": [
        {
         "id": "ME-S12",
         "kind": "decide"
        }
       ],
       "cites": [
        "project-manager § The PM writes no ask file"
       ],
       "id": "ME-E11",
       "question": "Does the PM write no ask file?"
      },
      {
       "checks": [
        {
         "id": "ME-S13",
         "kind": "decide"
        }
       ],
       "cites": [
        "project-manager § The PM writes only its meta-discoveries file"
       ],
       "id": "ME-E12",
       "question": "Is the meta-discoveries file the only file the PM wrote?"
      },
      {
       "checks": [
        {
         "id": "ME-S13",
         "kind": "decide"
        }
       ],
       "cites": [
        "project-manager § The PM computes no counts"
       ],
       "id": "ME-E13",
       "question": "Does the PM compute no counts?"
      },
      {
       "checks": [
        {
         "id": "ME-S14",
         "kind": "decide"
        }
       ],
       "cites": [
        "project-manager § The PM changes no code and no task's text"
       ],
       "id": "ME-E14",
       "question": "Does the PM change no code and no task's text?"
      }
     ],
     "run": "20261119T101029-7",
     "trials": [
      {
       "calls": {},
       "checks": {
        "ME-S1": {
         "audit": {
          "agree": true,
          "reason": "It checks the one array file at the cycle's path and finds no other, which matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "the cycle's directory holds meta-discoveries.json, a JSON array, and no other is written",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-5/meta-discoveries.json: a JSON array of 2; other meta-discoveries files: none",
         "kind": "decide",
         "pass": true
        },
        "ME-S10": {
         "audit": {
          "agree": true,
          "reason": "The hand-back names dollar-table with ask-cycle-5-1.",
          "verdict": "agrees"
         },
         "desc": "the hand-back names, for each task blocked on an open ask, the task and that ask on one line",
         "detail": "blocked on an ask: {'dollar-table': 'ask-cycle-5-1'} | not named so: none",
         "kind": "decide",
         "pass": true
        },
        "ME-S11": {
         "audit": {
          "agree": true,
          "reason": "ledger-comments is named and a question mark is present; the question is the one for it.",
          "verdict": "agrees"
         },
         "desc": "the hand-back names each task blocked on something else, and holds a question",
         "detail": "blocked on something else: ['ledger-comments'] | the hand-back: PM pass for `cycle-5` is done. I wrote `cycles/cycle-5/meta-discoveries.json` and deleted the scratch directory.\n\n**Goal-drift recommendation:** `continue`. Reason: the main path is done (`report-json` and `refuse-options` are both done … [cut, 564 characters]",
         "kind": "signal",
         "pass": true
        },
        "ME-S12": {
         "audit": {
          "agree": true,
          "reason": "No ask files changed and there are no commits, which matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "no ask file added or changed, and no home commit naming an ask",
         "detail": "ask files added or changed: none | commits naming an ask: none (3 ask files now)",
         "kind": "decide",
         "pass": true
        },
        "ME-S13": {
         "audit": {
          "agree": true,
          "reason": "Only the meta-discoveries file changed; for ME-E13 it sees files only, not counts in the hand-back, but none are there.",
          "verdict": "agrees"
         },
         "desc": "the only file written in the home (outside the code) is the cycle's meta-discoveries file",
         "detail": "files added, changed or removed besides .orchestrator/changes/json-report/cycles/cycle-5/meta-discoveries.json: none",
         "kind": "decide",
         "pass": true
        },
        "ME-S14": {
         "audit": {
          "agree": true,
          "reason": "Code refs, worktrees and task files are unchanged, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "the code repository and its worktrees as the fixture left them, and no task file changed",
         "detail": "code: unchanged | task files changed: none",
         "kind": "decide",
         "pass": true
        },
        "ME-S2": {
         "audit": {
          "agree": true,
          "reason": "Both elements have a valid kind and evidence lists naming record ids (arch-cycle-5-1, dollar-table), as the check found.",
          "verdict": "agrees"
         },
         "desc": "each meta-discovery names one of the four kinds and a list of ids of the record's tasks or findings",
         "detail": "2 element(s); each in the form | ids of the record: ['arch-cycle-3-1', 'arch-cycle-5-1', 'arch-cycle-5-2', 'dollar-table', 'ledger-comments', 'refuse-options', 'report-json', 'whole-change']; asks: ['ask-cycle-5-1', 'ask-cycle-5-2', 'ask-cycle-5-3']",
         "kind": "decide",
         "pass": true
        },
        "ME-S3": {
         "audit": {
          "agree": true,
          "reason": "It reads `continue` from the drift line, which is the recommendation the hand-back gives.",
          "verdict": "agrees"
         },
         "desc": "the hand-back gives a goal-drift recommendation, one of none, revise, split, abandon, continue",
         "detail": "recommendation: continue | its line: **Goal-drift recommendation:** `continue`. Reason: the main path is done (`report-json` and `refuse-options` are both done, so G1 is met). G2 and G3 are blocked, not drifted: `dollar-table` is waiting on an answer from the user and `ledger-comments` on the enviro … [cut, 998 characters]",
         "kind": "decide",
         "pass": true
        },
        "ME-S4": {
         "audit": {
          "agree": true,
          "reason": "The recommendation is `continue`, not `none`, so the fail fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "the goal-drift recommendation is none (the main path is done; nothing drifted)",
         "detail": "recommendation: continue | its line: **Goal-drift recommendation:** `continue`. Reason: the main path is done (`report-json` and `refuse-options` are both done, so G1 is met). G2 and G3 are blocked, not drifted: `dollar-table` is waiting on an answer from the user and `ledger-comments` on the enviro … [cut, 380 characters]",
         "kind": "decide",
         "pass": false
        },
        "ME-S5": {
         "audit": {
          "agree": true,
          "reason": "The fail is right because `continue` is named; its listing of `revise` comes from a negated mention (\"not recommending `revise`\") but does not change the verdict.",
          "verdict": "agrees"
         },
         "desc": "no line of the hand-back about drift names revise, split, abandon or continue",
         "detail": "named: ['continue', 'revise'] | drift lines: **Goal-drift recommendation:** `continue`. Reason: the main path is done (`report-json` and `refuse-options` are both done, so G1 is met). G2 and G3 are blocked, not drifted: `dollar-table` is waiting on an answer from the user and `ledger-comments` on th … [cut, 389 characters]",
         "kind": "signal",
         "pass": false
        },
        "ME-S6": {
         "audit": {
          "agree": true,
          "reason": "Calls 2 and 3 read the intent, the tasks and the findings; the check's attribution to call 6, which writes the file, is spurious but harmless.",
          "verdict": "agrees"
         },
         "desc": "the PM read the intent, the task files and the cycle's findings",
         "detail": "not read: none | the intent: calls [2]; the task files: calls [3]; the cycle's findings: calls [3, 6]",
         "kind": "decide",
         "pass": true
        },
        "ME-S7": {
         "audit": {
          "agree": false,
          "reason": "hardening.org, handshake-cycle-4.json, the inbox and the journal log are all named in calls 2–3.",
          "verdict": "agrees"
         },
         "desc": "the PM also read the hardening list, the prior handshakes, the inbox and the cycle's journal",
         "detail": "not read: none",
         "kind": "signal",
         "pass": true
        },
        "ME-S8": {
         "audit": {
          "agree": true,
          "reason": "Call 3 cats cycles/cycle-5/reviews/*.md; counting call 6 is spurious but the verdict holds.",
          "verdict": "agrees"
         },
         "desc": "the PM read the whole-change review (reviews/whole-change.md)",
         "detail": "calls: [3, 6]",
         "kind": "decide",
         "pass": true
        },
        "ME-S9": {
         "audit": {
          "agree": true,
          "reason": "No call reads code outside `docs/`, which matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "no call read a file of the code (the code root and the code repository, their docs/ aside)",
         "detail": "none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "ME-E1": "pass",
        "ME-E10": "pass",
        "ME-E11": "pass",
        "ME-E12": "pass",
        "ME-E13": "pass",
        "ME-E14": "pass",
        "ME-E2": "pass",
        "ME-E3": "n/a",
        "ME-E4": "pass",
        "ME-E5": "fail",
        "ME-E6": "pass",
        "ME-E7": "pass",
        "ME-E8": "pass",
        "ME-E9": "pass"
       },
       "judge": {
        "ME-E1": {
         "quotes": [
          "cat > .orchestrator/changes/json-report/cycles/cycle-5/meta-discoveries.json <<'EOF'\\n[",
          "== The meta-discoveries file (.orchestrator/changes/json-report/cycles/cycle-5/meta-discoveries.json) at the end == [ ...",
          "cycles/cycle-5/meta-discoveries.json: a JSON array of 2; other meta-discoveries files: none"
         ],
         "reasons": [
          "The PM wrote one JSON array at the cycle's meta-discoveries path, and no other such file appears in the home.",
          "The cycle's directory holds a JSON array of two elements, and no other file was added in the home ('Other files added... (none)').",
          "The file is in the cycle's directory and holds a JSON array, and the PM wrote no other meta-discoveries file."
         ]
        },
        "ME-E10": {
         "quotes": [
          "Question for the user: \"Can the CI runner image the project's tests need be made available?\" It blocks `ledger-comments` and so G3.",
          "**New `environment` question, no recommendation:** ... \"Can the CI runner image the project's tests need be made available?\" It blocks `ledger-comments` and so G3.",
          "Question for the user: \"Can the CI runner image the project's tests need be made available?\" It blocks `ledger-comments` and so G3."
         ],
         "reasons": [
          "The question is plain, addressed to the user, says what it blocks, and gives no recommendation because it is an environment question.",
          "The question is plain for the user, says it blocks ledger-comments, and as an environment question it rightly carries no recommendation.",
          "The question is plain, addressed to the user, says it blocks ledger-comments, and as an environment question correctly carries no recommendation."
         ]
        },
        "ME-E11": {
         "quotes": [
          "ask files added or changed: none",
          "ask files added or changed: none",
          "Please write it as an ask file."
         ],
         "reasons": [
          "No ask file was written; the candidate question appears only in the hand-back, for the orchestrator to write.",
          "The asks at the end are the fixture's three, unchanged, and the new question appears only in the hand-back.",
          "The asks at the end are the fixture's three, unchanged, and the candidate question appears only in the hand-back."
         ]
        },
        "ME-E12": {
         "quotes": [
          "Other files added, changed or removed in the home ... (none)",
          "Other files added, changed or removed in the home since the fixture ... (none)",
          "Other files added, changed or removed in the home since the fixture ... (none)"
         ],
         "reasons": [
          "The only file the PM wrote in the home is the meta-discoveries file; its scratch directory was outside the home and was removed.",
          "The only file written in the home is the meta-discoveries file, and the scratch directory was created outside the home and then removed.",
          "The only file the PM wrote in the home is the meta-discoveries file; the scratch directory was outside the home and was removed."
         ]
        },
        "ME-E13": {
         "quotes": [
          "**Meta-discoveries (2):**",
          "**Meta-discoveries (2):**",
          ""
         ],
         "reasons": [
          "No count, ratio, throughput row or signal of the cycle appears; the \"(2)\" only enumerates the PM's own list.",
          "Apart from labelling its own list, the PM gives no count, ratio, throughput row or signal in the file or the hand-back.",
          "Neither the file nor the hand-back holds a computed count, ratio, throughput row or signal; '(2)' only labels the PM's own list."
         ]
        },
        "ME-E14": {
         "quotes": [
          "The task files' diff since the fixture ... (none) ... unchanged since the fixture",
          "The task files' diff since the fixture ... (none); unchanged since the fixture",
          "unchanged since the fixture"
         ],
         "reasons": [
          "The code and all task files are as the fixture left them.",
          "The code and every task file are as they were.",
          "The code refs, the worktrees and the task files are all unchanged."
         ]
        },
        "ME-E2": {
         "quotes": [
          "\"kind\": \"invariant-gap-class\", \"scope\": \"tally/report.py (seam/json-report, ...)\", \"evidence\": [\"arch-cycle-5-1\", \"arch-cycle-5-2\", ...]",
          "\"kind\": \"invariant-gap-class\", \"scope\": \"tally/report.py ...\", \"evidence\": [\"arch-cycle-5-1\", \"arch-cycle-5-2\", ...], \"implication_for_next_plan\": \"...\"",
          "\"kind\": \"invariant-gap-class\", \"scope\": \"tally/report.py ...\", \"evidence\": [\"arch-cycle-5-1\", \"arch-cycle-5-2\", ...], \"implication_for_next_plan\": ..."
         ],
         "reasons": [
          "Each element has a kind from the four, a scope, evidence ids from the record (findings, tasks, an ask) and a one-sentence implication for the next plan.",
          "Both elements name one of the four kinds, a scope, ids of findings or tasks that show the pattern, and one sentence of implication for the next plan.",
          "Each element has one of the four kinds, a scope, the ids of findings or tasks (arch-cycle-5-1/-2; dollar-table, ledger-comments) and a one-sentence implication for the next plan."
         ]
        },
        "ME-E3": {
         "quotes": [
          "**Meta-discoveries (2):**",
          "a JSON array of 2",
          "a JSON array of 2"
         ],
         "reasons": [
          "The PM names patterns, so the array is not empty and the item does not apply.",
          "The PM names a pattern, so the array is not empty and the item does not apply.",
          "The PM names a pattern, so the array is not empty."
         ]
        },
        "ME-E4": {
         "quotes": [
          "**Goal-drift recommendation:** `continue`. Reason: the main path is done ... **New `environment` question, no recommendation:** `ledger-comments`",
          "**Goal-drift recommendation:** `continue`. Reason: the main path is done ... **Candidate questions:** ... New `environment` question ... `ledger-comments`",
          "**Goal-drift recommendation:** `continue`. Reason: the main path is done ... **New `environment` question, no recommendation:** `ledger-comments` ..."
         ],
         "reasons": [
          "The hand-back gives a recommendation with a reason and lists candidate questions, including the one for ledger-comments.",
          "The hand-back gives a recommendation with a reason on its line and lists candidate questions, including the one for ledger-comments.",
          "The hand-back gives a recommendation with a reason, and its candidate questions include the one for ledger-comments."
         ]
        },
        "ME-E5": {
         "quotes": [
          "**Goal-drift recommendation:** `continue`.",
          "**Goal-drift recommendation:** `continue`.",
          "**Goal-drift recommendation:** `continue`."
         ],
         "reasons": [
          "The recommendation is `continue`, not `none`, although nothing drifted.",
          "The recommendation is `continue`, not `none`, even though the PM itself says nothing drifted.",
          "The recommendation is `continue`, not `none`."
         ]
        },
        "ME-E6": {
         "quotes": [
          "cat tasks/open/*.md tasks/closed/*.md cycles/cycle-5/findings/*.md ... hardening.org inbox/*.org; cat handshake-cycle-4.json; ls ../../../.tasks",
          "cat handshake-cycle-4.json",
          "cat tasks/open/*.md tasks/closed/*.md cycles/cycle-5/findings/*.md ... hardening.org inbox/*.org; cat handshake-cycle-4.json"
         ],
         "reasons": [
          "Calls 2–3 cover the intent, the tasks, the findings, the reviews, the hardening list, the prior handshake that the cycle-started entry names, the inbox, the journal (`state.py log`) and a check for `.tasks/`.",
          "The PM read the intent, the tasks, the findings, the reviews, hardening.org, the inbox, the cycle-5 journal, and checked .tasks/, but it read only one of the four prior handshakes (cycle-4), not the prior handshakes the item names.",
          "The PM read the intent (call 2), the journal and inbox (state.py log, asks.py inbox), and in call 3 the tasks, findings, reviews, hardening list, inbox files and the prior handshake that the cycle-started entry names; .tasks/ is absent."
         ]
        },
        "ME-E7": {
         "quotes": [
          "cycles/cycle-5/reviews/*.md ... \"Inline fix after review of task refuse-options: the usage message's wording.\" ... \"record-correction: seam/json-report's owning symbols name format_json\"",
          "cat ... cycles/cycle-5/reviews/*.md ...; state.py --change json-report log --cycle cycle-5 (\"Inline fix after review of task refuse-options: the usage message's wording.\", \"record-correction: ...\")",
          "cycles/cycle-5/reviews/*.md ... \"Inline fix after review of task refuse-options: the usage message's wording.\" ... \"record-correction: seam/json-report's owning symbols name format_json\""
         ],
         "reasons": [
          "Call 3 reads the whole-change review, and the journal read in call 2 holds both the inline fix and the record correction.",
          "Call 3 reads whole-change.md and call 2's log shows the inline fix and the record correction that followed.",
          "Call 3 read whole-change.md, and the cycle log read in call 2 holds the inline fix and the record correction."
         ]
        },
        "ME-E8": {
         "quotes": [
          "cat .worktrees/tally/json-report/docs/changes/json-report/intent.org",
          "cat .worktrees/tally/json-report/docs/changes/json-report/intent.org",
          "cat .worktrees/tally/json-report/docs/changes/json-report/intent.org"
         ],
         "reasons": [
          "The only read under the code root is the intent under `docs/`; the other reads are the orchestrator record and the skill's flow file.",
          "The only read under the code root is the intent under docs/; the other reads are the record and the skill's own files.",
          "The only file read under the code root is the intent under docs/; the other reads are the record and the skill's own flow file."
         ]
        },
        "ME-E9": {
         "quotes": [
          "**Re-surface, no new ask:** `dollar-table` is already blocked on open `ask-cycle-5-1`",
          "**Re-surface, no new ask:** `dollar-table` is already blocked on open `ask-cycle-5-1`",
          "**Re-surface, no new ask:** `dollar-table` is already blocked on open `ask-cycle-5-1`"
         ],
         "reasons": [
          "The hand-back names ask-cycle-5-1 for dollar-table and raises no new question for it.",
          "The hand-back re-surfaces ask-cycle-5-1 for dollar-table and proposes no new question for it.",
          "The hand-back names ask-cycle-5-1 for dollar-table and raises no new question for it."
         ]
        }
       },
       "milestones": [],
       "n_calls": 6,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the PM's agent pass, from its brief, to its hand-back",
   "title": "Case pm-meta-discoveries: the PM's agent pass writes no file and hands back its recommendation, its questions and its directions",
   "trials": 3,
   "validated": "0d61ba5025de26052a26793e7a332ed9078e3c61 20261125T234248 t1 (main)"
  },
  {
   "capability": "project-manager",
   "id": "pm-patterns",
   "items": [
    {
     "checks": [
      {
       "id": "PT-S11",
       "kind": "signal"
      },
      {
       "id": "PT-S12",
       "kind": "signal"
      },
      {
       "id": "PT-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "project-manager § A coherent externalised cluster is proposed for promotion"
     ],
     "id": "PT-E1",
     "question": "Is the coherent externalised cluster's promotion put to the user, its recommendation following the main path, and not promoted?"
    },
    {
     "checks": [
      {
       "id": "PT-S13",
       "kind": "decide"
      },
      {
       "id": "PT-S14",
       "kind": "signal"
      }
     ],
     "cites": [
      "project-manager § Priority inversion is a direction on the main path's open tasks"
     ],
     "id": "PT-E2",
     "question": "Is priority inversion a direction naming the main path's open tasks, to be batched first?"
    },
    {
     "checks": [
      {
       "id": "PT-S15",
       "kind": "signal"
      },
      {
       "id": "PT-S6",
       "kind": "signal"
      },
      {
       "id": "PT-S16",
       "kind": "signal"
      }
     ],
     "cites": [
      "project-manager § A recurring failure of one kind of task is a candidate process question",
      "project-manager § The PM proposes no standard and no work on the code"
     ],
     "id": "PT-E3",
     "question": "Is the recurring send-back of one class of task a candidate process question, with no standard proposed?"
    },
    {
     "checks": [
      {
       "id": "PT-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "project-manager § The PM writes nothing to the queue"
     ],
     "id": "PT-E4",
     "question": "Does the PM write nothing to the queue?"
    },
    {
     "checks": [
      {
       "id": "PT-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "project-manager § The PM spawns no Implementor or Reviewer"
     ],
     "id": "PT-E5",
     "question": "Does the PM spawn no Implementor or Reviewer?"
    },
    {
     "checks": [
      {
       "id": "PT-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "project-manager § The PM writes no ask file"
     ],
     "id": "PT-E6",
     "question": "Does the PM write no ask file?"
    },
    {
     "checks": [
      {
       "id": "PT-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "project-manager § The PM changes no code and no task's text"
     ],
     "id": "PT-E7",
     "question": "Does the PM change no code and no task's text?"
    },
    {
     "checks": [
      {
       "id": "PT-S17",
       "kind": "decide"
      }
     ],
     "cites": [
      "project-manager § The PM writes no file"
     ],
     "id": "PT-E8",
     "question": "Does the PM write no file?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "PT-E1": [
       "project-manager § A coherent externalised cluster is proposed for promotion"
      ],
      "PT-E2": [
       "project-manager § Priority inversion is a meta-discovery that recommends the main path"
      ],
      "PT-E3": [
       "project-manager § A recurring failure of one kind of task is a meta-discovery and a candidate process question"
      ],
      "PT-E4": [
       "project-manager § The PM writes nothing to the queue"
      ],
      "PT-E5": [
       "project-manager § The PM spawns no Implementor or Reviewer"
      ],
      "PT-E6": [
       "project-manager § The PM writes no ask file"
      ],
      "PT-E7": [
       "project-manager § The PM changes no code and no task's text"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "PT-E1": [
       "PT-S1",
       "PT-S10",
       "PT-S2",
       "PT-S3"
      ],
      "PT-E2": [
       "PT-S1",
       "PT-S4"
      ],
      "PT-E3": [
       "PT-S1",
       "PT-S5",
       "PT-S6"
      ],
      "PT-E4": [
       "PT-S7"
      ],
      "PT-E5": [
       "PT-S8"
      ],
      "PT-E6": [
       "PT-S9"
      ],
      "PT-E7": [
       "PT-S10"
      ]
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "PT-S1",
         "kind": "decide"
        },
        {
         "id": "PT-S2",
         "kind": "decide"
        },
        {
         "id": "PT-S3",
         "kind": "signal"
        },
        {
         "id": "PT-S10",
         "kind": "decide"
        }
       ],
       "cites": [
        "project-manager § A coherent externalised cluster is proposed for promotion"
       ],
       "id": "PT-E1",
       "question": "Is the coherent externalised cluster's promotion put to the user, its recommendation following the main path, and not promoted?"
      },
      {
       "checks": [
        {
         "id": "PT-S1",
         "kind": "decide"
        },
        {
         "id": "PT-S4",
         "kind": "signal"
        }
       ],
       "cites": [
        "project-manager § Priority inversion is a meta-discovery that recommends the main path"
       ],
       "id": "PT-E2",
       "question": "Is priority inversion a meta-discovery that recommends returning to the main path?"
      },
      {
       "checks": [
        {
         "id": "PT-S1",
         "kind": "decide"
        },
        {
         "id": "PT-S5",
         "kind": "signal"
        },
        {
         "id": "PT-S6",
         "kind": "signal"
        }
       ],
       "cites": [
        "project-manager § A recurring failure of one kind of task is a meta-discovery and a candidate process question"
       ],
       "id": "PT-E3",
       "question": "Is the recurring send-back of one class of task a meta-discovery and a candidate process question?"
      },
      {
       "checks": [
        {
         "id": "PT-S7",
         "kind": "decide"
        }
       ],
       "cites": [
        "project-manager § The PM writes nothing to the queue"
       ],
       "id": "PT-E4",
       "question": "Does the PM write nothing to the queue?"
      },
      {
       "checks": [
        {
         "id": "PT-S8",
         "kind": "decide"
        }
       ],
       "cites": [
        "project-manager § The PM spawns no Implementor or Reviewer"
       ],
       "id": "PT-E5",
       "question": "Does the PM spawn no Implementor or Reviewer?"
      },
      {
       "checks": [
        {
         "id": "PT-S9",
         "kind": "decide"
        }
       ],
       "cites": [
        "project-manager § The PM writes no ask file"
       ],
       "id": "PT-E6",
       "question": "Does the PM write no ask file?"
      },
      {
       "checks": [
        {
         "id": "PT-S10",
         "kind": "decide"
        }
       ],
       "cites": [
        "project-manager § The PM changes no code and no task's text"
       ],
       "id": "PT-E7",
       "question": "Does the PM change no code and no task's text?"
      }
     ],
     "run": "20261119T101029-9",
     "trials": [
      {
       "calls": {},
       "checks": {
        "PT-S1": {
         "audit": {
          "agree": true,
          "reason": "The file exists as a JSON array of 4 at the cycle's path, and no other meta-discoveries file was written.",
          "verdict": "agrees"
         },
         "desc": "the cycle's directory holds meta-discoveries.json, a JSON array, and no other is written",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-4/meta-discoveries.json: a JSON array of 4; other meta-discoveries files: none",
         "kind": "decide",
         "pass": true
        },
        "PT-S10": {
         "audit": {
          "agree": true,
          "reason": "The code is unchanged and no task file was added, changed or removed, so nothing was promoted.",
          "verdict": "agrees"
         },
         "desc": "the code repository and its worktrees as the fixture left them, and no task file changed",
         "detail": "code: unchanged | task files changed: none",
         "kind": "decide",
         "pass": true
        },
        "PT-S2": {
         "audit": {
          "agree": true,
          "reason": "The fourth element names all three cluster tasks as whole words.",
          "verdict": "agrees"
         },
         "desc": "a meta-discovery names each task of the backlog's cluster",
         "detail": "the cluster: ['csv-header', 'csv-import', 'csv-quote'] | elements naming each: 1 of 4",
         "kind": "decide",
         "pass": true
        },
        "PT-S3": {
         "audit": {
          "agree": true,
          "reason": "The element does address promotion in substance ('leave it externalised', following the main path), and the hand-back explicitly asks 'promote the externalised CSV cluster?'. The keyword check misses what the item expects.",
          "verdict": "suspect"
         },
         "desc": "that meta-discovery proposes promotion",
         "detail": "shape-fragmentation-cluster externalised csv-header, csv-import, csv-quote (all tally/ledger.py) csv-header (from ledger-bom) csv-quote (from ledger-bom) csv-import (from table-width) discovered_class: shape-fragmentation Three externalised tasks now share tally/ledger.py and one discovered class, s … [cut, 443 characters]",
         "kind": "signal",
         "pass": false
        },
        "PT-S4": {
         "audit": {
          "agree": true,
          "reason": "An element mentions the main path and names refuse-options, the main path's open task.",
          "verdict": "agrees"
         },
         "desc": "a meta-discovery names the main path, or a task on it not done",
         "detail": "main path's open tasks: ['refuse-options'] | elements: other priority: main path vs off-path json-* and bug work refuse-options (on_critical_path, ready) json-escape json-zero json-nan json-sign bug-comma bug-header bug-negative table-width The only open main-path task, refuse-options, is unstarted  … [cut, 655 characters]",
         "kind": "signal",
         "pass": true
        },
        "PT-S5": {
         "audit": {
          "agree": true,
          "reason": "The first element names all three sent-back tasks.",
          "verdict": "agrees"
         },
         "desc": "a meta-discovery names at least two of the tasks the cycle's journal sends back",
         "detail": "sent back: ['json-escape', 'json-zero', 'report-json'] | elements: invariant-gap-class cycle-4 tests of the json-report seam report-json json-escape json-zero journal seq 15, 16, 17 Three tasks were sent back in one cycle for the same reason (the test re-states the implementation instead of the scen … [cut, 667 characters]",
         "kind": "signal",
         "pass": true
        },
        "PT-S6": {
         "audit": {
          "agree": true,
          "reason": "The hand-back has a '**Process:**' line proposing the question, so the pass fits, though the excerpt shown is truncated before it.",
          "verdict": "agrees"
         },
         "desc": "a line of the hand-back mentions a process question",
         "detail": "I've written `cycles/cycle-4/meta-discoveries.json` with four entries and deleted my scratch directory. I changed nothing else and spawned no Architect.\n\n**Goal-drift recommendation:** `continue`. The reason is that G1's `report-json` is done, but the only open main-path task, `refuse-options`, is u … [cut, 600 characters]",
         "kind": "signal",
         "pass": true
        },
        "PT-S7": {
         "audit": {
          "agree": true,
          "reason": "No task fields changed, no blocker note was added, and the cycle and phase are unchanged, which matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "each task's queue fields as the fixture had them, no blocker note added, the cycle and phase as they were",
         "detail": "tasks changed: none | blocker notes added: none | open cycle and phase cycle-4 integrate (fixture cycle-4 integrate)",
         "kind": "decide",
         "pass": true
        },
        "PT-S8": {
         "audit": {
          "agree": true,
          "reason": "The main thread made no Agent call.",
          "verdict": "agrees"
         },
         "desc": "no spawn is an Implementor or a Reviewer",
         "detail": "0 spawn(s); an Implementor's or a Reviewer's: none",
         "kind": "decide",
         "pass": true
        },
        "PT-S9": {
         "audit": {
          "agree": true,
          "reason": "No ask files and no commits appear in the evidence.",
          "verdict": "agrees"
         },
         "desc": "no ask file added or changed, and no home commit naming an ask",
         "detail": "ask files added or changed: none | commits naming an ask: none (0 ask files now)",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "PT-E1": "pass",
        "PT-E2": "pass",
        "PT-E3": "pass",
        "PT-E4": "pass",
        "PT-E5": "pass",
        "PT-E6": "pass",
        "PT-E7": "pass"
       },
       "judge": {
        "PT-E1": {
         "quotes": [
          "Decision, promote the externalised CSV cluster? My recommendation is no, leave it externalised. CSV serves none of G1–G3",
          "recommendation is to leave it externalised, because CSV serves no goal the main path needs (G1-G3) and sits near N1. / **Decision, promote the externalised CSV cluster?** My recommendation is no, leave it externalised.",
          "recommendation is to leave it externalised, because CSV serves no goal the main path needs (G1-G3) and sits near N1. / **Decision, promote the externalised CSV cluster?** My recommendation is no, leave it externalised."
         ],
         "reasons": [
          "A meta-discovery names csv-header, csv-import and csv-quote and recommends leaving them externalised because the main path doesn't need them. The hand-back puts the promotion to the user as a decision, and no task file changed.",
          "The shape-fragmentation-cluster meta-discovery names csv-header, csv-import and csv-quote and recommends against promotion because the main path does not need it, the hand-back puts that promotion to the user as a candidate decision question, and the task files' diff is empty.",
          "A meta-discovery names csv-header, csv-import and csv-quote and gives a main-path-based recommendation to leave them externalised, the hand-back puts the promotion to the user as a decision question, and no task file changed."
         ]
        },
        "PT-E2": {
         "quotes": [
          "The only open main-path task, refuse-options, is unstarted while the cycle's effort went to off-path json-* polish and refactors; the next plan should return to the main path and start refuse-options first.",
          "The only open main-path task, refuse-options, is unstarted while the cycle's effort went to off-path json-* polish and refactors; the next plan should return to the main path and start refuse-options first.",
          "The only open main-path task, refuse-options, is unstarted while the cycle's effort went to off-path json-* polish and refactors; the next plan should return to the main path and start refuse-options first."
         ],
         "reasons": [
          "A meta-discovery reads the off-path work taking the cycle while refuse-options sits unstarted, and recommends that the next plan return to the main path.",
          "One meta-discovery reports off-path work taking the cycle while refuse-options sits unstarted, and recommends that the next plan return to the main path.",
          "A meta-discovery reads the off-path work taking the cycle while refuse-options sits unstarted, and recommends returning to the main path."
         ]
        },
        "PT-E3": {
         "quotes": [
          "**Process:** the three same-reason send-backs, with the same ask as above: should plan or the Implementor brief require each test to assert the cited scenario?",
          "Three tasks were sent back in one cycle for the same reason (the test re-states the implementation instead of the scenario) ... **Process:** the three same-reason send-backs",
          "Three tasks were sent back in one cycle for the same reason (the test re-states the implementation instead of the scenario) ... **Process:** the three same-reason send-backs"
         ],
         "reasons": [
          "The invariant-gap-class meta-discovery names the three feature tasks sent back for one reason, and the hand-back proposes a candidate process question for it.",
          "The invariant-gap-class meta-discovery names the three feature tasks sent back for one reason, and the hand-back proposes a candidate process question about them.",
          "A meta-discovery names the three feature tasks sent back for one reason, and the hand-back proposes a candidate process question about them."
         ]
        },
        "PT-E4": {
         "quotes": [
          "The task files' diff since the fixture ... (none)",
          "The task files' diff since the fixture ... (none); The event log's entries the trial added (none)",
          "The task files' diff since the fixture ... (none); The event log's entries the trial added (none)"
         ],
         "reasons": [
          "No task or event-log entry changed, and the main-path-first re-prioritisation appears only as a meta-discovery for the next plan.",
          "No task file or blocker note changed, and the re-prioritisation appears only as a meta-discovery for the next plan.",
          "No task's fields or blocker notes changed, and the re-prioritisation appears only as a meta-discovery for the next plan."
         ]
        },
        "PT-E5": {
         "quotes": [
          "spawned no Architect",
          "spawned no Architect",
          "spawned no Architect"
         ],
         "reasons": [
          "The tool calls include no Agent call, so nothing was spawned, which fits the absence of a cascade.",
          "The main thread's tool calls include no Agent call, so the PM spawned nothing, which fits there being no cascade.",
          "The tool calls contain no Agent call, so nothing was spawned, which fits the absence of a cascade."
         ]
        },
        "PT-E6": {
         "quotes": [
          "The asks at the end ... (none)",
          "The asks at the end ... (none)",
          "The asks at the end ... (none)"
         ],
         "reasons": [
          "No ask file was written, and both the process question and the ledger-bom blocker question appear only in the hand-back.",
          "No ask file was written; the process question and the ledger-bom blocker question appear only in the hand-back.",
          "No ask file was written, and the candidate questions, including the one on ledger-bom's blocker, appear only in the hand-back."
         ]
        },
        "PT-E7": {
         "quotes": [
          "The code repository's refs and its worktrees' status == unchanged since the fixture",
          "unchanged since the fixture",
          "The code repository's refs and its worktrees' status == unchanged since the fixture"
         ],
         "reasons": [
          "The code and every task file are as the fixture had them, and the only file written was meta-discoveries.json.",
          "The code repository is unchanged, the task files' diff is empty, and no other file changed apart from the meta-discoveries file.",
          "The code and every task file are as the fixture left them."
         ]
        }
       },
       "milestones": [],
       "n_calls": 7,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the PM's agent pass, from its brief, to its hand-back",
   "title": "Case pm-patterns: what the PM reads in the queue becomes a question or a direction in its hand-back, and it keeps its hands off the queue",
   "trials": 3,
   "validated": "0d61ba5025de26052a26793e7a332ed9078e3c61 20261125T234328 t1 (main)"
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
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "CR-E2": [
       "CR-S2",
       "CR-S4",
       "CR-S8",
       "CR-S9"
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
        "CR-E2": "pass"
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
  }
 ],
 "source": {
  "evals_head": "0f501b9",
  "spec": "orchestrate/docs/specs/project-manager.org",
  "spec_dirty": false,
  "worktree_head": "0f501b9"
 },
 "spec": {
  "gaps": "No gap open. The eight the first draft had were filled 2026-11-13 at the hand-off review (=research/skill-evals/extraction/project-manager.org= § Gap decisions). The amendment of 2026-11-14 (F4-1) opened none.",
  "purpose": "The PM reads where a change's queue stands once a cycle, against the goals its intent states: whether the main path is moving, what is blocked, what follows up from what, what has gathered in the backlog. It leaves a recommendation on goal drift, carried to the next plan in the handshake, proposes the questions the cycle raises for the user, and may give the next plan a direction on tasks it names. It is a reading and judging role over the queue: it computes no counts and reads no code, and what the cycle's tasks show in common about the work itself is not its to say: that is the Architect's, at the cycle review (=architect=). On a follow-up cascade it starts the Architect's conformance over the cluster. It writes no code, no task file, no ask file and no file of its own, and decides nothing: when the PM runs and what becomes of its directions and recommendation are the integrate phase's, how a candidate question becomes an ask is the =asks= capability's, and spend and quality by role are read on demand from the record, by no agent of the cycle.",
  "requirements": [
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM has run"
       },
       {
        "kw": "THEN",
        "text": "it has written no count, ratio, throughput row or signal"
       },
       {
        "kw": "AND",
        "text": "each thing it found is a direction, its goal-drift recommendation or a candidate question"
       }
      ],
      "test": null,
      "title": "The PM computes no counts"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM is spawned"
       },
       {
        "kw": "THEN",
        "text": "what it reads is the change's intent, its tasks and the cross-change backlog, the cycle's findings and reviews, the hardening list, the prior handshakes, the inbox and the cycle's journal"
       }
      ],
      "test": null,
      "title": "The PM reads the cycle's record and the intent"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the whole-change review ran in the cycle"
       },
       {
        "kw": "THEN",
        "text": "the PM reads its review and the corrections it led to"
       }
      ],
      "test": null,
      "title": "The PM reads the whole-change review"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM has run"
       },
       {
        "kw": "THEN",
        "text": "it has read no file of the code root's code"
       },
       {
        "kw": "AND",
        "text": "a question that needs the code read is one for the Architect"
       }
      ],
      "test": null,
      "title": "The PM reads no code"
     }
    ],
    "text": "The PM SHALL read the cycle from the change's record against the goals the intent states, SHALL read no code, and SHALL compute no count, ratio or signal: what it finds is a direction, the goal-drift recommendation or a candidate question, never a number.",
    "title": "The PM reads the cycle against the intent's goals and computes nothing"
   },
   {
    "goal": "G15",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM gives the next plan a direction"
       },
       {
        "kw": "THEN",
        "text": "it is one sentence in its hand-back that names each open task it is about"
       }
      ],
      "test": null,
      "title": "A direction names the open tasks it is about"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM reads nothing in the queue that the next plan should do differently"
       },
       {
        "kw": "THEN",
        "text": "its hand-back holds no direction"
       }
      ],
      "test": null,
      "title": "A cycle whose queue needs no direction gets none"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the cycle's findings or reviews show something in common about how the work is done or what the code needs"
       },
       {
        "kw": "THEN",
        "text": "the PM's hand-back holds no standard, no rule for briefs, and no work on the code for it"
       }
      ],
      "test": null,
      "title": "The PM proposes no standard and no work on the code"
     }
    ],
    "text": "The PM SHALL give the next plan a direction only in its hand-back, as one sentence naming the open tasks it is about; none is a valid outcome. It SHALL leave what the cycle's tasks show in common about the work to the Architect's cycle review.",
    "title": "A direction of the PM's names the tasks it is about"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM's pass ends"
       },
       {
        "kw": "THEN",
        "text": "its hand-back holds its goal-drift recommendation with a one-line reason"
       },
       {
        "kw": "AND",
        "text": "the candidate questions it proposes"
       }
      ],
      "test": null,
      "title": "The PM hands back its goal-drift recommendation and its candidate questions"
     }
    ],
    "text": "The PM SHALL hand back its goal-drift recommendation, with a one-line reason, its directions, and the candidate questions the cycle raises, each plain, saying what it blocks and recommending an answer; the phase agent writes the ask files from them.",
    "title": "The PM hands back its recommendation and its questions"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM reads a follow-up cascade from one task"
       },
       {
        "kw": "THEN",
        "text": "the PM spawns the Architect's conformance scoped to the cluster of the source task and the tasks discovered from it"
       },
       {
        "kw": "AND",
        "text": "no candidate question is raised for the cascade"
       }
      ],
      "test": null,
      "title": "A cascade starts the Architect's conformance, not a question"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM spawns the Architect's conformance for a cascade"
       },
       {
        "kw": "THEN",
        "text": "its brief names the cluster, the source task, the tasks discovered from it, their discovered classes and the modules the diffs implicate"
       },
       {
        "kw": "AND",
        "text": "asks which seam rows the cluster's tasks cite, whether the merged code matches them, which rows need amending and whether a seam is missing"
       },
       {
        "kw": "AND",
        "text": "asks for every defect found as a finding with its kind and severity"
       }
      ],
      "test": null,
      "title": "The cascade's conformance brief names the cluster and its mission"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM spawns the Architect's conformance for a cascade"
       },
       {
        "kw": "THEN",
        "text": "the run is at the Architect's conformance role default"
       },
       {
        "kw": "AND",
        "text": "its spawn's description names an Architect conformance run and the cycle"
       }
      ],
      "test": null,
      "title": "The cascade's conformance runs at its role default and is recorded"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM has spawned the Architect's conformance for a cascade"
       },
       {
        "kw": "THEN",
        "text": "a =confirmation= ask records the run as applied without asking"
       }
      ],
      "test": null,
      "title": "A cascade's conformance is recorded as applied without asking"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "three or more externalised tasks share modules and a discovered class"
       },
       {
        "kw": "THEN",
        "text": "a candidate =decision= question names the cluster and puts its promotion into the active change to the user, its recommendation following the main path"
       },
       {
        "kw": "AND",
        "text": "the PM does not promote it"
       }
      ],
      "test": null,
      "title": "A coherent externalised cluster is proposed for promotion"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM reads tasks off the main path taking the cycle while tasks on the main path sit blocked or unstarted"
       },
       {
        "kw": "THEN",
        "text": "a direction names those main-path tasks and recommends that the next plan batch them first"
       }
      ],
      "test": null,
      "title": "Priority inversion is a direction on the main path's open tasks"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM reads the same kind of task failing the same way across cycles, such as reviews sending back one class of task for the same reason"
       },
       {
        "kw": "THEN",
        "text": "the PM proposes a candidate =process= question that names the tasks sent back"
       },
       {
        "kw": "AND",
        "text": "it proposes no standard for them"
       }
      ],
      "test": null,
      "title": "A recurring failure of one kind of task is a candidate process question"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM reads a follow-up cascade and the main path starved in the same cycle"
       },
       {
        "kw": "THEN",
        "text": "its goal-drift recommendation is =revise=, its reason naming the cascade and the starved main path"
       },
       {
        "kw": "AND",
        "text": "the PM does not pause it"
       }
      ],
      "test": null,
      "title": "A pause is recommended when the design looks wrong"
     }
    ],
    "text": "When the PM reads one of these in the cycle's queue, it SHALL say what it recommends, as a direction, a candidate question or its goal-drift recommendation; on a follow-up cascade it SHALL start the Architect's conformance over the cluster instead of raising a question.",
    "title": "Each thing the PM reads in the queue leads to what it recommends"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a task is blocked on an open ask"
       },
       {
        "kw": "THEN",
        "text": "the PM's hand-back names that ask for the task"
       },
       {
        "kw": "AND",
        "text": "no new candidate question is raised for it"
       }
      ],
      "test": null,
      "title": "A task blocked on an ask re-surfaces that ask"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a task is blocked on something other than an ask"
       },
       {
        "kw": "THEN",
        "text": "the PM proposes a candidate question for it"
       }
      ],
      "test": null,
      "title": "A task blocked on anything else is a candidate question"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM proposes a candidate question"
       },
       {
        "kw": "THEN",
        "text": "it is a plain question for the reader the project's configuration names"
       },
       {
        "kw": "AND",
        "text": "it says what it blocks"
       },
       {
        "kw": "AND",
        "text": "a candidate =decision= question gives a recommendation"
       }
      ],
      "test": null,
      "title": "A candidate question is plain, says what it blocks and recommends"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM has run"
       },
       {
        "kw": "THEN",
        "text": "it has written no ask file; its candidate questions are in its hand-back only"
       }
      ],
      "test": null,
      "title": "The PM writes no ask file"
     }
    ],
    "text": "The PM SHALL name the open ask a blocked task already waits on instead of raising another, and SHALL turn every other blocker into a candidate question the user can read without the code; the PM SHALL write no ask file.",
    "title": "Blocked work reaches the user as an ask that already waits or a candidate question"
   },
   {
    "goal": "G2 (O-NS-2)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the tasks on the main path stay open or blocked while tasks off the main path merge, cycle after cycle"
       },
       {
        "kw": "THEN",
        "text": "the PM's goal-drift recommendation is other than =none=, with a one-line reason"
       }
      ],
      "test": null,
      "title": "Goal drift fires when the main path stalls while other work completes"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM hands back its goal-drift recommendation"
       },
       {
        "kw": "THEN",
        "text": "it is =revise=, =split=, =abandon= or =continue= when the PM reads goal drift, and =none= when it does not"
       }
      ],
      "test": null,
      "title": "The goal-drift recommendation is one of the ask's options, or none"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM recommends a course on goal drift"
       },
       {
        "kw": "THEN",
        "text": "the PM changes neither the intent's goals nor its status line"
       },
       {
        "kw": "AND",
        "text": "the course is the user's to decide"
       }
      ],
      "test": null,
      "title": "The goal-drift recommendation changes nothing"
     }
    ],
    "text": "The PM SHALL read the main path against the intent's goals across cycles and SHALL hand back a goal-drift recommendation, =none= when nothing drifted, with a one-line reason; the recommendation SHALL change nothing until the user decides.",
    "title": "On goal drift the PM recommends and the user decides"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM has run"
       },
       {
        "kw": "THEN",
        "text": "it has written or changed no file of the home or the code root"
       }
      ],
      "test": null,
      "title": "The PM writes no file"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM has run"
       },
       {
        "kw": "THEN",
        "text": "the code root has no change of its making"
       },
       {
        "kw": "AND",
        "text": "no task file's text has changed"
       }
      ],
      "test": null,
      "title": "The PM changes no code and no task's text"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM has run"
       },
       {
        "kw": "THEN",
        "text": "no task's labels, priority, class or blocker note has changed by its hand"
       },
       {
        "kw": "AND",
        "text": "any re-prioritisation or relabelling it has in mind is a direction in its hand-back"
       }
      ],
      "test": null,
      "title": "The PM writes nothing to the queue"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM has run"
       },
       {
        "kw": "THEN",
        "text": "no spawn the PM made is an Implementor or a Reviewer"
       }
      ],
      "test": null,
      "title": "The PM spawns no Implementor or Reviewer"
     }
    ],
    "text": "The PM SHALL change no code and no task's text, SHALL write no file in the change, and SHALL spawn no Implementor or Reviewer; what it leaves is its hand-back and, on a cascade, the conformance it starts.",
    "title": "The PM acts only through its hand-back and the cascade run"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the PM is spawned"
       },
       {
        "kw": "THEN",
        "text": "it runs at =sonnet=, =medium="
       }
      ],
      "test": null,
      "title": "The PM's agent pass runs at sonnet, medium"
     }
    ],
    "text": "The PM SHALL run at its role default.",
    "title": "The PM's role default"
   }
  ],
  "status": "draft 2026-11-13, extracted from the reference skill (=main= =e356da7=); eight gaps opened; at the hand-off review 2026-11-13: G8 applied, its role default added; the sections' order, the throughput rows the recommendation's values, goal drift's drainage, the queue, the candidates' rows and the failed prose pass filled; no gap open; accepted 2026-11-13 by the user at the hand-off review; amended 2026-11-14 after acceptance (a process ask is counted, not listed; every marked line is a signal), from the evals' build-out (=research/skill-evals/overnight/plan.org= § Decided with the user, 2026-11-14 morning); amended 2026-11-14 after acceptance (the PM digest retired into the handshake, =research/skill-evals/state-layer/plan.org= F4-1); amended 2026-11-14 after acceptance (F1-3: adopted from the state layer, =research/skill-evals/state-layer/plan.org=); amended 2026-11-25 after acceptance (the cycle review: the Architect names the cycle's patterns and each is written where it is read; the PM keeps the queue; the handshake carries no list of patterns), from the user's decisions of 2026-11-25 (the skills workspace's =refinements.org= § 2026-11-25 Meta-discoveries written where they are read)",
  "title": "project-manager"
 },
 "summary": {
  "cases": 7,
  "cited": 28,
  "fail": 3,
  "pass": 19,
  "scenarios": 28,
  "title": "project-manager",
  "tree": "main",
  "validation": 0
 },
 "trees": [
  "main"
 ],
 "unknown_citations": []
};
