#!/usr/bin/env bash
# One command, nothing to install by hand: puts three.js in a cache folder,
# checks ffmpeg, Python numpy and Playwright, and installs what is missing.
# Usage: bash social-cloud-backup/videokit3d/setup.sh [/tmp/vk3]
set -euo pipefail
CACHE="${1:-/tmp/vk3}"
HERE="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$CACHE"
cp "$HERE"/*.js "$HERE"/*.sh "$HERE"/examples/* "$CACHE"/ 2>/dev/null || true
cd "$CACHE"
[ -f package.json ] || npm init -y >/dev/null
[ -d node_modules/three ] || npm i --silent three@0.170.0
if ! node -e "require('playwright')" 2>/dev/null; then
  if [ -d "$(npm root -g)/playwright" ]; then ln -sfn "$(npm root -g)/playwright" node_modules/playwright; else npm i --silent playwright@1.48.2 && npx playwright install chromium; fi
fi
command -v ffmpeg >/dev/null || (apt-get install -y ffmpeg >/dev/null 2>&1 || pip install -q imageio-ffmpeg)
python3 -c "import numpy" 2>/dev/null || pip install -q numpy
# The voice of every voiced Reel (owner, 11 December 2026): Kokoro, free, no account. Installed for every
# Claude and Codex session that runs this script; the two model files go to ~/.cache/kokoro once.
python3 -c "import kokoro_onnx, soundfile" 2>/dev/null || pip install -q kokoro-onnx soundfile
# Owner, 12 December 2026: the published voice is Microsoft neural (edge-tts, host speech.platform.bing.com).
python3 -c "import edge_tts, certifi" 2>/dev/null || pip install -q edge-tts certifi
KD="${KOKORO_DIR:-$HOME/.cache/kokoro}"; mkdir -p "$KD"
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  if [ ! -s "$KD/$f" ]; then
    curl -sSfL -o "$KD/$f.part" "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f" && mv -f "$KD/$f.part" "$KD/$f" || echo "kokoro $f not downloaded"
  fi
done
cp "$HERE"/voicestory3d.html "$HERE"/voicestory.py "$CACHE"/ 2>/dev/null || true
mkdir -p assets fonts
# voicestory3d needs Inter; a cache made by other scenes may lack it (captions then fall back to a serif).
for f in Inter-latin.ttf InterTight-latin.ttf; do
  [ -s "fonts/$f" ] || cp "$(ls "$HERE"/../publishers/*/fonts/$f 2>/dev/null | head -1)" fonts/ 2>/dev/null || echo "font $f missing: run editor-kit/bootstrap.sh first"
done
echo "videokit3d ready in $CACHE"
