#!/usr/bin/env bash
# Build the site and publish it to GitHub Pages: https://moogah.github.io/orchestrate/
#
#   orchestrate/docs/pages/publish.sh
#
# The site is the pages of docs/ (the landing page and the longer account, from their org files) with the spec
# pages under specs/. Nothing generated is kept in git: the spec pages (*.html, *.data.js) are built from the
# trials' kept results (evals/results/), which are local and not in git (decided 2026-11-14), and docs/_site/ is
# built from them and the org files. This script runs build.py, then docs/site.py (which needs pandoc), then
# replaces gh-pages with one commit holding docs/_site/; its message names the commits the build read. Old
# versions are not kept, so the repository does not grow with each publish. It pushes gh-pages only, never the
# branch you are on. build.py, site.py, the templates and the org files must be committed, so the commit named
# is what built the site.
# The site is public; the pages quote the eval trials (decided 2026-11-14). Until 2026-12-10 the spec pages were
# published from, and served at, moogah/claude_skills, and until the landing page they were the site's root.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
dir=orchestrate/docs/pages
[ -z "$(git status --porcelain -- "$dir" orchestrate/docs/specs orchestrate/docs/glossary.org docs)" ] \
  || { echo "uncommitted changes in $dir, docs/, the specs or the glossary; commit them first" >&2; exit 1; }
python3 "$dir/build.py"
python3 docs/site.py
site=docs/_site
evals=$(sed -n 's/^ *"evals_head": "\(.*\)",$/\1/p' "$dir"/execute.data.js | head -1)
idx=$(mktemp)
trap 'rm -f "$idx"' EXIT
rm -f "$idx"
add() { GIT_INDEX_FILE="$idx" git update-index --add --cacheinfo "100644,$(git hash-object -w "$1"),$2"; }
while IFS= read -r f; do
  add "$site/$f" "$f"
done < <(cd "$site" && find . -type f | sed 's|^\./||' | sort)
tree=$(GIT_INDEX_FILE="$idx" git write-tree)
if git fetch -q origin gh-pages 2>/dev/null && [ "$(git rev-parse origin/gh-pages^{tree})" = "$tree" ]; then
  echo "gh-pages already has these pages"; exit 0
fi
commit=$(git commit-tree "$tree" -m "site built from $(git rev-parse --abbrev-ref HEAD) $(git rev-parse --short HEAD), evals ${evals:-unknown}")
git push -q --force origin "${commit}:refs/heads/gh-pages"
echo "published ${commit:0:7} -> https://moogah.github.io/orchestrate/ (live in a minute or two)"
