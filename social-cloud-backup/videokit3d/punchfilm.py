#!/usr/bin/env python3
"""Punch film: a short vertical film from real photos and very few words, in under a minute of render (owner, 22 December
2026: "facciamo sì che vadano virali... pubblichiamo il triplo in tutti gli account"; 21 December: "facili, poche parole,
provocativi").

    python3 punchfilm.py spec.json out.mp4 [cover.jpg]

Why: on our own YouTube channel (131 Shorts, 22 November to 21 December) real films with motion and a story got the
views (story3d-2: 197 and 67; story3d-4: median 8) while carousels turned into slide shows had median 0 over 64 posts.
Every photo is a card moving in real perspective over its own blurred depth, or fills the screen with a moving camera;
the hook is readable in the first frame; words land on the beat, or on the spoken word when there is a voice; the last
frames return to the first picture, so the film loops.

spec.json:
  {"brand": "gms" | "sp" | "sowld",
   "voice": false | true | "en-US-AvaMultilingualNeural",   true picks the brand's voice (Ava for GMS, Andrew for the others)
   "seed": 7,
   "scenes": [{"text": "Send this to your *'I'm fine'* friend.",     words between * are in the accent colour
               "say": "optional: what the voice reads, when it differs from the text",
               "photo": "https://... | unsplash id | path, optionally #crop=x0,y0,x1,y1",
               "fit": "card" (default: the whole photo readable, words above it) | "full" (photo fills the screen)}, ...],
   "end": {"text": "Send it to *her*.", "say": "...", "pill": "@goodmessage_studio"}}

The first scene is the hook. Music: tones written in code (music3d.py), never a third-party track.
A film with a voice is realistic synthetic audio: write "voiced": true in reel.json and every publisher declares it.
"""
import json
import math
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
PUB = HERE.parent / 'publishers'
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'editor-kit'))
import photo_carousel as P  # noqa: E402  photo(): the shop, Unsplash or local source with an optional crop

W, H, FPS = 1080, 1920, 30
SR = 44100
BRANDS = {
    'gms': dict(font=PUB / 'gms/fonts/DMSerifDisplay-Regular.ttf', accent_font=PUB / 'gms/fonts/DMSerifDisplay-Italic.ttf', weight=None,
                accent=(255, 143, 184), pill=(206, 28, 98), voice='en-US-AvaMultilingualNeural', music='gms', tint=(20, 14, 20)),
    'sp': dict(font=PUB / 'sp/fonts/InterTight-latin.ttf', accent_font=None, weight=850,
               accent=(255, 104, 176), pill=(214, 31, 120), voice='en-US-AndrewMultilingualNeural', music='sp', tint=(14, 12, 22)),
    'sowld': dict(font=PUB / 'sin/fonts/InterTight-latin.ttf', accent_font=None, weight=820,
                  accent=(150, 156, 255), pill=(88, 86, 233), voice='en-US-AndrewMultilingualNeural', music='sin', tint=(10, 12, 22)),
}
BEAT = 0.5
MARGIN = 78


# ---------- easing
def out_cubic(x): return 1 - (1 - min(1.0, max(0.0, x))) ** 3
def out_back(x, s=1.4):
    x = min(1.0, max(0.0, x)) - 1
    return x * x * ((s + 1) * x + s) + 1


# ---------- text: every word is its own layer, so it can land on its beat
def font(brand, size, accent=False):
    b = BRANDS[brand]
    path = b['accent_font'] if accent and b['accent_font'] else b['font']
    f = ImageFont.truetype(str(path), size)
    if b['weight']:
        try:
            f.set_variation_by_axes([b['weight']])
        except Exception:
            pass
    return f


def tokens(text):
    """[(word, accented)] from "Send this to *her* now."; punctuation stays with its word."""
    out, on = [], False
    for raw in text.split():
        start = raw.startswith('*')
        word = raw.strip()
        if start:
            on = True
            word = word[1:]
        closes = re.search(r'\*(\W*)$', word)
        acc = on
        if closes:
            word = word[:closes.start()] + closes.group(1)
            on = False
        out.append((word.replace('*', ''), acc))
    return out


