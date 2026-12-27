#!/usr/bin/env python3
"""A drawn scene for "Explained" Reels: a message travels between two places while a clock runs, and comes back.

    python3 signal_scene.py scene.json out.mp4 [out.wav]

scene.json: {"from": "earth.jpg", "to": "mars.jpg",     photos cut as discs (from $CLIPS or this repository)
             "minutes": 22, "up": 4.4, "hold": 0.5, "back": 3.2,   seconds for the way there, on arrival, and back
             "labels": ["on the way", "and the same way back"], "tint_from": [90,150,255], "tint_to": [255,120,70],
             "clock": [[0, 0], [1.9, 1], [2.7, 5], [4.4, 22]]}     only if the voice counts: second of the scene, minutes shown
For the silent pigment schematic use examples/pigment-cycle.json and no WAV argument.
The clip is 1080x1920, 30 frames a second, silent, for a "clip" shot of clipreel.py. With a third name it writes the sound
too, for "sound" in the spec: a ping when the message leaves and arrives, ticks that follow the clock, a low hum on the way.
Our own drawing and our own sound: no AI label. A ready scene: examples/signal-mars.json (the Reel of 27 December 2026).
"""
import json
import math
import os
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'editor-kit'))
import photo_carousel as pc  # noqa: E402

W, H, FPS = 1080, 1920, 30
CLIPS = Path(os.environ.get('CLIPS', '.'))


def disc(path, r, crop=0.0):
    im = Image.open(next(p for p in (Path(path), HERE.parent / path, CLIPS / path) if p.exists())).convert('RGB')
    s = min(im.size)
    im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2))
    if crop:
        c = int(s * crop)
        im = im.crop((c, c, s - c, s - c))
    im = im.resize((2 * r, 2 * r), Image.LANCZOS)
    m = Image.new('L', (2 * r, 2 * r), 0)
    ImageDraw.Draw(m).ellipse((1, 1, 2 * r - 2, 2 * r - 2), fill=255)
    im.putalpha(m.filter(ImageFilter.GaussianBlur(1.2)))
    return im


def glow(size, center, r, color, power):
    yy, xx = np.mgrid[0:size[1], 0:size[0]]
    d = np.sqrt((xx - center[0]) ** 2 + (yy - center[1]) ** 2)
    a = np.clip(1 - (d - r) / (r * power), 0, 1) ** 2.2 * (d > r * 0.9)
    layer = np.zeros((size[1], size[0], 3), np.float32)
    layer[:] = color
    return layer * a[..., None] * 0.55


def bezier(p0, p1, p2, t):
    a, b = 1 - t, t
    return (a * a * p0[0] + 2 * a * b * p1[0] + b * b * p2[0], a * a * p0[1] + 2 * a * b * p1[1] + b * b * p2[1])


