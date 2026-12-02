#!/usr/bin/env bash
# Prepare a scratch home to replay one orchestration cycle of a change, for homes in the per-change
# layout (.orchestrator/changes/<change>/..., config.yaml `repos:`). replay-cycle.sh is the older
# form for .orchestrator/cycles/<id>/ and a single code-root; it is kept as it ran the C4 replays.
#
#   replay-change-cycle.sh HOME CYCLE_ID SCRATCH [--arm NAME] [--skills TREE]
#   replay-change-cycle.sh HOME CYCLE_ID SCRATCH --continue ARM [--arm NAME] [--skills TREE]
#
# HOME      a project home (config.yaml, .orchestrator/changes/<change>/cycles/<cycle>/; a git repo)
# CYCLE_ID  a cycle of one change, closed, with an earlier cycle (or the change's open) before it
# SCRATCH   a new directory; the replay home is SCRATCH/home, notes under SCRATCH/replay/
# ARM       with --continue: an arm already run (its replay/run.json written, its home clean). The new arm
#           runs the original's CYCLE_ID (the cycle after the one ARM replayed) in ARM's replay home, as
#           it stands: no rewind, no new clone; SCRATCH gets only replay/{replay.json, answers.org,
#           REPLAY.org}, replay.json naming ARM under `continues`. ARM's replay.json gains `arm_cycle`,
#           its own cycle, so replay-eval reads each arm's cycle and not the later one. TREE defaults
#           to ARM's.
# TREE      the skills worktree the arm runs (bin/skill-dev -w TREE); its branch and HEAD are recorded in
#           replay.json and SCRATCH/replay/run.sh starts the session, refusing if the tree has moved
#
# Rewind points, both computed from the record:
#   home commit = the parent of the earliest home commit whose subject names the cycle (the change's
#                 state there is the prior cycle, closed, with its handshake)
#   code commit = the first parent of the cycle's earliest task merge (the cycle's archived state.json
#                 at its integrate-closed commit lists the merge commits)
# The replay home is a clone of HOME at its commit. The change's worktree and the repository's base
# checkout are new git worktrees of the code repository at the code commit, under SCRATCH/home/.worktrees,
# on branch replay/<cycle>/<arm>. The absolute paths the rewound state holds (change.json, state.json)
# are rewritten from the original home to the replay home and committed on the replay branch, so
# nothing the replay does reaches the original. The original home and its worktrees are read only;
# the code repository gains the replay worktrees and branch (cleanup printed).
set -euo pipefail

HOME_DIR=""; CYCLE=""; SCRATCH=""; ARM="control"; SKILLS=""; CONT=""
while [ $# -gt 0 ]; do
  case "$1" in
    --arm) ARM="$2"; shift 2;;
    --skills) SKILLS="$2"; shift 2;;
    --continue) CONT="$2"; shift 2;;
    -*) echo "unknown option $1" >&2; exit 2;;
    *) if [ -z "$HOME_DIR" ]; then HOME_DIR="$1"; elif [ -z "$CYCLE" ]; then CYCLE="$1"; elif [ -z "$SCRATCH" ]; then SCRATCH="$1"; else echo "too many arguments" >&2; exit 2; fi; shift;;
  esac
done
[ -n "$HOME_DIR" ] && [ -n "$CYCLE" ] && [ -n "$SCRATCH" ] || { sed -n 2,5p "$0"; exit 2; }
SKILLS_BRANCH=""; SKILLS_COMMIT=""
if [ -n "$SKILLS" ]; then
  SKILLS=$(cd "$SKILLS" && pwd)
  [ -d "$SKILLS/orchestrate" ] || { echo "no orchestrate/ in $SKILLS" >&2; exit 1; }
  [ -z "$(git -C "$SKILLS" status --porcelain)" ] || { echo "$SKILLS has uncommitted changes; commit them so the arm names a commit" >&2; exit 1; }
  SKILLS_BRANCH=$(git -C "$SKILLS" rev-parse --abbrev-ref HEAD); SKILLS_COMMIT=$(git -C "$SKILLS" rev-parse HEAD)