def plain(text):
    return ' '.join(w for w, _ in tokens(text))


def layout(brand, text, box_w, smax, smin, max_lines):
    toks = tokens(text)
    for size in range(smax, smin - 1, -4):
        fonts = {a: font(brand, size, a) for a in (False, True)}
        space = fonts[False].getlength(' ')
        lines, cur, width = [], [], 0.0
        for w, a in toks:
            ww = fonts[a].getlength(w)
            if cur and width + space + ww > box_w:
                lines.append((cur, width)); cur, width = [], 0.0
            width += (space if cur else 0) + ww
            cur.append((w, a, ww))
        lines.append((cur, width))
        orphan = len(lines) > 1 and len(lines[-1][0]) == 1 and len(toks) > 3 and lines[-1][1] < box_w * 0.28
        if len(lines) <= max_lines and max(l[1] for l in lines) <= box_w and not orphan:
            break
    return lines, fonts, size, space


def word_layers(brand, text, top=None, bottom=None, smax=136, smin=72, max_lines=4, box_w=W - 2 * MARGIN):
    """[(rgba, cx, cy)] for every word, in reading order, and the block's (y0, y1)."""
    b = BRANDS[brand]
    lines, fonts, size, space = layout(brand, text, box_w, smax, smin, max_lines)
    lead = size * (1.06 if b['weight'] else 1.02)
    height = lead * len(lines)
    y = top if top is not None else bottom - height
    y0 = y
    layers = []
    for words, width in lines:
        x = (W - width) / 2
        for w, a, ww in words:
            pad = 34
            im = Image.new('RGBA', (int(ww) + 2 * pad, int(size * 1.35) + 2 * pad), (0, 0, 0, 0))
            sh = Image.new('L', im.size, 0)
            ImageDraw.Draw(sh).text((pad, pad), w, font=fonts[a], fill=190)
            sh = sh.filter(ImageFilter.GaussianBlur(12))
            shadow = Image.new('RGBA', im.size, (0, 0, 0, 0)); shadow.putalpha(sh)
            im.alpha_composite(shadow, (0, 0))
            ImageDraw.Draw(im).text((pad, pad), w, font=fonts[a], fill=(b['accent'] if a else (255, 255, 255)) + (255,))
            layers.append((cv2.cvtColor(np.asarray(im), cv2.COLOR_RGBA2BGRA), x + ww / 2, y + size * 0.675))
            x += ww + space
        y += lead
    return layers, (y0, y)


def blend(dst, rgba, cx, cy, scale=1.0, alpha=1.0):
    if alpha <= 0.01:
        return
    if abs(scale - 1) > 0.004:
        rgba = cv2.resize(rgba, None, fx=scale, fy=scale, interpolation=cv2.INTER_LINEAR)
    h, w = rgba.shape[:2]
    x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2))
    sx, sy = max(0, -x0), max(0, -y0)
    ex, ey = min(w, W - x0), min(h, H - y0)
    if ex <= sx or ey <= sy:
        return
    src = rgba[sy:ey, sx:ex]
    a = src[:, :, 3:4].astype(np.float32) * (alpha / 255.0)
    roi = dst[y0 + sy:y0 + ey, x0 + sx:x0 + ex]
    roi[:] = (roi * (1 - a) + src[:, :, :3] * a).astype(np.uint8)


# ---------- pictures
def bgr(im):
    return cv2.cvtColor(np.asarray(im.convert('RGB')), cv2.COLOR_RGB2BGR)


def cover_crop(img, w, h, fy=0.45):
    r = max(w / img.shape[1], h / img.shape[0])
    im = cv2.resize(img, None, fx=r, fy=r, interpolation=cv2.INTER_AREA if r < 1 else cv2.INTER_CUBIC)
    x = (im.shape[1] - w) // 2
    y = int(min(max(fy * im.shape[0] - h / 2, 0), im.shape[0] - h))
    return im[y:y + h, x:x + w].copy()


