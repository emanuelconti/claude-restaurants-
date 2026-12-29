"""A small card standing on a bar counter (clip 43970, the empty counter), its phone number struck out and written again.
card.py NAME WIDTH SECONDS "events": s1@.35 (strike number 1), w2@.8 (write number 2) …   NAME -> clips/NAME.mp4 and clips360/NAME.mp4"""
import math, os, random, subprocess, sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
HERE = Path(__file__).resolve().parent
WORK = Path(os.environ.get('FILM', '/tmp/film'))                    # the film kit's workspace; the clip is clips/m43970.mp4 (Mixkit 43970, 1080p)
W, H, FPS = 1080, 1920, 30
name, width, seconds, plan = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), sys.argv[4].split()
base_y = int(sys.argv[5]) if len(sys.argv) > 5 else 1500          # where the card touches the counter
start = float(sys.argv[6]) if len(sys.argv) > 6 else 3.15         # second of the clip
events = {p.split('@')[0]: float(p.split('@')[1]) for p in plan}
K = 2
cw, ch = width * K, int(width * .80) * K
F = lambda f, s: ImageFont.truetype(str(HERE / 'fonts' / f), int(s * K))
u = width / 100
NUMBERS = [('212 555 0142', 'baskerville.ttf', 10.6, (40, 31, 27), 20), ('212 555 0187', 'hand.ttf', 13.8, (24, 42, 112), 41), ('212 555 0119', 'hand.ttf', 13.8, (24, 42, 112), 62)]
random.seed(4)
grain = Image.effect_noise((cw, ch), 26).convert('L')


def paper():
    im = Image.new('RGB', (cw, ch), (243, 234, 216))
    small = Image.new('L', (2, 2))
    small.putdata([255, 205, 190, 95])
    im = Image.composite(im, Image.new('RGB', (cw, ch), (200, 181, 152)), small.resize((cw, ch), Image.BICUBIC))
    im = Image.blend(im, Image.merge('RGB', (grain,) * 3), .035)
    return im


SHEET = paper()


def text_layer(i):
    text, font, size, ink, y = NUMBERS[i]
    m = Image.new('L', (cw, ch), 0)
    d = ImageDraw.Draw(m)
    f = F(font, size * u)
    if font.startswith('bask'):
        gap = .06 * size * u * K
        total = sum(f.getlength(c) + gap for c in text) - gap
        x = (cw - total) / 2
        for c in text:
            d.text((x, y * u * K), c, font=f, fill=235, anchor='lm')
            x += f.getlength(c) + gap
    else:
        d.text((cw / 2, y * u * K), text, font=f, fill=245, anchor='mm', stroke_width=max(1, int(.22 * u * K)), stroke_fill=245)
        m = m.rotate(1.6 if i == 1 else -1.2, resample=Image.BICUBIC, center=(cw / 2, y * u * K))
    return m, ink


TEXTS = [text_layer(i) for i in range(3)]


def stroke_points(i):
    y = NUMBERS[i][4] * u * K
    rnd = random.Random(10 + i)
    pts = []
    for n in range(61):
        q = n / 60
        x = cw * (.085 + .83 * q)
        pts.append((x, y + math.sin(q * 5 + i) * .55 * u * K + (q - .5) * (-3.4 if i % 2 else 3.0) * u * K + rnd.uniform(-.1, .1) * u * K))
    return pts


STROKES = [stroke_points(i) for i in range(3)]


def ease(t):
    t = max(0, min(1, t))
    return t * t * (3 - 2 * t)


def face(t):
    im = SHEET.copy()
    for i, (mask, ink) in enumerate(TEXTS):
        if i:
            at = events.get(f'w{i + 1}')
            if at is None or t < at:
                continue
            q = min(1, (t - at) / .42)
            left, right = mask.getbbox()[0], mask.getbbox()[2]
            cut = Image.new('L', (cw, ch), 0)
            ImageDraw.Draw(cut).rectangle((0, 0, left + (right - left) * q, ch), fill=255)
            mask = ImageChops.multiply(mask, cut)
        im.paste(ink, (0, 0), mask)
    d = ImageDraw.Draw(im)
    for i, pts in enumerate(STROKES):
        at = events.get(f's{i + 1}')
        if at is None or t < at:
            continue
        n = max(2, int(len(pts) * ease((t - at) / .17)))
        r = 1.05 * u * K / 2 * 1.5
        d.line(pts[:n], fill=(196, 30, 34), width=int(2 * r), joint='curve')
        for x, y in (pts[0], pts[n - 1]):
            d.ellipse((x - r, y - r, x + r, y + r), fill=(196, 30, 34))
    return im


