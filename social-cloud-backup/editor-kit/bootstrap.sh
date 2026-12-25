#!/usr/bin/env bash
# Photo posts and Reels of real footage only need the fonts (10 seconds):
#   bash social-cloud-backup/editor-kit/bootstrap.sh fonts
# Everything the older typographic days used, in any fresh session:
#   bash social-cloud-backup/editor-kit/bootstrap.sh [/tmp/edk]
# Needs: this repository checked out on codex/social-cloud-backup (the script
# fetches the branches that hold the fonts and logos), python3, node, ffmpeg.
# Layout it creates (the tools expect exactly this):
#   $SCR/social -> the repository     $SCR/spgen  mkday.py, sheet.py, days/
#   $SCR/vk3     videokit3d + reel3d  $SCR/pyenv  python with numpy + pillow
#   $SCR/cache   photo cache
set -euo pipefail
SCR="${1:-/tmp/edk}"
KIT="$(cd "$(dirname "$0")" && pwd)"
REPO="$(cd "$KIT/../.." && pwd)"
# Fonts and logos the renderers read (kept out of this branch; restored from
# the branches that track them, byte for byte). $1: only paths that hold it.
assets() {
  cd "$REPO"
  for br in $(grep "$1" "$KIT/assets.manifest" | awk '{print $2}' | sort -u); do git fetch -q --depth 1 origin "$br:refs/remotes/origin/$br" || true; done
  grep "$1" "$KIT/assets.manifest" | while read -r dest br src; do
    [ -f "$dest" ] && continue
    mkdir -p "$(dirname "$dest")"
    git show "origin/$br:$src" > "$dest"
  done
}
if [ "$SCR" = fonts ]; then assets /fonts/; echo "fonts ready"; exit 0; fi
mkdir -p "$SCR"/{spgen,cache/sp,cache/sin,cache/gms,cache/rk}
ln -sfn "$REPO" "$SCR/social"
cp "$KIT"/*.py "$KIT"/*.txt "$KIT"/*.json "$KIT"/days/*.py "$SCR/spgen/"
cp "$KIT/publish.sh" "$SCR/spgen/"
assets .
[ -x "$SCR/pyenv/bin/python" ] || python3 -m venv "$SCR/pyenv"
"$SCR/pyenv/bin/pip" install -q numpy pillow
bash "$REPO/social-cloud-backup/videokit3d/setup.sh" "$SCR/vk3" >/dev/null
cp "$REPO/social-cloud-backup/videokit3d"/{music3d.py,render.js} "$SCR/vk3/"
cp "$KIT/vk3/reel3d.py" "$KIT/vk3/reel3d.html" "$SCR/vk3/"
mkdir -p "$SCR/vk3/assets" "$SCR/vk3/cfg" "$SCR/vk3/sheets"
cp "$KIT"/vk3/*.png "$SCR/vk3/assets/"
(cd "$SCR/vk3" && (curl -s -o /dev/null localhost:8765 || (nohup python3 -m http.server 8765 >/dev/null 2>&1 &)))
echo "editor workspace ready in $SCR"