class Scene:
    def __init__(self, brand, spec, k, seed, end=False, first=None):
        self.brand, self.k, self.end, self.spec = brand, k, end, spec
        b = BRANDS[brand]
        self.fit = 'end' if end else spec.get('fit', 'card')
        src = first if end else bgr(P.photo(spec['photo']))
        self.src = src
        self.dir = 1 if (k + seed) % 2 else -1
        tint = np.array(b['tint'][::-1], np.float32)
        if self.fit == 'full':
            self.big = cover_crop(src, int(W * 1.22), int(H * 1.22), spec.get('fy', 0.45))
            self.layers, _ = word_layers(brand, spec['text'], bottom=1500, smax=140 if k == 0 else 128, max_lines=4)
            g = np.zeros((H, 1), np.float32)
            for y in range(H):   # light at the top, dark where the words sit
                g[y] = 0.16 + 0.60 * min(1.0, max(0.0, (y - 720) / 620)) ** 1.3 - 0.18 * max(0.0, (y - 1560) / 360)
            self.shade = (1 - g)[:, :, None]
            self.tint = tint * g[:, :, None]
        else:
            small = cover_crop(src, 270, 480, 0.5)
            small = cv2.GaussianBlur(small, (0, 0), 14)
            hsv = cv2.cvtColor(small, cv2.COLOR_BGR2HSV).astype(np.float32)
            hsv[:, :, 1] = np.clip(hsv[:, :, 1] * 1.55 + 6, 0, 255)   # the depth keeps the photo's colour, not a grey fog
            small = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
            self.big = cv2.resize(small, (int(W * 1.3), int(H * 1.3)), interpolation=cv2.INTER_CUBIC)
            light = float(cv2.cvtColor(small, cv2.COLOR_BGR2GRAY).mean()) / 255   # a bright photo needs more shade under white words
            d = min(0.66, 0.30 + 0.42 * light) if not end else min(0.72, 0.42 + 0.36 * light)
            g = np.full((H, 1), d, np.float32)
            if not end:
                yy = np.arange(H, dtype=np.float32)[:, None]
                g = np.clip(d + 0.16 * np.exp(-((yy - 480) / 300) ** 2), 0, 0.82)
            self.shade = (1 - g)[:, :, None]
            self.tint = tint * g[:, :, None]
            if end:
                self.layers, (_, y1) = word_layers(brand, spec['text'], top=700, smax=150, max_lines=3)
                self.pill = self.make_pill(spec.get('pill', ''), b)
                self.pill_y = y1 + 130
                self.card = None
            else:
                text_top = 292
                self.layers, (_, y1) = word_layers(brand, spec['text'], top=text_top, smax=132 if k == 0 else 124, max_lines=4)
                avail = 1622 - (y1 + 44)
                r = min((W - 2 * 62) / src.shape[1], avail / src.shape[0])
                if src.shape[0] * r < avail * 0.8 or src.shape[1] * r < W * 0.74:   # square shop photos: fill the space, crop a little
                    cw, ch = W - 2 * 62, int(min(avail, (W - 2 * 62) * 1.18))
                    pic = cover_crop(src, cw, ch, spec.get('fy', 0.5))
                else:
                    pic = cv2.resize(src, None, fx=r, fy=r, interpolation=cv2.INTER_AREA if r < 1 else cv2.INTER_CUBIC)
                self.card = self.make_card(pic)
                self.card_cy = y1 + 44 + pic.shape[0] / 2 + max(0, (avail - pic.shape[0]) / 2)

    @staticmethod
    def make_pill(text, b):
        if not text:
            return None
        f = ImageFont.truetype(str(PUB / 'gms/fonts/Inter-latin.ttf'), 46)
        try:
            f.set_variation_by_axes([700])
        except Exception:
            pass
        tw = f.getlength(text)
        im = Image.new('RGBA', (int(tw) + 110, 104), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=52, fill=b['pill'] + (255,))
        d.text((55, 24), text, font=f, fill=(255, 255, 255, 255))
        return cv2.cvtColor(np.asarray(im), cv2.COLOR_RGBA2BGRA)

    @staticmethod
    def make_card(pic):
        h, w = pic.shape[:2]
        pad = 60
        mask = Image.new('L', (w * 2, h * 2), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, w * 2 - 1, h * 2 - 1], radius=76, fill=255)
        mask = mask.resize((w, h), Image.LANCZOS)
        sh = Image.new('L', (w + 2 * pad, h + 2 * pad), 0)
        sh.paste(mask.point(lambda v: int(v * 0.55)), (pad, pad + 22))
        sh = np.asarray(sh.filter(ImageFilter.GaussianBlur(26)), np.uint8)
        out = np.zeros((h + 2 * pad, w + 2 * pad, 4), np.uint8)
        out[:, :, 3] = sh
        m = np.asarray(mask, np.float32)[:, :, None] / 255
        roi = out[pad:pad + h, pad:pad + w]
        a0 = roi[:, :, 3:4].astype(np.float32) / 255
        a = m + a0 * (1 - m)
        roi[:, :, :3] = np.where(a > 0, pic.astype(np.float32) * m / np.maximum(a, 1e-4), 0).clip(0, 255).astype(np.uint8)
        roi[:, :, 3:4] = (a * 255).astype(np.uint8)
        return out

    def background(self, t, T):
        """The moving camera: a slow push or pan over the picture (or its blurred depth), never still."""
        p = t / max(T, 0.01)
        bw, bh = self.big.shape[1], self.big.shape[0]
        room = min(bw / W, bh / H)
        punch = 0.055 * (1 - out_cubic(t / 0.28))
        z = room / (1.03 + 0.10 * p + punch) if self.dir > 0 else room / (1.14 - 0.09 * p + punch)
        z = min(z, room)
        cx = bw / 2 + self.dir * (p - 0.5) * (bw - W * z) * 0.6
        cy = bh / 2 + (p - 0.5) * (bh - H * z) * 0.3
        M = np.float32([[1 / z, 0, W / 2 - cx / z], [0, 1 / z, H / 2 - cy / z]])
        im = cv2.warpAffine(self.big, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        return (im * self.shade + self.tint).clip(0, 255).astype(np.uint8)

    def draw_card(self, dst, t, T):
        """The photo as a card in real perspective: it swings in, settles, then keeps turning slowly."""
        c = self.card
        h, w = c.shape[:2]
        e = out_back(t / 0.42)
        yaw = math.radians(self.dir * (26 * (1 - out_cubic(t / 0.42)) - 4.5 + 9 * (t / max(T, 0.01))))
        pitch = math.radians(5 * (1 - out_cubic(t / 0.42)) + 1.6 * math.sin(t * 1.7))
        s = (0.86 + 0.14 * e) * (0.985 + 0.035 * t / max(T, 0.01))
        f = 1900.0
        pts = []
        for x, y in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)):
            X, Z = x * math.cos(yaw), -x * math.sin(yaw)
            Y, Z = y * math.cos(pitch) - Z * math.sin(pitch), y * math.sin(pitch) + Z * math.cos(pitch)
            k = f / (f + Z) * s
            pts.append((W / 2 + X * k, self.card_cy + Y * k + 60 * (1 - out_cubic(t / 0.35))))
        M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(pts))
        warp = cv2.warpPerspective(c, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
        y0 = max(0, int(min(p[1] for p in pts)) - 4); y1 = min(H, int(max(p[1] for p in pts)) + 4)
        a = warp[y0:y1, :, 3:4].astype(np.float32) * (min(1.0, t / 0.1) / 255.0 if self.k else 1 / 255.0)
        roi = dst[y0:y1]
        roi[:] = (roi * (1 - a) + warp[y0:y1, :, :3] * a).astype(np.uint8)

    def frame(self, t, T, times):
        im = self.background(t, T)
        if self.fit == 'card':
            self.draw_card(im, t, T)
        hook = self.k == 0 and not self.end
        for i, (layer, cx, cy) in enumerate(self.layers):
            t0 = times[i] if i < len(times) else 0
            if hook:   # the whole hook is readable in the first frame; each word swells when it is spoken or hit
                x = (t - t0) / 0.30
                s = 1 + 0.10 * math.sin(math.pi * min(1, max(0, x))) if 0 <= x <= 1 else 1.0
                blend(im, layer, cx, cy, s, 1.0)
            else:
                x = (t - t0) / 0.17
                if x > 0:
                    blend(im, layer, cx, cy, 1.32 - 0.32 * out_back(x), min(1, x * 1.8))
        if self.end and self.pill is not None and t > 0.55:
            blend(im, self.pill, W / 2, self.pill_y, 0.8 + 0.2 * out_back((t - 0.55) / 0.3), min(1, (t - 0.55) / 0.15))
        return im


def whip(prev, cur, x, direction):
    """Four frames of a fast camera whip between two scenes: the pictures slide and smear, then cut clean."""
    off = int(W * out_cubic(x)) * direction
    canvas = np.zeros_like(cur)
    if direction > 0:
        canvas[:, :W - off] = prev[:, off:]
        canvas[:, W - off:] = cur[:, :off] if off else canvas[:, W:]
    else:
        o = -off
        canvas[:, o:] = prev[:, :W - o]
        canvas[:, :o] = cur[:, W - o:] if o else canvas[:, :0]
    k = max(3, int(150 * math.sin(math.pi * min(1, max(0.05, x)))) | 1)
    return cv2.blur(canvas, (k, 1))


# ---------- voice and music
def speak(text, voice, rate):
    import voicestory as V
    a, words = V.edge_say(text, voice, rate)
    nz = np.where(np.abs(a) > 0.01)[0]
    if not len(nz):
        raise RuntimeError('the voice came back silent for: ' + text)
    cut = max(0, nz[0] - 500)
    a = a[cut: nz[-1] + 1500]
    return a, [(max(0.0, t - cut / V.SR), w) for t, w in words], V.SR


def word_times(text, spoken, dur):
    """When each printed word lands: on the spoken word it stands for, else at its share of the line."""
    toks = [w for w, _ in tokens(text)]
    n = lambda w: ''.join(c for c in w.lower() if c.isalnum())
    out, j = [], 0
    for i, w in enumerate(toks):
        hit = next((k for k in range(j, min(len(spoken), j + 4)) if n(spoken[k][1]) and (n(spoken[k][1]) == n(w) or n(w).startswith(n(spoken[k][1])))), None)
        if hit is None:
            out.append(max(out[-1] + 0.08 if out else 0.0, dur * i / max(1, len(toks))))
        else:
            out.append(max(spoken[hit][0], (out[-1] + 0.05) if out else 0.0)); j = hit + 1
    return out


def render(spec, out, cover=None):
    brand = spec['brand']
    b = BRANDS[brand]
    seed = int(spec.get('seed', 7))
    voice = b['voice'] if spec.get('voice') is True else spec.get('voice') or None
    scenes = spec['scenes']
    assert 2 <= len(scenes) <= 7, 'a punch film has 2 to 7 scenes and an end'
    objs = [Scene(brand, s, k, seed) for k, s in enumerate(scenes)]
    objs.append(Scene(brand, spec['end'], len(scenes), seed, end=True, first=objs[0].src))
    texts = [s['text'] for s in scenes] + [spec['end']['text']]
    says = [s.get('say') or plain(s['text']) for s in scenes] + [spec['end'].get('say') or plain(spec['end']['text'])]
    lead, durs, times, clips = 0.12, [], [], []
    if voice:
        for k, line in enumerate(says):
            a, words, sr = speak(line, voice, spec.get('rate', '+6%'))
            d = len(a) / sr
            hold = 0.30 if k < len(says) - 1 else float(spec.get('endHold', 1.5))
            pre = lead if k == 0 else 0.10
            times.append([pre + x for x in word_times(texts[k], words, d)])
            durs.append(max(1.15, pre + d + hold))
            clips.append((sum(durs[:-1]) + pre, a, sr))
    else:
        for k, text in enumerate(texts):
            n = len(tokens(text))
            bars = 4 if k == 0 else 3 if n <= 4 else 4   # beats of 0.5 s: long enough to read, short enough to stay
            if n > 8:
                bars += 1
            durs.append(bars * BEAT)
            step = min(0.16, 0.9 / max(1, n))
            times.append([0.06 + i * step for i in range(n)])
        durs[-1] = max(durs[-1], float(spec.get('endHold', 2.0)))
    loop = 0.30   # back to the first picture: the film restarts without a seam
    minimum = float(spec.get('min_seconds', 0))
    total = sum(durs) + loop
    if total < minimum:
        durs[-1] += minimum - total
        total = minimum
    starts = [sum(durs[:k]) for k in range(len(durs))]
    frames = int(round(total * FPS))
    tmp = Path(tempfile.mkdtemp(prefix='punch-'))
    subprocess.run([sys.executable, str(HERE / 'music3d.py'), b['music'], str(seed), f'{total:.2f}', str(BEAT), f'{starts[-1]:.2f}', str(tmp / 'm.wav')], check=True)
    cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', str(tmp / 'm.wav')]
    if voice:
        import soundfile as sf
        track = np.zeros(int(SR * (total + 0.3)), np.float32)
        for at, a, sr in clips:
            x = np.interp(np.arange(int(len(a) * SR / sr)) * sr / SR, np.arange(len(a)), a).astype(np.float32)
            i = int(at * SR)
            track[i:i + len(x)] += x[:len(track) - i]
        sf.write(str(tmp / 'v.wav'), track / max(1e-6, np.abs(track).max()) * 0.92, SR)
        cmd += ['-i', str(tmp / 'v.wav'), '-filter_complex',
                "[2:a]aresample=44100,apad,asplit=2[v][key];[1:a]volume=0.5[m];[m][key]sidechaincompress=threshold=0.03:ratio=9:attack=20:release=350[md];"
                "[v][md]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9[a]"]
    else:
        cmd += ['-filter_complex', '[1:a]aresample=44100,apad,loudnorm=I=-15:TP=-1.5:LRA=9[a]']
    cmd += ['-map', '0:v', '-map', '[a]', '-t', f'{total:.3f}', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
            '-g', '60', '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-ac', '2', '-movflags', '+faststart', str(out)]
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    last, stills = None, []
    picks = {int(round(f)) for f in ([0, 14] + [(s + min(d * 0.82, d - 0.12)) * FPS for s, d in zip(starts, durs)])}
    for f in range(frames):
        t = f / FPS
        if t >= starts[-1] + durs[-1]:
            im = objs[0].background(0.0, durs[0])
            if objs[0].fit == 'card':
                objs[0].draw_card(im, 0.45, durs[0])
            x = (t - starts[-1] - durs[-1]) / 0.13
            if x < 1 and last is not None:
                im = whip(last, im, x, 1)
        else:
            k = max(i for i, s in enumerate(starts) if t >= s - 1e-6)
            lt = t - starts[k]
            im = objs[k].frame(lt, durs[k], times[k])
            if k and lt < 0.13:
                im = whip(last, im, lt / 0.13, objs[k].dir)
            elif f % 1 == 0:
                last = im
            if k and lt >= 0.13:
                last = im
        if f in picks:
            stills.append(im.copy())
        if cover and f == 14:
            cv2.imwrite(str(cover), im, [cv2.IMWRITE_JPEG_QUALITY, 92])
        enc.stdin.write(im.tobytes())
    enc.stdin.close()
    if enc.wait():
        raise RuntimeError('ffmpeg failed')
    sheet = np.hstack([cv2.resize(s, (270, 480), interpolation=cv2.INTER_AREA) for s in stills])
    return dict(seconds=round(total, 2), voiced=bool(voice), voice=voice, scenes=len(scenes), sheet=sheet)


if __name__ == '__main__':
    info = render(json.load(open(sys.argv[1])), sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    cv2.imwrite(os.path.splitext(sys.argv[2])[0] + '-sheet.jpg', info.pop('sheet'), [cv2.IMWRITE_JPEG_QUALITY, 86])
    print(json.dumps(info))
