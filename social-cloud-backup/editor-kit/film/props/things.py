"""The things already drawn, each one a see-through tile (toon.put) or lines on a paper. u is a hundredth of the paper's width in pixels (a.u), times how big.

tiles:  phone(u) handset(u) lolly(u, colour, colour) vacuum(u) wing(u) cloud(u) box(u, 'NEW') choc(u) shed(u) mallard(u, drake, step 0 to 7) alarm(u, 'awake' or 'asleep')
        cat(u, napkin, eyes, look) dish(u, 'soup' 'fish' 'cake') picture(u, 0 to 7) owl(u, eyes) note(u, '10,000') granny(u, 'Italy' 'Japan' 'Argentina' 'Syria' 'Brazil', spoon) mask(u, 'cry' 'laugh' 'shout', seconds) clap(u, skin, sleeve, open 0 to 1) guest(u, 0 to 5, 'flat' 'smile' 'open' 'worry', look -1 to 1, blink) bicycle(u, seconds) necktie(u) cup(u, seconds) hotdog(u, mustard 0 to 1) cloche(u) cart(u, seconds) waiter(u, stride 0 to 1, holds something) label(u, words) sofa(u, colour) meatball(u) bed(u, colour) cookie(u, turn, bite, raw) porthole(u, seconds) oven(u, glow 0 to 1) key(u, number) doughnut(u, 'left' 'right') croissant(u, 'left' 'right'); toon.shrimp(pixels)
lines:  giraffe(a, x, y, k) oldcar(a, x, y, k, at=) with x, y the ground under it; fill() and wave() colour a photo drawn by hand; carpet(a, y); lift(im, u, x, y, how open) goes inside show()"""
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


def mallard(u, drake=False, step=0, legs=True):
    """A duck that walks to the right: step 0 to 7 is where its feet are. drake: the green head."""
    im, d, s = tile(22 * u, 21 * u); k = u * s; w = int(.62 * k)
    P = lambda pts: [(x * k, y * k) for x, y in pts]
    HEAD, BODY, WING, CHEST, BILL = ((26, 104, 74), (206, 200, 190), (160, 150, 140), (122, 76, 52), (240, 190, 60)) if drake else ((190, 146, 100), (198, 152, 104), (156, 112, 72), (180, 132, 86), (236, 150, 60))
    a = math.sin(step / 8 * 2 * math.pi)
    if legs:
        for x, q in ((8.4, -a), (10.6, a)):                       # the far foot first
            lift = max(0, q) * .8
            hx, hy = x + 2.0 * q, 18.6 - lift
            d.line(P([(x, 14.2), (hx, hy)]), fill=(214, 116, 40), width=int(1.0 * k))
            d.polygon(P([(hx - .7, hy + .2), (hx + 2.4, hy + .9), (hx - .3, hy + 1.0)]), fill=(236, 138, 48)); d.line(P([(hx - .7, hy + .2), (hx + 2.4, hy + .9), (hx - .3, hy + 1.0), (hx - .7, hy + .2)]), fill=OUT, width=int(.35 * k))
    body = smooth([(.6, 6.6), (4.4, 7.8), (9, 7.2), (13.4, 7.8), (16.2, 10), (15.6, 13.4), (11, 15.6), (5, 15.0), (1.9, 11.4)], closed=True)
    d.polygon(P(body), fill=BODY); d.line(P(body), fill=OUT, width=w, joint='curve')
    ch = smooth([(12.2, 8.2), (15.6, 9.4), (15.7, 13), (12.6, 14.6), (11.4, 11.4)], closed=True); d.polygon(P(ch), fill=CHEST)
    neck = smooth([(11.8, 9.6), (12.3, 4.6), (16.6, 4.4), (16.0, 10.4)], closed=False, n=2)
    d.polygon(P(neck), fill=HEAD); d.line(P(neck), fill=OUT, width=w, joint='curve')
    if drake:
        d.line(P([(12.3, 8.2), (16.0, 8.4)]), fill=(250, 248, 242), width=int(.9 * k))
    d.polygon(P(smooth([(17.0, 2.9), (19.4, 3.6), (21.4, 4.5), (20.6, 5.6), (17.0, 5.5)], closed=True)), fill=BILL)
    d.line(P(smooth([(17.0, 2.9), (19.4, 3.6), (21.4, 4.5), (20.6, 5.6), (17.0, 5.5)], closed=True)), fill=OUT, width=int(.45 * k), joint='curve')
    d.ellipse((11.7 * k, .9 * k, 17.7 * k, 6.7 * k), fill=HEAD, outline=OUT, width=w)
    d.pieslice((12.3 * k, 1.5 * k, 17.1 * k, 7.6 * k), 40, 150, fill=HEAD)
    d.ellipse((15.0 * k, 2.6 * k, 16.4 * k, 4.0 * k), fill=(255, 255, 255)); d.ellipse((15.5 * k, 2.9 * k, 16.3 * k, 3.7 * k), fill=(30, 26, 24))
    wing = smooth([(3.2, 9.0), (8.6, 8.8), (12.2, 10.8), (9.4, 13.2), (4.8, 12.6)], closed=True)
    d.polygon(P(wing), fill=WING); d.line(P(wing), fill=OUT, width=int(.5 * k), joint='curve')
    d.line(P([(5.0, 11.8), (8.4, 12.2)]), fill=(56, 92, 190), width=int(.9 * k))
    return im


def lift(im, u, x, y, open_):
    """A golden lift, its doors open_ from 0 to 1; x, y the middle of its foot."""
    d = ImageDraw.Draw(im); R = lambda a, b, c, e: ((x + a) * u, (y + b) * u, (x + c) * u, (y + e) * u)
    d.rounded_rectangle(R(-14.5, -46, 14.5, 0), .8 * u, fill=(206, 162, 84), outline=OUT, width=int(.6 * u))
    d.rectangle(R(-11, -40, 11, 0), fill=(70, 52, 44))
    d.rectangle(R(-11, -40, 11, -22), fill=(92, 70, 58))
    k = 11 * (1 - open_ * .86)
    for a, b in ((-11, -11 + k), (11 - k, 11)):
        d.rectangle(R(a, -40, b, 0), fill=(236, 206, 140), outline=OUT, width=int(.45 * u))
    d.rectangle(R(-11, -40, 11, 0), outline=OUT, width=int(.55 * u))
    d.polygon([((x - 2) * u, (y - 41.6) * u), ((x + 2) * u, (y - 41.6) * u), (x * u, (y - 44.6) * u)], fill=(196, 44, 40))


def carpet(a, y, x0=4, x1=96):
    a.line([(x0, y), (x1, y)], at=None, ink=(178, 34, 44), width=8.4)
    for q in (-3.9, 3.9):
        a.line([(x0, y + q), (x1, y + q)], at=None, ink=(222, 178, 92), width=.8)


def alarm(u, face='awake'):
    """A red alarm clock with a face: awake (it is ten o'clock) or asleep."""
    im, d, s = tile(44 * u, 46 * u); k = u * s; w = int(.8 * k)
    for x, q in ((12, -34), (32, 34)):                              # the feet, the bells, the hammer
        d.line((x * k, 38 * k, (x + (-3 if q < 0 else 3)) * k, 44 * k), fill=OUT, width=int(2.2 * k))
    for x, a in ((12.6, 205), (31.4, 245)):
        d.pieslice(((x - 7) * k, 1.6 * k, (x + 7) * k, 15.6 * k), a - 60, a + 120, fill=(240, 190, 72), outline=OUT, width=w)
    d.line((22 * k, 8 * k, 22 * k, 3.4 * k), fill=OUT, width=int(1.2 * k)); d.ellipse((20.2 * k, 1.2 * k, 23.8 * k, 4.8 * k), fill=(240, 190, 72), outline=OUT, width=int(.6 * k))
    d.ellipse((5 * k, 7.6 * k, 39 * k, 41.6 * k), fill=(214, 58, 48), outline=OUT, width=w)
    d.ellipse((9.2 * k, 11.8 * k, 34.8 * k, 37.4 * k), fill=(255, 252, 244), outline=OUT, width=int(.6 * k))
    for h in range(12):
        a = math.radians(h * 30); r0 = 10.4 if h % 3 else 9.4
        d.line(((22 + r0 * math.sin(a)) * k, (24.6 - r0 * math.cos(a)) * k, (22 + 11.6 * math.sin(a)) * k, (24.6 - 11.6 * math.cos(a)) * k), fill=(150, 132, 108), width=int(.6 * k))
    if face == 'awake':
        for a, r in ((300, 5.6), (0, 8.4)):                         # ten o'clock
            q = math.radians(a); d.line((22 * k, 24.6 * k, (22 + r * math.sin(q)) * k, (24.6 - r * math.cos(q)) * k), fill=OUT, width=int(1.1 * k))
        for x in (17.4, 26.6):
            d.ellipse(((x - 1.7) * k, 25.6 * k, (x + 1.7) * k, 29.4 * k), fill=(30, 26, 24)); d.ellipse(((x - .2) * k, 26.2 * k, (x + 1.0) * k, 27.4 * k), fill=(255, 255, 255))
        d.ellipse((19.8 * k, 30.4 * k, 24.2 * k, 35 * k), fill=(120, 34, 30), outline=OUT, width=int(.5 * k))
    else:
        for x in (17.2, 26.8):
            d.arc(((x - 2.4) * k, 22.4 * k, (x + 2.4) * k, 27 * k), 15, 165, fill=OUT, width=int(.9 * k))
        d.arc((20 * k, 28.4 * k, 24 * k, 32 * k), 20, 160, fill=OUT, width=int(.8 * k))
        for x in (14.6, 29.4):
            d.ellipse(((x - 1.6) * k, 27.6 * k, (x + 1.6) * k, 30 * k), fill=(250, 196, 180))
    return im


