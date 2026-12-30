#!/usr/bin/env python3
"""Drawn scenes as shots of a film: full screen, with volume and faces, used in a plan like any other clip (30 December 2026).

    python3 drawkit/clips.py look scenes/thirteen.js OUT.jpg nose:0,0.8,1.6 floors:0.1,2 ...     a sheet, about 1 second a picture
    python3 drawkit/clips.py film scenes/thirteen.js nose=2.6 floors=3 ...                        $FILM/clips/nose.mp4 and its light copy

A scene is a plain function of the seconds since it began: function nose(t) { return bg([...]) + G(head(t), T(540, 900)); }
Everything of kit.js, cast.js and places.js is there; a first line "// parts: mars-body.js, wash-salon.js" adds other files of scenes/.
In the plan: V('say:2-0.05', 'nose', 0, z0=1, z1=1.05, dur=2.6). The seconds of the words: tools.py when NAME.
Names of the functions are names of clips: one name, one drawing, over all films ("thirteenNose", not "scene1").
"""
import json
import math
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import drawkit  # noqa: E402

FPS = 30


def workspace():
    return Path(os.environ.get('FILM', '/tmp/film'))


def scene_file(name):
    p = Path(name)
    return next((q for q in (p, HERE / name, HERE / 'scenes' / name) if q.exists()), None) or sys.exit(f'{name}: no such file')


def draw(js, moments, out, scale=1.0, quality=95):
    """One picture for every (function, second), all from one opening of the browser."""
    js, out = scene_file(js), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    first = js.read_text().split('\n', 1)[0]
    parts = [p.strip() for p in first.split('parts:', 1)[1].split(',')] if first.startswith('// parts:') else []
    known = set(re.findall(r'^function (\w+)', js.read_text(), re.M))
    wrong = sorted({n for n, _ in moments} - known)
    if wrong:
        sys.exit(f'{", ".join(wrong)}: not in {js.name}, which has {", ".join(sorted(known))}')
    home = drawkit.WORK / 'clips'
    home.mkdir(parents=True, exist_ok=True)
    door = home / f'{js.stem}-door.js'
    door.write_text('window.SCENE = (x, times) => { const [name, t] = times.list[Math.round(x)]; return window[name](t); };\n')
    font = next((drawkit.ROOT / 'publishers').glob('*/fonts/InterTight-latin.ttf'))
    files = [HERE / 'cast.js', *([HERE / 'scenes' / 'places.js'] if (HERE / 'scenes' / 'places.js').exists() else []), *(HERE / 'scenes' / p for p in parts), js, door]
    for f in out.glob('f*.jpg'):
        f.unlink()
    job = dict(kit=str(HERE / 'kit.js'), scene=[str(f) for f in files], fonts={'IT': str(font)}, pics=drawkit.pictures(), times={'list': [[n, round(t, 4)] for n, t in moments]},
               frames=list(range(len(moments))), out=str(out), scale=scale, workers=int(os.environ.get('WORKERS', 4)), quality=quality)
    j = out / 'job.json'
    j.write_text(json.dumps(job))
    env = dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip())
    r = subprocess.run(['node', str(HERE / 'shoot.js'), str(j)], env=env, capture_output=True, text=True)
    if r.returncode:
        sys.exit('It does not draw:\n' + (r.stderr or r.stdout)[-3000:])
    return sorted(out.glob('f*.jpg'))


def look(js, out, picks):
    from PIL import Image, ImageDraw
    moments = [(n, float(s)) for n, _, ss in (p.partition(':') for p in picks) for s in (ss or '0,1,2').split(',')]
    tall = 960 if len(moments) <= 4 else 700 if len(moments) <= 10 else 520
    files = draw(js, moments, drawkit.WORK / 'clips' / 'look', scale=tall / 1920, quality=90)
    cols = min(len(files), 5 if tall == 700 else 7 if tall == 520 else 4)
    w = round(tall * 9 / 16)
    sheet = Image.new('RGB', (cols * (w + 6) - 6, math.ceil(len(files) / cols) * (tall + 6) - 6), (18, 18, 18))
    for i, (f, (n, t)) in enumerate(zip(files, moments)):
        im = Image.open(f).convert('RGB').resize((w, tall))
        ImageDraw.Draw(im).text((6, tall - 16), f'{n} {t:g}', fill=(255, 255, 0))
        sheet.paste(im, ((i % cols) * (w + 6), (i // cols) * (tall + 6)))
    sheet.save(out, quality=88)
    print(out, sheet.size)


def film(js, picks):
    home = workspace()
    for p in picks:
        name, _, seconds = p.partition('=')
        n = round(float(seconds) * FPS)
        room = drawkit.WORK / 'clips' / name
        files = draw(js, [(name, i / FPS) for i in range(n)], room)
        big, light = home / 'clips' / f'{name}.mp4', home / 'clips360' / f'{name}.mp4'
        for f in (big, light):
            f.parent.mkdir(parents=True, exist_ok=True)
        side = big.with_suffix('.part.mp4')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', str(room / 'f%05d.jpg'), '-an', '-vf', 'format=yuv420p', '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', str(side)], check=True)
        side.replace(big)                                                     # a film still being drawn never looks like a finished one
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(big), '-vf', 'scale=360:640', '-crf', '26', '-preset', 'veryfast', str(light)], check=True)
        for f in files:
            f.unlink()
        print(name, 'ok', f'{n / FPS:.1f} s', flush=True)


if __name__ == '__main__':
    if len(sys.argv) < 4 or sys.argv[1] not in ('look', 'film'):
        sys.exit(__doc__)
    if sys.argv[1] == 'look':
        look(sys.argv[2], sys.argv[3], sys.argv[4:])
    else:
        film(sys.argv[2], sys.argv[3:])
