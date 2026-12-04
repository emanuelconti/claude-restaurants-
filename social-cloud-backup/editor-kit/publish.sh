#!/usr/bin/env bash
# Commit the prepared days and push to codex/social-cloud-backup (merge, never force).
#   publish.sh "message" path [path ...]   (paths relative to the repository root)
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
W="$(git -C "$HERE" rev-parse --show-toplevel 2>/dev/null || (cd "$HERE/../social" && pwd -P))"
MSG="$1"; shift
cd "$W"
git add --sparse -- "$@" 2>/dev/null || git add -- "$@"
git -c user.name="Emanuel Conti" commit -q -m "$MSG" -m "${COMMIT_TRAILERS:-}"
for i in 1 2 3 4; do
  timeout 300 git fetch -q origin codex/social-cloud-backup && \
  git -c user.name="Emanuel Conti" merge -q --no-edit FETCH_HEAD && \
  timeout 300 git push -q origin HEAD:codex/social-cloud-backup && { git log --oneline -1; exit 0; }
  sleep $((i * 5))
done
echo "push failed"; exit 1