def cat(u, napkin=True, eyes='open', look=0):
    """A black wooden cat that sits up straight, with a napkin round its neck. look: where the eyes go, -1 to 1."""
    im, d, s = tile(44 * u, 54 * u); k = u * s; w = int(.7 * k)
    P = lambda pts: [(x * k, y * k) for x, y in pts]
    BLACK, HI = (38, 36, 42), (74, 72, 84)
    tail = smooth([(29, 47), (38, 46), (41, 38), (36, 31), (39, 25)], n=3)
    d.line(P(tail), fill=OUT, width=int(5.4 * k), joint='curve'); d.line(P(tail), fill=BLACK, width=int(4.2 * k), joint='curve')
    d.ellipse((36.9 * k, 22.9 * k, 41.1 * k, 27.1 * k), fill=BLACK)
    body = smooth([(14, 20), (26, 20), (31, 34), (32, 52), (8, 52), (9, 34)], closed=True)
    d.polygon(P(body), fill=BLACK); d.line(P(body), fill=OUT, width=w, joint='curve')
    d.line(P(smooth([(12.4, 32), (11.6, 40), (12.2, 47)], n=2)), fill=HI, width=int(.9 * k))
    for a, b, c in (((10.6, 10.4), (10.2, .8), (18, 5.4)), ((29.4, 10.4), (29.8, .8), (22, 5.4))):
        poly(d, P([a, b, c]), BLACK, w=w)
    for a, b, c in (((12.0, 8.6), (11.7, 3.4), (15.8, 5.9)), ((28.0, 8.6), (28.3, 3.4), (24.2, 5.9))):
        d.polygon(P([a, b, c]), fill=(196, 116, 120))
    d.ellipse((9.6 * k, 4.2 * k, 30.4 * k, 22.6 * k), fill=BLACK, outline=OUT, width=w)
    for x in (15.4, 24.6):
        if eyes == 'open':
            d.ellipse(((x - 2.9) * k, 10.0 * k, (x + 2.9) * k, 15.4 * k), fill=(246, 206, 74), outline=OUT, width=int(.35 * k))
            d.ellipse(((x + 1.3 * look - .8) * k, 10.4 * k, (x + 1.3 * look + .8) * k, 15.0 * k), fill=(20, 18, 20)); d.ellipse(((x + 1.3 * look - .1) * k, 11.1 * k, (x + 1.3 * look + .7) * k, 11.9 * k), fill=(255, 255, 255))
        else:
            d.arc(((x - 2.6) * k, 9.6 * k, (x + 2.6) * k, 14.4 * k), 20, 160, fill=(246, 206, 74), width=int(.7 * k))
    d.polygon(P([(18.7, 16.0), (21.3, 16.0), (20, 17.6)]), fill=(222, 130, 134))
    for sg in (-1, 1):
        d.arc(((20 + sg * 1.6 - 1.7) * k, 16.0 * k, (20 + sg * 1.6 + 1.7) * k, 19.2 * k), 10, 170, fill=(190, 186, 196), width=int(.4 * k))
        for y in (16.0, 17.4, 18.8):
            d.line(P([(20 + sg * 5.0, 16.9 + (y - 17.4) * .4), (20 + sg * 12.4, y)]), fill=(214, 210, 218), width=max(1, int(.28 * k)))
    if napkin:
        for sg in (-1, 1):
            poly(d, P([(20 + sg * 6.0, 21.2), (20 + sg * 15.0, 18.2), (20 + sg * 14.2, 24.2)]), (252, 252, 250), w=int(.45 * k))
        nap = smooth([(10.2, 20.4), (29.8, 20.4), (28.6, 29), (20, 40), (11.4, 29)], closed=True, n=2)
        d.polygon(P(nap), fill=(253, 253, 251)); d.line(P(nap), fill=OUT, width=int(.55 * k), joint='curve')
        d.line(P([(17, 25), (18.6, 34)]), fill=(206, 204, 200), width=int(.4 * k)); d.line(P([(23.4, 25), (21.6, 34)]), fill=(206, 204, 200), width=int(.4 * k))
    return im


def dish(u, what):
    """What the waiter brings: soup, fish, cake or nothing, on a white plate."""
    im, d, s = tile(30 * u, 16 * u); k = u * s; w = int(.55 * k)
    d.ellipse((1 * k, 7 * k, 29 * k, 15.4 * k), fill=(250, 250, 248), outline=OUT, width=w); d.ellipse((5 * k, 8.4 * k, 25 * k, 13.6 * k), fill=(238, 236, 230), outline=(190, 184, 174), width=int(.3 * k))
    if what == 'soup':
        d.ellipse((6 * k, 8.4 * k, 24 * k, 13.4 * k), fill=(232, 128, 52), outline=(176, 84, 30), width=int(.4 * k)); d.ellipse((12 * k, 9.6 * k, 16 * k, 11 * k), fill=(250, 214, 160))
    if what == 'fish':
        d.polygon([(23 * k, 9.6 * k), (27.6 * k, 6.4 * k), (27.0 * k, 13.0 * k)], fill=(112, 164, 196), outline=OUT); d.ellipse((5 * k, 6.4 * k, 24 * k, 13 * k), fill=(134, 186, 214), outline=OUT, width=w)
        d.arc((8.6 * k, 6.8 * k, 13 * k, 12.6 * k), 290, 70, fill=OUT, width=int(.4 * k)); d.ellipse((7.4 * k, 8.4 * k, 9.2 * k, 10.2 * k), fill=(255, 255, 255)); d.ellipse((7.8 * k, 8.8 * k, 8.8 * k, 9.8 * k), fill=(20, 20, 20))
        for x in (15, 18, 21):
            d.arc(((x - 1.6) * k, 8.2 * k, (x + 1.4) * k, 11.2 * k), 270, 90, fill=(84, 132, 164), width=int(.35 * k))
    if what == 'cake':
        poly(d, [(7 * k, 10.8 * k), (22 * k, 7.0 * k), (24 * k, 9.0 * k), (24 * k, 12.4 * k), (8 * k, 13.2 * k)], (246, 214, 150), w=w); poly(d, [(7 * k, 10.8 * k), (22 * k, 5.6 * k), (24 * k, 8.0 * k), (9.4 * k, 11.6 * k)], (252, 240, 240), w=int(.4 * k))
        d.ellipse((18.4 * k, 2.6 * k, 21.8 * k, 6.2 * k), fill=(206, 40, 52), outline=OUT, width=int(.4 * k))
    return im


