"""A true map on the paper, and something small that travels on it with its way behind it (Natural Earth's coasts, public domain).

    from worldmap import World, duck, scene, WARM
    m = World(centre=(180, 90), k=1.16, at=(47, 57),                          # the place in the middle (longitude, latitude), hundredths of the paper per degree, where the middle falls
              ways=[([(178.1, 44.7), (-160, 47), (-135.3, 57)], .1, 1.5)],     # places it passes, from this second to this one; more ways follow each other
              words=[(26, 114, 'Pacific', 6.8, SEA)], who=duck, ice=True)      # names by hand, each on its own light ground so that no coast cuts it
    scene('duckA', 4.4, 43970, 3.0, .03, [m.stand(540, 1560)], look=WARM, speed=.5)

centre=(180, 90) looks down on the pole with the Pacific below; centre=(14, 41), k=3.2 is the Mediterranean. The coasts are fetched once from npm into $FILM/atlas.
A way worked out by a scientist is shown as such in the words of the film: "worked out", never "seen"."""
import io
import json
import math
import os
import sys
import tarfile
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter
from paper import BLUE, HAND, INK, RED, WORK, Paper, ease, scene

WARM = 'brightness=0.03:contrast=1.15:saturation=1.1:gamma=1.25'
BAR = 'brightness=0.05:contrast=1.12:saturation=1.25:gamma=1.35'
SEA, EARTH, COLD = (30, 84, 112), (120, 76, 36), (92, 124, 140)       # the inks of the names


