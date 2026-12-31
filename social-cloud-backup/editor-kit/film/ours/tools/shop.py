"""shop.py PICTURES KEY ...: the last 3.6 seconds of a Good Message Studio film, shop-KEY.mp4: the hoodie's real page on goodmessagestudio.com, a finger puts it in the cart.

    node editor-kit/film/ours/tools/filmshop.mjs /tmp/film/shop KEY HANDLE COLOUR ...      # the two pictures of the page, as on a phone
    python3 editor-kit/film/ours/tools/shop.py /tmp/film/shop KEY ...                      # the film

Everything on it is the page itself (photograph, name, price, colours, sizes); only the white band at the top with our words is added."""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

OURS = Path(__file__).resolve().parents[1]
W, H, FPS, LONG = 1080, 1920, 30, 3.6
BAND = 452                                                                      # the white band at the top
INTER = '/usr/share/fonts/opentype/inter/Inter-{}.otf'


def ease(x):
    x = min(1, max(0, x))
    return x * x * x * (x * (6 * x - 15) + 10)


def band(first, second, heavy_first):
    """Our two lines, black on white, and the address under them."""
    m = Image.new('RGB', (W, BAND), 'white')
    d = ImageDraw.Draw(m)
    for words, y, heavy in ((first, 176, heavy_first), (second, 272, not heavy_first)):
        f = ImageFont.truetype(INTER.format('Bold' if heavy else 'Medium'), 84)
        d.text((W / 2, y), words, font=f, fill='#0c0c0d', anchor='mt')
    f = ImageFont.truetype(INTER.format('Medium'), 42)
    d.text((W / 2, 378), 'goodmessagestudio.com', font=f, fill='#6b6b70', anchor='mt')
    d.line([(0, BAND - 2), (W, BAND - 2)], fill='#e4e4e7', width=2)
    return np.asarray(m)


def main(where, key):
    info = json.loads((where / f'{key}.json').read_text())
    page = np.asarray(Image.open(where / f'{key}-a.png').convert('RGB'))
    strips = sorted(where.glob(f'{key}-b*.png'), key=lambda p: int(p.stem.rsplit('b', 1)[1]))
    k = page.shape[1] / 400
    b = info['button']
    top = (round(b['y']) - 10)
    done = page.copy()
    x0, x1 = round((b['x'] + 12) * k), round((b['x'] + b['width'] - 12) * k)
    dark = lambda f: (np.asarray(Image.open(f).convert('L'))[round(24 * k):round(50 * k), x0:x1] < 90).mean() > .8   # the drawer of the cart may already slide over it
    strips = [f for f in strips if dark(f)]
    ticked, y0 = page.copy(), round(top * k)                                    # the button as the page itself changes it: a small tick, then a large one
    for sheet, strip in ((done, strips[0]), (ticked, strips[-1])):
        strip = np.asarray(Image.open(strip).convert('RGB'))
        sheet[y0:y0 + strip.shape[0], :strip.shape[1]] = strip[:, :page.shape[1]]
    first, last = 232, b['y'] + b['height'] / 2 - 372                           # css pixels hidden above the band: at the start, and when the button is under the thumb
    bands = [band('One for you,', 'one for a friend.', False), band('Link in bio.', 'Free tracked shipping.', True)]
    out = OURS / f'shop-{key}.mp4'
    make = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                             '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p', str(out)], stdin=subprocess.PIPE)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    tap, bx = 1.95, (b['x'] + b['width'] * .62) * k
    for n in range(round(LONG * FPS)):
        t = n / FPS
        at = first + 14 * min(t, .8) + (last - first - 11.2) * ease((t - .8) / .75)     # it never stands still before the scroll
        src = ticked if t >= tap + .5 else done if t >= tap + .06 else page
        a = round(at * k)
        f = np.concatenate([bands[0 if t < 1.42 else 1], src[a:a + H - BAND]]).astype(np.float32)
        if tap - .4 <= t <= tap + .75:                                           # the thumb: a soft disc that lands, presses, leaves a ring
            by = BAND + (b['y'] + b['height'] / 2) * k - a
            come, press = ease((t - tap + .4) / .3), 1 - .16 * np.exp(-((t - tap) / .07) ** 2)
            r = (74 + 60 * (1 - come)) * press
            far = np.hypot(xx - bx, yy - by)
            gone = 1 - ease((t - tap - .2) / .3)
            disc = np.clip(r - far, 0, 1.5) / 1.5 * .42 * come * gone
            edge = np.clip(3 - abs(far - r), 0, 1) * .95 * come * gone
            f = f * (1 - disc[..., None]) + 255 * disc[..., None]
            f = f * (1 - edge[..., None]) + 255 * edge[..., None]
            if t > tap:
                w = (t - tap) / .55
                ring = np.clip(6 * (1 - w) - abs(far - (74 + 150 * w)), 0, 1) * max(0, .8 * (1 - w))
                f = f * (1 - ring[..., None]) + np.array([110, 110, 118], np.float32) * ring[..., None]
        make.stdin.write(np.clip(f + .5, 0, 255).astype(np.uint8).tobytes())
    make.stdin.close()
    make.wait()
    print(out.name, make.returncode, out.stat().st_size // 1024, 'KB')


for one in sys.argv[2:]:
    main(Path(sys.argv[1]), one)
