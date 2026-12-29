"""Paper on a real table: a card, a napkin, a bill, two loyalty cards, drawn and written while the clip behind goes on.

    from paper import Paper, scene
    a = Paper(860, .8)                                   # width in pixels of the picture (1080 wide), height / width
    a.text(50, 20, '212 555 0142', size=10.6)            # printed; x, y in hundredths of the width
    a.write(50, 41, '212 555 0187', at=.72)              # by hand, from left to right
    a.strike(20, at=.40)                                 # a red pen line across the sheet at that height
    a.line([(20, 30), (60, 50)], at=1); a.dot(30, 40, 3, at=1); a.ring(30, 40, 6, at=1.2); a.stamp(20, 30, 7, at=.5)
    a.change(50, 60, [(0, '$20'), (.4, '$60'), (.8, '$150')], size=16)      # a number that keeps changing
    scene('cardA', 3.6, 43970, 3.15, .478, [a.stand(540, 1440)])            # name, seconds, Mixkit clip, its second, left edge of the crop (0 to .684), papers

A paper stands (stand: x of its middle, y where it touches the table) or lies (lie: its four corners in the picture, from the top left, clockwise).
Needs the clip in 1080p in the workspace (clips/mNNN.mp4). Writes clips/NAME.mp4 and clips360/NAME.mp4."""
import math
import os
import random
import subprocess
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
WORK = Path(os.environ.get('FILM', '/tmp/film'))
W, H, FPS, K = 1080, 1920, 30, 2
INK, BLUE, RED, GREEN = (40, 31, 27), (24, 42, 112), (196, 30, 34), (26, 104, 62)
PRINT, HAND = 'baskerville.ttf', 'hand.ttf'


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def solve(dst, src):
    m = []
    for (X, Y), (x, y) in zip(dst, src):
        m += [[X, Y, 1, 0, 0, 0, -x * X, -x * Y, x], [0, 0, 0, X, Y, 1, -y * X, -y * Y, y]]
    for i in range(8):
        p = max(range(i, 8), key=lambda r: abs(m[r][i]))
        m[i], m[p] = m[p], m[i]
        for r in range(8):
            if r != i:
                k = m[r][i] / m[i][i]
                m[r] = [a - k * b for a, b in zip(m[r], m[i])]
    return [m[i][8] / m[i][i] for i in range(8)]


