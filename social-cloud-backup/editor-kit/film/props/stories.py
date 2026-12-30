"""The papers of the stories told on 30 and 31 December and in the first days of January: open one, change the words, make yours. Their stories are told: never again on the same account.

    python3 editor-kit/film/props/stories.py NAME ...    -> clips/NAME.mp4 and clips360/NAME.mp4 in $FILM (needs clips/m43970.mp4, see papers.py)
"""
import math
import random
import sys

from things import *

CREAM = (246, 236, 216)
PHOTO = dict(colour=(252, 251, 247), shade=(226, 222, 212), radius=3)


def mint(name, seconds, rows, left, look, k=1.0):
    """The tips, line after line: rows = [(chocolates [(x, second)], words, second, path?)]."""
    def show(im, t, u):
        for n, (chocs, words, at, path) in enumerate(rows):
            y = (40 + n * 25) * u
            if path and t > path[0]:                      # the waiter walks away, turns round and comes back
                q = min(1, (t - path[0]) / (path[1] - path[0]))
                pts = [(24 * u + 18 * u * (1 - math.cos(a)) / 1.0 * .5 + 0, y - 0 + 6.0 * u * math.sin(a)) for a in [2 * math.pi * i / 60 for i in range(int(60 * q) + 1)]]
                pts = [(x + 6 * u, b) for x, b in pts]
                d = ImageDraw.Draw(im); run = 0
                for i in range(1, len(pts)):
                    if i % 4 < 2:
                        d.line([pts[i - 1], pts[i]], fill=BLUE, width=int(.8 * u))
            for x, s in chocs:
                q = pop(t, s) if s is not None else 1
                if q:
                    put(im, piece, x * u, y - 9 * u * (1 - min(1, q)), turn=4 if x > 20 else -5, k=q)
    a = Toon(900, 1.12, show)
    piece = choc(a.u * .98)
    a.text(50, 13, 'The tips', size=12, font=ITAL)
    a.line([(9, 23), (91, 23)], at=None, ink=INK, width=.35)
    for n, (chocs, words, at, path) in enumerate(rows):
        y = 40 + n * 25
        if n:
            a.line([(9, y - 12.6), (91, y - 12.6)], at=None, ink=RULE, width=.35)
        if words:
            a.write(76, y - .6, words, at=at, size=14.5, ink=RED if n == 2 else INK, turn=1.4, dur=.3)
    scene(name, seconds, 43970, 3.0, left, [a.stand(540, 1510)], look=look, speed=.5)


