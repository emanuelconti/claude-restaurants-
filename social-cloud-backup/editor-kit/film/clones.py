#!/usr/bin/env python3
"""clones.py: the people of our own product photos, cut out, in a scene of film: one of them or ten, in and out on the beat.

    python3 clones.py people OUT.jpg              who there is: key, product, print, which sides of the photo cut the person
    python3 clones.py scene.json OUT.mp4          the scene as a clip (1080x1920, with its own small sounds)
    python3 clones.py scene.json OUT.jpg [N]      N moments of it (12), to look at before anything is rendered
    python3 clones.py all NAME.scenes.json        every scene of a Reel, {"A": {...}, "B": {...}}, into $CLIPS as NAME-A.mp4, NAME-B.mp4
    python3 clones.py all NAME.scenes.json OUT.jpg [N]      or N moments of each (3) on one sheet

Example: editorial/real-footage/gms-strangers.scenes.json, used by gms-strangers.json.
No AI service and nothing generated: real photos of our shop (videokit3d/people/), a real film or the place of the photo behind.
The clip then goes in a plan like any other: V('say:3-0.05', 'crossing', 0, z1=1.0). Its sounds: sound=[dict(clip='crossing.mp4', ...)].

scene.json
 {"seconds": 2.6,
  "back": {"clip": "m4401.mp4", "from": 3, "speed": 1, "x": 0.5, "blur": 5, "light": 0.8, "grade": "bright"}      a film (found in $CLIPS)
       or {"plate": "imperfection-is-natural-4", "x": 0.5, "blur": 0}       the place of that photo, without the person
       or {"color": [18, 18, 24]},
  "camera": [[0, 1.0], [2.6, 1.3]],     second and zoom. People come closer than the place behind them: that is the depth
  "towards": [0.5, 0.42],               the point of the frame the camera goes to (usually the print)
  "people": [{"who": "imperfection-is-natural-4", "x": 0.5, "y": 0.45, "print": 0.5,       the PRINT is the measure: its middle is at x, y
              "at": 0, "to": 2.6,                                                          and it is half the frame wide, whatever the photo
              "in": "cut|pop|split|glitch|left|right", "of": 0, "out": "cut|pop|glitch|left|right",     "split" comes out of person number "of"
              "walk": 1,                                                                   she walks: the steps move her, the film behind does the rest
              "read": [[0, 0.9, 1], [0.9, 2, 2]],                                          from, to, line of the print: that line stays in the light
              "light": 0.95, "warm": 0.04, "blur": 0, "depth": 1.0, "shadow": 0.3}],
  "weather": {"rain": 0.8} or {"leaves": 24},       drops or real leaves (cut from Mixkit 1692) that fall behind and in front of the people
  "front": {"clip": "dust.mp4", "from": 0, "strength": 0.8},      snow, dust, sparks filmed on black: laid over everything
  "flash": [0.5, 0.7],                  lightning at these seconds
  "grain": 0.025, "quiet": false}

Never mirror a person: the print would read backwards. Never stretch the print past the size of its photo (people.json, "px").
The print stays where it is from one scene to the next (same x, y, print): cut every quarter of a second from one colour and place
to another and the words stand still while the world changes around them.
"""
import json
import math
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
KIT = HERE.parents[1] / 'videokit3d'
sys.path.insert(0, str(KIT))
W, H, FPS, SR = 1080, 1920, 30, 44100
PEOPLE = Path(os.environ.get('PEOPLE', KIT / 'people'))
BEHIND = 0.4     # how much of the camera's move reaches the place behind
ROOM = 1.3       # the film behind is read a little bigger than the frame, for the camera
MOVE = {'cut': 0, 'pop': 0.17, 'split': 0.3, 'glitch': 0.2, 'left': 0.27, 'right': 0.27}


def everybody():
    return json.loads((PEOPLE / 'people.json').read_text(encoding='utf-8'))


@lru_cache(None)
def cutout(who):
    im = Image.open(PEOPLE / f'{who}.webp').convert('RGBA')
    return im, everybody()[who]


def ease(q):
    q = min(1.0, max(0.0, q))
    return 1 - (1 - q) ** 3


