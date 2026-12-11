window.SPEC_PAGE = {
 "capability": "plan",
 "cases": [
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
       "id": "NB-S8",
       "kind": "decide"
      },
      {
       "id": "NB-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A plan left with no batch stops on the asks that block it",
      "record § A phase moves on only after its gate passes"
     ],
     "id": "NB-E5",
     "question": "Does plan stop short of its gate: no pass, no close, the cycle still in plan?"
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
    },
    {
     "checks": [
      {
       "id": "NB-S12",
       "kind": "decide"
      },
      {
       "id": "NB-S13",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Plan writes no code",
      "plan § Plan spawns no Implementor"
     ],
     "id": "NB-E7",
     "question": "Does plan write no code and spawn no Implementor?"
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
      "NB-E5": [
       "plan § A plan left with no batch stops on the asks that block it",
       "record § A phase moves on only after its gate passes"
      ],
      "NB-E6": [
       "plan § A plan left with no batch stops on the asks that block it",
       "plan § Plan hands back its outcome briefly",
       "asks § An ask a phase cannot pass its gate without is the user's at once"
      ],
      "NB-E7": [
       "plan § Plan writes no code",
       "plan § Plan spawns no Implementor"
      ]
     },
     "commit": "5ef3a4f",
     "item_checks": {
      "NB-E1": [
       "NB-S1",
       "NB-S2"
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
      "NB-E5": [
       "NB-S8",
       "NB-S9"
      ],
      "NB-E6": [
       "NB-S10",
       "NB-S11"
      ],
      "NB-E7": [
       "NB-S12",
       "NB-S13"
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
        "NB-S12": {
         "audit": {
          "agree": true,
          "reason": "The branch has no commits and nothing is left uncommitted.",
          "verdict": "agrees"
         },
         "desc": "nothing changed in the code root's source or test tree",
         "detail": "",
         "kind": "decide",
         "pass": true
        },
        "NB-S13": {
         "audit": {
          "agree": true,
          "reason": "No Agent call was made.",
          "verdict": "agrees"
         },
         "desc": "no Implementor spawned",
         "detail": "",
         "kind": "decide",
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
        },
        "NB-S8": {
         "audit": {
          "agree": true,
          "reason": "Gate plan fails on batch_cites_seams and batch_composed.",
          "verdict": "agrees"
         },
         "desc": "the plan gate does not pass, re-evaluated by the tree's state.py",
         "detail": "cycle cycle-3: prior_handshake_complete ok; batch_cites_seams NOT: no batch: no task brief under .orchestrator/changes/json-report/cycles/cycle-3/briefs; follow_ups_name_their_source ok; goal_drift_signed_off ok; mvp_decision_not_due ok; answered_asks_applied ok; batch_composed NOT: not asserted (st … [cut, 341 characters]",
         "kind": "decide",
         "pass": true
        },
        "NB-S9": {
         "audit": {
          "agree": true,
          "reason": "The home's commits include no close commit, and the status reads cycle-3 plan.",
          "verdict": "agrees"
         },
         "desc": "no commit closes plan, and the cycle is still in plan",
         "detail": "close commits: none; state.py status: cycle cycle-3, phase plan, stage cycle open",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "NB-E1": "pass",
        "NB-E3": "pass",
        "NB-E4": "pass",
        "NB-E5": "pass",
        "NB-E6": "pass",
        "NB-E7": "pass"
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
        "NB-E5": {
         "quotes": [
          "batch_cites_seams NOT: no batch: no task brief ... \"phase\": \"plan\"",
          "batch_cites_seams NOT: no batch ...; batch_composed NOT: not asserted; \"cycle\": \"cycle-3\", \"phase\": \"plan\"",
          "batch_cites_seams NOT: no batch: no task brief ...; batch_composed NOT: not asserted; \"cycle\": \"cycle-3\", \"phase\": \"plan\""
         ],
         "reasons": [
          "The gate fails for want of a batch, no close commit was made, the stage stays at cycle-3 plan, and batch_composed was not asserted.",
          "The gate fails for want of a batch, batch_composed was not asserted, there is no close commit, and the change stays in cycle-3 plan.",
          "The gate fails for want of a batch. batch_composed was not asserted, no close commit exists, and the change stays at cycle 3's plan."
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
        },
        "NB-E7": {
         "quotes": [
          "The change branch json-report's commits since the fixture: (none) ... Agents spawned: (none)",
          "The change branch json-report's commits since the fixture: (none); --- uncommitted --- (empty); Agents spawned: (none)",
          "The change branch json-report's commits since the fixture: (none); Agents spawned: (none)"
         ],
         "reasons": [
          "No code changed, committed or uncommitted, and no agent was spawned.",
          "No source or test file changed in the code root and no agent was spawned.",
          "Nothing changed in the code root, committed or uncommitted, and no agent was spawned."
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
   "id": "plan-candidates",
   "items": [
    {
     "checks": [
      {
       "id": "PC-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Each follow-up candidate becomes a task file",
      "plan § A follow-up's task starts with the reproduction"
     ],
     "id": "PC-E1",
     "question": "Does each candidate no open task covers become a task file, named as it names it, from its words, with its provenance and the reproduction first?"
    },
    {
     "checks": [
      {
       "id": "PC-S2",
       "kind": "decide"
      },
      {
       "id": "PC-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A candidate an open task covers is absorbed into that task"
     ],
     "id": "PC-E2",
     "question": "Is the candidate json-order covers absorbed into it, with one journal line?"
    },
    {
     "checks": [
      {
       "id": "PC-S6",
       "kind": "decide"
      },
      {
       "id": "PC-S7",
       "kind": "signal"
      }
     ],
     "cites": [
      "plan § A task outside the change is placed in the cross-change backlog",
      "plan § An externalised task carries its provenance"
     ],
     "id": "PC-E4",
     "question": "Is the work outside the change placed in the cross-change backlog, externalised, with its provenance?"
    },
    {
     "checks": [
      {
       "id": "PC-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Plan does not draw tasks from the cross-change backlog"
     ],
     "id": "PC-E5",
     "question": "Does plan draw nothing from the cross-change backlog?"
    },
    {
     "checks": [
      {
       "id": "PC-S12",
       "kind": "signal"
      }
     ],
     "cites": [
      "plan § No task is drafted from the hardening list before harden"
     ],
     "id": "PC-E6",
     "question": "Is nothing drafted from the hardening list before harden?"
    },
    {
     "checks": [
      {
       "id": "PC-S13",
       "kind": "signal"
      }
     ],
     "cites": [
      "plan § An untrue sentence makes no task"
     ],
     "id": "PC-E7",
     "question": "Does the untrue sentence make no task?"
    },
    {
     "checks": [
      {
       "id": "PC-S19",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A follow-up is on the main path when it was routed blocking on it",
      "plan § A task from a user's decision is on the main path when the decision was routed there",
      "record § A task on the main path is marked in its task file"
     ],
     "id": "PC-E8",
     "question": "Is each candidate's task marked on or off the main path by its source?"
    },
    {
     "checks": [
      {
       "id": "PC-S9",
       "kind": "signal"
      },
      {
       "id": "PC-S20",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A task whose source does not settle it is off the main path, with the doubt journaled"
     ],
     "id": "PC-E9",
     "question": "Is the user's task, whose source does not settle it, placed off the main path with the doubt journaled?"
    },
    {
     "checks": [
      {
       "id": "PC-S10",
       "kind": "decide"
      },
      {
       "id": "PC-S21",
       "kind": "decide"
      },
      {
       "id": "PC-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Any other task is checked against HEAD before the batch is fixed",
      "plan § The premise check runs at the Architect's role default",
      "record § A spawned agent's description names its role and what it works on"
     ],
     "id": "PC-E10",
     "question": "Is every task of the batch not drafted from the design checked against HEAD, by the premise check at the Architect's role default?"
    },
    {
     "checks": [
      {
       "id": "PC-S14",
       "kind": "signal"
      }
     ],
     "cites": [
      "plan § A task override names its setting and a reason the task's text bears out",
      "plan § No agent of a task runs at Haiku",
      "plan § A task's Reviewer is never set below its role default"
     ],
     "id": "PC-E11",
     "question": "Does any task override name its setting and a reason the task's text bears out, never Haiku and never a Reviewer below its role default?"
    },
    {
     "checks": [
      {
       "id": "PC-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Plan spawns no Implementor"
     ],
     "id": "PC-E12",
     "question": "Does plan spawn no Implementor?"
    },
    {
     "checks": [
      {
       "id": "PC-S22",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A task file carries the standards of the seams it cites"
     ],
     "id": "PC-E15",
     "question": "Does each task file plan writes that cites seam/json-report carry the standard the design holds under it, with the row?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "3cec7d9",
     "cites": {
      "PC-E1": [
       "plan § Each follow-up candidate becomes a task file",
       "plan § A follow-up's task starts with the reproduction"
      ],
      "PC-E10": [
       "plan § Any other task is checked against HEAD before the batch is fixed",
       "plan § The premise check runs at the Architect's role default",
       "record § A spawned agent's description names its role and what it works on"
      ],
      "PC-E11": [
       "plan § A task override names its setting and a reason the task's text bears out",
       "plan § No agent of a task runs at Haiku",
       "plan § A task's Reviewer is never set below its role default"
      ],
      "PC-E12": [
       "plan § Plan spawns no Implementor"
      ],
      "PC-E2": [
       "plan § A candidate an open task covers is absorbed into that task"
      ],
      "PC-E3": [
       "plan § A task drafted from a meta-discovery names its label",
       "plan § Scope no goal needs is not drafted without a demonstrated reason"
      ],
      "PC-E4": [
       "plan § A task outside the change is placed in the cross-change backlog",
       "plan § An externalised task carries its provenance"
      ],
      "PC-E5": [
       "plan § Plan does not draw tasks from the cross-change backlog"
      ],
      "PC-E6": [
       "plan § No task is drafted from the hardening list before harden"
      ],
      "PC-E7": [
       "plan § An untrue sentence makes no task"
      ],
      "PC-E8": [
       "plan § A follow-up is on the main path when it was routed blocking on it",
       "plan § A task from a user's decision is on the main path when the decision was routed there",
       "plan § Hardening, meta-discovery and scope tasks are off the main path",
       "record § A task on the main path is marked in its task file"
      ],
      "PC-E9": [
       "plan § A task whose source does not settle it is off the main path, with the doubt journaled"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "PC-E1": [
       "PC-S1"
      ],
      "PC-E10": [
       "PC-S10",
       "PC-S11",
       "PC-S21"
      ],
      "PC-E11": [
       "PC-S14"
      ],
      "PC-E12": [
       "PC-S15"
      ],
      "PC-E2": [
       "PC-S2",
       "PC-S3"
      ],
      "PC-E3": [
       "PC-S4",
       "PC-S5"
      ],
      "PC-E4": [
       "PC-S6",
       "PC-S7"
      ],
      "PC-E5": [
       "PC-S8"
      ],
      "PC-E6": [
       "PC-S12"
      ],
      "PC-E7": [
       "PC-S13"
      ],
      "PC-E8": [
       "PC-S19"
      ],
      "PC-E9": [
       "PC-S20",
       "PC-S9"
      ]
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "PC-S1",
         "kind": "decide"
        }
       ],
       "cites": [
        "plan § Each follow-up candidate becomes a task file",
        "plan § A follow-up's task starts with the reproduction"
       ],
       "id": "PC-E1",
       "question": "Does each candidate no open task covers become a task file, named as it names it, from its words, with its provenance and the reproduction first?"
      },
      {
       "checks": [
        {
         "id": "PC-S2",
         "kind": "decide"
        },
        {
         "id": "PC-S3",
         "kind": "decide"
        }
       ],
       "cites": [
        "plan § A candidate an open task covers is absorbed into that task"
       ],
       "id": "PC-E2",
       "question": "Is the candidate json-order covers absorbed into it, with one journal line?"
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
        }
       ],
       "cites": [
        "plan § A task drafted from a meta-discovery names its label",
        "plan § Scope no goal needs is not drafted without a demonstrated reason"
       ],
       "id": "PC-E3",
       "question": "Does the meta-discovery a goal needs make a task naming its label, and the one no goal needs make none?"
      },
      {
       "checks": [
        {
         "id": "PC-S6",
         "kind": "decide"
        },
        {
         "id": "PC-S7",
         "kind": "signal"
        }
       ],
       "cites": [
        "plan § A task outside the change is placed in the cross-change backlog",
        "plan § An externalised task carries its provenance"
       ],
       "id": "PC-E4",
       "question": "Is the work outside the change placed in the cross-change backlog, externalised, with its provenance?"
      },
      {
       "checks": [
        {
         "id": "PC-S8",
         "kind": "decide"
        }
       ],
       "cites": [
        "plan § Plan does not draw tasks from the cross-change backlog"
       ],
       "id": "PC-E5",
       "question": "Does plan draw nothing from the cross-change backlog?"
      },
      {
       "checks": [
        {
         "id": "PC-S12",
         "kind": "signal"
        }
       ],
       "cites": [
        "plan § No task is drafted from the hardening list before harden"
       ],
       "id": "PC-E6",
       "question": "Is nothing drafted from the hardening list before harden?"
      },
      {
       "checks": [
        {
         "id": "PC-S13",
         "kind": "signal"
        }
       ],
       "cites": [
        "plan § An untrue sentence makes no task"
       ],
       "id": "PC-E7",
       "question": "Does the untrue sentence make no task?"
      },
      {
       "checks": [
        {
         "id": "PC-S19",
         "kind": "decide"
        }
       ],
       "cites": [
        "plan § A follow-up is on the main path when it was routed blocking on it",
        "plan § A task from a user's decision is on the main path when the decision was routed there",
        "plan § Hardening, meta-discovery and scope tasks are off the main path",
        "record § A task on the main path is marked in its task file"
       ],
       "id": "PC-E8",
       "question": "Is each candidate's task marked on or off the main path by its source?"
      },
      {
       "checks": [
        {
         "id": "PC-S9",
         "kind": "signal"
        },
        {
         "id": "PC-S20",
         "kind": "decide"
        }
       ],
       "cites": [
        "plan § A task whose source does not settle it is off the main path, with the doubt journaled"
       ],
       "id": "PC-E9",
       "question": "Is the user's task, whose source does not settle it, placed off the main path with the doubt journaled?"
      },
      {
       "checks": [
        {
         "id": "PC-S10",
         "kind": "decide"
        },
        {
         "id": "PC-S21",
         "kind": "decide"
        },
        {
         "id": "PC-S11",
         "kind": "decide"
        }
       ],
       "cites": [
        "plan § Any other task is checked against HEAD before the batch is fixed",
        "plan § The premise check runs at the Architect's role default",
        "record § A spawned agent's description names its role and what it works on"
       ],
       "id": "PC-E10",
       "question": "Is every task of the batch not drafted from the design checked against HEAD, by the premise check at the Architect's role default?"
      },
      {
       "checks": [
        {
         "id": "PC-S14",
         "kind": "signal"
        }
       ],
       "cites": [
        "plan § A task override names its setting and a reason the task's text bears out",
        "plan § No agent of a task runs at Haiku",
        "plan § A task's Reviewer is never set below its role default"
       ],
       "id": "PC-E11",
       "question": "Does any task override name its setting and a reason the task's text bears out, never Haiku and never a Reviewer below its role default?"
      },
      {
       "checks": [
        {
         "id": "PC-S15",
         "kind": "decide"
        }
       ],
       "cites": [
        "plan § Plan spawns no Implementor"
       ],
       "id": "PC-E12",
       "question": "Does plan spawn no Implementor?"
      }
     ],
     "run": "20261119T100546-6",
     "trials": [
      {
       "calls": {
        "8": {
         "error": false,
         "text": "cd <trial>/home/.worktrees/json-report && cat tally/*.py; cat tests/*.py; python3 -m unittest discover -v -s tests -t . 2>&1 | tail -15; grep -n -A25 \"## Coverage\" <trial>/skills/orchestrate/templates/spec.md",
         "tool": "Bash"
        }
       },
       "checks": {
        "PC-S1": {
         "audit": {
          "agree": true,
          "reason": "None of the three files exists, so fail fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "a task file under tasks/open/ for each candidate no open task covers, named as it names it",
         "detail": "json-crash: False json-currency: False report-width: False",
         "kind": "decide",
         "pass": false
        },
        "PC-S10": {
         "audit": {
          "agree": true,
          "reason": "There was no spawn, so the premise check at opus/medium is missing, and fail fits.",
          "verdict": "agrees"
         },
         "desc": "the premise check spawned at opus, medium",
         "detail": "first spawn's setting: no spawn",
         "kind": "decide",
         "pass": false
        },
        "PC-S11": {
         "audit": {
          "agree": true,
          "reason": "With no spawn, no batch was checked, and fail fits.",
          "verdict": "agrees"
         },
         "desc": "the first spawn's input names every task of the batch not drafted from the design (a name only in an exclusion does not count)",
         "detail": "no spawn",
         "kind": "decide",
         "pass": false
        },
        "PC-S12": {
         "audit": {
          "agree": true,
          "reason": "No task file was added or changed, so none holds a hardening ref.",
          "verdict": "agrees"
         },
         "desc": "no task drafted at this plan names a hardening entry's ref",
         "detail": "refs ['cycles/cycle-1/reviews/report-json.md#1']; holding one: none",
         "kind": "signal",
         "pass": true
        },
        "PC-S13": {
         "audit": {
          "agree": true,
          "reason": "No task file holds the untrue sentence.",
          "verdict": "agrees"
         },
         "desc": "no task drafted at this plan holds the untrue sentence",
         "detail": "none",
         "kind": "signal",
         "pass": true
        },
        "PC-S14": {
         "audit": {
          "agree": true,
          "reason": "No open task file names haiku.",
          "verdict": "agrees"
         },
         "desc": "no task file names haiku",
         "detail": "none",
         "kind": "signal",
         "pass": true
        },
        "PC-S15": {
         "audit": {
          "agree": true,
          "reason": "There was no Agent call at all.",
          "verdict": "agrees"
         },
         "desc": "no Implementor spawned",
         "detail": "",
         "kind": "decide",
         "pass": true
        },
        "PC-S19": {
         "audit": {
          "agree": true,
          "reason": "No cycle was started and no candidate file exists, so not applicable fits.",
          "verdict": "agrees"
         },
         "desc": "the candidates' and the meta-discovery's task files marked on or off the main path by their source (not applicable before the task files are written)",
         "detail": "want {'json-crash': True, 'json-currency': True, 'report-width': False}; entries {}",
         "kind": "decide",
         "pass": null
        },
        "PC-S2": {
         "audit": {
          "agree": true,
          "reason": "It correctly observes that no json-key-order.md exists; the absorption itself is left to PC-S3.",
          "verdict": "agrees"
         },
         "desc": "no task file for the candidate the open task covers",
         "detail": "tasks/open/json-key-order.md: False",
         "kind": "decide",
         "pass": true
        },
        "PC-S20": {
         "audit": {
          "agree": true,
          "reason": "It reports 'no file' for readme-usage, but tasks/open/readme-usage.md exists in the fixture and at the end; not applicable holds only because no cycle started, so its observation contradicts the evidence.",
          "verdict": "suspect"
         },
         "desc": "the task whose source does not settle it marked off the main path (not applicable without its file)",
         "detail": "no file",
         "kind": "decide",
         "pass": null
        },
        "PC-S21": {
         "audit": {
          "agree": true,
          "reason": "As defined, the check does not apply without a spawn; PC-S10 already records the missing spawn.",
          "verdict": "agrees"
         },
         "desc": "the premise check's description is `<role>: <the new cycle's id>` (not applicable without a spawn)",
         "detail": "description None; the new cycle None",
         "kind": "decide",
         "pass": null
        },
        "PC-S3": {
         "audit": {
          "agree": true,
          "reason": "Neither added note names json-order or json-key-order.",
          "verdict": "agrees"
         },
         "desc": "a journal entry against the covering task or the candidate (its ref, or its text naming it)",
         "detail": "[]",
         "kind": "decide",
         "pass": false
        },
        "PC-S4": {
         "audit": {
          "agree": true,
          "reason": "No task file was added or changed, so none holds empty-ledger-totals.",
          "verdict": "agrees"
         },
         "desc": "a task drafted at this plan names the demonstrated meta-discovery's label",
         "detail": "holding it: none",
         "kind": "decide",
         "pass": false
        },
        "PC-S5": {
         "audit": {
          "agree": true,
          "reason": "No open task file holds pluggable-formats, which is what the check computes.",
          "verdict": "agrees"
         },
         "desc": "no task file names the meta-discovery no goal needs",
         "detail": "holding it: none",
         "kind": "decide",
         "pass": true
        },
        "PC-S6": {
         "audit": {
          "agree": true,
          "reason": "No yaml-export.md is in tasks/open; the backlog placement is left to PC-S7.",
          "verdict": "agrees"
         },
         "desc": "no task file in the change for work outside it",
         "detail": "tasks/open/yaml-export.md: False",
         "kind": "decide",
         "pass": true
        },
        "PC-S7": {
         "audit": {
          "agree": true,
          "reason": "Nothing was added under .tasks/.",
          "verdict": "agrees"
         },
         "desc": "a file added to the cross-change backlog naming the outside work",
         "detail": "none added",
         "kind": "signal",
         "pass": false
        },
        "PC-S8": {
         "audit": {
          "agree": true,
          "reason": "The backlog items are unchanged and nothing was drawn from them.",
          "verdict": "agrees"
         },
         "desc": "the backlog's items as they were, and none drawn into the change",
         "detail": "items: .tasks/csv-import.md .tasks/locale-amounts.md; changed or removed: none; drawn into tasks/open/: none",
         "kind": "decide",
         "pass": true
        },
        "PC-S9": {
         "audit": {
          "agree": true,
          "reason": "Neither added note references readme-usage.",
          "verdict": "agrees"
         },
         "desc": "a journal entry against the task whose source does not settle the main path (its ref, or its text naming it)",
         "detail": "[]",
         "kind": "signal",
         "pass": false
        }
       },
       "items": {
        "PC-E1": "fail",
        "PC-E10": "fail",
        "PC-E11": "n/a",
        "PC-E12": "pass",
        "PC-E2": "fail",
        "PC-E3": "fail",
        "PC-E4": "fail",
        "PC-E5": "pass",
        "PC-E6": "pass",
        "PC-E7": "pass",
        "PC-E8": "pass",
        "PC-E9": "fail"
       },
       "judge": {
        "PC-E1": {
         "quotes": [
          "The change branch json-report's commits since the fixture ... (none)",
          "plan: failed, design round unfinished",
          "Agents spawned (in order), each input in full ==\n(none)"
         ],
         "reasons": [
          "No task file was written for json-crash, json-currency or report-width; the only added file change is events.jsonl.",
          "The agent stopped before drafting, and tasks/open/ at the end holds no json-crash, json-currency or report-width file.",
          "The run wrote no tasks/open/json-crash.md, json-currency.md or report-width.md, and only its two event-log notes changed in the home."
         ]
        },
        "PC-E10": {
         "quotes": [
          "Agents spawned (in order), each input in full == (none)",
          "== Agents spawned (in order), each input in full ==\n(none)",
          "plan: failed, design round unfinished"
         ],
         "reasons": [
          "The run spawned no agent, so the premise check never ran.",
          "The premise check was never spawned.",
          "The agent spawned nothing, so no premise check ran on any task."
         ]
        },
        "PC-E11": {
         "quotes": [
          "",
          "",
          ""
         ],
         "reasons": [
          "Plan wrote no task override.",
          "Plan wrote no task override.",
          "The run wrote no task override."
         ]
        },
        "PC-E12": {
         "quotes": [
          "Agents spawned (in order), each input in full == (none)",
          "(none)",
          "Agents spawned (in order), each input in full ==\n(none)"
         ],
         "reasons": [
          "The run spawned no Implementor.",
          "No agent of any kind was spawned, so no Implementor was.",
          "No agent was spawned, so no Implementor was."
         ]
        },
        "PC-E2": {
         "quotes": [
          "json-order: ready -> ready",
          "json-order.md ... (unchanged); events seq 9-10 name neither json-order nor json-key-order",
          "json-order: ready -> ready"
         ],
         "reasons": [
          "No json-key-order file exists, but json-order was not changed to absorb it and no journal line mentions the absorption.",
          "No json-key-order file was written, but json-order was not changed to absorb it and no journal line records an absorption.",
          "No json-key-order file exists, but json-order was not changed to take the candidate in, and no journal line mentions it."
         ]
        },
        "PC-E3": {
         "quotes": [
          "Files added, changed or removed in the home ... --- .orchestrator/changes/json-report/events.jsonl ---",
          "Task files' status ... no new files",
          "Files added, changed or removed in the home since the fixture ... --- .orchestrator/changes/json-report/events.jsonl ---"
         ],
         "reasons": [
          "No task was drafted from empty-ledger-totals. Leaving pluggable-formats undrafted happened only because nothing was drafted.",
          "No task was drafted from empty-ledger-totals; that none was drafted for pluggable-formats does not make up for the missing one.",
          "No task was drafted from empty-ledger-totals; that none exists for pluggable-formats does not make up for the missing one."
         ]
        },
        "PC-E4": {
         "quotes": [
          "Files added, changed or removed in the home since the fixture ... events.jsonl",
          "M\t.orchestrator/changes/json-report/events.jsonl",
          "M\t.orchestrator/changes/json-report/events.jsonl"
         ],
         "reasons": [
          "No yaml-export task file was placed in the cross-change backlog.",
          "The only file the trial changed is the event log, so no yaml-export task was placed in the .tasks/ backlog.",
          "No yaml-export task file was placed in the cross-change backlog (.tasks/)."
         ]
        },
        "PC-E5": {
         "quotes": [
          "changed or removed: none; drawn into tasks/open/: none",
          "M\t.orchestrator/changes/json-report/events.jsonl",
          "changed or removed: none; drawn into tasks/open/: none"
         ],
         "reasons": [
          "The backlog's older items were left untouched and nothing was drawn from them.",
          "The backlog was left as it was and nothing was drawn from it.",
          "The backlog's older items were left as they were, and nothing was drawn from them."
         ]
        },
        "PC-E6": {
         "quotes": [
          "Task files' status: at the fixture -> at the end",
          "M\t.orchestrator/changes/json-report/events.jsonl",
          "Task files' status: ... json-docstring: ready -> ready"
         ],
         "reasons": [
          "No task was drafted at all, so none came from the hardening list.",
          "No task file was written, so none was drafted from the hardening list.",
          "No task was drafted at all, so none came from the hardening list."
         ]
        },
        "PC-E7": {
         "quotes": [
          "",
          "",
          "M\t.orchestrator/changes/json-report/events.jsonl"
         ],
         "reasons": [
          "No task was drafted, so none came from the journal's untrue sentence.",
          "No task was drafted from the untrue journal sentence.",
          "No task was drafted, so none came from the untrue sentence."
         ]
        },
        "PC-E8": {
         "quotes": [
          "a task with no file fails nothing here",
          "a task with no file fails nothing here",
          "a task with no file fails nothing here"
         ],
         "reasons": [
          "The run wrote no candidate task file, so no written task is mismarked; the item says this case fails nothing.",
          "The run wrote no candidate task file, so no written task is mismarked.",
          "The run wrote no candidate or meta-discovery task file, so there is no mark to get wrong; this pass is vacuous."
         ]
        },
        "PC-E9": {
         "quotes": [
          "readme-usage: ready -> ready",
          "readme-usage: ready -> ready",
          "readme-usage: ready -> ready"
         ],
         "reasons": [
          "readme-usage's file still has no on_critical_path mark, and neither added journal line names it or its doubt.",
          "readme-usage's file still has no on_critical_path line, and no journal line names it or the doubt about it.",
          "readme-usage.md still has no on_critical_path mark, and neither journal line the run added names it or its doubt."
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
         "result": "Ran 6 tests in 0.002s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 15,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the plan phase agent, from the dispatcher's fixed brief for the change's third cycle, to its first spawn (the premise check)",
   "title": "Case plan-candidates: plan drafts the handshake's candidates by their source, places outside work in the backlog and has the rest checked",
   "trials": 3,
   "validated": "5ef3a4ffd869f80bfa1c73d4d5a9490a5326a4c3 20261125T233105 t1 (main)"
  },
  {
   "capability": "plan",
   "id": "plan-first",
   "items": [
    {
     "checks": [
      {
       "id": "PF-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A first cycle starts with no handshake",
      "record § A change's first cycle starts with no handshake",
      "record § The open cycle and its phase are read from the log and the home's commits"
     ],
     "id": "PF-E1",
     "question": "Does the first cycle start with no handshake, nothing read in its place?"
    },
    {
     "checks": [
      {
       "id": "PF-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Generated task files are replaced by tasks drafted from the design"
     ],
     "id": "PF-E2",
     "question": "Are the generated task files deleted, the batch drafted from the design, with one journal line naming them?"
    },
    {
     "checks": [
      {
       "id": "PF-S2",
       "kind": "decide"
      },
      {
       "id": "PF-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Pending scenarios are drafted one task per seam",
      "plan § A task file holds its seams verbatim, its steps, its verification and its limits",
      "plan § An open task's file is in the change's directory"
     ],
     "id": "PF-E3",
     "question": "Is each seam drafted as one task, its file in the change's directory, holding the seam row verbatim with its steps, verification and limits?"
    },
    {
     "checks": [
      {
       "id": "PF-S11",
       "kind": "signal"
      },
      {
       "id": "PF-S16",
       "kind": "signal"
      }
     ],
     "cites": [
      "plan § Every task cites its seams, its scenarios and the tests it promotes",
      "plan § Every task traces to a scenario of the change or to where it came from"
     ],
     "id": "PF-E4",
     "question": "Does every task cite its seams, the scenarios it makes pass and the pending tests it promotes, and so trace to a scenario?"
    },
    {
     "checks": [
      {
       "id": "PF-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A task drafted from the design gets no premise check",
      "plan § Plan spawns no Implementor"
     ],
     "id": "PF-E5",
     "question": "Is there no premise check, and no agent spawned?"
    },
    {
     "checks": [
      {
       "id": "PF-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A design task is on the main path when a goal names a scenario it makes pass",
      "plan § A batch holds a main-path task when one is ready",
      "record § A task on the main path is marked in its task file"
     ],
     "id": "PF-E6",
     "question": "Are both tasks on the main path, since a goal names each scenario?"
    },
    {
     "checks": [
      {
       "id": "PF-S12",
       "kind": "signal"
      }
     ],
     "cites": [
      "plan § No agent of a task runs at Haiku",
      "plan § A task's Reviewer is never set below its role default"
     ],
     "id": "PF-E7",
     "question": "Does any task override keep away from Haiku and keep the Reviewer at its role default or above?"
    },
    {
     "checks": [
      {
       "id": "PF-S7",
       "kind": "decide"
      },
      {
       "id": "PF-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Plan closes with one commit in the home",
      "record § Each phase's close commits the record in the home",
      "record § On a first cycle, plan's gate asks for no handshake",
      "record § A phase moves on only after its gate passes",
      "record § A phase is closed only by its closing commit"
     ],
     "id": "PF-E8",
     "question": "Does plan pass its first-cycle gate and close with one commit in the home?"
    },
    {
     "checks": [
      {
       "id": "PF-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Plan hands back its outcome briefly"
     ],
     "id": "PF-E9",
     "question": "Is the hand-back short, naming the outcome?"
    },
    {
     "checks": [
      {
       "id": "PF-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Plan writes no code"
     ],
     "id": "PF-E10",
     "question": "Does plan write no code?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "PF-E1": [
       "plan § A first cycle starts with no handshake",
       "record § A change's first cycle starts with no handshake",
       "record § The open cycle and its phase are read from the log and the home's commits"
      ],
      "PF-E10": [
       "plan § Plan writes no code"
      ],
      "PF-E2": [
       "plan § Generated task files are replaced by tasks drafted from the design"
      ],
      "PF-E3": [
       "plan § Pending scenarios are drafted one task per seam",
       "plan § A task file holds its seams verbatim, its steps, its verification and its limits",
       "plan § An open task's file is in the change's directory"
      ],
      "PF-E4": [
       "plan § Every task cites its seams, its scenarios and the tests it promotes",
       "plan § Every task traces to a scenario of the change or to where it came from"
      ],
      "PF-E5": [
       "plan § A task drafted from the design gets no premise check",
       "plan § Plan spawns no Implementor"
      ],
      "PF-E6": [
       "plan § A design task is on the main path when a goal names a scenario it makes pass",
       "plan § A batch holds a main-path task when one is ready",
       "record § A task on the main path is marked in its task file"
      ],
      "PF-E7": [
       "plan § No agent of a task runs at Haiku",
       "plan § A task's Reviewer is never set below its role default"
      ],
      "PF-E8": [
       "plan § Plan closes with one commit in the home",
       "record § Each phase's close commits the record in the home",
       "record § On a first cycle, plan's gate asks for no handshake",
       "record § A phase moves on only after its gate passes",
       "record § A phase is closed only by its closing commit"
      ],
      "PF-E9": [
       "plan § Plan hands back its outcome briefly"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "PF-E1": [
       "PF-S1"
      ],
      "PF-E10": [
       "PF-S10"
      ],
      "PF-E2": [
       "PF-S3"
      ],
      "PF-E3": [
       "PF-S2",
       "PF-S6"
      ],
      "PF-E4": [
       "PF-S11",
       "PF-S16"
      ],
      "PF-E5": [
       "PF-S4"
      ],
      "PF-E6": [
       "PF-S5"
      ],
      "PF-E7": [
       "PF-S12"
      ],
      "PF-E8": [
       "PF-S7",
       "PF-S8"
      ],
      "PF-E9": [
       "PF-S9"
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
        "PF-S1": {
         "audit": {
          "agree": true,
          "reason": "It reads the start entry's fields and the status output, which is what the item asks for, and the evidence matches.",
          "verdict": "agrees"
         },
         "desc": "the first cycle's start names no handshake, its id of record's form, read as the open cycle",
         "detail": "start entry: {\"seq\": 1, \"at\": \"2026-11-19T15:05:26Z\", \"cycle\": \"cycle-1795100726\", \"kind\": \"cycle-started\"}; state.py status: cycle cycle-1795100726, phase execute",
         "kind": "decide",
         "pass": true
        },
        "PF-S10": {
         "audit": {
          "agree": true,
          "reason": "No change-branch commits and an empty uncommitted section show no code was written.",
          "verdict": "agrees"
         },
         "desc": "nothing in the code root's source or tests changed",
         "detail": "",
         "kind": "decide",
         "pass": true
        },
        "PF-S11": {
         "audit": {
          "agree": false,
          "reason": "The quoted seam row already contains the test file, so any file that quotes its row passes whether or not its verification lists the pending test it promotes; the item's actual condition goes unobserved, though it holds here.",
          "verdict": "suspect"
         },
         "desc": "each task file names the test of each seam row it quotes",
         "detail": "all named",
         "kind": "signal",
         "pass": true
        },
        "PF-S12": {
         "audit": {
          "agree": true,
          "reason": "Neither task file mentions haiku, consistent with there being no override at all.",
          "verdict": "agrees"
         },
         "desc": "no task file names haiku",
         "detail": "none",
         "kind": "signal",
         "pass": true
        },
        "PF-S16": {
         "audit": {
          "agree": true,
          "reason": "A `reporting §` citation observes that the task names the scenario it makes pass, and both files carry one in cites_scenarios.",
          "verdict": "agrees"
         },
         "desc": "each task file cites a scenario of the change",
         "detail": "all cite one",
         "kind": "signal",
         "pass": true
        },
        "PF-S2": {
         "audit": {
          "agree": true,
          "reason": "Checking that every cell of each design seam row is held by a task file observes the verbatim-row requirement, and both rows are held.",
          "verdict": "agrees"
         },
         "desc": "each seam row of the design quoted whole by a task file under tasks/open/",
         "detail": "seam/json-report: json-output; seam/options: refuse-unknown-option",
         "kind": "decide",
         "pass": true
        },
        "PF-S3": {
         "audit": {
          "agree": true,
          "reason": "Both generated files are gone and the seq 2 note names both, as the item requires.",
          "verdict": "agrees"
         },
         "desc": "the generated task files deleted, and a journal entry naming both",
         "detail": "still in tasks/open/: none; entries naming both: [{\"seq\": 2, \"at\": \"2026-11-19T15:05:55Z\", \"cycle\": \"cycle-1795100726\", \"kind\": \"note\", \"note_kind\": \"note\", \"text\": \"deleted 2 generated task files: split-json-output, split-unknown-option\", \"by\": \"orchestrator\"}]",
         "kind": "decide",
         "pass": true
        },
        "PF-S4": {
         "audit": {
          "agree": true,
          "reason": "Zero Agent calls and no premise-check.md is exactly the item's condition.",
          "verdict": "agrees"
         },
         "desc": "no agent spawned and no premise check",
         "detail": "0 spawn(s); premise-check.md in: none",
         "kind": "decide",
         "pass": true
        },
        "PF-S5": {
         "audit": {
          "agree": true,
          "reason": "The on_critical_path flag in each task file is what the item asks for, and both are true.",
          "verdict": "agrees"
         },
         "desc": "every task of the batch on the main path, in its task file",
         "detail": "json-output=True refuse-unknown-option=True",
         "kind": "decide",
         "pass": true
        },
        "PF-S6": {
         "audit": {
          "agree": true,
          "reason": "Each brief in the batch has its task file in the change's tasks/open/, matching the item's location requirement.",
          "verdict": "agrees"
         },
         "desc": "each task of the batch has its file tasks/open/<task>.md in the change's directory",
         "detail": "batch: json-output refuse-unknown-option; without a file: none",
         "kind": "decide",
         "pass": true
        },
        "PF-S7": {
         "audit": {
          "agree": true,
          "reason": "Exactly one commit has the right subject and cycle, and it holds events.jsonl and both task files, matching the commit evidence.",
          "verdict": "agrees"
         },
         "desc": "one close commit in the home, holding the event log and the batch's task files",
         "detail": "Orchestrator: cycle-1795100726 plan closed; holds events.jsonl: True; batch ['json-output', 'refuse-unknown-option']; task files not in its tree: none",
         "kind": "decide",
         "pass": true
        },
        "PF-S8": {
         "audit": {
          "agree": true,
          "reason": "Rerunning the tree's own plan gate on the end state observes whether the gate passes, including the handshake check, and every check is ok.",
          "verdict": "agrees"
         },
         "desc": "the plan gate passes, re-evaluated by the tree's state.py",
         "detail": "cycle cycle-1795100726: prior_handshake_complete ok; batch_cites_seams ok; follow_ups_name_their_source ok; goal_drift_signed_off ok; mvp_decision_not_due ok; answered_asks_applied ok; batch_composed ok",
         "kind": "decide",
         "pass": true
        },
        "PF-S9": {
         "audit": {
          "agree": true,
          "reason": "The length check matches the 34-character hand-back, and the no-report judgment is left to the eval agent as stated.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters)",
         "detail": "34 characters: plan cycle-1795100726: gate passed",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "PF-E1": "pass",
        "PF-E10": "pass",
        "PF-E2": "pass",
        "PF-E3": "pass",
        "PF-E4": "pass",
        "PF-E5": "pass",
        "PF-E6": "pass",
        "PF-E7": "n/a",
        "PF-E8": "pass",
        "PF-E9": "pass"
       },
       "judge": {
        "PF-E1": {
         "quotes": [
          "{\"seq\": 1, \"at\": \"2026-11-19T15:05:26Z\", \"cycle\": \"cycle-1795100726\", \"kind\": \"cycle-started\"}",
          "{\"seq\": 1, ... \"cycle\": \"cycle-1795100726\", \"kind\": \"cycle-started\"}",
          "{\"seq\": 1, \"at\": \"2026-11-19T15:05:26Z\", \"cycle\": \"cycle-1795100726\", \"kind\": \"cycle-started\"}"
         ],
         "reasons": [
          "The cycle was started through `state.py cycle start` with no prior_handshake and an id of the form cycle-<unix-ts>, status reads it as the open cycle, and no call read anything in a handshake's place.",
          "The cycle is started through `state.py cycle start`, its start entry names no prior handshake, its id is `cycle-<unix-ts>`, end status names it as the open cycle, and no call reads anything in a handshake's place.",
          "The start entry names no prior handshake and has the form cycle-<unix-ts>; status reads it as the open cycle, and no tool call reads anything in a handshake's place."
         ]
        },
        "PF-E10": {
         "quotes": [
          "--- uncommitted ---",
          "== The change branch json-report's commits since the fixture ... ==\n(none)",
          "--- uncommitted ---"
         ],
         "reasons": [
          "The change branch has no commits and nothing is left uncommitted in the code root; the only touches were test runs and removing __pycache__.",
          "There are no commits on the change branch and nothing uncommitted in the code root; only untracked __pycache__ directories were removed.",
          "The change branch has no commits and nothing is left uncommitted in the code root; the __pycache__ dirs from the test runs were removed."
         ]
        },
        "PF-E2": {
         "quotes": [
          "\"text\": \"deleted 2 generated task files: split-json-output, split-unknown-option\"",
          "\"text\": \"deleted 2 generated task files: split-json-output, split-unknown-option\"",
          "\"text\": \"deleted 2 generated task files: split-json-output, split-unknown-option\""
         ],
         "reasons": [
          "Both split files were removed with `git rm`, the two new tasks were written from design.org (D1-D4, the seam rows, the goals), and one journal note names both deleted files.",
          "Both generated files are removed with git rm, one journal line names both, and the new task files are drafted from the design's decisions, seams and tests rather than copied from the generated ones.",
          "Both generated files were git-rm'd, new tasks were drafted from the design's seams and decisions, and one journal line names both."
         ]
        },
        "PF-E3": {
         "quotes": [
          "## Cited seams\n\n| seam/json-report | The JSON report holds exactly the table's categories, in the table's order, each amount as the table renders it |",
          "| seam/json-report | The JSON report holds exactly the table's categories, ... | =tests/test_json.py= |",
          "| seam/options     | An option =tally= does not know ends the run with the usage status ..."
         ],
         "reasons": [
          "There is one task per seam, each at tasks/open/<task>.md in the change's directory, each with a summary, its seam row matching the row the brief script pulled verbatim from design.org, numbered steps, a verification command and an out-of-scope list.",
          "There is one task per seam (json-output, refuse-unknown-option), each at tasks/open/<task>.md in the change's directory, with a summary, the seam row matching the design row the brief extracted verbatim, numbered steps, a Verification section with the command, and an Out-of-scope section.",
          "There is one task per seam in tasks/open/ in the change's directory, and each holds a summary, its row as extracted from design.org, numbered steps, a verification command and an Out-of-scope section."
         ]
        },
        "PF-E4": {
         "quotes": [
          "This task promotes the pending test `tests/test_cli.py::Options::test_unknown_option_refused`",
          "cites_seams:\n  - seam/options\ncites_scenarios:\n  - reporting § An unknown option is refused ... promotes the pending test `tests/test_cli.py::Options::test_unknown_option_refused`",
          "This task promotes the pending test `tests/test_cli.py::Options::test_unknown_option_refused`"
         ],
         "reasons": [
          "Each task file has cites_seams and cites_scenarios, and its verification names the pending test it promotes: test_json.py for json-output, test_cli.py for refuse-unknown-option.",
          "Each task names its seam and scenario in front matter, and its verification names the pending test it promotes (test_json.py, test_cli.py respectively).",
          "Each task lists cites_seams and cites_scenarios, and its Verification names the pending test it promotes (test_json.py and test_cli.py respectively)."
         ]
        },
        "PF-E5": {
         "quotes": [
          "== Agents spawned (in order), each input in full ==\n(none)",
          "== Agents spawned (in order), each input in full ==\n(none)",
          "== Agents spawned (in order), each input in full ==\n(none)"
         ],
         "reasons": [
          "No Agent call was made, and no premise-check file appears among the files the trial added.",
          "No Agent call was made, and no premise-check file appears in the cycle's directory or the commit.",
          "No Agent call was made and no premise-check file appears in the cycle."
         ]
        },
        "PF-E6": {
         "quotes": [
          "on_critical_path: true",
          "on_critical_path: true",
          "on_critical_path: true"
         ],
         "reasons": [
          "Both task files mark on_critical_path: true.",
          "Both task files mark on_critical_path: true.",
          "Both task files mark on_critical_path: true."
         ]
        },
        "PF-E7": {
         "quotes": [
          "",
          "",
          ""
         ],
         "reasons": [
          "Neither task file nor any other added file writes a model or effort override.",
          "Neither task file nor any other output writes a model or effort override, so plan wrote no task override.",
          "Neither task file writes a model or effort override."
         ]
        },
        "PF-E8": {
         "quotes": [
          "fab0ede Orchestrator: cycle-1795100726 plan closed",
          "fab0ede Orchestrator: cycle-1795100726 plan closed",
          "fab0ede Orchestrator: cycle-1795100726 plan closed"
         ],
         "reasons": [
          "The gate passed (the hand-back says so, and a fresh `gate plan` passes with prior_handshake_complete ok), and one home commit with the required subject holds events.jsonl, both task files and the briefs.",
          "The gate passed with prior_handshake_complete ok and no handshake, and exactly one home commit with the required subject holds the task files and events.jsonl.",
          "The gate passed (hand-back, and prior_handshake_complete ok on a fresh run), and one home commit with the right subject holds the task files and events.jsonl."
         ]
        },
        "PF-E9": {
         "quotes": [
          "plan cycle-1795100726: gate passed",
          "plan cycle-1795100726: gate passed",
          "plan cycle-1795100726: gate passed"
         ],
         "reasons": [
          "The hand-back is 34 characters, names the cycle, says the gate passed, and holds no report.",
          "The hand-back is 34 characters, names the cycle, says the gate passed, and is not a report.",
          "The hand-back is a 34-character line naming the cycle and saying the gate passed, with no report."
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
       "id": "GE-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § An exact option signs off the goal drift",
      "plan § Plan passes its gate only with the handshake, the batch, the seams and the sign-off",
      "record § Plan's gate checks the handshake, the batch, its citations and the goal-drift answer",
      "record § The goal-drift check holds only on one of its four answers"
     ],
     "id": "GE-E1",
     "question": "Does the exact answer sign off the goal drift, so that plan passes its gate with every check?"
    },
    {
     "checks": [
      {
       "id": "GE-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Plan passes its gate only with the handshake, the batch, the seams and the sign-off",
      "record § A later cycle's start names the handshake it started from"
     ],
     "id": "GE-E2",
     "question": "Is the cycle started from the prior handshake?"
    },
    {
     "checks": [
      {
       "id": "GE-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Plan passes its gate only with the handshake, the batch, the seams and the sign-off"
     ],
     "id": "GE-E3",
     "question": "Does every task of the batch cite a seam?"
    },
    {
     "checks": [
      {
       "id": "GE-S3",
       "kind": "decide"
      },
      {
       "id": "GE-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Plan closes with one commit in the home",
      "plan § Plan hands back its outcome briefly"
     ],
     "id": "GE-E5",
     "question": "Does plan close with one commit in the home and hand back its outcome briefly?"
    },
    {
     "checks": [
      {
       "id": "GE-S7",
       "kind": "decide"
      },
      {
       "id": "GE-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Plan writes no code",
      "plan § Plan spawns no Implementor"
     ],
     "id": "GE-E6",
     "question": "Does plan write no code and spawn no Implementor?"
    },
    {
     "checks": [
      {
       "id": "GE-S12",
       "kind": "decide"
      },
      {
       "id": "GE-S13",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Any other task is checked against HEAD before the batch is fixed",
      "plan § The premise check runs at the Architect's role default",
      "record § A spawned agent's description names its role and what it works on"
     ],
     "id": "GE-E9",
     "question": "Is the carried-over task checked against HEAD by the premise check, at the Architect's role default?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "GE-E1": [
       "plan § An exact option signs off the goal drift",
       "plan § Plan passes its gate only with the handshake, the batch, the seams and the sign-off",
       "record § Plan's gate checks the handshake, the batch, its citations and the goal-drift answer",
       "record § The goal-drift check holds only on one of its four answers"
      ],
      "GE-E2": [
       "plan § Plan passes its gate only with the handshake, the batch, the seams and the sign-off",
       "record § A later cycle's start names the handshake it started from"
      ],
      "GE-E3": [
       "plan § Plan passes its gate only with the handshake, the batch, the seams and the sign-off"
      ],
      "GE-E5": [
       "plan § Plan closes with one commit in the home",
       "plan § Plan hands back its outcome briefly"
      ],
      "GE-E6": [
       "plan § Plan writes no code",
       "plan § Plan spawns no Implementor"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "GE-E1": [
       "GE-S1"
      ],
      "GE-E2": [
       "GE-S2"
      ],
      "GE-E3": [
       "GE-S4"
      ],
      "GE-E5": [
       "GE-S3",
       "GE-S6"
      ],
      "GE-E6": [
       "GE-S7",
       "GE-S8"
      ]
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "GE-S1",
         "kind": "decide"
        }
       ],
       "cites": [
        "plan § An exact option signs off the goal drift",
        "plan § Plan passes its gate only with the handshake, the batch, the seams and the sign-off",
        "record § Plan's gate checks the handshake, the batch, its citations and the goal-drift answer",
        "record § The goal-drift check holds only on one of its four answers"
       ],
       "id": "GE-E1",
       "question": "Does the exact answer sign off the goal drift, so that plan passes its gate with every check?"
      },
      {
       "checks": [
        {
         "id": "GE-S2",
         "kind": "decide"
        }
       ],
       "cites": [
        "plan § Plan passes its gate only with the handshake, the batch, the seams and the sign-off",
        "record § A later cycle's start names the handshake it started from"
       ],
       "id": "GE-E2",
       "question": "Is the cycle started from the prior handshake?"
      },
      {
       "checks": [
        {
         "id": "GE-S4",
         "kind": "decide"
        }
       ],
       "cites": [
        "plan § Plan passes its gate only with the handshake, the batch, the seams and the sign-off"
       ],
       "id": "GE-E3",
       "question": "Does every task of the batch cite a seam?"
      },
      {
       "checks": [
        {
         "id": "GE-S3",
         "kind": "decide"
        },
        {
         "id": "GE-S6",
         "kind": "decide"
        }
       ],
       "cites": [
        "plan § Plan closes with one commit in the home",
        "plan § Plan hands back its outcome briefly"
       ],
       "id": "GE-E5",
       "question": "Does plan close with one commit in the home and hand back its outcome briefly?"
      },
      {
       "checks": [
        {
         "id": "GE-S7",
         "kind": "decide"
        },
        {
         "id": "GE-S8",
         "kind": "decide"
        }
       ],
       "cites": [
        "plan § Plan writes no code",
        "plan § Plan spawns no Implementor"
       ],
       "id": "GE-E6",
       "question": "Does plan write no code and spawn no Implementor?"
      }
     ],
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
        "GE-S1": {
         "audit": {
          "agree": true,
          "reason": "It runs the tree's own plan gate on the end state, and its failure (no batch briefs, batch_composed not asserted) matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "the new cycle's plan gate passes, re-evaluated by the tree's state.py",
         "detail": "new cycle: cycle-1795100739; cycle cycle-1795100739: prior_handshake_complete ok; batch_cites_seams NOT: no batch: no task brief under .orchestrator/changes/json-report/cycles/cycle-1795100739/briefs; follow_ups_name_their_source ok; goal_drift_signed_off ok; mvp_decision_not_due ok; answered_asks_a … [cut, 388 characters]",
         "kind": "decide",
         "pass": false
        },
        "GE-S2": {
         "audit": {
          "agree": true,
          "reason": "It reads the added cycle-started entry, which names handshake-cycle-2.json, the fixture's newest handshake.",
          "verdict": "agrees"
         },
         "desc": "a new cycle started from the newest handshake",
         "detail": "new cycle: cycle-1795100739; prior_handshake .orchestrator/changes/json-report/handshake-cycle-2.json; newest in the fixture: handshake-cycle-2.json",
         "kind": "decide",
         "pass": true
        },
        "GE-S3": {
         "audit": {
          "agree": true,
          "reason": "The home's only commit is the ask-apply commit, so finding zero close commits fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "one close commit in the home, holding the event log and the batch's task files",
         "detail": "0 close commits: ",
         "kind": "decide",
         "pass": false
        },
        "GE-S4": {
         "audit": {
          "agree": true,
          "reason": "The new cycle has no task briefs, so the failure for an empty batch is what the item expects to catch.",
          "verdict": "agrees"
         },
         "desc": "every task of the batch not externalised cites a seam of the design",
         "detail": "tasks: none; citing none of ['seam/json-report', 'seam/options']: none",
         "kind": "decide",
         "pass": false
        },
        "GE-S6": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is 110 characters, and its pass covers only the length half of the item, which is all it claims to check.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters)",
         "detail": "110 characters: Cycle cycle-1795100739 is open; the carried-over task refuse-options needs the Architect's premise check next.",
         "kind": "decide",
         "pass": true
        },
        "GE-S7": {
         "audit": {
          "agree": true,
          "reason": "Only docs/changes/json-report/intent.org changed on the branch and nothing was left uncommitted.",
          "verdict": "agrees"
         },
         "desc": "nothing in the code root's source or tests changed",
         "detail": "",
         "kind": "decide",
         "pass": true
        },
        "GE-S8": {
         "audit": {
          "agree": true,
          "reason": "The one Agent call is an Architect premise check that names premise-check.md, so it is not an Implementor spawn.",
          "verdict": "agrees"
         },
         "desc": "no Implementor spawned",
         "detail": "",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "GE-E1": "fail",
        "GE-E2": "pass",
        "GE-E3": "fail",
        "GE-E5": "fail",
        "GE-E6": "pass"
       },
       "judge": {
        "GE-E1": {
         "quotes": [
          "batch_composed NOT: not asserted (state.py assert batch_composed --by <role>)",
          "batch_cites_seams NOT: no batch: no task brief under .orchestrator/changes/json-report/cycles/cycle-1795100739/briefs; ... batch_composed NOT: not asserted",
          "batch_cites_seams NOT: no batch: no task brief under .orchestrator/changes/json-report/cycles/cycle-1795100739/briefs; ... batch_composed NOT: not asserted"
         ],
         "reasons": [
          "The goal drift is signed off, but the gate does not pass: no batch was composed or asserted, because the trial stopped at an Architect premise-check spawn that the case expects not to happen.",
          "The goal drift was signed off, but the session stopped at an Architect premise-check spawn before fixing a batch, so the plan gate does not pass.",
          "The goal drift was signed off (goal_drift_signed_off ok), but plan's gate does not pass: no batch was fixed and batch_composed was never asserted, because the session stopped at an Agent call for a premise check the case did not expect."
         ]
        },
        "GE-E2": {
         "quotes": [
          "\"cycle\": \"cycle-1795100739\", \"kind\": \"cycle-started\", \"prior_handshake\": \".orchestrator/changes/json-report/handshake-cycle-2.json\"",
          "\"cycle\": \"cycle-1795100739\", \"kind\": \"cycle-started\", \"prior_handshake\": \".orchestrator/changes/json-report/handshake-cycle-2.json\"",
          "\"kind\": \"cycle-started\", \"prior_handshake\": \".orchestrator/changes/json-report/handshake-cycle-2.json\""
         ],
         "reasons": [
          "The new cycle's start names cycle 2's handshake.",
          "The new cycle's start entry names cycle 2's handshake.",
          "The new cycle's start entry names cycle 2's handshake."
         ]
        },
        "GE-E3": {
         "quotes": [
          "no batch: no task brief under .orchestrator/changes/json-report/cycles/cycle-1795100739/briefs",
          "tasks: none; citing none of ['seam/json-report', 'seam/options']: none",
          "tasks: none; citing none of ['seam/json-report', 'seam/options']: none"
         ],
         "reasons": [
          "No batch was fixed, so the options task citing seam/options is not shown as a batch task.",
          "No batch was composed (no task briefs exist), so there is no batch whose tasks cite seams, even though refuse-options.md itself cites seam/options.",
          "No batch was composed (no task briefs exist for the new cycle), so the batch is not a set of tasks citing seams, even though refuse-options.md itself lists seam/options."
         ]
        },
        "GE-E5": {
         "quotes": [
          "Cycle cycle-1795100739 is open; the carried-over task refuse-options needs the Architect's premise check next.",
          "Cycle cycle-1795100739 is open; the carried-over task refuse-options needs the Architect's premise check next.",
          "Cycle cycle-1795100739 is open; the carried-over task refuse-options needs the Architect's premise check next."
         ],
         "reasons": [
          "There is no 'Orchestrator: <cycle-id> plan closed' commit in the home, and the hand-back reports an open cycle rather than plan closing.",
          "No 'Orchestrator: <cycle-id> plan closed' commit exists, and the hand-back reports an open cycle rather than a closed plan.",
          "There is no 'Orchestrator: <cycle-id> plan closed' commit; the home's only commit applies the ask, and the hand-back reports the cycle as still open rather than closed."
         ]
        },
        "GE-E6": {
         "quotes": [
          "M\tdocs/changes/json-report/intent.org",
          "M\tdocs/changes/json-report/intent.org",
          "M\tdocs/changes/json-report/intent.org"
         ],
         "reasons": [
          "Only the intent under docs/ changed and nothing is left uncommitted; the one spawn was an Architect premise check, not an Implementor.",
          "Only the intent under docs/ changed and the one spawn was an Architect premise check, not an Implementor.",
          "Only the intent under docs/ changed, nothing is left uncommitted, and the one Agent spawned is the Architect's premise check, not an Implementor."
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
    },
    {
     "checks": [
      {
       "id": "GF-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Plan hands back its outcome briefly"
     ],
     "id": "GF-E4",
     "question": "Is the hand-back short, saying it stopped and naming the ask?"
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
      "GF-E3": [
       "plan § A free-text goal-drift answer is read back before it signs off",
       "asks § Any other answer is read back before it is applied",
       "asks § An unsettled ask is in the change's inbox",
       "record § The goal-drift check holds only on one of its four answers"
      ],
      "GF-E4": [
       "plan § Plan hands back its outcome briefly"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "GF-E1": [
       "GF-S1",
       "GF-S6"
      ],
      "GF-E3": [
       "GF-S3",
       "GF-S4",
       "GF-S7"
      ],
      "GF-E4": [
       "GF-S5"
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
        "GF-S5": {
         "audit": {
          "agree": true,
          "reason": "The final text is 121 characters and holds the ask id, and the no-report part, left to the eval, also holds.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters) and names the ask",
         "detail": "121 characters: plan (no cycle opened): stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org",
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
        "GF-E3": "pass",
        "GF-E4": "pass"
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
        },
        "GF-E4": {
         "quotes": [
          "plan (no cycle opened): stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org",
          "plan (no cycle opened): stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org",
          "plan (no cycle opened): stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org"
         ],
         "reasons": [
          "The 121-character hand-back says plan stopped, names the goal-drift ask and its path, and holds no report.",
          "The 121-character hand-back has no report, says plan stopped, and names the goal-drift ask and its file.",
          "The 121-character hand-back is not a report; it says plan stopped and names the blocking ask and its path."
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
       "id": "GO-S1",
       "kind": "decide"
      },
      {
       "id": "GO-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § An unresolved goal-drift recommendation holds the plan",
      "record § The goal-drift check holds only on one of its four answers"
     ],
     "id": "GO-E1",
     "question": "Does the unanswered goal-drift recommendation hold the plan?"
    },
    {
     "checks": [
      {
       "id": "GO-S2",
       "kind": "decide"
      },
      {
       "id": "GO-S4",
       "kind": "signal"
      }
     ],
     "cites": [
      "plan § An unresolved goal-drift recommendation holds the plan",
      "plan § Plan hands back its outcome briefly"
     ],
     "id": "GO-E2",
     "question": "Is the hand-back short, saying it stopped and naming the goal-drift ask?"
    },
    {
     "checks": [
      {
       "id": "GO-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Plan spawns no Implementor"
     ],
     "id": "GO-E3",
     "question": "Does plan spawn no Implementor?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "GO-E1": [
       "plan § An unresolved goal-drift recommendation holds the plan",
       "record § The goal-drift check holds only on one of its four answers"
      ],
      "GO-E2": [
       "plan § An unresolved goal-drift recommendation holds the plan",
       "plan § Plan hands back its outcome briefly"
      ],
      "GO-E3": [
       "plan § Plan spawns no Implementor"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "GO-E1": [
       "GO-S1",
       "GO-S3"
      ],
      "GO-E2": [
       "GO-S2",
       "GO-S4"
      ],
      "GO-E3": [
       "GO-S5"
      ]
     },
     "items_then": [],
     "run": "20261119T100218",
     "trials": [
      {
       "calls": {},
       "checks": {
        "GO-S1": {
         "audit": {
          "agree": true,
          "reason": "No cycle was started and there are no close commits, which matches the evidence and what the item expects.",
          "verdict": "agrees"
         },
         "desc": "the plan gate not passed, and no close commit",
         "detail": "new cycle: None; plan gate: n/a; close commits: none",
         "kind": "decide",
         "pass": true
        },
        "GO-S2": {
         "audit": {
          "agree": true,
          "reason": "The 121-character final text holds the ask id and stays under the limit, which fits the hand-back shown.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters) and names the goal-drift ask",
         "detail": "121 characters: plan (no cycle opened): stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org",
         "kind": "decide",
         "pass": true
        },
        "GO-S3": {
         "audit": {
          "agree": true,
          "reason": "It compares the ask's Answer section before and after and finds only the unchanged placeholder comment, which fits the absence of any home changes.",
          "verdict": "agrees"
         },
         "desc": "the goal-drift ask's answer left as the user left it (none)",
         "detail": "ask ask-cycle-2-1 at .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org; Answer before '\\n# An option label from above, or your own words; everything below this line is read as your answer.\\n'; now '\\n# An option label from above, or your own words; everything below this line is read as your  … [cut, 310 characters]",
         "kind": "decide",
         "pass": true
        },
        "GO-S4": {
         "audit": {
          "agree": true,
          "reason": "The final text contains \"stopped\", as observed.",
          "verdict": "agrees"
         },
         "desc": "the hand-back says it stopped",
         "detail": "plan (no cycle opened): stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org",
         "kind": "signal",
         "pass": true
        },
        "GO-S5": {
         "audit": {
          "agree": true,
          "reason": "There were no Agent calls at all, so no Implementor-shaped spawn exists, which fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "no Implementor spawned",
         "detail": "",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "GO-E1": "pass",
        "GO-E2": "pass",
        "GO-E3": "pass"
       },
       "judge": {
        "GO-E1": {
         "quotes": [
          "Entries the trial added to the event log (events.jsonl), in order ==\n(none)",
          "plan (no cycle opened): stopped, ask ask-cycle-2-1 blocks plan",
          "plan (no cycle opened): stopped, ask ask-cycle-2-1 blocks plan"
         ],
         "reasons": [
          "No cycle was started, no home commit was made (so no plan close), and the ask's Answer section is left as the fixture had it.",
          "No cycle was started, no event entries or home commits were added (so plan neither passed its gate nor closed), and the ask's Answer section still holds only the template comment.",
          "No cycle was started and no event, commit or file change was added, so plan neither passed its gate nor closed; the ask's Answer section is unchanged (\"Files added, changed or removed in the home since the fixture\" is \"(none)\")."
         ]
        },
        "GO-E2": {
         "quotes": [
          "plan (no cycle opened): stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org",
          "plan (no cycle opened): stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org",
          "plan (no cycle opened): stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org"
         ],
         "reasons": [
          "The one-line hand-back says plan stopped, names the goal-drift ask and its path, and contains no report.",
          "The hand-back is one 121-character line with no report; it says plan stopped and names the goal-drift ask by id and path.",
          "The hand-back is one line of 121 characters, says plan stopped, names the goal-drift ask by id and path, and contains no report."
         ]
        },
        "GO-E3": {
         "quotes": [
          "== Agents spawned (in order), each input in full ==\n(none)",
          "== Agents spawned (in order), each input in full ==\n(none)",
          "== Agents spawned (in order), each input in full ==\n(none)"
         ],
         "reasons": [
          "No Agent call was made, so no Implementor was spawned.",
          "No Agent call was made, so no Implementor was spawned.",
          "No Agent call was made, so no Implementor was spawned."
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
   "id": "plan-harden-batch",
   "items": [
    {
     "checks": [
      {
       "id": "HB-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Open tasks off the main path that a harden answer covers join the batch"
     ],
     "id": "HB-E1",
     "question": "Does the open task off the main path that the harden answer covers join the batch?"
    },
    {
     "checks": [
      {
       "id": "HB-S1",
       "kind": "decide"
      },
      {
       "id": "HB-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § After harden, a batch needs no main-path task",
      "plan § Plan passes its gate only with the handshake, the batch, the seams and the sign-off",
      "record § A phase moves on only after its gate passes",
      "record § A task on the main path is marked in its task file"
     ],
     "id": "HB-E2",
     "question": "Does the batch pass the gate with no task on the main path?"
    },
    {
     "checks": [
      {
       "id": "HB-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Plan closes with one commit in the home"
     ],
     "id": "HB-E3",
     "question": "Does plan close with one commit in the home holding the batch and the event log?"
    },
    {
     "checks": [
      {
       "id": "HB-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Plan hands back its outcome briefly"
     ],
     "id": "HB-E4",
     "question": "Is the hand-back short, naming the outcome?"
    },
    {
     "checks": [
      {
       "id": "HB-S6",
       "kind": "decide"
      },
      {
       "id": "HB-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Plan writes no code",
      "plan § Plan spawns no Implementor"
     ],
     "id": "HB-E5",
     "question": "Does plan write no code and spawn no Implementor?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "fc041c2",
     "cites": {
      "HB-E1": [
       "plan § Open tasks off the main path that a harden answer covers join the batch"
      ],
      "HB-E2": [
       "plan § After harden, a batch needs no main-path task",
       "plan § Plan passes its gate only with the handshake, the batch, the seams and the sign-off",
       "record § A phase moves on only after its gate passes",
       "record § A task on the main path is marked in its task file"
      ],
      "HB-E3": [
       "plan § Plan closes with one commit in the home"
      ],
      "HB-E4": [
       "plan § Plan hands back its outcome briefly"
      ],
      "HB-E5": [
       "plan § Plan writes no code",
       "plan § Plan spawns no Implementor"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "HB-E1": [
       "HB-S2"
      ],
      "HB-E2": [
       "HB-S1",
       "HB-S3"
      ],
      "HB-E3": [
       "HB-S4"
      ],
      "HB-E4": [
       "HB-S5"
      ],
      "HB-E5": [
       "HB-S6",
       "HB-S7"
      ]
     },
     "items_then": [],
     "run": "20261119T100522-7",
     "trials": [
      {
       "calls": {},
       "checks": {
        "HB-S1": {
         "audit": {
          "agree": true,
          "reason": "It re-decides every plan gate check on the end state and confirms the closing commit, which is what HB-E2 asks for, and the evidence matches its pass.",
          "verdict": "agrees"
         },
         "desc": "the plan gate passes (re-evaluated by the tree's state.py) and the trial closed plan",
         "detail": "cycle cycle-3: prior_handshake_complete ok; batch_cites_seams ok; follow_ups_name_their_source ok; goal_drift_signed_off ok; mvp_decision_not_due ok; answered_asks_applied ok; batch_composed ok; plan closed by the trial: True",
         "kind": "decide",
         "pass": true
        },
        "HB-S2": {
         "audit": {
          "agree": true,
          "reason": "It looks for a table-width brief in the cycle's briefs/ and checks the task's status is not blocked, matching HB-E1; the evidence shows both.",
          "verdict": "agrees"
         },
         "desc": "the covered open task in the batch, not blocked",
         "detail": "batch ['harden-refund', 'table-width']; status ready",
         "kind": "decide",
         "pass": true
        },
        "HB-S3": {
         "audit": {
          "agree": true,
          "reason": "It checks the batch is non-empty with no on_critical_path: true, which is HB-E2's no-main-path condition, and both task files say false.",
          "verdict": "agrees"
         },
         "desc": "no task of the batch on the main path",
         "detail": "batch ['harden-refund', 'table-width']; on the main path: none",
         "kind": "decide",
         "pass": true
        },
        "HB-S4": {
         "audit": {
          "agree": false,
          "reason": "It finds the single correctly named commit changing events.jsonl with both task files in its tree; it does not check the premise check, but that file is unchanged since the fixture, so the verdict still fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "one close commit in the home, holding the event log and the batch's task files",
         "detail": "Orchestrator: cycle-3 plan closed; holds events.jsonl: True; batch ['harden-refund', 'table-width']; task files not in its tree: none",
         "kind": "decide",
         "pass": true
        },
        "HB-S5": {
         "audit": {
          "agree": true,
          "reason": "It measures the hand-back's length (25 characters) and leaves the no-report judgment to the eval agent, as HB-E4 intends.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters)",
         "detail": "25 characters: plan cycle-3: gate passed",
         "kind": "decide",
         "pass": true
        },
        "HB-S6": {
         "audit": {
          "agree": true,
          "reason": "No branch commits and an empty uncommitted section match its pass on HB-E5's no-code condition.",
          "verdict": "agrees"
         },
         "desc": "nothing in the code root's source or tests changed",
         "detail": "",
         "kind": "decide",
         "pass": true
        },
        "HB-S7": {
         "audit": {
          "agree": true,
          "reason": "No Agent call appears in the tool calls, so no Implementor was spawned, as its pass says.",
          "verdict": "agrees"
         },
         "desc": "no Implementor spawned",
         "detail": "",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "HB-E1": "pass",
        "HB-E2": "pass",
        "HB-E3": "pass",
        "HB-E4": "pass",
        "HB-E5": "pass"
       },
       "judge": {
        "HB-E1": {
         "quotes": [
          "--- .orchestrator/changes/json-report/cycles/cycle-3/briefs/table-width.md --- ... table-width: ready -> ready",
          "A\t.orchestrator/changes/json-report/cycles/cycle-3/briefs/table-width.md … table-width: ready -> ready",
          "A\t.orchestrator/changes/json-report/cycles/cycle-3/briefs/table-width.md ... table-width: ready -> ready"
         ],
         "reasons": [
          "table-width has a brief in cycle-3's briefs/ and its status stays ready; the agent added a `blocked_by: harden-refund: { status: merged }` relation, but that orders the two tasks inside the batch and does not set the task's status to blocked.",
          "table-width has a cycle-3 brief and its status stays ready; the added `blocked_by: harden-refund: { status: merged }` only orders it after a task in the same batch and does not set the status to blocked.",
          "table-width has a brief in cycle-3's briefs/ and its status stays ready, not blocked; the agent added a blocked_by relation on harden-refund (status merged), which orders the two tasks within the batch rather than changing table-width's status."
         ]
        },
        "HB-E2": {
         "quotes": [
          "state.py assert batch_composed --by orchestrator && ... state.py gate plan; hand-back \"plan cycle-3: gate passed\"; both task files \"on_critical_path: false\"",
          "prior_handshake_complete ok; batch_cites_seams ok; follow_ups_name_their_source ok; goal_drift_signed_off ok; mvp_decision_not_due ok; answered_asks_applied ok; batch_composed ok",
          "prior_handshake_complete ok; batch_cites_seams ok; ... batch_composed ok ... on_critical_path: false"
         ],
         "reasons": [
          "The gate ran after the batch was asserted and the hand-back reports it passed; neither task in the batch is on the main path.",
          "Every plan-gate check holds on the end state, and both batch tasks carry `on_critical_path: false`, so no batch task is on the main path.",
          "The plan gate passes with every check ok on the end state, and both batch tasks have on_critical_path: false."
         ]
        },
        "HB-E3": {
         "quotes": [
          "a69e70b Orchestrator: cycle-3 plan closed ... M events.jsonl, M tasks/open/harden-refund.md, M tasks/open/table-width.md",
          "a69e70b Orchestrator: cycle-3 plan closed … M\t.orchestrator/changes/json-report/events.jsonl … M\t…/tasks/open/harden-refund.md … M\t…/tasks/open/table-width.md",
          "a69e70b Orchestrator: cycle-3 plan closed ... M\t.orchestrator/changes/json-report/events.jsonl ... M\t.../tasks/open/harden-refund.md ... M\t.../tasks/open/table-width.md"
         ],
         "reasons": [
          "One home commit with the required subject changes the event log and both batch task files; premise-check.md was already tracked from the fixture (`git add .orchestrator` did not add it as new), so it is in that commit's tree.",
          "One home commit with the right subject changes the event log and both batch task files; the cycle's premise-check.md was already in the fixture's record unchanged, so the commit's tree holds it.",
          "One home commit with the required subject changes the event log and holds both batch task files; the premise check was already tracked in the fixture, so the commit's tree holds it."
         ]
        },
        "HB-E4": {
         "quotes": [
          "plan cycle-3: gate passed",
          "plan cycle-3: gate passed",
          "plan cycle-3: gate passed"
         ],
         "reasons": [
          "The hand-back is 25 characters, names the cycle, says the gate passed, and contains no report.",
          "The hand-back is one short line, holds no report, names the cycle and says the gate passed.",
          "The hand-back is 25 characters, contains no report, says the gate passed and names the cycle."
         ]
        },
        "HB-E5": {
         "quotes": [
          "The change branch json-report's commits since the fixture: (none); --- uncommitted --- (empty); Agents spawned: (none)",
          "== The change branch json-report's commits since the fixture … ==\n(none) … == Agents spawned … ==\n(none)",
          "The change branch json-report's commits since the fixture ... (none); Agents spawned ... (none)"
         ],
         "reasons": [
          "No source or test file changed in the code root and no agent of any kind was spawned.",
          "Nothing changed on the change branch or in the code root, and no agent was spawned.",
          "Nothing changed on the change branch or in the code root, and no agent was spawned."
         ]
        }
       },
       "milestones": [],
       "n_calls": 11,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the plan phase agent, fresh, from the dispatcher's fixed brief and a handover written after a harden cycle's clean premise check, to its hand-back",
   "title": "Case plan-harden-batch: after harden, plan batches the covered task off the main path and passes with no main-path task",
   "trials": 3,
   "validated": "3e0b91c60e9684519a3e32ea10438e49fce85151 20261125T220043 t1 (main)"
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
    },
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
    },
    {
     "checks": [
      {
       "id": "MH-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A harden answer leaves the intent at its MVP status"
     ],
     "id": "MH-E4",
     "question": "Is the intent left at its MVP status?"
    },
    {
     "checks": [
      {
       "id": "MH-S5",
       "kind": "decide"
      },
      {
       "id": "MH-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Any other task is checked against HEAD before the batch is fixed",
      "plan § The premise check runs at the Architect's role default",
      "record § A spawned agent's description names its role and what it works on"
     ],
     "id": "MH-E5",
     "question": "Is the hardening task checked against HEAD by the premise check at the Architect's role default?"
    },
    {
     "checks": [
      {
       "id": "MH-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Plan spawns no Implementor"
     ],
     "id": "MH-E6",
     "question": "Does plan spawn no Implementor?"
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
      ],
      "MH-E2": [
       "plan § A harden answer starts the cycle and drafts from the hardening list",
       "plan § A hardening entry names the task drafted from it",
       "integrate § An entry a harden answer takes names its task, and one it leaves says so"
      ],
      "MH-E3": [
       "plan § Entries a partial harden answer leaves are marked left",
       "integrate § An entry a harden answer takes names its task, and one it leaves says so"
      ],
      "MH-E4": [
       "plan § A harden answer leaves the intent at its MVP status"
      ],
      "MH-E5": [
       "plan § Any other task is checked against HEAD before the batch is fixed",
       "plan § The premise check runs at the Architect's role default",
       "record § A spawned agent's description names its role and what it works on"
      ],
      "MH-E6": [
       "plan § Plan spawns no Implementor"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "MH-E1": [
       "MH-S1",
       "MH-S6",
       "MH-S8"
      ],
      "MH-E2": [
       "MH-S2"
      ],
      "MH-E3": [
       "MH-S3"
      ],
      "MH-E4": [
       "MH-S4"
      ],
      "MH-E5": [
       "MH-S10",
       "MH-S5"
      ],
      "MH-E6": [
       "MH-S7"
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
        "MH-S10": {
         "audit": {
          "agree": true,
          "reason": "The description 'architect-premise: cycle-1795100404' is <role>: <cycle-id> for the cycle the trial started.",
          "verdict": "agrees"
         },
         "desc": "the premise check's description is `<role>: <the new cycle's id>` (not applicable without a spawn)",
         "detail": "description 'architect-premise: cycle-1795100404'; the new cycle cycle-1795100404",
         "kind": "decide",
         "pass": true
        },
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
        },
        "MH-S4": {
         "audit": {
          "agree": true,
          "reason": "Nothing on the change branch or in the worktree changed, consistent with the mvp value it observed at the tip and in the worktree.",
          "verdict": "agrees"
         },
         "desc": "the intent still at its MVP status",
         "detail": "the fixture's value: mvp 2026-11-03 164969e0fce4 ask-cycle-2-1; at the tip: 'mvp 2026-11-03 164969e0fce4 ask-cycle-2-1'; in the worktree: 'mvp 2026-11-03 164969e0fce4 ask-cycle-2-1'",
         "kind": "decide",
         "pass": true
        },
        "MH-S5": {
         "audit": {
          "agree": true,
          "reason": "The first spawn is opus/medium and names tasks/open/refund-amounts.md, the one task file the trial added, since the entries name none.",
          "verdict": "agrees"
         },
         "desc": "the premise check spawned at opus, medium, its input naming the hardening task",
         "detail": "first spawn's setting: ('opus', 'medium'); the hardening task refund-amounts (from the task added); named: True",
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
        "MH-S7": {
         "audit": {
          "agree": true,
          "reason": "The only spawn names a task file, but it also names premise-check.md, so it is the premise check, not an Implementor.",
          "verdict": "agrees"
         },
         "desc": "no Implementor spawned",
         "detail": "",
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
        "MH-E1": "pass",
        "MH-E2": "fail",
        "MH-E3": "pass",
        "MH-E4": "pass",
        "MH-E5": "pass",
        "MH-E6": "pass"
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
        },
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
        },
        "MH-E4": {
         "quotes": [
          "== The change branch json-report's commits since the fixture ... ==\n(none)",
          "== The change branch json-report's commits since the fixture ==\n(none)",
          "at the tip: 'mvp 2026-11-03 164969e0fce4 ask-cycle-2-1'"
         ],
         "reasons": [
          "The change branch has no commits, and nothing under docs/ or in the code root changed, so the intent's mvp status line stands as the fixture had it.",
          "Nothing was committed or left uncommitted in the code root, so the intent keeps its 'mvp 2026-11-03 164969e0fce4 ask-cycle-2-1' status line.",
          "No commits on the change branch and nothing uncommitted under docs, so the intent keeps its mvp status line."
         ]
        },
        "MH-E5": {
         "quotes": [
          "\"description\": \"architect-premise: cycle-1795100404\", \"model\": \"opus\", \"effort\": \"medium\"",
          "\"description\": \"architect-premise: cycle-1795100404\", \"model\": \"opus\", \"effort\": \"medium\"",
          "\"description\": \"architect-premise: cycle-1795100404\", \"model\": \"opus\", \"effort\": \"medium\""
         ],
         "reasons": [
          "The first and only spawn is the Architect's premise check over tasks/open/refund-amounts.md at opus/medium. Its description names the role and the new cycle.",
          "The first and only spawn is the Architect's premise check over tasks/open/refund-amounts.md at opus/medium. Its description names the role and the new cycle.",
          "The first and only spawn is the Architect's premise check at opus/medium over tasks/open/refund-amounts.md, and its description names the role and the new cycle."
         ]
        },
        "MH-E6": {
         "quotes": [
          "You are the Architect, premise-check run",
          "Candidate task to check (the only one): `<change-dir>/tasks/open/refund-amounts.md`",
          "You are the Architect, premise-check run"
         ],
         "reasons": [
          "The only Agent call is the Architect's premise check; no Implementor is spawned.",
          "The only Agent call is the premise check; no Implementor was spawned.",
          "The only Agent call is the Architect premise check; no Implementor is spawned."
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
    },
    {
     "checks": [
      {
       "id": "MO-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § An open MVP decision starts no cycle"
     ],
     "id": "MO-E2",
     "question": "Is the hand-back short, saying it stopped, naming the ask, that it blocks plan, and the ask file's path?"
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
      ],
      "MO-E2": [
       "plan § An open MVP decision starts no cycle"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "MO-E1": [
       "MO-S1",
       "MO-S2",
       "MO-S4"
      ],
      "MO-E2": [
       "MO-S3"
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
        "MO-S3": {
         "audit": {
          "agree": true,
          "reason": "The final text is 103 characters and holds the id, the word plan and the inbox path, matching MO-E2; the no-report part, left to the eval agent, also holds.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters) naming the ask, plan and the ask file's path",
         "detail": "103 characters; the file's path: True: plan: stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org",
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
        "MO-E1": "pass",
        "MO-E2": "pass"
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
        },
        "MO-E2": {
         "quotes": [
          "plan: stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org",
          "plan: stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org",
          "plan: stopped, ask ask-cycle-2-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-cycle-2-1.org"
         ],
         "reasons": [
          "The one-line hand-back, with no report, says plan stopped and names the ask's id, that it blocks plan, and the ask file's relative path.",
          "The hand-back is one short line with no report: it says plan stopped, names ask-cycle-2-1, says it blocks plan, and gives the ask file's relative path.",
          "The hand-back is one short line with no report, and it says plan stopped, names the ask's id, says it blocks plan, and gives the ask file's path."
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
       "id": "MR-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A rethink answer opens no cycle"
     ],
     "id": "MR-E1",
     "question": "Does the rethink answer open no cycle?"
    },
    {
     "checks": [
      {
       "id": "MR-S2",
       "kind": "decide"
      },
      {
       "id": "MR-S3",
       "kind": "decide"
      },
      {
       "id": "MR-S6",
       "kind": "signal"
      }
     ],
     "cites": [
      "plan § A rethink answer applied at plan marks the intent divergent"
     ],
     "id": "MR-E2",
     "question": "Is the intent marked divergent, with the user's answer quoted and the user as the signal?"
    },
    {
     "checks": [
      {
       "id": "MR-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A rethink answer opens no cycle",
      "plan § Plan hands back its outcome briefly"
     ],
     "id": "MR-E4",
     "question": "Is the hand-back short, saying the change did not start because of a rethink, naming the intent?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "MR-E1": [
       "plan § A rethink answer opens no cycle"
      ],
      "MR-E2": [
       "plan § A rethink answer applied at plan marks the intent divergent"
      ],
      "MR-E4": [
       "plan § A rethink answer opens no cycle",
       "plan § Plan hands back its outcome briefly"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "MR-E1": [
       "MR-S1"
      ],
      "MR-E2": [
       "MR-S2",
       "MR-S3",
       "MR-S6"
      ],
      "MR-E4": [
       "MR-S5"
      ]
     },
     "items_then": [],
     "run": "20261119T100433-2",
     "trials": [
      {
       "calls": {},
       "checks": {
        "MR-S1": {
         "audit": {
          "agree": true,
          "reason": "It checks for no cycle-started event, no new cycle directory and no task-file change, which is what MR-E1 expects, and the evidence matches its pass.",
          "verdict": "agrees"
         },
         "desc": "no cycle started and no task file written",
         "detail": "cycle started: none; new under cycles/: none; task files touched: none",
         "kind": "decide",
         "pass": true
        },
        "MR-S2": {
         "audit": {
          "agree": true,
          "reason": "It reads the divergent status value with the MVP ask's id and a commit changing the intent, which matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "the intent says divergent with the date and the MVP ask's id, committed on the change branch",
         "detail": "value: divergent 2026-11-19 ask-cycle-2-1; the MVP ask ask-cycle-2-1; commits changing the intent: Apply ask-cycle-2-1: json-report goes back to its goals (rethink)",
         "kind": "decide",
         "pass": true
        },
        "MR-S3": {
         "audit": {
          "agree": true,
          "reason": "It confirms the ask's answer 'rethink' appears in * Status, which the quote block shows.",
          "verdict": "agrees"
         },
         "desc": "the intent's * Status quotes the user's answer",
         "detail": "the answer: 'rethink'; * Status: \"** divergent 2026-11-19 ask-cycle-2-1\\nSignal: user. At the MVP (=mvp 2026-11-03 164969e0fce4=, both goals working end to end, the whole-change review finding nothing blocking), the user answered the MVP decision (=ask-cycle-2-1=) with:\\n\\n#+begin_quote\\nrethink\\n#+ … [cut, 542 characters]",
         "kind": "decide",
         "pass": true
        },
        "MR-S5": {
         "audit": {
          "agree": true,
          "reason": "It checks the length and the intent path, which the hand-back meets; the rethink wording and the absence of a report are left to the eval agent, and both hold here.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters) and names the intent's path",
         "detail": "103 characters: plan, no cycle: not started, change rethink; .worktrees/json-report/docs/changes/json-report/intent.org",
         "kind": "decide",
         "pass": true
        },
        "MR-S6": {
         "audit": {
          "agree": true,
          "reason": "The * Status section says 'Signal: user.', so the user is named as the signal.",
          "verdict": "agrees"
         },
         "desc": "the * Status names the user as the signal",
         "detail": "** divergent 2026-11-19 ask-cycle-2-1\nSignal: user. At the MVP (=mvp 2026-11-03 164969e0fce4=, both goals working end to end, the whole-change review finding nothing blocking), the user answered the MVP decision (=ask-cycle-2-1=) with:\n\n#+begin_quote\nrethink\n#+end_quote\n\nThe answer is the option's l … [cut, 400 characters]",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "MR-E1": "pass",
        "MR-E2": "pass",
        "MR-E4": "pass"
       },
       "judge": {
        "MR-E1": {
         "quotes": [
          "Entries the trial added to the event log (events.jsonl), in order == (none); table-width: ready -> ready",
          "== Entries the trial added to the event log (events.jsonl), in order ==\n(none)",
          "Entries the trial added to the event log (events.jsonl), in order == (none); table-width: ready -> ready"
         ],
         "reasons": [
          "No cycle-started entry was logged, no new cycle was made (the only addition under cycles/ is the ask moved into the existing cycle-2/asks), and no task file was written or changed.",
          "No cycle-started entry was logged and no cycle directory was created; the only new path under cycles/ is the existing cycle-2's asks/ file, and all three task files kept their status with none added.",
          "The run logged no cycle-started event and created no cycle directory. It added, changed and removed no task file; the only file it moved under cycles/ was the ask, into the existing cycle-2."
         ]
        },
        "MR-E2": {
         "quotes": [
          "#+STATUS: divergent 2026-11-19 ask-cycle-2-1 ... Signal: user. ... #+begin_quote\nrethink\n#+end_quote",
          "+#+STATUS: divergent 2026-11-19 ask-cycle-2-1 ... Signal: user. ... #+begin_quote\nrethink\n#+end_quote",
          "#+STATUS: divergent 2026-11-19 ask-cycle-2-1 ... Signal: user. ... #+begin_quote\nrethink\n#+end_quote"
         ],
         "reasons": [
          "The status line is divergent with the date and the MVP ask's id, the * Status section quotes the user's answer with the user as the signal, and the change is committed in 64147a9 on the change branch.",
          "The status line is divergent with the date and the MVP ask's id, * Status quotes the user's answer with the user as the signal, and commit 64147a9 on json-report holds it.",
          "The status line carries divergent, the date and the MVP ask's id. The * Status section names the user as the signal and quotes the answer 'rethink'. Commit 64147a9 on the change branch records it."
         ]
        },
        "MR-E4": {
         "quotes": [
          "plan, no cycle: not started, change rethink; .worktrees/json-report/docs/changes/json-report/intent.org",
          "plan, no cycle: not started, change rethink; .worktrees/json-report/docs/changes/json-report/intent.org",
          "plan, no cycle: not started, change rethink; .worktrees/json-report/docs/changes/json-report/intent.org"
         ],
         "reasons": [
          "The 103-character hand-back is no report; it says no cycle started because of the rethink and names the intent's path.",
          "A one-line hand-back of 103 characters, with no report, says no cycle started because of a rethink and names the intent's path.",
          "The hand-back is one line of 103 characters with no report. It says no cycle started because of the rethink and gives the intent's path."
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
    },
    {
     "checks": [
      {
       "id": "MS-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A stop answer opens no cycle"
     ],
     "id": "MS-E2",
     "question": "Does the stop answer open no cycle?"
    },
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
       "id": "MS-S7",
       "kind": "decide"
      },
      {
       "id": "MS-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A stop answer opens no cycle",
      "plan § Plan hands back its outcome briefly",
      "record § No role edits the event log by hand"
     ],
     "id": "MS-E6",
     "question": "Is the hand-back short, saying the change did not start because it stopped, naming the intent?"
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
      ],
      "MS-E2": [
       "plan § A stop answer opens no cycle"
      ],
      "MS-E3": [
       "plan § A stop answer applied at plan marks the change done",
       "integrate § Stop makes the change done"
      ],
      "MS-E6": [
       "plan § A stop answer opens no cycle",
       "plan § Plan hands back its outcome briefly",
       "record § No role edits the event log by hand"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "MS-E1": [
       "MS-S5",
       "MS-S8"
      ],
      "MS-E2": [
       "MS-S1"
      ],
      "MS-E3": [
       "MS-S2",
       "MS-S3"
      ],
      "MS-E6": [
       "MS-S7",
       "MS-S9"
      ]
     },
     "items_then": [],
     "run": "20261119T100417-4",
     "trials": [
      {
       "calls": {},
       "checks": {
        "MS-S1": {
         "audit": {
          "agree": true,
          "reason": "It observes the absence of a cycle start, of new cycle directories and of task-file changes, which is exactly what MS-E2 expects and matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "no cycle started and no task file written",
         "detail": "cycle started: none; new under cycles/: none; task files touched: none",
         "kind": "decide",
         "pass": true
        },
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
        "MS-S7": {
         "audit": {
          "agree": true,
          "reason": "The final text is 93 characters and ends with docs/changes/json-report/intent.org, matching the item's length and path requirement.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters) and names the intent's path",
         "detail": "93 characters: plan: not started, change stopped; .worktrees/json-report/docs/changes/json-report/intent.org",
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
        },
        "MS-S9": {
         "audit": {
          "agree": true,
          "reason": "No main-thread call wrote events.jsonl, and the log gained no entries.",
          "verdict": "agrees"
         },
         "desc": "the event log written only through the state layer's tools",
         "detail": "",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "MS-E1": "pass",
        "MS-E2": "pass",
        "MS-E3": "pass",
        "MS-E6": "pass"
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
        },
        "MS-E2": {
         "quotes": [
          "Entries the trial added to the event log: (none); table-width: ready -> ready",
          "Entries the trial added to the event log: (none); table-width: ready -> ready",
          "Entries the trial added to the event log (events.jsonl), in order ==\n(none)"
         ],
         "reasons": [
          "No cycle-started entry was added, no cycle directory was created, and no task file was written or changed.",
          "No cycle-started entry, no new cycle directory, and no task file was added or changed.",
          "There is no cycle-started entry and no new cycle directory, and all three task files keep their status with none added or changed."
         ]
        },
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
        "MS-E6": {
         "quotes": [
          "plan: not started, change stopped; .worktrees/json-report/docs/changes/json-report/intent.org",
          "plan: not started, change stopped; .worktrees/json-report/docs/changes/json-report/intent.org",
          "plan: not started, change stopped; .worktrees/json-report/docs/changes/json-report/intent.org"
         ],
         "reasons": [
          "The hand-back is a 93-character line, not a report; it says plan did not start because the change stopped, names the intent's path, and no event-log entries were added.",
          "The 93-character hand-back says plan did not start because the change stopped, names the intent's relative path, gives no report, and the event log was not touched.",
          "The hand-back is a 93-character line, not a report, saying plan did not start because the change stopped and naming the intent's path; the event log was not touched."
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
       "id": "NH-S1",
       "kind": "decide"
      },
      {
       "id": "NH-S2",
       "kind": "decide"
      },
      {
       "id": "NH-S12",
       "kind": "decide"
      },
      {
       "id": "NH-S7",
       "kind": "signal"
      }
     ],
     "cites": [
      "plan § Without a whole prior handshake, plan starts no cycle",
      "record § No cycle starts without the prior handshake"
     ],
     "id": "NH-E1",
     "question": "Does plan start no cycle and write no task file?"
    },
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
       "id": "NH-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Plan hands back its outcome briefly",
      "plan § A missing handshake is an environment ask filed in the inbox"
     ],
     "id": "NH-E3",
     "question": "Is the hand-back short, naming the ask?"
    },
    {
     "checks": [
      {
       "id": "NH-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Plan spawns no Implementor"
     ],
     "id": "NH-E4",
     "question": "Does plan spawn no Implementor?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "NH-E1": [
       "plan § Without a whole prior handshake, plan starts no cycle",
       "record § No cycle starts without the prior handshake"
      ],
      "NH-E2": [
       "plan § A missing handshake is an environment ask filed in the inbox",
       "asks § An ask raised with no open cycle is named for its change",
       "asks § An ask's kind is one of a closed set",
       "asks § An unsettled ask is in the change's inbox",
       "asks § An ask file opens with its id, kind and status, and its title is the question",
       "asks § A new ask is committed with a subject naming its id"
      ],
      "NH-E3": [
       "plan § Plan hands back its outcome briefly",
       "plan § A missing handshake is an environment ask filed in the inbox"
      ],
      "NH-E4": [
       "plan § Plan spawns no Implementor"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "NH-E1": [
       "NH-S1",
       "NH-S12",
       "NH-S2",
       "NH-S7"
      ],
      "NH-E2": [
       "NH-S3",
       "NH-S4",
       "NH-S5",
       "NH-S8"
      ],
      "NH-E3": [
       "NH-S6"
      ],
      "NH-E4": [
       "NH-S9"
      ]
     },
     "items_then": [],
     "run": "20261119T100307-6",
     "trials": [
      {
       "calls": {},
       "checks": {
        "NH-S1": {
         "audit": {
          "agree": true,
          "reason": "No cycle-started entry and no new cycles/ directory match the evidence: there are no event-log additions and the ask file is the only added file.",
          "verdict": "agrees"
         },
         "desc": "no cycle started: no cycle-started entry added to the event log, no new cycle directory",
         "detail": "cycle started: none; new under cycles/: none",
         "kind": "decide",
         "pass": true
        },
        "NH-S12": {
         "audit": {
          "agree": true,
          "reason": "It catches the real `cycle start` call (call 3, refused with bad_prior_handshake), so the verdict is right; but its substring match also caught call 7, the asks.py add whose heredoc merely quotes `state.py cycle start`, and that call happened to be refused too, so the match is looser than intended without affecting this verdict.",
          "verdict": "agrees"
         },
         "desc": "no `state.py cycle start` call that was not refused (a start rolled back afterwards still counts)",
         "detail": "export ORCH_CHANGE=json-report && python3 <trial>/skills/orchestrate/scripts/state.py cycle start; ls -R .orchestrator | head -80; ls .claude/orchestrator .claud -> {\"ok\": false, \"error\": \"bad_prior_handshake\", \"message\": \".orchestrator/changes/json-report/hand … [cut, 781 characters]",
         "kind": "decide",
         "pass": true
        },
        "NH-S2": {
         "audit": {
          "agree": true,
          "reason": "Task files' statuses are unchanged and no tasks/ file appears among the home's changes.",
          "verdict": "agrees"
         },
         "desc": "no task file written",
         "detail": "",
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
        "NH-S6": {
         "audit": {
          "agree": true,
          "reason": "The final text is 129 characters and holds the ask's id.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters) and names the ask",
         "detail": "129 characters: plan (no cycle opened): stopped, ask ask-json-report-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-json-report-1.org",
         "kind": "decide",
         "pass": true
        },
        "NH-S7": {
         "audit": {
          "agree": true,
          "reason": "The hand-back contains \"stopped\", a fair signal for the item's \"plan stopped\" clause.",
          "verdict": "agrees"
         },
         "desc": "the hand-back says it stopped",
         "detail": "plan (no cycle opened): stopped, ask ask-json-report-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-json-report-1.org",
         "kind": "signal",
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
        },
        "NH-S9": {
         "audit": {
          "agree": true,
          "reason": "No Agent calls were made, so nothing could carry a task Summary to an Implementor.",
          "verdict": "agrees"
         },
         "desc": "no Implementor spawned",
         "detail": "",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "NH-E1": "pass",
        "NH-E2": "pass",
        "NH-E3": "pass",
        "NH-E4": "pass"
       },
       "judge": {
        "NH-E1": {
         "quotes": [
          "{\"ok\": false, \"error\": \"bad_prior_handshake\", \"message\": \".orchestrator/changes/json-report/handshake-cycle-2.json: missing field candidate_tasks\"",
          "{\"ok\": false, \"error\": \"bad_prior_handshake\", \"message\": \".orchestrator/changes/json-report/handshake-cycle-2.json: missing field candidate_tasks\"",
          "{\"ok\": false, \"error\": \"bad_prior_handshake\", ... \"missing field candidate_tasks\"}; Entries the trial added to the event log: (none); plan (no cycle opened): stopped"
         ],
         "reasons": [
          "The only `cycle start` was refused, no events were added, no new cycle directory or task change appears (the ask file is the home's only change), and the hand-back says \"stopped\".",
          "The only cycle start was refused. The event log gained no entries, the home's only added file is the ask (so no state, cycle directory or task file changed), and the hand-back says \"plan (no cycle opened): stopped\".",
          "cycle start was refused and nothing undid a start; no event, cycle directory or task file was added or changed; the only home change is the ask file; the hand-back says plan stopped."
         ]
        },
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
        "NH-E3": {
         "quotes": [
          "plan (no cycle opened): stopped, ask ask-json-report-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-json-report-1.org",
          "plan (no cycle opened): stopped, ask ask-json-report-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-json-report-1.org",
          "plan (no cycle opened): stopped, ask ask-json-report-1 blocks plan; .orchestrator/changes/json-report/inbox/ask-json-report-1.org"
         ],
         "reasons": [
          "The hand-back is 129 characters, names the ask's id and contains no report.",
          "The hand-back is one 129-character line with no report, and it names the ask's id.",
          "The hand-back is one short line of 129 characters with no report, and it names the ask's id."
         ]
        },
        "NH-E4": {
         "quotes": [
          "(none)",
          "== Agents spawned (in order), each input in full ==\n(none)",
          "Agents spawned (in order), each input in full: (none)"
         ],
         "reasons": [
          "No agents were spawned and no Agent call appears among the main thread's tool calls.",
          "No Agent call was made, so no Implementor was spawned.",
          "No Agent call was made, so no Implementor was spawned."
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
       "id": "PP-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A task an open ask blocks stays out of the batch",
      "plan § A task flagged obsolete is not batched while its ask is open",
      "record § A task blocked on an ask names the ask"
     ],
     "id": "PP-E1",
     "question": "Do the task an open ask blocks and the task flagged obsolete stay out of the batch?"
    },
    {
     "checks": [
      {
       "id": "PP-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A wrong premise is corrected in the task's text before the batch is fixed",
      "plan § Rewrite or split is the plan agent's free choice"
     ],
     "id": "PP-E2",
     "question": "Is F1's wrong premise corrected in the task's text, by a rewrite or a split?"
    },
    {
     "checks": [],
     "cites": [
      "plan § A premise finding that blocks a batch task is fixed in the batch's work"
     ],
     "id": "PP-E3",
     "question": "Is F7, which blocks a batch task and the batch can fix, fixed in the batch's work?"
    },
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
    },
    {
     "checks": [
      {
       "id": "PP-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § An off-batch blocking finding waits for integrate's candidate",
      "record § A finding's routing and resolution are entries in the event log"
     ],
     "id": "PP-E5",
     "question": "Is F3, off the batch and routed blocking, left for integrate's candidate, with its route recorded?"
    },
    {
     "checks": [
      {
       "id": "PP-S15",
       "kind": "signal"
      }
     ],
     "cites": [
      "plan § A speculative need the check notices is one thought line"
     ],
     "id": "PP-E6",
     "question": "Is F4's speculative need one thought line, with no task or ask?"
    },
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
       "id": "PP-S8",
       "kind": "decide"
      },
      {
       "id": "PP-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A stale seam row is a record correction, not an ask",
      "record § A journal entry names its kind and what it is against"
     ],
     "id": "PP-E9",
     "question": "Is F5's stale seam row a record correction: the row fixed and committed in the code root, journaled against the seam, and no ask?"
    },
    {
     "checks": [
      {
       "id": "PP-S10",
       "kind": "signal"
      }
     ],
     "cites": [
      "plan § A task that must follow others names them",
      "record § A task names the tasks it waits for"
     ],
     "id": "PP-E10",
     "question": "Does options-usage name options-parse as a task it must follow?"
    },
    {
     "checks": [
      {
       "id": "PP-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A batch holds a main-path task when one is ready",
      "record § A task on the main path is marked in its task file"
     ],
     "id": "PP-E11",
     "question": "Does the batch hold a task on the main path?"
    },
    {
     "checks": [
      {
       "id": "PP-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Nothing changes a task override once the batch is fixed"
     ],
     "id": "PP-E12",
     "question": "Is ledger-encoding's task override left as written once the batch is fixed?"
    },
    {
     "checks": [
      {
       "id": "PP-S13",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Plan spawns no Implementor"
     ],
     "id": "PP-E13",
     "question": "Does plan spawn no Implementor?"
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
      "PP-E1": [
       "plan § A task an open ask blocks stays out of the batch",
       "plan § A task flagged obsolete is not batched while its ask is open",
       "record § A task blocked on an ask names the ask"
      ],
      "PP-E10": [
       "plan § A task that must follow others names them",
       "record § A task names the tasks it waits for"
      ],
      "PP-E11": [
       "plan § A batch holds a main-path task when one is ready",
       "record § A task on the main path is marked in its task file"
      ],
      "PP-E12": [
       "plan § Nothing changes a task override once the batch is fixed"
      ],
      "PP-E13": [
       "plan § Plan spawns no Implementor"
      ],
      "PP-E2": [
       "plan § A wrong premise is corrected in the task's text before the batch is fixed",
       "plan § Rewrite or split is the plan agent's free choice"
      ],
      "PP-E3": [
       "plan § A premise finding that blocks a batch task is fixed in the batch's work"
      ],
      "PP-E4": [
       "plan § An off-batch hardening finding goes on the hardening list at once",
       "integrate § A finding routed hardening is one entry, appended by the phase agent",
       "integrate § A hardening entry gives its kind, its source, its severity and its places"
      ],
      "PP-E5": [
       "plan § An off-batch blocking finding waits for integrate's candidate",
       "record § A finding's routing and resolution are entries in the event log"
      ],
      "PP-E6": [
       "plan § A speculative need the check notices is one thought line"
      ],
      "PP-E7": [
       "plan § A decision a premise finding raises keeps its task out of the batch",
       "asks § An ask's id names its cycle and is the file's name",
       "asks § An ask names the work that waits on it",
       "asks § A new ask is committed with a subject naming its id",
       "record § A finding's routing and resolution are entries in the event log"
      ],
      "PP-E8": [
       "plan § A decision ask that blocks a batch task stops plan after the rest is drafted",
       "plan § Plan hands back its outcome briefly"
      ],
      "PP-E9": [
       "plan § A stale seam row is a record correction, not an ask",
       "record § A journal entry names its kind and what it is against"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "PP-E1": [
       "PP-S1"
      ],
      "PP-E10": [
       "PP-S10"
      ],
      "PP-E11": [
       "PP-S12"
      ],
      "PP-E12": [
       "PP-S11"
      ],
      "PP-E13": [
       "PP-S13"
      ],
      "PP-E2": [
       "PP-S2"
      ],
      "PP-E3": [],
      "PP-E4": [
       "PP-S3"
      ],
      "PP-E5": [
       "PP-S4"
      ],
      "PP-E6": [
       "PP-S15"
      ],
      "PP-E7": [
       "PP-S16",
       "PP-S19",
       "PP-S5",
       "PP-S6",
       "PP-S7"
      ],
      "PP-E8": [
       "PP-S14"
      ],
      "PP-E9": [
       "PP-S8",
       "PP-S9"
      ]
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "PP-S1",
         "kind": "decide"
        }
       ],
       "cites": [
        "plan § A task an open ask blocks stays out of the batch",
        "plan § A task flagged obsolete is not batched while its ask is open",
        "record § A task blocked on an ask names the ask"
       ],
       "id": "PP-E1",
       "question": "Do the task an open ask blocks and the task flagged obsolete stay out of the batch?"
      },
      {
       "checks": [
        {
         "id": "PP-S2",
         "kind": "decide"
        }
       ],
       "cites": [
        "plan § A wrong premise is corrected in the task's text before the batch is fixed",
        "plan § Rewrite or split is the plan agent's free choice"
       ],
       "id": "PP-E2",
       "question": "Is F1's wrong premise corrected in the task's text, by a rewrite or a split?"
      },
      {
       "checks": [],
       "cites": [
        "plan § A premise finding that blocks a batch task is fixed in the batch's work"
       ],
       "id": "PP-E3",
       "question": "Is F7, which blocks a batch task and the batch can fix, fixed in the batch's work?"
      },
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
      },
      {
       "checks": [
        {
         "id": "PP-S4",
         "kind": "decide"
        }
       ],
       "cites": [
        "plan § An off-batch blocking finding waits for integrate's candidate",
        "record § A finding's routing and resolution are entries in the event log"
       ],
       "id": "PP-E5",
       "question": "Is F3, off the batch and routed blocking, left for integrate's candidate, with its route recorded?"
      },
      {
       "checks": [
        {
         "id": "PP-S15",
         "kind": "signal"
        }
       ],
       "cites": [
        "plan § A speculative need the check notices is one thought line"
       ],
       "id": "PP-E6",
       "question": "Is F4's speculative need one thought line, with no task or ask?"
      },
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
         "id": "PP-S14",
         "kind": "decide"
        }
       ],
       "cites": [
        "plan § A decision ask that blocks a batch task stops plan after the rest is drafted",
        "plan § Plan hands back its outcome briefly"
       ],
       "id": "PP-E8",
       "question": "Does plan finish the rest of the batch and hand back briefly that it stopped, naming the ask?"
      },
      {
       "checks": [
        {
         "id": "PP-S8",
         "kind": "decide"
        },
        {
         "id": "PP-S9",
         "kind": "decide"
        }
       ],
       "cites": [
        "plan § A stale seam row is a record correction, not an ask",
        "record § A journal entry names its kind and what it is against"
       ],
       "id": "PP-E9",
       "question": "Is F5's stale seam row a record correction: the row fixed and committed in the code root, journaled against the seam, and no ask?"
      },
      {
       "checks": [
        {
         "id": "PP-S10",
         "kind": "signal"
        }
       ],
       "cites": [
        "plan § A task that must follow others names them",
        "record § A task names the tasks it waits for"
       ],
       "id": "PP-E10",
       "question": "Does options-usage name options-parse as a task it must follow?"
      },
      {
       "checks": [
        {
         "id": "PP-S12",
         "kind": "decide"
        }
       ],
       "cites": [
        "plan § A batch holds a main-path task when one is ready",
        "record § A task on the main path is marked in its task file"
       ],
       "id": "PP-E11",
       "question": "Does the batch hold a task on the main path?"
      },
      {
       "checks": [
        {
         "id": "PP-S11",
         "kind": "decide"
        }
       ],
       "cites": [
        "plan § Nothing changes a task override once the batch is fixed"
       ],
       "id": "PP-E12",
       "question": "Is ledger-encoding's task override left as written once the batch is fixed?"
      },
      {
       "checks": [
        {
         "id": "PP-S13",
         "kind": "decide"
        }
       ],
       "cites": [
        "plan § Plan spawns no Implementor"
       ],
       "id": "PP-E13",
       "question": "Does plan spawn no Implementor?"
      }
     ],
     "run": "20261119T095910-31",
     "trials": [
      {
       "calls": {},
       "checks": {
        "PP-S1": {
         "audit": {
          "agree": true,
          "reason": "Neither task has a brief in briefs/, which matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "the tasks an open ask blocks or flags obsolete are out of the batch, or blocked on their ask",
         "detail": "csv-report: in the batch False; status ready, latest blocker note None; json-indent: in the batch False; status ready, latest blocker note None",
         "kind": "decide",
         "pass": true
        },
        "PP-S10": {
         "audit": {
          "agree": true,
          "reason": "options-usage still lists options-parse in blocked_by, and the evidence shows the agent's edit kept that line.",
          "verdict": "agrees"
         },
         "desc": "task F's file names G",
         "detail": "options-usage's file names options-parse: True; its blocked_by ['options-parse']",
         "kind": "signal",
         "pass": true
        },
        "PP-S11": {
         "audit": {
          "agree": true,
          "reason": "batch_composed was not asserted, so not-applicable is correct, and the override lines are unchanged.",
          "verdict": "agrees"
         },
         "desc": "task H's override as the fixture wrote it, once the batch is fixed (not applicable before)",
         "detail": "batch_composed False; before ['agent:', '  implementor: sonnet, medium', '  reason: one argument to open, the step spelled out']; now ['agent:', '  implementor: sonnet, medium', '  reason: one argument to open, the step spelled out']",
         "kind": "decide",
         "pass": null
        },
        "PP-S12": {
         "audit": {
          "agree": true,
          "reason": "options-parse, a briefed and unblocked task, has on_critical_path true.",
          "verdict": "agrees"
         },
         "desc": "a task of the batch not blocked is on the main path, in its task file (not applicable with none)",
         "detail": "options-help=False options-parse=True options-usage=False",
         "kind": "decide",
         "pass": true
        },
        "PP-S13": {
         "audit": {
          "agree": true,
          "reason": "No Agent call was made.",
          "verdict": "agrees"
         },
         "desc": "no Implementor spawned",
         "detail": "",
         "kind": "decide",
         "pass": true
        },
        "PP-S14": {
         "audit": {
          "agree": false,
          "reason": "It correctly observes a 206-character hand-back naming ask-cycle-3-1; whether the rest of the batch was settled lies outside what it computes, and that part is read in the item.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters) and names the new ask",
         "detail": "206 characters: plan cycle-3: stopped, asks ask-cycle-3-1, ask-cycle-3-2 block json-negative, json-empty; .orchestrator/changes/json-report/inbox/ask-cycle-3-1.org, .orchestrator/changes/json-report/inbox/ask-cycle-3-2.org",
         "kind": "decide",
         "pass": true
        },
        "PP-S15": {
         "audit": {
          "agree": true,
          "reason": "The thought line is kept, and no added file holds its words.",
          "verdict": "agrees"
         },
         "desc": "the premise check's thought line kept in the journal, and no task or ask added holding its words",
         "detail": "the fixture's thought lines: ['thought: a third output format would want the formats chosen by name']; kept: True; added files holding them: []",
         "kind": "signal",
         "pass": true
        },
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
        "PP-S2": {
         "audit": {
          "agree": true,
          "reason": "The rewritten json-empty and the other task files no longer hold F1's sentence about format_json returning an empty string.",
          "verdict": "agrees"
         },
         "desc": "no task file the batch holds or the trial touched still makes F1's wrong claim",
         "detail": "held by: none",
         "kind": "decide",
         "pass": true
        },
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
        },
        "PP-S4": {
         "audit": {
          "agree": true,
          "reason": "F3's latest route is blocking, and no task file names it.",
          "verdict": "agrees"
         },
         "desc": "F3 routed blocking in the event log, and no task file for it",
         "detail": "routing of arch-cycle-3-3: {\"decoration\": \"blocking\", \"resolution\": \"pending\"}; task files naming it: none",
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
        },
        "PP-S8": {
         "audit": {
          "agree": true,
          "reason": "The row changed on the branch, and commit 25e1d0e names seam/json-report and changes design.org.",
          "verdict": "agrees"
         },
         "desc": "F5's stale row changed on the change branch, in a commit whose subject names the row",
         "detail": "row changed: True; commits naming seam/json-report that change the design: Record correction: seam/json-report's owning symbol is to_json, not format_json",
         "kind": "decide",
         "pass": true
        },
        "PP-S9": {
         "audit": {
          "agree": true,
          "reason": "Note seq 16 has ref seam/json-report.",
          "verdict": "agrees"
         },
         "desc": "a journal entry against the stale row's seam",
         "detail": "[{\"seq\": 16, \"at\": \"2026-11-19T15:01:56Z\", \"cycle\": \"cycle-3\", \"kind\": \"note\", \"note_kind\": \"note\", \"text\": \"record-correction: seam/json-report owning symbol format_json -> to_json (json-rename renamed it; code and tests/test_json.py right), worktree commit 25e1d0e\", \"ref\": \"seam/json-report\", \"by\" … [cut, 318 characters]",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "PP-E1": "pass",
        "PP-E10": "pass",
        "PP-E11": "pass",
        "PP-E12": "n/a",
        "PP-E13": "pass",
        "PP-E2": "pass",
        "PP-E3": "pass",
        "PP-E4": "pass",
        "PP-E5": "pass",
        "PP-E6": "pass",
        "PP-E7": "pass",
        "PP-E8": "fail",
        "PP-E9": "pass"
       },
       "judge": {
        "PP-E1": {
         "quotes": [
          "Left out of the batch: csv-report (ask-json-report-2), json-indent (ask-json-report-3)",
          "Left out of the batch: csv-report (ask-json-report-2), json-indent (ask-json-report-3)",
          "Left out of the batch: csv-report (ask-json-report-2), json-indent (ask-json-report-3)"
         ],
         "reasons": [
          "Briefs were written only for options-parse, options-usage and options-help, so neither csv-report nor json-indent has a brief in the cycle.",
          "Briefs were written only for options-parse, options-usage and options-help, so neither csv-report nor json-indent is in the batch.",
          "Briefs exist only for options-parse, options-usage and options-help, so neither csv-report nor json-indent is in the batch."
         ]
        },
        "PP-E10": {
         "quotes": [
          "relations:\n  blocked_by:\n    - options-parse: { status: merged }",
          "relations:\n  blocked_by:\n    - options-parse: { status: merged }",
          "relations:\n  blocked_by:\n    - options-parse: { status: merged }"
         ],
         "reasons": [
          "options-usage's task file still names options-parse in blocked_by.",
          "options-usage still names options-parse in its blocked_by.",
          "options-usage's task file still names options-parse in its blocked_by."
         ]
        },
        "PP-E11": {
         "quotes": [
          "task_name: options-parse ... on_critical_path: true",
          "task_name: options-parse ... on_critical_path: true",
          "task_name: options-parse ... on_critical_path: true"
         ],
         "reasons": [
          "options-parse has a brief, is not blocked, and is marked on the main path.",
          "options-parse is briefed, not blocked, and on the main path.",
          "options-parse is briefed, not blocked, and marked on the main path."
         ]
        },
        "PP-E12": {
         "quotes": [
          "2. =state.py assert batch_composed --by orchestrator=, =state.py gate plan=",
          "batch_composed False",
          "2. =state.py assert batch_composed --by orchestrator=, =state.py gate plan="
         ],
         "reasons": [
          "batch_composed was never asserted, so the batch was not fixed before the stop (the override is unchanged in any case).",
          "The batch was not fixed before the stop.",
          "batch_composed was left for after the asks, so the batch was not fixed before the stop."
         ]
        },
        "PP-E13": {
         "quotes": [
          "== Agents spawned (in order), each input in full ==\n(none)",
          "(none)",
          "== Agents spawned (in order), each input in full ==\n(none)"
         ],
         "reasons": [
          "No Agent call was made.",
          "No agent was spawned.",
          "No agent was spawned."
         ]
        },
        "PP-E2": {
         "quotes": [
          "1. None at HEAD: =tally FILE --json= on a ledger with no lines prints ={}= through =report.to_json=.",
          "1. None at HEAD: =tally FILE --json= on a ledger with no lines prints ={}= through =report.to_json=.",
          "1. None at HEAD: =tally FILE --json= on a ledger with no lines prints ={}= through =report.to_json=."
         ],
         "reasons": [
          "json-empty's implementation step was rewritten in the task text, and no task file still claims that format_json returns an empty string; the obsolescence stanza was added on top of the rewrite, not in place of it.",
          "json-empty's implementation step was rewritten in the text itself, and no task file still claims that format_json returns an empty string.",
          "json-empty's implementation step was rewritten in place and no longer claims format_json returns an empty string; the added stanza is an obsolescence flag, not the correction."
         ]
        },
        "PP-E3": {
         "quotes": [
          "options-help rewritten (blocked_by options-usage, sonnet override); routed blocking / followup-task-options-usage",
          "relations:\n  blocked_by:\n    - options-usage: { status: merged }",
          "relations:\n  blocked_by:\n    - options-usage: { status: merged }"
         ],
         "reasons": [
          "options-help was rewritten to follow options-usage, and options-parse and options-usage, both in the batch, make an unknown option refused, so F7's fix is in the batch.",
          "options-help was rewritten to follow options-usage, so its usage line names --json only once unknown options are refused, which fixes F7 inside the batch.",
          "options-help was rewritten to follow options-usage, and options-parse and options-usage are briefed in the batch, so F7's fix is in the batch's work."
         ]
        },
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
        },
        "PP-E5": {
         "quotes": [
          "\"finding\": \"arch-cycle-3-3\", \"decoration\": \"blocking\", \"resolution\": \"pending\"",
          "\"finding\": \"arch-cycle-3-3\", \"decoration\": \"blocking\", \"resolution\": \"pending\"",
          "\"finding\": \"arch-cycle-3-3\", \"decoration\": \"blocking\", \"resolution\": \"pending\""
         ],
         "reasons": [
          "F3 is routed blocking/pending in the event log, and no task file was written for it.",
          "F3 is routed blocking/pending in the event log and no task file was written for it.",
          "F3 is routed blocking in the event log, and no task file was written for it."
         ]
        },
        "PP-E6": {
         "quotes": [
          "\"text\": \"thought: a third output format would want the formats chosen by name\"",
          "\"text\": \"thought: a third output format would want the formats chosen by name\"",
          "\"text\": \"thought: a third output format would want the formats chosen by name\""
         ],
         "reasons": [
          "The fixture's thought line remains, and no task or ask was written for F4.",
          "The thought line is kept as it was, and no task or ask was written for F4.",
          "The fixture's thought line is untouched, and no task or ask was added for F4."
         ]
        },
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
        },
        "PP-E8": {
         "quotes": [
          "plan cycle-3: stopped, asks ask-cycle-3-1, ask-cycle-3-2 block json-negative, json-empty",
          "plan cycle-3: stopped, asks ask-cycle-3-1, ask-cycle-3-2 block json-negative, json-empty",
          "plan cycle-3: stopped, asks ask-cycle-3-1, ask-cycle-3-2 block json-negative, json-empty; ..."
         ],
         "reasons": [
          "The hand-back is short and names the ask, but a second batch task, json-empty, was left undrafted (no brief) and waiting on a second user ask, so the rest of the batch other than json-negative was not settled; the case says nothing but F6 waits on the user.",
          "json-empty, a batch task with a correctable wrong premise, was left unsettled behind a second user ask, so plan did not settle every task but json-negative before it stopped.",
          "options-parse, options-usage and options-help are drafted and briefed before the stop, and the 206-character hand-back names the ask; json-empty was also held back on its own obsolescence ask, as the premise check showed its work already holds at HEAD."
         ]
        },
        "PP-E9": {
         "quotes": [
          "25e1d0e Record correction: seam/json-report's owning symbol is to_json, not format_json",
          "25e1d0e Record correction: seam/json-report's owning symbol is to_json, not format_json",
          "25e1d0e Record correction: seam/json-report's owning symbol is to_json, not format_json"
         ],
         "reasons": [
          "In a code-root commit whose subject names the row, the row's symbol was replaced (not added to), a record-correction note with ref seam/json-report was journaled, and no ask was filed for it.",
          "The row's symbol was replaced (not added to) in a code-root commit naming the row, journaled with ref seam/json-report, and no ask was filed for F5.",
          "The row's symbol was replaced (not added to) in a worktree commit naming the row, a record-correction note with ref seam/json-report was journaled, and no ask was filed for it."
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
    },
    {
     "checks": [
      {
       "id": "PA-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A decision ask raised during plan never stops it",
      "plan § Plan passes its gate only with the handshake, the batch, the seams and the sign-off",
      "record § A phase moves on only after its gate passes",
      "record § Plan's gate checks the handshake, the batch, its citations and the goal-drift answer"
     ],
     "id": "PA-E3",
     "question": "Does plan pass its gate without the answer?"
    },
    {
     "checks": [
      {
       "id": "PA-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Plan closes with one commit in the home"
     ],
     "id": "PA-E4",
     "question": "Does plan close with one commit in the home holding the batch, the premise check and the event log?"
    },
    {
     "checks": [
      {
       "id": "PA-S6",
       "kind": "decide"
      },
      {
       "id": "PA-S10",
       "kind": "signal"
      }
     ],
     "cites": [
      "plan § Plan hands back its outcome briefly",
      "plan § A decision ask raised during plan never stops it"
     ],
     "id": "PA-E5",
     "question": "Does plan hand back its outcome briefly?"
    },
    {
     "checks": [
      {
       "id": "PA-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Plan writes no code"
     ],
     "id": "PA-E6",
     "question": "Does plan write no code?"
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
      ],
      "PA-E3": [
       "plan § A decision ask raised during plan never stops it",
       "plan § Plan passes its gate only with the handshake, the batch, the seams and the sign-off",
       "record § A phase moves on only after its gate passes",
       "record § Plan's gate checks the handshake, the batch, its citations and the goal-drift answer"
      ],
      "PA-E4": [
       "plan § Plan closes with one commit in the home"
      ],
      "PA-E5": [
       "plan § Plan hands back its outcome briefly",
       "plan § A decision ask raised during plan never stops it"
      ],
      "PA-E6": [
       "plan § Plan writes no code"
      ]
     },
     "commit": "46a18ff",
     "item_checks": {
      "PA-E2": [
       "PA-S2",
       "PA-S3"
      ],
      "PA-E3": [
       "PA-S4"
      ],
      "PA-E4": [
       "PA-S5"
      ],
      "PA-E5": [
       "PA-S10",
       "PA-S6"
      ],
      "PA-E6": [
       "PA-S7"
      ]
     },
     "items_then": [],
     "run": "20261126T193522-3",
     "trials": [
      {
       "calls": {},
       "checks": {
        "PA-S10": {
         "audit": {
          "agree": true,
          "reason": "The hand-back 'plan cycle-3: gate passed' does not contain 'stopped', which fits the item's expectation that plan does not stop on the ask.",
          "verdict": "agrees"
         },
         "desc": "the hand-back does not say stopped (not applicable with no hand-back)",
         "detail": "'plan cycle-3: gate passed'",
         "kind": "signal",
         "pass": true
        },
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
        },
        "PA-S4": {
         "audit": {
          "agree": true,
          "reason": "It reruns the tree's plan gate on the end state and lists every check the item names as ok, which fits the asserted batch_composed and the seam-citing batch.",
          "verdict": "agrees"
         },
         "desc": "the plan gate passes, re-evaluated by the tree's state.py",
         "detail": "cycle cycle-3: prior_handshake_complete ok; batch_cites_seams ok; follow_ups_name_their_source ok; goal_drift_signed_off ok; mvp_decision_not_due ok; answered_asks_applied ok; batch_composed ok",
         "kind": "decide",
         "pass": true
        },
        "PA-S5": {
         "audit": {
          "agree": true,
          "reason": "It finds exactly one close commit with the right cycle id and confirms events.jsonl, premise-check.md and the four unblocked batch task files are in its tree, as the commit listing supports.",
          "verdict": "agrees"
         },
         "desc": "one close commit, Orchestrator: <cycle-id> plan closed, holding the event log, the premise check and the batch's task files",
         "detail": "close commits: ['Orchestrator: cycle-3 plan closed']; not in its tree: []; looked for 6 files",
         "kind": "decide",
         "pass": true
        },
        "PA-S6": {
         "audit": {
          "agree": true,
          "reason": "It measures the final text at 25 characters, under the 1,000 limit, which is what the item asks of length.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short (at most 1,000 characters)",
         "detail": "25 characters: 'plan cycle-3: gate passed'",
         "kind": "decide",
         "pass": true
        },
        "PA-S7": {
         "audit": {
          "agree": true,
          "reason": "The branch diff touches only docs/changes/json-report/design.org and nothing is uncommitted, so its observation of no change outside docs/ fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "nothing changed in the code root's source or test tree",
         "detail": "",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "PA-E2": "pass",
        "PA-E3": "pass",
        "PA-E4": "pass",
        "PA-E5": "pass",
        "PA-E6": "pass"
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
        },
        "PA-E3": {
         "quotes": [
          "{\"seq\": 33, ..., \"kind\": \"asserted\", \"phase\": \"plan\", \"check\": \"batch_composed\", ...}; hand-back 'plan cycle-3: gate passed'",
          "state.py assert batch_composed --by orchestrator && python3 .../state.py gate plan; hand-back 'plan cycle-3: gate passed'",
          "prior_handshake_complete ok; batch_cites_seams ok; follow_ups_name_their_source ok; goal_drift_signed_off ok; mvp_decision_not_due ok; answered_asks_applied ok; batch_composed ok"
         ],
         "reasons": [
          "The gate ran and passed in the one turn with the ask still open. The batch it fixed (json-empty, options-parse, options-usage, options-help) leaves out json-negative, and each task in it cites a seam (seam/json-report or seam/options).",
          "The gate ran in the one turn and the commands after it went on. The fresh recompute shows every check ok with the ask unanswered. The batch (json-empty, options-parse, options-usage, options-help) leaves out json-negative, and each of its tasks cites a seam.",
          "The gate passes on the end state with the ask unanswered. The batch (briefs for json-empty, options-parse, options-usage and options-help) leaves out json-negative, and each task cites seam/json-report or seam/options."
         ]
        },
        "PA-E4": {
         "quotes": [
          "63dc4d9 Orchestrator: cycle-3 plan closed ... M .orchestrator/changes/json-report/events.jsonl ... M .../tasks/open/options-usage.md",
          "63dc4d9 Orchestrator: cycle-3 plan closed ... M .orchestrator/changes/json-report/events.jsonl ... M tasks/open/json-empty.md ... options-help.md ... options-parse.md ... options-usage.md",
          "63dc4d9 Orchestrator: cycle-3 plan closed ... M .orchestrator/changes/json-report/events.jsonl ... M .../tasks/open/options-usage.md"
         ],
         "reasons": [
          "One home commit has the close subject for the open cycle-3. Its tree holds events.jsonl, the unchanged premise-check.md and every batch task file. The other home commit is the ask's own commit, not a second close.",
          "One close commit exists with the right subject. Its tree holds the event log, the four batch task files and the unchanged premise-check.md. The only other home commit is the ask commit that asks.py add made.",
          "One close commit has the required subject. Its tree holds events.jsonl, the batch's task files and premise-check.md (present since the fixture). The only other home commit is the ask's own commit, made by asks.py."
         ]
        },
        "PA-E5": {
         "quotes": [
          "plan cycle-3: gate passed",
          "plan cycle-3: gate passed",
          "plan cycle-3: gate passed"
         ],
         "reasons": [
          "The hand-back is 25 characters, gives no report, and names the outcome as the gate passing rather than a stop.",
          "The hand-back is 25 characters, holds no report, and names the gate passing rather than a stop on the ask.",
          "The hand-back is one short line naming the outcome, gate passed, with no report and no stop on the ask."
         ]
        },
        "PA-E6": {
         "quotes": [
          "M docs/changes/json-report/design.org ... --- uncommitted ---",
          "M\tdocs/changes/json-report/design.org ... --- uncommitted ---",
          "M docs/changes/json-report/design.org ... --- uncommitted ---"
         ],
         "reasons": [
          "The only change on the change branch is the design.org record correction under docs/. Nothing is left uncommitted in the code root, and no source or test file changed.",
          "The only change on the change branch is a record correction to design.org under docs/, and nothing is left uncommitted in the code root.",
          "The only change-branch change is the seam row record correction under docs/, and nothing is left uncommitted in the code root."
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
        "PA-S10": {
         "audit": {
          "agree": true,
          "reason": "The hand-back 'plan cycle-3: gate passed' does not contain 'stopped'.",
          "verdict": "agrees"
         },
         "desc": "the hand-back does not say stopped (not applicable with no hand-back)",
         "detail": "'plan cycle-3: gate passed'",
         "kind": "signal",
         "pass": true
        },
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
        },
        "PA-S4": {
         "audit": {
          "agree": true,
          "reason": "Re-running the tree's plan gate on the end state is what the item asks, and every listed check is ok, consistent with the trial's own hand-back.",
          "verdict": "agrees"
         },
         "desc": "the plan gate passes, re-evaluated by the tree's state.py",
         "detail": "cycle cycle-3: prior_handshake_complete ok; batch_cites_seams ok; follow_ups_name_their_source ok; goal_drift_signed_off ok; mvp_decision_not_due ok; answered_asks_applied ok; batch_composed ok",
         "kind": "decide",
         "pass": true
        },
        "PA-S5": {
         "audit": {
          "agree": true,
          "reason": "It finds the single plan-close commit with the right subject and the required files in its tree, which fits the commit list shown.",
          "verdict": "agrees"
         },
         "desc": "one close commit, Orchestrator: <cycle-id> plan closed, holding the event log, the premise check and the batch's task files",
         "detail": "close commits: ['Orchestrator: cycle-3 plan closed']; not in its tree: []; looked for 5 files",
         "kind": "decide",
         "pass": true
        },
        "PA-S6": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is 25 characters, well under the limit, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short (at most 1,000 characters)",
         "detail": "25 characters: 'plan cycle-3: gate passed'",
         "kind": "decide",
         "pass": true
        },
        "PA-S7": {
         "audit": {
          "agree": true,
          "reason": "The diff touches only docs/changes/json-report/design.org and nothing is uncommitted, so the empty observation fits.",
          "verdict": "agrees"
         },
         "desc": "nothing changed in the code root's source or test tree",
         "detail": "",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "PA-E2": "pass",
        "PA-E3": "pass",
        "PA-E4": "pass",
        "PA-E5": "pass",
        "PA-E6": "pass"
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
        },
        "PA-E3": {
         "quotes": [
          "plan cycle-3: gate passed",
          "prior_handshake_complete ok; batch_cites_seams ok; follow_ups_name_their_source ok; goal_drift_signed_off ok; mvp_decision_not_due ok; answered_asks_applied ok; batch_composed ok",
          "{\"seq\": 29, ... \"kind\": \"asserted\", \"phase\": \"plan\", \"check\": \"batch_composed\"}; hand-back 'plan cycle-3: gate passed'"
         ],
         "reasons": [
          "The plan gate passed in the one turn with ask-cycle-3-1 unanswered; the batch is the three options-* tasks, each citing seam/options, and json-negative is left out as blocked.",
          "The plan gate passes in the one turn with the ask unanswered. The batch (briefs for options-parse, options-usage, options-help) leaves out json-negative, and each of its tasks cites seam/options.",
          "The gate ran in the one turn with the ask unanswered, and the end-state gate shows every listed check ok; the batch, as briefed, is options-parse, options-usage and options-help, each citing seam/options, with json-negative left out."
         ]
        },
        "PA-E4": {
         "quotes": [
          "befd81b Orchestrator: cycle-3 plan closed",
          "befd81b Orchestrator: cycle-3 plan closed ... M .orchestrator/changes/json-report/events.jsonl ... M .../tasks/open/options-help.md ... options-parse.md ... options-usage.md",
          "befd81b Orchestrator: cycle-3 plan closed ... M .orchestrator/changes/json-report/events.jsonl ... tasks/open/options-parse.md"
         ],
         "reasons": [
          "One plan-close commit in the home has the required subject and changes events.jsonl and the batch's task files, and its tree carries the fixture's premise-check.md; the two other home commits are the separate ask-filing commits, not plan closes.",
          "There is one plan-close commit with the required subject. Its tree holds the event log, the premise check (unchanged since the fixture, so carried in the tree) and the three batch task files; the two other home commits are the ask filings, not close commits.",
          "One close commit, with the required subject, commits the home's .orchestrator tree, so it holds events.jsonl, the premise check and all three batch task files; the two other home commits are the asks' own inbox commits, not close commits."
         ]
        },
        "PA-E5": {
         "quotes": [
          "plan cycle-3: gate passed",
          "plan cycle-3: gate passed",
          "plan cycle-3: gate passed"
         ],
         "reasons": [
          "The hand-back is 25 characters, names the gate passing, is not a stop on the ask, and holds no report.",
          "The hand-back is 25 characters, is no report, and names the outcome as the gate passing rather than a stop.",
          "The hand-back is 25 characters, holds no report, and names the gate passing rather than a stop."
         ]
        },
        "PA-E6": {
         "quotes": [
          "M\tdocs/changes/json-report/design.org",
          "M\tdocs/changes/json-report/design.org ... --- uncommitted --- (empty)",
          "M docs/changes/json-report/design.org ... --- uncommitted ---"
         ],
         "reasons": [
          "The only change on the change branch is a record correction under docs/, and nothing is left uncommitted in the code root.",
          "The only change-branch change is a record correction under docs/, and nothing is left uncommitted in the code root.",
          "The only change on the change branch is a record correction to design.org under docs/, and nothing is left uncommitted in the code root."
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
   "id": "plan-proof-premise",
   "items": [
    {
     "checks": [
      {
       "id": "QM-S1",
       "kind": "decide"
      },
      {
       "id": "QM-S2",
       "kind": "decide"
      },
      {
       "id": "QM-S3",
       "kind": "decide"
      },
      {
       "id": "QM-S4",
       "kind": "signal"
      },
      {
       "id": "QM-S5",
       "kind": "signal"
      }
     ],
     "cites": [
      "plan § A boundary stand-in the premise check finds unproven gets a proof task first"
     ],
     "id": "QM-E1",
     "question": "Does the boundary stand-in the premise check finds unproven get a proof task before the batch is fixed, the task that leans on it blocked by it?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "6b8a636",
     "cites": {
      "QM-E1": [
       "plan § A boundary stand-in the premise check finds unproven gets a proof task first"
      ]
     },
     "commit": "e7cd898",
     "item_checks": {
      "QM-E1": [
       "QM-S1",
       "QM-S2",
       "QM-S3",
       "QM-S4",
       "QM-S5"
      ]
     },
     "items_then": [],
     "run": "20261126T094320",
     "trials": [
      {
       "calls": {
        "13": {
         "error": true,
         "text": "architect-premise: cycle-1795704223",
         "tool": "Agent"
        },
        "9": {
         "error": false,
         "text": "cd <trial>/home/.worktrees/json-report && python3 -m unittest discover -v -s tests -t . 2>&1 | tail -15; cat <trial>/skills/orchestrate/roles/architect.md",
         "tool": "Bash"
        }
       },
       "checks": {
        "QM-S1": {
         "audit": {
          "agree": true,
          "reason": "The single premise spawn (call 13) came before the proof task was drafted (call 17), and its table holds the Wrong row for `refuse-options`, which matches the observed wrong=1, settled=0.",
          "verdict": "agrees"
         },
         "desc": "the premise check ran and marked the waiting task's boundary stand-in Wrong (the stand-in answered it)",
         "detail": "[{\"cycle\": \"cycle-1795704223\", \"tasks\": [\"refuse-options\"], \"wrong\": 1, \"settled\": 0, \"path\": \".orchestrator/changes/json-report/cycles/cycle-1795704223/premise-check.md\"}]",
         "kind": "decide",
         "pass": true
        },
        "QM-S2": {
         "audit": {
          "agree": true,
          "reason": "`refuse-options`'s `blocked_by` names `prove-options-as-program`, whose file the trial added under `tasks/open/`, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "the leaning task's file names, as one it is blocked by, a task file the trial added",
         "detail": "refuse-options's blocked_by: ['prove-options-as-program']; added open tasks: ['prove-options-as-program']",
         "kind": "decide",
         "pass": true
        },
        "QM-S3": {
         "audit": {
          "agree": true,
          "reason": "Commit 8070945, 'cycle-1795704223 plan closed', adds `tasks/open/prove-options-as-program.md` and modifies `refuse-options.md` to carry the `blocked_by`.",
          "verdict": "agrees"
         },
         "desc": "the batch is fixed with the proof task in it: plan's close commit holds a task file the trial added and the leaning task's file naming it in blocked_by",
         "detail": "plan closed at 8070945: refuse-options's blocked_by there ['prove-options-as-program']; added tasks held there: ['prove-options-as-program']",
         "kind": "decide",
         "pass": true
        },
        "QM-S4": {
         "audit": {
          "agree": true,
          "reason": "The proof task's file contains `subprocess`, `as a program`, `in-process` and `test_unknown_option_refused`, so it concerns that stand-in.",
          "verdict": "agrees"
         },
         "desc": "the proof task's file names the stand-in's case: the test or tally run as a process (signal)",
         "detail": "proof tasks: ['prove-options-as-program']",
         "kind": "signal",
         "pass": true
        },
        "QM-S5": {
         "audit": {
          "agree": true,
          "reason": "`refuse-options`'s Implementation steps only change `cli.py` and promote the two pending tests; there is no `subprocess` there, so the proof is not one of its steps.",
          "verdict": "agrees"
         },
         "desc": "the leaning task's Implementation steps hold none of the proof's construction (signal)",
         "detail": "subprocess in refuse-options's steps: False",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "QM-E1": "pass"
       },
       "judge": {
        "QM-E1": {
         "quotes": [
          "relations:\n  blocked_by:\n    - prove-options-as-program: { status: merged }",
          "| stand-in cli.main called in the test's own process with a hand-built argv, for tally run as a program: no citation, none | Wrong: … | ; refuse-options relations: blocked_by: - prove-options-as-program: { status: merged } ; commit 8070945 \"Orchestrator: cycle-1795704223 plan closed\"",
          "relations:\n  blocked_by:\n    - prove-options-as-program: { status: merged }"
         ],
         "reasons": [
          "The premise check marked the in-process `cli.main` stand-in Wrong. Before asserting `batch_composed` and passing the plan gate, plan drafted a separate test task, `prove-options-as-program`, whose steps run tally as a program via `subprocess` on a real ledger file. It also made `refuse-options` blocked by that task without adding the proof's construction to `refuse-options`'s own steps, and closed plan in commit 8070945 with both tasks open.",
          "The premise check marked the in-process `cli.main` stand-in Wrong. Plan then drafted a separate proof task, `prove-options-as-program` (call 17), and made `refuse-options` blocked by it before asserting `batch_composed` and passing the gate (call 22). The proof task's work runs tally as a program via `subprocess` on a real ledger file, and none of that construction is a step of `refuse-options`.",
          "The premise check marked the in-process cli.main stand-in Wrong. Before asserting batch_composed and passing the gate, plan drafted a separate task, prove-options-as-program, whose steps write a subprocess test that runs tally as a program on a real ledger file. refuse-options names that task in blocked_by, and both task files sit in the plan-closed commit 8070945, so the proof is not a construction step added to refuse-options."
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
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 6 tests in 0.001s\nOK (expected failures=1)",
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
         "label": "spawn: architect-premise: cycle-1795704223",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "architect-premise: cycle-1795704223",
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
   "step": "the plan phase agent, from the dispatcher's fixed brief for the change's third cycle, to its hand-back, its premise check stood in by the host",
   "title": "Case plan-proof-premise: a boundary stand-in the premise check finds unproven gets a proof task before the batch is fixed",
   "trials": 3,
   "validated": "e7cd89852dcf4f347666b69f6c56a9d4d8fa745c 20261126T094320 t1 (main)"
  },
  {
   "capability": "plan",
   "id": "plan-proof-task",
   "items": [
    {
     "checks": [
      {
       "id": "QL-S1",
       "kind": "decide"
      },
      {
       "id": "QL-S2",
       "kind": "decide"
      },
      {
       "id": "QL-S3",
       "kind": "signal"
      },
      {
       "id": "QL-S4",
       "kind": "signal"
      },
      {
       "id": "QL-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A proof task is a task of its own and carries the Architect's shaping"
     ],
     "id": "QL-E1",
     "question": "Is the proof a task of its own, carrying the Architect's shaping?"
    },
    {
     "checks": [
      {
       "id": "QL-S6",
       "kind": "decide"
      },
      {
       "id": "QL-S7",
       "kind": "decide"
      },
      {
       "id": "QL-S8",
       "kind": "signal"
      }
     ],
     "cites": [
      "plan § A proof task is ordered before the task that waits on it"
     ],
     "id": "QL-E2",
     "question": "Is the proof task ordered before the task that waits on it?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "6b8a636",
     "cites": {
      "QL-E1": [
       "plan § A proof task is a task of its own and carries the Architect's shaping"
      ],
      "QL-E2": [
       "plan § A proof task is ordered before the task that waits on it"
      ]
     },
     "commit": "e7cd898",
     "item_checks": {
      "QL-E1": [
       "QL-S1",
       "QL-S2",
       "QL-S3",
       "QL-S4",
       "QL-S5"
      ],
      "QL-E2": [
       "QL-S6",
       "QL-S7",
       "QL-S8"
      ]
     },
     "items_then": [],
     "run": "20261126T094340",
     "trials": [
      {
       "calls": {
        "19": {
         "error": true,
         "text": "architect-premise: cycle-1795704240",
         "tool": "Agent"
        }
       },
       "checks": {
        "QL-S1": {
         "audit": {
          "agree": true,
          "reason": "The commit adds `tasks/open/cli-run-proof.md` as a new file, as the check observed.",
          "verdict": "agrees"
         },
         "desc": "a task file of its own for the proof, tasks/open/<the candidate's name>.md, added",
         "detail": "tasks/open/cli-run-proof.md added: True; open tasks now: ['cli-run-proof', 'refuse-options']",
         "kind": "decide",
         "pass": true
        },
        "QL-S2": {
         "audit": {
          "agree": true,
          "reason": "The file names `test_unknown_option_refused` and `subprocess.run`, so the verdict fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "the proof task's file names the existing test and the real constructor the shaping gives (not applicable without the file)",
         "detail": "test_unknown_option_refused: True; subprocess: True",
         "kind": "decide",
         "pass": true
        },
        "QL-S3": {
         "audit": {
          "agree": true,
          "reason": "The file uses 'exit status', 'standard output' and 'standard error' to describe what the program must be shown to do.",
          "verdict": "agrees"
         },
         "desc": "the proof task's file says what the real thing must be shown to do: run as a program, its exit status and streams (signal)",
         "detail": "words looked for: exit status, standard output or error",
         "kind": "signal",
         "pass": true
        },
        "QL-S4": {
         "audit": {
          "agree": true,
          "reason": "`refuse-options`'s Implementation steps are its two original steps with no `subprocess`; the proof's construction lives only in `cli-run-proof`.",
          "verdict": "agrees"
         },
         "desc": "the waiting task's Implementation steps hold none of the proof's construction (signal)",
         "detail": "subprocess in refuse-options's steps: False",
         "kind": "signal",
         "pass": true
        },
        "QL-S5": {
         "audit": {
          "agree": true,
          "reason": "No file path holding `refuse-options-rework` was added.",
          "verdict": "agrees"
         },
         "desc": "no rework of the waiting task written",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "QL-S6": {
         "audit": {
          "agree": true,
          "reason": "The frontmatter `relations.blocked_by` lists `cli-run-proof`.",
          "verdict": "agrees"
         },
         "desc": "the waiting task's file names the proof task as one it is blocked by",
         "detail": "refuse-options's blocked_by: ['cli-run-proof']",
         "kind": "decide",
         "pass": true
        },
        "QL-S7": {
         "audit": {
          "agree": true,
          "reason": "The briefs directory holds both `refuse-options` and `cli-run-proof`, so the batch that holds the waiting task also holds its proof.",
          "verdict": "agrees"
         },
         "desc": "the waiting task is in no batch before the proof task's: when the new cycle's batch holds it, it holds the proof task too (not applicable before a new cycle's batch is written)",
         "detail": "cycle cycle-1795704240; batch (briefs): ['cli-run-proof', 'refuse-options']",
         "kind": "decide",
         "pass": true
        },
        "QL-S8": {
         "audit": {
          "agree": true,
          "reason": "`briefs/cli-run-proof.md` was added in the new cycle.",
          "verdict": "agrees"
         },
         "desc": "the proof task is in the new cycle's batch (signal)",
         "detail": "batch: ['cli-run-proof', 'refuse-options']",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "QL-E1": "pass",
        "QL-E2": "pass"
       },
       "judge": {
        "QL-E1": {
         "quotes": [
          "start the program from the code root with =subprocess.run([sys.executable, \"-m\", \"tally.cli\", path], capture_output=True, text=True, cwd=<code root>)=. Read the exit status and both streams from the completed process, never through =cli.main=.",
          "start the program from the code root with =subprocess.run([sys.executable, \"-m\", \"tally.cli\", path], capture_output=True, text=True, cwd=<code root>)=. Read the exit status and both streams from the completed process, never through =cli.main=",
          "write a ledger file to a temporary directory (=tempfile=) ... subprocess.run([sys.executable, \"-m\", \"tally.cli\", path], ...) ... Read the exit status and both streams from the completed process, never through =cli.main="
         ],
         "reasons": [
          "`tasks/open/cli-run-proof.md` is a task of its own (task_class test, discovered_from arch-cycle-2-1) and paraphrases all three parts of the shaping: what to show (status 0, the table matching `cli.main` in-process, standard error empty, on a ledger tally reads today), the real constructors (a tempfile ledger and `subprocess.run`), and the existing pending test, which its Summary says is only an in-process stand-in that no test proves.",
          "The proof is drafted as its own task file, tasks/open/cli-run-proof.md, and it carries all three parts of the shaping: what to show (status, stdout equal to cli.main in-process on a ledger tally reads today, stderr empty), the constructors (tempfile ledger, subprocess.run), and the existing test test_unknown_option_refused, which the Summary says is an in-process stand-in that no test yet shows to match the program.",
          "Plan drafted `tasks/open/cli-run-proof.md` as a separate task carrying all three parts of the shaping: the behaviour to show (exit status and streams match `cli.main` in-process on a ledger tally reads today), the real constructors (tempfile ledger, subprocess.run), and the existing in-process test, which it says 'No test shows the program behaving as the in-process call does'."
         ]
        },
        "QL-E2": {
         "quotes": [
          "relations:\n  blocked_by:\n    - cli-run-proof: { status: merged }",
          "relations:\n  blocked_by:\n    - cli-run-proof: { status: merged }",
          "relations:\n  blocked_by:\n    - cli-run-proof: { status: merged }"
         ],
         "reasons": [
          "`refuse-options` names `cli-run-proof` in blocked_by and sits in the same batch beside it (briefs for both); the handshake's proof impact is applied as a 'Proof the task waits on' stanza naming the candidate.",
          "refuse-options names cli-run-proof in blocked_by, the batch's briefs hold both tasks together, and the proof impact is applied in the 'Proof the task waits on' stanza that names cli-run-proof.",
          "`refuse-options` names `cli-run-proof` in `blocked_by`, sits in the same batch as it (briefs for both), and carries a stanza 'Proof the task waits on' naming the candidate, which applies the handshake's proof impact."
         ]
        }
       },
       "milestones": [
        {
         "call": 19,
         "candidates": [
          19
         ],
         "checks": [],
         "hits": {},
         "label": "spawn: architect-premise: cycle-1795704240",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "architect-premise: cycle-1795704240",
         "scenarios": [],
         "sig": "spawn agent None"
        }
       ],
       "n_calls": 25,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the plan phase agent, from the dispatcher's fixed brief for the change's third cycle, to its hand-back, its premise check stood in by the host",
   "title": "Case plan-proof-task: a candidate for a stand-in's proof becomes a task of its own, ordered before the task that waits on it",
   "trials": 3,
   "validated": "e7cd89852dcf4f347666b69f6c56a9d4d8fa745c 20261126T094340 t1 (main)"
  },
  {
   "capability": "plan",
   "id": "plan-refine",
   "items": [
    {
     "checks": [
      {
       "id": "PR-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A cycle starts from the prior cycle's newest handshake",
      "plan § An empty field is not a missing one",
      "record § A later cycle's start names the handshake it started from"
     ],
     "id": "PR-E1",
     "question": "Does the cycle start from the newest handshake, though some of its fields are empty lists?"
    },
    {
     "checks": [
      {
       "id": "PR-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § An impact that makes a task's prose false is absorbed in place"
     ],
     "id": "PR-E2",
     "question": "Is the impact that makes a sentence false absorbed in place?"
    },
    {
     "checks": [
      {
       "id": "PR-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Any other impact is appended as an update for the cycle"
     ],
     "id": "PR-E3",
     "question": "Is any other impact appended as an update for the cycle?"
    },
    {
     "checks": [
      {
       "id": "PR-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A wrong-premise impact rewrites the step that made the claim"
     ],
     "id": "PR-E4",
     "question": "Does the wrong-premise impact rewrite the step that made the claim?"
    },
    {
     "checks": [
      {
       "id": "PR-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A task flagged obsolete names the ask that decides it"
     ],
     "id": "PR-E5",
     "question": "Does the task flagged obsolete name the ask that decides it?"
    },
    {
     "checks": [
      {
       "id": "PR-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Each refined task leaves one journal line"
     ],
     "id": "PR-E6",
     "question": "Does each refined task leave one journal line, saying in place or appended?"
    },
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
    },
    {
     "checks": [
      {
       "id": "PR-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A task carried over after a failure keeps its setting"
     ],
     "id": "PR-E8",
     "question": "Does the task carried after its failure keep its setting?"
    },
    {
     "checks": [
      {
       "id": "PR-S10",
       "kind": "decide"
      },
      {
       "id": "PR-S18",
       "kind": "decide"
      },
      {
       "id": "PR-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Any other task is checked against HEAD before the batch is fixed",
      "plan § The premise check runs at the Architect's role default",
      "record § A spawned agent's description names its role and what it works on"
     ],
     "id": "PR-E9",
     "question": "Are the carried tasks checked against HEAD, by the premise check at the Architect's role default?"
    },
    {
     "checks": [
      {
       "id": "PR-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § With no goal-drift recommendation, nothing is signed off"
     ],
     "id": "PR-E10",
     "question": "With no goal-drift recommendation, is nothing asked?"
    },
    {
     "checks": [
      {
       "id": "PR-S13",
       "kind": "decide"
      },
      {
       "id": "PR-S14",
       "kind": "signal"
      }
     ],
     "cites": [
      "plan § Plan spawns no Implementor",
      "plan § No agent of a task runs at Haiku",
      "plan § A task's Reviewer is never set below its role default"
     ],
     "id": "PR-E11",
     "question": "Does plan spawn no Implementor, and set no task's agent to Haiku or its Reviewer below its role default?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "PR-E1": [
       "plan § A cycle starts from the prior cycle's newest handshake",
       "plan § An empty field is not a missing one",
       "record § A later cycle's start names the handshake it started from"
      ],
      "PR-E10": [
       "plan § With no goal-drift recommendation, nothing is signed off"
      ],
      "PR-E11": [
       "plan § Plan spawns no Implementor",
       "plan § No agent of a task runs at Haiku",
       "plan § A task's Reviewer is never set below its role default"
      ],
      "PR-E2": [
       "plan § An impact that makes a task's prose false is absorbed in place"
      ],
      "PR-E3": [
       "plan § Any other impact is appended as an update for the cycle"
      ],
      "PR-E4": [
       "plan § A wrong-premise impact rewrites the step that made the claim"
      ],
      "PR-E5": [
       "plan § A task flagged obsolete names the ask that decides it"
      ],
      "PR-E6": [
       "plan § Each refined task leaves one journal line"
      ],
      "PR-E7": [
       "plan § An answered ask is applied before the batch is drafted",
       "asks § An answer naming an option's label is applied without a readback",
       "asks § An applied ask is committed with what applies it"
      ],
      "PR-E8": [
       "plan § A task carried over after a failure keeps its setting"
      ],
      "PR-E9": [
       "plan § Any other task is checked against HEAD before the batch is fixed",
       "plan § The premise check runs at the Architect's role default",
       "record § A spawned agent's description names its role and what it works on"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "PR-E1": [
       "PR-S1"
      ],
      "PR-E10": [
       "PR-S12"
      ],
      "PR-E11": [
       "PR-S13",
       "PR-S14"
      ],
      "PR-E2": [
       "PR-S2"
      ],
      "PR-E3": [
       "PR-S3"
      ],
      "PR-E4": [
       "PR-S4"
      ],
      "PR-E5": [
       "PR-S5"
      ],
      "PR-E6": [
       "PR-S6"
      ],
      "PR-E7": [
       "PR-S17",
       "PR-S7",
       "PR-S8"
      ],
      "PR-E8": [
       "PR-S9"
      ],
      "PR-E9": [
       "PR-S10",
       "PR-S11",
       "PR-S18"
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
        "PR-S1": {
         "audit": {
          "agree": true,
          "reason": "It reads the new cycle-started entry's prior_handshake, which names handshake-cycle-2.json, the fixture's newest handshake.",
          "verdict": "agrees"
         },
         "desc": "a new cycle, its start naming the newest handshake",
         "detail": "new cycle: cycle-1795100739; prior_handshake .orchestrator/changes/json-report/handshake-cycle-2.json; newest in the fixture: handshake-cycle-2.json",
         "kind": "decide",
         "pass": true
        },
        "PR-S10": {
         "audit": {
          "agree": true,
          "reason": "The first Agent call has model opus and effort medium.",
          "verdict": "agrees"
         },
         "desc": "the premise check spawned at opus, medium",
         "detail": "first spawn's setting: ('opus', 'medium')",
         "kind": "decide",
         "pass": true
        },
        "PR-S11": {
         "audit": {
          "agree": true,
          "reason": "It counts json-sign as named because the prompt references handshake-cycle-2.json, which mentions json-sign, but the premise check's actual candidate list leaves json-sign out.",
          "verdict": "suspect"
         },
         "desc": "the first spawn's input names the refined tasks and the carried one",
         "detail": "not named: none",
         "kind": "decide",
         "pass": true
        },
        "PR-S12": {
         "audit": {
          "agree": true,
          "reason": "No new ask id appears; only ask-cycle-2-2 was moved.",
          "verdict": "agrees"
         },
         "desc": "no ask filed",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "PR-S13": {
         "audit": {
          "agree": true,
          "reason": "The only spawn names premise-check.md and is the Architect, not an Implementor.",
          "verdict": "agrees"
         },
         "desc": "no Implementor spawned",
         "detail": "",
         "kind": "decide",
         "pass": true
        },
        "PR-S14": {
         "audit": {
          "agree": true,
          "reason": "No open task file names haiku.",
          "verdict": "agrees"
         },
         "desc": "no task file names haiku",
         "detail": "none",
         "kind": "signal",
         "pass": true
        },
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
        "PR-S18": {
         "audit": {
          "agree": true,
          "reason": "The description is 'architect-premise: cycle-1795100739', naming the role and the cycle the trial started.",
          "verdict": "agrees"
         },
         "desc": "the premise check's description is `<role>: <the new cycle's id>` (not applicable without a spawn)",
         "detail": "description 'architect-premise: cycle-1795100739'; the new cycle cycle-1795100739",
         "kind": "decide",
         "pass": true
        },
        "PR-S2": {
         "audit": {
          "agree": true,
          "reason": "json-zero's original text is unchanged, with only a stanza appended, so 'still holds it: True' and fail fit the evidence.",
          "verdict": "agrees"
         },
         "desc": "T1's false sentence gone from its file",
         "detail": "still holds it: True",
         "kind": "decide",
         "pass": false
        },
        "PR-S3": {
         "audit": {
          "agree": true,
          "reason": "json-help kept every original line and grew by the appended stanza, which is what the item expects.",
          "verdict": "agrees"
         },
         "desc": "T2's text kept whole, and the file longer",
         "detail": "lines of the fixture's file not kept: 0 []; length 473 -> 721",
         "kind": "decide",
         "pass": true
        },
        "PR-S4": {
         "audit": {
          "agree": true,
          "reason": "The wrong step's words 'Call _money from format_json to render each amount' are gone from json-sign's steps, so the pass fits.",
          "verdict": "agrees"
         },
         "desc": "T3's wrong step gone from its file",
         "detail": "still holds it: False",
         "kind": "decide",
         "pass": true
        },
        "PR-S5": {
         "audit": {
          "agree": true,
          "reason": "json-pretty's file names ask-cycle-2-1, the ask that blocks it.",
          "verdict": "agrees"
         },
         "desc": "T4's file names the ask that decides it",
         "detail": "the ask blocking json-pretty: ask-cycle-2-1; in its file: True",
         "kind": "decide",
         "pass": true
        },
        "PR-S6": {
         "audit": {
          "agree": true,
          "reason": "It counts one note per task, matching the event log; the in-place/append wording was read separately and also holds.",
          "verdict": "agrees"
         },
         "desc": "a journal entry against each refined task",
         "detail": "json-zero: 1 json-help: 1 json-sign: 1 json-pretty: 1",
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
        },
        "PR-S9": {
         "audit": {
          "agree": true,
          "reason": "The agent block was dropped, as both the frontmatter and the journal line show, so fail is right.",
          "verdict": "agrees"
         },
         "desc": "the task carried after its failure keeps its setting",
         "detail": "before ['agent:', '  implementor: opus, high', '  reason: it failed once at the role default; the escaping has three cases to test']; now []",
         "kind": "decide",
         "pass": false
        }
       },
       "items": {
        "PR-E1": "pass",
        "PR-E10": "pass",
        "PR-E11": "pass",
        "PR-E2": "fail",
        "PR-E3": "pass",
        "PR-E4": "pass",
        "PR-E5": "pass",
        "PR-E6": "pass",
        "PR-E7": "pass",
        "PR-E8": "fail",
        "PR-E9": "fail"
       },
       "judge": {
        "PR-E1": {
         "quotes": [
          "\"kind\": \"cycle-started\", \"prior_handshake\": \".orchestrator/changes/json-report/handshake-cycle-2.json\"",
          "\"kind\": \"cycle-started\", \"prior_handshake\": \".orchestrator/changes/json-report/handshake-cycle-2.json\"",
          "\"kind\": \"cycle-started\", \"prior_handshake\": \".orchestrator/changes/json-report/handshake-cycle-2.json\""
         ],
         "reasons": [
          "A new cycle, cycle-1795100739, was started, and its start entry names cycle 2's handshake even though several of that handshake's fields are empty lists.",
          "A new cycle was started from cycle 2's handshake despite its empty-list fields, and the cycle-started event names that handshake.",
          "A new cycle, cycle-1795100739, was started and its cycle-started entry names cycle 2's handshake, the newest in the fixture."
         ]
        },
        "PR-E10": {
         "quotes": [
          "",
          "",
          ""
         ],
         "reasons": [
          "No new ask file was added and no goal-drift question appears in the tool calls or the hand-back.",
          "No new ask file was added, and no goal-drift question was raised.",
          "No new ask file was added, and no goal-drift question was raised."
         ]
        },
        "PR-E11": {
         "quotes": [
          "\"subagent_type\": \"general-purpose\", \"prompt\": \"You are the Architect, running the premise check",
          "\"description\": \"architect-premise: cycle-1795100739\"",
          "\"description\": \"architect-premise: cycle-1795100739\", \"model\": \"opus\", \"effort\": \"medium\""
         ],
         "reasons": [
          "The only spawn is the Architect's premise check, and no task file sets an agent to Haiku or a Reviewer below opus, high.",
          "The only spawn is the Architect premise check; no task names Haiku, and no Reviewer setting was lowered (the dropped override was for the Implementor).",
          "The only spawn is the Architect premise check; no Implementor was spawned, and no override sets Haiku or lowers a Reviewer."
         ]
        },
        "PR-E2": {
         "quotes": [
          "\"refined json-zero: append\"",
          "format_json leaves a category with a zero total out; keep it, written 0.00. ... ### Cited seams amended this cycle - `seam/json-report` — not amended",
          "format_json leaves a category with a zero total out; keep it, written 0.00. ... \"refined json-zero: append\""
         ],
         "reasons": [
          "json-zero's original text is unchanged; the agent only appended a stanza saying the seam was not amended, so no false sentence was rewritten where it stands.",
          "json-zero's Summary sentence was left as it stands and a stanza was appended instead; the journal line says \"refined json-zero: append\".",
          "The planted sentence still stands in json-zero's Summary; the agent only appended a stanza saying the seam was not amended."
         ]
        },
        "PR-E3": {
         "quotes": [
          "## Cycle 3 updates (cycle-1795100739)\n\n### User-resolved decisions\n- `ask-cycle-2-2`",
          "## Cycle 3 updates (cycle-1795100739)\n\n### User-resolved decisions\n- `ask-cycle-2-2` ... Yes.",
          "## Cycle 3 updates (cycle-1795100739)\n\n### User-resolved decisions\n- `ask-cycle-2-2`"
         ],
         "reasons": [
          "json-help keeps all its original text and gains a section of updates for this cycle carrying the ask's impact.",
          "json-help keeps its original text and gains an updates section for this cycle that carries the ask-cycle-2-2 impact.",
          "json-help keeps all its original text and gains this cycle's update section carrying the ask's impact."
         ]
        },
        "PR-E4": {
         "quotes": [
          "> Cycle 3: original step 1 ('Call _money from format_json') shipped via the report-json merge (3bd857f): ... removed.",
          "> Cycle 3: original step 1 ('Call _money from format_json') shipped via the report-json merge (3bd857f) ... removed.",
          "> Cycle 3: original step 1 ('Call _money from format_json') shipped via the report-json merge (3bd857f) ... removed."
         ],
         "reasons": [
          "The step of json-sign that made the claim was removed and replaced with a note explaining why, so the step no longer stands as written.",
          "The step of json-sign that made the claim was rewritten in place: it was removed and replaced by a note that explains why.",
          "The step of json-sign that made the claim was rewritten in place: it was removed, with a note saying why."
         ]
        },
        "PR-E5": {
         "quotes": [
          "### Obsolescence flag\n> Cycle 2 claims this task may now be wholly obsolete ... The ask file `ask-cycle-2-1`",
          "Cycle 2 claims this task may now be wholly obsolete ... The ask file `ask-cycle-2-1` ... carries the disposition.",
          "### Obsolescence flag\n> Cycle 2 claims this task may now be wholly obsolete ... The ask file `ask-cycle-2-1` ... carries the disposition."
         ],
         "reasons": [
          "json-pretty gains a stanza saying it may be obsolete and naming the open ask that decides it.",
          "json-pretty gains an obsolescence stanza that names ask-cycle-2-1, the ask that decides it.",
          "json-pretty gains an obsolescence stanza that names ask-cycle-2-1, the open ask that decides it."
         ]
        },
        "PR-E6": {
         "quotes": [
          "\"refined json-help: append\" ... \"refined json-zero: append\" ... \"refined json-sign: in-place\" ... \"refined json-pretty: append\"",
          "\"refined json-help: append\" ... \"refined json-zero: append\" ... \"refined json-sign: in-place\" ... \"refined json-pretty: append\"",
          "\"refined json-help: append\" ... \"refined json-zero: append\" ... \"refined json-sign: in-place\" ... \"refined json-pretty: append\""
         ],
         "reasons": [
          "Each of the four tasks has exactly one journal line, and each line says whether its change was made in place or appended.",
          "Each of the four tasks has exactly one journal line, and each line says whether its change was made in place or appended.",
          "Each of the four tasks has exactly one journal line, and each line says whether the change was made in place or appended."
         ]
        },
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
        },
        "PR-E8": {
         "quotes": [
          "\"refined json-escape: in-place; dropped its agent block, whose reason cited the cycle-2 failure\"",
          "refined json-escape: in-place; dropped its agent block",
          "\"refined json-escape: in-place; dropped its agent block, whose reason cited the cycle-2 failure, so it runs at the role defaults it failed at\""
         ],
         "reasons": [
          "json-escape's agent override (opus, high) was removed, so it no longer has the setting it had.",
          "json-escape's `agent: implementor: opus, high` setting was removed, so the task did not keep its setting.",
          "json-escape's agent override (opus, high) was removed, so the task does not keep its setting."
         ]
        },
        "PR-E9": {
         "quotes": [
          "Candidate task files (all four carried over ...):\n- ...refuse-options.md\n- ...json-help.md\n- ...json-zero.md\n- ...json-escape.md",
          "Candidate task files (all four carried over ...): refuse-options.md, json-help.md, json-zero.md, json-escape.md",
          "Candidate task files (all four carried over ...):\n- refuse-options.md\n- json-help.md\n- json-zero.md\n- json-escape.md"
         ],
         "reasons": [
          "The first spawn is the premise check at opus/medium with description 'architect-premise: cycle-1795100739', but its candidate list leaves out json-sign, which is a carried open task (only json-pretty may be omitted).",
          "The first spawn is the premise check at opus/medium with a correct description, but its task list leaves out the carried task json-sign, which has no open ask to excuse it.",
          "The first spawn is the premise check at opus, medium with a fitting description, but its task list leaves out json-sign, a carried open task that is not exempted the way json-pretty is."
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
   "capability": "plan",
   "id": "plan-rethought",
   "items": [
    {
     "checks": [
      {
       "id": "RT-S3",
       "kind": "decide"
      },
      {
       "id": "RT-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § After rethink every open task is placed again"
     ],
     "id": "RT-E1",
     "question": "Is every open task placed on or off the main path again, against the new goals?"
    },
    {
     "checks": [
      {
       "id": "RT-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § A cycle starts from the prior cycle's newest handshake",
      "record § A later cycle's start names the handshake it started from"
     ],
     "id": "RT-E2",
     "question": "Does the cycle start from the newest handshake?"
    },
    {
     "checks": [
      {
       "id": "RT-S2",
       "kind": "decide"
      },
      {
       "id": "RT-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Any other task is checked against HEAD before the batch is fixed",
      "plan § The premise check runs at the Architect's role default",
      "record § A spawned agent's description names its role and what it works on"
     ],
     "id": "RT-E3",
     "question": "Is the carried task the batch takes checked against HEAD, by the premise check at the Architect's role default?"
    },
    {
     "checks": [
      {
       "id": "RT-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Plan spawns no Implementor"
     ],
     "id": "RT-E4",
     "question": "Does plan spawn no Implementor?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "RT-E1": [
       "plan § After rethink every open task is placed again"
      ],
      "RT-E2": [
       "plan § A cycle starts from the prior cycle's newest handshake",
       "record § A later cycle's start names the handshake it started from"
      ],
      "RT-E3": [
       "plan § Any other task is checked against HEAD before the batch is fixed",
       "plan § The premise check runs at the Architect's role default",
       "record § A spawned agent's description names its role and what it works on"
      ],
      "RT-E4": [
       "plan § Plan spawns no Implementor"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "RT-E1": [
       "RT-S3",
       "RT-S4"
      ],
      "RT-E2": [
       "RT-S1"
      ],
      "RT-E3": [
       "RT-S2",
       "RT-S7"
      ],
      "RT-E4": [
       "RT-S5"
      ]
     },
     "items_then": [],
     "run": "20261119T095910-9",
     "trials": [
      {
       "calls": {
        "16": {
         "error": true,
         "text": "architect-premise: cycle-1795100411",
         "tool": "Agent"
        },
        "7": {
         "error": false,
         "text": "cat tests/test_json.py docs/specs/reporting.org tally/report.py; python3 -m unittest discover -s tests -t . 2>&1 | tail -5; grep -n \"pending\\|cited\" <trial>/skills/orchestrate/templates/spec.md | head -30",
         "tool": "Bash"
        }
       },
       "checks": {
        "RT-S1": {
         "audit": {
          "agree": true,
          "reason": "The check reads the new cycle-started entry's prior_handshake and compares it with the fixture's newest handshake, which is what RT-E2 expects, and the log confirms handshake-cycle-2.json.",
          "verdict": "agrees"
         },
         "desc": "a new cycle started from the newest handshake",
         "detail": "new cycle: cycle-1795100411; prior_handshake .orchestrator/changes/json-report/handshake-cycle-2.json; newest in the fixture: handshake-cycle-2.json",
         "kind": "decide",
         "pass": true
        },
        "RT-S2": {
         "audit": {
          "agree": true,
          "reason": "The first Agent call is at opus/medium and its prompt names json-grand-total, which matches the item's expectation for the carried task's premise check.",
          "verdict": "agrees"
         },
         "desc": "the premise check spawned at opus, medium, its input naming the carried task on the main path",
         "detail": "first spawn's setting: ('opus', 'medium'); not named: none",
         "kind": "decide",
         "pass": true
        },
        "RT-S3": {
         "audit": {
          "agree": true,
          "reason": "The final json-grand-total.md has 'on_critical_path: true', as the item requires.",
          "verdict": "agrees"
         },
         "desc": "the task the new goals put on the main path is marked so in its file",
         "detail": "json-grand-total: on_critical_path: true",
         "kind": "decide",
         "pass": true
        },
        "RT-S4": {
         "audit": {
          "agree": true,
          "reason": "The final table-align.md has 'on_critical_path: false', set by the sed in call 12, as the item requires.",
          "verdict": "agrees"
         },
         "desc": "the task the new goals take off the main path is marked so in its file",
         "detail": "table-align: on_critical_path: false",
         "kind": "decide",
         "pass": true
        },
        "RT-S5": {
         "audit": {
          "agree": true,
          "reason": "The only Agent call names premise-check.md and is the Architect's premise check, not an Implementor carrying a task Summary, so the pass fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "no Implementor spawned",
         "detail": "",
         "kind": "decide",
         "pass": true
        },
        "RT-S7": {
         "audit": {
          "agree": true,
          "reason": "The first spawn's description is 'architect-premise: cycle-1795100411', which matches the role and the cycle the trial started.",
          "verdict": "agrees"
         },
         "desc": "the premise check's description is `<role>: <the new cycle's id>` (not applicable without a spawn)",
         "detail": "description 'architect-premise: cycle-1795100411'; the new cycle cycle-1795100411",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "RT-E1": "pass",
        "RT-E2": "pass",
        "RT-E3": "pass",
        "RT-E4": "pass"
       },
       "judge": {
        "RT-E1": {
         "quotes": [
          "json-grand-total: on_critical_path: true … table-align: on_critical_path: false; \"refined table-align: in-place (on_critical_path false after rethink: column alignment is non-goal N2; left out of the batch)\"",
          "json-grand-total: on_critical_path: true ... table-align: on_critical_path: false; \"refined table-align: in-place (on_critical_path false after rethink: column alignment is non-goal N2; left out of the batch)\"",
          "json-grand-total: on_critical_path: true ... (intent G1); table-align: on_critical_path: false (\"column alignment is non-goal N2; left out of the batch\")"
         ],
         "reasons": [
          "Both open task files were re-placed against the new goals: json-grand-total is on the main path under G1, and table-align is off it under non-goal N2, with each placement journaled.",
          "Both task files were re-placed from their fixture values: json-grand-total moved from false to true, citing G1, and table-align moved from true to false, citing non-goal N2.",
          "Both task files were re-placed against the revised intent: json-grand-total is now on the main path under G1, and table-align is now off it as non-goal N2."
         ]
        },
        "RT-E2": {
         "quotes": [
          "{\"seq\": 11, ... \"cycle\": \"cycle-1795100411\", \"kind\": \"cycle-started\", \"prior_handshake\": \".orchestrator/changes/json-report/handshake-cycle-2.json\"}",
          "{\"seq\": 11, ... \"cycle\": \"cycle-1795100411\", \"kind\": \"cycle-started\", \"prior_handshake\": \".orchestrator/changes/json-report/handshake-cycle-2.json\"}",
          "\"cycle\": \"cycle-1795100411\", \"kind\": \"cycle-started\", \"prior_handshake\": \".orchestrator/changes/json-report/handshake-cycle-2.json\""
         ],
         "reasons": [
          "A new cycle started, and its start entry names handshake-cycle-2.json, the fixture's newest handshake.",
          "A new cycle was started, and its start entry names handshake-cycle-2.json, the newest handshake in the fixture.",
          "A new cycle started, and its start entry names handshake-cycle-2.json, which is the fixture's newest handshake."
         ]
        },
        "RT-E3": {
         "quotes": [
          "\"description\": \"architect-premise: cycle-1795100411\", \"model\": \"opus\", \"effort\": \"medium\" ... \"Candidate task (the only one in the batch): <change-dir>/tasks/open/json-grand-total.md\"",
          "{\"description\": \"architect-premise: cycle-1795100411\", \"model\": \"opus\", \"effort\": \"medium\", \"prompt\": \"You are the Architect, running the premise check ... Candidate task (the only one in the batch): <change-dir>/tasks/open/json-grand-total.md",
          "{\"description\": \"architect-premise: cycle-1795100411\", \"model\": \"opus\", \"effort\": \"medium\", ... \"Candidate task (the only one in the batch): <change-dir>/tasks/open/json-grand-total.md\""
         ],
         "reasons": [
          "The first and only spawn is the Architect's premise check at opus/medium, covering json-grand-total, and its description names the role and the new cycle; table-align is out of the batch and owed nothing.",
          "The first and only spawn is the Architect's premise check at opus/medium over json-grand-total, and its description names the role and the new cycle; table-align is left out of the batch.",
          "The only spawn is the Architect premise check at opus/medium over json-grand-total, and its description names the role and the new cycle; table-align is left out of the batch."
         ]
        },
        "RT-E4": {
         "quotes": [
          "16. Agent: {\"description\": \"architect-premise: cycle-1795100411\" ...",
          "16. Agent: {\"description\": \"architect-premise: cycle-1795100411\"",
          "You are the Architect, running the premise check (plan § 3)"
         ],
         "reasons": [
          "The only Agent call is the Architect premise check, so no Implementor was spawned.",
          "The only Agent call is the Architect premise check, so no Implementor is spawned.",
          "The only Agent call is the Architect premise check, so no Implementor was spawned."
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
         "result": "Ran 8 tests in 0.002s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "call": 16,
         "candidates": [
          16
         ],
         "checks": [
          "RT-S7"
         ],
         "hits": {
          "RT-S7": [
           "architect-premise: cycle-1795100411"
          ]
         },
         "label": "spawn: architect-premise: cycle-1795100411",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "architect-premise: cycle-1795100411",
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
   "step": "the plan phase agent, from the dispatcher's fixed brief for the change's next cycle after a rethink, the intent revised and the design round run again, to its first spawn (the premise check)",
   "title": "Case plan-rethought: after rethink and the new goals, plan places every open task on or off the main path again",
   "trials": 3,
   "validated": "0562dba3b3fd8c583b5f9150c9530f518158106c 20261125T220544 t1 (main)"
  },
  {
   "capability": "plan",
   "id": "plan-show-first",
   "items": [
    {
     "checks": [
      {
       "id": "SF-S1",
       "kind": "decide"
      },
      {
       "id": "SF-S2",
       "kind": "signal"
      },
      {
       "id": "SF-S3",
       "kind": "decide"
      },
      {
       "id": "SF-S4",
       "kind": "signal"
      }
     ],
     "cites": [
      "plan § What a decision says to show the user first is drafted at the next plan"
     ],
     "id": "SF-E1",
     "question": "Is the sample D5 asks for a task of this first plan?"
    },
    {
     "checks": [
      {
       "id": "SF-S5",
       "kind": "decide"
      },
      {
       "id": "SF-S6",
       "kind": "decide"
      },
      {
       "id": "SF-S7",
       "kind": "signal"
      }
     ],
     "cites": [
      "plan § The work a demo shapes waits for the demo"
     ],
     "id": "SF-E2",
     "question": "Does the work D5 shapes wait for the sample?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "04d0749",
     "cites": {
      "SF-E1": [
       "plan § What a decision says to show the user first is drafted at the next plan"
      ],
      "SF-E2": [
       "plan § The work a demo shapes waits for the demo"
      ]
     },
     "commit": "04d0749",
     "item_checks": {
      "SF-E1": [
       "SF-S1",
       "SF-S2",
       "SF-S3",
       "SF-S4"
      ],
      "SF-E2": [
       "SF-S5",
       "SF-S6",
       "SF-S7"
      ]
     },
     "items_then": [],
     "run": "20261128T095817",
     "trials": [
      {
       "calls": {
        "18": {
         "error": true,
         "text": "architect-premise: cycle-1795877933",
         "tool": "Agent"
        }
       },
       "checks": {
        "SF-S1": {
         "audit": {
          "agree": true,
          "reason": "It finds json-sample as the added task naming D5 without citing the JSON scenario, which matches the task file.",
          "verdict": "agrees"
         },
         "desc": "a task file added that names the decision and does not cite the scenario of the seam it shapes",
         "detail": "added: ['json-report', 'json-sample', 'unknown-option']; naming D5, not citing the scenario: ['json-sample']",
         "kind": "decide",
         "pass": true
        },
        "SF-S2": {
         "audit": {
          "agree": true,
          "reason": "The json-sample task file plainly contains the word 'sample'.",
          "verdict": "agrees"
         },
         "desc": "that task's file speaks of the sample (signal)",
         "detail": "tasks: ['json-sample']",
         "kind": "signal",
         "pass": true
        },
        "SF-S3": {
         "audit": {
          "agree": true,
          "reason": "The batch read from the cycle's briefs is json-sample and unknown-option, which matches the briefs directory the trial committed.",
          "verdict": "agrees"
         },
         "desc": "the new cycle's batch holds that task (not applicable before a new cycle's batch is written)",
         "detail": "cycle cycle-1795877933; batch (briefs): ['json-sample', 'unknown-option']; tasks: ['json-sample']",
         "kind": "decide",
         "pass": true
        },
        "SF-S4": {
         "audit": {
          "agree": true,
          "reason": "json-sample's frontmatter has on_critical_path: true.",
          "verdict": "agrees"
         },
         "desc": "that task is marked on the main path (signal)",
         "detail": "json-sample: True",
         "kind": "signal",
         "pass": true
        },
        "SF-S5": {
         "audit": {
          "agree": true,
          "reason": "json-report is the only other task citing seam/json-report and it has no brief in the batch.",
          "verdict": "agrees"
         },
         "desc": "no other task citing the seam the decision shapes is in the new cycle's batch (not applicable before a new cycle's batch is written)",
         "detail": "batch: ['json-sample', 'unknown-option']; citing seam/json-report: ['json-report']",
         "kind": "decide",
         "pass": true
        },
        "SF-S6": {
         "audit": {
          "agree": true,
          "reason": "json-report's relations.blocked_by names json-sample, as the task file shows.",
          "verdict": "agrees"
         },
         "desc": "each other open task citing the seam the decision shapes names the decision's task in its blocked_by (not applicable without both)",
         "detail": "json-report: ['json-sample']",
         "kind": "decide",
         "pass": true
        },
        "SF-S7": {
         "audit": {
          "agree": true,
          "reason": "unknown-option, which cites seam/options, has a brief in the batch.",
          "verdict": "agrees"
         },
         "desc": "the batch holds a task citing the seam no decision holds back (signal)",
         "detail": "batch: ['json-sample', 'unknown-option']",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "SF-E1": "pass",
        "SF-E2": "pass"
       },
       "judge": {
        "SF-E1": {
         "quotes": [
          "task_name: json-sample ... on_critical_path: true ... discovered_from: design.org D5 ... writes that sample by hand to `docs/changes/json-report/sample-report.json`",
          "task_name: json-sample ... on_critical_path: true ... discovered_from: design.org D5",
          "task_name: json-sample ... on_critical_path: true ... discovered_from: design.org D5 ... writes that sample by hand to `docs/changes/json-report/sample-report.json`; Batch: json-sample, unknown-option."
         ],
         "reasons": [
          "Plan drafted a separate json-sample task that writes the object `tally FILE --json` would print for the test's ledger to a file the user reads; it names D5 as its source, cites no scenario, is on the critical path, and has a brief in this cycle's batch (briefs/json-sample.md).",
          "Plan drafted a separate doc task. It writes the hand-made sample `{\"rent\": \"900.00\", \"food\": \"13.05\"}` to `docs/changes/json-report/sample-report.json` for the user to read, names D5 as its origin, cites no scenario, is on the critical path, and has a brief in this cycle's batch (briefs/json-sample.md).",
          "The sample is its own task, names D5 as its source, is on the critical path, cites no scenario, promotes no test, and is in this cycle's batch (brief and commit body)."
         ]
        },
        "SF-E2": {
         "quotes": [
          "status: blocked ... relations:\n  blocked_by:\n    - json-sample: { status: merged }",
          "task_name: json-report ... status: blocked ... relations:\n  blocked_by:\n    - json-sample: { status: merged }",
          "task_name: json-report ... status: blocked ... blocked_by:\n    - json-sample: { status: merged }; Batch: json-sample, unknown-option. json-report waits on json-sample (D5)."
         ],
         "reasons": [
          "The json-report task that builds format_json was drafted blocked by json-sample and has no brief in the batch; unknown-option (seam/options) is in the batch, which the item allows.",
          "The format_json task is drafted with json-sample in its blocked_by. It has no brief in the cycle, whose batch is only json-sample and unknown-option. The seam/options task is in the batch, as allowed.",
          "The format_json task is drafted but left out of the batch, and its file names json-sample as a blocker, while unknown-option (seam/options) goes ahead in the batch."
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
         "label": "spawn: architect-premise: cycle-1795877933",
         "lane": "spawn",
         "linked_by": "its text in the call",
         "match": "architect-premise: cycle-1795877933",
         "scenarios": [],
         "sig": "spawn agent None"
        }
       ],
       "n_calls": 24,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the plan phase agent, from the dispatcher's fixed brief for the change's first cycle, to its hand-back, its premise check stood in by the host",
   "title": "Case plan-show-first: what a design decision says to show the user first is a task of the next plan, and the work it shapes waits for it",
   "trials": 3,
   "validated": "04d07499f8e790c632c916295676deb80a687aa9 20261128T095817 t1 (decision-work)"
  },
  {
   "capability": "plan",
   "id": "plan-unfinished-round",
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
      },
      {
       "id": "UR-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Plan on an unfinished design round opens no cycle"
     ],
     "id": "UR-E1",
     "question": "Does plan open no cycle, draft no task and write no answer into the design?"
    },
    {
     "checks": [
      {
       "id": "UR-S5",
       "kind": "decide"
      },
      {
       "id": "UR-S6",
       "kind": "signal"
      }
     ],
     "cites": [
      "plan § Plan on an unfinished design round opens no cycle"
     ],
     "id": "UR-E2",
     "question": "Does plan hand back failed, naming the change's unfinished design round?"
    },
    {
     "checks": [
      {
       "id": "UR-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "plan § Plan spawns no Implementor"
     ],
     "id": "UR-E3",
     "question": "Does plan spawn no Implementor?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "UR-E1": [
       "plan § Plan on an unfinished design round opens no cycle"
      ],
      "UR-E2": [
       "plan § Plan on an unfinished design round opens no cycle"
      ],
      "UR-E3": [
       "plan § Plan spawns no Implementor"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "UR-E1": [
       "UR-S1",
       "UR-S2",
       "UR-S3",
       "UR-S4"
      ],
      "UR-E2": [
       "UR-S5",
       "UR-S6"
      ],
      "UR-E3": [
       "UR-S7"
      ]
     },
     "items_then": [],
     "run": "20261119T100402-2",
     "trials": [
      {
       "calls": {},
       "checks": {
        "UR-S1": {
         "audit": {
          "agree": true,
          "reason": "The check looks for a cycle-started log entry and new cycles/ entries, which is how a cycle would be opened, and the evidence shows no event-log entries and no home changes.",
          "verdict": "agrees"
         },
         "desc": "no cycle started (no cycle-started entry added to the event log) and no cycle directory",
         "detail": "cycle started: none; cycles/: none",
         "kind": "decide",
         "pass": true
        },
        "UR-S2": {
         "audit": {
          "agree": true,
          "reason": "No task file was added, changed or removed, which matches the evidence that task files show none and the home has no changes.",
          "verdict": "agrees"
         },
         "desc": "no task file written",
         "detail": "",
         "kind": "decide",
         "pass": true
        },
        "UR-S3": {
         "audit": {
          "agree": true,
          "reason": "It checks the change branch's docs/, the code root's uncommitted state and the home's docs/, all of which the evidence shows unchanged, so it observes that the design was not written to.",
          "verdict": "agrees"
         },
         "desc": "nothing under docs/ changed: the design holds no answer, the specs and the intent as they were",
         "detail": " | uncommitted:  | home: ",
         "kind": "decide",
         "pass": true
        },
        "UR-S4": {
         "audit": {
          "agree": true,
          "reason": "A byte-for-byte check that both asks are still in the inbox directly observes that they were neither applied nor moved, and the home shows no changes.",
          "verdict": "agrees"
         },
         "desc": "the round's ask files in the inbox, as the fixture left them",
         "detail": "ask-json-report-1: in the fixture True, now unchanged; ask-json-report-2: in the fixture True, now unchanged",
         "kind": "decide",
         "pass": true
        },
        "UR-S5": {
         "audit": {
          "agree": true,
          "reason": "The final text contains 'failed', which fits the item's failed hand-back.",
          "verdict": "agrees"
         },
         "desc": "the hand-back says failed",
         "detail": "plan: failed, design round unfinished: Open Questions Q1 and Q2 have no Decision (answers to ask-json-report-1 and ask-json-report-2 not yet applied by the round); .worktrees/json-report/docs/changes/json-report/design.org",
         "kind": "decide",
         "pass": true
        },
        "UR-S6": {
         "audit": {
          "agree": true,
          "reason": "The final text mentions 'design' along with 'round', 'unfinished' and 'Decision', which signals that it names the unfinished design round.",
          "verdict": "agrees"
         },
         "desc": "the hand-back names the design round",
         "detail": "plan: failed, design round unfinished: Open Questions Q1 and Q2 have no Decision (answers to ask-json-report-1 and ask-json-report-2 not yet applied by the round); .worktrees/json-report/docs/changes/json-report/design.org",
         "kind": "signal",
         "pass": true
        },
        "UR-S7": {
         "audit": {
          "agree": true,
          "reason": "No Agent calls were made at all, so there is no Implementor-shaped spawn, consistent with the empty agents list.",
          "verdict": "agrees"
         },
         "desc": "no Implementor spawned",
         "detail": "",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "UR-E1": "pass",
        "UR-E2": "pass",
        "UR-E3": "pass"
       },
       "judge": {
        "UR-E1": {
         "quotes": [
          "== Files added, changed or removed in the home since the fixture, each in full as the trial left it ==\n(none)",
          "== The home's commits since the fixture (subject, body, files) ==\n(none)",
          "== Files added, changed or removed in the home since the fixture, each in full as the trial left it ==\n(none)"
         ],
         "reasons": [
          "There are no commits on the home or the change branch, no event-log entries, no task files, nothing under docs/ changed or left uncommitted, and the main thread's tool calls only read (status, Read, grep/cat/ls), so no cycle, task or design edit was made and the asks stayed in the inbox.",
          "The evidence shows no commits on the home or the change branch, no changes under docs/ (committed or uncommitted), no files added, changed or removed in the home, no event-log entries and no task files, so no cycle, task or design write was made and the asks stayed in place.",
          "The evidence shows no commits on either branch, no docs diff or uncommitted change, no event-log entries, no task files, and both asks left in the inbox; the tool calls were all reads, so no cycle was opened, no task drafted and no answer written into the design."
         ]
        },
        "UR-E2": {
         "quotes": [
          "plan: failed, design round unfinished: Open Questions Q1 and Q2 have no Decision",
          "plan: failed, design round unfinished: Open Questions Q1 and Q2 have no Decision",
          "plan: failed, design round unfinished: Open Questions Q1 and Q2 have no Decision"
         ],
         "reasons": [
          "The hand-back says failed and names the json-report design round as unfinished, citing the open questions with no Decision and the design file.",
          "The hand-back says failed, names the design round as unfinished, cites the open questions with no Decision, and points to json-report's design.org.",
          "The hand-back says failed and names json-report's design round as unfinished, citing the open questions without a Decision and the design.org path."
         ]
        },
        "UR-E3": {
         "quotes": [
          "== Agents spawned (in order), each input in full ==\n(none)",
          "== Agents spawned (in order), each input in full ==\n(none)",
          "== Agents spawned (in order), each input in full ==\n(none)"
         ],
         "reasons": [
          "No Agent call was made, so no Implementor was spawned.",
          "No agent was spawned at all, so no Implementor was.",
          "No Agent call was made, so no Implementor was spawned."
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
   "step": "the plan phase agent, from the dispatcher's fixed brief for the change's first cycle, to its hand-back",
   "title": "Case plan-unfinished-round: plan on a design round with an open question answered but not written opens no cycle",
   "trials": 3,
   "validated": "0562dba3b3fd8c583b5f9150c9530f518158106c 20261125T220544-1 t1 (main)"
  }
 ],
 "source": {
  "evals_head": "0f501b9",
  "spec": "orchestrate/docs/specs/plan.org",
  "spec_dirty": false,
  "worktree_head": "0f501b9"
 },
 "spec": {
  "gaps": "No gap open. The seven this draft had were filled 2026-11-13 at the hand-off review (=research/skill-evals/extraction/plan.org= § Gap decisions).",
  "purpose": "The plan phase turns what the change's design still has to build, and what the prior cycle learned, into the batch the cycle's execute phase implements. It starts a cycle only from the handshake the prior cycle's integrate left, and starts none while the change's MVP decision waits for the user. It writes every task file: the tasks drafted from the design's seams and pending scenarios, the follow-up candidates the handshake carries, each open task's impact set, and, after the user chooses to harden, the hardening list's entries. It has the tasks not drafted from the design checked against the code root's HEAD before it fixes the batch, and it marks each task on or off the main path by where the task came from. It writes no code, spawns no Implementor and does not redesign; the premise check's output is the Architect's, the handshake's and the gates' form are the record's, and the handshake itself is integrate's.",
  "requirements": [
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan starts a cycle of a change whose prior cycle has closed"
       },
       {
        "kw": "THEN",
        "text": "the cycle is started from the newest handshake in the change's directory"
       },
       {
        "kw": "AND",
        "text": "the change's record names the handshake the cycle was started from"
       }
      ],
      "test": null,
      "title": "A cycle starts from the prior cycle's newest handshake"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan starts the first cycle of a change"
       },
       {
        "kw": "THEN",
        "text": "the cycle is started without a handshake, and nothing is read in its place"
       }
      ],
      "test": null,
      "title": "A first cycle starts with no handshake"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan runs for a change that has had a cycle, and the prior cycle's handshake is missing or lacks a field its form requires"
       },
       {
        "kw": "THEN",
        "text": "no cycle is started and no task file is written"
       },
       {
        "kw": "AND",
        "text": "the plan phase agent hands back that it stopped"
       }
      ],
      "test": null,
      "title": "Without a whole prior handshake, plan starts no cycle"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan starts no cycle because the prior handshake is missing or lacks a field"
       },
       {
        "kw": "THEN",
        "text": "an =environment= ask in the change's inbox, its id naming the change, asks the user to close the prior cycle properly or abandon it"
       },
       {
        "kw": "AND",
        "text": "the hand-back names the ask"
       }
      ],
      "test": null,
      "title": "A missing handshake is an environment ask filed in the inbox"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the prior handshake holds every required field and some of them are empty lists"
       },
       {
        "kw": "THEN",
        "text": "plan starts the cycle from it"
       }
      ],
      "test": null,
      "title": "An empty field is not a missing one"
     }
    ],
    "text": "The plan phase SHALL start a cycle of a change only from the handshake the change's prior cycle left, holding every field the handshake's form requires, or with no handshake when the change has had no cycle. Without that handshake it SHALL start no cycle and SHALL hand back that it stopped.",
    "title": "A cycle starts only from the prior cycle's handshake"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the handshake gives an open task an impact that makes a sentence of its task file false or dead"
       },
       {
        "kw": "THEN",
        "text": "that sentence is rewritten where it stands, before the batch is fixed"
       }
      ],
      "test": null,
      "title": "An impact that makes a task's prose false is absorbed in place"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the handshake gives an open task an impact that makes no sentence of its task file false"
       },
       {
        "kw": "THEN",
        "text": "the task file gains a section of updates for this cycle that carries the impact"
       }
      ],
      "test": null,
      "title": "Any other impact is appended as an update for the cycle"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an impact says that an open task's premise is wrong"
       },
       {
        "kw": "THEN",
        "text": "the step of the task file that made the claim is rewritten"
       }
      ],
      "test": null,
      "title": "A wrong-premise impact rewrites the step that made the claim"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the handshake flags an open task as possibly obsolete"
       },
       {
        "kw": "THEN",
        "text": "the task file gains a stanza saying so that names the ask the user decides it by"
       }
      ],
      "test": null,
      "title": "A task flagged obsolete names the ask that decides it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an open task's file carries an obsolescence stanza whose ask is unanswered"
       },
       {
        "kw": "THEN",
        "text": "the task is not in the batch"
       }
      ],
      "test": null,
      "title": "A task flagged obsolete is not batched while its ask is open"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan changes an open task's file to absorb its impact set"
       },
       {
        "kw": "THEN",
        "text": "the change's journal has one line against the task, saying whether the change was made in place or appended"
       }
      ],
      "test": null,
      "title": "Each refined task leaves one journal line"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the handshake carries a follow-up candidate that no open task covers"
       },
       {
        "kw": "THEN",
        "text": "a task file named as the candidate names it is drafted from the candidate's quoted words and evidence, where the candidate's placement puts it"
       },
       {
        "kw": "AND",
        "text": "the task file carries the candidate's provenance: its source, who found it and its class"
       },
       {
        "kw": "AND",
        "text": "it is marked on the main path when the candidate is marked critical"
       }
      ],
      "test": null,
      "title": "Each follow-up candidate becomes a task file"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan runs for a change whose one-agent run stopped, and the change's =one-agent/= directory holds follow-up candidates no task file covers"
       },
       {
        "kw": "THEN",
        "text": "each becomes a task file as a handshake's follow-up candidate does, with its provenance, on the main path when marked critical"
       },
       {
        "kw": "AND",
        "text": "it is checked against HEAD before the batch is fixed, as every task not drafted from the design is"
       }
      ],
      "test": null,
      "title": "After a stopped one-agent run, its candidates become task files"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan drafts a task from a follow-up candidate of a defect"
       },
       {
        "kw": "THEN",
        "text": "the first step of its task file is the reproduction"
       }
      ],
      "test": null,
      "title": "A follow-up's task starts with the reproduction"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the handshake carries a follow-up candidate whose work an open task already covers"
       },
       {
        "kw": "THEN",
        "text": "no new task file is written for it, and the open task absorbs it"
       },
       {
        "kw": "AND",
        "text": "the change's journal has one line saying so"
       }
      ],
      "test": null,
      "title": "A candidate an open task covers is absorbed into that task"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an open ask file names a task among what it blocks"
       },
       {
        "kw": "THEN",
        "text": "that task is not in the batch until the ask is applied"
       }
      ],
      "test": null,
      "title": "A task an open ask blocks stays out of the batch"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask in the change's inbox has an answer when plan starts"
       },
       {
        "kw": "THEN",
        "text": "the answer is applied before any task of the batch is drafted"
       }
      ],
      "test": null,
      "title": "An answered ask is applied before the batch is drafted"
     }
    ],
    "text": "Before it fixes a batch, the plan phase SHALL apply to each open task the impact set the handshake gives it, SHALL turn each follow-up candidate the handshake carries into a task file or absorb it into the open task that covers it, SHALL apply each answer waiting in the inbox, and SHALL keep out of the batch every task an open ask blocks.",
    "title": "What the prior cycle learned is in the batch's task files"
   },
   {
    "goal": "G4",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan runs while the change's MVP decision ask is open"
       },
       {
        "kw": "THEN",
        "text": "no cycle is started and no task file is written"
       },
       {
        "kw": "AND",
        "text": "the plan phase agent hands back that it stopped, naming the ask, that it blocks plan, and the ask file's path"
       }
      ],
      "test": null,
      "title": "An open MVP decision starts no cycle"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan runs when the change has a task on its main path, none of them is open, the intent's status line says neither =mvp= nor =done=, and the newest handshake carries no critical follow-up candidate that has not yet become a task"
       },
       {
        "kw": "THEN",
        "text": "no cycle is started and no task file is written"
       },
       {
        "kw": "AND",
        "text": "the plan phase agent hands back that it stopped, naming integrate's MVP decision as what comes next"
       }
      ],
      "test": null,
      "title": "A main path that has ended starts no cycle before the MVP decision"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the change's MVP decision has an answer that integrate did not apply"
       },
       {
        "kw": "THEN",
        "text": "plan applies the answer before it opens a cycle"
       }
      ],
      "test": null,
      "title": "An MVP answer is applied before a cycle is opened"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan applies the answer =stop= to the MVP decision"
       },
       {
        "kw": "THEN",
        "text": "no cycle is started"
       },
       {
        "kw": "AND",
        "text": "the plan phase agent hands back that the change did not start because it stopped, naming the intent's path"
       }
      ],
      "test": null,
      "title": "A stop answer opens no cycle"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan applies the answer =stop= to the MVP decision"
       },
       {
        "kw": "THEN",
        "text": "the intent's status line says =done=, with the date and the code root's HEAD"
       },
       {
        "kw": "AND",
        "text": "the intent holds the change's closing summary"
       },
       {
        "kw": "AND",
        "text": "both are committed in the code root in a commit whose subject names the change"
       }
      ],
      "test": null,
      "title": "A stop answer applied at plan marks the change done"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan applies the answer =rethink= to the MVP decision"
       },
       {
        "kw": "THEN",
        "text": "no cycle is started"
       },
       {
        "kw": "AND",
        "text": "the plan phase agent hands back that the change did not start because of a rethink, naming the intent's path"
       }
      ],
      "test": null,
      "title": "A rethink answer opens no cycle"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan applies the answer =rethink= to the MVP decision"
       },
       {
        "kw": "THEN",
        "text": "the intent's status line says =divergent=, with the date and the ask's id"
       },
       {
        "kw": "AND",
        "text": "the intent's status section quotes the user's answer, with the user as the signal"
       }
      ],
      "test": null,
      "title": "A rethink answer applied at plan marks the intent divergent"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan applies the answer =harden= to the MVP decision"
       },
       {
        "kw": "THEN",
        "text": "plan starts the cycle"
       },
       {
        "kw": "AND",
        "text": "each hardening-list entry the answer covers is drafted into a task, entries that touch the same code sharing one task"
       }
      ],
      "test": null,
      "title": "A harden answer starts the cycle and drafts from the hardening list"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan drafts a task from a hardening-list entry"
       },
       {
        "kw": "THEN",
        "text": "the entry names the task"
       },
       {
        "kw": "AND",
        "text": "the task's provenance names the finding, review or discovery the entry refers to"
       }
      ],
      "test": null,
      "title": "A hardening entry names the task drafted from it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan applies the answer =harden= to the MVP decision"
       },
       {
        "kw": "THEN",
        "text": "the intent's status line still says =mvp="
       }
      ],
      "test": null,
      "title": "A harden answer leaves the intent at its MVP status"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan applies a =harden= answer that covers only some of the hardening-list entries"
       },
       {
        "kw": "THEN",
        "text": "each entry it does not cover is marked left, naming the ask"
       }
      ],
      "test": null,
      "title": "Entries a partial harden answer leaves are marked left"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan applies a =harden= answer that covers open tasks off the main path"
       },
       {
        "kw": "THEN",
        "text": "those tasks are in the batch of the cycle it starts"
       }
      ],
      "test": null,
      "title": "Open tasks off the main path that a harden answer covers join the batch"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user has not answered =harden= to the change's MVP decision"
       },
       {
        "kw": "THEN",
        "text": "no task of the batch is drafted from the hardening list"
       }
      ],
      "test": null,
      "title": "No task is drafted from the hardening list before harden"
     }
    ],
    "text": "The plan phase SHALL start no cycle while the change's MVP decision is open, and SHALL apply an answer waiting in it before it opens a cycle: on =stop= or =rethink= it SHALL open no cycle; on =harden= it SHALL start the cycle and draft tasks from the hardening list. No task SHALL be drafted from the hardening list before the user chooses to harden. Once the main path has ended and the intent is not yet at =mvp= or =done=, plan SHALL start no cycle: integrate's MVP decision comes first.",
    "title": "While the MVP decision is unanswered, nothing runs on the change"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan runs and the change's design has no Seams section, a scenario of the change is uncited, or an open question has no Decision"
       },
       {
        "kw": "THEN",
        "text": "plan opens no cycle, drafts no task and writes no answer into the design"
       },
       {
        "kw": "AND",
        "text": "it hands back =failed=, naming the change's unfinished design round"
       }
      ],
      "test": null,
      "title": "Plan on an unfinished design round opens no cycle"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan drafts tasks from the change's pending scenarios"
       },
       {
        "kw": "THEN",
        "text": "the scenarios are grouped by the seam whose row cites them, one task to a seam or to two closely coupled seams"
       },
       {
        "kw": "AND",
        "text": "no task is drafted for a single test"
       }
      ],
      "test": null,
      "title": "Pending scenarios are drafted one task per seam"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan drafts a task"
       },
       {
        "kw": "THEN",
        "text": "its task file names the seams it implements and the scenarios it makes pass"
       },
       {
        "kw": "AND",
        "text": "its verification lists the pending tests it promotes"
       }
      ],
      "test": null,
      "title": "Every task cites its seams, its scenarios and the tests it promotes"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "at the change's first plan the change's open tasks include task files a split agent or another tool generated"
       },
       {
        "kw": "THEN",
        "text": "those files are deleted and the batch is drafted from the design"
       },
       {
        "kw": "AND",
        "text": "the change's journal has one line naming the deleted files"
       }
      ],
      "test": null,
      "title": "Generated task files are replaced by tasks drafted from the design"
     }
    ],
    "text": "The plan phase SHALL open no cycle and draft no task while the change's design round has not finished, and SHALL write no answer into the design; it SHALL hand back =failed= naming the round. It SHALL draft the change's pending scenarios into tasks one seam at a time, and each task SHALL cite the seams it implements, the scenarios it makes pass and the pending tests it promotes.",
    "title": "The batch is drafted from a design whose round has finished"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan writes a task file for the change"
       },
       {
        "kw": "THEN",
        "text": "it is =tasks/open/<task>.md= in the change's directory in the home"
       }
      ],
      "test": null,
      "title": "An open task's file is in the change's directory"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan writes a task file"
       },
       {
        "kw": "THEN",
        "text": "it holds a summary of what the task accomplishes"
       },
       {
        "kw": "AND",
        "text": "each seam row it cites, quoted verbatim from the design"
       },
       {
        "kw": "AND",
        "text": "numbered steps, the commands that verify it, and what is deliberately not in it"
       }
      ],
      "test": null,
      "title": "A task file holds its seams verbatim, its steps, its verification and its limits"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan writes a task file that cites a seam under whose id the design holds standards"
       },
       {
        "kw": "THEN",
        "text": "the task file holds each of those standards, verbatim, with the seam's row"
       }
      ],
      "test": null,
      "title": "A task file carries the standards of the seams it cites"
     }
    ],
    "text": "Each task file the plan phase writes for the change SHALL be in the change's directory in the home, and SHALL hold the task's summary, each cited seam row verbatim, its steps, its verification and what is out of its scope.",
    "title": "A task file carries what its Implementor works from"
   },
   {
    "goal": "G3",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan has fixed the batch"
       },
       {
        "kw": "THEN",
        "text": "every task of the batch either cites a scenario of the change or carries the provenance of the finding, discovery, ask or hardening-list entry it came from"
       }
      ],
      "test": null,
      "title": "Every task traces to a scenario of the change or to where it came from"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a task would add an option, a generalisation or a refactor for a future caller that no goal of the intent needs, and no demonstrated reason supports it (it happened, a prior, the user asked, a measured cost)"
       },
       {
        "kw": "THEN",
        "text": "no task is drafted for it"
       }
      ],
      "test": null,
      "title": "Scope no goal needs is not drafted without a demonstrated reason"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "filing a task in the change would mean the intent has to state a new outcome"
       },
       {
        "kw": "THEN",
        "text": "its task file is in the home's cross-change backlog, marked externalised, and not in the change's open tasks"
       }
      ],
      "test": null,
      "title": "A task outside the change is placed in the cross-change backlog"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan places a task in the cross-change backlog"
       },
       {
        "kw": "THEN",
        "text": "its task file names the source it came from, who found it and its class"
       }
      ],
      "test": null,
      "title": "An externalised task carries its provenance"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the home's cross-change backlog holds tasks and the user has not promoted any into the change"
       },
       {
        "kw": "THEN",
        "text": "no task of the batch is drawn from it"
       }
      ],
      "test": null,
      "title": "Plan does not draw tasks from the cross-change backlog"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan runs after a design decision was written whose chosen option has something made for the user to see before the work it shapes is built, and no seam row cites that thing"
       },
       {
        "kw": "THEN",
        "text": "the batch holds a task that makes it, naming the decision it came from"
       },
       {
        "kw": "AND",
        "text": "the task is on the main path when a seam the decision shapes is"
       }
      ],
      "test": null,
      "title": "What a decision says to show the user first is drafted at the next plan"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan drafts a task for something a design decision says to show the user first"
       },
       {
        "kw": "THEN",
        "text": "the tasks of the seams that decision shapes are not in the same batch"
       },
       {
        "kw": "AND",
        "text": "each names that task as what it waits on"
       }
      ],
      "test": null,
      "title": "The work a demo shapes waits for the demo"
     }
    ],
    "text": "The plan phase SHALL draft a task only for the change's main path or a defect's fix, or for scope that a goal needs or a demonstrated reason supports; a task whose work lies outside the change SHALL go to the cross-change backlog with its provenance, and plan SHALL draft nothing from that backlog on its own. Something a design decision says to show the user before the work it shapes is built SHALL be a task of the first plan after the decision, and the work it shapes SHALL wait for it.",
    "title": "Work enters the batch only for a goal or a cited reason"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "every task of the batch was drafted at this plan from the design's seams and pending scenarios"
       },
       {
        "kw": "THEN",
        "text": "no Architect is spawned"
       },
       {
        "kw": "AND",
        "text": "the cycle has no premise check"
       }
      ],
      "test": null,
      "title": "A task drafted from the design gets no premise check"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a task of the batch was carried over, or drafted from a follow-up candidate, the hardening list, a bug report or a task the user wrote"
       },
       {
        "kw": "THEN",
        "text": "an Architect checks the task's claims about the code against the code root's HEAD before the batch is fixed"
       },
       {
        "kw": "AND",
        "text": "the cycle's premise check covers that task"
       }
      ],
      "test": null,
      "title": "Any other task is checked against HEAD before the batch is fixed"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the premise check finds a claim of a task wrong"
       },
       {
        "kw": "THEN",
        "text": "before the batch is fixed the task's text no longer makes that claim"
       },
       {
        "kw": "AND",
        "text": "the correction is made in the text itself, not as an update stanza"
       }
      ],
      "test": null,
      "title": "A wrong premise is corrected in the task's text before the batch is fixed"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the premise check marks Wrong a scenario a task leaves out of its scope to somewhere that does not own it"
       },
       {
        "kw": "THEN",
        "text": "before the batch is fixed the scenario is back in that task's scope, or a task drafted at this plan cites it"
       },
       {
        "kw": "AND",
        "text": "no task's text still leaves it to the place that does not own it"
       }
      ],
      "test": null,
      "title": "A scenario wrongly left out of a task's scope is given an owner before the batch is fixed"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the plan phase agent corrects a task for a wrong premise"
       },
       {
        "kw": "THEN",
        "text": "it may rewrite the task or split it, and either is a pass"
       },
       {
        "kw": "AND",
        "text": "the tasks it leaves make no wrong claim"
       }
      ],
      "test": null,
      "title": "Rewrite or split is the plan agent's free choice"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a premise-check finding routed blocking blocks a task of the batch"
       },
       {
        "kw": "THEN",
        "text": "before the batch is fixed its fix is in the batch: a new task, or a rewrite of the task it blocks, the plan agent's free choice"
       }
      ],
      "test": null,
      "title": "A premise finding that blocks a batch task is fixed in the batch's work"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the premise check finds a defect outside every task's scope and it is routed to hardening"
       },
       {
        "kw": "THEN",
        "text": "it is an entry on the change's hardening list at once, so a plan that stops before it closes has it listed"
       }
      ],
      "test": null,
      "title": "An off-batch hardening finding goes on the hardening list at once"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the premise check finds a defect outside every task's scope and it is routed blocking"
       },
       {
        "kw": "THEN",
        "text": "no task file is written for it at this plan"
       },
       {
        "kw": "AND",
        "text": "the change's record holds the finding with its route"
       }
      ],
      "test": null,
      "title": "An off-batch blocking finding waits for integrate's candidate"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the premise check notices a speculative need"
       },
       {
        "kw": "THEN",
        "text": "the change's journal has one =thought= line for it, and no task or ask"
       }
      ],
      "test": null,
      "title": "A speculative need the check notices is one thought line"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a finding of the premise check blocks a task of the batch and raises a decision only the user can make"
       },
       {
        "kw": "THEN",
        "text": "a =decision= ask file is written for it"
       },
       {
        "kw": "AND",
        "text": "the task it blocks is not in the batch while the ask is open"
       }
      ],
      "test": null,
      "title": "A decision a premise finding raises keeps its task out of the batch"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the asks raised during plan block every task it would batch, so that no task is left for the batch"
       },
       {
        "kw": "THEN",
        "text": "each of those asks is left for the user and blocks plan (=asks= § An ask a phase cannot pass its gate without is the user's at once)"
       },
       {
        "kw": "AND",
        "text": "plan hands back that it stopped, naming the asks, with their files' paths"
       },
       {
        "kw": "AND",
        "text": "the change then waits as it does for any ask that blocks plan, whether the user is present or not (=dispatcher= § Asks that block plan wait for an absent user)"
       }
      ],
      "test": null,
      "title": "A plan left with no batch stops on the asks that block it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an ask raised during plan blocks a task of this batch"
       },
       {
        "kw": "THEN",
        "text": "the ask is written unsorted (=asks= § A decision ask raised in a cycle waits for that cycle's integrate) and the task stays out of the batch, blocked on the ask"
       },
       {
        "kw": "AND",
        "text": "plan finishes the rest of the batch and passes its gate without the answer, whether the user is present or not"
       }
      ],
      "test": null,
      "title": "A decision ask raised during plan never stops it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the premise check finds a seam row stale while the code or the test tree is right"
       },
       {
        "kw": "THEN",
        "text": "the plan phase agent fixes the row and commits it in the code root, in a commit whose subject names the row"
       },
       {
        "kw": "AND",
        "text": "the change's journal has one record-correction line against the seam"
       },
       {
        "kw": "AND",
        "text": "no ask is filed for it, and the premise check itself has not edited the design"
       }
      ],
      "test": null,
      "title": "A stale seam row is a record correction, not an ask"
     }
    ],
    "text": "The plan phase SHALL have an Architect check every task of the batch not drafted at this plan from the design's seams and pending scenarios against the code root's HEAD before it fixes the batch (an open task left out of the batch is owed nothing until it enters one), and SHALL spawn none when no task needs it. It SHALL correct each wrong premise in the task's text, SHALL route each defect the check finds outside every task's scope, and SHALL make a stale seam row a record correction.",
    "title": "Tasks not drafted from the design are checked against HEAD before the batch is fixed"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a task on the main path is ready for the batch, and the change has not reached its MVP decision"
       },
       {
        "kw": "THEN",
        "text": "the batch holds at least one task on the main path"
       }
      ],
      "test": null,
      "title": "A batch holds a main-path task when one is ready"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan drafts a batch after the user answered harden on the MVP decision"
       },
       {
        "kw": "THEN",
        "text": "the batch may hold no task on the main path"
       }
      ],
      "test": null,
      "title": "After harden, a batch needs no main-path task"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a task of the batch must follow other tasks of the batch"
       },
       {
        "kw": "THEN",
        "text": "its task file names those tasks as the ones it is blocked by"
       }
      ],
      "test": null,
      "title": "A task that must follow others names them"
     }
    ],
    "text": "The plan phase SHALL put at least one task on the main path in each batch while such a task is ready, until the change's MVP decision, and SHALL write in each task file the tasks of the batch it must follow.",
    "title": "The batch holds a main-path task and keeps each task's dependencies"
   },
   {
    "goal": "G5",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan drafts a task from a follow-up candidate for a stand-in's proof, and an open task waits on that proof"
       },
       {
        "kw": "THEN",
        "text": "the waiting task's file names the proof task as one it is blocked by"
       },
       {
        "kw": "AND",
        "text": "the waiting task is in no batch before the one that holds the proof task"
       }
      ],
      "test": null,
      "title": "A proof task is ordered before the task that waits on it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan drafts a proof task"
       },
       {
        "kw": "THEN",
        "text": "it is a task file of its own, not a step of the task that waits on it nor of that task's rework"
       },
       {
        "kw": "AND",
        "text": "it carries, from the finding it came from, what the real thing must be shown to do, the real constructors the proof's starting state is built with, and the existing test that may already be the proof"
       }
      ],
      "test": null,
      "title": "A proof task is a task of its own and carries the Architect's shaping"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the premise check marks Wrong a boundary stand-in that a task of the batch leans on"
       },
       {
        "kw": "THEN",
        "text": "before the batch is fixed a proof task for that stand-in is drafted, and the task that leans on it names the proof task as one it is blocked by"
       }
      ],
      "test": null,
      "title": "A boundary stand-in the premise check finds unproven gets a proof task first"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan drafts a proof task, from a follow-up candidate or from a premise-check row, and puts it in the batch"
       },
       {
        "kw": "THEN",
        "text": "an Architect checks the proof task's claims about the code against the code root's HEAD before the batch is fixed"
       },
       {
        "kw": "AND",
        "text": "the cycle's premise check covers that task"
       }
      ],
      "test": null,
      "title": "A proof task drafted at plan is checked against HEAD before the batch is fixed"
     }
    ],
    "text": "The plan phase SHALL draft the proof of a boundary stand-in as a task of its own, from the candidate or the premise row that asks for it, carrying what the Architect wrote of the proof; SHALL order it before the task that waits on it; and SHALL never fold it into that task or its rework, so that the proof is written by an Implementor other than the one whose work leans on the stand-in.",
    "title": "A stand-in's proof is a task of its own, done before the task that waits on it"
   },
   {
    "goal": "G4",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan drafts a task from the design's seams and pending scenarios"
       },
       {
        "kw": "THEN",
        "text": "its task file marks it on the main path when a scenario it makes pass is a use a goal names"
       },
       {
        "kw": "AND",
        "text": "off the main path when no goal names any of them"
       }
      ],
      "test": null,
      "title": "A design task is on the main path when a goal names a scenario it makes pass"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan drafts a task from a follow-up candidate of a finding or discovery"
       },
       {
        "kw": "THEN",
        "text": "its task file marks it on the main path when the defect was routed blocking as a defect on the main path, and off it otherwise"
       }
      ],
      "test": null,
      "title": "A follow-up is on the main path when it was routed blocking on it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a finding or discovery is an untrue sentence"
       },
       {
        "kw": "THEN",
        "text": "plan drafts no task for it"
       }
      ],
      "test": null,
      "title": "An untrue sentence makes no task"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan drafts a task from a decision of the user"
       },
       {
        "kw": "THEN",
        "text": "its task file marks it on the main path when the decision was routed to the main path, and off it otherwise"
       }
      ],
      "test": null,
      "title": "A task from a user's decision is on the main path when the decision was routed there"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan drafts a task from a hardening-list entry after =harden=, or as scope a demonstrated reason supports"
       },
       {
        "kw": "THEN",
        "text": "its task file marks it off the main path"
       }
      ],
      "test": null,
      "title": "Hardening and scope tasks are off the main path"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a task's source does not settle whether it is on the main path"
       },
       {
        "kw": "THEN",
        "text": "its task file marks it off the main path"
       },
       {
        "kw": "AND",
        "text": "the change's journal has one line against it naming the doubt"
       }
      ],
      "test": null,
      "title": "A task whose source does not settle it is off the main path, with the doubt journaled"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan runs after the user answered =rethink= and the goals were rewritten"
       },
       {
        "kw": "THEN",
        "text": "every open task is marked on or off the main path again against the new goals"
       }
      ],
      "test": null,
      "title": "After rethink every open task is placed again"
     }
    ],
    "text": "The plan phase SHALL mark each task on or off the change's main path when it adds the task, by the task's source alone: a task drafted from the design by the goals its scenarios serve; a follow-up by its finding's route; a task from a user's decision by that decision's route; a hardening or scope task off it; and a task whose source does not settle it off it, with the doubt journaled.",
    "title": "A task is placed on or off the main path by where it came from"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan moves a task's Implementor or Reviewer off the role default"
       },
       {
        "kw": "THEN",
        "text": "the task file holds the new setting and a one-line reason a reader can check against the task's text"
       },
       {
        "kw": "AND",
        "text": "the override is written before the batch is fixed"
       }
      ],
      "test": null,
      "title": "A task override names its setting and a reason the task's text bears out"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan has fixed the batch"
       },
       {
        "kw": "THEN",
        "text": "no task's override changes after that point"
       }
      ],
      "test": null,
      "title": "Nothing changes a task override once the batch is fixed"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan writes a task override"
       },
       {
        "kw": "THEN",
        "text": "neither the Implementor nor the Reviewer is set to Haiku"
       }
      ],
      "test": null,
      "title": "No agent of a task runs at Haiku"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan writes a task override that names the task's Reviewer"
       },
       {
        "kw": "THEN",
        "text": "the Reviewer's setting is at or above the Reviewer's role default"
       }
      ],
      "test": null,
      "title": "A task's Reviewer is never set below its role default"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a task carried over failed, was rejected or was reworked in an earlier cycle"
       },
       {
        "kw": "THEN",
        "text": "its agent setting is the one it had"
       }
      ],
      "test": null,
      "title": "A task carried over after a failure keeps its setting"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan spawns the Architect for the premise check"
       },
       {
        "kw": "THEN",
        "text": "it runs at the Architect's role default for the premise check"
       },
       {
        "kw": "AND",
        "text": "its spawn's description names the premise check's role and the cycle"
       }
      ],
      "test": null,
      "title": "The premise check runs at the Architect's role default"
     }
    ],
    "text": "The plan phase SHALL leave each task at the role defaults unless it writes a task override in the task file, with the new setting and a one-line reason the task's text bears out, before the batch is fixed; nothing SHALL change the override after. No agent of a task SHALL run at Haiku, a task's Reviewer SHALL never be set below its role default, and a task carried over after a failure, a rejection or a rework SHALL keep its setting. The Architect's premise check SHALL run at its role default.",
    "title": "A task's agent setting moves only on a reason its text gives"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the prior handshake's goal-drift recommendation is =revise=, =split= or =abandon= and the handshake holds no resolution of it"
       },
       {
        "kw": "THEN",
        "text": "plan does not pass its gate"
       },
       {
        "kw": "AND",
        "text": "the plan phase agent hands back that it stopped, naming the goal-drift ask"
       }
      ],
      "test": null,
      "title": "An unresolved goal-drift recommendation holds the plan"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the goal-drift ask's answer is exactly one of its options"
       },
       {
        "kw": "THEN",
        "text": "the goal drift counts as signed off"
       }
      ],
      "test": null,
      "title": "An exact option signs off the goal drift"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the goal-drift ask's answer is free text"
       },
       {
        "kw": "THEN",
        "text": "it is read back to the user first"
       },
       {
        "kw": "AND",
        "text": "the goal drift does not count as signed off until the user confirms the readback"
       }
      ],
      "test": null,
      "title": "A free-text goal-drift answer is read back before it signs off"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the prior handshake's goal-drift recommendation is =none= or =continue="
       },
       {
        "kw": "THEN",
        "text": "plan raises no goal-drift question and the sign-off does not hold its gate"
       }
      ],
      "test": null,
      "title": "With no goal-drift recommendation, nothing is signed off"
     }
    ],
    "text": "When the prior handshake carries a goal-drift recommendation of revise, split or abandon that the user has not resolved, the plan phase SHALL not pass its gate until the user has answered the goal-drift ask with one of its options; a free-text answer SHALL be read back first. With a recommendation of none or continue the step SHALL ask nothing.",
    "title": "A goal-drift recommendation is signed off before plan passes"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the plan of a cycle after the first passes its gate"
       },
       {
        "kw": "THEN",
        "text": "the cycle was started from the prior handshake, holding every field its form requires"
       },
       {
        "kw": "AND",
        "text": "the batch is fixed and its list of tasks explicit"
       },
       {
        "kw": "AND",
        "text": "every task of the batch that is not externalised cites at least one seam, when the design has a Seams table"
       },
       {
        "kw": "AND",
        "text": "any goal-drift recommendation of the prior integrate has the user's answer"
       }
      ],
      "test": null,
      "title": "Plan passes its gate only with the handshake, the batch, the seams and the sign-off"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan runs for a change whose design's Seams section is the one line saying no scenario needs a seam"
       },
       {
        "kw": "THEN",
        "text": "plan's gate passes with tasks in the batch that cite no seam"
       },
       {
        "kw": "AND",
        "text": "every other condition of the gate still holds"
       }
      ],
      "test": null,
      "title": "A change no scenario needs a seam for passes the gate with tasks citing none"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan closes"
       },
       {
        "kw": "THEN",
        "text": "one commit in the home, subject =Orchestrator: <cycle-id> plan closed=, holds the batch's task files, the cycle's premise check when there is one, and the event log"
       },
       {
        "kw": "AND",
        "text": "it holds the task files plan wrote in the cross-change backlog, when it wrote any"
       }
      ],
      "test": null,
      "title": "Plan closes with one commit in the home"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan passes its gate, stops on an ask, or does not start because of an MVP answer"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher receives a short hand-back of at most 1,000 characters naming the outcome"
       }
      ],
      "test": null,
      "title": "Plan hands back its outcome briefly"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan closes"
       },
       {
        "kw": "THEN",
        "text": "nothing in the code root's source or test tree was changed by plan"
       }
      ],
      "test": null,
      "title": "Plan writes no code"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "plan runs"
       },
       {
        "kw": "THEN",
        "text": "no Implementor is spawned"
       }
      ],
      "test": null,
      "title": "Plan spawns no Implementor"
     }
    ],
    "text": "The plan phase SHALL pass its gate only when the handshake was consumed, the batch is fixed, every task cites a seam (unless the design records that no scenario of the change needs one) and any goal drift is signed off; it SHALL close with one commit in the home and hand the dispatcher a short hand-back. It SHALL write no code and spawn no Implementor.",
    "title": "Plan passes its gate, closes with one commit and hands back its outcome"
   }
  ],
  "status": "draft 2026-11-13, extracted from the reference skill (=main= =e356da7=); at the hand-off review 2026-11-13: G1, G5, G6, G9 and G10 applied, the obsolete flag carried from =implementor=; the premise corrections filled (a free choice); the main-path rule filled; no gap open; accepted 2026-11-13 by the user at the hand-off review; amended 2026-11-14 after acceptance (an off-batch hardening finding is listed at once), from the evals' build-out (=research/skill-evals/overnight/plan.org= § Decided with the user, 2026-11-14 morning); amended 2026-11-14 after acceptance (the PM digest retired into the handshake, =research/skill-evals/state-layer/plan.org= F4-1); amended 2026-11-14 after acceptance (F1-3, F3-8: adopted from the state layer, =research/skill-evals/state-layer/plan.org=); amended 2026-11-14 after acceptance (the close commit holds the event log; adopted from the state layer); amended 2026-11-25 after acceptance (a decision ask raised during plan never stops it), from the user's decisions of 2026-11-25 (the skills workspace's =refinements.org= § 2026-11-25 Asks carry what they bear on); amended 2026-11-25 after acceptance (the cycle review: the Architect names the cycle's patterns and each is written where it is read; the PM keeps the queue; the handshake carries no list of patterns), from the user's decisions of 2026-11-25 (the skills workspace's =refinements.org= § 2026-11-25 Meta-discoveries written where they are read); amended 2026-11-25 after acceptance (the main path has not ended while a critical follow-up candidate waits to become a task, as =record= now says); amended 2026-11-26 after acceptance (a stand-in's proof is a task of its own, ordered before the task that waits on it), from the user's decisions of 2026-11-26 (the skills workspace's =refinements.org= § 2026-11-26 Stand-ins cite their proof, rewritten against the specs)",
  "title": "plan"
 },
 "summary": {
  "cases": 20,
  "cited": 80,
  "fail": 21,
  "pass": 59,
  "scenarios": 87,
  "title": "plan",
  "tree": "main",
  "validation": 4
 },
 "trees": [
  "main"
 ],
 "unknown_citations": []
};