def picture(u, n=0, w=22, h=17):
    """A little painting of ours in a golden frame, never a copy of a real one. n: which of the eight."""
    im, d, s = tile((w + 5) * u, (h + 5) * u); k = u * s; W = lambda *a: [v * k for v in a]
    d.rounded_rectangle(W(.4, .4, w + 4.6, h + 4.6), .8 * k, fill=(206, 160, 78), outline=OUT, width=int(.5 * k)); d.rectangle(W(1.6, 1.6, w + 3.4, h + 3.4), outline=(246, 214, 140), width=int(.4 * k))
    x0, y0, x1, y1 = W(2.5, 2.5, w + 2.5, h + 2.5); c = Image.new('RGB', (int(x1 - x0), int(y1 - y0)), ((236, 206, 148), (150, 196, 214), (232, 150, 120), (246, 236, 214), (120, 156, 130), (248, 214, 96), (206, 180, 214), (232, 226, 218))[n % 8]); q = ImageDraw.Draw(c); a, b = c.size
    Q = lambda pts: [(x * a, y * b) for x, y in pts]; O = (40, 34, 32); f = max(2, int(.018 * a))
    if n % 8 == 0:                                         # a face with both eyes on the same side
        q.polygon(Q([(.0, .0), (.42, .0), (.2, 1), (0, 1)]), fill=(196, 84, 60)); q.polygon(Q([(.34, .1), (.74, .06), (.82, .62), (.56, .96), (.3, .7)]), fill=(250, 232, 206), outline=O, width=f); q.polygon(Q([(.52, .08), (.74, .06), (.82, .62), (.6, .5)]), fill=(96, 140, 190), outline=O, width=f)
        for x, y in ((.42, .32), (.5, .47)):
            q.ellipse((x * a - .07 * a, y * b - .07 * b, x * a + .07 * a, y * b + .07 * b), fill=(255, 255, 255), outline=O, width=f); q.ellipse((x * a - .02 * a, y * b - .035 * b, x * a + .025 * a, y * b + .035 * b), fill=O)
        q.line(Q([(.56, .3), (.66, .58), (.54, .6)]), fill=O, width=f); q.line(Q([(.44, .76), (.62, .72)]), fill=(196, 40, 50), width=f * 2)
    elif n % 8 == 1:                                       # boats
        q.rectangle((0, .62 * b, a, b), fill=(46, 104, 150))
        for x in (.28, .68):
            q.polygon(Q([(x - .14, .7), (x + .14, .7), (x + .09, .8), (x - .09, .8)]), fill=(196, 60, 46), outline=O); q.polygon(Q([(x, .2), (x + .12, .66), (x, .66)]), fill=(255, 255, 250), outline=O)
    elif n % 8 == 2:                                       # a jug and two lemons
        q.rectangle((0, .7 * b, a, b), fill=(250, 236, 210)); q.polygon(Q([(.24, .3), (.44, .3), (.5, .78), (.18, .78)]), fill=(60, 96, 140), outline=O); [q.ellipse((x * a, .62 * b, (x + .17) * a, .82 * b), fill=(250, 210, 60), outline=O, width=f) for x in (.56, .72)]
    elif n % 8 == 3:                                       # leaves cut out of paper
        for x, y, z in ((.24, .4, (206, 60, 50)), (.52, .56, (40, 110, 160)), (.78, .36, (60, 140, 90))):
            q.polygon(Q([(x, y - .3), (x + .09, y - .05), (x + .05, y), (x + .1, y + .2), (x, y + .3), (x - .1, y + .2), (x - .05, y), (x - .09, y - .05)]), fill=z)
    elif n % 8 == 4:                                       # hills and a sun
        q.ellipse((.62 * a, .1 * b, .84 * a, .42 * b), fill=(250, 200, 70)); q.polygon(Q([(0, .7), (.3, .4), (.62, .8), (1, .5), (1, 1), (0, 1)]), fill=(70, 104, 76))
    elif n % 8 == 5:                                       # wires and discs that hang
        q.line(Q([(.5, 0), (.5, .3)]), fill=O, width=f); q.line(Q([(.16, .36), (.84, .26)]), fill=O, width=f)
        for x, y, r, z in ((.16, .56, .1, (206, 50, 44)), (.5, .66, .13, (30, 30, 34)), (.84, .48, .09, (40, 100, 180))):
            q.line(Q([(x, .34 if x < .4 else .3), (x, y)]), fill=O, width=f); q.ellipse(((x - r) * a, y * b - r * a, (x + r) * a, y * b + r * a), fill=z)
    elif n % 8 == 6:                                       # an upside-down dreamer over the roofs
        q.polygon(Q([(0, 1), (0, .74), (.14, .6), (.28, .74), (.42, .6), (.56, .74), (.7, .6), (.84, .74), (1, .6), (1, 1)]), fill=(120, 70, 110)); q.ellipse((.42 * a, .12 * b, .56 * a, .32 * b), fill=(250, 226, 200), outline=O); q.polygon(Q([(.3, .34), (.7, .24), (.74, .4), (.36, .5)]), fill=(60, 90, 170), outline=O)
    else:                                                  # tubes and wheels
        [q.rectangle((x * a, .16 * b, (x + .11) * a, .86 * b), fill=z, outline=O, width=f) for x, z in ((.16, (206, 60, 50)), (.44, (246, 200, 70)), (.72, (50, 110, 170)))]; q.ellipse((.28 * a, .32 * b, .66 * a, .74 * b), outline=O, width=f * 3)
    im.paste(c, (int(x0), int(y0))); d.rectangle((x0, y0, x1, y1), outline=OUT, width=int(.3 * k))
    return im


def owl(u, eyes=1., wing=0):
    """An owl on a shelf. eyes: 0 shut, 1 wide open."""
    im, d, s = tile(26 * u, 32 * u); k = u * s; w = int(.6 * k)
    P = lambda pts: [(x * k, y * k) for x, y in pts]
    for a, b, c in (((4.6, 9.4), (4.0, 1.0), (11, 5)), ((21.4, 9.4), (22, 1.0), (15, 5))):
        poly(d, P([a, b, c]), (150, 98, 56), w=w)
    d.ellipse((3 * k, 4 * k, 23 * k, 30.4 * k), fill=(172, 116, 68), outline=OUT, width=w)
    d.ellipse((7 * k, 15 * k, 19 * k, 29.4 * k), fill=(238, 212, 168))
    for y in (18.4, 21.8, 25.2):
        for x in (10, 13, 16):
            d.arc(((x - 1.6) * k, (y - 1.8) * k, (x + 1.6) * k, (y + 1.0) * k), 10, 170, fill=(172, 116, 68), width=int(.55 * k))
    for sg in (-1, 1):
        d.polygon(P(smooth([(13 + sg * 9.6, 13), (13 + sg * 11.6, 20 - wing), (13 + sg * 7.0, 27 - wing)], closed=True)), fill=(126, 80, 46))
        x = 13 + sg * 4.9
        d.ellipse(((x - 4.9) * k, 6.4 * k, (x + 4.9) * k, 16.2 * k), fill=(246, 226, 188), outline=OUT, width=int(.5 * k))
        if eyes > .12:
            d.ellipse(((x - 3.5) * k, (11.3 - 3.5 * eyes) * k, (x + 3.5) * k, (11.3 + 3.5 * eyes) * k), fill=(252, 190, 40), outline=OUT, width=int(.4 * k)); r = 1.8 * min(1, eyes * 1.2)
            d.ellipse(((x - r) * k, (11.3 - r) * k, (x + r) * k, (11.3 + r) * k), fill=(26, 22, 20)); d.ellipse(((x + .2) * k, (10.2) * k, (x + 1.3) * k, (11.3) * k), fill=(255, 255, 255))
        else:
            d.arc(((x - 3.2) * k, 8.6 * k, (x + 3.2) * k, 13.6 * k), 15, 165, fill=OUT, width=int(.7 * k))
        d.line(P([(13 + sg * 3, 30), (13 + sg * 3, 31.6)]), fill=(222, 140, 50), width=int(1.4 * k))
    d.polygon(P([(11.4, 13.4), (14.6, 13.4), (13, 17)]), fill=(232, 146, 46)); d.line(P([(11.4, 13.4), (14.6, 13.4), (13, 17), (11.4, 13.4)]), fill=OUT, width=int(.35 * k))
    return im


