#!/usr/bin/env bash
# Required before social APIs: reuse both tools, install the signed Ubuntu package, or take them from conda-forge.
set -euo pipefail

if command -v ffprobe >/dev/null && command -v ffmpeg >/dev/null; then
  ffprobe -version >/dev/null
  ffmpeg -version >/dev/null
  exit 0
fi

apt=()
ubuntu_sources=/etc/apt/sources.list.d/ubuntu.sources
if [[ -f "$ubuntu_sources" ]]; then
  # Optional vendor repositories can fail independently of Ubuntu (Microsoft403,
  # 13December). Use the image's existing Ubuntu source and its Signed-By keys.
  # No source/key file is edited and apt-secure/TLS checks remain enabled.
  empty_sources=$(mktemp -d "${RUNNER_TEMP:-${TMPDIR:-/tmp}}/social-apt.XXXXXX")
  trap 'rmdir "$empty_sources"' EXIT
  apt=(-o "Dir::Etc::sourcelist=$ubuntu_sources" -o "Dir::Etc::sourceparts=$empty_sources")
fi

from_ubuntu() {  # seconds allowed for the update and for the install (they usually take 16 to 52 in all)
  # Bash 3.2 treats an empty array as unset under nounset. Preserve zero arguments
  # on legacy images while keeping each configured Ubuntu option separately quoted.
  sudo timeout "$1" apt-get ${apt[@]+"${apt[@]}"} update -qq && sudo timeout "$2" apt-get ${apt[@]+"${apt[@]}"} install -y -qq ffmpeg
}

# Second source, about 10 seconds: on 22, 24 and 25 December 2026 the Ubuntu mirror did not answer and each time a whole
# publishing run was lost. The installer is pinned by its SHA-256 and itself checks the hash of every conda-forge package.
from_conda_forge() {
  local tools file=micromamba-2.10.0-1.tar.bz2
  tools=$(mktemp -d "${RUNNER_TEMP:-${TMPDIR:-/tmp}}/social-media.XXXXXX") &&
    curl -fsSL --retry 2 --max-time 60 -o "$tools/$file" "https://conda.anaconda.org/conda-forge/linux-64/$file" &&
    echo "ac4e93e4e20c41525042e7c789efc6a3a615a954dfed52afebe83ddafe4199ad  $tools/$file" | sha256sum -c --quiet - &&
    tar -xjf "$tools/$file" -C "$tools" bin/micromamba &&
    MAMBA_ROOT_PREFIX="$tools/root" timeout 240 "$tools/bin/micromamba" create -y -q -p "$tools/env" --override-channels -c conda-forge ffmpeg &&
    sudo ln -sf "$tools/env/bin/ffmpeg" "$tools/env/bin/ffprobe" /usr/local/bin/
}

if ! from_ubuntu 90 150; then
  echo "apt attempt 1 failed; trying conda-forge"
  if ! from_conda_forge; then
    echo "conda-forge failed; last attempt with the same verified Ubuntu sources"
    sleep 15
    from_ubuntu 180 240 || echo "apt attempt 2 failed"
  fi
fi

# Installation success is insufficient if either executable is missing/broken.
command -v ffprobe
command -v ffmpeg
ffprobe -version >/dev/null
ffmpeg -version >/dev/null
