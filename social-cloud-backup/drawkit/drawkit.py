#!/usr/bin/env python3
"""Reels drawn and animated from the first to the last frame (owner, 26 December 2026, after @curiosita.lab).

    python3 drawkit.py time  scenes/mars.json                    the voice, and the second at which every line and word is said
    python3 drawkit.py look  scenes/mars.json out.jpg [12] [boil:0.5 brain+0.2 14.3 ...]     a sheet: N even moments, or the ones named
    python3 drawkit.py clip  scenes/cryspace.json                the drawing alone, without words or sound: $FILM/clips/cryspace.mp4, for a plan (plan.drawn_film)
    python3 drawkit.py film  scenes/mars.json <folder>           the old way, with a voice: reel.mp4, cover.jpg, stills.jpg

A scene is two files with the same name: the .json holds the script and the sounds, the .js draws. How to write one: README.md.
Since 31 December 2026 nobody speaks (AUTOMATION_RULES.md, 0j): a script without "voice" says with "d" how many seconds each line lasts. A moment is a second (14.3), a line of the script ("boil", its start; "boil:0.5", halfway; "boil+0.2") or a word
of it ("boil/tongue").
"""
import hashlib
import json
import math
import os
import pickle
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
WORK = Path(os.environ.get('DRAWKIT_WORK', Path(tempfile.gettempdir()) / 'drawkit'))
FPS, SR = 30, 44100


def said(line, spec):
    """One sentence of the synthetic voice without the silence around it: (samples, rate, [(second, word)])."""
    import numpy as np
    voice, rate = line.get('voice', spec['voice']), line.get('rate', spec.get('rate', '+0%'))
    if not voice.startswith('en-'):
        sys.exit(f'{voice}: a synthetic voice speaks English only (SOCIAL_MARKET_RULES.md)')
    keep = WORK / 'voice' / (hashlib.sha256(f"{voice}|{rate}|{line['text']}".encode()).hexdigest()[:24] + '.pkl')
    if keep.exists():
        a, sr, ws = pickle.loads(keep.read_bytes())
    else:
        sys.path.insert(0, str(ROOT / 'videokit3d'))
        import voicestory
        a, ws = voicestory.edge_say(line['text'], voice, rate)
        sr = voicestory.SR
        keep.parent.mkdir(parents=True, exist_ok=True)
        keep.write_bytes(pickle.dumps((a, sr, ws)))
    loud = np.flatnonzero(np.abs(a) > 0.012 * max(1e-6, np.abs(a).max()) + 0.004)
    b, e = max(0, loud[0] - int(0.01 * sr)), min(len(a), loud[-1] + int(0.04 * sr))
    return a[b:e], sr, [(max(0.0, t - b / sr), w) for t, w in ws]


def beats(spec):
    """The seconds of a script that nobody says: each line lasts "d" seconds, and its words, spread over them by their length, are what drawings and noises hang on."""
    t, lines = spec.get('lead', 0.12), {}
    for x in spec['say']:
        ws = x['text'].split()
        gap, size = min(x.get('pause', 0.25), 0.4 * x['d']), sum(len(w) + 1.5 for w in ws)
        at, words = t, []
        for i, w in enumerate(ws):
            long = (x.get('said', x['d']) - gap) * (len(w) + 1.5) / size
            if 'on' in x:                                                     # a count has its own beat: the second of every word from the start of the line
                at, long = t + x['on'][i], (x['on'][i + 1] if i + 1 < len(ws) else x['on'][i] + 0.4) - x['on'][i]
            words.append([w, round(at, 3), round(at + long, 3)])
            at += long
        lines[x['id']] = dict(a=round(t, 3), b=round(at, 3), words=words)
        t += x['d']
    return dict(total=round(t, 3), lines=lines)


def heard(spec, times):
    """The noises of the script with their seconds, as videokit3d/clipreel.py wants them ("noises" of a plan)."""
    rows = []
    for e in spec['fx']:
        at = moment(e['at'], times)
        rows.append({**e, 'at': round(max(0, at), 3), **({'to': round(moment(e['to'], times), 3)} if 'to' in e else {})})
    return [e for e in rows if e['at'] < times['total'] - 0.05]


def script(path):
    """The spec, the voice of every line and the seconds: {"total", "lines": {id: {a, b, words: [[word, a, b]]}}}."""
    spec = json.loads(Path(path).read_text())
    if not spec.get('voice'):
        return spec, beats(spec), []
    with ThreadPoolExecutor(4) as ex:
        voices = list(ex.map(lambda x: said(x, spec), spec['say']))
    t, lines, talk = spec.get('lead', 0.12), {}, []
    for line, (a, sr, ws) in zip(spec['say'], voices):
        d = len(a) / sr
        ends = [w[0] for w in ws[1:]] + [d]
        lines[line['id']] = dict(a=round(t, 3), b=round(t + d, 3), words=[[w, round(t + s, 3), round(t + e, 3)] for (s, w), e in zip(ws, ends)])
        talk.append((t, a, sr))
        t += d + line.get('pause', 0.2)
    return spec, dict(total=round(t + spec.get('tail', 1.0), 3), lines=lines), talk


