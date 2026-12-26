#!/usr/bin/env python3
"""vanish.py: real people of a real shot who disappear one by one and come back on the beat. The place is the real place.

    python3 vanish.py prepare SHOT.json          once for each clip, slow (18 seconds a mask, in the background): $FILM/vanish/<name>/
    python3 vanish.py play SCENE.json OUT.mp4    the scene as a clip (1080x1920) with its pops; OUT.jpg [N]: N moments of it (12)

It needs a clip whose camera does not move at all (compare its first and last frame) and people who stand apart. No AI picture:
the people are the ones of the film; the place without them is the film too, where they were not standing at some moment, and only
what they always cover is filled in (LaMa). Models: "cut_people.py models". Ready in videokit3d/vanish/: pilates (Mixkit 48544, three women in a studio).

SHOT.json   {"name": "pilates", "clip": "m48544.mp4", "box": [480, 90, 760, 760],     the square of the clip that holds everybody, in pixels
             "people": [[95, 150, 185, 500], [470, 230, 540, 500], [625, 300, 690, 430]],      the trunk of each one, inside the box: left, top, right, bottom
             "also": [[3, 630, 410, 708, 520, [205, 60, 75]]],     a bit the mask forgets (a leg behind a machine): whose, where, its colour
             "wipe": [[496, 176, 712, 340]]}                       what the wall would show only by halves, such as a sign: always taken away
SCENE.json  {"shot": "pilates", "seconds": 2.6, "start": 0, "speed": 1, "crop": [547, 0, 607, 1080], "grade": "bright",
             "people": [[[0, 1.35]], [[0, 1.65]], [[0, 1.95]]],        for each one, from and to which second of the scene it is there
             "camera": [[0, 0.5, 0.5, 1], [2.6, 0.5, 0.45, 1.1]]}      second, x, y, zoom, inside the crop
"""
import json
import math
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import clones  # noqa: E402

W, H, FPS, SR = clones.W, clones.H, clones.FPS, clones.SR
HOME = Path(os.environ.get('FILM', '/tmp/film')) / 'vanish'


def folder(name):
    """Where the masks of a shot are: in the workspace, or ready in the repository."""
    return next((d for d in (HOME / name, clones.KIT / 'vanish' / name) if (d / 'who.npz').exists()), HOME / name)


def clip(name):
    p = Path(name)
    return p if p.exists() else Path(os.environ.get('CLIPS', HOME.parent / 'clips')) / name


def about(path):
    v = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height,r_frame_rate', '-of', 'csv=p=0', str(path)],
                       check=True, capture_output=True, text=True).stdout.strip().split(',')
    a, b = v[2].split('/')
    return int(v[0]), int(v[1]), int(a) / int(b)


def frames(path, w, h):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', str(path), '-an', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    while True:
        raw = p.stdout.read(w * h * 3)
        if len(raw) < w * h * 3:
            break
        yield np.frombuffer(raw, np.uint8).reshape(h, w, 3)
    p.stdout.close()
    p.wait()


def grown(m, n):
    """A mask n pixels wider."""
    return np.asarray(Image.fromarray(m.astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(2 * n + 1))) > 0


