#!/usr/bin/env bash
# Commit the prepared days, run the tests as the publisher does and push to codex/social-cloud-backup (merge, never force).
#   publish.sh "message" path [path ...]   (paths relative to the repository root)
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
W="$(git -C "$HERE" rev-parse --show-toplevel 2>/dev/null || (cd "$HERE/../social" && pwd -P))"
MSG="$1"; shift
cd "$W"
git add --sparse -- "$@" 2>/dev/null || git add -- "$@"
git -c user.name="Emanuel Conti" commit -q -m "$MSG" -m "${COMMIT_TRAILERS:-}"
checked=""
for i in 1 2 3 4; do
  timeout 300 git fetch -q origin codex/social-cloud-backup || { sleep $((i * 5)); continue; }
  if ! git -c user.name="Emanuel Conti" merge -q --no-edit FETCH_HEAD; then
    # somebody queued films in the same minutes: the queue is merged item by item; the tables (.gitattributes) keep the rows of both
    if [ "$(git diff --name-only --diff-filter=U)" = "social-cloud-backup/queue.json" ] && python3 "$HERE/merge_queue.py"; then
      git -c user.name="Emanuel Conti" commit -q --no-edit
    else
      echo "NOT PUSHED: merge these by hand, keep what both sides wrote, git add, git commit --no-edit, then publish again:"; git diff --name-only --diff-filter=U; exit 1
    fi
  fi
  # what goes out is what was tested: again only if the merge brought new code
  if [ -z "$checked" ] || git diff --name-only "$checked" HEAD | grep -qE '\.(py|sh|ya?ml|html|js)$'; then
    bash "$HERE/check_clean.sh" || { echo "NOT PUSHED: fix it first, a failing test stops every post on every account"; exit 1; }
    checked="$(git rev-parse HEAD)"
  fi
  timeout 300 git push -q origin HEAD:codex/social-cloud-backup && { git log --oneline -1; exit 0; }
  sleep $((i * 5))
done
echo "push failed"; exit 1