class Paper:
    def __init__(self, width, ratio, colour=(243, 234, 216), shade=(200, 181, 152), radius=0, seed=4):
        self.width, self.height = width, int(width * ratio)
        self.cw, self.ch = width * K, int(width * ratio) * K
        self.u = self.cw / 100
        random.seed(seed)
        small = Image.new('L', (2, 2))
        small.putdata([255, 205, 190, 95])
        im = Image.composite(Image.new('RGB', (self.cw, self.ch), colour), Image.new('RGB', (self.cw, self.ch), shade), small.resize((self.cw, self.ch), Image.BICUBIC))
        grain = Image.effect_noise((self.cw, self.ch), 26).convert('L')
        self.sheet = Image.blend(im, Image.merge('RGB', (grain,) * 3), .035)
        self.shape = Image.new('L', (self.cw, self.ch), 0)
        ImageDraw.Draw(self.shape).rounded_rectangle((0, 0, self.cw - 1, self.ch - 1), radius * K, fill=255)
        self.items, self.made, self.shift = [], {}, None

    # ---- what is on it
    def _font(self, name, size):
        return ImageFont.truetype(str(HERE / 'fonts' / name), int(size * self.u))

    def text(self, x, y, words, size=9, font=PRINT, ink=INK, gap=.05, at=None, dur=.18, anchor='mm', bold=0, turn=0):
        m = Image.new('L', (self.cw, self.ch), 0)
        d, f = ImageDraw.Draw(m), self._font(font, size)
        if gap and anchor[0] == 'm':
            step = gap * size * self.u
            left = x * self.u - (sum(f.getlength(c) + step for c in words) - step) / 2
            for c in words:
                d.text((left, y * self.u), c, font=f, fill=238, anchor='l' + anchor[1], stroke_width=bold, stroke_fill=238)
                left += f.getlength(c) + step
        else:
            d.text((x * self.u, y * self.u), words, font=f, fill=238, anchor=anchor, stroke_width=bold, stroke_fill=238)
        if turn:
            m = m.rotate(turn, resample=Image.BICUBIC, center=(x * self.u, y * self.u))
        self.items.append(('text', at, dur, m, ink))
        return self

    def write(self, x, y, words, at, size=13.8, ink=BLUE, dur=.42, turn=1.4, font=HAND):
        return self.text(x, y, words, size, font, ink, gap=0, at=at, dur=dur, bold=max(1, int(.22 * self.u)), turn=turn)

    def line(self, points, at, dur=.2, ink=RED, width=1.55):
        self.items.append(('line', at, dur, [(x * self.u, y * self.u) for x, y in points], ink, width * self.u))
        return self

    def strike(self, y, at, x0=8.5, x1=91.5, ink=RED, width=1.55, dur=.17):
        k = len(self.items)
        pts = [(x0 + (x1 - x0) * n / 60, y + math.sin(n / 12 + k) * .5 + (n / 60 - .5) * (3 if k % 2 else -3)) for n in range(61)]
        return self.line(pts, at, dur, ink, width)

    def link(self, a, b, at, dur=.25, ink=BLUE, width=.9):
        """A line drawn by hand between two points, a little curved."""
        rnd = random.Random(int(a[0] * 7 + b[1] * 13))
        bow = rnd.uniform(-2.2, 2.2)
        nx, ny = b[1] - a[1], a[0] - b[0]
        n = math.hypot(nx, ny) or 1
        return self.line([(a[0] + (b[0] - a[0]) * q / 20 + nx / n * bow * math.sin(math.pi * q / 20), a[1] + (b[1] - a[1]) * q / 20 + ny / n * bow * math.sin(math.pi * q / 20)) for q in range(21)], at, dur, ink, width)

    def dot(self, x, y, r, at, ink=BLUE):
        self.items.append(('dot', at, .12, x * self.u, y * self.u, r * self.u, ink))
        return self

    def ring(self, x, y, r, at, dur=.3, ink=RED, width=1.1):
        return self.line([(x + r * (1 + .03 * math.sin(3 * a)) * math.cos(a), y + r * (1 + .05 * math.cos(2 * a)) * math.sin(a)) for a in [-1.9 + 6.5 * n / 48 for n in range(49)]], at, dur, ink, width)

    def circle(self, x, y, r, ink=(150, 136, 116), width=.5):
        """A printed empty circle, waiting for a stamp."""
        self.items.append(('circle', None, 0, x * self.u, y * self.u, r * self.u, ink, max(2, int(width * self.u))))
        return self

    def stamp(self, x, y, r, at, ink=RED, mark='star'):
        size = int(r * self.u * 2.6)
        m = Image.new('L', (size, size), 0)
        d, c, q = ImageDraw.Draw(m), size / 2, r * self.u
        d.ellipse((c - q, c - q, c + q, c + q), fill=232)
        if mark == 'star':
            pts = [(c + q * (.62 if n % 2 == 0 else .26) * math.cos(-math.pi / 2 + n * math.pi / 5), c + q * (.62 if n % 2 == 0 else .26) * math.sin(-math.pi / 2 + n * math.pi / 5)) for n in range(10)]
            d.polygon(pts, fill=0)
        else:
            d.line([(c - q * .45, c + q * .02), (c - q * .1, c + q * .4), (c + q * .5, c - q * .38)], fill=0, width=int(q * .24), joint='curve')
        rough = Image.effect_noise((size, size), 90).convert('L').point(lambda v: 255 if v > 92 else 150)
        m = ImageChops.multiply(m, rough).rotate(random.Random(int(x * 3 + y)).uniform(-16, 16), resample=Image.BICUBIC)
        self.items.append(('stamp', at, .13, x * self.u, y * self.u, m, ink))
        return self

    def change(self, x, y, values, size=16, font=PRINT, ink=RED, bold=0):
        self.items.append(('change', None, 0, x * self.u, y * self.u, values, self._font(font, size), ink, bold))
        return self

    # ---- how it is at a moment
    def key(self, t):
        out = []
        for i in self.items:
            if i[0] == 'change':
                last = max((v[0] for v in i[5] if v[0] <= t), default=None)
                out.append((last, None if last is None else min(1, round((t - last) / .12, 2))))
            else:
                out.append(1 if i[1] is None else min(1, max(0, round((t - i[1]) / (i[2] or .01), 2))))
        return tuple(out)

    def face(self, t):
        im = self.sheet.copy()
        d = ImageDraw.Draw(im)
        for i in self.items:
            kind, at, dur = i[0], i[1], i[2]
            q = 1.0 if at is None else (t - at) / (dur or .01)
            if at is not None and q <= 0:
                continue
            q = min(1.0, q)
            if kind == 'text':
                mask = i[3]
                if q < 1:
                    box = mask.getbbox()
                    cut = Image.new('L', mask.size, 0)
                    ImageDraw.Draw(cut).rectangle((0, 0, box[0] + (box[2] - box[0]) * q, mask.height), fill=255)
                    mask = ImageChops.multiply(mask, cut)
                im.paste(i[4], (0, 0), mask)
            elif kind == 'line':
                pts, r = i[3], i[5] / 2
                n = max(2, int(len(pts) * ease(q) + .5))
                d.line(pts[:n], fill=i[4], width=max(2, int(2 * r)), joint='curve')
                for x, y in (pts[0], pts[n - 1]):
                    d.ellipse((x - r, y - r, x + r, y + r), fill=i[4])
            elif kind == 'dot':
                x, y, r = i[3], i[4], i[5] * (1.25 - .25 * q)
                d.ellipse((x - r, y - r, x + r, y + r), fill=i[6])
            elif kind == 'circle':
                x, y, r = i[3], i[4], i[5]
                d.ellipse((x - r, y - r, x + r, y + r), outline=i[6], width=i[7])
            elif kind == 'stamp':
                m = i[5]
                k = 1.5 - .5 * ease(q)
                if q < 1:
                    m = m.resize((int(m.width * k), int(m.height * k)), Image.BICUBIC).point(lambda v: int(v * (.35 + .65 * q)))
                im.paste(i[6], (int(i[3] - m.width / 2), int(i[4] - m.height / 2)), m)
            elif kind == 'change':
                now = [v for v in i[5] if v[0] <= t]
                if now:
                    since, words = now[-1]
                    drop = -.05 * i[6].size * (1 - min(1, (t - since) / .12))
                    d.text((i[3], i[4] + drop), words, font=i[6], fill=i[7], anchor='mm', stroke_width=i[8], stroke_fill=i[7])
        return im

    # ---- where it is
    def stand(self, x, base, lean=.022, appear=None):
        """Standing on the table: x of its middle, base = y of its lower edge."""
        x0, x1, top = x - self.width / 2, x + self.width / 2, base - self.height * .985
        return Placed(self, [(x0 + self.width * lean, top), (x1 - self.width * lean, top + 4), (x1, base), (x0, base - 5)], True, appear)

    def lie(self, corners, appear=None):
        return Placed(self, corners, False, appear)


