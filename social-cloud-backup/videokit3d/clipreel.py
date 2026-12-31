#!/usr/bin/env python3
"""Reels cut from real footage and real photos (owner, 22 December 2026: posts die because they look machine-made).

    python3 clipreel.py spec.json <reel folder> --sheet         first: three frames of every shot in sheet.jpg, in seconds
    python3 clipreel.py spec.json <reel folder> [--stills]      then: reel.mp4, cover.jpg (first frame, or the second "cover" says) and stills.jpg

spec.json:
  {"brand": "sin", "title": "This is not CGI.", "seconds": 16.5 (only without a voice),
   "cover": 2.3,        the second shown in the profile's grid, when the first frame is not the best one ("say:2+0.4" works too)
   "hook": {"text": "This is not CGI.", "to": 2.8, "y": 0.14},         big, in white boxes, from the first frame; between 0.13 and 0.7,
                                                                       because the profile grid shows only the middle of the cover
   "shots": [{"at": 0, "clip": "edl.mp4", "from": 13.0, "speed": 1, "crop": [x, y, w, h]},   fills the frame
             {"at": 2.4, "clip": "edl.mp4", "from": 171, "stack": [[x,y,w,h], [x,y,w,h]]},   two views, one above the other;
                 a view of another clip or moment is {"clip": "b.mp4", "from": 3, "speed": 1, "crop": [x,y,w,h]}
                 "hide": [[x, y, w, h]] on a clip fills those boxes (pixels of the clip) from what is around them: a logo on a shirt
             {"at": 5, "photo": "tio.jpg", "move": "in|out|left|right|up|down", "focus": [0.5, 0.4], "zoom": 1.12},
             {"at": 8, "photo": "panorama.jpg", "path": [[0, 0.3, 0.5, 1], [4, 0.6, 0.5, 1]]}],   the camera travels: at second
                 0 it looks at 30 % of the width, at second 4 at 60 %; the last number is the zoom. Clips take "path" too
   "texts": [{"text": "Touchdown.", "at": 12.2, "to": 14, "y": 0.72, "style": "white|accent|bare"}],
   "sound": [{"clip": "edl.mp4", "from": 17.8, "to": 20.9, "at": 0, "gain": 1, "fade": 0.04, "rise": 0.04}],
   "say": [{"text": "In Catalonia, kids hit a log until it poops.", "at": 0.2, "caps": ["In Catalonia,", ...]}],
   "voice": "en-US-AndrewMultilingualNeural", "rate": "+4%", "grade": "warm|clean|bright|night|grey" (clips only), "music": {"brand": "sin", "seed": 7, "gain": 0.35, "beat": 0.5}}

Since 30 December 2026 a new Reel has no synthetic voice (AUTOMATION_RULES.md, 0i): "seconds", "texts" with "style": "clean" (white letters
without a box, *heavy* words between asterisks), the real "sound" of the clips and "music": {"track": 443, "from": 3.2, "gain": 0.7},
a real piece of Mixkit's free music by its number ("hush": [[7.6, 9.4]] stops it between two seconds).
"say" is a synthetic voice (reel.json "voiced": true, declared as AI); a sentence without "at" follows the one before
it, "y" moves its captions, a number or one per caption (never over a face: look at every shot),
"|" in a text or a caption starts a new line where the writer wants it,
"loudspeaker": true (for one line or for the whole Reel) makes the voice an announcement on a plane,
"voice", "rate" and "style" (white, accent, bare, karaoke) may differ for each line, so two people can talk to each other, and shots or texts may start on it with "at": "say:2" (or "say:2+0.4"). "caps_style": "karaoke" is for a Reel that explains something: no box, the whole
line in pale letters and the word being said in full white, as in the explainers people watch to the end.
"sound" is a real recording: reel.json
"voiced": true with "voice_source": "recording" when it holds a real voice. Clips live in the folder $CLIPS.
"""
import json
import math
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'editor-kit'))
sys.path.insert(1, str(HERE.parent))
import content_review  # noqa: E402
import photo_carousel as pc  # noqa: E402

