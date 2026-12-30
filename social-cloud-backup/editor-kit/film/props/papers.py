"""The papers drawn so far on the wooden counter of clip 43970: start from one of these. Each name is a clip: clips/NAME.mp4 and clips360/NAME.mp4 in $FILM.

    curl -fsS -o $FILM/clips/m43970.mp4 https://assets.mixkit.co/videos/43970/43970-1080.mp4
    python3 editor-kit/film/props/papers.py NAME ...        (Pillow, numpy, ffmpeg; about 20 seconds each)

A plan uses it like any clip:  V(0, 'inviteA', 0, z0=1, z1=1.05)
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paper import BLUE, GREEN, HAND, INK, PRINT, RED, Paper, scene

ITAL = 'baskerville-i.ttf'
GREY = (170, 152, 126)
WARM = 'brightness=0.03:contrast=1.15:saturation=1.1:gamma=1.25'
BAR = 'brightness=0.05:contrast=1.12:saturation=1.25:gamma=1.35'


HOURS = ['19:00', '20:00', '21:00', '22:00']


def book(name, day, hours=HOURS, names=(), seconds=5.0, start=3.0):
    """The page of the reservations: a day, four hours, the names written by hand as they come: [(row, 'Anna + 1', second or None)].
    Empty first, then a name: it says what we do without a word."""
    a = Paper(900, .98)
    a.text(50, 12, day, size=12.5, font=ITAL)
    a.line([(9, 21.5), (91, 21.5)], at=None, ink=INK, width=.35)
    for k, h in enumerate(hours):
        y = 35 + k * 16.5
        a.text(19, y, h, size=6.4, ink=(150, 132, 108))
        a.line([(31, y + 4.6), (91, y + 4.6)], at=None, ink=(196, 180, 154), width=.4)
        for row, words, at in names:
            if row == k:
                a.write(60, y - 1.5, words, at=at, size=11.5, turn=1.6, dur=.55)
    scene(name, seconds, 43970, start, .03, [a.stand(540, 1500)], look=WARM, speed=.5)


def draw(which):
    if which == 'cardA':
        a = Paper(880, .8)
        a.text(50, 20, '212 555 0142', size=10.6).write(50, 41, '212 555 0187', at=.28).write(50, 62, '212 555 0119', at=1.45, turn=-1.2)
        a.strike(20, at=-1).strike(41, at=1.08)
        scene('cardA', 3.6, 43970, 3.15, .478, [a.stand(540, 1440)])
    if which == 'inviteA':      # an invitation whose price goes up
        a = Paper(900, .98)
        a.text(50, 17, 'You are invited', size=9.6, font='baskerville-i.ttf', gap=.0).text(50, 29.5, 'to open one email address. Free.', size=4.5, gap=.02)
        a.line([(12, 39), (88, 39)], at=None, ink=(170, 152, 126), width=.35).text(50, 48, 'highest bid', size=4.6, gap=.02)
        a.change(50, 70, [(-1, '$20'), (.35, '$45'), (.65, '$70'), (.95, '$95'), (1.25, '$120'), (1.6, '$150')], size=22)
        scene('inviteA', 3.3, 43970, 3.15, .03, [a.stand(540, 1500)], look=WARM)
    if which == 'inviteB':
        a = Paper(900, .98)
        a.text(50, 17, 'You are invited', size=9.6, font='baskerville-i.ttf', gap=.0).text(50, 29.5, 'to open one email address. Free.', size=4.5, gap=.02)
        a.line([(12, 39), (88, 39)], at=None, ink=(170, 152, 126), width=.35).text(50, 48, 'highest bid', size=4.6, gap=.02)
        a.change(50, 70, [(-1, '$150'), (1.75, '$90'), (1.95, '$40'), (2.15, '$12'), (2.35, '$2')], size=22)
        scene('inviteB', 3.4, 43970, 3.05, .03, [a.stand(540, 1500)], look=WARM)

    def net(a, you, near, start, step=.12):
        a.dot(*you, 3.0, at=start, ink=RED)
        for n, p in enumerate(near):
            a.link(you, p, at=start + .12 + n * step, dur=.16)
            a.dot(*p, 2.0, at=start + .24 + n * step)
    if which == 'netA':          # you know three people; one of them knows everybody
        a = Paper(940, .98, colour=(248, 246, 241), shade=(214, 208, 198))
        you, friend = (28, 62), (65, 40)
        net(a, you, [(20, 42), (21, 83), (41, 84)], .1, .16)
        a.write(15, 63, 'you', at=.05, size=9.5, turn=0, ink=RED, dur=.2)
        a.link(you, friend, at=.95, dur=.22, ink=RED, width=1.3)
        a.dot(*friend, 3.6, at=1.12)
        around = [(friend[0] + 25 * math.cos(q) * (1 + .12 * math.sin(5 * q)), friend[1] + 24 * math.sin(q) * (1 + .1 * math.cos(3 * q))) for q in [-2.75, -2.25, -1.75, -1.2, -.65, -.1, .45, .98, 1.5]]
        for n, p in enumerate(around):
            a.link(friend, p, at=1.35 + n * .11, dur=.15)
            a.dot(*p, 2.0, at=1.46 + n * .11)
        a.write(69, 83, 'your friend', at=2.45, size=9, turn=0, dur=.35)
        scene('netA', 5.6, 43970, 3.05, .478, [a.stand(540, 1490)], look=BAR, flip=True, speed=.55)
    if which == 'boardA':        # the first dinner card, 1950: cardboard
        a = Paper(920, .64, colour=(205, 168, 118), shade=(164, 126, 80), radius=14)
        a.text(50, 11, 'NEW YORK, 1950', size=4.2, gap=.14).text(50, 28, 'Good for dinner', size=11.2, font='baskerville-i.ttf', gap=.0)
        a.line([(14, 38.5), (86, 38.5)], at=None, ink=(120, 86, 48), width=.4)
        a.text(50, 48, 'in 27 restaurants', size=5.6, gap=.02).text(50, 56.5, 'pay at the end of the month', size=4.2, gap=.02)
        scene('boardA', 4.6, 43970, 3.05, .30, [a.stand(540, 1400)], look=WARM, speed=.5)
    if which == 'boardB':        # how many people had one
        a = Paper(920, .64, colour=(205, 168, 118), shade=(164, 126, 80), radius=14)
        a.text(50, 12, 'people who had one', size=5.4, gap=.03)
        a.change(50, 36, [(-1, '200'), (2.6, '900'), (2.75, '2,400'), (2.9, '5,100'), (3.05, '9,800'), (3.2, '14,600'), (3.38, '20,000')], size=22, ink=(150, 20, 26))
        scene('boardB', 6.4, 43970, 3.0, .30, [a.stand(540, 1400)], look=WARM, speed=.5)
    PALE, COOL, SKY = (212, 202, 184), (198, 208, 216), (178, 190, 200)
    def two(ink):
        top, low = Paper(860, .40, colour=(226, 233, 238), shade=(188, 199, 209), seed=5), Paper(900, .40, seed=9)
        for r in (0, 1):
            for c in range(4):
                top.circle(17 + c * 22, 12 + r * 16.5, 6.6, ink=(130, 144, 156) if ink else COOL, width=.6)
            for c in range(5):
                low.circle(12 + c * 19, 12 + r * 16.5, 6.6, ink=(150, 136, 116) if ink else PALE, width=.6)
        return top, low
    AT = lambda top, low: [top.stand(540, 1096, lean=.012), low.stand(540, 1480, lean=.012)]
    if which == 'stampA':        # two loyalty cards: both need eight more
        top, low = two(True)
        low.stamp(12, 12, 6.6, at=2.75).stamp(31, 12, 6.6, at=3.2)
        scene('stampA', 6.2, 43970, 3.0, .478, AT(top, low), look=BAR, speed=.5)
    if which == 'stampB':        # how many people finished them
        top, low = two(False)
        low.stamp(12, 12, 6.6, at=None).stamp(31, 12, 6.6, at=None)
        top.write(50, 20.5, '19 out of 100', at=.9, size=14.2, ink=BLUE, turn=2, dur=.5)
        low.write(52, 28, '34 out of 100', at=2.9, size=14.2, ink=BLUE, turn=1, dur=.5)
        scene('stampB', 5.6, 43970, 3.0, .478, AT(top, low), look=BAR, speed=.5)

    if which == 'sumA':          # what an empty table costs, written by hand
        a = Paper(900, .98)
        a.write(46, 12, 'one empty table', at=-1, size=8.6, turn=1)
        a.write(40, 28, '3 evenings a week', at=.55, size=8.6, turn=1, dur=.4).write(30, 42, '\u00d7 100 \u20ac', at=1.25, size=8.6, turn=1, dur=.3).write(34, 56, '\u00d7 52 weeks', at=1.8, size=8.6, turn=1, dur=.35)
        a.line([(10, 65.5), (90, 64)], at=2.35, dur=.2, width=1.1, ink=BLUE)
        a.write(50, 80, '15,600 \u20ac', at=2.6, size=17, turn=1, ink=RED, dur=.45)
        scene('sumA', 6.4, 43970, 3.0, .03, [a.stand(540, 1500)], look=WARM, speed=.5)
    if which == 'sumB':          # the same paper, already full: the first frame of the film
        a = Paper(900, .98)
        a.write(46, 12, 'one empty table', at=None, size=8.6, turn=1)
        a.write(40, 28, '3 evenings a week', at=None, size=8.6, turn=1).write(30, 42, '\u00d7 100 \u20ac', at=None, size=8.6, turn=1).write(34, 56, '\u00d7 52 weeks', at=None, size=8.6, turn=1)
        a.line([(10, 65.5), (90, 64)], at=None, width=1.1, ink=BLUE)
        a.write(50, 80, '15,600 \u20ac', at=None, size=17, turn=1, ink=RED)
        a.line([(22, 70.5), (78, 69)], at=9, dur=.2, width=1.1, ink=RED)
        scene('sumB', 3.6, 43970, 3.3, .03, [a.stand(540, 1500)], look=WARM, speed=.6)
    if which == 'starsA':        # three stars, given back
        a = Paper(900, .74)
        a.text(50, 12, 'the highest mark a restaurant can get', size=4.4, gap=.02)
        for x in (22, 50, 78): a.stamp(x, 36, 12, at=None)
        a.line([(6, 45), (94, 27)], at=1.0, dur=.28, width=2.0, ink=INK)
        a.write(50, 62, 'no, thank you', at=1.7, size=12.5, ink=BLUE, turn=1.5, dur=.6)
        scene('starsA', 5.0, 43970, 3.05, .30, [a.stand(540, 1450)], look=WARM, speed=.5)
    if which == 'bulliA':        # two million asked, eight thousand sat down
        a = Paper(900, .98)
        a.text(50, 13, 'asked for a table', size=5.4, gap=.02)
        a.change(50, 30, [(-1, '900,000'), (.25, '1,300,000'), (.45, '1,700,000'), (.7, '2,000,000')], size=15.5, ink=INK)
        a.line([(12, 46), (88, 46)], at=None, ink=GREY, width=.35)
        a.text(50, 57, 'sat down', size=5.4, gap=.02, at=1.9).text(50, 76, '8,000', size=24, ink=RED, at=2.1)
        scene('bulliA', 6.0, 43970, 3.0, .03, [a.stand(540, 1500)], look=WARM, speed=.5)
    if which == 'whiteA':        # a dinner whose place is a secret
        a = Paper(900, .98, colour=(250, 249, 246), shade=(221, 218, 212))
        a.text(50, 17, 'Dinner tonight', size=11, font=ITAL, gap=.0)
        a.line([(12, 29), (88, 29)], at=None, ink=GREY, width=.35)
        a.text(50, 40, 'Wear: white', size=5.8, gap=.02).text(50, 51, 'Bring: a table, chairs, food', size=5.8, gap=.02).text(50, 62, 'Where:', size=5.8, gap=.02)
        a.write(50, 78, "we won't say", at=.7, size=12, ink=RED, turn=1.5, dur=.7)
        scene('whiteA', 5.0, 43970, 3.0, .478, [a.stand(540, 1500)], look=BAR, speed=.5)

    if which == 'bookA':         # Tuesday, and nobody
        book('bookA', 'Tuesday')
    if which == 'bookB':         # the same page, and somebody comes with a friend
        book('bookB', 'Tuesday', names=[(1, 'Anna + 1', .45)])
    if which == 'bookT':         # Tuesday after lunch, the hours of the spa, shop and tattoo gifts
        book('bookT', 'Tuesday', hours=('13:00', '14:00', '15:00', '16:00'), names=[(1, 'Anna + 1', .45)])


if __name__ == '__main__':
    for name in sys.argv[1:]:
        draw(name)
