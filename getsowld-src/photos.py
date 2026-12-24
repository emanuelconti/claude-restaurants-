"""The photographs of the page: the three of the triptych and the founders' portraits. Cut, graded and encoded into
getsowld-site/img (AVIF and WebP). Everything else on the page is a render of ours.

  python3 getsowld-src/photos.py tri FOLDER [chess|hands|robot]
                                                 FOLDER holds the originals, o-<id>.jpg, from
                                                 https://images.pexels.com/photos/<id>/pexels-photo-<id>.jpeg
  python3 getsowld-src/photos.py faces FOLDER    FOLDER holds emanuel.jpg, kanishk.jpg, ridwaan.jpg: square, the portrait
                                                 in a circle that touches the four sides (as in the business plan)

A new picture gets a new name, so that nobody is served the old one from a cache. Needs Pillow 11.3 or later, and numpy."""
import os, sys
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'getsowld-site', 'img')

def cut(im, w, h, cx=.5, cy=.5):
    """The largest w:h piece of the picture, its centre as near as it gets to cx, cy (shares of the picture)."""
    W, H = im.size
    pw, ph = (W, W * h / w) if W * h < H * w else (H * w / h, H)
    x, y = min(max(cx * W - pw / 2, 0), W - pw), min(max(cy * H - ph / 2, 0), H - ph)
    return im.resize((w, h), Image.LANCZOS, (x, y, x + pw, y + ph))

def grade(im, black=0, gamma=1., white=255):
    """black: what becomes black; gamma over 1 darkens the middle; white: the brightest it may be."""
    t = np.clip((np.arange(256) - black) / (255 - black), 0, 1) ** gamma * white
    return im.point([int(round(v)) for v in t] * 3)

def clean(im, box, hit, grow=7, flat=False):
    """Takes lettering off a plain surface: the pixels of box that hit picks (from their brightness) and the ones around
    them are filled in from their neighbours, or with the one colour of the surface (flat), and the photograph's grain."""
    a = np.asarray(im.crop(box)).astype(np.float32); lum = a.mean(2); m = hit(lum)
    for _ in range(grow):
        n = m.copy(); n[1:] |= m[:-1]; n[:-1] |= m[1:]; n[:, 1:] |= m[:, :-1]; n[:, :-1] |= m[:, 1:]; m = n
    f = a.copy(); f[m] = np.median(a[~hit(lum)], axis=0)
    m[[0, -1]] = False; m[:, [0, -1]] = False
    for _ in range(0 if flat else 3000):
        g = (np.roll(f, 1, 0) + np.roll(f, -1, 0) + np.roll(f, 1, 1) + np.roll(f, -1, 1)) / 4
        f[m] = g[m]
    f[m] += np.random.default_rng(1).normal(0, 2.2, (int(m.sum()), 1))
    im = im.copy(); im.paste(Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)), box[:2]); return im

def save(im, name, avif, webp):
    im.save(os.path.join(OUT, name + '.avif'), quality=avif, speed=4)
    im.save(os.path.join(OUT, name + '.webp'), quality=webp, method=6)
    print('%-16s %4d x %4d   avif %3d KB   webp %3d KB' % (name, *im.size, *(os.path.getsize(os.path.join(OUT, name + e)) // 1024 for e in ('.avif', '.webp'))))

def tri(folder, only=None):
    o = lambda i: Image.open(os.path.join(folder, 'o-%d.jpg' % i)).convert('RGB')
    if only in (None, 'chess'):    # the middle one: a robot arm and a man at one chess board. On a phone: the arm, the board, his hand
        edge = np.arange(50)[:, None] < 37 + np.arange(612)[None] * .0155               # above the card that lies in front of it
        im = clean(o(8438923), (2296, 3172, 2908, 3222), lambda l: (l > 40) & edge, grow=2, flat=True)    # the maker's name on the board
        im = grade(im, black=9, gamma=1.04)
        save(im.resize((2400, 1602), Image.LANCZOS), 'tri-chess', 62, 80)
        save(cut(im, 1170, 2532, cx=.34), 'tri-chess-p', 60, 78)
    if only in (None, 'hands'):    # left: hands choosing between samples, on a table of light. Much brighter than the other two: held back
        im = clean(o(3862131), (2255, 6262, 2675, 6378), lambda l: l < np.median(l) - 7)        # the maker's name on the panel
        im = grade(im, gamma=1.22, white=238)
        save(cut(im, 1080, 1800), 'tri-hands', 58, 76)
        save(cut(im, 600, 2532, cx=.57), 'tri-hands-p', 56, 74)
    if only in (None, 'robot'):    # right: a small white robot and its reflection
        im = grade(o(8294600), black=5)
        save(cut(im, 1080, 1800), 'tri-robot', 60, 80)
        save(cut(im, 600, 2532, cx=.503), 'tri-robot-p', 58, 78)

def faces(folder):
    for n in ('emanuel', 'kanishk', 'ridwaan'):
        im = Image.open(os.path.join(folder, n + '.jpg')).convert('RGB'); W = im.width; e = round(W * .022)
        save(im.resize((432, 432), Image.LANCZOS, (e, e, W - e, W - e)), 'face-' + n, 66, 84)

if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] not in ('tri', 'faces'): sys.exit(__doc__)
    globals()[sys.argv[1]](*sys.argv[2:])