W, H, FPS, SR = 1080, 1920, 30, 44100
GRID = (240, 1680)
Image.MAX_IMAGE_PIXELS = None  # NASA panoramas go past Pillow's default ceiling
CLIPS = Path(os.environ.get('CLIPS', '.'))
MUSIC = Path(os.environ.get('MUSIC') or CLIPS.parent / 'music')      # the tracks, by their Mixkit number: film.py brings them
# Stock clips often come flat and grey: "grade": "warm" gives them contrast and the colour of a lit room, "clean" only a
# little contrast for clips that are warm already (faces keep their colour), "bright" lifts footage filmed in the dark, "night"
# lifts a dark bedroom twice as much, "grey" takes the pink cast of the cameras on the Moon away. Two can be joined: "bright+grey".
GRADES = {'bright': "curves=all='0/0 0.18/0.27 0.45/0.63 0.75/0.88 1/1',eq=saturation=1.25", 'grey': 'eq=saturation=0.2',
          'night': "curves=all='0/0 0.08/0.20 0.22/0.50 0.5/0.82 1/1',eq=saturation=1.15",
          'clean': "curves=all='0/0 0.22/0.17 0.5/0.53 0.78/0.84 1/1',eq=saturation=1.12",
          'warm': "curves=all='0/0 0.22/0.15 0.5/0.55 0.78/0.88 1/1',eq=saturation=1.28,colorbalance=rs=.02:bs=-.03:rm=.07:bm=-.09:rh=.05:bh=-.07",
          'sky': "curves=all='0/0 0.25/0.27 0.6/0.55 0.88/0.70 1/0.76',colorbalance=rh=-.05:gh=.01:bh=.09,eq=saturation=1.1"}       # filmed against a white sky: the white comes down to a pale blue, white words can be read
LOOK = {'sp': 'sp', 'sin': 'sowld', 'gms': 'gms'}


def find(name):
    """A file as it is named, or in this repository (editorial/sources/...), or in $CLIPS."""
    return next((p for p in (Path(name), HERE.parent / name) if p.exists()), CLIPS / name)


def graded(shot):
    """The filters of the shot's "grade", ready to follow another filter."""
    return ''.join(',' + GRADES[g] for g in (shot.get('grade') or '').split('+') if g)


def boxes(text, brand, style, size, y):
    """The words as an RGBA layer the size of the frame, in the boxes of the native carousel look."""
    b = pc.BRANDS[LOOK[brand]]
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    if style in ('clean', 'ink', 'deep'):
        return clean(text, b, size, y, dark=style == 'ink', deep=style == 'deep')
    if '|' in text:  # the writer chose the lines, as in the carousels
        ls = [x.strip() for x in text.split('|')]
        f = next(f for f in (pc.font(b['display'], z, 780) for z in range(size, 40, -2)) if max(map(f.getlength, ls)) <= W - 170)
    else:
        f, ls = pc.fit(text, b['display'], size, 50, W - 170, 4, 780)
        ls = pc.balanced(text, f, len(ls), W - 170)
    if style.startswith('karaoke'):
        return karaoke(layer, text, b, int(style.split(':')[1]), size, y)
    asc, desc = f.getmetrics()
    top = int(y * H)
    if style == 'bare':
        d = ImageDraw.Draw(layer)
        for k, ln in enumerate(ls):
            x, yy = (W - f.getlength(ln)) / 2, top + k * f.size * 1.1
            d.text((x, yy), ln, font=f, fill=(255, 255, 255, 255), stroke_width=7, stroke_fill=(0, 0, 0, 235))
        return layer
    ink, paper = ((14, 14, 18, 255), (255, 255, 255, 255)) if style == 'white' else ((255, 255, 255, 255), b['accent'] + (255,))
    pc.text_boxes(layer, ls, f, top, ink, paper)
    return layer