def draw(which):
    if which == 'shrimpA':       # the offer that cost eleven million
        a = Paper(900, .98)
        a.text(50, 15, 'Shrimp', size=15, font=ITAL)
        a.text(50, 31, 'all you can eat', size=6.6)
        a.text(50, 51, '$20', size=22)
        a.line([(14, 66), (86, 66)], at=None, ink=(196, 180, 154), width=.4)
        a.write(50, 80, '\u2212 $11,000,000', at=.75, size=14, ink=RED, turn=1.5, dur=.55)
        scene('shrimpA', 5.0, 43970, 3.0, .03, [a.stand(540, 1500)], look=WARM, speed=.5)
    if which == 'pizzaA':        # free pizza for a tattoo
        a = Paper(900, .98, colour=(236, 72, 52), shade=(186, 46, 34))
        a.text(50, 15, 'FREE PIZZA', size=12.4, ink=CREAM)
        a.text(50, 32, 'for 100 years', size=9.6, font=ITAL, ink=CREAM)
        a.line([(14, 43), (86, 43)], at=None, ink=CREAM, width=.35)
        a.text(50, 53, 'all we ask is', size=5.4, ink=CREAM)
        a.text(50, 64, 'one tattoo', size=9.0, ink=CREAM)
        a.write(50, 83, 'stopped after 5 days', at=3.2, size=9.4, ink=CREAM, turn=1.5, dur=.6)
        scene('pizzaA', 6.0, 43970, 3.0, .30, [a.stand(540, 1500)], look=WARM, speed=.5)
    if which == 'flightsA':      # a vacuum cleaner and two flights
        a = Paper(900, .98)
        a.text(50, 12, 'buy this month', size=5.4, ink=GREY)
        a.text(50, 26, '1 vacuum cleaner', size=9.0)
        a.text(50, 40, 'get', size=5.4, ink=GREY)
        a.text(50, 54, '2 flights to America', size=8.2, ink=RED)
        a.line([(10, 66), (90, 66)], at=None, ink=(196, 180, 154), width=.4)
        a.text(50, 74, 'people who asked', size=4.6, ink=GREY)
        a.change(50, 87, [(0, '0'), (.5, '18,000'), (.75, '46,000'), (1.0, '97,000'), (1.25, '160,000'), (1.5, '224,000'), (1.75, '271,000'), (2.0, '300,000')], size=13, ink=INK)
        scene('flightsA', 6.0, 43970, 3.0, .03, [a.stand(540, 1500)], look=WARM, speed=.5)
    if which == 'passA':         # one ticket for life
        a = Paper(960, .62, colour=(232, 238, 243), shade=(176, 188, 200), radius=4)
        a.text(26, 9, 'FIRST CLASS', size=4.8, ink=(60, 84, 116))
        a.text(76, 9, 'one passenger', size=4.2, ink=(110, 126, 146))
        a.line([(6, 15), (94, 15)], at=None, ink=(150, 166, 184), width=.3)
        a.text(29, 25, 'anywhere', size=9.4, font=ITAL)
        a.text(76, 25, 'for life', size=9.4, font=ITAL)
        a.text(29, 39, '$250,000', size=8.6, ink=RED)
        a.text(76, 36, 'flights taken', size=3.8, ink=(110, 126, 146))
        a.change(76, 45, [(0, '1'), (.45, '240'), (.7, '1,100'), (.95, '2,900'), (1.2, '5,200'), (1.45, '7,600'), (1.7, '9,300'), (1.95, '10,000')], size=9.6, ink=INK)
        scene('passA', 6.0, 43970, 3.0, .478, [a.stand(540, 1420)], look=BAR, speed=.5)
    if which == 'ticketA':       # the first coupon
        a = Paper(960, .60, colour=(247, 226, 178), shade=(210, 178, 122), radius=3)
        a.text(50, 9, 'THIS CARD IS GOOD FOR', size=4.4, ink=(120, 78, 40))
        a.text(50, 23, 'one glass, free', size=11, font=ITAL, ink=(150, 34, 30))
        a.line([(10, 32.5), (90, 32.5)], at=None, ink=(170, 128, 78), width=.35)
        a.text(50, 38.5, 'glasses given away', size=3.9, ink=(120, 78, 40))
        a.change(50, 49, [(0, '1'), (.45, '9,000'), (.7, '140,000'), (.95, '900,000'), (1.2, '2,700,000'), (1.45, '5,100,000'), (1.7, '7,400,000'), (1.95, '8,500,000')], size=11, ink=INK)
        scene('ticketA', 6.0, 43970, 3.0, .03, [a.stand(540, 1420)], look=WARM, speed=.5)
    if which == 'guideA':        # the red book that sold tyres
        a = Paper(760, 1.28, colour=(178, 30, 34), shade=(122, 16, 20), radius=2)
        a.line([(9, 9), (91, 9), (91, 119), (9, 119), (9, 9)], at=None, ink=(238, 205, 150), width=.5)
        a.text(50, 34, 'Guide', size=21, font=ITAL, ink=(248, 226, 184))
        a.text(50, 58, '1900', size=17, ink=(248, 226, 184))
        a.text(50, 92, 'free', size=8.0, ink=(248, 226, 184))
        a.text(50, 103, 'for people with a car', size=5.6, ink=(248, 226, 184))
        scene('guideA', 5.0, 43970, 3.0, .478, [a.stand(540, 1560)], look=BAR, speed=.5)
    if which == 'giraffeA':
        a = Paper(900, .98)
        a.text(50, 11.5, 'LOST', size=16, ink=RED)
        a.line([(9, 22), (91, 22)], at=None, ink=INK, width=.35)
        giraffe(a, 27, 91, .74)
        a.write(68, 38, '1 toy giraffe', at=None, size=8.4, turn=1.2)
        a.write(68, 54, 'last seen:', at=None, size=7.0, turn=1.2)
        a.write(68, 69, 'in the spa', at=1.0, size=10.4, ink=GREEN, turn=1.6, dur=.5)
        scene('giraffeA', 5.0, 43970, 3.0, .30, [a.stand(540, 1500)], look=WARM, speed=.5)
    if which == 'giraffeP':      # at the pool, with sunglasses
        a = Paper(800, 1.12, **PHOTO)
        fill(a, 7, 7, 93, 86, (250, 226, 172))
        fill(a, 7, 56, 93, 86, (74, 178, 214))
        a.dot(78, 21, 7.5, None, ink=(246, 176, 40))
        for k in range(8):
            q = k * math.pi / 4 + .3
            a.line([(78 + 10 * math.cos(q), 21 + 10 * math.sin(q)), (78 + 13.4 * math.cos(q), 21 + 13.4 * math.sin(q))], at=None, ink=(246, 176, 40), width=1.3)
        giraffe(a, 42, 84, .78)
        fill(a, 7, 66, 93, 86, (74, 178, 214))
        for k, y in enumerate((62, 69, 76, 82)):
            wave(a, y, 9, 91, (226, 246, 252) if k % 2 == 0 else (40, 134, 178), width=.95)
        a.dot(48.0, 28.0, 2.5, None, ink=INK); a.dot(54.0, 28.6, 2.5, None, ink=INK)
        a.line([(43, 26.4), (56, 28.4)], at=None, ink=INK, width=1.0)
        a.write(50, 98.5, 'at the pool', at=None, size=11.5, turn=1.0)
        scene('giraffeP', 3.0, 43970, 3.0, .30, [a.stand(540, 1500)], look=WARM, speed=.5)
    if which == 'giraffeS':      # in the spa, with a towel and candles
        a = Paper(800, 1.12, **PHOTO)
        fill(a, 7, 7, 93, 86, (232, 214, 226))
        fill(a, 7, 77, 93, 86, (178, 142, 118))
        giraffe(a, 42, 80, .78, eye=False)
        a.line([(42.4, 18.4), (51.6, 18.8)], at=None, ink=(252, 252, 252), width=5.4)
        a.dot(47.0, 13.0, 4.6, None, ink=(252, 252, 252)); a.dot(42.4, 15.2, 3.2, None, ink=(252, 252, 252))
        a.line([(43, 16.2), (47, 17.8), (51.6, 16.4)], at=None, ink=(190, 182, 196), width=.7)
        a.line([(44.6, 10.6), (48, 13), (46.6, 16)], at=None, ink=(190, 182, 196), width=.7)
        for x, h in ((74, 12), (82, 7.5)):
            a.line([(x, 75.4), (x, 77 - h)], at=None, ink=(255, 247, 224), width=5.6)
            a.line([(x, 74 - h), (x, 71.6 - h)], at=None, ink=INK, width=.6)
            a.dot(x, 69.6 - h, 1.8, None, ink=(246, 160, 40))
        for x in (66, 72, 78):
            a.line([(x + 1.6 * math.sin(n / 3), 46 - n * 1.1) for n in range(16)], at=None, ink=(252, 252, 252), width=1.0)
        a.write(50, 98.5, 'in the spa', at=None, size=11.5, turn=1.0)
        scene('giraffeS', 3.0, 43970, 3.0, .30, [a.stand(540, 1500)], look=WARM, speed=.5)
    if which == 'giraffeB':      # its own badge
        a = Paper(720, 1.30, colour=(253, 253, 251), shade=(224, 226, 230), radius=34)
        a.line([(40, 7.5), (60, 7.5)], at=None, ink=(120, 104, 88), width=4.2)
        a.line([(3.5, 24), (96.5, 24)], at=None, ink=(24, 42, 92), width=17)
        a.text(50, 23.4, 'STAFF', size=13, ink=(252, 250, 244))
        fill(a, 14, 38, 86, 92, (206, 224, 236))
        giraffe(a, 47, 91, .60)
        a.write(50, 103, 'Joshie', at=None, size=15, turn=1.0)
        a.text(50, 118.5, 'security', size=6.8, font=ITAL, ink=(110, 104, 98))
        scene('giraffeB', 3.0, 43970, 3.0, .30, [a.stand(540, 1530)], look=WARM, speed=.5)
    if which == 'devilA':        # the label of a bottle
        a = Paper(900, .92, colour=(244, 232, 204), shade=(206, 184, 146), radius=6)
        for m, w in ((5, .7), (7.6, .25)):
            a.line([(m, m), (100 - m, m), (100 - m, 92 - m), (m, 92 - m), (m, m)], at=None, ink=(132, 28, 32), width=w)
        a.text(50, 24, "the devil's", size=15, font=ITAL, ink=(132, 28, 32))
        a.text(50, 44, 'wine', size=21, font=ITAL, ink=(132, 28, 32))
        a.line([(30, 60), (70, 60)], at=None, ink=(132, 28, 32), width=.3)
        a.text(50, 70, 'may explode', size=7.4, ink=INK)
        scene('devilA', 4.0, 43970, 3.0, .478, [a.stand(540, 1480)], look=BAR, speed=.5)
    if which == 'monkA':         # try after try
        a = Paper(900, 1.02)
        a.text(50, 12, 'Get rid of the bubbles', size=7.7, font=ITAL)
        a.line([(9, 21), (91, 21)], at=None, ink=INK, width=.35)
        for k, n in enumerate(('try 1', 'try 2', 'try 3', 'try 4')):
            y = 34 + k * 17
            a.text(9, y, n, size=6.4, ink=GREY, anchor='lm')
            a.line([(35, y + 4.8), (91, y + 4.8)], at=None, ink=RULE, width=.4)
            a.write(63, y - 1.4, 'still bubbles', at=.25 + k * .62, size=9.6, turn=1.4, dur=.42)
        scene('monkA', 6.4, 43970, 3.0, .03, [a.stand(540, 1510)], look=WARM, speed=.5)
    if which == 'billA':         # two coffees, one for a stranger
        a = Paper(820, 1.12)
        a.text(50, 15, '2 coffees', size=16, font=ITAL)
        a.line([(9, 28), (91, 28)], at=None, ink=INK, width=.35)
        a.text(10, 45, '1', size=13, anchor='lm'); a.write(59, 44, 'for me', at=None, size=11.6, turn=1.2)
        a.line([(9, 58), (91, 58)], at=None, ink=RULE, width=.35)
        a.text(10, 75, '1', size=13, anchor='lm'); a.write(59, 74, 'for a stranger', at=.75, size=10.6, ink=GREEN, turn=1.4, dur=.55)
        heart = [(50 + 7.4 * (16 * math.sin(q) ** 3) / 16, 98 - 7.0 * (13 * math.cos(q) - 5 * math.cos(2 * q) - 2 * math.cos(3 * q) - math.cos(4 * q)) / 16) for q in [math.pi * 2 * n / 60 for n in range(61)]]
        a.line(heart, at=1.5, ink=RED, width=1.3, dur=.5)
        scene('billA', 5.0, 43970, 3.0, .03, [a.stand(540, 1510)], look=WARM, speed=.5)
    if which == 'orderA':        # a burger, no: dumplings
        a = Paper(840, 1.06)
        a.text(50, 13, 'Table 4', size=11, font=ITAL)
        a.line([(9, 24), (91, 24)], at=None, ink=INK, width=.35)
        a.text(50, 41, '1 hamburger', size=11.4)
        a.strike(41, at=.55, x0=14, x1=86)
        a.write(50, 63, 'dumplings', at=.95, size=16, turn=1.6, dur=.5)
        a.ring(50, 87, 8.5, at=1.6, ink=GREEN, width=1.1)
        a.dot(47, 85, 1.1, 1.95, ink=GREEN); a.dot(53, 85, 1.1, 1.95, ink=GREEN)
        a.line([(45.6, 89), (47.6, 91.2), (50, 92), (52.4, 91.2), (54.4, 89)], at=2.05, ink=GREEN, width=1.1, dur=.2)
        scene('orderA', 4.0, 43970, 3.0, .30, [a.stand(540, 1510)], look=WARM, speed=.5)
    if which == 'orderB':        # its real name, on the menu
        a = Paper(840, 1.12, colour=(250, 246, 236), shade=(214, 204, 184), radius=3)
        a.line([(6, 6), (94, 6), (94, 106), (6, 106), (6, 6)], at=None, ink=(176, 150, 112), width=.35)
        a.text(50, 28, 'The Restaurant of', size=7.4, font=ITAL)
        a.text(50, 45, 'Mistaken', size=15, font=ITAL)
        a.text(50, 64, 'Orders', size=15, font=ITAL)
        a.line([(34, 78), (66, 78)], at=None, ink=(176, 150, 112), width=.35)
        a.write(50, 91, 'enjoy whatever comes', at=.5, size=7.8, turn=1.2, dur=.6)
        scene('orderB', 4.0, 43970, 3.0, .30, [a.stand(540, 1540)], look=WARM, speed=.5)
    if which == 'carsA':         # how many cars there were
        a = Paper(900, .98)
        a.text(50, 13, 'France, 1900', size=11, font=ITAL)
        a.line([(9, 23), (91, 23)], at=None, ink=INK, width=.35)
        oldcar(a, 50, 66, .86, at=.05)
        a.text(50, 83, 'under 3,000 cars', size=8.8)
        scene('carsA', 4.0, 43970, 3.0, .30, [a.stand(540, 1500)], look=WARM, speed=.5)
    if which == 'listA':         # what the free book said
        a = Paper(900, .98)
        a.text(50, 12, 'A free book for drivers', size=8.2, font=ITAL)
        a.line([(9, 21), (91, 21)], at=None, ink=INK, width=.35)
        for k, (w, at) in enumerate((('where to sleep', .05), ('where to find petrol', 1.0), ('how to change a wheel', 2.1))):
            y = 38 + k * 21
            a.text(22, y, w, 6.5, HAND, BLUE, gap=0, at=at, dur=.5, anchor='lm', bold=4)
            a.line([(9.5, y + .6), (12, y + 3.6), (17, y - 4)], at=at + .5, ink=RED, width=1.7, dur=.14)
            a.line([(9, y + 9), (91, y + 9)], at=None, ink=RULE, width=.4)
        scene('listA', 4.4, 43970, 3.0, .478, [a.stand(540, 1500)], look=BAR, speed=.5)
    if which == 'everyA':        # an offer for everybody
        a = Paper(900, .98)
        a.text(50, 15, 'An offer', size=11, font=ITAL)
        a.text(50, 30, 'for everybody', size=11, font=ITAL)
        a.line([(9, 41), (91, 41)], at=None, ink=INK, width=.35)
        a.write(50, 57, 'full room', at=.55, size=14, turn=1.4, dur=.5)
        a.write(50, 79, 'empty till', at=2.0, size=14, ink=RED, turn=1.6, dur=.5)
        scene('everyA', 4.4, 43970, 3.0, .478, [a.stand(540, 1500)], look=BAR, speed=.5)
    if which == 'shrimpB':        # one at a time, then faster
        rnd = random.Random(7)
        spots = places(100, 47, 92, 14.6, rnd)
        n = len(spots); drops, t = [], .35
        for k, (x, y, q) in enumerate(spots):
            drops.append((x, y, q, t)); t += max(.07, .42 * (1 - k / (n * .75)))
        a = Plate(900, .98, drops, big=15.5)
        a.text(50, 14, 'All you can eat', size=10.5, font=ITAL)
        a.text(50, 30, '$20', size=16)
        scene('shrimpB', 5.0, 43970, 3.0, .478, [a.stand(540, 1500)], look=BAR, speed=.5)
        print(n, 'shrimps, the last at', round(drops[-1][3], 2))
    if which == 'shrimpC':        # and they did not stop: the card is not enough
        rnd = random.Random(7)
        first = places(100, 34, 122, 14.6, rnd); again = places(100, 10, 124, 13.2, rnd); rnd.shuffle(again)
        drops = [(x, y, q, -1) for x, y, q in first] + [(x, y, q, .1 + 2.7 * (k / len(again)) ** .8) for k, (x, y, q) in enumerate(again)]
        a = Plate(980, 1.28, drops, big=16.5)
        a.text(50, 9, 'All you can eat', size=10, font=ITAL)
        a.text(50, 22, '$20', size=14)
        scene('shrimpC', 3.6, 43970, 3.0, .478, [a.stand(540, 1640)], look=BAR, speed=.5)
        print(len(drops), 'shrimps')
    if which == 'hotlineA':
        def show(im, t, u):
            ring = math.sin(t * 46) * 4.2 if (.2 < t < 1.0 or 1.35 < t < 2.0) else 0
            up = ease((t - 2.15) / .35) if t > 2.15 else 0            # somebody picks it up
            put(im, phone_, 50 * u, 62 * u + abs(ring) * .06 * u, turn=ring * .25)
            put(im, hand_, 50 * u + up * 13 * u, (44.4 - up * 4.6) * u - abs(ring) * .25 * u, turn=ring - up * 24)
        a = Toon(900, 1.12, show, colour=(252, 246, 230))
        phone_, hand_ = phone(a.u), handset(a.u)
        a.text(50, 14, 'Popsicle Hotline', size=10.4, font=ITAL, ink=(176, 30, 32))
        a.line([(14, 23.5), (86, 23.5)], at=None, ink=(176, 30, 32), width=.4)
        a.write(50, 99, 'just pick up', at=2.3, size=12, ink=BLUE, turn=1.4, dur=.5)
        scene('hotlineA', 5.0, 43970, 3.0, .03, [a.stand(540, 1510)], look=WARM, speed=.5)
    if which == 'trayA':
        def show(im, t, u):
            d = ImageDraw.Draw(im); w = int(.7 * u)
            d.ellipse((12 * u, 66 * u, 88 * u, 86 * u), fill=(150, 158, 168), outline=OUT, width=w)
            d.ellipse((12 * u, 63 * u, 88 * u, 83 * u), fill=(214, 220, 228), outline=OUT, width=w)
            d.ellipse((19 * u, 65.6 * u, 81 * u, 79.4 * u), outline=(168, 176, 188), width=w)
            d.arc((22 * u, 66.4 * u, 60 * u, 78.6 * u), 150, 230, fill=(255, 255, 255), width=int(1.1 * u))
            for (x, turn, at), p in zip(((29, 9, .25), (50, 0, .75), (71, -9, 1.25)), lollies):
                k = pop(t, at)
                if k:
                    put(im, p, x * u, (52 + 3 * (1 - k)) * u, turn=turn + 2.2 * math.sin(t * 5 + x), k=k)
        a = Toon(900, 1.12, show, colour=(238, 248, 250), shade=(198, 216, 222))
        lollies = [lolly(a.u * 1.12, (226, 52, 62), (246, 120, 120)), lolly(a.u * 1.12, (250, 146, 34), (255, 196, 96)), lolly(a.u * 1.12, (126, 64, 160), (176, 120, 204))]
        a.text(50, 14, 'on a silver tray', size=10.4, font=ITAL)
        a.write(50, 99, 'free', at=1.9, size=16, ink=RED, turn=1.6, dur=.4)
        scene('trayA', 4.4, 43970, 3.0, .478, [a.stand(540, 1510)], look=BAR, speed=.5)
    if which == 'vacA':
        def show(im, t, u):
            for x0, y, v, k in ((20, 26, 9, .9), (84, 46, 6, .7), (60, 88, 12, 1.0), (118, 20, 9, .8), (140, 78, 8, .8)):
                put(im, cloud_, ((x0 - v * t + 20) % 150 - 20) * u, y * u, k=k)
            y = 56 + 2.6 * math.sin(t * 4.4); q = math.sin(t * 9)
            put(im, wing_b, 40 * u, (y - 15.5) * u, turn=-18 - 20 * q, k=.92)
            put(im, vac_, 54 * u, y * u, turn=5 + 1.6 * math.sin(t * 4.4 + 1))
            put(im, wing_, 36 * u, (y - 12.5) * u, turn=-4 - 26 * q)
        a = Toon(940, 1.06, show, colour=(150, 205, 238), shade=(112, 176, 218))
        u = a.u; vac_, wing_, wing_b, cloud_ = vacuum(u * .98), wing(u), wing(u * .9), cloud(u * .82)
        a.text(50, 12, '+ 2 flights to New York', size=7.1, font=ITAL, ink=(18, 52, 92))
        scene('vacA', 4.4, 43970, 3.0, .30, [a.stand(540, 1510)], look=WARM, speed=.5)
    if which == 'flightsB':       # what they expected, and who asked
        a = Paper(900, .98)
        a.text(50, 16, 'they expected', size=7.4, ink=GREY)
        a.text(50, 32, '50,000', size=17)
        a.line([(9, 47), (91, 47)], at=None, ink=INK, width=.35)
        a.text(50, 60, 'who asked', size=7.4, ink=GREY)
        a.change(50, 78, [(0, '50,000'), (1.7, '90,000'), (1.95, '140,000'), (2.2, '190,000'), (2.45, '240,000'), (2.7, '300,000')], size=17, ink=RED)
        scene('flightsB', 4.8, 43970, 3.0, .478, [a.stand(540, 1500)], look=BAR, speed=.5)
    if which == 'boxesA':         # new, still in the box
        spots = [(18, 88), (43, 88), (68, 88), (30, 69), (56, 69), (82, 69), (18, 50), (43, 50), (69, 50), (30, 31), (56, 31), (82, 31)]
        def show(im, t, u):
            for i, (x, y) in enumerate(spots):
                k = pop(t, .15 + i * .24)
                if k:
                    put(im, box_, (x + 1) * u, (y - 26 * (1 - min(1, k))) * u, turn=(-3, 2, -1.5, 3)[i % 4], k=.88)
        a = Toon(920, 1.08, show)
        box_ = box(a.u)
        a.text(50, 11, 'For sale: vacuum cleaner', size=6.7, font=ITAL)
        scene('boxesA', 4.6, 43970, 3.0, .30, [a.stand(540, 1510)], look=WARM, speed=.5)
    if which == 'mintA':
        def show(im, t, u):
            put(im, piece, 33 * u, 45 * u, turn=-7 + 1.2 * math.sin(t * 3)); put(im, piece, 60 * u, 46 * u, turn=8 + 1.2 * math.sin(t * 3 + 1))
        a = Toon(900, 1.04, show)
        piece = choc(a.u * 1.62)
        a.text(50, 14, 'with the bill', size=10.6, font=ITAL)
        a.line([(9, 23), (91, 23)], at=None, ink=INK, width=.35)
        a.write(48, 83, '+21% tips', at=1.35, size=19, ink=RED, turn=1.6, dur=.5)
        scene('mintA', 5.0, 43970, 3.0, .30, [a.stand(540, 1510)], look=WARM, speed=.5)
    if which == 'mintB':
        mint('mintB', 5.8, [([(19, 2.6)], '+3%', 4.15, None), ([], '', 0, None), ([], '', 0, None)], .478, BAR)
    if which == 'mintC':
        mint('mintC', 2.8, [([(19, None)], '+3%', None, None), ([(19, .1), (37, .35)], '+14%', 1.05, None), ([], '', 0, None)], .478, BAR)
    if which == 'mintD':
        mint('mintD', 6.6, [([(19, None)], '+3%', None, None), ([(19, None), (37, None)], '+14%', None, None), ([(19, .75), (37, 4.0)], '+21%', 5.1, (1.5, 3.95))], .478, BAR)
    if which == 'whereA':
        a = Paper(900, .92, colour=(252, 250, 244), shade=(222, 216, 204))
        a.text(50, 16, 'The address', size=12, font=ITAL)
        a.line([(9, 27), (91, 27)], at=None, ink=INK, width=.35)
        for y, w in ((41, 72), (54, 50)):
            a.line([(13, y), (13 + w, y)], at=None, ink=(38, 34, 32), width=6.4)
        a.write(50, 76, "we'll tell you today", at=.7, size=8.8, ink=BLUE, turn=1.4, dur=.6)
        scene('whereA', 4.0, 43970, 3.0, .478, [a.stand(540, 1490)], look=BAR, speed=.5)
    if which == 'whoA':
        a = Paper(900, 1.08, colour=(252, 250, 244), shade=(222, 216, 204))
        a.text(50, 13, 'Who gets in', size=12, font=ITAL)
        a.line([(9, 23), (91, 23)], at=None, ink=INK, width=.35)
        for k, (w, at, ok) in enumerate((('who came last year', 1.6, 1), ('a friend they bring', 3.5, 1), ('everybody else', 4.9, 0))):
            y = 40 + k * 24
            a.text(24, y, w, 6.3, HAND, BLUE, gap=0, at=at, dur=.45, anchor='lm', bold=4)
            a.line([(9, y + 11), (91, y + 11)], at=None, ink=RULE, width=.35)
            if ok:
                a.line([(10, y + .6), (13, y + 4.4), (19, y - 4.6)], at=at + .45, ink=GREEN, width=1.8, dur=.14)
            else:
                a.line([(10.4, y - 4), (18.4, y + 4)], at=at + .45, ink=RED, width=1.8, dur=.1); a.line([(18.4, y - 4), (10.4, y + 4)], at=at + .55, ink=RED, width=1.8, dur=.1)
        scene('whoA', 6.4, 43970, 3.0, .30, [a.stand(540, 1510)], look=WARM, speed=.5)
    if which == 'shedA':
        def show(im, t, u):
            put(im, hut, 62 * u, (45 + .5 * math.sin(t * 3)) * u)
        a = Toon(920, 1.12, show, colour=(252, 250, 244), shade=(222, 216, 204))
        hut = shed(a.u * 1.06)
        a.text(50, 13, 'Best restaurants in London', size=6.1, font=ITAL)
        a.line([(9, 21.5), (91, 21.5)], at=None, ink=INK, width=.35)
        a.text(21, 46, '1', size=26, ink=RED)
        a.write(54, 77, 'The Shed', at=None, size=13, turn=1.4)
        for y, n in ((92, '2'), (103, '3')):
            a.text(21, y, n, size=7, ink=GREY); a.line([(31, y + 2), (86, y + 2)], at=None, ink=RULE, width=1.6)
        a.ring(21, 46, 15, at=1.0, ink=RED, width=1.1)
        scene('shedA', 4.6, 43970, 3.0, .03, [a.stand(540, 1520)], look=WARM, speed=.5)
    if which == 'shedB':
        a = Paper(900, 1.12, colour=(252, 250, 244), shade=(222, 216, 204))
        a.text(50, 13, 'The Shed, London, 2017', size=7.4, font=ITAL)
        a.line([(9, 22), (91, 22)], at=None, ink=INK, width=.35)
        for k, (q, w, at) in enumerate((('Kitchen', 'none', 5.2), ('Tables', 'none', 6.1), ('Bookings', 'full', 7.0))):
            y = 41 + k * 25
            a.text(11, y, q, size=8.2, ink=INK, anchor='lm')
            a.line([(48, y + 6), (91, y + 6)], at=None, ink=RULE, width=.4)
            a.write(70, y - 1, w, at=at, size=11.6, ink=RED, turn=1.4, dur=.32)
        scene('shedB', 8.6, 43970, 3.0, .478, [a.stand(540, 1510)], look=BAR, speed=.5)
    if which == 'shedC':
        a = Paper(900, .98, colour=(252, 250, 244), shade=(222, 216, 204))
        a.text(50, 14, 'The Shed', size=12, font=ITAL)
        a.line([(9, 24), (91, 24)], at=None, ink=INK, width=.35)
        a.text(50, 38, 'its place in London', size=6.4, ink=GREY)
        a.change(50, 60, [(0, 'last'), (1.35, '1')], size=24, ink=RED)
        a.text(50, 86, 'of 18,101 restaurants', size=6.4, ink=GREY)
        a.ring(50, 60, 16, at=1.7, ink=RED, width=1.1)
        scene('shedC', 3.4, 43970, 3.0, .478, [a.stand(540, 1500)], look=BAR, speed=.5)
    if which == 'liftA':
        def show(im, t, u):
            lift(im, u, 20, 89, min(1, .75 + t * .3))
            door = int(13.4 * u); inside = im.copy()            # who is still behind the door frame is not seen
            for i in range(5):                                  # the drake first, then the four hens, one behind the other
                x = 54 - i * 16.6 + 11.6 * t
                if x < 8:
                    continue
                q = t * 17 + i * 3; n = int(q) % 8
                put(inside, walk[i == 0][n], x * u, (84.6 - .55 * abs(math.sin(q / 8 * 2 * math.pi))) * u, k=.86)
            im.paste(inside.crop((door, 0, im.width, im.height)), (door, 0))
        a = Toon(940, 1.06, show, colour=(252, 250, 244), shade=(222, 216, 204))
        walk = {q: [mallard(a.u, q, n) for n in range(8)] for q in (True, False)}
        a.text(60, 20, '11 a.m.', size=17, font=ITAL)
        a.write(60, 37, 'every day', at=.55, size=11, ink=RED, turn=1.6, dur=.45)
        carpet(a, 93)
        scene('liftA', 5.2, 43970, 3.0, .03, [a.stand(540, 1530)], look=WARM, speed=.5)
    if which == 'liftB':
        rnd = random.Random(5)
        def show(im, t, u):
            d = ImageDraw.Draw(im)
            E = lambda x, y, rx, ry, **q: d.ellipse(((x - rx) * u, (y - ry) * u, (x + rx) * u, (y + ry) * u), **q)
            W, MAR, SH = (150, 206, 226), (240, 232, 220), (206, 194, 178)
            d.rectangle((11 * u, 84 * u, 89 * u, 92 * u), fill=SH); E(50, 92, 39, 7, fill=SH, outline=OUT, width=int(.6 * u))
            d.rectangle((11.3 * u, 84 * u, 88.7 * u, 91.6 * u), fill=SH)
            d.line((11 * u, 84 * u, 11 * u, 92 * u), fill=OUT, width=int(.6 * u)); d.line((89 * u, 84 * u, 89 * u, 92 * u), fill=OUT, width=int(.6 * u))
            E(50, 84, 39, 8, fill=MAR, outline=OUT, width=int(.6 * u)); E(50, 84, 35.4, 6.2, fill=W, outline=(110, 160, 184), width=int(.4 * u))
            d.polygon([(46 * u, 84 * u), (47.4 * u, 60 * u), (52.6 * u, 60 * u), (54 * u, 84 * u)], fill=MAR); d.line([(46 * u, 84 * u), (47.4 * u, 60 * u)], fill=OUT, width=int(.5 * u)); d.line([(54 * u, 84 * u), (52.6 * u, 60 * u)], fill=OUT, width=int(.5 * u))
            d.pieslice((37 * u, 50 * u, 63 * u, 68 * u), 0, 180, fill=MAR, outline=OUT, width=int(.6 * u)); E(50, 59, 13, 2.4, fill=W, outline=OUT, width=int(.5 * u))
            for sgn in (-1, 1):                                  # the water, drop after drop
                for j in range(9):
                    q = ((t * .95 + j / 9) % 1)
                    x, y = 50 + sgn * (12 + 13 * q), 59 - 9 * q + 33 * q * q
                    E(x, y, .75, 1.1, fill=(120, 186, 214))
            for j in range(7):
                q = ((t * 1.2 + j / 7) % 1); E(50 + 3.2 * math.sin(j * 2.1), 58 - 17 * q + 17 * q * q * 1.02, .7, 1.0, fill=(120, 186, 214))
            for i, (x, y, q, f) in enumerate(((24, 79, True, 0), (41, 83, False, 0), (76, 79, False, 1), (60, 83.6, False, 1), (31, 86.6, False, 0))):
                p = swim[q].transpose(Image.FLIP_LEFT_RIGHT) if f else swim[q]
                put(im, p, (x + 1.2 * math.sin(t * 1.3 + i)) * u, (y - 1.2 + .55 * math.sin(t * 3 + i * 1.7)) * u, turn=2.4 * math.sin(t * 2.4 + i), k=.78)
        a = Toon(940, 1.06, show, colour=(252, 250, 244), shade=(222, 216, 204))
        swim = {}
        for q in (True, False):
            p = mallard(a.u, q, 0, legs=False); h = int(p.height * 14.6 / 21); p.paste((0, 0, 0, 0), (0, h, p.width, p.height)); swim[q] = p
        a.text(50, 16, 'Office hours', size=12.6, font=ITAL)
        a.write(50, 33, '11 to 5', at=.7, size=13, ink=RED, turn=1.6, dur=.45)
        scene('liftB', 5.2, 43970, 3.0, .478, [a.stand(540, 1530)], look=BAR, speed=.5)
    if which == 'liftC':        # at five they go up: a light climbs from floor to floor, and on the roof is their house
        def show(im, t, u):
            d = ImageDraw.Draw(im); q = min(1, max(0, (t - .45) / 1.9)); at = 8 - int(q * 8.99)
            d.rectangle((24 * u, 43 * u, 76 * u, 103 * u), fill=(214, 150, 112), outline=OUT, width=int(.6 * u))
            d.rectangle((22 * u, 40.4 * u, 78 * u, 44 * u), fill=(236, 206, 140), outline=OUT, width=int(.6 * u))
            for r in range(9):
                for c in range(6):
                    x, y = 28 + c * 7.6, 47 + r * 6.0
                    on = c in (2, 3) and r == at and q < 1
                    d.rectangle((x * u, y * u, (x + 5) * u, (y + 3.8) * u), fill=(255, 222, 110) if on else (108, 92, 96), outline=OUT, width=int(.35 * u))
            d.rectangle((31 * u, 28 * u, 69 * u, 40.6 * u), fill=(250, 246, 236), outline=OUT, width=int(.6 * u))
            d.polygon([(28 * u, 28.4 * u), (50 * u, 19.6 * u), (72 * u, 28.4 * u)], fill=(178, 34, 44)); d.line([(28 * u, 28.4 * u), (50 * u, 19.6 * u), (72 * u, 28.4 * u), (28 * u, 28.4 * u)], fill=OUT, width=int(.6 * u), joint='curve')
            for i in range(5):
                k = pop(t, 2.35 + i * .14)
                if k:
                    put(im, up[i == 4], (35.4 + i * 7.3) * u, (35.2 - .5 * abs(math.sin(t * 7 + i))) * u, k=.40 * k)
        a = Toon(940, 1.06, show, colour=(208, 226, 240), shade=(176, 200, 222))
        up = {q: mallard(a.u, q, 0, legs=False) for q in (True, False)}
        a.text(50, 10.6, 'Their house: the roof', size=7.8, font=ITAL)
        scene('liftC', 5.0, 43970, 3.0, .30, [a.stand(540, 1530)], look=WARM, speed=.5)
    if which == 'liftD':        # the same frame without the ducks: your own lobby
        def show(im, t, u):
            lift(im, u, 20, 89, min(1, .75 + t * .3))
        a = Toon(940, 1.06, show, colour=(252, 250, 244), shade=(222, 216, 204))
        a.text(61, 20, '5 p.m.', size=17, font=ITAL)
        a.write(65, 36.5, 'your lobby', at=.35, size=10.4, ink=RED, turn=1.6, dur=.45)
        carpet(a, 93)
        scene('liftD', 5.2, 43970, 3.0, .03, [a.stand(540, 1530)], look=WARM, speed=.5)
    if which == 'catA':         # the wooden cat at table: the courses pass in front of it
        def show(im, t, u):
            d = ImageDraw.Draw(im); q = t / 1.35; n = int(q); f = q - n
            eye = -1 + 2 * min(1, f * 1.4) if f < .75 else 1
            put(im, seat['shut' if 1.02 < t % 2.3 < 1.16 else round(eye)], 50 * u, 57 * u, k=1.16)
            d.rectangle((0, 82 * u, 100 * u, 106 * u), fill=(250, 249, 246)); d.line((0, 82 * u, 100 * u, 82 * u), fill=OUT, width=int(.6 * u))
            for x in (9, 27, 73, 91):
                d.line([(x * u, 84 * u), ((x + (1.6 if x < 50 else -1.6)) * u, 106 * u)], fill=(222, 218, 210), width=int(.5 * u))
            for x in (28, 72):                       # knife and fork
                d.line((x * u, 85.6 * u, x * u, 95.6 * u), fill=(150, 150, 156), width=int(1.1 * u)); d.ellipse(((x - 1.1) * u, 84 * u, (x + 1.1) * u, 88 * u), fill=(176, 176, 184))
            move = max(0, (f - .72) / .28) ** 2 if n < 3 else 0
            put(im, meal[COURSE[min(n, 3)]], (50 - 78 * move) * u, 89 * u, k=1.05)
            if n < 3 and f > .72:
                put(im, meal[COURSE[n + 1]], (50 + 78 * (1 - (1 - (1 - move) ** 2))) * u, 89 * u, k=1.05)
        COURSE = ['soup', 'fish', 'cake', 'cake']
        a = Toon(920, 1.06, show, colour=(236, 214, 178), shade=(214, 188, 150))
        seat = {q: cat(a.u, look=q) for q in (-1, 0, 1)}; seat['shut'] = cat(a.u, eyes='shut'); meal = {q: dish(a.u, q) for q in COURSE}
        a.text(50, 13, 'Table for thirteen', size=9.4, font=ITAL)
        scene('catA', 5.2, 43970, 3.0, .03, [a.stand(540, 1530)], look=WARM, speed=.5)
    if which == 'catB':         # thirteen chairs, then one more
        def show(im, t, u):
            d = ImageDraw.Draw(im); X, Y = 50, 65
            for i in range(14):
                q = pop(t, .1 + i * .105) if i < 13 else pop(t, 2.35, .25)
                if not q:
                    continue
                an = math.radians(90 + i * 360 / 14 + 360 / 14); x, y = X + 34 * math.cos(an), Y + 31 * math.sin(an)
                if i == 13:
                    put(im, face, (x - 2) * u, (y - 1) * u, k=.62 * q)
                else:
                    r = 5.2 * q; d.ellipse(((x - r) * u, (y - r) * u, (x + r) * u, (y + r) * u), fill=HAIR[i % len(HAIR)], outline=OUT, width=int(.55 * u))
            d.ellipse(((X - 25) * u, (Y - 22) * u, (X + 25) * u, (Y + 22) * u), fill=(252, 250, 246), outline=OUT, width=int(.7 * u))
            n = 14 if t > 2.35 else max(1, min(13, int((t - .1) / .105) + 1))
            f = ImageFont.truetype(str(HERE / 'fonts' / PRINT), int(26 * u)); d.text((X * u, Y * u), str(n), font=f, fill=GREEN if n == 14 else RED, anchor='mm')
        HAIR = ((92, 60, 44), (214, 168, 92), (48, 42, 44), (176, 84, 52), (196, 192, 188), (120, 84, 60))
        a = Toon(920, 1.12, show, colour=(228, 196, 190), shade=(206, 168, 162))
        head = cat(a.u, napkin=False); face = head.crop((0, 0, int(33.4 * a.u * 2), int(23 * a.u * 2)))
        a.text(50, 14, 'Bad luck', size=13, font=ITAL)
        scene('catB', 5.4, 43970, 3.0, .478, [a.stand(540, 1520)], look=BAR, speed=.5)
    if which == 'catC':         # a regular since 1927
        def show(im, t, u):
            put(im, sits, 50 * u, (80 + .3 * math.sin(t * 2)) * u, k=.92)
        a = Toon(920, 1.06, show, colour=(252, 250, 244), shade=(222, 216, 204))
        sits = cat(a.u)
        a.text(50, 13, 'A regular since', size=9.6, font=ITAL)
        a.change(50, 36, [(0, '2026'), (.35, '2010'), (.5, '1995'), (.65, '1980'), (.8, '1965'), (.95, '1950'), (1.1, '1938'), (1.25, '1927')], size=25, ink=RED)
        scene('catC', 5.0, 43970, 3.0, .30, [a.stand(540, 1530)], look=WARM, speed=.5)
    if which == 'painterA':     # the bill, paid with a painting
        def show(im, t, u):
            q = pop(t, .0, .01) if t < .02 else 1
            put(im, art, 50 * u, 62 * u, turn=-3 + .8 * math.sin(t * 1.7), k=1.62 * q, shadow=int(.9 * u))
        a = Toon(900, 1.14, show, colour=(252, 250, 244), shade=(222, 216, 204))
        art = picture(a.u, 0)
        a.text(50, 13, 'Dinner for two', size=11, font=ITAL)
        a.line([(9, 23), (91, 23)], at=None, ink=INK, width=.35)
        a.text(9, 32, 'to pay', size=6.6, ink=GREY, anchor='lm'); a.text(91, 32, 'one painting', size=6.6, ink=GREY, anchor='rm')
        a.write(58, 97, 'paid', .8, size=15, ink=RED, turn=8, dur=.35)
        scene('painterA', 5.0, 43970, 3.0, .03, [a.stand(540, 1530)], look=WARM, speed=.5)
    if which == 'painterB':     # the sign at the door of the inn
        def show(im, t, u):
            turn = 5.2 * math.sin(t * 2.6) * math.exp(-t * .16); d = ImageDraw.Draw(im)
            d.line((14 * u, 12 * u, 90 * u, 12 * u), fill=(52, 44, 42), width=int(2.2 * u)); d.line((14 * u, 6 * u, 14 * u, 30 * u), fill=(52, 44, 42), width=int(2.2 * u)); d.arc((14 * u, 12 * u, 40 * u, 38 * u), 180, 270, fill=(52, 44, 42), width=int(1.4 * u))
            put(im, board, (53 + 7 * math.sin(math.radians(turn)) * 4) * u, 55 * u, turn=turn, shadow=int(1.1 * u))
        a = Toon(920, 1.04, show, colour=(196, 222, 236), shade=(164, 198, 218))
        im, d, z = tile(74 * a.u, 84 * a.u); k = a.u * z
        for x in (14, 60):
            d.line((x * k, 0, x * k, 14 * k), fill=(52, 44, 42), width=int(1.0 * k))
        d.rounded_rectangle((3 * k, 13 * k, 71 * k, 74 * k), 2.4 * k, fill=(176, 116, 66), outline=OUT, width=int(.8 * k)); d.rounded_rectangle((6 * k, 16 * k, 68 * k, 71 * k), 1.6 * k, outline=(236, 206, 150), width=int(.6 * k))
        f = ImageFont.truetype(str(HERE / 'fonts' / ITAL), int(9.2 * k))
        for i, x in enumerate(('Lodgings for', 'men, horses', 'and painters')):
            d.text((37 * k, (28 + i * 15.4) * k), x, font=f, fill=(255, 250, 238), anchor='mm')
        board = im
        scene('painterB', 5.0, 43970, 3.0, .478, [a.stand(540, 1510)], look=BAR, speed=.5)
    if which == 'painterC':     # the dining room fills up with paintings
        def show(im, t, u):
            for i, (x, y, turn) in enumerate(((19, 38, -2), (50, 36, 1), (81, 39, 2), (19, 63, 1), (50, 61, -2), (81, 64, -1), (19, 88, 2), (50, 87, 1), (81, 89, -2))):
                q = pop(t, .15 + i * .24)
                if q:
                    put(im, arts[i % 8], x * u, y * u, turn=turn, k=q, shadow=int(.5 * u))
        a = Toon(940, 1.08, show, colour=(244, 226, 200), shade=(224, 200, 168))
        arts = [picture(a.u, i, 22, 16) for i in range(8)]
        a.text(50, 13.4, 'The dining room', size=10.4, font=ITAL)
        scene('painterC', 5.2, 43970, 3.0, .30, [a.stand(540, 1530)], look=WARM, speed=.5)
    if which == 'painterD':     # dinner for two, and what hangs above the table
        def show(im, t, u):
            d = ImageDraw.Draw(im); sway = 2.4 * math.sin(t * 2.2) * math.exp(-t * .12)
            d.line((50 * u, 21 * u, 38 * u, 30 * u), fill=(120, 92, 66), width=int(.4 * u)); d.line((50 * u, 21 * u, 62 * u, 30 * u), fill=(120, 92, 66), width=int(.4 * u)); d.ellipse((49.1 * u, 20.1 * u, 50.9 * u, 21.9 * u), fill=OUT)
            put(im, art, (50 + sway * .5) * u, 45 * u, turn=sway, k=1.42, shadow=int(.9 * u))
            for x, sg in ((11, 1), (89, -1)):               # two chairs
                d.rounded_rectangle(((x - 4) * u, 66 * u, (x + 4) * u, 99 * u), 2 * u, fill=(150, 88, 54), outline=OUT, width=int(.6 * u)); d.rounded_rectangle(((x - 1.6) * u, 69 * u, (x + 1.6) * u, 84 * u), 1 * u, fill=(196, 132, 86))
            d.ellipse((17 * u, 78 * u, 83 * u, 90 * u), fill=(253, 252, 249), outline=OUT, width=int(.6 * u)); d.polygon([(17 * u, 84 * u), (83 * u, 84 * u), (80 * u, 108 * u), (20 * u, 108 * u)], fill=(250, 249, 246))
            d.line((17 * u, 84 * u, 20 * u, 108 * u), fill=OUT, width=int(.6 * u)); d.line((83 * u, 84 * u, 80 * u, 108 * u), fill=OUT, width=int(.6 * u))
            for x in (30, 43, 57, 70):
                d.line((x * u, 90 * u, (x + (50 - x) * .04) * u, 108 * u), fill=(224, 220, 212), width=int(.5 * u))
            put(im, soup, 31 * u, 82 * u, k=.62); put(im, fish, 69 * u, 82 * u, k=.62)
            for i in range(3):                              # steam
                q = (t * .55 + i / 3) % 1; y = 77 - 11 * q; x = 31 + (i - 1) * 2.6 + .9 * math.sin(t * 3 + i * 2)
                d.arc(((x - 1.2) * u, (y - 2.4) * u, (x + 1.2) * u, (y + 1) * u), 90, 270 if i % 2 else 200, fill=(206, 190, 166), width=int(.45 * u))
            d.rounded_rectangle((48 * u, 70 * u, 52 * u, 83 * u), 1 * u, fill=(48, 92, 66), outline=OUT, width=int(.4 * u)); d.rectangle((49.2 * u, 64.6 * u, 50.8 * u, 71 * u), fill=(48, 92, 66), outline=OUT, width=int(.3 * u)); d.rectangle((48.2 * u, 74.6 * u, 51.8 * u, 79.6 * u), fill=(246, 238, 220))
            for x in (42.5, 57.5):
                d.pieslice(((x - 2) * u, 70.6 * u, (x + 2) * u, 77.4 * u), 0, 180, fill=(176, 36, 56), outline=OUT, width=int(.35 * u)); d.line((x * u, 77.4 * u, x * u, 82 * u), fill=OUT, width=int(.35 * u)); d.line(((x - 1.5) * u, 82 * u, (x + 1.5) * u, 82 * u), fill=OUT, width=int(.4 * u))
        a = Toon(940, 1.08, show, colour=(240, 214, 178), shade=(218, 186, 146))
        art, soup, fish = picture(a.u, 0), dish(a.u, 'soup'), dish(a.u, 'fish')
        a.text(50, 12, 'Table for two', size=11.6, font=ITAL)
        a.write(75, 62.6, 'a Picasso', at=.5, size=6.9, ink=RED, turn=3, dur=.45)
        scene('painterD', 5.0, 43970, 3.0, .03, [a.stand(540, 1530)], look=WARM, speed=.5)
    if which == 'harryA':       # the barman's notebook: lent, and when will it come back
        def show(im, t, u):
            q = min(1, max(0, (t - .15) / .5)); q = 1 - (1 - q) ** 3
            put(im, lira, (50 + 34 * (1 - q)) * u, (61 + .5 * math.sin(t * 1.8)) * u, turn=-7 + 9 * (1 - q) + .8 * math.sin(t * 1.4), k=1.34, shadow=int(1.1 * u))
        a = Toon(920, 1.06, show, colour=(252, 250, 244), shade=(222, 216, 204))
        lira = note(a.u, '10,000')
        for y in (36, 88, 98):
            a.line([(8, y), (92, y)], at=None, ink=(206, 214, 226), width=.3)
        a.text(50, 13, 'Lent', size=13, font=ITAL)
        a.text(9, 30, 'to', size=6.4, ink=GREY, anchor='lm'); a.write(38, 30, 'Harry', at=.05, size=9.6, ink=(40, 62, 120), dur=.4)
        a.text(9, 94, 'back', size=6.4, ink=GREY, anchor='lm'); a.write(50, 93, 'when?', at=1.3, size=10.5, ink=RED, turn=2, dur=.4)
        scene('harryA', 5.0, 43970, 3.0, .03, [a.stand(540, 1530)], look=WARM, speed=.5)
    if which == 'harryB':       # two years later: five for one
        def show(im, t, u):
            for i in range(5):
                q = min(1, max(0, (t - .15 - i * .42) / .28)); q = 1 - (1 - q) ** 3
                if q:
                    put(im, lira, (44 + i * 3.2 + 46 * (1 - q)) * u, (66 + i * 4.6) * u, turn=-10 + i * 5.4, k=1.08, shadow=int(.9 * u))
        a = Toon(920, 1.12, show, colour=(228, 212, 190), shade=(206, 186, 158))
        lira = note(a.u, '10,000')
        a.text(50, 13, 'Two years later', size=10.6, font=ITAL)
        a.change(50, 34, [(.15, '10,000'), (.57, '20,000'), (.99, '30,000'), (1.41, '40,000'), (1.83, '50,000')], size=21, ink=GREEN)
        scene('harryB', 5.4, 43970, 3.0, .478, [a.stand(540, 1520)], look=BAR, speed=.5)
    if which == 'harryC':       # his name lights up over the door
        def show(im, t, u):
            d = ImageDraw.Draw(im); on = t > .5 and not (.62 < t < .7 or .84 < t < .88)
            d.rounded_rectangle((9 * u, 26 * u, 91 * u, 66 * u), 5 * u, fill=(150, 34, 44) if on else (92, 40, 46), outline=(28, 22, 26), width=int(.9 * u))
            for i in range(34):                             # the bulbs run round
                p = i / 34 * 2 * (76 + 34); x, y = (12 + p, 29) if p < 76 else (88, 29 + p - 76) if p < 110 else (88 - (p - 110), 63) if p < 186 else (12, 63 - (p - 186))
                lit = on and (i + int(t * 7)) % 3
                d.ellipse(((x - 1.25) * u, (y - 1.25) * u, (x + 1.25) * u, (y + 1.25) * u), fill=(255, 232, 150) if lit else (150, 112, 70), outline=(60, 34, 30), width=max(1, int(.2 * u)))
            f = ImageFont.truetype(str(HERE / 'fonts' / ITAL), int(11.7 * u)); d.text((50 * u, 45.6 * u), "Harry's Bar", font=f, fill=(255, 246, 220) if on else (170, 120, 116), anchor='mm')
            d.rectangle((38 * u, 74 * u, 62 * u, 104 * u), fill=(74, 48, 40), outline=(28, 22, 26), width=int(.7 * u)); d.rectangle((41 * u, 77 * u, 59 * u, 92 * u), fill=(255, 224, 150) if on else (120, 108, 96), outline=(28, 22, 26), width=int(.4 * u)); d.ellipse((57.4 * u, 94 * u, 59.6 * u, 96.2 * u), fill=(226, 184, 96))
            for x in (12, 68):
                d.rectangle((x * u, 76 * u, (x + 20) * u, 95 * u), fill=(255, 224, 150) if on else (112, 104, 98), outline=(28, 22, 26), width=int(.6 * u)); d.line(((x + 10) * u, 76 * u, (x + 10) * u, 95 * u), fill=(28, 22, 26), width=int(.4 * u))
        a = Toon(940, 1.04, show, colour=(58, 74, 112), shade=(40, 54, 88))
        a.text(50, 14, '13 May 1931', size=10, font=ITAL, ink=(246, 238, 220))
        scene('harryC', 5.2, 43970, 3.0, .30, [a.stand(540, 1520)], look=WARM, speed=.5)
    if which == 'nonnaA':       # no chef: a grandmother, and the name on the kitchen's door
        def show(im, t, u):
            d = ImageDraw.Draw(im)
            put(im, look['shut' if 1.7 < t % 2.6 < 1.84 else int(4 + 3.9 * math.sin(t * 6.4))], (50 + .5 * math.sin(t * 3.2)) * u, 71 * u, turn=1.2 * math.sin(t * 3.2), k=1.0)
            d.rectangle((0, 96 * u, 100 * u, 112 * u), fill=(176, 118, 72)); d.line((0, 96 * u, 100 * u, 96 * u), fill=OUT, width=int(.7 * u))
            d.rounded_rectangle((15 * u, 84 * u, 41 * u, 99 * u), 2 * u, fill=(196, 60, 48), outline=OUT, width=int(.6 * u)); d.rounded_rectangle((13 * u, 82 * u, 43 * u, 86 * u), 1.6 * u, fill=(214, 78, 62), outline=OUT, width=int(.6 * u))
            for i in range(3):
                q = (t * .5 + i / 3) % 1; y = 80 - 15 * q; x = 28 + (i - 1) * 5 + 1.4 * math.sin(t * 2.6 + i * 2)
                d.arc(((x - 1.8) * u, (y - 3.4) * u, (x + 1.8) * u, (y + 1.6) * u), 90, 270 if i % 2 else 210, fill=(226, 214, 196), width=int(.7 * u))
        a = Toon(940, 1.12, show, colour=(250, 226, 160), shade=(230, 198, 124))
        look = {n: granny(a.u, 'Italy', n / 8) for n in range(9)}; look['shut'] = granny(a.u, 'Italy', .5, blink=True)
        a.text(50, 13, 'Chef', size=14, font=ITAL)
        a.strike(13.6, .45, 33, 67); a.write(50, 30, 'Grandmother', at=.75, size=11, ink=RED, turn=-2, dur=.5)
        scene('nonnaA', 5.2, 43970, 3.0, .03, [a.stand(540, 1530)], look=WARM, speed=.5)
    if which == 'nonnaB':       # another one every evening
        def show(im, t, u):
            n = min(4, int(t / .78)); f = t - n * .78; land = LANDS[n]
            q = 1 - (1 - min(1, f / .22)) ** 3 if n else 1
            if q < 1:
                put(im, them[LANDS[n - 1], 4], (50 - 96 * q) * u, 77 * u, k=.98)
            put(im, them[land, int(4 + 3.9 * math.sin(t * 7))], (50 + 96 * (1 - q)) * u, 77 * u, k=.98)
            d = ImageDraw.Draw(im); d.rectangle((0, 103 * u, 100 * u, 112 * u), fill=(120, 84, 66)); d.line((0, 103 * u, 100 * u, 103 * u), fill=OUT, width=int(.6 * u))
        LANDS = ['Italy', 'Japan', 'Argentina', 'Syria', 'Brazil']
        a = Toon(940, 1.12, show, colour=(206, 226, 214), shade=(176, 202, 188))
        them = {(x, n): granny(a.u, x, n / 8) for x in LANDS for n in range(9)}
        a.text(50, 13, 'Tonight cooks', size=11.4, font=ITAL)
        a.change(50, 33, [(i * .78, x) for i, x in enumerate(LANDS)], size=17, ink=RED)
        scene('nonnaB', 5.4, 43970, 3.0, .478, [a.stand(540, 1520)], look=BAR, speed=.5)
    if which == 'cryA':         # the agency's poster: tears, laughs and shouts for hire
        def show(im, t, u):
            for i, (mood, y) in enumerate((('cry', 40), ('laugh', 68), ('shout', 96))):
                q = pop(t, .1 + i * .55, .2)
                if q:
                    put(im, mask(u, mood, t), (24 + (.7 * math.sin(t * 9) if mood == 'laugh' else 0)) * u, y * u, turn=3 * math.sin(t * 5) if mood == 'laugh' else 0, k=.7 * q, shadow=int(.5 * u))
        a = Toon(920, 1.16, show, colour=(244, 230, 200), shade=(222, 202, 164))
        a.text(50, 13, 'For hire', size=14, font=ITAL); a.line([(8, 23.4), (92, 23.4)], at=None, ink=INK, width=.45)
        a.write(66, 40, 'tears', at=.3, size=13.5, ink=RED, dur=.35); a.write(66, 68, 'laughs', at=.85, size=13.5, ink=RED, dur=.35); a.write(66, 96, 'again!', at=1.4, size=13.5, ink=RED, dur=.35)
        scene('cryA', 5.0, 43970, 3.0, .03, [a.stand(540, 1535)], look=WARM, speed=.5)
    if which == 'nonnaC':       # when dinner is over, the room claps for her
        def show(im, t, u):
            bow = 6 * math.sin(min(1, max(0, (t - .5) / .9)) * math.pi)
            put(im, her['shut' if 3 < bow else 4], 50 * u, (75 + bow * .5) * u, turn=bow * .6, k=1.0)
            for i, x in enumerate((9, 25.5, 42, 58.5, 75, 91.5)):
                f = abs(math.sin(t * 8.4 + i * 1.15)); put(im, hands[i % 4][int(f * 5.99)], x * u, (103 + .8 * math.sin(t * 8.4 + i)) * u, k=.98)
        a = Toon(940, 1.14, show, colour=(238, 206, 204), shade=(216, 178, 176))
        her = {4: granny(a.u, 'Italy', .5), 'shut': granny(a.u, 'Italy', .5, blink=True)}
        hands = [[clap(a.u, sk, sl, n / 5) for n in range(6)] for sk, sl in (((250, 216, 188), (60, 92, 150)), ((150, 98, 66), (236, 180, 60)), ((232, 194, 154), (60, 122, 90)), ((248, 222, 196), (150, 60, 90)))]
        a.text(50, 13, 'Every night', size=13, font=ITAL)
        a.write(50, 29, 'bravo!', at=.35, size=12.5, ink=RED, turn=3, dur=.35)
        scene('nonnaC', 5.0, 43970, 3.0, .30, [a.stand(540, 1530)], look=WARM, speed=.5)
    if which == 'cryB':         # a silent room: nobody wants to be the first, then one claps and all of them do
        def show(im, t, u):
            place = {(0, 1): 0}                                                   # (row, seat): when it starts to clap
            for r in range(3):
                for c in range(4):
                    n = (r * 5 + c * 2) % 6; go = 3.8 + .14 * (abs(r - 1) + abs(c - 1)) if (r, c) != (1, 1) else 3.2
                    x, y = 14.3 + c * 22.6 + (3 if r % 2 else 0), 41 + r * 27
                    side = 0 if go < t else ((1 if (int(t * 1.7) + c + r) % 3 == 0 else -1 if (int(t * 1.7) + c * 2 + r) % 3 == 1 else 0) if t < 3.2 else (1 if c < 1 else -1 if 1 < c else 0))
                    mood = 'flat' if t < go else 'open' if (r + c) % 3 == 0 else 'smile'
                    key = (n, mood, side, mood == 'flat' and int(t * 6 + r * 5 + c * 3) % 13 == 0)
                    if key not in faces:
                        faces[key] = guest(u, *key)
                    put(im, faces[key], x * u, (y - (.9 * abs(math.sin(t * 7 + c + r)) if go < t else 0)) * u, k=.80)
                    if go < t:
                        f = abs(math.sin((t - go) * 9 + c)); put(im, hands[n][int(f * 5.99)], x * u, (y + 10) * u, k=.36 * pop(t, go, .14))
        a = Toon(980, 1.12, show, colour=(70, 40, 52), shade=(44, 24, 34))
        faces = {}; hands = [[clap(a.u, sk, tp, i / 5) for i in range(6)] for sk, _, tp, _ in GUESTS]
        a.text(50, 14, 'Who claps first?', size=11, font=ITAL, ink=(250, 226, 180))
        scene('cryB', 5.0, 43970, 3.0, .478, [a.stand(540, 1535)], look=BAR, speed=.5)
    if which == 'coffeeA':      # the loyalty card nobody wanted: struck out
        a = Paper(960, 1.02, colour=(250, 244, 230), seed=61)
        a.text(50, 15, 'Loyalty card', size=12.6, font=ITAL)
        for i in range(10):
            a.circle(14 + (i % 5) * 18, 38 + (i // 5) * 22, 7.2, ink=(150, 140, 126), width=.55)
        for i in range(4):
            a.stamp(14 + i * 18, 38, 6.2, .1 + i * .18, (120, 76, 44), 'tick')
        a.line([(6, 80), (94, 24)], at=1.35, ink=RED, width=2.1, dur=.22); a.line([(8, 24), (94, 80)], at=1.62, ink=RED, width=2.1, dur=.22)
        a.write(50, 92, 'they choose', at=2.75, size=12, ink=RED, dur=.6)
        scene('coffeeA', 6.6, 43970, 3.0, .30, [a.stand(540, 1530)], look=WARM, speed=.5)
    if which == 'coffeeB':      # free today: the one on the bicycle, the one with that tie
        def show(im, t, u):
            q = pop(t, 1.72, .2)
            if q:
                put(im, bicycle(u, max(0, t - 1.7)), (50 + 14 * (1 - min(1, (t - 1.72) / .6)) ** 2) * u, 47 * u, k=1.08 * q, shadow=int(.4 * u))
            q = pop(t, 2.92, .2)
            if q:
                put(im, tie, 50 * u, (88 + math.sin(t * 5) * .5) * u, turn=6 * math.sin(t * 4), k=.86 * q, shadow=int(.4 * u))
        a = Toon(960, 1.18, show, colour=(206, 226, 214), shade=(180, 206, 192))
        tie = necktie(a.u)
        a.text(50, 14, 'Free today', size=13.5, font=ITAL); a.line([(8, 23), (92, 23)], at=None, ink=INK, width=.45); a.line([(14, 67), (86, 67)], at=None, ink=(150, 172, 160), width=.35)
        a.write(50, 110, 'why? I like them', at=3.55, size=9.4, ink=RED, dur=.5)
        scene('coffeeB', 6.0, 43970, 3.0, .478, [a.stand(540, 1535)], look=BAR, speed=.5)
    if which == 'coffeeC':      # more than one in four
        def show(im, t, u):
            for i in range(4):
                won = i == 2 and .55 < t
                put(im, faces[(i, won)], (14.6 + i * 23.6) * u, (56 - (1.6 * abs(math.sin(t * 6)) if won else 0)) * u, k=.84)
            q = pop(t, .55, .22)
            if q:
                put(im, cup(u, t), 61.8 * u, 84 * u, k=.92 * q, shadow=int(.4 * u))
        a = Toon(960, 1.04, show, colour=(248, 222, 190), shade=(232, 200, 162))
        faces = {(i, w): guest(a.u, (1, 0, 3, 4)[i], 'open' if w else 'flat', (1 if i < 2 else -1) if not w else 0) for i in range(4) for w in (False, True)}
        a.text(50, 17, 'More than 1 in 4', size=9.8, font=PRINT, ink=INK)
        scene('coffeeC', 5.0, 43970, 3.0, .03, [a.stand(540, 1530)], look=WARM, speed=.5)
    if which == 'coffeeD':      # to everybody, struck out: to you
        a = Paper(900, 1.0, colour=(255, 252, 244), seed=63)
        a.text(50, 18, 'A gift', size=17, font=ITAL)
        a.text(15, 48, 'for', size=8.6, font=PRINT, ink=GREY); a.text(60, 48, 'everybody', size=9.6, font=PRINT, ink=INK, at=None)
        a.strike(48.6, 1.55, 30, 91)
        a.write(60, 74, 'you', at=2.05, size=26, ink=RED, turn=-4, dur=.45)
        scene('coffeeD', 5.0, 43970, 3.0, .30, [a.stand(540, 1510)], look=WARM, speed=.5)
    if which == 'hotdogA':      # the dome goes up: a hot dog, two dollars
        def show(im, t, u):
            d = ImageDraw.Draw(im); d.rectangle((0, 86 * u, 100 * u, 112 * u), fill=(255, 253, 248)); d.line((0, 86 * u, 100 * u, 86 * u), fill=OUT, width=int(.6 * u))
            d.ellipse((12 * u, 78 * u, 88 * u, 98 * u), fill=(206, 202, 196)); d.ellipse((12 * u, 76 * u, 88 * u, 96 * u), fill=(255, 255, 255), outline=OUT, width=int(.6 * u)); d.ellipse((22 * u, 79 * u, 78 * u, 92 * u), outline=(214, 208, 200), width=int(.5 * u))
            put(im, dog, 50 * u, 78 * u, k=1.12, shadow=int(.5 * u))
            up = min(1, max(0, (t - .12) / .75)); up = 1 - (1 - up) ** 3
            put(im, dome, (50 + 9 * up) * u, (70 - 37 * up) * u, turn=-13 * up, k=1.05, shadow=int(.6 * u))
            q = pop(t, 1.5, .2)
            if q:
                put(im, tag, 80 * u, 60 * u, turn=8 + 3 * math.sin(t * 4), k=q, shadow=int(.4 * u))
        a = Toon(980, 1.12, show, colour=(62, 74, 92), shade=(42, 52, 68))
        dog, dome = hotdog(a.u), cloche(a.u)
        tag = label(a.u, '$2')
        scene('hotdogA', 5.0, 43970, 3.0, .03, [a.stand(540, 1540)], look=WARM, speed=.5)
    if which == 'hotdogB':      # the last day in New York: everything ticked but one
        def show(im, t, u):
            q = pop(t, 3.3, .2)
            if q:
                put(im, dog, 50 * u, (88 + .6 * math.sin(t * 6)) * u, k=.9 * q, shadow=int(.4 * u))
        a = Toon(940, 1.1, show, colour=(255, 250, 238), shade=(240, 230, 208))
        dog = hotdog(a.u)
        a.text(50, 15, 'New York, last day', size=8.8, font=ITAL); a.line([(8, 23), (92, 23)], at=None, ink=INK, width=.45)
        a.text(9, 39, 'the great restaurants', size=6.6, font=PRINT, anchor='lm'); a.text(9, 60, 'a street hot dog', size=6.6, font=PRINT, anchor='lm')
        a.write(88, 38.4, 'all', at=.75, size=9.6, ink=GREEN, dur=.3); a.write(80, 59.4, 'never', at=2.75, size=10.5, ink=RED, dur=.35)
        scene('hotdogB', 5.6, 43970, 3.0, .30, [a.stand(540, 1535)], look=WARM, speed=.5)
    if which == 'hotdogC':      # he runs to the cart and back
        def show(im, t, u):
            d = ImageDraw.Draw(im); d.rectangle((0, 86 * u, 100 * u, 104 * u), fill=(120, 124, 132)); d.line((0, 86 * u, 100 * u, 86 * u), fill=OUT, width=int(.6 * u))
            for x in range(-1, 6):
                d.rectangle(((x * 22 + 4) * u, 94 * u, (x * 22 + 16) * u, 95.4 * u), fill=(240, 236, 226))
            put(im, cart(u, t), 72 * u, 60 * u, k=.84)
            out = t < 2.0; x = -14 + 58 * min(1, max(0, t - .35) / 1.5) if out else 44 - 72 * min(1, max(0, t - 2.5) / 1.8)
            still = 1.85 < t < 2.5
            man = waiter(u, 0 if still else t * 2.3, arms=0 if t < 2.0 else 1)
            if not out and not still:
                man = man.transpose(Image.FLIP_LEFT_RIGHT)
            put(im, man, x * u, (66 - (0 if still else 1.4 * abs(math.sin(t * 7.2)))) * u, k=.92)
            if 2.0 < t:
                put(im, dog, (x + (15.5 if still else -15.5)) * u, 53.4 * u, k=.4 * pop(t, 2.0, .16), shadow=int(.3 * u))
        a = Toon(980, 1.04, show, colour=(186, 214, 236), shade=(160, 194, 222))
        dog = hotdog(a.u)
        a.text(50, 16, 'Two dollars', size=13, font=ITAL)
        scene('hotdogC', 6.0, 43970, 3.0, .478, [a.stand(540, 1535)], look=BAR, speed=.5)
    if which == 'sofaA':        # meatball after meatball leaves the plate and becomes a sofa, sold
        def show(im, t, u):
            d = ImageDraw.Draw(im)
            d.ellipse((17 * u, 88 * u, 83 * u, 108 * u), fill=(196, 176, 150)); d.ellipse((17 * u, 86 * u, 83 * u, 106 * u), fill=(255, 255, 255), outline=OUT, width=int(.6 * u)); d.ellipse((25 * u, 89 * u, 75 * u, 102 * u), outline=(214, 208, 200), width=int(.5 * u)); d.ellipse((31 * u, 90 * u, 69 * u, 100 * u), fill=(206, 150, 92))
            spots = [(27, 34.5), (73, 34.5), (50, 58)]
            for x, y in ((38, 93), (50, 95), (62, 93), (44, 86), (56, 86), (50, 79)):
                put(im, ball, x * u, y * u, k=.98)
            for i, (x, y) in enumerate(spots):
                go = .1 + i * .62; q = (t - go) / .42
                if 0 <= q < 1:
                    x0, y0 = ((44, 82), (56, 82), (50, 76))[i]; put(im, ball, (x0 + (x - x0) * q) * u, (y0 + (y - y0) * q - 13 * math.sin(q * math.pi)) * u, turn=200 * q)
                elif 1 <= q:
                    put(im, seats[i], x * u, y * u, k=.88 * pop(t, go + .42, .16), shadow=int(.5 * u))
                    z = pop(t, go + .78, .16)
                    if z:
                        put(im, sold, (x + 9) * u, (y - 7.4) * u, turn=9, k=.7 * z, shadow=int(.3 * u))
        a = Toon(980, 1.12, show, colour=(150, 198, 222), shade=(122, 176, 204))
        ball = meatball(a.u); seats = [sofa(a.u, c) for c in ((236, 178, 48), (214, 74, 50), (84, 142, 96))]; sold = label(a.u, 'sold')
        scene('sofaA', 5.0, 43970, 3.0, .03, [a.stand(540, 1540)], look=WARM, speed=.5)
    if which == 'sofaB':        # hungry people buy less: he looks at the sofa, his stomach speaks, he goes home
        def show(im, t, u):
            put(im, seat, 70 * u, 74 * u, k=1.15, shadow=int(.5 * u))
            go = max(0, t - 3.7); x = 24 - 46 * min(1, go / 1.0) ** 1.6
            put(im, who[('worry', -1 if go else 1, int(t * 6) % 11 == 0)], x * u, (74 - (1.2 * abs(math.sin(t * 9)) if go else 0)) * u, k=1.12)
        a = Toon(960, 1.06, show, colour=(238, 226, 206), shade=(220, 204, 178))
        seat = sofa(a.u, (236, 178, 48)); who = {(m, l, b): guest(a.u, 4, m, l, b) for m in ('worry',) for l in (-1, 1) for b in (False, True)}
        a.text(50, 16, 'Nice sofa, but', size=11.4, font=ITAL)
        a.write(30, 42, 'grrr!', at=1.75, size=17, ink=RED, turn=6, dur=.3)
        scene('sofaB', 6.0, 43970, 3.0, .30, [a.stand(540, 1530)], look=WARM, speed=.5)
    if which == 'sofaC':        # the map of the shop: a restaurant among the beds
        def show(im, t, u):
            for i, (x, y) in enumerate([(14, 44), (38, 44), (62, 44), (86, 44), (14, 73), (86, 73), (14, 102), (38, 102), (62, 102), (86, 102)]):
                put(im, beds[i % 3], x * u, y * u, k=.98)
            q = pop(t, .95, .25)
            if q:
                d = ImageDraw.Draw(im); r = 15.5 * q; d.ellipse(((50 - r) * u, (73 - r) * u, (50 + r) * u, (73 + r) * u), fill=(255, 255, 255), outline=OUT, width=int(.7 * u)); d.ellipse(((50 - r * .68) * u, (73 - r * .68) * u, (50 + r * .68) * u, (73 + r * .68) * u), outline=(214, 208, 200), width=int(.5 * u))
                for x, y in ((46, 71), (54, 71), (50, 77)):
                    put(im, ball, x * u, y * u, k=.72 * q)
        a = Toon(980, 1.18, show, colour=(244, 238, 226), shade=(226, 216, 198))
        beds = [bed(a.u, c) for c in ((118, 164, 206), (232, 176, 84), (206, 128, 128))]; ball = meatball(a.u)
        a.text(50, 13, 'The shop', size=13, font=ITAL); a.write(50, 26.4, 'eat here, first', at=3.0, size=9, ink=RED, dur=.5)
        scene('sofaC', 6.6, 43970, 3.0, .478, [a.stand(540, 1540)], look=BAR, speed=.5)
    if which == 'cookieA':      # a cookie floats in front of the station's window
        def show(im, t, u):
            put(im, windows[int(t * 15) % len(windows)], 50 * u, 60 * u)
            put(im, disc.rotate(-t * 34, resample=Image.BICUBIC), (48 + 5 * math.sin(t * .9)) * u, (60 + 4 * math.cos(t * 1.1)) * u, k=1.12, shadow=int(.7 * u))
            for i, (x, y, z) in enumerate(((20, 30, 1.5), (82, 34, 1.2), (24, 92, 1.1), (78, 88, 1.6), (86, 62, .9))):
                d = ImageDraw.Draw(im); a, b = (x + 2 * math.sin(t * 1.3 + i)) * u, (y + 2.4 * math.cos(t * 1.1 + i * 2)) * u; d.ellipse((a - z * u, b - z * .8 * u, a + z * u, b + z * .8 * u), fill=(76, 44, 30) if i % 2 else (214, 152, 86), outline=OUT, width=int(.3 * u))
        a = Toon(980, 1.12, show, colour=(214, 222, 230), shade=(184, 194, 206))
        disc = cookie(a.u); windows = [porthole(a.u, i / 15, 36) for i in range(75)]
        scene('cookieA', 5.0, 43970, 3.0, .03, [a.stand(540, 1540)], look=WARM, speed=.5)
    if which == 'cookieB':      # down here eighteen minutes; up there, after twenty five, still raw
        def show(im, t, u):
            put(im, good, 27 * u, 88 * u, k=.86 * (pop(t, 1.3, .2) or .001), shadow=int(.4 * u)); put(im, pale, (73 + .8 * math.sin(t * 5)) * u, (88 + 1.2 * math.cos(t * 3)) * u, k=.86 * (pop(t, 3.0, .2) or .001), shadow=int(.4 * u))
        a = Toon(980, 1.12, show, colour=(255, 248, 232), shade=(238, 226, 200))
        good, pale = cookie(a.u), cookie(a.u, raw=True)
        a.text(27, 16, 'Down here', size=8, font=ITAL); a.text(73, 16, 'Up there', size=8, font=ITAL); a.line([(50, 8), (50, 104)], at=None, ink=(196, 184, 160), width=.5)
        a.change(27, 42, [(0, '0'), (.3, '4'), (.5, '8'), (.7, '12'), (.9, '15'), (1.1, '18')], size=24, ink=GREEN); a.change(73, 42, [(0, '0'), (2.0, '5'), (2.2, '10'), (2.4, '16'), (2.6, '21'), (2.8, '25')], size=24, ink=RED)
        a.text(27, 60, 'minutes', size=6.6, font=PRINT, ink=GREY); a.text(73, 60, 'minutes', size=6.6, font=PRINT, ink=GREY)
        a.write(73, 71, 'still raw', at=3.5, size=8.6, ink=RED, dur=.4)
        scene('cookieB', 6.2, 43970, 3.0, .30, [a.stand(540, 1535)], look=WARM, speed=.5)
    if which == 'cookieC':      # two hours in the oven, and they could smell it
        def show(im, t, u):
            q = min(1, t / 1.8); im2 = ovens[min(9, int(q * 9.99))]; put(im, im2, 50 * u, 70 * u, k=1.35, shadow=int(.5 * u))
            put(im, disc if q > .8 else pale, (46.1 + .5 * math.sin(t * 2)) * u, (69 + .6 * math.cos(t * 2.4)) * u, turn=t * 14, k=.80)
            if 2.3 < t:
                d = ImageDraw.Draw(im)
                for i, x in enumerate((36, 46, 56)):
                    pts = [((x + 2.2 * math.sin(t * 3 + i + j * .9)) * u, (41 - j * 2.0 * min(1, (t - 2.3) / .5)) * u) for j in range(8)]; d.line(pts, fill=(206, 122, 60), width=int(1.0 * u), joint='curve')
        a = Toon(980, 1.12, show, colour=(196, 208, 224), shade=(166, 182, 204))
        ovens = [oven(a.u, i / 9) for i in range(10)]; disc, pale = cookie(a.u), cookie(a.u, raw=True)
        a.change(50, 15, [(0, '0 min'), (.35, '25 min'), (.7, '60 min'), (1.05, '90 min'), (1.4, '2 hours')], size=14, ink=INK)
        a.write(78, 32, 'mmm!', at=2.7, size=12, ink=RED, turn=6, dur=.35)
        scene('cookieC', 5.4, 43970, 3.0, .478, [a.stand(540, 1535)], look=BAR, speed=.5)
    if which == 'cookieD':      # the desk of a hotel: a key, and a warm cookie
        def show(im, t, u):
            d = ImageDraw.Draw(im); d.rectangle((0, 74 * u, 100 * u, 104 * u), fill=(140, 88, 54)); d.rectangle((0, 74 * u, 100 * u, 79 * u), fill=(168, 110, 70)); d.line((0, 74 * u, 100 * u, 74 * u), fill=OUT, width=int(.6 * u))
            put(im, clerk[int(t * 5) % 17 == 0], 50 * u, 58 * u, k=1.16); d = ImageDraw.Draw(im); d.rectangle((0, 74 * u, 100 * u, 79 * u), fill=(168, 110, 70)); d.line((0, 74 * u, 100 * u, 74 * u), fill=OUT, width=int(.6 * u))
            q = pop(t, .5, .2)
            if q:
                put(im, room, 20 * u, 84 * u, turn=-6, k=.95 * q, shadow=int(.4 * u))
            z = min(1, max(0, (t - 2.5) / .6)); z = 1 - (1 - z) ** 2
            if 2.5 < t:
                put(im, warm, (64 + 0 * z) * u, (76 + 14 * z) * u, k=.62 + .34 * z, shadow=int(.5 * u)); d = ImageDraw.Draw(im)
                for i, x in enumerate((57, 64, 71)):
                    pts = [((x + 1.3 * math.sin(t * 3 + i + j * .9)) * u, (74 + 2 * z - j * 1.7) * u) for j in range(6)]; d.line(pts, fill=(255, 246, 226), width=int(.8 * u), joint='curve')
        a = Toon(980, 1.04, show, colour=(212, 196, 172), shade=(186, 166, 138))
        clerk = [guest(a.u, 2, 'smile', 0, b) for b in (False, True)]; room = key(a.u, '12'); warm = cookie(a.u)
        a.text(50, 16, 'Welcome', size=15, font=ITAL)
        scene('cookieD', 5.6, 43970, 3.0, .30, [a.stand(540, 1530)], look=WARM, speed=.5)
    if which == 'cronutA':      # half doughnut, half croissant; five dollars; two each
        def show(im, t, u):
            q = min(1, max(0, (t - 1.6) / .55)); q = 1 - (1 - q) ** 3
            put(im, dough, (34 + 16.2 * q) * u, 55 * u, k=1.2, shadow=int(.5 * u)); put(im, crois, (68 - 18.2 * q) * u, 61 * u, k=1.62, shadow=int(.5 * u))
            z = pop(t, 3.75, .2)
            if z:
                put(im, five, 26 * u, 92 * u, turn=-6, k=1.05 * z, shadow=int(.4 * u))
            z = pop(t, 4.6, .2)
            if z:
                put(im, two, 68 * u, 92 * u, turn=4, k=1.05 * z, shadow=int(.4 * u))
        a = Toon(980, 1.1, show, colour=(248, 206, 216), shade=(236, 178, 194))
        dough, crois = doughnut(a.u, 'left'), croissant(a.u, 'right'); five, two = label(a.u, '$5'), label(a.u, '2 each', (255, 255, 255), w=38)
        a.text(50, 17, 'New York, 2013', size=11, font=ITAL)
        scene('cronutA', 6.6, 43970, 3.0, .03, [a.stand(540, 1535)], look=WARM, speed=.5)
    if which == 'cronutB':      # five in the morning, a queue; by breakfast nothing is left
        def show(im, t, u):
            d = ImageDraw.Draw(im); dawn = min(1, t / 1.6); d.ellipse((72 * u, (9 + 6 * dawn) * u, 88 * u, (25 + 6 * dawn) * u), fill=tuple(int(a + (b - a) * dawn) for a, b in zip((250, 244, 214), (255, 200, 90))))
            for i, (x, n) in enumerate(((104, 5), (86, 0), (68, 3), (50, 1), (32, 2), (14, 4))):
                y = 90 + (1.2 * math.sin(t * 3 + i * 2)); put(im, line[(n, 'worry' if 2.35 < t else 'smile', int(t * 5 + i * 3) % 13 == 0)], (x - 3 * min(1, t / 3)) * u, y * u, k=.98)
        a = Toon(980, 1.06, show, colour=(58, 72, 120), shade=(38, 48, 88))
        line = {(n, m, b): guest(a.u, n, m, -1, b) for n in range(6) for m in ('smile', 'worry') for b in (False, True)}
        a.change(36, 20, [(0, '5:00'), (.35, '6:00'), (.7, '7:00'), (1.05, '8:00'), (2.0, '9:00')], size=17, ink=(255, 246, 222))
        a.write(48, 45, 'sold out', at=2.35, size=16, ink=(255, 206, 84), turn=4, dur=.35)
        a.write(50, 64, '$5, again for $100', at=4.0, size=8.8, ink=(255, 150, 130), turn=1, dur=.7)
        scene('cronutB', 6.4, 43970, 3.0, .478, [a.stand(540, 1535)], look=BAR, speed=.5)
    if which == 'cronutC':      # the week of a place: everything taken but one hour
        def show(im, t, u):
            d = ImageDraw.Draw(im); beat = .5 + .5 * math.sin(t * 6)
            for i in range(28):
                c, r = i % 7, i // 7; go = .05 + .022 * ((c * 5 + r * 3) % 17)
                x, y = (7.6 + c * 12.4) * u, (34 + r * 13.6) * u; box = (x, y, x + 10.6 * u, y + 11.4 * u)
                if (c, r) == (0, 2):
                    d.rounded_rectangle(box, 1.8 * u, fill=(255, 253, 248), outline=(206, 32, 38), width=int((.7 + .7 * beat * (1.2 < t)) * u))
                elif go < t:
                    d.rounded_rectangle(box, 1.8 * u, fill=((222, 122, 146), (236, 160, 176), (244, 188, 120))[(c + r * 2) % 3], outline=OUT, width=int(.4 * u))
        a = Toon(980, 1.08, show, colour=(250, 244, 230), shade=(232, 222, 200))
        a.text(50, 14, 'Your week', size=13.6, font=ITAL)
        for c, d in enumerate('MTWTFSS'):
            a.text(13 + c * 12.4, 29, d, size=6.4, font=PRINT, ink=GREY)
        a.write(54, 98, 'one hour', at=1.75, size=14, ink=RED, turn=2, dur=.4)
        scene('cronutC', 5.0, 43970, 3.0, .30, [a.stand(540, 1535)], look=WARM, speed=.5)
    if which == 'roastA':        # every Sunday of a year, sold in eleven minutes
        def show(im, t, u):
            d = ImageDraw.Draw(im); n = 0 if t < .35 else min(52, int((t - .35) / 1.55 * 52) + 1)
            for i in range(52):
                x, y = 9 + (i % 9) * 9.2, 33 + (i // 9) * 9.2
                gone = i < n
                d.rounded_rectangle((x * u, y * u, (x + 7.6) * u, (y + 7.6) * u), 1.2 * u, fill=(206, 52, 44) if gone else (255, 253, 248), outline=(150, 40, 34) if gone else (176, 160, 136), width=int(.45 * u))
                if gone:
                    d.line([((x + 2.0) * u, (y + 4.0) * u), ((x + 3.4) * u, (y + 5.5) * u), ((x + 5.8) * u, (y + 2.2) * u)], fill=(255, 255, 255), width=int(.85 * u), joint='curve')
        a = Toon(920, 1.12, show, colour=(252, 250, 244), shade=(222, 216, 204))
        a.text(50, 13, 'Sundays, 2026', size=11.4, font=ITAL)
        a.line([(9, 23.5), (91, 23.5)], at=None, ink=INK, width=.35)
        a.change(50, 98, [(0, '10:00')] + [(.35 + .141 * m, f'10:{m:02d}') for m in range(1, 12)], size=15, ink=RED)
        scene('roastA', 4.8, 43970, 3.0, .30, [a.stand(540, 1530)], look=WARM, speed=.5)
    if which == 'roastB':        # the alarm that everybody sets
        def show(im, t, u):
            q = math.sin(t * 46) * (1 if t % 1.1 < .8 else .12)
            put(im, clock, (50 + .5 * q) * u, 66 * u, turn=5.5 * q)
            d = ImageDraw.Draw(im)
            if t % 1.1 < .8:
                for sg in (-1, 1):
                    for r in (27, 32, 37):
                        d.arc(((50 - r) * u, (60 - r) * u, (50 + r) * u, (60 + r) * u), *((-24, 8) if sg > 0 else (172, 204)), fill=(214, 58, 48), width=int(1.1 * u))
        a = Toon(920, 1.06, show, colour=(208, 230, 240), shade=(176, 206, 220))
        clock = alarm(a.u)
        a.text(50, 15, '1 January, 10:00', size=9.6, font=ITAL)
        scene('roastB', 5.0, 43970, 3.0, .478, [a.stand(540, 1510)], look=BAR, speed=.5)
    if which == 'roastC':        # and nobody sets for the other days
        def show(im, t, u):
            put(im, clock, 50 * u, (68 + .5 * math.sin(t * 2.2)) * u, k=1 + .014 * math.sin(t * 2.2))
            for i in range(3):
                q = (t * .42 + i / 3) % 1
                a.f = ImageFont.truetype(str(HERE / 'fonts' / HAND), int((5 + 6 * q) * u))
                ImageDraw.Draw(im).text(((66 + 15 * q + 2 * math.sin(q * 9)) * u, (48 - 22 * q) * u), 'z', font=a.f, fill=(70, 86, 150), anchor='mm')
        a = Toon(920, 1.06, show, colour=(222, 222, 238), shade=(192, 192, 214))
        clock = alarm(a.u, 'asleep')
        a.text(40, 15, 'Monday', size=12.6, font=ITAL)
        scene('roastC', 5.0, 43970, 3.0, .30, [a.stand(540, 1510)], look=WARM, speed=.5)


def look(out, *wanted):
    """stories.py look OUT.jpg liftA:0,1.5 roastB:2 -> those papers at those seconds on one picture; nothing is filmed."""
    ims, kept, was, stand = [], [], globals()['scene'], Paper.stand
    globals()['scene'] = lambda *a, **k: None
    Paper.stand = lambda self, *a, **k: (kept.append(self), stand(self, *a, **k))[1]
    for w in wanted:
        name, _, at = w.partition(':'); draw(name)
        for t in (at or '0,2').split(','):
            im = kept[-1].face(float(t)).convert('RGB'); im.thumbnail((470, 540)); ims.append(im)
    Paper.stand, globals()['scene'] = stand, was
    sheet = Image.new('RGB', (sum(i.width + 6 for i in ims), max(i.height for i in ims)), (90, 90, 90)); x = 0
    for im in ims:
        sheet.paste(im, (x, 0)); x += im.width + 6
    sheet.save(out, quality=90)


if __name__ == '__main__':
    if sys.argv[1:2] == ['look']:
        look(*sys.argv[2:]); sys.exit()
    for name in sys.argv[1:]:
        draw(name)
