#!/usr/bin/env bash
# Show committed work in the preview: send it to main, wait for the preview to be rebuilt, print the address.
set -euo pipefail
cd "$(dirname "$0")/.."

if [ -n "$(git status --porcelain)" ]; then
  echo "There are uncommitted changes. Commit them first." >&2; exit 1
fi
git fetch -q origin main
git merge -q --no-edit FETCH_HEAD
python3 site/build.py
git push -q origin HEAD:refs/heads/main

# The address follows whoever owns the repository.
address=$(git remote get-url origin | sed -E 's#/*$##; s#\.git$##' |
  awk -F'[/:]' '{ print "https://" tolower($(NF-1)) ".github.io/" $NF "/" }')

# The gh-pages branch holds the built site. Wait until it matches this build.
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
want=$(export GIT_INDEX_FILE="$tmp/index"; git --work-tree=site/dist add -Af . && git write-tree)
for _ in $(seq 1 "${PREVIEW_TRIES:-30}"); do
  git fetch -q origin gh-pages
  if [ "$(git rev-parse 'FETCH_HEAD^{tree}')" = "$want" ]; then
    echo "Preview rebuilt. It can take another minute or two to appear: $address"; exit 0
  fi
  sleep "${PREVIEW_WAIT:-10}"
done
echo "Sent, but the preview has not been rebuilt. Check the 'Update preview' run on GitHub. Address: $address" >&2
exit 1
