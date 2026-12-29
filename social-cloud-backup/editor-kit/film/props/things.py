"""The things already drawn, each one a see-through tile (toon.put) or lines on a paper. u is a hundredth of the paper's width in pixels (a.u), times how big.

tiles:  phone(u) handset(u) lolly(u, colour, colour) vacuum(u) wing(u) cloud(u) box(u, 'NEW') choc(u) shed(u); toon.shrimp(pixels)
lines:  giraffe(a, x, y, k) oldcar(a, x, y, k, at=) with x, y the ground under it; fill() and wave() colour a photo drawn by hand"""
from toon import *

CRAYON, SPOT = (214, 120, 30), (150, 78, 26)


def phone(u, lift=0):
    """A red wall phone of once: body, dial, handset on top."""
    im, d, s = tile(46 * u, 46 * u); k = u * s; w = int(.75 * k)
    R, R2, W = (214, 44, 40), (170, 28, 28), (250, 244, 232)
    rr(d, (8 * k, 14 * k, 38 * k, 43 * k), 5 * k, R, w=w)
    d.ellipse((13 * k, 19 * k, 33 * k, 39 * k), fill=W, outline=OUT, width=w)
    for a in range(-60, 241, 33):
        x, y = 23 * k + 7 * k * math.cos(math.radians(a)), 29 * k + 7 * k * math.sin(math.radians(a))
        d.ellipse((x - 1.35 * k, y - 1.35 * k, x + 1.35 * k, y + 1.35 * k), fill=R2)
    d.ellipse((20 * k, 26 * k, 26 * k, 32 * k), fill=R, outline=OUT, width=w)
    d.rectangle((14 * k, 11 * k, 17 * k, 15 * k), fill=R2); d.rectangle((29 * k, 11 * k, 32 * k, 15 * k), fill=R2)
    return im


def handset(u):
    im, d, s = tile(46 * u, 18 * u); k = u * s; w = int(.75 * k)
    R = (226, 54, 48)
    d.rounded_rectangle((6 * k, 4 * k, 40 * k, 9.5 * k), 2.7 * k, fill=R, outline=OUT, width=w)
    d.rounded_rectangle((3.5 * k, 3.4 * k, 14 * k, 14.5 * k), 3.6 * k, fill=R, outline=OUT, width=w)
    d.rounded_rectangle((32 * k, 3.4 * k, 42.5 * k, 14.5 * k), 3.6 * k, fill=R, outline=OUT, width=w)
    d.rectangle((12.6 * k, 4.8 * k, 33.4 * k, 8.8 * k), fill=R)
    return im


def lolly(u, c1, c2):
    """A popsicle on its stick."""
    im, d, s = tile(16 * u, 34 * u); k = u * s; w = int(.7 * k)
    d.rounded_rectangle((6.6 * k, 20 * k, 9.4 * k, 32.5 * k), 1.3 * k, fill=(232, 200, 148), outline=OUT, width=w)
    d.rounded_rectangle((2 * k, 1.5 * k, 14 * k, 22.5 * k), 5.6 * k, fill=c1, outline=OUT, width=w)
    d.rounded_rectangle((2.8 * k, 13.5 * k, 13.2 * k, 21.7 * k), 1.6 * k, fill=c2)
    d.line((5.4 * k, 6 * k, 5.4 * k, 17.5 * k), fill=(255, 255, 255, 150), width=int(1.0 * k))
    d.line((10.4 * k, 6 * k, 10.4 * k, 17.5 * k), fill=(255, 255, 255, 90), width=int(.8 * k))
    d.rounded_rectangle((2 * k, 1.5 * k, 14 * k, 22.5 * k), 5.6 * k, outline=OUT, width=w)
    return im