def note(u, words, colour=(150, 184, 150)):
    """A banknote of long ago, not a copy of any: an oval, a border, the figure."""
    im, d, s = tile(46 * u, 24 * u); k = u * s; dark = tuple(int(v * .42) for v in colour)
    d.rounded_rectangle((.6 * k, .6 * k, 45.4 * k, 23.4 * k), .8 * k, fill=tuple(min(255, v + 62) for v in colour), outline=OUT, width=int(.5 * k)); d.rectangle((2.6 * k, 2.6 * k, 43.4 * k, 21.4 * k), outline=dark, width=int(.45 * k))
    for i in range(9):
        d.arc(((3 + i * 1.7) * k, 4 * k, (21 + i * 1.7) * k, 20 * k), 0, 360, fill=colour, width=int(.22 * k))
    d.ellipse((30.4 * k, 4.4 * k, 41.6 * k, 19.6 * k), fill=(250, 246, 232), outline=dark, width=int(.45 * k)); d.ellipse((33.8 * k, 6.6 * k, 38.2 * k, 11.8 * k), fill=dark); d.pieslice((31.8 * k, 12.2 * k, 40.2 * k, 23.0 * k), 180, 360, fill=dark)
    f = ImageFont.truetype(str(HERE / 'fonts' / PRINT), int(7.6 * k)); d.text((16.6 * k, 10.8 * k), words, font=f, fill=dark, anchor='mm'); f = ImageFont.truetype(str(HERE / 'fonts' / ITAL), int(3.0 * k)); d.text((16.6 * k, 17.4 * k), 'lire', font=f, fill=dark, anchor='mm')
    return im


GRANNIES = {        # skin, hair, dress, apron, scarf or None
    'Italy': ((250, 220, 194), (214, 214, 220), (150, 34, 48), (252, 250, 244), None),
    'Japan': ((248, 222, 190), (120, 120, 130), (64, 88, 150), (250, 246, 236), None),
    'Argentina': ((236, 196, 158), (186, 182, 186), (92, 160, 204), (252, 250, 244), None),
    'Syria': ((232, 194, 154), (90, 80, 80), (60, 110, 84), (252, 248, 236), (196, 172, 214)),
    'Brazil': ((150, 98, 66), (200, 196, 196), (250, 196, 60), (252, 250, 244), None),
}


def granny(u, land='Italy', spoon=0, blink=False):
    """A grandmother at work: bun, glasses, apron, a wooden spoon that goes up and down (0 to 1). land: one of GRANNIES."""
    skin, hair, dress, apron, scarf = GRANNIES[land]
    im, d, s = tile(56 * u, 60 * u); k = u * s; w = int(.62 * k)
    P = lambda pts: [(x * k, y * k) for x, y in pts]
    if not scarf:
        d.ellipse((22 * k, .8 * k, 34 * k, 11 * k), fill=hair, outline=OUT, width=w)                 # the bun
    body = smooth([(18, 30), (38, 30), (45, 44), (47, 60), (9, 60), (11, 44)], closed=True, n=2)
    d.polygon(P(body), fill=dress); d.line(P(body), fill=OUT, width=w, joint='curve')
    ap = smooth([(21, 36), (35, 36), (39, 47), (40, 60), (16, 60), (17, 47)], closed=True, n=2); d.polygon(P(ap), fill=apron); d.line(P(ap), fill=OUT, width=int(.42 * k), joint='curve')
    for sg in (-1, 1):
        d.line(P([(28 + sg * 7, 36), (28 + sg * 5, 30)]), fill=apron, width=int(1.7 * k))
    d.ellipse((14.6 * k, 7 * k, 41.4 * k, 33 * k), fill=scarf or hair, outline=OUT, width=w)          # hair or scarf round the face
    if scarf:
        d.polygon(P(smooth([(15.4, 22), (40.6, 22), (38, 33), (28, 39), (18, 33)], closed=True, n=2)), fill=scarf); d.line(P(smooth([(15.4, 22), (18, 33), (28, 39), (38, 33), (40.6, 22)], n=2)), fill=OUT, width=int(.5 * k), joint='curve')
    d.ellipse((17.4 * k, 10.6 * k, 38.6 * k, 33.4 * k), fill=skin, outline=OUT, width=int(.5 * k))
    if not scarf:
        d.pieslice((17.0 * k, 8.4 * k, 39.0 * k, 25 * k), 188, 352, fill=hair); d.line(P(smooth([(17.6, 18.6), (22, 13.6), (28, 12.4), (34, 13.6), (38.4, 18.6)], n=2)), fill=OUT, width=int(.4 * k), joint='curve')
        d.polygon(P(smooth([(18.2, 17.6), (28, 11.6), (37.8, 17.6), (36, 17.8), (28, 14.6), (20, 17.8)], closed=True, n=2)), fill=hair)
    for sg in (-1, 1):
        x = 28 + sg * 4.9
        d.ellipse(((x - 1.9) * k, 25.0 * k, (x + 1.9) * k, 28.2 * k), fill=(238, 150, 140) if sum(skin) > 420 else (186, 96, 80))
        if blink:
            d.arc(((x - 1.7) * k, 19.6 * k, (x + 1.7) * k, 23.0 * k), 200, 340, fill=OUT, width=int(.55 * k))
        else:
            d.ellipse(((x - 1.1) * k, 20.0 * k, (x + 1.1) * k, 22.8 * k), fill=(34, 26, 24)); d.ellipse(((x + .1) * k, 20.3 * k, (x + .8) * k, 21.0 * k), fill=(255, 255, 255))
        d.ellipse(((x - 3.6) * k, 17.8 * k, (x + 3.6) * k, 25.0 * k), outline=(96, 70, 60), width=int(.55 * k))
    d.line(P([(26.7, 21.2), (29.3, 21.2)]), fill=(96, 70, 60), width=int(.55 * k))
    d.arc((26.6 * k, 23.6 * k, 29.4 * k, 26.6 * k), 20, 160, fill=OUT, width=int(.45 * k)); d.arc((23.4 * k, 24.6 * k, 32.6 * k, 31.2 * k), 25, 155, fill=(176, 50, 56), width=int(.8 * k))
    y = 40 - 9 * spoon                                                                               # the arm and the spoon
    d.line(P([(41, 38), (47.4, y + 5)]), fill=OUT, width=int(5.6 * k)); d.line(P([(41, 38), (47.4, y + 5)]), fill=dress, width=int(4.4 * k))
    d.line(P([(48, y + 9), (49.4, y - 13)]), fill=OUT, width=int(2.1 * k)); d.line(P([(48, y + 9), (49.4, y - 13)]), fill=(206, 150, 92), width=int(1.3 * k))
    d.ellipse((46.4 * k, (y - 20) * k, 52.8 * k, (y - 10.6) * k), fill=(206, 150, 92), outline=OUT, width=int(.45 * k)); d.ellipse((45.4 * k, (y + 2.4) * k, 50.8 * k, (y + 7.6) * k), fill=skin, outline=OUT, width=int(.45 * k))
    d.line(P([(15, 38), (10.4, 47)]), fill=OUT, width=int(5.6 * k)); d.line(P([(15, 38), (10.4, 47)]), fill=dress, width=int(4.4 * k)); d.ellipse((7.4 * k, 45 * k, 12.8 * k, 50.2 * k), fill=skin, outline=OUT, width=int(.45 * k))
    return im