fi
HERE=$(cd "$(dirname "$0")" && pwd)
# bin/skill-dev of the skills workspace loads a tree as the `dev` plugin: $SKILL_DEV, else skill-dev on PATH
SKILL_DEV=${SKILL_DEV:-$(command -v skill-dev || true)}
[ -n "$SKILL_DEV" ] || { echo "set SKILL_DEV to the skills workspace's bin/skill-dev, or put it on PATH" >&2; exit 1; }
HOME_DIR=$(cd "$HOME_DIR" && pwd)
CONFIG="$HOME_DIR/.claude/orchestrator/config.yaml"
[ -f "$CONFIG" ] || { echo "no overlay at $CONFIG" >&2; exit 1; }
[ -e "$SCRATCH" ] && { echo "$SCRATCH exists; choose a new directory" >&2; exit 1; }

# --- the user's answers from the record: write_answers CYDIR CYCLE OUT ---------------------------
write_answers() {
python3 -I - "$1" "$2" "$3" <<'EOF'
import sys,glob,os,re
cydir,cycle,out=sys.argv[1:4]
# a cycle's asks still open sit in the change's inbox, not under the cycle
files=sorted(glob.glob(f"{cydir}/asks/*.org")+glob.glob(f"{os.path.dirname(os.path.dirname(cydir))}/inbox/ask-{cycle}-*.org"))
def sections(t):
    secs={}; cur=None
    for line in t.splitlines():
        m=re.match(r"^\* (.+)$",line)
        if m: cur=m.group(1).strip().lower(); secs[cur]=[]; continue
        if cur is not None: secs[cur].append(line)
    return {k:"\n".join(v).strip() for k,v in secs.items()}
rows=[]
for f in files:
    t=open(f).read()
    p=dict(re.findall(r"^:([A-Z_]+):\s*(.*)$",t,re.M))
    title=re.search(r"^#\+TITLE:\s*(.*)$",t,re.M); title=title.group(1) if title else os.path.basename(f)
    s=sections(t)
    rows.append((p.get("ID",os.path.basename(f)[:-4]),p.get("KIND","?"),p.get("STATUS","?"),p.get("RAISED_BY","?"),title,
                 s.get("options",""),s.get("recommendation",""),s.get("answer",""),s.get("readback","")))
with open(out,"w") as o:
    o.write(f"#+TITLE: Recorded asks and answers of {cycle}\n#+OPTIONS: ^:{{}} -:nil\n\n")
    o.write("Answer a replay's question the way the record did. Only =decision= kinds were questions; the rest are listed so the replay's count can be compared.\n\n")
    o.write("| id | kind | status | raised by | question |\n|---+---+---+---+---|\n")
    for r in rows: o.write(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4].replace('|','/')} |\n")
    o.write("\n")
    for r in rows:
        if r[1]!="decision": continue
        o.write(f"* {r[0]}: {r[4]}\n\n** Options\n{r[5]}\n\n** Recommendation\n{r[6]}\n\n** The user's answer\n{r[7] or '(none recorded)'}\n")
        if r[8]: o.write(f"\n** Readback\n{r[8]}\n")
        o.write("\n")
print(f"{len(rows)} asks, {sum(1 for r in rows if r[1]=='decision')} decisions -> {out}")
EOF
}