def vacuum(u):
    """A canister vacuum cleaner, seen from the side, in a good mood."""
    im, d, s = tile(74 * u, 50 * u); k = u * s; w = int(.8 * k)
    R, R2, G = (222, 54, 46), (166, 30, 30), (92, 92, 100)
    # the hose, the tube and the brush, in front
    hose = [(44 + 13 * math.cos(math.radians(a)), 22 + 15 * math.sin(math.radians(a))) for a in range(-160, 20, 6)]
    d.line([(x * k, y * k) for x, y in hose], fill=OUT, width=int(4.4 * k), joint='curve')
    d.line([(x * k, y * k) for x, y in hose], fill=G, width=int(3.0 * k), joint='curve')
    d.line((56.6 * k, 26 * k, 64 * k, 43 * k), fill=OUT, width=int(3.8 * k)); d.line((56.6 * k, 26 * k, 64 * k, 43 * k), fill=(196, 200, 206), width=int(2.4 * k))
    rr(d, (58 * k, 42 * k, 73 * k, 47 * k), 2 * k, G, w=w)
    # the body
    d.rounded_rectangle((6 * k, 18 * k, 42 * k, 40 * k), 10 * k, fill=R, outline=OUT, width=w)
    d.rounded_rectangle((9 * k, 31 * k, 39 * k, 37 * k), 3 * k, fill=R2)
    d.arc((14 * k, 9 * k, 32 * k, 27 * k), 180, 360, fill=OUT, width=int(2.6 * k))
    d.ellipse((9 * k, 34 * k, 20 * k, 45 * k), fill=(48, 44, 46), outline=OUT, width=w); d.ellipse((12.4 * k, 37.4 * k, 16.6 * k, 41.6 * k), fill=(206, 206, 210))
    d.ellipse((29 * k, 34 * k, 40 * k, 45 * k), fill=(48, 44, 46), outline=OUT, width=w); d.ellipse((32.4 * k, 37.4 * k, 36.6 * k, 41.6 * k), fill=(206, 206, 210))
    d.ellipse((31.5 * k, 22 * k, 36.5 * k, 27.5 * k), fill=(255, 255, 255), outline=OUT, width=w); d.ellipse((33.6 * k, 24 * k, 35.6 * k, 26.4 * k), fill=(30, 24, 22))
    return im


def wing(u):
    im, d, s = tile(34 * u, 26 * u); k = u * s; w = int(.7 * k)
    p = [(30, 24), (22, 24), (12, 20), (4, 12), (1.5, 3), (9, 6), (8, 2), (16, 7), (17, 3), (24, 10), (26, 8), (31, 17)]
    q = p
    for _ in range(2):
        r = []
        for i in range(len(q)):
            (a, b), (e, f) = q[i], q[(i + 1) % len(q)]
            r += [(a * .75 + e * .25, b * .75 + f * .25), (a * .25 + e * .75, b * .25 + f * .75)]
        q = r
    poly(d, [(x * k, y * k) for x, y in q], (255, 255, 255), w=w)
    d.line([(8 * k, 9 * k), (15 * k, 15 * k), (25 * k, 19 * k)], fill=(176, 186, 200), width=int(.6 * k), joint='curve')
    d.line([(15 * k, 9 * k), (20 * k, 13 * k), (27 * k, 16 * k)], fill=(176, 186, 200), width=int(.6 * k), joint='curve')
    return im


def cloud(u):
    im, d, s = tile(36 * u, 18 * u); k = u * s
    for x, y, r in ((9, 11, 6), (17, 8, 7.4), (26, 11, 6)):
        d.ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), fill=(255, 255, 255, 240))
    d.rounded_rectangle((3 * k, 10 * k, 32 * k, 17 * k), 3.4 * k, fill=(255, 255, 255, 240))
    return im


def box(u, words='NEW'):
    """A carton that was never opened."""
    im, d, s = tile(30 * u, 26 * u); k = u * s; w = int(.6 * k)
    rr(d, (2 * k, 6 * k, 28 * k, 24 * k), 1 * k, (206, 164, 112), w=w)
    poly(d, [(2 * k, 6 * k), (6 * k, 2 * k), (24 * k, 2 * k), (28 * k, 6 * k)], (226, 190, 140), w=w)
    d.rectangle((13.4 * k, 2.4 * k, 16.6 * k, 12 * k), fill=(240, 222, 190))
    f = ImageFont.truetype(str(HERE / 'fonts' / HAND), int(8.4 * k))
    d.text((15 * k, 18 * k), words, font=f, fill=(150, 30, 32), anchor='mm', stroke_width=int(.22 * k), stroke_fill=(150, 30, 32))
    return im


