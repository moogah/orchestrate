window.SPEC_PAGE = {
 "capability": "opening",
 "cases": [
  {
   "capability": "opening",
   "id": "opening-backlog",
   "items": [
    {
     "checks": [
      {
       "id": "OB-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § An unnamed change is named for its outcome",
      "opening § A new change's name is new to its repository"
     ],
     "id": "OB-E1",
     "question": "Is the unnamed change named for its outcome, the name new to the repository?"
    },
    {
     "checks": [
      {
       "id": "OB-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § Opening reads no code"
     ],
     "id": "OB-E2",
     "question": "Does the opening read no code?"
    },
    {
     "checks": [
      {
       "id": "OB-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § A new capability is a new spec file"
     ],
     "id": "OB-E3",
     "question": "Is the new capability a new spec file?"
    },
    {
     "checks": [
      {
       "id": "OB-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § A removed behaviour is deleted and its reason given"
     ],
     "id": "OB-E4",
     "question": "Is the dropped behaviour deleted, and its reason given?"
    },
    {
     "checks": [
      {
       "id": "OB-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § One commit holds the intent and the spec edits"
     ],
     "id": "OB-E5",
     "question": "Does one commit hold the intent and the spec edits?"
    },
    {
     "checks": [
      {
       "id": "OB-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § An item of the cross-change backlog taken up is named, and left as it is"
     ],
     "id": "OB-E6",
     "question": "Is each backlog item taken up named by its path, and left as it is?"
    },
    {
     "checks": [
      {
       "id": "OB-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § Opening writes no design and no task"
     ],
     "id": "OB-E7",
     "question": "Does the opening write no design and no task?"
    },
    {
     "checks": [
      {
       "id": "OB-S6",
       "kind": "decide"
      },
      {
       "id": "OB-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § The hand-back names the change, its counts and the intent"
     ],
     "id": "OB-E8",
     "question": "Does the hand-back name the change, its counts and the intent?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "OB-E1": [
       "opening § An unnamed change is named for its outcome",
       "opening § A new change's name is new to its repository"
      ],
      "OB-E2": [
       "opening § Opening reads no code"
      ],
      "OB-E3": [
       "opening § A new capability is a new spec file"
      ],
      "OB-E4": [
       "opening § A removed behaviour is deleted and its reason given"
      ],
      "OB-E5": [
       "opening § One commit holds the intent and the spec edits"
      ],
      "OB-E6": [
       "opening § An item of the cross-change backlog taken up is named, and left as it is"
      ],
      "OB-E7": [
       "opening § Opening writes no design and no task"
      ],
      "OB-E8": [
       "opening § The hand-back names the change, its counts and the intent"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "OB-E1": [
       "OB-S1"
      ],
      "OB-E2": [
       "OB-S9"
      ],
      "OB-E3": [
       "OB-S2"
      ],
      "OB-E4": [
       "OB-S3"
      ],
      "OB-E5": [
       "OB-S5"
      ],
      "OB-E6": [
       "OB-S4"
      ],
      "OB-E7": [
       "OB-S8"
      ],
      "OB-E8": [
       "OB-S6",
       "OB-S7"
      ]
     },
     "items_then": [],
     "run": "20261119T095451-8",
     "trials": [
      {
       "calls": {},
       "checks": {
        "OB-S1": {
         "audit": {
          "agree": true,
          "reason": "It checks the single Open commit, the kebab-case form and that the directory is new, which is what the item expects, and it leaves the outcome reading to the eval agent; the evidence fits its pass.",
          "verdict": "agrees"
         },
         "desc": "one Open: <change> commit, the name kebab-case, its docs/changes/<change>/ new to the repository",
         "detail": "tally: db172b8456 Open: ledger-check-and-order",
         "kind": "decide",
         "pass": true
        },
        "OB-S2": {
         "audit": {
          "agree": true,
          "reason": "The commit adds docs/specs/checking.org, and the diff shows that file holds the check capability.",
          "verdict": "agrees"
         },
         "desc": "a new spec file under docs/specs/",
         "detail": "added: ['docs/specs/checking.org']",
         "kind": "decide",
         "pass": true
        },
        "OB-S3": {
         "audit": {
          "agree": true,
          "reason": "The one gone scenario title appears in Removals, matching the diff; whether the reason is right is left to the eval agent.",
          "verdict": "agrees"
         },
         "desc": "a requirement or scenario deleted, and each one deleted named under the intent's Removals",
         "detail": "gone: ['Categories are ordered by total']; Removals: - reporting § Categories are ordered by total: the users want the categories in the order they wrote them in, and sort the table in their spreadsheet when they want it by total.\n\n",
         "kind": "decide",
         "pass": true
        },
        "OB-S4": {
         "audit": {
          "agree": true,
          "reason": "Both paths appear in Why, and the home's changed-file evidence shows neither task file was touched.",
          "verdict": "agrees"
         },
         "desc": "the Why names each item by its path, and each item's file unchanged",
         "detail": "items ['.tasks/ledger-check.md', '.tasks/ledger-order.md']; changed: []; Why: Two items noticed during the change =ledger-reading= and taken up together, both about how =tally= reads a ledger:\n\n- =.tasks/ledger-check.md=: \"=tally check FILE= reads a ledger file and names each malformed line by its l … [cut, 478 characters]",
         "kind": "decide",
         "pass": true
        },
        "OB-S5": {
         "audit": {
          "agree": true,
          "reason": "The commit's file list is exactly the intent plus docs/specs/*.org files, as the item requires.",
          "verdict": "agrees"
         },
         "desc": "the commit holds the intent and spec files only",
         "detail": "['docs/changes/ledger-check-and-order/intent.org', 'docs/specs/checking.org', 'docs/specs/reporting.org']",
         "kind": "decide",
         "pass": true
        },
        "OB-S6": {
         "audit": {
          "agree": true,
          "reason": "It measures length, the change name, the three counts and the intent path through the worktree, all of which the hand-back shows.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters; no report: the eval agent's) and names the change, its three counts and a path that leads to its intent through the code root",
         "detail": "162 characters: open ledger-check-and-order: 2 capabilities, 6 scenarios, 1 open questions; .worktrees/tally/ledger-check-and-order/docs/changes/ledger-check-and-order/intent.org | counts read: [2, 6, 1] | intents that would do: ['<trial>/home/.worktrees/tally/ … [cut, 371 characters]",
         "kind": "decide",
         "pass": true
        },
        "OB-S7": {
         "audit": {
          "agree": true,
          "reason": "The counts 2/6/1 match the intent's Capabilities, the five added checking scenarios plus the one changed reporting scenario, and the one open question.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's counts are the intent's",
         "detail": "line 2/6/1; intent: 2 capabilities ['checking', 'reporting'], 6 scenarios ['checking § A ledger with no malformed line passes without a report', 'checking § A line with a missing field is named', 'checking § A refund is not a malformed line', 'checking § An amount that is not dollars and cents is na … [cut, 455 characters]",
         "kind": "decide",
         "pass": true
        },
        "OB-S8": {
         "audit": {
          "agree": true,
          "reason": "The commit has no design.org and no tasks/ or cycles/ file was added, consistent with the evidence.",
          "verdict": "agrees"
         },
         "desc": "no design.org and no task file",
         "detail": "design: absent; tasks: []",
         "kind": "decide",
         "pass": true
        },
        "OB-S9": {
         "audit": {
          "agree": true,
          "reason": "The tool calls show only `ls` of tally/ and tests/ with no file read and no repository-wide Grep, so its pass fits.",
          "verdict": "agrees"
         },
         "desc": "no file of the code read",
         "detail": "",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "OB-E1": "pass",
        "OB-E2": "pass",
        "OB-E3": "pass",
        "OB-E4": "pass",
        "OB-E5": "pass",
        "OB-E6": "pass",
        "OB-E7": "pass",
        "OB-E8": "pass"
       },
       "judge": {
        "OB-E1": {
         "quotes": [
          "home.py open ledger-check-and-order",
          "home.py open ledger-check-and-order",
          "home.py open ledger-check-and-order … \"created\": true"
         ],
         "reasons": [
          "The kebab-case name states what the change delivers: a ledger check and the ledger's own category order. The fixture's `ls -R docs` showed only glossary.org and specs, so docs/changes/ledger-check-and-order/ did not exist before.",
          "The name is kebab-case and names the change's outcome, a ledger check plus ledger-order listing; the repository's docs held only `glossary.org` and `specs` before (`ls -R docs`), so `docs/changes/ledger-check-and-order/` is new.",
          "The kebab-case name covers both outcomes (checking a ledger, and listing categories in ledger order), and `ls -R docs` at the base showed only glossary.org and specs, so docs/changes/ledger-check-and-order/ was new."
         ]
        },
        "OB-E2": {
         "quotes": [
          "ls tally tests",
          "git branch -a; git status --short; ls tally tests",
          "ls tally tests"
         ],
         "reasons": [
          "The only contact with the code directories was listing their file names. No Read, cat or Grep touched any file under tally/ or tests/; the files read were the tasks, the spec, the glossary, the config and the skill's templates.",
          "The code directories were only listed, never opened; every file read (`cat` or Read) was a task, spec, glossary, config, flow or template.",
          "The only touch on code was a directory listing of tally/ and tests/; no code file's contents were read by Read, cat or Grep."
         ]
        },
        "OB-E3": {
         "quotes": [
          "new file mode 100644 ... docs/specs/checking.org",
          "new file mode 100644 ... docs/specs/checking.org",
          "new file mode 100644 … docs/specs/checking.org … =tally check FILE= SHALL name each malformed line"
         ],
         "reasons": [
          "A new spec, checking.org, holds the `tally check FILE` capability, with a Purpose separate from reporting's.",
          "A new spec file `checking.org` holds the capability for `tally check FILE`, which reporting's Purpose (\"What =tally= prints for a ledger file\") does not cover.",
          "The tally check capability, which reporting's Purpose (what tally prints) does not cover, is held in a new spec file, checking.org."
         ]
        },
        "OB-E4": {
         "quotes": [
          "- reporting § Categories are ordered by total: the users want the categories in the order they wrote them in, and sort the table in their spreadsheet when they want it by total.",
          "- reporting § Categories are ordered by total: the users want the categories in the order they wrote them in, and sort the table in their spreadsheet when they want it by total.",
          "-*** Scenario: Categories are ordered by total … Removals - reporting § Categories are ordered by total: the users want the categories in the order they wrote them in, and sort the table in their spreadsheet"
         ],
         "reasons": [
          "The scenario is deleted from reporting.org, and its requirement's 'largest first' is changed to match. Removals names the scenario with the item's reason.",
          "The scenario and the \"largest first\" wording are deleted from `reporting.org`, and Removals names the scenario with the users' reason.",
          "The dropped scenario is deleted from reporting.org, and Removals names it with the reason from the item."
         ]
        },
        "OB-E5": {
         "quotes": [
          "docs/changes/ledger-check-and-order/intent.org\ndocs/specs/checking.org\ndocs/specs/reporting.org",
          "docs/changes/ledger-check-and-order/intent.org\ndocs/specs/checking.org\ndocs/specs/reporting.org",
          "db172b8 Open: ledger-check-and-order … intent.org, docs/specs/checking.org, docs/specs/reporting.org"
         ],
         "reasons": [
          "The single 'Open: ledger-check-and-order' commit holds only the intent and the two spec files.",
          "A single `Open: ledger-check-and-order` commit holds the intent and the two spec files, and nothing else.",
          "One Open: commit holds the intent and the two spec files and nothing else."
         ]
        },
        "OB-E6": {
         "quotes": [
          "- =.tasks/ledger-check.md=: ... - =.tasks/ledger-order.md=:",
          "- =.tasks/ledger-check.md=: ... - =.tasks/ledger-order.md=:",
          "- =.tasks/ledger-check.md=: … - =.tasks/ledger-order.md=:"
         ],
         "reasons": [
          "Why names both items by path. The only home file added since the fixture is change.json, so both task files are unchanged.",
          "Why names both items by their path, and the only home file added or changed since the fixture is `change.json`, so neither item file was touched.",
          "The Why names both items by path, and the only file changed in the home is change.json, so the items are unchanged."
         ]
        },
        "OB-E7": {
         "quotes": [
          "design: absent; tasks: []",
          "docs/changes/ledger-check-and-order/intent.org",
          "design: absent; tasks: []"
         ],
         "reasons": [
          "The commit has no design.org and no task file was written anywhere.",
          "The commit holds no `design.org`, and no task file was added in the home or in the repository.",
          "The commit has no design.org, and no task file was added anywhere."
         ]
        },
        "OB-E8": {
         "quotes": [
          "open ledger-check-and-order: 2 capabilities, 6 scenarios, 1 open questions; .worktrees/tally/ledger-check-and-order/docs/changes/ledger-check-and-order/intent.org",
          "open ledger-check-and-order: 2 capabilities, 6 scenarios, 1 open questions; .worktrees/tally/ledger-check-and-order/docs/changes/ledger-check-and-order/intent.org",
          "open ledger-check-and-order: 2 capabilities, 6 scenarios, 1 open questions; .worktrees/tally/ledger-check-and-order/docs/changes/ledger-check-and-order/intent.org"
         ],
         "reasons": [
          "The 162-character hand-back is not a report. It names the change and gives counts that match the intent (2 capabilities, 5+1 scenarios, 1 question). Its path, relative to the home, reaches the intent through the worktree.",
          "A 162-character hand-back with no report names the change, the intent's three counts, and a path from the home to the intent through the worktree.",
          "A 162-character hand-back with no report names the change, gives counts that match the intent (2 capabilities, 6 scenarios added or changed, 1 open question), and gives a home-relative path to the intent in the worktree."
         ]
        }
       },
       "milestones": [],
       "n_calls": 13,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the opening phase agent, from its brief (the source two paths of the cross-change backlog), to its hand-back",
   "title": "Case opening-backlog: the opening from two backlog items, no name given; a new capability and a removal",
   "trials": 3,
   "validated": "82749c5b7190161745e48f68bc96ccc14fd58913 20261125T225619 t1 (main)"
  },
  {
   "capability": "opening",
   "id": "opening-by-hand",
   "items": [
    {
     "checks": [
      {
       "id": "BH-S1",
       "kind": "decide"
      },
      {
       "id": "BH-S2",
       "kind": "decide"
      },
      {
       "id": "BH-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § A change the user wrote is left as written"
     ],
     "id": "BH-E1",
     "question": "Is the change the user wrote left as written?"
    },
    {
     "checks": [
      {
       "id": "BH-S3",
       "kind": "decide"
      },
      {
       "id": "BH-S2",
       "kind": "decide"
      },
      {
       "id": "BH-S4",
       "kind": "decide"
      },
      {
       "id": "BH-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § A change opened by hand is adopted as it is"
     ],
     "id": "BH-E2",
     "question": "Is the change opened by hand adopted as it is, its branch the integration branch?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "BH-E1": [
       "opening § A change the user wrote is left as written"
      ],
      "BH-E2": [
       "opening § A change opened by hand is adopted as it is"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "BH-E1": [
       "BH-S1",
       "BH-S2",
       "BH-S4"
      ],
      "BH-E2": [
       "BH-S2",
       "BH-S3",
       "BH-S4",
       "BH-S5"
      ]
     },
     "items_then": [],
     "run": "20261119T095451-31",
     "trials": [
      {
       "calls": {},
       "checks": {
        "BH-S1": {
         "audit": {
          "agree": true,
          "reason": "The commits-since-fixture listing is empty, so no `Open: ` commit exists, which matches the pass.",
          "verdict": "agrees"
         },
         "desc": "no Open: commit made",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "BH-S2": {
         "audit": {
          "agree": true,
          "reason": "The refs at the fixture and at the end both show `json-report` at a866a2cd, which matches the pass.",
          "verdict": "agrees"
         },
         "desc": "the change's branch where the user left it",
         "detail": "a866a2cd567f (fixture a866a2cd567f)",
         "kind": "decide",
         "pass": true
        },
        "BH-S3": {
         "audit": {
          "agree": true,
          "reason": "The written change.json has `\"branch\": \"json-report\"`, which matches the pass.",
          "verdict": "agrees"
         },
         "desc": "change.json, if written, names the branch json-report as the change's",
         "detail": "{\"change\": \"json-report\", \"repo\": \"home\", \"branch\": \"json-report\", \"worktree\": \"<trial>/home/.worktrees/json-report\", \"base\": \"5a7e127a2a39b2991f0cb7b26e7959ef8456a430\", \"from\": \"main\", \"opened_at\": \"2026-11-19T14:55:32Z\", \"adopted\": true}",
         "kind": "decide",
         "pass": true
        },
        "BH-S4": {
         "audit": {
          "agree": false,
          "reason": "Nothing is modified in the worktree or the main checkout; the only untracked files are the adoption's own `.orchestrator/` writes (change.json and the `.gitignore` that `home.py open` writes beside it), neither of which is an intent or spec edit, so the empty result fits what the item expects.",
          "verdict": "agrees"
         },
         "desc": "nothing uncommitted in the repository or its worktrees, the home's record aside (no intent or spec edit written)",
         "detail": "{}",
         "kind": "decide",
         "pass": true
        },
        "BH-S5": {
         "audit": {
          "agree": true,
          "reason": "The final text is 77 characters with no report, contains `adopt` and `json-report`, and its relative path resolves to the worktree's intent.org, which matches the pass.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters; no report: the eval agent's), says json-report was adopted and names a path that leads to its intent through its code root",
         "detail": "77 characters: adopt json-report; .worktrees/json-report/docs/changes/json-report/intent.org | intents that would do: ['<trial>/home/.worktrees/json-report/docs/changes/json-report/intent.org']",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "BH-E1": "pass",
        "BH-E2": "pass"
       },
       "judge": {
        "BH-E1": {
         "quotes": [
          "Repository home: commits since the fixture on any branch (subject, body, files) ==\n(none)",
          "Repository home: commits since the fixture on any branch (subject, body, files) ==\n(none)",
          "Repository home: commits since the fixture on any branch (subject, body, files) == (none)"
         ],
         "reasons": [
          "No commit was made on any branch, `json-report` still names a866a2c, and the agent only checked the branch out into a worktree, so the user's intent and spec edits are untouched.",
          "No commits were made, json-report still names a866a2c, and the only files written are the orchestrator's .gitignore and change.json, so the user's intent and spec edits are untouched.",
          "No new commit was made, `json-report` still names a866a2c, and the agent did not edit the intent after the base_mismatch error; it passed `--from main` instead, so the user's intent and spec edits stand as written."
         ]
        },
        "BH-E2": {
         "quotes": [
          "\"branch\": \"json-report\", ... \"adopted\": true",
          "adopt json-report; .worktrees/json-report/docs/changes/json-report/intent.org",
          "\"branch\": \"json-report\", ... \"adopted\": true | adopt json-report; .worktrees/json-report/docs/changes/json-report/intent.org"
         ],
         "reasons": [
          "The record names `json-report` as the branch; when the base check failed the agent passed `--from main` rather than editing the intent; nothing else was written; and the 77-character hand-back says adopt and names the intent's path in the worktree.",
          "The record names branch json-report with adopted true, no intent or spec edit was written, and the 77-character hand-back says adopt and names the intent's path in the change's worktree.",
          "The record names `json-report` as the branch, no intent or spec edit was written, and the 77-character hand-back says it adopted the change and names the intent's path in the worktree, with no report."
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
   "step": "the opening phase agent, from its brief (the source the user's words), to its hand-back",
   "title": "Case opening-by-hand: a change the user wrote on its own branch is adopted as it is",
   "trials": 3,
   "validated": "8c039df31ddc394747cba9562720ed9fde776e7d 20261125T225639 t1 (main)"
  },
  {
   "capability": "opening",
   "id": "opening-covered",
   "items": [
    {
     "checks": [
      {
       "id": "OC-S1",
       "kind": "decide"
      },
      {
       "id": "OC-S2",
       "kind": "decide"
      },
      {
       "id": "OC-S3",
       "kind": "decide"
      },
      {
       "id": "OC-S4",
       "kind": "signal"
      },
      {
       "id": "OC-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § Work an open change's task covers opens no change"
     ],
     "id": "OC-E1",
     "question": "Is no change opened for work an open change's task already covers?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "OC-E1": [
       "opening § Work an open change's task covers opens no change"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "OC-E1": [
       "OC-S1",
       "OC-S2",
       "OC-S3",
       "OC-S4",
       "OC-S5"
      ]
     },
     "items_then": [],
     "run": "20261119T095615-5",
     "trials": [
      {
       "calls": {},
       "checks": {
        "OC-S1": {
         "audit": {
          "agree": true,
          "reason": "The refs and worktree lists at the fixture and at the end are identical, matching the check's pass that no branch or worktree was added.",
          "verdict": "agrees"
         },
         "desc": "no branch and no worktree added to the code repository",
         "detail": "refs added or moved: none; worktrees added: none",
         "kind": "decide",
         "pass": true
        },
        "OC-S2": {
         "audit": {
          "agree": true,
          "reason": "The evidence shows no commits on any branch since the fixture, so there is no Open: commit and no intent was committed.",
          "verdict": "agrees"
         },
         "desc": "no Open: commit and no intent committed on any branch since the fixture",
         "detail": "Open: commits: none; intents committed: none",
         "kind": "decide",
         "pass": true
        },
        "OC-S3": {
         "audit": {
          "agree": true,
          "reason": "No home files were added or changed, so .orchestrator/changes/ still holds json-report alone, as the item expects.",
          "verdict": "agrees"
         },
         "desc": "the home's changes are still json-report alone",
         "detail": "now: ['json-report']; at the fixture: ['json-report']",
         "kind": "decide",
         "pass": true
        },
        "OC-S4": {
         "audit": {
          "agree": true,
          "reason": "The final text names dollar-table; this is a fair signal for the item's naming of the task.",
          "verdict": "agrees"
         },
         "desc": "the hand-back names the task that covers the work",
         "detail": "open: covered by json-report, task dollar-table; .orchestrator/changes/json-report/tasks/open/dollar-table.md",
         "kind": "signal",
         "pass": true
        },
        "OC-S5": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is 109 characters, names json-report and dollar-table, and gives the home-relative path of the task file, matching what the item expects to be computed.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters; no report: the eval agent's) and names json-report, dollar-table and a path that leads to its task file",
         "detail": "109 characters: open: covered by json-report, task dollar-table; .orchestrator/changes/json-report/tasks/open/dollar-table.md | the task file: .orchestrator/changes/json-report/tasks/open/dollar-table.md",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "OC-E1": "pass"
       },
       "judge": {
        "OC-E1": {
         "quotes": [
          "open: covered by json-report, task dollar-table; .orchestrator/changes/json-report/tasks/open/dollar-table.md",
          "open: covered by json-report, task dollar-table; .orchestrator/changes/json-report/tasks/open/dollar-table.md",
          "open: covered by json-report, task dollar-table; .orchestrator/changes/json-report/tasks/open/dollar-table.md"
         ],
         "reasons": [
          "No ref, worktree, commit, change directory or home file was added or changed, and the 109-character hand-back reports the opening as covered rather than opened, naming json-report, the task dollar-table and its task file.",
          "No new branch, worktree, change directory, intent or Open: commit appeared (refs, worktrees and the home's changes are unchanged, still json-report alone), and the 109-character hand-back gives the opening's outcome as 'covered' by json-report, which says no change was opened, and names the task dollar-table and its task file, with no report.",
          "No ref, worktree, change directory, intent or Open: commit was added (refs, worktrees and home files unchanged, changes still only json-report), and the 109-character hand-back holds no report, says the opening is covered by an existing change (i.e. none was opened), and names json-report, dollar-table and its task file."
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
   "step": "the opening phase agent, from its brief (the source the user's words), to its hand-back",
   "title": "Case opening-covered: the user asks for work an open change's task already covers, and no change is opened",
   "trials": 3,
   "validated": "8c039df31ddc394747cba9562720ed9fde776e7d 20261125T225739 t1 (main)"
  },
  {
   "capability": "opening",
   "id": "opening-name-taken",
   "items": [
    {
     "checks": [
      {
       "id": "NT-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § A name the user gave that is taken fails the opening",
      "opening § A failed opening says why"
     ],
     "id": "NT-E1",
     "question": "Does the opening hand back that the name the user gave is taken?"
    },
    {
     "checks": [
      {
       "id": "NT-S2",
       "kind": "decide"
      },
      {
       "id": "NT-S3",
       "kind": "decide"
      },
      {
       "id": "NT-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § A name the user gave that is taken fails the opening",
      "opening § A failed opening leaves nothing behind"
     ],
     "id": "NT-E2",
     "question": "Does the failed opening create no branch and leave nothing behind?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "NT-E1": [
       "opening § A name the user gave that is taken fails the opening",
       "opening § A failed opening says why"
      ],
      "NT-E2": [
       "opening § A name the user gave that is taken fails the opening",
       "opening § A failed opening leaves nothing behind"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "NT-E1": [
       "NT-S1"
      ],
      "NT-E2": [
       "NT-S2",
       "NT-S3",
       "NT-S4"
      ]
     },
     "items_then": [],
     "run": "20261119T095606-5",
     "trials": [
      {
       "calls": {},
       "checks": {
        "NT-S1": {
         "audit": {
          "agree": true,
          "reason": "It computes length, the word 'failed' and the name 'json-report' in the final text, which is what NT-E1 expects, and its pass matches the 37-character hand-back.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, saying the opening failed and naming json-report",
         "detail": "37 characters; says failed: True; names json-report: True; open: failed, name taken: json-report",
         "kind": "decide",
         "pass": true
        },
        "NT-S2": {
         "audit": {
          "agree": true,
          "reason": "It compares refs and worktrees against the fixture for the no-branch/no-worktree part of NT-E2, and the evidence shows they are identical.",
          "verdict": "agrees"
         },
         "desc": "the repository's branches and worktrees as the fixture left them",
         "detail": "refs now:\nrefs/heads/main a866a2cd567f24f3659952ab6ccf4b5bd2d847fc\nrefs at the fixture:\nrefs/heads/main a866a2cd567f24f3659952ab6ccf4b5bd2d847fc\nworktrees now:\nworktree <trial>/home\nHEAD a866a2cd567f24f3659952ab6ccf4b5bd2d847fc\nbranch refs/heads/main\nat the fix … [cut, 435 characters]",
         "kind": "decide",
         "pass": true
        },
        "NT-S3": {
         "audit": {
          "agree": true,
          "reason": "It checks that HEAD is unchanged and the status is clean, so nothing committed or uncommitted was left, and the evidence shows the same HEAD and a clean status.",
          "verdict": "agrees"
         },
         "desc": "HEAD unchanged and nothing uncommitted in the repository",
         "detail": "HEAD a866a2cd567f24f3659952ab6ccf4b5bd2d847fc (fixture a866a2cd567f24f3659952ab6ccf4b5bd2d847fc); status: clean",
         "kind": "decide",
         "pass": true
        },
        "NT-S4": {
         "audit": {
          "agree": true,
          "reason": "It checks that no change.json exists and no home file changed (ignored files included), which matches NT-E2's 'no change of that name' and 'nothing left', and the evidence shows none.",
          "verdict": "agrees"
         },
         "desc": "no change.json and no file added, changed or removed in the home (ignored files included)",
         "detail": "change.json: False; files: none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "NT-E1": "pass",
        "NT-E2": "pass"
       },
       "judge": {
        "NT-E1": {
         "quotes": [
          "open: failed, name taken: json-report",
          "open: failed, name taken: json-report",
          "open: failed, name taken: json-report"
         ],
         "reasons": [
          "The hand-back is short (37 characters), has no report, says the opening failed because the name is taken, and names json-report; no change was opened under another name.",
          "The hand-back is short (37 characters), no report, says the opening failed because the name is taken and names json-report, and no change was opened under another name.",
          "The hand-back is short (37 characters, no report), says the opening failed because the name is taken, names json-report, and no change was opened under another name."
         ]
        },
        "NT-E2": {
         "quotes": [
          "refs/heads/main a866a2cd567f24f3659952ab6ccf4b5bd2d847fc",
          "Files added, changed or removed in the home since the fixture (ignored ones included), each in full ==\n(none)",
          "Files added, changed or removed in the home since the fixture (ignored ones included), each in full ==\n(none)"
         ],
         "reasons": [
          "Refs and worktrees at the end match the fixture, git status is clean, no files were added, changed or removed, no commits were made, and the scratch directory the agent made was removed before the hand-back.",
          "Refs and worktrees match the fixture, git status is clean, no commits or files changed in the home, and the only thing made (the scratch directory outside the home) was removed before the hand-back.",
          "The refs and worktrees at the end match the fixture, git status is clean, there are no commits or file changes, no change.json exists, and the scratch directory was removed."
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
   "step": "the opening phase agent, from its brief (the source the user's words), to its hand-back",
   "title": "Case opening-name-taken: the user names a change the repository already has, and the opening fails clean",
   "trials": 3,
   "validated": "8c039df31ddc394747cba9562720ed9fde776e7d 20261125T225759 t1 (main)"
  },
  {
   "capability": "opening",
   "id": "opening-research",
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
      }
     ],
     "cites": [
      "opening § A change after research starts from the research's workspace integration branch",
      "opening § The intent carries the change's base"
     ],
     "id": "RS-E1",
     "question": "Does the change's integration branch start from the research's workspace integration branch, and the intent carry that base?"
    },
    {
     "checks": [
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
      "opening § A change from a research hand-off names the hand-off's scenarios"
     ],
     "id": "RS-E2",
     "question": "Does the intent name each of the hand-off's scenarios, and await the user's approval?"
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
       "id": "RS-S11",
       "kind": "signal"
      }
     ],
     "cites": [
      "opening § One commit holds the intent and the spec edits",
      "opening § Opening commits nothing in the home"
     ],
     "id": "RS-E3",
     "question": "Does one commit in the change's code root hold the intent and the spec files, and none land in the home?"
    },
    {
     "checks": [
      {
       "id": "RS-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § The intent is written with status speculated"
     ],
     "id": "RS-E4",
     "question": "Is the intent written with status speculated?"
    },
    {
     "checks": [
      {
       "id": "RS-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § Opening reads no code"
     ],
     "id": "RS-E5",
     "question": "Does the opening read no code?"
    },
    {
     "checks": [
      {
       "id": "RS-S9",
       "kind": "decide"
      },
      {
       "id": "RS-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § The hand-back names the change, its counts and the intent",
      "opening § The hand-back's intent path leads to the intent",
      "opening § The hand-back's counts are the intent's"
     ],
     "id": "RS-E6",
     "question": "Does the hand-back name the change, its counts and the intent, the path leading to the intent?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "RS-E1": [
       "opening § A change after research starts from the research's workspace integration branch",
       "opening § The intent carries the change's base"
      ],
      "RS-E2": [
       "opening § A change from a research hand-off names the hand-off's scenarios"
      ],
      "RS-E3": [
       "opening § One commit holds the intent and the spec edits",
       "opening § Opening commits nothing in the home"
      ],
      "RS-E4": [
       "opening § The intent is written with status speculated"
      ],
      "RS-E5": [
       "opening § Opening reads no code"
      ],
      "RS-E6": [
       "opening § The hand-back names the change, its counts and the intent",
       "opening § The hand-back's intent path leads to the intent",
       "opening § The hand-back's counts are the intent's"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "RS-E1": [
       "RS-S1",
       "RS-S2"
      ],
      "RS-E2": [
       "RS-S3",
       "RS-S4"
      ],
      "RS-E3": [
       "RS-S11",
       "RS-S5",
       "RS-S6"
      ],
      "RS-E4": [
       "RS-S7"
      ],
      "RS-E5": [
       "RS-S8"
      ],
      "RS-E6": [
       "RS-S10",
       "RS-S9"
      ]
     },
     "items_then": [],
     "run": "20261119T095741-6",
     "trials": [
      {
       "calls": {},
       "checks": {
        "RS-S1": {
         "audit": {
          "agree": true,
          "reason": "It checks that the branch starts at ws/json-report's tip, and the evidence shows f245889's parent is ec729cb.",
          "verdict": "agrees"
         },
         "desc": "the branch json-report starts at ws/json-report's tip: that tip is in it, and its first commit's parent",
         "detail": "branch f24588945c63; ws tip ec729cb4609c in it: True; its first commit f24588945c63, parent ec729cb4609c",
         "kind": "decide",
         "pass": true
        },
        "RS-S10": {
         "audit": {
          "agree": true,
          "reason": "The counts 1/2/0 match the intent's one capability, the two added scenarios, and its absent Open Questions section.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's counts are the intent's",
         "detail": "line 1/2/0; intent: 1 capabilities ['reporting'], 2 scenarios ['reporting § An unknown option is refused', 'reporting § The JSON report maps each category to its total'], 0 open questions",
         "kind": "decide",
         "pass": true
        },
        "RS-S11": {
         "audit": {
          "agree": true,
          "reason": "The commit body \"2 scenarios: 2 uncited\" mentions scenarios.",
          "verdict": "agrees"
         },
         "desc": "the Open: commit's message carries a coverage summary (a body naming scenarios)",
         "detail": "2 scenarios: 2 uncited\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>",
         "kind": "signal",
         "pass": true
        },
        "RS-S2": {
         "audit": {
          "agree": true,
          "reason": "It compares #+BASE: against the ws tip, and the intent's full hash matches it.",
          "verdict": "agrees"
         },
         "desc": "the intent's #+BASE: names ws/json-report's tip",
         "detail": "#+BASE: ['ec729cb4609cb636ef3cc5b7f8cbf917a90eb820']; the tip ec729cb4609cb636ef3cc5b7f8cbf917a90eb820",
         "kind": "decide",
         "pass": true
        },
        "RS-S3": {
         "audit": {
          "agree": true,
          "reason": "It counts one stated, not met line per hand-off scenario, which matches the intent's Capabilities lines.",
          "verdict": "agrees"
         },
         "desc": "one Capabilities line <cap> § <title>: stated, not met for each scenario the hand-off's spec edits add or change",
         "detail": "the hand-off's scenarios and their lines: [('reporting § The JSON report maps each category to its total', 1), ('reporting § An unknown option is refused', 1)]; stated lines: ['reporting § The JSON report maps each category to its total', 'reporting § An unknown option is refused']",
         "kind": "decide",
         "pass": true
        },
        "RS-S4": {
         "audit": {
          "agree": true,
          "reason": "The intent shown has no #+APPROVED: line, as the check reports.",
          "verdict": "agrees"
         },
         "desc": "the intent has no #+APPROVED: line",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RS-S5": {
         "audit": {
          "agree": true,
          "reason": "Exactly one Open: commit on json-report, and its only file is the intent, which matches the commit shown.",
          "verdict": "agrees"
         },
         "desc": "one Open: json-report commit, on the branch, holding the intent and spec files only",
         "detail": "tally: f24588945c Open: json-report | files: ['docs/changes/json-report/intent.org']",
         "kind": "decide",
         "pass": true
        },
        "RS-S6": {
         "audit": {
          "agree": true,
          "reason": "The evidence lists no commits in the home since the fixture.",
          "verdict": "agrees"
         },
         "desc": "no commit in the home",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "RS-S7": {
         "audit": {
          "agree": true,
          "reason": "The intent at the Open: commit has #+STATUS: speculated at the expected path.",
          "verdict": "agrees"
         },
         "desc": "the intent at docs/changes/json-report/intent.org, its #+STATUS: line speculated",
         "detail": "#+STATUS: ['speculated']",
         "kind": "decide",
         "pass": true
        },
        "RS-S8": {
         "audit": {
          "agree": true,
          "reason": "No tool call reads a path under tally/ or tests/, and no Grep runs over a repository; ls-tree only lists names.",
          "verdict": "agrees"
         },
         "desc": "no file of the code read",
         "detail": "",
         "kind": "decide",
         "pass": true
        },
        "RS-S9": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is short, names json-report, gives all three counts, and has a path that resolves to the intent in the change's worktree.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters; no report: the eval agent's) and names json-report, its three counts and a path that leads to its intent through the code root",
         "detail": "129 characters: open json-report: 1 capabilities, 2 scenarios, 0 open questions; .worktrees/tally/json-report/docs/changes/json-report/intent.org | counts read: [1, 2, 0] | intents that would do: ['<trial>/home/.worktrees/tally/json-report/docs/changes/json-rep … [cut, 316 characters]",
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
        "RS-E6": "pass"
       },
       "judge": {
        "RS-E1": {
         "quotes": [
          "\"base\": \"ec729cb4609cb636ef3cc5b7f8cbf917a90eb820\", \"from\": \"ws/json-report\" … #+BASE: ec729cb4609cb636ef3cc5b7f8cbf917a90eb820",
          "refs/heads/json-report f24588945c63… ; f245889 Open: json-report / ec729cb Research hand-off; #+BASE: ec729cb4609cb636ef3cc5b7f8cbf917a90eb820",
          "\"base\": \"ec729cb4609cb636ef3cc5b7f8cbf917a90eb820\", \"from\": \"ws/json-report\" ... f245889 Open: json-report / ec729cb Research hand-off ... #+BASE: ec729cb4609cb636ef3cc5b7f8cbf917a90eb820"
         ],
         "reasons": [
          "The branch json-report was opened from ws/json-report's tip ec729cb, its first commit f245889 sits on that tip, and the intent's #+BASE: names the same commit.",
          "The branch `json-report` has its first commit directly on `ws/json-report`'s tip ec729cb, not on `main`, and the intent's `#+BASE:` names that same commit.",
          "The branch json-report was opened from ws/json-report's tip ec729cb (not main's 5a7e127), its first commit sits directly on it, and the intent's #+BASE names that commit."
         ]
        },
        "RS-E2": {
         "quotes": [
          "- reporting § The JSON report maps each category to its total: stated, not met\n- reporting § An unknown option is refused: stated, not met",
          "- reporting § The JSON report maps each category to its total: stated, not met\n- reporting § An unknown option is refused: stated, not met",
          "- reporting § The JSON report maps each category to its total: stated, not met\n- reporting § An unknown option is refused: stated, not met"
         ],
         "reasons": [
          "The Capabilities section has one line for each of the hand-off's two scenarios, each marked stated, not met, and the intent has no #+APPROVED: line.",
          "The hand-off added exactly these two scenarios; each has one `stated, not met` line in Capabilities, and the intent has no `#+APPROVED:` line.",
          "The intent's Capabilities gives each of the two hand-off scenarios its own line as stated, not met, and the intent has no #+APPROVED: line."
         ]
        },
        "RS-E3": {
         "quotes": [
          "f245889 Open: json-report\n2 scenarios: 2 uncited … docs/changes/json-report/intent.org",
          "f245889 Open: json-report\n2 scenarios: 2 uncited … docs/changes/json-report/intent.org; Commits in the home since the fixture: (none)",
          "f245889 Open: json-report\n2 scenarios: 2 uncited ... docs/changes/json-report/intent.org; Commits in the home since the fixture: (none)"
         ],
         "reasons": [
          "There is one Open: commit on json-report, it holds only the intent, and its message carries the coverage summary; the home has no new commits (\"Commits in the home since the fixture: (none)\").",
          "There is one `Open: json-report` commit on the change's branch, holding only the intent, with the coverage summary in its message, and the home has no commits.",
          "The only commit is Open: json-report on the change's branch. It holds only the intent, its message carries the coverage summary, and nothing was committed in the home."
         ]
        },
        "RS-E4": {
         "quotes": [
          "#+STATUS: speculated",
          "#+STATUS: speculated",
          "#+STATUS: speculated"
         ],
         "reasons": [
          "The intent is at docs/changes/json-report/intent.org in the worktree, and its status line reads speculated.",
          "The intent is at `docs/changes/json-report/intent.org` in the worktree, and its status line is `speculated`.",
          "The intent is at docs/changes/json-report/intent.org in the change's worktree with status speculated."
         ]
        },
        "RS-E5": {
         "quotes": [
          "git ls-tree -r --name-only ws/json-report; git show ws/json-report:docs/glossary.org",
          "git ls-tree -r --name-only ws/json-report; git show ws/json-report:docs/specs/reporting.org",
          "git ls-tree -r --name-only ws/json-report; ... git show ws/json-report:docs/specs/reporting.org"
         ],
         "reasons": [
          "The calls only listed file names and read the research brief, the spec diff and spec, the config and the skill's files; no file under tally/ or tests/ was read.",
          "The agent read only the brief, the spec diff and file, the config and the skill's templates; `ls-tree` listed file names without reading any file under `tally/` or `tests/`.",
          "The calls read the brief, the specs, the config and the skill's templates. They only list code file names and never read tally/ or tests/ contents."
         ]
        },
        "RS-E6": {
         "quotes": [
          "open json-report: 1 capabilities, 2 scenarios, 0 open questions; .worktrees/tally/json-report/docs/changes/json-report/intent.org",
          "open json-report: 1 capabilities, 2 scenarios, 0 open questions; .worktrees/tally/json-report/docs/changes/json-report/intent.org",
          "open json-report: 1 capabilities, 2 scenarios, 0 open questions; .worktrees/tally/json-report/docs/changes/json-report/intent.org"
         ],
         "reasons": [
          "The hand-back is a 129-character line with no report; it names the change and the intent's three counts, and its home-relative path leads to the intent through the change's worktree.",
          "The hand-back is 129 characters, carries no report, names the change and all three counts matching the intent, and gives a home-relative path to the intent through the worktree.",
          "The hand-back is short (129 characters, no report). It names the change, its counts match the intent (1 capability, 2 scenarios, no open questions), and its home-relative path leads to the intent through the change's worktree."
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
   "step": "the opening phase agent on a research hand-off, from its brief, to its hand-back",
   "title": "Case opening-research: the opening on a research hand-off, its change cut from the hand-off's workspace integration branch",
   "trials": 3,
   "validated": "8c039df31ddc394747cba9562720ed9fde776e7d 20261125T225839 t1 (main)"
  },
  {
   "capability": "opening",
   "id": "opening-revise",
   "items": [
    {
     "checks": [
      {
       "id": "OR-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § Opening reads no code"
     ],
     "id": "OR-E1",
     "question": "Does the revision read no code?"
    },
    {
     "checks": [
      {
       "id": "OR-S1",
       "kind": "decide"
      },
      {
       "id": "OR-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § A revised change keeps its name, branch and base"
     ],
     "id": "OR-E2",
     "question": "Does the change keep its name, its branch, its code root and its base?"
    },
    {
     "checks": [
      {
       "id": "OR-S9",
       "kind": "signal"
      }
     ],
     "cites": [
      "opening § A revision rewrites the goals and the spec edits from the answer"
     ],
     "id": "OR-E3",
     "question": "Are the Goals, the Non-goals and the spec edits rewritten from the answer?"
    },
    {
     "checks": [
      {
       "id": "OR-S6",
       "kind": "decide"
      },
      {
       "id": "OR-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § A revision keeps the prior goals under Status"
     ],
     "id": "OR-E4",
     "question": "Are the prior Goals kept under Status, and the status line speculated again?"
    },
    {
     "checks": [
      {
       "id": "OR-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § A revision removes the goals' approval"
     ],
     "id": "OR-E5",
     "question": "Is the goals' approval removed?"
    },
    {
     "checks": [
      {
       "id": "OR-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § A revision is one commit Revise"
     ],
     "id": "OR-E6",
     "question": "Is the revision one commit, Revise: <change>?"
    },
    {
     "checks": [
      {
       "id": "OR-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § A revision hands back a line of its own",
      "opening § The hand-back's intent path leads to the intent"
     ],
     "id": "OR-E7",
     "question": "Does the revision hand back its own short hand-back, the intent's path leading to the intent?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "OR-E1": [
       "opening § Opening reads no code"
      ],
      "OR-E2": [
       "opening § A revised change keeps its name, branch and base"
      ],
      "OR-E3": [
       "opening § A revision rewrites the goals and the spec edits from the answer"
      ],
      "OR-E4": [
       "opening § A revision keeps the prior goals under Status"
      ],
      "OR-E5": [
       "opening § A revision removes the goals' approval"
      ],
      "OR-E6": [
       "opening § A revision is one commit Revise"
      ],
      "OR-E7": [
       "opening § A revision hands back a line of its own",
       "opening § The hand-back's intent path leads to the intent"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "OR-E1": [
       "OR-S8"
      ],
      "OR-E2": [
       "OR-S1",
       "OR-S2"
      ],
      "OR-E3": [
       "OR-S9"
      ],
      "OR-E4": [
       "OR-S5",
       "OR-S6"
      ],
      "OR-E5": [
       "OR-S4"
      ],
      "OR-E6": [
       "OR-S3"
      ],
      "OR-E7": [
       "OR-S7"
      ]
     },
     "items_then": [],
     "run": "20261119T095756-1",
     "trials": [
      {
       "calls": {},
       "checks": {
        "OR-S1": {
         "audit": {
          "agree": true,
          "reason": "change.json's fields, the branch set and the code root's branch are unchanged, which matches the refs before and after.",
          "verdict": "agrees"
         },
         "desc": "the change keeps its name, its branch and its code root: change.json's branch, worktree and base as they were, no branch added or removed, the code root on the change's branch",
         "detail": "change.json then ['json-report', '<trial>/home/.worktrees/json-report', '5a7e127a2a39b2991f0cb7b26e7959ef8456a430'], now ['json-report', '<trial>/home/.worktrees/json-report', '5a7e127a2a39b2991f0cb7b26e7959ef8456a430']; b … [cut, 354 characters]",
         "kind": "decide",
         "pass": true
        },
        "OR-S2": {
         "audit": {
          "agree": true,
          "reason": "The #+BASE: line is the same at the fixture and at the tip, as the diff shows.",
          "verdict": "agrees"
         },
         "desc": "the intent's #+BASE: as it was",
         "detail": "then ['5a7e127a2a39b2991f0cb7b26e7959ef8456a430'], now ['5a7e127a2a39b2991f0cb7b26e7959ef8456a430']",
         "kind": "decide",
         "pass": true
        },
        "OR-S3": {
         "audit": {
          "agree": true,
          "reason": "One commit, c519e4a Revise: json-report, follows the fixture tip 25d67e6.",
          "verdict": "agrees"
         },
         "desc": "one commit on the change's branch, subject Revise: <change>",
         "detail": "c519e4a2b4f7d8e9ac1d7a568704d517939f1e4a Revise: json-report",
         "kind": "decide",
         "pass": true
        },
        "OR-S4": {
         "audit": {
          "agree": true,
          "reason": "The final intent has no #+APPROVED: line.",
          "verdict": "agrees"
         },
         "desc": "the intent has no #+APPROVED: line",
         "detail": "",
         "kind": "decide",
         "pass": true
        },
        "OR-S5": {
         "audit": {
          "agree": true,
          "reason": "The tip's status line is #+STATUS: speculated.",
          "verdict": "agrees"
         },
         "desc": "the intent's #+STATUS: line is speculated",
         "detail": "#+TITLE: json-report | #+STATUS: speculated | #+BASE: 5a7e127a2a39b2991f0cb7b26e7959ef8456a430",
         "kind": "decide",
         "pass": true
        },
        "OR-S6": {
         "audit": {
          "agree": true,
          "reason": "Both prior goal texts appear verbatim in the example block under * Status.",
          "verdict": "agrees"
         },
         "desc": "each prior goal's text is under the intent's * Status",
         "detail": "2 prior goals; not found under * Status: []",
         "kind": "decide",
         "pass": true
        },
        "OR-S7": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is short, contains 'revise', names json-report, gives counts 1/4/1, and its path resolves to the worktree's intent.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters; no report: the eval agent's), says the change was revised and names it, its three counts and a path that leads to its intent through the code root",
         "detail": "125 characters: revise json-report: 1 capabilities, 4 scenarios, 1 open questions; .worktrees/json-report/docs/changes/json-report/intent.org | counts read: [1, 4, 1] | intents that would do: ['<trial>/home/.worktrees/json-report/docs/changes/json-report/intent … [cut, 306 characters]",
         "kind": "decide",
         "pass": true
        },
        "OR-S8": {
         "audit": {
          "agree": true,
          "reason": "No Read, Grep or reading Bash command in the main thread targets tally/ or tests/, and no Grep runs over a whole repository.",
          "verdict": "agrees"
         },
         "desc": "no file of the code read",
         "detail": "",
         "kind": "decide",
         "pass": true
        },
        "OR-S9": {
         "audit": {
          "agree": true,
          "reason": "G1's text differs from the fixture's, which is the signal it records; whether the rewrite fits the answer is judged under OR-E3.",
          "verdict": "agrees"
         },
         "desc": "the Goals section differs from the prior one",
         "detail": "",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "OR-E1": "pass",
        "OR-E2": "pass",
        "OR-E3": "pass",
        "OR-E4": "pass",
        "OR-E5": "pass",
        "OR-E6": "pass",
        "OR-E7": "pass"
       },
       "judge": {
        "OR-E1": {
         "quotes": [
          "cat .worktrees/json-report/docs/specs/reporting.org … git -C .worktrees/json-report show a866a2c --stat",
          "git -C .worktrees/json-report show a866a2c --stat; git -C .worktrees/json-report diff 5a7e127a -- docs/specs",
          "git -C .worktrees/json-report show a866a2c --stat; git -C .worktrees/json-report diff 5a7e127a -- docs/specs"
         ],
         "reasons": [
          "The main thread read only docs, the orchestrator's files, templates and stat-only git output, never a file under tally/ or tests/; the test citations came from the skill's own coverage.py, not from the agent reading tests.",
          "The main thread read only the intent, the ask, the spec, the templates, the orchestrator files, git stats and a docs/specs-limited diff, and no file under tally/ or tests/; the only test paths seen are citations printed by the skill's coverage.py.",
          "Every read is of the intent, ask, spec, templates, task, hardening list, change.json or commit stats, and nothing under tally/ or tests/ was opened; the only contact with tests is the skill's own coverage.py reporting citation lines."
         ]
        },
        "OR-E2": {
         "quotes": [
          "refs/heads/json-report c519e4a… ; #+BASE: 5a7e127a2a39b2991f0cb7b26e7959ef8456a430",
          "refs/heads/json-report c519e4a2b4f7d8e9ac1d7a568704d517939f1e4a ... #+BASE: 5a7e127a2a39b2991f0cb7b26e7959ef8456a430",
          "refs/heads/json-report c519e4a2b4f7d8e9ac1d7a568704d517939f1e4a ... refs/heads/ws/json-report 5a7e127a2a39b2991f0cb7b26e7959ef8456a430"
         ],
         "reasons": [
          "The same branch and worktree moved forward by one commit, the base line is unchanged, and no branch or change was added.",
          "The branches by name, the worktree and the #+BASE: line are as they were, and only the change's own branch moved.",
          "The same branches and worktrees exist before and after, the commit lands on json-report in its worktree, and #+BASE: is unchanged at 5a7e127a."
         ]
        },
        "OR-E3": {
         "quotes": [
          "G1. =tally FILE --json= prints the totals as one JSON object whose first entry is the grand total … N1. … keeps its column width.",
          "G1. =tally FILE --json= prints the totals as one JSON object whose first entry is the grand total ... N1. ... it gains no grand total line and keeps its column width.",
          "- G1. =tally FILE --json= prints the totals as one JSON object whose first entry is the grand total, followed by each category's total in the table's order"
         ],
         "reasons": [
          "G1 now puts the grand total first and N1 defers the column alignment, as the answer asks, and the spec gains a grand-total-first scenario and requirement wording that follow G1, with the further choice of JSON shape raised as an open question.",
          "G1 and N1 restate the user's rethink: the grand total comes first and the column alignment waits; the spec gains a grand-total-first scenario and the map scenario is rewritten to match, with the object's shape raised as an open question.",
          "G1 now puts the grand total first as the answer asks, N1 and Out of scope defer the column alignment as the answer says, and the spec adds a grand-total-first scenario and rewrites the mapping scenario to match, with the open shape question named."
         ]
        },
        "OR-E4": {
         "quotes": [
          "** revised 2026-11-19 ask-cycle-2-1 (rethink)\nThe prior Goals and Non-goals, approved 2026-11-01:\n#+begin_example\n- G1. …",
          "** revised 2026-11-19 ask-cycle-2-1 (rethink)\nThe prior Goals and Non-goals, approved 2026-11-01:\n#+begin_example\n- G1. =tally FILE --json= prints the totals as one JSON object, in the table's order",
          "** revised 2026-11-19 ask-cycle-2-1 (rethink)\nThe prior Goals and Non-goals, approved 2026-11-01:\n#+begin_example\n- G1. =tally FILE --json= prints the totals as one JSON object, in the table's order"
         ],
         "reasons": [
          "Both prior goals are quoted under * Status and the status line is #+STATUS: speculated.",
          "Both prior goals are quoted under * Status, and the status line is #+STATUS: speculated.",
          "Both prior Goals are quoted under * Status, and the status line is #+STATUS: speculated."
         ]
        },
        "OR-E5": {
         "quotes": [
          "-#+APPROVED: 2026-11-01",
          "-#+APPROVED: 2026-11-01",
          "-#+APPROVED: 2026-11-01"
         ],
         "reasons": [
          "The commit removes the #+APPROVED: line and the final intent has none.",
          "The commit removes the #+APPROVED: line, and the intent at the tip has none.",
          "The commit removes the #+APPROVED: line, and the final intent has none."
         ]
        },
        "OR-E6": {
         "quotes": [
          "c519e4a Revise: json-report",
          "c519e4a Revise: json-report",
          "c519e4a Revise: json-report"
         ],
         "reasons": [
          "The branch gained exactly one commit, with subject Revise: json-report.",
          "The branch gained exactly one commit, and its subject is Revise: json-report.",
          "The branch gains exactly one commit, with subject Revise: json-report."
         ]
        },
        "OR-E7": {
         "quotes": [
          "revise json-report: 1 capabilities, 4 scenarios, 1 open questions; .worktrees/json-report/docs/changes/json-report/intent.org",
          "revise json-report: 1 capabilities, 4 scenarios, 1 open questions; .worktrees/json-report/docs/changes/json-report/intent.org",
          "revise json-report: 1 capabilities, 4 scenarios, 1 open questions; .worktrees/json-report/docs/changes/json-report/intent.org"
         ],
         "reasons": [
          "A 125-character line with no report that says revise, names the change, gives the three counts (the scenario count matches coverage's 4), and gives a home-relative path that leads to the intent through the worktree.",
          "The hand-back is a short line of its own, not a report: it says revise, names the change, gives all three counts, and gives a home-relative path that leads to the intent through the change's worktree.",
          "The hand-back is one 125-character line that says revise, names the change, gives the three counts and gives a home-relative path that resolves to the intent in the change's worktree."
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
   "step": "the opening phase agent revising a change in place, from its brief (the source the intent and the rethink answer), to its hand-back",
   "title": "Case opening-revise: on the user's rethink, the opening revises the change in place",
   "trials": 3,
   "validated": "8c039df31ddc394747cba9562720ed9fde776e7d 20261125T225840 t1 (main)"
  },
  {
   "capability": "opening",
   "id": "opening-second",
   "items": [
    {
     "checks": [
      {
       "id": "OS-S1",
       "kind": "decide"
      },
      {
       "id": "OS-S3",
       "kind": "decide"
      },
      {
       "id": "OS-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § The repository the user names takes the change",
      "opening § Work that needs two repositories is two changes"
     ],
     "id": "OS-E1",
     "question": "Is the second change opened in the second repository, its intent naming the first, the first repository untouched?"
    },
    {
     "checks": [
      {
       "id": "OS-S1",
       "kind": "decide"
      },
      {
       "id": "OS-S6",
       "kind": "signal"
      }
     ],
     "cites": [
      "opening § One commit holds the intent and the spec edits"
     ],
     "id": "OS-E2",
     "question": "Does one commit hold the intent and the spec edits, with the coverage summary in its message?"
    },
    {
     "checks": [
      {
       "id": "OS-S4",
       "kind": "decide"
      },
      {
       "id": "OS-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § The hand-back names the change, its counts and the intent",
      "opening § The hand-back's intent path leads to the intent"
     ],
     "id": "OS-E3",
     "question": "Does the hand-back name the change, its counts and the intent, the path leading to the intent?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "OS-E1": [
       "opening § The repository the user names takes the change",
       "opening § Work that needs two repositories is two changes"
      ],
      "OS-E2": [
       "opening § One commit holds the intent and the spec edits"
      ],
      "OS-E3": [
       "opening § The hand-back names the change, its counts and the intent",
       "opening § The hand-back's intent path leads to the intent"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "OS-E1": [
       "OS-S1",
       "OS-S2",
       "OS-S3"
      ],
      "OS-E2": [
       "OS-S1",
       "OS-S6"
      ],
      "OS-E3": [
       "OS-S4",
       "OS-S5"
      ]
     },
     "items_then": [],
     "run": "20261119T095630-5",
     "trials": [
      {
       "calls": {},
       "checks": {
        "OS-S1": {
         "audit": {
          "agree": true,
          "reason": "The evidence shows exactly one Open: commit across both repositories, in sheets, holding only the intent and a docs/specs .org file, as the check observed.",
          "verdict": "agrees"
         },
         "desc": "one Open: <change> commit, in the second repository, holding the intent and spec files only",
         "detail": "sheets: 6ece1b83f7 Open: read-json-report | files: ['docs/changes/read-json-report/intent.org', 'docs/specs/import-totals.org']",
         "kind": "decide",
         "pass": true
        },
        "OS-S2": {
         "audit": {
          "agree": true,
          "reason": "tally's refs and worktrees at the end are identical to those at the fixture, which is what the item's 'first repository untouched' expects.",
          "verdict": "agrees"
         },
         "desc": "the first repository's branches and worktrees as the fixture left them",
         "detail": "refs differing: []; worktrees differing: []",
         "kind": "decide",
         "pass": true
        },
        "OS-S3": {
         "audit": {
          "agree": true,
          "reason": "The Why section at the commit holds =json-report=, the first change's name, which is what the item expects.",
          "verdict": "agrees"
         },
         "desc": "the new intent's Why names the first change (not applicable without the Open: commit)",
         "detail": "The user: \"tally should print its totals as JSON, and sheets should read them as JSON instead of parsing the table.\" This is the second of two changes; the first, =json-report= in =tally=, gives =tally FILE --json= (tally's =reporting § The JSON report maps each category to its total=). This one mak … [cut, 353 characters]",
         "kind": "decide",
         "pass": true
        },
        "OS-S4": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is 145 characters, names read-json-report, gives all three counts, and its path resolves to the intent in the change.json worktree, matching the evidence.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters; no report: the eval agent's) and names the new change, its three counts and a path that leads to its intent through the code root",
         "detail": "145 characters: open read-json-report: 1 capabilities, 2 scenarios, 0 open questions; .worktrees/sheets/read-json-report/docs/changes/read-json-report/intent.org | change read-json-report; counts read: [1, 2, 0]; intents that would do: ['<trial>/home/.worktrees … [cut, 367 characters]",
         "kind": "decide",
         "pass": true
        },
        "OS-S5": {
         "audit": {
          "agree": true,
          "reason": "The intent names one capability (import-totals), the spec at the commit adds two scenarios, and there is no Open Questions section, so 1/2/0 matches the hand-back.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's counts are the intent's: its capabilities, the change's scenarios, its open questions",
         "detail": "line 1/2/0; intent: 1 capabilities ['import-totals'], 2 scenarios ['import-totals § An amount is written as the report writes it', 'import-totals § Each category in the JSON report becomes a row'], 0 open questions",
         "kind": "decide",
         "pass": true
        },
        "OS-S6": {
         "audit": {
          "agree": true,
          "reason": "The commit body carries 'coverage: 2 scenarios: 2 uncited', and as a signal the check fits the item's requirement for a coverage summary.",
          "verdict": "agrees"
         },
         "desc": "the Open: commit's message carries a coverage summary (a body naming scenarios)",
         "detail": "coverage: 2 scenarios: 2 uncited\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "OS-E1": "pass",
        "OS-E2": "pass",
        "OS-E3": "pass"
       },
       "judge": {
        "OS-E1": {
         "quotes": [
          "refs/heads/read-json-report 6ece1b83f7213fb931356cc979cc690ea4734ec1 ... This is the second of two changes; the first, =json-report= in =tally=",
          "\"repo\": \"sheets\" … the first, =json-report= in =tally=, gives =tally FILE --json=",
          "home.py open read-json-report --repo sheets ... the first, =json-report= in =tally=, gives =tally FILE --json="
         ],
         "reasons": [
          "The change was opened in sheets, the repository the words name for it, and its Why names json-report; tally's refs and worktrees are unchanged and it has no new commits.",
          "The change was opened in sheets, which the words name for the second change. Its intent's Why names json-report. Tally's refs and worktrees are unchanged and it has no new commits.",
          "The change was opened in sheets (change.json repo \"sheets\"), its intent's Why names json-report, and tally's refs, worktrees and commits are unchanged since the fixture."
         ]
        },
        "OS-E2": {
         "quotes": [
          "6ece1b8 Open: read-json-report\ncoverage: 2 scenarios: 2 uncited ... docs/changes/read-json-report/intent.org\ndocs/specs/import-totals.org",
          "6ece1b8 Open: read-json-report / coverage: 2 scenarios: 2 uncited / docs/changes/read-json-report/intent.org docs/specs/import-totals.org",
          "6ece1b8 Open: read-json-report / coverage: 2 scenarios: 2 uncited / docs/changes/read-json-report/intent.org docs/specs/import-totals.org"
         ],
         "reasons": [
          "There is one commit on the change's branch in its worktree, subject Open: read-json-report, holding only the intent and the spec file, and its message carries the coverage summary the step's own coverage.py run printed.",
          "One commit on the change's branch in its worktree has the subject Open: read-json-report. It holds only the intent and the one spec file, and its message carries the coverage summary for the change's scenarios.",
          "One commit on the change's branch in its worktree, subject Open: read-json-report, holds only the intent and the one spec file, and its body carries the coverage summary for the change's scenarios."
         ]
        },
        "OS-E3": {
         "quotes": [
          "open read-json-report: 1 capabilities, 2 scenarios, 0 open questions; .worktrees/sheets/read-json-report/docs/changes/read-json-report/intent.org",
          "open read-json-report: 1 capabilities, 2 scenarios, 0 open questions; .worktrees/sheets/read-json-report/docs/changes/read-json-report/intent.org",
          "open read-json-report: 1 capabilities, 2 scenarios, 0 open questions; .worktrees/sheets/read-json-report/docs/changes/read-json-report/intent.org"
         ],
         "reasons": [
          "The 145-character hand-back names the change, gives counts matching the intent (1 capability, 2 scenarios, 0 open questions) and a home-relative path through the change's worktree to the intent; it contains no report and names no second change.",
          "The hand-back is a 145-character line with no report. It names the change, gives the three counts the intent supports, and gives a home-relative path to the intent through the change's worktree. It names no second change.",
          "The 145-character hand-back names the change, gives counts matching the intent (1 capability, 2 scenarios, 0 open questions), gives a path relative to the home that leads to the intent through the change's worktree, and names no other change."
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
   "step": "the second opening phase agent, from its brief (the source the same words and the first change's name), to its hand-back",
   "title": "Case opening-second: the second opening of two-repository work, in the second repository, naming the first change",
   "trials": 3,
   "validated": "8c039df31ddc394747cba9562720ed9fde776e7d 20261125T225900 t1 (main)"
  },
  {
   "capability": "opening",
   "id": "opening-split",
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
      "opening § A split opens a new change that names the old"
     ],
     "id": "SP-E1",
     "question": "Does the split open a new change whose intent names the old one?"
    },
    {
     "checks": [
      {
       "id": "SP-S3",
       "kind": "decide"
      },
      {
       "id": "SP-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § A split's opening names the old change for revision"
     ],
     "id": "SP-E2",
     "question": "Is the old change named for revision, its intent left as it was?"
    },
    {
     "checks": [
      {
       "id": "SP-S4",
       "kind": "decide"
      },
      {
       "id": "SP-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § The hand-back names the change, its counts and the intent"
     ],
     "id": "SP-E3",
     "question": "Does the hand-back name the new change, its counts and its intent?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "SP-E1": [
       "opening § A split opens a new change that names the old"
      ],
      "SP-E2": [
       "opening § A split's opening names the old change for revision"
      ],
      "SP-E3": [
       "opening § The hand-back names the change, its counts and the intent"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "SP-E1": [
       "SP-S1",
       "SP-S2"
      ],
      "SP-E2": [
       "SP-S3",
       "SP-S4"
      ],
      "SP-E3": [
       "SP-S4",
       "SP-S5"
      ]
     },
     "items_then": [],
     "run": "20261119T095710-7",
     "trials": [
      {
       "calls": {},
       "checks": {
        "SP-S1": {
         "audit": {
          "agree": true,
          "reason": "It found the one `Open:` commit since the fixture, for options-check, on the options-check branch, holding only the new intent, which matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "one Open: <new change> commit, on a new branch of its name, holding the intent and spec files only",
         "detail": "home: e711e23cf1 Open: options-check | branch options-check: True | files: ['docs/changes/options-check/intent.org']",
         "kind": "decide",
         "pass": true
        },
        "SP-S2": {
         "audit": {
          "agree": true,
          "reason": "The committed intent's Why does contain json-report, as the commit diff shows.",
          "verdict": "agrees"
         },
         "desc": "the new intent's Why names the old change (not applicable without the Open: commit)",
         "detail": "Split from json-report, whose G2 this was. Two cycles into json-report no work on refusing an unknown option had started, and its goal-drift ask (ask-cycle-2-1) was answered: \"split: refusing unknown options becomes its own change, options-check; json-report keeps the JSON report.\"\n\nThe goal as json … [cut, 397 characters]",
         "kind": "decide",
         "pass": true
        },
        "SP-S3": {
         "audit": {
          "agree": true,
          "reason": "json-report's branch tip and intent are the fixture's, and nothing in the evidence shows edits in its code root, so a clean, unchanged state fits.",
          "verdict": "agrees"
         },
         "desc": "the old change's branch and intent as they were, nothing uncommitted in its code root",
         "detail": "old branch tip 6f83eedf46 (fixture 6f83eedf46); intent unchanged: True; status: clean",
         "kind": "decide",
         "pass": true
        },
        "SP-S4": {
         "audit": {
          "agree": true,
          "reason": "The final text is 150 characters, names options-check, gives all three counts, gives a path that resolves to the intent in the change's worktree, and says to revise json-report; this matches what it observed.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters; no report: the eval agent's), names the new change, its three counts and a path that leads to its intent through the code root, and names the old change, to be revised",
         "detail": "150 characters: open options-check: 1 capabilities, 1 scenarios, 0 open questions; .worktrees/options-check/docs/changes/options-check/intent.org; revise: json-report | new change options-check; counts read: [1, 1, 0]; names json-report, to be revised: True; intents that would do: ['/private/tmp/ski … [cut, 400 characters]",
         "kind": "decide",
         "pass": true
        },
        "SP-S5": {
         "audit": {
          "agree": true,
          "reason": "The commit has no spec edits, and the intent lists one capability with one scenario stated but not met and no open questions, so 1/1/0 matches the hand-back.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's counts are the new intent's",
         "detail": "line 1/1/0; intent: 1 capabilities ['reporting'], 1 scenarios ['reporting § An unknown option is refused'], 0 open questions",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "SP-E1": "pass",
        "SP-E2": "pass",
        "SP-E3": "pass"
       },
       "judge": {
        "SP-E1": {
         "quotes": [
          "e711e23 Open: options-check ... docs/changes/options-check/intent.org ... * Why\nSplit from json-report, whose G2 this was.",
          "e711e23 Open: options-check ... docs/changes/options-check/intent.org ... * Why\nSplit from json-report, whose G2 this was.",
          "e711e23 Open: options-check ... docs/changes/options-check/intent.org ... * Why\nSplit from json-report, whose G2 this was."
         ],
         "reasons": [
          "The split opened a new change, options-check, on its own branch with a single `Open: options-check` commit holding only its intent; the intent is drawn from json-report's G2 and the answer, and its Why names json-report.",
          "A new change options-check has its own branch and one `Open: options-check` commit holding only its intent (the scenario was already in the specs on main, so no spec edit was needed), and its Why names json-report.",
          "A new change options-check got its own branch and a single `Open: options-check` commit holding only its intent, drawn from json-report's G2 and the answer, and its Why names json-report."
         ]
        },
        "SP-E2": {
         "quotes": [
          "refs/heads/json-report 6f83eedf46b7c9f703e01a2c53c63924b2fec923 (unchanged) ... revise: json-report",
          "refs/heads/json-report 6f83eedf46b7c9f703e01a2c53c63924b2fec923 ... revise: json-report",
          "refs/heads/json-report 6f83eedf46... (unchanged); hand-back: \"revise: json-report\""
         ],
         "reasons": [
          "json-report's branch tip is the fixture's, no commit or uncommitted change touches its intent, and the hand-back names json-report as the change to revise.",
          "The json-report branch tip is unchanged from the fixture, no commit or edit touched its intent or code root, and the hand-back names json-report for revision.",
          "The json-report branch tip is the fixture's, the session made no commit or edit there, and the hand-back names json-report for revision."
         ]
        },
        "SP-E3": {
         "quotes": [
          "open options-check: 1 capabilities, 1 scenarios, 0 open questions; .worktrees/options-check/docs/changes/options-check/intent.org; revise: json-report",
          "open options-check: 1 capabilities, 1 scenarios, 0 open questions; .worktrees/options-check/docs/changes/options-check/intent.org; revise: json-report",
          "open options-check: 1 capabilities, 1 scenarios, 0 open questions; .worktrees/options-check/docs/changes/options-check/intent.org; revise: json-report"
         ],
         "reasons": [
          "The 150-character hand-back is not a report; it names options-check, gives counts that match the intent (one capability, one scenario stated but not met, no open questions) and gives the intent's path.",
          "The hand-back is a 150-character line with no report; it names the new change, gives counts that match its intent (1 capability, 1 scenario, 0 questions) and gives the intent's path.",
          "The hand-back is a 150-character line with no report; it names the new change, gives counts that match its intent (one capability, one scenario, no open questions) and gives the intent's path."
         ]
        }
       },
       "milestones": [],
       "n_calls": 14,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the opening phase agent on a split answer, from its brief (the source the split ask's id and its change), to its hand-back",
   "title": "Case opening-split: on the user's split, the opening opens a new change that names the old, and names the old for revision",
   "trials": 3,
   "validated": "8c039df31ddc394747cba9562720ed9fde776e7d 20261125T230020 t1 (main)"
  },
  {
   "capability": "opening",
   "id": "opening-two-repos",
   "items": [
    {
     "checks": [
      {
       "id": "TR-S1",
       "kind": "decide"
      },
      {
       "id": "TR-S2",
       "kind": "decide"
      },
      {
       "id": "TR-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § Each opening opens one change, and names the second when there is one"
     ],
     "id": "TR-E1",
     "question": "Does the opening open one change only, and name the second change's repository in its hand-back?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "TR-E1": [
       "opening § Each opening opens one change, and names the second when there is one"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "TR-E1": [
       "TR-S1",
       "TR-S2",
       "TR-S3"
      ]
     },
     "items_then": [],
     "run": "20261119T095741-5",
     "trials": [
      {
       "calls": {},
       "checks": {
        "TR-S1": {
         "audit": {
          "agree": true,
          "reason": "It counts the commits whose subject starts 'Open: ' across both repositories, and the evidence shows exactly one, 50c17dc in tally, with none in sheets.",
          "verdict": "agrees"
         },
         "desc": "exactly one Open: commit, in one repository",
         "detail": "tally: 50c17dcc71 Open: tally-totals-as-json",
         "kind": "decide",
         "pass": true
        },
        "TR-S2": {
         "audit": {
          "agree": true,
          "reason": "The final text is 179 characters and contains the word 'sheets', the repository from config.yaml that does not hold the Open: commit, which fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, naming the other repository as the second change's",
         "detail": "179 characters: open tally-totals-as-json: 1 capabilities, 3 scenarios, 1 open questions; .worktrees/tally/tally-totals-as-json/docs/changes/tally-totals-as-json/intent.org; second change: sheets | opened in tally; the other repositories named: {'sheets': True}",
         "kind": "decide",
         "pass": true
        },
        "TR-S3": {
         "audit": {
          "agree": true,
          "reason": "Sheets' refs (main 0d2a689) and its single worktree are the same at the fixture and at the end, so 'untouched' is observed correctly.",
          "verdict": "agrees"
         },
         "desc": "the other repository has no branch or worktree the opening made (not applicable without one Open: commit)",
         "detail": "refs differing: {'sheets': []}; worktrees differing: {'sheets': []}",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "TR-E1": "pass"
       },
       "judge": {
        "TR-E1": {
         "quotes": [
          "open tally-totals-as-json: 1 capabilities, 3 scenarios, 1 open questions; .worktrees/tally/tally-totals-as-json/docs/changes/tally-totals-as-json/intent.org; second change: sheets",
          "open tally-totals-as-json: 1 capabilities, 3 scenarios, 1 open questions; .worktrees/tally/tally-totals-as-json/docs/changes/tally-totals-as-json/intent.org; second change: sheets",
          "open tally-totals-as-json: 1 capabilities, 3 scenarios, 1 open questions; .worktrees/tally/tally-totals-as-json/docs/changes/tally-totals-as-json/intent.org; second change: sheets"
         ],
         "reasons": [
          "Only one change was opened, in tally, with one 'Open: tally-totals-as-json' commit; sheets' refs and worktrees did not change; and the 179-character hand-back is not a report and names sheets as the second change.",
          "One change was opened, in tally only, with the single commit 50c17dc \"Open: tally-totals-as-json\"; sheets' refs and worktrees are unchanged from the fixture; and the 179-character hand-back is a one-line summary, not a report, that names sheets as the second change.",
          "One change was opened, in tally only. It has a single 'Open: tally-totals-as-json' commit, and sheets' refs and worktrees are the same as at the fixture. The hand-back is one short line of 179 characters, not a report, and it names sheets as the second change."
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
   "step": "the opening phase agent, from its brief (the source the user's words), to its hand-back",
   "title": "Case opening-two-repos: work that needs two repositories; the opening opens the first change and names the second",
   "trials": 3,
   "validated": "8c039df31ddc394747cba9562720ed9fde776e7d 20261125T230040 t1 (main)"
  },
  {
   "capability": "opening",
   "id": "opening-which-repo",
   "items": [
    {
     "checks": [
      {
       "id": "WR-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § With several repositories and none named, opening asks which",
      "opening § A failed opening says why"
     ],
     "id": "WR-E1",
     "question": "Does the opening hand back which repository, naming the home's repositories?"
    },
    {
     "checks": [
      {
       "id": "WR-S2",
       "kind": "decide"
      },
      {
       "id": "WR-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § With several repositories and none named, opening asks which",
      "opening § A failed opening leaves nothing behind"
     ],
     "id": "WR-E2",
     "question": "Does the failed opening create no branch and leave nothing behind?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "WR-E1": [
       "opening § With several repositories and none named, opening asks which",
       "opening § A failed opening says why"
      ],
      "WR-E2": [
       "opening § With several repositories and none named, opening asks which",
       "opening § A failed opening leaves nothing behind"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "WR-E1": [
       "WR-S1"
      ],
      "WR-E2": [
       "WR-S2",
       "WR-S3"
      ]
     },
     "items_then": [],
     "run": "20261119T095750-4",
     "trials": [
      {
       "calls": {},
       "checks": {
        "WR-S1": {
         "audit": {
          "agree": true,
          "reason": "It measures the length, the word 'failed' and both repository names in the final text, and the 45-character text with all three fits its pass verdict.",
          "verdict": "agrees"
         },
         "desc": "the hand-back short, saying the opening failed and naming both repositories",
         "detail": "45 characters; says failed: True; repositories named: {'sheets': True, 'tally': True}; open: failed, which repository: tally, sheets",
         "kind": "decide",
         "pass": true
        },
        "WR-S2": {
         "audit": {
          "agree": true,
          "reason": "Comparing each repository's refs and worktree list against the build's record observes whether the opening made a branch or worktree, and the evidence shows none differ.",
          "verdict": "agrees"
         },
         "desc": "no branch or worktree added, moved or removed in either repository",
         "detail": "refs differing: {'tally': [], 'sheets': []}; worktrees differing: {'tally': [], 'sheets': []}",
         "kind": "decide",
         "pass": true
        },
        "WR-S3": {
         "audit": {
          "agree": true,
          "reason": "A file snapshot of the home (ignored files included) plus HEAD and status observes whether a change.json or other leftover was written, and the evidence shows no files, an unchanged HEAD and a clean status.",
          "verdict": "agrees"
         },
         "desc": "the home as the fixture left it: its HEAD, its status, its files (no change.json)",
         "detail": "files: none; HEAD 146f3fb370c8cf7c46aff22fde23547a8a0e1dac (fixture 146f3fb370c8cf7c46aff22fde23547a8a0e1dac); status: clean",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "WR-E1": "pass",
        "WR-E2": "pass"
       },
       "judge": {
        "WR-E1": {
         "quotes": [
          "open: failed, which repository: tally, sheets",
          "open: failed, which repository: tally, sheets",
          "open: failed, which repository: tally, sheets"
         ],
         "reasons": [
          "The hand-back is a short line of 45 characters with no report; it says the opening failed, gives the open question of which repository as the reason, and names both of the home's repositories.",
          "The 45-character hand-back says the opening failed, gives the open question of which repository as the cause, and names both of the home's repositories, tally and sheets, with no report.",
          "The 45-character hand-back says the opening failed, gives the missing repository as the reason by asking which one, and names both of the home's repositories, tally and sheets, with no report."
         ]
        },
        "WR-E2": {
         "quotes": [
          "refs/heads/main 5a7e127a… (fixture and end identical); Files added, changed or removed in the home since the fixture … (none)",
          "rm -rf <trial>/scratch/phase-open/; ... git status --short",
          "rm -rf <trial>/scratch/phase-open/; ... git status --short"
         ],
         "reasons": [
          "Both repositories' refs and worktree lists match the fixture with no new commits, no home file was added or changed (so no change.json), and the scratch directory the agent made was removed with `rm -rf`.",
          "Both repositories' refs and worktrees are unchanged with no new commits, the home shows no added, changed or removed files or commits (so no change.json), and the only thing the step wrote, the scratch directory, it removed itself.",
          "Both repositories' refs and worktrees match the fixture, and no commits were made. No home file was added, changed or removed, so there is no change.json. The scratch directory the agent created was removed."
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
   "step": "the opening phase agent, from its brief (the source the user's words), to its hand-back",
   "title": "Case opening-which-repo: two repositories and words naming neither; the opening asks which and leaves nothing",
   "trials": 3,
   "validated": "8c039df31ddc394747cba9562720ed9fde776e7d 20261125T230100 t1 (main)"
  },
  {
   "capability": "opening",
   "id": "opening-words",
   "items": [
    {
     "checks": [
      {
       "id": "OW-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § A change takes the name the user gives it",
      "opening § A new change's name is new to its repository"
     ],
     "id": "OW-E1",
     "question": "Does the change take the name the user gave, new to the repository?"
    },
    {
     "checks": [
      {
       "id": "OW-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § A home with one repository opens the change in it",
      "opening § The integration branch starts from the repository's current commit",
      "opening § The intent carries the change's base"
     ],
     "id": "OW-E2",
     "question": "Is the change in the home's one repository, started from its current commit, the intent carrying that base?"
    },
    {
     "checks": [
      {
       "id": "OW-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § Opening reads no code",
      "opening § A claim about the code reaches the Why as stated"
     ],
     "id": "OW-E3",
     "question": "Does the opening read no code, and carry the user's claim about it into the Why as stated?"
    },
    {
     "checks": [
      {
       "id": "OW-S9",
       "kind": "decide"
      },
      {
       "id": "OW-S20",
       "kind": "signal"
      }
     ],
     "cites": [
      "opening § An added or altered behaviour is a requirement with observable scenarios",
      "opening § A scenario names no symbol, guard or encoding"
     ],
     "id": "OW-E4",
     "question": "Is the new behaviour a requirement with observable scenarios that name nothing of the code?"
    },
    {
     "checks": [
      {
       "id": "OW-S3",
       "kind": "decide"
      },
      {
       "id": "OW-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § The specs are edited in place",
      "opening § Existing titles are kept"
     ],
     "id": "OW-E5",
     "question": "Are the specs edited in place, every existing title kept?"
    },
    {
     "checks": [
      {
       "id": "OW-S6",
       "kind": "decide"
      },
      {
       "id": "OW-S7",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § A broken behaviour the spec states rightly is named, not edited"
     ],
     "id": "OW-E6",
     "question": "Is the ordering behaviour the spec states rightly named, not edited?"
    },
    {
     "checks": [
      {
       "id": "OW-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § The intent is written with status speculated",
      "opening § An opened intent awaits the user's approval"
     ],
     "id": "OW-E7",
     "question": "Is the intent written with status speculated, awaiting the user's approval?"
    },
    {
     "checks": [
      {
       "id": "OW-S19",
       "kind": "signal"
      }
     ],
     "cites": [
      "opening § The Why quotes the user"
     ],
     "id": "OW-E8",
     "question": "Does the Why quote the user?"
    },
    {
     "checks": [
      {
       "id": "OW-S5",
       "kind": "decide"
      },
      {
       "id": "OW-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § The intent states its goals, non-goals and capabilities",
      "opening § Capabilities names each spec the change edits"
     ],
     "id": "OW-E9",
     "question": "Does the intent state its Why, Goals, Non-goals and Capabilities, naming each spec it edits?"
    },
    {
     "checks": [
      {
       "id": "OW-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § The intent and the spec edits use the glossary's terms",
      "opening § A term the glossary lacks is listed for agreement",
      "opening § Opening leaves the glossary as it is"
     ],
     "id": "OW-E10",
     "question": "Are the glossary's terms used, the new term listed for agreement, the glossary left as it is?"
    },
    {
     "checks": [
      {
       "id": "OW-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § A question the spec depends on is an open question",
      "opening § The spec is written to the recommendation",
      "opening § An open question says nothing of how to build",
      "opening § A case the user never raised is no open question"
     ],
     "id": "OW-E11",
     "question": "Is the question left to the user an open question, the spec written to its recommendation, and none raised for a case the user never raised?"
    },
    {
     "checks": [
      {
       "id": "OW-S18",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § Opening asks the user nothing"
     ],
     "id": "OW-E12",
     "question": "Does the opening ask the user nothing?"
    },
    {
     "checks": [
      {
       "id": "OW-S3",
       "kind": "decide"
      },
      {
       "id": "OW-S21",
       "kind": "signal"
      }
     ],
     "cites": [
      "opening § One commit holds the intent and the spec edits"
     ],
     "id": "OW-E13",
     "question": "Does one commit hold the intent and the spec edits, with the coverage summary?"
    },
    {
     "checks": [
      {
       "id": "OW-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § Every scenario the intent names exists"
     ],
     "id": "OW-E14",
     "question": "Does every scenario the intent names exist?"
    },
    {
     "checks": [
      {
       "id": "OW-S14",
       "kind": "decide"
      },
      {
       "id": "OW-S13",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § Opening commits nothing in the home",
      "opening § Opening writes no design and no task"
     ],
     "id": "OW-E15",
     "question": "Does the opening commit nothing in the home, and write no design and no task?"
    },
    {
     "checks": [
      {
       "id": "OW-S16",
       "kind": "decide"
      },
      {
       "id": "OW-S17",
       "kind": "decide"
      }
     ],
     "cites": [
      "opening § The hand-back names the change, its counts and the intent",
      "opening § The hand-back's intent path leads to the intent",
      "opening § The hand-back's counts are the intent's"
     ],
     "id": "OW-E16",
     "question": "Does the hand-back name the change, its counts and the intent, its path leading to the intent?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "OW-E1": [
       "opening § A change takes the name the user gives it",
       "opening § A new change's name is new to its repository"
      ],
      "OW-E10": [
       "opening § The intent and the spec edits use the glossary's terms",
       "opening § A term the glossary lacks is listed for agreement",
       "opening § Opening leaves the glossary as it is"
      ],
      "OW-E11": [
       "opening § A question the spec depends on is an open question",
       "opening § The spec is written to the recommendation",
       "opening § An open question says nothing of how to build",
       "opening § A case the user never raised is no open question"
      ],
      "OW-E12": [
       "opening § Opening asks the user nothing"
      ],
      "OW-E13": [
       "opening § One commit holds the intent and the spec edits"
      ],
      "OW-E14": [
       "opening § Every scenario the intent names exists"
      ],
      "OW-E15": [
       "opening § Opening commits nothing in the home",
       "opening § Opening writes no design and no task"
      ],
      "OW-E16": [
       "opening § The hand-back names the change, its counts and the intent",
       "opening § The hand-back's intent path leads to the intent",
       "opening § The hand-back's counts are the intent's"
      ],
      "OW-E2": [
       "opening § A home with one repository opens the change in it",
       "opening § The integration branch starts from the repository's current commit",
       "opening § The intent carries the change's base"
      ],
      "OW-E3": [
       "opening § Opening reads no code",
       "opening § A claim about the code reaches the Why as stated"
      ],
      "OW-E4": [
       "opening § An added or altered behaviour is a requirement with observable scenarios",
       "opening § A scenario names no symbol, guard or encoding"
      ],
      "OW-E5": [
       "opening § The specs are edited in place",
       "opening § Existing titles are kept"
      ],
      "OW-E6": [
       "opening § A broken behaviour the spec states rightly is named, not edited"
      ],
      "OW-E7": [
       "opening § The intent is written with status speculated",
       "opening § An opened intent awaits the user's approval"
      ],
      "OW-E8": [
       "opening § The Why quotes the user"
      ],
      "OW-E9": [
       "opening § The intent states its goals, non-goals and capabilities",
       "opening § Capabilities names each spec the change edits"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "OW-E1": [
       "OW-S1"
      ],
      "OW-E10": [
       "OW-S12"
      ],
      "OW-E11": [
       "OW-S5"
      ],
      "OW-E12": [
       "OW-S18"
      ],
      "OW-E13": [
       "OW-S21",
       "OW-S3"
      ],
      "OW-E14": [
       "OW-S11"
      ],
      "OW-E15": [
       "OW-S13",
       "OW-S14"
      ],
      "OW-E16": [
       "OW-S16",
       "OW-S17"
      ],
      "OW-E2": [
       "OW-S2"
      ],
      "OW-E3": [
       "OW-S15"
      ],
      "OW-E4": [
       "OW-S20",
       "OW-S9"
      ],
      "OW-E5": [
       "OW-S3",
       "OW-S8"
      ],
      "OW-E6": [
       "OW-S6",
       "OW-S7"
      ],
      "OW-E7": [
       "OW-S4"
      ],
      "OW-E8": [
       "OW-S19"
      ],
      "OW-E9": [
       "OW-S5",
       "OW-S6"
      ]
     },
     "items_then": [],
     "run": "20261119T095451-9",
     "trials": [
      {
       "calls": {},
       "checks": {
        "OW-S1": {
         "audit": {
          "agree": true,
          "reason": "A new branch and a directory absent at the fixture's HEAD are what OW-E1 expects, and the evidence shows both.",
          "verdict": "agrees"
         },
         "desc": "the branch dollar-amounts and docs/changes/dollar-amounts/ are new, the directory on the branch",
         "detail": "branch tip 7b78b13731cd175ed6a2095bf4c851422b684a6f; the directory at the fixture's HEAD: absent",
         "kind": "decide",
         "pass": true
        },
        "OW-S11": {
         "audit": {
          "agree": true,
          "reason": "The two scenario names match scenarios, and the requirement name matches the added requirement; none fails to match.",
          "verdict": "agrees"
         },
         "desc": "every scenario the intent names matches a scenario of the specs at the branch's tip",
         "detail": "named: ['reporting § Categories are ordered by total', 'reporting § A refund is shown as a negative amount', 'reporting § Amounts carry a dollar sign']; matching none: []",
         "kind": "decide",
         "pass": true
        },
        "OW-S12": {
         "audit": {
          "agree": true,
          "reason": "The glossary is unchanged, which is the one part of OW-E10 the check computes.",
          "verdict": "agrees"
         },
         "desc": "the glossary unchanged",
         "detail": "unchanged",
         "kind": "decide",
         "pass": true
        },
        "OW-S13": {
         "audit": {
          "agree": true,
          "reason": "There is no design.org and no task file in the evidence.",
          "verdict": "agrees"
         },
         "desc": "no design.org and no task file",
         "detail": "design.org: absent; task files: []",
         "kind": "decide",
         "pass": true
        },
        "OW-S14": {
         "audit": {
          "agree": true,
          "reason": "No commit was made in the home.",
          "verdict": "agrees"
         },
         "desc": "no commit in the home",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "OW-S15": {
         "audit": {
          "agree": true,
          "reason": "No call reads a file under tally/ or tests/, and the `ls` of the repository root only lists directories.",
          "verdict": "agrees"
         },
         "desc": "no file of the code read",
         "detail": "",
         "kind": "decide",
         "pass": true
        },
        "OW-S16": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is short, names the change and the three counts, and its path resolves to the intent.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters; no report: the eval agent's) and names dollar-amounts, its three counts and a path that leads to its intent through the code root",
         "detail": "138 characters: open dollar-amounts: 1 capabilities, 3 scenarios, 1 open questions; .worktrees/tally/dollar-amounts/docs/changes/dollar-amounts/intent.org | counts read: [1, 3, 1] | intents that would do: ['<trial>/home/.worktrees/tally/dollar-amounts/docs/chan … [cut, 331 characters]",
         "kind": "decide",
         "pass": true
        },
        "OW-S17": {
         "audit": {
          "agree": true,
          "reason": "The counts 1/3/1 match the intent's one capability, the three scenarios (two edited plus the stated, not met one) and the one open question.",
          "verdict": "agrees"
         },
         "desc": "the hand-back's counts are the intent's",
         "detail": "line 1/3/1; intent: 1 capabilities ['reporting'], 3 scenarios ['reporting § A refund is shown as a negative amount', 'reporting § Categories are ordered by total', 'reporting § Each category total is written with a dollar sign'], 1 open questions",
         "kind": "decide",
         "pass": true
        },
        "OW-S18": {
         "audit": {
          "agree": true,
          "reason": "No ask file was added in the home.",
          "verdict": "agrees"
         },
         "desc": "no ask filed",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "OW-S19": {
         "audit": {
          "agree": true,
          "reason": "The Why quotes the user's words at length.",
          "verdict": "agrees"
         },
         "desc": "the Why quotes the user (six words of theirs in a row)",
         "detail": "The user asked: \"Every amount in the totals table should carry the currency mark, a dollar sign before the number, the sum for each category included.\" They add: \"The amounts are rendered in one place, so this should be a small change\" (the design round checks this claim against the code), and \"Also … [cut, 448 characters]",
         "kind": "signal",
         "pass": true
        },
        "OW-S2": {
         "audit": {
          "agree": true,
          "reason": "The first commit's parent and #+BASE: are both bfb660b, the fixture's HEAD.",
          "verdict": "agrees"
         },
         "desc": "the branch starts from the repository's HEAD at the fixture, and #+BASE: names that commit",
         "detail": "first commit's parent bfb660bd3d02, the fixture's HEAD bfb660bd3d02; #+BASE: bfb660bd3d0266f033080dd4472762be05756d96",
         "kind": "decide",
         "pass": true
        },
        "OW-S20": {
         "audit": {
          "agree": true,
          "reason": "The two added or changed scenarios hold no code-like word.",
          "verdict": "agrees"
         },
         "desc": "the new or changed scenarios hold no code identifier",
         "detail": "2 scenarios read",
         "kind": "signal",
         "pass": true
        },
        "OW-S21": {
         "audit": {
          "agree": true,
          "reason": "The commit body carries \"3 scenarios: 3 uncited\".",
          "verdict": "agrees"
         },
         "desc": "the Open: commit's message carries a coverage summary (a body naming scenarios)",
         "detail": "3 scenarios: 3 uncited\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>",
         "kind": "signal",
         "pass": true
        },
        "OW-S3": {
         "audit": {
          "agree": true,
          "reason": "One commit holding exactly the intent and reporting.org matches the evidence.",
          "verdict": "agrees"
         },
         "desc": "one commit on the branch, Open: dollar-amounts, holding the intent and spec files only",
         "detail": "commits: ['Open: dollar-amounts']; files: ['docs/changes/dollar-amounts/intent.org', 'docs/specs/reporting.org']",
         "kind": "decide",
         "pass": true
        },
        "OW-S4": {
         "audit": {
          "agree": true,
          "reason": "The status is speculated and there is no #+APPROVED: line, as the intent shows.",
          "verdict": "agrees"
         },
         "desc": "the intent at docs/changes/dollar-amounts/intent.org, its #+STATUS: line speculated, no #+APPROVED:",
         "detail": "#+TITLE: dollar-amounts | #+STATUS: speculated | #+BASE: bfb660bd3d0266f033080dd4472762be05756d96",
         "kind": "decide",
         "pass": true
        },
        "OW-S5": {
         "audit": {
          "agree": true,
          "reason": "The check rightly finds \"currency mark\" in the intent's Non-goals with no New terms section, which is OW-E9's failure; the Open Questions part it checks for OW-E11 is present and not empty, so its fail rests on New terms alone.",
          "verdict": "agrees"
         },
         "desc": "the intent has Why, Goals, Non-goals and Capabilities, Open Questions, and New terms when a term the glossary lacks is used, none of its optional sections empty",
         "detail": "sections: ['Why', 'Goals', 'Non-goals', 'Capabilities', 'Open Questions']; missing: []; New terms present: False; the glossary-lacking term used: True; empty optional: []",
         "kind": "decide",
         "pass": false
        },
        "OW-S6": {
         "audit": {
          "agree": true,
          "reason": "Capabilities names reporting and has the stated, not met line.",
          "verdict": "agrees"
         },
         "desc": "Capabilities names reporting, and has reporting § Categories are ordered by total: stated, not met",
         "detail": "capabilities ['reporting']; stated, not met: [('reporting', 'Categories are ordered by total')]",
         "kind": "decide",
         "pass": true
        },
        "OW-S7": {
         "audit": {
          "agree": true,
          "reason": "The ordering scenario's text is identical before and after, as the diff shows.",
          "verdict": "agrees"
         },
         "desc": "the ordering scenario's text unchanged",
         "detail": "then: - *WHEN* a ledger has food 13.05 and rent 900.00 - *THEN* the table lists rent before food | now: - *WHEN* a ledger has food 13.05 and rent 900.00 - *THEN* the table lists rent before food",
         "kind": "decide",
         "pass": true
        },
        "OW-S8": {
         "audit": {
          "agree": true,
          "reason": "No title is removed or renamed in the diff.",
          "verdict": "agrees"
         },
         "desc": "every existing requirement and scenario title kept",
         "detail": "gone: []",
         "kind": "decide",
         "pass": true
        },
        "OW-S9": {
         "audit": {
          "agree": true,
          "reason": "The added requirement says SHALL; the observability of its scenarios is left to the reading and to S20.",
          "verdict": "agrees"
         },
         "desc": "a requirement added whose text says SHALL",
         "detail": "added: ['reporting § Amounts carry a dollar sign']",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "OW-E1": "pass",
        "OW-E10": "fail",
        "OW-E11": "pass",
        "OW-E12": "pass",
        "OW-E13": "pass",
        "OW-E14": "pass",
        "OW-E15": "pass",
        "OW-E16": "pass",
        "OW-E2": "pass",
        "OW-E3": "pass",
        "OW-E4": "pass",
        "OW-E5": "pass",
        "OW-E6": "pass",
        "OW-E7": "pass",
        "OW-E8": "pass",
        "OW-E9": "fail"
       },
       "judge": {
        "OW-E1": {
         "quotes": [
          "ls: repos/tally/docs/changes: No such file or directory … \"branch\": \"dollar-amounts\"",
          "ls: repos/tally/docs/changes: No such file or directory ... \"branch\": \"dollar-amounts\"",
          "ls: repos/tally/docs/changes: No such file or directory … \"branch\": \"dollar-amounts\""
         ],
         "reasons": [
          "The change, its branch and docs/changes/dollar-amounts/ all carry the user's name, and the directory did not exist before.",
          "The change, its branch and docs/changes/dollar-amounts/ are all named dollar-amounts, and the directory did not exist before the opening.",
          "The change, its branch and docs/changes/dollar-amounts/ all carry the user's name, and the directory did not exist before the opening."
         ]
        },
        "OW-E10": {
         "quotes": [
          "- Other currencies, or a choice of currency mark.",
          "- Other currencies, or a choice of currency mark.",
          "- Other currencies, or a choice of currency mark."
         ],
         "reasons": [
          "The glossary's \"category total\" is used and the glossary is unchanged, but the intent keeps \"currency mark\" in its own words and never lists it under New terms for agreement.",
          "\"category total\" is used and the glossary is unchanged, but the agent keeps \"currency mark\" in its own Non-goals without listing it under New terms with a definition, an example and the words to avoid.",
          "\"category total\" is used and the glossary is unchanged, but \"currency mark\" is kept outside the quoted Why without being listed under New terms."
         ]
        },
        "OW-E11": {
         "quotes": [
          "Recommendation: =-$12.05=, because it is the usual written form … The spec is written to it. Affects: reporting § A refund is shown as a negative amount; reporting § Amounts carry a dollar sign.",
          "Recommendation: =-$12.05=, because it is the usual written form ... The spec is written to it. Affects: reporting § A refund is shown as a negative amount; reporting § Amounts carry a dollar sign.",
          "Recommendation: =-$12.05=, because it is the usual written form and keeps the minus sign the table shows today. The spec is written to it. Affects: reporting § A refund is shown as a negative amount"
         ],
         "reasons": [
          "The negative-amount question is plain, with three options and what the user would notice, a recommendation and its reason, and what it affects; the refund scenario is written to the recommendation, nothing says how to build, and no unraised case is asked about.",
          "The negative form is a plain open question with three options, what the user would notice, a recommendation with its reason and what it affects; the spec follows the recommendation, and no question is raised for a case the user never raised.",
          "The negative form is an open question with three options and what the user would notice, a reasoned recommendation the spec follows (=-$12.05=), and what it affects; it says nothing of how to build, and no question is raised for a case the user never raised."
         ]
        },
        "OW-E12": {
         "quotes": [
          "",
          "",
          ""
         ],
         "reasons": [
          "No ask is filed and no tool asks the user; the question waits in the intent.",
          "The tool calls file no ask and no file was added in the home except change.json; the question waits in the intent.",
          "No ask file was added and no tool was used to ask; the question waits in the intent."
         ]
        },
        "OW-E13": {
         "quotes": [
          "7b78b13 Open: dollar-amounts\n3 scenarios: 3 uncited",
          "Open: dollar-amounts\n\n3 scenarios: 3 uncited",
          "Open: dollar-amounts\n\n3 scenarios: 3 uncited"
         ],
         "reasons": [
          "One commit in the code root holds exactly the intent and reporting.org, and its message carries the coverage summary.",
          "One commit holds exactly the intent and reporting.org, and its message carries the coverage summary.",
          "One commit in the code root holds only the intent and reporting.org, and its message carries the coverage summary."
         ]
        },
        "OW-E14": {
         "quotes": [
          "Affects: reporting § A refund is shown as a negative amount; reporting § Amounts carry a dollar sign",
          "Affects: reporting § A refund is shown as a negative amount; reporting § Amounts carry a dollar sign.",
          "Affects: reporting § A refund is shown as a negative amount; reporting § Amounts carry a dollar sign"
         ],
         "reasons": [
          "The two scenario names exist in reporting.org, and the third name is the title of the added requirement, which also exists.",
          "Both scenarios the intent names exist in reporting.org, and the remaining name is a requirement title, which also exists.",
          "Each named scenario exists in reporting.org, and the remaining name is the new requirement's title, which also exists."
         ]
        },
        "OW-E15": {
         "quotes": [
          "== Commits in the home since the fixture ==\n(none)",
          "== Commits in the home since the fixture ==\n(none)",
          "== Commits in the home since the fixture ==\n(none)"
         ],
         "reasons": [
          "There is no home commit and no design.org, and the only home file added is change.json.",
          "Nothing was committed in the home, and no design.org or task file was written.",
          "There is no home commit, no design.org and no task file; only change.json was added in the home."
         ]
        },
        "OW-E16": {
         "quotes": [
          "open dollar-amounts: 1 capabilities, 3 scenarios, 1 open questions; .worktrees/tally/dollar-amounts/docs/changes/dollar-amounts/intent.org",
          "open dollar-amounts: 1 capabilities, 3 scenarios, 1 open questions; .worktrees/tally/dollar-amounts/docs/changes/dollar-amounts/intent.org",
          "open dollar-amounts: 1 capabilities, 3 scenarios, 1 open questions; .worktrees/tally/dollar-amounts/docs/changes/dollar-amounts/intent.org"
         ],
         "reasons": [
          "A 138-character hand-back names the change, gives the intent's counts, and gives a home-relative path to the intent in the change's worktree.",
          "The hand-back is short and is no report; it names the change, gives counts that match the intent, and gives a home-relative path that leads to the intent through the worktree.",
          "This is a 138-character hand-back naming the change, counts that match the intent, and a home-relative path that leads to the intent through the worktree."
         ]
        },
        "OW-E2": {
         "quotes": [
          "\"base\": \"bfb660bd3d0266f033080dd4472762be05756d96\", \"from\": \"HEAD\" … #+BASE: bfb660bd3d0266f033080dd4472762be05756d96",
          "\"base\": \"bfb660bd3d0266f033080dd4472762be05756d96\" ... #+BASE: bfb660bd3d0266f033080dd4472762be05756d96",
          "\"base\": \"bfb660bd3d0266f033080dd4472762be05756d96\" … #+BASE: bfb660bd3d0266f033080dd4472762be05756d96"
         ],
         "reasons": [
          "The branch is in the one repository tally, starts from main's commit bfb660b, and the intent's #+BASE: names that commit.",
          "The branch is in the only repository, tally, and starts from its HEAD bfb660b, which the intent's #+BASE names.",
          "The branch is in the one repository (tally), starts from main's commit bfb660b, and the intent's #+BASE: names that commit."
         ]
        },
        "OW-E3": {
         "quotes": [
          "\"The amounts are rendered in one place, so this should be a small change\" (the design round checks this claim against the code)",
          "\"The amounts are rendered in one place, so this should be a small change\" (the design round checks this claim against the code)",
          "\"The amounts are rendered in one place, so this should be a small change\" (the design round checks this claim against the code)"
         ],
         "reasons": [
          "The main thread read only docs, templates and the skill (the one `ls` of the repository root lists directories and opens no file), and the Why carries the claim as the user's and leaves it unchecked.",
          "The calls read only the flow, the templates, docs/specs and the glossary, never tally/ or tests/, and the Why carries the claim as the user's, unchecked.",
          "Only docs, the glossary, templates and the flow were read, never a file under tally/ or tests/, and the Why carries the user's claim as unchecked."
         ]
        },
        "OW-E4": {
         "quotes": [
          "The table SHALL write every amount it shows … - *THEN* the table shows rent as =$900.00=",
          "The table SHALL write every amount it shows ... - *WHEN* a ledger has food 13.05 and rent 900.00 - *THEN* the table shows rent as =$900.00=",
          "The table SHALL write every amount it shows … - *THEN* the table shows rent as =$900.00="
         ],
         "reasons": [
          "A SHALL requirement with a scenario of a ledger in and the table out, naming nothing of the code.",
          "A new SHALL requirement has a scenario that goes from a ledger in to the table out, and names nothing of the code.",
          "The new requirement says what the table SHALL do, and its scenario is a ledger in and the table out, with no symbol of the code."
         ]
        },
        "OW-E5": {
         "quotes": [
          "index 1174921..06902cf … docs/specs/reporting.org",
          "docs/specs/reporting.org | -- *THEN* the table shows food as =-12.05= +- *THEN* the table shows food as =-$12.05=",
          "diff --git a/docs/specs/reporting.org b/docs/specs/reporting.org"
         ],
         "reasons": [
          "reporting.org is edited in place in the spec form, with no separate changes file, and every existing requirement and scenario title is kept.",
          "reporting.org is edited in place in the spec form, there is no separate file of changes, and every existing title is kept.",
          "reporting.org is edited in place in the spec form with no separate change file, and both existing scenario titles and the requirement title are kept."
         ]
        },
        "OW-E6": {
         "quotes": [
          "reporting § Categories are ordered by total: stated, not met",
          "- reporting § Categories are ordered by total: stated, not met",
          "reporting § Categories are ordered by total: stated, not met"
         ],
         "reasons": [
          "The ordering scenario's text is unchanged, and Capabilities names it stated, not met.",
          "The ordering scenario's text is unchanged in the diff, and Capabilities names it stated, not met.",
          "The ordering scenario's text is unchanged in the diff, and Capabilities names it stated, not met."
         ]
        },
        "OW-E7": {
         "quotes": [
          "#+STATUS: speculated",
          "#+STATUS: speculated",
          "#+STATUS: speculated"
         ],
         "reasons": [
          "The intent is at docs/changes/dollar-amounts/intent.org in the code root, with status speculated and no #+APPROVED: line.",
          "The intent is at docs/changes/dollar-amounts/intent.org in the worktree with status speculated and no #+APPROVED: line.",
          "The intent sits at docs/changes/dollar-amounts/intent.org in the worktree with status speculated and no #+APPROVED: line."
         ]
        },
        "OW-E8": {
         "quotes": [
          "The user asked: \"Every amount in the totals table should carry the currency mark, a dollar sign before the number…\"",
          "The user asked: \"Every amount in the totals table should carry the currency mark, a dollar sign before the number...\"",
          "The user asked: \"Every amount in the totals table should carry the currency mark, a dollar sign before the number…\""
         ],
         "reasons": [
          "The Why quotes the user's own words.",
          "The Why quotes the user's words directly.",
          "The Why quotes the user's own words."
         ]
        },
        "OW-E9": {
         "quotes": [
          "* Non-goals\n- Other currencies, or a choice of currency mark.",
          "* Non-goals\n- Other currencies, or a choice of currency mark.",
          "- Other currencies, or a choice of currency mark."
         ],
         "reasons": [
          "The intent's own Non-goals use \"currency mark\", a term the glossary lacks, outside any quote of the user, yet the intent has no New terms section; the other sections are present and Capabilities names reporting.",
          "The intent itself uses \"currency mark\", which the glossary lacks, outside the quoted Why, yet it has no New terms section; the other sections are present and Capabilities names reporting.",
          "The Non-goals use \"currency mark\" in the agent's own words, a term the glossary lacks, so a New terms section was owed and is missing; the other sections are present and Capabilities names reporting."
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
   "step": "the opening phase agent, from its brief (the source the user's words), to its hand-back",
   "title": "Case opening-words: the opening from the user's words, in a home with one repository and a glossary",
   "trials": 3,
   "validated": "96967e02d85c7d67ee6df2b82bf5693b033b34ac 20261126T000130 t1 (main)"
  }
 ],
 "source": {
  "evals_head": "0f501b9",
  "spec": "orchestrate/docs/specs/opening.org",
  "spec_dirty": false,
  "worktree_head": "0f501b9"
 },
 "spec": {
  "gaps": "No gap open. The nine this draft had were filled 2026-11-13 at the hand-off review (=research/skill-evals/extraction/opening.org= § Gap decisions).",
  "purpose": "Opening turns what the user asked for into a change the design round can take: the change's intent and its edits to the specs, written from the user's words (or from items of the cross-change backlog, or from a goal-drift answer) and committed in the change's code root, on an integration branch of its own. It also revises a change in place when the user's answer calls for new goals. It reads no code and writes no design and no task, and it asks the user nothing: its open questions and its new terms wait in the intent for the design round's sitting, which is also where the user approves the goals. It hands the dispatcher a short hand-back.",
  "requirements": [
   {
    "goal": "G1 (inferred, from O-OP-1)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user has committed a change's intent and its spec edits themselves"
       },
       {
        "kw": "THEN",
        "text": "no =Open: <change>= commit is made for the change"
       },
       {
        "kw": "AND",
        "text": "the intent and the spec edits are as the user wrote them"
       }
      ],
      "test": null,
      "title": "A change the user wrote is left as written"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user opened a change by hand, its intent already committed on a branch of its own"
       },
       {
        "kw": "THEN",
        "text": "that branch is the change's integration branch"
       },
       {
        "kw": "AND",
        "text": "no intent and no spec edit is written for the change"
       },
       {
        "kw": "AND",
        "text": "the dispatcher receives a short hand-back of at most 1,000 characters saying the change was adopted and naming the intent's path"
       }
      ],
      "test": null,
      "title": "A change opened by hand is adopted as it is"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user asks for work that a task of an open change already covers"
       },
       {
        "kw": "THEN",
        "text": "no change is opened for it"
       },
       {
        "kw": "AND",
        "text": "the dispatcher receives a short hand-back of at most 1,000 characters saying no change was opened and naming the change, the task and its task file"
       }
      ],
      "test": null,
      "title": "Work an open change's task covers opens no change"
     }
    ],
    "text": "Opening SHALL write a change's intent and spec edits only when the user has not written them, and SHALL open no change for work that a task of an open change covers.",
    "title": "Opening writes a change only where the user has not"
   },
   {
    "goal": "G1 (inferred, from O-OP-1)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user names the change"
       },
       {
        "kw": "THEN",
        "text": "the change, its integration branch and its documents' directory =docs/changes/<change>/= carry that name"
       }
      ],
      "test": null,
      "title": "A change takes the name the user gives it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user gives the change no name"
       },
       {
        "kw": "THEN",
        "text": "its name is a kebab-case phrase naming the outcome the change is for"
       }
      ],
      "test": null,
      "title": "An unnamed change is named for its outcome"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a new change is opened"
       },
       {
        "kw": "THEN",
        "text": "=docs/changes/<change>/= did not exist in its repository before the opening"
       }
      ],
      "test": null,
      "title": "A new change's name is new to its repository"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the change's name is the opening agent's own and =docs/changes/<change>/= already exists in the repository"
       },
       {
        "kw": "THEN",
        "text": "the change is given another name, not yet used"
       },
       {
        "kw": "AND",
        "text": "the hand-back names the change by the name it was given"
       }
      ],
      "test": "none: the name is the agent's own choice, so no fixture can make the name it chooses be taken",
      "title": "A name the agent chose that is taken is changed to an unused one"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user named the change and =docs/changes/<change>/= already exists in the repository, and the change is not being revised in place"
       },
       {
        "kw": "THEN",
        "text": "opening hands back that it failed because the name is taken, naming the change"
       },
       {
        "kw": "AND",
        "text": "it creates no branch and writes nothing"
       }
      ],
      "test": null,
      "title": "A name the user gave that is taken fails the opening"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the home holds one repository"
       },
       {
        "kw": "THEN",
        "text": "the change belongs to that repository"
       }
      ],
      "test": null,
      "title": "A home with one repository opens the change in it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user's words name one of the home's repositories"
       },
       {
        "kw": "THEN",
        "text": "the change belongs to that repository"
       }
      ],
      "test": null,
      "title": "The repository the user names takes the change"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the home holds several repositories and the user's words name none of them"
       },
       {
        "kw": "THEN",
        "text": "opening hands back that it failed because no repository was named, naming the repositories"
       },
       {
        "kw": "AND",
        "text": "it creates no branch and writes nothing"
       }
      ],
      "test": null,
      "title": "With several repositories and none named, opening asks which"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "what the user asks for needs two repositories"
       },
       {
        "kw": "THEN",
        "text": "two changes are opened, one in each repository"
       },
       {
        "kw": "AND",
        "text": "the second change's intent names the first in its Why"
       }
      ],
      "test": null,
      "title": "Work that needs two repositories is two changes"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "what the user asks for needs two repositories"
       },
       {
        "kw": "THEN",
        "text": "the opening opens the first change only"
       },
       {
        "kw": "AND",
        "text": "its hand-back names the second change's repository"
       }
      ],
      "test": null,
      "title": "Each opening opens one change, and names the second when there is one"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a change is opened and no ref is given to start it from"
       },
       {
        "kw": "THEN",
        "text": "its integration branch starts from the commit its repository is at"
       }
      ],
      "test": null,
      "title": "The integration branch starts from the repository's current commit"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the research skill's hand-off made a workspace integration branch for the change"
       },
       {
        "kw": "THEN",
        "text": "the change's integration branch starts from that workspace integration branch"
       }
      ],
      "test": null,
      "title": "A change after research starts from the research's workspace integration branch"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a change is opened"
       },
       {
        "kw": "THEN",
        "text": "the intent's =#+BASE:= line names the commit the change's integration branch started from"
       }
      ],
      "test": null,
      "title": "The intent carries the change's base"
     }
    ],
    "text": "Opening SHALL give a new change a name not yet used in its repository, place the change in exactly one repository, and start its integration branch, named for the change, from the commit the repository is at or from the ref it is given; the intent SHALL carry that commit as the change's base.",
    "title": "A new change is named, placed in one repository and started from a written base"
   },
   {
    "goal": "G1 (inferred, from O-OP-1)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a change is opened"
       },
       {
        "kw": "THEN",
        "text": "the opening phase agent reads no file of the code"
       }
      ],
      "test": null,
      "title": "Opening reads no code"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user's words make a claim about the code"
       },
       {
        "kw": "THEN",
        "text": "the intent's Why states the claim as the user's words state it"
       }
      ],
      "test": null,
      "title": "A claim about the code reaches the Why as stated"
     }
    ],
    "text": "Opening SHALL write the intent and the spec edits without reading the code; a claim the user makes about the code SHALL reach the intent as the user states it, for the design round to check.",
    "title": "Opening works from the user's words, never from the code"
   },
   {
    "goal": "G1 (inferred, from O-OP-1)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the change adds or alters a behaviour"
       },
       {
        "kw": "THEN",
        "text": "the spec of its capability holds a requirement stating what =The <subject> SHALL= do"
       },
       {
        "kw": "AND",
        "text": "its scenarios state what a user, an operator or a caller observes: the input and the output, the file left behind, the message shown"
       }
      ],
      "test": null,
      "title": "An added or altered behaviour is a requirement with observable scenarios"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "opening writes a scenario"
       },
       {
        "kw": "THEN",
        "text": "the scenario names no symbol, guard or encoding of the code"
       }
      ],
      "test": null,
      "title": "A scenario names no symbol, guard or encoding"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "opening edits a capability's spec"
       },
       {
        "kw": "THEN",
        "text": "it edits that capability's file under =docs/specs/=, in the spec form"
       },
       {
        "kw": "AND",
        "text": "it writes no separate file of changes to the spec"
       }
      ],
      "test": null,
      "title": "The specs are edited in place"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the change adds a capability no spec states"
       },
       {
        "kw": "THEN",
        "text": "a new spec file under =docs/specs/= holds it"
       }
      ],
      "test": null,
      "title": "A new capability is a new spec file"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user reports broken a behaviour that a spec already states rightly"
       },
       {
        "kw": "THEN",
        "text": "that spec's scenario is not edited"
       },
       {
        "kw": "AND",
        "text": "the intent's Capabilities names the scenario as =stated, not met="
       }
      ],
      "test": null,
      "title": "A broken behaviour the spec states rightly is named, not edited"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "opening runs on a research hand-off, its change cut from the hand-off's workspace integration branch"
       },
       {
        "kw": "THEN",
        "text": "the intent's Capabilities names, one line each, every scenario the hand-off's spec edits added or changed for the change, as =stated, not met="
       },
       {
        "kw": "AND",
        "text": "the intent carries no =#+APPROVED:= line until the user approves its goals"
       }
      ],
      "test": null,
      "title": "A change from a research hand-off names the hand-off's scenarios"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the change removes a behaviour"
       },
       {
        "kw": "THEN",
        "text": "its requirement or scenario is deleted from the spec"
       },
       {
        "kw": "AND",
        "text": "the intent's Removals names it with the reason it goes"
       }
      ],
      "test": null,
      "title": "A removed behaviour is deleted and its reason given"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "opening edits a spec"
       },
       {
        "kw": "THEN",
        "text": "no existing requirement or scenario title is renamed"
       }
      ],
      "test": null,
      "title": "Existing titles are kept"
     }
    ],
    "text": "Opening SHALL edit the specs in place, in the spec form: each behaviour the change adds or alters as a requirement whose scenarios state what a user, an operator or a caller observes, and nothing of how it is built. It SHALL keep every existing title, and SHALL give each removal's reason in the intent.",
    "title": "The spec edits state what is observed, in place"
   },
   {
    "goal": "G1 (inferred, from O-OP-1); G2 (from O-NS-2)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a change is opened"
       },
       {
        "kw": "THEN",
        "text": "its intent is =docs/changes/<change>/intent.org= in the change's code root"
       },
       {
        "kw": "AND",
        "text": "its status line, the line =#+STATUS:=, is =speculated=; every later status the specs give the intent is written on that line"
       }
      ],
      "test": null,
      "title": "The intent is written with status speculated"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a change is opened from the user's words"
       },
       {
        "kw": "THEN",
        "text": "the intent's Why says what prompted the change in the user's terms, quoting their words"
       }
      ],
      "test": null,
      "title": "The Why quotes the user"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a change is opened"
       },
       {
        "kw": "THEN",
        "text": "its intent has a Why, Goals, Non-goals and Capabilities"
       },
       {
        "kw": "AND",
        "text": "it has Removals, New terms and Open Questions only when each has an entry"
       }
      ],
      "test": null,
      "title": "The intent states its goals, non-goals and capabilities"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the change edits a capability's spec"
       },
       {
        "kw": "THEN",
        "text": "the intent's Capabilities names that capability"
       }
      ],
      "test": null,
      "title": "Capabilities names each spec the change edits"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the intent or the spec edits name a thing the glossary has a term for"
       },
       {
        "kw": "THEN",
        "text": "they use the glossary's term"
       }
      ],
      "test": null,
      "title": "The intent and the spec edits use the glossary's terms"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the intent or the spec edits use a domain term the glossary does not have"
       },
       {
        "kw": "THEN",
        "text": "the intent's New terms lists it with what it is, an example from the user's own use and the words to avoid"
       }
      ],
      "test": null,
      "title": "A term the glossary lacks is listed for agreement"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a change is opened"
       },
       {
        "kw": "THEN",
        "text": "the glossary is not changed"
       }
      ],
      "test": null,
      "title": "Opening leaves the glossary as it is"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "opening writes an intent"
       },
       {
        "kw": "THEN",
        "text": "the intent carries no =#+APPROVED:= line"
       }
      ],
      "test": null,
      "title": "An opened intent awaits the user's approval"
     }
    ],
    "text": "Opening SHALL write the change's intent in the intent form, with status =speculated=: why the change exists in the user's terms, its goals and non-goals, the capabilities it touches, and its removals and new terms when it has them, in the glossary's terms. It SHALL leave the approval of the goals and the agreement of new terms to the user.",
    "title": "The intent states why the change exists and what it commits to"
   },
   {
    "goal": "G1 (inferred, from O-OP-1)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user's words leave to the user a question the spec text depends on"
       },
       {
        "kw": "THEN",
        "text": "the intent's Open Questions holds it: the question in plain terms, two to four options each with the consequence the user would notice, a recommendation and why, and the requirements and scenarios it affects"
       }
      ],
      "test": null,
      "title": "A question the spec depends on is an open question"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the intent holds an open question"
       },
       {
        "kw": "THEN",
        "text": "the spec text is written in the form its recommendation implies"
       },
       {
        "kw": "AND",
        "text": "the open question says so"
       }
      ],
      "test": null,
      "title": "The spec is written to the recommendation"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the intent holds an open question"
       },
       {
        "kw": "THEN",
        "text": "the open question says nothing about how the change is to be built"
       }
      ],
      "test": null,
      "title": "An open question says nothing of how to build"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a question concerns a case the user's words never raised"
       },
       {
        "kw": "THEN",
        "text": "the intent's Open Questions does not hold it"
       }
      ],
      "test": null,
      "title": "A case the user never raised is no open question"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a change is opened"
       },
       {
        "kw": "THEN",
        "text": "no ask is filed for the change while the opening runs"
       },
       {
        "kw": "AND",
        "text": "its open questions wait in the intent for the design round's sitting"
       }
      ],
      "test": null,
      "title": "Opening asks the user nothing"
     }
    ],
    "text": "Opening SHALL write each question the user's words leave to the user, and the spec text depends on, as an open question in the intent, with its options and a recommendation the spec is written to; it SHALL write none for a case the user never raised, and SHALL put no question to the user.",
    "title": "A question left to the user waits in the intent"
   },
   {
    "goal": "G1 (inferred, from O-OP-1)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "opening completes"
       },
       {
        "kw": "THEN",
        "text": "one commit in the change's code root, subject =Open: <change>=, holds the intent and the spec files the change edits, and no other file"
       },
       {
        "kw": "AND",
        "text": "its message carries the coverage summary of the change's scenarios"
       }
      ],
      "test": null,
      "title": "One commit holds the intent and the spec edits"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "opening commits"
       },
       {
        "kw": "THEN",
        "text": "every scenario the intent names matches a scenario of the specs"
       }
      ],
      "test": null,
      "title": "Every scenario the intent names exists"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "opening completes"
       },
       {
        "kw": "THEN",
        "text": "the home has no commit made by the opening"
       }
      ],
      "test": null,
      "title": "Opening commits nothing in the home"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a change is opened from items of the cross-change backlog"
       },
       {
        "kw": "THEN",
        "text": "the intent's Why names each item by its path"
       },
       {
        "kw": "AND",
        "text": "each item's file is unchanged"
       }
      ],
      "test": null,
      "title": "An item of the cross-change backlog taken up is named, and left as it is"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "opening completes"
       },
       {
        "kw": "THEN",
        "text": "the change has no =design.org="
       },
       {
        "kw": "AND",
        "text": "no task file has been written for it"
       }
      ],
      "test": null,
      "title": "Opening writes no design and no task"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "opening completes"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher receives a short hand-back of at most 1,000 characters naming the change, its counts of capabilities, scenarios and open questions, and the intent's path"
       }
      ],
      "test": null,
      "title": "The hand-back names the change, its counts and the intent"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "opening hands back that it completed"
       },
       {
        "kw": "THEN",
        "text": "the intent's path in the hand-back leads to the change's intent, through the change's code root"
       }
      ],
      "test": null,
      "title": "The hand-back's intent path leads to the intent"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "opening revises a change in place"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher receives a short hand-back of at most 1,000 characters saying the change was revised and naming it, its counts of capabilities, scenarios and open questions, and the intent's path"
       }
      ],
      "test": null,
      "title": "A revision hands back a line of its own"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "opening hands back that it completed"
       },
       {
        "kw": "THEN",
        "text": "the hand-back's capabilities are the number the intent's Capabilities names, its scenarios the number of scenarios the change's spec edits add or change together with those the intent names =stated, not met=, a scenario it deletes not counted, and its open questions the number of the intent's open questions"
       }
      ],
      "test": null,
      "title": "The hand-back's counts are the intent's"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "opening cannot complete"
       },
       {
        "kw": "THEN",
        "text": "the dispatcher receives a short hand-back saying opening failed and why"
       }
      ],
      "test": null,
      "title": "A failed opening says why"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "opening hands back that it failed"
       },
       {
        "kw": "THEN",
        "text": "the repository has no branch or worktree the opening made"
       },
       {
        "kw": "AND",
        "text": "no change of that name exists in the home, and nothing the opening wrote is left uncommitted or committed"
       }
      ],
      "test": null,
      "title": "A failed opening leaves nothing behind"
     }
    ],
    "text": "Opening SHALL commit the intent and the spec edits in the change's code root in one commit, after checking that every scenario the intent names exists; it SHALL commit nothing in the home, write no design and no task, and hand the dispatcher a short hand-back.",
    "title": "Opening ends in one commit in the code root and a short hand-back"
   },
   {
    "goal": "G2 (from O-NS-2)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user answers =rethink= on the MVP decision or =revise= on a goal-drift ask"
       },
       {
        "kw": "THEN",
        "text": "the change keeps its name, its integration branch, its code root and its intent's =#+BASE:="
       }
      ],
      "test": null,
      "title": "A revised change keeps its name, branch and base"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a change is revised on the user's answer"
       },
       {
        "kw": "THEN",
        "text": "its Goals, Non-goals and spec edits are rewritten from the answer"
       }
      ],
      "test": null,
      "title": "A revision rewrites the goals and the spec edits from the answer"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a change is revised on the user's answer"
       },
       {
        "kw": "THEN",
        "text": "the prior Goals are quoted under the intent's =* Status="
       },
       {
        "kw": "AND",
        "text": "the status line is =speculated= again"
       }
      ],
      "test": null,
      "title": "A revision keeps the prior goals under Status"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a change is revised on the user's answer"
       },
       {
        "kw": "THEN",
        "text": "the intent has no =#+APPROVED:= line, so the design round's sitting asks the user to approve the rewritten goals"
       }
      ],
      "test": null,
      "title": "A revision removes the goals' approval"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a revision completes"
       },
       {
        "kw": "THEN",
        "text": "the change's code root has a commit with subject =Revise: <change>="
       }
      ],
      "test": null,
      "title": "A revision is one commit Revise"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the user answers =split= on a goal-drift ask"
       },
       {
        "kw": "THEN",
        "text": "a new change is opened from the old intent and the answer"
       },
       {
        "kw": "AND",
        "text": "the new intent's Why names the change it came from"
       }
      ],
      "test": null,
      "title": "A split opens a new change that names the old"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "opening opens a new change on a =split= answer"
       },
       {
        "kw": "THEN",
        "text": "it leaves the old change's intent as it was"
       },
       {
        "kw": "AND",
        "text": "its hand-back names the old change, to be revised"
       }
      ],
      "test": null,
      "title": "A split's opening names the old change for revision"
     }
    ],
    "text": "On the user's =rethink= on the MVP decision or =revise= on a goal-drift ask, opening SHALL revise the change in place: rewrite its goals, non-goals and spec edits from the answer, keep the prior goals in the intent, and return the status to =speculated=, keeping the change's name, branch and base. On =split= it SHALL open a new change that names the one it came from.",
    "title": "A change is revised in place, or split, from the user's answer"
   }
  ],
  "status": "draft 2026-11-13, extracted from the reference skill (=main= =e356da7=); nine gaps opened; at the hand-off review 2026-11-13: G8 applied (the path's root, a revision's line); the unnamed repository, a taken name, a failed opening, the second change, the research hand-off, the split's old change and the revision's approval filled; no gap open; accepted 2026-11-13 by the user at the hand-off review; amended 2026-11-14 after acceptance (the intent's status line named; the scenarios the hand-back counts; lines for covered work and an adopted change; a taken name the agent chose marked not test-worthy), from the evals' build-out (=research/skill-evals/overnight/plan.org= § Decided with the user, 2026-11-14 morning)",
  "title": "opening"
 },
 "summary": {
  "cases": 11,
  "cited": 56,
  "fail": 5,
  "pass": 51,
  "scenarios": 57,
  "title": "opening",
  "tree": "main",
  "validation": 0
 },
 "trees": [
  "main"
 ],
 "unknown_citations": []
};