def moment(m, times):
    """A second from "14.3", "boil", "boil:0.5", "boil+0.2", "boil-0.1", "boil/tongue", "boil/tongue+0.1", "end-1"."""
    if isinstance(m, (int, float)):
        return float(m)
    if re.fullmatch(r'-?[\d.]+', m):
        return float(m)
    k = re.fullmatch(r"([a-z_]+)(?:/([\w']+))?(?::([\d.]+))?([+-][\d.]+)?", m, re.I)
    if not k:
        sys.exit(f'{m}: not a moment')
    name, word, part, plus = k.groups()
    if name == 'end':
        x = times['total']
    else:
        ln = times['lines'][name]
        if word:
            x = next((w[1] for w in ln['words'] if re.sub(r"[^\w']", '', w[0]).lower() == word.lower()), None)
            if x is None:
                sys.exit(f'{m}: the line says {[w[0] for w in ln["words"]]}')
        else:
            x = ln['a'] + (ln['b'] - ln['a']) * float(part or 0)
    return x + float(plus or 0)


def pictures():
    """Two textures made once: a fine paper grain and slow clouds, so that no surface looks like flat plastic."""
    import numpy as np
    from PIL import Image
    out = {}
    for name in ('grain', 'cloud'):
        f = WORK / f'{name}.png'
        out[name] = str(f)
        if f.exists():
            continue
        f.parent.mkdir(parents=True, exist_ok=True)
        r = np.random.default_rng(7)
        w, h = 540, 960
        if name == 'grain':
            a = r.normal(0, 1, (h, w))
        else:
            a = np.zeros((h, w))
            for k in range(6):
                n = 3 * 2 ** k
                small = Image.fromarray(r.random((n * 16 // 9 + 2, n + 2)).astype(np.float32))
                a += np.asarray(small.resize((w, h), Image.BICUBIC)) / 1.7 ** k
            a = (a - a.mean()) / a.std()
        Image.fromarray((np.clip(a * 0.2 + 0.5, 0, 1) * 255).astype(np.uint8)).save(f)
    return out


def shoot(spec_path, times, frames, out, scale=1, workers=4, quality=95):
    spec_path = Path(spec_path)
    spec = json.loads(spec_path.read_text())
    font = next((ROOT / 'publishers').glob('*/fonts/InterTight-latin.ttf'))
    pics = {**pictures(), **{k: str(next(p for p in (Path(v), spec_path.parent / v, ROOT / v) if p.exists())) for k, v in spec.get('pictures', {}).items()}}
    scenes = [str(HERE / 'cast.js')] if (HERE / 'cast.js').exists() else []
    job = dict(kit=str(HERE / 'kit.js'), scene=[*scenes, *(str(spec_path.parent / x) for x in spec.get('parts', [])), str(spec_path.with_suffix('.js'))], fonts={'IT': str(font)}, pics=pics, times=times,
               frames=[round(x, 4) for x in frames], out=str(out), scale=scale, workers=workers, quality=quality)
    Path(out).mkdir(parents=True, exist_ok=True)
    for f in Path(out).glob('f*.jpg'):
        f.unlink()
    j = Path(out) / 'job.json'
    j.write_text(json.dumps(job))
    env = dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip())
    r = subprocess.run(['node', str(HERE / 'shoot.js'), str(j)], env=env, capture_output=True, text=True)
    if r.returncode:
        sys.exit('The scene does not draw:\n' + (r.stderr or r.stdout)[-3000:])
    return sorted(Path(out).glob('f*.jpg'))


def look(spec_path, out, picks):
    from PIL import Image, ImageDraw
    _, times, _ = script(spec_path)
    n = int(picks[0]) if len(picks) == 1 and re.fullmatch(r'\d+', picks[0]) else 0
    picks = [] if n else picks
    ts = [moment(p, times) for p in picks] or [times['total'] * (i + 0.5) / (n or 12) for i in range(n or 12)]
    tall = 960 if len(ts) <= 4 else 640 if len(ts) <= 10 else 460
    files = shoot(spec_path, times, ts, WORK / f'look-{Path(spec_path).stem}', scale=tall / 1920, quality=90)
    cols = len(ts) if len(ts) <= 6 else math.ceil(len(ts) / math.ceil(len(ts) / 6))
    w = round(tall * 9 / 16)
    sheet = Image.new('RGB', (cols * (w + 6) - 6, math.ceil(len(ts) / cols) * (tall + 6) - 6), (18, 18, 18))
    for i, (f, t) in enumerate(zip(files, ts)):
        im = Image.open(f).convert('RGB').resize((w, tall))
        ImageDraw.Draw(im).text((6, tall - 16), f'{t:.2f}', fill=(255, 255, 0))
        sheet.paste(im, ((i % cols) * (w + 6), (i // cols) * (tall + 6)))
    sheet.save(out, quality=88)
    print(out, sheet.size)


def moving(spec_path, times):
    """Every frame, one after the other: (number, first picture, bytes). A small fast pass finds where things run: those frames are the mean of several moments, like the blur of a camera."""
    import numpy as np
    from PIL import Image
    n, home = math.ceil(round(times['total'] * FPS, 3)), WORK / Path(spec_path).stem
    small = [np.asarray(Image.open(f).convert('L').resize((54, 96)), np.float32) for f in shoot(spec_path, times, [i / FPS for i in range(n)], home / 'small', scale=0.1, quality=70)]
    move = [0.0] + [float(np.abs(x - y).mean()) for x, y in zip(small[1:], small)]
    subs = [1 if m < 2.4 or m > 34 else 2 if m < 6 else 3 for m in move]           # above 34 it is a cut, not a movement
    files = shoot(spec_path, times, [(i + 0.55 * k / q) / FPS for i, q in enumerate(subs) for k in range(q)], home / 'full')
    j = 0
    for i, q in enumerate(subs):
        im = [Image.open(f).convert('RGB') for f in files[j:j + q]]
        yield i, im[0], im[0].tobytes() if q == 1 else (sum(np.asarray(x, np.uint16) for x in im) // q).astype(np.uint8).tobytes()
        j += q
    for f in files:
        f.unlink()


RAW = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-framerate', str(FPS), '-i', '-']


def clip(spec_path, name=None):
    """The drawing of a whole script without words and without sound, as one clip of the film kit ($FILM/clips and its light copy)."""
    _, times, _ = script(spec_path)
    home, name = Path(os.environ.get('FILM', '/tmp/film')), name or Path(spec_path).stem
    big, light = home / 'clips' / f'{name}.mp4', home / 'clips360' / f'{name}.mp4'
    for f in (big, light):
        f.parent.mkdir(parents=True, exist_ok=True)
    side = big.with_suffix('.part.mp4')
    enc = subprocess.Popen([*RAW, '-an', '-vf', 'format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15', str(side)], stdin=subprocess.PIPE)
    n = 0
    for n, _, data in moving(spec_path, times):
        enc.stdin.write(data)
    enc.stdin.close()
    if enc.wait():
        sys.exit('ffmpeg could not write the clip')
    side.replace(big)                                                         # a clip still being drawn never looks like a finished one
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(big), '-vf', 'scale=360:640', '-crf', '26', '-preset', 'veryfast', str(light)], check=True)
    print(name, 'ok', f'{(n + 1) / FPS:.1f} s', flush=True)


def film(spec_path, folder):
    """The whole Reel with the voice of its script (until 30 December 2026)."""
    import soundtrack
    spec, times, talk = script(spec_path)
    if not talk:
        sys.exit(f'{spec_path}: nobody speaks in it. Use clip, then plan.drawn_film')
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    n, wav = math.ceil(times['total'] * FPS), WORK / Path(spec_path).stem / 'sound.wav'
    wav.parent.mkdir(parents=True, exist_ok=True)
    soundtrack.make(spec, times, talk, wav, moment)
    enc = subprocess.Popen([*RAW, '-i', str(wav),
                            '-vf', 'noise=c0s=2:allf=t,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-maxrate', '6M', '-bufsize', '12M', '-pix_fmt', 'yuv420p',
                            '-c:a', 'aac', '-b:a', '192k', '-ar', str(SR), '-ac', '2', '-t', f'{n / FPS:.3f}', '-movflags', '+faststart', str(folder / 'reel.mp4')], stdin=subprocess.PIPE)
    for i, first, data in moving(spec_path, times):
        if i == round(moment(spec.get('cover', 0), times) * FPS):
            first.save(folder / 'cover.jpg', quality=93, subsampling=0)
        enc.stdin.write(data)
    enc.stdin.close()
    if enc.wait():
        sys.exit('ffmpeg could not write the film')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(folder / 'reel.mp4'), '-vf', f"fps={18 / times['total']:.5f},scale=300:-1,tile=6x3", '-frames:v', '1', str(folder / 'stills.jpg')], check=True)
    print(json.dumps(dict(seconds=round(n / FPS, 2), megabytes=round((folder / 'reel.mp4').stat().st_size / 1e6, 1), frames=n)))


if __name__ == '__main__':
    sys.path.insert(0, str(HERE))
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    sys.stdout.reconfigure(line_buffering=True)
    do, spec_file, *rest = sys.argv[1:]
    if do == 'time':
        s, tm, _ = script(spec_file)
        for ln in s['say']:
            x = tm['lines'][ln['id']]
            print(f"{ln['id']:8}{x['a']:6.2f}{x['b']:7.2f}  {ln['text']}")
        print(f"{tm['total']} s, {sum(len(x['text'].split()) for x in s['say'])} words")
    elif do == 'look':
        look(spec_file, rest[0], rest[1:])
    elif do == 'clip':
        clip(spec_file, *rest[:1])
    elif do == 'film':
        film(spec_file, rest[0])
    else:
        sys.exit(__doc__)
