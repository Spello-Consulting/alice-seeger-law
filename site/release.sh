#!/usr/bin/env bash
# Choose which version is on the public site. Each commit on the "live" branch is one publish.
#   site/release.sh publish           put the current main branch online
#   site/release.sh undo              go back to the version before the last publish
#   site/release.sh list              show recent publishes
#   site/release.sh restore <commit>  put back any version from the list
set -euo pipefail
cd "$(dirname "$0")/.."
git fetch -q origin main
live=
if git ls-remote --exit-code --heads origin live >/dev/null; then
  git fetch -q origin live; live=$(git rev-parse FETCH_HEAD)
fi
main=$(git rev-parse origin/main)

# The website from an older version, with today's publishing setup, so an undo never brings back old settings.
website() { # <version>
  local setup=(.github site/upload.py) index
  index=$(mktemp -d)/index
  GIT_INDEX_FILE=$index git read-tree "$1"
  GIT_INDEX_FILE=$index git rm -rq --cached --ignore-unmatch -- "${setup[@]}"
  git ls-tree -r "$main" -- "${setup[@]}" | GIT_INDEX_FILE=$index git update-index --index-info
  GIT_INDEX_FILE=$index git write-tree
  rm -r "$(dirname "$index")"
}

release() { # <version> <message>
  local tree new; tree=$(website "$1")
  if [ -n "$live" ] && [ "$tree" = "$(git rev-parse "$live^{tree}")" ]; then
    echo "That version is already live. Nothing to do."; return
  fi
  new=$(git commit-tree "$tree" -p "${live:-$main}" -m "$2")
  git push -q origin "$new:refs/heads/live"
  echo "Sent to the live branch as ${new:0:7}. GitHub is now uploading it."
}
need_live() { [ -n "$live" ] || { echo "Nothing has been published yet." >&2; exit 1; }; }

case "${1:-}" in
  publish) release "$main" "Publish ${main:0:7}: $(git log -1 --format=%s "$main")" ;;
  undo) need_live
    prev=$(git rev-parse -q --verify "$live~1^{commit}") || { echo "No earlier version." >&2; exit 1; }
    [ -n "$(git log -1 --format=%s "$prev" | grep -E '^(Publish|Restore) ' || true)" ] || { echo "No earlier publish to go back to." >&2; exit 1; }
    release "$prev" "Restore ${prev:0:7}: undo the last publish" ;;
  list) need_live; git log --first-parent --date=short --format='%h  %ad  %s' --grep='^Publish ' --grep='^Restore ' -15 "$live" ;;
  restore) need_live
    want=$(git rev-parse --verify "${2:?Give a commit from the list}^{commit}")
    git merge-base --is-ancestor "$want" "$live" || { echo "That version was never published." >&2; exit 1; }
    release "$want" "Restore ${want:0:7}" ;;
  *) sed -n '2,6s/^# *//p' "$0"; exit 1 ;;
esac