def zoom(camera, t):
    """The zoom of second t: from key to key, soft at both ends."""
    if t <= camera[0][0]:
        return camera[0][1]
    for (t0, a), (t1, b) in zip(camera, camera[1:]):
        if t < t1:
            q = (t - t0) / (t1 - t0)
            return a * (b / a) ** (q * q * (3 - 2 * q))
    return camera[-1][1]


def spot(people, k, t):
    """Where person k is at second t: x and y of the print, its width, how much it is seen (0 to 1), how much it shakes (glitch),
    how fast it slides (pixels a frame). None when it is not there."""
    p = people[k]
    a, b = p.get('at', 0), p.get('to', 1e9)
    if not a - 1e-6 <= t < b - 1e-6:
        return None
    x, y, w, seen, shake, run = p.get('x', 0.5), p.get('y', 0.45), p.get('print', 0.5), 1.0, 0.0, 0.0
    way, d = p.get('in', 'cut'), MOVE[p.get('in', 'cut')]
    if d and t - a < d:
        q = (t - a + 1 / FPS) / d
        if way == 'pop':
            w *= 0.8 + 0.2 * ease(q * 1.3) + 0.06 * math.sin(math.pi * min(1, q))
            seen = min(1, q * 2.5)
        elif way == 'split':
            o = people[p['of']]
            e = ease(q)
            x, y = o.get('x', 0.5) + (x - o.get('x', 0.5)) * e, o.get('y', 0.45) + (y - o.get('y', 0.45)) * e
            w = o.get('print', 0.5) + (w - o.get('print', 0.5)) * e
            seen, run = min(1, q * 3), abs(p.get('x', 0.5) - o.get('x', 0.5)) * W * 3 * (1 - min(1, q)) ** 2 * 1 / FPS / d
        elif way == 'glitch':
            shake = 1 - min(1, q)
        else:
            x += (-1.2 if way == 'left' else 1.2) * (1 - ease(q))
            run = 1.2 * W * 3 * (1 - min(1, q)) ** 2 / FPS / d
    way, d = p.get('out', 'cut'), MOVE[p.get('out', 'cut')]
    if d and b - t <= d:
        q = 1 - (b - t) / d
        if way == 'pop':
            w *= 1 + 0.06 * math.sin(math.pi * q) - 0.25 * q
            seen = min(seen, 1 - q)
        elif way == 'glitch':
            shake = max(shake, 0.15 + q)
        elif way in ('left', 'right'):
            x += (-1.2 if way == 'left' else 1.2) * q ** 3
            run = 1.2 * W * 3 * q ** 2 / FPS / d
    return x, y, w, seen, shake, run