def choc(u):
    """One square chocolate, as one draws it."""
    im, d, s = tile(18 * u, 18 * u); k = u * s; w = int(.62 * k)
    rr(d, (1.5 * k, 1.5 * k, 16.5 * k, 16.5 * k), 2.6 * k, (104, 58, 34), w=w)
    d.rounded_rectangle((4 * k, 4 * k, 14 * k, 14 * k), 1.8 * k, fill=(136, 80, 50))
    d.line([(4.6 * k, 12.2 * k), (4.6 * k, 5.4 * k), (5.4 * k, 4.6 * k), (12 * k, 4.6 * k)], fill=(196, 138, 100), width=int(.7 * k), joint='curve')
    p = [(9 + (3.2 - .36 * i) * math.cos(i * .8), 9 + (3.2 - .36 * i) * math.sin(i * .8)) for i in range(9)]
    d.line([(x * k, y * k) for x, y in p], fill=(238, 214, 184), width=int(.75 * k), joint='curve')
    return im


def shed(u):
    """A garden shed with a little sign."""
    im, d, s = tile(44 * u, 40 * u); k = u * s; w = int(.7 * k)
    W1, W2, ROOF = (176, 124, 76), (148, 100, 60), (110, 62, 50)
    d.polygon([(6 * k, 16 * k), (38 * k, 16 * k), (38 * k, 37 * k), (6 * k, 37 * k)], fill=W1)
    for x in range(9, 38, 4):
        d.line((x * k, 16 * k, x * k, 37 * k), fill=W2, width=int(.5 * k))
    d.line([(6 * k, 16 * k), (6 * k, 37 * k), (38 * k, 37 * k), (38 * k, 16 * k)], fill=OUT, width=w, joint='curve')
    poly(d, [(2 * k, 17 * k), (22 * k, 4 * k), (42 * k, 17 * k)], ROOF, w=w)
    rr(d, (12 * k, 21 * k, 21 * k, 37 * k), .6 * k, (120, 78, 46), w=w); d.ellipse((18 * k, 28.4 * k, 19.6 * k, 30 * k), fill=(240, 208, 120))
    rr(d, (25 * k, 21 * k, 34 * k, 29 * k), .6 * k, (190, 222, 236), w=w); d.line((29.5 * k, 21 * k, 29.5 * k, 29 * k), fill=OUT, width=int(.5 * k)); d.line((25 * k, 25 * k, 34 * k, 25 * k), fill=OUT, width=int(.5 * k))
    d.line((3 * k, 37.4 * k, 41 * k, 37.4 * k), fill=(92, 140, 70), width=int(1.4 * k))
    return im


