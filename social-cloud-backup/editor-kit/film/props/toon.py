"""A drawing that moves on a card on the counter: shrimps that fill the paper, a phone that rings, a vacuum cleaner with wings.

    from toon import *                                   # and things.py for what is already drawn
    def show(im, t, u):                                  # im: a copy of the finished paper; t: the second; u: a hundredth of its width in pixels
        put(im, box_, 50 * u, 60 * u, turn=3, k=pop(t, .4))
    a = Toon(900, 1.12, show)                            # a Paper: it can be written on as well (a.text, a.write, a.line ...)
    box_ = box(a.u)                                      # draw each thing once, not at every frame
    scene('boxesA', 4.6, 43970, 3.0, .30, [a.stand(540, 1510)], look=WARM, speed=.5)

15 drawings a second are enough and cost half. A minute or two for five seconds: never while two films are being rendered.
Words keep a clear margin: a title in ITAL fits the paper when size x letters is at most 165 (24 letters: size 6.7)."""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from paper import BLUE, GREEN, HAND, HERE, INK, PRINT, RED, Paper, ease, scene

WARM = 'brightness=0.03:contrast=1.15:saturation=1.1:gamma=1.25'
BAR = 'brightness=0.05:contrast=1.12:saturation=1.25:gamma=1.35'
ITAL = 'baskerville-i.ttf'
GREY, RULE = (150, 132, 108), (196, 180, 154)
OUT = (58, 40, 30)                                       # the brown line around every drawn thing


class Toon(Paper):
    def __init__(self, width, ratio, show, fps=15, **k):
        super().__init__(width, ratio, **k)
        self.show, self.still, self.fps = show, None, fps

    def key(self, t):
        return tuple(super().key(t)) + (round(t * self.fps),) if hasattr(super(), 'key') else (round(t * self.fps),)

    def face(self, t):
        im = super().face(t).convert('RGB').copy()
        self.show(im, t, self.u)
        return im


def tile(w, h, ss=2):
    """An empty see-through tile to draw on, twice as big; put() brings it back to size."""
    im = Image.new('RGBA', (int(w * ss), int(h * ss)), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im), ss


def put(im, tl, x, y, turn=0, k=1.0, ss=2, shadow=0):
    """Paste a tile with its middle at x, y (pixels), turned, k times as big."""
    p = tl
    if turn:
        p = p.rotate(turn, resample=Image.BICUBIC, expand=True)
    w, h = max(1, int(p.width / ss * k)), max(1, int(p.height / ss * k))
    p = p.resize((w, h), Image.LANCZOS if k <= 1 else Image.BICUBIC)
    if shadow:
        a = p.getchannel('A').filter(ImageFilter.GaussianBlur(shadow))
        im.paste((120, 100, 78), (int(x - w / 2 + shadow), int(y - h / 2 + shadow * 1.4)), a.point(lambda v: int(v * .30)))
    im.paste(p, (int(x - w / 2), int(y - h / 2)), p)


def pop(t, at, dur=.18):
    """0 before, then a jump to 1 with a little too much on the way."""
    if t < at:
        return 0
    q = min(1, (t - at) / dur)
    return q * (1 + .35 * math.sin(q * math.pi))


def poly(d, pts, fill, out=OUT, w=6):
    d.polygon(pts, fill=fill); d.line(list(pts) + [pts[0], pts[1]], fill=out, width=w, joint='curve')


def rr(d, box, r, fill, out=OUT, w=6):
    d.rounded_rectangle(box, r, fill=fill, outline=out, width=w)


def smooth(p, closed=False, n=3):
    """Corners cut three times: a line drawn by hand, not with a ruler."""
    for _ in range(n):
        q = [] if closed else [p[0]]
        m = len(p) if closed else len(p) - 1
        for i in range(m):
            (a, b), (c, d) = p[i], p[(i + 1) % len(p)]
            q += [(a * .75 + c * .25, b * .75 + d * .25), (a * .25 + c * .75, b * .25 + d * .75)]
        p = q if closed else q + [p[-1]]
    return p + ([p[0]] if closed else [])