class Placed:
    def __init__(self, paper, quad, standing, appear):
        self.p, self.quad, self.standing, self.appear, self.cache = paper, quad, standing, appear, None
        c = solve(quad, [(0, 0), (paper.cw, 0), (paper.cw, paper.ch), (0, paper.ch)])
        self.c, self.one = c, paper.shape.transform((W, H), Image.PERSPECTIVE, c, Image.BICUBIC)
        self.shadow = Image.new('L', (W, H), 0)
        d = ImageDraw.Draw(self.shadow)
        if standing:
            (_, _), (_, _), (x1, base), (x0, _) = quad
            d.polygon([(x0 - 26, base + 14), (x1 + 74, base + 20), (x1 + 30, base - 60), (x0 + 6, base - 60)], fill=165)
            self.shadow = self.shadow.filter(ImageFilter.GaussianBlur(22))
            self.edge = Image.new('L', (W, H), 0)
            ImageDraw.Draw(self.edge).line([(x0 + 4, base), (x1 - 2, base + 5)], fill=210, width=11)
            self.edge = self.edge.filter(ImageFilter.GaussianBlur(5))
            self.fade, self.base = Image.new('L', (W, H), 0), base
            for k in range(260):
                ImageDraw.Draw(self.fade).line([(0, base + k), (W, base + k)], fill=int(62 * (1 - k / 260) ** 1.6))
            self.under = self.one.transform((W, H), Image.AFFINE, (1, 0, 0, 0, -1, 2 * base), Image.BICUBIC)
        else:
            d.polygon([(x + 10, y + 16) for x, y in quad], fill=150)
            self.shadow = self.shadow.filter(ImageFilter.GaussianBlur(13))

    def put(self, bg, t):
        if self.appear is not None and t < self.appear:
            return bg
        key = self.p.key(t)
        if self.cache is None or self.cache[0] != key:
            f = self.p.face(t).transform((W, H), Image.PERSPECTIVE, self.c, Image.BICUBIC).filter(ImageFilter.GaussianBlur(.7))
            m = f.transform((W, H), Image.AFFINE, (1, 0, 0, 0, -1, 2 * self.base), Image.BICUBIC).filter(ImageFilter.GaussianBlur(7)) if self.standing else None
            self.cache = (key, f, m)
        _, f, m = self.cache
        bg.paste((16, 9, 6), (0, 0), self.shadow)
        if self.standing:
            bg.paste(m, (0, 0), ImageChops.multiply(self.under, self.fade))
            bg.paste((14, 8, 6), (0, 0), self.edge)
        bg.paste(f, (0, 0), self.one)
        return bg