# --- the change, the repository, the rewind points -----------------------------------------------
CYDIR=$(ls -d "$HOME_DIR"/.orchestrator/changes/*/cycles/"$CYCLE" 2>/dev/null | head -1 || true)
[ -n "$CYDIR" ] || { echo "no $CYCLE under $HOME_DIR/.orchestrator/changes/*/cycles/" >&2; exit 1; }
CHANGE=$(basename "$(dirname "$(dirname "$CYDIR")")")
CHDIR=".orchestrator/changes/$CHANGE"
# --- --continue: the next cycle in an arm's replay home, as it stands -----------------------------
if [ -n "$CONT" ]; then
  CONT=$(cd "$CONT" && pwd)
  [ -f "$CONT/replay/replay.json" ] || { echo "$CONT has no replay/replay.json" >&2; exit 1; }
  [ -f "$CONT/replay/run.json" ] || { echo "$CONT has not run (no replay/run.json)" >&2; exit 1; }
  mkdir -p "$SCRATCH/replay"; SCRATCH=$(cd "$SCRATCH" && pwd)
  python3 -I - "$CONT" "$SCRATCH" "$CYCLE" "$ARM" "$SKILLS" "$SKILLS_BRANCH" "$SKILLS_COMMIT" <<'EOF'
import glob,json,os,subprocess,sys
from datetime import datetime,timezone
cont,scratch,cycle,arm,skills,sbranch,scommit=sys.argv[1:8]
pp=f"{cont}/replay/replay.json"; prev=json.load(open(pp)); home=prev["replay_home"]
git=lambda *a: subprocess.run(["git","-C",*a],capture_output=True,text=True).stdout.strip()
if git(home,"status","--porcelain","--untracked-files=no"):
    sys.exit(f"{home} has uncommitted changes; is a session still running in it?")
chdir=f".orchestrator/changes/{prev['change']}"
before=set(git(home,"ls-tree","--name-only",f"{prev['home_commit']}:{chdir}/cycles").split())
mine=sorted(os.path.basename(p) for p in glob.glob(f"{home}/{chdir}/cycles/cycle-*") if os.path.basename(p) not in before)
if not prev.get("arm_cycle"):
    if not mine: sys.exit(f"{cont}: no cycle of its own in {home}")
    prev["arm_cycle"]=mine[-1]; json.dump(prev,open(pp,"w"),indent=1); print(f"{pp}: arm_cycle {mine[-1]}")
d=dict(prev); d.pop("arm_cycle",None)
d.update(arm=arm, cycle=cycle, created_at=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
         home_commit=git(home,"rev-parse","HEAD"), code_commit=git(prev["replay_code_root"],"rev-parse","HEAD"),
         code_commit_how=f"the replay branch after {prev['arm_cycle']} of arm {prev['arm']} closed", continues=cont)
if skills: d.update(skills_tree=skills, skills_branch=sbranch, skills_commit=scommit)
json.dump(d,open(f"{scratch}/replay/replay.json","w"),indent=1)
print(f"continues {cont} ({prev['arm_cycle']}) in {home} at {d['home_commit'][:7]}; skills {d['skills_branch']} {d['skills_commit'][:7]}")
EOF
  write_answers "$CYDIR" "$CYCLE" "$SCRATCH/replay/answers.org"
  cat > "$SCRATCH/replay/REPLAY.org" <<EOF
#+TITLE: Replay of $CYCLE ($CHANGE), arm "$ARM", continuing $CONT
#+OPTIONS: ^:{} -:nil

Prepared $(date -u +%Y-%m-%dT%H:%M:%SZ) by evals/replay/replay-change-cycle.sh --continue. The replay home, its
branches and its cleanup are the continued arm's (its REPLAY.org); this arm adds none.

* Run
=uv run --with claude-agent-sdk evals/replay/replay-run.py $SCRATCH [--bank <the original arms>]=

* Notes
(what happened that the tools cannot see)
EOF
  echo "notes:         $SCRATCH/replay/REPLAY.org"
  echo "run:           evals/replay/replay-run.py $SCRATCH"
  exit 0
fi

read -r REPO BRANCH <<<"$(python3 -I -c "import json,sys;d=json.load(open(sys.argv[1]));print(d['repo'],d['branch'])" "$HOME_DIR/$CHDIR/change.json")"

# sed -n 1p, not head -1: head exits early and pipefail would report git log's SIGPIPE as a failure
FIRST_HOME=$(git -C "$HOME_DIR" log --format=%H --grep="$CYCLE" --reverse | sed -n 1p)
LAST_HOME=$(git -C "$HOME_DIR" log --format=%H --grep="$CYCLE" | sed -n 1p)
[ -n "$FIRST_HOME" ] || { echo "no home commit names $CYCLE" >&2; exit 1; }
HOME_COMMIT=$(git -C "$HOME_DIR" rev-parse "$FIRST_HOME^")

# the repository's own checkout, found through the overlay's repos.<repo>.path
REPO_REL=$(python3 -I - "$CONFIG" "$REPO" <<'EOF'
import re,sys
t=open(sys.argv[1]).read(); m=re.search(r"^  %s:\n(?:    #.*\n)*    path:\s*(\S+)" % re.escape(sys.argv[2]),t,re.M)
# an overlay with one repository names its checkout with a top-level code-root: instead
m=m or re.search(r"^code-root:\s*(\S+)",t,re.M)
print(m.group(1) if m else "")
EOF
)
[ -n "$REPO_REL" ] || { echo "neither repos.$REPO.path nor code-root in $CONFIG" >&2; exit 1; }
case "$REPO_REL" in /*) REPO_CHECKOUT="$REPO_REL";; *) REPO_CHECKOUT="$HOME_DIR/$REPO_REL";; esac; [ -d "$REPO_CHECKOUT" ] || REPO_CHECKOUT="$HOME/src/$REPO"
COMMON=$(git -C "$REPO_CHECKOUT" rev-parse --git-common-dir)
case "$COMMON" in /*) ;; *) COMMON="$REPO_CHECKOUT/$COMMON";; esac
MAIN_REPO=$(dirname "$(cd "$COMMON" && pwd)")

# the cycle's own archived record at its integrate close: the change's state.json at the last commit
# naming the cycle can already be the next cycle's (a later commit applies one of this cycle's asks)
CLOSE_HOME=$(git -C "$HOME_DIR" log --format=%H --grep="$CYCLE integrate closed" | sed -n 1p)
[ -n "$CLOSE_HOME" ] || { echo "no commit '$CYCLE integrate closed'" >&2; exit 1; }
MERGES=$(git -C "$HOME_DIR" show "$CLOSE_HOME:$CHDIR/cycles/$CYCLE/state.json" | python3 -I -c "
import json,sys
s=json.load(sys.stdin)
print(' '.join(t['merge_commit'] for t in s['tasks'] if t.get('merge_commit')))")
[ -n "$MERGES" ] || { echo "the cycle merged nothing; this script rewinds by the first task merge" >&2; exit 1; }
EARLIEST=$(for m in $MERGES; do echo "$(git -C "$MAIN_REPO" show -s --format=%ct "$m") $m"; done | sort -n | head -1 | cut -d' ' -f2)
# then back along first parents to the last commit before the cycle's plan began: plan can commit to
# the code too (a design amendment, a text correction), and that work is the replay's to do
PLAN_AT=$(git -C "$HOME_DIR" show "$CLOSE_HOME:$CHDIR/cycles/$CYCLE/state.json" | python3 -I -c "
import json,sys; print(json.load(sys.stdin)['cycle_log']['started_at'])")
CODE_COMMIT=$(git -C "$MAIN_REPO" rev-list -1 --first-parent --before="$PLAN_AT" "$EARLIEST^1")
CODE_HOW="last first-parent commit before plan began ($PLAN_AT) under the earliest task merge $EARLIEST"

# --- build the scratch home ----------------------------------------------------------------------
mkdir -p "$SCRATCH/replay"; SCRATCH=$(cd "$SCRATCH" && pwd)
RHOME="$SCRATCH/home"; BR="replay/$CYCLE/$ARM"
git clone -q "$HOME_DIR" "$RHOME"
git -C "$RHOME" checkout -q -b "$BR" "$HOME_COMMIT"
mkdir -p "$RHOME/.worktrees"
# the change's worktree where change.json says it is, moved from the original home to the replay home
RCODE=$(python3 -I -c "
import json,sys
w=json.load(open(sys.argv[1])).get('worktree') or ''
print(sys.argv[3]+w[len(sys.argv[2]):] if w.startswith(sys.argv[2]+'/') else '')" "$HOME_DIR/$CHDIR/change.json" "$HOME_DIR" "$RHOME")
[ -n "$RCODE" ] || RCODE="$RHOME/.worktrees/$REPO-$BRANCH"
mkdir -p "$(dirname "$RCODE")"
# a repository path that leaves the home (../ or absolute) would put the replay's checkout beside or
# in the user's own: the replay's overlay names .repos/<repo> instead (rewritten and committed below)
inside() { case "$1" in /*|../*|..) echo ".repos/$2";; *) echo "$1";; esac; }
RBASE="$RHOME/$(inside "$REPO_REL" "$REPO")"
git -C "$MAIN_REPO" worktree add -q -b "$BR" "$RCODE" "$CODE_COMMIT"
[ -e "$RBASE" ] || git -C "$MAIN_REPO" worktree add -q --detach "$RBASE" "$CODE_COMMIT"
# the overlay's other repositories get a detached base checkout at their current HEAD, so `where`
# reports no repo_missing; the replayed change does not touch them
python3 -I - "$CONFIG" "$REPO" <<'EOF2' | while read -r OTHER OTHER_REL; do
import re,sys
t=open(sys.argv[1]).read()
for m in re.finditer(r"^  (\w[\w.-]*):\n(?:    #.*\n)*    path:\s*(\S+)",t,re.M):
    if m.group(1)!=sys.argv[2]: print(m.group(1),m.group(2))
EOF2
  OTHER_AT="$RHOME/$(inside "$OTHER_REL" "$OTHER")"
  [ -e "$OTHER_AT" ] && continue
  case "$OTHER_REL" in /*) SRC="$OTHER_REL";; *) SRC="$HOME_DIR/$OTHER_REL";; esac; [ -d "$SRC" ] || SRC="$HOME/src/$OTHER"
  [ -d "$SRC" ] || { echo "no checkout of $OTHER to add a base worktree to; where will report repo_missing" >&2; continue; }
  OCOMMON=$(git -C "$SRC" rev-parse --git-common-dir); case "$OCOMMON" in /*) ;; *) OCOMMON="$SRC/$OCOMMON";; esac
  git -C "$(dirname "$(cd "$OCOMMON" && pwd)")" worktree add -q --detach "$OTHER_AT" "$(git -C "$SRC" rev-parse HEAD)"
  echo "base checkout of $OTHER: $OTHER_AT"
done

# --- the change's parent (change.json `from`) is a live branch the done step merges into: the replay
# gets its own, the parent as it stood when the cycle's plan began
FROM=$(python3 -I -c "import json,sys;print(json.load(open(sys.argv[1])).get('from') or '')" "$HOME_DIR/$CHDIR/change.json")
RFROM=""
if [ -n "$FROM" ] && git -C "$MAIN_REPO" rev-parse -q --verify "refs/heads/$FROM" >/dev/null; then
  RFROM="$BR-parent"
  git -C "$MAIN_REPO" branch "$RFROM" "$(git -C "$MAIN_REPO" rev-list -1 --first-parent --before="$PLAN_AT" "$FROM")"
fi

# --- rewrite the original's absolute paths in the rewound record, commit on the replay branch -----
# The change's own change.json also names the replay branch: the execute check reads the change's
# `Merge task` commits from that branch, and the original's branch holds the original cycle's merges.
python3 -I - "$RHOME" "$HOME_DIR" "$RHOME/$CHDIR/change.json" "$BR" "$RFROM" <<'EOF'
import json,os,sys
new,old,change_json,branch,rfrom=sys.argv[1:6]
n=0
for root,_,files in os.walk(os.path.join(new,".orchestrator")):
    for f in files:
        if f not in ("state.json","change.json"): continue
        p=os.path.join(root,f); t=open(p).read()
        if old in t: open(p,"w").write(t.replace(old,new)); n+=1
print(f"rewrote the original home path in {n} state/change file(s)")
d=json.load(open(change_json))
if d.get("branch")!=branch:
    d["branch"]=branch; open(change_json,"w").write(json.dumps(d,indent=2)+"\n")
    print(f"change.json branch -> {branch}")
if rfrom:
    d=json.load(open(change_json)); d["from"]=rfrom; open(change_json,"w").write(json.dumps(d,indent=2)+"\n")
    print(f"change.json from -> {rfrom}")
EOF
# the replay's overlay: repository paths that leave the home name .repos/<repo>; a script of the home's
# pinned orchestrate named by absolute path (compare:) is the tree's under test
python3 -I - "$RHOME/.claude/orchestrator/config.yaml" "$HOME_DIR" "$RHOME" "$SKILLS" <<'EOF'
import re,sys
p,old,new,skills=sys.argv[1:5]; t=open(p).read(); o=t
out=[]; cur=None
for line in t.splitlines(keepends=True):
    m=re.match(r"^  (\w[\w.-]*):\s*$",line)
    if m: cur=m.group(1)
    m2=re.match(r"^(    path:\s*)(\S+)(.*)$",line.rstrip("\n"))
    if m2 and cur and (m2.group(2).startswith("/") or m2.group(2).startswith("..")):
        line=f"{m2.group(1)}.repos/{cur}{m2.group(3)}   # replay: was {m2.group(2)}\n"
    m3=re.match(r"^(code-root:\s*)(\S+)(.*)$",line.rstrip("\n"))
    if m3 and (m3.group(2).startswith("/") or m3.group(2).startswith("..")):
        sys.exit("code-root leaves the home; not handled")
    out.append(line)
t="".join(out)
if skills: t=t.replace(f"{old}/.claude/skills/orchestrate/", f"{skills}/orchestrate/")
t=t.replace("~/.claude/skills/orchestrate/", f"{skills}/orchestrate/") if skills else t
t=t.replace(old,new).replace("~"+old[len(__import__("os").path.expanduser("~")):], new)
if t!=o: open(p,"w").write(t); print("rewrote the replay overlay (repository paths, the home, skill scripts)")
EOF
git -C "$RHOME" -c user.name=replay -c user.email=replay@localhost commit -q -am "replay: home paths and the change's branch point at the replay" || true

# --- moving the home to the tree under test: an open decision ask with no :SORTED: is the user's
# (home.org, moving a home from 26.11.2 to a later tag: one asks.py set per ask)
if [ -n "$SKILLS" ] && [ -f "$SKILLS/orchestrate/scripts/asks.py" ]; then
  for f in $(grep -l -E '^:KIND:[[:space:]]+decision' "$RHOME/$CHDIR"/inbox/*.org 2>/dev/null || true); do
    grep -q -E '^:STATUS:[[:space:]]+open' "$f" || continue
    grep -q '^:SORTED:' "$f" && continue
    ID=$(sed -n 's/^:ID:[[:space:]]*//p' "$f" | head -1)
    (cd "$RHOME" && python3 "$SKILLS/orchestrate/scripts/asks.py" --change "$CHANGE" set "$ID" sorted=left) && echo "sorted=left: $ID"
  done
  git -C "$RHOME" -c user.name=replay -c user.email=replay@localhost commit -q -am "replay: open decision asks raised before any sort are the user's (sorted=left)" 2>/dev/null || true
fi

# --- the overlay's worktree.init, as execute runs it for a worktree ------------------------------
WT_INIT=$(sed -n 's/^  init:[[:space:]]*//p' "$CONFIG" | head -1 | sed 's/[[:space:]]*#.*$//' | tr -d "\"'")
RUNTIME_INIT=none
if [ -n "$WT_INIT" ]; then
  # A hook that links installed dependencies from a checkout that has them (as link-node-modules.sh
  # does) finds none in a fresh replay: the base checkout gets the original checkout's node_modules
  # first, as APFS clones (cp -c: copy-on-write, the original only read), so the change's worktree
  # and the replay's task worktrees link from a checkout with real directories, as the original's did.
  # They are the original's as installed now, not as at the code commit; a task that changes
  # dependencies installs for real.
  # The change's worktree too: it is the code root ($CODE_ROOT) the task worktrees' hooks link from,
  # and a hook that looks for directories (find -type d) sees nothing in a checkout of links.
  for seed in "$RBASE" "$RCODE"; do
    [ "$seed" != "$REPO_CHECKOUT" ] || continue
    (cd "$REPO_CHECKOUT" && find . -maxdepth 4 -type d -name node_modules -not -path '*/node_modules/*' -prune -print) |
    while read -r rel; do
      r=${rel#./}; [ -e "$seed/$r" ] && continue
      mkdir -p "$(dirname "$seed/$r")"
      cp -cR "$REPO_CHECKOUT/$r" "$seed/$r" 2>/dev/null || cp -R "$REPO_CHECKOUT/$r" "$seed/$r"
      echo "seeded $seed/$r from $REPO_CHECKOUT"
    done
  done
  # As the skill runs it (home.py _run_worktree_init, flows/execute.md § 1): a shell command in the
  # worktree, its variables expanded, seeing ORCH_HOME, ORCH_CHANGE, ORCH_REPO, ORCH_WORKTREES and
  # CODE_ROOT (the base checkout). A bare relative path is the home's script, else the repository's,
  # as before. The base checkout first, so the change's worktree can link from it.
  for d in "$RBASE" "$RCODE"; do
    HOOK="$WT_INIT"
    case "$WT_INIT" in
      /*|*'$'*) ;;
      *) if [ -f "$RHOME/$WT_INIT" ]; then HOOK="$RHOME/$WT_INIT"; elif [ -f "$d/$WT_INIT" ]; then HOOK="$d/$WT_INIT"; fi;;
    esac
    (cd "$d" && git submodule update --init -q 2>/dev/null) || true
    if (cd "$d" && ORCH_HOME="$RHOME" ORCH_CHANGE="$CHANGE" ORCH_REPO="$REPO" ORCH_WORKTREES="$RHOME/.worktrees" \
          CODE_ROOT="$RBASE" bash -c "$HOOK" </dev/null); then
      [ "$RUNTIME_INIT" = failed ] || RUNTIME_INIT=ok
    else RUNTIME_INIT=failed; fi
  done
fi

write_answers "$CYDIR" "$CYCLE" "$SCRATCH/replay/answers.org"

# --- notes ---------------------------------------------------------------------------------------
ENC=$(printf '%s' "$RHOME" | sed 's#[/ .]#-#g')
NOW=$(date -u +%Y-%m-%dT%H:%M:%SZ)
cat > "$SCRATCH/replay/replay.json" <<EOF
{"arm": "$ARM", "cycle": "$CYCLE", "change": "$CHANGE", "repo": "$REPO", "created_at": "$NOW",
 "original_home": "$HOME_DIR", "home_commit": "$HOME_COMMIT", "code_commit": "$CODE_COMMIT", "code_commit_how": "$CODE_HOW",
 "replay_home": "$RHOME", "replay_code_root": "$RCODE", "replay_base_checkout": "$RBASE", "replay_branch": "$BR",
 "skills_tree": "$SKILLS", "skills_branch": "$SKILLS_BRANCH", "skills_commit": "$SKILLS_COMMIT",
 "main_repo": "$MAIN_REPO", "transcripts_dir": "$HOME/.claude/projects/$ENC", "worktree_init_result": "$RUNTIME_INIT"}
EOF
cat > "$SCRATCH/replay/REPLAY.org" <<EOF
#+TITLE: Replay of $CYCLE ($CHANGE), arm "$ARM"
#+OPTIONS: ^:{} -:nil

Prepared $NOW by evals/replay/replay-change-cycle.sh. The original home and its worktrees were not modified.

* Rewind points
| home   | $HOME_DIR at $HOME_COMMIT (parent of the first commit naming the cycle) |
| code   | $MAIN_REPO at $CODE_COMMIT ($CODE_HOW) |
| branch | $BR in both repositories |
| change worktree | $RCODE |
| base checkout   | $RBASE (detached) |

* Run
1. Start the session: =$SCRATCH/replay/run.sh= (skills =${SKILLS:-not set}= at =${SKILLS_COMMIT:-?}=; it refuses if the tree has moved
   or has uncommitted changes, and sends the first prompt itself). Without =--skills=: =bin/skill-dev -w <tree>= from =$RHOME=.
2. Nothing else in the session first: its transcript is the measurement.
3. Answer questions from =answers.org= where the record has an answer; note any question the record does not cover and what you answered.
4. Stop when the cycle closes. Do not archive the change.
5. Transcripts land in =$HOME/.claude/projects/$ENC=.

* Cleanup, afterwards
- =git -C $MAIN_REPO worktree remove --force $RCODE=; =git -C $MAIN_REPO worktree remove --force $RBASE=; =git -C $MAIN_REPO branch -D $BR=
- Task branches the replay created: =git -C $MAIN_REPO branch --list 'task-*'= (delete only the ones created after $NOW)
- the base checkouts of the overlay's other repositories are worktrees of those repositories: after =rm -rf= of the scratch, run =git worktree prune= in each
- =git -C $MAIN_REPO branch -D $BR-parent= (when prepared)
- =rm -rf $SCRATCH=

* Notes
(what happened that the tools cannot see)
EOF
if [ -n "$SKILLS" ]; then
cat > "$SCRATCH/replay/run.sh" <<EOF
#!/usr/bin/env bash
# Run arm "$ARM" of the $CYCLE replay: the skills tree must be at the commit it was prepared with.
set -euo pipefail
head=\$(git -C "$SKILLS" rev-parse HEAD)
[ "\$head" = "$SKILLS_COMMIT" ] || { echo "$SKILLS is at \$head, prepared at $SKILLS_COMMIT" >&2; exit 1; }
[ -z "\$(git -C "$SKILLS" status --porcelain)" ] || { echo "$SKILLS has uncommitted changes" >&2; exit 1; }
cd "$RHOME"
exec "$SKILL_DEV" -w "$SKILLS" "/dev:orchestrate Run the next cycle for the change $CHANGE."
EOF
chmod +x "$SCRATCH/replay/run.sh"
fi
echo "replay home:   $RHOME"; echo "home commit:   $HOME_COMMIT"; echo "code commit:   $CODE_COMMIT ($CODE_HOW)"
echo "change tree:   $RCODE"; echo "base checkout: $RBASE"; echo "worktree.init: ${WT_INIT:-none} -> $RUNTIME_INIT"
echo "notes:         $SCRATCH/replay/REPLAY.org"
[ -z "$SKILLS" ] || echo "run:           $SCRATCH/replay/run.sh  (skills $SKILLS_BRANCH ${SKILLS_COMMIT:0:7})"
echo "evaluate:      $HERE/replay-eval.py $SCRATCH [other arms' scratch dirs]"