def whose(mask, trunks):
    """Who every pixel of the mask belongs to (1, 2, 3...): it goes to the trunk it is nearest to, walking inside the bodies. So two
    hands that touch stay two hands."""
    m = mask[::2, ::2]
    who = np.zeros(m.shape, np.uint8)
    for k, (x0, y0, x1, y1) in enumerate(trunks, 1):
        part = np.zeros_like(who, bool)
        part[y0 // 2:y1 // 2, x0 // 2:x1 // 2] = True
        who[part & m & (who == 0)] = k
    for _ in range(sum(m.shape)):
        p = np.pad(who, 1)
        near = np.max([p[:-2, 1:-1], p[2:, 1:-1], p[1:-1, :-2], p[1:-1, 2:]], axis=0)
        new = m & (who == 0) & (near > 0)
        if not new.any():
            break
        who[new] = near[new]
    big = np.asarray(Image.fromarray(who).resize((mask.shape[1], mask.shape[0]), Image.NEAREST))
    return np.where(mask, big, 0).astype(np.uint8)


def prepare(shot):
    """Masks of every second frame and the empty place."""
    import cut_people as cp
    d = HOME / shot['name']
    d.mkdir(parents=True, exist_ok=True)
    x, y, w, h = shot['box']
    fw, fh, fps = about(clip(shot['clip']))
    film = [f[y:y + h, x:x + w].copy() for f in frames(clip(shot['clip']), fw, fh)]
    todo = list(range(0, len(film), 2))
    for i in todo[::2] + todo[1::2]:
        if not (d / f'{i:04d}.png').exists():
            cp.matte(Image.fromarray(film[i])).save(d / f'{i:04d}.png')
            print(i, 'of', len(film), flush=True)
    finish(shot, film, fps)


def finish(shot, film, fps):
    d = HOME / shot['name']
    seen = sorted(int(p.stem) for p in d.glob('[0-9]*.png'))
    who = {i: whose(np.asarray(Image.open(d / f'{i:04d}.png').convert('L')) > 90, shot['people']) for i in seen}
    for k, x0, y0, x1, y1, colour in shot.get('also', []):
        for i in seen:
            far = np.abs(film[i][y0:y1, x0:x1].astype(np.int16) - colour).sum(axis=2)
            part = who[i][y0:y1, x0:x1]
            part[(part == 0) & grown(far < 105, 2)] = k
    # the place: what was seen of it in the frames where nobody stood there, and LaMa for what was never seen
    covered = {i: grown(who[i] > 0, 7) for i in seen}
    stack = np.stack([film[i] for i in seen]).astype(np.float32)
    hidden = np.stack([covered[i] for i in seen])
    stack[hidden] = np.nan
    with np.errstate(all='ignore'):
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            place = np.nanmedian(stack, axis=0)
    never = hidden.all(axis=0)
    for x0, y0, x1, y1 in shot.get('wipe', []):
        never[y0:y1, x0:x1] = True
    place = Image.fromarray(np.where(np.isnan(place), film[seen[0]], place).astype(np.uint8))
    import cut_people as cp
    cp.empty_place(place, Image.fromarray(grown(never, 3).astype(np.uint8) * 255)).save(d / 'place.png')
    np.savez_compressed(d / 'who.npz', **{str(i): who[i] for i in seen})
    (d / 'shot.json').write_text(json.dumps(dict(shot, fps=fps, frames=len(film))))
    print(d, len(seen), 'masks,', f'{never.mean():.0%} of the box was never seen empty')


def there(spans, t):
    return any(a <= t < b for a, b in spans)


def stretch(job):
    """The frames a to b of a scene, on their own core."""
    scene, a, b, out, only = job
    d = folder(scene['shot'])
    shot = json.loads((d / 'shot.json').read_text())
    x, y, w, h = shot['box']
    fw, fh, fps = about(clip(shot['clip']))
    who, place = np.load(d / 'who.npz'), np.asarray(Image.open(next(iter(sorted(d.glob('place.*'))))).convert('RGB'))
    ready = sorted(int(k) for k in who.files)
    n = shot['frames']

    def source(i):
        """Which frame of the clip is seen at frame i of the scene: past the end it goes back, so nobody jumps."""
        j = int((scene.get('start', 0) + i / FPS * scene.get('speed', 1)) * fps) % (2 * n - 2)
        return j if j < n else 2 * n - 2 - j
    wanted = sorted({source(i) for i in range(a, b)})
    film = {j: f.copy() for j, f in enumerate(frames(clip(shot['clip']), fw, fh)) if j in set(wanted)}
    cx, cy, cw, ch = scene['crop']
    from clipreel import GRADES, camera
    grade = ','.join(GRADES[g] for g in (scene.get('grade') or '').split('+') if g)
    enc = None if only else subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', *(['-vf', grade] if grade else []),
                                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '13', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    got = []
    for i in range(a, b):
        if only and i not in only:
            continue
        t, j = i / FPS, source(i)
        fr = film[j]
        near = [k for k in ready if abs(k - j) <= 1] or [min(ready, key=lambda k: abs(k - j))]
        labels = [who[str(k)] for k in near]
        absent = [p + 1 for p, spans in enumerate(scene['people']) if not there(spans, t)]
        if absent or shot.get('wipe'):
            around = [who[str(k)] for k in ready if abs(k - j) <= 2] or labels        # a hand that runs is wider than its mask
            gone = np.any([np.isin(m, absent) for m in around], axis=0)
            stay = np.any([(m > 0) & ~np.isin(m, absent) for m in labels], axis=0)
            hole = grown(gone, 9) & ~(grown(stay, 2) & ~gone)
            for x0, y0, x1, y1 in shot.get('wipe', []):
                hole[y0:y1, x0:x1] |= ~grown(stay, 3)[y0:y1, x0:x1]
            soft = np.asarray(Image.fromarray(hole.astype(np.uint8) * 255).filter(ImageFilter.GaussianBlur(1.8)), np.float32)[..., None] / 255
            fr = fr.copy()
            box = fr[y:y + h, x:x + w].astype(np.float32)
            grain = np.random.default_rng(i).normal(0, 1.6, box.shape[:2])[..., None]      # the empty place breathes like the film around it
            fr[y:y + h, x:x + w] = np.clip(box * (1 - soft) + (place + grain) * soft, 0, 255).astype(np.uint8)
        im = Image.fromarray(fr[cy:cy + ch, cx:cx + cw])
        u, v, z = camera(scene.get('camera') or [[0, 0.5, 0.5, 1]], t)
        zw, zh = cw / z, ch / z
        left, top = min(max(u * cw - zw / 2, 0), cw - zw), min(max(v * ch - zh / 2, 0), ch - zh)
        im = im.transform((W, H), Image.AFFINE, (zw / W, 0, left, 0, zh / H, top), Image.BICUBIC).filter(ImageFilter.UnsharpMask(3, 60, 2))
        if only:
            got.append((i, im))
        else:
            enc.stdin.write(im.tobytes())
    if only:
        return got
    enc.stdin.close()
    if enc.wait():
        raise RuntimeError('ffmpeg could not write ' + out)
    return out


def sounds(scene):
    """A pop for everybody who comes in, the same pop backwards for everybody who goes."""
    people, end = [], scene['seconds']
    for spans in scene['people']:
        for a, b in spans:
            people.append({'at': a, 'to': min(b, end + 1), 'in': 'pop', 'out': 'pop'})
    return clones.noises({'seconds': end, 'people': people})


def play(scene, out, k=12):
    n = round(scene['seconds'] * FPS)
    if str(out).endswith('.jpg'):
        want = sorted({min(n - 1, round((n - 1) * j / max(1, k - 1))) for j in range(k)})
        got = stretch((scene, 0, n, None, set(want)))
        cols = min(6, len(got))
        page = Image.new('RGB', (cols * (W // 4 + 6), -(-len(got) // cols) * (H // 4 + 6)), (40, 40, 40))
        for j, (i, fr) in enumerate(got):
            at = ((j % cols) * (W // 4 + 6), (j // cols) * (H // 4 + 6))
            page.paste(fr.resize((W // 4, H // 4), Image.LANCZOS), at)
            ImageDraw.Draw(page).text((at[0] + 6, at[1] + 6), f'{i / FPS:.2f}', fill=(255, 255, 0))
        page.save(out, quality=88)
        return out
    cores = min(4, os.cpu_count() or 2)
    cuts = [math.floor(n * c / cores) for c in range(cores + 1)]
    with tempfile.TemporaryDirectory() as td:
        with ProcessPoolExecutor(cores) as ex:
            files = list(ex.map(stretch, [(scene, a, b, f'{td}/{c}.mp4', None) for c, (a, b) in enumerate(zip(cuts, cuts[1:])) if b > a]))
        Path(f'{td}/l.txt').write_text(''.join(f"file '{f}'\n" for f in files))
        Path(f'{td}/s.raw').write_bytes(sounds(scene).astype('<f4').tobytes())
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{td}/l.txt', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', f'{td}/s.raw',
                        '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', str(out)], check=True)
    return out


if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    spec = json.loads(Path(sys.argv[2]).read_text(encoding='utf-8'))
    if sys.argv[1] == 'prepare':
        prepare(spec)
    else:
        print(play(spec, sys.argv[3], *([int(sys.argv[4])] if len(sys.argv) > 4 else [])))