def clean(text, b, size, y, dark=False, deep=False):
    """White letters straight on the picture, no box (owner, 30 December 2026, after curiosita.lab and gatewaytomarz): light words, the
    ones between *asterisks* heavy, at most two lines; a soft shade behind them keeps them readable on a white sky. dark (style "ink"): nearly
    black letters without the shade, for a picture that is white where the words lie (a hoodie photographed on a white ground). deep (style
    "deep"): white letters on a darker, wider shade, for machinery, scaffolding and crowds behind the words."""
    face, heavy, rows = b['body'] if b['serif'] else b['display'], False, [[]]
    for part in re.split(r'([*|])', text):
        if part == '*':
            heavy = not heavy
        elif part == '|':
            rows.append([])
        else:
            rows[-1] += [(w, heavy) for w in part.split()]
    f = lambda z, h: pc.font(face, z, 840 if h else 540)  # noqa: E731
    wide = lambda row, z: sum(f(z, h).getlength(w) for w, h in row) + .26 * z * (len(row) - 1)  # noqa: E731
    if len(rows) == 1 and wide(rows[0], size) > W - 200:      # two lines as even as they can be
        cut = min(range(1, len(rows[0])), key=lambda k: max(wide(rows[0][:k], size), wide(rows[0][k:], size)))
        rows = [rows[0][:cut], rows[0][cut:]]
    z = next(z for z in range(size, 30, -2) if max(wide(r, z) for r in rows) <= W - 150)
    ink, shade = Image.new('RGBA', (W, H), (0, 0, 0, 0)), Image.new('L', (W, H), 0)
    d, ds = ImageDraw.Draw(ink), ImageDraw.Draw(shade)
    for k, row in enumerate(rows):
        x = (W - wide(row, z)) / 2
        for w, h in row:
            at = (x, y * H + k * z * 1.2)
            ds.text(at, w, font=f(z, h), fill=255, stroke_width=5)
            d.text(at, w, font=f(z, h), fill=(*((22, 22, 26) if dark else (255, 255, 255)), 255 if h else 236))
            x += f(z, h).getlength(w) + .26 * z
    if dark:
        return ink
    far = shade.resize((W // 4, H // 4)).filter(ImageFilter.GaussianBlur(24)).point(lambda v: min(196 if deep else 150, int(v * (2.1 if deep else 1.35)))).resize((W, H), Image.BILINEAR)
    near = shade.filter(ImageFilter.GaussianBlur(7)).point(lambda v: int(v * (.62 if deep else .5)))
    dark = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dark.putalpha(ImageChops.lighter(far, near))
    return Image.alpha_composite(dark, ink)


def karaoke(layer, text, b, said, size, y):
    """One caption, its word number `said` in full white: every word keeps the room of its heavy self, so nothing jumps."""
    ws = text.replace('|', ' ').split()
    face = b['body'] if b['serif'] else b['display']  # a serif in pale letters is lost on a film
    for z in range(size, 50, -4):
        heavy, light, gap = pc.font(face, z, 850), pc.font(face, z, 600), z * 0.27
        rows, line = [], []
        for i, w in enumerate(ws):
            if line and sum(heavy.getlength(ws[j]) for j in line) + gap * len(line) + heavy.getlength(w) > W - 190:
                rows, line = rows + [line], []
            line = line + [i]
        rows += [line]
        if len(rows) <= 2 and max(heavy.getlength(w) for w in ws) <= W - 190:
            break
    ink, shade = Image.new('RGBA', (W, H), (0, 0, 0, 0)), Image.new('L', (W, H), 0)
    d, ds = ImageDraw.Draw(ink), ImageDraw.Draw(shade)
    for r, row in enumerate(rows):
        x = (W - sum(heavy.getlength(ws[i]) for i in row) - gap * (len(row) - 1)) / 2
        for i in row:
            room, f = heavy.getlength(ws[i]), heavy if i == said else light
            at = (x + (room - f.getlength(ws[i])) / 2, y * H + r * z * 1.16)
            ds.text(at, ws[i], font=f, fill=255, stroke_width=7)
            d.text(at, ws[i], font=f, fill=(255, 255, 255, 255 if i == said else 196))
            x += room + gap
    soft = shade.filter(ImageFilter.GaussianBlur(14)).point(lambda v: min(225, int(v * 1.9)))
    near = shade.filter(ImageFilter.GaussianBlur(3)).point(lambda v: int(v * 0.5))
    dark = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dark.putalpha(ImageChops.lighter(soft, near))
    return Image.alpha_composite(Image.alpha_composite(layer, dark), ink)


def said_words(caps, words, length_s, at, stop, y, size=104):
    """The layers of a karaoke caption: one for every word, from the moment it is said to the next one."""
    flat = [(k, i) for k, c in enumerate(caps) for i in range(len(c.replace('|', ' ').split()))]
    chars = lambda ws: np.cumsum([0] + [max(1, len(re.sub(r'\W', '', w))) for w in ws])  # noqa: E731
    mine = chars([w for c in caps for w in c.replace('|', ' ').split()])
    theirs = chars([w for _, w in words]) if words else mine
    begins = [w for w, _ in words] + [length_s] if words else list(np.linspace(0, length_s, len(mine)))
    ts = [at + float(np.interp(m / mine[-1] * theirs[-1], theirs, begins)) for m in mine[:-1]]
    ends = ts[1:] + [min(at + length_s + 0.15, stop)]
    ys = y if isinstance(y, list) else [y] * len(caps)
    return [dict(text=caps[k], at=a, to=max(b, a + 0.04), y=ys[k], style=f'karaoke:{i}', size=size) for (k, i), a, b in zip(flat, ts, ends)]


def grid_cut(hook, brand):
    """A profile shows only the middle 3:4 of the cover (240 to 1680 of 1920; on 26 December most of our titles were cut there):
    None when the title is inside it, else the "y" that would keep it inside."""
    y = hook.get('y', 0.1)
    layer = boxes(hook['text'], brand, hook.get('style', 'white'), hook.get('size', 116), y)
    box = layer.getchannel('A').point(lambda v: 255 * (v > 200)).getbbox() or (0, GRID[0], W, GRID[1])      # the letters, not their soft shade
    if box[1] >= GRID[0] and box[3] <= GRID[1]:
        return None
    return f'{y + (GRID[0] - box[1]) / H + 0.005:.2f} to {y + (GRID[1] - box[3]) / H - 0.005:.2f}'


def hidden(shot):
    """The filter that fills the boxes of "hide", for the start of a chain."""
    return ''.join('delogo=x={}:y={}:w={}:h={},'.format(*b) for b in shot.get('hide', []))


def views(shot):
    """The views of a clip shot, top to bottom; each knows its own clip, moment, speed and crop, and in a stack its own
    "grade" (the one of the shot goes over the whole picture, in read_clip)."""
    return [{**shot, 'grade': None, **(v if isinstance(v, dict) else {'crop': v})} for v in shot.get('stack') or [shot['crop']]]


def moving(shot):
    """A shot of film: a clip, or two views that each name their own."""
    return 'clip' in shot or bool(shot.get('stack'))


def read_clip(shot, frames):
    """Decoded frames of a clip shot, already cropped and scaled: uint8 (n, H, W, 3)."""
    parts = views(shot)
    h = H // len(parts)
    inputs, chains, labels = [], [], []
    for k, v in enumerate(parts):
        (x, y, w, ph), speed = v['crop'], v.get('speed', 1)
        r = W / h  # crop each view further to the shape it fills
        cw, ch = (w, round(w / r)) if w / ph < r else (round(ph * r), ph)
        fx, fy = v.get('focus', [0.5, 0.5])
        cx, cy = x + int((w - cw) * fx), y + int((ph - ch) * fy)
        inputs += ['-ss', str(v['from']), '-t', f'{frames / FPS * speed + 0.5:.3f}', '-i', str(find(v['clip']))]
        soft = ',unsharp=9:9:0.7:9:9:0' if W / cw > 2 else ''  # old, small footage: a little of its edge back
        time = f'minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:vsbmc=1' if speed < 0.7 else f'fps={FPS}'  # slow motion without steps
        chains.append(f'[{k}:v]{hidden(v)}crop={cw}:{ch}:{cx}:{cy},setpts=(PTS-STARTPTS)/{speed},{time},scale={W}:{h}:flags=lanczos{soft}{graded(v)},tpad=stop=-1:stop_mode=clone[o{k}]')
        labels.append(f'[o{k}]')
    join = ''.join(labels) + (f'vstack=inputs={len(parts)}' if len(parts) > 1 else 'null') + graded(shot) + '[v]'
    raw = subprocess.run(['ffmpeg', '-v', 'error', *inputs, '-an',
                          '-filter_complex', ';'.join(chains + [join]), '-map', '[v]', '-frames:v', str(frames),
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)  # a clip that ends early holds its last frame (tpad)


def camera(path, t, ease=True):
    """Where the camera looks at second t of a shot: "path" is a list of [second, x, y, zoom], eased from key to key.
    With "ease": false it moves evenly, to follow something that was measured frame by frame."""
    if t <= path[0][0]:
        return path[0][1:]
    for (t0, *a), (t1, *b) in zip(path, path[1:]):
        if t < t1:
            q = (t - t0) / (t1 - t0)
            q = q * q * (3 - 2 * q) if ease else q
            return [a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q, a[2] * (b[2] / a[2]) ** q]
    return path[-1][1:]


def looks(img, path):
    """The photo in halved sizes, so a wide view of a huge panorama stays clean: [(share of full size, picture), ...]."""
    base = max(W / img.width, H / img.height)
    top = min(1.0, base * max(k[3] for k in path))
    levels = [(top, img if top == 1 else img.resize((round(img.width * top), round(img.height * top)), Image.LANCZOS))]
    while levels[-1][0] * 0.5 >= base * min(k[3] for k in path) * 0.99:
        q, im = levels[-1]
        levels.append((q / 2, im.resize((im.width // 2, im.height // 2), Image.LANCZOS)))
    return levels


def path_frame(levels, size, shot, t):
    x, y, z = camera(shot['path'], t, shot.get('ease', True))
    w0, h0 = size
    s = max(W / w0, H / h0) * z  # screen pixels for one pixel of the full photo
    q, img = min((lv for lv in levels if lv[0] >= s * 0.99), key=lambda lv: lv[0], default=levels[0])
    s /= q
    w, h = W / s, H / s
    left = min(max(x * img.width - w / 2, 0), img.width - w)
    top = min(max(y * img.height - h / 2, 0), img.height - h)
    return img.transform((W, H), Image.AFFINE, (1 / s, 0, left, 0, 1 / s, top), Image.BICUBIC)


def clip_frames(shot, n):
    """The frames of a clip with a "path", one at a time and uncropped."""
    v = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', str(find(shot['clip']))],
                       check=True, capture_output=True, text=True).stdout.strip().split(',')
    w, h = int(v[0]), int(v[1])
    grade = graded(shot)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(shot['from']), '-i', str(find(shot['clip'])), '-an', '-vf',
                          f"{hidden(shot)}setpts=(PTS-STARTPTS)/{shot.get('speed', 1)},fps={FPS}{grade}", '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         stdout=subprocess.PIPE)
    last = None
    for _ in range(n):
        raw = p.stdout.read(w * h * 3)
        last = Image.frombytes('RGB', (w, h), raw) if len(raw) == w * h * 3 else last
        yield last
    p.stdout.close()
    p.wait()


def photo_frame(img, shot, p):
    """One frame of a photo with a slow, continuous move; p runs from 0 to 1."""
    z, move = shot.get('zoom', 1.12), shot.get('move', 'in')
    fx, fy = shot.get('focus', [0.5, 0.45])
    base = max(W / img.width, H / img.height)
    s = base * (1 + (z - 1) * (p if move == 'in' else 1 - p if move == 'out' else 1))
    w, h = W / s, H / s
    slide = (p - 0.5) * (z - 1) * 0.9
    cx = fx * img.width + (slide * w * (move == 'right') - slide * w * (move == 'left'))
    cy = fy * img.height + (slide * h * (move == 'down') - slide * h * (move == 'up'))
    x = min(max(cx - w / 2, 0), img.width - w)
    y = min(max(cy - h / 2, 0), img.height - h)
    return img.transform((W, H), Image.AFFINE, (1 / s, 0, x, 0, 1 / s, y), Image.BICUBIC)


def words(fr, t, layers, cache):
    """The words of second t on a frame; they pop in when they start after the first frame."""
    for j, (a, b, spec) in enumerate(layers):
        if not a <= t < b:
            continue
        if j not in cache:
            cache[j] = boxes(*spec)
        layer, age = cache[j], t - a
        if spec[2] == 'clean':      # they come up softly and leave softly; the first line is there from the first frame
            seen = min(1 if a <= 0 else (age + 1 / FPS) / .2, (b - t) / .13, 1)
            if seen < 1:
                up = round((1 - seen) * 12) if age < .2 else 0
                layer = ImageChops.offset(layer, 0, up)
                layer.putalpha(layer.getchannel('A').point(lambda v: int(v * seen)))
        elif a > 0 and age < 0.1 and not (spec[2].startswith('karaoke') and spec[2] != 'karaoke:0'):
            z = 0.9 + age
            small = layer.resize((round(W * z), round(H * z)), Image.BILINEAR)
            layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            layer.paste(small, ((W - small.width) // 2, round(spec[4] * H * (1 - z))))
        fr.paste(layer, (0, 0), layer)
    return fr


def load_photo(shot):
    img = Image.open(find(shot['photo'])).convert('RGB')
    if shot.get('crop'):
        x0, y0, x1, y1 = shot['crop']
        img = img.crop((round(x0 * img.width), round(y0 * img.height), round(x1 * img.width), round(y1 * img.height)))
    return img


def length(clip):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(find(clip))],
                                check=True, capture_output=True, text=True).stdout)


def preview(job):
    """Three frames of a shot (start, middle, end) without encoding anything: look at them before the real render."""
    shot, n0, n1, layers, _ = job
    n, out, cache = n1 - n0, [], {}
    # past its end a clip holds its last frame
    later = lambda v, k: dict(v, **{'from': min(length(v['clip']) - 0.12, v['from'] + k / FPS * v.get('speed', 1)), 'speed': 1})
    img = load_photo(shot) if 'photo' in shot else None
    levels = looks(img, shot['path']) if img and shot.get('path') else None
    for k in sorted({min(4, n - 1), n // 2, max(0, n - 4)}):
        if moving(shot) and not shot.get('path'):
            fr = Image.fromarray(read_clip(dict(shot, stack=[later(v, k) for v in views(shot)]), 1)[0])
        elif 'clip' in shot:
            full = next(clip_frames(later(shot, k), 1))
            fr = path_frame([(1.0, full)], full.size, shot, k / FPS)
        else:
            fr = path_frame(levels, img.size, shot, k / FPS) if levels else photo_frame(img, shot, k / max(1, n - 1))
        out.append((round((n0 + k) / FPS, 2), words(fr, (n0 + k) / FPS, layers, cache).convert('RGB').resize((W // 3, H // 3), Image.LANCZOS)))
    return out


def render_part(job):
    """One shot to an intermediate file; every shot runs on its own core."""
    shot, n0, n1, layers, out = job
    n = n1 - n0
    path = shot.get('path')
    clip = read_clip(shot, n) if moving(shot) and not path else None
    live = clip_frames(shot, n) if 'clip' in shot and path else None
    img = levels = None
    if clip is None and live is None:
        img = load_photo(shot)
        need = 1.25 * max(W / img.width, H / img.height)
        if path:
            levels = looks(img, path)
        elif need > 1:  # soft enlarging once, not on every frame
            img = img.resize((round(img.width * need), round(img.height * need)), Image.LANCZOS)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    cache = {}
    for k in range(n):
        if clip is not None:
            fr = Image.fromarray(clip[k])
        elif live is not None:
            full = next(live)
            fr = path_frame([(1.0, full)], full.size, shot, k / FPS)
        elif path:
            fr = path_frame(levels, img.size, shot, k / FPS)
        else:
            fr = photo_frame(img, shot, k / max(1, n - 1))
        punch = shot.get('punch', 0)
        if punch and k < 5:  # a small push on the cut
            z = 1 + punch * (1 - k / 5)
            fr = fr.resize((round(W * z), round(H * z)), Image.BICUBIC).crop(((round(W * z) - W) // 2, (round(H * z) - H) // 2, (round(W * z) - W) // 2 + W, (round(H * z) - H) // 2 + H))
        fr = words(fr, (n0 + k) / FPS, layers, cache)
        enc.stdin.write(np.asarray(fr.convert('RGB')).tobytes())
    enc.stdin.close()
    if enc.wait():
        raise RuntimeError('ffmpeg could not write ' + out)
    return out


def chunks(text):
    """A spoken sentence as captions of 2 to 4 words: they end where the sentence pauses, never on "the" or "of"."""
    out = []
    for part in re.findall(r'[^.,!?:;]+[.,!?:;]*', text):
        words = part.split()
        while words:
            n = min(4, len(words))
            while n > 1 and len(' '.join(words[:n])) > 20:
                n -= 1
            if n < len(words):
                while n > 1 and words[n - 1].lower().strip('"\'') in pc.LOOSE:
                    n -= 1
                if len(words) - n == 1 and n > 2:  # no single word left for the next caption
                    n -= 1
            out.append(' '.join(words[:n]))
            words = words[n:]
    return out


def ask_voice(text, voice, rate):
    """The Microsoft voice of a sentence, kept on this machine: a second preview or the final render does not ask again."""
    import hashlib
    import pickle
    from voicestory import edge_say
    # Owner's rule (SOCIAL_MARKET_RULES.md): the Spanish synthetic voice sounds fake, so a Reel speaks English.
    # Spanish stays in the written posts. It had slipped into ten Reels of 24 December to 6 January.
    if not voice.startswith('en-'):
        sys.exit(f'{voice}: a synthetic voice speaks English only (SOCIAL_MARKET_RULES.md). Rewrite the lines in English.')
    keep = Path(tempfile.gettempdir()) / 'clipreel-voice' / (hashlib.sha256(f'{voice}|{rate}|{text}'.encode()).hexdigest()[:24] + '.pkl')
    if keep.exists():
        return pickle.loads(keep.read_bytes())
    said = edge_say(text, voice, rate)
    keep.parent.mkdir(parents=True, exist_ok=True)
    keep.write_bytes(pickle.dumps(said))
    return said


def spoken(caps, times, stop, y, style='white'):
    """The captions of one sentence: each stays until the next, the last one never past stop, where the next sentence starts."""
    ends = [x[0] for x in times[1:]] + [min(times[-1][1] + 0.15, stop)]
    ys = y if isinstance(y, list) else [y] * len(caps)
    return [dict(text=c, at=a, to=b, y=h, style=style, size=88) for c, (a, _), b, h in zip(caps, times, ends, ys)]


def audio_of(clip, a, b, gain, fade=0.04, rise=0.04):
    """Seconds a to b of a recording, in stereo: (n, 2)."""
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a), '-t', f'{b - a:.3f}', '-i', str(find(clip)), '-vn', '-ac', '2', '-ar', str(SR),
                          '-f', 'f32le', '-'], check=True, capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).reshape(-1, 2).copy() * gain
    k = min(len(x) // 2, int(rise * SR))
    if k:
        x[:k] *= np.linspace(0, 1, k)[:, None]
        k = min(len(x) // 2, max(int(0.04 * SR), int(fade * SR)))
        x[-k:] *= np.linspace(1, 0, k)[:, None]
    return x


def announced(x, rate):
    """A voice from the loudspeakers of a plane or a station: only its middle, pressed, with a short echo of the room."""
    f = np.maximum(np.fft.rfftfreq(len(x), 1 / rate), 1)
    y = np.fft.irfft(np.fft.rfft(x) / (1 + (420 / f) ** 6) / (1 + (f / 3100) ** 8), len(x))
    y = np.tanh(3 * y / max(1e-6, np.abs(y).max()))
    d = min(len(y) - 1, int(0.055 * rate))
    y[d:] += 0.2 * y[:-d].copy()
    return (y / max(1e-6, np.abs(y).max()) * np.abs(x).max()).astype(np.float32)


def noises(rows, when, talk):
    """What is heard of a drawn scene, from drawkit/soundtrack.py: {"s": "pop", "at": "say:2+0.4", "gain": 1, "to": "say:3"}. The voice stays in front."""
    sys.path.insert(0, str(HERE.parent / 'drawkit'))
    from soundtrack import NOISES, SR as RATE
    n = len(talk)
    out = np.zeros(n, np.float32)
    for e in rows:
        a = when(e['at'])
        args = {k: v for k, v in e.items() if k not in ('s', 'at', 'to', 'gain')}
        if 'to' in e:
            args['d'] = max(0.05, when(e['to']) - a)
        y = np.asarray(NOISES[e['s']](**args), np.float32) * e.get('gain', 1)
        if RATE != SR:
            y = np.interp(np.arange(int(len(y) * SR / RATE)) * RATE / SR, np.arange(len(y)), y).astype(np.float32)
        i = max(0, int(a * SR))
        y = y[:max(0, n - i)]
        out[i:i + len(y)] += y
    hop, duck, g = SR // 100, [], 0.0
    for v in np.sqrt(np.convolve(talk ** 2, np.ones(hop * 5) / (hop * 5), 'same'))[::hop]:
        want = min(1, v / 0.05)
        g += (want - g) * (0.35 if want > g else 0.035)
        duck.append(g)
    return out * (0.42 * (1 - 0.48 * np.interp(np.arange(n), np.arange(len(duck)) * hop, duck))).astype(np.float32)


def spoken_and_written(spec):
    """Every word a Reel says or shows."""
    hook = spec.get('hook') or {}
    return ' '.join([spec.get('title', ''), hook.get('text', '') if isinstance(hook, dict) else str(hook),
                     *(x['text'] for x in spec.get('texts', [])), *(' '.join([s['text'], *s.get('caps', [])]) for s in spec.get('say', []))])


def main(spec_path, out_dir, stills=False, sheet=False):
    spec = json.loads(Path(spec_path).read_text(encoding='utf-8'))
    terms = spec['brand'] == 'sp' and content_review.offer_words(spoken_and_written(spec))
    if terms:
        sys.exit(f'"{terms}" states the terms of SocialPerks, and they are changing: the idea and trysocialperks.com, nothing else (AUTOMATION_RULES.md, section 6)')
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    brand, texts, voice = spec['brand'], list(spec.get('texts', [])), []
    starts, t = [], spec.get('say_from', 0.12)
    if spec.get('say'):
        from voicestory import align_caps, SR as VSR
        of = lambda s: (s['text'], s.get('voice') or spec.get('voice', 'en-US-AndrewMultilingualNeural'), s.get('rate') or spec.get('rate', '+4%'))  # noqa: E731
        with ThreadPoolExecutor(5) as ex:  # the service takes seconds for each sentence: ask for all of them together
            said = list(ex.map(lambda s: ask_voice(*of(s)), spec['say']))
        for s, (a, words) in zip(spec['say'], said):
            nz = np.where(np.abs(a) > 0.01)[0]
            cut = max(0, nz[0] - 500)
            a = a[cut:nz[-1] + 1000]
            words = [(max(0.0, w - cut / VSR), x) for w, x in words]
            if s.get('loudspeaker', spec.get('loudspeaker')):
                a = announced(a, VSR)
            at = s.get('at', t)
            starts.append(at)
            voice.append((at, a))
            caps = s.get('caps') or chunks(s['text'])
            t = at + len(a) / VSR + s.get('pause', 0.18)
            if s.get('show', True):
                look, h = s.get('style') or spec.get('caps_style', 'white'), s.get('y', spec.get('caps_y', 0.66))
                if look == 'karaoke':
                    texts += said_words(caps, words, len(a) / VSR, at, t, h)
                else:
                    texts += spoken(caps, align_caps([c.replace('|', ' ') for c in caps], words, len(a) / VSR, at), t, h, look)

    def when(v):
        if isinstance(v, str):
            m = re.fullmatch(r'say:(\d+)([+-][\d.]+)?', v)
            return starts[int(m.group(1)) - 1] + float(m.group(2) or 0)
        return float(v)
    total = float(spec.get('seconds') or t + spec.get('hold', 1.1))
    shots = [dict(s, at=when(s['at']), grade=s.get('grade', spec.get('grade'))) for s in spec['shots']]
    marks = [round(s['at'] * FPS) for s in shots] + [round(total * FPS)]
    assert marks[0] == 0 and marks == sorted(marks), 'the first shot starts at 0 and shots go in order'
    hook = spec['hook']
    cut = grid_cut(hook, brand)
    if cut:
        note = f'the title is cut in the profile grid: hook "y" {cut}, off faces and off the thing it names'
        print(note) if sheet else sys.exit(note)
    layers = [(0, when(hook.get('to', 3)), (hook['text'], brand, hook.get('style', 'white'), hook.get('size', 116), hook.get('y', 0.1)))]
    layers += [(when(x['at']), when(x['to']), (x['text'], brand, x.get('style', 'white'), x.get('size', 92), x.get('y', 0.7))) for x in texts]
    with tempfile.TemporaryDirectory() as td:
        jobs = [(s, a, b, layers, f'{td}/{k:02d}.mp4') for k, (s, a, b) in enumerate(zip(shots, marks, marks[1:])) if b > a]
        if sheet:
            with ProcessPoolExecutor(min(4, os.cpu_count() or 2)) as ex:
                rows = [f for part in ex.map(preview, jobs) for f in part]
            cols = min(8, len(rows))
            page = Image.new('RGB', (cols * (W // 3 + 6), -(-len(rows) // cols) * (H // 3 + 6)), (40, 40, 40))
            for i, (at, fr) in enumerate(rows):
                page.paste(fr, ((i % cols) * (W // 3 + 6), (i // cols) * (H // 3 + 6)))
            page.save(out_dir / 'sheet.jpg', quality=86)
            print(json.dumps(dict(seconds=round(total, 2), says=[round(x, 2) for x in starts], frames=[a for a, _ in rows])))
            return
        with ProcessPoolExecutor(min(4, os.cpu_count() or 2)) as ex:
            files = list(ex.map(render_part, jobs))
        Path(f'{td}/l.txt').write_text(''.join(f"file '{f}'\n" for f in files))
        n = int((total + 0.05) * SR)
        real, talk = np.zeros((n, 2), np.float32), np.zeros(n, np.float32)
        for s in spec.get('sound', []):
            x, a = audio_of(s['clip'], s['from'], s['to'], s.get('gain', 1), s.get('fade', 0.04), s.get('rise', 0.04)), int(when(s['at']) * SR)
            x = x[:max(0, n - a)]
            real[a:a + len(x)] += x
        for at, a in voice:
            x = np.interp(np.arange(int(len(a) * SR / VSR)) * VSR / SR, np.arange(len(a)), a).astype(np.float32)
            i = int(at * SR)
            x = x[:max(0, n - i)]
            talk[i:i + len(x)] += x / max(1e-6, np.abs(x).max()) * 0.9
        if spec.get('noises'):
            real += noises(spec['noises'], when, talk)[:, None]
        import soundfile as sf
        m = spec.get('music')
        if m and m.get('track'):      # a real piece of music (Mixkit, free for social media): the real sounds stay in front of it
            tune = audio_of(MUSIC / f"{m['track']}.mp3", m.get('from', 0), m.get('from', 0) + total, m.get('gain', .7), m.get('fade', 1.4), m.get('rise', .02))
            for off, on, *left in m.get('hush', ()):      # the music stops at second `off` and is back at second `on`; `left` is what stays of it
                t = np.arange(len(tune)) / SR
                tune = tune * (1 - (1 - (left[0] if left else 0)) * np.clip(np.minimum((t - off) / .05, (on - t) / .03) + .5, 0, 1))[:, None].astype(np.float32)
            loud = np.convolve(np.abs(real).max(1), np.ones(SR // 8) / (SR // 8), 'same')
            real[:len(tune)] += (tune * (1 - m.get('duck', .55) * np.minimum(1, loud[:len(tune)] / .12))[:, None]).astype(np.float32)
        sf.write(f'{td}/talk.wav', np.clip(real + talk[:, None], -1, 1), SR)
        inputs = ['-f', 'concat', '-safe', '0', '-i', f'{td}/l.txt', '-i', f'{td}/talk.wav']
        if m and not m.get('track'):
            subprocess.run([sys.executable, str(HERE / 'music3d.py'), m.get('brand', brand), str(m.get('seed', 7)), f'{total:.2f}', str(m.get('beat', 0.5)),
                            f"{max(0.0, total - 1.5):.2f}", f'{td}/m.wav'], check=True, stdout=subprocess.DEVNULL)
            inputs += ['-i', f'{td}/m.wav']
            af = (f"[1:a]asplit=2[v][k];[2:a]aresample={SR},volume={m.get('gain', 0.35)}[m];[m][k]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=350[d];"
                  "[v][d]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,alimiter=limit=.8:attack=3:release=60:level=disabled[a]")
        else:
            af = '[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=.8:attack=3:release=60:level=disabled[a]'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', af, '-map', '0:v', '-map', '[a]', '-t', f'{total:.3f}', '-r', str(FPS),
                        '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-maxrate', '7M', '-bufsize', '14M', '-pix_fmt', 'yuv420p',
                        '-c:a', 'aac', '-aac_tns', '0', '-b:a', '160k', '-ar', str(SR), '-ac', '2', '-movflags', '+faststart', str(out_dir / 'reel.mp4')], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(when(spec.get('cover', 0))), '-i', str(out_dir / 'reel.mp4'), '-frames:v', '1', '-q:v', '2',
                    str(out_dir / 'cover.jpg')], check=True)
    if stills:
        k = 12
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(out_dir / 'reel.mp4'), '-vf', f'fps={k / total:.5f},scale=300:-1,tile=6x2', '-frames:v', '1',
                        str(out_dir / 'stills.jpg')], check=True)
    print(json.dumps(dict(seconds=round(total, 2), shots=len(files), says=[round(x, 2) for x in starts])))


if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2], '--stills' in sys.argv, '--sheet' in sys.argv)