def coasts():
    """Every ring of land: [[(longitude, latitude), ...], ...], the first of each country's group is land, the others are lakes."""
    f = WORK / 'atlas' / 'land-50m.json'
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True)
        tgz = urllib.request.urlopen('https://registry.npmjs.org/world-atlas/-/world-atlas-2.0.2.tgz', timeout=60).read()
        f.write_bytes(tarfile.open(fileobj=io.BytesIO(tgz)).extractfile('package/land-50m.json').read())
    topo = json.loads(f.read_text())
    (sx, sy), (tx, ty) = topo['transform']['scale'], topo['transform']['translate']
    arcs = []
    for a in topo['arcs']:
        x = y = 0
        out = []
        for dx, dy in a:
            x += dx
            y += dy
            out.append((x * sx + tx, y * sy + ty))
        arcs.append(out)

    def ring(ids):
        pts = []
        for i in ids:
            a = arcs[i] if i >= 0 else arcs[~i][::-1]
            pts += a if not pts else a[1:]
        return pts
    return [[ring(r) for r in poly] for g in topo['objects']['land']['geometries'] for poly in (g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']])]


def duck(im, x, y, u, turn):
    s = int(26 * u)
    k = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    d, c = ImageDraw.Draw(k), s / 2
    P = lambda *v: [(c + a * u, c + b * u) for a, b in v]
    out, w = (120, 78, 8, 255), int(.5 * u)
    Y, O = (252, 208, 38, 255), (238, 120, 24, 255)
    body = [(-8.2, -.6), (-9.6, -3.6), (-7.4, -2.6), (-4.4, -.4), (0, -.8), (2.4, -2), (7.2, -.6), (7.6, 2.6), (5.4, 5.4), (0, 6.4), (-5.2, 5.4), (-7.8, 2.6)]
    for _ in range(3):
        q = []
        for i in range(len(body)):
            (a, b), (e, f) = body[i], body[(i + 1) % len(body)]
            q += [(a * .75 + e * .25, b * .75 + f * .25), (a * .25 + e * .75, b * .25 + f * .75)]
        body = q
    d.polygon(P(*body), fill=Y); d.line(P(*body, body[0]), fill=out, width=w, joint='curve')
    d.polygon(P((7.0, -6.6), (11.2, -5.6), (7.2, -3.6)), fill=O); d.line(P((7.0, -6.6), (11.2, -5.6), (7.2, -3.6)), fill=out, width=w, joint='curve')
    d.ellipse((c - .8 * u, c - 10.2 * u, c + 8.4 * u, c - 1.2 * u), fill=Y, outline=out, width=w)
    d.rectangle((c + .2 * u, c - 2.4 * u, c + 6.2 * u, c + .6 * u), fill=Y)
    d.ellipse((c + 4.4 * u, c - 7.4 * u, c + 5.9 * u, c - 5.7 * u), fill=(34, 26, 20, 255))
    d.arc((c - 4.6 * u, c - 1.2 * u, c + 2.6 * u, c + 4.0 * u), 20, 150, fill=out, width=w)
    k = k.rotate(turn, resample=Image.BICUBIC)
    im.paste(k, (int(x - s / 2), int(y - s / 2)), k)


class World(Paper):
    def __init__(self, centre, k, at=(50, 60), ways=(), words=(), who=duck, big=1.0, ice=False, width=960, ratio=1.22, far=88, **kw):
        super().__init__(width, ratio, colour=(196, 224, 232), shade=(150, 188, 202), **kw)
        self.centre, self.k, self.middle, self.far = centre, k, at, far
        u, land, edge = self.u, Image.new('L', (self.cw, self.ch), 0), Image.new('L', (self.cw, self.ch), 0)
        d, e = ImageDraw.Draw(land), ImageDraw.Draw(edge)
        for poly in coasts():
            for n, r in enumerate(poly):
                away = [self.where(*q) for q in r]
                if min(c for *_, c in away) >= far:           # on the other side of the world
                    continue
                pts = [(x * u, y * u) for x, y, _ in away]
                d.polygon(pts, fill=255 if n == 0 else 0)
                e.line(pts + pts[:1], fill=255, width=int(.42 * u), joint='curve')
        if ice:                                               # the ice of the north, in winter
            m = Image.new('L', (self.cw, self.ch), 0)
            blob = [self.where(q, 90 - (15.5 + 2.2 * math.sin(math.radians(3 * q)) + 1.6 * math.sin(math.radians(7 * q + 40)))) for q in range(-180, 180, 4)]
            ImageDraw.Draw(m).polygon([(x * u, y * u) for x, y, _ in blob], fill=215)
            self.items.append(('text', None, 0, m.filter(ImageFilter.GaussianBlur(.7 * u)), (250, 252, 253)))
        self.items += [('text', None, 0, land, (243, 232, 206)), ('text', None, 0, edge, (150, 124, 92))]
        for x, y, w, size, ink in words:
            m = Image.new('L', (self.cw, self.ch), 0)
            ImageDraw.Draw(m).text((x * u, y * u), w, font=self._font(HAND, size), fill=255, anchor='mm', stroke_width=int(1.5 * u), stroke_fill=255)
            self.items.append(('text', None, 0, m.filter(ImageFilter.GaussianBlur(.9 * u)).point(lambda v: int(v * .86)), (240, 244, 242)))
            self.write(x, y, w, at=None, size=size, ink=ink, turn=0)
        self.ways = [(self.way(p), a, b) for p, a, b in ways]
        self.who, self.big, self.still = who, big, None

    def where(self, lon, lat):
        """A place on the paper, in hundredths of its width, and how many degrees it is from the middle: straight lines from the middle keep their true length."""
        lon0, lat0 = map(math.radians, self.centre)
        dl, a = math.radians(lon) - lon0, math.radians(lat)
        x, y = math.cos(a) * math.sin(dl), math.cos(lat0) * math.sin(a) - math.sin(lat0) * math.cos(a) * math.cos(dl)
        c = math.degrees(math.acos(max(-1, min(1, math.sin(lat0) * math.sin(a) + math.cos(lat0) * math.cos(a) * math.cos(dl)))))
        h = math.hypot(x, y) or 1
        r = min(c, self.far) * self.k
        return self.middle[0] + x / h * r, self.middle[1] - y / h * r, c

    def way(self, places, n=60):
        """A soft line through the places (Catmull and Rom)."""
        p = [self.where(*q)[:2] for q in places]
        p = [p[0]] + p + [p[-1]]
        out = []
        for i in range(1, len(p) - 2):
            for s in range(n):
                t = s / n
                out.append(tuple(.5 * (2 * p[i][j] + (p[i + 1][j] - p[i - 1][j]) * t + (2 * p[i - 1][j] - 5 * p[i][j] + 4 * p[i + 1][j] - p[i + 2][j]) * t * t
                                       + (3 * p[i][j] - p[i - 1][j] - 3 * p[i + 1][j] + p[i + 2][j]) * t ** 3) for j in (0, 1)))
        return out + [p[-2]]

    def key(self, t):
        return (round(t * 15),)

    def face(self, t):
        if self.still is None:
            self.still = super().face(0)                      # the map itself never changes
        im = self.still.copy()
        d, u, here = ImageDraw.Draw(im), self.u, None
        for pts, a, b in self.ways:
            if t < a and here is not None:
                continue
            n = max(1, int((len(pts) - 1) * min(1, max(0, ease((t - a) / (b - a)) if b > a else 1))))
            run, on = 0, True
            for (x0, y0), (x1, y1) in zip(pts[:n], pts[1:n + 1]):
                if on:
                    d.line((x0 * u, y0 * u, x1 * u, y1 * u), fill=RED, width=int(.95 * u))
                run += math.hypot(x1 - x0, y1 - y0)
                if run > (2.1 if on else 1.5):
                    run, on = 0, not on
            here = pts[n]
        if here and self.who:
            self.who(im, here[0] * u, (here[1] + .55 * math.sin(t * 5.2)) * u, u * self.big, 6 * math.sin(t * 2.6))
        return im


NORTH = [(26, 114, 'Pacific', 6.8, SEA), (77, 78, 'Alaska', 6.0, EARTH), (80, 9.5, 'Atlantic', 6.8, SEA), (40, 50, 'ice', 6.4, COLD)]
STORM, ALASKA = (178.1, 44.7), [(178.1, 44.7), (-160, 47), (-143, 52), (-135.3, 57.0)]
INTO_ICE = [STORM, (-178, 55), (-168.9, 65.8), (-169, 72), (-170, 78)]
OUT_OF_IT = [(-170, 78), (-120, 87.5), (-3, 80), (-12, 68), (-28, 58)]
if __name__ == '__main__':
    pole = dict(centre=(180, 90), k=1.16, at=(47, 57), words=NORTH, ice=True)
    for which in sys.argv[1:]:
        if which == 'duckA':         # out of the ship: one lands in Alaska, one goes north into the ice
            scene(which, 4.4, 43970, 3.0, .03, [World(ways=[(ALASKA, .1, 1.5), (INTO_ICE, 1.7, 3.6)], **pole).stand(540, 1560)], look=WARM, speed=.5)
        if which == 'duckB':         # over the top and out in the Atlantic
            scene(which, 5.2, 43970, 3.0, .03, [World(ways=[(INTO_ICE, -2, -1), (OUT_OF_IT, .3, 3.2)], **pole).stand(540, 1560)], look=WARM, speed=.5)
