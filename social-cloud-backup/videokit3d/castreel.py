#!/usr/bin/env python3
"""Reels of people talking to the camera: phone footage, Google Flow clips, or both (owner, 24 December 2026).

    python3 castreel.py spec.json <reel folder> --sheet      hears every clip, checks the words, three frames of every shot
    python3 castreel.py spec.json <reel folder> --stills     then reel.mp4, cover.jpg and stills.jpg

It only listens and places the captions; the film itself is cut by clipreel.py. Rules, scripts and prompts: CAST_REELS.md.

spec.json:
  {"brand": "sp", "title": "...", "lang": "en", "hook": {"text": "...", "to": 2.6},
   "clips": [{"file": "1.mp4", "say": "the words written in the brief"},     a talking clip, cut to its first and last word
             {"file": "2.mp4", "say": "...", "from": 0.4, "to": 6.8, "crop": [x, y, w, h]}],
   "cta": "Comment GIFT", "caps_y": 0.62, "music": {"brand": "sp", "seed": 3, "gain": 0.18}}

"say" is compared with what the clip really says. Generated speech drops or invents words: under 85 % the clip is refused
and has to be generated again. The captions show the written words at the times they are spoken.
"""
import difflib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

SAME = 0.85


def plain(word):
    return re.sub(r"[^\w]", '', word.lower())


def place(written, heard):
    """The written words with the times of the heard ones [(start, end, word)], and how alike the two are (0 to 1)."""
    want = [w for w in written.split() if plain(w)]
    if not want or not heard:
        return [], 0.0
    a, b = [plain(w) for w in want], [plain(w) for _, _, w in heard]
    match = difflib.SequenceMatcher(None, a, b, autojunk=False)
    alike = difflib.SequenceMatcher(None, ''.join(a), ''.join(b), autojunk=False).ratio()
    times = [None] * len(want)
    for i, j, n in match.get_matching_blocks():
        for k in range(n):
            times[i + k] = heard[j + k][:2]
    k = 0
    while k < len(want):  # words heard differently share the time between their neighbours
        if times[k]:
            k += 1
            continue
        e = k
        while e < len(want) and not times[e]:
            e += 1
        start = times[k - 1][1] if k else heard[0][0]
        stop = times[e][0] if e < len(want) else heard[-1][1]
        step = max(0.0, stop - start) / (e - k)
        for x in range(k, e):
            times[x] = (start + step * (x - k), start + step * (x - k + 1))
        k = e
    return [(s, t, w) for (s, t), w in zip(times, want)], alike


def groups(words, most=3, wide=18):
    """Captions of one to three words that end with the sentence."""
    out, now = [], []
    for w in words:
        if now and (len(now) == most or len(' '.join(x[2] for x in now + [w])) > wide):
            out.append(now)
            now = []
        now.append(w)
        if w[2][-1] in '.,!?:;':
            out.append(now)
            now = []
    return out + ([now] if now else [])


def hear(model, path, lang):
    import numpy as np
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-vn', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'],
                         check=True, capture_output=True).stdout
    parts, _ = model.transcribe(np.frombuffer(raw, np.float32), language=lang, word_timestamps=True)
    return [(float(w.start), float(w.end), w.word.strip()) for p in parts for w in p.words if plain(w.word)]


def size(path):
    info = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                                               '-show_entries', 'format=duration', '-of', 'json', str(path)]))
    return info['streams'][0]['width'], info['streams'][0]['height'], float(info['format']['duration'])


def plan(spec, heard, sizes):
    """The clipreel.py spec, and what is wrong with the clips."""
    shots, sound, texts, wrong, t = [], [], [], [], 0.0
    for n, (clip, words, (w, h, length)) in enumerate(zip(spec['clips'], heard, sizes), 1):
        words = [x for x in words if clip.get('from', 0) - 0.05 <= x[0] and x[1] <= clip.get('to', length) + 0.05]
        placed, alike = place(clip['say'], words)
        if alike < SAME:
            wrong.append(f"clip {n} says \"{' '.join(x[2] for x in words)}\" instead of \"{clip['say']}\" ({alike:.0%}): generate it again")
        if not placed:
            continue
        a = clip.get('from', max(0.0, placed[0][0] - 0.12))
        b = clip.get('to', min(length, placed[-1][1] + 0.22))
        shots.append({'at': round(t, 3), 'clip': str(clip['file']), 'from': round(a, 3), 'crop': clip.get('crop', [0, 0, w, h]),
                      **({'punch': 0.04} if n > 1 else {})})
        sound.append({'clip': str(clip['file']), 'from': round(a, 3), 'to': round(b, 3), 'at': round(t, 3)})
        caps = groups(placed)
        for k, g in enumerate(caps):
            stop = caps[k + 1][0][0] if k + 1 < len(caps) else b
            texts.append({'text': ' '.join(x[2] for x in g), 'at': round(t + g[0][0] - a, 3), 'to': round(t + stop - a, 3),
                          'y': clip.get('y', spec.get('caps_y', 0.62)), 'style': 'bare', 'size': 92})
        t += b - a
    if spec.get('cta') and sound:
        texts.append({'text': spec['cta'], 'at': sound[-1]['at'], 'to': round(t, 3), 'y': 0.1, 'style': 'accent', 'size': 100})
        hook_end = min(spec['hook'].get('to', 3), sound[-1]['at']) if len(sound) > 1 else spec['hook'].get('to', 3)
    else:
        hook_end = spec['hook'].get('to', 3)
    out = {k: spec[k] for k in ('brand', 'title', 'music', 'grade') if spec.get(k)}
    out.update(seconds=round(t, 3), hook=dict({'y': 0.1, 'style': 'accent', 'size': 100}, **dict(spec['hook'], to=hook_end)),
               shots=shots, sound=sound, texts=texts)
    if not 7 <= t <= 45:
        wrong.append(f'{t:.1f} seconds: a voiced Reel lasts 7 to 45')
    return out, wrong


def main(argv):
    if len(argv) < 3:
        sys.exit(__doc__)
    spec = json.loads(Path(argv[1]).read_text(encoding='utf-8'))
    base = Path(argv[1]).resolve().parent
    for c in spec['clips']:
        c['file'] = str(Path(c['file']) if Path(c['file']).is_absolute() else base / c['file'])
    from faster_whisper import WhisperModel  # pip install faster-whisper: free, runs here, no account
    model = WhisperModel(os.environ.get('WHISPER', 'small'), device='cpu', compute_type='int8')
    lang = spec.get('lang', 'en')
    film, wrong = plan(spec, [hear(model, c['file'], c.get('lang', lang)) for c in spec['clips']], [size(c['file']) for c in spec['clips']])
    print('\n'.join(wrong) or 'every clip says its line')
    if wrong and '--sheet' not in argv:
        sys.exit(1)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import clipreel
    with tempfile.TemporaryDirectory() as td:
        f = Path(td) / 'film.json'
        f.write_text(json.dumps(film, ensure_ascii=False), encoding='utf-8')
        clipreel.main(f, argv[2], '--stills' in argv, '--sheet' in argv)


if __name__ == '__main__':
    main(sys.argv)