def mask(u, mood, t=0):
    """A theatre mask that lives: 'cry' (a tear runs down), 'laugh' (the mouth goes up and down), 'shout'."""
    im, d, s = tile(34 * u, 38 * u); k = u * s; w = int(.65 * k)
    P = lambda pts: [(x * k, y * k) for x, y in pts]
    C, F = {'cry': ((206, 222, 240), (150, 178, 210)), 'laugh': ((255, 226, 138), (240, 186, 78)), 'shout': ((248, 190, 170), (226, 132, 108))}[mood]
    d.polygon(P(smooth([(4, 6), (17, 3), (30, 6), (30.6, 20), (25, 32), (17, 36), (9, 32), (3.4, 20)], closed=True, n=3)), fill=C); d.line(P(smooth([(4, 6), (17, 3), (30, 6), (30.6, 20), (25, 32), (17, 36), (9, 32), (3.4, 20)], closed=True, n=3)), fill=OUT, width=w, joint='curve')
    for sg in (-1, 1):
        x = 17 + sg * 6.3
        d.ellipse(((x - 2.6) * k, 20.6 * k, (x + 2.6) * k, 24 * k), fill=F)
        if mood == 'cry':
            d.arc(((x - 3.4) * k, 11.6 * k, (x + 3.4) * k, 18.4 * k), 20, 160, fill=OUT, width=int(1.0 * k)); d.line(P([(x - sg * 3, 8.4), (x + sg * 3.2, 10.8)]), fill=OUT, width=int(.9 * k))
            q = (t * .9 + (.45 if sg > 0 else 0)) % 1; y = 19 + 11 * q
            d.polygon(P(smooth([(x, y - 2.8), (x + 1.7, y + .8), (x, y + 2.4), (x - 1.7, y + .8)], closed=True, n=2)), fill=(74, 142, 214))
        elif mood == 'laugh':
            d.arc(((x - 3.2) * k, 12.4 * k, (x + 3.2) * k, 19.6 * k), 200, 340, fill=OUT, width=int(1.0 * k)); d.arc(((x - 3.6) * k, 6.8 * k, (x + 3.6) * k, 13 * k), 205, 335, fill=OUT, width=int(.8 * k))
        else:
            d.ellipse(((x - 2.3) * k, 11.8 * k, (x + 2.3) * k, 17.4 * k), fill=OUT); d.ellipse(((x - .3) * k, 12.6 * k, (x + 1.2) * k, 14.1 * k), fill=(255, 255, 255)); d.line(P([(x - 3.2, 9.8 - sg * .8), (x + 3.2, 9.8 + sg * .8)]), fill=OUT, width=int(.9 * k))
    b = abs(math.sin(t * 9))
    if mood == 'cry':
        d.arc((11.4 * k, 25.4 * k, 22.6 * k, 33.4 * k), 200, 340, fill=OUT, width=int(1.1 * k))
    elif mood == 'laugh':
        d.chord((9.4 * k, (20.6 - 2 * b) * k, 24.6 * k, (31.4 + 2 * b) * k), 0, 180, fill=(150, 34, 44), outline=OUT, width=int(.7 * k)); d.rectangle((11.4 * k, 26.2 * k, 22.6 * k, 27.8 * k), fill=(255, 255, 255))
    else:
        d.ellipse((12.6 * k, (24.6 - .8 * b) * k, 21.4 * k, (31.8 + .8 * b) * k), fill=(150, 34, 44), outline=OUT, width=int(.7 * k))
    return im


def clap(u, skin, sleeve, open_):
    """Two hands that clap. open_: 0 together, 1 apart."""
    im, d, s = tile(26 * u, 26 * u); k = u * s; w = int(.5 * k)
    for sg in (-1, 1):
        im2, d2, _ = tile(26 * u, 26 * u); x = 13 + sg * (2.0 + 3.6 * open_)
        d2.rounded_rectangle(((x - 2.6) * k, 17 * k, (x + 2.6) * k, 26 * k), 1 * k, fill=sleeve, outline=OUT, width=w)
        d2.rounded_rectangle(((x - 2.3) * k, 5.4 * k, (x + 2.3) * k, 18.4 * k), 2.2 * k, fill=skin, outline=OUT, width=w)
        d2.line((x * k, 6.6 * k, x * k, 11 * k), fill=OUT, width=int(.28 * k)); d2.ellipse(((x + sg * 1.3 - 1.4) * k, 11.4 * k, (x + sg * 1.3 + 1.4) * k, 17 * k), fill=skin, outline=OUT, width=int(.36 * k))
        im.alpha_composite(im2.rotate(-sg * (8 + 10 * open_), center=(13 * k, 26 * k), resample=Image.BICUBIC))
    if open_ < .3:
        d = ImageDraw.Draw(im)
        for a in (-52, -90, -128):
            c, z = math.cos(math.radians(a)), math.sin(math.radians(a)); d.line(((13 + 9.6 * c) * k, (12 + 9.6 * z) * k, (13 + 11.8 * c) * k, (12 + 11.8 * z) * k), fill=(196, 44, 40), width=int(.7 * k))
    return im


GUESTS = [((250, 216, 188), (58, 40, 30), (60, 92, 150), 'short'), ((150, 98, 66), (30, 22, 20), (236, 180, 60), 'curly'), ((232, 194, 154), (24, 22, 26), (60, 122, 90), 'long'),
          ((248, 222, 196), (196, 120, 52), (150, 60, 90), 'bun'), ((196, 140, 100), (40, 28, 24), (222, 104, 66), 'short'), ((250, 214, 190), (212, 208, 204), (92, 80, 140), 'bald')]


def guest(u, n=0, mood='flat', look=0, blink=False):
    """Somebody in a seat, from the front: head and shoulders. n: 0 to 5. mood: 'flat', 'smile', 'open' (laughs), 'worry'. look: -1 left, 1 right."""
    skin, hair, top, cut = GUESTS[n % len(GUESTS)]
    im, d, s = tile(32 * u, 34 * u); k = u * s; w = int(.55 * k)
    P = lambda pts: [(x * k, y * k) for x, y in pts]
    if cut == 'long':
        d.rounded_rectangle((6.6 * k, 5 * k, 25.4 * k, 26 * k), 8 * k, fill=hair, outline=OUT, width=w)
    if cut == 'bun':
        d.ellipse((12 * k, .6 * k, 20 * k, 8 * k), fill=hair, outline=OUT, width=w)
    if cut == 'curly':
        for a in range(0, 360, 30):
            x, y = 16 + 8.6 * math.cos(math.radians(a)), 12.4 + 8.4 * math.sin(math.radians(a))
            if y < 17:
                d.ellipse(((x - 3.6) * k, (y - 3.6) * k, (x + 3.6) * k, (y + 3.6) * k), fill=hair, outline=OUT, width=int(.4 * k))
    sh = smooth([(2.6, 34), (4, 27.6), (11, 24.4), (21, 24.4), (28, 27.6), (29.4, 34)], n=2)
    d.polygon(P(sh), fill=top); d.line(P(sh), fill=OUT, width=w, joint='curve')
    d.rectangle((13.2 * k, 21 * k, 18.8 * k, 26 * k), fill=skin); d.line(P([(13.2, 22), (13.2, 25.2), (16, 26.6), (18.8, 25.2), (18.8, 22)]), fill=OUT, width=int(.4 * k), joint='curve')
    d.ellipse((7.6 * k, 4.4 * k, 24.4 * k, 23.8 * k), fill=skin, outline=OUT, width=w)
    if cut in ('short', 'long', 'bun', 'curly'):
        d.pieslice((7.4 * k, 3.6 * k, 24.6 * k, 19.4 * k), 186, 354, fill=hair); d.polygon(P(smooth([(8.2, 11.6), (12.4, 8.6), (19, 9.6), (23.8, 11.6), (22, 6), (16, 4), (10, 6)], closed=True, n=2)), fill=hair)
        d.arc((7.6 * k, 4.4 * k, 24.4 * k, 23.8 * k), 186, 354, fill=OUT, width=w)
    else:
        d.arc((7.2 * k, 8 * k, 13 * k, 18 * k), 120, 240, fill=hair, width=int(1.6 * k)); d.arc((19 * k, 8 * k, 24.8 * k, 18 * k), 300, 60, fill=hair, width=int(1.6 * k))
    for sg in (-1, 1):
        x = 16 + sg * 3.7 + look * .8
        if blink or mood == 'open':
            d.arc(((x - 1.5) * k, 13.0 * k, (x + 1.5) * k, 16.2 * k), 200, 340, fill=OUT, width=int(.55 * k))
        else:
            d.ellipse(((x - .95) * k, 13.1 * k, (x + .95) * k, 15.7 * k), fill=(34, 26, 24)); d.ellipse(((x + .05) * k, 13.4 * k, (x + .7) * k, 14.1 * k), fill=(255, 255, 255))
        lift = {'worry': -sg * .7, 'open': 0, 'smile': 0, 'flat': 0}[mood]
        d.line(P([(x - 1.7, 11.5 + lift), (x + 1.7, 11.5 - lift)]), fill=OUT, width=int(.55 * k))
    m = 16 + look * .8
    if mood == 'flat':
        d.line(P([(m - 2.1, 19.4), (m + 2.1, 19.4)]), fill=OUT, width=int(.6 * k))
    elif mood == 'worry':
        d.arc(((m - 2.4) * k, 18.6 * k, (m + 2.4) * k, 22 * k), 200, 340, fill=OUT, width=int(.6 * k))
    elif mood == 'smile':
        d.arc(((m - 3.2) * k, 15.8 * k, (m + 3.2) * k, 20.8 * k), 25, 155, fill=(150, 44, 44), width=int(.75 * k))
    else:
        d.chord(((m - 3.2) * k, 15.6 * k, (m + 3.2) * k, 22 * k), 0, 180, fill=(150, 34, 44), outline=OUT, width=int(.4 * k))
    return im