def scene(name, seconds, clip, start, left, papers, look='brightness=0.05:contrast=1.12:saturation=1.25:gamma=1.35', speed=1.0, flip=False, freeze=False, crop=608, top=0):
    src = WORK / 'clips' / (f'm{clip}.mp4' if isinstance(clip, int) else f'{clip}.mp4')
    size = crop * 16 // 9
    vf = f'crop={crop}:{size}:x={int(1920 * left)}:y={top},{"hflip," if flip else ""}scale={W}:{H}:flags=lanczos,eq={look},setpts=PTS/{speed},fps={FPS}'
    grab = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(start), '-t', str(seconds * speed + .2), '-i', str(src), '-an', '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    big = WORK / 'clips' / f'{name}.mp4'
    put = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-an', '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', str(big)], stdin=subprocess.PIPE)
    last = None
    for n in range(int(seconds * FPS)):
        if last is None or not freeze:
            raw = grab.stdout.read(W * H * 3)
            if len(raw) == W * H * 3:
                last = Image.frombytes('RGB', (W, H), raw)
        bg = last.copy()
        for p in papers:
            bg = p.put(bg, n / FPS)
        put.stdin.write(bg.tobytes())
    put.stdin.close()
    put.wait()
    grab.kill()
    light = WORK / 'clips360' / f'{name}.mp4'
    light.unlink(missing_ok=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(big), '-vf', 'scale=360:640', '-crf', '26', '-preset', 'veryfast', str(light)], check=True)
    print(name, 'ok', flush=True)