def minutes_at(keys, t):
    """The minutes on the clock at second t: from key to key without a jolt, so that it says what the voice says."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t < t1:
            q = (t - t0) / (t1 - t0)
            return a + (b - a) * q * q * (3 - 2 * q)
    return keys[-1][1]


def main(scene, out):
    s = json.loads(Path(scene).read_text())
    if s.get('kind') == 'pigment_cycle':
        return pigment_cycle(s, out)
    up, hold, back, mins = s.get('up', 4.4), s.get('hold', 0.5), s.get('back', 3.2), s.get('minutes', 22)
    total = up + hold + back
    r0, r1, c0, c1 = 330, 165, (540, 1745), (540, 372)
    A, C, B = (585, 1425), (1015, 930), (600, 540)
    rng = np.random.default_rng(4)
    base = np.zeros((H, W, 3), np.float32)
    g = np.linspace(0, 1, H)[:, None]
    base[..., 0], base[..., 1], base[..., 2] = 5 + 7 * g, 7 + 10 * g, 20 + 26 * g
    base += glow((W, H), c0, r0, s.get('tint_from', [90, 150, 255]), 0.55) + glow((W, H), c1, r1, s.get('tint_to', [255, 120, 70]), 0.7)
    stars = [(rng.integers(0, W), rng.integers(0, H), rng.uniform(0.5, 1.8), rng.uniform(60, 220), rng.uniform(0, 6.3)) for _ in range(260)]
    e, m = disc(s['from'], r0, s.get('crop_from', 0)), disc(s['to'], r1, s.get('crop_to', 0))
    big, small = pc.font(pc.BRANDS['sowld']['display'], 190, 800), pc.font(pc.BRANDS['sowld']['body'], 46, 600)
    labels = s.get('labels', ['on the way', 'and the same way back'])
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', str(out)], stdin=subprocess.PIPE)
    n = round(total * FPS)
    for k in range(n):
        t = k / FPS
        ease = lambda u: u * u * (3 - 2 * u) if u < 1 else 1.0  # noqa: E731
        if t < up and s.get('clock'):
            shown = minutes_at(s['clock'], t)
            u, way, clock = shown / mins, 1, shown * 60
        elif t < up:
            u, way, clock = ease(t / up), 1, mins * 60 * (t / up) ** 1.25
        elif t < up + hold:
            u, way, clock = 1.0, 0, mins * 60
        else:
            v = (t - up - hold) / back
            u, way, clock = 1 - ease(v), -1, mins * 60 * (1 + v ** 1.1)
        fr = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
        d = ImageDraw.Draw(fr)
        for x, y, r, b, ph in stars:
            v = int(b * (0.7 + 0.3 * math.sin(2.2 * t + ph)))
            d.ellipse((x - r, y - r, x + r, y + r), fill=(v, v, min(255, v + 18)))
        for q in range(0, 100, 2):
            x, y = bezier(A, C, B, q / 100)
            d.ellipse((x - 2.4, y - 2.4, x + 2.4, y + 2.4), fill=(74, 84, 124))
        fr.paste(e, (c0[0] - r0, c0[1] - r0), e)
        beat = 1 + 0.05 * math.exp(-max(0, t - up) * 7) * (t >= up)
        mm = m if beat < 1.002 else m.resize((round(2 * r1 * beat),) * 2, Image.BICUBIC)
        fr.paste(mm, (c1[0] - mm.width // 2, c1[1] - mm.height // 2), mm)
        light = Image.new('RGB', (W, H), 0)
        ld = ImageDraw.Draw(light)
        for j in range(26):  # the tail
            p = u - way * j * 0.0085
            if 0 <= p <= 1:
                x, y = bezier(A, C, B, p)
                a = (1 - j / 26) ** 1.6
                rr = 15 * a + 2
                ld.ellipse((x - rr, y - rr, x + rr, y + rr), fill=tuple(int(c * a) for c in (150, 200, 255)))
        if t >= up and t < up + 0.45:  # it arrives: a ring opens
            z = (t - up) / 0.45
            rr = r1 + 150 * z
            ld.ellipse((c1[0] - rr, c1[1] - rr, c1[0] + rr, c1[1] + rr), outline=tuple(int(c * (1 - z)) for c in (255, 180, 130)), width=9)
        fr = ImageChops.add(fr, light.filter(ImageFilter.GaussianBlur(9)))
        x, y = bezier(A, C, B, u)
        d = ImageDraw.Draw(fr)
        if 0 < u < 1:
            d.ellipse((x - 10, y - 10, x + 10, y + 10), fill=(255, 255, 255))
        clock = int(clock)
        txt = f'{clock // 60:02d}:{clock % 60:02d}'
        wtxt = big.getlength('00:00')
        d.text((70, 742), txt, font=big, fill=(255, 255, 255))
        d.text((78, 952), 'minutes ' + labels[0 if t < up + hold else 1], font=small, fill=(176, 188, 226))
        enc.stdin.write(np.asarray(fr).tobytes())
    enc.stdin.close()
    if enc.wait():
        sys.exit('ffmpeg could not write ' + str(out))
    print(json.dumps(dict(seconds=round(total, 2), up=up, back_from=round(up + hold, 2), clock_width=round(wtxt))))


def pigment_cycle(s, out):
    """Original schematic: pigment stays in place as one cell fades and another arrives.

    This illustrates a capture/release/recapture model, not microscopy, scale or a
    time-lapse of a human tattoo. No figures or imagery from the research are used.
    """
    total = float(s.get('seconds', 18))
    release, arrive, captured = (float(s.get(k, v)) for k, v in
                                 (('release', 5), ('arrive', 8), ('captured', 13)))
    if not 0 < release < arrive < captured < total:
        raise ValueError("Expected release < arrive < captured within the duration")
    yy = np.arange(H)[:, None]
    rng = np.random.default_rng(21608)
    noise = rng.normal(0, 1.4, (H, W, 1))
    base = np.empty((H, W, 3), np.float32)
    for k, (a, b) in enumerate(((230, 160), (187, 111), (167, 107))):
        base[..., k] = a + (b - a) * yy / H
    base += noise
    base = Image.fromarray(np.clip(base, 0, 255).astype('uint8')).convert('RGBA')
    particles = [(float(rng.uniform(365, 705)), float(rng.uniform(765, 1135)),
                  float(rng.uniform(12, 27))) for _ in range(32)]

    def cell(frame, x, y, radius, alpha, phase, colour):
        if alpha <= 0:
            return frame
        layer = Image.new('RGBA', (W, H))
        d = ImageDraw.Draw(layer)
        points = []
        for a in np.linspace(0, math.tau, 100):
            rr = radius * (1 + .055 * math.sin(5 * a + phase) + .025 * math.sin(9 * a - phase))
            points.append((x + rr * math.cos(a), y + rr * 1.16 * math.sin(a)))
        d.polygon(points, fill=(*colour, round(75 * alpha)))
        d.line(points + points[:1], fill=(*colour, round(195 * alpha)), width=13, joint='curve')
        d.ellipse((x - 190, y - 70, x - 40, y + 100), fill=(*colour, round(100 * alpha)))
        return Image.alpha_composite(frame, layer.filter(ImageFilter.GaussianBlur(2)))

    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                            '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264',
                            '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', str(out)],
                           stdin=subprocess.PIPE)
    for n in range(round(total * FPS)):
        t = n / FPS
        fr = base.copy()
        # Soft tissue cells move throughout; the pigment below does not follow them.
        for j, (cx, cy) in enumerate(((90, 370), (1000, 1500), (90, 1640), (1000, 250))):
            fr = cell(fr, cx + 14 * math.sin(t * .45 + j), cy, 250, .24, t * .3 + j, (120, 79, 107))
        old = max(0, min(1, (arrive - t) / (arrive - release)))
        q = max(0, min(1, (t - arrive) / (captured - arrive)))
        q = q * q * (3 - 2 * q)
        fr = cell(fr, 540, 970, 330, old, t * .35, (49, 91, 126))
        fr = cell(fr, 1490 - 950 * q, 970, 330, 1, t * .35 + 2, (50, 106, 128))
        d = ImageDraw.Draw(fr)
        for i, (x, y, r) in enumerate(particles):
            # Tiny in-place drift keeps the drawing alive, with no pigment transport.
            x += 2 * math.sin(t * .7 + i)
            y += 2 * math.cos(t * .5 + i)
            d.ellipse((x-r, y-r, x+r, y+r), fill=(31, 99, 69, 255))
            d.ellipse((x-r*.4, y-r*.55, x+r*.2, y-r*.05), fill=(87, 141, 89, 255))
        enc.stdin.write(np.asarray(fr.convert('RGB')).tobytes())
    enc.stdin.close()
    if enc.wait():
        sys.exit('ffmpeg could not write ' + str(out))
    print(json.dumps(dict(kind='pigment_cycle', seconds=total, release=release,
                          arrive=arrive, captured=captured, schematic=True)))


def sound(scene, out, rate=44100):
    """The sound of the same scene, second by second with the picture."""
    s = json.loads(Path(scene).read_text(encoding='utf-8'))
    up, hold, back = (float(s.get(k, v)) for k, v in (('up', 4.4), ('hold', 0.5), ('back', 3.2)))
    x, rng = np.zeros(int((up + hold + back + 0.6) * rate), np.float32), np.random.default_rng(3)

    def add(at, wave_, gain):
        i = int(at * rate)
        x[i:i + len(wave_)] += (wave_[:max(0, len(x) - i)] * gain).astype(np.float32)

    def tick(hz):
        t = np.arange(int(0.035 * rate)) / rate
        return np.sin(2 * np.pi * hz * t) * np.exp(-t * 160) + 0.25 * rng.standard_normal(len(t)) * np.exp(-t * 420)

    def ping(hz):
        t = np.arange(int(0.9 * rate)) / rate
        return (np.sin(2 * np.pi * hz * t) + 0.4 * np.sin(2 * np.pi * 2.01 * hz * t)) * np.exp(-t * 5.2) * np.minimum(1, t * 200)

    def hum(seconds, a, b):
        t = np.arange(int(seconds * rate)) / rate
        return np.sin(2 * np.pi * np.cumsum(a + (b - a) * (t / seconds) ** 1.4) / rate) * np.sin(np.pi * np.minimum(1, t / seconds)) ** 1.2

    add(0, ping(880), 0.28)
    for t in np.arange(0.4, up - 0.1, 0.35):
        add(t, tick(1900), 0.20)
    add(0, hum(up, 70, 190), 0.10)
    add(up, ping(1318), 0.42)
    for t in np.arange(up + hold + 0.15, up + hold + back - 0.05, 0.15):
        add(t, tick(1500), 0.17)
    add(up + hold, hum(back, 190, 75), 0.09)
    add(up + hold + back - 0.02, ping(880), 0.30)
    with wave.open(str(out), 'wb') as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(rate)
        f.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes())


if __name__ == '__main__':
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__)
    main(*sys.argv[1:3])
    if len(sys.argv) == 4:
        sound(sys.argv[1], sys.argv[3])
