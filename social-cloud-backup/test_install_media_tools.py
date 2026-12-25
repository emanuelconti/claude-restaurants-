"""Runner vendor-repository failures must not disable verified media preflights."""
import hashlib
import io
import os
from pathlib import Path
import re
import shutil
import subprocess
import tarfile
import tempfile
import unittest

SCRIPT = Path(__file__).with_name('install-media-tools.sh')
PINNED = re.compile(r'\b[0-9a-f]{64}\b')
UNPACK = ('sha256sum', 'tar', 'bzip2', 'mkdir', 'ln', 'cp')


class MediaToolInstall(unittest.TestCase):
    def run_install(self, *, existing=False, ubuntu=True, update_fail=False, missing='', allow_default=False, second=''):
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            bins = root / 'bin'
            bins.mkdir()
            log = root / 'apt.log'
            source = root / 'ubuntu.sources'
            if ubuntu:
                source.write_text('Types: deb\nURIs: https://archive.ubuntu.com/ubuntu\n'
                                  'Suites: resolute\nComponents: main universe\n'
                                  'Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg\n')
            original_source = source.read_bytes() if ubuntu else None
            for name in ('mktemp', 'rmdir', 'chmod') + (UNPACK if second else ()):
                (bins / name).symlink_to(shutil.which(name))
            def executable(name, text):
                p = bins / name
                p.write_text('#!/bin/bash\n' + text)
                p.chmod(0o755)
            executable('sleep', 'exit 0\n')
            if existing:
                for name in ('ffprobe', 'ffmpeg'):
                    executable(name, 'exit 0\n')
            text = SCRIPT.read_text().replace('/etc/apt/sources.list.d/ubuntu.sources', str(source))
            if second:  # conda-forge answers with a small archive whose program "installs" both tools
                made = b'''#!/bin/bash
printf 'micromamba %s\\n' "$*" >> "$SOCIAL_TEST_LOG"
mkdir -p "$5/bin"
for tool in ffprobe ffmpeg; do printf '#!/bin/bash\\nexit 0\\n' > "$5/bin/$tool"; chmod +x "$5/bin/$tool"; done
'''
                with tarfile.open(root / 'pack', 'w:bz2') as pack:
                    member = tarfile.TarInfo('bin/micromamba')
                    member.size, member.mode = len(made), 0o755
                    pack.addfile(member, io.BytesIO(made))
                pinned = PINNED.search(text).group()
                if second == 'genuine':
                    text = text.replace(pinned, hashlib.sha256((root / 'pack').read_bytes()).hexdigest())
                executable('curl', 'while [[ "$1" != -o ]]; do shift; done; exec cp "$SOCIAL_TEST_PACK" "$2"\n')
                executable('timeout', 'shift; exec "$@"\n')
            executable('sudo', r'''
printf '%s\n' "$*" >> "$SOCIAL_TEST_LOG"
if [[ "$1" == ln ]]; then exec ln -sf "$3" "$4" "$SOCIAL_TEST_BIN/"; fi
case "$*" in
  *AllowUnauthenticated*|*AllowInsecure*|*Verify-Peer=false*) exit 97 ;;
esac
if [[ "$*" == *" update "* ]]; then
  if [[ "$SOCIAL_TEST_UPDATE_FAIL" == 1 ]]; then exit 100; fi
  if [[ "$*" != *"Dir::Etc::sourcelist="* && "$SOCIAL_TEST_ALLOW_DEFAULT" != 1 ]]; then
    echo 'E: optional vendor repository403' >&2; exit 100
  fi
  for option in "$@"; do
    case "$option" in
      Dir::Etc::sourceparts=*)
        directory=${option#*=}
        [[ -d "$directory" ]] || exit 98
        shopt -s nullglob
        files=("$directory"/*)
        [[ ${#files[@]} == 0 ]] || exit 99 ;;
    esac
  done
fi
if [[ "$*" == *" install "* ]]; then
  for tool in ffprobe ffmpeg; do
    [[ "$tool" == "$SOCIAL_TEST_MISSING" ]] && continue
    printf '#!/bin/bash\nexit 0\n' > "$SOCIAL_TEST_BIN/$tool"
    chmod +x "$SOCIAL_TEST_BIN/$tool"
  done
fi
exit 0
''')
            script = root / 'install.sh'
            script.write_text(text)
            env = dict(os.environ, PATH=str(bins), RUNNER_TEMP=str(root), SOCIAL_TEST_BIN=str(bins),
                       SOCIAL_TEST_LOG=str(log), SOCIAL_TEST_UPDATE_FAIL=str(int(update_fail)),
                       SOCIAL_TEST_ALLOW_DEFAULT=str(int(allow_default)), SOCIAL_TEST_MISSING=missing,
                       SOCIAL_TEST_PACK=str(root / 'pack'))
            result = subprocess.run(['/bin/bash', str(script)], env=env, capture_output=True, text=True, timeout=10)
            calls = log.read_text().splitlines() if log.exists() else []
            if ubuntu:
                self.assertEqual(source.read_bytes(), original_source, 'Never rewrite trust/source configuration')
            return result, calls

    def test_existing_tools_need_no_apt(self):
        result, calls = self.run_install(existing=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(calls, [])

    def test_signed_ubuntu_source_avoids_optional_vendor_403(self):
        result, calls = self.run_install()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(calls), 2)
        self.assertTrue(all('Dir::Etc::sourcelist=' in c and 'Dir::Etc::sourceparts=' in c for c in calls))
        self.assertIn(' install -y -qq ffmpeg', calls[-1])

    def test_official_source_failure_still_stops_before_media_apis(self):
        result, calls = self.run_install(update_fail=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(len(calls), 2)
        self.assertTrue(all(' update ' in c for c in calls))

    @unittest.skipUnless(all(map(shutil.which, UNPACK)), 'needs the usual unpacking tools')
    def test_second_source_when_ubuntu_does_not_answer(self):
        result, calls = self.run_install(update_fail=True, second='genuine')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual([c.split()[0] for c in calls], ['timeout', 'micromamba', 'ln'])  # Ubuntu first, asked once
        self.assertIn('--override-channels -c conda-forge ffmpeg', calls[1])
        self.assertTrue(calls[2].endswith(' /usr/local/bin/'))

    @unittest.skipUnless(all(map(shutil.which, UNPACK)), 'needs the usual unpacking tools')
    def test_changed_download_is_never_run(self):
        result, calls = self.run_install(update_fail=True, second='changed')
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual([c.split()[0] for c in calls], ['timeout', 'timeout'])  # Ubuntu twice, the program never

    def test_missing_tool_after_install_is_not_success(self):
        for missing in ('ffprobe', 'ffmpeg'):
            with self.subTest(missing=missing):
                result, calls = self.run_install(missing=missing)
                self.assertNotEqual(result.returncode, 0)

    def test_legacy_image_without_deb822_uses_existing_apt_configuration(self):
        result, calls = self.run_install(ubuntu=False, allow_default=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(any('Dir::Etc::' in c for c in calls))


if __name__ == '__main__':
    unittest.main()