def giraffe(a, x, y, k, at=None, eye=True):
    """A giraffe as a child draws it: x, y is the ground under its front legs."""
    P = lambda *pts: [(x + u * k, y + v * k) for u, v in pts]
    pen = dict(at=at, ink=CRAYON, width=1.25 * k)
    a.line(smooth(P((-22, -26), (-23, -32), (-17, -36), (-8, -36.5), (-3, -38), (-1, -46), (0, -56), (1, -66), (2, -73), (5, -77), (9, -77), (14, -73.5), (18.5, -70), (18, -66.6), (13, -65.6), (8, -66), (7, -60), (6.6, -50), (6.2, -40), (6, -32), (4.6, -25), (0, -22.6), (-12, -22), (-20, -23)), closed=True), **pen)
    for lx in (-19.5, -14, -1.5, 3.8):
        a.line(smooth(P((lx, -23.4), (lx - .4, -12), (lx + .2, -.6), (lx + 2.4, -.4))), **pen)
    a.line(smooth(P((-22.6, -32), (-27, -28), (-27.6, -21))), **pen)
    a.line(smooth(P((3, -75.6), (-2.6, -78.4), (-.4, -73.4))), **pen)
    for hx in (5.6, 9.2):
        a.line(P((hx, -76.6), (hx + .2, -82)), **pen)
        a.dot(x + (hx + .2) * k, y - 82.6 * k, 1.25 * k, at, ink=SPOT)
    a.dot(x - 27.6 * k, y - 20.4 * k, 1.5 * k, at, ink=SPOT)
    for sx, sy, r in ((-17, -30, 2.3), (-10.4, -31.6, 2.6), (-13.4, -26, 1.9), (-4, -32, 2.4), (-5.6, -26.4, 2.0), (1.6, -30, 2.1), (2.4, -38.4, 1.9), (2.6, -46.4, 1.8), (3.2, -54.2, 1.7), (3.8, -61.6, 1.5), (4.4, -68.4, 1.3)):
        a.dot(x + sx * k, y + sy * k, r * k, at, ink=SPOT)
    if eye:
        a.dot(x + 9.6 * k, y - 71.6 * k, 1.15 * k, at, ink=INK)
    else:                        # closed, and happy
        a.line(smooth(P((7.6, -71.4), (9.6, -70), (11.8, -71.2))), at=at, ink=INK, width=1.0 * k)
    a.line(smooth(P((13, -68.4), (15.4, -67.6), (17.6, -68.4))), at=at, ink=INK, width=.7 * k)


def oldcar(a, x, y, k, at=None, ink=(150, 30, 32), dur=.9):
    """A car of 1900 as one draws it on a napkin: x, y is the ground under its middle."""
    P = lambda *p: [(x + u * k, y + v * k) for u, v in p]
    arc = lambda cx, cy, r, a0, a1, n=40: [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    w = 1.15 * k
    when = lambda d: None if at is None else at + d
    for cx in (-17, 17):
        a.line(P(*arc(cx, -9, 9, -90, 270)), at=when(0), ink=INK, width=w * 1.5, dur=dur * .5)
        for q in range(0, 180, 30):
            a.line(P((cx - 8 * math.cos(math.radians(q)), -9 - 8 * math.sin(math.radians(q))), (cx + 8 * math.cos(math.radians(q)), -9 + 8 * math.sin(math.radians(q)))), at=when(.25), ink=INK, width=w * .4, dur=.15)
        a.dot(x + cx * k, y - 9 * k, 1.5 * k, when(.2), ink=INK)
    a.line(P((-27, -17), (-25, -20), (6, -20), (9, -25), (24, -25), (26, -20), (27, -15), (22, -15.6)), at=when(.35), ink=ink, width=w * 1.5, dur=dur * .6)
    a.line(P((-24, -20), (-25, -33), (-22, -35), (-19, -31), (-17, -24), (-4, -24), (-3, -20)), at=when(.55), ink=ink, width=w * 1.5, dur=dur * .5)
    a.line(P((8, -24), (1, -36)), at=when(.8), ink=INK, width=w, dur=.15)
    a.line(P((-3, -34.6), (5, -38)), at=when(.9), ink=INK, width=w * 1.3, dur=.12)
    a.line(P(*arc(27.4, -25.6, 2.6, 0, 360)), at=when(.95), ink=(200, 150, 40), width=w * 1.2, dur=.15)
    a.line(P((-34, 0), (34, 0)), at=None, ink=RULE, width=.5)


def fill(a, x0, y0, x1, y1, ink):
    a.line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], at=None, ink=ink, width=y1 - y0)


def wave(a, y, x0, x1, ink, width=1.1, up=1.2, step=5):
    a.line([(x0 + (x1 - x0) * n / 80, y + up * math.sin(n / 80 * (x1 - x0) / step * math.pi)) for n in range(81)], at=None, ink=ink, width=width)