def bicycle(u, t=0, ink=(214, 74, 50)):
    """A bicycle, its wheels turning with t."""
    im, d, s = tile(44 * u, 28 * u); k = u * s; w = int(.95 * k)
    P = lambda pts: [(x * k, y * k) for x, y in pts]
    for cx in (10, 34):
        d.ellipse(((cx - 8) * k, 10 * k, (cx + 8) * k, 26 * k), outline=OUT, width=int(1.0 * k))
        for a in range(0, 180, 36):
            c, z = math.cos(math.radians(a) + t * 7), math.sin(math.radians(a) + t * 7); d.line(P([(cx - 7.4 * c, 18 - 7.4 * z), (cx + 7.4 * c, 18 + 7.4 * z)]), fill=(120, 112, 104), width=int(.26 * k))
        d.ellipse(((cx - 1) * k, 17 * k, (cx + 1) * k, 19 * k), fill=OUT)
    for q in ([(10, 18), (17, 8), (29.6, 8), (21, 18), (10, 18)], [(21, 18), (17, 6.4)], [(34, 18), (29, 5)]):
        d.line(P(q), fill=ink, width=int(1.25 * k), joint='curve')
    d.line(P([(14.2, 6), (19.8, 6)]), fill=OUT, width=int(1.8 * k)); d.line(P([(29, 5), (32.6, 3.6)]), fill=OUT, width=w); d.line(P([(29, 5), (26.4, 4)]), fill=OUT, width=w)
    d.ellipse((19.2 * k, 16.2 * k, 22.8 * k, 19.8 * k), fill=OUT)
    return im


def necktie(u, c1=(232, 176, 44), c2=(46, 92, 168)):
    im, d, s = tile(16 * u, 30 * u); k = u * s; w = int(.5 * k)
    P = lambda pts: [(x * k, y * k) for x, y in pts]
    body = [(6, 6.4), (10, 6.4), (12.6, 23), (8, 28.6), (3.4, 23)]
    d.polygon(P(body), fill=c1)
    for y in range(4, 30, 5):
        d.line(P([(2, y + 4), (14, y)]), fill=c2, width=int(1.7 * k))
    keep = Image.new('L', im.size, 0); ImageDraw.Draw(keep).polygon(P(body), fill=255); im.putalpha(keep); d = ImageDraw.Draw(im)
    d.line(P(body + [body[0]]), fill=OUT, width=w, joint='curve')
    knot = [(5, 1.6), (11, 1.6), (10, 6.6), (6, 6.6)]; d.polygon(P(knot), fill=c1); d.line(P(knot + [knot[0]]), fill=OUT, width=w, joint='curve')
    return im


def cup(u, t=0, colour=(214, 74, 50), steam=True):
    """A cup of coffee on its saucer, with steam that moves with t."""
    im, d, s = tile(28 * u, 28 * u); k = u * s; w = int(.6 * k)
    P = lambda pts: [(x * k, y * k) for x, y in pts]
    d.ellipse((2.6 * k, 21.6 * k, 23.4 * k, 27 * k), fill=(255, 253, 248), outline=OUT, width=w)
    d.arc((18.6 * k, 12.6 * k, 26 * k, 21 * k), 250, 110, fill=OUT, width=int(2.3 * k)); d.arc((19.2 * k, 13.2 * k, 25.4 * k, 20.4 * k), 250, 110, fill=colour, width=int(1.1 * k))
    b = smooth([(4.4, 12), (21.6, 12), (20.4, 20), (16.6, 24), (9.4, 24), (5.6, 20)], closed=True, n=2); d.polygon(P(b), fill=colour); d.line(P(b), fill=OUT, width=w, joint='curve')
    d.ellipse((4.4 * k, 9.8 * k, 21.6 * k, 14.4 * k), fill=(255, 253, 248), outline=OUT, width=w); d.ellipse((6 * k, 10.7 * k, 20 * k, 13.8 * k), fill=(110, 66, 38))
    if steam:
        for i, x in enumerate((9, 13, 17)):
            d.line(P(smooth([(x + 1.1 * math.sin(t * 3 + i + j * 1.6), 8.6 - j * 1.9) for j in range(5)], n=3)), fill=(120, 104, 96, 150), width=int(.7 * k), joint='curve')
    return im


def hotdog(u, squeeze=1.):
    """A hot dog with its line of mustard (squeeze: how much of it is there, 0 to 1)."""
    im, d, s = tile(44 * u, 22 * u); k = u * s; w = int(.6 * k)
    P = lambda pts: [(x * k, y * k) for x, y in pts]
    d.rounded_rectangle((3 * k, 4 * k, 41 * k, 15 * k), 5.5 * k, fill=(232, 178, 104), outline=OUT, width=w)
    d.rounded_rectangle((.8 * k, 6.6 * k, 43.2 * k, 14.6 * k), 4 * k, fill=(196, 74, 48), outline=OUT, width=w)
    d.line(P([(5, 8.6), (39, 8.6)]), fill=(226, 116, 84), width=int(.9 * k))
    pts = smooth([(5 + i * 2.6, 10.6 + (1.5 if i % 2 else -1.5)) for i in range(14)], n=3); d.line(P(pts[:max(2, int(len(pts) * squeeze))]), fill=(250, 206, 52), width=int(1.6 * k), joint='curve')
    b = smooth([(3, 13), (22, 12.2), (41, 13), (39, 19.6), (22, 21), (5, 19.6)], closed=True, n=3); d.polygon(P(b), fill=(240, 192, 122)); d.line(P(b), fill=OUT, width=w, joint='curve'); d.arc((8 * k, 13 * k, 36 * k, 20 * k), 30, 150, fill=(206, 150, 84), width=int(.6 * k))
    return im


def cloche(u):
    """The silver dome that covers a fine dish."""
    im, d, s = tile(56 * u, 36 * u); k = u * s; w = int(.7 * k)
    d.ellipse((25 * k, .8 * k, 31 * k, 6.6 * k), fill=(226, 230, 236), outline=OUT, width=w)
    d.pieslice((3 * k, 5.4 * k, 53 * k, 60 * k), 180, 360, fill=(204, 210, 218), outline=OUT, width=w)
    d.pieslice((8 * k, 10 * k, 30 * k, 56 * k), 184, 262, fill=(238, 241, 246)); d.pieslice((13 * k, 16 * k, 34 * k, 52 * k), 180, 266, fill=(204, 210, 218))
    d.rounded_rectangle((1 * k, 31.4 * k, 55 * k, 35.4 * k), 1.8 * k, fill=(226, 230, 236), outline=OUT, width=w)
    return im.crop((0, 0, int(56 * k), int(36 * k)))


def cart(u, t=0):
    """A street cart with its striped umbrella."""
    im, d, s = tile(60 * u, 62 * u); k = u * s; w = int(.65 * k)
    P = lambda pts: [(x * k, y * k) for x, y in pts]
    d.line(P([(30, 8), (30, 40)]), fill=OUT, width=int(1.5 * k))
    for i in range(6):
        a, b = 4 + i * 52 / 6, 4 + (i + 1) * 52 / 6; q = [(30, 3), (a, 19), (b, 19)]
        d.polygon(P(q), fill=(214, 62, 46) if i % 2 == 0 else (252, 214, 84)); d.pieslice((a * k, 16.6 * k, b * k, 21.6 * k), 0, 180, fill=(214, 62, 46) if i % 2 == 0 else (252, 214, 84), outline=OUT, width=int(.4 * k)); d.line(P([(30, 3), (a, 19)]), fill=OUT, width=int(.4 * k))
    d.line(P([(4, 19), (30, 3), (56, 19)]), fill=OUT, width=w, joint='curve')
    d.rounded_rectangle((7 * k, 34 * k, 53 * k, 52 * k), 1.6 * k, fill=(236, 240, 244), outline=OUT, width=w); d.rectangle((7.4 * k, 38 * k, 52.6 * k, 41 * k), fill=(214, 62, 46))
    for cx in (16, 44):
        d.ellipse(((cx - 6) * k, 48 * k, (cx + 6) * k, 60 * k), fill=(70, 62, 60), outline=OUT, width=w); d.ellipse(((cx - 2) * k, 52 * k, (cx + 2) * k, 56 * k), fill=(236, 240, 244))
    for i, x in enumerate((14, 20)):
        d.line(P(smooth([(x + 1.1 * math.sin(t * 3 + i + j * 1.5), 32 - j * 2) for j in range(5)], n=3)), fill=(120, 104, 96, 150), width=int(.8 * k), joint='curve')
    return im


