#!/usr/bin/env bash
# The tests as the publisher runs them: only pillow, numpy, certifi and ffmpeg. One failing test stops every post on every account
# (22 December, and again 26 December 17:52 to 18:56 UTC: a test needed soundfile, which is here and not there).
#   check_clean.sh        about a minute, four lanes; the last line is ALL GREEN or the tests that fail
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
W="$(git -C "$HERE" rev-parse --show-toplevel)" && cd "$W" || exit 2
for d in $(git ls-tree -d --name-only HEAD social-cloud-backup/); do  # a small clone lacks folders of code: names only, no media
  case "$d" in */queue|*/research|*/editorial) ;; *) [ -d "$d" ] || git sparse-checkout add "$d" ;; esac
done
V="${CLEAN_ENV:-/tmp/publisher-env}"
"$V/bin/python" -c "import PIL, numpy, certifi" 2>/dev/null || { python3 -m venv "$V" && "$V/bin/pip" install -q pillow numpy certifi 2>/dev/null; }
"$V/bin/python" -c "import PIL, numpy, certifi" || { echo "NOT CHECKED: the clean environment could not be made, do not push code"; exit 2; }
L="$(mktemp -d)" && cd social-cloud-backup || exit 2
for lane in 0 1 2 3; do
  mods="$(ls test_*.py | awk -v l=$lane 'NR%4==l{sub(/\.py$/,"");print}')"
  ( "$V/bin/python" -m unittest $mods > "$L/$lane" 2>&1; echo "exit $?" >> "$L/$lane" ) &
done
wait
grep -hE "^(ERROR|FAIL): " "$L"/? && bad=1 || bad=0
grep -hc "^exit 0$" "$L"/? | grep -qx 0 && bad=1
[ "$bad" = 0 ] && echo "ALL GREEN: $(grep -hE '^Ran ' "$L"/? | awk '{n+=$2} END {print n}') tests in the publisher's environment" || { echo "RED, do not push: $L"; exit 1; }
