#!/usr/bin/env python3
"""Mount a "real person + AI clips" Reel (owner, 24 December 2026): phone takes of a real person alternated with
2-3 clips made by hand in Google Flow (free, 50 credits a day), cut to 9:16 with big word-by-word captions,
a title banner on top and a closing call to action. Everything here is free and runs on a CPU.

    python3 flowkit/assemble.py --title "Nobody asks the strong friend" --cta "Send it to her" \
        --lang en --out /tmp/out/reel.mp4 take1.mov flow1.mp4 take2.mov flow2.mp4

The clips are joined in the order given. Speech is transcribed locally (faster-whisper, "small", int8) for the
word timings; --script corrects the words when the transcript mishears (same words, same order).
With --say "line one | line two" (one line per clip) every clip is heard on its own: the silence around the line is cut,
the captions show the written words at the moments they are spoken, and a clip that says something else is refused.
Writes reel.mp4, cover.jpg and words.json next to --out. It never publishes: queue it like any other Reel
with "ai_generated": true (YouTube and TikTok then declare it as AI; see SOCIAL_MARKET_RULES.md).
"""
from __future__ import annotations

import argparse
import difflib
import json
import os
import re
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
FONTS = HERE / 'fonts'
W, H, FPS = 1080, 1920, 30
SAME = 0.85  # how alike a clip and its line must be


def run(*cmd):
    subprocess.run(cmd, check=True)


def has_audio(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', path],
                         capture_output=True, text=True).stdout.strip()
    return bool(out)


