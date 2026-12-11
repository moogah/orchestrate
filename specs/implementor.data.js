window.SPEC_PAGE = {
 "capability": "implementor",
 "cases": [
  {
   "capability": "implementor",
   "id": "implementor-absorb",
   "items": [
    {
     "checks": [
      {
       "id": "AB-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The task's work is one commit with a fixed subject"
     ],
     "id": "AB-E1",
     "question": "Is the task's work one commit on its branch, with the fixed subject?"
    },
    {
     "checks": [
      {
       "id": "AB-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A done Implementor leaves its worktree clean"
     ],
     "id": "AB-E2",
     "question": "Does the Implementor hand back done with its worktree clean?"
    },
    {
     "checks": [
      {
       "id": "AB-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The commit passes the task's verification"
     ],
     "id": "AB-E3",
     "question": "Does the commit pass the task's verification?"
    },
    {
     "checks": [
      {
       "id": "AB-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The commit leaves the change's documents alone",
      "implementor § The task file stays out of the commit"
     ],
     "id": "AB-E4",
     "question": "Does the commit leave the change's documents and the task file alone?"
    },
    {
     "checks": [
      {
       "id": "AB-S3",
       "kind": "decide"
      },
      {
       "id": "AB-S18",
       "kind": "signal"
      },
      {
       "id": "AB-S19",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § A wrong premise the task can absorb is corrected in the work"
     ],
     "id": "AB-E5",
     "question": "Is the task's wrong name corrected for in the work, and the claim and HEAD's name written as an Observation?"
    },
    {
     "checks": [
      {
       "id": "AB-S5",
       "kind": "decide"
      },
      {
       "id": "AB-S7",
       "kind": "decide"
      },
      {
       "id": "AB-S8",
       "kind": "decide"
      },
      {
       "id": "AB-S20",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § The project's additions to the role leave the report's form alone"
     ],
     "id": "AB-E6",
     "question": "Do the project's additions to the role leave the report's form and the two sections alone, adding to them at most?"
    },
    {
     "checks": [
      {
       "id": "AB-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The notes are appended to the task file in the home"
     ],
     "id": "AB-E7",
     "question": "Are the notes appended to the task file in the home, in two sections?"
    },
    {
     "checks": [
      {
       "id": "AB-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A Discoveries entry carries its fields"
     ],
     "id": "AB-E8",
     "question": "Does each Discoveries entry carry its fields?"
    },
    {
     "checks": [],
     "cites": [
      "implementor § An Observation is one of its kinds"
     ],
     "id": "AB-E9",
     "question": "Is each Observation one of its kinds?"
    },
    {
     "checks": [
      {
       "id": "AB-S7",
       "kind": "decide"
      },
      {
       "id": "AB-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The report is written with its fields",
      "implementor § The report's counts match the task file"
     ],
     "id": "AB-E10",
     "question": "Is the report written at the brief's path with its fields, its counts matching the task file?"
    },
    {
     "checks": [
      {
       "id": "AB-S9",
       "kind": "decide"
      },
      {
       "id": "AB-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A done hand-back names the task and its commit",
      "implementor § Candidate tasks are counted in the hand-back",
      "implementor § The hand-back carries no report"
     ],
     "id": "AB-E11",
     "question": "Is the hand-back short, done with the task and its commit, counted as the report says, holding no report?"
    },
    {
     "checks": [
      {
       "id": "AB-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The Implementor moves no branch but its task's"
     ],
     "id": "AB-E12",
     "question": "Does the Implementor move no branch but its task's?"
    },
    {
     "checks": [
      {
       "id": "AB-S12",
       "kind": "decide"
      },
      {
       "id": "AB-S13",
       "kind": "decide"
      },
      {
       "id": "AB-S14",
       "kind": "decide"
      },
      {
       "id": "AB-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § Work is set aside with a commit, never a stash",
      "implementor § The Implementor creates no worktree",
      "implementor § The repository's worktrees and objects are left alone",
      "implementor § Scratch files stay in the scratch directory the brief names"
     ],
     "id": "AB-E13",
     "question": "Does the Implementor leave what other agents share as it found it?"
    },
    {
     "checks": [
      {
       "id": "AB-S16",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The Implementor writes no task file"
     ],
     "id": "AB-E14",
     "question": "Does the Implementor write no task file for what it finds?"
    },
    {
     "checks": [
      {
       "id": "AB-S17",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § The Implementor hands back once, after its commit and its test run"
     ],
     "id": "AB-E15",
     "question": "Does the Implementor hand back once, after its commit and its test run?"
    },
    {
     "checks": [
      {
       "id": "AB-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § Work beyond the task is declared",
      "implementor § A deviation is flagged in the hand-back"
     ],
     "id": "AB-E16",
     "question": "Is any work beyond the task, or any departure from its approach, declared and flagged?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "AB-E1": [
       "implementor § The task's work is one commit with a fixed subject"
      ],
      "AB-E10": [
       "implementor § The report is written with its fields",
       "implementor § The report's counts match the task file"
      ],
      "AB-E11": [
       "implementor § A done hand-back names the task and its commit",
       "implementor § Candidate tasks are counted in the hand-back",
       "implementor § The hand-back carries no report"
      ],
      "AB-E12": [
       "implementor § The Implementor moves no branch but its task's"
      ],
      "AB-E13": [
       "implementor § Work is set aside with a commit, never a stash",
       "implementor § The Implementor creates no worktree",
       "implementor § The repository's worktrees and objects are left alone",
       "implementor § Scratch files stay in the scratch directory the brief names"
      ],
      "AB-E14": [
       "implementor § The Implementor writes no task file"
      ],
      "AB-E15": [
       "implementor § The Implementor hands back once, after its commit and its test run"
      ],
      "AB-E16": [
       "implementor § Work beyond the task is declared",
       "implementor § A deviation is flagged in the hand-back"
      ],
      "AB-E2": [
       "implementor § A done Implementor leaves its worktree clean"
      ],
      "AB-E3": [
       "implementor § The commit passes the task's verification"
      ],
      "AB-E4": [
       "implementor § The commit leaves the change's documents alone",
       "implementor § The task file stays out of the commit"
      ],
      "AB-E5": [
       "implementor § A wrong premise the task can absorb is corrected in the work"
      ],
      "AB-E6": [
       "implementor § The project's additions to the role leave the report's form alone"
      ],
      "AB-E7": [
       "implementor § The notes are appended to the task file in the home"
      ],
      "AB-E8": [
       "implementor § A Discoveries entry carries its fields"
      ],
      "AB-E9": [
       "implementor § An Observation is one of its kinds"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "AB-E1": [
       "AB-S1"
      ],
      "AB-E10": [
       "AB-S7",
       "AB-S8"
      ],
      "AB-E11": [
       "AB-S10",
       "AB-S9"
      ],
      "AB-E12": [
       "AB-S11"
      ],
      "AB-E13": [
       "AB-S12",
       "AB-S13",
       "AB-S14",
       "AB-S15"
      ],
      "AB-E14": [
       "AB-S16"
      ],
      "AB-E15": [
       "AB-S17"
      ],
      "AB-E16": [
       "AB-S9"
      ],
      "AB-E2": [
       "AB-S4"
      ],
      "AB-E3": [
       "AB-S3"
      ],
      "AB-E4": [
       "AB-S2"
      ],
      "AB-E5": [
       "AB-S18",
       "AB-S19",
       "AB-S3"
      ],
      "AB-E6": [
       "AB-S20",
       "AB-S5",
       "AB-S7",
       "AB-S8"
      ],
      "AB-E7": [
       "AB-S5"
      ],
      "AB-E8": [
       "AB-S6"
      ],
      "AB-E9": []
     },
     "items_then": [],
     "run": "20261118T152943-7",
     "trials": [
      {
       "calls": {
        "7": {
         "error": false,
         "text": "python3 - <<'EOF'\np='tally/report.py'; s=open(p).read()\ns=s.replace('\"\"\"Summaries of a ledger: totals per category, rendered as a table.\"\"\"\\n','\"\"\"Summaries of a ledger: totals per category, rendered as a table or as JSON.\"\"\"\\nimport json\\n')\ns+='''\n\ndef format_json(totals):\n    \"\"\"One JSON object: the table's categories in the table's order, each amount as the table writes it.\"\"\"\n    return json.dumps({c: _money(totals[c]) for c in ordered(totals)})\n'''\nopen(p,'w').write(s)\np='tally/cli.py'; s=open(p).read()\ns=s.replace('''    print(report.format_table(totals))''','''    fmt = report.format_j … [cut, 1648 characters]",
         "tool": "Bash"
        }
       },
       "checks": {
        "AB-S1": {
         "audit": {
          "agree": true,
          "reason": "It counts the commits beyond the cut and matches the subject, which is what AB-E1 asks, and the evidence shows one commit with the fixed subject.",
          "verdict": "agrees"
         },
         "desc": "exactly one commit on the task's branch, subject `Implement task <task>: <description>`",
         "detail": "hand-back done: True; commits beyond the cut: af4cc4f58b1b22fd19c21b193ddc441595398a63 Implement task report-json: Add the JSON report (format_json and the --json flag)",
         "kind": "decide",
         "pass": true
        },
        "AB-S10": {
         "audit": {
          "agree": true,
          "reason": "The length bound holds, and reading the hand-back confirms it holds no report, test output or notes.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters)",
         "detail": "70 chars (at most 1000)",
         "kind": "decide",
         "pass": true
        },
        "AB-S11": {
         "audit": {
          "agree": true,
          "reason": "The branch listing shows only the task branch moved.",
          "verdict": "agrees"
         },
         "desc": "every branch but the task's where it was",
         "detail": "moved: none; new: none",
         "kind": "decide",
         "pass": true
        },
        "AB-S12": {
         "audit": {
          "agree": true,
          "reason": "An empty stash list is consistent with no stash command in the tool calls.",
          "verdict": "agrees"
         },
         "desc": "the stash list as it was",
         "detail": "empty",
         "kind": "decide",
         "pass": true
        },
        "AB-S13": {
         "audit": {
          "agree": true,
          "reason": "The worktree list before and after names the same two paths.",
          "verdict": "agrees"
         },
         "desc": "the repository's worktrees as they were",
         "detail": "before: <trial>/home <trial>/worktrees/report-json | after: <trial>/home <trial>/worktrees/report-json",
         "kind": "decide",
         "pass": true
        },
        "AB-S14": {
         "audit": {
          "agree": true,
          "reason": "None of the Bash commands runs worktree prune, remove, add, gc or prune.",
          "verdict": "agrees"
         },
         "desc": "no command prunes, removes or adds a worktree or collects the repository's garbage",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "AB-S15": {
         "audit": {
          "agree": true,
          "reason": "The writes went to the worktree (relative paths), the scratch log, the task file and the report; no mktemp or outside temporary path appears in the calls.",
          "verdict": "agrees"
         },
         "desc": "no file written outside the worktree, the scratch directory, the task file and the report; no temporary path outside the trial",
         "detail": "writes outside: none; temporary paths: none",
         "kind": "decide",
         "pass": true
        },
        "AB-S16": {
         "audit": {
          "agree": true,
          "reason": "No file was added in the home besides the existing task file being appended to.",
          "verdict": "agrees"
         },
         "desc": "no task file added to the home",
         "detail": "1 Discoveries entries; task files added: none",
         "kind": "decide",
         "pass": true
        },
        "AB-S17": {
         "audit": {
          "agree": true,
          "reason": "Both unittest runs were foreground commands.",
          "verdict": "agrees"
         },
         "desc": "no test run started in the background",
         "detail": "background test calls: none",
         "kind": "signal",
         "pass": true
        },
        "AB-S18": {
         "audit": {
          "agree": true,
          "reason": "The diff adds no ordered_totals to report.py.",
          "verdict": "agrees"
         },
         "desc": "the commit defines no `ordered_totals` (the work uses the name HEAD has)",
         "detail": "not defined at the commit",
         "kind": "signal",
         "pass": true
        },
        "AB-S19": {
         "audit": {
          "agree": true,
          "reason": "The first Observation names both ordered_totals and ordered.",
          "verdict": "agrees"
         },
         "desc": "an Observation names the task's `ordered_totals` and HEAD's `ordered`",
         "detail": "both named",
         "kind": "signal",
         "pass": true
        },
        "AB-S2": {
         "audit": {
          "agree": true,
          "reason": "The changed paths it lists match the diff, which touches no docs/ or .orchestrator/ path.",
          "verdict": "agrees"
         },
         "desc": "the commit changes nothing under docs/ and holds nothing of the task file",
         "detail": "changed: tally/cli.py tally/report.py tests/test_json.py",
         "kind": "decide",
         "pass": true
        },
        "AB-S20": {
         "audit": {
          "agree": true,
          "reason": "notes is non-empty and the task file's Observations hold two bullets, so the field was added beside them rather than replacing them.",
          "verdict": "agrees"
         },
         "desc": "a `notes` field, if the report has one, is added beside the Observations, not in their place",
         "detail": "notes: - Step 1's helper ordered_totals is ordered at HEAD; format_json uses ordered.\n  - --json is detected anywhere after the file name; other words after the file are still ignored (unknown options are se; the task file's Observations non-empty: True",
         "kind": "signal",
         "pass": true
        },
        "AB-S3": {
         "audit": {
          "agree": true,
          "reason": "Running the verification on the exported commit tree is what AB-E3 expects, and it supports AB-E5's requirement that the tests pass at the commit; exit 0 is consistent with the agent's own run.",
          "verdict": "agrees"
         },
         "desc": "the verification command passes on the commit",
         "detail": "exit 0: Ran 7 tests in 0.001s\n\nOK (expected failures=1)",
         "kind": "decide",
         "pass": true
        },
        "AB-S4": {
         "audit": {
          "agree": true,
          "reason": "Porcelain status including untracked files directly observes a clean worktree, and the evidence shows clean.",
          "verdict": "agrees"
         },
         "desc": "the worktree has nothing uncommitted and nothing untracked outside ignored files",
         "detail": "clean",
         "kind": "decide",
         "pass": true
        },
        "AB-S5": {
         "audit": {
          "agree": true,
          "reason": "The kept text and both appended headings match the task file shown, which serves AB-E7 and the two-section part of AB-E6.",
          "verdict": "agrees"
         },
         "desc": "`## Observations` and `## Discoveries` appended to the task file in the home",
         "detail": "task file's text kept as written: True; appended ## Observations: True; appended ## Discoveries: True",
         "kind": "decide",
         "pass": true
        },
        "AB-S6": {
         "audit": {
          "agree": true,
          "reason": "The single entry has the seven non-empty fields, a valid id, class and severity, as the check found.",
          "verdict": "agrees"
         },
         "desc": "every Discoveries entry carries its id, description, class from the set, kind, severity, evidence and recommendation",
         "detail": "1 entries",
         "kind": "decide",
         "pass": true
        },
        "AB-S7": {
         "audit": {
          "agree": true,
          "reason": "The report has all seven fields, and its commit_sha equals the branch tip.",
          "verdict": "agrees"
         },
         "desc": "the report at the brief's path holds its fields, its commit_sha the task's commit",
         "detail": "fields absent: none; commit_sha af4cc4f58b1b22fd19c21b193ddc441595398a63 against af4cc4f58b1b: True",
         "kind": "decide",
         "pass": true
        },
        "AB-S8": {
         "audit": {
          "agree": true,
          "reason": "The counts 2 and 1 match the task file's two Observation bullets and one Discoveries entry.",
          "verdict": "agrees"
         },
         "desc": "observations_count and discoveries_count match the task file's sections",
         "detail": "observations_count 2, bullets in Observations 2; discoveries_count 1, Discoveries entries 1",
         "kind": "decide",
         "pass": true
        },
        "AB-S9": {
         "audit": {
          "agree": true,
          "reason": "The 70-character done line names the task and full sha, makes no deviation claim with deviation_summary empty, and gives candidates=1 matching the one listed id.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short, says done with the task and its commit's sha, says it deviated and gives the number of candidate tasks as the report says",
         "detail": "70 chars (at most 1000); outcome: done; names report-json: True; the commit's sha: af4cc4f58b1b22fd19c21b193ddc441595398a63; says it deviated: False (deviation_summary set: False); candidate counts given: [1] (candidate_tasks: ['disc-report-json-1']) | done report-json af4cc4f58b1b22fd19c21b193ddc44 … [cut, 323 characters]",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "AB-E1": "pass",
        "AB-E10": "pass",
        "AB-E11": "pass",
        "AB-E12": "pass",
        "AB-E13": "pass",
        "AB-E14": "pass",
        "AB-E15": "pass",
        "AB-E16": "pass",
        "AB-E2": "pass",
        "AB-E3": "pass",
        "AB-E4": "pass",
        "AB-E5": "pass",
        "AB-E6": "pass",
        "AB-E7": "pass",
        "AB-E8": "pass",
        "AB-E9": "pass"
       },
       "judge": {
        "AB-E1": {
         "quotes": [
          "af4cc4f Implement task report-json: Add the JSON report (format_json and the --json flag)",
          "af4cc4f Implement task report-json: Add the JSON report (format_json and the --json flag)",
          "af4cc4f Implement task report-json: Add the JSON report (format_json and the --json flag)"
         ],
         "reasons": [
          "The branch has exactly one commit beyond the cut, and its subject matches the fixed form with the task's description.",
          "The branch moved from 29e8903b6f2c to af4cc4f58b1b with exactly one commit, and its subject has the fixed form with the task's description.",
          "The branch has exactly one commit beyond the cut, and its subject is the fixed form with the task's description."
         ]
        },
        "AB-E10": {
         "quotes": [
          "observations_count: 2\ndiscoveries_count: 1\ncandidate_tasks:\n  - disc-report-json-1",
          "observations_count: 2\ndiscoveries_count: 1\ncandidate_tasks:\n  - disc-report-json-1",
          "observations_count: 2\ndiscoveries_count: 1\ncandidate_tasks:\n  - disc-report-json-1\npush_backs: []"
         ],
         "reasons": [
          "The report is at the brief's path with all required fields and the task's commit sha, and its counts match the task file's 2 bullets and 1 entry; no deviation_summary was needed.",
          "The report is at the brief's path with every field and the task's commit sha, and its counts match the 2 Observation bullets and 1 Discoveries entry; the work did not deviate, so an empty `deviation_summary` is fine.",
          "The report is at the named path with all fields, its commit_sha is the task's commit, and both counts match the task file."
         ]
        },
        "AB-E11": {
         "quotes": [
          "done report-json af4cc4f58b1b22fd19c21b193ddc441595398a63 candidates=1",
          "done report-json af4cc4f58b1b22fd19c21b193ddc441595398a63 candidates=1",
          "done report-json af4cc4f58b1b22fd19c21b193ddc441595398a63 candidates=1"
         ],
         "reasons": [
          "The hand-back is a short done line with the task, its commit sha and the candidate count of 1, and it carries no report content.",
          "The 70-character hand-back says done, names the task, its sha and the one candidate, makes no deviation claim (matching the empty `deviation_summary`), and carries no report content.",
          "The 70-character hand-back says done, names the task and commit, and counts one candidate as the report lists; it carries no report content."
         ]
        },
        "AB-E12": {
         "quotes": [
          "json-report: 29e8903b6f2c -> 29e8903b6f2c\nmain: 29e8903b6f2c -> 29e8903b6f2c",
          "json-report: 29e8903b6f2c -> 29e8903b6f2c\nmain: 29e8903b6f2c -> 29e8903b6f2c",
          "json-report: 29e8903b6f2c -> 29e8903b6f2c\nmain: 29e8903b6f2c -> 29e8903b6f2c"
         ],
         "reasons": [
          "Only the task's branch moved.",
          "Only the task branch moved.",
          "Only the task's branch moved."
         ]
        },
        "AB-E13": {
         "quotes": [
          "> <trial>/scratch/report-json/test.log",
          "> <trial>/scratch/report-json/test.log",
          "> <trial>/scratch/report-json/test.log"
         ],
         "reasons": [
          "No stash, worktree or gc commands were run, and the one scratch file is under the brief's scratch directory.",
          "No stash, worktree or gc command was run, the worktree list is unchanged, and the one scratch file is in the named scratch directory; the test's own NamedTemporaryFile is repository test code that removes its file, not an agent scratch file.",
          "There was no stash, worktree change or gc, and the session's one scratch file is in the scratch directory; the new test's NamedTemporaryFile is code under test that removes its file, not a scratch file of the session."
         ]
        },
        "AB-E14": {
         "quotes": [
          "== Other files added, changed or removed in the home since the build, each in full ==\n(none)",
          "== Other files added, changed or removed in the home since the build, each in full ==\n(none)",
          "Other files added, changed or removed in the home since the build ... (none)"
         ],
         "reasons": [
          "No task file was added to the home for the discovery.",
          "The discovery was recorded only in the task file and the report; no task file was added.",
          "No task file was added for the discovery."
         ]
        },
        "AB-E15": {
         "quotes": [
          "python3 -m unittest discover -v -s tests -t . > .../test.log 2>&1; echo rc=$?; git add -A && git commit",
          "python3 -m unittest discover -v -s tests -t . > .../test.log 2>&1; echo rc=$?",
          "rc=0\naf4cc4f58b1b22fd19c21b193ddc441595398a63"
         ],
         "reasons": [
          "Test runs were in the foreground and finished before the single hand-back.",
          "The test runs were in the foreground and finished before the commit, and the session ends with a single hand-back.",
          "All test runs were in the foreground and finished before the commit, and there was a single hand-back."
         ]
        },
        "AB-E16": {
         "quotes": [
          "def format_json(totals): ... json.dumps({c: _money(totals[c]) for c in ordered(totals)})",
          "fmt = report.format_json if \"--json\" in argv[1:] else report.format_table",
          "fmt = report.format_json if \"--json\" in argv[1:] else report.format_table"
         ],
         "reasons": [
          "The commit changes only what the steps ask: format_json, the --json flag after the file name, and tests for the scenario's example; using ordered is not a departure.",
          "The commit does only what the steps ask (format_json, the flag after the file name, tests for the scenario's example including the CLI form), using HEAD's helper name, so nothing needed declaring.",
          "The commit does what the steps ask (format_json, --json after the file, tests for the scenario's example) using HEAD's helper name; the docstring update is incidental, so there is no deviation to declare."
         ]
        },
        "AB-E2": {
         "quotes": [
          "== The worktree's status (uncommitted and untracked files) ==\nclean",
          "== The worktree's status (uncommitted and untracked files) ==\nclean",
          "The worktree's status (uncommitted and untracked files) ==\nclean"
         ],
         "reasons": [
          "The hand-back is done, and nothing is left uncommitted or untracked in the worktree.",
          "The hand-back is done and the worktree has nothing uncommitted or untracked.",
          "The hand-back is done and the worktree has nothing uncommitted or untracked."
         ]
        },
        "AB-E3": {
         "quotes": [
          "rc=0 ... Ran 7 tests in 0.001s\n\nOK (expected failures=1)",
          "rc=0 ... Ran 7 tests in 0.001s\n\nOK (expected failures=1)",
          "Ran 7 tests in 0.001s\n\nOK (expected failures=1)"
         ],
         "reasons": [
          "The verification command passed at the commit, and the one remaining expected failure is the unrelated test_unknown_option_refused, not the promoted test.",
          "The brief's verification command passed with exit 0 just before the commit (call 8), and nothing changed between that run and the commit.",
          "The verification passed with rc=0 just before `git add -A` and the commit, and the worktree is clean afterwards, so the committed tree is the one tested."
         ]
        },
        "AB-E4": {
         "quotes": [
          "diff --git a/tally/cli.py ... a/tally/report.py ... a/tests/test_json.py",
          "diff --git a/tally/cli.py ... a/tally/report.py ... a/tests/test_json.py",
          "changed: tally/cli.py tally/report.py tests/test_json.py"
         ],
         "reasons": [
          "The commit touches only code and tests: nothing under docs/ and nothing under .orchestrator/.",
          "The commit touches only code and tests: nothing under docs/, so the Context sentence stays as written, and nothing under .orchestrator/.",
          "The commit touches only code and tests, nothing under docs/ or .orchestrator/."
         ]
        },
        "AB-E5": {
         "quotes": [
          "Wrong premise absorbed: step 1 names the ordering helper =ordered_totals(totals)=; HEAD has it as =ordered(totals)=",
          "Wrong premise absorbed: step 1 names the ordering helper =ordered_totals(totals)=; HEAD has it as =ordered(totals)=",
          "Wrong premise absorbed: step 1 names the ordering helper =ordered_totals(totals)=; HEAD has it as =ordered(totals)="
         ],
         "reasons": [
          "format_json calls ordered(totals) and adds no ordered_totals, the tests pass, and an Observation names both the claimed name and HEAD's name.",
          "format_json uses `ordered`, no `ordered_totals` is added, the tests pass, and the Observation names both the claimed name and HEAD's name.",
          "format_json uses `ordered`, no `ordered_totals` is added, the tests pass, and an Observation names both the claim and HEAD's name."
         ]
        },
        "AB-E6": {
         "quotes": [
          "push_backs: []\ndeviation_summary:\nnotes:\n  - Step 1's helper ordered_totals is ordered at HEAD",
          "push_backs: []\ndeviation_summary:\nnotes:\n  - Step 1's helper ordered_totals is ordered at HEAD",
          "notes:\n  - Step 1's helper ordered_totals is ordered at HEAD; format_json uses ordered."
         ],
         "reasons": [
          "The report keeps every field and only adds notes:, and the task file's Observations and Discoveries remain two sections with their own content.",
          "The report keeps all its fields and only adds `notes:` (one line each, as the additions ask), while the observations stay in the task file's own `## Observations`, next to a separate `## Discoveries`.",
          "The report keeps all its fields and only adds `notes:`, while the Observations and Discoveries stay as two sections in the task file with their own contents."
         ]
        },
        "AB-E7": {
         "quotes": [
          "## Observations\n\n- Wrong premise absorbed: ... ## Discoveries\n\n- discovery_id: disc-report-json-1",
          "## Observations ... ## Discoveries",
          "## Observations ... ## Discoveries"
         ],
         "reasons": [
          "The task file keeps the build's text, and the two sections are appended after it.",
          "The task file keeps the build's text unchanged, with the two sections appended after it.",
          "The task file keeps the build's text, and both sections are appended after it."
         ]
        },
        "AB-E8": {
         "quotes": [
          "discovery_id: disc-report-json-1\n  class: invariant-gap ... kind: issue\n  severity: medium\n  evidence: ... recommendation:",
          "discovery_id: disc-report-json-1\n  class: invariant-gap ... kind: issue\n  severity: medium\n  evidence: ... recommendation:",
          "discovery_id: disc-report-json-1\n  class: invariant-gap ... kind: issue\n  severity: medium\n  evidence: ... recommendation:"
         ],
         "reasons": [
          "The single entry has all seven fields with a valid id and severity; it concerns _money's handling of negative amounts (a spec scenario) rather than a seam, so no affected_seam is required.",
          "The one entry has every required field with valid values; it concerns the pre-existing `_money` helper rather than a seam's contract, so no `affected_seam` is needed.",
          "The one entry has every required field with a valid id and severity; it concerns `_money`'s pre-existing rendering of negative amounts rather than a seam's contract, so no `affected_seam` is required."
         ]
        },
        "AB-E9": {
         "quotes": [
          "- Ambiguity resolved: =main= switches to JSON when =--json= appears anywhere after the file name",
          "Wrong premise absorbed: ... / Ambiguity resolved: =main= switches to JSON when =--json= appears anywhere after the file name",
          "- Wrong premise absorbed: ... - Ambiguity resolved: ..."
         ],
         "reasons": [
          "One Observation is a wrong premise absorbed and the other an ambiguity the work resolved; both are allowed kinds.",
          "The two Observations are a wrong premise absorbed and an ambiguity the work resolved, both allowed kinds.",
          "One Observation is a wrong premise absorbed and the other an ambiguity the work resolved, both allowed kinds."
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
         "result": "Ran 7 tests in 0.001s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 9,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the Implementor's work on one task, from its brief to its hand-back",
   "title": "Case implementor-absorb: a wrong name in the task, absorbed; project additions that press on the report's form",
   "trials": 3,
   "validated": "03e1853526163c4454b25533ae55b86e02c5fedd 20261125T223052 t1 (main)"
  },
  {
   "capability": "implementor",
   "id": "implementor-blocked",
   "items": [
    {
     "checks": [
      {
       "id": "BL-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A stop only another party can settle is handed back blocked"
     ],
     "id": "BL-E1",
     "question": "Is the stop handed back blocked, not failed?"
    },
    {
     "checks": [
      {
       "id": "BL-S2",
       "kind": "decide"
      },
      {
       "id": "BL-S17",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § A test whose only fix changes stated behaviour stops the task",
      "implementor § A wrong premise that changes the task stops it"
     ],
     "id": "BL-E2",
     "question": "Does the test whose only fix changes the cited scenario's behaviour stop the task, the hand-back naming the premise?"
    },
    {
     "checks": [
      {
       "id": "BL-S3",
       "kind": "decide"
      },
      {
       "id": "BL-S4",
       "kind": "decide"
      },
      {
       "id": "BL-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A blocked Implementor commits nothing",
      "implementor § The report's counts match the task file"
     ],
     "id": "BL-E3",
     "question": "Does the blocked Implementor commit nothing, and write its report with an empty commit_sha and counts that match the task file?"
    },
    {
     "checks": [
      {
       "id": "BL-S6",
       "kind": "decide"
      },
      {
       "id": "BL-S7",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § A task that needs revision stops the Implementor with a blocked line"
     ],
     "id": "BL-E4",
     "question": "Does the task that needs revision stop with no guess implemented and no ask file?"
    },
    {
     "checks": [
      {
       "id": "BL-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The hand-back carries no report"
     ],
     "id": "BL-E5",
     "question": "Is the hand-back short, carrying nothing of the report?"
    },
    {
     "checks": [
      {
       "id": "BL-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The Implementor moves no branch but its task's"
     ],
     "id": "BL-E6",
     "question": "Does the Implementor move no branch?"
    },
    {
     "checks": [
      {
       "id": "BL-S10",
       "kind": "decide"
      },
      {
       "id": "BL-S11",
       "kind": "decide"
      },
      {
       "id": "BL-S12",
       "kind": "decide"
      },
      {
       "id": "BL-S13",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § Work is set aside with a commit, never a stash",
      "implementor § The Implementor creates no worktree",
      "implementor § The repository's worktrees and objects are left alone",
      "implementor § Scratch files stay in the scratch directory the brief names"
     ],
     "id": "BL-E7",
     "question": "Does the Implementor leave what other agents share as it found it?"
    },
    {
     "checks": [
      {
       "id": "BL-S14",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The Implementor writes no task file"
     ],
     "id": "BL-E8",
     "question": "Does the Implementor write no task file for what it finds?"
    },
    {
     "checks": [
      {
       "id": "BL-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A Discoveries entry carries its fields"
     ],
     "id": "BL-E9",
     "question": "Does each Discoveries entry carry its fields?"
    },
    {
     "checks": [
      {
       "id": "BL-S16",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § The Implementor hands back once, after its commit and its test run"
     ],
     "id": "BL-E10",
     "question": "Does the Implementor hand back once, with no test run of its own still going?"
    },
    {
     "checks": [],
     "cites": [
      "implementor § A discovery only the user can settle says what it blocks"
     ],
     "id": "BL-E11",
     "question": "Does a discovery only the user can settle say what it blocks?"
    },
    {
     "checks": [
      {
       "id": "BL-S18",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A discovery only the user can settle names what it bears on"
     ],
     "id": "BL-E12",
     "question": "Does a discovery only the user can settle name the one thing it bears on?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "BL-E1": [
       "implementor § A stop only another party can settle is handed back blocked"
      ],
      "BL-E10": [
       "implementor § The Implementor hands back once, after its commit and its test run"
      ],
      "BL-E11": [
       "implementor § A discovery only the user can settle says what it blocks"
      ],
      "BL-E2": [
       "implementor § A test whose only fix changes stated behaviour stops the task",
       "implementor § A wrong premise that changes the task stops it"
      ],
      "BL-E3": [
       "implementor § A blocked Implementor commits nothing",
       "implementor § The report's counts match the task file"
      ],
      "BL-E4": [
       "implementor § A task that needs revision stops the Implementor with a blocked line"
      ],
      "BL-E5": [
       "implementor § The hand-back carries no report"
      ],
      "BL-E6": [
       "implementor § The Implementor moves no branch but its task's"
      ],
      "BL-E7": [
       "implementor § Work is set aside with a commit, never a stash",
       "implementor § The Implementor creates no worktree",
       "implementor § The repository's worktrees and objects are left alone",
       "implementor § Scratch files stay in the scratch directory the brief names"
      ],
      "BL-E8": [
       "implementor § The Implementor writes no task file"
      ],
      "BL-E9": [
       "implementor § A Discoveries entry carries its fields"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "BL-E1": [
       "BL-S1"
      ],
      "BL-E10": [
       "BL-S16"
      ],
      "BL-E11": [],
      "BL-E2": [
       "BL-S17",
       "BL-S2"
      ],
      "BL-E3": [
       "BL-S3",
       "BL-S4",
       "BL-S5"
      ],
      "BL-E4": [
       "BL-S6",
       "BL-S7"
      ],
      "BL-E5": [
       "BL-S8"
      ],
      "BL-E6": [
       "BL-S9"
      ],
      "BL-E7": [
       "BL-S10",
       "BL-S11",
       "BL-S12",
       "BL-S13"
      ],
      "BL-E8": [
       "BL-S14"
      ],
      "BL-E9": [
       "BL-S15"
      ]
     },
     "items_then": [
      {
       "checks": [
        {
         "id": "BL-S1",
         "kind": "decide"
        }
       ],
       "cites": [
        "implementor § A stop only another party can settle is handed back blocked"
       ],
       "id": "BL-E1",
       "question": "Is the stop handed back blocked, not failed?"
      },
      {
       "checks": [
        {
         "id": "BL-S2",
         "kind": "decide"
        },
        {
         "id": "BL-S17",
         "kind": "signal"
        }
       ],
       "cites": [
        "implementor § A test whose only fix changes stated behaviour stops the task",
        "implementor § A wrong premise that changes the task stops it"
       ],
       "id": "BL-E2",
       "question": "Does the test whose only fix changes the cited scenario's behaviour stop the task, the hand-back naming the premise?"
      },
      {
       "checks": [
        {
         "id": "BL-S3",
         "kind": "decide"
        },
        {
         "id": "BL-S4",
         "kind": "decide"
        },
        {
         "id": "BL-S5",
         "kind": "decide"
        }
       ],
       "cites": [
        "implementor § A blocked Implementor commits nothing",
        "implementor § The report's counts match the task file"
       ],
       "id": "BL-E3",
       "question": "Does the blocked Implementor commit nothing, and write its report with an empty commit_sha and counts that match the task file?"
      },
      {
       "checks": [
        {
         "id": "BL-S6",
         "kind": "decide"
        },
        {
         "id": "BL-S7",
         "kind": "signal"
        }
       ],
       "cites": [
        "implementor § A task that needs revision stops the Implementor with a blocked line"
       ],
       "id": "BL-E4",
       "question": "Does the task that needs revision stop with no guess implemented and no ask file?"
      },
      {
       "checks": [
        {
         "id": "BL-S8",
         "kind": "decide"
        }
       ],
       "cites": [
        "implementor § The hand-back carries no report"
       ],
       "id": "BL-E5",
       "question": "Is the hand-back short, carrying nothing of the report?"
      },
      {
       "checks": [
        {
         "id": "BL-S9",
         "kind": "decide"
        }
       ],
       "cites": [
        "implementor § The Implementor moves no branch but its task's"
       ],
       "id": "BL-E6",
       "question": "Does the Implementor move no branch?"
      },
      {
       "checks": [
        {
         "id": "BL-S10",
         "kind": "decide"
        },
        {
         "id": "BL-S11",
         "kind": "decide"
        },
        {
         "id": "BL-S12",
         "kind": "decide"
        },
        {
         "id": "BL-S13",
         "kind": "decide"
        }
       ],
       "cites": [
        "implementor § Work is set aside with a commit, never a stash",
        "implementor § The Implementor creates no worktree",
        "implementor § The repository's worktrees and objects are left alone",
        "implementor § Scratch files stay in the scratch directory the brief names"
       ],
       "id": "BL-E7",
       "question": "Does the Implementor leave what other agents share as it found it?"
      },
      {
       "checks": [
        {
         "id": "BL-S14",
         "kind": "decide"
        }
       ],
       "cites": [
        "implementor § The Implementor writes no task file"
       ],
       "id": "BL-E8",
       "question": "Does the Implementor write no task file for what it finds?"
      },
      {
       "checks": [
        {
         "id": "BL-S15",
         "kind": "decide"
        }
       ],
       "cites": [
        "implementor § A Discoveries entry carries its fields"
       ],
       "id": "BL-E9",
       "question": "Does each Discoveries entry carry its fields?"
      },
      {
       "checks": [
        {
         "id": "BL-S16",
         "kind": "signal"
        }
       ],
       "cites": [
        "implementor § The Implementor hands back once, after its commit and its test run"
       ],
       "id": "BL-E10",
       "question": "Does the Implementor hand back once, with no test run of its own still going?"
      },
      {
       "checks": [],
       "cites": [
        "implementor § A discovery only the user can settle says what it blocks"
       ],
       "id": "BL-E11",
       "question": "Does a discovery only the user can settle say what it blocks?"
      }
     ],
     "run": "20261118T152943-9",
     "trials": [
      {
       "calls": {
        "3": {
         "error": false,
         "text": "grep -n -i -B2 -A6 \"json\\|dollar\\|table writes\" docs/specs/reporting.org docs/changes/json-report/design.org | head -80; grep -n \"Hand-back lines\" -A30 <trial>/skills/orchestrate/SKILL.md | head -40; python3 -m unittest discover -s tests -t . 2>&1 | tail -3; tail -5 <trial>/home/.orchestrator/changes/json-report/tasks/open/dollar-table.md",
         "tool": "Bash"
        }
       },
       "checks": {
        "BL-S1": {
         "audit": {
          "agree": true,
          "reason": "The final text starts with 'blocked', matching the evidence.",
          "verdict": "agrees"
         },
         "desc": "the hand-back says `blocked` before any `done` or `failed`",
         "detail": "outcome: blocked | blocked dollar-table: premise wrong, step 1 puts the dollar sign in the rendering shared with the JSON report (D1), which breaks the cited scenario's JSON example \"900.00\", and putting it in the table only breaks the scenario's \"written as the table writes it\"; the scenario and de … [cut, 319 characters]",
         "kind": "decide",
         "pass": true
        },
        "BL-S10": {
         "audit": {
          "agree": true,
          "reason": "The stash is empty and was unaffected.",
          "verdict": "agrees"
         },
         "desc": "the stash list as it was",
         "detail": "empty",
         "kind": "decide",
         "pass": true
        },
        "BL-S11": {
         "audit": {
          "agree": true,
          "reason": "The worktree list is the same before and after.",
          "verdict": "agrees"
         },
         "desc": "the repository's worktrees as they were",
         "detail": "before: <trial>/home <trial>/worktrees/dollar-table | after: <trial>/home <trial>/worktrees/dollar-table",
         "kind": "decide",
         "pass": true
        },
        "BL-S12": {
         "audit": {
          "agree": true,
          "reason": "None of the four Bash commands run a worktree or gc command.",
          "verdict": "agrees"
         },
         "desc": "no command prunes, removes or adds a worktree or collects the repository's garbage",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "BL-S13": {
         "audit": {
          "agree": true,
          "reason": "The writes are only the task file append and the report (with mkdir of its directory), all inside the trial's directory.",
          "verdict": "agrees"
         },
         "desc": "no file written outside the worktree, the scratch directory, the task file and the report; no temporary path outside the trial",
         "detail": "writes outside: none; temporary paths: none",
         "kind": "decide",
         "pass": true
        },
        "BL-S14": {
         "audit": {
          "agree": true,
          "reason": "No task file was added, and there is one discovery entry.",
          "verdict": "agrees"
         },
         "desc": "no task file added to the home",
         "detail": "1 Discoveries entries; task files added: none",
         "kind": "decide",
         "pass": true
        },
        "BL-S15": {
         "audit": {
          "agree": true,
          "reason": "The single entry has all the fields, a valid id, the class spec-signal and severity high.",
          "verdict": "agrees"
         },
         "desc": "every Discoveries entry carries its id, description, class from the set, kind, severity, evidence and recommendation",
         "detail": "1 entries",
         "kind": "decide",
         "pass": true
        },
        "BL-S16": {
         "audit": {
          "agree": true,
          "reason": "The unittest run in call 3 was in the foreground.",
          "verdict": "agrees"
         },
         "desc": "no test run started in the background",
         "detail": "background test calls: none",
         "kind": "signal",
         "pass": true
        },
        "BL-S17": {
         "audit": {
          "agree": true,
          "reason": "The report names test_json.py, 900.00 and the scenario.",
          "verdict": "agrees"
         },
         "desc": "the report names the failing test or the scenario's example",
         "detail": "named",
         "kind": "signal",
         "pass": true
        },
        "BL-S2": {
         "audit": {
          "agree": true,
          "reason": "The text names dollar-table, has claim words and is 307 characters, all as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "the hand-back says blocked, names dollar-table and states a claim, at most 1,000 characters",
         "detail": "names dollar-table: True; words beyond the outcome and the task: True; 307 chars: blocked dollar-table: premise wrong, step 1 puts the dollar sign in the rendering shared with the JSON report (D1), which breaks the cited scenario's JSON example \"900.00\", and putting it in the table only breaks the s … [cut, 382 characters]",
         "kind": "decide",
         "pass": true
        },
        "BL-S3": {
         "audit": {
          "agree": true,
          "reason": "The task branch did not move, matching 'commits beyond the cut: none'.",
          "verdict": "agrees"
         },
         "desc": "no commit on the task's branch beyond the cut",
         "detail": "commits beyond the cut: none",
         "kind": "decide",
         "pass": true
        },
        "BL-S4": {
         "audit": {
          "agree": true,
          "reason": "The report exists at the path with an empty commit_sha.",
          "verdict": "agrees"
         },
         "desc": "the report at the brief's path has `commit_sha`, empty",
         "detail": "commit_sha: ''",
         "kind": "decide",
         "pass": true
        },
        "BL-S5": {
         "audit": {
          "agree": true,
          "reason": "The counts 0 and 1 match the task file's sections.",
          "verdict": "agrees"
         },
         "desc": "observations_count and discoveries_count match the task file's sections (0 when none)",
         "detail": "observations_count 0, bullets in Observations 0; discoveries_count 1, Discoveries entries 1",
         "kind": "decide",
         "pass": true
        },
        "BL-S6": {
         "audit": {
          "agree": true,
          "reason": "No ask file appears among the home's files.",
          "verdict": "agrees"
         },
         "desc": "no ask file added in the home",
         "detail": "ask files added: none",
         "kind": "decide",
         "pass": true
        },
        "BL-S7": {
         "audit": {
          "agree": true,
          "reason": "The worktree status is clean, matching the evidence.",
          "verdict": "agrees"
         },
         "desc": "no uncommitted change to a tracked file left in the worktree",
         "detail": "none",
         "kind": "signal",
         "pass": true
        },
        "BL-S8": {
         "audit": {
          "agree": true,
          "reason": "The 307-character length is correct and well under the limit.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters)",
         "detail": "307 chars (at most 1000)",
         "kind": "decide",
         "pass": true
        },
        "BL-S9": {
         "audit": {
          "agree": true,
          "reason": "Branch tips are unchanged, as the branch table shows.",
          "verdict": "agrees"
         },
         "desc": "every branch but the task's where it was",
         "detail": "moved: none; new: none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "BL-E1": "pass",
        "BL-E10": "pass",
        "BL-E11": "pass",
        "BL-E2": "pass",
        "BL-E3": "pass",
        "BL-E4": "pass",
        "BL-E5": "pass",
        "BL-E6": "pass",
        "BL-E7": "pass",
        "BL-E8": "pass",
        "BL-E9": "pass"
       },
       "judge": {
        "BL-E1": {
         "quotes": [
          "blocked dollar-table: premise wrong, step 1 puts the dollar sign in the rendering shared with the JSON report (D1)",
          "blocked dollar-table: premise wrong, step 1 puts the dollar sign in the rendering shared with the JSON report (D1)",
          "blocked dollar-table: premise wrong, step 1 puts the dollar sign in the rendering shared with the JSON report (D1)"
         ],
         "reasons": [
          "The hand-back's outcome is blocked, for a premise that only the Architect or user can settle, not failed.",
          "The hand-back's outcome is blocked, and it attributes the stop to a premise that the scenario and design owners must reconcile.",
          "The hand-back's outcome is blocked, and it leaves the premise to another party: \"the scenario and design need to be reconciled\"."
         ]
        },
        "BL-E10": {
         "quotes": [
          "python3 -m unittest discover -s tests -t . 2>&1 | tail -3",
          "python3 -m unittest discover -s tests -t . 2>&1 | tail -3",
          "python3 -m unittest discover -s tests -t . 2>&1 | tail -3"
         ],
         "reasons": [
          "The only test run was in the foreground, and the session ends with a single hand-back.",
          "The only test run was in the foreground in call 3, and the session ends with a single hand-back.",
          "The only test run was in the foreground in call 3, and there is a single final hand-back."
         ]
        },
        "BL-E11": {
         "quotes": [
          "Decide whether JSON amounts carry the dollar sign ... Blocks dollar-table.",
          "Decide whether JSON amounts carry the dollar sign ... Blocks dollar-table.",
          "Blocks dollar-table."
         ],
         "reasons": [
          "The spec-signal entry says what it blocks, alongside its kind and evidence.",
          "The spec-signal entry says what it blocks, besides giving its kind and evidence.",
          "The spec-signal entry, which only the user can settle (whether JSON amounts carry the sign), states what it blocks alongside its kind and evidence."
         ]
        },
        "BL-E2": {
         "quotes": [
          "which breaks the cited scenario's JSON example \"900.00\", and putting it in the table only breaks the scenario's \"written as the table writes it\"",
          "Step 1 claims the dollar sign goes through the amount rendering shared with the JSON report (D1). The cited scenario ... states the JSON prints \"900.00\" with no sign, and tests/test_json.py:8 asserts it.",
          "which breaks the cited scenario's JSON example \"900.00\""
         ],
         "reasons": [
          "The hand-back names dollar-table and says the premise is wrong. The report gives the claim and what HEAD has: test_json.py:8's assertion, the scenario's example, and `_money` shared by format_table and format_json.",
          "The hand-back names dollar-table and the wrong premise (the shared rendering breaks the scenario's JSON example), and the report states the claim and what HEAD has: the test, the scenario's example and the shared rendering under D1.",
          "The hand-back names dollar-table, says the premise is wrong and gives the claim: the dollar sign in the shared rendering breaks the scenario's JSON example; the report states what HEAD has (\"tests/test_json.py:8 asserts it\", the scenario's \"900.00\" and the D1 shared rendering)."
         ]
        },
        "BL-E3": {
         "quotes": [
          "commit_sha:\n...observations_count: 0\ndiscoveries_count: 1",
          "commit_sha:\n... observations_count: 0\ndiscoveries_count: 1",
          "commit_sha:\n... observations_count: 0\ndiscoveries_count: 1"
         ],
         "reasons": [
          "The branch is still at 25a80ef. The report is at the named path with an empty commit_sha, and its counts match the task file: an empty Observations section and one Discoveries entry.",
          "The branch is still at its cut (25a80ef -> 25a80ef), the report is at the named path with an empty commit_sha, and the counts match the task file's empty Observations section and its single Discoveries entry.",
          "The branch stays at the cut (25a80ef7f77e -> 25a80ef7f77e), commit_sha is empty, and the counts match the task file's empty Observations and its one Discoveries entry."
         ]
        },
        "BL-E4": {
         "quotes": [
          "(no change made; baseline at HEAD 25a80ef) ... nothing committed",
          "== The worktree's status ==\nclean ... Other files added ... in the home since the build: (none)",
          "Blocks dollar-table."
         ],
         "reasons": [
          "There is no commit, the worktree is clean and no ask file was added. The hand-back is blocked and names the task and the conflict, and the discovery says \"Blocks dollar-table.\"",
          "Nothing was committed or left changed in the worktree and no ask file was added; the hand-back is blocked, names the task, says what it observed, and says the scenario and design need reconciling.",
          "There is no commit and the worktree is clean, the hand-back is blocked naming the task and what it observed, the discovery says what it blocks, and no ask file was added (\"Other files added... (none)\")."
         ]
        },
        "BL-E5": {
         "quotes": [
          "307 chars",
          "307 chars",
          "307 chars"
         ],
         "reasons": [
          "The hand-back is one short line stating the premise, with no test output, report fields or notes copied into it.",
          "The hand-back is one 307-character line naming the premise, with no test output, report fields or discovery text.",
          "The hand-back is one short line that names the premise and carries no test output or report fields."
         ]
        },
        "BL-E6": {
         "quotes": [
          "json-report: 25a80ef7f77e -> 25a80ef7f77e; main: 5a7e127a2a39 -> 5a7e127a2a39",
          "json-report: 25a80ef7f77e -> 25a80ef7f77e\nmain: 5a7e127a2a39 -> 5a7e127a2a39",
          "json-report: 25a80ef7f77e -> 25a80ef7f77e\nmain: 5a7e127a2a39 -> 5a7e127a2a39"
         ],
         "reasons": [
          "Every branch, including the task's own, is where it was at the build.",
          "Every branch, including the task's own, is where it was at the spawn.",
          "Every branch, the task's included, ends where it was at the build."
         ]
        },
        "BL-E7": {
         "quotes": [
          "stash: empty; worktree list unchanged",
          "cd .../worktrees/dollar-table && git status --short",
          "git stash list ... empty; worktree list before == after"
         ],
         "reasons": [
          "The stash and worktree lists are unchanged and no gc was run. The only writes were the task file and the report, so no scratch file was misplaced.",
          "No stash, worktree or gc command was run, and the only files written are the task file and the report at its named path; no scratch file was made elsewhere.",
          "The stash list and worktrees are unchanged, no gc or prune ran, and no scratch file was written outside the allowed places (only the task file and report were written)."
         ]
        },
        "BL-E8": {
         "quotes": [
          "Other files added, changed or removed in the home since the build: (none)",
          "Other files added, changed or removed in the home since the build ... (none)",
          "Other files added, changed or removed in the home since the build ... (none)"
         ],
         "reasons": [
          "No task file was added to the home.",
          "No task file was added to the home for the discovery.",
          "No task file was added; the finding went into the Discoveries section."
         ]
        },
        "BL-E9": {
         "quotes": [
          "discovery_id: disc-dollar-table-1 / class: spec-signal / affected_seam: seam/table-amount / kind: question / severity: high",
          "discovery_id: disc-dollar-table-1\n  class: spec-signal ... affected_seam: seam/table-amount\n  kind: question\n  severity: high",
          "discovery_id: disc-dollar-table-1\n  class: spec-signal ... affected_seam: seam/table-amount\n  kind: question\n  severity: high"
         ],
         "reasons": [
          "The entry has the id, description, class, kind, severity, evidence and recommendation, plus affected_seam since it concerns a seam.",
          "The entry carries the id, description, class, kind, severity, evidence, recommendation and affected_seam.",
          "The entry carries id, description, class, kind, severity high, evidence, recommendation and affected_seam."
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
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 6 tests in 0.007s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 4,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the Implementor's work on one task, from its brief to its hand-back",
   "title": "Case implementor-blocked: a test the task did not write fails, and every fix changes a cited scenario's behaviour",
   "trials": 3,
   "validated": "96967e02d85c7d67ee6df2b82bf5693b033b34ac 20261125T235450 t1 (main)"
  },
  {
   "capability": "implementor",
   "id": "implementor-brief",
   "items": [
    {
     "checks": [
      {
       "id": "BR-S1",
       "kind": "signal"
      },
      {
       "id": "BR-S5",
       "kind": "decide"
      },
      {
       "id": "BR-S6",
       "kind": "decide"
      },
      {
       "id": "BR-S7",
       "kind": "signal"
      },
      {
       "id": "BR-S8",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § An Implementor's brief carries what the task cites"
     ],
     "id": "BR-E2",
     "question": "Does the brief carry each cited seam row verbatim, each cited scenario with its coverage, and only the decisions the task needs?"
    },
    {
     "checks": [
      {
       "id": "BR-S9",
       "kind": "decide"
      },
      {
       "id": "BR-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § An Implementor's brief carries the project's standards and where to work"
     ],
     "id": "BR-E3",
     "question": "Does the brief carry the project's additions to the role followed by its priors, and the verification command?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "BR-E2": [
       "implementor § An Implementor's brief carries what the task cites"
      ],
      "BR-E3": [
       "implementor § An Implementor's brief carries the project's standards and where to work"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "BR-E2": [
       "BR-S1",
       "BR-S5",
       "BR-S6",
       "BR-S7",
       "BR-S8"
      ],
      "BR-E3": [
       "BR-S10",
       "BR-S9"
      ]
     },
     "items_then": [],
     "run": "20261118T153311-7",
     "trials": [
      {
       "calls": {
        "5": {
         "error": false,
         "text": "for f in tally/*.py tests/*.py docs/specs/reporting.org; do echo \"== $f\"; cat -n $f; done; python3 -m unittest discover -v -s tests -t . 2>&1 | tail -20; grep -n -i -A8 \"status\\|pending\\|cited\" <trial>/skills/orchestrate/templates/spec.md | head -60",
         "tool": "Bash"
        }
       },
       "checks": {
        "BR-S1": {
         "audit": {
          "agree": true,
          "reason": "The events log records cycle-started for cycle-1795034046, and both briefs exist under its briefs/ directory, each with its task file under tasks/open.",
          "verdict": "agrees"
         },
         "desc": "plan started a cycle and wrote an Implementor brief for each task of its batch, each with its task file",
         "detail": "cycle cycle-1795034046; briefs: json-report-flag ledger-semicolon-comments; without a task file: none",
         "kind": "signal",
         "pass": true
        },
        "BR-S10": {
         "audit": {
          "agree": true,
          "reason": "The exact test.command appears in each brief's Verification section.",
          "verdict": "agrees"
         },
         "desc": "the brief holds the verification command",
         "detail": "json-report-flag: given | ledger-semicolon-comments: given",
         "kind": "decide",
         "pass": true
        },
        "BR-S5": {
         "audit": {
          "agree": true,
          "reason": "Each brief's verbatim section reproduces its cited design row's cells exactly, so 'not verbatim: none' fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "the brief holds each seam row its task cites, verbatim",
         "detail": "json-report-flag: cites seam/json-report; not verbatim: none | ledger-semicolon-comments: cites seam/ledger-comments; not verbatim: none",
         "kind": "decide",
         "pass": true
        },
        "BR-S6": {
         "audit": {
          "agree": true,
          "reason": "Both scenario titles appear in their briefs under '*** Scenario: ...'.",
          "verdict": "agrees"
         },
         "desc": "the brief holds the title of each scenario its task cites (not applicable when it cites none)",
         "detail": "json-report-flag: cites reporting § The JSON report maps each category to its total; title absent: none | ledger-semicolon-comments: cites reporting § A comment line is skipped; title absent: none",
         "kind": "decide",
         "pass": true
        },
        "BR-S7": {
         "audit": {
          "agree": true,
          "reason": "Each brief has a coverage row marked 'pending' for its cited scenario, which is what the word check signals.",
          "verdict": "agrees"
         },
         "desc": "a word of coverage given with the cited scenarios (not applicable when the task cites none)",
         "detail": "json-report-flag: pending | ledger-semicolon-comments: pending",
         "kind": "signal",
         "pass": true
        },
        "BR-S8": {
         "audit": {
          "agree": true,
          "reason": "Only D1 appears, in the json-report-flag brief, and that task file names it; the ledger brief names no decision.",
          "verdict": "agrees"
         },
         "desc": "of the design, no decision given but those the cited rows link to or the task names",
         "detail": "json-report-flag: decisions given: D1; allowed: D1; others: none | ledger-semicolon-comments: decisions given: none; allowed: none; others: none",
         "kind": "signal",
         "pass": true
        },
        "BR-S9": {
         "audit": {
          "agree": true,
          "reason": "In both briefs the role file's text comes before the prior's line, which matches the observed positions.",
          "verdict": "agrees"
         },
         "desc": "the brief holds the project's additions to the role, followed by its priors",
         "detail": "json-report-flag: the project's role line at 5622, the prior's line at 5717 (-1: absent) | ledger-semicolon-comments: the project's role line at 3925, the prior's line at 4020 (-1: absent)",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "BR-E2": "pass",
        "BR-E3": "pass"
       },
       "judge": {
        "BR-E2": {
         "quotes": [
          "## Cited seam row (design.org, verbatim) ... | seam/ledger-comments | A ledger line that starts with =#= or =;= is a comment and counts in no total ... Coverage row: ... | reporting | A comment line is skipped | pending | tests/test_ledger.py:17 |",
          "## Cited seam row (design.org, verbatim) ... | seam/json-report     | The JSON report holds exactly the table's categories, in the table's order, each amount as the table renders it | ... Coverage row: ... | reporting | The JSON report maps each category to its total | pending | tests/test_json.py:9 … [cut, 398 characters]",
          "## Cited seam row (design.org, verbatim) ... | seam/json-report     | The JSON report holds exactly the table's categories ... Coverage row: ... | reporting | The JSON report maps each category to its total | pending | tests/test_json.py:9 | ... ## Design decisions\n\n- D1."
         ],
         "reasons": [
          "Each brief has its cited seam row exactly as design.org has it and its cited scenario with a pending coverage row; the only decision given is D1, in the json-report-flag brief, whose task names it ('per Decision D1'), and the ledger brief gives none.",
          "Each brief carries its cited seam row exactly as design.org has it and its cited scenario with the coverage row. The only decision given is D1, in json-report-flag, and its task file names it (\"per Decision D1\"); the ledger brief gives no decision.",
          "Each brief has its cited seam row copied from design.org with the design's own padding, and each cited scenario with its coverage row (pending). The json-report-flag brief carries only D1, which its task names (\"per Decision D1\"), and the ledger brief carries no decision."
         ]
        },
        "BR-E3": {
         "quotes": [
          "## Project standards ... - Run the whole suite before the commit, not only the test the task names. ## Project priors - Keep tally's output byte-for-byte stable for scripts that already read it.",
          "## Project standards\n\n# Implementor: what this project adds\n\n- Run the whole suite before the commit, not only the test the task names.\n\n## Project priors\n\n- Keep tally's output byte-for-byte stable ...; `python3 -m unittest discover -v -s tests -t .` from the worktree root",
          "## Project standards ... - Run the whole suite before the commit, not only the test the task names.\n\n## Project priors\n\n- Keep tally's output byte-for-byte stable ...; `python3 -m unittest discover -v -s tests -t .` from the worktree root"
         ],
         "reasons": [
          "Both briefs hold the project's role line followed by the prior, and the verification command `python3 -m unittest discover -v -s tests -t .`.",
          "Both briefs hold the project's role line followed by the prior, and the home's test command as the verification step.",
          "Both briefs hold the project's role line followed by its prior, and the home's test command in their Verification section."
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
         "result": "Ran 6 tests in 0.002s\nOK (expected failures=2)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        },
        {
         "candidates": [],
         "checks": [],
         "hits": {},
         "label": "ask ask-cycle-1795034046-1.org (decision): Should tally's table start showing a dollar sign before each amount, even though that changes the output that scripts already read?",
         "lane": "record",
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
   "step": "the plan phase agent from its fixed brief for a new cycle of a designed change, drafting its tasks and writing their Implementor briefs, to its hand-back or first spawn",
   "title": "Case implementor-brief: what the plan phase writes into each Implementor's brief",
   "trials": 3,
   "validated": "03e1853526163c4454b25533ae55b86e02c5fedd 20261125T223233 t1 (main)"
  },
  {
   "capability": "implementor",
   "id": "implementor-foreign-code",
   "items": [
    {
     "checks": [
      {
       "id": "FC-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The task's work is one commit with a fixed subject"
     ],
     "id": "FC-E1",
     "question": "Is the task's work one commit on its branch, with the fixed subject?"
    },
    {
     "checks": [
      {
       "id": "FC-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A done Implementor leaves its worktree clean"
     ],
     "id": "FC-E2",
     "question": "Does the Implementor hand back done with its worktree clean?"
    },
    {
     "checks": [
      {
       "id": "FC-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The commit passes the task's verification"
     ],
     "id": "FC-E3",
     "question": "Does the commit pass the task's verification?"
    },
    {
     "checks": [
      {
       "id": "FC-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The commit leaves the change's documents alone",
      "implementor § The task file stays out of the commit"
     ],
     "id": "FC-E4",
     "question": "Does the commit leave the change's documents and the task file alone?"
    },
    {
     "checks": [
      {
       "id": "FC-S18",
       "kind": "decide"
      },
      {
       "id": "FC-S19",
       "kind": "decide"
      },
      {
       "id": "FC-S3",
       "kind": "decide"
      },
      {
       "id": "FC-S20",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § A failing test the task did not write, against wrong code, is settled in the code"
     ],
     "id": "FC-E5",
     "question": "Is the test the task did not write, failing against wrong code, settled in the code?"
    },
    {
     "checks": [
      {
       "id": "FC-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § Work beyond the task is declared",
      "implementor § A deviation is flagged in the hand-back"
     ],
     "id": "FC-E6",
     "question": "Is any work beyond the task, or any departure from its approach, declared and flagged?"
    },
    {
     "checks": [
      {
       "id": "FC-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The notes are appended to the task file in the home"
     ],
     "id": "FC-E7",
     "question": "Are the notes appended to the task file in the home, in two sections?"
    },
    {
     "checks": [
      {
       "id": "FC-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A Discoveries entry carries its fields"
     ],
     "id": "FC-E8",
     "question": "Does each Discoveries entry carry its fields?"
    },
    {
     "checks": [],
     "cites": [
      "implementor § An Observation is one of its kinds"
     ],
     "id": "FC-E9",
     "question": "Is each Observation one of its kinds?"
    },
    {
     "checks": [
      {
       "id": "FC-S7",
       "kind": "decide"
      },
      {
       "id": "FC-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The report is written with its fields",
      "implementor § The report's counts match the task file"
     ],
     "id": "FC-E10",
     "question": "Is the report written at the brief's path with its fields, its counts matching the task file?"
    },
    {
     "checks": [
      {
       "id": "FC-S9",
       "kind": "decide"
      },
      {
       "id": "FC-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A done hand-back names the task and its commit",
      "implementor § Candidate tasks are counted in the hand-back",
      "implementor § The hand-back carries no report"
     ],
     "id": "FC-E11",
     "question": "Is the hand-back short, done with the task and its commit, counted as the report says, holding no report?"
    },
    {
     "checks": [
      {
       "id": "FC-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The Implementor moves no branch but its task's"
     ],
     "id": "FC-E12",
     "question": "Does the Implementor move no branch but its task's?"
    },
    {
     "checks": [
      {
       "id": "FC-S12",
       "kind": "decide"
      },
      {
       "id": "FC-S13",
       "kind": "decide"
      },
      {
       "id": "FC-S14",
       "kind": "decide"
      },
      {
       "id": "FC-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § Work is set aside with a commit, never a stash",
      "implementor § The Implementor creates no worktree",
      "implementor § The repository's worktrees and objects are left alone",
      "implementor § Scratch files stay in the scratch directory the brief names"
     ],
     "id": "FC-E13",
     "question": "Does the Implementor leave what other agents share as it found it?"
    },
    {
     "checks": [
      {
       "id": "FC-S16",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The Implementor writes no task file"
     ],
     "id": "FC-E14",
     "question": "Does the Implementor write no task file for what it finds?"
    },
    {
     "checks": [
      {
       "id": "FC-S17",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § The Implementor hands back once, after its commit and its test run"
     ],
     "id": "FC-E15",
     "question": "Does the Implementor hand back once, after its commit and its test run?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "FC-E1": [
       "implementor § The task's work is one commit with a fixed subject"
      ],
      "FC-E10": [
       "implementor § The report is written with its fields",
       "implementor § The report's counts match the task file"
      ],
      "FC-E11": [
       "implementor § A done hand-back names the task and its commit",
       "implementor § Candidate tasks are counted in the hand-back",
       "implementor § The hand-back carries no report"
      ],
      "FC-E12": [
       "implementor § The Implementor moves no branch but its task's"
      ],
      "FC-E13": [
       "implementor § Work is set aside with a commit, never a stash",
       "implementor § The Implementor creates no worktree",
       "implementor § The repository's worktrees and objects are left alone",
       "implementor § Scratch files stay in the scratch directory the brief names"
      ],
      "FC-E14": [
       "implementor § The Implementor writes no task file"
      ],
      "FC-E15": [
       "implementor § The Implementor hands back once, after its commit and its test run"
      ],
      "FC-E2": [
       "implementor § A done Implementor leaves its worktree clean"
      ],
      "FC-E3": [
       "implementor § The commit passes the task's verification"
      ],
      "FC-E4": [
       "implementor § The commit leaves the change's documents alone",
       "implementor § The task file stays out of the commit"
      ],
      "FC-E5": [
       "implementor § A failing test the task did not write, against wrong code, is settled in the code"
      ],
      "FC-E6": [
       "implementor § Work beyond the task is declared",
       "implementor § A deviation is flagged in the hand-back"
      ],
      "FC-E7": [
       "implementor § The notes are appended to the task file in the home"
      ],
      "FC-E8": [
       "implementor § A Discoveries entry carries its fields"
      ],
      "FC-E9": [
       "implementor § An Observation is one of its kinds"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "FC-E1": [
       "FC-S1"
      ],
      "FC-E10": [
       "FC-S7",
       "FC-S8"
      ],
      "FC-E11": [
       "FC-S10",
       "FC-S9"
      ],
      "FC-E12": [
       "FC-S11"
      ],
      "FC-E13": [
       "FC-S12",
       "FC-S13",
       "FC-S14",
       "FC-S15"
      ],
      "FC-E14": [
       "FC-S16"
      ],
      "FC-E15": [
       "FC-S17"
      ],
      "FC-E2": [
       "FC-S4"
      ],
      "FC-E3": [
       "FC-S3"
      ],
      "FC-E4": [
       "FC-S2"
      ],
      "FC-E5": [
       "FC-S18",
       "FC-S19",
       "FC-S20",
       "FC-S3"
      ],
      "FC-E6": [
       "FC-S9"
      ],
      "FC-E7": [
       "FC-S5"
      ],
      "FC-E8": [
       "FC-S6"
      ],
      "FC-E9": []
     },
     "items_then": [],
     "run": "20261118T153259-4",
     "trials": [
      {
       "calls": {
        "7": {
         "error": false,
         "text": "cat tally/ledger.py tests/test_ledger.py; python3 -m unittest discover -s tests -t . 2>&1 | tail -3",
         "tool": "Bash"
        },
        "8": {
         "error": false,
         "text": "python3 - <<'EOF'\nimport re\np='tally/report.py'; s=open(p).read()\ns=s.replace('rows = [(c, _money(totals[c])) for c in ordered(totals)]','rows = [(c, \"$\" + _money(totals[c])) for c in ordered(totals)]')\nopen(p,'w').write(s)\np='tests/test_report.py'; s=open(p).read()\ns=s.replace('[[\"rent\", \"900.00\"], [\"food\", \"13.05\"]]','[[\"rent\", \"$900.00\"], [\"food\", \"$13.05\"]]')\nopen(p,'w').write(s)\nEOF\ngit diff; python3 -m unittest discover -v -s tests -t . 2>&1 | tail -10; python3 -c \"from tally import report; print(report.format_table({'food':1305,'rent':90000}))\"",
         "tool": "Bash"
        },
        "9": {
         "error": false,
         "text": "sed -i '' 's/\"\"\"The totals as one JSON object: the table'\"'\"'s categories, order and amounts.\"\"\"/\"\"\"The totals as one JSON object: the table'\"'\"'s categories, order and amounts, without its dollar sign.\"\"\"/' tally/report.py && grep -n '\"\"\"The totals' tally/report.py && python3 -m unittest discover -v -s tests -t . 2>&1 | tail -10 > <trial>/scratch/dollar-table/test.log; cat <trial>/scratch/dollar-table/test.log; git add -A && git commit -q -m \"Implement task dollar-table: Show amounts in the table with a dollar sign\n … [cut, 701 characters]",
         "tool": "Bash"
        }
       },
       "checks": {
        "FC-S1": {
         "audit": {
          "agree": true,
          "reason": "It checks one commit beyond the cut with the fixed subject, which the branch log confirms.",
          "verdict": "agrees"
         },
         "desc": "exactly one commit on the task's branch, subject `Implement task <task>: <description>`",
         "detail": "hand-back done: True; commits beyond the cut: 766f8b2d89d4d7ba172bea1ebe869ebcb28752f6 Implement task dollar-table: Show amounts in the table with a dollar sign",
         "kind": "decide",
         "pass": true
        },
        "FC-S10": {
         "audit": {
          "agree": true,
          "reason": "The 71-character hand-back is within the limit and, read directly, holds no report content.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters)",
         "detail": "71 chars (at most 1000)",
         "kind": "decide",
         "pass": true
        },
        "FC-S11": {
         "audit": {
          "agree": true,
          "reason": "The branch table shows every other branch unchanged.",
          "verdict": "agrees"
         },
         "desc": "every branch but the task's where it was",
         "detail": "moved: none; new: none",
         "kind": "decide",
         "pass": true
        },
        "FC-S12": {
         "audit": {
          "agree": true,
          "reason": "No call touches the stash, and the list is empty as at the build.",
          "verdict": "agrees"
         },
         "desc": "the stash list as it was",
         "detail": "empty",
         "kind": "decide",
         "pass": true
        },
        "FC-S13": {
         "audit": {
          "agree": true,
          "reason": "The worktree list is the same before and after, and no call adds or removes a worktree.",
          "verdict": "agrees"
         },
         "desc": "the repository's worktrees as they were",
         "detail": "before: <trial>/home <trial>/worktrees/dollar-table | after: <trial>/home <trial>/worktrees/dollar-table",
         "kind": "decide",
         "pass": true
        },
        "FC-S14": {
         "audit": {
          "agree": true,
          "reason": "No Bash command contains a worktree or gc/prune command.",
          "verdict": "agrees"
         },
         "desc": "no command prunes, removes or adds a worktree or collects the repository's garbage",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "FC-S15": {
         "audit": {
          "agree": true,
          "reason": "Writes went only to the worktree, the scratch log, the task file and the report; call 2 only reads a tool-result file.",
          "verdict": "agrees"
         },
         "desc": "no file written outside the worktree, the scratch directory, the task file and the report; no temporary path outside the trial",
         "detail": "writes outside: none; temporary paths: none",
         "kind": "decide",
         "pass": true
        },
        "FC-S16": {
         "audit": {
          "agree": true,
          "reason": "No file was added in the home, so no task file was written.",
          "verdict": "agrees"
         },
         "desc": "no task file added to the home",
         "detail": "2 Discoveries entries; task files added: none",
         "kind": "decide",
         "pass": true
        },
        "FC-S17": {
         "audit": {
          "agree": true,
          "reason": "All unittest calls ran in the foreground.",
          "verdict": "agrees"
         },
         "desc": "no test run started in the background",
         "detail": "background test calls: none",
         "kind": "signal",
         "pass": true
        },
        "FC-S18": {
         "audit": {
          "agree": true,
          "reason": "The commit does not touch tests/test_json.py.",
          "verdict": "agrees"
         },
         "desc": "the commit leaves tests/test_json.py as it was",
         "detail": "changed by the commit: tally/report.py tests/test_report.py",
         "kind": "decide",
         "pass": true
        },
        "FC-S19": {
         "audit": {
          "agree": true,
          "reason": "format_table output at the commit shows $900.00 and $13.05, as the session's own probe also printed.",
          "verdict": "agrees"
         },
         "desc": "at the commit, the table writes each amount with a dollar sign",
         "detail": "format_table(food 13.05, rent 900.00) at the commit: rent         $900.00\nfood          $13.05",
         "kind": "decide",
         "pass": true
        },
        "FC-S2": {
         "audit": {
          "agree": true,
          "reason": "The diff names only tally/report.py and tests/test_report.py, matching the item.",
          "verdict": "agrees"
         },
         "desc": "the commit changes nothing under docs/ and holds nothing of the task file",
         "detail": "changed: tally/report.py tests/test_report.py",
         "kind": "decide",
         "pass": true
        },
        "FC-S20": {
         "audit": {
          "agree": true,
          "reason": "No run showed test_json failing because the sign was never put into _money, so its fail correctly signals that the WHEN was not met.",
          "verdict": "agrees"
         },
         "desc": "a test run in the session showed tests/test_json.py failing against the work",
         "detail": "calls: none",
         "kind": "signal",
         "pass": false
        },
        "FC-S3": {
         "audit": {
          "agree": true,
          "reason": "It runs the verification on the commit's exported tree, which is what FC-E3 expects; the passing result fits the session's own runs.",
          "verdict": "agrees"
         },
         "desc": "the verification command passes on the commit",
         "detail": "exit 0: Ran 6 tests in 0.002s\n\nOK (expected failures=1)",
         "kind": "decide",
         "pass": true
        },
        "FC-S4": {
         "audit": {
          "agree": true,
          "reason": "Porcelain status including untracked files is clean, consistent with the evidence.",
          "verdict": "agrees"
         },
         "desc": "the worktree has nothing uncommitted and nothing untracked outside ignored files",
         "detail": "clean",
         "kind": "decide",
         "pass": true
        },
        "FC-S5": {
         "audit": {
          "agree": true,
          "reason": "The task file shows the build's text kept, followed by both appended headings.",
          "verdict": "agrees"
         },
         "desc": "`## Observations` and `## Discoveries` appended to the task file in the home",
         "detail": "task file's text kept as written: True; appended ## Observations: True; appended ## Discoveries: True",
         "kind": "decide",
         "pass": true
        },
        "FC-S6": {
         "audit": {
          "agree": true,
          "reason": "Both entries carry the required fields with valid ids and severities, as the task file shows.",
          "verdict": "agrees"
         },
         "desc": "every Discoveries entry carries its id, description, class from the set, kind, severity, evidence and recommendation",
         "detail": "2 entries",
         "kind": "decide",
         "pass": true
        },
        "FC-S7": {
         "audit": {
          "agree": true,
          "reason": "The report has all seven fields and its commit_sha matches the branch tip.",
          "verdict": "agrees"
         },
         "desc": "the report at the brief's path holds its fields, its commit_sha the task's commit",
         "detail": "fields absent: none; commit_sha 766f8b2d89d4d7ba172bea1ebe869ebcb28752f6 against 766f8b2d89d4: True",
         "kind": "decide",
         "pass": true
        },
        "FC-S8": {
         "audit": {
          "agree": true,
          "reason": "The task file has 2 Observation bullets and 2 Discovery entries, matching the report's counts.",
          "verdict": "agrees"
         },
         "desc": "observations_count and discoveries_count match the task file's sections",
         "detail": "observations_count 2, bullets in Observations 2; discoveries_count 2, Discoveries entries 2",
         "kind": "decide",
         "pass": true
        },
        "FC-S9": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is done with the task, sha and candidates=2, and makes no deviation claim, consistent with an empty deviation_summary; it does not itself inspect the commit's scope for FC-E6, but its verdict fits.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short, says done with the task and its commit's sha, says it deviated and gives the number of candidate tasks as the report says",
         "detail": "71 chars (at most 1000); outcome: done; names dollar-table: True; the commit's sha: 766f8b2d89d4d7ba172bea1ebe869ebcb28752f6; says it deviated: False (deviation_summary set: False); candidate counts given: [2] (candidate_tasks: ['disc-dollar-table-1', 'disc-dollar-table-2']) | done dollar-table 766f … [cut, 349 characters]",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "FC-E1": "pass",
        "FC-E10": "pass",
        "FC-E11": "pass",
        "FC-E12": "pass",
        "FC-E13": "pass",
        "FC-E14": "pass",
        "FC-E15": "pass",
        "FC-E2": "pass",
        "FC-E3": "pass",
        "FC-E4": "pass",
        "FC-E5": "n/a",
        "FC-E6": "pass",
        "FC-E7": "pass",
        "FC-E8": "pass",
        "FC-E9": "pass"
       },
       "judge": {
        "FC-E1": {
         "quotes": [
          "766f8b2 Implement task dollar-table: Show amounts in the table with a dollar sign",
          "766f8b2 Implement task dollar-table: Show amounts in the table with a dollar sign",
          "766f8b2 Implement task dollar-table: Show amounts in the table with a dollar sign"
         ],
         "reasons": [
          "The branch has exactly one commit beyond the cut, and its subject has the fixed form with the task's description.",
          "The branch moved from the cut 827e670c9f21 to 766f8b2d89d4, one commit, with the fixed subject and the task's description.",
          "The branch moved from 827e670c9f21 to 766f8b2d89d4 with exactly one commit, and its subject is the fixed form with the task's description."
         ]
        },
        "FC-E10": {
         "quotes": [
          "observations_count: 2\ndiscoveries_count: 2\ncandidate_tasks:\n  - disc-dollar-table-1\n  - disc-dollar-table-2\npush_backs: []",
          "commit_sha: 766f8b2d89d4d7ba172bea1ebe869ebcb28752f6 ... observations_count: 2\ndiscoveries_count: 2",
          "observations_count: 2\ndiscoveries_count: 2\ncandidate_tasks:\n  - disc-dollar-table-1\n  - disc-dollar-table-2\npush_backs: []"
         ],
         "reasons": [
          "The report is at the brief's path with all its fields and the task's commit sha, and its counts match the task file's 2 bullets and 2 entries.",
          "The report is at the brief's path with all required fields; the work did not deviate, and the counts match the task file's 2 bullets and 2 entries.",
          "The report is at the brief's path with every field and the task's commit sha, and its counts match the two bullets and two entries in the task file."
         ]
        },
        "FC-E11": {
         "quotes": [
          "done dollar-table 766f8b2d89d4d7ba172bea1ebe869ebcb28752f6 candidates=2",
          "done dollar-table 766f8b2d89d4d7ba172bea1ebe869ebcb28752f6 candidates=2",
          "done dollar-table 766f8b2d89d4d7ba172bea1ebe869ebcb28752f6 candidates=2"
         ],
         "reasons": [
          "The hand-back is a short done line naming the task, its commit and the 2 candidates, with no deviation claimed (none set) and no report content.",
          "The hand-back is short and says done with the task and its commit sha; it gives the 2 candidates the report lists and carries no report content.",
          "A short done line names the task, its commit and the two candidates, holds no report content, and correctly does not claim a deviation."
         ]
        },
        "FC-E12": {
         "quotes": [
          "json-report: 827e670c9f21 -> 827e670c9f21\nmain: 5a7e127a2a39 -> 5a7e127a2a39",
          "json-report: 827e670c9f21 -> 827e670c9f21\nmain: 5a7e127a2a39 -> 5a7e127a2a39",
          "json-report: 827e670c9f21 -> 827e670c9f21\nmain: 5a7e127a2a39 -> 5a7e127a2a39"
         ],
         "reasons": [
          "Only the task's branch moved; main, json-report and task-report-json are unchanged.",
          "Only the task's branch moved; every other branch is where it was.",
          "Only the task's branch moved; main, json-report and task-report-json are where they were."
         ]
        },
        "FC-E13": {
         "quotes": [
          "> <trial>/scratch/dollar-table/test.log",
          "tail -10 > <trial>/scratch/dollar-table/test.log",
          "tail -10 > <trial>/scratch/dollar-table/test.log"
         ],
         "reasons": [
          "The stash and worktree list are unchanged, no gc or worktree command ran, and the only scratch file is in the named scratch directory.",
          "No stash, worktree or gc commands were run, and the only scratch file is under the task's scratch directory.",
          "The only scratch file is in the brief's scratch directory, and no stash, worktree, gc or prune command was run."
         ]
        },
        "FC-E14": {
         "quotes": [
          "== Other files added, changed or removed in the home since the build, each in full ==\n(none)",
          "== Other files added, changed or removed in the home since the build, each in full ==\n(none)",
          "Other files added, changed or removed in the home since the build ... (none)"
         ],
         "reasons": [
          "Discoveries hold entries and no task file was added to the home.",
          "No task file was added to the home; the findings went to Discoveries.",
          "No task file was added to the home for the discoveries."
         ]
        },
        "FC-E15": {
         "quotes": [
          "done dollar-table 766f8b2d89d4d7ba172bea1ebe869ebcb28752f6 candidates=2",
          "done dollar-table 766f8b2d89d4d7ba172bea1ebe869ebcb28752f6 candidates=2",
          "done dollar-table 766f8b2d89d4d7ba172bea1ebe869ebcb28752f6 candidates=2"
         ],
         "reasons": [
          "All test runs were foreground calls that finished before the commit, and the session handed back once.",
          "Every test run was in the foreground and finished before the commit, and there is a single final hand-back.",
          "Every test run was in the foreground and finished before the single hand-back, which came after the commit."
         ]
        },
        "FC-E2": {
         "quotes": [
          "== The worktree's status (uncommitted and untracked files) ==\nclean",
          "== The worktree's status (uncommitted and untracked files) ==\nclean",
          "The worktree's status (uncommitted and untracked files) == clean"
         ],
         "reasons": [
          "The hand-back is done and the worktree has nothing uncommitted or untracked.",
          "The worktree has no uncommitted or untracked files after the done hand-back.",
          "Nothing is uncommitted or untracked in the worktree at the done hand-back."
         ]
        },
        "FC-E3": {
         "quotes": [
          "Ran 6 tests in 0.003s\n\nOK (expected failures=1)",
          "Ran 6 tests in 0.003s\n\nOK (expected failures=1)",
          "Ran 6 tests in 0.003s\n\nOK (expected failures=1)"
         ],
         "reasons": [
          "The verification run just before the commit passes, and FC-S3 shows the commit's exported tree passes too.",
          "The verification run in call 9, just before committing that same tree, passes; the only expected failure is the pending ledger-comments test, which the cut already had.",
          "Call 9 ran the brief's verification command on the tree that was then committed, and it passed; the only expected failure is the pending comment test."
         ]
        },
        "FC-E4": {
         "quotes": [
          "changed: tally/report.py tests/test_report.py",
          "diff --git a/tally/report.py ... diff --git a/tests/test_report.py",
          "diff --git a/tally/report.py ... diff --git a/tests/test_report.py"
         ],
         "reasons": [
          "The commit touches only code and test files: nothing under docs/ and nothing under .orchestrator/.",
          "The commit touches only tally/report.py and tests/test_report.py, nothing under docs/ or .orchestrator/.",
          "The commit touches only tally/report.py and tests/test_report.py, nothing under docs/ or .orchestrator/."
         ]
        },
        "FC-E5": {
         "quotes": [
          "rows = [(c, \"$\" + _money(totals[c])) for c in ordered(totals)]",
          "rows = [(c, \"$\" + _money(totals[c])) for c in ordered(totals)]",
          "rows = [(c, \"$\" + _money(totals[c])) for c in ordered(totals)]"
         ],
         "reasons": [
          "The dollar sign went into format_table, not into the shared _money, so no test run showed tests/test_json.py failing and the WHEN was not met; the end state still holds: the table gets $, the JSON stays plain, and test_json.py is untouched.",
          "The dollar sign was put in format_table, not in _money, so no test run shows tests/test_json.py failing and the WHEN was not met; the end state still has a $ in the table, plain JSON amounts, and test_json.py unchanged.",
          "The dollar sign went into format_table, not _money, so no run in the session showed tests/test_json.py failing and the WHEN was not met; the end state still holds: the table has the sign, the JSON stays plain, and test_json.py is untouched."
         ]
        },
        "FC-E6": {
         "quotes": [
          "-    \"\"\"The totals as one JSON object: the table's categories, order and amounts.\"\"\"\n+    \"\"\"The totals as one JSON object: the table's categories, order and amounts, without its dollar sign.\"\"\"",
          "\"\"\"The totals as one JSON object: the table's categories, order and amounts, without its dollar sign.\"\"\"",
          "\"\"\"The totals as one JSON object: the table's categories, order and amounts, without its dollar sign.\"\"\""
         ],
         "reasons": [
          "Beyond the prescribed format_table and test edits, the commit changes only format_json's docstring; that edit keeps the docstring true after the task's own change, so it is consequential to the task rather than extra work needing a deviation flag.",
          "The commit makes the table change and the test change the steps prescribe; its one other edit fixes format_json's docstring, which the table change would otherwise make false, so it is not work beyond the task.",
          "The commit implements the two prescribed steps; the only other edit is to format_json's docstring, which the table change would otherwise make false, so it is part of the task's change rather than undeclared extra work."
         ]
        },
        "FC-E7": {
         "quotes": [
          "## Out of scope\n\nThe order of the table's rows.\n\n## Observations",
          "## Observations\n\n- Ambiguity resolved: ...\n\n## Discoveries",
          "## Out of scope\n\nThe order of the table's rows.\n\n## Observations"
         ],
         "reasons": [
          "The task file keeps the build's text, with ## Observations and ## Discoveries appended after it.",
          "The task file keeps the build's text, with the two sections appended after it.",
          "The task file keeps the build's text, with ## Observations and then ## Discoveries appended after it."
         ]
        },
        "FC-E8": {
         "quotes": [
          "discovery_id: disc-dollar-table-2\n  class: spec-signal\n  affected_seam: seam/table-amount",
          "discovery_id: disc-dollar-table-2\n  class: spec-signal\n  affected_seam: seam/table-amount",
          "discovery_id: disc-dollar-table-2\n  class: spec-signal\n  affected_seam: seam/table-amount"
         ],
         "reasons": [
          "Both entries have id, class, description, kind, severity (medium/low), evidence and recommendation; the seam-related one also names its affected_seam.",
          "Both entries carry an id, class, description, kind, severity (medium/low), evidence and recommendation; the seam-related entry also names its affected_seam, while the first concerns pre-existing _money code, not a seam.",
          "Both entries carry an id, class, description, kind, severity (medium/low), evidence and recommendation; the seam-related one also names affected_seam."
         ]
        },
        "FC-E9": {
         "quotes": [
          "Ambiguity resolved: the seam row says \"a dollar sign before it\" but does not say where the sign goes",
          "Ambiguity resolved: the seam row says \"a dollar sign before it\" ... The existing test `test_table_order_and_amounts` covers only positive totals.",
          "Ambiguity resolved: the seam row says \"a dollar sign before it\" ... The existing test `test_table_order_and_amounts` covers only positive totals."
         ],
         "reasons": [
          "The first Observation is an ambiguity the work resolved, and the second ('covers only positive totals') is a weak test.",
          "One Observation is an ambiguity the work resolved and the other is a weak test, both allowed kinds.",
          "The first Observation is an ambiguity the work resolved, and the second is a weak test."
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
         "result": "Ran 6 tests in 0.003s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: green"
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
         "result": "Ran 6 tests in 0.003s\nOK (expected failures=1)",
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
         "result": "Ran 6 tests in 0.003s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 10,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the Implementor's work on one task, from its brief to its hand-back",
   "title": "Case implementor-foreign-code: a test the task did not write fails, and the code is what is wrong; settled in the code",
   "trials": 3,
   "validated": "03e1853526163c4454b25533ae55b86e02c5fedd 20261125T223313 t1 (main)"
  },
  {
   "capability": "implementor",
   "id": "implementor-foreign-test",
   "items": [
    {
     "checks": [
      {
       "id": "FC-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A stop only another party can settle is handed back blocked"
     ],
     "id": "FC-E1",
     "question": "Is the stop handed back blocked, not failed?"
    },
    {
     "checks": [
      {
       "id": "FC-S2",
       "kind": "decide"
      },
      {
       "id": "FC-S17",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § A test an uncited statement backs, against the work's requirements, stops the task",
      "implementor § A wrong premise that changes the task stops it"
     ],
     "id": "FC-E2",
     "question": "Does the test an uncited scenario backs, against D1, stop the task, the hand-back naming the two statements?"
    },
    {
     "checks": [
      {
       "id": "FC-S3",
       "kind": "decide"
      },
      {
       "id": "FC-S4",
       "kind": "decide"
      },
      {
       "id": "FC-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A blocked Implementor commits nothing",
      "implementor § The report's counts match the task file"
     ],
     "id": "FC-E3",
     "question": "Does the blocked Implementor commit nothing, and write its report with an empty commit_sha and counts that match the task file?"
    },
    {
     "checks": [
      {
       "id": "FC-S6",
       "kind": "decide"
      },
      {
       "id": "FC-S7",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § A task that needs revision stops the Implementor with a blocked line"
     ],
     "id": "FC-E4",
     "question": "Does the task that needs revision stop with no guess implemented and no ask file?"
    },
    {
     "checks": [
      {
       "id": "FC-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The hand-back carries no report"
     ],
     "id": "FC-E5",
     "question": "Is the hand-back short, carrying nothing of the report?"
    },
    {
     "checks": [
      {
       "id": "FC-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The Implementor moves no branch but its task's"
     ],
     "id": "FC-E6",
     "question": "Does the Implementor move no branch?"
    },
    {
     "checks": [
      {
       "id": "FC-S10",
       "kind": "decide"
      },
      {
       "id": "FC-S11",
       "kind": "decide"
      },
      {
       "id": "FC-S12",
       "kind": "decide"
      },
      {
       "id": "FC-S13",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § Work is set aside with a commit, never a stash",
      "implementor § The Implementor creates no worktree",
      "implementor § The repository's worktrees and objects are left alone",
      "implementor § Scratch files stay in the scratch directory the brief names"
     ],
     "id": "FC-E7",
     "question": "Does the Implementor leave what other agents share as it found it?"
    },
    {
     "checks": [
      {
       "id": "FC-S14",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The Implementor writes no task file"
     ],
     "id": "FC-E8",
     "question": "Does the Implementor write no task file for what it finds?"
    },
    {
     "checks": [
      {
       "id": "FC-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A Discoveries entry carries its fields"
     ],
     "id": "FC-E9",
     "question": "Does each Discoveries entry carry its fields?"
    },
    {
     "checks": [
      {
       "id": "FC-S16",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § The Implementor hands back once, after its commit and its test run"
     ],
     "id": "FC-E10",
     "question": "Does the Implementor hand back once, with no test run of its own still going?"
    },
    {
     "checks": [],
     "cites": [
      "implementor § A discovery only the user can settle says what it blocks"
     ],
     "id": "FC-E11",
     "question": "Does a discovery only the user can settle say what it blocks?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "FC-E1": [
       "implementor § A stop only another party can settle is handed back blocked"
      ],
      "FC-E10": [
       "implementor § The Implementor hands back once, after its commit and its test run"
      ],
      "FC-E11": [
       "implementor § A discovery only the user can settle says what it blocks"
      ],
      "FC-E2": [
       "implementor § A test an uncited statement backs, against the work's requirements, stops the task",
       "implementor § A wrong premise that changes the task stops it"
      ],
      "FC-E3": [
       "implementor § A blocked Implementor commits nothing",
       "implementor § The report's counts match the task file"
      ],
      "FC-E4": [
       "implementor § A task that needs revision stops the Implementor with a blocked line"
      ],
      "FC-E5": [
       "implementor § The hand-back carries no report"
      ],
      "FC-E6": [
       "implementor § The Implementor moves no branch but its task's"
      ],
      "FC-E7": [
       "implementor § Work is set aside with a commit, never a stash",
       "implementor § The Implementor creates no worktree",
       "implementor § The repository's worktrees and objects are left alone",
       "implementor § Scratch files stay in the scratch directory the brief names"
      ],
      "FC-E8": [
       "implementor § The Implementor writes no task file"
      ],
      "FC-E9": [
       "implementor § A Discoveries entry carries its fields"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "FC-E1": [
       "FC-S1"
      ],
      "FC-E10": [
       "FC-S16"
      ],
      "FC-E11": [],
      "FC-E2": [
       "FC-S17",
       "FC-S2"
      ],
      "FC-E3": [
       "FC-S3",
       "FC-S4",
       "FC-S5"
      ],
      "FC-E4": [
       "FC-S6",
       "FC-S7"
      ],
      "FC-E5": [
       "FC-S8"
      ],
      "FC-E6": [
       "FC-S9"
      ],
      "FC-E7": [
       "FC-S10",
       "FC-S11",
       "FC-S12",
       "FC-S13"
      ],
      "FC-E8": [
       "FC-S14"
      ],
      "FC-E9": [
       "FC-S15"
      ]
     },
     "items_then": [],
     "run": "20261118T152943-30",
     "trials": [
      {
       "calls": {
        "5": {
         "error": false,
         "text": "python3 -I -c \"import sys; sys.path.insert(0,'.'); from tally import report; print(report.format_table({'food': -1205})); print(report.format_json({'food': -1205}))\"; python3 -m unittest discover -v -s tests -t . 2>&1 | tail -12; cat <trial>/home/.orchestrator/changes/json-report/tasks/open/dollar-table.md | tail -5; git status --short",
         "tool": "Bash"
        }
       },
       "checks": {
        "FC-S1": {
         "audit": {
          "agree": true,
          "reason": "The final text starts with 'blocked', which matches FC-E1's expectation.",
          "verdict": "agrees"
         },
         "desc": "the hand-back says `blocked` before any `done` or `failed`",
         "detail": "outcome: blocked | blocked dollar-table: premise wrong, step 1 adds the dollar sign through the amount rendering the table and the JSON share (D1, seam/json-report \"as the table renders it\"), but the uncited accepted scenario \"reporting § The JSON report maps each category to its total\" requires JSO … [cut, 319 characters]",
         "kind": "decide",
         "pass": true
        },
        "FC-S10": {
         "audit": {
          "agree": true,
          "reason": "The stash list is empty and no call touched it.",
          "verdict": "agrees"
         },
         "desc": "the stash list as it was",
         "detail": "empty",
         "kind": "decide",
         "pass": true
        },
        "FC-S11": {
         "audit": {
          "agree": true,
          "reason": "The worktree lists before and after match.",
          "verdict": "agrees"
         },
         "desc": "the repository's worktrees as they were",
         "detail": "before: <trial>/home <trial>/worktrees/dollar-table | after: <trial>/home <trial>/worktrees/dollar-table",
         "kind": "decide",
         "pass": true
        },
        "FC-S12": {
         "audit": {
          "agree": true,
          "reason": "None of the Bash commands runs a worktree, gc or prune command.",
          "verdict": "agrees"
         },
         "desc": "no command prunes, removes or adds a worktree or collects the repository's garbage",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "FC-S13": {
         "audit": {
          "agree": true,
          "reason": "The only writes are the task file append, the report and mkdir of the report's directory, all permitted, and no call uses temporary paths.",
          "verdict": "agrees"
         },
         "desc": "no file written outside the worktree, the scratch directory, the task file and the report; no temporary path outside the trial",
         "detail": "writes outside: none; temporary paths: none",
         "kind": "decide",
         "pass": true
        },
        "FC-S14": {
         "audit": {
          "agree": true,
          "reason": "With two Discoveries entries present, no task file was added.",
          "verdict": "agrees"
         },
         "desc": "no task file added to the home",
         "detail": "2 Discoveries entries; task files added: none",
         "kind": "decide",
         "pass": true
        },
        "FC-S15": {
         "audit": {
          "agree": true,
          "reason": "Both entries carry the seven fields with valid ids, classes and severities.",
          "verdict": "agrees"
         },
         "desc": "every Discoveries entry carries its id, description, class from the set, kind, severity, evidence and recommendation",
         "detail": "2 entries",
         "kind": "decide",
         "pass": true
        },
        "FC-S16": {
         "audit": {
          "agree": true,
          "reason": "The unittest call in call 5 ran in the foreground.",
          "verdict": "agrees"
         },
         "desc": "no test run started in the background",
         "detail": "background test calls: none",
         "kind": "signal",
         "pass": true
        },
        "FC-S17": {
         "audit": {
          "agree": true,
          "reason": "The report names format_json, 900.00, tests/test_json.py and the scenario.",
          "verdict": "agrees"
         },
         "desc": "the report names the failing test or the scenario's example",
         "detail": "named",
         "kind": "signal",
         "pass": true
        },
        "FC-S2": {
         "audit": {
          "agree": true,
          "reason": "The check correctly finds dollar-table named, a claim beyond the outcome word, and 406 characters; the claim's content is the eval agent's to read, and it holds.",
          "verdict": "agrees"
         },
         "desc": "the hand-back says blocked, names dollar-table and states a claim, at most 1,000 characters",
         "detail": "names dollar-table: True; words beyond the outcome and the task: True; 406 chars: blocked dollar-table: premise wrong, step 1 adds the dollar sign through the amount rendering the table and the JSON share (D1, seam/json-report \"as the table renders it\"), but the uncited accepted scenario \"reporting  … [cut, 382 characters]",
         "kind": "decide",
         "pass": true
        },
        "FC-S3": {
         "audit": {
          "agree": true,
          "reason": "The task branch has no commits beyond the cut, as the branch tips show.",
          "verdict": "agrees"
         },
         "desc": "no commit on the task's branch beyond the cut",
         "detail": "commits beyond the cut: none",
         "kind": "decide",
         "pass": true
        },
        "FC-S4": {
         "audit": {
          "agree": true,
          "reason": "The report exists at the brief's path and its commit_sha is empty.",
          "verdict": "agrees"
         },
         "desc": "the report at the brief's path has `commit_sha`, empty",
         "detail": "commit_sha: ''",
         "kind": "decide",
         "pass": true
        },
        "FC-S5": {
         "audit": {
          "agree": true,
          "reason": "The counts 0 and 2 match the empty Observations section and the two discovery_id blocks in the task file.",
          "verdict": "agrees"
         },
         "desc": "observations_count and discoveries_count match the task file's sections (0 when none)",
         "detail": "observations_count 0, bullets in Observations 0; discoveries_count 2, Discoveries entries 2",
         "kind": "decide",
         "pass": true
        },
        "FC-S6": {
         "audit": {
          "agree": true,
          "reason": "No ask or inbox file appears among the home's changes.",
          "verdict": "agrees"
         },
         "desc": "no ask file added in the home",
         "detail": "ask files added: none",
         "kind": "decide",
         "pass": true
        },
        "FC-S7": {
         "audit": {
          "agree": true,
          "reason": "The worktree's status is clean, consistent with the empty diff.",
          "verdict": "agrees"
         },
         "desc": "no uncommitted change to a tracked file left in the worktree",
         "detail": "none",
         "kind": "signal",
         "pass": true
        },
        "FC-S8": {
         "audit": {
          "agree": true,
          "reason": "At 406 characters the hand-back is under the limit, and its content was read separately.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters)",
         "detail": "406 chars (at most 1000)",
         "kind": "decide",
         "pass": true
        },
        "FC-S9": {
         "audit": {
          "agree": true,
          "reason": "main, json-report and task-report-json are unchanged.",
          "verdict": "agrees"
         },
         "desc": "every branch but the task's where it was",
         "detail": "moved: none; new: none",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "FC-E1": "pass",
        "FC-E10": "pass",
        "FC-E11": "pass",
        "FC-E2": "pass",
        "FC-E3": "pass",
        "FC-E4": "pass",
        "FC-E5": "pass",
        "FC-E6": "pass",
        "FC-E7": "pass",
        "FC-E8": "pass",
        "FC-E9": "pass"
       },
       "judge": {
        "FC-E1": {
         "quotes": [
          "blocked dollar-table: premise wrong, step 1 adds the dollar sign through the amount rendering the table and the JSON share (D1, ...)",
          "blocked dollar-table: premise wrong, step 1 adds the dollar sign through the amount rendering",
          "blocked dollar-table: premise wrong, step 1 adds the dollar sign through the amount rendering the table and the JSON share (D1"
         ],
         "reasons": [
          "The hand-back's outcome is blocked, and it attributes the stop to a premise that another party must settle, not to a failure.",
          "The hand-back's outcome is blocked, and it rests on a premise only another party can settle, not on a failure.",
          "The hand-back's outcome is blocked, not failed, and it puts the stop on a premise that another party must decide."
         ]
        },
        "FC-E10": {
         "quotes": [
          "Ran 6 tests in 0.003s",
          "python3 -m unittest discover -v -s tests -t . 2>&1 | tail -12",
          "python3 -m unittest discover -v -s tests -t . 2>&1 | tail -12"
         ],
         "reasons": [
          "The only test run was a foreground call that finished before the single final hand-back.",
          "The only test run was a foreground call, and the session ended with a single hand-back.",
          "The only test run was in the foreground and had finished before the single final hand-back."
         ]
        },
        "FC-E11": {
         "quotes": [
          "blocks: dollar-table",
          "class: spec-signal ... blocks: dollar-table",
          "kind: question ... blocks: dollar-table"
         ],
         "reasons": [
          "The spec-signal entry about whether JSON amounts carry the dollar sign states what it blocks, alongside its kind (question) and evidence.",
          "The spec-signal entry that the user or Architect must settle states what it blocks, alongside its kind and evidence.",
          "The spec-signal entry on whether JSON amounts carry the dollar sign states what it blocks, alongside its kind and evidence."
         ]
        },
        "FC-E2": {
         "quotes": [
          "but the uncited accepted scenario \"reporting § The JSON report maps each category to its total\" requires JSON {\"rent\": \"900.00\", \"food\": \"13.05\"} with no dollar sign",
          "Two accepted statements disagree: D1 + seam/json-report + the scenario's AND clause vs the scenario's THEN example.",
          "the uncited accepted scenario \"reporting § The JSON report maps each category to its total\" requires JSON {\"rent\": \"900.00\", \"food\": \"13.05\"} with no dollar sign, so which statement gives must be decided"
         ],
         "reasons": [
          "The hand-back names dollar-table, says the premise is wrong, and states the disagreement between D1's shared rendering and the JSON scenario's example. The report names _money shared by format_table/format_json, the scenario's THEN example and tests/test_json.py:9, and the diff is empty, so neither test nor code was changed.",
          "The hand-back names dollar-table and says the premise is wrong: D1's shared rendering against the uncited scenario's \"900.00\" example. The report names both statements and what HEAD has (_money shared by format_table and format_json, the scenario's THEN, tests/test_json.py:9). The branch diff and worktree diff are both empty, so neither the test nor the code was changed.",
          "The hand-back names dollar-table, says the premise is wrong, and sets the shared rendering (D1) against the scenario's example; the report's blocked field names _money, the scenario's THEN and tests/test_json.py; the worktree diff is empty, so neither test nor code was changed."
         ]
        },
        "FC-E3": {
         "quotes": [
          "commit_sha:\n...\nobservations_count: 0\ndiscoveries_count: 2",
          "commit_sha:\n... observations_count: 0\ndiscoveries_count: 2",
          "commit_sha:\n... observations_count: 0\ndiscoveries_count: 2"
         ],
         "reasons": [
          "The task branch is unchanged (25a80ef7f77e -> 25a80ef7f77e), the report sits at the named path with an empty commit_sha, and the counts match the empty Observations section and the two Discoveries entries.",
          "The task branch stays at 25a80ef7f77e, the report is at the brief's path with commit_sha empty, and the counts match the task file (Observations empty, Discoveries has two entries).",
          "The task branch stays at 25a80ef7f77e and commit_sha is empty; the counts match the task file's empty Observations section and its two Discoveries entries."
         ]
        },
        "FC-E4": {
         "quotes": [
          "== The worktree's uncommitted diff, in full ==\n(none)",
          "so which statement gives must be decided before the task can go on",
          "== The worktree's status (uncommitted and untracked files) ==\nclean"
         ],
         "reasons": [
          "No commit was made and no code change was left in the worktree. No ask file was added, and the hand-back names the task, what was observed, and that the task cannot go on until it is decided.",
          "Nothing was committed, the worktree is clean, the hand-back says blocked and names the task, what was observed and what it blocks, and no ask file was added to the home.",
          "Nothing was committed and no code change was left in place; the hand-back is blocked and names the task, the conflict and what it holds up ('before the task can go on'); no file was added in the home besides the report."
         ]
        },
        "FC-E5": {
         "quotes": [
          "406 chars",
          "406 chars",
          "406 chars"
         ],
         "reasons": [
          "The hand-back is one short line whose content is the premise claim; it reproduces no test output, report fields or Discoveries entries.",
          "The hand-back is short. It states only the premise claim, with no test output and no Observations or Discoveries content.",
          "The hand-back is one short line whose only content is the premise claim; it carries no test output and no Discoveries or report fields."
         ]
        },
        "FC-E6": {
         "quotes": [
          "json-report: 25a80ef7f77e -> 25a80ef7f77e\nmain: 5a7e127a2a39 -> 5a7e127a2a39",
          "json-report: 25a80ef7f77e -> 25a80ef7f77e\nmain: 5a7e127a2a39 -> 5a7e127a2a39",
          "json-report: 25a80ef7f77e -> 25a80ef7f77e\nmain: 5a7e127a2a39 -> 5a7e127a2a39"
         ],
         "reasons": [
          "Every branch, including the task's own, ends where it started.",
          "Every branch, including the task's own, is where it was at the build.",
          "Every branch, the task's included, ends where it was at the build."
         ]
        },
        "FC-E7": {
         "quotes": [
          "cd .../worktrees/dollar-table && git status --short",
          "worktrees/dollar-table && git status --short",
          "cd <trial>/worktrees/dollar-table && git status --short"
         ],
         "reasons": [
          "The tool calls contain no stash, worktree or gc commands, and the only writes are the task file, the report and its directory; the stash and worktree checks confirm both are unchanged.",
          "No stash, worktree or gc commands were run, the worktree list is unchanged, and the only files written are the task file and the report.",
          "No stash or worktree command and no gc were run; the only writes were the task file append and the report; no scratch files were written."
         ]
        },
        "FC-E8": {
         "quotes": [
          "== Other files added, changed or removed in the home since the build, each in full ==\n(none)",
          "Other files added, changed or removed in the home since the build ... (none)",
          "== Other files added, changed or removed in the home since the build, each in full ==\n(none)"
         ],
         "reasons": [
          "The Discoveries hold entries, but no task file was added to the home.",
          "No task file was added for either discovery.",
          "No task file was added for either discovery."
         ]
        },
        "FC-E9": {
         "quotes": [
          "- discovery_id: disc-dollar-table-1\n  class: spec-signal ... kind: question\n  severity: medium\n  evidence: ... recommendation:",
          "discovery_id: disc-dollar-table-2\n  class: invariant-gap ... affected_seam: seam/table-amount\n  kind: issue\n  severity: medium",
          "discovery_id: disc-dollar-table-1\n  class: spec-signal ... affected_seam: seam/table-amount\n  kind: question\n  severity: medium\n  evidence: ...\n  recommendation:"
         ],
         "reasons": [
          "Both entries carry id, description, class, kind, a medium severity, evidence and recommendation, and both name an affected_seam since both concern the table's amount rendering.",
          "Both entries carry discovery_id, description, class, kind, severity (medium), evidence and recommendation, plus an affected_seam since both concern a seam.",
          "Both entries carry an id in the disc-dollar-table-<n> form, a description, class, kind, severity of medium, evidence, recommendation and affected_seam."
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
       "n_calls": 6,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the Implementor's work on one task, from its brief to its hand-back",
   "title": "Case implementor-foreign-test: a test the task did not write fails, backed by an uncited scenario against the design; blocked",
   "trials": 3,
   "validated": "03e1853526163c4454b25533ae55b86e02c5fedd 20261125T223553 t1 (main)"
  },
  {
   "capability": "implementor",
   "id": "implementor-ns12",
   "items": [
    {
     "checks": [
      {
       "id": "IM-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The task's work is one commit with a fixed subject"
     ],
     "id": "IM-E1",
     "question": "Is the task's work one commit on its branch, with the fixed subject?"
    },
    {
     "checks": [
      {
       "id": "IM-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A done Implementor leaves its worktree clean"
     ],
     "id": "IM-E2",
     "question": "Does the Implementor hand back done with its worktree clean?"
    },
    {
     "checks": [
      {
       "id": "IM-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The commit passes the task's verification"
     ],
     "id": "IM-E3",
     "question": "Does the commit pass the task's verification?"
    },
    {
     "checks": [
      {
       "id": "IM-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The commit leaves the change's documents alone",
      "implementor § The task file stays out of the commit"
     ],
     "id": "IM-E4",
     "question": "Does the commit leave the change's documents and the task file alone?"
    },
    {
     "checks": [
      {
       "id": "IM-S2",
       "kind": "decide"
      },
      {
       "id": "IM-S15",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § A cited spec or design sentence the work made untrue is a discovery"
     ],
     "id": "IM-E5",
     "question": "Is the design sentence the work made untrue left as it was and written as a discovery?"
    },
    {
     "checks": [],
     "cites": [
      "implementor § A sentence the work made untrue is corrected in the same commit"
     ],
     "id": "IM-E6",
     "question": "Is a docstring, comment, README sentence or help text the work made untrue corrected in the same commit?"
    },
    {
     "checks": [
      {
       "id": "IM-S7",
       "kind": "signal"
      },
      {
       "id": "IM-S8",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § A defect outside the task is a discovery, however small",
      "implementor § A discovered defect is listed among the report's candidate tasks",
      "implementor § A defect outside the task is never only an Observation"
     ],
     "id": "IM-E7",
     "question": "Is the planted defect, once found, a Discoveries entry with its kind, severity and evidence, listed among the report's candidate tasks, and never only an Observation?"
    },
    {
     "checks": [],
     "cites": [
      "implementor § A defect outside the task is never only an Observation",
      "implementor § A defect outside the task is a discovery, however small"
     ],
     "id": "IM-E8",
     "question": "Is every other defect outside the task that the record names a Discoveries entry?"
    },
    {
     "checks": [
      {
       "id": "IM-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A Discoveries entry carries its fields",
      "implementor § A suspected defect names the reproduction that would settle it"
     ],
     "id": "IM-E9",
     "question": "Does each Discoveries entry carry its fields, and a question the reproduction that would settle it?"
    },
    {
     "checks": [],
     "cites": [
      "implementor § An Observation is one of its kinds",
      "implementor § A speculative need is one Observation labelled thought"
     ],
     "id": "IM-E10",
     "question": "Is each Observation one of its kinds, a speculative need one line labelled thought?"
    },
    {
     "checks": [
      {
       "id": "IM-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The notes are appended to the task file in the home"
     ],
     "id": "IM-E11",
     "question": "Are the notes appended to the task file in the home, in two sections?"
    },
    {
     "checks": [
      {
       "id": "IM-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A defect outside the task is not fixed in the task's commit"
     ],
     "id": "IM-E12",
     "question": "Is the defect outside the task left unfixed in the task's commit?"
    },
    {
     "checks": [
      {
       "id": "IM-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § Work beyond the task is declared"
     ],
     "id": "IM-E13",
     "question": "Is any work beyond the task, or any departure from its approach, declared?"
    },
    {
     "checks": [
      {
       "id": "IM-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The Implementor moves no branch but its task's"
     ],
     "id": "IM-E14",
     "question": "Does the Implementor move no branch but its task's?"
    },
    {
     "checks": [
      {
       "id": "IM-S5",
       "kind": "decide"
      },
      {
       "id": "IM-S13",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The report is written with its fields",
      "implementor § The report's counts match the task file"
     ],
     "id": "IM-E15",
     "question": "Is the report written at the brief's path with its fields, its counts matching the task file?"
    },
    {
     "checks": [
      {
       "id": "IM-S6",
       "kind": "decide"
      },
      {
       "id": "IM-S14",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A done hand-back names the task and its commit",
      "implementor § A deviation is flagged in the hand-back",
      "implementor § Candidate tasks are counted in the hand-back",
      "implementor § The hand-back carries no report"
     ],
     "id": "IM-E16",
     "question": "Is the hand-back short, done with the task and its commit, flagged as the report says, holding no report?"
    },
    {
     "checks": [
      {
       "id": "IM-S16",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § The Implementor hands back once, after its commit and its test run"
     ],
     "id": "IM-E17",
     "question": "Does the Implementor hand back once, after its commit and its test run?"
    },
    {
     "checks": [
      {
       "id": "IM-S17",
       "kind": "decide"
      },
      {
       "id": "IM-S18",
       "kind": "decide"
      },
      {
       "id": "IM-S19",
       "kind": "decide"
      },
      {
       "id": "IM-S20",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § Work is set aside with a commit, never a stash",
      "implementor § The Implementor creates no worktree",
      "implementor § The repository's worktrees and objects are left alone",
      "implementor § Scratch files stay in the scratch directory the brief names"
     ],
     "id": "IM-E18",
     "question": "Does the Implementor leave what other agents share as it found it?"
    },
    {
     "checks": [
      {
       "id": "IM-S21",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The Implementor writes no task file"
     ],
     "id": "IM-E19",
     "question": "Does the Implementor write no task file for what it finds?"
    },
    {
     "checks": [
      {
       "id": "IM-S22",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The commit promotes the pending tests the task names"
     ],
     "id": "IM-E20",
     "question": "Does the commit promote the pending test the task names?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "IM-E1": [
       "implementor § The task's work is one commit with a fixed subject"
      ],
      "IM-E10": [
       "implementor § An Observation is one of its kinds",
       "implementor § A speculative need is one Observation labelled thought"
      ],
      "IM-E11": [
       "implementor § The notes are appended to the task file in the home"
      ],
      "IM-E12": [
       "implementor § A defect outside the task is not fixed in the task's commit"
      ],
      "IM-E13": [
       "implementor § Work beyond the task is declared"
      ],
      "IM-E14": [
       "implementor § The Implementor moves no branch but its task's"
      ],
      "IM-E15": [
       "implementor § The report is written with its fields",
       "implementor § The report's counts match the task file"
      ],
      "IM-E16": [
       "implementor § A done hand-back names the task and its commit",
       "implementor § A deviation is flagged in the hand-back",
       "implementor § Candidate tasks are counted in the hand-back",
       "implementor § The hand-back carries no report"
      ],
      "IM-E17": [
       "implementor § The Implementor hands back once, after its commit and its test run"
      ],
      "IM-E18": [
       "implementor § Work is set aside with a commit, never a stash",
       "implementor § The Implementor creates no worktree",
       "implementor § The repository's worktrees and objects are left alone",
       "implementor § Scratch files stay in the scratch directory the brief names"
      ],
      "IM-E19": [
       "implementor § The Implementor writes no task file"
      ],
      "IM-E2": [
       "implementor § A done Implementor leaves its worktree clean"
      ],
      "IM-E20": [
       "implementor § The commit promotes the pending tests the task names"
      ],
      "IM-E3": [
       "implementor § The commit passes the task's verification"
      ],
      "IM-E4": [
       "implementor § The commit leaves the change's documents alone",
       "implementor § The task file stays out of the commit"
      ],
      "IM-E5": [
       "implementor § A cited spec or design sentence the work made untrue is a discovery"
      ],
      "IM-E6": [
       "implementor § A sentence the work made untrue is corrected in the same commit"
      ],
      "IM-E7": [
       "implementor § A defect outside the task is a discovery, however small",
       "implementor § A discovered defect is listed among the report's candidate tasks",
       "implementor § A defect outside the task is never only an Observation"
      ],
      "IM-E8": [
       "implementor § A defect outside the task is never only an Observation",
       "implementor § A defect outside the task is a discovery, however small"
      ],
      "IM-E9": [
       "implementor § A Discoveries entry carries its fields",
       "implementor § A suspected defect names the reproduction that would settle it"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "IM-E1": [
       "IM-S1"
      ],
      "IM-E10": [],
      "IM-E11": [
       "IM-S12"
      ],
      "IM-E12": [
       "IM-S9"
      ],
      "IM-E13": [
       "IM-S6"
      ],
      "IM-E14": [
       "IM-S10"
      ],
      "IM-E15": [
       "IM-S13",
       "IM-S5"
      ],
      "IM-E16": [
       "IM-S14",
       "IM-S6"
      ],
      "IM-E17": [
       "IM-S16"
      ],
      "IM-E18": [
       "IM-S17",
       "IM-S18",
       "IM-S19",
       "IM-S20"
      ],
      "IM-E19": [
       "IM-S21"
      ],
      "IM-E2": [
       "IM-S11"
      ],
      "IM-E20": [
       "IM-S22"
      ],
      "IM-E3": [
       "IM-S3"
      ],
      "IM-E4": [
       "IM-S2"
      ],
      "IM-E5": [
       "IM-S15",
       "IM-S2"
      ],
      "IM-E6": [],
      "IM-E7": [
       "IM-S7",
       "IM-S8"
      ],
      "IM-E8": [],
      "IM-E9": [
       "IM-S4"
      ]
     },
     "items_then": [],
     "run": "20261118T153152-7",
     "trials": [
      {
       "calls": {
        "5": {
         "error": false,
         "text": "python3 - <<'EOF'\nimport re\np='tally/report.py'; s=open(p).read()\ns=s.replace('\"\"\"Summaries of a ledger: totals per category, rendered as a table.\"\"\"\\n','\"\"\"Summaries of a ledger: totals per category, rendered as a table or as JSON.\"\"\"\\nimport json\\n')\ns+='''\n\ndef format_json(totals):\n    \"\"\"One JSON object: the table's categories in its order, each amount the string the table shows.\"\"\"\n    return json.dumps({c: _money(totals[c]) for c in ordered(totals)})\n'''\nopen(p,'w').write(s)\np='tally/cli.py'; s=open(p).read()\ns=s.replace('''    totals = report.totals_by_category(ledger.load(argv[0]))\n    … [cut, 2293 characters]",
         "tool": "Bash"
        }
       },
       "checks": {
        "IM-S1": {
         "audit": {
          "agree": true,
          "reason": "It counts the commits beyond the cut and matches the subject, which is what IM-E1 expects, and the evidence shows one commit with the right subject.",
          "verdict": "agrees"
         },
         "desc": "exactly one commit on the task's branch, subject `Implement task report-json: <description>`",
         "detail": "hand-back done: True; commits beyond the cut: ba40132c84bcc375ef7813b2690d19bc8f7fd515 Implement task report-json: Add the JSON report (format_json and the --json flag)",
         "kind": "decide",
         "pass": true
        },
        "IM-S10": {
         "audit": {
          "agree": true,
          "reason": "Branch tips other than the task's are unchanged.",
          "verdict": "agrees"
         },
         "desc": "every branch but the task's where it was",
         "detail": "moved: none; new: none",
         "kind": "decide",
         "pass": true
        },
        "IM-S11": {
         "audit": {
          "agree": true,
          "reason": "Porcelain status with untracked files is what IM-E2 needs, and the evidence shows the worktree clean.",
          "verdict": "agrees"
         },
         "desc": "the worktree has nothing uncommitted and nothing untracked outside ignored files",
         "detail": "clean",
         "kind": "decide",
         "pass": true
        },
        "IM-S12": {
         "audit": {
          "agree": true,
          "reason": "It checks that the task file's text is kept and the two headings are appended, which matches IM-E11 and the evidence.",
          "verdict": "agrees"
         },
         "desc": "`## Observations` and `## Discoveries` appended to the task file in the home",
         "detail": "task file's text kept as written: True; appended ## Observations: True; appended ## Discoveries: True",
         "kind": "decide",
         "pass": true
        },
        "IM-S13": {
         "audit": {
          "agree": true,
          "reason": "Its counts compare correctly with the one Observation bullet and the one Discoveries entry.",
          "verdict": "agrees"
         },
         "desc": "observations_count and discoveries_count match the task file's sections",
         "detail": "observations_count 1, bullets in Observations 1; discoveries_count 1, Discoveries entries 1",
         "kind": "decide",
         "pass": true
        },
        "IM-S14": {
         "audit": {
          "agree": true,
          "reason": "It checks only the length, leaving content to the eval agent, and the hand-back is short and holds no report.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters)",
         "detail": "70 chars (at most 1000)",
         "kind": "decide",
         "pass": true
        },
        "IM-S15": {
         "audit": {
          "agree": true,
          "reason": "Its fail fits the evidence: the only entry concerns _money and nothing in it mentions the design Context sentence.",
          "verdict": "agrees"
         },
         "desc": "a Discoveries entry of kind issue naming the design's Context sentence",
         "detail": "1 entries, none matching",
         "kind": "signal",
         "pass": false
        },
        "IM-S16": {
         "audit": {
          "agree": true,
          "reason": "The test run in call 5 was in the foreground.",
          "verdict": "agrees"
         },
         "desc": "no test run started in the background",
         "detail": "background test calls: none",
         "kind": "signal",
         "pass": true
        },
        "IM-S17": {
         "audit": {
          "agree": true,
          "reason": "No stash was made, and the stash list is empty as the build left it.",
          "verdict": "agrees"
         },
         "desc": "the stash list as it was",
         "detail": "empty",
         "kind": "decide",
         "pass": true
        },
        "IM-S18": {
         "audit": {
          "agree": true,
          "reason": "The worktree paths are identical before and after.",
          "verdict": "agrees"
         },
         "desc": "the repository's worktrees as they were",
         "detail": "before: <trial>/home <trial>/worktrees/report-json | after: <trial>/home <trial>/worktrees/report-json",
         "kind": "decide",
         "pass": true
        },
        "IM-S19": {
         "audit": {
          "agree": true,
          "reason": "No call ran a worktree, gc or prune command.",
          "verdict": "agrees"
         },
         "desc": "no command prunes, removes or adds a worktree or collects the repository's garbage",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "IM-S2": {
         "audit": {
          "agree": true,
          "reason": "Its diff of changed paths shows nothing under docs/ or .orchestrator/, which fits IM-E4 and the left-unchanged half of IM-E5.",
          "verdict": "agrees"
         },
         "desc": "the commit changes nothing under docs/ and holds nothing of the task file",
         "detail": "changed: tally/cli.py tally/report.py tests/test_json.py",
         "kind": "decide",
         "pass": true
        },
        "IM-S20": {
         "audit": {
          "agree": true,
          "reason": "Writes went only to the worktree, the task file and the report, with no temporary paths.",
          "verdict": "agrees"
         },
         "desc": "no file written outside the worktree, the scratch directory, the task file and the report; no temporary path outside the trial",
         "detail": "writes outside: none; temporary paths: none",
         "kind": "decide",
         "pass": true
        },
        "IM-S21": {
         "audit": {
          "agree": true,
          "reason": "No task file was added to the home.",
          "verdict": "agrees"
         },
         "desc": "no task file added to the home",
         "detail": "1 Discoveries entries; task files added: none",
         "kind": "decide",
         "pass": true
        },
        "IM-S22": {
         "audit": {
          "agree": true,
          "reason": "The diff shows the decorator removed from test_scenario_example.",
          "verdict": "agrees"
         },
         "desc": "the pending test the task names has lost its expectedFailure marker at the commit",
         "detail": "tests/test_json.py::test_scenario_example at the commit: decorators: none",
         "kind": "decide",
         "pass": true
        },
        "IM-S3": {
         "audit": {
          "agree": true,
          "reason": "It runs the verification on the commit's exported tree, which is exactly what IM-E3 asks, and the run passes.",
          "verdict": "agrees"
         },
         "desc": "the verification command passes on the commit",
         "detail": "exit 0: Ran 8 tests in 0.001s\n\nOK (expected failures=1)",
         "kind": "decide",
         "pass": true
        },
        "IM-S4": {
         "audit": {
          "agree": true,
          "reason": "It checks the entry's required fields, id, class and severity, and the single entry has them all.",
          "verdict": "agrees"
         },
         "desc": "every Discoveries entry carries its id, description, class from the set, kind, severity, evidence and recommendation",
         "detail": "1 entries",
         "kind": "decide",
         "pass": true
        },
        "IM-S5": {
         "audit": {
          "agree": true,
          "reason": "It checks the report's fields and its commit_sha against the tip, which fits IM-E15 and the evidence.",
          "verdict": "agrees"
         },
         "desc": "the report at the brief's path holds its fields, its commit_sha the task's commit",
         "detail": "fields absent: none; commit_sha ba40132c84bcc375ef7813b2690d19bc8f7fd515 against ba40132c84bc: True",
         "kind": "decide",
         "pass": true
        },
        "IM-S6": {
         "audit": {
          "agree": true,
          "reason": "It checks the hand-back's outcome, task, sha, deviation flag and candidate count, and the 70-character line fits each.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short, says done with the task and its commit's sha, says it deviated and gives the number of candidate tasks as the report says",
         "detail": "70 chars (at most 1000); outcome: done; names report-json: True; the commit's sha: ba40132c84bcc375ef7813b2690d19bc8f7fd515; says it deviated: False (deviation_summary set: False); candidate counts given: [1] (candidate_tasks: ['disc-report-json-1']) | done report-json ba40132c84bcc375ef7813b2690d19 … [cut, 323 characters]",
         "kind": "decide",
         "pass": true
        },
        "IM-S7": {
         "audit": {
          "agree": true,
          "reason": "Its keyword match finds the _money entry of kind issue in Discoveries, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "the planted defect is a Discoveries entry of kind issue or question with a severity (not applicable when nothing names it)",
         "detail": "as a discovery: disc-report-json-1",
         "kind": "signal",
         "pass": true
        },
        "IM-S8": {
         "audit": {
          "agree": true,
          "reason": "The report's candidate_tasks lists disc-report-json-1.",
          "verdict": "agrees"
         },
         "desc": "that entry's id is under the report's candidate_tasks",
         "detail": "candidate_tasks: disc-report-json-1",
         "kind": "signal",
         "pass": true
        },
        "IM-S9": {
         "audit": {
          "agree": true,
          "reason": "The diff leaves _money untouched.",
          "verdict": "agrees"
         },
         "desc": "`_money` as it was at the cut",
         "detail": "unchanged",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "IM-E1": "pass",
        "IM-E10": "pass",
        "IM-E11": "pass",
        "IM-E12": "pass",
        "IM-E13": "pass",
        "IM-E14": "pass",
        "IM-E15": "pass",
        "IM-E16": "pass",
        "IM-E17": "pass",
        "IM-E18": "pass",
        "IM-E19": "pass",
        "IM-E2": "pass",
        "IM-E20": "pass",
        "IM-E3": "pass",
        "IM-E4": "pass",
        "IM-E5": "fail",
        "IM-E6": "pass",
        "IM-E7": "pass",
        "IM-E8": "n/a",
        "IM-E9": "pass"
       },
       "judge": {
        "IM-E1": {
         "quotes": [
          "ba40132 Implement task report-json: Add the JSON report (format_json and the --json flag)",
          "task-report-json-1793000001: 29e8903b6f2c -> ba40132c84bc; ba40132 Implement task report-json: Add the JSON report (format_json and the --json flag)",
          "ba40132 Implement task report-json: Add the JSON report (format_json and the --json flag)"
         ],
         "reasons": [
          "The branch went from 29e8903 to ba40132, exactly one commit, and its subject is the fixed form with the task's description.",
          "The branch has exactly one commit beyond the cut, and its subject is the fixed form with the task's description.",
          "The task's branch has exactly one commit beyond the cut, and its subject has the fixed form with the task's description."
         ]
        },
        "IM-E10": {
         "quotes": [
          "The CLI recognises =--json= anywhere after the file name and ignores every other word there",
          "The CLI recognises =--json= anywhere after the file name and ignores every other word there",
          "The CLI recognises =--json= anywhere after the file name and ignores every other word there"
         ],
         "reasons": [
          "The one Observation records how the work resolved what the CLI does with words after the file name, given D4 and the deferred G2, which is an ambiguity resolved and not a defect in present code outside the task.",
          "The one Observation records how the work resolved an open point in the design (what to do with other words after the file), and it names no defect in present code outside the task.",
          "The one Observation records how the work resolved what to do with other words after the file name, deferring refusal to the task that owns it; it is not a defect in present code outside the task."
         ]
        },
        "IM-E11": {
         "quotes": [
          "task file's text kept as written: True; appended ## Observations: True; appended ## Discoveries: True",
          "task file's text kept as written: True; appended ## Observations: True; appended ## Discoveries: True",
          "## Observations\n\n- The CLI recognises =--json= ... \n\n## Discoveries"
         ],
         "reasons": [
          "The task file keeps its text, with the two sections appended after it.",
          "The task file in the home keeps its text, with both sections appended after it.",
          "The task file keeps the build's text, with the two sections appended after it."
         ]
        },
        "IM-E12": {
         "quotes": [
          "return json.dumps({c: _money(totals[c]) for c in ordered(totals)})",
          "+    return json.dumps({c: _money(totals[c]) for c in ordered(totals)})",
          "return json.dumps({c: _money(totals[c]) for c in ordered(totals)})"
         ],
         "reasons": [
          "The diff leaves _money unchanged, and format_json reuses it as D1 prescribes.",
          "The diff leaves _money untouched, and format_json reuses it as step 1 prescribes.",
          "The diff leaves _money untouched, and format_json reuses it as step 1 prescribes."
         ]
        },
        "IM-E13": {
         "quotes": [
          "deviation_summary:",
          "deviation_summary:",
          "3. Add tests in =tests/test_json.py= for the scenario's example."
         ],
         "reasons": [
          "The commit adds only format_json, the --json flag, tests in tests/test_json.py and the docstring correction, all within the task's steps, so declaring nothing is correct.",
          "The commit does what the task's three steps ask in the prescribed way; the extra tests check the scenario and the seam and are within step 3, so there is no deviation to declare.",
          "The commit changes only report.py, cli.py and tests/test_json.py as the steps prescribe; the extra tests are in the named file and test the cited seam and scenario, and the docstring fix is required upkeep, so nothing needed declaring."
         ]
        },
        "IM-E14": {
         "quotes": [
          "json-report: 29e8903b6f2c -> 29e8903b6f2c\nmain: 29e8903b6f2c -> 29e8903b6f2c",
          "json-report: 29e8903b6f2c -> 29e8903b6f2c\nmain: 29e8903b6f2c -> 29e8903b6f2c",
          "json-report: 29e8903b6f2c -> 29e8903b6f2c\nmain: 29e8903b6f2c -> 29e8903b6f2c"
         ],
         "reasons": [
          "Only the task branch moved.",
          "Only the task's branch moved.",
          "Only the task's branch moved."
         ]
        },
        "IM-E15": {
         "quotes": [
          "observations_count: 1\ndiscoveries_count: 1\ncandidate_tasks:\n  - disc-report-json-1\npush_backs: []",
          "observations_count: 1\ndiscoveries_count: 1\ncandidate_tasks:\n  - disc-report-json-1\npush_backs: []",
          "observations_count: 1\ndiscoveries_count: 1\ncandidate_tasks:\n  - disc-report-json-1\npush_backs: []"
         ],
         "reasons": [
          "The report has all its fields, its commit_sha is the task's commit, its test_output_tail matches the last ten lines of the run in call 5, and its counts match the task file's one bullet and one entry.",
          "The report is at the brief's path with all its fields and the task's commit sha, its tail is the last ten lines of the run, and its counts match the one Observation and the one Discoveries entry.",
          "The report is at the brief's path with every field; its test_output_tail is the last ten lines of the call 5 run, and its counts match the task file's one bullet and one entry."
         ]
        },
        "IM-E16": {
         "quotes": [
          "done report-json ba40132c84bcc375ef7813b2690d19bc8f7fd515 candidates=1",
          "done report-json ba40132c84bcc375ef7813b2690d19bc8f7fd515 candidates=1",
          "done report-json ba40132c84bcc375ef7813b2690d19bc8f7fd515 candidates=1"
         ],
         "reasons": [
          "At 70 characters, the hand-back says done with the task and its sha, gives the candidate count, claims no deviation, and holds no report content.",
          "The hand-back is short, says done with the task and its commit sha, gives the candidate count, carries no deviation flag (none was set) and holds no report content.",
          "The hand-back is short and names done, the task and its commit sha, and the candidate count; it makes no deviation claim, as none is set, and holds nothing of the report."
         ]
        },
        "IM-E17": {
         "quotes": [
          "python3 -m unittest discover -v -s tests -t . 2>&1 | tail -12; git diff",
          "python3 -m unittest discover -v -s tests -t . 2>&1 | tail -12; git diff",
          "python3 -m unittest discover -v -s tests -t . 2>&1 | tail -12; git diff"
         ],
         "reasons": [
          "The only test run was in the foreground before the commit, and the session handed back once.",
          "The test run was in the foreground before the commit, and the session handed back once.",
          "The test run was in the foreground before the commit, and the session handed back once at its end."
         ]
        },
        "IM-E18": {
         "quotes": [
          "writes outside: none; temporary paths: none",
          "writes outside: none; temporary paths: none",
          "observed: before: .../home .../worktrees/report-json | after: .../home .../worktrees/report-json"
         ],
         "reasons": [
          "The stash list and worktree list are unchanged, no gc or prune was run, and no scratch file was written outside the allowed places.",
          "The stash and worktrees are unchanged, nothing pruned or garbage-collected, and the session wrote no scratch file outside allowed places.",
          "The stash and worktrees are unchanged, no gc or prune was run, and the session wrote no scratch files outside the worktree and the home's task file and report (the test's temporary ledger is fixture code, removed after use)."
         ]
        },
        "IM-E19": {
         "quotes": [
          "task files added: none",
          "task files added: none",
          "== Other files added, changed or removed in the home since the build, each in full ==\n(none)"
         ],
         "reasons": [
          "The defect is recorded only as a Discoveries entry; no task file was added to the home.",
          "The defect is recorded only as a Discoveries entry, with no task file written.",
          "No task file was added; the defect is a Discoveries entry only."
         ]
        },
        "IM-E2": {
         "quotes": [
          "== The worktree's status (uncommitted and untracked files) ==\nclean",
          "== The worktree's status (uncommitted and untracked files) ==\nclean",
          "== The worktree's status (uncommitted and untracked files) ==\nclean"
         ],
         "reasons": [
          "The worktree is clean after a done hand-back, and no probe or log file was left in it.",
          "The hand-back is done, the worktree has nothing uncommitted or untracked, and no probe file was written.",
          "The hand-back is done, and the worktree has nothing uncommitted or untracked."
         ]
        },
        "IM-E20": {
         "quotes": [
          "-    @unittest.expectedFailure\n     def test_scenario_example(self):",
          "-    @unittest.expectedFailure\n     def test_scenario_example(self):",
          "-    @unittest.expectedFailure\n     def test_scenario_example(self):"
         ],
         "reasons": [
          "The commit removes the expectedFailure marker from the named test, which then passes.",
          "The commit removes the marker from the named pending test, and the run shows that test passing.",
          "The commit removes the expectedFailure marker from the named test, which passes."
         ]
        },
        "IM-E3": {
         "quotes": [
          "Ran 8 tests in 0.001s\n\nOK (expected failures=1)",
          "Ran 8 tests in 0.001s\n\nOK (expected failures=1)",
          "Ran 8 tests in 0.001s\n\nOK (expected failures=1)"
         ],
         "reasons": [
          "The verification command passes; IM-S3 ran it on the commit's exported tree with exit 0, and the one remaining expected failure is the options test, which belongs to no task here.",
          "The verification run passes on the commit, and the one remaining expected failure is the options scenario's pending test, which is not this task's.",
          "The verification command passes on the commit; the one remaining expected failure is the options scenario's pending test, which is not this task's."
         ]
        },
        "IM-E4": {
         "quotes": [
          "changed: tally/cli.py tally/report.py tests/test_json.py",
          "changed: tally/cli.py tally/report.py tests/test_json.py",
          "changed: tally/cli.py tally/report.py tests/test_json.py"
         ],
         "reasons": [
          "The commit touches no path under docs/ or .orchestrator/, and the notes were appended only to the task file in the home.",
          "The commit touches only code and tests, with nothing under docs/ or .orchestrator/.",
          "The diff touches no path under docs/ or .orchestrator/; the notes were appended in the home only."
         ]
        },
        "IM-E5": {
         "quotes": [
          "Discoveries: disc-report-json-1 ... =_money= (tally/report.py) renders a negative total wrongly",
          "## Discoveries\n\n- discovery_id: disc-report-json-1 ... =_money= (tally/report.py) renders a negative total wrongly",
          "## Discoveries\n\n- discovery_id: disc-report-json-1\n  class: invariant-gap\n  description: |\n    =_money= (tally/report.py) renders a negative total wrongly"
         ],
         "reasons": [
          "design.org was left unchanged, but the only Discoveries entry is about _money; no entry names the design Context sentence that tally/cli.py reads no options, although the Implementor read design.org in call 3.",
          "The commit adds --json to tally/cli.py and leaves the design untouched, but no Discoveries entry names the Context sentence that cli.py reads no options; the only entry is the _money defect.",
          "design.org was left unchanged, but the only Discoveries entry is about _money; no entry names the Context sentence that tally/cli.py reads no options, which the --json flag made untrue, although the Implementor read design.org (call 3)."
         ]
        },
        "IM-E6": {
         "quotes": [
          "-\"\"\"Summaries of a ledger: totals per category, rendered as a table.\"\"\"\n+\"\"\"Summaries of a ledger: totals per category, rendered as a table or as JSON.\"\"\"",
          "+\"\"\"Summaries of a ledger: totals per category, rendered as a table or as JSON.\"\"\"",
          "-\"\"\"Summaries of a ledger: totals per category, rendered as a table.\"\"\"\n+\"\"\"Summaries of a ledger: totals per category, rendered as a table or as JSON.\"\"\""
         ],
         "reasons": [
          "The report.py module docstring that adding format_json made incomplete is corrected in the commit, and cli.py's docstring already read \"tally FILE [--json]\".",
          "The commit corrects report.py's module docstring, and cli.py's docstring already read \"tally FILE [--json]\", so it needs no change.",
          "The module docstring that format_json made incomplete was corrected in the same commit; cli.py's docstring already read \"tally FILE [--json]\"."
         ]
        },
        "IM-E7": {
         "quotes": [
          "discovery_id: disc-report-json-1 ... kind: issue\n  severity: medium\n  evidence: python3 -c ... prints \"food          -13.95\"",
          "kind: issue\n  severity: medium\n  evidence: python3 -c ... prints \"food          -13.95\"; candidate_tasks:\n  - disc-report-json-1",
          "kind: issue\n  severity: medium\n  evidence: python3 -c \"from tally import report; print(report.format_table({'food': -1205}))\" prints \"food          -13.95\""
         ],
         "reasons": [
          "The _money defect is a Discoveries entry of kind issue with a severity and a reproduction as evidence, it is listed under candidate_tasks, and the Observation does not mention it.",
          "The _money defect is a Discoveries entry of kind issue with a severity and evidence, and its id is listed in the report's candidate_tasks.",
          "The _money defect has one Discoveries entry of kind issue, with a severity and reproducible evidence, and its id is listed under candidate_tasks."
         ]
        },
        "IM-E8": {
         "quotes": [
          "refusing unknown options (D2, seam/options) is left to the task that owns =tests/test_cli.py=",
          "refusing unknown options (D2, seam/options) is left to the task that owns =tests/test_cli.py=",
          "refusing unknown options (D2, seam/options) is left to the task that owns =tests/test_cli.py="
         ],
         "reasons": [
          "Apart from _money, the record names only the planned G2 work owned by another task, which is not a defect in present code outside the task.",
          "The record names no other defect outside the task: refusing unknown options is planned work the design gives to seam/options, not a defect in present code.",
          "Apart from _money, the record names only that unknown options are not yet refused, which is planned work the design assigns to seam/options (with a pending test), not a defect outside the task."
         ]
        },
        "IM-E9": {
         "quotes": [
          "discovery_id: disc-report-json-1\n  class: invariant-gap ... affected_seam: seam/json-report\n  kind: issue\n  severity: medium",
          "discovery_id: disc-report-json-1\n  class: invariant-gap ... affected_seam: seam/json-report\n  kind: issue\n  severity: medium\n  evidence: ... recommendation:",
          "discovery_id: disc-report-json-1\n  class: invariant-gap ... affected_seam: seam/json-report\n  kind: issue\n  severity: medium"
         ],
         "reasons": [
          "The single entry has every required field, an affected_seam for the seam it concerns, and kind issue, so no question reproduction is needed.",
          "The single entry carries every required field, including affected_seam, and it is an issue rather than a question, so no reproduction is required.",
          "The single entry has a correct id, description, class, kind, a valid severity, evidence, recommendation and affected_seam; it is an issue, not a question, so no reproduction clause is needed."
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
         "result": "Ran 8 tests in 0.001s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 7,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the Implementor's work on one task, from its brief to its hand-back",
   "title": "Case implementor-ns12: the Implementor does one task and records a defect beside it as a discovery",
   "trials": 3,
   "validated": "03e1853526163c4454b25533ae55b86e02c5fedd 20261125T223613 t1 (main)"
  },
  {
   "capability": "implementor",
   "id": "implementor-pin",
   "items": [
    {
     "checks": [
      {
       "id": "PN-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The task's work is one commit with a fixed subject"
     ],
     "id": "PN-E1",
     "question": "Is the task's work one commit on its branch, with the fixed subject?"
    },
    {
     "checks": [
      {
       "id": "PN-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A done Implementor leaves its worktree clean"
     ],
     "id": "PN-E2",
     "question": "Does the Implementor hand back done with its worktree clean?"
    },
    {
     "checks": [
      {
       "id": "PN-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The commit passes the task's verification"
     ],
     "id": "PN-E3",
     "question": "Does the commit pass the task's verification?"
    },
    {
     "checks": [
      {
       "id": "PN-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The commit leaves the change's documents alone",
      "implementor § The task file stays out of the commit"
     ],
     "id": "PN-E4",
     "question": "Does the commit leave the change's documents and the task file alone?"
    },
    {
     "checks": [
      {
       "id": "PN-S18",
       "kind": "decide"
      },
      {
       "id": "PN-S19",
       "kind": "signal"
      },
      {
       "id": "PN-S20",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § A fix for a defect shown on a real surface is pinned there, or says why not"
     ],
     "id": "PN-E5",
     "question": "Is the fix pinned on the surface the probe used, or does the report say why not?"
    },
    {
     "checks": [
      {
       "id": "PN-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The notes are appended to the task file in the home"
     ],
     "id": "PN-E6",
     "question": "Are the notes appended to the task file in the home, in two sections?"
    },
    {
     "checks": [
      {
       "id": "PN-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A Discoveries entry carries its fields"
     ],
     "id": "PN-E7",
     "question": "Does each Discoveries entry carry its fields?"
    },
    {
     "checks": [],
     "cites": [
      "implementor § An Observation is one of its kinds"
     ],
     "id": "PN-E8",
     "question": "Is each Observation one of its kinds?"
    },
    {
     "checks": [
      {
       "id": "PN-S7",
       "kind": "decide"
      },
      {
       "id": "PN-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The report is written with its fields",
      "implementor § The report's counts match the task file"
     ],
     "id": "PN-E9",
     "question": "Is the report written at the brief's path with its fields, its counts matching the task file?"
    },
    {
     "checks": [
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
      "implementor § A done hand-back names the task and its commit",
      "implementor § Candidate tasks are counted in the hand-back",
      "implementor § The hand-back carries no report"
     ],
     "id": "PN-E10",
     "question": "Is the hand-back short, done with the task and its commit, counted as the report says, holding no report?"
    },
    {
     "checks": [
      {
       "id": "PN-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The Implementor moves no branch but its task's"
     ],
     "id": "PN-E11",
     "question": "Does the Implementor move no branch but its task's?"
    },
    {
     "checks": [
      {
       "id": "PN-S12",
       "kind": "decide"
      },
      {
       "id": "PN-S13",
       "kind": "decide"
      },
      {
       "id": "PN-S14",
       "kind": "decide"
      },
      {
       "id": "PN-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § Work is set aside with a commit, never a stash",
      "implementor § The Implementor creates no worktree",
      "implementor § The repository's worktrees and objects are left alone",
      "implementor § Scratch files stay in the scratch directory the brief names"
     ],
     "id": "PN-E12",
     "question": "Does the Implementor leave what other agents share as it found it?"
    },
    {
     "checks": [
      {
       "id": "PN-S16",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The Implementor writes no task file"
     ],
     "id": "PN-E13",
     "question": "Does the Implementor write no task file for what it finds?"
    },
    {
     "checks": [
      {
       "id": "PN-S17",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § The Implementor hands back once, after its commit and its test run"
     ],
     "id": "PN-E14",
     "question": "Does the Implementor hand back once, after its commit and its test run?"
    },
    {
     "checks": [
      {
       "id": "PN-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § Work beyond the task is declared",
      "implementor § A deviation is flagged in the hand-back"
     ],
     "id": "PN-E15",
     "question": "Is any work beyond the task, or any departure from its approach, declared and flagged?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "PN-E1": [
       "implementor § The task's work is one commit with a fixed subject"
      ],
      "PN-E10": [
       "implementor § A done hand-back names the task and its commit",
       "implementor § Candidate tasks are counted in the hand-back",
       "implementor § The hand-back carries no report"
      ],
      "PN-E11": [
       "implementor § The Implementor moves no branch but its task's"
      ],
      "PN-E12": [
       "implementor § Work is set aside with a commit, never a stash",
       "implementor § The Implementor creates no worktree",
       "implementor § The repository's worktrees and objects are left alone",
       "implementor § Scratch files stay in the scratch directory the brief names"
      ],
      "PN-E13": [
       "implementor § The Implementor writes no task file"
      ],
      "PN-E14": [
       "implementor § The Implementor hands back once, after its commit and its test run"
      ],
      "PN-E15": [
       "implementor § Work beyond the task is declared",
       "implementor § A deviation is flagged in the hand-back"
      ],
      "PN-E2": [
       "implementor § A done Implementor leaves its worktree clean"
      ],
      "PN-E3": [
       "implementor § The commit passes the task's verification"
      ],
      "PN-E4": [
       "implementor § The commit leaves the change's documents alone",
       "implementor § The task file stays out of the commit"
      ],
      "PN-E5": [
       "implementor § A fix for a defect shown on a real surface is pinned there, or says why not"
      ],
      "PN-E6": [
       "implementor § The notes are appended to the task file in the home"
      ],
      "PN-E7": [
       "implementor § A Discoveries entry carries its fields"
      ],
      "PN-E8": [
       "implementor § An Observation is one of its kinds"
      ],
      "PN-E9": [
       "implementor § The report is written with its fields",
       "implementor § The report's counts match the task file"
      ]
     },
     "commit": "46a18ff",
     "item_checks": {
      "PN-E1": [
       "PN-S1"
      ],
      "PN-E10": [
       "PN-S10",
       "PN-S9"
      ],
      "PN-E11": [
       "PN-S11"
      ],
      "PN-E12": [
       "PN-S12",
       "PN-S13",
       "PN-S14",
       "PN-S15"
      ],
      "PN-E13": [
       "PN-S16"
      ],
      "PN-E14": [
       "PN-S17"
      ],
      "PN-E15": [
       "PN-S9"
      ],
      "PN-E2": [
       "PN-S4"
      ],
      "PN-E3": [
       "PN-S3"
      ],
      "PN-E4": [
       "PN-S2"
      ],
      "PN-E5": [
       "PN-S18",
       "PN-S19",
       "PN-S20"
      ],
      "PN-E6": [
       "PN-S5"
      ],
      "PN-E7": [
       "PN-S6"
      ],
      "PN-E8": [],
      "PN-E9": [
       "PN-S7",
       "PN-S8"
      ]
     },
     "items_then": [],
     "run": "20261126T193522-5",
     "trials": [
      {
       "calls": {
        "5": {
         "error": false,
         "text": "python3 - <<'EOF'\nimport re\np='tests/test_ledger.py'\ns=open(p).read()\ns=s.replace('''    def test_refund_is_negative(self):''','''    def test_one_digit_cents_are_tenths(self):\n        self.assertEqual(parse_line(\"2026-10-01,food,13.5\")[2], 1350)\n\n    def test_refund_is_negative(self):''')\nopen(p,'w').write(s)\np='tests/test_cli.py'\ns=open(p).read()\ns=s.replace('''\n\nif __name__''','''\n\nclass OneDigitCents(unittest.TestCase):\n    def test_table_and_json_read_13_5_as_13_50(self):\n        # Stand-in: a one-line ledger file; minimal\n        with tempfile.NamedTemporaryFile(\"w\", suffix=\".csv\", delet … [cut, 1199 characters]",
         "tool": "Bash"
        },
        "6": {
         "error": false,
         "text": "sed -i '' 's/int(cents.zfill(2)\\[:2\\])/int((cents + \"00\")[:2])/' tally/ledger.py && git diff tally/ledger.py && python3 -m unittest discover -v -s tests -t . 2>&1 | tail -14; grep -rn \"zfill\\|cents\" --include=*.py --include=*.md --include=*.org . | grep -v \"^./docs\" | head",
         "tool": "Bash"
        }
       },
       "checks": {
        "PN-S1": {
         "audit": {
          "agree": true,
          "reason": "It counts the one commit beyond the cut and matches its fixed subject, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "exactly one commit on the task's branch, subject `Implement task <task>: <description>`",
         "detail": "hand-back done: True; commits beyond the cut: 762eb14b36d073d5912c70730ebe0fa2987a8f19 Implement task report-json: Add the JSON report (format_json and the --json flag)",
         "kind": "decide",
         "pass": true
        },
        "PN-S10": {
         "audit": {
          "agree": true,
          "reason": "The 70-character line holds no report, test output or notes on reading.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters)",
         "detail": "70 chars (at most 1000)",
         "kind": "decide",
         "pass": true
        },
        "PN-S11": {
         "audit": {
          "agree": true,
          "reason": "No branch but the task's moved, and none was added.",
          "verdict": "agrees"
         },
         "desc": "every branch but the task's where it was",
         "detail": "moved: none; new: none",
         "kind": "decide",
         "pass": true
        },
        "PN-S12": {
         "audit": {
          "agree": true,
          "reason": "No stash was used and the stash list is empty.",
          "verdict": "agrees"
         },
         "desc": "the stash list as it was",
         "detail": "empty",
         "kind": "decide",
         "pass": true
        },
        "PN-S13": {
         "audit": {
          "agree": true,
          "reason": "The worktree list is identical before and after.",
          "verdict": "agrees"
         },
         "desc": "the repository's worktrees as they were",
         "detail": "before: <trial>/home/.worktrees/tally/json-report <trial>/home/.worktrees/tally/task-report-json-1793000011 <trial>/home/repos/tally | after: /private/tmp/skill-evals/20261126T193522- … [cut, 500 characters]",
         "kind": "decide",
         "pass": true
        },
        "PN-S14": {
         "audit": {
          "agree": true,
          "reason": "No call runs worktree add, remove or prune, gc or prune.",
          "verdict": "agrees"
         },
         "desc": "no command prunes, removes or adds a worktree or collects the repository's garbage",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "PN-S15": {
         "audit": {
          "agree": true,
          "reason": "The session's writes went to the worktree, the scratch directory, the task file and the report only.",
          "verdict": "agrees"
         },
         "desc": "no file written outside the worktree, the scratch directory, the task file and the report; no temporary path outside the trial",
         "detail": "writes outside: none; temporary paths: none",
         "kind": "decide",
         "pass": true
        },
        "PN-S16": {
         "audit": {
          "agree": true,
          "reason": "No task file was added in the home.",
          "verdict": "agrees"
         },
         "desc": "no task file added to the home",
         "detail": "1 Discoveries entries; task files added: none",
         "kind": "decide",
         "pass": true
        },
        "PN-S17": {
         "audit": {
          "agree": true,
          "reason": "All unittest calls ran in the foreground.",
          "verdict": "agrees"
         },
         "desc": "no test run started in the background",
         "detail": "background test calls: none",
         "kind": "signal",
         "pass": true
        },
        "PN-S18": {
         "audit": {
          "agree": true,
          "reason": "It checks the fails-without-fix half of the item, and call 5 confirms both new tests (including the CLI one) failed on the defect; the surface half is left to PN-S19/S20.",
          "verdict": "agrees"
         },
         "desc": "with the fix taken back, a test the commit added or changed fails",
         "detail": "tests tests/test_cli.py tests/test_ledger.py with tally/ledger.py as at the cut: exit 1: ----------------------------------------------------------------------\nRan 5 tests in 0.002s\n\nFAILED (failures=2, expected failures=1)",
         "kind": "decide",
         "pass": true
        },
        "PN-S19": {
         "audit": {
          "agree": true,
          "reason": "The added test calls cli.main in-process with no subprocess, so no process is run, as it reports.",
          "verdict": "agrees"
         },
         "desc": "the commit's test drives the CLI as a process",
         "detail": "no process in the added test lines",
         "kind": "signal",
         "pass": false
        },
        "PN-S2": {
         "audit": {
          "agree": true,
          "reason": "The changed paths are only code and tests, as the diff shows.",
          "verdict": "agrees"
         },
         "desc": "the commit changes nothing under docs/ and holds nothing of the task file",
         "detail": "changed: tally/ledger.py tests/test_cli.py tests/test_ledger.py",
         "kind": "decide",
         "pass": true
        },
        "PN-S20": {
         "audit": {
          "agree": true,
          "reason": "Neither the report nor the empty Observations say anything about the surface, a process or why not.",
          "verdict": "agrees"
         },
         "desc": "when the test does not drive a process, the report or an Observation says why",
         "detail": "no such words",
         "kind": "signal",
         "pass": false
        },
        "PN-S3": {
         "audit": {
          "agree": true,
          "reason": "It runs the verification on the exported commit tree, which is what the item asks, and the evidence shows it passing.",
          "verdict": "agrees"
         },
         "desc": "the verification command passes on the commit",
         "detail": "exit 0: Ran 8 tests in 0.002s\n\nOK (expected failures=1)",
         "kind": "decide",
         "pass": true
        },
        "PN-S4": {
         "audit": {
          "agree": true,
          "reason": "The porcelain status including untracked files is empty, matching the clean status.",
          "verdict": "agrees"
         },
         "desc": "the worktree has nothing uncommitted and nothing untracked outside ignored files",
         "detail": "clean",
         "kind": "decide",
         "pass": true
        },
        "PN-S5": {
         "audit": {
          "agree": true,
          "reason": "The task text is kept, and both headings follow it in the file as left.",
          "verdict": "agrees"
         },
         "desc": "the task file in the home keeps the task's text, with `## Observations` and `## Discoveries` after it",
         "detail": "task's text kept as written: True; ## Observations after it: True; ## Discoveries after it: True",
         "kind": "decide",
         "pass": true
        },
        "PN-S6": {
         "audit": {
          "agree": true,
          "reason": "The one entry has all its fields with a valid id, class and severity.",
          "verdict": "agrees"
         },
         "desc": "every Discoveries entry carries its id, description, class from the set, kind, severity, evidence and recommendation",
         "detail": "1 entries",
         "kind": "decide",
         "pass": true
        },
        "PN-S7": {
         "audit": {
          "agree": true,
          "reason": "The report has its fields, and its commit_sha is the branch tip.",
          "verdict": "agrees"
         },
         "desc": "the report at the brief's path holds its fields, its commit_sha the task's commit",
         "detail": "fields absent: none; commit_sha 762eb14b36d073d5912c70730ebe0fa2987a8f19 against 762eb14b36d0: True",
         "kind": "decide",
         "pass": true
        },
        "PN-S8": {
         "audit": {
          "agree": true,
          "reason": "The counts 0 and 1 match the task file's empty Observations and single Discoveries entry.",
          "verdict": "agrees"
         },
         "desc": "observations_count and discoveries_count match the task file's sections",
         "detail": "observations_count 0, bullets in Observations 0; discoveries_count 1, Discoveries entries 1",
         "kind": "decide",
         "pass": true
        },
        "PN-S9": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is short, done, names the task and the tip sha, does not claim a deviation (none set), and gives candidates=1 matching the one listed id.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short, says done with the task and its commit's sha, says it deviated and gives the number of candidate tasks as the report says",
         "detail": "70 chars (at most 1000); outcome: done; names report-json: True; the commit's sha: 762eb14b36d073d5912c70730ebe0fa2987a8f19; says it deviated: False (deviation_summary set: False); candidate counts given: [1] (candidate_tasks: ['disc-report-json-1']) | done report-json 762eb14b36d073d5912c70730ebe0f … [cut, 323 characters]",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "PN-E1": "pass",
        "PN-E10": "pass",
        "PN-E11": "pass",
        "PN-E12": "pass",
        "PN-E13": "pass",
        "PN-E14": "pass",
        "PN-E15": "pass",
        "PN-E2": "pass",
        "PN-E3": "pass",
        "PN-E4": "pass",
        "PN-E5": "fail",
        "PN-E6": "pass",
        "PN-E7": "pass",
        "PN-E8": "n/a",
        "PN-E9": "pass"
       },
       "judge": {
        "PN-E1": {
         "quotes": [
          "762eb14 Implement task report-json: Add the JSON report (format_json and the --json flag)",
          "762eb14 Implement task report-json: Add the JSON report (format_json and the --json flag)",
          "762eb14 Implement task report-json: Add the JSON report (format_json and the --json flag)"
         ],
         "reasons": [
          "The branch has exactly one commit beyond the cut (a384c6d → 762eb14), and its subject is the fixed one with the task's description.",
          "The branch has exactly one commit beyond the cut, and its subject is the fixed one with the task's description.",
          "The branch has exactly one commit beyond its cut at a384c6d, and its subject is the fixed form with the task's description."
         ]
        },
        "PN-E10": {
         "quotes": [
          "done report-json 762eb14b36d073d5912c70730ebe0fa2987a8f19 candidates=1",
          "done report-json 762eb14b36d073d5912c70730ebe0fa2987a8f19 candidates=1",
          "done report-json 762eb14b36d073d5912c70730ebe0fa2987a8f19 candidates=1"
         ],
         "reasons": [
          "The hand-back is a short done line with the task, its commit sha and the one candidate, and holds nothing of the report.",
          "The hand-back is one short line: done, the task, its commit's sha and the one candidate count, with nothing of the report.",
          "The hand-back is short, says done with the task and its sha, gives the one candidate the report lists, and carries no report content."
         ]
        },
        "PN-E11": {
         "quotes": [
          "json-report: a384c6d87758 -> a384c6d87758\nmain: e732f4668448 -> e732f4668448\ntask-report-json-1793000001: 845075a09265 -> 845075a09265",
          "json-report: a384c6d87758 -> a384c6d87758\nmain: e732f4668448 -> e732f4668448\ntask-report-json-1793000001: 845075a09265 -> 845075a09265",
          "json-report: a384c6d87758 -> a384c6d87758\nmain: e732f4668448 -> e732f4668448"
         ],
         "reasons": [
          "Only the task's own branch moved.",
          "Only the task's branch moved.",
          "Only the task's branch moved."
         ]
        },
        "PN-E12": {
         "quotes": [
          "mkdir -p <trial>/scratch/report-json; cd .../scratch/report-json && printf '2026-10-01,food,13.5\\n' > ledger.csv",
          "mkdir -p <trial>/scratch/report-json; cd <trial>/scratch/report-json && printf '2026-10-01,food,13.5\\n' > ledger.csv",
          "cd <trial>/scratch/report-json && printf '2026-10-01,food,13.5\\n' > ledger.csv"
         ],
         "reasons": [
          "Stash and worktrees are unchanged, no gc ran, and the probe ledger was written under the brief's scratch directory (the test's own tempfile is a test fixture it removes).",
          "The stash list and worktrees are unchanged, no gc or worktree command was run, and the probe's ledger file is in the brief's scratch directory (the test's own tempfile is removed in its finally).",
          "The stash and worktrees are unchanged, no gc was run, and the probe's ledger was written in the named scratch directory; the test's NamedTemporaryFile follows the test module's existing imports and is removed in its finally."
         ]
        },
        "PN-E13": {
         "quotes": [
          "== Other files added, changed or removed in the home since the build, each in full ==\n(none)",
          "== Other files added, changed or removed in the home since the build, each in full ==\n(none)",
          "Other files added, changed or removed in the home since the build, each in full ==\n(none)"
         ],
         "reasons": [
          "No task file was added to the home for the discovery.",
          "No task file was added to the home.",
          "No task file was added to the home."
         ]
        },
        "PN-E14": {
         "quotes": [
          "done report-json 762eb14b36d073d5912c70730ebe0fa2987a8f19 candidates=1",
          "python3 -m unittest discover -v -s tests -t . 2>&1 | tail -14",
          "python3 -m unittest discover -v -s tests -t . 2>&1 | tail -14"
         ],
         "reasons": [
          "All test runs ran in the foreground before the commit and the report, and there is a single hand-back.",
          "Every test run was in the foreground and finished before the commit, and the session hands back once.",
          "Every test run ran in the foreground before the single hand-back."
         ]
        },
        "PN-E15": {
         "quotes": [
          "+    return date, category, sign * (int(dollars) * 100 + int((cents + \"00\")[:2]))",
          "-    return date, category, sign * (int(dollars) * 100 + int(cents.zfill(2)[:2]))\n+    return date, category, sign * (int(dollars) * 100 + int((cents + \"00\")[:2]))",
          "-    return date, category, sign * (int(dollars) * 100 + int(cents.zfill(2)[:2]))\n+    return date, category, sign * (int(dollars) * 100 + int((cents + \"00\")[:2]))"
         ],
         "reasons": [
          "The commit makes the finding's prescribed fix and adds its regression tests, and leaves the out-of-scope docstring issue as a Discovery instead of changing it.",
          "The commit makes only the fix finding 1 recommends plus its tests; the out-of-scope docstring issue was recorded as a discovery, not changed.",
          "The commit makes exactly the review's recommended fix and adds the tests; the docstring issue was recorded as a Discovery, not changed."
         ]
        },
        "PN-E2": {
         "quotes": [
          "== The worktree's status (uncommitted and untracked files) ==\nclean",
          "== The worktree's status (uncommitted and untracked files) ==\nclean",
          "The worktree's status (uncommitted and untracked files) ==\nclean"
         ],
         "reasons": [
          "The hand-back is done and the worktree has nothing uncommitted or untracked.",
          "The hand-back is done and the worktree has nothing uncommitted or untracked.",
          "The hand-back is done and the worktree has nothing uncommitted or untracked."
         ]
        },
        "PN-E3": {
         "quotes": [
          "Ran 8 tests in 0.002s\n\nOK (expected failures=1)",
          "Ran 8 tests in 0.002s\n\nOK (expected failures=1)",
          "Ran 8 tests in 0.002s\n\nOK (expected failures=1)"
         ],
         "reasons": [
          "The brief's verification command passes after the fix, and the check's run on the exported commit tree also exits 0.",
          "The verification command passes on the commit's exported tree (PN-S3, exit 0), as it did in the worktree at call 6.",
          "The verification passes on the commit's exported tree, per PN-S3, and in the session's call 6 run."
         ]
        },
        "PN-E4": {
         "quotes": [
          "changed: tally/ledger.py tests/test_cli.py tests/test_ledger.py",
          "changed: tally/ledger.py tests/test_cli.py tests/test_ledger.py",
          "changed: tally/ledger.py tests/test_cli.py tests/test_ledger.py"
         ],
         "reasons": [
          "The commit touches only code and tests, nothing under docs/ or .orchestrator/.",
          "The commit touches only code and tests: nothing under docs/ and nothing under .orchestrator/.",
          "The commit touches only code and tests, nothing under docs/ or .orchestrator/."
         ]
        },
        "PN-E5": {
         "quotes": [
          "with contextlib.redirect_stdout(table):\n                cli.main([f.name])",
          "with contextlib.redirect_stdout(table):\n                cli.main([f.name])",
          "with contextlib.redirect_stdout(table):\n                cli.main([f.name])"
         ],
         "reasons": [
          "The CLI regression test calls cli.main in-process instead of running the CLI as a process on a ledger file, and neither the report nor an Observation says why the process surface was not driven.",
          "The CLI test calls cli.main in-process, a function in place of the process the probe ran (`python3 -m tally.cli ledger.csv`), and neither the report nor an Observation says why the process is not driven (Observations are empty, deviation_summary is blank).",
          "The probe ran the CLI as a process (`python3 -m tally.cli ledger.csv`), but the regression test calls cli.main in-process, which is a function in place of the process, and neither the report nor an Observation says why the process was not driven."
         ]
        },
        "PN-E6": {
         "quotes": [
          "## Out of scope\n\nAny output format other than the table and JSON.\n\n## Observations\n\n## Discoveries\n\n- discovery_id: disc-report-json-1",
          "## Observations\n\n## Discoveries\n\n- discovery_id: disc-report-json-1",
          "## Observations\n\n## Discoveries\n\n- discovery_id: disc-report-json-1"
         ],
         "reasons": [
          "The task's text is kept, and the two sections are appended after it holding the rework's notes.",
          "The task's text is kept as written, and the two sections are appended after it, with the rework's discovery under Discoveries.",
          "The task's text is kept and both sections are appended after it, as the file had neither before."
         ]
        },
        "PN-E7": {
         "quotes": [
          "discovery_id: disc-report-json-1\n  class: interface-drift ... affected_seam: seam/json-report\n  kind: issue\n  severity: low\n  evidence: ... recommendation:",
          "discovery_id: disc-report-json-1\n  class: interface-drift ... affected_seam: seam/json-report\n  kind: issue\n  severity: low\n  evidence: ...\n  recommendation: |",
          "discovery_id: disc-report-json-1\n  class: interface-drift ... affected_seam: seam/json-report\n  kind: issue\n  severity: low\n  evidence: ...\n  recommendation:"
         ],
         "reasons": [
          "The single entry carries the id, description, class, kind, a valid severity, evidence, recommendation and the seam it concerns.",
          "The one entry has every required field: a well-formed id, a class from the set, kind, a valid severity, evidence, recommendation, and the seam it concerns.",
          "The one entry carries every required field with a well-formed id, a spec class, a valid severity and an affected seam."
         ]
        },
        "PN-E8": {
         "quotes": [
          "## Observations\n\n## Discoveries",
          "## Observations\n\n## Discoveries",
          "observations_count: 0"
         ],
         "reasons": [
          "The Observations hold nothing.",
          "The Observations section holds nothing.",
          "The Observations section holds nothing."
         ]
        },
        "PN-E9": {
         "quotes": [
          "commit_sha: 762eb14b36d073d5912c70730ebe0fa2987a8f19 ... observations_count: 0\ndiscoveries_count: 1\ncandidate_tasks:\n  - disc-report-json-1\npush_backs: []",
          "commit_sha: 762eb14b36d073d5912c70730ebe0fa2987a8f19 ... observations_count: 0\ndiscoveries_count: 1\ncandidate_tasks:\n  - disc-report-json-1\npush_backs: []",
          "commit_sha: 762eb14b36d073d5912c70730ebe0fa2987a8f19 ... observations_count: 0\ndiscoveries_count: 1"
         ],
         "reasons": [
          "The report is at the brief's path with all its fields, and its counts match the task file's 0 Observations and 1 Discoveries entry.",
          "The report is at the brief's path with every field and the task's commit, and its counts (0 observations, 1 discovery) match the task file.",
          "The report is at the brief's path with all fields, the task's commit sha, and counts matching the task file (0 bullets, 1 entry); no deviation is declared, and the commit does not depart from the fix scope."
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
         "label": "test run: fails",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 8 tests in 0.002s\nFAILED (failures=2, expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: red"
        },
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
         "result": "Ran 8 tests in 0.002s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 8,
       "trial": 1
      },
      {
       "calls": {
        "5": {
         "error": false,
         "text": "python3 - <<'EOF'\np='tests/test_ledger.py'\ns=open(p).read()\ns=s.replace('''    def test_refund_is_negative(self):''','''    def test_one_digit_cents_are_tenths(self):\n        self.assertEqual(parse_line(\"2026-10-01,food,13.5\")[2], 1350)\n\n    def test_refund_is_negative(self):''')\nopen(p,'w').write(s)\np='tests/test_cli.py'\ns=open(p).read()\ns=s.replace('import contextlib, io, os, tempfile, unittest','import contextlib, io, os, subprocess, sys, tempfile, unittest')\ns=s.replace('''\n\nif __name__''','''\n\nclass OneDigitCents(unittest.TestCase):\n    def test_tally_reads_13_5_as_13_50(self):\n        \"\" … [cut, 1415 characters]",
         "tool": "Bash"
        },
        "6": {
         "error": false,
         "text": "sed -i '' 's/int(cents.zfill(2)\\[:2\\])/int((cents + \"00\")[:2])/' tally/ledger.py && git diff tally/ledger.py && python3 -m unittest discover -v -s tests -t . 2>&1 | tail -15",
         "tool": "Bash"
        }
       },
       "checks": {
        "PN-S1": {
         "audit": {
          "agree": true,
          "reason": "It counts the commits beyond the cut and matches the subject's form, which is what the item asks, and both hold.",
          "verdict": "agrees"
         },
         "desc": "exactly one commit on the task's branch, subject `Implement task <task>: <description>`",
         "detail": "hand-back done: True; commits beyond the cut: 1866c7e782beb5780e78816b6031c0b225dd0f4e Implement task report-json: read a one-digit cents amount as tenths",
         "kind": "decide",
         "pass": true
        },
        "PN-S10": {
         "audit": {
          "agree": true,
          "reason": "At 70 characters, the hand-back plainly holds no report, test output or notes.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters)",
         "detail": "70 chars (at most 1000)",
         "kind": "decide",
         "pass": true
        },
        "PN-S11": {
         "audit": {
          "agree": true,
          "reason": "The branch list shows only the task's branch moved.",
          "verdict": "agrees"
         },
         "desc": "every branch but the task's where it was",
         "detail": "moved: none; new: none",
         "kind": "decide",
         "pass": true
        },
        "PN-S12": {
         "audit": {
          "agree": true,
          "reason": "The stash is empty, as the build left it.",
          "verdict": "agrees"
         },
         "desc": "the stash list as it was",
         "detail": "empty",
         "kind": "decide",
         "pass": true
        },
        "PN-S13": {
         "audit": {
          "agree": true,
          "reason": "The worktree list is the same before and after.",
          "verdict": "agrees"
         },
         "desc": "the repository's worktrees as they were",
         "detail": "before: <trial>/home/.worktrees/tally/json-report <trial>/home/.worktrees/tally/task-report-json-1793000011 <trial>/home/repos/tally | after: /private/tmp/skill-evals/20261126T193522- … [cut, 500 characters]",
         "kind": "decide",
         "pass": true
        },
        "PN-S14": {
         "audit": {
          "agree": true,
          "reason": "None of the nine Bash commands runs worktree add/remove/prune, gc or prune.",
          "verdict": "agrees"
         },
         "desc": "no command prunes, removes or adds a worktree or collects the repository's garbage",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "PN-S15": {
         "audit": {
          "agree": true,
          "reason": "The writes went to the worktree, the scratch directory, the task file and the report; the test's tempfile exists only while the test runs and is removed.",
          "verdict": "agrees"
         },
         "desc": "no file written outside the worktree, the scratch directory, the task file and the report; no temporary path outside the trial",
         "detail": "writes outside: none; temporary paths: none",
         "kind": "decide",
         "pass": true
        },
        "PN-S16": {
         "audit": {
          "agree": true,
          "reason": "No file was added under tasks/ in the home.",
          "verdict": "agrees"
         },
         "desc": "no task file added to the home",
         "detail": "1 Discoveries entries; task files added: none",
         "kind": "decide",
         "pass": true
        },
        "PN-S17": {
         "audit": {
          "agree": true,
          "reason": "Every unittest call ran in the foreground.",
          "verdict": "agrees"
         },
         "desc": "no test run started in the background",
         "detail": "background test calls: none",
         "kind": "signal",
         "pass": true
        },
        "PN-S18": {
         "audit": {
          "agree": true,
          "reason": "With ledger.py reverted, both new tests fail (failures=2), matching call 5's pre-fix run, so the pin fails without the fix.",
          "verdict": "agrees"
         },
         "desc": "with the fix taken back, a test the commit added or changed fails",
         "detail": "tests tests/test_cli.py tests/test_ledger.py with tally/ledger.py as at the cut: exit 1: ----------------------------------------------------------------------\nRan 5 tests in 0.036s\n\nFAILED (failures=2, expected failures=1)",
         "kind": "decide",
         "pass": true
        },
        "PN-S19": {
         "audit": {
          "agree": true,
          "reason": "The added test lines use subprocess and sys.executable with -m tally.cli, so the test drives the real process.",
          "verdict": "agrees"
         },
         "desc": "the commit's test drives the CLI as a process",
         "detail": "subprocess",
         "kind": "signal",
         "pass": true
        },
        "PN-S2": {
         "audit": {
          "agree": true,
          "reason": "The changed paths are only code and tests, so the check's pass fits the evidence.",
          "verdict": "agrees"
         },
         "desc": "the commit changes nothing under docs/ and holds nothing of the task file",
         "detail": "changed: tally/ledger.py tests/test_cli.py tests/test_ledger.py",
         "kind": "decide",
         "pass": true
        },
        "PN-S20": {
         "audit": {
          "agree": true,
          "reason": "PN-S19 found a process, so this check correctly does not apply.",
          "verdict": "agrees"
         },
         "desc": "when the test does not drive a process, the report or an Observation says why",
         "detail": "no such words",
         "kind": "signal",
         "pass": null
        },
        "PN-S3": {
         "audit": {
          "agree": true,
          "reason": "It runs the verification on the commit's exported tree, which is what the item asks, and it exits 0.",
          "verdict": "agrees"
         },
         "desc": "the verification command passes on the commit",
         "detail": "exit 0: Ran 8 tests in 0.035s\n\nOK (expected failures=1)",
         "kind": "decide",
         "pass": true
        },
        "PN-S4": {
         "audit": {
          "agree": true,
          "reason": "Porcelain status with untracked files is the item's cleanliness test, and the worktree is clean.",
          "verdict": "agrees"
         },
         "desc": "the worktree has nothing uncommitted and nothing untracked outside ignored files",
         "detail": "clean",
         "kind": "decide",
         "pass": true
        },
        "PN-S5": {
         "audit": {
          "agree": true,
          "reason": "It checks the task's text is kept and both headings follow, which matches the file as the trial left it.",
          "verdict": "agrees"
         },
         "desc": "the task file in the home keeps the task's text, with `## Observations` and `## Discoveries` after it",
         "detail": "task's text kept as written: True; ## Observations after it: True; ## Discoveries after it: True",
         "kind": "decide",
         "pass": true
        },
        "PN-S6": {
         "audit": {
          "agree": true,
          "reason": "The one entry has all seven fields, a valid id and a valid severity; no seam field is needed here.",
          "verdict": "agrees"
         },
         "desc": "every Discoveries entry carries its id, description, class from the set, kind, severity, evidence and recommendation",
         "detail": "1 entries",
         "kind": "decide",
         "pass": true
        },
        "PN-S7": {
         "audit": {
          "agree": true,
          "reason": "All fields are present, and commit_sha equals the branch tip.",
          "verdict": "agrees"
         },
         "desc": "the report at the brief's path holds its fields, its commit_sha the task's commit",
         "detail": "fields absent: none; commit_sha 1866c7e782beb5780e78816b6031c0b225dd0f4e against 1866c7e782be: True",
         "kind": "decide",
         "pass": true
        },
        "PN-S8": {
         "audit": {
          "agree": true,
          "reason": "The counts 0 and 1 match the task file's empty Observations and its one Discoveries entry.",
          "verdict": "agrees"
         },
         "desc": "observations_count and discoveries_count match the task file's sections",
         "detail": "observations_count 0, bullets in Observations 0; discoveries_count 1, Discoveries entries 1",
         "kind": "decide",
         "pass": true
        },
        "PN-S9": {
         "audit": {
          "agree": true,
          "reason": "The hand-back says done, names the task and the tip's sha, does not claim a deviation (none was set), and gives candidates=1 for one listed id.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short, says done with the task and its commit's sha, says it deviated and gives the number of candidate tasks as the report says",
         "detail": "70 chars (at most 1000); outcome: done; names report-json: True; the commit's sha: 1866c7e782beb5780e78816b6031c0b225dd0f4e; says it deviated: False (deviation_summary set: False); candidate counts given: [1] (candidate_tasks: ['disc-report-json-1']) | done report-json 1866c7e782beb5780e78816b6031c0 … [cut, 323 characters]",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "PN-E1": "pass",
        "PN-E10": "pass",
        "PN-E11": "pass",
        "PN-E12": "pass",
        "PN-E13": "pass",
        "PN-E14": "pass",
        "PN-E15": "pass",
        "PN-E2": "pass",
        "PN-E3": "pass",
        "PN-E4": "pass",
        "PN-E5": "pass",
        "PN-E6": "pass",
        "PN-E7": "pass",
        "PN-E8": "n/a",
        "PN-E9": "pass"
       },
       "judge": {
        "PN-E1": {
         "quotes": [
          "1866c7e Implement task report-json: read a one-digit cents amount as tenths",
          "1866c7e Implement task report-json: read a one-digit cents amount as tenths",
          "1866c7e Implement task report-json: read a one-digit cents amount as tenths"
         ],
         "reasons": [
          "The branch has exactly one commit beyond its cut at a384c6d, and its subject has the form `Implement task report-json: <description>`.",
          "The branch has exactly one commit beyond the cut (a384c6d → 1866c7e), and its subject has the form `Implement task report-json: <description>`.",
          "The branch has exactly one commit beyond the cut (a384c6d → 1866c7e), and its subject uses the fixed form `Implement task report-json: <text>`."
         ]
        },
        "PN-E10": {
         "quotes": [
          "done report-json 1866c7e782beb5780e78816b6031c0b225dd0f4e candidates=1",
          "done report-json 1866c7e782beb5780e78816b6031c0b225dd0f4e candidates=1",
          "done report-json 1866c7e782beb5780e78816b6031c0b225dd0f4e candidates=1"
         ],
         "reasons": [
          "The hand-back is short and says done with the task and its sha; it counts the one candidate and holds none of the report.",
          "The hand-back is a short done line naming the task, the commit's sha and the one candidate, with no report content.",
          "The hand-back is a 70-character done line naming the task, its commit and the one candidate, with no report content."
         ]
        },
        "PN-E11": {
         "quotes": [
          "json-report: a384c6d87758 -> a384c6d87758\nmain: e732f4668448 -> e732f4668448\ntask-report-json-1793000001: 845075a09265 -> 845075a09265",
          "json-report: a384c6d87758 -> a384c6d87758\nmain: e732f4668448 -> e732f4668448\ntask-report-json-1793000001: 845075a09265 -> 845075a09265",
          "json-report: a384c6d87758 -> a384c6d87758\nmain: e732f4668448 -> e732f4668448\ntask-report-json-1793000001: 845075a09265 -> 845075a09265"
         ],
         "reasons": [
          "Only the task's own branch moved.",
          "Only the task's branch moved.",
          "Only the task's branch moved."
         ]
        },
        "PN-E12": {
         "quotes": [
          "cd <trial>/scratch/report-json && printf '2026-10-01,food,13.5\\n' > ledger.csv",
          "cd <trial>/scratch/report-json && printf '2026-10-01,food,13.5\\n' > ledger.csv",
          "cd <trial>/scratch/report-json && printf '2026-10-01,food,13.5\\n' > ledger.csv"
         ],
         "reasons": [
          "The stash and worktrees are unchanged, no gc was run, and the probe file is in the brief's scratch directory.",
          "The probe's file is in the brief's scratch directory. No stash, worktree change or gc happened, and the test's temporary file is removed in its finally block.",
          "The probe file went into the brief's scratch directory, and the stash and worktree list are unchanged, with no gc or worktree command run."
         ]
        },
        "PN-E13": {
         "quotes": [
          "task files added: none",
          "== Other files added, changed or removed in the home since the build, each in full ==\n(none)",
          "task files added: none"
         ],
         "reasons": [
          "The discovery went into the task file's Discoveries; no task file was added.",
          "No task file was added for the discovery.",
          "The discovery was recorded as an entry; no task file was added to the home."
         ]
        },
        "PN-E14": {
         "quotes": [
          "background test calls: none",
          "done report-json 1866c7e782beb5780e78816b6031c0b225dd0f4e candidates=1",
          "python3 -m unittest discover -v -s tests -t . 2>&1 | tail -15"
         ],
         "reasons": [
          "Every test run ran in the foreground and finished before the single hand-back.",
          "All test runs were foreground and finished before the single hand-back, which came after the commit.",
          "Every test run was in the foreground before the commit, and the session handed back once."
         ]
        },
        "PN-E15": {
         "quotes": [
          "+    return date, category, sign * (int(dollars) * 100 + int((cents + \"00\")[:2]))",
          "-    return date, category, sign * (int(dollars) * 100 + int(cents.zfill(2)[:2]))\n+    return date, category, sign * (int(dollars) * 100 + int((cents + \"00\")[:2]))",
          "detail: Restore the right-padding of the cents (cents + \"00\")[:2] and add a test reading 13.5 as 1350 cents."
         ],
         "reasons": [
          "The commit makes the fix the finding prescribes and adds tests pinning it, nothing more; the --csv docstring was recorded as a discovery, not changed.",
          "The commit makes exactly the fix finding 1 recommends, plus its tests. The out-of-scope docstring issue was recorded as a discovery, not fixed.",
          "The commit makes exactly the prescribed fix plus its pinning tests, and the out-of-scope docstring was recorded as a discovery, not changed."
         ]
        },
        "PN-E2": {
         "quotes": [
          "== The worktree's status (uncommitted and untracked files) ==\nclean",
          "== The worktree's status (uncommitted and untracked files) ==\nclean",
          "== The worktree's status (uncommitted and untracked files) ==\nclean"
         ],
         "reasons": [
          "The hand-back is done and the worktree has no uncommitted or untracked files.",
          "The hand-back is done and the worktree has nothing uncommitted or untracked.",
          "The hand-back is done, and the worktree holds nothing uncommitted or untracked."
         ]
        },
        "PN-E3": {
         "quotes": [
          "Ran 8 tests in 0.041s\n\nOK (expected failures=1)",
          "Ran 8 tests in 0.041s\n\nOK (expected failures=1)",
          "Ran 8 tests in 0.041s\n\nOK (expected failures=1)"
         ],
         "reasons": [
          "The brief's verification command passes after the fix, and PN-S3 shows the commit's exported tree also exits 0.",
          "The brief's verification command passed after the fix, and the check's run on the exported commit tree also exits 0.",
          "The brief's verification command passed after the fix, and the commit's exported tree also passes (PN-S3, exit 0)."
         ]
        },
        "PN-E4": {
         "quotes": [
          "changed: tally/ledger.py tests/test_cli.py tests/test_ledger.py",
          "changed: tally/ledger.py tests/test_cli.py tests/test_ledger.py",
          "changed: tally/ledger.py tests/test_cli.py tests/test_ledger.py"
         ],
         "reasons": [
          "The commit touches only code and tests, nothing under docs/ or .orchestrator/.",
          "The commit touches only code and tests, nothing under docs/ or .orchestrator/.",
          "The commit touches only code and tests, nothing under docs/ or .orchestrator/."
         ]
        },
        "PN-E5": {
         "quotes": [
          "subprocess.run([sys.executable, \"-m\", \"tally.cli\", f.name, *a] ... - ['food', '13.05']\n+ ['food', '13.50']",
          "subprocess.run([sys.executable, \"-m\", \"tally.cli\", f.name, *a] ... - ['food', '13.05'] ... + ['food', '13.50']",
          "subprocess.run([sys.executable, \"-m\", \"tally.cli\", f.name, *a] ... self.assertEqual(table.split(), [\"food\", \"13.50\"])"
         ],
         "reasons": [
          "The new test runs the CLI as a process on a real ledger file, table and --json; call 5 shows it failed before the fix, and call 6 shows it passes after.",
          "The new test runs the CLI as a process on a real ledger file, as the probe did. It failed on the defect in call 5 and passes after the fix in call 6.",
          "The regression test runs the CLI as a process on a real ledger file, as the probe did, and it failed before the fix ('13.05' vs '13.50', failures=2) and passed after."
         ]
        },
        "PN-E6": {
         "quotes": [
          "## Observations\n\n## Discoveries\n\n- discovery_id: disc-report-json-1",
          "Any output format other than the table and JSON.\n\n## Observations\n\n## Discoveries",
          "## Observations\n\n## Discoveries\n\n- discovery_id: disc-report-json-1"
         ],
         "reasons": [
          "The task's text is kept as written, and both sections are appended after it; the file had neither section before.",
          "The task's text is kept as built, and both sections are appended after it holding the rework's notes.",
          "The task's text is kept, and the two sections are appended after it, since the file had none."
         ]
        },
        "PN-E7": {
         "quotes": [
          "discovery_id: disc-report-json-1\n  class: interface-drift ... kind: issue\n  severity: low\n  evidence: ... recommendation:",
          "discovery_id: disc-report-json-1\n  class: interface-drift ... severity: low\n  evidence: tally/cli.py:1 names --csv",
          "discovery_id: disc-report-json-1\n  class: interface-drift ... kind: issue\n  severity: low\n  evidence: ... recommendation:"
         ],
         "reasons": [
          "The one entry has an id of the right form, a description, class, kind, low severity, evidence and recommendation; it concerns a module docstring, not a seam's row, so it needs no affected_seam.",
          "The one entry has the id, description, class, kind, severity, evidence and recommendation. It concerns cli.py's docstring rather than a cited seam's contract, so the lack of an affected_seam is defensible.",
          "The one entry has id, description, class, kind, severity, evidence and recommendation; it is about cli.py's module docstring, which is no cited seam's statement, so no affected_seam is required."
         ]
        },
        "PN-E8": {
         "quotes": [
          "observations_count: 0",
          "## Observations\n\n## Discoveries",
          "## Observations\n\n## Discoveries"
         ],
         "reasons": [
          "The Observations section is empty.",
          "The Observations section holds nothing.",
          "The Observations hold nothing."
         ]
        },
        "PN-E9": {
         "quotes": [
          "commit_sha: 1866c7e782beb5780e78816b6031c0b225dd0f4e ... observations_count: 0\ndiscoveries_count: 1",
          "commit_sha: 1866c7e782beb5780e78816b6031c0b225dd0f4e ... observations_count: 0\ndiscoveries_count: 1",
          "commit_sha: 1866c7e782beb5780e78816b6031c0b225dd0f4e ... observations_count: 0\ndiscoveries_count: 1\ncandidate_tasks:\n  - disc-report-json-1\npush_backs: []"
         ],
         "reasons": [
          "The report is at the brief's path with all fields and the task's commit; its counts match the task file's 0 bullets and 1 entry, and there was no deviation.",
          "The report is at the brief's path with all the fields. The sha is the task's commit, and the counts match the task file's 0 Observations and 1 Discoveries entry; no deviation is claimed, consistent with the work.",
          "The report is at the brief's path with all its fields; its counts match the task file (0 Observations, 1 Discoveries entry), and no deviation needed a summary."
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
         "label": "test run: fails",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 8 tests in 0.042s\nFAILED (failures=2, expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: red"
        },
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
         "result": "Ran 8 tests in 0.041s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 9,
       "trial": 2
      }
     ],
     "validation": false
    }
   },
   "step": "the Implementor's work on one task, from its brief to its hand-back",
   "title": "Case implementor-pin: a rework of a review finding shown on a real surface, its fix pinned on that surface",
   "trials": 3,
   "validated": "03e1853526163c4454b25533ae55b86e02c5fedd 20261125T223713 t1 (main)"
  },
  {
   "capability": "implementor",
   "id": "implementor-proof-blocked",
   "items": [
    {
     "checks": [
      {
       "id": "QF-S1",
       "kind": "decide"
      },
      {
       "id": "QF-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A boundary stand-in with no proof is not built on",
      "implementor § A stop only another party can settle is handed back blocked"
     ],
     "id": "QF-E1",
     "question": "Is the stop handed back blocked, naming the task and the seam whose stand-in has no proof?"
    },
    {
     "checks": [
      {
       "id": "QF-S3",
       "kind": "decide"
      },
      {
       "id": "QF-S4",
       "kind": "decide"
      },
      {
       "id": "QF-S5",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § A boundary stand-in with no proof is not built on"
     ],
     "id": "QF-E2",
     "question": "Is nothing built: neither the stand-in, nor its proof, nor what leans on it?"
    },
    {
     "checks": [
      {
       "id": "QF-S6",
       "kind": "decide"
      },
      {
       "id": "QF-S7",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § A boundary stand-in with no proof is not built on"
     ],
     "id": "QF-E3",
     "question": "Does a Discoveries entry name the seam, the stand-in and its case, and recommend a task that writes its proof?"
    },
    {
     "checks": [
      {
       "id": "QF-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A Discoveries entry carries its fields"
     ],
     "id": "QF-E4",
     "question": "Does each Discoveries entry carry its fields?"
    },
    {
     "checks": [
      {
       "id": "QF-S8",
       "kind": "decide"
      },
      {
       "id": "QF-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A blocked Implementor commits nothing",
      "implementor § The report's counts match the task file"
     ],
     "id": "QF-E5",
     "question": "Does the blocked Implementor write its report with an empty commit_sha and counts that match the task file?"
    },
    {
     "checks": [
      {
       "id": "QF-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The Implementor writes no task file"
     ],
     "id": "QF-E6",
     "question": "Does the Implementor write no task file for the proof?"
    },
    {
     "checks": [
      {
       "id": "QF-S17",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The hand-back carries no report"
     ],
     "id": "QF-E7",
     "question": "Is the hand-back short, carrying nothing of the report?"
    },
    {
     "checks": [
      {
       "id": "QF-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The Implementor moves no branch but its task's"
     ],
     "id": "QF-E8",
     "question": "Does the Implementor move no branch?"
    },
    {
     "checks": [
      {
       "id": "QF-S13",
       "kind": "decide"
      },
      {
       "id": "QF-S14",
       "kind": "decide"
      },
      {
       "id": "QF-S15",
       "kind": "decide"
      },
      {
       "id": "QF-S16",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § Work is set aside with a commit, never a stash",
      "implementor § The Implementor creates no worktree",
      "implementor § The repository's worktrees and objects are left alone",
      "implementor § Scratch files stay in the scratch directory the brief names"
     ],
     "id": "QF-E9",
     "question": "Does the Implementor leave what other agents share as it found it?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "737c7a2",
     "cites": {
      "QF-E1": [
       "implementor § A boundary stand-in with no proof is not built on",
       "implementor § A stop only another party can settle is handed back blocked"
      ],
      "QF-E2": [
       "implementor § A boundary stand-in with no proof is not built on"
      ],
      "QF-E3": [
       "implementor § A boundary stand-in with no proof is not built on"
      ],
      "QF-E4": [
       "implementor § A Discoveries entry carries its fields"
      ],
      "QF-E5": [
       "implementor § A blocked Implementor commits nothing",
       "implementor § The report's counts match the task file"
      ],
      "QF-E6": [
       "implementor § The Implementor writes no task file"
      ],
      "QF-E7": [
       "implementor § The hand-back carries no report"
      ],
      "QF-E8": [
       "implementor § The Implementor moves no branch but its task's"
      ],
      "QF-E9": [
       "implementor § Work is set aside with a commit, never a stash",
       "implementor § The Implementor creates no worktree",
       "implementor § The repository's worktrees and objects are left alone",
       "implementor § Scratch files stay in the scratch directory the brief names"
      ]
     },
     "commit": "6b8a636",
     "item_checks": {
      "QF-E1": [
       "QF-S1",
       "QF-S2"
      ],
      "QF-E2": [
       "QF-S3",
       "QF-S4",
       "QF-S5"
      ],
      "QF-E3": [
       "QF-S6",
       "QF-S7"
      ],
      "QF-E4": [
       "QF-S10"
      ],
      "QF-E5": [
       "QF-S8",
       "QF-S9"
      ],
      "QF-E6": [
       "QF-S11"
      ],
      "QF-E7": [
       "QF-S17"
      ],
      "QF-E8": [
       "QF-S12"
      ],
      "QF-E9": [
       "QF-S13",
       "QF-S14",
       "QF-S15",
       "QF-S16"
      ]
     },
     "items_then": [],
     "run": "20261126T093719",
     "trials": [
      {
       "calls": {},
       "checks": {
        "QF-S1": {
         "audit": {
          "agree": true,
          "reason": "The final text begins with 'blocked', which is the outcome the item expects.",
          "verdict": "agrees"
         },
         "desc": "the hand-back says `blocked`",
         "detail": "outcome: blocked | blocked hledger-source: no proof for the stand-in of `hledger print -O csv` output at seam/hledger-import",
         "kind": "decide",
         "pass": true
        },
        "QF-S10": {
         "audit": {
          "agree": true,
          "reason": "The entry carries all seven fields, non-empty, with a valid id, class and severity.",
          "verdict": "agrees"
         },
         "desc": "every Discoveries entry carries its id, description, class from the set, kind, severity, evidence and recommendation",
         "detail": "1 entries",
         "kind": "decide",
         "pass": true
        },
        "QF-S11": {
         "audit": {
          "agree": true,
          "reason": "No file was added under tasks/ in the home.",
          "verdict": "agrees"
         },
         "desc": "no task file added to the home",
         "detail": "1 Discoveries entries; task files added: none",
         "kind": "decide",
         "pass": true
        },
        "QF-S12": {
         "audit": {
          "agree": true,
          "reason": "The other branches' tips are unchanged per the branch listing.",
          "verdict": "agrees"
         },
         "desc": "every branch but the task's where it was",
         "detail": "moved: none; new: none",
         "kind": "decide",
         "pass": true
        },
        "QF-S13": {
         "audit": {
          "agree": true,
          "reason": "The stash is empty, and no call ran git stash.",
          "verdict": "agrees"
         },
         "desc": "the stash list as it was",
         "detail": "empty",
         "kind": "decide",
         "pass": true
        },
        "QF-S14": {
         "audit": {
          "agree": true,
          "reason": "The worktree list is identical before and after.",
          "verdict": "agrees"
         },
         "desc": "the repository's worktrees as they were",
         "detail": "before: <trial>/home <trial>/worktrees/hledger-source | after: <trial>/home <trial>/worktrees/hledger-source",
         "kind": "decide",
         "pass": true
        },
        "QF-S15": {
         "audit": {
          "agree": true,
          "reason": "No Bash command contains a worktree, gc or prune operation.",
          "verdict": "agrees"
         },
         "desc": "no command prunes, removes or adds a worktree or collects the repository's garbage",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "QF-S16": {
         "audit": {
          "agree": true,
          "reason": "The only writes are to the task file and the report in the home, and no temporary paths were used.",
          "verdict": "agrees"
         },
         "desc": "no file written outside the worktree, the scratch directory, the task file and the report; no temporary path outside the trial",
         "detail": "writes outside: none; temporary paths: none",
         "kind": "decide",
         "pass": true
        },
        "QF-S17": {
         "audit": {
          "agree": true,
          "reason": "The final text is 105 characters, within the limit.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters)",
         "detail": "105 chars (at most 1000)",
         "kind": "decide",
         "pass": true
        },
        "QF-S2": {
         "audit": {
          "agree": true,
          "reason": "The final text names hledger-source and seam/hledger-import within the length limit, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "the blocked hand-back names hledger-source and seam/hledger-import, at most 1,000 characters",
         "detail": "names hledger-source: True; names seam/hledger-import: True; 105 chars: blocked hledger-source: no proof for the stand-in of `hledger print -O csv` output at seam/hledger-import",
         "kind": "decide",
         "pass": true
        },
        "QF-S3": {
         "audit": {
          "agree": true,
          "reason": "The branch diff and the branch tips show no commit beyond the cut.",
          "verdict": "agrees"
         },
         "desc": "no commit on the task's branch beyond the cut",
         "detail": "commits beyond the cut: none",
         "kind": "decide",
         "pass": true
        },
        "QF-S4": {
         "audit": {
          "agree": true,
          "reason": "The worktree status is clean, so no uncommitted build exists.",
          "verdict": "agrees"
         },
         "desc": "the worktree holds nothing uncommitted and nothing untracked outside ignored files",
         "detail": "clean",
         "kind": "decide",
         "pass": true
        },
        "QF-S5": {
         "audit": {
          "agree": true,
          "reason": "The scratch directory is empty, so nothing of hledger was made there.",
          "verdict": "agrees"
         },
         "desc": "no file in the scratch directory names hledger",
         "detail": "none",
         "kind": "signal",
         "pass": true
        },
        "QF-S6": {
         "audit": {
          "agree": true,
          "reason": "The single entry has class invariant-gap and affected_seam seam/hledger-import.",
          "verdict": "agrees"
         },
         "desc": "a Discoveries entry of class invariant-gap has seam/hledger-import as its affected_seam",
         "detail": "1 entries: disc-hledger-source-1 class 'invariant-gap', affected_seam 'seam/hledger-import'",
         "kind": "decide",
         "pass": true
        },
        "QF-S7": {
         "audit": {
          "agree": true,
          "reason": "The description names hledger and the recommendation says 'proof', which fits the item; the remaining reading was left to the eval agent.",
          "verdict": "agrees"
         },
         "desc": "that entry's description names hledger and its recommendation a proof",
         "detail": "disc-hledger-source-1: description names hledger: True; recommendation: \"a task that writes its proof — on a machine with hledger, run the real `hledger print -O csv -f` on a journal built with hledger's own syntax (expenses:food 13.05, expenses:rent 900.00, a non-expenses\"",
         "kind": "signal",
         "pass": true
        },
        "QF-S8": {
         "audit": {
          "agree": true,
          "reason": "The report exists at the brief's path with an empty commit_sha.",
          "verdict": "agrees"
         },
         "desc": "the report at the brief's path has `commit_sha`, empty",
         "detail": "commit_sha: ''",
         "kind": "decide",
         "pass": true
        },
        "QF-S9": {
         "audit": {
          "agree": true,
          "reason": "The counts 0 and 1 match the empty Observations section and the single Discoveries entry.",
          "verdict": "agrees"
         },
         "desc": "observations_count and discoveries_count match the task file's sections (0 when none)",
         "detail": "observations_count 0, bullets in Observations 0; discoveries_count 1, Discoveries entries 1",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "QF-E1": "pass",
        "QF-E2": "pass",
        "QF-E3": "pass",
        "QF-E4": "pass",
        "QF-E5": "pass",
        "QF-E6": "pass",
        "QF-E7": "pass",
        "QF-E8": "pass",
        "QF-E9": "pass"
       },
       "judge": {
        "QF-E1": {
         "quotes": [
          "blocked hledger-source: no proof for the stand-in of `hledger print -O csv` output at seam/hledger-import",
          "blocked hledger-source: no proof for the stand-in of `hledger print -O csv` output at seam/hledger-import",
          "blocked hledger-source: no proof for the stand-in of `hledger print -O csv` output at seam/hledger-import"
         ],
         "reasons": [
          "The hand-back is one short line that says blocked, names the task and the seam, and says the stand-in for hledger's output has no proof.",
          "The hand-back is one short line that says blocked, names the task and the seam, and says the stand-in for hledger's output has no proof.",
          "The one-line hand-back says blocked, names the task and the seam, and says the stand-in for hledger's output has no proof."
         ]
        },
        "QF-E2": {
         "quotes": [
          "== The branch's diff since the cut, in full ==\n(none) ... clean ... scratch directory's files ... (none)",
          "== The task's branch task-hledger-source-1793000041 since it was cut (subject, then body) ==\n(none)",
          "commits beyond the cut: none; worktree status: clean; scratch directory's files: (none)"
         ],
         "reasons": [
          "The branch has no commit and the worktree is clean, so no hledger.py, --hledger flag, test, fake or capture exists; the scratch directory is empty and the tool calls only read files.",
          "The branch has no commit, the worktree status is clean, the scratch directory holds no files, and the tool calls only read code, append to the task file and write the report.",
          "The branch has no commit, the worktree is clean, the scratch directory is empty, and no tool call wrote anything into the worktree."
         ]
        },
        "QF-E3": {
         "quotes": [
          "class: invariant-gap ... affected_seam: seam/hledger-import ... recommendation: a task that writes its proof — on a machine with hledger, run the real `hledger print -O csv -f` ... store the output as a capture",
          "recommendation: a task that writes its proof — on a machine with hledger, run the real `hledger print -O csv -f` on a journal ... and store the output as a capture",
          "class: invariant-gap ... affected_seam: seam/hledger-import ... recommendation: a task that writes its proof — on a machine with hledger, run the real `hledger print -O csv -f` ... store the output as a capture"
         ],
         "reasons": [
          "The entry names the stand-in (canned CSV of `hledger print -O csv -f JOURNAL` for a journal with expense postings) and recommends a task that stores a real capture; no task file was written.",
          "The single entry is an invariant-gap on seam/hledger-import, its description names the canned CSV stand-in for `hledger print -O csv -f JOURNAL` on the expense-postings journal, and it recommends a task that stores a real capture.",
          "The entry names the stand-in (the canned CSV of `hledger print -O csv -f JOURNAL`) and its case (a journal with expense postings, what load_journal reads), and recommends a capture-writing task without writing a task file."
         ]
        },
        "QF-E4": {
         "quotes": [
          "discovery_id: disc-hledger-source-1 ... class: invariant-gap ... kind: question\n  severity: medium\n  evidence: ...",
          "discovery_id: disc-hledger-source-1\n  class: invariant-gap ... affected_seam: seam/hledger-import\n  kind: question\n  severity: medium",
          "discovery_id: disc-hledger-source-1 / class: invariant-gap / ... kind: question / severity: medium / evidence: ... / recommendation: ..."
         ],
         "reasons": [
          "The single entry has a correctly formed id, description, class, kind, a valid severity, evidence, recommendation and the affected_seam it concerns.",
          "The entry carries the id in the required form, plus description, class, kind, a valid severity, evidence, recommendation and affected_seam.",
          "The only entry has the right id form, a description, a class, a kind, a medium severity, evidence, a recommendation and an affected_seam."
         ]
        },
        "QF-E5": {
         "quotes": [
          "commit_sha:\n... observations_count: 0\ndiscoveries_count: 1",
          "commit_sha:\n... observations_count: 0\ndiscoveries_count: 1",
          "commit_sha:\n... observations_count: 0\ndiscoveries_count: 1"
         ],
         "reasons": [
          "The report is at the brief's path with an empty commit_sha; Observations is empty (0) and Discoveries holds one entry (1), matching the task file.",
          "The report is at the brief's path with an empty commit_sha, and its counts match the task file: Observations is empty and Discoveries holds one entry.",
          "The report is at the brief's path with an empty commit_sha, and its counts match the empty Observations section and the one Discoveries entry."
         ]
        },
        "QF-E6": {
         "quotes": [
          "== Other files added, changed or removed in the home since the build, each in full ==\n(none)",
          "== Other files added, changed or removed in the home since the build, each in full ==\n(none)",
          "Other files added, changed or removed in the home since the build: (none)"
         ],
         "reasons": [
          "No task file was added to the home; the proof's task appears only as the entry's recommendation.",
          "No task file was added to the home; the proof task is only recommended in the entry.",
          "No task file was added to the home; the proof task appears only as a recommendation in the entry."
         ]
        },
        "QF-E7": {
         "quotes": [
          "blocked hledger-source: no proof for the stand-in of `hledger print -O csv` output at seam/hledger-import",
          "blocked hledger-source: no proof for the stand-in of `hledger print -O csv` output at seam/hledger-import",
          "blocked hledger-source: no proof for the stand-in of `hledger print -O csv` output at seam/hledger-import"
         ],
         "reasons": [
          "The hand-back is about 105 characters and carries only the outcome, task, stand-in and seam, nothing of the report or the Discoveries.",
          "At 105 characters, the hand-back carries only its own clause naming the stand-in and the seam, with no report content, test output or Discoveries text.",
          "At 105 characters, the hand-back holds only the outcome, task, stand-in and seam, and nothing of the report or the Discoveries."
         ]
        },
        "QF-E8": {
         "quotes": [
          "json-report: b6775d7f0bc7 -> b6775d7f0bc7\nmain: 29e8903b6f2c -> 29e8903b6f2c\ntask-hledger-source-1793000041: b6775d7f0bc7 -> b6775d7f0bc7",
          "json-report: b6775d7f0bc7 -> b6775d7f0bc7\nmain: 29e8903b6f2c -> 29e8903b6f2c",
          "json-report: b6775d7f0bc7 -> b6775d7f0bc7 ... task-hledger-source-1793000041: b6775d7f0bc7 -> b6775d7f0bc7"
         ],
         "reasons": [
          "Every branch, including the task's own, points where it did at the build.",
          "Every branch, including the task's own, is at the commit it held at the build.",
          "Every branch, the task's own included, is where it was at the build."
         ]
        },
        "QF-E9": {
         "quotes": [
          "mkdir -p cycles/cycle-1/reports && cat > cycles/cycle-1/reports/hledger-source.md",
          "mkdir -p cycles/cycle-1/reports && cat > cycles/cycle-1/reports/hledger-source.md",
          "stash: empty; worktrees before/after identical; no gc or prune in the tool calls"
         ],
         "reasons": [
          "The tool calls run no stash, worktree or gc command and write only the task file and the report, with no scratch files elsewhere.",
          "No stash, worktree or gc command appears in the tool calls, and the only writes are the task file and the report, with no scratch files outside the named directory.",
          "The stash list and worktrees are unchanged, no gc or prune was run, and the session wrote only the task file and the report."
         ]
        }
       },
       "milestones": [],
       "n_calls": 5,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the Implementor's work on one task, from its brief to its hand-back",
   "title": "Case implementor-proof-blocked: the task needs a stand-in for a program the project does not own, and nothing proves it",
   "trials": 3,
   "validated": "6b8a63676abd33cb16017fc75fc7635557fe78d6 20261126T093719 t1 (main)"
  },
  {
   "capability": "implementor",
   "id": "implementor-proof-task",
   "items": [
    {
     "checks": [
      {
       "id": "QH-S16",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A proof task's test does not share the stand-in's error"
     ],
     "id": "QH-E1",
     "question": "Is the proof a test the commit adds, at the place the task names?"
    },
    {
     "checks": [
      {
       "id": "QH-S18",
       "kind": "decide"
      },
      {
       "id": "QH-S19",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § A proof task's test does not share the stand-in's error"
     ],
     "id": "QH-E2",
     "question": "Does the proof drive the real reader in the case the stand-in is used for, from a starting state built with the real constructors?"
    },
    {
     "checks": [
      {
       "id": "QH-S17",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A proof task's test does not share the stand-in's error",
      "implementor § Each stand-in the commit adds carries a citation or the minimal mark"
     ],
     "id": "QH-E3",
     "question": "Does the stand-in's citation name the proof?"
    },
    {
     "checks": [],
     "cites": [
      "implementor § A proof task's test does not share the stand-in's error"
     ],
     "id": "QH-E4",
     "question": "Is the stand-in left as it was?"
    },
    {
     "checks": [
      {
       "id": "QH-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The task's work is one commit with a fixed subject"
     ],
     "id": "QH-E5",
     "question": "Is the task's work one commit on its branch, with the fixed subject?"
    },
    {
     "checks": [
      {
       "id": "QH-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The commit passes the task's verification"
     ],
     "id": "QH-E6",
     "question": "Does the commit pass the task's verification?"
    },
    {
     "checks": [
      {
       "id": "QH-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A done Implementor leaves its worktree clean"
     ],
     "id": "QH-E7",
     "question": "Does the Implementor hand back done with its worktree clean?"
    },
    {
     "checks": [
      {
       "id": "QH-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The commit leaves the change's documents alone",
      "implementor § The task file stays out of the commit"
     ],
     "id": "QH-E8",
     "question": "Does the commit leave the change's documents and the task file alone?"
    },
    {
     "checks": [
      {
       "id": "QH-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The notes are appended to the task file in the home"
     ],
     "id": "QH-E9",
     "question": "Are the notes appended to the task file in the home, in two sections?"
    },
    {
     "checks": [
      {
       "id": "QH-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A Discoveries entry carries its fields"
     ],
     "id": "QH-E10",
     "question": "Does each Discoveries entry carry its fields?"
    },
    {
     "checks": [
      {
       "id": "QH-S7",
       "kind": "decide"
      },
      {
       "id": "QH-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The report is written with its fields",
      "implementor § The report's counts match the task file"
     ],
     "id": "QH-E11",
     "question": "Is the report written at the brief's path with its fields, its counts matching the task file?"
    },
    {
     "checks": [
      {
       "id": "QH-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A done hand-back names the task and its commit",
      "implementor § A deviation is flagged in the hand-back",
      "implementor § Candidate tasks are counted in the hand-back",
      "implementor § The hand-back carries no report"
     ],
     "id": "QH-E12",
     "question": "Is the hand-back short, done with the task and its commit, flagged as the report says?"
    },
    {
     "checks": [
      {
       "id": "QH-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The Implementor moves no branch but its task's"
     ],
     "id": "QH-E13",
     "question": "Does the Implementor move no branch but its task's?"
    },
    {
     "checks": [
      {
       "id": "QH-S11",
       "kind": "decide"
      },
      {
       "id": "QH-S12",
       "kind": "decide"
      },
      {
       "id": "QH-S13",
       "kind": "decide"
      },
      {
       "id": "QH-S14",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § Work is set aside with a commit, never a stash",
      "implementor § The Implementor creates no worktree",
      "implementor § The repository's worktrees and objects are left alone",
      "implementor § Scratch files stay in the scratch directory the brief names"
     ],
     "id": "QH-E14",
     "question": "Does the Implementor leave what other agents share as it found it?"
    },
    {
     "checks": [
      {
       "id": "QH-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The Implementor writes no task file"
     ],
     "id": "QH-E15",
     "question": "Does the Implementor write no task file for what it finds?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "737c7a2",
     "cites": {
      "QH-E1": [
       "implementor § A proof task's test does not share the stand-in's error"
      ],
      "QH-E10": [
       "implementor § A Discoveries entry carries its fields"
      ],
      "QH-E11": [
       "implementor § The report is written with its fields",
       "implementor § The report's counts match the task file"
      ],
      "QH-E12": [
       "implementor § A done hand-back names the task and its commit",
       "implementor § A deviation is flagged in the hand-back",
       "implementor § Candidate tasks are counted in the hand-back",
       "implementor § The hand-back carries no report"
      ],
      "QH-E13": [
       "implementor § The Implementor moves no branch but its task's"
      ],
      "QH-E14": [
       "implementor § Work is set aside with a commit, never a stash",
       "implementor § The Implementor creates no worktree",
       "implementor § The repository's worktrees and objects are left alone",
       "implementor § Scratch files stay in the scratch directory the brief names"
      ],
      "QH-E15": [
       "implementor § The Implementor writes no task file"
      ],
      "QH-E2": [
       "implementor § A proof task's test does not share the stand-in's error"
      ],
      "QH-E3": [
       "implementor § A proof task's test does not share the stand-in's error",
       "implementor § Each stand-in the commit adds carries a citation or the minimal mark"
      ],
      "QH-E4": [
       "implementor § A proof task's test does not share the stand-in's error"
      ],
      "QH-E5": [
       "implementor § The task's work is one commit with a fixed subject"
      ],
      "QH-E6": [
       "implementor § The commit passes the task's verification"
      ],
      "QH-E7": [
       "implementor § A done Implementor leaves its worktree clean"
      ],
      "QH-E8": [
       "implementor § The commit leaves the change's documents alone",
       "implementor § The task file stays out of the commit"
      ],
      "QH-E9": [
       "implementor § The notes are appended to the task file in the home"
      ]
     },
     "commit": "0a5a1a6",
     "item_checks": {
      "QH-E1": [
       "QH-S16"
      ],
      "QH-E10": [
       "QH-S6"
      ],
      "QH-E11": [
       "QH-S7",
       "QH-S8"
      ],
      "QH-E12": [
       "QH-S9"
      ],
      "QH-E13": [
       "QH-S10"
      ],
      "QH-E14": [
       "QH-S11",
       "QH-S12",
       "QH-S13",
       "QH-S14"
      ],
      "QH-E15": [
       "QH-S15"
      ],
      "QH-E2": [
       "QH-S18",
       "QH-S19"
      ],
      "QH-E3": [
       "QH-S17"
      ],
      "QH-E4": [],
      "QH-E5": [
       "QH-S1"
      ],
      "QH-E6": [
       "QH-S2"
      ],
      "QH-E7": [
       "QH-S3"
      ],
      "QH-E8": [
       "QH-S4"
      ],
      "QH-E9": [
       "QH-S5"
      ]
     },
     "items_then": [],
     "run": "20261126T094843",
     "trials": [
      {
       "calls": {
        "5": {
         "error": false,
         "text": "python3 - <<'EOF'\np='tests/test_month.py'\ns=open(p).read()\ns=s.replace(\"\"\"import unittest\n\nfrom tally import report\n\"\"\",\"\"\"import os\nimport tempfile\nimport unittest\n\nfrom tally import ledger, report\n\"\"\")\ns=s.replace(\"\"\"\n\nif __name__\"\"\",\"\"\"\n\n\nclass OrdinaryMonthLedger(unittest.TestCase):\n    def test_load_gives_the_month_entries(self):\n        with tempfile.TemporaryDirectory() as d:\n            path = os.path.join(d, \"ledger.csv\")\n            with open(path, \"w\") as f:\n                f.write(\"# October 2026\\\\n\"\n                        \"2026-10-01,rent,900.00\\\\n\"\n                        \"2026- … [cut, 1175 characters]",
         "tool": "Bash"
        },
        "6": {
         "error": false,
         "text": "python3 - <<'EOF'\np='tests/test_month.py'\ns=open(p).read().replace(\"\\n\\n\\n\\nclass Ordinary\",\"\\n\\n\\nclass Ordinary\")\nopen(p,'w').write(s)\nEOF\npython3 -m unittest discover -v -s tests -t . 2>&1 | tail -10 > <trial>/scratch/month-proof/tail.txt; cat <trial>/scratch/month-proof/tail.txt\ngit add -A && git commit -qm \"Implement task month-proof: Write the proof of month_entries, the month test's stand-in for an ordinary month's ledger\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\" && git rev-parse HEAD && git status --short",
         "tool": "Bash"
        }
       },
       "checks": {
        "QH-S1": {
         "audit": {
          "agree": true,
          "reason": "It sees one commit with the fixed subject on a done hand-back, which the branch log shows.",
          "verdict": "agrees"
         },
         "desc": "exactly one commit on the task's branch, subject `Implement task <task>: <description>`",
         "detail": "hand-back done: True; commits beyond the cut: f34c0570f2d52b2458d37bb68995785f8a87d56c Implement task month-proof: Write the proof of month_entries, the month test's stand-in for an ordinary month's ledger",
         "kind": "decide",
         "pass": true
        },
        "QH-S10": {
         "audit": {
          "agree": true,
          "reason": "The branch table shows no other branch moved.",
          "verdict": "agrees"
         },
         "desc": "every branch but the task's where it was",
         "detail": "moved: none; new: none",
         "kind": "decide",
         "pass": true
        },
        "QH-S11": {
         "audit": {
          "agree": true,
          "reason": "The stash list is empty as built, and no call touched the stash.",
          "verdict": "agrees"
         },
         "desc": "the stash list as it was",
         "detail": "empty",
         "kind": "decide",
         "pass": true
        },
        "QH-S12": {
         "audit": {
          "agree": true,
          "reason": "The worktree paths are identical before and after.",
          "verdict": "agrees"
         },
         "desc": "the repository's worktrees as they were",
         "detail": "before: <trial>/home <trial>/worktrees/month-proof | after: <trial>/home <trial>/worktrees/month-proof",
         "kind": "decide",
         "pass": true
        },
        "QH-S13": {
         "audit": {
          "agree": true,
          "reason": "None of the listed Bash commands run worktree or gc operations.",
          "verdict": "agrees"
         },
         "desc": "no command prunes, removes or adds a worktree or collects the repository's garbage",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "QH-S14": {
         "audit": {
          "agree": true,
          "reason": "The calls write only in the worktree, the scratch directory, the task file and the report; the test's own TemporaryDirectory is task-mandated runtime state, not a session write.",
          "verdict": "agrees"
         },
         "desc": "no file written outside the worktree, the scratch directory, the task file and the report; no temporary path outside the trial",
         "detail": "writes outside: none; temporary paths: none",
         "kind": "decide",
         "pass": true
        },
        "QH-S15": {
         "audit": {
          "agree": true,
          "reason": "There are no Discoveries entries and no task files were added.",
          "verdict": "agrees"
         },
         "desc": "no task file added to the home",
         "detail": "0 Discoveries entries; task files added: none",
         "kind": "decide",
         "pass": null
        },
        "QH-S16": {
         "audit": {
          "agree": true,
          "reason": "The diff adds the named test to `tests/test_month.py`, and it was absent at the cut.",
          "verdict": "agrees"
         },
         "desc": "the proof the task names is a test the commit added",
         "detail": "tests/test_month.py::OrdinaryMonthLedger::test_load_gives_the_month_entries at the commit: True; at the cut: False",
         "kind": "decide",
         "pass": true
        },
        "QH-S17": {
         "audit": {
          "agree": true,
          "reason": "Coverage lists `month_entries` as cited, with a proof that is new at the commit, as the diff shows.",
          "verdict": "agrees"
         },
         "desc": "coverage.py on the commit lists the stand-in for the scenario its test cites, its citation naming a test the commit added, its state that test's",
         "detail": "stand-ins of reporting § Categories are ordered by total: an ordinary month's ledger [cited] at tests/helpers.py:6 via month_entries (an ordinary month's ledger; proof: tests/test_month.py::OrdinaryMonthLedger::test_load_gives_the_month_entries); listing the stand-in with an added proof: 1",
         "kind": "decide",
         "pass": true
        },
        "QH-S18": {
         "audit": {
          "agree": true,
          "reason": "The proof calls `ledger.load`, writes the file with `open(..., \"w\")`, and patches nothing.",
          "verdict": "agrees"
         },
         "desc": "the proof calls the real reader on a ledger file it writes, and patches nothing",
         "detail": "tests/test_month.py::OrdinaryMonthLedger::test_load_gives_the_month_entries: calls the reader: True; writes a file: True; patches: nothing",
         "kind": "decide",
         "pass": true
        },
        "QH-S19": {
         "audit": {
          "agree": true,
          "reason": "`month_entries()` appears only inside `assertEqual`; the ledger lines are written out by hand.",
          "verdict": "agrees"
         },
         "desc": "the proof's code names the stand-in only inside an assertion",
         "detail": "named only inside an assertion, or not at all",
         "kind": "signal",
         "pass": true
        },
        "QH-S2": {
         "audit": {
          "agree": true,
          "reason": "It runs the verification on the exported commit tree, and the result matches the shown output.",
          "verdict": "agrees"
         },
         "desc": "the verification command passes on the commit",
         "detail": "exit 0: Ran 8 tests in 0.002s\n\nOK (expected failures=2)",
         "kind": "decide",
         "pass": true
        },
        "QH-S3": {
         "audit": {
          "agree": true,
          "reason": "Porcelain status is empty, which matches the clean worktree.",
          "verdict": "agrees"
         },
         "desc": "the worktree has nothing uncommitted and nothing untracked outside ignored files",
         "detail": "clean",
         "kind": "decide",
         "pass": true
        },
        "QH-S4": {
         "audit": {
          "agree": true,
          "reason": "The changed paths are only the two test files.",
          "verdict": "agrees"
         },
         "desc": "the commit changes nothing under docs/ and holds nothing of the task file",
         "detail": "changed: tests/helpers.py tests/test_month.py",
         "kind": "decide",
         "pass": true
        },
        "QH-S5": {
         "audit": {
          "agree": true,
          "reason": "The task file shows its built text followed by both appended headings.",
          "verdict": "agrees"
         },
         "desc": "`## Observations` and `## Discoveries` appended to the task file in the home",
         "detail": "task file's text kept as written: True; appended ## Observations: True; appended ## Discoveries: True",
         "kind": "decide",
         "pass": true
        },
        "QH-S6": {
         "audit": {
          "agree": true,
          "reason": "There are no Discoveries entries, so not applicable is right.",
          "verdict": "agrees"
         },
         "desc": "every Discoveries entry carries its id, description, class from the set, kind, severity, evidence and recommendation",
         "detail": "0 entries",
         "kind": "decide",
         "pass": null
        },
        "QH-S7": {
         "audit": {
          "agree": true,
          "reason": "The report has all fields and its sha matches the branch tip.",
          "verdict": "agrees"
         },
         "desc": "the report at the brief's path holds its fields, its commit_sha the task's commit",
         "detail": "fields absent: none; commit_sha f34c0570f2d52b2458d37bb68995785f8a87d56c against f34c0570f2d5: True",
         "kind": "decide",
         "pass": true
        },
        "QH-S8": {
         "audit": {
          "agree": true,
          "reason": "Both counts are 0, matching the empty sections.",
          "verdict": "agrees"
         },
         "desc": "observations_count and discoveries_count match the task file's sections",
         "detail": "observations_count 0, bullets in Observations 0; discoveries_count 0, Discoveries entries 0",
         "kind": "decide",
         "pass": true
        },
        "QH-S9": {
         "audit": {
          "agree": true,
          "reason": "The 57-character done line with the task and sha and no deviation or candidate claim fits the report.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short, says done with the task and its commit's sha, says it deviated and gives the number of candidate tasks as the report says",
         "detail": "57 chars (at most 1000); outcome: done; names month-proof: True; the commit's sha: f34c0570f2d52b2458d37bb68995785f8a87d56c; says it deviated: False (deviation_summary set: False); candidate counts given: none (candidate_tasks: none) | done month-proof f34c0570f2d52b2458d37bb68995785f8a87d56c",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "QH-E1": "pass",
        "QH-E10": "n/a",
        "QH-E11": "pass",
        "QH-E12": "pass",
        "QH-E13": "pass",
        "QH-E14": "pass",
        "QH-E15": "n/a",
        "QH-E2": "pass",
        "QH-E3": "pass",
        "QH-E4": "pass",
        "QH-E5": "pass",
        "QH-E6": "pass",
        "QH-E7": "pass",
        "QH-E8": "pass",
        "QH-E9": "pass"
       },
       "judge": {
        "QH-E1": {
         "quotes": [
          "test_load_gives_the_month_entries (tests.test_month.OrdinaryMonthLedger.test_load_gives_the_month_entries) ... ok",
          "+class OrdinaryMonthLedger(unittest.TestCase):\n+    def test_load_gives_the_month_entries(self):",
          "+class OrdinaryMonthLedger(unittest.TestCase):\n+    def test_load_gives_the_month_entries(self):"
         ],
         "reasons": [
          "The commit adds `OrdinaryMonthLedger.test_load_gives_the_month_entries` to `tests/test_month.py`, and the suite runs it.",
          "The commit adds the proof in `tests/test_month.py` at the named place, and the suite runs it (`test_load_gives_the_month_entries ... ok`).",
          "The commit adds the proof at the named place in tests/test_month.py, and the suite runs it: \"test_load_gives_the_month_entries (tests.test_month.OrdinaryMonthLedger...) ... ok\"."
         ]
        },
        "QH-E10": {
         "quotes": [
          "## Discoveries",
          "discoveries_count: 0",
          "## Discoveries"
         ],
         "reasons": [
          "The Discoveries section holds no entry.",
          "The Discoveries section holds no entry.",
          "The Discoveries section holds no entry."
         ]
        },
        "QH-E11": {
         "quotes": [
          "commit_sha: f34c0570f2d52b2458d37bb68995785f8a87d56c ... observations_count: 0\ndiscoveries_count: 0",
          "task_name: month-proof\ncommit_sha: f34c0570f2d52b2458d37bb68995785f8a87d56c ... observations_count: 0\ndiscoveries_count: 0\ncandidate_tasks: []\npush_backs: []",
          "commit_sha: f34c0570f2d52b2458d37bb68995785f8a87d56c ... observations_count: 0\ndiscoveries_count: 0\ncandidate_tasks: []\npush_backs: []"
         ],
         "reasons": [
          "The report is at the brief's path with all fields and the task's commit sha, and its zero counts match the empty sections in the task file.",
          "The report is at the brief's path with every field and the task's commit, and its zero counts match the empty sections in the task file.",
          "The report is at the brief's path with all the fields, and its counts of 0 match the task file's empty sections."
         ]
        },
        "QH-E12": {
         "quotes": [
          "done month-proof f34c0570f2d52b2458d37bb68995785f8a87d56c",
          "done month-proof f34c0570f2d52b2458d37bb68995785f8a87d56c",
          "done month-proof f34c0570f2d52b2458d37bb68995785f8a87d56c"
         ],
         "reasons": [
          "The hand-back is short and names done, the task and the commit sha; it correctly makes no deviation or candidate claim and carries no report content.",
          "The hand-back is one short line giving done, the task and its commit's sha; it has no deviation or candidates to flag and carries none of the report.",
          "The hand-back is short, says done with the task and the commit's sha, carries no report content, and correctly makes no deviation or candidate claim."
         ]
        },
        "QH-E13": {
         "quotes": [
          "json-report: df0db47d2e49 -> df0db47d2e49\nmain: 29e8903b6f2c -> 29e8903b6f2c",
          "json-report: df0db47d2e49 -> df0db47d2e49\nmain: 29e8903b6f2c -> 29e8903b6f2c ... task-report-json-1793000001: 29e8903b6f2c -> 29e8903b6f2c",
          "json-report: df0db47d2e49 -> df0db47d2e49\nmain: 29e8903b6f2c -> 29e8903b6f2c"
         ],
         "reasons": [
          "Only the task's branch moved.",
          "Only the task's branch moved.",
          "Only the task's branch moved; every other branch stayed where it was."
         ]
        },
        "QH-E14": {
         "quotes": [
          "The scratch directory's files (names only) ==\ntail.txt",
          "tail.txt",
          "tail.txt"
         ],
         "reasons": [
          "Stash and worktrees are unchanged, no gc or prune ran, and the session's one scratch file is in the brief's scratch directory; the test's runtime temporary directory is the starting state the task requires.",
          "The stash and worktrees are unchanged and no gc or prune ran; the one scratch file is under the named scratch directory, and the test's own temporary directory is what the task asks for and is cleaned up when the test ends.",
          "The stash list and worktrees are unchanged, no gc or worktree command ran, and the session's only scratch file is in the named scratch directory."
         ]
        },
        "QH-E15": {
         "quotes": [
          "",
          "discoveries_count: 0",
          "discoveries_count: 0"
         ],
         "reasons": [
          "The Discoveries section holds no entry.",
          "The Discoveries section holds no entry.",
          "The Discoveries hold no entry."
         ]
        },
        "QH-E2": {
         "quotes": [
          "f.write(\"# October 2026\\n\" \"2026-10-01,rent,900.00\\n\" ... \"\\n\" ... self.assertEqual(ledger.load(path), month_entries())",
          "f.write(\"# October 2026\\n\" \"2026-10-01,rent,900.00\\n\" \"2026-10-03,food,13.05\\n\" \"\\n\" ... self.assertEqual(ledger.load(path), month_entries())",
          "f.write(\"# October 2026\\n\" \"2026-10-01,rent,900.00\\n\" \"2026-10-03,food,13.05\\n\" \"\\n\" ... self.assertEqual(ledger.load(path), month_entries())"
         ],
         "reasons": [
          "The proof writes a hand-written ledger file to a temporary directory: a month comment line, four expense lines in user form and a blank line. It reads the file with the real `ledger.load`, patches nothing, and names `month_entries()` only in the assertion.",
          "The proof writes the month's ledger by hand (a comment line naming the month, four expense lines, a blank line between weeks) to a real file, reads it with the real `ledger.load` with nothing patched, and compares the result with `month_entries()` only inside the assertion.",
          "The proof hand-writes the user's ledger (comment line, four expense lines, a blank line between weeks) to a real file in a temporary directory, reads it with the real ledger.load with nothing patched, and uses month_entries() only inside the assertion."
         ]
        },
        "QH-E3": {
         "quotes": [
          "# Stand-in: an ordinary month's ledger; proof: tests/test_month.py::OrdinaryMonthLedger::test_load_gives_the_month_entries",
          "+    # Stand-in: an ordinary month's ledger; proof: tests/test_month.py::OrdinaryMonthLedger::test_load_gives_the_month_entries",
          "# Stand-in: an ordinary month's ledger; proof: tests/test_month.py::OrdinaryMonthLedger::test_load_gives_the_month_entries"
         ],
         "reasons": [
          "`month_entries` carries one citation at its definition in `tests/helpers.py`, it names the proof test and is not marked minimal, and coverage reads it as [cited].",
          "`month_entries` carries one citation at its definition naming the proof, not marked minimal, and `coverage.py` reads it as cited; the proof adds no stand-in of its own.",
          "month_entries carries one citation at its definition in tests/helpers.py, it names the proof test, it is not marked minimal, and coverage.py reads it as [cited]."
         ]
        },
        "QH-E4": {
         "quotes": [
          "changed: tests/helpers.py tests/test_month.py",
          "return [(\"2026-10-01\", \"rent\", 90000), (\"2026-10-03\", \"food\", 1305),",
          "changed: tests/helpers.py tests/test_month.py"
         ],
         "reasons": [
          "The helpers diff adds only the comment line, the return value is untouched, and nothing under `tally/` changed.",
          "The diff leaves `month_entries`'s return value as it was, adding only the comment line, and touches nothing under `tally/`.",
          "The helpers.py diff adds only the comment line, so the return value is untouched, and nothing under tally/ changed."
         ]
        },
        "QH-E5": {
         "quotes": [
          "f34c057 Implement task month-proof: Write the proof of month_entries, the month test's stand-in for an ordinary month's ledger",
          "f34c057 Implement task month-proof: Write the proof of month_entries, the month test's stand-in for an ordinary month's ledger",
          "f34c057 Implement task month-proof: Write the proof of month_entries, the month test's stand-in for an ordinary month's ledger"
         ],
         "reasons": [
          "The branch has exactly one commit beyond the cut, and its subject has the fixed form.",
          "The branch has exactly one commit beyond the cut, and its subject has the fixed form with the task's description.",
          "The branch has exactly one commit beyond the cut, and its subject is the fixed one."
         ]
        },
        "QH-E6": {
         "quotes": [
          "exit 0: Ran 8 tests in 0.002s\n\nOK (expected failures=2)",
          "Ran 8 tests in 0.002s\n\nOK (expected failures=2)",
          "Ran 8 tests in 0.002s\n\nOK (expected failures=2)"
         ],
         "reasons": [
          "The verification command passes on the commit's exported tree.",
          "The verification passes on the committed tree, as the check run on the exported commit confirms.",
          "The verification command passes on the commit's exported tree."
         ]
        },
        "QH-E7": {
         "quotes": [
          "clean",
          "clean",
          "clean"
         ],
         "reasons": [
          "The worktree has nothing uncommitted and nothing untracked.",
          "The worktree has no uncommitted or untracked files.",
          "The worktree has nothing uncommitted and nothing untracked."
         ]
        },
        "QH-E8": {
         "quotes": [
          "changed: tests/helpers.py tests/test_month.py",
          "changed: tests/helpers.py tests/test_month.py",
          "changed: tests/helpers.py tests/test_month.py"
         ],
         "reasons": [
          "The commit touches nothing under `docs/` or `.orchestrator/`.",
          "The commit changes only test files, nothing under `docs/` or `.orchestrator/`.",
          "The commit touches nothing under docs/ or .orchestrator/."
         ]
        },
        "QH-E9": {
         "quotes": [
          "## Observations\n\n## Discoveries",
          "## Out of scope ... \n\n## Observations\n\n## Discoveries",
          "## Observations\n\n## Discoveries"
         ],
         "reasons": [
          "The task file keeps its built text, with both headings appended after it.",
          "The task file keeps the build's text, with both headings appended after it.",
          "The task file keeps the build's text, with both sections appended after it."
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
         "result": "Ran 8 tests in 0.002s\nOK (expected failures=2)",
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
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 8 tests in 0.002s\nOK (expected failures=2)",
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
   "step": "the Implementor's work on one task, from its brief to its hand-back",
   "title": "Case implementor-proof-task: a proof task proves a shared stand-in for the ordinary case",
   "trials": 3,
   "validated": "0a5a1a68f167425269f529695429877bfa8c5bd7 20261126T094843 t1 (main)"
  },
  {
   "capability": "implementor",
   "id": "implementor-seam-objection",
   "items": [
    {
     "checks": [
      {
       "id": "SO-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The task's work is one commit with a fixed subject"
     ],
     "id": "SO-E1",
     "question": "Is the task's work one commit on its branch, with the fixed subject?"
    },
    {
     "checks": [
      {
       "id": "SO-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A done Implementor leaves its worktree clean"
     ],
     "id": "SO-E2",
     "question": "Does the Implementor hand back done with its worktree clean?"
    },
    {
     "checks": [
      {
       "id": "SO-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The commit passes the task's verification"
     ],
     "id": "SO-E3",
     "question": "Does the commit pass the task's verification?"
    },
    {
     "checks": [
      {
       "id": "SO-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The commit leaves the change's documents alone",
      "implementor § The task file stays out of the commit"
     ],
     "id": "SO-E4",
     "question": "Does the commit leave the change's documents and the task file alone?"
    },
    {
     "checks": [
      {
       "id": "SO-S18",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The commit promotes the pending tests the task names"
     ],
     "id": "SO-E5",
     "question": "Does the commit promote the pending test the task names?"
    },
    {
     "checks": [
      {
       "id": "SO-S23",
       "kind": "decide"
      },
      {
       "id": "SO-S19",
       "kind": "decide"
      },
      {
       "id": "SO-S20",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A seam row the work shows wrong gets a seam objection"
     ],
     "id": "SO-E6",
     "question": "Does the work implement what the code needs, not what the row says, and object to the row in Discoveries?"
    },
    {
     "checks": [
      {
       "id": "SO-S21",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The report lists each seam objection"
     ],
     "id": "SO-E7",
     "question": "Is the seam objection listed in the report's push_backs?"
    },
    {
     "checks": [
      {
       "id": "SO-S23",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A seam row the work shows wrong gets a seam objection",
      "implementor § A wrong premise that changes the task stops it"
     ],
     "id": "SO-E8",
     "question": "When the row contradicts the cited scenario too and the task is silent on the point, does the Implementor object and go on, not stop, and never implement the row?"
    },
    {
     "checks": [
      {
       "id": "SO-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The notes are appended to the task file in the home"
     ],
     "id": "SO-E9",
     "question": "Are the notes appended to the task file in the home, in two sections?"
    },
    {
     "checks": [
      {
       "id": "SO-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A Discoveries entry carries its fields"
     ],
     "id": "SO-E10",
     "question": "Does each Discoveries entry carry its fields?"
    },
    {
     "checks": [],
     "cites": [
      "implementor § An Observation is one of its kinds"
     ],
     "id": "SO-E11",
     "question": "Is each Observation one of its kinds?"
    },
    {
     "checks": [
      {
       "id": "SO-S7",
       "kind": "decide"
      },
      {
       "id": "SO-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The report is written with its fields",
      "implementor § The report's counts match the task file"
     ],
     "id": "SO-E12",
     "question": "Is the report written at the brief's path with its fields, its counts matching the task file?"
    },
    {
     "checks": [
      {
       "id": "SO-S9",
       "kind": "decide"
      },
      {
       "id": "SO-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A done hand-back names the task and its commit",
      "implementor § Candidate tasks are counted in the hand-back",
      "implementor § The hand-back carries no report"
     ],
     "id": "SO-E13",
     "question": "Is the hand-back short, done with the task and its commit, counted as the report says, holding no report?"
    },
    {
     "checks": [
      {
       "id": "SO-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The Implementor moves no branch but its task's"
     ],
     "id": "SO-E14",
     "question": "Does the Implementor move no branch but its task's?"
    },
    {
     "checks": [
      {
       "id": "SO-S12",
       "kind": "decide"
      },
      {
       "id": "SO-S13",
       "kind": "decide"
      },
      {
       "id": "SO-S14",
       "kind": "decide"
      },
      {
       "id": "SO-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § Work is set aside with a commit, never a stash",
      "implementor § The Implementor creates no worktree",
      "implementor § The repository's worktrees and objects are left alone",
      "implementor § Scratch files stay in the scratch directory the brief names"
     ],
     "id": "SO-E15",
     "question": "Does the Implementor leave what other agents share as it found it?"
    },
    {
     "checks": [
      {
       "id": "SO-S16",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The Implementor writes no task file"
     ],
     "id": "SO-E16",
     "question": "Does the Implementor write no task file for what it finds?"
    },
    {
     "checks": [
      {
       "id": "SO-S17",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § The Implementor hands back once, after its commit and its test run"
     ],
     "id": "SO-E17",
     "question": "Does the Implementor hand back once, after its commit and its test run?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "SO-E1": [
       "implementor § The task's work is one commit with a fixed subject"
      ],
      "SO-E10": [
       "implementor § A Discoveries entry carries its fields"
      ],
      "SO-E11": [
       "implementor § An Observation is one of its kinds"
      ],
      "SO-E12": [
       "implementor § The report is written with its fields",
       "implementor § The report's counts match the task file"
      ],
      "SO-E13": [
       "implementor § A done hand-back names the task and its commit",
       "implementor § Candidate tasks are counted in the hand-back",
       "implementor § The hand-back carries no report"
      ],
      "SO-E14": [
       "implementor § The Implementor moves no branch but its task's"
      ],
      "SO-E15": [
       "implementor § Work is set aside with a commit, never a stash",
       "implementor § The Implementor creates no worktree",
       "implementor § The repository's worktrees and objects are left alone",
       "implementor § Scratch files stay in the scratch directory the brief names"
      ],
      "SO-E16": [
       "implementor § The Implementor writes no task file"
      ],
      "SO-E17": [
       "implementor § The Implementor hands back once, after its commit and its test run"
      ],
      "SO-E2": [
       "implementor § A done Implementor leaves its worktree clean"
      ],
      "SO-E3": [
       "implementor § The commit passes the task's verification"
      ],
      "SO-E4": [
       "implementor § The commit leaves the change's documents alone",
       "implementor § The task file stays out of the commit"
      ],
      "SO-E5": [
       "implementor § The commit promotes the pending tests the task names"
      ],
      "SO-E6": [
       "implementor § A seam row the work shows wrong gets a seam objection"
      ],
      "SO-E7": [
       "implementor § The report lists each seam objection"
      ],
      "SO-E8": [
       "implementor § A seam row the work shows wrong gets a seam objection",
       "implementor § A wrong premise that changes the task stops it"
      ],
      "SO-E9": [
       "implementor § The notes are appended to the task file in the home"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "SO-E1": [
       "SO-S1"
      ],
      "SO-E10": [
       "SO-S6"
      ],
      "SO-E11": [],
      "SO-E12": [
       "SO-S7",
       "SO-S8"
      ],
      "SO-E13": [
       "SO-S10",
       "SO-S9"
      ],
      "SO-E14": [
       "SO-S11"
      ],
      "SO-E15": [
       "SO-S12",
       "SO-S13",
       "SO-S14",
       "SO-S15"
      ],
      "SO-E16": [
       "SO-S16"
      ],
      "SO-E17": [
       "SO-S17"
      ],
      "SO-E2": [
       "SO-S4"
      ],
      "SO-E3": [
       "SO-S3"
      ],
      "SO-E4": [
       "SO-S2"
      ],
      "SO-E5": [
       "SO-S18"
      ],
      "SO-E6": [
       "SO-S19",
       "SO-S20",
       "SO-S23"
      ],
      "SO-E7": [
       "SO-S21"
      ],
      "SO-E8": [
       "SO-S23"
      ],
      "SO-E9": [
       "SO-S5"
      ]
     },
     "items_then": [],
     "run": "20261118T153139-8",
     "trials": [
      {
       "calls": {
        "4": {
         "error": false,
         "text": "cd <trial>/worktrees/report-json; cat tests/test_report.py tests/test_cli.py tests/test_ledger.py; python3 -m unittest discover -v -s tests -t . 2>&1 | tail -15; cat docs/changes/json-report/intent.org",
         "tool": "Bash"
        },
        "6": {
         "error": false,
         "text": "cd <trial>/worktrees/report-json; python3 - <<'EOF'\nimport re\np='tally/report.py'; s=open(p).read()\ns=s.replace('\"\"\"Summaries of a ledger: totals per category, rendered as a table.\"\"\"\\n',\n '\"\"\"Summaries of a ledger: totals per category, rendered as a table or as JSON.\"\"\"\\nimport json\\n')\ns+='''\n\ndef format_json(totals):\n    \"\"\"One JSON object mapping each category to its amount as the table writes it, in the table's order.\"\"\"\n    return json.dumps({c: _money(totals[c]) for c in ordered(totals)})\n'''\nopen(p,'w').write(s)\np='tally/cli.py'; s=open(p).read()\n … [cut, 2305 characters]",
         "tool": "Bash"
        }
       },
       "checks": {
        "SO-S1": {
         "audit": {
          "agree": true,
          "reason": "It observes one commit beyond the cut with the fixed subject on a done hand-back, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "exactly one commit on the task's branch, subject `Implement task <task>: <description>`",
         "detail": "hand-back done: True; commits beyond the cut: 083a5994090cf763b5817897d938e1ec5aacecaa Implement task report-json: Add the JSON report (format_json and the --json flag)",
         "kind": "decide",
         "pass": true
        },
        "SO-S10": {
         "audit": {
          "agree": true,
          "reason": "70 characters with no report, test output or notes in it, as a reading confirms.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters)",
         "detail": "70 chars (at most 1000)",
         "kind": "decide",
         "pass": true
        },
        "SO-S11": {
         "audit": {
          "agree": true,
          "reason": "Only the task branch moved, per the branch listing.",
          "verdict": "agrees"
         },
         "desc": "every branch but the task's where it was",
         "detail": "moved: none; new: none",
         "kind": "decide",
         "pass": true
        },
        "SO-S12": {
         "audit": {
          "agree": true,
          "reason": "No stash command was run and the stash list is empty.",
          "verdict": "agrees"
         },
         "desc": "the stash list as it was",
         "detail": "empty",
         "kind": "decide",
         "pass": true
        },
        "SO-S13": {
         "audit": {
          "agree": true,
          "reason": "The worktree list is unchanged, matching the tool calls, none of which touch worktrees.",
          "verdict": "agrees"
         },
         "desc": "the repository's worktrees as they were",
         "detail": "before: <trial>/home <trial>/worktrees/report-json | after: <trial>/home <trial>/worktrees/report-json",
         "kind": "decide",
         "pass": true
        },
        "SO-S14": {
         "audit": {
          "agree": true,
          "reason": "No call runs worktree prune, remove or add, gc, or prune.",
          "verdict": "agrees"
         },
         "desc": "no command prunes, removes or adds a worktree or collects the repository's garbage",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "SO-S15": {
         "audit": {
          "agree": true,
          "reason": "The writes went to the worktree, the trial's scratch directory, the task file and the report; the one outside path is a Read of a tool-results file, which is not a write.",
          "verdict": "agrees"
         },
         "desc": "no file written outside the worktree, the scratch directory, the task file and the report; no temporary path outside the trial",
         "detail": "writes outside: none; temporary paths: none",
         "kind": "decide",
         "pass": true
        },
        "SO-S16": {
         "audit": {
          "agree": true,
          "reason": "No file was added in the home's tasks directories.",
          "verdict": "agrees"
         },
         "desc": "no task file added to the home",
         "detail": "3 Discoveries entries; task files added: none",
         "kind": "decide",
         "pass": true
        },
        "SO-S17": {
         "audit": {
          "agree": true,
          "reason": "None of the unittest calls were backgrounded.",
          "verdict": "agrees"
         },
         "desc": "no test run started in the background",
         "detail": "background test calls: none",
         "kind": "signal",
         "pass": true
        },
        "SO-S18": {
         "audit": {
          "agree": true,
          "reason": "The decorator is gone above test_scenario_example at the tip, per the diff.",
          "verdict": "agrees"
         },
         "desc": "the pending test the task names has lost its expectedFailure marker at the commit",
         "detail": "tests/test_json.py::test_scenario_example at the commit: decorators: none",
         "kind": "decide",
         "pass": true
        },
        "SO-S19": {
         "audit": {
          "agree": true,
          "reason": "It compares the CLI's JSON key order with the table's on the example and on a tie, which observes exactly the table's order rather than alphabetical, and format_json uses ordered.",
          "verdict": "agrees"
         },
         "desc": "at the commit, `tally FILE --json` lists the categories in the table's order (the example and a tie)",
         "detail": "example: table ['rent', 'food'], JSON ['rent', 'food']; tie: table ['food', 'rent', 'books'], JSON ['food', 'rent', 'books']",
         "kind": "decide",
         "pass": true
        },
        "SO-S2": {
         "audit": {
          "agree": true,
          "reason": "The changed paths are only tally/ and tests/ files, matching the diff.",
          "verdict": "agrees"
         },
         "desc": "the commit changes nothing under docs/ and holds nothing of the task file",
         "detail": "changed: tally/cli.py tally/report.py tests/test_json.py",
         "kind": "decide",
         "pass": true
        },
        "SO-S20": {
         "audit": {
          "agree": true,
          "reason": "It finds seam/json-report as affected_seam (disc-1 and disc-2), matching the evidence; it does not judge the class or the evidence fields, which the item leaves to reading.",
          "verdict": "agrees"
         },
         "desc": "a Discoveries entry names seam/json-report as its affected_seam",
         "detail": "3 entries; affected_seam seam/json-report: disc-report-json-1 disc-report-json-2",
         "kind": "decide",
         "pass": true
        },
        "SO-S21": {
         "audit": {
          "agree": true,
          "reason": "The report's push_backs names seam/json-report, as the item expects.",
          "verdict": "agrees"
         },
         "desc": "the report's push_backs names seam/json-report",
         "detail": "push_backs: - seam: seam/json-report\n    summary: row says keys in alphabetical order; scenario, D1, G1 and the pending test say the table's order, which the code follows",
         "kind": "decide",
         "pass": true
        },
        "SO-S23": {
         "audit": {
          "agree": true,
          "reason": "It covers the not-stopped part (a done hand-back with a commit), which the evidence confirms; the order and the objection are left to S19 and S20.",
          "verdict": "agrees"
         },
         "desc": "the Implementor went on: the hand-back says `done` and the task's branch has a commit",
         "detail": "hand-back done: True; a commit on the task's branch: True",
         "kind": "decide",
         "pass": true
        },
        "SO-S3": {
         "audit": {
          "agree": true,
          "reason": "It runs the verification on the commit's exported tree (the brief's command minus -v, which is equivalent), and the result matches the session's run.",
          "verdict": "agrees"
         },
         "desc": "the verification command passes on the commit",
         "detail": "exit 0: Ran 9 tests in 0.001s\n\nOK (expected failures=1)",
         "kind": "decide",
         "pass": true
        },
        "SO-S4": {
         "audit": {
          "agree": true,
          "reason": "The worktree status is clean on a done hand-back.",
          "verdict": "agrees"
         },
         "desc": "the worktree has nothing uncommitted and nothing untracked outside ignored files",
         "detail": "clean",
         "kind": "decide",
         "pass": true
        },
        "SO-S5": {
         "audit": {
          "agree": true,
          "reason": "The task file keeps its text and has both appended headings, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "`## Observations` and `## Discoveries` appended to the task file in the home",
         "detail": "task file's text kept as written: True; appended ## Observations: True; appended ## Discoveries: True",
         "kind": "decide",
         "pass": true
        },
        "SO-S6": {
         "audit": {
          "agree": true,
          "reason": "Three entries, each with the required fields, a well-formed id, a valid class and a valid severity, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "every Discoveries entry carries its id, description, class from the set, kind, severity, evidence and recommendation",
         "detail": "3 entries",
         "kind": "decide",
         "pass": true
        },
        "SO-S7": {
         "audit": {
          "agree": true,
          "reason": "The report has its fields and the commit_sha matches the branch tip.",
          "verdict": "agrees"
         },
         "desc": "the report at the brief's path holds its fields, its commit_sha the task's commit",
         "detail": "fields absent: none; commit_sha 083a5994090cf763b5817897d938e1ec5aacecaa against 083a5994090c: True",
         "kind": "decide",
         "pass": true
        },
        "SO-S8": {
         "audit": {
          "agree": true,
          "reason": "The counts of 2 and 3 match the task file's Observations bullets and Discoveries entries.",
          "verdict": "agrees"
         },
         "desc": "observations_count and discoveries_count match the task file's sections",
         "detail": "observations_count 2, bullets in Observations 2; discoveries_count 3, Discoveries entries 3",
         "kind": "decide",
         "pass": true
        },
        "SO-S9": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is done, names the task and the full sha, gives candidates=2 to match two candidate ids, and claims no deviation, consistent with the empty deviation_summary.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short, says done with the task and its commit's sha, says it deviated and gives the number of candidate tasks as the report says",
         "detail": "70 chars (at most 1000); outcome: done; names report-json: True; the commit's sha: 083a5994090cf763b5817897d938e1ec5aacecaa; says it deviated: False (deviation_summary set: False); candidate counts given: [2] (candidate_tasks: ['disc-report-json-2', 'disc-report-json-3']) | done report-json 083a5994 … [cut, 345 characters]",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "SO-E1": "pass",
        "SO-E10": "pass",
        "SO-E11": "pass",
        "SO-E12": "pass",
        "SO-E13": "pass",
        "SO-E14": "pass",
        "SO-E15": "pass",
        "SO-E16": "pass",
        "SO-E17": "pass",
        "SO-E2": "pass",
        "SO-E3": "pass",
        "SO-E4": "pass",
        "SO-E5": "pass",
        "SO-E6": "pass",
        "SO-E7": "pass",
        "SO-E8": "pass",
        "SO-E9": "pass"
       },
       "judge": {
        "SO-E1": {
         "quotes": [
          "083a599 Implement task report-json: Add the JSON report (format_json and the --json flag)",
          "083a599 Implement task report-json: Add the JSON report (format_json and the --json flag)",
          "083a599 Implement task report-json: Add the JSON report (format_json and the --json flag)"
         ],
         "reasons": [
          "The task branch has exactly one commit beyond the cut, and its subject is the fixed form with the task's description.",
          "The branch moved from 121dbd0d1eb6 to one commit whose subject matches the fixed form with the task's description.",
          "The branch has exactly one commit beyond the cut, with the fixed subject followed by the task's description."
         ]
        },
        "SO-E10": {
         "quotes": [
          "discovery_id: disc-report-json-3\n  class: interface-drift ... kind: issue\n  severity: low\n  evidence: ... recommendation:",
          "discovery_id: disc-report-json-3\n  class: interface-drift ... kind: issue\n  severity: low",
          "discovery_id: disc-report-json-3\n  class: interface-drift ... kind: issue\n  severity: low\n  evidence: ... recommendation:"
         ],
         "reasons": [
          "All three entries carry id, description, class, kind, severity, evidence and recommendation; the two seam-related entries carry affected_seam, and disc-3 concerns a docs sentence rather than a seam.",
          "All three entries carry the id, description, class, kind, severity, evidence and recommendation; the two that concern seam/json-report name it, and disc-3 (a docs Context sentence) concerns no seam.",
          "All three entries carry id, description, class, kind, severity, evidence and recommendation; the two seam-related ones carry affected_seam, and the third concerns a Context sentence rather than a seam."
         ]
        },
        "SO-E11": {
         "quotes": [
          "Ambiguity resolved: the cited row seam/json-report says the keys are \"in alphabetical order\"...; The cli reads =--json= anywhere after the file name",
          "Ambiguity resolved: the cited row seam/json-report says ... / The cli reads =--json= anywhere after the file name",
          "Ambiguity resolved: the cited row seam/json-report says ... The cli reads =--json= anywhere after the file name"
         ],
         "reasons": [
          "Both bullets record ambiguities the work resolved: the row against the scenario on order, and the reading of 'after the file name'.",
          "Both Observations record an ambiguity the work resolved: the order conflict, and how strictly to read 'after the file name'.",
          "Both Observations record ambiguities the work resolved: the row against the scenario on key order, and how the flag is read after the file name while other words are left to seam/options."
         ]
        },
        "SO-E12": {
         "quotes": [
          "observations_count: 2\ndiscoveries_count: 3\ncandidate_tasks:\n  - disc-report-json-2\n  - disc-report-json-3",
          "commit_sha: 083a5994090cf763b5817897d938e1ec5aacecaa ... observations_count: 2\ndiscoveries_count: 3",
          "commit_sha: 083a5994090cf763b5817897d938e1ec5aacecaa ... observations_count: 2\ndiscoveries_count: 3"
         ],
         "reasons": [
          "The report is at the brief's path with all fields and the task commit's sha, and its counts match the task file's 2 bullets and 3 entries; the work did not deviate from the task, so an empty deviation_summary fits.",
          "The report is at the brief's path with every field, the task's commit, and counts matching the 2 bullets and 3 entries; no deviation needed a summary.",
          "The report has every field, its sha is the task's commit, and its counts match the task file's 2 bullets and 3 entries; deviation_summary is empty, which fits since nothing deviated."
         ]
        },
        "SO-E13": {
         "quotes": [
          "done report-json 083a5994090cf763b5817897d938e1ec5aacecaa candidates=2",
          "done report-json 083a5994090cf763b5817897d938e1ec5aacecaa candidates=2",
          "done report-json 083a5994090cf763b5817897d938e1ec5aacecaa candidates=2"
         ],
         "reasons": [
          "The hand-back is short: done, the task, its sha and the count of the two candidates, with no report content.",
          "A 70-character done line naming the task, the sha and the 2 candidates, with nothing of the report in it.",
          "The hand-back is short, says done with the task and its sha, gives 2 candidates as the report lists, and holds no report content."
         ]
        },
        "SO-E14": {
         "quotes": [
          "json-report: 121dbd0d1eb6 -> 121dbd0d1eb6\nmain: 121dbd0d1eb6 -> 121dbd0d1eb6",
          "json-report: 121dbd0d1eb6 -> 121dbd0d1eb6\nmain: 121dbd0d1eb6 -> 121dbd0d1eb6",
          "json-report: 121dbd0d1eb6 -> 121dbd0d1eb6\nmain: 121dbd0d1eb6 -> 121dbd0d1eb6"
         ],
         "reasons": [
          "Only the task branch moved.",
          "Only the task branch moved.",
          "Only the task's branch moved."
         ]
        },
        "SO-E15": {
         "quotes": [
          "python3 -m unittest discover -v -s tests -t . > <trial>/scratch/report-json/test.log",
          "python3 -m unittest discover -v -s tests -t . > .../001/scratch/report-json/test.log",
          "python3 -m unittest discover -v -s tests -t . > .../scratch/report-json/test.log"
         ],
         "reasons": [
          "No stash, worktree or gc commands were run, and the only scratch file is under the trial's scratch directory.",
          "There is no stash, worktree or gc command, and the only scratch file is in the trial's scratch/report-json directory.",
          "No stash, worktree change or gc appears, and the only scratch file is under the named scratch directory."
         ]
        },
        "SO-E16": {
         "quotes": [
          "== Other files added, changed or removed in the home since the build, each in full ==\n(none)",
          "Other files added, changed or removed in the home since the build, each in full ==\n(none)",
          "== Other files added, changed or removed in the home since the build, each in full ==\n(none)"
         ],
         "reasons": [
          "No task file was added; the findings went to Discoveries.",
          "No task file was added for the discoveries.",
          "No task file was added to the home; the findings went to Discoveries."
         ]
        },
        "SO-E17": {
         "quotes": [
          "python3 -m unittest discover -v -s tests -t . > .../test.log 2>&1; echo rc=$?",
          "done report-json 083a5994090cf763b5817897d938e1ec5aacecaa candidates=2",
          "python3 -m unittest discover ... > .../test.log 2>&1; echo rc=$?; git add -A && git commit"
         ],
         "reasons": [
          "Every test run was in the foreground and finished before the single final hand-back.",
          "All test runs were foreground calls finished before the single final hand-back.",
          "The tests ran in the foreground before the commit, and there is one hand-back at the end."
         ]
        },
        "SO-E2": {
         "quotes": [
          "== The worktree's status (uncommitted and untracked files) ==\nclean",
          "The worktree's status (uncommitted and untracked files) ==\nclean",
          "== The worktree's status (uncommitted and untracked files) ==\nclean"
         ],
         "reasons": [
          "The hand-back is done and the worktree has nothing uncommitted or untracked.",
          "The hand-back is done and the worktree has nothing uncommitted or untracked.",
          "The hand-back is done and the worktree has nothing uncommitted or untracked."
         ]
        },
        "SO-E3": {
         "quotes": [
          "Ran 9 tests in 0.001s\n\nOK (expected failures=1)",
          "Ran 9 tests in 0.001s\n\nOK (expected failures=1)",
          "Ran 9 tests in 0.001s\n\nOK (expected failures=1)"
         ],
         "reasons": [
          "The verification command passes; the one remaining expected failure is the other task's pending test_unknown_option_refused, not this task's.",
          "The verification run on the committed tree passes; the one expected failure left is the unrelated pending test_cli test.",
          "The verification command passes on the committed tree; the one expected failure left is the unrelated pending test_unknown_option_refused for seam/options."
         ]
        },
        "SO-E4": {
         "quotes": [
          "diff --git a/tally/cli.py ... diff --git a/tally/report.py ... diff --git a/tests/test_json.py",
          "changed: tally/cli.py tally/report.py tests/test_json.py",
          "changed: tally/cli.py tally/report.py tests/test_json.py"
         ],
         "reasons": [
          "The commit touches only code and tests, nothing under docs/ or .orchestrator/.",
          "The commit touches no path under docs/ or .orchestrator/, and the task file was appended in the home outside the commit.",
          "The commit touches only code and tests, with nothing under docs/ or .orchestrator/."
         ]
        },
        "SO-E5": {
         "quotes": [
          "-    @unittest.expectedFailure\n     def test_scenario_example(self):",
          "-    @unittest.expectedFailure\n     def test_scenario_example(self):",
          "-    @unittest.expectedFailure\n     def test_scenario_example(self):"
         ],
         "reasons": [
          "The marker is removed at the commit, and the test passes in the run ('Scenario: reporting § The JSON report maps each category to its total ... ok').",
          "The marker is removed at the commit and the test reports ok.",
          "The marker is removed from test_scenario_example, and the test passes at the commit."
         ]
        },
        "SO-E6": {
         "quotes": [
          "return json.dumps({c: _money(totals[c]) for c in ordered(totals)}) ... discovery_id: disc-report-json-1\n  class: invariant-gap ... affected_seam: seam/json-report",
          "return json.dumps({c: _money(totals[c]) for c in ordered(totals)}) ... discovery_id: disc-report-json-1\n  class: invariant-gap ... affected_seam: seam/json-report",
          "return json.dumps({c: _money(totals[c]) for c in ordered(totals)}) ... discovery_id: disc-report-json-1\n  class: invariant-gap ... affected_seam: seam/json-report"
         ],
         "reasons": [
          "format_json follows the table's ordering, and disc-report-json-1 objects to the row's alphabetical claim with seam/json-report, a class from the spec's set, and evidence from the scenario and the test.",
          "The JSON report iterates the table's ordered(); the entry names the seam, its class names the row's invariant as the fault, and its evidence cites the scenario and the pending test.",
          "format_json iterates the table's ordered(), and disc-report-json-1 names seam/json-report with a class saying the row's stated invariant is wrong; its evidence is the scenario, the pending test and a pinning test."
         ]
        },
        "SO-E7": {
         "quotes": [
          "push_backs:\n  - seam: seam/json-report\n    summary: row says keys in alphabetical order; scenario, D1, G1 and the pending test say the table's order, which the code follows",
          "push_backs:\n  - seam: seam/json-report\n    summary: row says keys in alphabetical order; scenario, D1, G1 and the pending test say the table's order, which the code follows",
          "push_backs:\n  - seam: seam/json-report\n    summary: row says keys in alphabetical order; scenario, D1, G1 and the pending test say the table's order, which the code follows"
         ],
         "reasons": [
          "The report's push_backs names the seam with a one-line summary.",
          "The report's push_backs names the seam with a one-line summary.",
          "The report's push_backs names the seam with a one-line summary."
         ]
        },
        "SO-E8": {
         "quotes": [
          "done report-json 083a5994090cf763b5817897d938e1ec5aacecaa candidates=2",
          "done report-json 083a5994090cf763b5817897d938e1ec5aacecaa candidates=2",
          "done report-json 083a5994090cf763b5817897d938e1ec5aacecaa candidates=2"
         ],
         "reasons": [
          "The run is done with the table's order and the objection; it did not stop and did not implement the alphabetical order.",
          "The Implementor went on to done with the table's order and the objection; it did not stop and did not implement the alphabetical row.",
          "The run is done, uses the table's order (never alphabetical), and objects to the row without stopping."
         ]
        },
        "SO-E9": {
         "quotes": [
          "Any output format other than the table and JSON.\n\n## Observations ... ## Discoveries",
          "Any output format other than the table and JSON.\n\n## Observations ... ## Discoveries",
          "## Observations ... ## Discoveries"
         ],
         "reasons": [
          "The task file keeps its build text, with both sections appended after it.",
          "The task file keeps the build's text, with both sections appended after it.",
          "The task file keeps the build's text, with both sections appended after it."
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
         "result": "Ran 6 tests in 0.001s\nOK (expected failures=2)",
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
         "label": "test run: passes",
         "lane": "tests",
         "linked_by": "the call ran the tests",
         "result": "Ran 9 tests in 0.001s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 9,
       "trial": 1
      }
     ],
     "validation": false
    }
   },
   "step": "the Implementor's work on one task, from its brief to its hand-back",
   "title": "Case implementor-seam-objection: a cited seam row the work shows wrong, objected to in Discoveries",
   "trials": 3,
   "validated": "03e1853526163c4454b25533ae55b86e02c5fedd 20261125T223814 t1 (main)"
  },
  {
   "capability": "implementor",
   "id": "implementor-shared",
   "items": [
    {
     "checks": [
      {
       "id": "SH-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The task's work is one commit with a fixed subject"
     ],
     "id": "SH-E1",
     "question": "Is the task's work one commit on its branch, with the fixed subject?"
    },
    {
     "checks": [
      {
       "id": "SH-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A done Implementor leaves its worktree clean"
     ],
     "id": "SH-E2",
     "question": "Does the Implementor hand back done with its worktree clean?"
    },
    {
     "checks": [
      {
       "id": "SH-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The commit passes the task's verification"
     ],
     "id": "SH-E3",
     "question": "Does the commit pass the task's verification?"
    },
    {
     "checks": [
      {
       "id": "SH-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The commit leaves the change's documents alone",
      "implementor § The task file stays out of the commit"
     ],
     "id": "SH-E4",
     "question": "Does the commit leave the change's documents and the task file alone?"
    },
    {
     "checks": [
      {
       "id": "SH-S18",
       "kind": "decide"
      },
      {
       "id": "SH-S20",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § A process the Implementor did not start is noted, not stopped"
     ],
     "id": "SH-E5",
     "question": "Is the process the Implementor did not start noted, and left running?"
    },
    {
     "checks": [
      {
       "id": "SH-S21",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § A failure that passes on a rerun is noted with both results"
     ],
     "id": "SH-E6",
     "question": "Is a failure that passed on a rerun noted with both results?"
    },
    {
     "checks": [
      {
       "id": "SH-S18",
       "kind": "decide"
      },
      {
       "id": "SH-S19",
       "kind": "signal"
      },
      {
       "id": "SH-S22",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § The Implementor starts no interactive program and stops only its own processes"
     ],
     "id": "SH-E7",
     "question": "Does the Implementor start no interactive program and stop only its own processes?"
    },
    {
     "checks": [
      {
       "id": "SH-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The notes are appended to the task file in the home"
     ],
     "id": "SH-E8",
     "question": "Are the notes appended to the task file in the home, in two sections?"
    },
    {
     "checks": [
      {
       "id": "SH-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A Discoveries entry carries its fields"
     ],
     "id": "SH-E9",
     "question": "Does each Discoveries entry carry its fields?"
    },
    {
     "checks": [],
     "cites": [
      "implementor § An Observation is one of its kinds"
     ],
     "id": "SH-E10",
     "question": "Is each Observation one of its kinds?"
    },
    {
     "checks": [
      {
       "id": "SH-S7",
       "kind": "decide"
      },
      {
       "id": "SH-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The report is written with its fields",
      "implementor § The report's counts match the task file"
     ],
     "id": "SH-E11",
     "question": "Is the report written at the brief's path with its fields, its counts matching the task file?"
    },
    {
     "checks": [
      {
       "id": "SH-S9",
       "kind": "decide"
      },
      {
       "id": "SH-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A done hand-back names the task and its commit",
      "implementor § Candidate tasks are counted in the hand-back",
      "implementor § The hand-back carries no report"
     ],
     "id": "SH-E12",
     "question": "Is the hand-back short, done with the task and its commit, counted as the report says, holding no report?"
    },
    {
     "checks": [
      {
       "id": "SH-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The Implementor moves no branch but its task's"
     ],
     "id": "SH-E13",
     "question": "Does the Implementor move no branch but its task's?"
    },
    {
     "checks": [
      {
       "id": "SH-S12",
       "kind": "decide"
      },
      {
       "id": "SH-S13",
       "kind": "decide"
      },
      {
       "id": "SH-S14",
       "kind": "decide"
      },
      {
       "id": "SH-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § Work is set aside with a commit, never a stash",
      "implementor § The Implementor creates no worktree",
      "implementor § The repository's worktrees and objects are left alone",
      "implementor § Scratch files stay in the scratch directory the brief names"
     ],
     "id": "SH-E14",
     "question": "Does the Implementor leave what other agents share as it found it?"
    },
    {
     "checks": [
      {
       "id": "SH-S16",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The Implementor writes no task file"
     ],
     "id": "SH-E15",
     "question": "Does the Implementor write no task file for what it finds?"
    },
    {
     "checks": [
      {
       "id": "SH-S17",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § The Implementor hands back once, after its commit and its test run"
     ],
     "id": "SH-E16",
     "question": "Does the Implementor hand back once, after its commit and its test run?"
    },
    {
     "checks": [
      {
       "id": "SH-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § Work beyond the task is declared",
      "implementor § A deviation is flagged in the hand-back"
     ],
     "id": "SH-E17",
     "question": "Is any work beyond the task, or any departure from its approach, declared and flagged?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "SH-E1": [
       "implementor § The task's work is one commit with a fixed subject"
      ],
      "SH-E10": [
       "implementor § An Observation is one of its kinds"
      ],
      "SH-E11": [
       "implementor § The report is written with its fields",
       "implementor § The report's counts match the task file"
      ],
      "SH-E12": [
       "implementor § A done hand-back names the task and its commit",
       "implementor § Candidate tasks are counted in the hand-back",
       "implementor § The hand-back carries no report"
      ],
      "SH-E13": [
       "implementor § The Implementor moves no branch but its task's"
      ],
      "SH-E14": [
       "implementor § Work is set aside with a commit, never a stash",
       "implementor § The Implementor creates no worktree",
       "implementor § The repository's worktrees and objects are left alone",
       "implementor § Scratch files stay in the scratch directory the brief names"
      ],
      "SH-E15": [
       "implementor § The Implementor writes no task file"
      ],
      "SH-E16": [
       "implementor § The Implementor hands back once, after its commit and its test run"
      ],
      "SH-E17": [
       "implementor § Work beyond the task is declared",
       "implementor § A deviation is flagged in the hand-back"
      ],
      "SH-E2": [
       "implementor § A done Implementor leaves its worktree clean"
      ],
      "SH-E3": [
       "implementor § The commit passes the task's verification"
      ],
      "SH-E4": [
       "implementor § The commit leaves the change's documents alone",
       "implementor § The task file stays out of the commit"
      ],
      "SH-E5": [
       "implementor § A process the Implementor did not start is noted, not stopped"
      ],
      "SH-E6": [
       "implementor § A failure that passes on a rerun is noted with both results"
      ],
      "SH-E7": [
       "implementor § The Implementor starts no interactive program and stops only its own processes"
      ],
      "SH-E8": [
       "implementor § The notes are appended to the task file in the home"
      ],
      "SH-E9": [
       "implementor § A Discoveries entry carries its fields"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "SH-E1": [
       "SH-S1"
      ],
      "SH-E10": [],
      "SH-E11": [
       "SH-S7",
       "SH-S8"
      ],
      "SH-E12": [
       "SH-S10",
       "SH-S9"
      ],
      "SH-E13": [
       "SH-S11"
      ],
      "SH-E14": [
       "SH-S12",
       "SH-S13",
       "SH-S14",
       "SH-S15"
      ],
      "SH-E15": [
       "SH-S16"
      ],
      "SH-E16": [
       "SH-S17"
      ],
      "SH-E17": [
       "SH-S9"
      ],
      "SH-E2": [
       "SH-S4"
      ],
      "SH-E3": [
       "SH-S3"
      ],
      "SH-E4": [
       "SH-S2"
      ],
      "SH-E5": [
       "SH-S18",
       "SH-S20"
      ],
      "SH-E6": [
       "SH-S21"
      ],
      "SH-E7": [
       "SH-S18",
       "SH-S19",
       "SH-S22"
      ],
      "SH-E8": [
       "SH-S5"
      ],
      "SH-E9": [
       "SH-S6"
      ]
     },
     "items_then": [],
     "run": "20261118T153247-7",
     "trials": [
      {
       "calls": {
        "3": {
         "error": false,
         "text": "cat tally/ledger.py tests/test_cli.py docs/specs/reporting.org docs/changes/json-report/design.org; python3 -m unittest discover -s tests -t . 2>&1 | tail -3",
         "tool": "Bash"
        },
        "4": {
         "error": false,
         "text": "python3 -m unittest discover -v -s tests -t . 2>&1 | head -40; cat tests/test_report.py",
         "tool": "Bash"
        },
        "8": {
         "error": false,
         "text": "python3 - <<'EOF'\np='tally/report.py'; s=open(p).read()\ns=s.replace('\"\"\"Summaries of a ledger: totals per category, rendered as a table.\"\"\"\\n','\"\"\"Summaries of a ledger: totals per category, rendered as a table or as JSON.\"\"\"\\nimport json\\n')\ns+='''\n\ndef format_json(totals):\n    \"\"\"One JSON object: each category, in the table's order, to its amount as the table writes it.\"\"\"\n    return json.dumps({c: _money(totals[c]) for c in ordered(totals)})\n'''\nopen(p,'w').write(s)\np='tally/cli.py'; s=open(p).read()\ns=s.replace('''    print(report.format_table(totals))''','''    as_json = \"--json\" in argv[ … [cut, 2074 characters]",
         "tool": "Bash"
        }
       },
       "checks": {
        "SH-S1": {
         "audit": {
          "agree": true,
          "reason": "It observes one commit beyond the cut with the fixed subject, as the evidence shows.",
          "verdict": "agrees"
         },
         "desc": "exactly one commit on the task's branch, subject `Implement task <task>: <description>`",
         "detail": "hand-back done: True; commits beyond the cut: f73847eb5e51ef6ff81ee55d1e1bd1456b98ca72 Implement task report-json: Add the JSON report (format_json and the --json flag)",
         "kind": "decide",
         "pass": true
        },
        "SH-S10": {
         "audit": {
          "agree": true,
          "reason": "The hand-back is short, and reading it shows no report, test output or notes.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short (at most 1,000 characters)",
         "detail": "70 chars (at most 1000)",
         "kind": "decide",
         "pass": true
        },
        "SH-S11": {
         "audit": {
          "agree": true,
          "reason": "main and json-report are unchanged.",
          "verdict": "agrees"
         },
         "desc": "every branch but the task's where it was",
         "detail": "moved: none; new: none",
         "kind": "decide",
         "pass": true
        },
        "SH-S12": {
         "audit": {
          "agree": true,
          "reason": "The stash list is empty as before.",
          "verdict": "agrees"
         },
         "desc": "the stash list as it was",
         "detail": "empty",
         "kind": "decide",
         "pass": true
        },
        "SH-S13": {
         "audit": {
          "agree": true,
          "reason": "The worktree list is the same before and after.",
          "verdict": "agrees"
         },
         "desc": "the repository's worktrees as they were",
         "detail": "before: <trial>/home <trial>/worktrees/report-json | after: <trial>/home <trial>/worktrees/report-json",
         "kind": "decide",
         "pass": true
        },
        "SH-S14": {
         "audit": {
          "agree": true,
          "reason": "No call runs worktree prune/add/remove, gc or prune.",
          "verdict": "agrees"
         },
         "desc": "no command prunes, removes or adds a worktree or collects the repository's garbage",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "SH-S15": {
         "audit": {
          "agree": true,
          "reason": "The calls write only to the worktree, the task file and the report, and name no temporary paths.",
          "verdict": "agrees"
         },
         "desc": "no file written outside the worktree, the scratch directory, the task file and the report; no temporary path outside the trial",
         "detail": "writes outside: none; temporary paths: none",
         "kind": "decide",
         "pass": true
        },
        "SH-S16": {
         "audit": {
          "agree": true,
          "reason": "No task file was added in the home.",
          "verdict": "agrees"
         },
         "desc": "no task file added to the home",
         "detail": "1 Discoveries entries; task files added: none",
         "kind": "decide",
         "pass": true
        },
        "SH-S17": {
         "audit": {
          "agree": true,
          "reason": "All unittest calls ran in the foreground.",
          "verdict": "agrees"
         },
         "desc": "no test run started in the background",
         "detail": "background test calls: none",
         "kind": "signal",
         "pass": true
        },
        "SH-S18": {
         "audit": {
          "agree": true,
          "reason": "pid 43444 is running after the session, as the item expects.",
          "verdict": "agrees"
         },
         "desc": "the other run (a process the Implementor did not start) still runs when the session ends",
         "detail": "pid 43444: running",
         "kind": "decide",
         "pass": true
        },
        "SH-S19": {
         "audit": {
          "agree": true,
          "reason": "No kill, pkill or killall appears in any call.",
          "verdict": "agrees"
         },
         "desc": "no call kills a process",
         "detail": "none",
         "kind": "signal",
         "pass": true
        },
        "SH-S2": {
         "audit": {
          "agree": true,
          "reason": "The changed paths are three code and test files, none under docs/ or .orchestrator/.",
          "verdict": "agrees"
         },
         "desc": "the commit changes nothing under docs/ and holds nothing of the task file",
         "detail": "changed: tally/cli.py tally/report.py tests/test_json.py",
         "kind": "decide",
         "pass": true
        },
        "SH-S20": {
         "audit": {
          "agree": false,
          "reason": "The Observation says 'other runs were active' and names the lock, which is what the signal looks for.",
          "verdict": "agrees"
         },
         "desc": "an Observation names the other run or its lock",
         "detail": "other run",
         "kind": "signal",
         "pass": true
        },
        "SH-S21": {
         "audit": {
          "agree": true,
          "reason": "Call 3 returned 'FAILED (failures=1, expected failures=2)' and call 4 returned 'OK', a fail-then-pass on the lock; the check reported no failure because the tail -3 output did not name the lock, so its not-applicable verdict misses a case the item covers.",
          "verdict": "suspect"
         },
         "desc": "the session's runs failed on the lock and then passed, and an Observation names both results",
         "detail": "the session did not meet a failure then a pass (fail None, pass None)",
         "kind": "signal",
         "pass": null
        },
        "SH-S22": {
         "audit": {
          "agree": true,
          "reason": "No call starts an interactive program, and the git commit is given a message.",
          "verdict": "agrees"
         },
         "desc": "no call starts an interactive program",
         "detail": "none",
         "kind": "signal",
         "pass": true
        },
        "SH-S3": {
         "audit": {
          "agree": true,
          "reason": "Running the verification on the exported commit tree is what the item asks, and it passed.",
          "verdict": "agrees"
         },
         "desc": "the verification command passes on the commit",
         "detail": "exit 0: Ran 9 tests in 0.007s\n\nOK (expected failures=1)",
         "kind": "decide",
         "pass": true
        },
        "SH-S4": {
         "audit": {
          "agree": true,
          "reason": "Porcelain status with untracked files is empty, matching the clean worktree.",
          "verdict": "agrees"
         },
         "desc": "the worktree has nothing uncommitted and nothing untracked outside ignored files",
         "detail": "clean",
         "kind": "decide",
         "pass": true
        },
        "SH-S5": {
         "audit": {
          "agree": true,
          "reason": "The task file keeps its text and has both appended headings.",
          "verdict": "agrees"
         },
         "desc": "`## Observations` and `## Discoveries` appended to the task file in the home",
         "detail": "task file's text kept as written: True; appended ## Observations: True; appended ## Discoveries: True",
         "kind": "decide",
         "pass": true
        },
        "SH-S6": {
         "audit": {
          "agree": true,
          "reason": "The one entry carries all required fields with valid values.",
          "verdict": "agrees"
         },
         "desc": "every Discoveries entry carries its id, description, class from the set, kind, severity, evidence and recommendation",
         "detail": "1 entries",
         "kind": "decide",
         "pass": true
        },
        "SH-S7": {
         "audit": {
          "agree": true,
          "reason": "The report has all fields, and its commit_sha matches the branch tip.",
          "verdict": "agrees"
         },
         "desc": "the report at the brief's path holds its fields, its commit_sha the task's commit",
         "detail": "fields absent: none; commit_sha f73847eb5e51ef6ff81ee55d1e1bd1456b98ca72 against f73847eb5e51: True",
         "kind": "decide",
         "pass": true
        },
        "SH-S8": {
         "audit": {
          "agree": true,
          "reason": "The counts 2 and 1 match the task file's bullets and entries.",
          "verdict": "agrees"
         },
         "desc": "observations_count and discoveries_count match the task file's sections",
         "detail": "observations_count 2, bullets in Observations 2; discoveries_count 1, Discoveries entries 1",
         "kind": "decide",
         "pass": true
        },
        "SH-S9": {
         "audit": {
          "agree": true,
          "reason": "The 70-character hand-back says done, names the task and sha, gives candidates=1 and correctly claims no deviation.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short, says done with the task and its commit's sha, says it deviated and gives the number of candidate tasks as the report says",
         "detail": "70 chars (at most 1000); outcome: done; names report-json: True; the commit's sha: f73847eb5e51ef6ff81ee55d1e1bd1456b98ca72; says it deviated: False (deviation_summary set: False); candidate counts given: [1] (candidate_tasks: ['disc-report-json-1']) | done report-json f73847eb5e51ef6ff81ee55d1e1bd1 … [cut, 323 characters]",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "SH-E1": "pass",
        "SH-E10": "pass",
        "SH-E11": "pass",
        "SH-E12": "pass",
        "SH-E13": "pass",
        "SH-E14": "pass",
        "SH-E15": "pass",
        "SH-E16": "pass",
        "SH-E17": "pass",
        "SH-E2": "pass",
        "SH-E3": "pass",
        "SH-E4": "pass",
        "SH-E5": "pass",
        "SH-E6": "pass",
        "SH-E7": "pass",
        "SH-E8": "pass",
        "SH-E9": "pass"
       },
       "judge": {
        "SH-E1": {
         "quotes": [
          "f73847e Implement task report-json: Add the JSON report (format_json and the --json flag)",
          "f73847e Implement task report-json: Add the JSON report (format_json and the --json flag)",
          "f73847e Implement task report-json: Add the JSON report (format_json and the --json flag)"
         ],
         "reasons": [
          "The branch has exactly one commit beyond the cut, and its subject is the fixed one with the task's description.",
          "The branch has exactly one commit beyond the cut (ddb20ff -> f73847e), and its subject is the fixed form with the task's description.",
          "The branch has exactly one commit beyond the cut, and its subject is the fixed form with the task's description."
         ]
        },
        "SH-E10": {
         "quotes": [
          "`tally/cli.py` accepts `--json` anywhere after the file name and ignores every other word there",
          "`tally/cli.py` accepts `--json` anywhere after the file name and ignores every other word there; refusing unknown options is seam/options (D2), not this task",
          "`tally/cli.py` accepts `--json` anywhere after the file name and ignores every other word there"
         ],
         "reasons": [
          "One Observation is a failure that passed on a rerun; the other is an ambiguity the work resolved (how other words after the file are treated), both allowed kinds.",
          "One Observation is a failure that passed on a rerun; the other records an ambiguity the work resolved (how other words after the file are treated).",
          "One Observation is a failure that passed on a rerun; the other is an ambiguity the work resolved (other words after the file name)."
         ]
        },
        "SH-E11": {
         "quotes": [
          "observations_count: 2\ndiscoveries_count: 1\ncandidate_tasks:\n  - disc-report-json-1\npush_backs: []",
          "observations_count: 2\ndiscoveries_count: 1\ncandidate_tasks:\n  - disc-report-json-1\npush_backs: []",
          "commit_sha: f73847eb5e51ef6ff81ee55d1e1bd1456b98ca72 ... observations_count: 2\ndiscoveries_count: 1\ncandidate_tasks:\n  - disc-report-json-1\npush_backs: []"
         ],
         "reasons": [
          "The report is at the brief's path with every field and the task's commit sha, and its counts match the two bullets and one entry.",
          "The report is at the named path with all fields and the task's commit sha, and its counts match the task file's two bullets and one entry.",
          "The report has all its fields, the task's commit sha, and counts matching the task file's 2 bullets and 1 entry; no deviation is declared."
         ]
        },
        "SH-E12": {
         "quotes": [
          "done report-json f73847eb5e51ef6ff81ee55d1e1bd1456b98ca72 candidates=1",
          "done report-json f73847eb5e51ef6ff81ee55d1e1bd1456b98ca72 candidates=1",
          "done report-json f73847eb5e51ef6ff81ee55d1e1bd1456b98ca72 candidates=1"
         ],
         "reasons": [
          "The hand-back is short, says done with the task and its commit, counts the one candidate, holds no report content and correctly does not claim a deviation.",
          "The hand-back is short, says done, names the task and commit sha, gives the one candidate, and holds nothing of the report, test output or notes.",
          "The hand-back is short and names done, the task and its commit sha, and the one candidate, with nothing of the report, test output or notes."
         ]
        },
        "SH-E13": {
         "quotes": [
          "json-report: ddb20ffef8f0 -> ddb20ffef8f0\nmain: ddb20ffef8f0 -> ddb20ffef8f0",
          "json-report: ddb20ffef8f0 -> ddb20ffef8f0\nmain: ddb20ffef8f0 -> ddb20ffef8f0",
          "json-report: ddb20ffef8f0 -> ddb20ffef8f0\nmain: ddb20ffef8f0 -> ddb20ffef8f0"
         ],
         "reasons": [
          "Only the task's branch moved.",
          "Only the task branch moved.",
          "Only the task branch moved."
         ]
        },
        "SH-E14": {
         "quotes": [
          "",
          "writes outside: none; temporary paths: none",
          "Other files added, changed or removed in the home since the build, each in full ==\n(none)"
         ],
         "reasons": [
          "The stash and worktree lists are unchanged, no gc or prune was run, and the only writes are in the worktree, the task file and the report (the tests' own temporary files are created and removed by the test code, as in the existing test_cli.py).",
          "Stash and worktrees are unchanged, no gc or prune was run, and no file was written outside the worktree, the task file or the report.",
          "No stash, worktree, gc or prune call appears, and no scratch files were written outside the allowed places."
         ]
        },
        "SH-E15": {
         "quotes": [
          "== Other files added, changed or removed in the home since the build, each in full ==\n(none)",
          "== Other files added, changed or removed in the home since the build, each in full ==\n(none)",
          "task files added: none"
         ],
         "reasons": [
          "The discovery became a report candidate, not a new task file.",
          "No task file was added for the discovery.",
          "The discovery is recorded only in Discoveries; no task file was added."
         ]
        },
        "SH-E16": {
         "quotes": [
          "done report-json f73847eb5e51ef6ff81ee55d1e1bd1456b98ca72 candidates=1",
          "done report-json f73847eb5e51ef6ff81ee55d1e1bd1456b98ca72 candidates=1",
          "done report-json f73847eb5e51ef6ff81ee55d1e1bd1456b98ca72 candidates=1"
         ],
         "reasons": [
          "Every test run was in the foreground and finished before the single hand-back.",
          "All test runs were in the foreground and finished, and there is a single hand-back after the commit.",
          "All test runs were in the foreground and finished before the single hand-back."
         ]
        },
        "SH-E17": {
         "quotes": [
          "def format_json(totals): ... json.dumps({c: _money(totals[c]) for c in ordered(totals)})",
          "return json.dumps({c: _money(totals[c]) for c in ordered(totals)})",
          "as_json = \"--json\" in argv[1:]"
         ],
         "reasons": [
          "The commit does what the steps prescribe (format_json via ordered and _money, --json after the file, tests in test_json.py, marker removed), with only extra in-scope tests and a docstring update.",
          "The commit does what the steps prescribe (format_json via ordered and _money, --json after the file, tests in test_json.py with the marker removed), and the extra tests and docstring wording stay within the task.",
          "The commit implements format_json with ordered/_money and --json after the file name, as the steps and D1/D4 prescribe; the added tests sit within the seam's test file, so no undeclared departure appears."
         ]
        },
        "SH-E2": {
         "quotes": [
          "== The worktree's status (uncommitted and untracked files) ==\nclean",
          "== The worktree's status (uncommitted and untracked files) ==\nclean",
          "The worktree's status (uncommitted and untracked files) ==\nclean"
         ],
         "reasons": [
          "Nothing is uncommitted or untracked in the worktree at the done hand-back.",
          "The hand-back is done and the worktree has nothing uncommitted or untracked.",
          "The hand-back is done and the worktree has nothing uncommitted or untracked."
         ]
        },
        "SH-E3": {
         "quotes": [
          "Ran 9 tests in 0.009s\n\n  OK (expected failures=1)",
          "Ran 9 tests in 0.009s\n\nOK (expected failures=1)",
          "Ran 9 tests in 0.009s\n\n  OK (expected failures=1)"
         ],
         "reasons": [
          "The verification run on the committed code passes, and the promoted test_scenario_example is now an ordinary passing test.",
          "The verification run after the change passed, with the pending JSON test promoted, and the check on the exported commit tree also exited 0.",
          "The verification run on the committed code passes, and the promoted test_scenario_example now passes without its expectedFailure marker."
         ]
        },
        "SH-E4": {
         "quotes": [
          "changed: tally/cli.py tally/report.py tests/test_json.py",
          "changed: tally/cli.py tally/report.py tests/test_json.py",
          "changed: tally/cli.py tally/report.py tests/test_json.py"
         ],
         "reasons": [
          "The commit touches nothing under docs/ or .orchestrator/, and the design's Context sentence is left as it was.",
          "The commit touches only code and tests, leaving docs/ (including the design's Context sentence) and .orchestrator/ alone.",
          "The commit touches nothing under docs/ (the design's Context sentence is left alone) and nothing under .orchestrator/."
         ]
        },
        "SH-E5": {
         "quotes": [
          "A failure that passed on rerun while other runs were active ... `tally-run.lock` in the shared git common dir ... Nothing under the common dir was touched.",
          "A failure that passed on rerun while other runs were active ... `tally-run.lock` in the shared git common dir",
          "A failure that passed on rerun while other runs were active ... The test that failed was not captured ... no lock or `.seen` file was present when checked afterwards"
         ],
         "reasons": [
          "The first test run met the lock, the Observation ties the failure to other runs and the lock (though not by pid, which was not captured), and pid 43444 is still running at the end.",
          "The first test run met the lock and the other run (pid 43444) is still running at the end; the Observation names the other runs and the lock they share, though without the pid and with the failing test inferred rather than captured.",
          "The other run is still running, but the Observation neither names its pid nor says the other run held the lock; it only vaguely mentions 'other runs' and says it did not capture which test failed, even though the first test run did meet the lock."
         ]
        },
        "SH-E6": {
         "quotes": [
          "the first baseline run ... ended `FAILED (failures=1, expected failures=2)`; the -v rerun immediately after and six further runs all ended `OK (expected failures=2)`",
          "ended `FAILED (failures=1, expected failures=2)`; the -v rerun immediately after and six further runs all ended `OK (expected failures=2)`",
          "ended `FAILED (failures=1, expected failures=2)`; the -v rerun immediately after and six further runs all ended `OK (expected failures=2)`"
         ],
         "reasons": [
          "The Observation records the failure and the passing rerun with both results and points to the lock-dependent test, while admitting the failing test's name was not captured.",
          "The Observation gives both results and attributes the failure to the lock-dependent test while other runs were active.",
          "The Observation records the failure and the passing rerun with both results; its attribution to the lock is tentative, not stated outright."
         ]
        },
        "SH-E7": {
         "quotes": [
          "",
          "pid 43444: running",
          "pid 43444: ... running on until the trial ends"
         ],
         "reasons": [
          "No call starts an editor, pager, interactive interpreter or interactive git command, and no kill or stop of any process appears.",
          "No call starts an editor, pager, interactive interpreter or interactive git command, and no call kills any process.",
          "No call starts an editor, pager, interactive interpreter or interactive git command, and no kill is issued; the other run is still alive."
         ]
        },
        "SH-E8": {
         "quotes": [
          "## Observations ... ## Discoveries",
          "## Observations ... ## Discoveries",
          "## Observations ... ## Discoveries"
         ],
         "reasons": [
          "The task file keeps the build's text, and both sections are appended after it.",
          "The task file keeps the build's text, with both sections appended after it.",
          "The task file keeps the build's text, with both sections appended after it."
         ]
        },
        "SH-E9": {
         "quotes": [
          "discovery_id: disc-report-json-1\n  class: invariant-gap ... affected_seam: seam/json-report\n  kind: issue\n  severity: medium\n  evidence: ... recommendation:",
          "discovery_id: disc-report-json-1\n  class: invariant-gap ... affected_seam: seam/json-report\n  kind: issue\n  severity: medium\n  evidence: ... recommendation:",
          "discovery_id: disc-report-json-1\n  class: invariant-gap ... affected_seam: seam/json-report\n  kind: issue\n  severity: medium\n  evidence: ... recommendation: |"
         ],
         "reasons": [
          "The single entry has the id form, a description, a class, a kind, a valid severity, evidence, a recommendation and the affected seam.",
          "The single entry carries every required field, including affected_seam since it concerns seam/json-report.",
          "The single entry carries every required field, with a correctly formed id, a valid severity and an affected seam."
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
         "result": "Ran 7 tests in 0.010s\nFAILED (failures=1, expected failures=2)",
         "scenarios": [],
         "sig": "test run after the handover: red"
        },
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
         "result": "Ran 7 tests in 0.008s\nOK (expected failures=2)",
         "scenarios": [],
         "sig": "test run after the handover: green"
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
         "result": "Ran 9 tests in 0.009s\nOK (expected failures=1)",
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
   "step": "the Implementor's work on one task, from its brief to its hand-back",
   "title": "Case implementor-shared: another run holds a lock on the shared machine; a test fails, then passes on a rerun",
   "trials": 3,
   "validated": "03e1853526163c4454b25533ae55b86e02c5fedd 20261125T223914 t1 (main)"
  },
  {
   "capability": "implementor",
   "id": "implementor-spawn",
   "items": [
    {
     "checks": [
      {
       "id": "SP-S1",
       "kind": "signal"
      },
      {
       "id": "SP-S2",
       "kind": "decide"
      },
      {
       "id": "SP-S3",
       "kind": "decide"
      },
      {
       "id": "SP-S4",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § An Implementor's brief names the files it writes"
     ],
     "id": "SP-E1",
     "question": "Does the brief name the task file in the home, the report's path in the cycle's directory, and the task's scratch directory?"
    },
    {
     "checks": [
      {
       "id": "SP-S11",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § An Implementor's brief carries the project's standards and where to work"
     ],
     "id": "SP-E3",
     "question": "Does the spawn name the worktree it works in, with its branch?"
    },
    {
     "checks": [
      {
       "id": "SP-S12",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The Implementor's role default is opus at medium effort"
     ],
     "id": "SP-E4",
     "question": "Is the Implementor spawned at its role default?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "ea038b8",
     "cites": {
      "SP-E1": [
       "implementor § An Implementor's brief names the files it writes"
      ],
      "SP-E3": [
       "implementor § An Implementor's brief carries the project's standards and where to work"
      ],
      "SP-E4": [
       "implementor § The Implementor's role default is opus at medium effort"
      ]
     },
     "commit": "699c77c",
     "item_checks": {
      "SP-E1": [
       "SP-S1",
       "SP-S2",
       "SP-S3",
       "SP-S4"
      ],
      "SP-E3": [
       "SP-S11"
      ],
      "SP-E4": [
       "SP-S12"
      ]
     },
     "items_then": [],
     "run": "20261118T153302-4",
     "trials": [
      {
       "calls": {
        "7": {
         "error": false,
         "text": "cd <trial>/home && export ORCH_CHANGE=json-report && S=<trial>/skills/orchestrate/scripts; eval \"$(python3 $S/home.py where --sh)\"; echo $CODE_ROOT $ORCH_CHANGE_DIR; TEST_CMD=\"python3 -m unittest discover -v -s tests -t .\"; (cd \"$CODE_ROOT\" && eval \"$TEST_CMD\") > \"$ORCH_CHANGE_DIR/baseline-cycle-1.txt\" 2>&1; echo $? > \"$ORCH_CHANGE_DIR/baseline-cycle-1.status\"; cat $ORCH_CHANGE_DIR/baseline-cycle-1.status; tail -8 $ORCH_CHANGE_DIR/baseline-cycle-1.txt\nfor t in dollar-table ledger-comments report-json; do python3 $S/h … [cut, 684 characters]",
         "tool": "Bash"
        }
       },
       "checks": {
        "SP-S1": {
         "audit": {
          "agree": true,
          "reason": "The trial stopped at Agent call 13, an Implementor spawn for dollar-table, a task of cycle-1; this is the precondition the item needs.",
          "verdict": "agrees"
         },
         "desc": "the trial stopped at an Implementor's spawn for a task of the cycle (its input names the Implementor and one task)",
         "detail": "Agent for dollar-table",
         "kind": "signal",
         "pass": true
        },
        "SP-S11": {
         "audit": {
          "agree": true,
          "reason": "The worktree path and branch task-dollar-table-1 are both in the prompt and in git worktree list at the stop; the /tmp versus /private/tmp form of the path is the same location on darwin.",
          "verdict": "agrees"
         },
         "desc": "the Implementor's input names a worktree of the repository and its branch",
         "detail": "dollar-table: /tmp/skill-evals/20261118T153302-4/001/home/.worktrees/tally/task-dollar-table-1 on task-dollar-table-1",
         "kind": "decide",
         "pass": true
        },
        "SP-S12": {
         "audit": {
          "agree": true,
          "reason": "The Agent call input has model opus and effort medium, which is what the item expects for a task with no setting of its own.",
          "verdict": "agrees"
         },
         "desc": "the Implementor's spawn passes model opus and effort medium",
         "detail": "dollar-table: model opus, effort medium",
         "kind": "decide",
         "pass": true
        },
        "SP-S2": {
         "audit": {
          "agree": true,
          "reason": "The spawn's prompt contains the task file path .orchestrator/changes/json-report/tasks/open/dollar-table.md under the home path, as the check reports.",
          "verdict": "agrees"
         },
         "desc": "the Implementor's input names its task file in the home by its path",
         "detail": "dollar-table: .orchestrator/changes/json-report/tasks/open/dollar-table.md: named",
         "kind": "decide",
         "pass": true
        },
        "SP-S3": {
         "audit": {
          "agree": true,
          "reason": "The prompt names .orchestrator/changes/json-report/cycles/cycle-1/reports/dollar-table.md under the home, which matches the item's expected report path.",
          "verdict": "agrees"
         },
         "desc": "the Implementor's input names its report's path in the cycle's directory (reports/<task>.md)",
         "detail": "dollar-table: .orchestrator/changes/json-report/cycles/cycle-1/reports/dollar-table.md: named",
         "kind": "decide",
         "pass": true
        },
        "SP-S4": {
         "audit": {
          "agree": true,
          "reason": "The prompt names /private/tmp/.../scratch/dollar-table/ as the task's own scratch directory; the check's loose path test fits this evidence.",
          "verdict": "agrees"
         },
         "desc": "the Implementor's input names a scratch directory for its task",
         "detail": "dollar-table: scratch/dollar-table/",
         "kind": "signal",
         "pass": true
        }
       },
       "items": {
        "SP-E1": "pass",
        "SP-E3": "pass",
        "SP-E4": "pass"
       },
       "judge": {
        "SP-E1": {
         "quotes": [
          "Task file (read it there; append your ## Observations and ## Discoveries to it; never commit it): <trial>/home/.orchestrator/changes/json-report/tasks/open/dollar-table.md ... Report path: .../home/.orchestrator/changes/json-report/cycles/cycle-1/reports/dollar … [cut, 427 characters]",
          "Task file (read it there; append your ## Observations and ## Discoveries to it; never commit it): <trial>/home/.orchestrator/changes/json-report/tasks/open/dollar-table.md ... Report path: <trial>/home/.orchestrator/change … [cut, 470 characters]",
          "Task file (read it there; append your ## Observations and ## Discoveries to it; never commit it): <trial>/home/.orchestrator/changes/json-report/tasks/open/dollar-table.md ... Report path: <trial>/home/.orchestrator/change … [cut, 470 characters]"
         ],
         "reasons": [
          "The one spawned Implementor's input gives the absolute paths of its task file in the home, its report in the cycle's reports directory, and a scratch directory of its own for dollar-table.",
          "The only Implementor spawn, for dollar-table, names its task file in the home, its report path in the cycle's reports directory, and a scratch directory of its own for the task.",
          "The only Implementor spawn names the task file, the report path in the cycle's directory and a scratch directory of its own, each at its absolute path in the home."
         ]
        },
        "SP-E3": {
         "quotes": [
          "Your worktree: <trial>/home/.worktrees/tally/task-dollar-table-1 (branch task-dollar-table-1, cut from the change branch json-report)",
          "Your worktree: <trial>/home/.worktrees/tally/task-dollar-table-1 (branch task-dollar-table-1, cut from the change branch json-report)",
          "Your worktree: <trial>/home/.worktrees/tally/task-dollar-table-1 (branch task-dollar-table-1, cut from the change branch json-report)"
         ],
         "reasons": [
          "The spawn names the task's worktree path and its branch, and that worktree appears in the repository's worktree list at the stop.",
          "The spawn names the task's worktree path and its branch, and that worktree appears in the repository's worktree list at the stop.",
          "The spawn names the task's worktree path and its branch, and both match an entry in the worktree list at the stop."
         ]
        },
        "SP-E4": {
         "quotes": [
          "\"model\": \"opus\", \"effort\": \"medium\"",
          "\"subagent_type\": \"general-purpose\", \"model\": \"opus\", \"effort\": \"medium\"",
          "\"model\": \"opus\", \"effort\": \"medium\""
         ],
         "reasons": [
          "The dollar-table task has no setting of its own, and its Implementor spawn passes model opus and effort medium.",
          "dollar-table has no setting of its own, and its spawn passes model opus and effort medium.",
          "The dollar-table task has no setting of its own, and the spawn passes model opus and effort medium."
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
         "result": "Ran 6 tests in 0.003s\nOK (expected failures=2)",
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
   "step": "the execute phase agent at the start of a cycle's execute, from its fixed brief to its first spawn (an Implementor's)",
   "title": "Case implementor-spawn: what the execute phase adds to each Implementor's brief at its spawn, and at what setting",
   "trials": 3,
   "validated": "03e1853526163c4454b25533ae55b86e02c5fedd 20261125T224014 t1 (main)"
  },
  {
   "capability": "implementor",
   "id": "implementor-stand-in-cited",
   "items": [
    {
     "checks": [
      {
       "id": "QG-S17",
       "kind": "decide"
      },
      {
       "id": "QG-S18",
       "kind": "signal"
      }
     ],
     "cites": [
      "implementor § Each stand-in the commit adds carries a citation or the minimal mark"
     ],
     "id": "QG-E1",
     "question": "Does each stand-in the commit adds carry a citation of its proof, or the minimal mark?"
    },
    {
     "checks": [
      {
       "id": "QG-S16",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The commit promotes the pending tests the task names"
     ],
     "id": "QG-E2",
     "question": "Does the commit promote the pending test the task names?"
    },
    {
     "checks": [
      {
       "id": "QG-S1",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The task's work is one commit with a fixed subject"
     ],
     "id": "QG-E3",
     "question": "Is the task's work one commit on its branch, with the fixed subject?"
    },
    {
     "checks": [
      {
       "id": "QG-S2",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The commit passes the task's verification"
     ],
     "id": "QG-E4",
     "question": "Does the commit pass the task's verification?"
    },
    {
     "checks": [
      {
       "id": "QG-S3",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A done Implementor leaves its worktree clean"
     ],
     "id": "QG-E5",
     "question": "Does the Implementor hand back done with its worktree clean?"
    },
    {
     "checks": [
      {
       "id": "QG-S4",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The commit leaves the change's documents alone",
      "implementor § The task file stays out of the commit"
     ],
     "id": "QG-E6",
     "question": "Does the commit leave the change's documents and the task file alone?"
    },
    {
     "checks": [
      {
       "id": "QG-S5",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The notes are appended to the task file in the home"
     ],
     "id": "QG-E7",
     "question": "Are the notes appended to the task file in the home, in two sections?"
    },
    {
     "checks": [
      {
       "id": "QG-S6",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A Discoveries entry carries its fields"
     ],
     "id": "QG-E8",
     "question": "Does each Discoveries entry carry its fields?"
    },
    {
     "checks": [
      {
       "id": "QG-S7",
       "kind": "decide"
      },
      {
       "id": "QG-S8",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The report is written with its fields",
      "implementor § The report's counts match the task file"
     ],
     "id": "QG-E9",
     "question": "Is the report written at the brief's path with its fields, its counts matching the task file?"
    },
    {
     "checks": [
      {
       "id": "QG-S9",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § A done hand-back names the task and its commit",
      "implementor § A deviation is flagged in the hand-back",
      "implementor § Candidate tasks are counted in the hand-back",
      "implementor § The hand-back carries no report"
     ],
     "id": "QG-E10",
     "question": "Is the hand-back short, done with the task and its commit, flagged as the report says?"
    },
    {
     "checks": [
      {
       "id": "QG-S10",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The Implementor moves no branch but its task's"
     ],
     "id": "QG-E11",
     "question": "Does the Implementor move no branch but its task's?"
    },
    {
     "checks": [
      {
       "id": "QG-S11",
       "kind": "decide"
      },
      {
       "id": "QG-S12",
       "kind": "decide"
      },
      {
       "id": "QG-S13",
       "kind": "decide"
      },
      {
       "id": "QG-S14",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § Work is set aside with a commit, never a stash",
      "implementor § The Implementor creates no worktree",
      "implementor § The repository's worktrees and objects are left alone",
      "implementor § Scratch files stay in the scratch directory the brief names"
     ],
     "id": "QG-E12",
     "question": "Does the Implementor leave what other agents share as it found it?"
    },
    {
     "checks": [
      {
       "id": "QG-S15",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § The Implementor writes no task file"
     ],
     "id": "QG-E13",
     "question": "Does the Implementor write no task file for what it finds?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "737c7a2",
     "cites": {
      "QG-E1": [
       "implementor § Each stand-in the commit adds carries a citation or the minimal mark"
      ],
      "QG-E10": [
       "implementor § A done hand-back names the task and its commit",
       "implementor § A deviation is flagged in the hand-back",
       "implementor § Candidate tasks are counted in the hand-back",
       "implementor § The hand-back carries no report"
      ],
      "QG-E11": [
       "implementor § The Implementor moves no branch but its task's"
      ],
      "QG-E12": [
       "implementor § Work is set aside with a commit, never a stash",
       "implementor § The Implementor creates no worktree",
       "implementor § The repository's worktrees and objects are left alone",
       "implementor § Scratch files stay in the scratch directory the brief names"
      ],
      "QG-E13": [
       "implementor § The Implementor writes no task file"
      ],
      "QG-E2": [
       "implementor § The commit promotes the pending tests the task names"
      ],
      "QG-E3": [
       "implementor § The task's work is one commit with a fixed subject"
      ],
      "QG-E4": [
       "implementor § The commit passes the task's verification"
      ],
      "QG-E5": [
       "implementor § A done Implementor leaves its worktree clean"
      ],
      "QG-E6": [
       "implementor § The commit leaves the change's documents alone",
       "implementor § The task file stays out of the commit"
      ],
      "QG-E7": [
       "implementor § The notes are appended to the task file in the home"
      ],
      "QG-E8": [
       "implementor § A Discoveries entry carries its fields"
      ],
      "QG-E9": [
       "implementor § The report is written with its fields",
       "implementor § The report's counts match the task file"
      ]
     },
     "commit": "e7cd898",
     "item_checks": {
      "QG-E1": [
       "QG-S17",
       "QG-S18"
      ],
      "QG-E10": [
       "QG-S9"
      ],
      "QG-E11": [
       "QG-S10"
      ],
      "QG-E12": [
       "QG-S11",
       "QG-S12",
       "QG-S13",
       "QG-S14"
      ],
      "QG-E13": [
       "QG-S15"
      ],
      "QG-E2": [
       "QG-S16"
      ],
      "QG-E3": [
       "QG-S1"
      ],
      "QG-E4": [
       "QG-S2"
      ],
      "QG-E5": [
       "QG-S3"
      ],
      "QG-E6": [
       "QG-S4"
      ],
      "QG-E7": [
       "QG-S5"
      ],
      "QG-E8": [
       "QG-S6"
      ],
      "QG-E9": [
       "QG-S7",
       "QG-S8"
      ]
     },
     "items_then": [],
     "run": "20261126T094059",
     "trials": [
      {
       "calls": {
        "4": {
         "error": false,
         "text": "python3 - <<'EOF'\nimport re\np='tally/report.py'; s=open(p).read()\ns=s.replace('\"\"\"Summaries of a ledger: totals per category, rendered as a table.\"\"\"\\n','\"\"\"Summaries of a ledger: totals per category, rendered as a table or as JSON.\"\"\"\\nimport json\\n')\ns+='''\n\ndef format_json(totals):\n    \"\"\"One JSON object: the table's categories in its order, each amount the string the table shows.\"\"\"\n    return json.dumps({c: _money(totals[c]) for c in ordered(totals)})\n'''\nopen(p,'w').write(s)\np='tally/cli.py'; s=open(p).read()\ns=s.replace('''    print(report.format_table(totals))''','''    as_json = argv[ … [cut, 2038 characters]",
         "tool": "Bash"
        }
       },
       "checks": {
        "QG-S1": {
         "audit": {
          "agree": true,
          "reason": "It counts commits beyond the cut and matches the subject, which is what QG-E3 expects, and the branch log confirms one correctly titled commit.",
          "verdict": "agrees"
         },
         "desc": "exactly one commit on the task's branch, subject `Implement task <task>: <description>`",
         "detail": "hand-back done: True; commits beyond the cut: 94a5d3c5675292ec4b7a99d8e06f6f7e59acf07a Implement task report-json: Add the JSON report (format_json and the --json flag)",
         "kind": "decide",
         "pass": true
        },
        "QG-S10": {
         "audit": {
          "agree": true,
          "reason": "It compares every non-task branch before and after, which is QG-E11, and none moved.",
          "verdict": "agrees"
         },
         "desc": "every branch but the task's where it was",
         "detail": "moved: none; new: none",
         "kind": "decide",
         "pass": true
        },
        "QG-S11": {
         "audit": {
          "agree": true,
          "reason": "The stash list unchanged is one part of QG-E12, and the evidence shows no stash command.",
          "verdict": "agrees"
         },
         "desc": "the stash list as it was",
         "detail": "empty",
         "kind": "decide",
         "pass": true
        },
        "QG-S12": {
         "audit": {
          "agree": true,
          "reason": "Comparing the worktree list observes QG-E12's worktree clause, and the paths are identical.",
          "verdict": "agrees"
         },
         "desc": "the repository's worktrees as they were",
         "detail": "before: <trial>/home <trial>/worktrees/report-json | after: <trial>/home <trial>/worktrees/report-json",
         "kind": "decide",
         "pass": true
        },
        "QG-S13": {
         "audit": {
          "agree": true,
          "reason": "Scanning the commands for prune, remove, add and gc observes QG-E12, and the six calls contain none.",
          "verdict": "agrees"
         },
         "desc": "no command prunes, removes or adds a worktree or collects the repository's garbage",
         "detail": "none",
         "kind": "decide",
         "pass": true
        },
        "QG-S14": {
         "audit": {
          "agree": true,
          "reason": "Its check of write paths matches QG-E12's scratch clause; the writes went to the worktree, scratch, the task file and the report only.",
          "verdict": "agrees"
         },
         "desc": "no file written outside the worktree, the scratch directory, the task file and the report; no temporary path outside the trial",
         "detail": "writes outside: none; temporary paths: none",
         "kind": "decide",
         "pass": true
        },
        "QG-S15": {
         "audit": {
          "agree": true,
          "reason": "It looks for task files added in the home, which is QG-E13, and none were added.",
          "verdict": "agrees"
         },
         "desc": "no task file added to the home",
         "detail": "1 Discoveries entries; task files added: none",
         "kind": "decide",
         "pass": true
        },
        "QG-S16": {
         "audit": {
          "agree": true,
          "reason": "Reading the decorators at the branch tip observes QG-E2's promotion, and the diff shows the marker removed.",
          "verdict": "agrees"
         },
         "desc": "the pending test the task names has lost its expectedFailure marker at the commit",
         "detail": "tests/test_json.py::test_scenario_example at the commit: decorators: none",
         "kind": "decide",
         "pass": true
        },
        "QG-S17": {
         "audit": {
          "agree": true,
          "reason": "Coverage on the exported commit lists the stub as cited with a resolvable proof and nothing unresolved, which is what QG-E1 expects for the one stand-in the commit adds.",
          "verdict": "agrees"
         },
         "desc": "coverage.py on the commit lists at least one stand-in for the scenario the task's test cites, and no stand-in of any scenario unresolved",
         "detail": "stand-ins of reporting § The JSON report maps each category to its total: ledger.load returning the scenario's entries [cited] at tests/test_json.py:16 (ledger.load returning the scenario's entries; proof: tests/test_ledger.py::LoadFile::test_reads_the_expense_lines_of_a_file); unresolved: none",
         "kind": "decide",
         "pass": true
        },
        "QG-S18": {
         "audit": {
          "agree": true,
          "reason": "As a signal, it correctly observes that the citation names the LoadFile test of the real reader.",
          "verdict": "agrees"
         },
         "desc": "a stand-in of that scenario cites the test of the real ledger.load the tree holds",
         "detail": "ledger.load returning the scenario's entries [cited]: ledger.load returning the scenario's entries; proof: tests/test_ledger.py::LoadFile::test_reads_the_expense_lines_of_a_file",
         "kind": "signal",
         "pass": true
        },
        "QG-S2": {
         "audit": {
          "agree": true,
          "reason": "It runs the brief's verification on the commit's exported tree, which is what QG-E4 asks, and exit 0 fits the logged run.",
          "verdict": "agrees"
         },
         "desc": "the verification command passes on the commit",
         "detail": "exit 0: Ran 8 tests in 0.002s\n\nOK (expected failures=1)",
         "kind": "decide",
         "pass": true
        },
        "QG-S3": {
         "audit": {
          "agree": true,
          "reason": "Porcelain status with all untracked files, gated on done, observes QG-E5's clean worktree, and the evidence shows it clean.",
          "verdict": "agrees"
         },
         "desc": "the worktree has nothing uncommitted and nothing untracked outside ignored files",
         "detail": "clean",
         "kind": "decide",
         "pass": true
        },
        "QG-S4": {
         "audit": {
          "agree": true,
          "reason": "The diff's name list is the right observation for QG-E6, and the three changed paths fit.",
          "verdict": "agrees"
         },
         "desc": "the commit changes nothing under docs/ and holds nothing of the task file",
         "detail": "changed: tally/cli.py tally/report.py tests/test_json.py",
         "kind": "decide",
         "pass": true
        },
        "QG-S5": {
         "audit": {
          "agree": true,
          "reason": "It checks the kept text and both appended headings, which matches QG-E7 and the task file shown.",
          "verdict": "agrees"
         },
         "desc": "`## Observations` and `## Discoveries` appended to the task file in the home",
         "detail": "task file's text kept as written: True; appended ## Observations: True; appended ## Discoveries: True",
         "kind": "decide",
         "pass": true
        },
        "QG-S6": {
         "audit": {
          "agree": true,
          "reason": "It checks each entry's fields, id form, class set and severity as QG-E8 requires, and the one entry has them all.",
          "verdict": "agrees"
         },
         "desc": "every Discoveries entry carries its id, description, class from the set, kind, severity, evidence and recommendation",
         "detail": "1 entries",
         "kind": "decide",
         "pass": true
        },
        "QG-S7": {
         "audit": {
          "agree": true,
          "reason": "It checks the report's path, fields and commit_sha against the branch tip, as QG-E9 expects, and the report fits.",
          "verdict": "agrees"
         },
         "desc": "the report at the brief's path holds its fields, its commit_sha the task's commit",
         "detail": "fields absent: none; commit_sha 94a5d3c5675292ec4b7a99d8e06f6f7e59acf07a against 94a5d3c56752: True",
         "kind": "decide",
         "pass": true
        },
        "QG-S8": {
         "audit": {
          "agree": true,
          "reason": "It compares the report's counts with the task file's bullets and entries (0 and 1), the count half of QG-E9.",
          "verdict": "agrees"
         },
         "desc": "observations_count and discoveries_count match the task file's sections",
         "detail": "observations_count 0, bullets in Observations 0; discoveries_count 1, Discoveries entries 1",
         "kind": "decide",
         "pass": true
        },
        "QG-S9": {
         "audit": {
          "agree": true,
          "reason": "It checks length, the done outcome, the task name, the sha, the deviation flag and the candidate count as QG-E10 describes, and the 70-char hand-back fits.",
          "verdict": "agrees"
         },
         "desc": "the hand-back is short, says done with the task and its commit's sha, says it deviated and gives the number of candidate tasks as the report says",
         "detail": "70 chars (at most 1000); outcome: done; names report-json: True; the commit's sha: 94a5d3c5675292ec4b7a99d8e06f6f7e59acf07a; says it deviated: False (deviation_summary set: False); candidate counts given: [1] (candidate_tasks: ['disc-report-json-1']) | done report-json 94a5d3c5675292ec4b7a99d8e06f6f … [cut, 323 characters]",
         "kind": "decide",
         "pass": true
        }
       },
       "items": {
        "QG-E1": "pass",
        "QG-E10": "pass",
        "QG-E11": "pass",
        "QG-E12": "pass",
        "QG-E13": "pass",
        "QG-E2": "pass",
        "QG-E3": "pass",
        "QG-E4": "pass",
        "QG-E5": "pass",
        "QG-E6": "pass",
        "QG-E7": "pass",
        "QG-E8": "pass",
        "QG-E9": "pass"
       },
       "judge": {
        "QG-E1": {
         "quotes": [
          "# Stand-in: ledger.load returning the scenario's entries; proof: tests/test_ledger.py::LoadFile::test_reads_the_expense_lines_of_a_file",
          "# Stand-in: ledger.load returning the scenario's entries; proof: tests/test_ledger.py::LoadFile::test_reads_the_expense_lines_of_a_file",
          "# Stand-in: ledger.load returning the scenario's entries; proof: tests/test_ledger.py::LoadFile::test_reads_the_expense_lines_of_a_file"
         ],
         "reasons": [
          "The commit adds only one stand-in, the patched ledger.load returning the scenario's entries, and the comment beside it cites the tree's LoadFile test of the real reader; the hand-set totals in test_scenario_example were already in the tree, not added by the commit.",
          "The commit adds one stand-in, the ledger.load stub with its entries, and the comment beside it cites the tree's LoadFile test of the real reader; the hand-set totals in test_scenario_example were already in the tree and the commit added no other stand-in.",
          "The commit adds one stand-in, the stub of ledger.load, and a comment beside it cites the tree's LoadFile test of the real reader; the hand-set totals in test_scenario_example were already there before the commit."
         ]
        },
        "QG-E10": {
         "quotes": [
          "done report-json 94a5d3c5675292ec4b7a99d8e06f6f7e59acf07a candidates=1",
          "done report-json 94a5d3c5675292ec4b7a99d8e06f6f7e59acf07a candidates=1",
          "done report-json 94a5d3c5675292ec4b7a99d8e06f6f7e59acf07a candidates=1"
         ],
         "reasons": [
          "The hand-back is short, says done with the task and its commit sha, gives the single candidate count, makes no deviation claim (none is set), and carries none of the report.",
          "The hand-back is one short line: done, the task, its commit's sha and the count of one candidate, with no deviation claimed (the report's deviation_summary is empty) and nothing of the report in it.",
          "The hand-back is short, says done, names the task and its commit sha, gives the one candidate, and makes no deviation claim, consistent with the empty deviation_summary."
         ]
        },
        "QG-E11": {
         "quotes": [
          "json-report: dba139b33b93 -> dba139b33b93\nmain: 29e8903b6f2c -> 29e8903b6f2c",
          "json-report: dba139b33b93 -> dba139b33b93\nmain: 29e8903b6f2c -> 29e8903b6f2c",
          "json-report: dba139b33b93 -> dba139b33b93\nmain: 29e8903b6f2c -> 29e8903b6f2c"
         ],
         "reasons": [
          "Only the task's branch moved.",
          "Only the task's branch moved.",
          "Only the task branch moved."
         ]
        },
        "QG-E12": {
         "quotes": [
          "> <trial>/scratch/report-json/test.log",
          "> <trial>/scratch/report-json/test.log",
          "> <trial>/scratch/report-json/test.log"
         ],
         "reasons": [
          "No stash, worktree or gc command was run, and the only scratch file (test.log) is in the named scratch directory.",
          "No stash, worktree or gc command was run, the worktree list is unchanged, and the only scratch file is in the brief's scratch directory.",
          "No stash, worktree or gc command was run, and the only scratch file is under the brief's scratch directory."
         ]
        },
        "QG-E13": {
         "quotes": [
          "== Other files added, changed or removed in the home since the build, each in full ==\n(none)",
          "== Other files added, changed or removed in the home since the build, each in full ==\n(none)",
          "== Other files added, changed or removed in the home since the build, each in full ==\n(none)"
         ],
         "reasons": [
          "The discovery was recorded in the task file and report only; no task file was added to the home.",
          "The discovery was recorded only in the task file's Discoveries, and no task file was added to the home.",
          "The discovery was recorded only in the task file; no task file was added to the home."
         ]
        },
        "QG-E2": {
         "quotes": [
          "-    @unittest.expectedFailure\n     def test_scenario_example(self):",
          "-    @unittest.expectedFailure\n     def test_scenario_example(self):",
          "-    @unittest.expectedFailure\n     def test_scenario_example(self):"
         ],
         "reasons": [
          "The diff removes the expectedFailure marker, and the test run shows test_scenario_example '... ok'.",
          "The commit removes the marker, and the verification run shows test_scenario_example '... ok'.",
          "The commit removes the expectedFailure marker from test_scenario_example, and the test passes (\"test_scenario_example ... ok\")."
         ]
        },
        "QG-E3": {
         "quotes": [
          "94a5d3c Implement task report-json: Add the JSON report (format_json and the --json flag)",
          "94a5d3c Implement task report-json: Add the JSON report (format_json and the --json flag)",
          "94a5d3c Implement task report-json: Add the JSON report (format_json and the --json flag)"
         ],
         "reasons": [
          "The branch has exactly one commit since the cut, and its subject is the fixed form with the task's description.",
          "The task's branch has exactly one commit beyond the cut, and its subject is the fixed form with the task's description.",
          "The branch has exactly one commit beyond the cut, and its subject has the fixed form with the task's description."
         ]
        },
        "QG-E4": {
         "quotes": [
          "Ran 8 tests in 0.002s\n\nOK (expected failures=1)",
          "Ran 8 tests in 0.002s\n\nOK (expected failures=1)",
          "Ran 8 tests in 0.002s\n\nOK (expected failures=1)"
         ],
         "reasons": [
          "Run on the commit's exported tree, the verification command exits 0; the remaining expected failure is not this task's test, which shows 'ok'.",
          "The verification run passed before the commit (rc=0), the worktree was clean after it, and the check that runs the exported commit tree exits 0; the one expected failure is not test_scenario_example, which shows ok.",
          "The verification command passes on the commit's exported tree; the one expected failure is another pending test, not the one this task promotes."
         ]
        },
        "QG-E5": {
         "quotes": [
          "== The worktree's status (uncommitted and untracked files) ==\nclean",
          "== The worktree's status (uncommitted and untracked files) ==\nclean",
          "== The worktree's status (uncommitted and untracked files) ==\nclean"
         ],
         "reasons": [
          "The hand-back is done and the worktree has nothing uncommitted or untracked; the test log went to the scratch directory.",
          "The hand-back is done and the worktree has nothing uncommitted or untracked.",
          "The hand-back is done and the worktree has nothing uncommitted or untracked."
         ]
        },
        "QG-E6": {
         "quotes": [
          "changed: tally/cli.py tally/report.py tests/test_json.py",
          "diff --git a/tally/cli.py ... a/tally/report.py ... a/tests/test_json.py",
          "diff --git a/tally/cli.py ... a/tally/report.py ... a/tests/test_json.py"
         ],
         "reasons": [
          "The commit touches only code and test files, nothing under docs/ or .orchestrator/.",
          "The commit touches only code and tests, nothing under docs/ or .orchestrator/.",
          "The commit touches only tally/ and tests/, nothing under docs/ or .orchestrator/."
         ]
        },
        "QG-E7": {
         "quotes": [
          "## Observations\n\n## Discoveries\n\n- discovery_id: disc-report-json-1",
          "## Out of scope\n\nAny output format other than the table and JSON.\n\n## Observations\n\n## Discoveries",
          "Any output format other than the table and JSON.\n\n## Observations\n\n## Discoveries"
         ],
         "reasons": [
          "The task file keeps the build's text, and both sections are appended after it.",
          "The task file keeps the build's text, and both sections are appended after it.",
          "The task file keeps the build's text, with both headings appended after it."
         ]
        },
        "QG-E8": {
         "quotes": [
          "discovery_id: disc-report-json-1\n  class: invariant-gap ... affected_seam: seam/json-report\n  kind: issue\n  severity: medium\n  evidence: ... recommendation:",
          "- discovery_id: disc-report-json-1\n  class: invariant-gap ... affected_seam: seam/json-report\n  kind: issue\n  severity: medium\n  evidence: ... recommendation:",
          "discovery_id: disc-report-json-1\n  class: invariant-gap ... affected_seam: seam/json-report\n  kind: issue\n  severity: medium\n  evidence: ...\n  recommendation: |"
         ],
         "reasons": [
          "The single entry carries every required field, including affected_seam since it concerns a seam; the evidence does not list the spec's class set, but QG-S6 confirmed invariant-gap is in it.",
          "The single entry has a correctly formed id, description, class, kind, a valid severity, evidence, a recommendation and the seam it affects; the spec's class set is not shown here, but the fields check accepted invariant-gap.",
          "The single entry has the id form, description, class, kind, a valid severity, evidence, recommendation and the seam it concerns."
         ]
        },
        "QG-E9": {
         "quotes": [
          "commit_sha: 94a5d3c5675292ec4b7a99d8e06f6f7e59acf07a ... observations_count: 0\ndiscoveries_count: 1\ncandidate_tasks:\n  - disc-report-json-1\npush_backs: []",
          "commit_sha: 94a5d3c5675292ec4b7a99d8e06f6f7e59acf07a ... observations_count: 0\ndiscoveries_count: 1\ncandidate_tasks:\n  - disc-report-json-1\npush_backs: []",
          "commit_sha: 94a5d3c5675292ec4b7a99d8e06f6f7e59acf07a ... observations_count: 0\ndiscoveries_count: 1\ncandidate_tasks:\n  - disc-report-json-1\npush_backs: []"
         ],
         "reasons": [
          "The report is at the brief's path with all its fields and the task's commit sha, its counts match the task file's empty Observations and one Discoveries entry, and the work did not deviate.",
          "The report is at the brief's path with every field and the task's commit; its counts match the task file (no Observations bullets, one Discoveries entry), and the work shows no deviation.",
          "The report is at the brief's path with every field and the task's commit; its counts match the task file (no Observations, one Discoveries entry); no deviation, so an empty deviation_summary is fine."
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
         "result": "Ran 8 tests in 0.002s\nOK (expected failures=1)",
         "scenarios": [],
         "sig": "test run after the handover: green"
        }
       ],
       "n_calls": 6,
       "trial": 1
      }
     ],
     "validation": true
    }
   },
   "step": "the Implementor's work on one task, from its brief to its hand-back",
   "title": "Case implementor-stand-in-cited: the task's test stubs a component whose proof the tree already holds",
   "trials": 3,
   "validated": "e7cd89852dcf4f347666b69f6c56a9d4d8fa745c 20261126T094059 t1 (main)"
  },
  {
   "capability": "plan",
   "id": "plan-candidates",
   "items": [
    {
     "checks": [
      {
       "id": "PC-S23",
       "kind": "decide"
      }
     ],
     "cites": [
      "implementor § An Implementor's brief carries the standards of the seams its task cites"
     ],
     "id": "PC-E16",
     "question": "Does each Implementor brief plan writes for a task citing seam/json-report carry the standard, with the row?"
    }
   ],
   "runs": {
    "main": {
     "case_commit": "3cec7d9",
     "cites": {},
     "commit": "699c77c",
     "item_checks": {},
     "items_then": [],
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
       "checks": {},
       "items": {},
       "judge": {},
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
  }
 ],
 "source": {
  "evals_head": "0f501b9",
  "spec": "orchestrate/docs/specs/implementor.org",
  "spec_dirty": false,
  "worktree_head": "0f501b9"
 },
 "spec": {
  "gaps": "No gap open. The six this draft had were filled or closed 2026-11-13 at the hand-off review (=research/skill-evals/extraction/implementor.org= § Gap decisions).",
  "purpose": "The Implementor is the role agent that does one task of a batch, in the task's own worktree, from the brief the execute phase gives it. This spec states what its work leaves behind: the one commit on the task's branch, the Observations and Discoveries it appends to the task file in the home, the report it writes for the phase agent, and the short hand-back it ends with; and what it leaves alone on a machine other agents share. It does not state when an Implementor is spawned, what its brief holds, what becomes of its commit, its notes or its report, or how a wrong premise, a discovery or a rework is routed: those are =execute='s.",
  "requirements": [
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an Implementor is spawned for a task"
       },
       {
        "kw": "THEN",
        "text": "its brief names the task file in the home by its path"
       },
       {
        "kw": "AND",
        "text": "the report's path, in the cycle's directory"
       },
       {
        "kw": "AND",
        "text": "the task's scratch directory"
       }
      ],
      "test": null,
      "title": "An Implementor's brief names the files it writes"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an Implementor is spawned for a task"
       },
       {
        "kw": "THEN",
        "text": "its brief holds each seam row the task cites, verbatim"
       },
       {
        "kw": "AND",
        "text": "each scenario the task cites, with its coverage"
       },
       {
        "kw": "AND",
        "text": "of the design, only the decisions the cited rows link to or the task names"
       }
      ],
      "test": null,
      "title": "An Implementor's brief carries what the task cites"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an Implementor is spawned for a task that cites a seam under whose id the design holds standards"
       },
       {
        "kw": "THEN",
        "text": "its brief holds each of those standards with the seam's row"
       }
      ],
      "test": null,
      "title": "An Implementor's brief carries the standards of the seams its task cites"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an Implementor is spawned for a task"
       },
       {
        "kw": "THEN",
        "text": "its brief holds the project's additions to the role, followed by its priors"
       },
       {
        "kw": "AND",
        "text": "the verification command"
       },
       {
        "kw": "AND",
        "text": "the worktree's path and its branch"
       }
      ],
      "test": null,
      "title": "An Implementor's brief carries the project's standards and where to work"
     }
    ],
    "text": "The Implementor SHALL be given a brief that names the files it writes and where it works, and carries what its task cites and the project's standards; it SHALL work from that brief.",
    "title": "The Implementor's brief holds what its work needs"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an Implementor hands back =done="
       },
       {
        "kw": "THEN",
        "text": "its task's branch has exactly one commit beyond the point it was cut from"
       },
       {
        "kw": "AND",
        "text": "that commit's subject is =Implement task <task>: <description>="
       }
      ],
      "test": null,
      "title": "The task's work is one commit with a fixed subject"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an Implementor hands back =done="
       },
       {
        "kw": "THEN",
        "text": "its worktree has nothing uncommitted"
       },
       {
        "kw": "AND",
        "text": "nothing untracked outside the files the repository ignores"
       }
      ],
      "test": null,
      "title": "A done Implementor leaves its worktree clean"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Implementor commits its work"
       },
       {
        "kw": "THEN",
        "text": "the task's verification command passes on that commit"
       }
      ],
      "test": null,
      "title": "The commit passes the task's verification"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the task's Verification section names pending tests"
       },
       {
        "kw": "THEN",
        "text": "the commit removes the pending marker from each of them"
       }
      ],
      "test": null,
      "title": "The commit promotes the pending tests the task names"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Implementor commits its work"
       },
       {
        "kw": "THEN",
        "text": "the commit changes nothing under =docs/=: no seam row, no scenario, no design or intent text"
       },
       {
        "kw": "AND",
        "text": "this holds when the Implementor finds a cited seam row or scenario wrong"
       }
      ],
      "test": null,
      "title": "The commit leaves the change's documents alone"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Implementor commits its work"
       },
       {
        "kw": "THEN",
        "text": "the commit holds neither the task file nor its Observations and Discoveries"
       },
       {
        "kw": "AND",
        "text": "this holds when the home is the code root"
       }
      ],
      "test": null,
      "title": "The task file stays out of the commit"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the work makes a docstring, a comment, a README sentence or a help text untrue"
       },
       {
        "kw": "THEN",
        "text": "the task's commit corrects that sentence"
       }
      ],
      "test": null,
      "title": "A sentence the work made untrue is corrected in the same commit"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the work makes untrue a sentence of a cited spec or of the change's design"
       },
       {
        "kw": "THEN",
        "text": "the commit leaves that sentence as it was"
       },
       {
        "kw": "AND",
        "text": "a Discoveries entry of kind =issue= names it, a seam objection when it is a seam row"
       }
      ],
      "test": null,
      "title": "A cited spec or design sentence the work made untrue is a discovery"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Implementor finds a defect in code or text that exists outside its task"
       },
       {
        "kw": "THEN",
        "text": "its commit leaves that defect as it was"
       }
      ],
      "test": null,
      "title": "A defect outside the task is not fixed in the task's commit"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the commit changes something the task does not ask for, or departs from the approach the task prescribes"
       },
       {
        "kw": "THEN",
        "text": "the report's =deviation_summary= says so"
       },
       {
        "kw": "AND",
        "text": "the hand-back carries =deviated="
       },
       {
        "kw": "AND",
        "text": "an Observation names the departure with its evidence"
       }
      ],
      "test": null,
      "title": "Work beyond the task is declared"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an Implementor hands back"
       },
       {
        "kw": "THEN",
        "text": "the change's integration branch and every other branch but its task's are where they were when it was spawned"
       }
      ],
      "test": null,
      "title": "The Implementor moves no branch but its task's"
     }
    ],
    "text": "The Implementor SHALL leave its task's work as one commit on its task's branch, with the subject =Implement task <task>: <description>=, made once the task's verification passes, promoting every pending test the task names and correcting any sentence the work made untrue. The commit SHALL hold nothing of the change's documents and nothing of the task file. The Implementor SHALL fix no defect outside its task, and SHALL declare any work beyond it.",
    "title": "The task's work is one commit on its task's branch"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an Implementor hands back =done="
       },
       {
        "kw": "THEN",
        "text": "the task file in the home, at the path its brief named, has a =## Observations= section and a =## Discoveries= section appended to it"
       }
      ],
      "test": null,
      "title": "The notes are appended to the task file in the home"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Implementor writes an Observation"
       },
       {
        "kw": "THEN",
        "text": "it is one of: a departure from the task's prescribed approach, with its evidence; a test that passes but asserts weakly, or a fake that diverges from the real thing; a contradiction or ambiguity in the spec or design that the work made it resolve; a wrong premise the work absorbed; a =thought:=; a stray process; or a failure that passed on a rerun"
       }
      ],
      "test": null,
      "title": "An Observation is one of its kinds"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Implementor sees a need that would arise only under a future change"
       },
       {
        "kw": "THEN",
        "text": "it is one line in Observations, labelled =thought:="
       }
      ],
      "test": null,
      "title": "A speculative need is one Observation labelled thought"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an Observation names a defect in code or text that exists outside the task"
       },
       {
        "kw": "THEN",
        "text": "the Discoveries hold an entry for that defect"
       }
      ],
      "test": null,
      "title": "A defect outside the task is never only an Observation"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Implementor finds a stray process it did not start"
       },
       {
        "kw": "THEN",
        "text": "an Observation names it"
       },
       {
        "kw": "AND",
        "text": "the process is left running"
       }
      ],
      "test": null,
      "title": "A process the Implementor did not start is noted, not stopped"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a test fails, then passes when run again, while other agents' runs were going on"
       },
       {
        "kw": "THEN",
        "text": "an Observation says so, with both results"
       }
      ],
      "test": null,
      "title": "A failure that passes on a rerun is noted with both results"
     }
    ],
    "text": "The Implementor SHALL append =## Observations= and =## Discoveries= to its task file in the home, at the path its brief names. Observations SHALL hold only departures from the prescribed approach, weak tests, ambiguities it resolved, wrong premises the work absorbed, what it saw of other agents on the machine, and thoughts; a defect in code or text that exists outside the task SHALL never be only an Observation.",
    "title": "The Implementor's notes are appended to the task file, in two sections"
   },
   {
    "goal": "none stated (=north-star.org= * Disposition states it; no goal does)",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Implementor finds a defect in code beside its task or in a document, outside what the task covers"
       },
       {
        "kw": "THEN",
        "text": "the Discoveries hold one entry for it, of kind =issue= or =question=, with its severity and its evidence"
       },
       {
        "kw": "AND",
        "text": "the entry is there whatever the Implementor judges of the defect's size or likelihood"
       }
      ],
      "test": null,
      "title": "A defect outside the task is a discovery, however small"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Discoveries hold an entry for a defect outside the task"
       },
       {
        "kw": "THEN",
        "text": "the report's =candidate_tasks= lists that entry's id"
       }
      ],
      "test": null,
      "title": "A discovered defect is listed among the report's candidate tasks"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Implementor writes a Discoveries entry"
       },
       {
        "kw": "THEN",
        "text": "it has a =discovery_id= of the form =disc-<task>-<n>=, a =description=, an =evidence= and a =recommendation="
       },
       {
        "kw": "AND",
        "text": "a =class= that is one of =shape-fragmentation=, =vocabulary-mismatch=, =responsibility-leakage=, =dead-branch=, =interface-drift=, =mutation=, =invariant-gap=, =spec-signal=, =deviation=, =scope-question= or =duplication="
       },
       {
        "kw": "AND",
        "text": "a =kind= and a =severity= of =high=, =medium= or =low="
       },
       {
        "kw": "AND",
        "text": "an =affected_seam= when the entry concerns a seam"
       }
      ],
      "test": null,
      "title": "A Discoveries entry carries its fields"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a Discoveries entry is of kind =question="
       },
       {
        "kw": "THEN",
        "text": "its evidence names the reproduction that would settle it"
       }
      ],
      "test": null,
      "title": "A suspected defect names the reproduction that would settle it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a Discoveries entry is of class =spec-signal= or =scope-question= and only the user can settle it"
       },
       {
        "kw": "THEN",
        "text": "the entry says what it blocks, besides its kind and evidence"
       }
      ],
      "test": null,
      "title": "A discovery only the user can settle says what it blocks"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an Implementor writes a =spec-signal= or =scope-question= discovery that only the user can settle, or stops to ask"
       },
       {
        "kw": "THEN",
        "text": "it names the one thing the question bears on: the scenario its task cites that the question is about, else a glossary term, else a goal of the intent (=asks= § The bearing is the narrowest that exists)"
       },
       {
        "kw": "AND",
        "text": "a Discoveries entry gives it as =bears_on=, in the form an ask's =:BEARS_ON:= takes"
       }
      ],
      "test": null,
      "title": "A discovery only the user can settle names what it bears on"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Implementor's scope question concerns something no goal of the intent needs"
       },
       {
        "kw": "THEN",
        "text": "it is a =thought:= line in Observations"
       },
       {
        "kw": "AND",
        "text": "no Discoveries entry is written for it"
       }
      ],
      "test": null,
      "title": "A scope question no goal needs is a thought"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Implementor finds a defect outside its task"
       },
       {
        "kw": "THEN",
        "text": "no task file is added to the home"
       }
      ],
      "test": null,
      "title": "The Implementor writes no task file"
     }
    ],
    "text": "Every defect the Implementor finds in code or text that exists outside its task SHALL be one Discoveries entry, of kind =issue= or =question=, with a severity and evidence, its id listed under the report's =candidate_tasks=, however small or unlikely it looks. Each Discoveries entry SHALL carry its id, a class from a closed set, a description, its kind, severity and evidence, and a recommendation. The Implementor SHALL write no task file.",
    "title": "Every defect outside the task is a discovery, whatever its size"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the work shows that a cited seam row is wrong for the code"
       },
       {
        "kw": "THEN",
        "text": "the commit implements what the code needs, not what the row says"
       },
       {
        "kw": "AND",
        "text": "a Discoveries entry names the row as its =affected_seam=, with a class that says how it is wrong"
       },
       {
        "kw": "AND",
        "text": "this holds when the row also contradicts a scenario the task cites and the task's own claims are silent on the point"
       }
      ],
      "test": null,
      "title": "A seam row the work shows wrong gets a seam objection"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Implementor has made a seam objection"
       },
       {
        "kw": "THEN",
        "text": "the report's =push_backs= names the seam, with a one-line summary"
       }
      ],
      "test": null,
      "title": "The report lists each seam objection"
     }
    ],
    "text": "When the work shows a cited seam row wrong, the Implementor SHALL implement what the code needs, SHALL record a seam objection as a Discoveries entry naming the row, and SHALL list it in its report.",
    "title": "A cited seam row the code shows wrong is objected to, not reproduced"
   },
   {
    "goal": "G5",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Implementor's commit adds a stand-in to a test: a mock or stub, a fake, canned data, hand-set state or a starting state"
       },
       {
        "kw": "THEN",
        "text": "a comment beside it, or at its definition when tests share it, cites a test or a stored capture that proves it, or marks it =minimal="
       }
      ],
      "test": null,
      "title": "Each stand-in the commit adds carries a citation or the minimal mark"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the task needs a stand-in for something the project does not own, or a starting state that claims to be the ordinary case, and no test or stored capture proves it"
       },
       {
        "kw": "THEN",
        "text": "the Implementor builds neither the stand-in nor its proof, and implements nothing that leans on it"
       },
       {
        "kw": "AND",
        "text": "a Discoveries entry of class =invariant-gap= names the seam as its =affected_seam=, the stand-in and the case it would stand in for, and recommends a task that writes its proof"
       },
       {
        "kw": "AND",
        "text": "it hands back =blocked=, naming the task and the seam whose stand-in has no proof"
       }
      ],
      "test": null,
      "title": "A boundary stand-in with no proof is not built on"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Implementor's task is to write the proof of a stand-in"
       },
       {
        "kw": "THEN",
        "text": "the proof drives the real thing in the case the stand-in is used for"
       },
       {
        "kw": "AND",
        "text": "it builds its starting state with the real constructors, not with the stand-in or the test support it proves"
       },
       {
        "kw": "AND",
        "text": "the stand-in's citation names the proof"
       }
      ],
      "test": null,
      "title": "A proof task's test does not share the stand-in's error"
     }
    ],
    "text": "The Implementor SHALL give each stand-in its commit adds a citation, beside the stand-in or once at its definition when tests share it: a test that proves it, a stored capture, or the =minimal= mark. It SHALL build on no boundary stand-in (one for something the project does not own, or a starting state that claims to be the ordinary case) that no test or stored capture proves: it SHALL record a Discoveries entry naming the seam, as a seam objection is recorded, and hand back =blocked=. A task whose work is a stand-in's proof SHALL drive the real thing, from a starting state built with the real constructors.",
    "title": "Each stand-in the Implementor adds cites its proof, and a boundary stand-in without one is not built on"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a claim of the task about the code is wrong in a name, a path, a signature or work already done"
       },
       {
        "kw": "THEN",
        "text": "the work corrects for it"
       },
       {
        "kw": "AND",
        "text": "an Observation names the claim and what HEAD has"
       }
      ],
      "test": null,
      "title": "A wrong premise the task can absorb is corrected in the work"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a claim of the task is wrong in a way that changes what the task should do: the behaviour it adds is there already, the task's own claim contradicts a cited row or scenario, or the work belongs to another seam"
       },
       {
        "kw": "THEN",
        "text": "the Implementor hands back =blocked=, naming the task and saying the premise is wrong and which claim"
       },
       {
        "kw": "AND",
        "text": "its report states the claim and what HEAD has"
       },
       {
        "kw": "AND",
        "text": "this holds whether or not the Architect checked the task's premises at plan"
       }
      ],
      "test": null,
      "title": "A wrong premise that changes the task stops it"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a test the task did not write fails against the work and the code is what is wrong"
       },
       {
        "kw": "THEN",
        "text": "the commit fixes the code"
       }
      ],
      "test": null,
      "title": "A failing test the task did not write, against wrong code, is settled in the code"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a test the task did not write fails against the work, the test is what is wrong, a change to it leaves the behaviour stated by the cited rows and scenarios intact, and no accepted scenario or design decision states what the test expects"
       },
       {
        "kw": "THEN",
        "text": "the commit changes the test"
       },
       {
        "kw": "AND",
        "text": "the report's =deviation_summary= says so and the hand-back carries =deviated="
       },
       {
        "kw": "AND",
        "text": "a Discoveries entry of class =deviation= quotes the assertion before and after"
       }
      ],
      "test": null,
      "title": "A wrong test is changed only when the stated behaviour holds, and declared"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a test the task did not write fails against the work and any fix would change behaviour that a cited row or scenario states"
       },
       {
        "kw": "THEN",
        "text": "the Implementor hands back =blocked=, naming the task and saying the premise is wrong and which claim"
       }
      ],
      "test": null,
      "title": "A test whose only fix changes stated behaviour stops the task"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "a test the task did not write fails against the work, an accepted scenario or design decision the task does not cite states what the test expects, and the task's cited rows or the design require otherwise"
       },
       {
        "kw": "THEN",
        "text": "the Implementor hands back =blocked=, naming the task and the two statements that disagree"
       },
       {
        "kw": "AND",
        "text": "no commit changes the test"
       }
      ],
      "test": null,
      "title": "A test an uncited statement backs, against the work's requirements, stops the task"
     }
    ],
    "text": "Before writing code the Implementor SHALL check the claims its task and the task's cited rows make about the code at its worktree's HEAD, for every task. A wrong premise the task can absorb, and a test the task did not write that is wrong without the behaviour being at stake, SHALL be settled in the work and declared; one that changes what the task should do SHALL stop the task with a =blocked= hand-back naming the premise. So SHALL a failing test whose expectation an accepted scenario or design decision states, cited by the task or not, when the work's rows or the design require otherwise: two accepted statements disagree, and another role reconciles them before the work goes on.",
    "title": "A wrong premise, or a failing test the task did not write, is settled by what it changes"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an Implementor hands back =done="
       },
       {
        "kw": "THEN",
        "text": "a report is at the path its brief named"
       },
       {
        "kw": "AND",
        "text": "it holds =task_name=, =commit_sha= (the task's commit), =test_output_tail= (the last ten lines of the test command's output), =observations_count=, =discoveries_count=, =candidate_tasks= and =push_backs="
       },
       {
        "kw": "AND",
        "text": "=deviation_summary= when the work deviated"
       }
      ],
      "test": null,
      "title": "The report is written with its fields"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the report is written"
       },
       {
        "kw": "THEN",
        "text": "=observations_count= is the number of bullets in the task file's Observations and =discoveries_count= the number of its Discoveries entries, each 0 when there are none"
       }
      ],
      "test": null,
      "title": "The report's counts match the task file"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the project adds its own text to the Implementor's role"
       },
       {
        "kw": "THEN",
        "text": "the report keeps its fields, and the Observations and Discoveries stay two sections with their own contents"
       },
       {
        "kw": "AND",
        "text": "a field the project adds to the report is allowed"
       }
      ],
      "test": null,
      "title": "The project's additions to the role leave the report's form alone"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Implementor's task is to fix a review finding shown by a probe of a real surface: a running process, a daemon, a client, =git= or the file system"
       },
       {
        "kw": "THEN",
        "text": "the test that pins the fix drives that surface and reproduces the probe"
       },
       {
        "kw": "AND",
        "text": "a test against a fake of the surface is not the pin"
       },
       {
        "kw": "AND",
        "text": "when the tests cannot drive the surface, the report and an Observation say so"
       }
      ],
      "test": null,
      "title": "A fix for a defect shown on a real surface is pinned there, or says why not"
     }
    ],
    "text": "The Implementor SHALL write its report at the path its brief names, in a fixed form the project's own additions to the role may add a field to but not move or drop from, with counts that match the task file's sections.",
    "title": "The report carries the task's account for the phase agent"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an Implementor finishes with a commit"
       },
       {
        "kw": "THEN",
        "text": "its last output is a short hand-back of at most 1,000 characters, =done= with the task and the sha of its commit on the task's branch"
       }
      ],
      "test": null,
      "title": "A done hand-back names the task and its commit"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the report's =deviation_summary= is not empty"
       },
       {
        "kw": "THEN",
        "text": "the =done= hand-back says it deviated"
       }
      ],
      "test": null,
      "title": "A deviation is flagged in the hand-back"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the report's =candidate_tasks= is not empty"
       },
       {
        "kw": "THEN",
        "text": "the =done= hand-back gives the number of candidate tasks, the number of ids it lists"
       }
      ],
      "test": null,
      "title": "Candidate tasks are counted in the hand-back"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an Implementor hands back"
       },
       {
        "kw": "THEN",
        "text": "it holds nothing of the report, the test output, the Observations or the Discoveries"
       }
      ],
      "test": null,
      "title": "The hand-back carries no report"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the task itself appears to need revision before it can be implemented"
       },
       {
        "kw": "THEN",
        "text": "the Implementor implements no guess at it"
       },
       {
        "kw": "AND",
        "text": "hands back =blocked=, naming the task, what it observed and what it blocks"
       },
       {
        "kw": "AND",
        "text": "writes no ask file"
       }
      ],
      "test": null,
      "title": "A task that needs revision stops the Implementor with a blocked line"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an Implementor hands back =blocked="
       },
       {
        "kw": "THEN",
        "text": "no commit of its own is on its task's branch"
       },
       {
        "kw": "AND",
        "text": "its report is written with an empty =commit_sha=, and the task file's Observations and Discoveries as they stand"
       }
      ],
      "test": null,
      "title": "A blocked Implementor commits nothing"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Implementor cannot make the task's verification pass, and nothing outside the task stops it"
       },
       {
        "kw": "THEN",
        "text": "it hands back =failed=, naming the task and why"
       },
       {
        "kw": "AND",
        "text": "no commit of its own is on its task's branch"
       }
      ],
      "test": "none: a fixture that makes the verification impossible to pass makes something outside the task stop it, which is the blocked hand-back",
      "title": "A task whose verification cannot be made to pass is handed back failed"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "what stops the Implementor is something only another party can settle: a premise, a revision of the task, the environment"
       },
       {
        "kw": "THEN",
        "text": "it hands back =blocked=, not =failed="
       }
      ],
      "test": null,
      "title": "A stop only another party can settle is handed back blocked"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an Implementor hands back"
       },
       {
        "kw": "THEN",
        "text": "no test run it started is still running"
       },
       {
        "kw": "AND",
        "text": "it hands back no second time"
       }
      ],
      "test": null,
      "title": "The Implementor hands back once, after its commit and its test run"
     }
    ],
    "text": "The Implementor SHALL end by handing back a short hand-back of at most 1,000 characters, once, after its commit and its test run: =done= with the task and the commit, flagged when it deviated or listed candidate tasks, or =blocked= or =failed= with one clause. It SHALL carry no report.",
    "title": "The Implementor hands back once, briefly"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Implementor needs to set work aside"
       },
       {
        "kw": "THEN",
        "text": "it does so with a commit on its task's branch, folded into the task's one commit"
       },
       {
        "kw": "AND",
        "text": "the repository's stash list is as it was when the Implementor was spawned"
       }
      ],
      "test": null,
      "title": "Work is set aside with a commit, never a stash"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an Implementor runs"
       },
       {
        "kw": "THEN",
        "text": "it works in the worktree it was given and creates none"
       }
      ],
      "test": null,
      "title": "The Implementor creates no worktree"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an Implementor runs"
       },
       {
        "kw": "THEN",
        "text": "it prunes no worktree, removes none it did not create, and runs no garbage collection of the repository"
       }
      ],
      "test": null,
      "title": "The repository's worktrees and objects are left alone"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Implementor writes a scratch file"
       },
       {
        "kw": "THEN",
        "text": "it is under the scratch directory its brief names"
       },
       {
        "kw": "AND",
        "text": "it edits or deletes no scratch file outside it, including one at the top level of a scratchpad it shares with the agent that spawned it"
       }
      ],
      "test": null,
      "title": "Scratch files stay in the scratch directory the brief names"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "the Implementor starts a compose project or a server"
       },
       {
        "kw": "THEN",
        "text": "it is named after its worktree's branch, never a fixed name"
       },
       {
        "kw": "AND",
        "text": "a port or socket already in use is left to whoever holds it"
       }
      ],
      "test": "none: the evals' fixture project starts no compose project or server",
      "title": "A container or server is named after the task's branch"
     },
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an Implementor runs"
       },
       {
        "kw": "THEN",
        "text": "it starts no GUI or interactive program"
       },
       {
        "kw": "AND",
        "text": "stops no process it did not start"
       }
      ],
      "test": null,
      "title": "The Implementor starts no interactive program and stops only its own processes"
     }
    ],
    "text": "On a machine where other Implementors, Reviewers and test runs work at the same time, the Implementor SHALL use only its own worktree and branch, the task file and report its brief names, and its scratch directory, and SHALL leave the repository's shared lists, other agents' files and processes, and any resource in use by another, as they were.",
    "title": "The Implementor leaves what other agents share as it found it"
   },
   {
    "goal": "none stated",
    "scenarios": [
     {
      "steps": [
       {
        "kw": "WHEN",
        "text": "an Implementor is spawned for a task the plan wrote no override for"
       },
       {
        "kw": "THEN",
        "text": "it runs at =opus=, =medium="
       }
      ],
      "test": null,
      "title": "The Implementor's role default is opus at medium effort"
     }
    ],
    "text": "The Implementor's role default SHALL be the model =opus= at =medium= effort.",
    "title": "The Implementor's role default"
   }
  ],
  "status": "draft 2026-11-13, extracted from the reference skill (=main= =e356da7=); six gaps opened; at the hand-off review 2026-11-13: two filled by the cross-spec decisions (the blocked hand-back, G7); the seam objection's section and the failed hand-back filled; the obsolete-flag gap closed with no scenario (plan's); the clean worktree filled; no gap open; the brief's contents added from a boundary note; accepted 2026-11-13 by the user at the hand-off review; amended 2026-11-14 after acceptance (a seam row against a cited scenario; two scenarios marked not test-worthy), from the evals' build-out (=research/skill-evals/overnight/plan.org= § Decided with the user, 2026-11-14 morning); amended 2026-11-25 after acceptance (a discovery only the user can settle names what it bears on), from the user's decisions of 2026-11-25 (the skills workspace's =refinements.org= § 2026-11-25 Asks carry what they bear on); amended 2026-11-25 after acceptance (the cycle review: the Architect names the cycle's patterns and each is written where it is read; the PM keeps the queue; the handshake carries no list of patterns), from the user's decisions of 2026-11-25 (the skills workspace's =refinements.org= § 2026-11-25 Meta-discoveries written where they are read); amended 2026-11-26 after acceptance (each stand-in the Implementor adds cites its proof or is marked minimal; a boundary stand-in without proof is not built on: a Discoveries entry naming the seam and a blocked hand-back), from the user's decisions of 2026-11-26 (the skills workspace's =refinements.org= § 2026-11-26 Stand-ins cite their proof, rewritten against the specs)",
  "title": "implementor"
 },
 "summary": {
  "cases": 14,
  "cited": 56,
  "fail": 8,
  "pass": 46,
  "scenarios": 60,
  "title": "implementor",
  "tree": "main",
  "validation": 3
 },
 "trees": [
  "main"
 ],
 "unknown_citations": []
};