def coeffs(dst, src):
    import itertools
    m = []
    for (X, Y), (x, y) in zip(dst, src):
        m.append([X, Y, 1, 0, 0, 0, -x * X, -x * Y, x]); m.append([0, 0, 0, X, Y, 1, -y * X, -y * Y, y])
    n = 8
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(m[r][i])); m[i], m[p] = m[p], m[i]
        for r in range(n):
            if r != i:
                k = m[r][i] / m[i][i]
                m[r] = [a - k * b for a, b in zip(m[r], m[i])]
    return [m[i][8] / m[i][i] for i in range(n)]


hh = int(width * .80)
x0, x1 = (W - width) / 2, (W + width) / 2
top = base_y - hh * .985
quad = [(x0 + width * .022, top), (x1 - width * .022, top + 4), (x1, base_y), (x0, base_y - 5)]
C = coeffs(quad, [(0, 0), (cw, 0), (cw, ch), (0, ch)])
one = Image.new('L', (cw, ch), 255).transform((W, H), Image.PERSPECTIVE, C, Image.BICUBIC)
shadow = Image.new('L', (W, H), 0)
ds = ImageDraw.Draw(shadow)
ds.polygon([(x0 - 26, base_y + 14), (x1 + 74, base_y + 20), (x1 + 30, base_y - 60), (x0 + 6, base_y - 60)], fill=165)
shadow = shadow.filter(ImageFilter.GaussianBlur(22))
line = Image.new('L', (W, H), 0)
ImageDraw.Draw(line).line([(x0 + 4, base_y), (x1 - 2, base_y + 5)], fill=210, width=11)
line = line.filter(ImageFilter.GaussianBlur(5))
fade = Image.new('L', (W, H), 0)
for k in range(260):
    ImageDraw.Draw(fade).line([(0, base_y + k), (W, base_y + k)], fill=int(62 * (1 - k / 260) ** 1.6))

grab = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(start), '-t', str(seconds + .2), '-i', str(WORK / 'clips/m43970.mp4'), '-an', '-vf',
                         f'crop=608:1080:x=918:y=0,scale={W}:{H}:flags=lanczos,eq=brightness=0.05:contrast=1.12:saturation=1.25:gamma=1.35,fps={FPS}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
big = WORK / 'clips' / f'{name}.mp4'
put = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-an', '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', str(big)], stdin=subprocess.PIPE)
last, cached = None, None
for n in range(int(seconds * FPS)):
    raw = grab.stdout.read(W * H * 3)
    if len(raw) == W * H * 3:
        last = Image.frombytes('RGB', (W, H), raw)
    t = n / FPS
    bg = last.copy()
    key = tuple((e, min(1, max(0, (t - a) / .5))) for e, a in events.items())
    if cached is None or cached[0] != key:
        f = face(t).transform((W, H), Image.PERSPECTIVE, C, Image.BICUBIC).filter(ImageFilter.GaussianBlur(.7))
        cached = (key, f)
    f = cached[1]
    mirror = f.transform((W, H), Image.AFFINE, (1, 0, 0, 0, -1, 2 * base_y), Image.BICUBIC).filter(ImageFilter.GaussianBlur(7))
    mm = one.transform((W, H), Image.AFFINE, (1, 0, 0, 0, -1, 2 * base_y), Image.BICUBIC)
    bg.paste((16, 9, 6), (0, 0), shadow)
    bg.paste(mirror, (0, 0), ImageChops.multiply(mm, fade))
    bg.paste((14, 8, 6), (0, 0), line)
    bg.paste(f, (0, 0), one)
    put.stdin.write(bg.tobytes())
put.stdin.close(); put.wait(); grab.kill()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(big), '-vf', 'scale=360:640', '-crf', '26', '-preset', 'veryfast', str(WORK / 'clips360' / f'{name}.mp4')], check=True)
print(name, 'ok')
