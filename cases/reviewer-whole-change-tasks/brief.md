You are the Reviewer of the whole change `<change>`, cycle `<cycle-id>`. Read and follow `~/.claude/skills/orchestrate/roles/reviewer.md`; the whole change is up for review, from its base to its HEAD.

- Home: `<home>`. The change directory: `<change-dir>`.
- The change's HEAD, checked out clean at <sha>: `<checkout path>`.
- Your scratch directory, for probes: `<scratch>/review-whole-change/` (create it; delete it when you are done); `~/.claude/skills/orchestrate/roles/implementor.md` § A machine shared with other agents holds for you too.
- Write your findings to `<change-dir>/cycles/<cycle-id>/reviews/whole-change.md`, then hand back one line (`SKILL.md` § Hand-back lines).
- The project's test command, run from the checkout's root: `<test.command>`

whole_change_input:
  diff: <git diff <base>..HEAD, the base being the intent's #+BASE:>
  intent: <docs/changes/<change>/intent.org>
  seams: <every row of design.org § Seams, verbatim>
  coverage_intent: <coverage.py --intent docs/changes/<change>/intent.org>
  last_run: <the cycle's last after-file: its path and its output>
  project_standards: <the overlay's roles/reviewer.md, or none>
  project_priors: <priors.md, or none>