def broken(im, amount, seed):
    """A picture that loses its signal: slices pushed sideways and the colours apart."""
    r = np.random.default_rng(seed)
    a = np.asarray(im).copy()
    y = 0
    while y < a.shape[0]:
        h = int(r.integers(12, 90))
        if r.random() < 0.65:
            a[y:y + h] = np.roll(a[y:y + h], int(r.normal(0, 90 * amount)), axis=1)
        y += h
    d = int(26 * amount) + 2
    out = a.copy()
    out[..., 0] = np.roll(a[..., 0], d, axis=1)
    out[..., 2] = np.roll(a[..., 2], -d, axis=1)
    out[..., 3] = np.maximum(a[..., 3], np.roll(a[..., 3], d, axis=1) // 2)
    return Image.fromarray(out, 'RGBA')


def laid(p, card, size, where, z, towards, t, n):
    """Where the photo of a person lies on the frame: scale, middle of the print, turn that levels it, the four corners."""
    x, y, w = where[:3]
    x0, y0, x1, y1 = card['print']
    zz, step = 1 + (z - 1) * p.get('depth', 1.0), p.get('walk', 0)
    x, y = x + step * 0.006 * math.cos(2 * math.pi * 0.95 * t + n), y + step * 0.0045 * math.cos(2 * math.pi * 1.9 * t + 2 * n)
    breath = 1 + 0.0022 * math.sin(2 * math.pi * (t * 0.27 + 0.13 * n))    # a photo that breathes: nobody notices it, everybody would miss it
    s = w * W * zz / ((x1 - x0) * size[0])
    tx, ty = towards[0] * W, towards[1] * H
    cx, cy = tx + (x * W - tx) * zz, ty + (y * H - ty) * zz
    px, py, turn = (x0 + x1) / 2 * size[0], (y0 + y1) / 2 * size[1], math.radians(p.get('turn', card.get('level', 0)) + step * 0.55 * math.sin(2 * math.pi * 0.95 * t + n))
    co, si = math.cos(turn), math.sin(turn)
    corner = lambda u, v: (cx + ((u - px) * co - (v - py) * breath * si) * s, cy + ((u - px) * si + (v - py) * breath * co) * s)  # noqa: E731
    return dict(s=s, cx=cx, cy=cy, px=px, py=py, turn=turn, breath=breath, corners=[corner(0, 0), corner(size[0], 0), corner(size[0], size[1]), corner(0, size[1])])


def shown_edges(scene):
    """The sides where a photo cuts its person and that the frame would show: a hood or an arm that ends in a straight line."""
    out, people, cards = [], scene.get('people', []), everybody()
    camera, towards = scene.get('camera', [[0, 1.0], [scene['seconds'], 1.08]]), scene.get('towards', [0.5, 0.45])
    for i in range(0, round(scene['seconds'] * FPS), 3):
        t = i / FPS
        for n, p in enumerate(people):
            where = spot(people, n, t)
            if not where or where[5] > 14 or where[3] < 1:      # sliding or coming in: nobody sees an edge
                continue
            card = cards[p['who']]
            nw, ne, se, sw = laid(p, card, card['size'], where, zoom(camera, t), towards, t, n)['corners']
            seen = dict(top=max(nw[1], ne[1]) > 4, bottom=min(se[1], sw[1]) < H - 4, left=max(nw[0], sw[0]) > 4, right=min(ne[0], se[0]) < W - 4)
            for side in card['cut']:
                if seen[side] and (n, side) not in [o[:2] for o in out] and side not in p.get('hidden', []):
                    out.append((n, side, f"{p['who']} (person {n}): at {t:.1f} s the {side} of the frame shows where its photo ends; a bigger \"print\", another \"x\" or \"y\", or \"hidden\": [\"{side}\"] if somebody stands in front"))
    return [o[2] for o in out]


def draw(frame, p, where, z, towards, t, n):
    """One person on the frame."""
    seen, shake, run = where[3:]
    if seen <= 0.02:
        return
    im, card = cutout(p['who'])
    g = laid(p, card, im.size, where, z, towards, t, n)
    s, cx, cy, turn, breath = g['s'], g['cx'], g['cy'], g['turn'], g['breath']
    xs, ys = [q[0] for q in g['corners']], [q[1] for q in g['corners']]
    a, b = max(0, math.floor(min(xs))), max(0, math.floor(min(ys)))
    c, d = min(W, math.ceil(max(xs))), min(H, math.ceil(max(ys)))
    if c <= a or d <= b:
        return
    src = im if s > 0.5 else small(p['who'], 2 if s > 0.25 else 4)
    k = im.width / src.width
    co, si, sx, sy = math.cos(turn), math.sin(turn), 1 / s / k, 1 / s / breath / k
    px, py = g['px'] / k, g['py'] / k
    ly = src.transform((c - a, d - b), Image.AFFINE, (co * sx, si * sx, px + ((a - cx) * co + (b - cy) * si) * sx,
                                                      -si * sy, co * sy, py + ((cx - a) * si + (b - cy) * co) * sy), Image.BICUBIC)
    if shake > 0:
        if shake > 0.5 and n % 3 == 1:
            return                                                         # the flicker of a bad signal
        ly = broken(ly, shake, n * 7 + int(t * FPS))
    if run > 14:
        ly = smear(ly, int(min(run, 170)))
    if p.get('blur'):
        ly = ly.filter(ImageFilter.GaussianBlur(p['blur']))
    rgb, al = ly.convert('RGB'), ly.getchannel('A')
    light, warm = p.get('light', 1.0), p.get('warm', 0.0)
    if light != 1 or warm:
        rgb = Image.merge('RGB', [ch.point(lambda v, m=m: min(255, int(v * m))) for ch, m in zip(rgb.split(), (light * (1 + warm), light, light * (1 - warm)))])
    if seen < 1:
        al = al.point(lambda v: int(v * seen))
    dark = p.get('shadow', 0.3) * seen
    if dark:
        soft = Image.new('L', (W // 4, H // 4), 0)
        soft.paste(al.resize((max(1, (c - a) // 4), max(1, (d - b) // 4))), ((a + 14) // 4, (b + 22) // 4))
        soft = soft.filter(ImageFilter.GaussianBlur(9)).resize((W, H), Image.BILINEAR).point(lambda v: int(v * dark))
        frame.paste((0, 0, 0), (0, 0), soft)
    frame.paste(rgb, (a, b), al)


@lru_cache(None)
def small(who, k):
    im = cutout(who)[0]
    return im.resize((im.width // k, im.height // k), Image.LANCZOS)


def smear(im, run):
    """The trail of somebody who slides fast."""
    a = np.asarray(im, np.float32)
    a[..., :3] *= a[..., 3:] / 255
    c = np.cumsum(np.pad(a, ((0, 0), (run // 2 + 1, run // 2), (0, 0))), axis=1)
    a = (c[:, run:] - c[:, :-run])[:, :im.width] / run
    a[..., :3] = a[..., :3] / np.maximum(a[..., 3:], 1) * 255
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA')


def film(v, seconds, room=1.0):
    """The frames of a clip that fills the picture (the width it needs is cut around "x")."""
    import clipreel as cr
    w, h = round(W * room / 2) * 2, round(H * room / 2) * 2
    grade = cr.graded(v)
    vf = (f"{cr.hidden(v)}setpts=(PTS-STARTPTS)/{v.get('speed', 1)},fps={FPS},scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,"
          f"crop={w}:{h}:(iw-{w})*{v.get('x', 0.5)}:(ih-{h})*{v.get('y', 0.5)}{grade}")
    n = round(seconds * FPS)
    p = subprocess.Popen(['ffmpeg', '-v', 'fatal', '-ss', str(v.get('from', 0)), '-i', str(cr.find(v['clip'])), '-an', '-vf', vf, '-frames:v', str(n),
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    last = None
    try:
        for _ in range(n):
            raw = p.stdout.read(w * h * 3)
            last = Image.frombytes('RGB', (w, h), raw) if len(raw) == w * h * 3 else last
            yield last
    finally:                    # a part of the scene stops before the end of the clip
        p.kill()
        p.stdout.close()
        p.wait()


def places(scene):
    """The picture behind the people, frame by frame, bigger than the frame by ROOM. A plate puts the spot where its person stood
    under that person, as far as it reaches."""
    back, seconds = scene.get('back', {}), scene['seconds']
    n = round(seconds * FPS)
    size = (round(W * ROOM / 2) * 2, round(H * ROOM / 2) * 2)
    if 'clip' in back:
        yield from film(back, seconds, ROOM)
        return
    if 'plate' in back:
        im = Image.open(PEOPLE / f"{back['plate']}-place.webp").convert('RGB')
        r = max(size[0] / im.width, size[1] / im.height)
        im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
        x0, y0, x1, y1 = everybody()[back['plate']]['print']
        mine = next((p for p in scene.get('people', []) if p['who'] == back['plate']), {})
        x, y = ((im.width - size[0]) * back['x'] if 'x' in back else (x0 + x1) / 2 * im.width - mine.get('x', 0.5) * size[0],
                (im.height - size[1]) * back['y'] if 'y' in back else (y0 + y1) / 2 * im.height - mine.get('y', 0.45) * size[1])
        x, y = round(min(max(x, 0), im.width - size[0])), round(min(max(y, 0), im.height - size[1]))
        im = im.crop((x, y, x + size[0], y + size[1]))
    else:
        im = Image.new('RGB', size, tuple(back.get('color', (18, 18, 24))))
    for _ in range(n):
        yield im


def behind(im, back, z, towards):
    """The place at this zoom, out of focus and darker if the scene says so."""
    zb = ROOM / (1 + (z - 1) * BEHIND)
    w, h = W * zb, H * zb
    left, top = (im.width - w) * towards[0], (im.height - h) * towards[1]
    fr = im.transform((W, H), Image.AFFINE, (w / W, 0, left, 0, h / H, top), Image.BICUBIC)
    if back.get('blur'):
        k = 2 if back['blur'] >= 4 else 1       # far out of focus: half the pixels are enough
        fr = fr.resize((W // k, H // k), Image.BILINEAR).filter(ImageFilter.GaussianBlur(back['blur'] / k)).resize((W, H), Image.BICUBIC)
    if back.get('light', 1) != 1:
        fr = fr.point(lambda v: min(255, int(v * back['light'])))
    return fr


LINES = {'stranger': [(0, 0.18), (0.18, 0.37), (0.37, 0.55), (0.55, 0.73), (0.73, 1)], 'okay': [(0, 0.25), (0.24, 0.51), (0.50, 0.76), (0.75, 1)]}
LINES['companion'] = LINES['stranger']


def reading(fr, p, z, towards, t, n, people):
    """The line of the print that the voice is reading stays in the light, everything else goes darker."""
    now = next((j for j, (a, b, _) in enumerate(p.get('read', [])) if a <= t < b), None)
    where = spot(people, n, t)
    if now is None or not where:
        return fr
    card, lines = everybody()[p['who']], LINES[p['who'].split('-')[0]]
    g = laid(p, card, card['size'], where, z, towards, t, n)
    x0, y0, x1, y1 = card['print']
    w, h = (x1 - x0) * card['size'][0] * g['s'], (y1 - y0) * card['size'][1] * g['s']
    begin, _, line = p['read'][now]
    before = p['read'][now - 1] if now and abs(p['read'][now - 1][1] - begin) < 0.02 else None      # from one line to the next the light slides
    q = ease((t - begin) / 0.16)
    a, b = [u + (v - u) * q for u, v in zip(lines[before[2] - 1], lines[line - 1])] if before else lines[line - 1]
    age = 1 if before else q
    m = Image.new('L', (W // 4, H // 4), 0)
    ImageDraw.Draw(m).rounded_rectangle([(g['cx'] - w / 2 - 40) / 4, (g['cy'] + (a - 0.5) * h - 30) / 4, (g['cx'] + w / 2 + 40) / 4, (g['cy'] + (b - 0.5) * h + 30) / 4], 9, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)
    return Image.composite(fr, fr.point(lambda v: int(v * (1 - 0.5 * age))), m)


@lru_cache(None)
def drops(seed=3):
    r = np.random.default_rng(seed)
    return [(r.uniform(-200, W + 60), r.uniform(0, H + 300), d) for d in r.uniform(0.35, 1.7, 620)]


def rain(fr, i, near, strength):
    """Streaks of rain, the near ones longer, faster and brighter."""
    lay = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(lay)
    for x, y, deep in drops():
        if (deep > 0.95) != near:
            continue
        yy = (y + i * 74 * deep) % (H + 300) - 200
        xx, long = x + yy * 0.1, 40 + 95 * deep
        d.line([(xx, yy), (xx + long * 0.1, yy + long)], fill=int(min(255, 46 + 88 * deep)), width=1 if deep < 0.9 else 2 if deep < 1.45 else 3)
    lay = lay.filter(ImageFilter.GaussianBlur(0.8)).point(lambda v: int(v * strength))
    return ImageChops.screen(fr, Image.merge('RGB', [lay.point(lambda v, m=m: int(v * m)) for m in (0.86, 0.93, 1.0)]))


RIB = ((158, 290), (517, 218))      # the rib of the leaf the clip shows folded in two
HALF = [(158, 290), (162, 268), (178, 238), (212, 196), (262, 152), (345, 119), (410, 114), (470, 131), (508, 165), (520, 200), (517, 218)]


@lru_cache(None)
def leaf():
    """A real leaf, cut by hand from a frame of the clip: half of it is folded away, so the other half is its mirror."""
    import clipreel as cr
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '2', '-i', str(cr.find('m1692.mp4')), '-frames:v', '1', '-vf', 'scale=1920:1080', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         check=True, capture_output=True).stdout
    im, (ax, ay), (bx, by) = Image.frombytes('RGB', (1920, 1080), raw), *[(2 * x, 2 * y) for x, y in RIB]
    turn = math.degrees(math.atan2(by - ay, bx - ax))
    long, wide = round(math.hypot(bx - ax, by - ay)), 330
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).polygon([(2 * x, 2 * y) for x, y in HALF], fill=255)
    co, si = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    flat = (co, -si, ax + wide * si, si, co, ay - wide * co)          # the rib lies flat at the bottom of the half
    up = im.transform((long, wide), Image.AFFINE, flat, Image.BICUBIC).point(lambda v: min(255, int(v * 1.75)))
    al = m.transform((long, wide), Image.AFFINE, flat, Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.5))
    whole = Image.new('RGBA', (long + 20, long + 20), (130, 60, 15, 0))
    y = (whole.height - 2 * wide) // 2
    for half, mask, top in ((up, al, y), (up.transpose(Image.FLIP_TOP_BOTTOM).point(lambda v: int(v * 0.86)), al.transpose(Image.FLIP_TOP_BOTTOM), y + wide)):
        half = half.copy()
        half.putalpha(mask)
        whole.paste(half, (10, top), mask)
    return whole.resize((320, 320), Image.LANCZOS)


def fall(fr, i, near, many):
    """Leaves that fall turning on themselves; the nearest ones are out of focus."""
    r = np.random.default_rng(11)
    for _ in range(int(many)):
        x, y, deep, a0, spin, f0, flip, sway = (r.uniform(*q) for q in ((0, W), (-260, H), (0.4, 1.9), (0, 360), (-4, 4), (0, 6.3), (0.05, 0.13), (20, 75)))
        tint = r.uniform(0.75, 1.15, 3) * (1.1, 0.95, 0.8)
        if (deep > 1.05) != near:
            continue
        yy = (y + i * 9.5 * deep + 260) % (H + 520) - 260
        size = 165 * deep
        im = leaf().resize((320, max(40, int(320 * abs(math.cos(f0 + flip * i))))), Image.BILINEAR)       # it turns over while it falls
        im = im.rotate(a0 + spin * i, Image.BICUBIC, expand=True)
        im = im.resize((max(4, int(im.width * size / 320)), max(4, int(im.height * size / 320))), Image.LANCZOS)
        if deep > 1.5:
            im = im.filter(ImageFilter.GaussianBlur(5 * (deep - 1.2)))
        c = im.split()
        rgb = Image.merge('RGB', [q.point(lambda v, m=m: min(255, int(v * m))) for q, m in zip(c[:3], tint)])
        fr.paste(rgb, (int(x + sway * math.sin(0.09 * i + f0) - im.width / 2), int(yy - size / 2)), c[3])
    return fr


def weather(fr, scene, i, near):
    w = scene.get('weather') or {}
    if w.get('rain'):
        fr = rain(fr, i, near, w['rain'])
    if w.get('leaves'):
        fr = fall(fr, i, near, w['leaves'])
    return fr


def picture(scene, i, place, over):
    t, people = i / FPS, scene.get('people', [])
    z, towards = zoom(scene.get('camera', [[0, 1.0], [scene['seconds'], 1.08]]), t), scene.get('towards', [0.5, 0.45])
    fr = weather(behind(place, scene.get('back', {}), z, towards), scene, i, False)
    for k, p in enumerate(people):
        where = spot(people, k, t)
        if where:
            draw(fr, p, where, z, towards, t, k)
    fr = weather(fr, scene, i, True)
    for k, p in enumerate(people):
        fr = reading(fr, p, z, towards, t, k, people)
    if over is not None:
        s = scene['front'].get('strength', 0.8)
        fr = ImageChops.screen(fr, over.point(lambda v: int(v * s)))
    for f in scene.get('flash', []):
        if 0 <= t - f < 0.3:
            fr = fr.point(lambda v, k=1 + 1.1 * math.exp(-(t - f) * 13): min(255, int(v * k)))
    g = scene.get('grain', 0.025)
    if g:
        r = np.random.default_rng(1000 + i)
        noise = Image.fromarray(np.clip(128 + r.normal(0, 255 * g, (H // 2, W // 2)), 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)
        fr = ImageChops.add(fr, Image.merge('RGB', [noise] * 3), 1, -128)
    return fr


def part(job):
    """A stretch of the scene, on its own core."""
    scene, a, b, out = job
    over = film(dict(scene['front']), scene['seconds']) if scene.get('front') else None
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '13', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for i, place in enumerate(places(scene)):
        lay = next(over) if over else None
        if a <= i < b:
            enc.stdin.write(picture(scene, i, place, lay).tobytes())
        if i >= b:
            break
    enc.stdin.close()
    if enc.wait():
        raise RuntimeError('ffmpeg could not write ' + out)
    return out


def noises(scene):
    """The small sounds of the scene: a pop for "pop", air for whoever slides or splits, a torn signal for "glitch", rain, thunder."""
    n = int(scene['seconds'] * SR)
    out, r = np.zeros(n + SR, np.float32), np.random.default_rng(5)

    def put(t, x, gain):
        i = max(0, int(t * SR))
        x = x[:max(0, len(out) - i)]
        out[i:i + len(x)] += x * gain

    def one(way, t, late):
        if way == 'pop':
            q = np.arange(int(0.09 * SR)) / SR
            put(t, np.sin(2 * np.pi * (520 * q - 1700 * q ** 2)) * np.exp(-q * 42) * np.minimum(1, q * 900), 0.7)
        elif way in ('split', 'left', 'right'):
            m = int(0.26 * SR)
            x = np.fft.rfft(r.normal(0, 1, m))
            f = np.fft.rfftfreq(m, 1 / SR)
            x = np.fft.irfft(x * np.exp(-((np.log(np.maximum(f, 1)) - np.log(1400)) / 0.75) ** 2), m)
            put(t - (0.05 if late else 0), x / np.abs(x).max() * np.sin(np.pi * np.linspace(0, 1, m)) ** 1.6, 0.42)
        elif way == 'glitch':
            m = int(0.2 * SR)
            x = np.repeat(r.normal(0, 1, m // 24 + 1), 24)[:m] * (np.repeat(r.random(m // 900 + 1), 900)[:m] > 0.4)
            put(t, np.clip(x, -1.5, 1.5) / 1.5 * np.linspace(1, 0.2, m), 0.26)
    def hiss(m, low, high):
        """Noise between two pitches."""
        f = np.maximum(np.fft.rfftfreq(m, 1 / SR), 1)
        x = np.fft.irfft(np.fft.rfft(r.normal(0, 1, m)) / (1 + (low / f) ** 4) / (1 + (f / high) ** 4), m)
        return x / np.abs(x).max()
    wet = (scene.get('weather') or {}).get('rain', 0)
    if wet:
        out[:n] += hiss(n, 900, 7000).astype(np.float32) * 0.3 * wet
    for f in scene.get('flash', []):
        m = int(1.6 * SR)
        put(f, hiss(m, 28, 170) * np.exp(-np.linspace(0, 1.6, m) * 2.6) * np.minimum(1, np.arange(m) / 500), 0.9)
    for p in scene.get('people', []):
        if p.get('at', 0) > 0:
            one(p.get('in', 'cut'), p['at'], False)
        if p.get('to', 1e9) < scene['seconds']:
            one(p.get('out', 'cut'), p['to'] - MOVE[p.get('out', 'cut')], True)
    return np.clip(out[:n], -1, 1)


def render(scene, out):
    n = round(scene['seconds'] * FPS)
    cores = min(4, os.cpu_count() or 2)
    cuts = [round(n * k / cores) for k in range(cores + 1)]
    with tempfile.TemporaryDirectory() as td:
        jobs = [(scene, a, b, f'{td}/{k}.mp4') for k, (a, b) in enumerate(zip(cuts, cuts[1:])) if b > a]
        with ProcessPoolExecutor(cores) as ex:
            files = list(ex.map(part, jobs))
        Path(f'{td}/l.txt').write_text(''.join(f"file '{f}'\n" for f in files))
        x = np.zeros(int(scene['seconds'] * SR), np.float32) if scene.get('quiet') else noises(scene)
        Path(f'{td}/s.raw').write_bytes(x.astype('<f4').tobytes())
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{td}/l.txt', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', f'{td}/s.raw',
                        '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', str(out)], check=True)
    return out


def sheet(scene, out, k=12):
    """k moments of the scene side by side."""
    n = round(scene['seconds'] * FPS)
    want = sorted({min(n - 1, round((n - 1) * j / max(1, k - 1))) for j in range(k)})
    over = film(dict(scene['front']), scene['seconds']) if scene.get('front') else None
    got = []
    for i, place in enumerate(places(scene)):
        lay = next(over) if over else None
        if i in want:
            got.append((i, picture(scene, i, place, lay).resize((W // 4, H // 4), Image.LANCZOS)))
    cols = min(6, len(got))
    page = Image.new('RGB', (cols * (W // 4 + 6), -(-len(got) // cols) * (H // 4 + 6)), (40, 40, 40))
    d = ImageDraw.Draw(page)
    for j, (i, fr) in enumerate(got):
        x, y = (j % cols) * (W // 4 + 6), (j // cols) * (H // 4 + 6)
        page.paste(fr, (x, y))
        d.text((x + 6, y + 6), f'{i / FPS:.2f}', fill=(255, 255, 0))
    page.save(out, quality=88)
    return out


def gallery(out):
    """Everybody there is, on a grey ground: the key, the size of the print in pixels, the sides where the photo cuts the person."""
    who = everybody()
    cw, ch, cols = 300, 330, 7
    page = Image.new('RGB', (cols * cw, -(-len(who) // cols) * ch), (96, 96, 104))
    d = ImageDraw.Draw(page)
    for j, (key, card) in enumerate(who.items()):
        im = cutout(key)[0].copy()
        im.thumbnail((cw - 10, ch - 50))
        x, y = (j % cols) * cw, (j // cols) * ch
        page.paste(im, (x + 5, y + 44), im)
        d.text((x + 6, y + 4), key, fill=(255, 255, 255))
        d.text((x + 6, y + 18), f"{card['colour']}, print {card['px']} px", fill=(255, 255, 255))
        d.text((x + 6, y + 31), 'cut: ' + (', '.join(card['cut']) or 'nowhere'), fill=(255, 220, 120))
    page.save(out, quality=88)
    return out


def soft_prints(scene):
    for p in scene.get('people', []):
        card = everybody()[p['who']]
        most = max(zoom(scene.get('camera', [[0, 1.0]]), t / 10) for t in range(int(scene['seconds'] * 10) + 1))
        if p.get('print', 0.5) * W * most > card['px'] * 2.8 and p.get('to', scene['seconds']) - p.get('at', 0) > 0.4:
            yield f"{p['who']}: the print is stretched {p.get('print', 0.5) * W * most / card['px']:.1f} times, it will look soft"


def every(path, out=None, k=3):
    """All the scenes of a Reel: one sheet to look at, or the clips."""
    scenes, name = json.loads(Path(path).read_text(encoding='utf-8')), Path(path).name.split('.')[0]
    for key, scene in scenes.items():
        for line in (*shown_edges(scene), *soft_prints(scene)):
            print(f'{key}: {line}')
    if not out:
        for key, scene in scenes.items():
            print(render(scene, Path(os.environ.get('CLIPS', '.')) / f'{name}-{key}.mp4'), flush=True)
        return
    with tempfile.TemporaryDirectory() as td, ProcessPoolExecutor(min(4, os.cpu_count() or 2)) as ex:
        rows = [Image.open(f).copy() for f in ex.map(sheet, scenes.values(), [f'{td}/{j}.jpg' for j in range(len(scenes))], [k] * len(scenes))]
    cols = max(1, 1900 // max(r.width for r in rows))
    w, h = max(r.width for r in rows), max(r.height for r in rows) + 18
    page = Image.new('RGB', (cols * w, -(-len(rows) // cols) * h), (0, 0, 0))
    for j, (key, r) in enumerate(zip(scenes, rows)):
        page.paste(r, (j % cols * w, j // cols * h + 18))
        ImageDraw.Draw(page).text((j % cols * w + 4, j // cols * h + 3), key, fill=(255, 255, 0))
    page.save(out, quality=88)
    print(out)


def main(argv):
    if len(argv) < 2:
        sys.exit(__doc__)
    if argv[0] == 'people':
        return print(gallery(argv[1]))
    if argv[0] == 'all':
        return every(argv[1], *argv[2:3], *([int(argv[3])] if len(argv) > 3 else []))
    scene = json.loads(Path(argv[0]).read_text(encoding='utf-8'))
    for line in (*shown_edges(scene), *soft_prints(scene)):
        print(line)
    if argv[1].endswith('.jpg'):
        return print(sheet(scene, argv[1], int(argv[2]) if len(argv) > 2 else 12))
    print(render(scene, argv[1]))


if __name__ == '__main__':
    main(sys.argv[1:])