def waiter(u, step=0, arms=0):
    """A manager in a suit who runs, from the side. step: 0 to 1 of a stride; arms: 1 holds something up."""
    im, d, s = tile(34 * u, 50 * u); k = u * s; w = int(.6 * k)
    P = lambda pts: [(x * k, y * k) for x, y in pts]
    a = math.sin(step * 2 * math.pi)
    for sg, dark in ((-1, (34, 38, 56)), (1, (52, 58, 84))):
        q = sg * a; hip, knee, foot = (17, 31), (17 + 5 * q + 2, 38), (17 + 9 * q - (3 if q < 0 else -1), 45.4 - (4 if q < -.2 else 0))
        d.line(P([hip, knee, foot]), fill=OUT, width=int(5 * k), joint='curve'); d.line(P([hip, knee, foot]), fill=dark, width=int(3.8 * k), joint='curve'); d.ellipse(((foot[0] - 1.6) * k, (foot[1] - 1.4) * k, (foot[0] + 4.4) * k, (foot[1] + 2) * k), fill=(28, 24, 24))
    d.line(P([(17, 19), (17 - 5 * a - 2, 25), (17 - 7 * a, 29)]), fill=OUT, width=int(4.2 * k), joint='curve'); d.line(P([(17, 19), (17 - 5 * a - 2, 25), (17 - 7 * a, 29)]), fill=(34, 38, 56), width=int(3.2 * k), joint='curve')
    b = smooth([(13, 16.6), (21, 16.6), (22.4, 25), (21, 33), (13, 33), (11.8, 25)], closed=True, n=2); d.polygon(P(b), fill=(52, 58, 84)); d.line(P(b), fill=OUT, width=w, joint='curve'); d.polygon(P([(18.6, 16.8), (21.4, 16.8), (21.2, 24)]), fill=(255, 255, 255))
    d.ellipse((11.6 * k, 2.6 * k, 24.4 * k, 17 * k), fill=(250, 216, 188), outline=OUT, width=w); d.pieslice((11.2 * k, 1.8 * k, 24.4 * k, 14 * k), 170, 330, fill=(70, 44, 30)); d.ellipse((20.2 * k, 8.4 * k, 21.8 * k, 10.8 * k), fill=(34, 26, 24)); d.arc((17.6 * k, 10 * k, 23.6 * k, 14.6 * k), 20, 120, fill=(150, 44, 44), width=int(.7 * k))
    e = [(17.6, 19.4), (24, 20), (28.6, 15)] if arms else [(17.6, 19.4), (17 + 5 * a + 3, 25), (17 + 8 * a + 5, 22)]
    d.line(P(e), fill=OUT, width=int(4.2 * k), joint='curve'); d.line(P(e), fill=(66, 72, 104), width=int(3.2 * k), joint='curve'); d.ellipse(((e[-1][0] - 1.8) * k, (e[-1][1] - 1.8) * k, (e[-1][0] + 1.8) * k, (e[-1][1] + 1.8) * k), fill=(250, 216, 188), outline=OUT, width=int(.4 * k))
    return im


def label(u, words, colour=(252, 214, 84), ink=OUT, w=None):
    """A little tag with a word or a price."""
    w = w or 7 + 5.4 * len(words)
    im, d, s = tile((w + 1.2) * u, 14 * u); k = u * s
    d.rounded_rectangle((.6 * k, .6 * k, (w + .6) * k, 13.4 * k), 2 * k, fill=colour, outline=OUT, width=int(.6 * k))
    d.text(((w / 2 + .6) * k, 6.9 * k), words, font=ImageFont.truetype(str(HERE / 'fonts' / PRINT), int(8.4 * k)), fill=ink, anchor='mm')
    return im


def sofa(u, colour=(232, 176, 44)):
    im, d, s = tile(40 * u, 24 * u); k = u * s; w = int(.6 * k); dark = tuple(int(v * .86) for v in colour)
    for x in (6.6, 31):
        d.rounded_rectangle((x * k, 20 * k, (x + 2.4) * k, 23.6 * k), .6 * k, fill=(120, 80, 48), outline=OUT, width=int(.4 * k))
    d.rounded_rectangle((4 * k, 2 * k, 36 * k, 18 * k), 4 * k, fill=colour, outline=OUT, width=w)
    d.line((20 * k, 2.6 * k, 20 * k, 12 * k), fill=OUT, width=int(.35 * k))
    for x in (7.4, 20):
        d.rounded_rectangle((x * k, 11 * k, (x + 12.6) * k, 17.4 * k), 1.8 * k, fill=tuple(min(255, v + 14) for v in colour), outline=OUT, width=int(.45 * k))
    d.rounded_rectangle((3 * k, 16.4 * k, 37 * k, 21.4 * k), 1.4 * k, fill=dark, outline=OUT, width=w)
    for x in (.8, 32.2):
        d.rounded_rectangle((x * k, 8 * k, (x + 7) * k, 21.4 * k), 3 * k, fill=colour, outline=OUT, width=w)
    return im


def meatball(u):
    im, d, s = tile(12 * u, 12 * u); k = u * s
    d.ellipse((.8 * k, .8 * k, 11.2 * k, 11.2 * k), fill=(150, 88, 52), outline=OUT, width=int(.55 * k)); d.ellipse((3 * k, 2.4 * k, 6.4 * k, 4.8 * k), fill=(196, 130, 84))
    for x, y in ((7.6, 4.4), (4.2, 7.4), (8, 8), (6, 6.2)):
        d.ellipse(((x - .45) * k, (y - .45) * k, (x + .45) * k, (y + .45) * k), fill=(110, 60, 34))
    return im


def bed(u, colour=(118, 164, 206)):
    """A bed from above."""
    im, d, s = tile(18 * u, 24 * u); k = u * s; w = int(.5 * k)
    d.rounded_rectangle((.8 * k, .8 * k, 17.2 * k, 23.2 * k), 1.4 * k, fill=(255, 253, 248), outline=OUT, width=w); d.rounded_rectangle((.8 * k, 9 * k, 17.2 * k, 23.2 * k), 1.4 * k, fill=colour, outline=OUT, width=w)
    for x in (2.4, 9.6):
        d.rounded_rectangle((x * k, 2.6 * k, (x + 6) * k, 6.8 * k), 1.2 * k, fill=(238, 234, 226), outline=OUT, width=int(.4 * k))
    d.rectangle((1.2 * k, 9.4 * k, 16.8 * k, 11.4 * k), fill=(255, 253, 248)); d.line((.9 * k, 11.6 * k, 17.1 * k, 11.6 * k), fill=OUT, width=int(.35 * k))
    return im


def cookie(u, turn=0, bite=False, raw=False):
    """A chocolate chip cookie; raw: pale and soft."""
    im, d, s = tile(30 * u, 30 * u); k = u * s
    edge = [(15 + (13 + .5 * math.sin(a * 7)) * math.cos(a), 15 + (13 + .5 * math.sin(a * 5 + 1)) * math.sin(a)) for a in [i * math.pi / 30 for i in range(60)]]
    P = [(x * k, y * k) for x, y in edge]
    d.polygon(P, fill=(240, 214, 170) if raw else (214, 152, 86)); d.line(P + [P[0]], fill=OUT, width=int(.6 * k), joint='curve')
    d.ellipse((5 * k, 5 * k, 25 * k, 25 * k), fill=(246, 224, 184) if raw else (226, 168, 102))
    r = random.Random(5)
    for x, y, z in ((9, 9, 2), (17, 7.4, 1.7), (22, 12, 2.1), (13, 14.6, 2.2), (20, 19.4, 2), (8.6, 19, 1.9), (14.6, 22.6, 1.7), (24.4, 18, 1.3), (6, 13.6, 1.3)):
        q = [((x + z * math.cos(a) * r.uniform(.85, 1.15)) * k, (y + z * math.sin(a) * r.uniform(.8, 1.1)) * k) for a in [i * math.pi / 4 for i in range(8)]]
        d.polygon(q, fill=(76, 44, 30)); d.ellipse(((x - .5 * z) * k, (y - .6 * z) * k, (x) * k, (y - .2 * z) * k), fill=(130, 84, 60))
    if bite:
        for x, y in ((27, 5), (29, 10), (23, 2)):
            d.ellipse(((x - 4) * k, (y - 4) * k, (x + 4) * k, (y + 4) * k), fill=(0, 0, 0, 0))
    return im.rotate(turn, resample=Image.BICUBIC) if turn else im