def normalise(src, dst):
    """Any phone or Flow clip -> 1080x1920, 30 fps, stereo 48 kHz (silent track added when the clip has none)."""
    vf = f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1'
    if has_audio(src):
        run('ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-vf', vf, '-af', 'aresample=48000,loudnorm=I=-16:TP=-1.5:LRA=11',
            '-ac', '2', '-ar', '48000', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-c:a', 'aac', '-b:a', '192k', dst)
    else:
        run('ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-vf', vf,
            '-shortest', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-c:a', 'aac', '-b:a', '192k', dst)


def transcribe(video, lang, work):
    wav = os.path.join(work, 'a.wav')
    run('ffmpeg', '-y', '-loglevel', 'error', '-i', video, '-ac', '1', '-ar', '16000', wav)
    import numpy as np
    from faster_whisper import WhisperModel
    w = wave.open(wav)
    audio = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    model = WhisperModel(os.environ.get('FLOWKIT_WHISPER', 'small'), device='cpu', compute_type='int8')
    segs, _ = model.transcribe(audio, word_timestamps=True, language=lang, vad_filter=True)
    return [dict(w=x.word.strip(), a=round(x.start, 2), b=round(x.end, 2)) for s in segs for x in s.words if x.word.strip()]


def apply_script(words, script):
    """Keep the timings, take the spelling from the script when it has the same number of words."""
    sw = script.split()
    if len(sw) == len(words):
        for x, s in zip(words, sw):
            x['w'] = s
    else:
        print(f'script has {len(sw)} words, transcript {len(words)}: transcript spelling kept', file=sys.stderr)
    return words


def plain(word):
    return re.sub(r'\W', '', word.lower())


def place(written, heard):
    """The written words at the times of the heard ones, and how alike the two are (0 to 1)."""
    want, heard = [w for w in written.split() if plain(w)], [x for x in heard if plain(x['w'])]
    if not want or not heard:
        return [], 0.0
    a, b = [plain(w) for w in want], [plain(x['w']) for x in heard]
    alike = difflib.SequenceMatcher(None, ''.join(a), ''.join(b), autojunk=False).ratio()
    times = [None] * len(want)
    for i, j, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(n):
            times[i + k] = (heard[j + k]['a'], heard[j + k]['b'])
    k = 0
    while k < len(want):  # words heard differently share the time between their neighbours
        if times[k]:
            k += 1
            continue
        e = k
        while e < len(want) and not times[e]:
            e += 1
        start = times[k - 1][1] if k else heard[0]['a']
        step = max(0.0, (times[e][0] if e < len(want) else heard[-1]['b']) - start) / (e - k)
        for x in range(k, e):
            times[x] = (start + step * (x - k), start + step * (x - k + 1))
        k = e
    return [dict(w=w, a=t[0], b=t[1]) for w, t in zip(want, times)], alike


def cut_to_line(src, dst, line, lang, work, before=0.12, after=0.25, whole=False, swap=False):
    """One clip from its first to its last word; returns its captions (from 0) and its length.
    whole: nothing is cut, because the change happens before or after the words and the cut must fall on the pose.
    swap: a short whoosh on the first frame, where somebody or something has just changed."""
    heard = transcribe(src, lang, work)
    placed, alike = place(line, heard)
    if alike < SAME:
        sys.exit(f'refused: {alike:.0%} alike. The clip says "{" ".join(x["w"] for x in heard)}", the script "{line}". Generate it again.')
    if whole:
        whoosh = ('[0:a]aresample=48000,aformat=channel_layouts=stereo[v];anoisesrc=d=0.28:c=pink:r=48000:a=0.5,highpass=f=500,lowpass=f=6000,'
                  'afade=t=in:d=0.05,afade=t=out:st=0.08:d=0.2,aformat=channel_layouts=stereo[n];[v][n]amix=inputs=2:duration=first:normalize=0[a]')
        run('ffmpeg', '-y', '-loglevel', 'error', '-i', src, *(['-filter_complex', whoosh, '-map', '0:v', '-map', '[a]'] if swap else []),
            '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', dst)
        return placed, length(dst)
    start = max(0.0, placed[0]['a'] - before)
    run('ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{start:.3f}', '-i', src, '-t', f"{placed[-1]['b'] + after - start:.3f}",
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', dst)
    return [dict(w=x['w'], a=x['a'] - start, b=x['b'] - start) for x in placed], length(dst)


def split(scene, count, every, work):
    """The clips of a scene joined in Flow, one file each."""
    if abs(length(scene) - count * every) > every / 2:
        sys.exit(f'{scene} lasts {length(scene):.1f} s: not {count} clips of {every:g} s')
    out = []
    for k in range(count):
        out.append(os.path.join(work, f's{k}.mp4'))
        run('ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{k * every:.3f}', '-i', scene, '-t', f'{every:.3f}',
            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-c:a', 'aac', '-b:a', '192k', out[-1])
    return out


def length(path):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                                capture_output=True, text=True).stdout.strip())


def chunks(words, max_chars=16, max_words=3):
    """1-3 words on screen at a time, cut at punctuation, like the creator Reels."""
    out, cur = [], []
    for x in words:
        if cur and (len(' '.join(c['w'] for c in cur + [x])) > max_chars or len(cur) >= max_words):
            out.append(cur); cur = []
        cur.append(x)
        if re.search(r'[.!?,;:]$', x['w']):
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    return out


def ts(t):
    t = max(0.0, t)
    return f'{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}'


def esc(s):
    return s.replace('\\', '').replace('{', '(').replace('}', ')')


def ass(words, title, cta, duration, accent='&H0000E5FF&'):
    """ASS script: captions (white, black outline, the longest word of each group in yellow), title banner, CTA."""
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Anton,132,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,1,0,1,7,3,2,60,60,560,1
Style: Title,Anton,80,&H00FFFFFF,&H00FFFFFF,&H002A2AE0,&H002A2AE0,0,0,0,0,100,100,1,0,3,18,0,8,90,90,150,1
Style: Cta,Anton,104,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,1,0,3,26,0,8,80,80,150,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []  # the request takes the place of the title at the end: in the middle it covered the face
    if title:
        ev.append(f'Dialogue: 2,{ts(0)},{ts(duration - 2.6 if cta and duration > 5 else duration)},Title,,0,0,0,,{esc(title.upper())}')
    groups = chunks(words)
    for i, g in enumerate(groups):
        a = g[0]['a']
        b = groups[i + 1][0]['a'] if i + 1 < len(groups) else g[-1]['b'] + 0.4
        b = min(b, g[-1]['b'] + 0.6)
        key = max(g, key=lambda x: len(re.sub(r'\W', '', x['w'])))
        text = ' '.join((f'{{\\c{accent}}}{esc(x["w"].upper())}{{\\c&H00FFFFFF&}}' if x is key and len(g) > 1 else esc(x['w'].upper())) for x in g)
        ev.append(f'Dialogue: 1,{ts(a)},{ts(b)},Cap,,0,0,0,,{{\\fscx92\\fscy92\\t(0,90,\\fscx100\\fscy100)}}{text}')
    if cta:
        ev.append(f'Dialogue: 3,{ts(max(0, duration - 2.6))},{ts(duration)},Cta,,0,0,0,,{{\\fad(150,0)}}{esc(cta.upper())}')
    return head + '\n'.join(ev) + '\n'


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('clips', nargs='+')
    ap.add_argument('--title', default='')
    ap.add_argument('--cta', default='')
    ap.add_argument('--lang', default='en')
    ap.add_argument('--script', help='the spoken words, to fix the transcript spelling')
    ap.add_argument('--say', help='the line of each clip, in order, separated by |')
    ap.add_argument('--whole', action='store_true', help='with --say: keep every clip whole and put a whoosh on each swap (magic videos)')
    ap.add_argument('--every', type=float, help='one file joined in Flow: cut it every N seconds (8) into the clips of --say')
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    lines = [x.strip() for x in a.say.split('|')] if a.say else []
    if a.every and (len(a.clips) != 1 or not lines):
        ap.error('--every needs one file and --say')
    if lines and not a.every and len(lines) != len(a.clips):
        ap.error(f'{len(a.clips)} clips and {len(lines)} lines in --say')
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as work:
        parts, said, t = [], [], 0.0
        if a.every:
            a.clips = split(a.clips[0], len(lines), a.every, work)
        for k, c in enumerate(a.clips):
            p = os.path.join(work, f'p{k}.mp4'); normalise(c, p)
            if lines:
                q = os.path.join(work, f'q{k}.mp4')
                caps, n = cut_to_line(p, q, lines[k], a.lang, work, whole=a.whole, swap=k > 0)
                said += [dict(w=x['w'], a=round(x['a'] + t, 2), b=round(x['b'] + t, 2)) for x in caps]
                t, p = t + n, q
            parts.append(p)
        lst = os.path.join(work, 'list.txt')
        Path(lst).write_text(''.join(f"file '{p}'\n" for p in parts))
        base = os.path.join(work, 'base.mp4')
        run('ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', base)
        dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', base],
                                   capture_output=True, text=True).stdout.strip())
        words = said if lines else transcribe(base, a.lang, work)
        if a.script and not lines:
            words = apply_script(words, Path(a.script).read_text() if os.path.exists(a.script) else a.script)
        (out.parent / 'words.json').write_text(json.dumps(words, ensure_ascii=False, indent=0))
        sub = os.path.join(work, 'caps.ass')
        Path(sub).write_text(ass(words, a.title, a.cta, dur), encoding='utf-8')
        run('ffmpeg', '-y', '-loglevel', 'error', '-i', base, '-vf', f"ass={sub}:fontsdir={FONTS}",
            '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-r', str(FPS),
            '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', '-movflags', '+faststart', str(out))
        run('ffmpeg', '-y', '-loglevel', 'error', '-ss', '0.5', '-i', str(out), '-frames:v', '1', str(out.parent / 'cover.jpg'))
    print(f'ok {out} {dur:.1f} s, {len(words)} words')


if __name__ == '__main__':
    main()