def shrimp(size):
    """One cooked shrimp, as one draws it: a thick comma with its stripes and its tail."""
    s, k = size * 2, size * 2 / 30
    im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = s / 2
    OUT, BODY, BAND, TAIL = (176, 74, 44, 255), (246, 158, 118, 255), (255, 214, 190, 255), (230, 88, 52, 255)
    def spine(f, off=0.):                       # f from 0 (the thick end) to 1 (the tail); off across the body
        a = math.radians(-28 - 250 * f)
        r = 7.6 - 1.4 * f + off
        return c + r * math.cos(a) * k, c + r * math.sin(a) * k
    half = lambda f: 3.7 * (1 - .60 * f) * min(1, (f + .05) * 7) ** .5
    n = 60
    up = [spine(i / n, half(i / n)) for i in range(n + 1)]
    lo = [spine(i / n, -half(i / n)) for i in range(n + 1)]
    ex, ey = spine(1); a = math.radians(-28 - 250) - math.pi / 2          # the way the tail points
    for t in (-.62, 0, .62):
        q = a + t; L, W = 6.2 * k, 1.5 * k
        tip = (ex + math.cos(q) * L, ey + math.sin(q) * L)
        side = (math.cos(q + math.pi / 2) * W, math.sin(q + math.pi / 2) * W)
        mid = (ex + math.cos(q) * L * .62, ey + math.sin(q) * L * .62)
        fan = [(ex, ey), (mid[0] + side[0], mid[1] + side[1]), tip, (mid[0] - side[0], mid[1] - side[1])]
        d.polygon(fan, fill=TAIL); d.line(fan + fan[:1], fill=OUT, width=int(.55 * k), joint='curve')
    d.polygon(up + lo[::-1], fill=BODY)
    for f in (.17, .32, .47, .62, .77, .9):
        p = [spine(f + .018, half(f)), spine(f - .018, half(f)), spine(f - .05, -half(f)), spine(f - .02, -half(f))]
        d.polygon(p, fill=BAND)
        d.line([spine(f + .02, half(f)), spine(f - .015, -half(f))], fill=(214, 112, 78, 255), width=int(.35 * k))
    d.line(up + lo[::-1] + up[:1], fill=OUT, width=int(.62 * k), joint='curve')
    return im.resize((size, size), Image.LANCZOS)


class Plate(Paper):
    """drops: [(x, y, turn, second)] in hundredths of the paper's width; each lands with a little bounce."""
    def __init__(self, width, ratio, drops, big=15, **k):
        super().__init__(width, ratio, **k)
        self.drops, self.still = sorted(drops, key=lambda d: d[3]), None
        one = shrimp(int(big * self.u))
        self.pics = {t: one.rotate(t, resample=Image.BICUBIC, expand=True) for t in range(0, 360, 15)}
        self.done, self.n = None, 0

    def key(self, t):
        return (round(t * 30),)

    def face(self, t):
        if self.still is None:
            self.still = super().face(99).convert('RGB'); self.done = self.still.copy(); self.n = 0
        while self.n < len(self.drops) and self.drops[self.n][3] + .14 <= t:      # those that have already landed stay
            self.put(self.done, self.drops[self.n], 1); self.n += 1
        im = self.done.copy()
        for d in self.drops[self.n:]:
            if d[3] > t:
                break
            self.put(im, d, 1.34 - .34 * min(1, (t - d[3]) / .14))
        return im

    def put(self, im, d, k):
        p = self.pics[int(d[2] / 15) * 15 % 360]
        if k != 1:
            p = p.resize((int(p.width * k), int(p.height * k)), Image.BILINEAR)
        x, y = int(d[0] * self.u - p.width / 2), int(d[1] * self.u - p.height / 2)
        a = p.getchannel('A')
        im.paste((150, 128, 100), (x + int(.5 * self.u), y + int(.7 * self.u)), a.point(lambda v: int(v * .28)))
        im.paste(p, (x, y), p)


def places(w, y0, y1, step, rnd):
    out = []
    y, odd = y0, 0
    while y <= y1:
        x = 9 + (step / 2 if odd else 0)
        while x <= w - 7:
            out.append((x + rnd.uniform(-1.3, 1.3), y + rnd.uniform(-1.3, 1.3), rnd.randrange(0, 360)))
            x += step
        y += step * .84; odd = 1 - odd
    return out