def porthole(u, t=0, r=27):
    """A round window of the station: the black of space, some stars, the Earth that goes by."""
    im, d, s = tile(2 * r * u + 8 * u, 2 * r * u + 8 * u); k = u * s; c = r + 4
    d.ellipse((.6 * k, .6 * k, (2 * c - .6) * k, (2 * c - .6) * k), fill=(196, 202, 210), outline=OUT, width=int(.6 * k))
    for a in range(0, 360, 30):
        x, y = c + (r + 2) * math.cos(math.radians(a)), c + (r + 2) * math.sin(math.radians(a)); d.ellipse(((x - .8) * k, (y - .8) * k, (x + .8) * k, (y + .8) * k), fill=(120, 126, 136))
    sky = Image.new('RGBA', im.size, (14, 18, 38, 255)); q = ImageDraw.Draw(sky); g = random.Random(3)
    for _ in range(46):
        x, y, z = g.uniform(4, 2 * c - 4), g.uniform(4, 2 * c - 4), g.uniform(.15, .42); q.ellipse(((x - z) * k, (y - z) * k, (x + z) * k, (y + z) * k), fill=(255, 255, 255))
    ex, ey, er = c, c + r * 1.62, r * 1.5
    q.ellipse(((ex - er - 1.2) * k, (ey - er - 1.2) * k, (ex + er + 1.2) * k, (ey + er + 1.2) * k), fill=(120, 190, 240)); q.ellipse(((ex - er) * k, (ey - er) * k, (ex + er) * k, (ey + er) * k), fill=(44, 116, 196))
    for i, (a, b, z) in enumerate(((-2.0, .82, 9), (-1.35, .88, 7), (-.8, .8, 10), (-2.6, .86, 8), (-1.7, .66, 11))):
        a += t * .06; x, y = ex + er * b * math.cos(a), ey + er * b * math.sin(a)
        land = smooth([(x + z * f * math.cos(h), y + z * .55 * f * math.sin(h)) for h, f in zip([j * math.pi / 4 for j in range(8)], (1, .7, 1.1, .8, 1, .75, 1.05, .9))], closed=True, n=2); q.polygon([(p * k, o * k) for p, o in land], fill=(86, 158, 92))
    for a, b, z in ((-1.9, .94, 8), (-1.1, .72, 10), (-.6, .93, 7), (-2.3, .7, 9)):
        a += t * .09; x, y = ex + er * b * math.cos(a), ey + er * b * math.sin(a); q.ellipse(((x - z) * k, (y - z * .16) * k, (x + z) * k, (y + z * .16) * k), fill=(240, 246, 252))
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).ellipse(((c - r) * k, (c - r) * k, (c + r) * k, (c + r) * k), fill=255); im.paste(sky, (0, 0), m); d.ellipse(((c - r) * k, (c - r) * k, (c + r) * k, (c + r) * k), outline=OUT, width=int(.6 * k))
    return im


def oven(u, glow=1.):
    """A small round oven with its light on."""
    im, d, s = tile(46 * u, 40 * u); k = u * s; w = int(.6 * k)
    d.rounded_rectangle((1 * k, 1 * k, 45 * k, 39 * k), 4 * k, fill=(214, 220, 228), outline=OUT, width=w); d.ellipse((5 * k, 4 * k, 37 * k, 36 * k), fill=(150, 158, 170), outline=OUT, width=w)
    d.ellipse((8 * k, 7 * k, 34 * k, 33 * k), fill=tuple(int(a + (b - a) * glow) for a, b in zip((58, 40, 36), (255, 170, 70))), outline=OUT, width=int(.5 * k))
    for y in (10, 18):
        d.ellipse((38.6 * k, y * k, 42.6 * k, (y + 4) * k), fill=(90, 96, 108), outline=OUT, width=int(.4 * k))
    d.ellipse((39.2 * k, 27 * k, 42 * k, 29.8 * k), fill=(226, 62, 46), outline=OUT, width=int(.35 * k))
    return im


def key(u, words='12'):
    """The key of a room with its number."""
    im, d, s = tile(34 * u, 15 * u); k = u * s; w = int(.5 * k); g = (222, 178, 84)
    d.rounded_rectangle((.8 * k, 2 * k, 17 * k, 13 * k), 3 * k, fill=(150, 34, 48), outline=OUT, width=w); d.text((8.6 * k, 7.3 * k), words, font=ImageFont.truetype(str(HERE / 'fonts' / PRINT), int(7.4 * k)), fill=(255, 250, 238), anchor='mm')
    d.ellipse((16.4 * k, 4 * k, 23.4 * k, 11 * k), outline=OUT, width=int(2.1 * k)); d.ellipse((16.9 * k, 4.5 * k, 22.9 * k, 10.5 * k), outline=g, width=int(1.1 * k))
    d.rectangle((22.8 * k, 6.5 * k, 33 * k, 8.5 * k), fill=g, outline=OUT, width=int(.35 * k)); d.rectangle((29 * k, 8.3 * k, 30.6 * k, 11 * k), fill=g, outline=OUT, width=int(.3 * k)); d.rectangle((31.6 * k, 8.3 * k, 33 * k, 10.4 * k), fill=g, outline=OUT, width=int(.3 * k))
    return im


def doughnut(u, half=None):
    """A ring with pink icing. half: 'left' or 'right' keeps only that side."""
    im, d, s = tile(34 * u, 34 * u); k = u * s; w = int(.6 * k)
    d.ellipse((1.6 * k, 1.6 * k, 32.4 * k, 32.4 * k), fill=(226, 166, 92), outline=OUT, width=w)
    e = [((17 + (13.2 + .9 * math.sin(a * 6)) * math.cos(a)) * k, (17 + (13.2 + .9 * math.sin(a * 6)) * math.sin(a)) * k) for a in [i * math.pi / 36 for i in range(72)]]; d.polygon(e, fill=(244, 150, 180)); d.line(e + [e[0]], fill=OUT, width=int(.35 * k), joint='curve')
    g = random.Random(8)
    for i in range(26):
        a, r = g.uniform(0, 2 * math.pi), g.uniform(7.4, 11.4); x, y, b = 17 + r * math.cos(a), 17 + r * math.sin(a), g.uniform(0, math.pi)
        d.line(((x - .9 * math.cos(b)) * k, (y - .9 * math.sin(b)) * k, (x + .9 * math.cos(b)) * k, (y + .9 * math.sin(b)) * k), fill=((255, 255, 255), (252, 214, 84), (86, 158, 206), (120, 190, 120))[i % 4], width=int(.7 * k))
    d.ellipse((12 * k, 12 * k, 22 * k, 22 * k), fill=(196, 134, 70), outline=OUT, width=int(.5 * k)); d.ellipse((13 * k, 13.2 * k, 21 * k, 21.2 * k), fill=(0, 0, 0, 0), outline=OUT, width=int(.4 * k))
    if half:
        d.rectangle((17 * k, 0, 34 * k, 34 * k) if half == 'left' else (0, 0, 17 * k, 34 * k), fill=(0, 0, 0, 0))
    return im


def croissant(u, half=None):
    im, d, s = tile(40 * u, 30 * u); k = u * s; w = int(.6 * k)
    P = lambda pts: [(x * k, y * k) for x, y in pts]
    for i, (a, r) in enumerate(((200, 6.2), (340, 6.2), (222, 7.6), (318, 7.6), (246, 8.8), (294, 8.8), (270, 9.6))):
        x, y = 20 + 13.4 * math.cos(math.radians(a)), 24 + 13.4 * math.sin(math.radians(a))
        q = smooth([(x + r * f * math.cos(math.radians(a + h)), y + r * f * math.sin(math.radians(a + h))) for h, f in ((0, 1), (45, .86), (90, .62), (135, .8), (180, .92), (225, .8), (270, .62), (315, .86))], closed=True, n=2)
        d.polygon(P(q), fill=((222, 150, 72), (232, 164, 84), (240, 178, 98))[i % 3]); d.line(P(q + [q[0]]), fill=OUT, width=w, joint='curve')
    if half:
        d.rectangle((20 * k, 0, 40 * k, 30 * k) if half == 'left' else (0, 0, 20 * k, 30 * k), fill=(0, 0, 0, 0))
    return im
