"""The papers of the stories told on 30 and 31 December and in the first days of January: open one, change the words, make yours. Their stories are told: never again on the same account.

    python3 editor-kit/film/props/stories.py NAME ...    -> clips/NAME.mp4 and clips360/NAME.mp4 in $FILM (needs clips/m43970.mp4, see papers.py)
"""
import math
import random
import sys

from things import *

CREAM = (246, 236, 216)
PHOTO = dict(colour=(252, 251, 247), shade=(226, 222, 212), radius=3)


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
    # NEXT


if __name__ == '__main__':
    for name in sys.argv[1:]:
        draw(name)
