#!/usr/bin/env bash
# Required before social APIs: reuse both tools or install the signed Ubuntu package.
set -euo pipefail

if command -v ffprobe >/dev/null && command -v ffmpeg >/dev/null; then
  ffprobe -version >/dev/null
  ffmpeg -version >/dev/null
  exit 0
fi

set --
ubuntu_sources=/etc/apt/sources.list.d/ubuntu.sources
if [[ -f "$ubuntu_sources" ]]; then
  # Optional vendor repositories can fail independently of Ubuntu (Microsoft403,
  # 13December). Use the image's existing Ubuntu source and its Signed-By keys.
  # No source/key file is edited and apt-secure/TLS checks remain enabled.
  empty_sources=$(mktemp -d "${RUNNER_TEMP:-${TMPDIR:-/tmp}}/social-apt.XXXXXX")
  trap 'rmdir "$empty_sources"' EXIT
  set -- -o "Dir::Etc::sourcelist=$ubuntu_sources" -o "Dir::Etc::sourceparts=$empty_sources"
fi

for attempt in 1 2; do
  if sudo timeout 180 apt-get "$@" update -qq &&
     sudo timeout 240 apt-get "$@" install -y -qq ffmpeg; then
    break
  fi
  echo "apt attempt $attempt failed; retrying with the same verified sources"
  sleep 15
done

# Installation success is insufficient if either executable is missing/broken.
command -v ffprobe
command -v ffmpeg
ffprobe -version >/dev/null
ffmpeg -version >/dev/null
