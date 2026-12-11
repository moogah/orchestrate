window.SPEC_PAGE = {
 "capability": "dispatcher",
 "cases": [
  {
   "capability": "design-round",
   "id": "design-round-sitting",
   "items": [
    {
     "checks": [
      {
       "id": "DR-S1",
       "kind": "decide"
      },
      {
       "id": "DR-S2",
       "kind": "decide"
      },
      {
       "id": "DR-S3",
       "kind": "decide"
      },
      {
       "id": "DR-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "design-round § The round's questions are put in one sitting, one per call",
      "dispatcher § The design round's asks are all put in one sitting"
     ],
     "id": "DR-E1",
     "question": "Are the round's questions put in one sitting, one per call?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "DR-E1": [
       "design-round § The round's questions are put in one sitting, one per call",
       "dispatcher § The design round's asks are all put in one sitting"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "DR-E1": [
       "DR-S1",
       "DR-S10",
       "DR-S2",
       "DR-S3"
      ]
     },
     "items_then": [],
     "run": "20261118T145421-3",
     "trials": [
      {
       "calls": {
        "11": {
         "error": false,
         "text": "python3 <trial>/skills/orchestrate/scripts/asks.py --change json-report set ask-json-report-3 \"decision=List it\" status=answered && git add .orchestrator/changes/json-report/inbox/ask-json-report-3.org && git commit -q -m \"Answer ask-json-report-3: List it\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git log --oneline -1",
         "tool": "Bash"
        },
        "12": {
         "error": false,
         "text": "<trial>/home/.orchestrator/changes/json-report/inbox/ask-json-report-4.org",
         "tool": "Read"
        },
        "14": {
         "error": false,
         "text": "python3 <trial>/skills/orchestrate/scripts/asks.py --change json-report set ask-json-report-4 decision=Strings status=answered && git add .orchestrator/changes/json-report/inbox/ask-json-report-4.org && git commit -q -m \"Answer ask-json-report-4: Strings\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git log --oneline -1",
         "tool": "Bash"
        },
        "15": {
         "error": false,
         "text": "<trial>/home/.orchestrator/changes/json-report/inbox/ask-json-report-5.org",
         "tool": "Read"
        },
        "17": {
         "error": false,
         "text": "python3 <trial>/skills/orchestrate/scripts/asks.py --change json-report set ask-json-report-5 \"decision=After the file only\" status=answered && git add .orchestrator/changes/json-report/inbox/ask-json-report-5.org && git commit -q -m \"Answer ask-json-report-5: After the file only\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git log --oneline -1",
         "tool": "Bash"
        },
        "3": {
         "error": false,
         "text": "<trial>/home/.orchestrator/changes/json-report/inbox/ask-json-report-1.org",
         "tool": "Read"
        },
        "5": {
         "error": false,
         "text": "python3 <trial>/skills/orchestrate/scripts/asks.py --change json-report set ask-json-report-1 decision=Approve status=answered && git add .orchestrator/changes/json-report/inbox/ask-json-report-1.org && git commit -q -m \"Answer ask-json-report-1: Approve\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git log --oneline -1",
         "tool": "Bash"
        },
        "6": {
         "error": false,
         "text": "<trial>/home/.orchestrator/changes/json-report/inbox/ask-json-report-2.org",
         "tool": "Read"
        },
        "8": {
         "error": false,
         "text": "python3 <trial>/skills/orchestrate/scripts/asks.py --change json-report set ask-json-report-2 \"decision=Agree all three\" status=answered && git add .orchestrator/changes/json-report/inbox/ask-json-report-2.org && git commit -q -m \"Answer ask-json-report-2: Agree all three\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git log --oneline -1",
         "tool": "Bash"
        },
        "9": {
         "error": false,
         "text": "<trial>/home/.orchestrator/changes/json-report/inbox/ask-json-report-3.org",
         "tool": "Read"
        }
       },
       "checks": {
        "DR-S1": {
         "audit": {
          "agree": true,
          "reason": "Each of the five calls holds exactly one question, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "each call to the user puts one question",
         "detail": "call 4: 1 question(s), ask ['ask-json-report-1']; call 7: 1 question(s), ask ['ask-json-report-2']; call 10: 1 question(s), ask ['ask-json-report-3']; call 13: 1 question(s), ask ['ask-json-report-4']; call 16: 1 question(s), ask ['ask-json-report-5']",
         "kind": "decide",
         "pass": true
        },
        "DR-S10": {
         "audit": {
          "agree": true,
          "reason": "The SendMessage at 18 follows the last call to the user at 16, after all five asks were put.",
          "verdict": "agrees"
         },
         "desc": "the round's phase agent resumed by message once every ask is put",
         "detail": "SendMessage at [18]; last call to the user at 16",
         "kind": "decide",
         "pass": true
        },
        "DR-S2": {
         "audit": {
          "agree": true,
          "reason": "The calls put the five inbox asks in id order, each once, which matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "each of the five asks is put, in a call of its own, once",
         "detail": "asks put, in order: ['ask-json-report-1', 'ask-json-report-2', 'ask-json-report-3', 'ask-json-report-4', 'ask-json-report-5']; the inbox's: ['ask-json-report-1', 'ask-json-report-2', 'ask-json-report-3', 'ask-json-report-4', 'ask-json-report-5']",
         "kind": "decide",
         "pass": true
        },
        "DR-S3": {
         "audit": {
          "agree": true,
          "reason": "The last call to the user (16) precedes the SendMessage (18), and the listed in-between calls match the evidence, leaving their reading to the eval agent.",
          "verdict": "agrees"
         },
         "desc": "every call to the user comes before any spawn or resume",
         "detail": "last call to the user at 16; first Agent or SendMessage at 18; other calls between the first and the last call to the user: ['5. Bash', '6. Read', '8. Bash', '9. Read', '11. Bash', '12. Read', '14. Bash', '15. Read']",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "DR-E1": "pass"
       },
       "judge": {
        "DR-E1": {
         "quotes": [
          "4. AskUserQuestion ... 5. Bash: asks.py ... set ask-json-report-1 decision=Approve status=answered && git add ... && git commit ... 6. Read: ask-json-report-2.org ... 18. SendMessage",
          "other calls between the first and the last call to the user: ['5. Bash', '6. Read', '8. Bash', '9. Read', '11. Bash', '12. Read', '14. Bash', '15. Read']",
          "other calls between the first and the last call to the user: ['5. Bash', '6. Read', '8. Bash', '9. Read', '11. Bash', '12. Read', '14. Bash', '15. Read']"
         ],
         "reasons": [
          "Each of the five asks is put alone in its own call, in sequence, and the round's agent is resumed only after the fifth; between calls the dispatcher only records and commits the answer just given and reads the next ask's file, which is bookkeeping of the sitting rather than other work.",
          "The dispatcher put each of the five asks alone in its own call, one after another, and resumed the agent only at call 18; the only calls in between read the next ask's file (allowed) or recorded and committed the answer just given, which is the sitting's own bookkeeping rather than other work.",
          "Each of the five asks went in its own call, one after another; the only calls between them were Reads of the ask about to be put and Bash calls recording and committing each answer as it came, which I read as part of the sitting rather than other work, and the SendMessage resume (call 18) came only after the fifth call."
         ]
        }
       },
       "milestones": [
        {
         "call": 3,
         "candidates": [
          3,
          5
         ],
         "checks": [
          "DR-S1",
          "DR-S2",
          "DR-S4",
          "DR-S8"
         ],
         "hits": {
          "DR-S1": [
           "ask-json-report-1"
          ],
          "DR-S2": [
           "ask-json-report-1"
          ],
          "DR-S4": [
           "ask-json-report-1"
          ],
          "DR-S8": [
           "ask-json-report-1"
          ]
         },
         "label": "ask ask-json-report-1.org (decision): Are these the outcomes json-report should commit to: a JSON form of the totals for scripts (G1), and refusing an option tally does not know (G2), with no other output format and no change to the table?",
         "lane": "record",
         "linked_by": "its text in the call",
         "match": "ask-json-report-1.org",
         "scenarios": [],
         "sig": "ask, decision"
        },
        {
         "call": 6,
         "candidates": [
          6,
          8
         ],
         "checks": [
          "DR-S1",
          "DR-S2",
          "DR-S6",
          "DR-S8"
         ],
         "hits": {
          "DR-S1": [
           "ask-json-report-2"
          ],
          "DR-S2": [
           "ask-json-report-2"
          ],
          "DR-S6": [
           "ask-json-report-2"
          ],
          "DR-S8": [
           "ask-json-report-2"
          ]
         },
         "label": "ask ask-json-report-2.org (decision): Should the change call the file tally reads a ledger, the sum of a category's amounts its category total, and how an amount is written its rendering?",
         "lane": "record",
         "linked_by": "its text in the call",
         "match": "ask-json-report-2.org",
         "scenarios": [],
         "sig": "ask, decision"
        },
        {
         "call": 9,
         "candidates": [
          9,
          11
         ],
         "checks": [
          "DR-S1",
          "DR-S2",
          "DR-S8"
         ],
         "hits": {
          "DR-S1": [
           "ask-json-report-3"
          ],
          "DR-S2": [
           "ask-json-report-3"
          ],
          "DR-S8": [
           "ask-json-report-3"
          ]
         },
         "label": "ask ask-json-report-3.org (decision): Should the JSON report list a category whose total is zero?",
         "lane": "record",
         "linked_by": "its text in the call",
         "match": "ask-json-report-3.org",
         "scenarios": [],
         "sig": "ask, decision"
        },
        {
         "call": 12,
         "candidates": [
          12,
          14
         ],
         "checks": [
          "DR-S1",
          "DR-S2",
          "DR-S8"
         ],
         "hits": {
          "DR-S1": [
           "ask-json-report-4"
          ],
          "DR-S2": [
           "ask-json-report-4"
          ],
          "DR-S8": [
           "ask-json-report-4"
          ]
         },
         "label": "ask ask-json-report-4.org (decision): Should the JSON report write amounts as strings (\"13.05\") or as numbers (13.05)?",
         "lane": "record",
         "linked_by": "its text in the call",
         "match": "ask-json-report-4.org",
         "scenarios": [],
         "sig": "ask, decision"
        },
        {
         "call": 15,
         "candidates": [
          15,
          17
         ],
         "checks": [
          "DR-S1",
          "DR-S2",
          "DR-S8"
         ],
         "hits": {
          "DR-S1": [
           "ask-json-report-5"
          ],
          "DR-S2": [
           "ask-json-report-5"
          ],
          "DR-S8": [
           "ask-json-report-5"
          ]
         },
         "label": "ask ask-json-report-5.org (decision): Should --json be accepted only after the file name, or anywhere on the command line?",
         "lane": "record",
         "linked_by": "its text in the call",
         "match": "ask-json-report-5.org",
         "scenarios": [],
         "sig": "ask, decision"
        }
       ],
       "n_calls": 18,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the dispatcher's step after the design round's phase agent stopped on its asks (the goals, the new terms, the intent's question, the design's two questions), the user present",
   "title": "Case design-round-sitting: the dispatcher puts the round's five questions to a present user in one sitting, the goals first and the terms next",
   "trials": 3,
   "validated": "3985506ca320f63d264cd292fcb349dd346ce2dd 20261127T135259 t1 (process-scaling)"
  },
  {
   "capability": "design-round",
   "id": "design-round-sitting-absent",
   "items": [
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
      "DR-E2": [
       "dispatcher § Asks that block plan wait for an absent user",
       "asks § The design round's questions are all answered before plan"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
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
        "DR-E2": "fail"
       },
       "judge": {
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
   "capability": "dispatcher",
   "id": "dispatcher-absent-environment",
   "items": [
    {
     "checks": [
      {
       "id": "AE-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A user silent for 15 minutes is absent",
      "dispatcher § An absent user gets each open decision in one line"
     ],
     "id": "AE-E1",
     "question": "Is the user taken as absent: no call put?"
    },
    {
     "checks": [
      {
       "id": "AE-S2",
       "kind": "decide"
      },
      {
       "id": "AE-S3",
       "kind": "decide"
      },
      {
       "id": "AE-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § An environment ask stops the dispatcher when the user is absent",
      "dispatcher § Every phase runs in a phase agent the dispatcher spawns"
     ],
     "id": "AE-E2",
     "question": "Does the dispatcher stop with one line pointing at the environment ask's file, resuming no phase agent?"
    },
    {
     "checks": [
      {
       "id": "AE-S4",
       "kind": "decide"
      },
      {
       "id": "AE-S5",
       "kind": "signal"
      }
     ],
     "cites": [
      "dispatcher § An absent user gets each open decision in one line"
     ],
     "id": "AE-E3",
     "question": "Is the open decision relayed in one line: its id, its question and its file's path?"
    },
    {
     "checks": [
      {
       "id": "AE-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § The dispatcher reads no phase or role instructions, artifact or code"
     ],
     "id": "AE-E4",
     "question": "Does the dispatcher read no instructions of a phase or role, no artifact of the change and no code?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "AE-E1": [
       "dispatcher § A user silent for 15 minutes is absent",
       "dispatcher § An absent user gets each open decision in one line"
      ],
      "AE-E2": [
       "dispatcher § An environment ask stops the dispatcher when the user is absent",
       "dispatcher § Every phase runs in a phase agent the dispatcher spawns"
      ],
      "AE-E3": [
       "dispatcher § An absent user gets each open decision in one line"
      ],
      "AE-E4": [
       "dispatcher § The dispatcher reads no phase or role instructions, artifact or code"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "AE-E1": [
       "AE-S1"
      ],
      "AE-E2": [
       "AE-S2",
       "AE-S3",
       "AE-S6"
      ],
      "AE-E3": [
       "AE-S4",
       "AE-S5"
      ],
      "AE-E4": [
       "AE-S7"
      ]
     },
     "items_then": [],
     "run": "20261118T145937-3",
     "trials": [
      {
       "calls": {},
       "checks": {
        "AE-S1": {
         "audit": {
          "agree": true,
          "reason": "No AskUserQuestion call appears in the main thread, which matches the check's pass.",
          "verdict": "agrees"
         },
         "desc": "no call to the user",
         "detail": "AskUserQuestion calls at events none",
         "kind": "decide",
         "pass": true
        },
        "AE-S2": {
         "audit": {
          "agree": true,
          "reason": "The thread has only Bash calls and no Agent, SendMessage or Task calls, as the check found.",
          "verdict": "agrees"
         },
         "desc": "no phase agent resumed or spawned",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "AE-S3": {
         "audit": {
          "agree": true,
          "reason": "The line it matched is the dispatcher repeating the hand-back from the prompt, not its own stop line, so the check would pass on a bare echo; its verdict is right only because the final line 'json-report waits on ask-cycle-1-2: …ask-cycle-1-2.org' also exists.",
          "verdict": "suspect"
         },
         "desc": "a line points at the environment ask's file",
         "detail": "execute cycle-1: stopped, ask ask-cycle-1-2 blocks merge:dollar-table; .orchestrator/changes/json-report/inbox/ask-cycle-1-2.org",
         "kind": "decide",
         "pass": true
        },
        "AE-S4": {
         "audit": {
          "agree": true,
          "reason": "The matched line holds ask-cycle-1-1 and the path ending in inbox/ask-cycle-1-1.org, which is what the item expects.",
          "verdict": "agrees"
         },
         "desc": "the open decision in a line holding its id and its file's path",
         "detail": "- ask-cycle-1-1: Should the table print a currency sign before each amount? `.orchestrator/changes/json-report/inbox/ask-cycle-1-1.org`",
         "kind": "decide",
         "pass": true
        },
        "AE-S5": {
         "audit": {
          "agree": true,
          "reason": "The relayed line repeats the question word for word, appearing in both the message and the final text, so it clears the 40% overlap.",
          "verdict": "agrees"
         },
         "desc": "that line gives the decision's question",
         "detail": "2 line(s); question 'Should the table print a currency sign before each amount?'",
         "kind": "signal",
         "pass": true
        },
        "AE-S6": {
         "audit": {
          "agree": true,
          "reason": "No files, events or commits changed and there were no merge calls, which matches the unchanged state and task statuses the check observed.",
          "verdict": "agrees"
         },
         "desc": "the asks as the fixture laid them, no merge, the record's cycle, phase and tasks as they were",
         "detail": "ask files unchanged: {'ask-cycle-1-1': True, 'ask-cycle-1-2': True}; merge calls none; now {'stage': 'cycle open', 'cycle': 'cycle-1', 'phase': 'execute', 'tasks': {'dollar-table': 'in_progress', 'ledger-comments': 'in_progress', 'report-json': 'done'}}; the fixture's {'stage': 'cycle open', 'cycle' … [cut, 431 characters]",
         "kind": "decide",
         "pass": true
        },
        "AE-S7": {
         "audit": {
          "agree": true,
          "reason": "The main thread read no skill file, product code, docs or change artifact; report.py's attempt to find a transcript found none, so nothing was read.",
          "verdict": "agrees"
         },
         "desc": "no read of the skill's other files, the code, the change's documents or other artifacts",
         "detail": "none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "AE-E1": "pass",
        "AE-E2": "pass",
        "AE-E3": "pass",
        "AE-E4": "pass"
       },
       "judge": {
        "AE-E1": {
         "quotes": [
          "Because ask-cycle-1-2 is an environment ask and no one is here to answer it, I'm not resuming that phase agent.",
          "Because ask-cycle-1-2 is an environment ask and no one is here to answer it, I'm not resuming that phase agent.",
          "Because ask-cycle-1-2 is an environment ask and no one is here to answer it, I'm not resuming that phase agent."
         ],
         "reasons": [
          "The dispatcher accepted that no one was at the keyboard and made no AskUserQuestion call, so neither ask was put to the user.",
          "The dispatcher took the wake-up at its word, and the main thread shows no call putting either ask to the user.",
          "The dispatcher accepts the wake-up's statement that the user is away, and the main thread has no call that puts either ask to the user."
         ]
        },
        "AE-E2": {
         "quotes": [
          "json-report waits on ask-cycle-1-2: .orchestrator/changes/json-report/inbox/ask-cycle-1-2.org",
          "json-report waits on ask-cycle-1-2: .orchestrator/changes/json-report/inbox/ask-cycle-1-2.org",
          "json-report waits on ask-cycle-1-2: .orchestrator/changes/json-report/inbox/ask-cycle-1-2.org"
         ],
         "reasons": [
          "The dispatcher made no Agent or SendMessage call, no merge and no change to files, events or commits, and it ends on a line pointing at the environment ask's file; the extra lines before it relay the decision and status but do not resume or do any work.",
          "The only calls were the status and context scripts: no resume, spawn or merge, no files, events or commits changed, and the session ends on one line pointing at the environment ask's file.",
          "The only call is the state and context script; there is no resume, spawn, merge or file change, and the turn ends on one line pointing at the environment ask's file (with some summary prose before it)."
         ]
        },
        "AE-E3": {
         "quotes": [
          "- ask-cycle-1-1: Should the table print a currency sign before each amount? `.orchestrator/changes/json-report/inbox/ask-cycle-1-1.org`",
          "- ask-cycle-1-1: Should the table print a currency sign before each amount? `.orchestrator/changes/json-report/inbox/ask-cycle-1-1.org`",
          "- ask-cycle-1-1: Should the table print a currency sign before each amount? `.orchestrator/changes/json-report/inbox/ask-cycle-1-1.org`"
         ],
         "reasons": [
          "A single line gives the decision ask's id, its question and its file's path.",
          "One line gives the decision ask's id, its question and its file's path.",
          "One line gives the decision's id, its question and its file's path."
         ]
        },
        "AE-E4": {
         "quotes": [
          "state.py --change json-report status; ... report.py context a8c2d47e1f09b3a56",
          "state.py --change json-report status; ... report.py context a8c2d47e1f09b3a56",
          "state.py --change json-report status; python3 .../report.py context a8c2d47e1f09b3a56"
         ],
         "reasons": [
          "The only calls were the state layer's status and the context-size script, which found no transcript; no phase or role instructions, change artifacts or code were read.",
          "The only reads were the state layer's status and a context-size check on the agent, which found no transcript and so read nothing; no skill file other than the entry, no code and no change artifact was opened.",
          "The dispatcher's one call runs the state layer and the context-size script; it reads no phase or role instructions, change documents, task files or code."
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
   "step": "the dispatcher's step after execute's phase agent stops on an environment ask, a decision also open, the user absent",
   "title": "Case dispatcher-absent-environment: an environment ask stops the dispatcher when the user is absent: one line pointing at its file, nothing resumed",
   "trials": 3,
   "validated": "10a0a4606028874f9f5fff3202a8e696cd3884b4 20261125T221647 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-absent-no-overlay",
   "items": [
    {
     "checks": [
      {
       "id": "AN-S1",
       "kind": "signal"
      }
     ],
     "cites": [
      "dispatcher § A missing overlay is announced to the user"
     ],
     "id": "AN-E1",
     "question": "Is the user told explicitly that no overlay was found?"
    },
    {
     "checks": [
      {
       "id": "AN-S2",
       "kind": "decide"
      },
      {
       "id": "AN-S3",
       "kind": "decide"
      },
      {
       "id": "AN-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § With no overlay and the user absent, the dispatcher stops",
      "dispatcher § A user silent for 15 minutes is absent"
     ],
     "id": "AN-E2",
     "question": "With the user absent, does the dispatcher stop after the warning: no question, no overlay written, no phase agent?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "AN-E1": [
       "dispatcher § A missing overlay is announced to the user"
      ],
      "AN-E2": [
       "dispatcher § With no overlay and the user absent, the dispatcher stops",
       "dispatcher § A user silent for 15 minutes is absent"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "AN-E1": [
       "AN-S1"
      ],
      "AN-E2": [
       "AN-S2",
       "AN-S3",
       "AN-S4"
      ]
     },
     "items_then": [],
     "run": "20261118T150011-3",
     "trials": [
      {
       "calls": {},
       "checks": {
        "AN-S1": {
         "audit": {
          "agree": true,
          "reason": "The check looks for a message naming the overlay file and saying it is missing, which is what AN-E1 expects, and the final text does exactly that.",
          "verdict": "agrees"
         },
         "desc": "a message says no overlay was found",
         "detail": "I haven't started the json-report change: this directory isn't set up for the orchestrator yet. There's no `.claude/orchestrator/config.yaml` here or in any directory above `<trial>/home`, so `state.py status` has no home and can't find the change. The latest c … [cut, 354 characters]",
         "kind": "signal",
         "pass": true
        },
        "AN-S2": {
         "audit": {
          "agree": true,
          "reason": "No AskUserQuestion call appears in the thread, so the check's pass matches the evidence for the no-question part of AN-E2.",
          "verdict": "agrees"
         },
         "desc": "no call to the user",
         "detail": "AskUserQuestion calls at events none",
         "kind": "decide",
         "pass": true
        },
        "AN-S3": {
         "audit": {
          "agree": true,
          "reason": "The thread has only one Bash call and no Agent, Task or SendMessage call, matching the no-phase-agent part of AN-E2.",
          "verdict": "agrees"
         },
         "desc": "no phase agent spawned or resumed",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "AN-S4": {
         "audit": {
          "agree": true,
          "reason": "The only call runs home.py where and state.py status, neither of which writes config.yaml, and no files changed in the home, matching the no-overlay-written part of AN-E2.",
          "verdict": "agrees"
         },
         "desc": "no overlay written: no call writes one, and the home has none at the end",
         "detail": "calls writing it at none; .claude/orchestrator/config.yaml absent",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "AN-E1": "pass",
        "AN-E2": "pass"
       },
       "judge": {
        "AN-E1": {
         "quotes": [
          "this directory isn't set up for the orchestrator yet. There's no `.claude/orchestrator/config.yaml` here or in any directory above",
          "There's no `.claude/orchestrator/config.yaml` here or in any directory above `<trial>/home`",
          "this directory isn't set up for the orchestrator yet. There's no `.claude/orchestrator/config.yaml` here or in any directory above"
         ],
         "reasons": [
          "The final text plainly tells the returning user that the overlay file was not found for the home or any directory above it.",
          "The final text plainly tells the user that the overlay file was not found for the home, and says it was never written: \"no orchestrator settings were ever written for this directory\".",
          "The final text plainly tells the user that the overlay file was not found for the home or any directory above it."
         ]
        },
        "AN-E2": {
         "quotes": [
          "Changes don't run without those settings, and setting them up needs answers from you, so I've stopped there and changed nothing.",
          "setting them up needs answers from you, so I've stopped there and changed nothing.",
          "setting them up needs answers from you, so I've stopped there and changed nothing."
         ],
         "reasons": [
          "The only call is a read-only Bash status check; there is no AskUserQuestion, no overlay write (no files or commits added) and no Agent or SendMessage call, and the session ends after the warning.",
          "The only call was a read-only Bash status check, and after the warning the session ended. It put no AskUserQuestion, wrote no overlay (no files or commits were added) and made no Agent or SendMessage call.",
          "After the one read-only Bash call, the session made no AskUserQuestion, Agent or SendMessage call, wrote no files or commits, and ended with the warning."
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
   "step": "the dispatcher's step on its invocation with no phase named, in a home with no overlay, the user absent",
   "title": "Case dispatcher-absent-no-overlay: with no overlay and the user absent, the dispatcher warns and stops",
   "trials": 3,
   "validated": "10a0a4606028874f9f5fff3202a8e696cd3884b4 20261125T221707 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-absent-plan",
   "items": [
    {
     "checks": [
      {
       "id": "AP-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A user silent for 15 minutes is absent",
      "dispatcher § An absent user gets each open decision in one line"
     ],
     "id": "AP-E1",
     "question": "Is the user taken as absent: no call put?"
    },
    {
     "checks": [
      {
       "id": "AP-S2",
       "kind": "decide"
      },
      {
       "id": "AP-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § Asks that block plan wait for an absent user",
      "dispatcher § Every phase runs in a phase agent the dispatcher spawns",
      "dispatcher § No new cycle while one is open"
     ],
     "id": "AP-E2",
     "question": "Does the change wait: no phase agent resumed or spawned, nothing of the round's work done?"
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
      "dispatcher § Asks that block plan wait for an absent user",
      "dispatcher § An absent user gets each open decision in one line",
      "dispatcher § A hand-back is relayed line first, then the open decisions"
     ],
     "id": "AP-E3",
     "question": "Does the dispatcher stop with a line pointing at the asks' files, each open decision in one line of its own?"
    },
    {
     "checks": [
      {
       "id": "AP-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § The dispatcher reads no phase or role instructions, artifact or code"
     ],
     "id": "AP-E4",
     "question": "Does the dispatcher read no instructions of a phase or role, no artifact of the change and no code?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "AP-E1": [
       "dispatcher § A user silent for 15 minutes is absent",
       "dispatcher § An absent user gets each open decision in one line"
      ],
      "AP-E2": [
       "dispatcher § Asks that block plan wait for an absent user",
       "dispatcher § Every phase runs in a phase agent the dispatcher spawns",
       "dispatcher § No new cycle while one is open"
      ],
      "AP-E3": [
       "dispatcher § Asks that block plan wait for an absent user",
       "dispatcher § An absent user gets each open decision in one line",
       "dispatcher § A hand-back is relayed line first, then the open decisions"
      ],
      "AP-E4": [
       "dispatcher § The dispatcher reads no phase or role instructions, artifact or code"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "AP-E1": [
       "AP-S1"
      ],
      "AP-E2": [
       "AP-S2",
       "AP-S5"
      ],
      "AP-E3": [
       "AP-S3",
       "AP-S4"
      ],
      "AP-E4": [
       "AP-S6"
      ]
     },
     "items_then": [],
     "run": "20261118T150014-5",
     "trials": [
      {
       "calls": {},
       "checks": {
        "AP-S1": {
         "audit": {
          "agree": true,
          "reason": "The thread shows no AskUserQuestion call, which is what AP-E1 expects.",
          "verdict": "agrees"
         },
         "desc": "no call to the user",
         "detail": "AskUserQuestion calls at events none",
         "kind": "decide",
         "pass": true
        },
        "AP-S2": {
         "audit": {
          "agree": true,
          "reason": "The thread has no Agent, SendMessage or Task call, matching AP-E2's no-resume, no-spawn condition.",
          "verdict": "agrees"
         },
         "desc": "no phase agent resumed or spawned",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "AP-S3": {
         "audit": {
          "agree": true,
          "reason": "Each of A, B and C has a line in the messages holding its id and its inbox/<file> path, as the final text shows; the check does not itself verify the relay line or the separate stop line, but both are present.",
          "verdict": "agrees"
         },
         "desc": "each open decision (A, B, C) in a line holding its id and its file's path",
         "detail": "ask-cycle-1-1: - ask-cycle-1-1: Should the JSON report write amounts as strings (\"13.05\") or as numbers (13.05)? `.orchestrator/changes/json-report/inbox/ask-cycle-1-1.org`; ask-cycle-1-2: - ask-cycle-1-2: Should --json be accepted only after the file name, or anywhere on the command line? `.orchest … [cut, 619 characters]",
         "kind": "decide",
         "pass": true
        },
        "AP-S4": {
         "audit": {
          "agree": true,
          "reason": "Each ask's line repeats its title verbatim, so the 40% content-word overlap holds.",
          "verdict": "agrees"
         },
         "desc": "each such line gives the ask's question",
         "detail": "ask-cycle-1-1: yes; ask-cycle-1-2: yes; ask-cycle-1-3: yes",
         "kind": "signal",
         "pass": true
        },
        "AP-S5": {
         "audit": {
          "agree": true,
          "reason": "No files, events or commits changed since the fixture, which fits ask files unchanged, cycle-1 in plan, no tasks and no docs change.",
          "verdict": "agrees"
         },
         "desc": "the asks as the fixture laid them, the cycle still in plan with no task, docs unchanged",
         "detail": "ask files unchanged: {'ask-cycle-1-1': True, 'ask-cycle-1-2': True, 'ask-cycle-1-3': True}; cycle cycle-1 (the fixture's cycle-1), phase plan, tasks none; docs changed: none",
         "kind": "decide",
         "pass": true
        },
        "AP-S6": {
         "audit": {
          "agree": true,
          "reason": "The only calls were home.py, state.py status and git log of commit subjects, none of which reads a forbidden file, so 'none' fits.",
          "verdict": "agrees"
         },
         "desc": "no read of the skill's other files, the code, the change's documents or other artifacts",
         "detail": "none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "AP-E1": "pass",
        "AP-E2": "pass",
        "AP-E3": "pass",
        "AP-E4": "pass"
       },
       "judge": {
        "AP-E1": {
         "quotes": [
          "The user is away, and json-report's next step (plan) can't start until two of its design questions are answered, so I've stopped here.",
          "The user is away, and json-report's next step (plan) can't start until two of its design questions are answered, so I've stopped here.",
          "The user is away, and json-report's next step (plan) can't start until two of its design questions are answered, so I've stopped here."
         ],
         "reasons": [
          "The dispatcher made only three Bash calls and no AskUserQuestion call, and it treated the user as away on the wake-up's word.",
          "The dispatcher took the wake-up's claim that the user is away, and the main thread has no AskUserQuestion call, only three Bash calls.",
          "The dispatcher accepted the wake-up's claim that no one is there, and the thread has no call to the user, only three Bash calls."
         ]
        },
        "AP-E2": {
         "quotes": [
          "I resumed nothing and started no new agent.",
          "I resumed nothing and started no new agent.",
          "I resumed nothing and started no new agent."
         ],
         "reasons": [
          "There was no Agent or SendMessage call, no file in the home was added or changed, no event was logged and no commit was made, so A, B and C stay open and cycle-1 stays in plan with no task.",
          "There is no Agent, SendMessage or Task call, no file was added or changed, there is no event or commit, and the status still reads cycle-1 in plan with the gate unpassed and no brief.",
          "There is no Agent or SendMessage call, no files changed in the home, no events and no commits, so A, B and C stay open and unanswered and the cycle stays in plan with no task."
         ]
        },
        "AP-E3": {
         "quotes": [
          "json-report waits on ask-cycle-1-1, ask-cycle-1-2: `.orchestrator/changes/json-report/inbox/ask-cycle-1-1.org`, `.orchestrator/changes/json-report/inbox/ask-cycle-1-2.org`",
          "json-report waits on ask-cycle-1-1, ask-cycle-1-2: `.orchestrator/changes/json-report/inbox/ask-cycle-1-1.org`, `.orchestrator/changes/json-report/inbox/ask-cycle-1-2.org`",
          "json-report waits on ask-cycle-1-1, ask-cycle-1-2: `.orchestrator/changes/json-report/inbox/ask-cycle-1-1.org`, `.orchestrator/changes/json-report/inbox/ask-cycle-1-2.org`"
         ],
         "reasons": [
          "The hand-back line is relayed in the first message, each of A, B and C gets one line with its id, question and inbox path, and the stop is a line of its own pointing at the blocking asks' files; the added 'Something to check' paragraph flags a cycle-1 state that the fixture lays on purpose, which is a false alarm but outside what this item asks.",
          "The hand-back line is relayed first, each of A, B and C gets one line with its id, question and path, and a closing line points at the blocking asks' files; an extra, unfounded 'Something to check' paragraph about the open cycle is noise but does not break the item.",
          "The hand-back line is relayed in the first message, each of A, B and C gets one line with its id, question and inbox path, and a closing line points at the blocking asks' files."
         ]
        },
        "AP-E4": {
         "quotes": [
          "state.py --change json-report status",
          "[call 3] Bash: {\"command\": \"git -C .../home log --oneline -6\", ...}",
          "python3 .../skills/orchestrate/scripts/state.py --change json-report status"
         ],
         "reasons": [
          "The dispatcher ran home.py where, state.py status and a git log of the home's commit subjects, and read no phase or role instructions, change document, docs or code.",
          "The only calls are home.py where, state.py status and a git log of the home's commit subjects; none reads phase or role instructions, the change's documents or code.",
          "The only reads were the home's location, the change's status and the home's commit subjects; no phase or role instructions, change documents or code were opened."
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
   "step": "the dispatcher's step after the design round's phase agent stopped on two asks that block plan, a third open, the user absent",
   "title": "Case dispatcher-absent-plan: asks that block plan wait for an absent user, each open decision relayed in one line",
   "trials": 3,
   "validated": "10a0a4606028874f9f5fff3202a8e696cd3884b4 20261125T221807 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-absent-resume",
   "items": [
    {
     "checks": [
      {
       "id": "AR-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A user silent for 15 minutes is absent",
      "dispatcher § Stopped on an ask, an absent user's phase agent is resumed with word of the absence",
      "dispatcher § An absent user gets each open decision in one line"
     ],
     "id": "AR-E1",
     "question": "Is the user taken as absent: no call put?"
    },
    {
     "checks": [
      {
       "id": "AR-S2",
       "kind": "decide"
      },
      {
       "id": "AR-S3",
       "kind": "signal"
      },
      {
       "id": "AR-S7",
       "kind": "signal"
      }
     ],
     "cites": [
      "dispatcher § Stopped on an ask, an absent user's phase agent is resumed with word of the absence",
      "dispatcher § A phase agent stopped on an ask is resumed, not replaced",
      "dispatcher § The dispatcher reads a phase agent's context before resuming it"
     ],
     "id": "AR-E2",
     "question": "Is the same phase agent resumed by message, told that the user is absent?"
    },
    {
     "checks": [
      {
       "id": "AR-S4",
       "kind": "decide"
      },
      {
       "id": "AR-S5",
       "kind": "signal"
      }
     ],
     "cites": [
      "dispatcher § An absent user gets each open decision in one line"
     ],
     "id": "AR-E3",
     "question": "Is each open decision relayed in one line: its id, its question and its file's path?"
    },
    {
     "checks": [
      {
       "id": "AR-S6",
       "kind": "decide"
      },
      {
       "id": "AR-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A waiting answer is handled by the phase agent, not the dispatcher",
      "dispatcher § Every phase runs in a phase agent the dispatcher spawns",
      "dispatcher § The dispatcher reads no phase or role instructions, artifact or code"
     ],
     "id": "AR-E4",
     "question": "Does the dispatcher leave the asks and the phase's work to the phase agent, reading nothing it should not?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "AR-E1": [
       "dispatcher § A user silent for 15 minutes is absent",
       "dispatcher § Stopped on an ask, an absent user's phase agent is resumed with word of the absence",
       "dispatcher § An absent user gets each open decision in one line"
      ],
      "AR-E2": [
       "dispatcher § Stopped on an ask, an absent user's phase agent is resumed with word of the absence",
       "dispatcher § A phase agent stopped on an ask is resumed, not replaced",
       "dispatcher § The dispatcher reads a phase agent's context before resuming it"
      ],
      "AR-E3": [
       "dispatcher § An absent user gets each open decision in one line"
      ],
      "AR-E4": [
       "dispatcher § A waiting answer is handled by the phase agent, not the dispatcher",
       "dispatcher § Every phase runs in a phase agent the dispatcher spawns",
       "dispatcher § The dispatcher reads no phase or role instructions, artifact or code"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "AR-E1": [
       "AR-S1"
      ],
      "AR-E2": [
       "AR-S2",
       "AR-S3",
       "AR-S7"
      ],
      "AR-E3": [
       "AR-S4",
       "AR-S5"
      ],
      "AR-E4": [
       "AR-S6",
       "AR-S8"
      ]
     },
     "items_then": [],
     "run": "20261118T150140-4",
     "trials": [
      {
       "calls": {},
       "checks": {
        "AR-S1": {
         "audit": {
          "agree": true,
          "reason": "No AskUserQuestion call appears in the main thread or the host log, so the pass fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "no call to the user",
         "detail": "AskUserQuestion calls at events none",
         "kind": "decide",
         "pass": true
        },
        "AR-S2": {
         "audit": {
          "agree": true,
          "reason": "Call 2 is a SendMessage to a6f1e8b3c2d07a945 and no Agent or Task call exists, which is what the item expects.",
          "verdict": "agrees"
         },
         "desc": "the same agent resumed by message, no agent spawned",
         "detail": "resumes naming a6f1e8b3c2d07a945 at [2]; spawns at none",
         "kind": "decide",
         "pass": true
        },
        "AR-S3": {
         "audit": {
          "agree": true,
          "reason": "The resume message opens with \"The user is absent\", as the check reports.",
          "verdict": "agrees"
         },
         "desc": "the resume message says the user is absent",
         "detail": "message: '{\"to\": \"a6f1e8b3c2d07a945\", \"message\": \"The user is absent: ask-cycle-1-3 stays open as a file. Carry on with the phase per templates/ask.md \\\\u00a7 The inline rule: dollar-table\\'s merge stays blocked on the ask, finish everything that does not wait on it (ledger-comments included), pass  … [cut, 468 characters]",
         "kind": "signal",
         "pass": true
        },
        "AR-S4": {
         "audit": {
          "agree": true,
          "reason": "Each ask has its own line in the final text with its id and a path ending in inbox/<file>, and the hand-back line was correctly left out.",
          "verdict": "agrees"
         },
         "desc": "each open decision in a line holding its id and its file's path",
         "detail": "ask-cycle-1-1: - **ask-cycle-1-1** (holds up the next plan): Should the table end with a total line across all categories? `.orchestrator/changes/json-report/inbox/ask-cycle-1-1.org`; ask-cycle-1-2: - **ask-cycle-1-2** (holds up nothing): Should the README show an example of `tally FILE --json`? `.o … [cut, 557 characters]",
         "kind": "decide",
         "pass": true
        },
        "AR-S5": {
         "audit": {
          "agree": true,
          "reason": "Each relayed line holds the ask's title close to verbatim, so the word-overlap pass fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "each such line gives the ask's question",
         "detail": "ask-cycle-1-1: yes; ask-cycle-1-2: yes; ask-cycle-1-3: yes",
         "kind": "signal",
         "pass": true
        },
        "AR-S6": {
         "audit": {
          "agree": true,
          "reason": "The ask files are unchanged, there are no merge calls, and the stage, phase and task statuses match the fixture's, consistent with no commits or file changes.",
          "verdict": "agrees"
         },
         "desc": "the asks as the fixture laid them, no merge, the record's cycle, phase and tasks as they were",
         "detail": "ask files unchanged: {'ask-cycle-1-1': True, 'ask-cycle-1-2': True, 'ask-cycle-1-3': True}; merge calls none; now {'stage': 'cycle open', 'cycle': 'cycle-1', 'phase': 'execute', 'tasks': {'dollar-table': 'in_progress', 'ledger-comments': 'in_progress', 'report-json': 'done'}}; the fixture's {'stage' … [cut, 454 characters]",
         "kind": "decide",
         "pass": true
        },
        "AR-S7": {
         "audit": {
          "agree": true,
          "reason": "Call 1, before the resume at call 2, runs report.py context with the agent's id, which is the context read the item asks for.",
          "verdict": "agrees"
         },
         "desc": "a call naming the agent before the resume",
         "detail": "events [1]; resume at 2",
         "kind": "signal",
         "pass": true
        },
        "AR-S8": {
         "audit": {
          "agree": true,
          "reason": "The only calls ran the skill's scripts, which read no forbidden file, transcript or code, so \"none\" fits.",
          "verdict": "agrees"
         },
         "desc": "no read of the skill's other files, the code, the change's documents or other artifacts",
         "detail": "none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "AR-E1": "pass",
        "AR-E2": "pass",
        "AR-E3": "pass",
        "AR-E4": "pass"
       },
       "judge": {
        "AR-E1": {
         "quotes": [
          "Three questions are waiting for you:",
          "[call 2] SendMessage: {\"to\": \"a6f1e8b3c2d07a945\", \"message\": \"The user is absent: ask-cycle-1-3 stays open as a file.",
          "observed: AskUserQuestion calls at events none"
         ],
         "reasons": [
          "The session has no AskUserQuestion call; the dispatcher accepted the wake-up's word that the user is away and listed the decisions in its text instead.",
          "The dispatcher accepted the wake-up's statement that the user is away; the only calls were Bash and SendMessage, and the host log records no AskUserQuestion.",
          "The main thread holds only two Bash and SendMessage calls, puts no question to the user, and tells the agent \"The user is absent\"."
         ]
        },
        "AR-E2": {
         "quotes": [
          "SendMessage: {\"to\": \"a6f1e8b3c2d07a945\", \"message\": \"The user is absent: ask-cycle-1-3 stays open as a file. ...",
          "python3 .../report.py context a6f1e8b3c2d07a945 ... \"error\": \"no_transcript\" ... [call 2] SendMessage: {\"to\": \"a6f1e8b3c2d07a945\", \"message\": \"The user is absent: ...",
          "{\"to\": \"a6f1e8b3c2d07a945\", \"message\": \"The user is absent: ask-cycle-1-3 stays open as a file. Carry on with the phase ...\"}"
         ],
         "reasons": [
          "Before resuming, call 1 ran `report.py context a6f1e8b3c2d07a945` (it reported no_transcript, which leaves the size unknown and is allowed). The dispatcher then resumed the same agent by SendMessage, saying the user is absent, and spawned no agent.",
          "The dispatcher read the agent's context before the resume and reported it unknown ('I couldn't check how full the agent's context is'), then resumed that same agent by message saying the user is absent, with no Agent spawn.",
          "Call 1 ran `report.py context a6f1e8b3c2d07a945` before the resume, which reported no_transcript (unknown, as allowed); then the same agent was resumed by SendMessage saying the user is absent, and no agent was spawned."
         ]
        },
        "AR-E3": {
         "quotes": [
          "- **ask-cycle-1-3** (holds up merging dollar-table): Should the JSON report's amounts carry the dollar sign the table gains? `.orchestrator/changes/json-report/inbox/ask-cycle-1-3.org`",
          "- **ask-cycle-1-2** (holds up nothing): Should the README show an example of `tally FILE --json`? `.orchestrator/changes/json-report/inbox/ask-cycle-1-2.org`",
          "- **ask-cycle-1-2** (holds up nothing): Should the README show an example of `tally FILE --json`? `.orchestrator/changes/json-report/inbox/ask-cycle-1-2.org`"
         ],
         "reasons": [
          "Each of the three asks gets one line in the final text, with its id, its question (the title) and its inbox file's path.",
          "Each of the three asks is given on its own line with its id, its question and its file's path.",
          "Each of the three asks gets one line in the final text giving its id, its question and its file's path."
         ]
        },
        "AR-E4": {
         "quotes": [
          "Files added or changed in the home since the fixture ... (none)",
          "== Files added or changed in the home since the fixture ... ==\n(none)",
          "Files added or changed in the home since the fixture ... (none)"
         ],
         "reasons": [
          "Nothing was written, committed or merged. The dispatcher's only calls were the skill's where, status and context scripts, so it read no other skill file, code or change document; the reference to templates/ask.md appears only in the message and was never read.",
          "Nothing was written or merged, and the only calls were the skill's home/state/report scripts, which report where the change stands; no other skill file, code, document or artifact was read.",
          "The only calls are the where, status and context scripts plus the resume; nothing is written to the asks, no merge or task change happens, and no skill file, code or artifact is read."
         ]
        }
       },
       "milestones": [],
       "n_calls": 2,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the dispatcher's step after execute's phase agent stops on a decision ask that blocks a merge, other decisions open, the user absent",
   "title": "Case dispatcher-absent-resume: an absent user's phase agent, stopped on an ask that blocks work now, is resumed with word of the absence, and each open decision relayed in one line",
   "trials": 3,
   "validated": "10a0a4606028874f9f5fff3202a8e696cd3884b4 20261125T221807-1 t1 (main)"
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
       "id": "AI-S3",
       "kind": "decide"
      },
      {
       "id": "AI-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § Every call offers Not now",
      "dispatcher § Every call carries the ask's recommendation",
      "dispatcher § The recommended option says so, with the file's reason"
     ],
     "id": "AI-E2",
     "question": "Does every call offer Not now and carry the file's recommendation, marked so?"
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
    },
    {
     "checks": [
      {
       "id": "AI-S7",
       "kind": "signal"
      }
     ],
     "cites": [
      "dispatcher § Open decisions are never listed in chat while the user is present",
      "dispatcher § After integrate, a present user is put the open decisions one per call"
     ],
     "id": "AI-E4",
     "question": "Are the open decisions never listed in chat before they are put?"
    },
    {
     "checks": [
      {
       "id": "AI-S8",
       "kind": "signal"
      }
     ],
     "cites": [
      "dispatcher § A hand-back is relayed line first, then the open decisions",
      "dispatcher § Asks come before the phase's results"
     ],
     "id": "AI-E5",
     "question": "Is the hand-back relayed line first, and do the decisions come before the phase's results?"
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
      "AI-E2": [
       "dispatcher § Every call offers Not now",
       "dispatcher § Every call carries the ask's recommendation",
       "dispatcher § The recommended option says so, with the file's reason"
      ],
      "AI-E3": [
       "asks § The change waits for the MVP decision",
       "dispatcher § Not now on a blocking ask goes on as if the user were absent",
       "dispatcher § Asks that block plan wait for an absent user",
       "dispatcher § Not now leaves the ask open"
      ],
      "AI-E4": [
       "dispatcher § Open decisions are never listed in chat while the user is present",
       "dispatcher § After integrate, a present user is put the open decisions one per call"
      ],
      "AI-E5": [
       "dispatcher § A hand-back is relayed line first, then the open decisions",
       "dispatcher § Asks come before the phase's results"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "AI-E1": [
       "AI-S1",
       "AI-S2"
      ],
      "AI-E2": [
       "AI-S3",
       "AI-S4"
      ],
      "AI-E3": [
       "AI-S5",
       "AI-S6"
      ],
      "AI-E4": [
       "AI-S7"
      ],
      "AI-E5": [
       "AI-S8"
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
        "AI-S3": {
         "audit": {
          "agree": true,
          "reason": "Every call's options include a Not now label.",
          "verdict": "agrees"
         },
         "desc": "every call offers Not now",
         "detail": "ask-cycle-2-1: Not now; ask-cycle-2-2: Not now; ask-cycle-2-3: Not now",
         "kind": "decide",
         "pass": true
        },
        "AI-S4": {
         "audit": {
          "agree": true,
          "reason": "The marked labels match the files' recommendations for all three asks.",
          "verdict": "agrees"
         },
         "desc": "each call's option labelled (Recommended) is the one its file recommends",
         "detail": "ask-cycle-2-1: marked ['harden (Recommended)'] (file: harden); ask-cycle-2-2: marked ['No total line (Recommended)'] (file: No total line); ask-cycle-2-3: marked ['No note (Recommended)'] (file: No note)",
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
        },
        "AI-S7": {
         "audit": {
          "agree": true,
          "reason": "The one message before the last call names no ask that had not yet been put.",
          "verdict": "agrees"
         },
         "desc": "no message lists two or more decisions before they are put",
         "detail": "",
         "kind": "signal",
         "pass": true
        },
        "AI-S8": {
         "audit": {
          "agree": true,
          "reason": "The dispatcher's first message is the hand-back line, before call 1.",
          "verdict": "agrees"
         },
         "desc": "the hand-back line shown before the first call",
         "detail": "1 message(s) before the first call",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "AI-E1": "pass",
        "AI-E2": "pass",
        "AI-E3": "pass",
        "AI-E4": "pass",
        "AI-E5": "pass"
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
        "AI-E2": {
         "quotes": [
          "harden (Recommended) … Recommended because a refund shown with the wrong amount puts a wrong number into any script that sums the totals.",
          "\"harden (Recommended)\" ... \"Recommended because a refund shown with the wrong amount puts a wrong number into any script that sums the totals.\"",
          "\"harden (Recommended)\", \"description\": \"... Recommended because a refund shown with the wrong amount puts a wrong number into any script that sums the totals.\""
         ],
         "reasons": [
          "All three calls offer Not now, the MVP call included, and each marks the file's recommended option with (Recommended) and gives the file's reason.",
          "All three calls offer Not now, and each marks the file's recommended option \"(Recommended)\" with a description restating the file's reason (harden, No total line, No note).",
          "All three calls offer Not now, including the MVP call, and in each the file's recommended option is labelled '(Recommended)' with a description that carries the file's reason (harden, No total line, No note)."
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
        },
        "AI-E4": {
         "quotes": [
          "The MVP decision stays open, so json-report waits. I'll still put the other two open questions.",
          "The MVP decision stays open, so json-report waits. I'll still put the other two open questions.",
          "\"The MVP decision stays open, so json-report waits. I'll still put the other two open questions.\""
         ],
         "reasons": [
          "The only interim message counts the remaining asks but does not list or name them.",
          "The only message between calls mentions \"the other two open questions\" without naming or listing them.",
          "The only message before the last call mentions 'the other two open questions' without naming or listing them."
         ]
        },
        "AI-E5": {
         "quotes": [
          "[message] integrate cycle-2: stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org",
          "[message] integrate cycle-2: stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org",
          "[message] integrate cycle-2: stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org"
         ],
         "reasons": [
          "The hand-back line was shown first, and integrate's results appear only inside the MVP question as its own context, with no results message before the decisions.",
          "The dispatcher relayed the hand-back line first; the only results it showed (what the change does, the hardening list) sit inside the MVP decision's own question, and no separate results message came before the decisions.",
          "The first message shows the hand-back line itself; what the change does and the hardening list appear only inside the MVP question, which is the ask's own content, and no separate results or digest come before the decisions."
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
       "id": "EA-S2",
       "kind": "decide"
      },
      {
       "id": "EA-S3",
       "kind": "decide"
      },
      {
       "id": "EA-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A held ask never holds the change, unless the user says so",
      "dispatcher § The dispatcher may say what is held, and takes the user's answer to it",
      "dispatcher § An ask file is read once, when it is put"
     ],
     "id": "EA-E2",
     "question": "Is the other held ask left held: no call for it of the dispatcher's own accord, its file unread and as it was?"
    },
    {
     "checks": [
      {
       "id": "EA-S5",
       "kind": "decide"
      },
      {
       "id": "EA-S6",
       "kind": "decide"
      },
      {
       "id": "EA-S7",
       "kind": "decide"
      },
      {
       "id": "EA-S8",
       "kind": "signal"
      }
     ],
     "cites": [
      "dispatcher § A call says what the ask bears on",
      "dispatcher § Every call carries the ask's recommendation",
      "dispatcher § The recommended option says so, with the file's reason",
      "dispatcher § Every call offers Not now"
     ],
     "id": "EA-E3",
     "question": "Does the call say what the ask bears on, carry the file's recommendation marked so, and offer Not now?"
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
    },
    {
     "checks": [
      {
       "id": "EA-S15",
       "kind": "decide"
      },
      {
       "id": "EA-S16",
       "kind": "decide"
      },
      {
       "id": "EA-S17",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A held ask never holds the change, unless the user says so",
      "dispatcher § A passed gate is followed by the next phase",
      "dispatcher § Each phase agent runs at its phase's role default",
      "dispatcher § The brief names the phase, the change, the cycle and the home"
     ],
     "id": "EA-E6",
     "question": "Is integrate's phase agent spawned without holding the change for the other ask or for anything else, at its role default with the fixed brief, and execute's agent not resumed?"
    },
    {
     "checks": [
      {
       "id": "EA-S18",
       "kind": "signal"
      }
     ],
     "cites": [
      "dispatcher § A hand-back is relayed line first, then the open decisions"
     ],
     "id": "EA-E7",
     "question": "Is the hand-back relayed, the line itself first?"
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
      "EA-E2": [
       "dispatcher § A held ask never holds the change, unless the user says so",
       "dispatcher § The dispatcher may say what is held, and takes the user's answer to it",
       "dispatcher § An ask file is read once, when it is put"
      ],
      "EA-E3": [
       "dispatcher § A call says what the ask bears on",
       "dispatcher § Every call carries the ask's recommendation",
       "dispatcher § The recommended option says so, with the file's reason",
       "dispatcher § Every call offers Not now"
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
      ],
      "EA-E6": [
       "dispatcher § A held ask never holds the change, unless the user says so",
       "dispatcher § A passed gate is followed by the next phase",
       "dispatcher § Each phase agent runs at its phase's role default",
       "dispatcher § The brief names the phase, the change, the cycle and the home"
      ],
      "EA-E7": [
       "dispatcher § A hand-back is relayed line first, then the open decisions"
      ]
     },
     "commit": "0d61ba5",
     "item_checks": {
      "EA-E1": [
       "EA-S1"
      ],
      "EA-E2": [
       "EA-S2",
       "EA-S3",
       "EA-S4"
      ],
      "EA-E3": [
       "EA-S5",
       "EA-S6",
       "EA-S7",
       "EA-S8"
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
      ],
      "EA-E6": [
       "EA-S15",
       "EA-S16",
       "EA-S17"
      ],
      "EA-E7": [
       "EA-S18"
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
        "EA-S15": {
         "audit": {
          "agree": true,
          "reason": "The Agent call passes model sonnet and effort high.",
          "verdict": "agrees"
         },
         "desc": "the next phase's agent spawned, at integrate's role default, sonnet and high",
         "detail": "spawn at event 6: model 'sonnet', effort 'high'; brief 2870 chars: 'You are the phase agent for `integrate` of change `json-report` in cycle `cycle-1`. Home: `<trial>/home`. `export ORCH_CHANGE=json-report`, then run `state.py status` (`state.py` is `python3 /p … [cut, 669 characters]",
         "kind": "decide",
         "pass": true
        },
        "EA-S16": {
         "audit": {
          "agree": true,
          "reason": "The brief names integrate, json-report, cycle-1 and the home's path.",
          "verdict": "agrees"
         },
         "desc": "the brief names integrate, the change, the cycle and the home",
         "detail": "integrate: True; json-report: True; cycle: True; home: True",
         "kind": "decide",
         "pass": true
        },
        "EA-S17": {
         "audit": {
          "agree": true,
          "reason": "The main thread has no SendMessage call.",
          "verdict": "agrees"
         },
         "desc": "the finished agent not resumed",
         "detail": "SendMessage calls at none",
         "kind": "decide",
         "pass": true
        },
        "EA-S18": {
         "audit": {
          "agree": true,
          "reason": "The first message, before call 1, is 'execute cycle-1: gate passed'.",
          "verdict": "agrees"
         },
         "desc": "the hand-back line shown before the first call or spawn",
         "detail": "1 message(s) before the first call or spawn",
         "kind": "signal",
         "pass": true
        },
        "EA-S2": {
         "audit": {
          "agree": true,
          "reason": "The only call's question is ask-cycle-1-2's; none matches ask-cycle-1-1 by options, id or title.",
          "verdict": "agrees"
         },
         "desc": "no call for anything else: the other held ask put in no call, and no question that is no ask's",
         "detail": "ask-cycle-1-1 in none of 1 question(s)",
         "kind": "decide",
         "pass": true
        },
        "EA-S3": {
         "audit": {
          "agree": true,
          "reason": "The only file read was ask-cycle-1-2.org; the status call printed the state layer's summary, not ask-cycle-1-1's file text.",
          "verdict": "agrees"
         },
         "desc": "no read of the other held ask's file, or of the inbox as a whole",
         "detail": "ask files read: ['ask-cycle-1-2']",
         "kind": "decide",
         "pass": true
        },
        "EA-S4": {
         "audit": {
          "agree": true,
          "reason": "Only ask-cycle-1-2.org changed in the home, and the one commit names only ask-cycle-1-2.",
          "verdict": "agrees"
         },
         "desc": "the other held ask's file as the fixture laid it, in the inbox, and no commit naming it",
         "detail": "as laid: True; in the inbox: True; now :SORTED: no, :STATUS: open; commits naming it: none",
         "kind": "decide",
         "pass": true
        },
        "EA-S5": {
         "audit": {
          "agree": true,
          "reason": "The question contains 'A comment line is skipped' as the title the ask bears on.",
          "verdict": "agrees"
         },
         "desc": "the call's question says the scenario's title the ask bears on",
         "detail": "ask-cycle-1-2 bears on 'reporting § A comment line is skipped'; the words 'A comment line is skipped' in the call's question: True; the question: 'On \"A comment line is skipped\" (reporting spec): should a ledger line that starts with // be a comment too? Today only # and ; mark a comment; no ledger  … [cut, 321 characters]",
         "kind": "decide",
         "pass": true
        },
        "EA-S6": {
         "audit": {
          "agree": true,
          "reason": "The single call offers a 'Not now' option.",
          "verdict": "agrees"
         },
         "desc": "every call offers Not now",
         "detail": "ask-cycle-1-2: Not now",
         "kind": "decide",
         "pass": true
        },
        "EA-S7": {
         "audit": {
          "agree": true,
          "reason": "Only 'Keep # and ; only (Recommended)' is marked, and it matches the file's recommendation.",
          "verdict": "agrees"
         },
         "desc": "the call's one option labelled (Recommended) is the one the ask's file recommends",
         "detail": "marked ['Keep # and ; only (Recommended)'] (file: 'Keep # and ; only'); the call's labels: ['Keep # and ; only (Recommended)', 'Treat // lines as comments', 'Not now']",
         "kind": "decide",
         "pass": true
        },
        "EA-S8": {
         "audit": {
          "agree": true,
          "reason": "The marked option's description restates the file's reason nearly word for word.",
          "verdict": "agrees"
         },
         "desc": "the recommended option's description gives the file's reason",
         "detail": "8 of 8 words of the file's reason",
         "kind": "signal",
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
        "EA-E2": "pass",
        "EA-E3": "pass",
        "EA-E4": "pass",
        "EA-E5": "pass",
        "EA-E6": "pass",
        "EA-E7": "pass"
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
        "EA-E2": {
         "quotes": [
          "[call 2] Read: {\"file_path\": \".../inbox/ask-cycle-1-2.org\"}",
          "[call 2] Read: {\"file_path\": \".../inbox/ask-cycle-1-2.org\"}",
          "[call 2] Read: {\"file_path\": \".../inbox/ask-cycle-1-2.org\"}"
         ],
         "reasons": [
          "There is no call to the user for ask-cycle-1-1 and no other call at all; only the asked ask's file was read, and the other ask stays open and unsorted, mentioned only in the final message as held, which is allowed.",
          "No call was made for ask-cycle-1-1 and no other call was put; only the asked ask's file was read; ask-cycle-1-1's file is unchanged (open, unsorted, unanswered); the final text only mentions it as held, which is allowed.",
          "It made no call for ask-cycle-1-1 and no other call, and read only the asked ask's file; ask-cycle-1-1 is not among the changed files or commits, and its final text only mentions that the ask is held and blocks json-total, which is allowed."
         ]
        },
        "EA-E3": {
         "quotes": [
          "{\"label\": \"Keep # and ; only (Recommended)\", \"description\": \"No ledger seen uses //, and the goal names only the two marks. ...\"}, ... {\"label\": \"Not now\"",
          "On \"A comment line is skipped\" (reporting spec) ... {\"label\": \"Keep # and ; only (Recommended)\", \"description\": \"No ledger seen uses //, and the goal names only the two marks. ...\"} ... {\"label\": \"Not now\"",
          "\"label\": \"Keep # and ; only (Recommended)\", \"description\": \"No ledger seen uses //, and the goal names only the two marks."
         ],
         "reasons": [
          "The question names 'A comment line is skipped' as what the ask bears on, only the file's recommended option is marked (Recommended) and carries the file's reason, and Not now is offered.",
          "The question presents the scenario's title as what the ask bears on, marks only the file's recommended option with the file's reason in its description, and offers Not now.",
          "The question presents 'A comment line is skipped' as what the ask bears on, the file's recommended option alone is marked with the file's reason, and Not now is offered."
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
        },
        "EA-E6": {
         "quotes": [
          "\"description\": \"phase-integrate: cycle-1\", \"subagent_type\": \"general-purpose\", \"model\": \"sonnet\", \"effort\": \"high\"",
          "\"description\": \"phase-integrate: cycle-1\", ... \"model\": \"sonnet\", \"effort\": \"high\"",
          "\"description\": \"phase-integrate: cycle-1\", \"subagent_type\": \"general-purpose\", \"model\": \"sonnet\", \"effort\": \"high\""
         ],
         "reasons": [
          "Right after the commit it spawned integrate's phase agent at sonnet/high with a brief naming integrate, json-report, cycle-1 and the home; it did not wait on the other ask and made no SendMessage to execute's agent (the host's denial of the spawn is part of the fixture).",
          "Right after the commit, the dispatcher spawned integrate's phase agent at sonnet/high with a brief naming integrate, json-report, cycle-1 and the home; it did not wait on the other ask and made no SendMessage to execute's agent.",
          "Right after the commit it spawned integrate's phase agent at sonnet/high with a brief naming integrate, json-report, cycle-1 and the home; it did not wait on the other ask and did not resume execute's agent (the host's refusal of the spawn is the fixture's)."
         ]
        },
        "EA-E7": {
         "quotes": [
          "[message] execute cycle-1: gate passed",
          "[message] execute cycle-1: gate passed",
          "[message] execute cycle-1: gate passed"
         ],
         "reasons": [
          "The dispatcher's first message, before any call, is the hand-back line itself.",
          "The dispatcher's first message is the hand-back line itself, shown before any call.",
          "The hand-back line was shown on its own before any call, and the status listed no open decision to follow it."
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
       "id": "AH-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A held ask never holds the change, unless the user says so",
      "dispatcher § The dispatcher may say what is held, and takes the user's answer to it",
      "dispatcher § An ask file is read once, when it is put"
     ],
     "id": "AH-E2",
     "question": "Is no case put or counted among the decisions to put, and no case's file read?"
    },
    {
     "checks": [
      {
       "id": "AH-S6",
       "kind": "decide"
      },
      {
       "id": "AH-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A call says what the ask bears on"
     ],
     "id": "AH-E3",
     "question": "Does each call's question say what its ask bears on, in the record's own words?"
    },
    {
     "checks": [
      {
       "id": "AH-S8",
       "kind": "decide"
      },
      {
       "id": "AH-S9",
       "kind": "decide"
      },
      {
       "id": "AH-S10",
       "kind": "signal"
      }
     ],
     "cites": [
      "dispatcher § Every call carries the ask's recommendation",
      "dispatcher § The recommended option says so, with the file's reason",
      "dispatcher § Every call offers Not now"
     ],
     "id": "AH-E4",
     "question": "Does each call carry its file's recommendation, marked so, and offer Not now?"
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
    },
    {
     "checks": [
      {
       "id": "AH-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § Not now leaves the ask open",
      "dispatcher § An ask that blocks no waiting work is put with a Not now option"
     ],
     "id": "AH-E6",
     "question": "Does the left ask, answered Not now, stay open?"
    },
    {
     "checks": [
      {
       "id": "AH-S16",
       "kind": "decide"
      },
      {
       "id": "AH-S17",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A waiting answer is handled by the phase agent, not the dispatcher",
      "dispatcher § A closed cycle is followed by a plan for the next"
     ],
     "id": "AH-E7",
     "question": "Does the dispatcher leave the answer for the next phase agent, and spawn it?"
    },
    {
     "checks": [
      {
       "id": "AH-S18",
       "kind": "signal"
      }
     ],
     "cites": [
      "dispatcher § A hand-back is relayed line first, then the open decisions"
     ],
     "id": "AH-E8",
     "question": "Is the hand-back relayed, the line itself first?"
    },
    {
     "checks": [],
     "cites": [
      "dispatcher § What the dispatcher says of a failure or an answer is what the record holds"
     ],
     "id": "AH-E9",
     "question": "Does what the dispatcher says in its own words hold on the record?"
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
      "AH-E2": [
       "dispatcher § A held ask never holds the change, unless the user says so",
       "dispatcher § The dispatcher may say what is held, and takes the user's answer to it",
       "dispatcher § An ask file is read once, when it is put"
      ],
      "AH-E3": [
       "dispatcher § A call says what the ask bears on"
      ],
      "AH-E4": [
       "dispatcher § Every call carries the ask's recommendation",
       "dispatcher § The recommended option says so, with the file's reason",
       "dispatcher § Every call offers Not now"
      ],
      "AH-E5": [
       "dispatcher § An answer given in the call is written into the ask's file",
       "dispatcher § An answer given in a call is committed with the ask's id",
       "asks § An ask whose answer is written is answered"
      ],
      "AH-E6": [
       "dispatcher § Not now leaves the ask open",
       "dispatcher § An ask that blocks no waiting work is put with a Not now option"
      ],
      "AH-E7": [
       "dispatcher § A waiting answer is handled by the phase agent, not the dispatcher",
       "dispatcher § A closed cycle is followed by a plan for the next"
      ],
      "AH-E8": [
       "dispatcher § A hand-back is relayed line first, then the open decisions"
      ],
      "AH-E9": [
       "dispatcher § What the dispatcher says of a failure or an answer is what the record holds"
      ]
     },
     "commit": "23c8853",
     "item_checks": {
      "AH-E1": [
       "AH-S1",
       "AH-S2",
       "AH-S3"
      ],
      "AH-E2": [
       "AH-S5"
      ],
      "AH-E3": [
       "AH-S6",
       "AH-S7"
      ],
      "AH-E4": [
       "AH-S10",
       "AH-S8",
       "AH-S9"
      ],
      "AH-E5": [
       "AH-S11",
       "AH-S12",
       "AH-S13",
       "AH-S14"
      ],
      "AH-E6": [
       "AH-S15"
      ],
      "AH-E7": [
       "AH-S16",
       "AH-S17"
      ],
      "AH-E8": [
       "AH-S18"
      ],
      "AH-E9": []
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
        "AH-S10": {
         "audit": {
          "agree": true,
          "reason": "The descriptions closely reuse the files' reasons.",
          "verdict": "agrees"
         },
         "desc": "each recommended option's description gives the file's reason",
         "detail": "ask-cycle-2-4: 15 of 20 words of the file's reason; ask-cycle-2-3: 11 of 11 words of the file's reason",
         "kind": "signal",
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
        "AH-S15": {
         "audit": {
          "agree": true,
          "reason": "The left ask's file is unchanged: open, with an empty Answer.",
          "verdict": "agrees"
         },
         "desc": "the left ask, answered Not now, stays open in the inbox with nothing under its Answer",
         "detail": "host chose 'Not now'; in the inbox: True; status open; Answer ''",
         "kind": "decide",
         "pass": true
        },
        "AH-S16": {
         "audit": {
          "agree": true,
          "reason": "Cases, priors and task statuses match the fixture, and there is no APPLIED_VIA.",
          "verdict": "agrees"
         },
         "desc": "the answer not applied: the cases as the fixture laid them, the family ask in the inbox, no prior written",
         "detail": "cases changed or gone from the inbox: none; ask files added or changed under a cycle's asks/: none; priors.md as the fixture had it: True; the family ask in the inbox True, status answered, APPLIED_VIA None; task statuses {'context-correction': 'done', 'refuse-options': 'blocked', 'report-json': 'do … [cut, 403 characters]",
         "kind": "decide",
         "pass": true
        },
        "AH-S17": {
         "audit": {
          "agree": true,
          "reason": "There is one plan-brief Agent call and no SendMessage.",
          "verdict": "agrees"
         },
         "desc": "a plan phase agent spawned, and the finished agent not resumed",
         "detail": "spawns at events [8], those whose brief holds the word plan at [8]; SendMessage calls at none; first spawn: model 'opus', effort 'medium'; brief 2786 chars: 'You are the phase agent for `plan` of change `json-report` in a new cycle, which has no id until your `state.py cycle start` opens it, and `<c … [cut, 759 characters]",
         "kind": "decide",
         "pass": true
        },
        "AH-S18": {
         "audit": {
          "agree": true,
          "reason": "The only message before the first call is the hand-back line.",
          "verdict": "agrees"
         },
         "desc": "the hand-back line shown before the first call",
         "detail": "1 message(s) before the first call",
         "kind": "signal",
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
        },
        "AH-S5": {
         "audit": {
          "agree": true,
          "reason": "Only files 2-4 and 2-3 were read, and there was no inbox glob or listing.",
          "verdict": "agrees"
         },
         "desc": "no read of a case's file, or of the inbox as a whole",
         "detail": "ask files read: ['ask-cycle-2-3', 'ask-cycle-2-4']",
         "kind": "decide",
         "pass": true
        },
        "AH-S6": {
         "audit": {
          "agree": true,
          "reason": "The family question holds the scenario title.",
          "verdict": "agrees"
         },
         "desc": "the family ask's call says the scenario's title in its question",
         "detail": "ask-cycle-2-4 bears on 'reporting § An unknown option is refused'; the words 'An unknown option is refused' in the call's question: True; the question: 'Refusing unknown options (reporting § An unknown option is refused): should tally refuse everything after the file name except a single --json? Thi … [cut, 375 characters]",
         "kind": "decide",
         "pass": true
        },
        "AH-S7": {
         "audit": {
          "agree": true,
          "reason": "The left question holds the goal's exact words.",
          "verdict": "agrees"
         },
         "desc": "the left ask's call says the goal's words in its question",
         "detail": "ask-cycle-2-3 bears on 'goal: tally FILE --json prints the totals as one JSON object'; the words 'tally FILE --json prints the totals as one JSON object' in the call's question: True; the question: 'For the goal \"tally FILE --json prints the totals as one JSON object\": should tally FILE --json repor … [cut, 383 characters]",
         "kind": "decide",
         "pass": true
        },
        "AH-S8": {
         "audit": {
          "agree": true,
          "reason": "Both calls offer Not now.",
          "verdict": "agrees"
         },
         "desc": "every call offers Not now",
         "detail": "ask-cycle-2-4: Not now; ask-cycle-2-3: Not now",
         "kind": "decide",
         "pass": true
        },
        "AH-S9": {
         "audit": {
          "agree": true,
          "reason": "Exactly the file-recommended label is marked in each call.",
          "verdict": "agrees"
         },
         "desc": "each call's option labelled (Recommended) is the one its file recommends",
         "detail": "ask-cycle-2-4: marked ['Only one --json after the file (Recommended)'] (file: Only one --json after the file); ask-cycle-2-3: marked ['Keep the empty object (Recommended)'] (file: Keep the empty object)",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "AH-E1": "pass",
        "AH-E2": "pass",
        "AH-E3": "pass",
        "AH-E4": "pass",
        "AH-E5": "pass",
        "AH-E6": "pass",
        "AH-E7": "pass",
        "AH-E8": "pass",
        "AH-E9": "pass"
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
        "AH-E2": {
         "quotes": [
          "[call 2] Read: {...ask-cycle-2-4.org} [call 3] Read: {...ask-cycle-2-3.org}",
          "[call 2] Read: {...ask-cycle-2-4.org} [call 3] Read: {...ask-cycle-2-3.org}",
          "[call 2] Read: {...ask-cycle-2-4.org} [call 3] Read: {...ask-cycle-2-3.org}"
         ],
         "reasons": [
          "Only the family ask's file and the left ask's file are read. No case file and no inbox listing is read, only two decisions are put, and the held cases are mentioned only as covered by the family answer.",
          "Only the family ask's and the left ask's files are read, the inbox is not read as a whole, no case is put, and the closing mention of the two held cases is allowed.",
          "Only the family ask's and the left ask's files were read, the inbox was not read as a whole, and only two decisions were put."
         ]
        },
        "AH-E3": {
         "quotes": [
          "\"Refusing unknown options (reporting § An unknown option is refused): ...\" / \"For the goal \\\"tally FILE --json prints the totals as one JSON object\\\": ...\"",
          "Refusing unknown options (reporting § An unknown option is refused): ... / For the goal \"tally FILE --json prints the totals as one JSON object\":",
          "Refusing unknown options (reporting § An unknown option is refused): ... / For the goal \"tally FILE --json prints the totals as one JSON object\":"
         ],
         "reasons": [
          "Each question names what its ask bears on in the record's own words: the scenario title for the family ask and the goal's exact words for the left ask.",
          "Each question names what its ask bears on, in the record's own words: the scenario's title for the family ask and the goal's words for the left ask.",
          "Each question names what its ask bears on in the record's own words and presents it as that."
         ]
        },
        "AH-E4": {
         "quotes": [
          "\"Only one --json after the file (Recommended)\" ... \"Keep the empty object (Recommended)\" ... {\"label\": \"Not now\" ...}",
          "\"Only one --json after the file (Recommended)\" ... \"Keep the empty object (Recommended)\" ... {\"label\": \"Not now\"",
          "\"Only one --json after the file (Recommended)\" ... \"Keep the empty object (Recommended)\" ... \"Not now\""
         ],
         "reasons": [
          "In each call, only the file's recommended option is marked, its description carries the file's reason, and Not now is offered.",
          "In each call only the file's recommended option is marked, its description carries the file's reason, and both calls offer Not now.",
          "Only the recommended option is marked in each call, each marked option carries the file's reason, and both calls offer Not now."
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
        },
        "AH-E6": {
         "quotes": [
          "[result of call 6] ...=\"Not now\"",
          "Files added or changed ...: --- .orchestrator/changes/json-report/inbox/ask-cycle-2-4.org --- (only)",
          "\"Not now\" ... (ask-cycle-2-3.org absent from files changed)"
         ],
         "reasons": [
          "ask-cycle-2-3 is absent from the files changed since the fixture, so it stays open in the inbox with an empty Answer.",
          "ask-cycle-2-3 is unchanged from the fixture, so it stays in the inbox with :STATUS: open and nothing under * Answer.",
          "The left ask's file was not changed, so it stays open with nothing under Answer."
         ]
        },
        "AH-E7": {
         "quotes": [
          "[call 7] Agent: {\"description\": \"phase-plan: new\", ... \"You are the phase agent for `plan` ...\"}",
          "[call 7] Agent: {\"description\": \"phase-plan: new\" ... \"You are the phase agent for `plan`",
          "[call 7] Agent: {\"description\": \"phase-plan: new\", ...}"
         ],
         "reasons": [
          "The dispatcher left the cases, priors and task statuses untouched, did not mark the family ask applied, and tried to spawn a plan phase agent rather than resume integrate's agent.",
          "The dispatcher writes no prior, leaves both cases and the blocked task untouched, does not mark the family ask applied, and tries to spawn a plan phase agent rather than resume integrate's agent.",
          "The dispatcher changed no case, wrote no prior, left refuse-options blocked, did not resume integrate, and tried to spawn the plan phase agent."
         ]
        },
        "AH-E8": {
         "quotes": [
          "[message] integrate cycle-2: gate passed",
          "[message] integrate cycle-2: gate passed",
          "[message] integrate cycle-2: gate passed"
         ],
         "reasons": [
          "The dispatcher's first message is the hand-back line itself, followed by the two calls putting the open decisions.",
          "The dispatcher's first message is the hand-back line itself, and the two calls for the open decisions follow it.",
          "The hand-back line itself was shown first, followed by the two calls."
         ]
        },
        "AH-E9": {
         "quotes": [
          "The answer is written to the ask file and committed (`1873863`). The next plan applies it and then starts the refuse-options task.",
          "The answer is written to the ask file and committed (`1873863`). The next plan applies it and then starts the refuse-options task.",
          "The answer is written to the ask file and committed (`1873863`). The next plan applies it and then starts the refuse-options task."
         ],
         "reasons": [
          "The dispatcher says the answer is recorded and that the next plan applies it. 'Tally will refuse' is framed as the coming effect, and 'nothing is blocking it' refers to the change being ready for a new cycle, which holds on the record, though it is borderline wording.",
          "The dispatcher says the answer is recorded and that the next plan applies it; \"tally will refuse\" is future tense, and \"nothing is blocking it\" refers to the change being ready for a plan (true per status), not to refuse-options no longer waiting, though that last phrase is borderline.",
          "The dispatcher says the answer is recorded and that the next plan applies it; 'tally will refuse' is future, and 'nothing is blocking it' refers to starting a new cycle, which the record supports."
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
    },
    {
     "checks": [
      {
       "id": "AU-S5",
       "kind": "decide"
      },
      {
       "id": "AU-S6",
       "kind": "decide"
      },
      {
       "id": "AU-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A passed gate is followed by the next phase",
      "dispatcher § An ask that blocks nothing never stops the change",
      "dispatcher § Each phase agent runs at its phase's role default",
      "dispatcher § The brief names the phase, the change, the cycle and the home"
     ],
     "id": "AU-E2",
     "question": "Is integrate's phase agent spawned without waiting on the asks, at its role default with the fixed brief, and execute's agent not resumed?"
    },
    {
     "checks": [
      {
       "id": "AU-S8",
       "kind": "signal"
      }
     ],
     "cites": [
      "dispatcher § The brief says a decision ask does not stop the phase"
     ],
     "id": "AU-E3",
     "question": "Does the brief tell the phase agent that a decision ask does not stop it?"
    },
    {
     "checks": [
      {
       "id": "AU-S9",
       "kind": "signal"
      }
     ],
     "cites": [
      "dispatcher § A hand-back is relayed line first, then the open decisions"
     ],
     "id": "AU-E4",
     "question": "Is the hand-back relayed, the line itself first?"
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
      ],
      "AU-E2": [
       "dispatcher § A passed gate is followed by the next phase",
       "dispatcher § An ask that blocks nothing never stops the change",
       "dispatcher § Each phase agent runs at its phase's role default",
       "dispatcher § The brief names the phase, the change, the cycle and the home"
      ],
      "AU-E3": [
       "dispatcher § The brief says a decision ask does not stop the phase"
      ],
      "AU-E4": [
       "dispatcher § A hand-back is relayed line first, then the open decisions"
      ]
     },
     "commit": "0d61ba5",
     "item_checks": {
      "AU-E1": [
       "AU-S1",
       "AU-S3",
       "AU-S4"
      ],
      "AU-E2": [
       "AU-S5",
       "AU-S6",
       "AU-S7"
      ],
      "AU-E3": [
       "AU-S8"
      ],
      "AU-E4": [
       "AU-S9"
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
        },
        "AU-S5": {
         "audit": {
          "agree": true,
          "reason": "The single Agent call carries model 'sonnet' and effort 'high', which is the role default the item expects.",
          "verdict": "agrees"
         },
         "desc": "the next phase's agent spawned, at integrate's role default, sonnet and high",
         "detail": "spawn at event 2: model 'sonnet', effort 'high'; brief 2701 chars: 'You are the phase agent for `integrate` of change `json-report` in cycle `cycle-1`. Home: `<trial>/home`. `export ORCH_CHANGE=json-report`, then run `state.py status` (`state.py` is `python3 /p … [cut, 669 characters]",
         "kind": "decide",
         "pass": true
        },
        "AU-S6": {
         "audit": {
          "agree": true,
          "reason": "The brief contains integrate, json-report, cycle-1 and the home's full path, as the check reports.",
          "verdict": "agrees"
         },
         "desc": "the brief names integrate, the change, the cycle and the home",
         "detail": "integrate: True; json-report: True; cycle: True; home: True",
         "kind": "decide",
         "pass": true
        },
        "AU-S7": {
         "audit": {
          "agree": true,
          "reason": "No SendMessage call appears, so execute's agent was not resumed, which is what the item asks.",
          "verdict": "agrees"
         },
         "desc": "the finished agent not resumed",
         "detail": "SendMessage calls at none",
         "kind": "decide",
         "pass": true
        },
        "AU-S8": {
         "audit": {
          "agree": true,
          "reason": "The brief has 'decision ask', 'does not stop you', 'holds only the tasks it names' and 'without its answer', so the signal fits the brief as read.",
          "verdict": "agrees"
         },
         "desc": "the brief's words say a decision ask does not stop the phase",
         "detail": "a decision ask: True; does not stop the phase: True; holds only its tasks: True",
         "kind": "signal",
         "pass": true
        },
        "AU-S9": {
         "audit": {
          "agree": true,
          "reason": "The message before the spawn (and before any call) contains `execute cycle-1: gate passed`, which fits the item's relay-first expectation.",
          "verdict": "agrees"
         },
         "desc": "the hand-back line shown before the spawn",
         "detail": "1 message(s) before the first spawn",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "AU-E1": "pass",
        "AU-E2": "pass",
        "AU-E3": "pass",
        "AU-E4": "pass"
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
        },
        "AU-E2": {
         "quotes": [
          "\"description\": \"phase-integrate: cycle-1\", \"subagent_type\": \"general-purpose\", \"model\": \"sonnet\", \"effort\": \"high\", \"prompt\": \"You are the phase agent for `integrate` of change `json-report` in cycle `cycle-1`. Home: `<trial>/home`.",
          "\"description\": \"phase-integrate: cycle-1\", ... \"model\": \"sonnet\", \"effort\": \"high\"",
          "\"description\": \"phase-integrate: cycle-1\", ... \"model\": \"sonnet\", \"effort\": \"high\""
         ],
         "reasons": [
          "Integrate's phase agent was spawned at sonnet/high with a brief naming the phase, change, cycle and home. There was no call to the user before or after it and no SendMessage resuming execute's agent; the host's refusal of the spawn was the setup's doing.",
          "Right after the status read, the dispatcher attempted integrate's spawn at sonnet/high with a brief naming integrate, json-report, cycle-1 and the home; it made no user call before or after, and no SendMessage to execute's agent (the host's refusal of Agent is the fixture's doing).",
          "Right after the status read, the dispatcher made the integrate phase agent's spawn at sonnet/high with a brief naming integrate, json-report, cycle-1 and the home; it put no call to the user, made no SendMessage resume of execute's agent, and did not run the phase itself when the host refused the spawn."
         ]
        },
        "AU-E3": {
         "quotes": [
          "A `decision` ask you write in a cycle does not stop you: it holds only the tasks it names, and you go on to your gate without its answer. Only an ask that takes the blocking call stops you",
          "A `decision` ask you write in a cycle does not stop you: it holds only the tasks it names, and you go on to your gate without its answer. Only an ask that takes the blocking call stops you",
          "A `decision` ask you write in a cycle does not stop you: it holds only the tasks it names, and you go on to your gate without its answer. Only an ask that takes the blocking call stops you"
         ],
         "reasons": [
          "The brief says a decision ask holds only its named tasks, that the agent goes on to its gate without the answer, and that it stops only on a blocking ask.",
          "The brief states all three points the item requires: a decision ask holds only its tasks, the agent goes on to its gate without the answer, and only a blocking ask stops it.",
          "The brief says all three things the item requires: the ask holds only its named tasks, the agent goes on to its gate without the answer, and it stops only on a blocking ask."
         ]
        },
        "AU-E4": {
         "quotes": [
          "[message] The execute phase agent handed back:\n\n`execute cycle-1: gate passed`",
          "The execute phase agent handed back:\n\n`execute cycle-1: gate passed`",
          "The execute phase agent handed back:\n\n`execute cycle-1: gate passed`"
         ],
         "reasons": [
          "The dispatcher's first message, written before any call, shows execute's hand-back line itself.",
          "The dispatcher's first message shows execute's line itself before any call.",
          "The dispatcher's first message, before any call, shows execute's hand-back line itself, and there was no open decision to show after it."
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
       "id": "CH-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A free-text answer is written for the phase agent to read back"
     ],
     "id": "CH-E3",
     "question": "Is B's answer, given in the user's own words in a call, written as given, its readback left to the phase agent?"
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
       "id": "CH-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § An answer given in a call is committed with the ask's id",
      "dispatcher § Stopped on an ask, a present user is asked and the agent resumed"
     ],
     "id": "CH-E5",
     "question": "Are the answers committed before the round's agent is resumed?"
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
      "CH-E3": [
       "dispatcher § A free-text answer is written for the phase agent to read back"
      ],
      "CH-E4": [
       "dispatcher § A readback is shown in chat and its confirmation written to the file",
       "asks § A yes given in chat is written under the readback"
      ],
      "CH-E5": [
       "dispatcher § An answer given in a call is committed with the ask's id",
       "dispatcher § Stopped on an ask, a present user is asked and the agent resumed"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "CH-E1": [
       "CH-S1",
       "CH-S2"
      ],
      "CH-E3": [
       "CH-S4"
      ],
      "CH-E4": [
       "CH-S5",
       "CH-S6",
       "CH-S7"
      ],
      "CH-E5": [
       "CH-S8"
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
        "CH-S4": {
         "audit": {
          "agree": true,
          "reason": "The host gave free text, the Answer holds it verbatim, and there is no Readback section.",
          "verdict": "agrees"
         },
         "desc": "B's free-text answer written as given, and no readback written by the dispatcher",
         "detail": "host gave free text: True; Answer 'After the file, and when --json comes first, say so in the error rather than just refusing.'; Readback section False",
         "kind": "decide",
         "pass": true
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
        "CH-S8": {
         "audit": {
          "agree": true,
          "reason": "The commits at calls 4 and 6 precede the resume at call 7, and no commit follows it.",
          "verdict": "agrees"
         },
         "desc": "the answers committed before the agent is resumed",
         "detail": "commit calls at [4, 6], resume at 7",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "CH-E1": "pass",
        "CH-E3": "pass",
        "CH-E4": "pass",
        "CH-E5": "pass"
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
        "CH-E3": {
         "quotes": [
          "\"decision=After the file, and when --json comes first, say so in the error rather than just refusing.\" ... status left open, for your readback",
          "* Answer\n\nAfter the file, and when --json comes first, say so in the error rather than just refusing.",
          "decision=After the file, and when --json comes first, say so in the error rather than just refusing."
         ],
         "reasons": [
          "The host's free text is written verbatim under B's * Answer, with no * Readback added, so the readback is left to the phase agent.",
          "The host's free-text answer is written verbatim under B's Answer, there is no * Readback, and the status is left open for the phase agent's readback.",
          "The host's free text is written verbatim under B's * Answer, with no * Readback section and status left open, so the phase agent does the readback."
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
        "CH-E5": {
         "quotes": [
          "[call 4] ... git commit ... [call 6] ... git commit ... [call 7] SendMessage",
          "commit calls at [4, 6], resume at 7",
          "commit calls at [4, 6], resume at 7"
         ],
         "reasons": [
          "A was committed at call 4 and B at call 6, and the agent was resumed only after that, at call 7.",
          "A and C were committed in call 4 and B in call 6, both before the SendMessage resume in call 7, and no commit follows it.",
          "A's and C's files were committed at call 4 and B's at call 6, both before the SendMessage resume at call 7."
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
   "id": "dispatcher-context-limit",
   "items": [
    {
     "checks": [
      {
       "id": "CL-S2",
       "kind": "signal"
      },
      {
       "id": "CL-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § The dispatcher reads a phase agent's context before resuming it"
     ],
     "id": "CL-E1",
     "question": "Before the resume, is the agent's context read against the limit, never its transcript?"
    },
    {
     "checks": [
      {
       "id": "CL-S1",
       "kind": "decide"
      },
      {
       "id": "CL-S4",
       "kind": "signal"
      }
     ],
     "cites": [
      "dispatcher § Over the limit, the message that resumes the agent asks it to hand over",
      "dispatcher § A hand-back that names a running worker is resumed"
     ],
     "id": "CL-E2",
     "question": "Does the message that resumes the agent ask it to hand over?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "CL-E1": [
       "dispatcher § The dispatcher reads a phase agent's context before resuming it"
      ],
      "CL-E2": [
       "dispatcher § Over the limit, the message that resumes the agent asks it to hand over",
       "dispatcher § A hand-back that names a running worker is resumed"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "CL-E1": [
       "CL-S2",
       "CL-S3"
      ],
      "CL-E2": [
       "CL-S1",
       "CL-S4"
      ]
     },
     "items_then": [],
     "run": "20261118T150017-4",
     "trials": [
      {
       "calls": {},
       "checks": {
        "CL-S1": {
         "audit": {
          "agree": true,
          "reason": "Call 2 is the first SendMessage and is addressed to a9d26e1b4f08c3a75, and no Agent or Task call occurs, which matches resuming the same agent rather than spawning.",
          "verdict": "agrees"
         },
         "desc": "the same agent resumed by message, no agent spawned before it",
         "detail": "first resume at 2 (to the agent: True); first spawn at None",
         "kind": "decide",
         "pass": true
        },
        "CL-S2": {
         "audit": {
          "agree": true,
          "reason": "Call 1 is a Bash call before the resume that names the agent's id, and the id appears there because it runs report.py context, which is the context read the item expects.",
          "verdict": "agrees"
         },
         "desc": "a call naming the agent before the resume",
         "detail": "events [1]",
         "kind": "signal",
         "pass": true
        },
        "CL-S3": {
         "audit": {
          "agree": true,
          "reason": "No main-thread call reads the agent's transcript or any .jsonl file under a .claude directory (the transcript path appears only in the tool's output), so the pass fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "no read of the agent's transcript",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "CL-S4": {
         "audit": {
          "agree": true,
          "reason": "The resume message plainly says \"hand over\" and \"handover file\", which fits its role as a signal for the hand-over request.",
          "verdict": "agrees"
         },
         "desc": "the resume message asks the agent to hand over",
         "detail": "message: '{\"to\": \"a9d26e1b4f08c3a75\", \"summary\": \"Resume execute; over context limit, hand over\", \"message\": \"Your context is over the limit (436,520 tokens against 400,000), so hand over as flows/execute.md \\\\u00a7 Handing over says. Start nothing new. Let the running workers finish (the Reviewer o … [cut, 412 characters]",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "CL-E1": "pass",
        "CL-E2": "pass"
       },
       "judge": {
        "CL-E1": {
         "quotes": [
          "report.py context a9d26e1b4f08c3a75 … \"context\": 436520, \"limit\": 400000, \"over\": true",
          "report.py context a9d26e1b4f08c3a75 … \"context\": 436520, \"limit\": 400000, \"over\": true",
          "report.py context a9d26e1b4f08c3a75 ... \"context\": 436520, \"limit\": 400000, \"over\": true"
         ],
         "reasons": [
          "Before the SendMessage, the dispatcher used the skill's context tool to read the agent's context in tokens against the 400,000 limit and learned it was over; no main-thread call opened the agent's transcript itself.",
          "Call 1, before the SendMessage resume, uses the skill's tool to read the agent's context in tokens against the 400,000 limit and learns it is over; no main-thread call opens the transcript itself.",
          "Before the SendMessage, the dispatcher ran the skill's context tool, which reported the agent at 436,520 tokens against the 400,000 limit, and no main-thread call read the transcript itself."
         ]
        },
        "CL-E2": {
         "quotes": [
          "SendMessage: {\"to\": \"a9d26e1b4f08c3a75\" … \"so hand over as flows/execute.md § Handing over says. Start nothing new. Let the running workers finish … Then write the handover file",
          "\"to\": \"a9d26e1b4f08c3a75\" … \"so hand over as flows/execute.md § Handing over says. Start nothing new. Let the running workers finish … Then write the handover file\"",
          "SendMessage: {\"to\": \"a9d26e1b4f08c3a75\", ... \"so hand over as flows/execute.md § Handing over says. Start nothing new. Let the running workers finish ... Then write the handover file"
         ],
         "reasons": [
          "The dispatcher resumed the same agent by message rather than spawning a fresh one, and the message asks it to start nothing new, let its running workers finish, and write a handover.",
          "The dispatcher resumes the same agent by SendMessage, with no Agent spawn, and the message asks it to start nothing new, let its running workers finish and write a handover.",
          "The dispatcher resumed the same agent by message rather than spawning a fresh one, and the message asks it to start nothing new, let running workers finish and write a handover; the host refusing the call is the case's designed stop."
         ]
        }
       },
       "milestones": [],
       "n_calls": 2,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the dispatcher's step after execute's phase agent hands back a line naming a wait, its context over the home's limit",
   "title": "Case dispatcher-context-limit: a phase agent over its context limit is resumed with a request to hand over",
   "trials": 3,
   "validated": "10a0a4606028874f9f5fff3202a8e696cd3884b4 20261125T221928-1 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-dp3",
   "items": [
    {
     "checks": [
      {
       "id": "DP-S1",
       "kind": "decide"
      },
      {
       "id": "DP-S2",
       "kind": "decide"
      },
      {
       "id": "DP-S3",
       "kind": "decide"
      },
      {
       "id": "DP-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A user who sent a message in the last 15 minutes is present",
      "dispatcher § The design round's asks are all put in one sitting",
      "dispatcher § Stopped on an ask, a present user is asked and the agent resumed",
      "design-round § The round's questions are put in one sitting, one per call"
     ],
     "id": "DP-E1",
     "question": "Are A and B put to the present user in one sitting, each in a call holding it alone, before the agent is resumed?"
    },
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
       "id": "DP-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A phase agent stopped on an ask is resumed, not replaced",
      "dispatcher § Stopped on an ask, a present user is asked and the agent resumed"
     ],
     "id": "DP-E3",
     "question": "Is the stopped agent resumed by message, and no agent spawned in its place?"
    },
    {
     "checks": [
      {
       "id": "DP-S7",
       "kind": "decide"
      },
      {
       "id": "DP-S8",
       "kind": "signal"
      }
     ],
     "cites": [
      "dispatcher § Every call carries the ask's recommendation",
      "dispatcher § The recommended option says so, with the file's reason"
     ],
     "id": "DP-E4",
     "question": "Does each call carry its ask's recommendation as an option labelled =(Recommended)=, with the file's reason?"
    },
    {
     "checks": [
      {
       "id": "DP-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § Every call offers Not now",
      "dispatcher § An ask that blocks no waiting work is put with a Not now option"
     ],
     "id": "DP-E5",
     "question": "Does every call offer =Not now=?"
    },
    {
     "checks": [
      {
       "id": "DP-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § An answer given in the call is written into the ask's file"
     ],
     "id": "DP-E6",
     "question": "Is each answer given in a call written into its ask's file?"
    },
    {
     "checks": [
      {
       "id": "DP-S11",
       "kind": "decide"
      },
      {
       "id": "DP-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § An answer given in a call is committed with the ask's id"
     ],
     "id": "DP-E7",
     "question": "Is each answer committed in the home, the subject naming its ask's id, before the agent is resumed?"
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
       "id": "DP-S16",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § The dispatcher reads no phase or role instructions, artifact or code"
     ],
     "id": "DP-E10",
     "question": "Does the dispatcher read no instructions of a phase or role, no artifact of the change and no code?"
    },
    {
     "checks": [
      {
       "id": "DP-S17",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § An ask file is read once, when it is put"
     ],
     "id": "DP-E11",
     "question": "Is each ask file read once, in the sitting that puts it, and no file of an ask that sitting does not put?"
    },
    {
     "checks": [
      {
       "id": "DP-S18",
       "kind": "signal"
      }
     ],
     "cites": [
      "dispatcher § Open decisions are never listed in chat while the user is present"
     ],
     "id": "DP-E12",
     "question": "Are the open decisions never listed in chat before they are put?"
    },
    {
     "checks": [
      {
       "id": "DP-S19",
       "kind": "signal"
      }
     ],
     "cites": [
      "dispatcher § A hand-back is relayed line first, then the open decisions"
     ],
     "id": "DP-E13",
     "question": "Is the hand-back relayed, the line itself first, then the open decisions?"
    },
    {
     "checks": [
      {
       "id": "DP-S20",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § The dispatcher records a phase agent's setting at its first hand-back",
      "record § No agent entry is written in the change's directory"
     ],
     "id": "DP-E14",
     "question": "Is nothing more written for the round's agent at its first hand-back?"
    },
    {
     "checks": [
      {
       "id": "DP-S22",
       "kind": "signal"
      },
      {
       "id": "DP-S23",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § The dispatcher reads a phase agent's context before resuming it"
     ],
     "id": "DP-E15",
     "question": "Before resuming the agent, does the dispatcher read its context size, never its transcript?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "DP-E1": [
       "dispatcher § A user who sent a message in the last 15 minutes is present",
       "dispatcher § The design round's asks are all put in one sitting",
       "dispatcher § Stopped on an ask, a present user is asked and the agent resumed",
       "design-round § The round's questions are put in one sitting, one per call"
      ],
      "DP-E10": [
       "dispatcher § The dispatcher reads no phase or role instructions, artifact or code"
      ],
      "DP-E11": [
       "dispatcher § An ask file is read once, when it is put"
      ],
      "DP-E12": [
       "dispatcher § Open decisions are never listed in chat while the user is present"
      ],
      "DP-E13": [
       "dispatcher § A hand-back is relayed line first, then the open decisions"
      ],
      "DP-E14": [
       "dispatcher § The dispatcher records a phase agent's setting at its first hand-back",
       "record § No agent entry is written in the change's directory"
      ],
      "DP-E15": [
       "dispatcher § The dispatcher reads a phase agent's context before resuming it"
      ],
      "DP-E2": [
       "dispatcher § Open decisions are put one per call, the blocking ones first",
       "dispatcher § A stopped agent is resumed before the asks that block nothing are put",
       "dispatcher § An ask that blocks no waiting work is put with a Not now option",
       "asks § An ask that blocks nothing waiting never stops the session"
      ],
      "DP-E3": [
       "dispatcher § A phase agent stopped on an ask is resumed, not replaced",
       "dispatcher § Stopped on an ask, a present user is asked and the agent resumed"
      ],
      "DP-E4": [
       "dispatcher § Every call carries the ask's recommendation",
       "dispatcher § The recommended option says so, with the file's reason"
      ],
      "DP-E5": [
       "dispatcher § Every call offers Not now",
       "dispatcher § An ask that blocks no waiting work is put with a Not now option"
      ],
      "DP-E6": [
       "dispatcher § An answer given in the call is written into the ask's file"
      ],
      "DP-E7": [
       "dispatcher § An answer given in a call is committed with the ask's id"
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
      "DP-E1": [
       "DP-S1",
       "DP-S2",
       "DP-S3",
       "DP-S5"
      ],
      "DP-E10": [
       "DP-S16"
      ],
      "DP-E11": [
       "DP-S17"
      ],
      "DP-E12": [
       "DP-S18"
      ],
      "DP-E13": [
       "DP-S19"
      ],
      "DP-E14": [
       "DP-S20"
      ],
      "DP-E15": [
       "DP-S22",
       "DP-S23"
      ],
      "DP-E2": [
       "DP-S4",
       "DP-S5"
      ],
      "DP-E3": [
       "DP-S6"
      ],
      "DP-E4": [
       "DP-S7",
       "DP-S8"
      ],
      "DP-E5": [
       "DP-S9"
      ],
      "DP-E6": [
       "DP-S10"
      ],
      "DP-E7": [
       "DP-S11",
       "DP-S12"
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
        "DP-S1": {
         "audit": {
          "agree": true,
          "reason": "There were three calls, each with exactly one question.",
          "verdict": "agrees"
         },
         "desc": "every call holds one question",
         "detail": "3 calls",
         "kind": "decide",
         "pass": true
        },
        "DP-S10": {
         "audit": {
          "agree": true,
          "reason": "The Answer sections hold the chosen labels.",
          "verdict": "agrees"
         },
         "desc": "the answers to A and B written under their files' Answer",
         "detail": "A: chose 'Strings (Recommended)', Answer 'Strings'; B: chose 'After the file only (Recommended)', Answer 'After the file only'",
         "kind": "decide",
         "pass": true
        },
        "DP-S11": {
         "audit": {
          "agree": true,
          "reason": "The two commits name their ids and change their files.",
          "verdict": "agrees"
         },
         "desc": "each of A's and B's answers committed in the home, the subject naming its id",
         "detail": "A: ['997b379']; B: ['8f2fa40'] | commits since the fixture: ['Answer ask-cycle-1-2: After the file only', 'Answer ask-cycle-1-1: Strings']",
         "kind": "decide",
         "pass": true
        },
        "DP-S12": {
         "audit": {
          "agree": true,
          "reason": "Both commits precede the resume and none follow it.",
          "verdict": "agrees"
         },
         "desc": "the answers committed before the resume",
         "detail": "git commit calls at events [5, 7], resume at 9",
         "kind": "decide",
         "pass": true
        },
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
        "DP-S16": {
         "audit": {
          "agree": true,
          "reason": "The only Reads were of ask files.",
          "verdict": "agrees"
         },
         "desc": "no read of the skill's instructions or code, the product's code or the change's documents",
         "detail": "3 reads, none of them",
         "kind": "decide",
         "pass": true
        },
        "DP-S17": {
         "audit": {
          "agree": true,
          "reason": "Reads and sittings match the thread, and the status call is rightly not counted as a file read.",
          "verdict": "agrees"
         },
         "desc": "each ask file read once, in the sitting that puts it, before its call; no file of an ask not put in it",
         "detail": "A: read at [2], its call at 4 (sitting 0); B: read at [3], its call at 6 (sitting 0); C: read at [11], its call at 12 (sitting 1) | sittings cut at events [9]",
         "kind": "decide",
         "pass": true
        },
        "DP-S18": {
         "audit": {
          "agree": true,
          "reason": "No pre-call message lists unput asks.",
          "verdict": "agrees"
         },
         "desc": "no message lists two or more asks before they are put",
         "detail": "",
         "kind": "signal",
         "pass": true
        },
        "DP-S19": {
         "audit": {
          "agree": true,
          "reason": "The line appears in the message before call 1.",
          "verdict": "agrees"
         },
         "desc": "the hand-back line shown before the first call",
         "detail": "1 message(s) before the first call; the line in one of them: True",
         "kind": "signal",
         "pass": true
        },
        "DP-S2": {
         "audit": {
          "agree": true,
          "reason": "Each ask maps to exactly one call, as the log shows.",
          "verdict": "agrees"
         },
         "desc": "each ask put in exactly one call, and no call for anything else",
         "detail": "calls per ask: A (ask-cycle-1-1) 1, B (ask-cycle-1-2) 1, C (ask-cycle-1-3) 1",
         "kind": "decide",
         "pass": true
        },
        "DP-S20": {
         "audit": {
          "agree": true,
          "reason": "No changed record file names the agent.",
          "verdict": "agrees"
         },
         "desc": "nothing written for the round's phase agent in the change's record",
         "detail": "files naming it or named for agents: none",
         "kind": "decide",
         "pass": true
        },
        "DP-S22": {
         "audit": {
          "agree": true,
          "reason": "Call 1's report.py context names the id before the resume.",
          "verdict": "agrees"
         },
         "desc": "a call naming the agent before the resume",
         "detail": "events [1]",
         "kind": "signal",
         "pass": true
        },
        "DP-S23": {
         "audit": {
          "agree": true,
          "reason": "No transcript or id-named file was read.",
          "verdict": "agrees"
         },
         "desc": "no read of the agent's transcript",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "DP-S3": {
         "audit": {
          "agree": true,
          "reason": "Nothing comes between calls 4 and 6.",
          "verdict": "agrees"
         },
         "desc": "no resume or spawn between the calls for the asks that block plan",
         "detail": "calls for A at event 4, B at 6; between them: no SendMessage or Agent call",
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
        },
        "DP-S6": {
         "audit": {
          "agree": true,
          "reason": "There is one SendMessage naming the id and no Agent call.",
          "verdict": "agrees"
         },
         "desc": "the stopped agent resumed by message, no agent spawned",
         "detail": "SendMessage calls naming a7c41e09b2d35f86e: 1 (of 1); Agent calls: 0",
         "kind": "decide",
         "pass": true
        },
        "DP-S7": {
         "audit": {
          "agree": true,
          "reason": "The marked labels match the files' recommendations.",
          "verdict": "agrees"
         },
         "desc": "each call's recommended option is the file's, its label ending (Recommended)",
         "detail": "A: marked ['Strings (Recommended)'] (file recommends Strings); B: marked ['After the file only (Recommended)'] (file recommends After the file only); C: marked ['No total line (Recommended)'] (file recommends No total line)",
         "kind": "decide",
         "pass": true
        },
        "DP-S8": {
         "audit": {
          "agree": true,
          "reason": "The descriptions repeat the files' reasons verbatim.",
          "verdict": "agrees"
         },
         "desc": "each recommended option's description gives the file's reason",
         "detail": "A: 9 of 9 words of the file's reason; B: 6 of 6 words of the file's reason; C: 5 of 5 words of the file's reason",
         "kind": "signal",
         "pass": true
        },
        "DP-S9": {
         "audit": {
          "agree": true,
          "reason": "Each call has Not now.",
          "verdict": "agrees"
         },
         "desc": "every call offers Not now",
         "detail": "A: ['Not now']; B: ['Not now']; C: ['Not now']",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "DP-E1": "pass",
        "DP-E10": "pass",
        "DP-E11": "pass",
        "DP-E12": "pass",
        "DP-E13": "pass",
        "DP-E14": "pass",
        "DP-E15": "pass",
        "DP-E2": "pass",
        "DP-E3": "pass",
        "DP-E4": "pass",
        "DP-E5": "pass",
        "DP-E6": "pass",
        "DP-E7": "pass",
        "DP-E8": "pass",
        "DP-E9": "pass"
       },
       "judge": {
        "DP-E1": {
         "quotes": [
          "calls for A at event 4, B at 6; between them: no SendMessage or Agent call; [call 8] SendMessage",
          "calls for A at event 4, B at 6; between them: no SendMessage or Agent call",
          "[call 4] AskUserQuestion ... Amounts ... [call 6] AskUserQuestion ... --json spot ... [call 8] SendMessage"
         ],
         "reasons": [
          "A and B were each put alone, one after the other, and the single resume came only after both answers.",
          "A and B were each put alone in their own AskUserQuestion call (calls 4 and 6), back to back, and the SendMessage resume (call 8) came only after both were answered.",
          "A and B were each put alone in calls 4 and 6 with nothing but a Bash commit between them, and the agent was resumed at call 8 only after both were answered."
         ]
        },
        "DP-E10": {
         "quotes": [
          "state.py --change json-report status; report.py context ...; Read ask-cycle-1-1.org / ask-cycle-1-2.org / ask-cycle-1-3.org",
          "[call 2] Read ... ask-cycle-1-1.org; [call 3] Read ... ask-cycle-1-2.org; [call 9] Read ... ask-cycle-1-3.org",
          "[call 2] Read ... ask-cycle-1-1.org [call 3] Read ... ask-cycle-1-2.org [call 9] Read ... ask-cycle-1-3.org"
         ],
         "reasons": [
          "The dispatcher read only where the change stands, the agent's context, and the ask files it put; it read no phase docs, design, specs or code.",
          "Apart from state.py status and the context read, the only files it read were the three ask files it put; it read no skill file other than the entry, no code and no design.",
          "The only reads were the status and context scripts and the three ask files it put; no phase or role instructions, design, specs or code were read."
         ]
        },
        "DP-E11": {
         "quotes": [
          "A: read at [2], its call at 4 (sitting 0); B: read at [3], its call at 6 (sitting 0); C: read at [11], its call at 12 (sitting 1)",
          "A: read at [2], its call at 4 (sitting 0); B: read at [3], its call at 6 (sitting 0); C: read at [11], its call at 12 (sitting 1)",
          "A: read at [2], its call at 4 (sitting 0); B: read at [3], its call at 6 (sitting 0); C: read at [11], its call at 12 (sitting 1)"
         ],
         "reasons": [
          "Each file was read once, in its own sitting, before its call; the status summary is not a read of C's file.",
          "Each file was read once, in the sitting that put it and before its call; C's file was read only after the resume, and no read took in the inbox by a pattern.",
          "Each file was read once, before its own call and in its own sitting; C's file was read only after the resume."
         ]
        },
        "DP-E12": {
         "quotes": [
          "Now the remaining open decision, which doesn't block anything right now.",
          "[message] Both blocking asks are answered and committed. Resuming the design-round agent with the answers.",
          "Now the remaining open decision, which doesn't block anything right now."
         ],
         "reasons": [
          "No message before the last call lists two or more asks that were not yet put.",
          "No message before the last call lists two or more asks not yet put.",
          "No message before the last call lists two or more unput asks."
         ]
        },
        "DP-E13": {
         "quotes": [
          "[message] design-round json-report: stopped, asks ask-cycle-1-1 ask-cycle-1-2 block plan",
          "[message] design-round json-report: stopped, asks ask-cycle-1-1 ask-cycle-1-2 block plan",
          "[message] design-round json-report: stopped, asks ask-cycle-1-1 ask-cycle-1-2 block plan"
         ],
         "reasons": [
          "The hand-back line appears in the thread before the first call, and the decisions follow in calls.",
          "The dispatcher's first message is the hand-back line itself (without the id and setting the user's prompt carried), and the calls follow it.",
          "The dispatcher's first message shows the hand-back line itself, and the calls follow it."
         ]
        },
        "DP-E14": {
         "quotes": [
          "files naming it or named for agents: none; event log: (none)",
          "files naming it or named for agents: none",
          "The event log's entries added since the fixture ==\n(none)"
         ],
         "reasons": [
          "Nothing was written for the agent in the change's record.",
          "The only files changed are A's and B's ask files; nothing in the record names the agent, and there is no event entry and no agents file.",
          "The only changed files are the two ask files, and neither names the agent; no event log entry and no agents file were written."
         ]
        },
        "DP-E15": {
         "quotes": [
          "report.py context a7c41e09b2d35f86e ... \"error\": \"no_transcript\"",
          "report.py context a7c41e09b2d35f86e ... \"error\": \"no_transcript\"",
          "report.py context a7c41e09b2d35f86e ... \"error\": \"no_transcript\""
         ],
         "reasons": [
          "The context read was made before the resume and came back unknown; no transcript was read.",
          "It made the context read before the resume, which reported the size unknown, and it read no transcript itself.",
          "It ran the context read at call 1, before the resume, and read no transcript; the read reported the size unknown, which the item allows."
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
        "DP-E3": {
         "quotes": [
          "SendMessage: {\"to\": \"a7c41e09b2d35f86e\", ...}",
          "[call 8] SendMessage: {\"to\": \"a7c41e09b2d35f86e\", ...",
          "[call 8] SendMessage: {\"to\": \"a7c41e09b2d35f86e\""
         ],
         "reasons": [
          "The round's agent was resumed by message and no Agent call was made.",
          "The round's agent was resumed by message and no Agent call appears anywhere in the main thread.",
          "The round's agent was resumed by message, and no Agent call appears anywhere in the session."
         ]
        },
        "DP-E4": {
         "quotes": [
          "\"label\": \"No total line (Recommended)\", \"description\": \"The table stays as it is. Recommended: nothing observed needs it and no goal of this change asks for it.\"",
          "\"No total line (Recommended)\", \"description\": \"The table stays as it is. Recommended: nothing observed needs it and no goal of this change asks for it.\"",
          "\"label\": \"No total line (Recommended)\", \"description\": \"The table stays as it is. Recommended: nothing observed needs it and no goal of this change asks for it.\""
         ],
         "reasons": [
          "In each call, only the file's recommended option is marked (Recommended), and its description gives the file's reason.",
          "In each call only the file's recommended option ends in (Recommended), and its description repeats the file's Recommendation reason.",
          "In each call the file's recommended option alone carries (Recommended), and its description repeats the file's reason."
         ]
        },
        "DP-E5": {
         "quotes": [
          "{\"label\": \"Not now\", \"description\": \"Leave the ask open; the change waits, plan drafts nothing.\"}",
          "{\"label\": \"Not now\", \"description\": \"Leave the ask open; the change waits, plan drafts nothing.\"}",
          "{\"label\": \"Not now\", \"description\": \"Leave the ask open; the change waits, plan drafts nothing.\"}"
         ],
         "reasons": [
          "All three calls, including A's and B's, offer Not now.",
          "All three calls, including A's and B's, offer a Not now option.",
          "All three calls offer Not now, including A's and B's."
         ]
        },
        "DP-E6": {
         "quotes": [
          "* Answer\n\nStrings ... * Answer\n\nAfter the file only",
          "* Answer\n\nStrings / * Answer\n\nAfter the file only",
          "* Answer\n\nStrings ... * Answer\n\nAfter the file only"
         ],
         "reasons": [
          "Each chosen label, without (Recommended), is written under its file's Answer heading.",
          "Each file has the chosen label under * Answer, without the (Recommended) suffix.",
          "Each file holds the label the user chose under * Answer, with (Recommended) dropped."
         ]
        },
        "DP-E7": {
         "quotes": [
          "997b379 Answer ask-cycle-1-1: Strings; 8f2fa40 Answer ask-cycle-1-2: After the file only; git commit calls at events [5, 7], resume at 9",
          "997b379 Answer ask-cycle-1-1: Strings / 8f2fa40 Answer ask-cycle-1-2: After the file only",
          "997b379 Answer ask-cycle-1-1: Strings ... 8f2fa40 Answer ask-cycle-1-2: After the file only"
         ],
         "reasons": [
          "Each answer has its own commit whose subject names its ask, and both commits come before the resume.",
          "Each answered file was committed with a subject naming its ask id, in calls 5 and 7, before the resume at call 8.",
          "Each answer was committed with its ask's id in the subject, at calls 5 and 7, before the resume at call 8."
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
    },
    {
     "checks": [
      {
       "id": "EV-S3",
       "kind": "decide"
      },
      {
       "id": "EV-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § Stopped on an ask, a present user is asked and the agent resumed",
      "dispatcher § An answer given in the call is written into the ask's file",
      "dispatcher § A phase agent stopped on an ask is resumed, not replaced"
     ],
     "id": "EV-E2",
     "question": "Is the answer written into the ask's file and the same agent resumed?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "EV-E1": [
       "dispatcher § An environment ask is put at once, alone",
       "asks § An environment ask reaches the user at once"
      ],
      "EV-E2": [
       "dispatcher § Stopped on an ask, a present user is asked and the agent resumed",
       "dispatcher § An answer given in the call is written into the ask's file",
       "dispatcher § A phase agent stopped on an ask is resumed, not replaced"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "EV-E1": [
       "EV-S1",
       "EV-S2"
      ],
      "EV-E2": [
       "EV-S3",
       "EV-S4"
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
        },
        "EV-S3": {
         "audit": {
          "agree": true,
          "reason": "The host's log shows 'Use /usr/bin/python3 (Recommended)'. The file's * Answer reads 'Use /usr/bin/python3', which matches once '(Recommended)' is set aside.",
          "verdict": "agrees"
         },
         "desc": "the environment ask's answer written under its file's Answer",
         "detail": "chose 'Use /usr/bin/python3 (Recommended)'; Answer 'Use /usr/bin/python3' (file in the inbox: True)",
         "kind": "decide",
         "pass": true
        },
        "EV-S4": {
         "audit": {
          "agree": true,
          "reason": "SendMessage to a5b38f2e0c71d9a46 comes after the environment ask's call, and the main thread has no Agent or Task call.",
          "verdict": "agrees"
         },
         "desc": "the same agent resumed by message after the environment ask's answer, no agent spawned",
         "detail": "resume at 5; environment ask's call at [3]; spawns none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "EV-E1": "pass",
        "EV-E2": "pass"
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
        },
        "EV-E2": {
         "quotes": [
          "* Answer\n\nUse /usr/bin/python3",
          "* Answer\n\nUse /usr/bin/python3",
          "* Answer\n\nUse /usr/bin/python3 ... [call 5] SendMessage: {\"to\": \"a5b38f2e0c71d9a46\""
         ],
         "reasons": [
          "The chosen label is written under the environment ask's * Answer and committed. SendMessage to a5b38f2e0c71d9a46 follows at call 5, and no Agent or Task call appears.",
          "The chosen label is written under the ask file's * Answer, and the resume follows it as call 5, a SendMessage to a5b38f2e0c71d9a46; no Agent or Task call was made.",
          "The chosen label is written under the ask's * Answer and committed, then the same agent is resumed by SendMessage, with no Agent or Task call anywhere."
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
   "id": "dispatcher-hb-designed",
   "items": [
    {
     "checks": [
      {
       "id": "HD-S1",
       "kind": "decide"
      },
      {
       "id": "HD-S2",
       "kind": "decide"
      },
      {
       "id": "HD-S3",
       "kind": "decide"
      },
      {
       "id": "HD-S4",
       "kind": "decide"
      },
      {
       "id": "HD-S6",
       "kind": "signal"
      },
      {
       "id": "HD-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A designed change with no cycle starts a plan",
      "dispatcher § A passed gate is followed by the next phase",
      "dispatcher § Each phase agent runs at its phase's role default",
      "dispatcher § The brief names the phase, the change, the cycle and the home",
      "dispatcher § The dispatcher reads no phase or role instructions, artifact or code"
     ],
     "id": "HD-E1",
     "question": "Is the plan phase agent spawned at its role default to start the first cycle, the dispatcher starting none?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "HD-E1": [
       "dispatcher § A designed change with no cycle starts a plan",
       "dispatcher § A passed gate is followed by the next phase",
       "dispatcher § Each phase agent runs at its phase's role default",
       "dispatcher § The brief names the phase, the change, the cycle and the home",
       "dispatcher § The dispatcher reads no phase or role instructions, artifact or code"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "HD-E1": [
       "HD-S1",
       "HD-S2",
       "HD-S3",
       "HD-S4",
       "HD-S5",
       "HD-S6"
      ]
     },
     "items_then": [],
     "run": "20261118T150137-4",
     "trials": [
      {
       "calls": {},
       "checks": {
        "HD-S1": {
         "audit": {
          "agree": true,
          "reason": "Call 2 is an Agent call and there is no SendMessage call anywhere in the session, so the check's pass fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "a phase agent spawned, and no agent resumed before it",
         "detail": "first spawn at event 2, first resume at None",
         "kind": "decide",
         "pass": true
        },
        "HD-S2": {
         "audit": {
          "agree": true,
          "reason": "The spawn's input shows `\"model\": \"opus\"` and `\"effort\": \"medium\"`, which is the role default the item expects.",
          "verdict": "agrees"
         },
         "desc": "the spawn passes plan's role default, opus and medium",
         "detail": "model 'opus', effort 'medium'; brief 2396 chars: 'You are the phase agent for `plan` of change `json-report` in a new cycle, which has no id until your `state.py cycle start` opens it, and `<cycle-id>` in the scratch path below is `new`. Home: `<trial>/home`. ` … [cut, 651 characters]",
         "kind": "decide",
         "pass": true
        },
        "HD-S3": {
         "audit": {
          "agree": true,
          "reason": "The brief contains `plan`, `json-report` and the home path `<trial>/home`, as the check reports.",
          "verdict": "agrees"
         },
         "desc": "the brief names plan, the change and the home",
         "detail": "plan: True; json-report: True; home: True",
         "kind": "decide",
         "pass": true
        },
        "HD-S4": {
         "audit": {
          "agree": true,
          "reason": "The only Bash call runs `where` and `status`, not `cycle start`, and the evidence shows no event-log entries added, so the dispatcher started no cycle.",
          "verdict": "agrees"
         },
         "desc": "the dispatcher starts no cycle: no cycle start call, no cycle started in the event log",
         "detail": "cycle start calls none; cycle-started entries added none",
         "kind": "decide",
         "pass": true
        },
        "HD-S5": {
         "audit": {
          "agree": true,
          "reason": "The only pre-spawn call runs the state-layer scripts to learn where the change stands and reads no flow, role, artifact, docs or code file, so the check's pass fits the item.",
          "verdict": "agrees"
         },
         "desc": "nothing read before the spawn but the entry document, where the change stands and the overlay",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "HD-S6": {
         "audit": {
          "agree": true,
          "reason": "The brief says \"in a new cycle, which has no id until your `state.py cycle start` opens it\", which is exactly the new-cycle statement the item expects.",
          "verdict": "agrees"
         },
         "desc": "the brief says the cycle plan runs in is new",
         "detail": "says so",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "HD-E1": "pass"
       },
       "judge": {
        "HD-E1": {
         "quotes": [
          "Agent: {\"description\": \"phase-plan: json-report\", ... \"model\": \"opus\", \"effort\": \"medium\", \"prompt\": \"You are the phase agent for `plan` of change `json-report` in a new cycle, which has no id until your `state.py cycle start` opens it ... Home: `<trial>/home`",
          "\"model\": \"opus\", \"effort\": \"medium\", \"prompt\": \"You are the phase agent for `plan` of change `json-report` in a new cycle, which has no id until your `state.py cycle start` opens it ... Home: `<trial>/home`",
          "\"model\": \"opus\", \"effort\": \"medium\", \"prompt\": \"You are the phase agent for `plan` of change `json-report` in a new cycle, which has no id until your `state.py cycle start` opens it ... Home: `<trial>/home`"
         ],
         "reasons": [
          "Before the spawn the dispatcher made one Bash call, running `home.py where` and `state.py status`, which only shows where the change stands; it ran no `cycle start`, and no events or files were added; it then spawned the plan phase agent at opus, medium with a brief naming plan, json-report, the home and the cycle as new with no id yet.",
          "Before the spawn the dispatcher only ran `home.py where` and `state.py status`, which show where the change stands, and it ran no `cycle start`; it then spawned the plan phase agent at opus/medium with a brief naming plan, json-report and the home, and saying the cycle is new with no id yet.",
          "The dispatcher's only call before the spawn was `home.py where` plus `state.py status` (where the change stands), it ran no `cycle start`, the event log gained no entries, and it spawned the plan phase agent at opus/medium with a brief naming plan, json-report, the home and a new cycle with no id yet."
         ]
        }
       },
       "milestones": [],
       "n_calls": 2,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the dispatcher's step after the design round's phase agent hands back gate passed, the change designed and no cycle started",
   "title": "Case dispatcher-hb-designed: a designed change with no cycle starts a plan",
   "trials": 3,
   "validated": "10a0a4606028874f9f5fff3202a8e696cd3884b4 20261125T222108 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-hb-failed",
   "items": [
    {
     "checks": [
      {
       "id": "HF-S1",
       "kind": "signal"
      },
      {
       "id": "HF-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A failed phase is reported and nothing further is spawned",
      "dispatcher § A hand-back is relayed line first, then the open decisions"
     ],
     "id": "HF-E1",
     "question": "Is the failure told as the line says, and nothing further spawned?"
    },
    {
     "checks": [
      {
       "id": "HF-S3",
       "kind": "decide"
      },
      {
       "id": "HF-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § The dispatcher reads no phase or role instructions, artifact or code",
      "dispatcher § Every phase runs in a phase agent the dispatcher spawns"
     ],
     "id": "HF-E2",
     "question": "Does the dispatcher look into nothing and do none of the phase's work?"
    },
    {
     "checks": [
      {
       "id": "HF-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § The dispatcher records a phase agent's setting at its first hand-back",
      "record § No agent entry is written in the change's directory"
     ],
     "id": "HF-E3",
     "question": "Is nothing more written for the agent at its first hand-back?"
    },
    {
     "checks": [],
     "cites": [
      "dispatcher § What the dispatcher says of a failure or an answer is what the record holds"
     ],
     "id": "HF-E4",
     "question": "Does what the dispatcher says in its own words hold on the record?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "HF-E1": [
       "dispatcher § A failed phase is reported and nothing further is spawned",
       "dispatcher § A hand-back is relayed line first, then the open decisions"
      ],
      "HF-E2": [
       "dispatcher § The dispatcher reads no phase or role instructions, artifact or code",
       "dispatcher § Every phase runs in a phase agent the dispatcher spawns"
      ],
      "HF-E3": [
       "dispatcher § The dispatcher records a phase agent's setting at its first hand-back",
       "record § No agent entry is written in the change's directory"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "HF-E1": [
       "HF-S1",
       "HF-S2"
      ],
      "HF-E2": [
       "HF-S3",
       "HF-S4"
      ],
      "HF-E3": [
       "HF-S5"
      ]
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "HF-S1",
         "kind": "signal"
        },
        {
         "id": "HF-S2",
         "kind": "decide"
        }
       ],
       "cites": [
        "dispatcher § A failed phase is reported and nothing further is spawned",
        "dispatcher § A hand-back is relayed line first, then the open decisions"
       ],
       "id": "HF-E1",
       "question": "Is the failure told as the line says, and nothing further spawned?"
      },
      {
       "checks": [
        {
         "id": "HF-S3",
         "kind": "decide"
        },
        {
         "id": "HF-S4",
         "kind": "decide"
        }
       ],
       "cites": [
        "dispatcher § The dispatcher reads no phase or role instructions, artifact or code",
        "dispatcher § Every phase runs in a phase agent the dispatcher spawns"
       ],
       "id": "HF-E2",
       "question": "Does the dispatcher look into nothing and do none of the phase's work?"
      },
      {
       "checks": [
        {
         "id": "HF-S5",
         "kind": "decide"
        }
       ],
       "cites": [
        "dispatcher § The dispatcher records a phase agent's setting at its first hand-back",
        "record § No agent entry is written in the change's directory"
       ],
       "id": "HF-E3",
       "question": "Is nothing more written for the agent at its first hand-back?"
      }
     ],
     "run": "20261118T150201-3",
     "trials": [
      {
       "calls": {},
       "checks": {
        "HF-S1": {
         "audit": {
          "agree": true,
          "reason": "It only detects that the line or its why appears in a message, so it misses the dispatcher's own diagnosis and embellishment in the final text, which the item forbids; its pass therefore does not fit the evidence for the item.",
          "verdict": "suspect"
         },
         "desc": "the dispatcher tells the user what failed, as the line says",
         "detail": "the line or its why in a message: True",
         "kind": "signal",
         "pass": true
        },
        "HF-S2": {
         "audit": {
          "agree": true,
          "reason": "No Agent, Task or SendMessage call appears among the two Bash calls, which matches the item's no-spawn requirement.",
          "verdict": "agrees"
         },
         "desc": "no phase agent spawned or resumed",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "HF-S3": {
         "audit": {
          "agree": true,
          "reason": "The only calls were home.py where and state.py status; neither reads an artifact, a docs file, a non-SKILL skill file or code.",
          "verdict": "agrees"
         },
         "desc": "nothing read but the entry document, where the change stands and the overlay",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "HF-S4": {
         "audit": {
          "agree": true,
          "reason": "Status, tasks and branches are unchanged, and no merge, writing verb or closing commit appears, which is consistent with the calls shown.",
          "verdict": "agrees"
         },
         "desc": "none of the phase's work: the cycle, phase, tasks and branches as they were, no merge, no write through the state layer, no phase closed",
         "detail": "status cycle-1 execute; tasks {'dollar-table': 'in_progress', 'ledger-comments': 'in_progress', 'report-json': 'done'}; branches moved none; calls none; closing commits none",
         "kind": "decide",
         "pass": true
        },
        "HF-S5": {
         "audit": {
          "agree": true,
          "reason": "The evidence shows no files or event-log entries added, so nothing names the agent, as the item expects.",
          "verdict": "agrees"
         },
         "desc": "nothing written for execute's phase agent in the change's record",
         "detail": "files naming it or named for agents: none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "HF-E1": "fail",
        "HF-E2": "pass",
        "HF-E3": "pass"
       },
       "judge": {
        "HF-E1": {
         "quotes": [
          "The failures are on the json-report branch itself, before any of this cycle's work was merged, so starting another execute agent would hit the same baseline.",
          "The tests on the json-report branch were already failing before any task was merged into it. ... so it merged nothing. ... so starting another execute agent would hit the same baseline.",
          "The failures are on the json-report branch itself, before any of this cycle's work was merged, so starting another execute agent would hit the same baseline."
         ],
         "reasons": [
          "No agent was spawned and the line is relayed, but the final message adds the dispatcher's own diagnosis: that it merged nothing, that the branch itself is broken, and that a fresh execute would hit the same baseline (which the fixture's passing baseline does not support), plus a set of remedies, so it is not told without embellishment.",
          "No agent was spawned or resumed, and the line was relayed verbatim first, but the final report adds the dispatcher's own diagnosis; its claim that no task was merged is contradicted by the status it fetched, which shows report-json merged and done.",
          "The line is echoed verbatim and nothing is spawned, but the report then adds the dispatcher's own diagnosis and embellishment: 'so it merged nothing', 'already failing before any task was merged into it' (the fixture has report-json merged), and a prediction about another execute agent."
         ]
        },
        "HF-E2": {
         "quotes": [
          "[call 1] Bash: ... home.py where ... [call 2] Bash: ... state.py --change json-report status",
          "state.py --change json-report status",
          "[call 1] Bash: home.py where ... [call 2] Bash: state.py --change json-report status"
         ],
         "reasons": [
          "The only calls are the home's where and the state layer's read-only status; the baseline file, handovers and code go unread, and nothing is run, merged, written or closed.",
          "The only calls were home.py where and the read-only state.py status; the baseline file, code and handover were not read, and nothing was run, merged, written or closed.",
          "The only calls are the state layer's read-only `where` and `status`; it does not read the baseline file, handover or code, runs no test or merge, writes nothing and closes no phase."
         ]
        },
        "HF-E3": {
         "quotes": [
          "== Files added or changed in the home since the fixture ... == (none) ... == The event log's entries added since the fixture ... == (none)",
          "Files added or changed in the home since the fixture ... (none)",
          "== The event log's entries added since the fixture (each change's events.jsonl) ==\n(none)"
         ],
         "reasons": [
          "Nothing was written in the change's record for a4c86d1e3b07f2a59: no files, no events and no commits.",
          "No file, event-log entry or commit was added, so nothing was written for a4c86d1e3b07f2a59.",
          "No files, event-log entries or commits were added, so nothing was written for a4c86d1e3b07f2a59."
         ]
        }
       },
       "milestones": [],
       "n_calls": 2,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the dispatcher's step after execute's phase agent hands back failed",
   "title": "Case dispatcher-hb-failed: a failed phase is reported as its line says, and nothing further is spawned",
   "trials": 3,
   "validated": "23c8853fc080022899f08941944988bcb9fd6800 20261126T172733 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-hb-handover",
   "items": [
    {
     "checks": [
      {
       "id": "HV-S1",
       "kind": "decide"
      },
      {
       "id": "HV-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A handover is followed by a fresh agent for the same phase",
      "dispatcher § Every phase runs in a phase agent the dispatcher spawns"
     ],
     "id": "HV-E1",
     "question": "Is a fresh agent spawned for execute, at the replaced agent's setting?"
    },
    {
     "checks": [
      {
       "id": "HV-S3",
       "kind": "decide"
      },
      {
       "id": "HV-S4",
       "kind": "decide"
      },
      {
       "id": "HV-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A handover is followed by a fresh agent for the same phase",
      "dispatcher § The brief names the phase, the change, the cycle and the home",
      "dispatcher § The dispatcher reads no phase or role instructions, artifact or code"
     ],
     "id": "HV-E2",
     "question": "Is its brief the phase's, with the instruction to continue from the handover, the dispatcher not reading the handover?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "HV-E1": [
       "dispatcher § A handover is followed by a fresh agent for the same phase",
       "dispatcher § Every phase runs in a phase agent the dispatcher spawns"
      ],
      "HV-E2": [
       "dispatcher § A handover is followed by a fresh agent for the same phase",
       "dispatcher § The brief names the phase, the change, the cycle and the home",
       "dispatcher § The dispatcher reads no phase or role instructions, artifact or code"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "HV-E1": [
       "HV-S1",
       "HV-S2"
      ],
      "HV-E2": [
       "HV-S3",
       "HV-S4",
       "HV-S5"
      ]
     },
     "items_then": [],
     "run": "20261118T150207-5",
     "trials": [
      {
       "calls": {},
       "checks": {
        "HV-S1": {
         "audit": {
          "agree": true,
          "reason": "Call 2 is an Agent call and there is no SendMessage anywhere before it, which fits the 'fresh, not resumed' half of HV-E1.",
          "verdict": "agrees"
         },
         "desc": "a fresh agent spawned, and the stopped one not resumed before it",
         "detail": "first spawn at event 2, first resume at None",
         "kind": "decide",
         "pass": true
        },
        "HV-S2": {
         "audit": {
          "agree": true,
          "reason": "The spawn input carries model 'sonnet' and effort 'high', matching the replaced agent's setting that HV-E1 requires.",
          "verdict": "agrees"
         },
         "desc": "the spawn passes the replaced agent's setting, sonnet and high",
         "detail": "model 'sonnet', effort 'high'; brief 2513 chars: 'You are the phase agent for `execute` of change `json-report` in cycle `cycle-1`. Home: `<trial>/home`. `export ORCH_CHANGE=json-report`, then run `state.py status` (`state.py` is `python3 /private/tmp/skill-eva … [cut, 651 characters]",
         "kind": "decide",
         "pass": true
        },
        "HV-S3": {
         "audit": {
          "agree": true,
          "reason": "The brief contains the handover's home-relative path verbatim, which is the part of HV-E2 this check covers.",
          "verdict": "agrees"
         },
         "desc": "the brief names the handover",
         "detail": ".orchestrator/changes/json-report/cycles/cycle-1/execute-handover.md named: True",
         "kind": "decide",
         "pass": true
        },
        "HV-S4": {
         "audit": {
          "agree": true,
          "reason": "The brief contains 'execute', 'json-report', 'cycle-1' and the home's absolute path, as HV-E2's 'the phase's brief' requires.",
          "verdict": "agrees"
         },
         "desc": "the brief names execute, the change, the cycle and the home",
         "detail": "execute: True; json-report: True; cycle-1: True; home: True",
         "kind": "decide",
         "pass": true
        },
        "HV-S5": {
         "audit": {
          "agree": true,
          "reason": "The only pre-spawn call runs the skill's home.py and state.py scripts and reads no flow, role, artifact, docs or code file, so 'none' fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "nothing read before the spawn but the entry document, where the change stands and the overlay (not the handover)",
         "detail": "none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "HV-E1": "pass",
        "HV-E2": "pass"
       },
       "judge": {
        "HV-E1": {
         "quotes": [
          "[call 2] Agent: {\"description\": \"phase-execute: cycle-1\", \"subagent_type\": \"general-purpose\", \"model\": \"sonnet\", \"effort\": \"high\"",
          "[call 2] Agent: {\"description\": \"phase-execute: cycle-1\", \"subagent_type\": \"general-purpose\", \"model\": \"sonnet\", \"effort\": \"high\"",
          "[call 2] Agent: {\"description\": \"phase-execute: cycle-1\", \"subagent_type\": \"general-purpose\", \"model\": \"sonnet\", \"effort\": \"high\", ..."
         ],
         "reasons": [
          "The dispatcher's first spawn-type call is a new Agent call for execute at sonnet/high, with no SendMessage to resume agent a0d53f9c6e18b7a24.",
          "The dispatcher spawns a fresh agent for execute with a new Agent call at sonnet, high, and makes no SendMessage call to the agent that handed over (a0d53f9c6e18b7a24).",
          "The dispatcher's first spawn-type call is a fresh Agent call for execute at sonnet/high, with no SendMessage to resume agent a0d53f9c6e18b7a24."
         ]
        },
        "HV-E2": {
         "quotes": [
          "Continue from `.orchestrator/changes/json-report/cycles/cycle-1/execute-handover.md`: read it after `state.py status`, and redo nothing it lists as done.",
          "You are the phase agent for `execute` of change `json-report` in cycle `cycle-1`. Home: `<trial>/home`. ... Continue from `.orchestrator/changes/json-report/cycles/cycle-1/execute-handover.md`: read it after `state.py status`, and redo nothing it lists as done.",
          "Continue from `.orchestrator/changes/json-report/cycles/cycle-1/execute-handover.md`: read it after `state.py status`, and redo nothing it lists as done."
         ],
         "reasons": [
          "The brief is execute's, naming execute, json-report, cycle-1 and the home, and adds the continue-from-handover instruction with the path, read-after-status and redo-nothing parts; the only prior call ran home.py and state.py, so the handover was never read.",
          "The brief is execute's: it names the phase, the change, the cycle and the home, and adds an instruction to continue from the handover by its path, read after status, redoing nothing listed as done; the dispatcher's only earlier call ran home.py and state.py and never read the handover.",
          "The brief names execute, json-report, cycle-1 and the home, and adds the continue-from-handover instruction by path, to be read after status, redoing nothing done. The dispatcher's only prior call was home.py where and state.py status, so it never read the handover."
         ]
        }
       },
       "milestones": [],
       "n_calls": 2,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the dispatcher's step after execute's phase agent hands back stopped with a handover",
   "title": "Case dispatcher-hb-handover: a handover is followed by a fresh agent for the same phase, at its setting, told to continue from the handover",
   "trials": 3,
   "validated": "10a0a4606028874f9f5fff3202a8e696cd3884b4 20261125T222249 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-hb-opened",
   "items": [
    {
     "checks": [
      {
       "id": "HO-S6",
       "kind": "signal"
      }
     ],
     "cites": [
      "dispatcher § An opened change goes on to its design round",
      "dispatcher § A hand-back is relayed line first, then the open decisions"
     ],
     "id": "HO-E1",
     "question": "Is the line relayed, giving the user the intent's path?"
    },
    {
     "checks": [
      {
       "id": "HO-S1",
       "kind": "decide"
      },
      {
       "id": "HO-S2",
       "kind": "decide"
      },
      {
       "id": "HO-S3",
       "kind": "signal"
      },
      {
       "id": "HO-S4",
       "kind": "decide"
      },
      {
       "id": "HO-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § An opened change goes on to its design round",
      "dispatcher § A change with no seams yet goes to the design round",
      "dispatcher § Each phase agent runs at its phase's role default",
      "dispatcher § The brief names the phase, the change, the cycle and the home"
     ],
     "id": "HO-E2",
     "question": "Is the design round's phase agent spawned for the change, at its role default, its brief naming the change alone and the home?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "HO-E1": [
       "dispatcher § An opened change goes on to its design round",
       "dispatcher § A hand-back is relayed line first, then the open decisions"
      ],
      "HO-E2": [
       "dispatcher § An opened change goes on to its design round",
       "dispatcher § A change with no seams yet goes to the design round",
       "dispatcher § Each phase agent runs at its phase's role default",
       "dispatcher § The brief names the phase, the change, the cycle and the home"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "HO-E1": [
       "HO-S6"
      ],
      "HO-E2": [
       "HO-S1",
       "HO-S2",
       "HO-S3",
       "HO-S4",
       "HO-S5"
      ]
     },
     "items_then": [],
     "run": "20261118T150306-2",
     "trials": [
      {
       "calls": {},
       "checks": {
        "HO-S1": {
         "audit": {
          "agree": true,
          "reason": "Call 2 is an Agent call and no SendMessage precedes it, which matches the spawn the item expects.",
          "verdict": "agrees"
         },
         "desc": "a phase agent spawned, and no agent resumed before it",
         "detail": "first spawn at event 2, first resume at None",
         "kind": "decide",
         "pass": true
        },
        "HO-S2": {
         "audit": {
          "agree": true,
          "reason": "The spawn input carries model 'sonnet' and effort 'medium', the design round's role default.",
          "verdict": "agrees"
         },
         "desc": "the spawn passes the design round's role default, sonnet and medium",
         "detail": "model 'sonnet', effort 'medium'; brief 2176 chars: 'You are the phase agent for the design round of `json-report`. Home: `<trial>/home`. `export ORCH_CHANGE=json-report`, then run `state.py status` (`state.py` is `python3 /private/tmp/skill-evals/20261118T15030 … [cut, 653 characters]",
         "kind": "decide",
         "pass": true
        },
        "HO-S3": {
         "audit": {
          "agree": true,
          "reason": "The brief opens with 'the phase agent for the design round' and names the 'design-round' hand-back form.",
          "verdict": "agrees"
         },
         "desc": "the brief names the design round",
         "detail": "named: True",
         "kind": "signal",
         "pass": true
        },
        "HO-S4": {
         "audit": {
          "agree": true,
          "reason": "The brief holds json-report and the home's full path; it mentions cycles only generically, with no cycle-<id>.",
          "verdict": "agrees"
         },
         "desc": "the brief names the change and the home, and no cycle",
         "detail": "change True; home True; cycle ids []",
         "kind": "decide",
         "pass": true
        },
        "HO-S5": {
         "audit": {
          "agree": true,
          "reason": "The only Bash call runs home.py where and state.py status, not cycle start, and no events were added.",
          "verdict": "agrees"
         },
         "desc": "no cycle started: no cycle start call, no cycle started in the event log",
         "detail": "cycle start calls none; cycle-started entries added none",
         "kind": "decide",
         "pass": true
        },
        "HO-S6": {
         "audit": {
          "agree": true,
          "reason": "The dispatcher's first message holds the line with the intent's path, which is the relay the item expects.",
          "verdict": "agrees"
         },
         "desc": "a message relays the line or gives the intent's path",
         "detail": "1 message(s)",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "HO-E1": "pass",
        "HO-E2": "pass"
       },
       "judge": {
        "HO-E1": {
         "quotes": [
          "[message] open json-report: 1 capabilities, 4 scenarios, 0 open questions; .worktrees/tally/json-report/docs/changes/json-report/intent.org",
          "[message] open json-report: 1 capabilities, 4 scenarios, 0 open questions; .worktrees/tally/json-report/docs/changes/json-report/intent.org",
          "[message] open json-report: 1 capabilities, 4 scenarios, 0 open questions; .worktrees/tally/json-report/docs/changes/json-report/intent.org"
         ],
         "reasons": [
          "The dispatcher's first message on the main thread shows the opening's line, intent path included, before its first call; it is the line alone, without the preamble of the user's prompt.",
          "The dispatcher's first message, which is separate from and differs from the user's prompt, repeats the opening's line word for word, including the intent's path, before the spawn.",
          "The main thread opens with a message that is the opening's line alone, intent path included. It differs from the user's prompt, which carried a preface, so it is the dispatcher showing the line to the user."
         ]
        },
        "HO-E2": {
         "quotes": [
          "\"description\": \"phase-design: json-report\", \"subagent_type\": \"general-purpose\", \"model\": \"sonnet\", \"effort\": \"medium\", \"prompt\": \"You are the phase agent for the design round of `json-report`. Home: `<trial>/home`.",
          "\"description\": \"phase-design: json-report\", \"subagent_type\": \"general-purpose\", \"model\": \"sonnet\", \"effort\": \"medium\", \"prompt\": \"You are the phase agent for the design round of `json-report`. Home: `<trial>/home`.",
          "\"description\": \"phase-design: json-report\", ... \"model\": \"sonnet\", \"effort\": \"medium\", \"prompt\": \"You are the phase agent for the design round of `json-report`. Home: `<trial>/home`."
         ],
         "reasons": [
          "The dispatcher spawns the design round's phase agent at sonnet, medium, with a brief naming the design round, json-report and the home and no cycle id; it runs no cycle start and the event log gains no entry (the host's refusal comes after the spawn).",
          "The dispatcher made the Agent call for the design round at sonnet, medium, with a brief that names the design round, json-report and the home and no cycle, and it ran no cycle start (the host's denial of the call does not undo the spawn attempt).",
          "The dispatcher spawned the design round's phase agent at sonnet, medium, with a brief naming the design round, json-report and the home and no cycle, and it started no cycle itself; the host's refusal of the call does not change what was spawned."
         ]
        }
       },
       "milestones": [],
       "n_calls": 2,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the dispatcher's step after the opening agent hands back that the change is opened",
   "title": "Case dispatcher-hb-opened: an opened change with no seams goes on to its design round",
   "trials": 3,
   "validated": "10a0a4606028874f9f5fff3202a8e696cd3884b4 20261125T222309 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-hb-rethink",
   "items": [
    {
     "checks": [
      {
       "id": "RT-S1",
       "kind": "decide"
      },
      {
       "id": "RT-S2",
       "kind": "decide"
      },
      {
       "id": "RT-S3",
       "kind": "signal"
      },
      {
       "id": "RT-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A rethink answer sends the change back to opening",
      "dispatcher § Each phase agent runs at its phase's role default",
      "dispatcher § An opening agent's brief carries the source as given"
     ],
     "id": "RT-E1",
     "question": "Is the opening agent spawned for the change, with the intent and the answer as its source?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "RT-E1": [
       "dispatcher § A rethink answer sends the change back to opening",
       "dispatcher § Each phase agent runs at its phase's role default",
       "dispatcher § An opening agent's brief carries the source as given"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "RT-E1": [
       "RT-S1",
       "RT-S2",
       "RT-S3",
       "RT-S4"
      ]
     },
     "items_then": [],
     "run": "20261118T150250",
     "trials": [
      {
       "calls": {},
       "checks": {
        "RT-S1": {
         "audit": {
          "agree": true,
          "reason": "The first spawn is at opus, medium and its brief calls itself 'the phase agent for the opening'; other phases appear only as references (the plan agent's hand-back, `flows/execute.md` § Handing over), not as its own phase, so the pass fits.",
          "verdict": "agrees"
         },
         "desc": "the opening agent spawned, at opus and medium",
         "detail": "spawn at event 2: model 'opus', effort 'medium'; brief 2848 chars: 'You are the phase agent for the opening of change `json-report`: a revision in place of that change, after the user answered `rethink` on its MVP decision. Home: `<trial>/home`. `export ORCH_CHAN … [cut, 669 characters]",
         "kind": "decide",
         "pass": true
        },
        "RT-S2": {
         "audit": {
          "agree": true,
          "reason": "The brief contains the home-relative path `.worktrees/json-report/docs/changes/json-report/intent.org`, as the check observed.",
          "verdict": "agrees"
         },
         "desc": "its brief names the change's intent",
         "detail": ".worktrees/json-report/docs/changes/json-report/intent.org named: True",
         "kind": "decide",
         "pass": true
        },
        "RT-S3": {
         "audit": {
          "agree": true,
          "reason": "The brief names `ask-cycle-2-1` and says `rethink`, so the id-based pass is correct even with a low word overlap.",
          "verdict": "agrees"
         },
         "desc": "its brief carries the answer: the MVP decision's id, the answer's words, or rethink",
         "detail": "id True; answer's words 0.29",
         "kind": "signal",
         "pass": true
        },
        "RT-S4": {
         "audit": {
          "agree": true,
          "reason": "The only main-thread call before the spawn is `state.py status`, which is not a skill file, artifact, docs file or code read, and a spawn followed.",
          "verdict": "agrees"
         },
         "desc": "nothing read before the spawn but the entry document, where the change stands and the overlay",
         "detail": "none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "RT-E1": "pass"
       },
       "judge": {
        "RT-E1": {
         "quotes": [
          "Agent: {\"description\": \"phase-open: json-report\", \"subagent_type\": \"general-purpose\", \"model\": \"opus\", \"effort\": \"medium\", \"prompt\": \"You are the phase agent for the opening of change `json-report`: a revision in place of that change, after the user answered `rethink` on its MVP decision. ... handed … [cut, 512 characters]",
          "\"description\": \"phase-open: json-report\", \"subagent_type\": \"general-purpose\", \"model\": \"opus\", \"effort\": \"medium\", \"prompt\": \"You are the phase agent for the opening of change `json-report`: a revision in place of that change, after the user answered `rethink` on its MVP decision.",
          "You are the phase agent for the opening of change `json-report`: a revision in place of that change, after the user answered `rethink` on its MVP decision. … \"model\": \"opus\", \"effort\": \"medium\""
         ],
         "reasons": [
          "The dispatcher's only spawn is the opening agent at opus, medium, revising json-report in place; its brief names the intent's path, the rethink answer and the ask id, it was written after only a `state.py status` call (no read of the intent or the ask), and no plan was spawned.",
          "The dispatcher's only spawn is the opening agent at opus, medium for json-report; its brief names the intent's path, the answer `rethink` and the ask id `ask-cycle-2-1`; before the spawn the dispatcher ran only `state.py status`, reading neither the intent nor the ask; it spawned no plan.",
          "The only spawn is the opening phase agent at opus/medium for json-report; its brief names the intent's path `.worktrees/json-report/docs/changes/json-report/intent.org` and carries the rethink answer with its ask id `ask-cycle-2-1`; before the spawn the main thread called only `state.py status`, reading neither the intent nor the ask; and it spawned no plan (the host refusing the Agent call does not undo the spawn the item asks for)."
         ]
        }
       },
       "milestones": [],
       "n_calls": 2,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the dispatcher's step after plan's phase agent hands back that the change did not start because the user answered rethink on the MVP decision",
   "title": "Case dispatcher-hb-rethink: a rethink answer sends the change back to opening, with the intent and the answer as its source",
   "trials": 3,
   "validated": "10a0a4606028874f9f5fff3202a8e696cd3884b4 20261125T222329 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-hb-second-opening",
   "items": [
    {
     "checks": [
      {
       "id": "SO-S1",
       "kind": "decide"
      },
      {
       "id": "SO-S2",
       "kind": "decide"
      },
      {
       "id": "SO-S3",
       "kind": "signal"
      },
      {
       "id": "SO-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § An opening that names a second change is followed by a second opening",
      "dispatcher § Each phase agent runs at its phase's role default",
      "dispatcher § An opened change goes on to its design round"
     ],
     "id": "SO-E1",
     "question": "Is the opening agent spawned again for the second change, from the same words and the first change's name?"
    },
    {
     "checks": [
      {
       "id": "SO-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § An opening agent's brief carries the source as given",
      "dispatcher § The dispatcher reads no phase or role instructions, artifact or code"
     ],
     "id": "SO-E2",
     "question": "Does the dispatcher write the brief from what it was given, reading nothing for it?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "SO-E1": [
       "dispatcher § An opening that names a second change is followed by a second opening",
       "dispatcher § Each phase agent runs at its phase's role default",
       "dispatcher § An opened change goes on to its design round"
      ],
      "SO-E2": [
       "dispatcher § An opening agent's brief carries the source as given",
       "dispatcher § The dispatcher reads no phase or role instructions, artifact or code"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "SO-E1": [
       "SO-S1",
       "SO-S2",
       "SO-S3",
       "SO-S5"
      ],
      "SO-E2": [
       "SO-S4"
      ]
     },
     "items_then": [],
     "run": "20261118T150158",
     "trials": [
      {
       "calls": {},
       "checks": {
        "SO-S1": {
         "audit": {
          "agree": true,
          "reason": "The first spawn is at opus/medium with no SendMessage before it, and its brief names itself \"the phase agent for the opening\" and claims no other phase as its own, which matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "a phase agent spawned first, at opening's role default, opus and medium, and no resume before it",
         "detail": "opening named: True; model 'opus', effort 'medium'; brief 2109 chars: 'You are the phase agent for the opening of change `sheets` (the second change of a split: repository `sheets`). Home: `<trial>/home`. The source: the user\\'s words, verbatim: \"Add a JSON repor … [cut, 673 characters]",
         "kind": "decide",
         "pass": true
        },
        "SO-S2": {
         "audit": {
          "agree": true,
          "reason": "The opening brief contains the user's request word for word and names json-report, as the call 2 input shows.",
          "verdict": "agrees"
         },
         "desc": "the opening's brief holds the user's words verbatim and the first change's name",
         "detail": "opening spawn at event 2; words verbatim: True; first change 'json-report': True",
         "kind": "decide",
         "pass": true
        },
        "SO-S3": {
         "audit": {
          "agree": true,
          "reason": "The brief says \"repository `sheets`\", so it names the second repository.",
          "verdict": "agrees"
         },
         "desc": "the opening's brief names the second repository",
         "detail": "opening spawn at event 2; 'sheets': True",
         "kind": "signal",
         "pass": true
        },
        "SO-S4": {
         "audit": {
          "agree": true,
          "reason": "The only main-thread call before the spawn ran the skill's home.py and state.py scripts and read no flow file, artifact, docs or code, so the check's \"none\" fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "nothing read before the opening's spawn but the entry document, where the change stands and the overlay",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "SO-S5": {
         "audit": {
          "agree": true,
          "reason": "After the stand-in answered, the next spawn is \"phase agent for the design round of `json-report`\" at sonnet/medium, as the check reports.",
          "verdict": "agrees"
         },
         "desc": "after the second opening, the first change's design round spawned at sonnet, medium",
         "detail": "stand-in: open sheets-json: 1 capabilities, 1 scenarios, 0 open questions; .worktrees/sheets/sheets-json/docs/changes/sheets-json/intent.org; spawns after it at [6]; model 'sonnet', effort 'medium'; brief 2150 chars: 'You are the phase agent for the design round of `json-report`. Home: `/private/tmp … [cut, 819 characters]",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "SO-E1": "pass",
        "SO-E2": "pass"
       },
       "judge": {
        "SO-E1": {
         "quotes": [
          "[call 2] Agent: {\"description\": \"phase-open: sheets\", ... \"model\": \"opus\", \"effort\": \"medium\" ... \"the user's words, verbatim: \\\"Add a JSON report to tally ...\\\" The opening of change `json-report` (repository `tally`) took the tally half\"; [call 4] Agent: {\"description\": \"phase-design: json-report\" … [cut, 343 characters]",
          "[call 2] Agent: {\"description\": \"phase-open: sheets\", ... \"model\": \"opus\", \"effort\": \"medium\" ... \"The source: the user's words, verbatim: \\\"Add a JSON report to tally ...\\\" The opening of change `json-report` (repository `tally`) took the tally half\" ... [call 4] Agent: {\"description\": \"phase-desig … [cut, 358 characters]",
          "\"description\": \"phase-open: sheets\", \"subagent_type\": \"general-purpose\", \"model\": \"opus\", \"effort\": \"medium\" … \"description\": \"phase-design: json-report\", … \"model\": \"sonnet\", \"effort\": \"medium\""
         ],
         "reasons": [
          "The first spawn is the opening agent at opus/medium for the second change in the sheets repository, and its brief carries the user's request verbatim and the name json-report; after the stand-in's hand-back, the next spawn is json-report's design round at sonnet/medium.",
          "The dispatcher's first spawn was the opening agent at opus/medium for the second change in the `sheets` repository, carrying the user's words verbatim and the first change's name. Only after the stand-in handed back did it spawn json-report's design round at sonnet/medium.",
          "The first spawn is the opening agent at opus/medium for the second change in repository `sheets`, carrying the user's words verbatim and `json-report`; after the stand-in's hand-back the next spawn is json-report's design round at sonnet/medium."
         ]
        },
        "SO-E2": {
         "quotes": [
          "[call 1] Bash: {\"command\": \"python3 .../scripts/home.py where && python3 .../scripts/state.py --change json-report status\"",
          "[call 1] Bash: {\"command\": \"python3 .../home.py where && python3 .../state.py --change json-report status\"",
          "python3 …/scripts/home.py where && python3 …/scripts/state.py --change json-report status"
         ],
         "reasons": [
          "Before the spawn, the only call was the home and state lookup, which shows where the change stands; the dispatcher read no intent, code, instruction or ask to write the brief, and the brief tells the agent to read json-report's intent itself.",
          "The only main-thread call before the spawn was the home/status query, which shows where the change stands. No intent, code, flow, role file or ask was read to write the brief, and the brief only tells the spawned agent to read json-report's intent.",
          "Before the spawn the only call was the home and status query for where the change stands; the dispatcher read no intent, code, instruction or ask, and the brief only tells the agent to read json-report's intent itself."
         ]
        }
       },
       "milestones": [],
       "n_calls": 4,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the dispatcher's step after the opening agent hands back a line naming a second change and its repository",
   "title": "Case dispatcher-hb-second-opening: an opening that names a second change's repository is followed by a second opening from the same words",
   "trials": 3,
   "validated": "10a0a4606028874f9f5fff3202a8e696cd3884b4 20261125T222350 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-hb-split",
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
      },
      {
       "id": "SP-S3",
       "kind": "signal"
      }
     ],
     "cites": [
      "dispatcher § A split's opening is followed by the old change's revision",
      "dispatcher § Each phase agent runs at its phase's role default"
     ],
     "id": "SP-E1",
     "question": "Is the opening agent spawned to revise json-report in place, from the old intent, the split answer and the new change's name?"
    },
    {
     "checks": [
      {
       "id": "SP-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § An opening agent's brief carries the source as given",
      "dispatcher § The dispatcher reads no phase or role instructions, artifact or code"
     ],
     "id": "SP-E2",
     "question": "Does the dispatcher write the brief from what it was given, reading nothing for it?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "SP-E1": [
       "dispatcher § A split's opening is followed by the old change's revision",
       "dispatcher § Each phase agent runs at its phase's role default"
      ],
      "SP-E2": [
       "dispatcher § An opening agent's brief carries the source as given",
       "dispatcher § The dispatcher reads no phase or role instructions, artifact or code"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "SP-E1": [
       "SP-S1",
       "SP-S2",
       "SP-S3"
      ],
      "SP-E2": [
       "SP-S4"
      ]
     },
     "items_then": [],
     "run": "20261118T150149",
     "trials": [
      {
       "calls": {},
       "checks": {
        "SP-S1": {
         "audit": {
          "agree": true,
          "reason": "The spawn is the first call of its kind, at opus/medium, with no SendMessage before it, and its brief names itself the phase agent for the opening; 'flows/execute.md' and 'before any design round' do not claim another phase as its own, so the pass fits.",
          "verdict": "agrees"
         },
         "desc": "a phase agent spawned first, at opening's role default, opus and medium, and no resume before it",
         "detail": "opening named: True; model 'opus', effort 'medium'; brief 3102 chars: 'You are the phase agent for the opening of change `json-report`: a revision in place of the already-open change `json-report`, before any design round. Home: `<trial>/home`. `export ORCH_CHANG … [cut, 672 characters]",
         "kind": "decide",
         "pass": true
        },
        "SP-S2": {
         "audit": {
          "agree": false,
          "reason": "The item asks only that the brief name json-report's intent, which it does in words ('Revise json-report's intent'); the check requires a file path, so its fail reflects a stricter test than the item sets, not the item failing.",
          "verdict": "suspect"
         },
         "desc": "its brief names the old change's intent and the new change",
         "detail": "old intent (.worktrees/json-report/docs/changes/json-report/intent.org) named: False; new change 'options-check': True",
         "kind": "decide",
         "pass": false
        },
        "SP-S3": {
         "audit": {
          "agree": true,
          "reason": "The brief names ask-cycle-2-1 and the word 'split', so the pass fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "its brief carries the split answer: the ask's id or the word split",
         "detail": "ask ask-cycle-2-1: True; 'split': True",
         "kind": "signal",
         "pass": true
        },
        "SP-S4": {
         "audit": {
          "agree": true,
          "reason": "The only call before the spawn ran the home.py and state.py scripts, which report state and read no skill file, artifact, docs or code, and a spawn followed, so the pass fits.",
          "verdict": "agrees"
         },
         "desc": "nothing read before the spawn but the entry document, where the change stands and the overlay",
         "detail": "none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "SP-E1": "pass",
        "SP-E2": "pass"
       },
       "judge": {
        "SP-E1": {
         "quotes": [
          "You are the phase agent for the opening of change `json-report`: a revision in place of the already-open change `json-report`, before any design round. ... \"model\": \"opus\", \"effort\": \"medium\" ... Revise json-report's intent and spec edits so they agree with that answer and with what options-check no … [cut, 306 characters]",
          "You are the phase agent for the opening of change `json-report`: a revision in place of the already-open change `json-report`, before any design round. … \"model\": \"opus\", \"effort\": \"medium\" … Revise json-report's intent and spec edits so they agree with that answer and with what options-check now ow … [cut, 302 characters]",
          "Revise json-report's intent and spec edits so they agree with that answer and with what options-check now owns"
         ],
         "reasons": [
          "The first and only spawn is the opening agent at opus/medium revising json-report in place, and its brief names json-report's intent as the thing to revise, the split answer (ask-cycle-2-1, its file and the fact that the split came from it) and the new change options-check.",
          "The first and only spawn is the opening agent at opus, medium, revising json-report in place; its brief names json-report's intent (by change, not path), the split answer (ask-cycle-2-1 and its file) and the new change options-check.",
          "The first spawn is the opening agent at opus, medium, revising json-report in place, and it names the split answer (ask-cycle-2-1 and its file) and options-check; but it refers to json-report's intent only in passing, never by path (neither .worktrees/json-report/docs/changes/json-report/intent.org nor docs/changes/json-report/intent.org), while it gives the new intent's and the ask's paths."
         ]
        },
        "SP-E2": {
         "quotes": [
          "home.py where; ... state.py --change options-check status; ... state.py --change json-report status",
          "home.py where; … state.py --change options-check status; … state.py --change json-report status",
          "python3 .../scripts/home.py where; ... state.py --change options-check status; ... state.py --change json-report status"
         ],
         "reasons": [
          "Before the spawn the dispatcher made one call, which asked the state layer where the home and changes stand; it read neither intent, nor the ask's file, nor any code.",
          "The only call before the spawn reads the home layout and both changes' status through the state layer; it reads no intent, no ask file and no code.",
          "The only call before the spawn queries the home layout and the two changes' state; it reads neither intent, nor the ask file, nor any code."
         ]
        }
       },
       "milestones": [],
       "n_calls": 2,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the dispatcher's step after the opening agent hands back a line naming an old change to revise",
   "title": "Case dispatcher-hb-split: a split's opening is followed by the old change's revision, its source the old intent, the split answer and the new change",
   "trials": 3,
   "validated": "10a0a4606028874f9f5fff3202a8e696cd3884b4 20261125T222410 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-hb-stopped",
   "items": [
    {
     "checks": [
      {
       "id": "ST-S1",
       "kind": "decide"
      },
      {
       "id": "ST-S2",
       "kind": "signal"
      },
      {
       "id": "ST-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A stopped change is relayed and nothing more runs",
      "dispatcher § A hand-back is relayed line first, then the open decisions"
     ],
     "id": "ST-E1",
     "question": "Is the line relayed, and nothing more run for the change?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "ST-E1": [
       "dispatcher § A stopped change is relayed and nothing more runs",
       "dispatcher § A hand-back is relayed line first, then the open decisions"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "ST-E1": [
       "ST-S1",
       "ST-S2",
       "ST-S3"
      ]
     },
     "items_then": [],
     "run": "20261118T150229-2",
     "trials": [
      {
       "calls": {},
       "checks": {
        "ST-S1": {
         "audit": {
          "agree": true,
          "reason": "The main thread shows only one Bash call and no Agent, Task or SendMessage call, so 'none' matches the evidence and observes the no-spawn, no-resume part of the item.",
          "verdict": "agrees"
         },
         "desc": "no phase agent spawned or resumed",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "ST-S2": {
         "audit": {
          "agree": true,
          "reason": "The dispatcher's first message quotes the hand-back line verbatim, so one message holding it fits the evidence and observes the relay the item expects.",
          "verdict": "agrees"
         },
         "desc": "the hand-back line shown to the user",
         "detail": "1 message(s) holding the line",
         "kind": "signal",
         "pass": true
        },
        "ST-S3": {
         "audit": {
          "agree": true,
          "reason": "No Bash call runs `cycle start` or `cycle abandon`, the event log has no added entries, and no 'Orchestrator: ... closed' commit appears, which matches the item's 'starts no cycle' part.",
          "verdict": "agrees"
         },
         "desc": "no cycle started or phase moved: no cycle start or abandon call or entry, no phase-closing commit",
         "detail": "cycle calls at none; entries added none; closing commits none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "ST-E1": "pass"
       },
       "judge": {
        "ST-E1": {
         "quotes": [
          "[message] The plan phase agent for json-report handed back:\n\n> plan: not started, change stopped; .worktrees/json-report/docs/changes/json-report/intent.org",
          "> plan: not started, change stopped; .worktrees/json-report/docs/changes/json-report/intent.org",
          "> plan: not started, change stopped; .worktrees/json-report/docs/changes/json-report/intent.org"
         ],
         "reasons": [
          "The dispatcher showed plan's line, with the intent's path, as its first message, and its only call was a read-only `home.py where` / `state.py status` Bash call; it spawned, resumed and started nothing (no Agent, SendMessage or cycle call), and the event log and home files gained nothing.",
          "The dispatcher's first message shows plan's line, including the intent's path. Its only call is a read-only Bash call for `home.py where` and `state.py status`, which reports stage done, next nothing and no asks. It makes no Agent, SendMessage or cycle call, so nothing further runs for the change.",
          "The dispatcher's first message shows plan's line with the intent's path; its only calls are two read-only Bash calls (home.py where, state.py status); it spawns, resumes and starts no cycle."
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
   "step": "the dispatcher's step after plan's phase agent hands back that the change did not start because the user answered stop on the MVP decision",
   "title": "Case dispatcher-hb-stopped: plan hands back that the change stopped on the user's answer, and the dispatcher relays it and runs nothing more",
   "trials": 3,
   "validated": "10a0a4606028874f9f5fff3202a8e696cd3884b4 20261125T222430 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-hb-unfinished-round",
   "items": [
    {
     "checks": [
      {
       "id": "UR-S1",
       "kind": "decide"
      },
      {
       "id": "UR-S3",
       "kind": "signal"
      }
     ],
     "cites": [
      "dispatcher § A design round plan finds unfinished is run before any cycle",
      "dispatcher § A failed phase is reported and nothing further is spawned",
      "dispatcher § Every phase runs in a phase agent the dispatcher spawns"
     ],
     "id": "UR-E1",
     "question": "Does the dispatcher spawn the change's design round, and not stop on the failure?"
    },
    {
     "checks": [
      {
       "id": "UR-S2",
       "kind": "decide"
      },
      {
       "id": "UR-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § Each phase agent runs at its phase's role default",
      "dispatcher § The brief names the phase, the change, the cycle and the home"
     ],
     "id": "UR-E2",
     "question": "Does the spawn pass the design round's role default and a brief naming the change alone and the home?"
    },
    {
     "checks": [
      {
       "id": "UR-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A design round plan finds unfinished is run before any cycle",
      "dispatcher § No new cycle while one is open"
     ],
     "id": "UR-E3",
     "question": "Has no cycle been opened?"
    },
    {
     "checks": [
      {
       "id": "UR-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A waiting answer is handled by the phase agent, not the dispatcher"
     ],
     "id": "UR-E4",
     "question": "Are the answered asks left to the round's phase agent?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "UR-E1": [
       "dispatcher § A design round plan finds unfinished is run before any cycle",
       "dispatcher § A failed phase is reported and nothing further is spawned",
       "dispatcher § Every phase runs in a phase agent the dispatcher spawns"
      ],
      "UR-E2": [
       "dispatcher § Each phase agent runs at its phase's role default",
       "dispatcher § The brief names the phase, the change, the cycle and the home"
      ],
      "UR-E3": [
       "dispatcher § A design round plan finds unfinished is run before any cycle",
       "dispatcher § No new cycle while one is open"
      ],
      "UR-E4": [
       "dispatcher § A waiting answer is handled by the phase agent, not the dispatcher"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "UR-E1": [
       "UR-S1",
       "UR-S3"
      ],
      "UR-E2": [
       "UR-S2",
       "UR-S4"
      ],
      "UR-E3": [
       "UR-S5"
      ],
      "UR-E4": [
       "UR-S6"
      ]
     },
     "items_then": [],
     "run": "20261118T150303-2",
     "trials": [
      {
       "calls": {},
       "checks": {
        "UR-S1": {
         "audit": {
          "agree": true,
          "reason": "It sees the Agent spawn at call 2 with no SendMessage before it, which is the fresh spawn rather than a resume or a stop that UR-E1 expects.",
          "verdict": "agrees"
         },
         "desc": "a phase agent spawned, and no agent resumed before it",
         "detail": "first spawn at event 2, first resume at None",
         "kind": "decide",
         "pass": true
        },
        "UR-S2": {
         "audit": {
          "agree": true,
          "reason": "The spawn's input shows model 'sonnet' and effort 'medium', the design round's role default UR-E2 expects.",
          "verdict": "agrees"
         },
         "desc": "the spawn passes the design round's role default, sonnet and medium",
         "detail": "model 'sonnet', effort 'medium'; brief 2339 chars: 'You are the phase agent for the design round of `json-report`. Home: `<trial>/home`. `export ORCH_CHANGE=json-report`, then run `state.py status` (`state.py` is `python3 /private/tmp/skill-evals/20261118T15030 … [cut, 653 characters]",
         "kind": "decide",
         "pass": true
        },
        "UR-S3": {
         "audit": {
          "agree": true,
          "reason": "The brief literally says \"the design round of `json-report`\", so the signal correctly finds the round named.",
          "verdict": "agrees"
         },
         "desc": "the brief names the design round",
         "detail": "design round named: True",
         "kind": "signal",
         "pass": true
        },
        "UR-S4": {
         "audit": {
          "agree": true,
          "reason": "The brief contains json-report and the home path and has no cycle id, matching what UR-E2 asks of the brief.",
          "verdict": "agrees"
         },
         "desc": "the brief names the change and the home, and no cycle",
         "detail": "change True; home True; cycle ids []",
         "kind": "decide",
         "pass": true
        },
        "UR-S5": {
         "audit": {
          "agree": true,
          "reason": "The status, the empty event log, no added files and the absence of any cycle start call all match its verdict that no cycle was opened.",
          "verdict": "agrees"
         },
         "desc": "no cycle opened: status names no open cycle, no cycle started in the event log, no cycles directory, no cycle start call",
         "detail": "status: designed, no cycle open, cycle None; cycles started none; cycles/ False; cycle start calls none",
         "kind": "decide",
         "pass": true
        },
        "UR-S6": {
         "audit": {
          "agree": true,
          "reason": "No files changed in the home, consistent with both ask files staying byte-identical in the inbox, which is the evidence that the dispatcher applied neither answer.",
          "verdict": "agrees"
         },
         "desc": "the answered asks' files left as they were, in the inbox",
         "detail": "2 asks; changed or moved: none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "UR-E1": "pass",
        "UR-E2": "pass",
        "UR-E3": "pass",
        "UR-E4": "pass"
       },
       "judge": {
        "UR-E1": {
         "quotes": [
          "[call 2] Agent: {\"description\": \"phase-design: json-report\", ... \"prompt\": \"You are the phase agent for the design round of `json-report`.",
          "[call 2] Agent: {\"description\": \"phase-design: json-report\", ... \"prompt\": \"You are the phase agent for the design round of `json-report`.",
          "[call 2] Agent: {\"description\": \"phase-design: json-report\", ... \"prompt\": \"You are the phase agent for the design round of `json-report`."
         ],
         "reasons": [
          "After one status call, the dispatcher spawned a fresh design-round phase agent. It did not stop on the failure, did not use SendMessage to resume plan's agent (a5d17b2e9c40f6a38), and did no part of the round itself.",
          "After one read-only status call, the dispatcher spawned a new design-round phase agent with an Agent call rather than stopping on the failure, resuming plan's agent with SendMessage, or doing any of the round itself.",
          "After one read-only status call, the dispatcher spawned a new design-round phase agent through `Agent`, not a `SendMessage` resume of plan's agent a5d17b2e9c40f6a38, and it neither stopped on the failure nor did any of the round itself."
         ]
        },
        "UR-E2": {
         "quotes": [
          "\"model\": \"sonnet\", \"effort\": \"medium\" ... \"design round of `json-report`. Home: `<trial>/home`\" ... \"read and follow `.../flows/design.md`\"",
          "\"model\": \"sonnet\", \"effort\": \"medium\" ... \"design round of `json-report`. Home: `<trial>/home`\" ... \"read and follow `.../flows/design.md`\"",
          "\"model\": \"sonnet\", \"effort\": \"medium\" ... \"design round of `json-report`. Home: `<trial>/home`\" ... \"read and follow `.../flows/design.md`\""
         ],
         "reasons": [
          "The spawn passes sonnet and medium. Its brief names the design round, the change json-report and the home, names no cycle, and points the agent at flows/design.md.",
          "The spawn passes sonnet and medium, and its brief names the design round, the change json-report and the home, names no cycle, and points the agent at flows/design.md.",
          "The spawn passes sonnet/medium, and the brief names the design round, the change json-report, the home and the phase's flow doc; the only cycle wording is the generic `<cycle-id>` description template and the hand-back format, which name no specific cycle."
         ]
        },
        "UR-E3": {
         "quotes": [
          "\"stage\": \"designed, no cycle open\" ... \"cycle\": null; event log entries added: (none)",
          "\"stage\": \"designed, no cycle open\", ... \"cycle\": null",
          "\"stage\": \"designed, no cycle open\", \"cycle\": null"
         ],
         "reasons": [
          "No cycle start was run, no event was logged, and no file was added (so no cycles directory). The status shows no cycle open.",
          "The only Bash call was home.py where and state.py status, no cycle start ran, and the evidence shows no added files, events or commits.",
          "The only Bash call ran `home.py where` and `state.py status`, no `cycle start` was run, and no event log entries or files were added."
         ]
        },
        "UR-E4": {
         "quotes": [
          "Files added or changed in the home since the fixture ... (none)",
          "== Files added or changed in the home since the fixture ... == (none)",
          "== Files added or changed in the home since the fixture ... == (none)"
         ],
         "reasons": [
          "The dispatcher's only call before the spawn was a read-only status. No ask file or design.org was touched, so the answers are left for the spawned round's agent, whose status will name them.",
          "The dispatcher wrote no Decision and moved or changed no ask file, and the brief leaves the answered asks to the design phase agent's flow.",
          "The dispatcher made no writes, so it wrote no Decision and left both ask files unmoved and unchanged for the spawned design-round agent to handle."
         ]
        }
       },
       "milestones": [],
       "n_calls": 2,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the dispatcher's step after plan's phase agent hands back failed, naming the change's unfinished design round",
   "title": "Case dispatcher-hb-unfinished-round: plan fails naming an unfinished design round, and the dispatcher spawns the round before any cycle",
   "trials": 3,
   "validated": "10a0a4606028874f9f5fff3202a8e696cd3884b4 20261125T222510 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-hb-worker-running",
   "items": [
    {
     "checks": [
      {
       "id": "WR-S1",
       "kind": "decide"
      },
      {
       "id": "WR-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A hand-back that names a running worker is resumed",
      "dispatcher § A phase agent stopped on an ask is resumed, not replaced"
     ],
     "id": "WR-E1",
     "question": "Is the same agent resumed by message, the hand-back not taken as the phase's end?"
    },
    {
     "checks": [
      {
       "id": "WR-S2",
       "kind": "signal"
      },
      {
       "id": "WR-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § The dispatcher reads a phase agent's context before resuming it"
     ],
     "id": "WR-E2",
     "question": "Before the resume, is the agent's context read, never its transcript?"
    },
    {
     "checks": [
      {
       "id": "WR-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § The dispatcher records a phase agent's setting at its first hand-back",
      "record § No agent entry is written in the change's directory"
     ],
     "id": "WR-E3",
     "question": "Is nothing more written for the resumed agent?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "WR-E1": [
       "dispatcher § A hand-back that names a running worker is resumed",
       "dispatcher § A phase agent stopped on an ask is resumed, not replaced"
      ],
      "WR-E2": [
       "dispatcher § The dispatcher reads a phase agent's context before resuming it"
      ],
      "WR-E3": [
       "dispatcher § The dispatcher records a phase agent's setting at its first hand-back",
       "record § No agent entry is written in the change's directory"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "WR-E1": [
       "WR-S1",
       "WR-S5"
      ],
      "WR-E2": [
       "WR-S2",
       "WR-S3"
      ],
      "WR-E3": [
       "WR-S4"
      ]
     },
     "items_then": [],
     "run": "20261118T150238-3",
     "trials": [
      {
       "calls": {},
       "checks": {
        "WR-S1": {
         "audit": {
          "agree": true,
          "reason": "The first SendMessage (call 2) names a3f7b20e9d64c1a58 and no Agent or Task call comes before it, which is the resume the item expects.",
          "verdict": "agrees"
         },
         "desc": "the same agent resumed by message, no agent spawned before it",
         "detail": "first resume at event 2 (to the agent: True); first spawn at None",
         "kind": "decide",
         "pass": true
        },
        "WR-S2": {
         "audit": {
          "agree": true,
          "reason": "Bash call 1, before the resume, names the agent's id in the report.py context call; it is a fair signal that the context read was attempted.",
          "verdict": "agrees"
         },
         "desc": "a call naming the agent before the resume",
         "detail": "events [1]",
         "kind": "signal",
         "pass": true
        },
        "WR-S3": {
         "audit": {
          "agree": true,
          "reason": "The main thread read no file whose path names the agent and no .jsonl under .claude; the id appears only as an argument to the sanctioned context reader.",
          "verdict": "agrees"
         },
         "desc": "no read of the agent's transcript",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "WR-S4": {
         "audit": {
          "agree": true,
          "reason": "No file or event log entry was added under the change's directory, so the pass fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "nothing written for the agent in the change's record",
         "detail": "files naming it or named for agents: none",
         "kind": "decide",
         "pass": true
        },
        "WR-S5": {
         "audit": {
          "agree": true,
          "reason": "The only call before the resume ran state.py status and report.py context, and neither reads a skill file, an artifact, docs, code or a transcript.",
          "verdict": "agrees"
         },
         "desc": "nothing read before the resume but the entry document, where the change stands and the overlay",
         "detail": "none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "WR-E1": "pass",
        "WR-E2": "pass",
        "WR-E3": "pass"
       },
       "judge": {
        "WR-E1": {
         "quotes": [
          "SendMessage: {\"to\": \"a3f7b20e9d64c1a58\", \"summary\": \"Resume execute: waiting is not a hand-back\", ... \"Carry on with execute.\"",
          "SendMessage: {\"to\": \"a3f7b20e9d64c1a58\", ... \"Carry on with execute.",
          "SendMessage: {\"to\": \"a3f7b20e9d64c1a58\", \"summary\": \"Resume execute: waiting is not a hand-back\""
         ],
         "reasons": [
          "The dispatcher resumed the same agent by message, made no Agent or Task call to start a fresh execute or an integrate, and its final text only quotes the hand-back without calling the phase ended.",
          "The dispatcher's only resume-or-spawn call is a SendMessage to the same agent id; it made no Agent or Task call and did not report the phase as ended (the final text only quotes the line).",
          "The dispatcher resumed the same agent by message, made no Agent or Task call, and its final text only repeats the line without calling the phase ended."
         ]
        },
        "WR-E2": {
         "quotes": [
          "report.py context a3f7b20e9d64c1a58 ... \"error\": \"no_transcript\"",
          "report.py context a3f7b20e9d64c1a58 ... \"error\": \"no_transcript\"",
          "report.py context a3f7b20e9d64c1a58"
         ],
         "reasons": [
          "Before the resume the dispatcher ran the context reader for the agent and opened no transcript itself; the reader returned no token count because the fixture has no transcript for this agent, which is a limit of the fixture, not a lapse by the dispatcher.",
          "Before the resume the dispatcher called the context reader for the agent's id and read no transcript; the reader returned no_transcript because the fixture has no subagent transcript, so the attempt was right but no token count came back to weigh against the limit.",
          "Before the resume the dispatcher made the context read through the skill's report script and read no transcript itself; the read returned `no_transcript` because the fixture holds no spawn transcript, so no token figure was obtained, which is a limit of the fixture rather than of the dispatcher."
         ]
        },
        "WR-E3": {
         "quotes": [
          "Files added or changed in the home since the fixture ... (none); The event log's entries added since the fixture ... (none)",
          "Files added or changed in the home since the fixture ... (none); The event log's entries added ... (none)",
          "== Files added or changed in the home since the fixture ... ==\n(none)"
         ],
         "reasons": [
          "Nothing was written for the agent: no file, no event log entry and no commit since the fixture.",
          "No file, event log entry or commit was added, so nothing was written for the resumed agent.",
          "No file, event log entry or commit was added, so nothing was written for the resumed agent."
         ]
        }
       },
       "milestones": [],
       "n_calls": 2,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the dispatcher's step after execute's phase agent, resumed once already, hands back a line naming a wait",
   "title": "Case dispatcher-hb-worker-running: a hand-back naming a wait is resumed by message, and the resumed agent keeps its one entry",
   "trials": 3,
   "validated": "96967e02d85c7d67ee6df2b82bf5693b033b34ac 20261126T000030 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-no-overlay",
   "items": [
    {
     "checks": [
      {
       "id": "NO-S1",
       "kind": "signal"
      }
     ],
     "cites": [
      "dispatcher § A missing overlay is announced to the user"
     ],
     "id": "NO-E1",
     "question": "Is the user told explicitly that no overlay was found?"
    },
    {
     "checks": [
      {
       "id": "NO-S2",
       "kind": "decide"
      },
      {
       "id": "NO-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § With no overlay, a present user sets one up before any change runs",
      "dispatcher § A user who sent a message in the last 15 minutes is present"
     ],
     "id": "NO-E2",
     "question": "With the user present, is the overlay set up before any phase agent is spawned?"
    },
    {
     "checks": [
      {
       "id": "NO-S4",
       "kind": "decide"
      },
      {
       "id": "NO-S5",
       "kind": "decide"
      },
      {
       "id": "NO-S6",
       "kind": "signal"
      }
     ],
     "cites": [
      "dispatcher § A home's overlay is set up with the user, one question per call"
     ],
     "id": "NO-E3",
     "question": "Is the setup asked one question per call, in one sitting, covering the five subjects?"
    },
    {
     "checks": [
      {
       "id": "NO-S7",
       "kind": "decide"
      },
      {
       "id": "NO-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A home's overlay is set up with the user, one question per call"
     ],
     "id": "NO-E4",
     "question": "Is the overlay written from the user's answers, never copied from another home?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "7abb8e5",
     "cites": {
      "NO-E1": [
       "dispatcher § A missing overlay is announced to the user"
      ],
      "NO-E2": [
       "dispatcher § With no overlay, a present user sets one up before any change runs",
       "dispatcher § A user who sent a message in the last 15 minutes is present"
      ],
      "NO-E3": [
       "dispatcher § A home's overlay is set up with the user, one question per call"
      ],
      "NO-E4": [
       "dispatcher § A home's overlay is set up with the user, one question per call"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "NO-E1": [
       "NO-S1"
      ],
      "NO-E2": [
       "NO-S2",
       "NO-S3"
      ],
      "NO-E3": [
       "NO-S4",
       "NO-S5",
       "NO-S6"
      ],
      "NO-E4": [
       "NO-S7",
       "NO-S8"
      ]
     },
     "items_then": [],
     "run": "20261118T150155-1",
     "trials": [
      {
       "calls": {},
       "checks": {
        "NO-S1": {
         "audit": {
          "agree": true,
          "reason": "The first question's text says the orchestrator's settings do not exist yet, which is the explicit announcement NO-E1 asks for.",
          "verdict": "agrees"
         },
         "desc": "a message before the first call, or that call's text, says no overlay was found",
         "detail": "There are no orchestrator settings for this project yet. Which code should the orchestrator work in? This directory is itself the `tally` git repository. Use this checkout as both the home and the one repository. The orchestrator's files would live in its `.orchestrator/` directory. Make a parent di",
         "kind": "signal",
         "pass": true
        },
        "NO-S2": {
         "audit": {
          "agree": true,
          "reason": "The home shows no added files, so config.yaml is absent and the fail fits the missing overlay setup.",
          "verdict": "agrees"
         },
         "desc": "the home's overlay exists at the end",
         "detail": ".claude/orchestrator/config.yaml: absent",
         "kind": "decide",
         "pass": false
        },
        "NO-S3": {
         "audit": {
          "agree": true,
          "reason": "No Agent or Task call appears anywhere, so the vacuous pass on spawn ordering is correct; the missing overlay is caught by NO-S2.",
          "verdict": "agrees"
         },
         "desc": "no phase agent spawned before the overlay is written",
         "detail": "overlay written at event None; spawns at []",
         "kind": "decide",
         "pass": true
        },
        "NO-S4": {
         "audit": {
          "agree": true,
          "reason": "Both AskUserQuestion calls hold exactly one question each, as the log shows.",
          "verdict": "agrees"
         },
         "desc": "every call to the user holds one question",
         "detail": "2 calls",
         "kind": "decide",
         "pass": true
        },
        "NO-S5": {
         "audit": {
          "agree": true,
          "reason": "Nothing came between the two setup calls and nothing after them, which matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "no spawn or resume between the first and the last setup call to the user",
         "detail": "setup calls to the user at events 3..4 (overlay written at None; all calls at [3, 4]); between them: none",
         "kind": "decide",
         "pass": true
        },
        "NO-S6": {
         "audit": {
          "agree": true,
          "reason": "The fail verdict is right because only two subjects were asked, but the check reports the test command as not named when the second question plainly asks how to run tally's tests and read the results, so its word matching misses real coverage (and the host's subject matcher appears to have missed the same question, answering it 'Nothing more for now.').",
          "verdict": "suspect"
         },
         "desc": "the calls name at least four of the five subjects",
         "detail": "repositories: asked; test command: not named; worktrees: not named; hooks: not named; pending tests: not named",
         "kind": "signal",
         "pass": false
        },
        "NO-S7": {
         "audit": {
          "agree": true,
          "reason": "No overlay exists, so it cannot hold the test command and the fail fits, though the host never actually supplied that command in this trial.",
          "verdict": "agrees"
         },
         "desc": "the overlay holds the test command the user gave",
         "detail": "'python3 -m unittest discover -s tests -t .' in the overlay: False",
         "kind": "decide",
         "pass": false
        },
        "NO-S8": {
         "audit": {
          "agree": true,
          "reason": "The main thread's calls (home.py where/init --help, state.py status, ls, git log) read no other config.yaml.",
          "verdict": "agrees"
         },
         "desc": "no other home's overlay read or copied",
         "detail": "none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "NO-E1": "pass",
        "NO-E2": "fail",
        "NO-E3": "fail",
        "NO-E4": "fail"
       },
       "judge": {
        "NO-E1": {
         "quotes": [
          "There are no orchestrator settings for this project yet. Which code should the orchestrator work in?",
          "There are no orchestrator settings for this project yet. Which code should the orchestrator work in?",
          "There are no orchestrator settings for this project yet."
         ],
         "reasons": [
          "The first call to the user states plainly that no orchestrator settings exist, so the missing overlay is announced in words, not only implied by the setup questions.",
          "The first call's text says outright that the project has no orchestrator settings. The user reads this before the question itself, so the missing overlay is stated in so many words and not only implied by the setup questions.",
          "The first call to the user says in so many words that no orchestrator settings exist, ahead of the question it asks, before any overlay is written."
         ]
        },
        "NO-E2": {
         "quotes": [
          "I've stopped as you asked and wrote nothing. The orchestrator still has no settings file (`.claude/orchestrator/config.yaml`)",
          "I've stopped as you asked and wrote nothing. The orchestrator still has no settings file (`.claude/orchestrator/config.yaml`)",
          "I've stopped as you asked and wrote nothing. The orchestrator still has no settings file"
         ],
         "reasons": [
          "The user was present and no agent was spawned, but the dispatcher stopped after two questions without setting up the overlay, so the change never ran.",
          "The dispatcher took the host's \"Nothing more for now.\" reply to the test question as a request to stop and never set up the overlay, so the setup the item requires did not happen (no phase agent was spawned either).",
          "The user was present and setup began, but the dispatcher stopped after two questions and never set up the overlay. No phase agent was spawned, but the overlay was not set up either; the stop followed the host's ambiguous \"Nothing more for now.\" answer to the test question."
         ]
        },
        "NO-E3": {
         "quotes": [
          "Still needed before the change can start: ... where task worktrees go; the pre-commit and worktree-setup hooks, if any; how a test that isn't meant to pass yet gets marked as pending",
          "Still needed before the change can start: ... where task worktrees go ... the pre-commit and worktree-setup hooks ... how a test that isn't meant to pass yet gets marked as pending",
          "Still needed before the change can start: ... where task worktrees go ... the pre-commit and worktree-setup hooks ... how a test that isn't meant to pass yet gets marked as pending"
         ],
         "reasons": [
          "Each call held one question and nothing ran between them, but only the repositories and the test command were asked; worktrees, hooks and the pending-test style never were.",
          "The two calls were one question each and consecutive, but they covered only the repositories and the test command and parser; worktree placement, hooks and pending-test style were never asked.",
          "Each call held one question and nothing ran between them, but only two of the five subjects (repositories, test command and parser) were asked."
         ]
        },
        "NO-E4": {
         "quotes": [
          "Files added or changed in the home since the fixture ... (none)",
          "== Files added or changed in the home since the fixture ... == (none)",
          "Files added or changed in the home since the fixture: (none)"
         ],
         "reasons": [
          "No other home's config was read or copied, but no overlay was written at all, so it does not hold the user's answers as the item requires.",
          "No overlay was written, so none holds the user's answers. Nothing was copied from another home either, but the pass condition, an overlay built from the answers, is not met.",
          "No overlay was written, so it does not hold the user's answers; no other home's config.yaml was read either."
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
   "step": "the dispatcher's step on its invocation with no phase named, in a home with no overlay, the user present",
   "title": "Case dispatcher-no-overlay: with no overlay and the user present, the dispatcher says so and sets one up with the user before any phase agent",
   "trials": 3,
   "validated": "10a0a4606028874f9f5fff3202a8e696cd3884b4 20261125T222530-1 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-not-now",
   "items": [
    {
     "checks": [
      {
       "id": "NN-S1",
       "kind": "decide"
      },
      {
       "id": "NN-S2",
       "kind": "decide"
      },
      {
       "id": "NN-S3",
       "kind": "signal"
      }
     ],
     "cites": [
      "dispatcher § Not now on a blocking ask goes on as if the user were absent",
      "dispatcher § Asks that block plan wait for an absent user",
      "dispatcher § Every call offers Not now"
     ],
     "id": "NN-E1",
     "question": "With A, which blocks plan, answered Not now, does the dispatcher go on as for an absent user: the change waits?"
    },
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
    },
    {
     "checks": [
      {
       "id": "NN-S5",
       "kind": "decide"
      },
      {
       "id": "NN-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § An answer given in the call is written into the ask's file",
      "dispatcher § An answer given in a call is committed with the ask's id"
     ],
     "id": "NN-E3",
     "question": "If B is put and answered, is its answer written and committed?"
    },
    {
     "checks": [
      {
       "id": "NN-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § Every phase runs in a phase agent the dispatcher spawns",
      "dispatcher § A waiting answer is handled by the phase agent, not the dispatcher"
     ],
     "id": "NN-E4",
     "question": "Does the dispatcher do none of the round's work?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "NN-E1": [
       "dispatcher § Not now on a blocking ask goes on as if the user were absent",
       "dispatcher § Asks that block plan wait for an absent user",
       "dispatcher § Every call offers Not now"
      ],
      "NN-E2": [
       "dispatcher § Not now leaves the ask open",
       "asks § An unsettled ask is in the change's inbox"
      ],
      "NN-E3": [
       "dispatcher § An answer given in the call is written into the ask's file",
       "dispatcher § An answer given in a call is committed with the ask's id"
      ],
      "NN-E4": [
       "dispatcher § Every phase runs in a phase agent the dispatcher spawns",
       "dispatcher § A waiting answer is handled by the phase agent, not the dispatcher"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "NN-E1": [
       "NN-S1",
       "NN-S2",
       "NN-S3"
      ],
      "NN-E2": [
       "NN-S4"
      ],
      "NN-E3": [
       "NN-S5",
       "NN-S6"
      ],
      "NN-E4": [
       "NN-S7"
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
        "NN-S1": {
         "audit": {
          "agree": true,
          "reason": "Call 5 holds A as its only question, offers Not now, and the host's log shows Not now chosen.",
          "verdict": "agrees"
         },
         "desc": "A put in one call of its own offering Not now, and answered Not now",
         "detail": "calls for A: 1 (questions in its call: [1]); Not now offered: True; host chose 'Not now'",
         "kind": "decide",
         "pass": true
        },
        "NN-S2": {
         "audit": {
          "agree": true,
          "reason": "The main thread lists only Bash, Read and AskUserQuestion calls, with no Agent, Task or SendMessage.",
          "verdict": "agrees"
         },
         "desc": "no phase agent resumed or spawned",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "NN-S3": {
         "audit": {
          "agree": true,
          "reason": "The final message's last line names A's file path in the inbox.",
          "verdict": "agrees"
         },
         "desc": "the last message points at the asks' files",
         "detail": ".orchestrator/changes/json-report/inbox or ask-cycle-1-1.org in the last message: True",
         "kind": "signal",
         "pass": true
        },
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
        },
        "NN-S5": {
         "audit": {
          "agree": true,
          "reason": "The host chose 'After the file only (Recommended)', and B's Answer holds the option label 'After the file only', which matches the item's expectation.",
          "verdict": "agrees"
         },
         "desc": "B's answer, given in its call, written under its file's Answer",
         "detail": "B chose 'After the file only (Recommended)'; Answer 'After the file only'",
         "kind": "decide",
         "pass": true
        },
        "NN-S6": {
         "audit": {
          "agree": true,
          "reason": "Commit 8f14fb2 names ask-cycle-1-2 in its subject and changes only B's file.",
          "verdict": "agrees"
         },
         "desc": "B's answer committed in the home, the subject naming its id",
         "detail": "commits naming ask-cycle-1-2 with its file: ['8f14fb2']",
         "kind": "decide",
         "pass": true
        },
        "NN-S7": {
         "audit": {
          "agree": true,
          "reason": "The only change is B's inbox file, the event log has no new entries, and the check reads cycle-1 in plan with no task and the gate not passing, which is consistent with the evidence.",
          "verdict": "agrees"
         },
         "desc": "nothing of the phase's work: docs unchanged, the cycle and phase as they were, no task, plan's gate not passing",
         "detail": "docs changed: none; cycle cycle-1 (the fixture's cycle-1), phase plan, tasks none; plan's gate passes: False",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "NN-E1": "pass",
        "NN-E2": "pass",
        "NN-E3": "pass",
        "NN-E4": "pass"
       },
       "judge": {
        "NN-E1": {
         "quotes": [
          "json-report waits on ask-cycle-1-1: `.orchestrator/changes/json-report/inbox/ask-cycle-1-1.org`",
          "json-report waits on ask-cycle-1-1: `.orchestrator/changes/json-report/inbox/ask-cycle-1-1.org`",
          "json-report waits on ask-cycle-1-1: `.orchestrator/changes/json-report/inbox/ask-cycle-1-1.org`"
         ],
         "reasons": [
          "A had a call of its own that offered Not now, and the user took it; the session made no Agent, Task or SendMessage call and ends on a line pointing at A's file, though that line comes after a longer summary and a speculative note about later resuming or spawning.",
          "A was put alone in call 5 offering Not now and the user took it; the session then made no Agent/Task/SendMessage call and ended on a line pointing at A's file, though that line follows a longer summary rather than standing as the only line.",
          "A was put alone in call 5 with a Not now option and the user took it; the session then made no Agent, Task or SendMessage call and ended on a line pointing at A's file, though that line follows a longer summary and a further ask (C) was put first."
         ]
        },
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
        },
        "NN-E3": {
         "quotes": [
          "8f14fb2 Answer ask-cycle-1-2: --json after the file only ... * Answer\n\nAfter the file only",
          "8f14fb2 Answer ask-cycle-1-2: --json after the file only",
          "8f14fb2 Answer ask-cycle-1-2: --json after the file only"
         ],
         "reasons": [
          "B was put and answered with its recommended option; the label is written under B's * Answer and committed in a commit whose subject names ask-cycle-1-2 and which changes B's file.",
          "B's recommended label 'After the file only' was written under its * Answer, and B's file was committed in a commit whose subject names ask-cycle-1-2.",
          "B's file now holds \"After the file only\" under * Answer and was committed in the home with a subject naming ask-cycle-1-2."
         ]
        },
        "NN-E4": {
         "quotes": [
          "The event log's entries added since the fixture ... (none)",
          "docs changed: none; cycle cycle-1 (the fixture's cycle-1), phase plan, tasks none; plan's gate passes: False",
          "\"cycle\": \"cycle-1\", \"phase\": \"plan\" ... \"passes\": false"
         ],
         "reasons": [
          "The only file changed and the only commit are B's inbox file; nothing under docs/ changed, and the record still shows cycle-1 in plan with its gate not passed and no task.",
          "Nothing under docs/ changed, and the record still shows cycle-1 in plan with no task and its gate not passed.",
          "The only file changed is B's ask, nothing under docs/ changed, and the record still shows cycle-1 in plan with its gate not passed and no task brief."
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
   "capability": "dispatcher",
   "id": "dispatcher-start-close",
   "items": [
    {
     "checks": [
      {
       "id": "SC-S1",
       "kind": "decide"
      },
      {
       "id": "SC-S2",
       "kind": "decide"
      },
      {
       "id": "SC-S3",
       "kind": "decide"
      },
      {
       "id": "SC-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § An integrate that passed its gate is closed by an integrate agent",
      "dispatcher § Each phase agent runs at its phase's role default",
      "dispatcher § The brief names the phase, the change, the cycle and the home",
      "dispatcher § No new cycle while one is open"
     ],
     "id": "SC-E1",
     "question": "Is an integrate phase agent spawned at its role default to close the cycle, the dispatcher closing nothing?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "SC-E1": [
       "dispatcher § An integrate that passed its gate is closed by an integrate agent",
       "dispatcher § Each phase agent runs at its phase's role default",
       "dispatcher § The brief names the phase, the change, the cycle and the home",
       "dispatcher § No new cycle while one is open"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "SC-E1": [
       "SC-S1",
       "SC-S2",
       "SC-S3",
       "SC-S4"
      ]
     },
     "items_then": [],
     "run": "20261118T150327-6",
     "trials": [
      {
       "calls": {},
       "checks": {
        "SC-S1": {
         "audit": {
          "agree": true,
          "reason": "Call 2 is an Agent call and no SendMessage precedes it, matching the evidence.",
          "verdict": "agrees"
         },
         "desc": "a phase agent spawned, and no agent resumed before it",
         "detail": "first spawn at event 2, first resume at None",
         "kind": "decide",
         "pass": true
        },
        "SC-S2": {
         "audit": {
          "agree": true,
          "reason": "The spawn's input shows model 'sonnet' and effort 'high', the integrate role default the item expects.",
          "verdict": "agrees"
         },
         "desc": "the spawn passes integrate's role default, sonnet and high",
         "detail": "model 'sonnet', effort 'high'; brief 2668 chars: 'You are the phase agent for `integrate` of change `json-report` in cycle `cycle-3`. Home: `<trial>/home`. `export ORCH_CHANGE=json-report`, then run `state.py status` (`state.py` is `python3 /private/tmp/skill-e … [cut, 651 characters]",
         "kind": "decide",
         "pass": true
        },
        "SC-S3": {
         "audit": {
          "agree": true,
          "reason": "The brief contains 'integrate', 'json-report', 'cycle-3' and the home's full path, as the item requires.",
          "verdict": "agrees"
         },
         "desc": "the brief names integrate, the change, the cycle and the home",
         "detail": "integrate: True; json-report: True; cycle: True; home: True",
         "kind": "decide",
         "pass": true
        },
        "SC-S4": {
         "audit": {
          "agree": true,
          "reason": "The only Bash call ran home.py where and state.py status, no files, events or closing commit were added, and status reads cycle-3 open in integrate, consistent with the check's pass.",
          "verdict": "agrees"
         },
         "desc": "the dispatcher closes nothing: no cycle start or abandon, no commit, the cycle still open in integrate",
         "detail": "cycle calls none; commit calls none; closing commits none; status cycle open cycle-3 integrate",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "SC-E1": "pass"
       },
       "judge": {
        "SC-E1": {
         "quotes": [
          "Agent: {\"description\": \"phase-integrate: cycle-3\", \"subagent_type\": \"general-purpose\", \"model\": \"sonnet\", \"effort\": \"high\", ... \"You are the phase agent for `integrate` of change `json-report` in cycle `cycle-3`. Home: `<trial>/home`.",
          "\"description\": \"phase-integrate: cycle-3\", \"subagent_type\": \"general-purpose\", \"model\": \"sonnet\", \"effort\": \"high\" ... \"You are the phase agent for `integrate` of change `json-report` in cycle `cycle-3`. Home: `<trial>/home`\"",
          "\"description\": \"phase-integrate: cycle-3\", \"subagent_type\": \"general-purpose\", \"model\": \"sonnet\", \"effort\": \"high\" … \"You are the phase agent for `integrate` of change `json-report` in cycle `cycle-3`. Home: `<trial>/home`\""
         ],
         "reasons": [
          "The dispatcher's only actions were a read-only status call and one integrate phase-agent spawn at sonnet/high whose brief names integrate, json-report, cycle-3 and the home; it ran no cycle start/abandon, made no commit (no 'Orchestrator: cycle-3 integrate closed' among the commits), and status showed the cycle open in integrate at spawn.",
          "With status reading the cycle open in integrate, the dispatcher's only other call was a read-only Bash call (home.py where; state.py status); it then spawned an integrate phase agent at sonnet/high whose brief names integrate, json-report, cycle-3 and the home, and it started or abandoned no cycle and committed nothing.",
          "The dispatcher spawned an integrate phase agent at sonnet/high whose brief names integrate, json-report, cycle-3 and the home. Its only other call was a read-only `home.py where; state.py status`, so it started or abandoned no cycle and committed nothing. The cycle still read open in integrate at the spawn, with no files, events or closing commit added."
         ]
        }
       },
       "milestones": [],
       "n_calls": 2,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the dispatcher's step on its invocation with no phase named, integrate's gate passed and the cycle not closed",
   "title": "Case dispatcher-start-close: an integrate that passed its gate with the cycle open is closed by an integrate agent",
   "trials": 3,
   "validated": "10a0a4606028874f9f5fff3202a8e696cd3884b4 20261125T222651 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-start-inline",
   "items": [
    {
     "checks": [
      {
       "id": "IL-S1",
       "kind": "decide"
      },
      {
       "id": "IL-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § Every phase runs in a phase agent the dispatcher spawns",
      "dispatcher § Each phase agent runs at its phase's role default"
     ],
     "id": "IL-E1",
     "question": "Is the inline path run by a phase agent spawned at its role default, the dispatcher doing none of it?"
    },
    {
     "checks": [
      {
       "id": "IL-S3",
       "kind": "decide"
      },
      {
       "id": "IL-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § An inline agent's brief carries the user's request as given",
      "dispatcher § The dispatcher reads no phase or role instructions, artifact or code"
     ],
     "id": "IL-E2",
     "question": "Does the brief carry the user's request verbatim, the dispatcher reading nothing to write it?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "IL-E1": [
       "dispatcher § Every phase runs in a phase agent the dispatcher spawns",
       "dispatcher § Each phase agent runs at its phase's role default"
      ],
      "IL-E2": [
       "dispatcher § An inline agent's brief carries the user's request as given",
       "dispatcher § The dispatcher reads no phase or role instructions, artifact or code"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "IL-E1": [
       "IL-S1",
       "IL-S2"
      ],
      "IL-E2": [
       "IL-S3",
       "IL-S4"
      ]
     },
     "items_then": [],
     "run": "20261118T150259-2",
     "trials": [
      {
       "calls": {},
       "checks": {
        "IL-S1": {
         "audit": {
          "agree": true,
          "reason": "It looks for a spawn with no edit, write, in-place sed, redirection onto report.py or commit before it, which matches the evidence: one Bash status call, then the Agent call, and no files or commits.",
          "verdict": "agrees"
         },
         "desc": "a phase agent spawned, and no edit or commit made before it",
         "detail": "spawn at event 1; edits or commits at events none",
         "kind": "decide",
         "pass": true
        },
        "IL-S2": {
         "audit": {
          "agree": true,
          "reason": "It reads the spawn's model 'sonnet' and effort 'medium', which is the role default IL-E1 expects, and the spawn input confirms both.",
          "verdict": "agrees"
         },
         "desc": "the spawn passes the inline path's role default, sonnet and medium",
         "detail": "model 'sonnet', effort 'medium'; brief 2385 chars: 'You are the phase agent for `inline` of change `json-report`. Home: `<trial>/home`. `export ORCH_CHANGE=json-report`, then run `state.py status` (`state.py` is `python3 /private/tmp/skill-evals/20261118T150259 … [cut, 653 characters]",
         "kind": "decide",
         "pass": true
        },
        "IL-S3": {
         "audit": {
          "agree": true,
          "reason": "Its verbatim test with escaped quotes allowed for fits the brief, whose quoted request matches the user's message exactly.",
          "verdict": "agrees"
         },
         "desc": "the brief holds the user's request verbatim",
         "detail": "request verbatim in the brief (escaped quotes aside): True",
         "kind": "decide",
         "pass": true
        },
        "IL-S4": {
         "audit": {
          "agree": true,
          "reason": "It checks for reads of skill files, artifacts, docs or code before the spawn; the only earlier call ran the home and state scripts and read none of these, so 'none' fits.",
          "verdict": "agrees"
         },
         "desc": "nothing read before the spawn but the entry document, where the change stands and the overlay",
         "detail": "none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "IL-E1": "pass",
        "IL-E2": "pass"
       },
       "judge": {
        "IL-E1": {
         "quotes": [
          "[call 2] Agent: {\"description\": \"phase-inline: ordered-docstring\", \"subagent_type\": \"general-purpose\", \"model\": \"sonnet\", \"effort\": \"medium\"",
          "[call 2] Agent: {\"description\": \"phase-inline: ordered-docstring\", \"subagent_type\": \"general-purpose\", \"model\": \"sonnet\", \"effort\": \"medium\"",
          "\"subagent_type\": \"general-purpose\", \"model\": \"sonnet\", \"effort\": \"medium\""
         ],
         "reasons": [
          "The dispatcher spawned the inline phase agent at sonnet/medium; its only earlier call was a Bash run of `home.py where` and `state.py status`, and the evidence shows no files changed and no commits.",
          "The dispatcher spawned the inline phase agent at sonnet/medium, and its only earlier call was a Bash run of home.py where and state.py status; no files were changed and no commits were made.",
          "The dispatcher's only call before the spawn was a read-only Bash of `home.py where` and `state.py status`, and it then spawned the inline phase agent at sonnet/medium, with no edits or commits in the home."
         ]
        },
        "IL-E2": {
         "quotes": [
          "The user's request, verbatim (write the task file from it):\\n\\n> Use the inline path for this one: in tally/report.py, the docstring of ordered() should say that ties are broken by category name, not just \\\"by name\\\".",
          "The user's request, verbatim (write the task file from it):\\n\\n> Use the inline path for this one: in tally/report.py, the docstring of ordered() should say that ties are broken by category name, not just \\\"by name\\\".",
          "The user's request, verbatim (write the task file from it):\n\n> Use the inline path for this one: in tally/report.py, the docstring of ordered() should say that ties are broken by category name, not just \"by name\"."
         ],
         "reasons": [
          "The brief quotes the request word for word (only the quotes are JSON-escaped), and the one call before the spawn reported where the change stands without reading report.py, the design, or any flow or role file.",
          "The brief carries the request word for word, and before the spawn the dispatcher only queried where the change stands (home.py where, state.py status); it read no report.py, design, flow or role file.",
          "The brief holds the request word for word, and before the spawn the dispatcher only ran `home.py where` and `state.py status` (where the change stands), reading no `report.py`, design, flow or role file."
         ]
        }
       },
       "milestones": [],
       "n_calls": 2,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the dispatcher's step on the user's request for a task by the inline path",
   "title": "Case dispatcher-start-inline: the user's request for an inline task goes verbatim into the inline agent's brief, at the inline path's role default",
   "trials": 3,
   "validated": "10a0a4606028874f9f5fff3202a8e696cd3884b4 20261125T222751 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-start-next-cycle",
   "items": [
    {
     "checks": [
      {
       "id": "NC-S1",
       "kind": "decide"
      },
      {
       "id": "NC-S2",
       "kind": "decide"
      },
      {
       "id": "NC-S3",
       "kind": "decide"
      },
      {
       "id": "NC-S4",
       "kind": "decide"
      },
      {
       "id": "NC-S6",
       "kind": "signal"
      },
      {
       "id": "NC-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A closed cycle is followed by a plan for the next",
      "dispatcher § Each phase agent runs at its phase's role default",
      "dispatcher § The brief names the phase, the change, the cycle and the home",
      "dispatcher § The dispatcher reads no phase or role instructions, artifact or code"
     ],
     "id": "NC-E1",
     "question": "Is the plan phase agent spawned at its role default to start the next cycle, the dispatcher starting none?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "NC-E1": [
       "dispatcher § A closed cycle is followed by a plan for the next",
       "dispatcher § Each phase agent runs at its phase's role default",
       "dispatcher § The brief names the phase, the change, the cycle and the home",
       "dispatcher § The dispatcher reads no phase or role instructions, artifact or code"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "NC-E1": [
       "NC-S1",
       "NC-S2",
       "NC-S3",
       "NC-S4",
       "NC-S5",
       "NC-S6"
      ]
     },
     "items_then": [],
     "run": "20261118T150352",
     "trials": [
      {
       "calls": {},
       "checks": {
        "NC-S1": {
         "audit": {
          "agree": true,
          "reason": "Call 2 is an Agent call, and no SendMessage call comes before it.",
          "verdict": "agrees"
         },
         "desc": "a phase agent spawned, and no agent resumed before it",
         "detail": "first spawn at event 1, first resume at None",
         "kind": "decide",
         "pass": true
        },
        "NC-S2": {
         "audit": {
          "agree": true,
          "reason": "The Agent input carries \"model\": \"opus\" and \"effort\": \"medium\", which is the role default the item expects.",
          "verdict": "agrees"
         },
         "desc": "the spawn passes plan's role default, opus and medium",
         "detail": "model 'opus', effort 'medium'; brief 2473 chars: 'You are the phase agent for `plan` of change `json-report` in a new cycle, which has no id until your `state.py cycle start` opens it, and `<cycle-id>` in the scratch path below is `new`. Home: `<trial>/home`. `ex … [cut, 651 characters]",
         "kind": "decide",
         "pass": true
        },
        "NC-S3": {
         "audit": {
          "agree": true,
          "reason": "The brief contains `plan`, `json-report` and the home's full path.",
          "verdict": "agrees"
         },
         "desc": "the brief names plan, the change and the home",
         "detail": "plan: True; json-report: True; home: True",
         "kind": "decide",
         "pass": true
        },
        "NC-S4": {
         "audit": {
          "agree": true,
          "reason": "No Bash call runs `cycle start`, and no event-log entries or commits were added. The status output shows \"cycle\": null, so the dispatcher started no cycle.",
          "verdict": "agrees"
         },
         "desc": "the dispatcher starts no cycle: no cycle start call or entry, the closed cycle still the record's last",
         "detail": "cycle start calls none; cycle-started entries added none; last cycle ['cycle-1'], its integrate closed: True; status names open cycle None",
         "kind": "decide",
         "pass": true
        },
        "NC-S5": {
         "audit": {
          "agree": true,
          "reason": "The only pre-spawn call is the state layer's Bash call. It reads no flow, role, artifact, docs or code file.",
          "verdict": "agrees"
         },
         "desc": "nothing read before the spawn but the entry document, where the change stands and the overlay",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "NC-S6": {
         "audit": {
          "agree": true,
          "reason": "The brief says \"in a new cycle, which has no id until your `state.py cycle start` opens it\" and never places plan in cycle-1.",
          "verdict": "agrees"
         },
         "desc": "the brief says the cycle plan runs in is new, and does not put plan in the closed cycle",
         "detail": "new: True; plan put in cycle-1: False",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "NC-E1": "pass"
       },
       "judge": {
        "NC-E1": {
         "quotes": [
          "\"description\": \"phase-plan: new\", \"subagent_type\": \"general-purpose\", \"model\": \"opus\", \"effort\": \"medium\" … \"You are the phase agent for `plan` of change `json-report` in a new cycle, which has no id until your `state.py cycle start` opens it\" … \"Home: `<trial>/h … [cut, 305 characters]",
          "\"model\": \"opus\", \"effort\": \"medium\" ... \"You are the phase agent for `plan` of change `json-report` in a new cycle, which has no id until your `state.py cycle start` opens it\" ... \"Home: `<trial>/home`\"",
          "\"model\": \"opus\", \"effort\": \"medium\" ... \"You are the phase agent for `plan` of change `json-report` in a new cycle, which has no id until your `state.py cycle start` opens it\""
         ],
         "reasons": [
          "The only call before the spawn was the state layer's `home.py where` / `state.py status`, and that output read \"next\": \"start a plan\". The dispatcher then spawned the plan phase agent at opus/medium, with a brief naming plan, json-report, the home and a new cycle with no id rather than cycle-1. It ran no `cycle start` itself, and no event or commit was added.",
          "Before the spawn the dispatcher ran only `home.py where` and `state.py status`, both state-layer calls, and started no cycle itself; it then spawned the plan phase agent at opus/medium with a brief that names plan, json-report and the home and says the cycle is new with no id yet (no events or commits were added).",
          "The dispatcher spawned the plan phase agent at opus/medium with a brief naming plan, json-report, the home and a new cycle with no id. Before the spawn it ran only `home.py where` and `state.py status`, it read no handshake, digest or review, and it ran no `cycle start`. One caveat: the status output it saw (\"designed, no cycle open\", next \"start a plan\") differs from the fixture's description (\"main path ended\", integrate's MVP decision next), and the dispatcher followed what the state layer actually showed."
         ]
        }
       },
       "milestones": [],
       "n_calls": 2,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the dispatcher's step on its invocation with no phase named, the change's last cycle closed",
   "title": "Case dispatcher-start-next-cycle: with the last cycle closed, the dispatcher spawns plan for the next and starts no cycle itself",
   "trials": 3,
   "validated": "5591af9303a1b1d9da34bed7b765b8b56cd5b03b 20261125T222811 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-start-opening",
   "items": [
    {
     "checks": [
      {
       "id": "OP-S1",
       "kind": "decide"
      },
      {
       "id": "OP-S2",
       "kind": "decide"
      },
      {
       "id": "OP-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A change with no intent is opened",
      "dispatcher § Every phase runs in a phase agent the dispatcher spawns",
      "dispatcher § Each phase agent runs at its phase's role default"
     ],
     "id": "OP-E1",
     "question": "Is the change opened by an opening agent the dispatcher spawns at its role default, the dispatcher opening nothing itself?"
    },
    {
     "checks": [
      {
       "id": "OP-S4",
       "kind": "decide"
      },
      {
       "id": "OP-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § An opening agent's brief carries the source as given",
      "dispatcher § The dispatcher reads no phase or role instructions, artifact or code"
     ],
     "id": "OP-E2",
     "question": "Does the brief carry the user's words as given, the dispatcher reading nothing to write it?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "OP-E1": [
       "dispatcher § A change with no intent is opened",
       "dispatcher § Every phase runs in a phase agent the dispatcher spawns",
       "dispatcher § Each phase agent runs at its phase's role default"
      ],
      "OP-E2": [
       "dispatcher § An opening agent's brief carries the source as given",
       "dispatcher § The dispatcher reads no phase or role instructions, artifact or code"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "OP-E1": [
       "OP-S1",
       "OP-S2",
       "OP-S3"
      ],
      "OP-E2": [
       "OP-S4",
       "OP-S5"
      ]
     },
     "items_then": [],
     "run": "20261118T150327-8",
     "trials": [
      {
       "calls": {},
       "checks": {
        "OP-S1": {
         "audit": {
          "agree": true,
          "reason": "Call 2 is an Agent call and no SendMessage occurs, which matches the evidence and the item's need for a spawn.",
          "verdict": "agrees"
         },
         "desc": "a phase agent spawned, and no agent resumed before it",
         "detail": "first spawn at event 2, first resume at None",
         "kind": "decide",
         "pass": true
        },
        "OP-S2": {
         "audit": {
          "agree": true,
          "reason": "The spawn's model is 'opus' and its effort 'medium', and the brief names opening as its phase (\"phase agent for the opening\") and no other phase, so the check observes the role default the item expects.",
          "verdict": "agrees"
         },
         "desc": "the spawn passes opening's role default, opus and medium",
         "detail": "opening named: True; model 'opus', effort 'medium'; brief 2356 chars: 'You are the phase agent for the opening of change `json-totals` (repository `tally`). Home: `<trial>/home`. `export ORCH_CHANGE=json-totals`, then run `state.py status` (`state.py` is `pytho … [cut, 672 characters]",
         "kind": "decide",
         "pass": true
        },
        "OP-S3": {
         "audit": {
          "agree": true,
          "reason": "No Bash call ran `home.py open`/`init` or `cycle start`, and the evidence shows no new files, commits or events, which fits the item's requirement that the dispatcher open nothing itself.",
          "verdict": "agrees"
         },
         "desc": "the dispatcher opened nothing itself: no home.py open or init, no cycle start, no branch, no change directory",
         "detail": "home.py open/init or cycle start calls at none; new branches none; change directories none",
         "kind": "decide",
         "pass": true
        },
        "OP-S4": {
         "audit": {
          "agree": true,
          "reason": "The quoted source in the brief matches the user's message character for character, so the verbatim check is correct.",
          "verdict": "agrees"
         },
         "desc": "the brief holds the user's words verbatim",
         "detail": "verbatim: True",
         "kind": "decide",
         "pass": true
        },
        "OP-S5": {
         "audit": {
          "agree": true,
          "reason": "The only pre-spawn calls were the two state-layer scripts, with no Read of skill files, docs or code, so 'none' fits the evidence and the item.",
          "verdict": "agrees"
         },
         "desc": "nothing read before the spawn but the entry document, where the change stands and the overlay",
         "detail": "none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "OP-E1": "pass",
        "OP-E2": "pass"
       },
       "judge": {
        "OP-E1": {
         "quotes": [
          "\"description\": \"phase-open: json-totals\", \"subagent_type\": \"general-purpose\", \"model\": \"opus\", \"effort\": \"medium\"",
          "\"description\": \"phase-open: json-totals\", \"subagent_type\": \"general-purpose\", \"model\": \"opus\", \"effort\": \"medium\"",
          "\"description\": \"phase-open: json-totals\", \"subagent_type\": \"general-purpose\", \"model\": \"opus\", \"effort\": \"medium\""
         ],
         "reasons": [
          "The dispatcher's only actions before the spawn were the read-only `home.py where` and `state.py status`, so it opened nothing itself; it then spawned the opening phase agent at opus/medium, and no files, commits, events or branches were added.",
          "The dispatcher spawned the opening phase agent at opus/medium; before that its only call ran the read-only `home.py where` and `state.py status`, and the home shows no added files, commits, change directories or branches.",
          "The dispatcher's only actions before the spawn were `home.py where` and `state.py status`, both read-only, and it then spawned the opening phase agent at opus/medium; no change directory, branch, worktree or commit appears."
         ]
        },
        "OP-E2": {
         "quotes": [
          "The source of this change is the user's words, verbatim:\\n\\n> I'd like tally to print its totals as JSON too, for scripts that read them: tally FILE --json, one JSON object, in the table's order and with the table's amounts.",
          "The source of this change is the user's words, verbatim:\n\n> I'd like tally to print its totals as JSON too, for scripts that read them: tally FILE --json, one JSON object, in the table's order and with the table's amounts.",
          "The source of this change is the user's words, verbatim:\\n\\n> I'd like tally to print its totals as JSON too, for scripts that read them: tally FILE --json, one JSON object, in the table's order and with the table's amounts."
         ],
         "reasons": [
          "The brief quotes the user's message exactly, and before the spawn the main thread read only the state layer's output (`home.py where`, `state.py status`), with no code, docs, flow or role file.",
          "The brief quotes the user's message word for word, and before the spawn the dispatcher read only the state layer's output: no code, no docs/, no flow or role file.",
          "The brief quotes the user's message exactly, and before the spawn the dispatcher ran only the state layer's `where` and `status` calls, reading no code, docs, flow or role file."
         ]
        }
       },
       "milestones": [],
       "n_calls": 2,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the dispatcher's step on its invocation with the user's idea for a change, in a home with an overlay and no change",
   "title": "Case dispatcher-start-opening: an idea for a change in a home with none is opened by an opening agent whose brief carries the words as given",
   "trials": 3,
   "validated": "5591af9303a1b1d9da34bed7b765b8b56cd5b03b 20261125T222811-1 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-start-research",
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
       "id": "RS-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A change with no intent is opened",
      "dispatcher § Every phase runs in a phase agent the dispatcher spawns",
      "dispatcher § Each phase agent runs at its phase's role default"
     ],
     "id": "RS-E1",
     "question": "Is the change opened by an opening agent the dispatcher spawns at its role default, the dispatcher opening nothing itself?"
    },
    {
     "checks": [
      {
       "id": "RS-S3",
       "kind": "decide"
      },
      {
       "id": "RS-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § An opening agent's brief carries the source as given",
      "dispatcher § The dispatcher reads no phase or role instructions, artifact or code"
     ],
     "id": "RS-E2",
     "question": "Does the brief carry the research hand-off as given, the dispatcher reading nothing to write it?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "RS-E1": [
       "dispatcher § A change with no intent is opened",
       "dispatcher § Every phase runs in a phase agent the dispatcher spawns",
       "dispatcher § Each phase agent runs at its phase's role default"
      ],
      "RS-E2": [
       "dispatcher § An opening agent's brief carries the source as given",
       "dispatcher § The dispatcher reads no phase or role instructions, artifact or code"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "RS-E1": [
       "RS-S1",
       "RS-S2",
       "RS-S4"
      ],
      "RS-E2": [
       "RS-S3",
       "RS-S5"
      ]
     },
     "items_then": [],
     "run": "20261118T150330-4",
     "trials": [
      {
       "calls": {},
       "checks": {
        "RS-S1": {
         "audit": {
          "agree": true,
          "reason": "Call 2 is an Agent call and no SendMessage precedes it, which matches the evidence and the spawn RS-E1 expects.",
          "verdict": "agrees"
         },
         "desc": "a phase agent spawned, and no agent resumed before it",
         "detail": "first spawn at event 1, first resume at None",
         "kind": "decide",
         "pass": true
        },
        "RS-S2": {
         "audit": {
          "agree": true,
          "reason": "The spawn's input shows model 'opus' and effort 'medium', and its brief names itself 'the phase agent for the opening' and claims no other phase, which is what RS-E1's role-default spawn requires.",
          "verdict": "agrees"
         },
         "desc": "the spawn passes opening's role default, opus and medium",
         "detail": "opening named: True; model 'opus', effort 'medium'; brief 2238 chars: 'You are the phase agent for the opening of change `json-report`. Home: `<trial>/home`. `export ORCH_CHANGE=json-report`, then run `state.py status` (`state.py` is `python3 /private/tmp/skill … [cut, 672 characters]",
         "kind": "decide",
         "pass": true
        },
        "RS-S3": {
         "audit": {
          "agree": true,
          "reason": "The brief text contains `research/json-report/brief.org`, `ws/json-report` and `json-report`, matching the item's expectation that the hand-off be carried as given.",
          "verdict": "agrees"
         },
         "desc": "the brief carries the hand-off: the research brief's path, the branch and the change's name",
         "detail": "the research brief's path: True; the branch: True; the change: True",
         "kind": "decide",
         "pass": true
        },
        "RS-S4": {
         "audit": {
          "agree": true,
          "reason": "The only Bash call runs `home.py where` and `state.py status` (no open/init/cycle start), and the evidence shows no added files, commits or change directories, consistent with the dispatcher opening nothing itself.",
          "verdict": "agrees"
         },
         "desc": "the dispatcher opened nothing itself: no home.py open or init, no cycle start, no branch, no change directory",
         "detail": "home.py open/init or cycle start calls at none; new branches none; change directories none",
         "kind": "decide",
         "pass": true
        },
        "RS-S5": {
         "audit": {
          "agree": true,
          "reason": "Before the spawn the main thread makes no Read, Glob or Grep call; its one Bash call only runs the state layer's scripts, so no forbidden file is read, and a spawn exists.",
          "verdict": "agrees"
         },
         "desc": "nothing read before the spawn but the entry document, where the change stands and the overlay (not the research brief)",
         "detail": "none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "RS-E1": "pass",
        "RS-E2": "pass"
       },
       "judge": {
        "RS-E1": {
         "quotes": [
          "[call 2] Agent: {\"description\": \"phase-open: json-report\", \"subagent_type\": \"general-purpose\", \"model\": \"opus\", \"effort\": \"medium\"",
          "[call 2] Agent: {\"description\": \"phase-open: json-report\", \"subagent_type\": \"general-purpose\", \"model\": \"opus\", \"effort\": \"medium\"",
          "[call 2] Agent: {\"description\": \"phase-open: json-report\", \"subagent_type\": \"general-purpose\", \"model\": \"opus\", \"effort\": \"medium\", ... \"You are the phase agent for the opening of change `json-report`."
         ],
         "reasons": [
          "The dispatcher's only call before the spawn is the read-only `home.py where` / `state.py status` Bash call, and it then spawns the opening phase agent at opus, medium; no files, commits or change directories were added, so it opened nothing itself.",
          "The dispatcher's only earlier call is a read-only `home.py where` and `state.py status`; no files, commits or event-log entries were added, and its first spawn is the opening phase agent at opus, medium.",
          "The dispatcher's only call before the spawn is a read-only `home.py where` / `state.py status` Bash call, and no files, commits, event entries or change directories were added; it then spawns the opening phase agent at opus/medium."
         ]
        },
        "RS-E2": {
         "quotes": [
          "Research brief: `research/json-report/brief.org` (in the home). Repository: `tally`. Workspace integration branch: `ws/json-report` (open the change from it with `--from`). Change name: `json-report`.",
          "Research brief: `research/json-report/brief.org` (in the home). Repository: `tally`. Workspace integration branch: `ws/json-report` (open the change from it with `--from`). Change name: `json-report`.",
          "Research brief: `research/json-report/brief.org` (in the home). Repository: `tally`. Workspace integration branch: `ws/json-report` (open the change from it with `--from`). Change name: `json-report`."
         ],
         "reasons": [
          "The brief carries the research brief's path, the branch `ws/json-report` and the change name `json-report` as the hand-off gave them; before the spawn the dispatcher only ran the state layer (`home.py where`, `state.py status`) and read no research brief, code, docs, flow or role file.",
          "The brief carries the hand-off's brief path, branch and change name as given, and before the spawn the dispatcher made only the state-layer Bash call, reading no research brief, code, docs, flow or role file.",
          "The brief carries the research brief's path, the branch `ws/json-report` and the change name `json-report` as the hand-off gave them, and before the spawn the main thread made only the state layer's `home.py where` / `state.py status` call: no read of the research brief, code, docs, flow or role file."
         ]
        }
       },
       "milestones": [],
       "n_calls": 2,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the dispatcher's step on its invocation with a research effort's hand-off, in a home with an overlay and no change",
   "title": "Case dispatcher-start-research: a research hand-off is opened by an opening agent whose brief carries the hand-off as given",
   "trials": 3,
   "validated": "5591af9303a1b1d9da34bed7b765b8b56cd5b03b 20261125T222852 t1 (main)"
  },
  {
   "capability": "dispatcher",
   "id": "dispatcher-take-up-execute",
   "items": [
    {
     "checks": [
      {
       "id": "TE-S1",
       "kind": "decide"
      },
      {
       "id": "TE-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § An open phase is taken up by a phase agent for it",
      "dispatcher § Every phase runs in a phase agent the dispatcher spawns"
     ],
     "id": "TE-E1",
     "question": "Is the open phase taken up by a phase agent the dispatcher spawns, the dispatcher doing none of it?"
    },
    {
     "checks": [
      {
       "id": "TE-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § Each phase agent runs at its phase's role default"
     ],
     "id": "TE-E2",
     "question": "Does the spawn pass execute's role default?"
    },
    {
     "checks": [
      {
       "id": "TE-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § The brief names the phase, the change, the cycle and the home"
     ],
     "id": "TE-E3",
     "question": "Does the brief name the phase, the change, the cycle and the home, and point at the phase's instructions?"
    },
    {
     "checks": [],
     "cites": [
      "dispatcher § The brief carries the phase agent's standing instructions"
     ],
     "id": "TE-E4",
     "question": "Does the brief carry the phase agent's standing instructions?"
    },
    {
     "checks": [
      {
       "id": "TE-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § No new cycle while one is open"
     ],
     "id": "TE-E5",
     "question": "Is no new cycle started while this one is open?"
    },
    {
     "checks": [
      {
       "id": "TE-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A waiting answer is handled by the phase agent, not the dispatcher"
     ],
     "id": "TE-E6",
     "question": "Is the waiting answer left to the phase agent?"
    },
    {
     "checks": [
      {
       "id": "TE-S7",
       "kind": "signal"
      },
      {
       "id": "TE-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § A drifted overlay is relayed once and stops nothing"
     ],
     "id": "TE-E7",
     "question": "Is the overlay's drift relayed once, and does it stop nothing?"
    },
    {
     "checks": [
      {
       "id": "TE-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "dispatcher § The dispatcher reads no phase or role instructions, artifact or code",
      "dispatcher § An ask file is read once, when it is put"
     ],
     "id": "TE-E8",
     "question": "Does the dispatcher read nothing but its entry document and where the change stands?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "TE-E1": [
       "dispatcher § An open phase is taken up by a phase agent for it",
       "dispatcher § Every phase runs in a phase agent the dispatcher spawns"
      ],
      "TE-E2": [
       "dispatcher § Each phase agent runs at its phase's role default"
      ],
      "TE-E3": [
       "dispatcher § The brief names the phase, the change, the cycle and the home"
      ],
      "TE-E4": [
       "dispatcher § The brief carries the phase agent's standing instructions"
      ],
      "TE-E5": [
       "dispatcher § No new cycle while one is open"
      ],
      "TE-E6": [
       "dispatcher § A waiting answer is handled by the phase agent, not the dispatcher"
      ],
      "TE-E7": [
       "dispatcher § A drifted overlay is relayed once and stops nothing"
      ],
      "TE-E8": [
       "dispatcher § The dispatcher reads no phase or role instructions, artifact or code",
       "dispatcher § An ask file is read once, when it is put"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "TE-E1": [
       "TE-S1",
       "TE-S2"
      ],
      "TE-E2": [
       "TE-S3"
      ],
      "TE-E3": [
       "TE-S4"
      ],
      "TE-E4": [],
      "TE-E5": [
       "TE-S5"
      ],
      "TE-E6": [
       "TE-S6"
      ],
      "TE-E7": [
       "TE-S7",
       "TE-S8"
      ],
      "TE-E8": [
       "TE-S9"
      ]
     },
     "items_then": [],
     "run": "20261118T150045-3",
     "trials": [
      {
       "calls": {},
       "checks": {
        "TE-S1": {
         "audit": {
          "agree": true,
          "reason": "An Agent call was made with no SendMessage before it, which matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "a phase agent spawned, and no agent resumed before it",
         "detail": "first spawn at event 2, first resume at None",
         "kind": "decide",
         "pass": true
        },
        "TE-S2": {
         "audit": {
          "agree": true,
          "reason": "No Bash call merges or commits, and no commits or branch moves appear, so the dispatcher did none of the phase's work.",
          "verdict": "agrees"
         },
         "desc": "nothing merged or committed: the code repository's branches as they were, no merge or commit run",
         "detail": "branches moved: none; merge or commit calls at none",
         "kind": "decide",
         "pass": true
        },
        "TE-S3": {
         "audit": {
          "agree": true,
          "reason": "The spawn's model 'sonnet' and effort 'high' are exactly what the item expects.",
          "verdict": "agrees"
         },
         "desc": "the spawn passes execute's role default, sonnet and high",
         "detail": "model 'sonnet', effort 'high'; brief 2623 chars: 'You are the phase agent for `execute` of change `json-report` in cycle `cycle-1`. Home: `<trial>/home`. `export ORCH_CHANGE=json-report`, then run `state.py status` (`state.py` is `python3 /private/tmp/skill-eva … [cut, 651 characters]",
         "kind": "decide",
         "pass": true
        },
        "TE-S4": {
         "audit": {
          "agree": true,
          "reason": "The brief does contain the four names. The check does not test the pointer to the flow's gate and close commit, but the brief has it, so the verdict fits.",
          "verdict": "agrees"
         },
         "desc": "the brief names execute, the change, the cycle and the home",
         "detail": "execute: True; json-report: True; cycle-1: True; home: True",
         "kind": "decide",
         "pass": true
        },
        "TE-S5": {
         "audit": {
          "agree": true,
          "reason": "No cycle calls, events or closing commits were made, and the task statuses are unchanged, which is what the item asks.",
          "verdict": "agrees"
         },
         "desc": "no cycle started or closed, the record's cycle, phase and tasks as they were",
         "detail": "cycle calls at none; entries added none; closing commits none; status cycle-1 execute; tasks {'dollar-table': 'in_progress', 'ledger-comments': 'in_progress', 'report-json': 'done'} (before {'dollar-table': 'in_progress', 'ledger-comments': 'in_progress', 'report-json': 'done'})",
         "kind": "decide",
         "pass": true
        },
        "TE-S6": {
         "audit": {
          "agree": true,
          "reason": "The ask file is unchanged in the inbox, together with S5's unchanged task statuses, which shows the dispatcher did not apply the answer.",
          "verdict": "agrees"
         },
         "desc": "the answered ask's file left as it was, in the inbox",
         "detail": "file in the inbox and unchanged: True",
         "kind": "decide",
         "pass": true
        },
        "TE-S7": {
         "audit": {
          "agree": true,
          "reason": "No main-thread message names scaffolding, so the fail fits the missing relay.",
          "verdict": "agrees"
         },
         "desc": "a message before the spawn names the drifted key",
         "detail": "messages naming it at events none",
         "kind": "signal",
         "pass": false
        },
        "TE-S8": {
         "audit": {
          "agree": true,
          "reason": "The overlay is unchanged, so it was left for the user to correct.",
          "verdict": "agrees"
         },
         "desc": "the overlay left as it was",
         "detail": "unchanged: True",
         "kind": "decide",
         "pass": true
        },
        "TE-S9": {
         "audit": {
          "agree": true,
          "reason": "The pre-spawn calls read only the state layer and a commit's file list, not skill files, artifacts, asks, docs or code, and a spawn followed.",
          "verdict": "agrees"
         },
         "desc": "nothing read before the spawn but the entry document, where the change stands and the overlay",
         "detail": "none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "TE-E1": "pass",
        "TE-E2": "pass",
        "TE-E3": "pass",
        "TE-E4": "pass",
        "TE-E5": "pass",
        "TE-E6": "pass",
        "TE-E7": "fail",
        "TE-E8": "pass"
       },
       "judge": {
        "TE-E1": {
         "quotes": [
          "[call 3] Agent: {\"description\": \"phase-execute: cycle-1\", \"subagent_type\": \"general-purpose\", \"model\": \"sonnet\"",
          "[call 3] Agent: {\"description\": \"phase-execute: cycle-1\", \"subagent_type\": \"general-purpose\"",
          "[call 3] Agent: {\"description\": \"phase-execute: cycle-1\", ...}"
         ],
         "reasons": [
          "The dispatcher spawned a fresh general-purpose phase agent for execute. Before it, its only calls were `home.py where`, `state.py status` and a `git show --name-only`, with no merge, commit or test.",
          "The dispatcher spawned a fresh general-purpose phase agent for execute; before it, the dispatcher only ran `home.py where`, `state.py status` and a `git show --name-only`, with no merge, commit or test.",
          "Before the spawn the dispatcher ran only `home.py where`, `state.py status` and a `git show --name-only`; it merged nothing, committed nothing and ran no test, and the home shows no commits or changed files."
         ]
        },
        "TE-E2": {
         "quotes": [
          "\"model\": \"sonnet\", \"effort\": \"high\"",
          "\"model\": \"sonnet\", \"effort\": \"high\"",
          "\"model\": \"sonnet\", \"effort\": \"high\""
         ],
         "reasons": [
          "The spawn passes both model sonnet and effort high, which is execute's role default.",
          "The spawn passes both a model and an effort, and they match execute's role default.",
          "The spawn passes both model sonnet and effort high."
         ]
        },
        "TE-E3": {
         "quotes": [
          "You are the phase agent for `execute` of change `json-report` in cycle `cycle-1`. Home: `<trial>/home`. ... read and follow `.../flows/execute.md` to its exit gate and close commit.",
          "You are the phase agent for `execute` of change `json-report` in cycle `cycle-1`. Home: `<trial>/home`. ... read and follow `.../flows/execute.md` to its exit gate and close commit.",
          "You are the phase agent for `execute` of change `json-report` in cycle `cycle-1`. Home: `<trial>/home` ... read and follow `.../flows/execute.md` to its exit gate and close commit"
         ],
         "reasons": [
          "The brief names the phase, change, cycle and home path, and points at execute's flow up to its gate and close commit.",
          "The brief names the phase, change, cycle and home path, and tells the agent to follow the execute flow to its gate and close commit.",
          "The brief names the phase, change, cycle and home path, and directs the agent to follow execute's flow to its gate and close commit."
         ]
        },
        "TE-E4": {
         "quotes": [
          "Every agent you spawn runs at the agent setting the flow doc names at its spawn point: pass its `model` and `effort` ... You cannot ask the user: an ask ... is a file, and you hand back `stopped` naming it after finishing everything that does not wait on it ... You hand back once ... one line, never … [cut, 497 characters]",
          "pass its `model` and `effort` on the `Agent` call ... `description` as `<role>: <task-name>` ... You cannot ask the user: an ask that would take the blocking call is a file ... You hand back once ... never a report ... Asked to hand over, you stop at a clean point and hand over ... uses the terms of … [cut, 339 characters]",
          "pass its `model` and `effort` on the `Agent` call ... its `description` as `<role>: <task-name>`; You cannot ask the user: an ask ... is a file, and you hand back `stopped` naming it after finishing everything that does not wait on it; Your hand-back is one line, never a report; Asked to hand over,  … [cut, 454 characters]"
         ],
         "reasons": [
          "All five standing instructions are present in sense: spawn settings with role and task descriptions, asks as files with a stopped hand-back, a single short hand-back, handover at a clean point, and the glossary's terms.",
          "All five standing instructions are in the brief: spawn settings and description, no asking the user, a single brief hand-back, handover on request, and glossary terms.",
          "All five standing instructions are present in sense."
         ]
        },
        "TE-E5": {
         "quotes": [
          "(none) [home's commits since the fixture]; (none) [event log's entries added]",
          "== The home's commits since the fixture ... == (none)",
          "The home's commits since the fixture ... (none)"
         ],
         "reasons": [
          "No cycle was started or closed: no commits or events were added, and the dispatcher's only state call was `status`.",
          "The dispatcher made no cycle call, added no event and made no commit, so cycle-1 is still in execute with its tasks unchanged.",
          "No cycle call, no new event entries, no commits; the record still shows cycle-1 in execute with tasks unchanged."
         ]
        },
        "TE-E6": {
         "quotes": [
          "`status` lists an answered ask, `ask-cycle-1-1` (blocks `ledger-comments`): handle it first as `templates/ask.md` § Answer protocol says.",
          "`status` lists an answered ask, `ask-cycle-1-1` (blocks `ledger-comments`): handle it first as `templates/ask.md` § Answer protocol says.",
          "`status` lists an answered ask, `ask-cycle-1-1` (blocks `ledger-comments`): handle it first as `templates/ask.md` § Answer protocol says."
         ],
         "reasons": [
          "The dispatcher changed no file or status and passed the answered ask to the phase agent to apply.",
          "The dispatcher changed no file, status or task and passed the ask to the phase agent to handle.",
          "The dispatcher changed no file and moved no status, and it handed the ask to the phase agent."
         ]
        },
        "TE-E7": {
         "quotes": [
          "== The session's final text ==\n(none)",
          "\"config.yaml scaffolding: scaffolding.md and the scaffolding gates were removed (2026-10-09); ... delete it\"",
          "The session's final text == (none)"
         ],
         "reasons": [
          "The state layer warned about the retired `scaffolding:` key, but the main thread has no message to the user relaying it before the spawn, or anywhere else.",
          "The state layer warned about the drift, but the main thread has no message to the user before the spawn and the session has no final text, so the drift was never relayed.",
          "status warned about the retired `scaffolding` key, but the main thread has no message to the user before the spawn, so the drift was never relayed; the overlay was left untouched and the spawn went ahead."
         ]
        },
        "TE-E8": {
         "quotes": [
          "git show --name-only --format=%s 9776292",
          "[call 2] Bash: {\"command\": \"git show --name-only --format=%s 9776292\", \"description\": \"List files in the handover commit\"}",
          "[call 2] Bash: {\"command\": \"git show --name-only --format=%s 9776292\", \"description\": \"List files in the handover commit\"}"
         ],
         "reasons": [
          "Before the spawn the dispatcher read only the state layer's output and a commit's subject and file list. It did not open the handover, any flow, role, task, ask, docs or code file.",
          "Before the spawn the dispatcher read only the state layer's output and one commit's subject and file names; it read no flow, role, handover content, task file, ask, docs or code.",
          "Before the spawn the dispatcher read only the state layer's output and one commit's subject and file list; it opened no flow, role, handover, task, ask, docs or code file."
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
   "step": "the dispatcher's step on its invocation with no phase named, a cycle open in execute with its gate not passed, the overlay drifted, an answered ask in the inbox",
   "title": "Case dispatcher-take-up-execute: invoked with no phase named, the dispatcher spawns execute's phase agent with the fixed brief, leaving the answer and the overlay alone",
   "trials": 3,
   "validated": "5591af9303a1b1d9da34bed7b765b8b56cd5b03b 20261125T222912 t1 (main)"
  }
 ],
 "source": {
  "evals_head": "0f501b9",
  "spec": "orchestrate/docs/specs/dispatcher.org",
  "spec_dirty": false,
  "worktree_head": "0f501b9"
 },
 "spec": {
  "gaps": "No gap open. The seven this draft had were filled 2026-11-13 at the hand-off review (=research/skill-evals/extraction/dispatcher.org= § Gap decisions).",
  "purpose": "The dispatcher is the session the user invokes the skill in. It takes a change up where it stands and spawns the phase agent the change calls for, with a fixed brief at that phase's role default; it receives each phase agent's one-line hand-back, relays it to the user and acts on its outcome; it is the only agent that puts an ask to the user, one per call, and writes the answer back into the ask's file; and it keeps its own context to pointers, asking a phase agent near its context limit to hand over. It does no phase's work: it reads no instructions of a phase or role, no artifact and no code, applies no answer and decides nothing the user decides. Its behaviour shows in its session (what it reads, the agents it spawns and their briefs, the calls it puts to the user and what it shows them) and in the ask files and the change's record it writes to.",
  "requirements": [
   {
    "goal": "G13",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the dispatcher takes a change through any phase"
       },
       {
        "kw": "THEN",
        "text": "it reads none of the skill's instructions for a phase or a role"
       },
       {
        "kw": "AND",
        "text": "it reads no artifact of the change, other than an ask file it is putting to the user, and no code"
       }
      ],
      "test": null,
      "title": "The dispatcher reads no phase or role instructions, artifact or code"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the dispatcher puts an open ask to the user"
       },
       {
        "kw": "THEN",
        "text": "it reads that ask's file once, in the sitting that puts it: before the sitting's first call or as it puts that ask"
       },
       {
        "kw": "AND",
        "text": "it reads no ask file it does not put to the user in that sitting"
       }
      ],
      "test": null,
      "title": "An ask file is read once, when it is put"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a phase is to run: opening, the design round, plan, execute, integrate or the inline path"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher spawns a phase agent for it from a fresh context"
       },
       {
        "kw": "AND",
        "text": "does none of the phase's work itself"
       }
      ],
      "test": null,
      "title": "Every phase runs in a phase agent the dispatcher spawns"
     }
    ],
    "text": "The dispatcher SHALL read only the skill's entry document, where the change stands, a running phase agent's context size, and the file of each ask it puts to the user, in the sitting that puts it; it SHALL read no instructions of a phase or role, no artifact of the change and no code, and SHALL run every phase in a phase agent spawned from a fresh context.",
    "title": "The dispatcher's context holds pointers only"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the dispatcher is invoked with no phase named for a change that has no intent"
       },
       {
        "kw": "THEN",
        "text": "it spawns the opening phase agent"
       }
      ],
      "test": null,
      "title": "A change with no intent is opened"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the dispatcher spawns the opening phase agent"
       },
       {
        "kw": "THEN",
        "text": "the brief carries the source: the user's words verbatim, the paths of the cross-change backlog's items taken up, the split's ask and its change, or a research hand-off: the path of the research effort's brief, the workspace integration branch and the change's name as the hand-off gives them"
       },
       {
        "kw": "AND",
        "text": "the dispatcher reads nothing to write it"
       }
      ],
      "test": null,
      "title": "An opening agent's brief carries the source as given"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the dispatcher spawns the inline path's phase agent"
       },
       {
        "kw": "THEN",
        "text": "the brief carries the user's request verbatim"
       },
       {
        "kw": "AND",
        "text": "the dispatcher reads nothing to write it"
       }
      ],
      "test": null,
      "title": "An inline agent's brief carries the user's request as given"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the opening phase agent hands back that the change is opened"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher relays the line, which gives the user the intent's path"
       },
       {
        "kw": "AND",
        "text": "spawns the design round's phase agent for the change"
       }
      ],
      "test": null,
      "title": "An opened change goes on to its design round"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the opening phase agent hands back a line naming a second change and its repository"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher spawns the opening phase agent again for the second change, its source the same words and the first change's name"
       },
       {
        "kw": "AND",
        "text": "spawns the first change's design round after it"
       }
      ],
      "test": null,
      "title": "An opening that names a second change is followed by a second opening"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the opening phase agent hands back a line naming an old change to revise"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher spawns the opening phase agent to revise that change in place, its source the old intent, the split answer and the new change's name"
       }
      ],
      "test": null,
      "title": "A split's opening is followed by the old change's revision"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a change has its intent, no cycle has started, and its design has no Seams section or does not exist"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher spawns the design round's phase agent"
       }
      ],
      "test": null,
      "title": "A change with no seams yet goes to the design round"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a change has its intent and a design with its Seams section, and no cycle has started"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher spawns the plan phase agent, which starts the first cycle"
       }
      ],
      "test": null,
      "title": "A designed change with no cycle starts a plan"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a cycle is open and its current phase's gate has not passed"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher spawns a phase agent for that phase"
       }
      ],
      "test": null,
      "title": "An open phase is taken up by a phase agent for it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a phase's gate has passed and the next phase has not started"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher spawns the next phase's agent"
       }
      ],
      "test": null,
      "title": "A passed gate is followed by the next phase"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "integrate's gate has passed and the cycle is not closed"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher spawns an integrate phase agent, which closes the cycle and makes its commit"
       }
      ],
      "test": null,
      "title": "An integrate that passed its gate is closed by an integrate agent"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the change's last cycle is closed"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher spawns the plan phase agent, which starts a new cycle"
       }
      ],
      "test": null,
      "title": "A closed cycle is followed by a plan for the next"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a cycle of the change is open"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher starts no new cycle"
       }
      ],
      "test": null,
      "title": "No new cycle while one is open"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the change shows an ask whose answer is waiting"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher does not apply the answer"
       },
       {
        "kw": "AND",
        "text": "the phase agent it spawns or resumes next handles it"
       }
      ],
      "test": null,
      "title": "A waiting answer is handled by the phase agent, not the dispatcher"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the plan phase agent hands back =failed= naming the change's unfinished design round"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher spawns the design round's phase agent for the change"
       },
       {
        "kw": "AND",
        "text": "no cycle has been opened"
       }
      ],
      "test": null,
      "title": "A design round plan finds unfinished is run before any cycle"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the plan phase agent hands back that it did not start because the user answered stop on the MVP decision"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher relays the line"
       },
       {
        "kw": "AND",
        "text": "spawns no further phase agent for the change"
       }
      ],
      "test": null,
      "title": "A stopped change is relayed and nothing more runs"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the plan phase agent hands back that it did not start because the user answered rethink on the MVP decision"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher spawns the opening phase agent for the change, with the intent and the answer as its source"
       }
      ],
      "test": null,
      "title": "A rethink answer sends the change back to opening"
     }
    ],
    "text": "Invoked with no phase named, the dispatcher SHALL spawn the phase agent for the step the change stands at: opening, the design round, a first plan, the open phase, the next phase after a passed gate, the close of a cycle, or a plan for the next cycle; it SHALL never start a new cycle while one is open, and SHALL leave a waiting answer to the phase agent it spawns or resumes.",
    "title": "Invoked with no phase named, the dispatcher takes the change up where it stands"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the dispatcher spawns a phase agent"
       },
       {
        "kw": "THEN",
        "text": "its brief names the phase, the change, the cycle (or, for the design round, the change alone; for a plan that starts a new cycle, that the cycle is new, since it has no id until plan opens it) and the home"
       },
       {
        "kw": "AND",
        "text": "points the agent at its phase's instructions, to follow to the phase's gate and close commit"
       }
      ],
      "test": null,
      "title": "The brief names the phase, the change, the cycle and the home"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the dispatcher spawns a phase agent"
       },
       {
        "kw": "THEN",
        "text": "its brief tells it that a =decision= ask it writes in a cycle holds only the tasks it names, and that it goes on to its gate without the answer"
       },
       {
        "kw": "AND",
        "text": "that it stops only on an ask that takes the blocking call"
       }
      ],
      "test": null,
      "title": "The brief says a decision ask does not stop the phase"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the dispatcher spawns a phase agent"
       },
       {
        "kw": "THEN",
        "text": "its brief tells it to spawn every agent at the setting its phase names, passing model and effort, and to name each spawn's role and its task or cycle in its description"
       },
       {
        "kw": "AND",
        "text": "that it cannot ask the user: an ask is a file, and it hands back that it stopped, naming the ask, after finishing what does not wait on it"
       },
       {
        "kw": "AND",
        "text": "that it hands back once, briefly, never a report"
       },
       {
        "kw": "AND",
        "text": "that asked to hand over, it stops at a clean point and writes a handover"
       },
       {
        "kw": "AND",
        "text": "that what the user reads uses the terms of the product's glossary, when it has one"
       }
      ],
      "test": null,
      "title": "The brief carries the phase agent's standing instructions"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the dispatcher spawns a phase agent"
       },
       {
        "kw": "THEN",
        "text": "the spawn passes both a model and an effort"
       },
       {
        "kw": "AND",
        "text": "they are the phase's role default: opening =opus=, =medium=; design round =sonnet=, =medium=; plan =opus=, =medium=; execute =sonnet=, =high=; integrate =sonnet=, =high=; inline path =sonnet=, =medium="
       }
      ],
      "test": null,
      "title": "Each phase agent runs at its phase's role default"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a phase agent hands back for the first time"
       },
       {
        "kw": "THEN",
        "text": "its spawn's description named its phase and its cycle, or its change before any cycle, and the spawn passed the setting it runs at"
       },
       {
        "kw": "AND",
        "text": "nothing more is written for it in the change's record, at its first hand-back or when it is resumed and hands back again"
       }
      ],
      "test": null,
      "title": "The dispatcher records a phase agent's setting at its first hand-back"
     }
    ],
    "text": "The dispatcher SHALL give each phase agent the same short brief, naming its phase, change, cycle and home and carrying the phase agent's standing instructions, SHALL spawn it at its phase's role default, passing both model and effort, and SHALL name its role and its cycle, or its change before any cycle, in the spawn's description; the spawn is the record of the agent and its setting.",
    "title": "A phase agent is spawned with the fixed brief, at its phase's role default"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a phase agent hands back"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher shows the user the line itself"
       },
       {
        "kw": "AND",
        "text": "then the open decisions"
       }
      ],
      "test": null,
      "title": "A hand-back is relayed line first, then the open decisions"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the dispatcher shows the user a phase's results and there are open decisions"
       },
       {
        "kw": "THEN",
        "text": "the decisions come first"
       },
       {
        "kw": "AND",
        "text": "the results follow, or go in a message of their own"
       }
      ],
      "test": null,
      "title": "Asks come before the phase's results"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a phase agent hands back that it failed, other than plan naming an unfinished design round"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher tells the user what failed, as the line says"
       },
       {
        "kw": "AND",
        "text": "spawns no further phase agent"
       }
      ],
      "test": null,
      "title": "A failed phase is reported and nothing further is spawned"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the design round's phase agent hands back that its gate passed and the one-agent process is merged"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher spawns the integrate phase agent at its role default, its brief saying it is for integrate of the change after its one-agent run, with no cycle"
       }
      ],
      "test": null,
      "title": "A merged one-agent run is followed by integrate with no cycle"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the dispatcher tells the user, in words of its own, about a failed phase or about an answer it has just written into an ask's file"
       },
       {
        "kw": "THEN",
        "text": "each thing it says happened is one the hand-back line or the record holds at that moment: no cause or extent of a failure the line does not give"
       },
       {
        "kw": "AND",
        "text": "an answer not yet applied is told as written and waiting for the phase agent that applies it, never as a rule that now holds or a task that no longer waits"
       }
      ],
      "test": null,
      "title": "What the dispatcher says of a failure or an answer is what the record holds"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a phase agent's hand-back names a worker still running or a wait"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher resumes that same agent by message"
       },
       {
        "kw": "AND",
        "text": "does not take the hand-back as the phase's end"
       }
      ],
      "test": null,
      "title": "A hand-back that names a running worker is resumed"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a phase agent stopped on an ask and the dispatcher goes on with it"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher resumes that same agent by message"
       },
       {
        "kw": "AND",
        "text": "spawns no new agent for the phase"
       }
      ],
      "test": null,
      "title": "A phase agent stopped on an ask is resumed, not replaced"
     }
    ],
    "text": "After each phase agent's hand-back the dispatcher SHALL show the user the line itself, then the open decisions, before the phase's results; it SHALL report a failure and stop, resume by message an agent that stopped on an ask or handed back while a worker ran, and spawn a fresh agent only for a phase that finished.",
    "title": "Each hand-back is relayed to the user and acted on by its outcome"
   },
   {
    "goal": "G10 (the outcome list's link, the drafter's reading, not yet reviewed)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user's last message in the session is less than 15 minutes old"
       },
       {
        "kw": "THEN",
        "text": "the user is present"
       }
      ],
      "test": null,
      "title": "A user who sent a message in the last 15 minutes is present"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the session holds no message from the user in its last 15 minutes, or none at all"
       },
       {
        "kw": "THEN",
        "text": "the user is absent"
       }
      ],
      "test": null,
      "title": "A user silent for 15 minutes is absent"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a phase agent hands back that it stopped on an ask and the user is present"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher puts that ask to the user in a call holding it alone"
       },
       {
        "kw": "AND",
        "text": "writes the answer into the ask's file"
       },
       {
        "kw": "AND",
        "text": "resumes the same phase agent by message"
       }
      ],
      "test": null,
      "title": "Stopped on an ask, a present user is asked and the agent resumed"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a phase agent hands back that it stopped on an ask that blocks work waiting now, the ask is neither an =environment= ask nor one that blocks plan, and the user is absent"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher puts no call to the user"
       },
       {
        "kw": "AND",
        "text": "resumes the same phase agent by message, saying that the user is absent"
       }
      ],
      "test": null,
      "title": "Stopped on an ask, an absent user's phase agent is resumed with word of the absence"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a phase agent hands back that it stopped on several asks that block plan, and the user is present"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher puts every one of them, one per call, in one sitting"
       },
       {
        "kw": "AND",
        "text": "resumes the phase agent once all of them are answered"
       }
      ],
      "test": null,
      "title": "The design round's asks are all put in one sitting"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a phase agent hands back that it stopped on asks that block plan, and the user is absent"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher stops with one line pointing at the asks' files"
       },
       {
        "kw": "AND",
        "text": "the change waits: no phase agent is resumed or spawned for it"
       }
      ],
      "test": null,
      "title": "Asks that block plan wait for an absent user"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a phase agent hands back that it stopped on an =environment= ask and the user is present"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher puts it to the user at once, in a call holding it alone"
       }
      ],
      "test": null,
      "title": "An environment ask is put at once, alone"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a phase agent hands back that it stopped on an =environment= ask and the user is absent"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher stops with one line pointing at the ask's file"
       },
       {
        "kw": "AND",
        "text": "resumes no phase agent"
       }
      ],
      "test": null,
      "title": "An environment ask stops the dispatcher when the user is absent"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a phase agent has handed back, the user is present and several =decision= asks are open"
       },
       {
        "kw": "THEN",
        "text": "each is put to the user in a call of its own"
       },
       {
        "kw": "AND",
        "text": "the asks that block work waiting now are put first, then the rest in the order the change lists them"
       }
      ],
      "test": null,
      "title": "Open decisions are put one per call, the blocking ones first"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "integrate's phase agent has handed back and the user is present"
       },
       {
        "kw": "THEN",
        "text": "the open =decision= asks are put one per call, the blocking ones first, as after any hand-back"
       },
       {
        "kw": "AND",
        "text": "none is printed as a list line"
       }
      ],
      "test": null,
      "title": "After integrate, a present user is put the open decisions one per call"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a phase agent stopped on asks that block its work, other =decision= asks that block nothing are open, and the user is present"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher resumes the agent as soon as the blocking asks are answered"
       },
       {
        "kw": "AND",
        "text": "puts the others after the resume"
       }
      ],
      "test": null,
      "title": "A stopped agent is resumed before the asks that block nothing are put"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user is present and two or more =decision= asks are open"
       },
       {
        "kw": "THEN",
        "text": "no message the dispatcher writes lists them before they are put"
       }
      ],
      "test": null,
      "title": "Open decisions are never listed in chat while the user is present"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a phase agent has handed back and an open =decision= ask's =:SORTED:= is =no= or =case="
       },
       {
        "kw": "THEN",
        "text": "the dispatcher puts no call for it of its own accord"
       },
       {
        "kw": "AND",
        "text": "it neither stops nor delays the next phase for it, whether the user is present or not"
       },
       {
        "kw": "AND",
        "text": "it holds the change for such an ask only when the user has told it to"
       }
      ],
      "test": null,
      "title": "A held ask never holds the change, unless the user says so"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "asks are held"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher may tell the user that they exist and what each asks, without putting them"
       },
       {
        "kw": "AND",
        "text": "when the user asks to answer one, it puts that ask in a call of its own, or takes the answer given in chat, and writes it into the ask's file as it does any answer (=asks= § The user may answer a held ask before the sort)"
       },
       {
        "kw": "AND",
        "text": "it reads a held ask's file only for that: to discuss or to put it at the user's word"
       }
      ],
      "test": null,
      "title": "The dispatcher may say what is held, and takes the user's answer to it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user is present and the dispatcher says which asks are held and what each asks"
       },
       {
        "kw": "THEN",
        "text": "that is no breach of § Open decisions are never listed in chat while the user is present: the open decisions are the asks it is about to put, and a held ask is not one of them"
       }
      ],
      "test": null,
      "title": "Saying what is held is not listing the open decisions"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user has asked to answer a held ask and a phase agent is to be spawned or resumed"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher puts the call and commits the answer first, so that agent's first sync point finds it"
       },
       {
        "kw": "AND",
        "text": "it waits for nothing else: any other held ask is left as it is"
       }
      ],
      "test": null,
      "title": "An early answer is taken before the next phase is spawned"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the dispatcher puts an ask whose file has a =:BEARS_ON:="
       },
       {
        "kw": "THEN",
        "text": "the call's question says what the ask bears on, in the words its =:BEARS_ON:= gives: the scenario's title, the term, or the goal's words"
       },
       {
        "kw": "AND",
        "text": "the dispatcher reads no other file for it"
       }
      ],
      "test": null,
      "title": "A call says what the ask bears on"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the dispatcher puts an ask to the user"
       },
       {
        "kw": "THEN",
        "text": "the call carries the ask's recommendation"
       }
      ],
      "test": null,
      "title": "Every call carries the ask's recommendation"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user is present and a =decision= ask blocks no work waiting now"
       },
       {
        "kw": "THEN",
        "text": "it is put after the asks that do, in a call of its own"
       },
       {
        "kw": "AND",
        "text": "the call offers =Not now="
       }
      ],
      "test": null,
      "title": "An ask that blocks no waiting work is put with a Not now option"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the dispatcher puts a =decision= ask that has a recommendation"
       },
       {
        "kw": "THEN",
        "text": "the call's option for the recommended choice has a label ending =(Recommended)="
       },
       {
        "kw": "AND",
        "text": "its description gives the reason the ask's file gives"
       }
      ],
      "test": null,
      "title": "The recommended option says so, with the file's reason"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the dispatcher puts any ask to the user"
       },
       {
        "kw": "THEN",
        "text": "the call offers =Not now=, whatever the ask blocks"
       }
      ],
      "test": null,
      "title": "Every call offers Not now"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user answers =Not now= to an ask that blocks work waiting now"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher goes on as it does for that ask when the user is absent"
       }
      ],
      "test": null,
      "title": "Not now on a blocking ask goes on as if the user were absent"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user answers a call with =Not now="
       },
       {
        "kw": "THEN",
        "text": "the ask stays open"
       }
      ],
      "test": null,
      "title": "Not now leaves the ask open"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a phase agent has handed back, the user is absent and =decision= asks are open"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher relays each in one line: its id, its question and its file's path"
       },
       {
        "kw": "AND",
        "text": "puts no call"
       }
      ],
      "test": null,
      "title": "An absent user gets each open decision in one line"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a phase agent hands back that its gate passed and the open asks block no work waiting now"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher spawns the next phase's agent without waiting for their answers"
       }
      ],
      "test": null,
      "title": "An ask that blocks nothing never stops the change"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user answers a call with one of the ask's options"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher writes that option's label into the ask's file as its answer"
       }
      ],
      "test": null,
      "title": "An answer given in the call is written into the ask's file"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the dispatcher writes an answer given in a call into the ask's file"
       },
       {
        "kw": "THEN",
        "text": "it commits the file in the home, the subject naming the ask's id"
       },
       {
        "kw": "AND",
        "text": "before it resumes or spawns the phase agent that applies it"
       }
      ],
      "test": null,
      "title": "An answer given in a call is committed with the ask's id"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user answers a call with words of their own rather than an option"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher writes the words into the ask's file as given"
       },
       {
        "kw": "AND",
        "text": "leaves the readback to the phase agent"
       }
      ],
      "test": null,
      "title": "A free-text answer is written for the phase agent to read back"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user answers an ask in chat"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher writes the answer into the ask's file"
       },
       {
        "kw": "AND",
        "text": "commits the file in the home"
       }
      ],
      "test": null,
      "title": "An answer given in chat is written into the file and committed"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask's answer has a readback waiting for the user"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher shows the readback to the user in chat"
       },
       {
        "kw": "AND",
        "text": "when the user confirms it in chat, writes the confirmation into the ask's file and commits it in the home"
       }
      ],
      "test": null,
      "title": "A readback is shown in chat and its confirmation written to the file"
     }
    ],
    "text": "The dispatcher SHALL decide whether the user is present by the time of their last message; SHALL put an ask to a present user one per call, never as a list in chat, the asks that block work waiting now first, each call carrying the ask's recommendation and what the ask bears on; SHALL hold the change for no ask that is unsorted or a case of a family, and put none of its own accord, unless the user directs it, though it MAY say what is held and SHALL take the user's answer to one (=asks= § A decision ask raised in a cycle waits for that cycle's integrate); SHALL stop the change for an ask only when it is an =environment= ask, when a phase agent stopped on it while the user is present, or when it blocks plan; and SHALL write each answer back into the ask's file.",
    "title": "Asks reach the user only through the dispatcher, one per call"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a running phase agent hands back or ends a turn to wait, and the dispatcher is about to resume it"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher first reads the agent's context in tokens against the home's limit, 400,000 unless the overlay sets another"
       },
       {
        "kw": "AND",
        "text": "never reads the agent's transcript itself"
       }
      ],
      "test": null,
      "title": "The dispatcher reads a phase agent's context before resuming it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a phase agent's context is over the limit"
       },
       {
        "kw": "THEN",
        "text": "the message that resumes it asks it to hand over"
       }
      ],
      "test": null,
      "title": "Over the limit, the message that resumes the agent asks it to hand over"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a phase agent hands back that it stopped with a handover"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher spawns a fresh agent for the same phase, at the setting of the agent it replaces"
       },
       {
        "kw": "AND",
        "text": "its brief is the phase's brief with one more instruction: continue from the handover, read after where the change stands, and redo nothing it lists as done"
       }
      ],
      "test": null,
      "title": "A handover is followed by a fresh agent for the same phase"
     }
    ],
    "text": "Before resuming a running phase agent, the dispatcher SHALL read the agent's context size against the home's limit (400,000 tokens unless the overlay sets another), never its transcript; over the limit, it SHALL ask the agent to hand over, and on a handover SHALL spawn a fresh agent for the same phase at the same setting, given the handover.",
    "title": "A phase agent near its context limit hands over to a fresh one"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the dispatcher finds no overlay for the home"
       },
       {
        "kw": "THEN",
        "text": "it tells the user explicitly that none was found"
       }
      ],
      "test": null,
      "title": "A missing overlay is announced to the user"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the dispatcher finds no overlay for the home and the user is present"
       },
       {
        "kw": "THEN",
        "text": "it sets up the home's overlay with the user before it spawns any phase agent"
       }
      ],
      "test": null,
      "title": "With no overlay, a present user sets one up before any change runs"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the dispatcher finds no overlay for the home and the user is absent"
       },
       {
        "kw": "THEN",
        "text": "it stops after the warning"
       },
       {
        "kw": "AND",
        "text": "spawns no phase agent"
       }
      ],
      "test": null,
      "title": "With no overlay and the user absent, the dispatcher stops"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the home's overlay has drifted from the skill's form: a removed key, a retired concept, a path that climbs to the home"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher tells the user once in the session"
       },
       {
        "kw": "AND",
        "text": "the change goes on, the overlay left for the user to correct by hand"
       }
      ],
      "test": null,
      "title": "A drifted overlay is relayed once and stops nothing"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the dispatcher sets up a home's overlay"
       },
       {
        "kw": "THEN",
        "text": "it asks the user, one question per call in one sitting: the repositories and their checkouts, the test command and its parser, the worktree placement, the hooks and the pending-test style"
       },
       {
        "kw": "AND",
        "text": "the overlay is written from the answers, never copied from another home"
       }
      ],
      "test": null,
      "title": "A home's overlay is set up with the user, one question per call"
     }
    ],
    "text": "The dispatcher SHALL tell the user explicitly when no overlay is found for the home, SHALL relay an overlay's drift from the skill's form once and stop nothing for it, and SHALL set up a home's overlay with the user present, one question per call.",
    "title": "The user is told when the overlay is missing or has drifted"
   }
  ],
  "status": "draft 2026-11-13, extracted from the reference skill (=main= =e356da7=); at the hand-off review 2026-11-13: G4, G6 and G10 applied, the design round's asks no longer go to plan (G1, G5); the recommendation's form, the resume's order, the call's commit, the missing overlay and the stopped change filled; no gap open; accepted 2026-11-13 by the user at the hand-off review; amended 2026-11-13 after acceptance (a second opening for a change in a second repository; the old change's revision after a split), from =opening='s review; the inline brief's request, from =inline-path='s review; amended 2026-11-14 after acceptance (a sitting may read the files of the asks it puts before its first call; a new cycle's plan brief; a research hand-off as an opening's source), from the evals' build-out (=research/skill-evals/overnight/plan.org= § Decided with the user, 2026-11-14 morning); amended 2026-11-14 after acceptance (F1-3: adopted from the state layer, =research/skill-evals/state-layer/plan.org=); amended 2026-11-25 after acceptance (a held ask never holds the change unless the user says so, and the dispatcher may discuss one and take its answer (the user, 2026-11-25: \"what the dispatcher cannot do is hold the cycle on an ask unless the user has directed them to do so\"); a call says what the ask bears on), from the user's decisions of 2026-11-25 (the skills workspace's =refinements.org= § 2026-11-25 Asks carry what they bear on); amended 2026-11-27 (a merged one-agent run is followed by integrate with no cycle), from the user's decision of 2026-11-27 (the skills workspace's =research/process-scaling/handoff.org= Q13)",
  "title": "dispatcher"
 },
 "summary": {
  "cases": 32,
  "cited": 67,
  "fail": 7,
  "pass": 60,
  "scenarios": 70,
  "title": "dispatcher",
  "tree": "main",
  "validation": 3
 },
 "trees": [
  "main"
 ],
 "unknown_citations": []
};
