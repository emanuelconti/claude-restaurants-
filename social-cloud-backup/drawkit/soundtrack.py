"""The sound of a drawn Reel, written in code: the voice, the noises of what happens, and a music that follows the story.

In the .json of a scene:
  "fx":    [{"s": "pop", "at": "nope/explode+0.4", "gain": 1, "pan": 0}, {"s": "wind", "at": 0, "to": "boil"}]
  "music": {"bpm": 100, "parts": [["hook", "tense", "Dm"], ["man", "sly", "Gm"], ["robots", "hope", "F"]], "gain": 1}
Every noise is a function below with the same name; "to" gives it a length. Only numpy, no samples, no rights to ask for.
"""
import subprocess
import wave

import numpy as np

SR = 44100
rng = np.random.default_rng(11)


def T(d):
    return np.arange(max(2, int(d * SR))) / SR


def env(n, a=0.005, r=0.05):
    e, k, j = np.ones(n), max(1, int(a * SR)), max(1, int(r * SR))
    e[:k] = np.linspace(0, 1, k)[:n] if k <= n else np.linspace(0, 1, n)
    e[-min(j, n):] *= np.linspace(1, 0, min(j, n))
    return e


def sweep(f):
    return np.sin(2 * np.pi * np.cumsum(f) / SR)


def band(d, lo, hi, width=0.55):
    """Noise that moves from the pitch `lo` to the pitch `hi` (numbers or curves): the sound of air."""
    n = int(d * SR)
    x, out, w, hop = rng.normal(0, 1, n + 6144), np.zeros(n + 6144), np.hanning(2048), 512
    f = np.fft.rfftfreq(2048, 1 / SR)[1:]
    for i in range(0, n + 4096, hop):
        c = lo * (hi / lo) ** min(1, max(0, i - 1024) / max(1, n))
        s = np.fft.rfft(x[i:i + 2048] * w)
        s[1:] *= np.exp(-(np.log2(f / c) / width) ** 2)
        s[0] = 0
        out[i:i + 2048] += np.fft.irfft(s, 2048) * w
    y = out[2048:2048 + n]              # the first window comes in slowly: a hit must not
    return y / max(1e-6, np.abs(y).max())


# ---------- noises ----------
def whoosh(d=0.6):
    t = T(d)
    return band(d, 260, 1900, 0.7)[:len(t)] * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2 * 0.55


def suck(d=0.5):
    t = T(d)
    return band(d, 1700, 320, 0.7)[:len(t)] * (t / d) ** 2.2 * env(len(t), 0.01, 0.03) * 0.5


def air(d=1.2):
    t = T(d)
    return band(d, 3400, 1500, 0.8)[:len(t)] * np.exp(-t * 2.4 / d) * env(len(t), 0.012, 0.2) * 0.5


def wind(d=4):
    t = T(d)
    slow = np.interp(t, np.linspace(0, d, max(3, int(d * 1.4))), rng.uniform(0.35, 1, max(3, int(d * 1.4))))
    return (band(d, 210, 260, 0.6)[:len(t)] * 0.75 + band(d, 620, 520, 0.35)[:len(t)] * 0.3) * slow * env(len(t), 0.35, 0.4) * 0.34


def bubble(d=0.07, f=520):
    t = T(d)
    return sweep(f * (1 + 1.5 * (t / d) ** 1.6)) * np.exp(-t * 26) * env(len(t), 0.003, 0.02)


def boil(d=2, start=5, end=46):
    n = int(d * SR)
    y, t = np.zeros(n + SR), 0.0
    while t < d:
        u = t / d
        b = bubble(rng.uniform(0.035, 0.1), rng.uniform(260, 900)) * rng.uniform(0.25, 0.8) * (0.55 + 0.45 * u)
        i = int(t * SR)
        y[i:i + len(b)] += b
        t += rng.exponential(1 / (start + (end - start) * u * u))
    y = y[:n]
    return (y + band(d, 420, 700, 0.8)[:n] * np.linspace(0, 0.12, n)) * env(n, 0.02, 0.12) * 0.62


def pop(d=0.35):
    t = T(d)
    return (sweep(190 * np.exp(-t * 26) + 58) * np.exp(-t * 13) + band(d, 2600, 900, 1.3)[:len(t)] * np.exp(-t * 42) * 0.8) * env(len(t), 0.001, 0.05)


def stretch(d=0.6):
    t = T(d)
    f = 330 * (3.1 ** (t / d)) * (1 + 0.02 * np.sin(2 * np.pi * 23 * t))
    return (sweep(f) + 0.35 * sweep(2 * f)) * env(len(t), 0.05, 0.02) * (0.25 + 0.75 * t / d) * 0.16


def ice(d=0.6):
    n = int(d * SR)
    y, t = np.zeros(n + SR), 0.0
    while t < d:
        q = T(0.05)
        g = np.sin(2 * np.pi * rng.uniform(2600, 7200) * q) * np.exp(-q * rng.uniform(90, 200)) * rng.uniform(0.1, 0.5)
        i = int(t * SR)
        y[i:i + len(g)] += g
        t += rng.exponential(0.013)
    return y[:n] * np.linspace(0.3, 1, n) * env(n, 0.01, 0.04) * 0.55


def shatter(d=0.8):
    n = int(d * SR)
    y = np.zeros(n + SR)
    for _ in range(70):
        q = T(rng.uniform(0.06, 0.3))
        g = np.sin(2 * np.pi * rng.uniform(1800, 7600) * q) * np.exp(-q * rng.uniform(14, 60)) * rng.uniform(0.05, 0.3)
        i = int(rng.exponential(0.09) * SR) % n
        y[i:i + len(g)] += g
    return (y[:n] + band(d, 5200, 3000, 1)[:n] * np.exp(-T(d)[:n] * 24) * 0.8) * env(n, 0.001, 0.1) * 0.5


def tick(d=0.09, f=1900):
    t = T(d)
    return (np.sin(2 * np.pi * f * t) * np.exp(-t * 130) + 0.6 * np.sin(2 * np.pi * f * 0.47 * t) * np.exp(-t * 70)) * env(len(t), 0.0008, 0.02) * 0.6


def clock(d=3, every=0.87, last=None):
    """A clock for d seconds; `last` is the distance between the ticks at the end, when it runs."""
    y, t, k = np.zeros(int(d * SR) + SR), 0.0, 0
    while t < d - 0.02:
        g = tick(f=2100 if k % 2 == 0 else 1650)
        i = int(t * SR)
        y[i:i + len(g)] += g
        t += every if last is None else every * (last / every) ** (t / d)
        k += 1
    return y[:int(d * SR)]


def beat(d=0.5):
    t = T(d)
    a = sweep(38 + 46 * np.exp(-t * 34)) * np.exp(-t * 13)
    b = np.roll(sweep(36 + 38 * np.exp(-t * 34)) * np.exp(-t * 15), int(0.19 * SR)) * 0.7
    b[:int(0.19 * SR)] = 0
    return (a + b) * env(len(t), 0.002, 0.06)


def heart(d=4, bpm=96, end=None):
    y, t = np.zeros(int(d * SR) + SR), 0.0
    while t < d - 0.1:
        g = beat()
        i = int(t * SR)
        y[i:i + len(g)] += g
        t += 60 / (bpm + ((end or bpm) - bpm) * t / d)
    return y[:int(d * SR)] * 0.95


def boom(d=1.6):
    t = T(d)
    return (sweep(34 + 44 * np.exp(-t * 9)) * np.exp(-t * 2.6) + band(d, 240, 90, 1)[:len(t)] * np.exp(-t * 7) * 0.35) * env(len(t), 0.002, 0.3) * 0.95


def thump(d=0.6):
    t = T(d)
    return (sweep(44 + 60 * np.exp(-t * 28)) * np.exp(-t * 9) + band(d, 700, 200, 1.1)[:len(t)] * np.exp(-t * 22) * 0.5) * env(len(t), 0.001, 0.08)


def down(d=0.9):
    t = T(d)
    f = 360 * (0.13 ** (t / d))
    return sum(sweep(f * k) / k for k in (1, 2, 3, 4)) * env(len(t), 0.01, 0.25) * (1 - 0.6 * t / d) * 0.3


def alarm(d=1.5):
    t = T(d)
    f = np.where((t * 3.2) % 1 < 0.5, 740, 555)
    return (sweep(f) + 0.3 * sweep(3 * f)) * env(len(t), 0.02, 0.1) * 0.14


def film(d=3):
    y = np.zeros(int(d * SR) + SR)
    for k in range(int(d * 18)):
        g = band(0.02, 1500, 900, 0.8) * np.exp(-np.arange(882) / SR * 240) * rng.uniform(0.5, 1)
        i = int(k / 18 * SR)
        y[i:i + len(g)] += g
    return y[:int(d * SR)] * env(int(d * SR), 0.15, 0.2) * 0.16


def gasp(d=0.42):
    t = T(d)
    return band(d, 900, 2600, 0.6)[:len(t)] * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.3 * 0.42


def servo(d=1.2):
    t = T(d)
    f = 150 + 120 * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.7 + 4 * np.sin(2 * np.pi * 31 * t)
    return (sweep(f) + 0.5 * sweep(2.01 * f) + 0.25 * sweep(5 * f)) * env(len(t), 0.06, 0.12) * 0.11


def hello(d=0.46, up=1):
    t = T(d)
    f = np.interp(t, [0, 0.12, 0.17, 0.3, d], [620, 940, 760, 1180, 1500 if up else 700])
    return (sweep(f) + 0.2 * sweep(2 * f)) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 9 * t))) * env(len(t), 0.01, 0.08) * 0.2


def chime(d=2.2, note=81):
    t, f = T(d), 440 * 2 ** ((note - 69) / 12)
    return (np.sin(2 * np.pi * f * t) + 0.45 * np.sin(2 * np.pi * 2.01 * f * t) * np.exp(-t * 3) + 0.2 * np.sin(2 * np.pi * 3.02 * f * t) * np.exp(-t * 6)) * np.exp(-t * 2.4) * env(len(t), 0.002, 0.2) * 0.3


def shine(d=1.6, note=76):
    y = np.zeros(int(d * SR) + 3 * SR)
    for k, m in enumerate((0, 4, 7, 12, 16)):
        g = chime(1.4, note + m)
        i = int(k * 0.055 * SR)
        y[i:i + len(g)] += g
    return y[:int(d * SR)] * 0.7


def riser(d=1.2):
    t = T(d)
    return (band(d, 300, 3600, 0.7)[:len(t)] * 0.5 + sweep(110 * 4 ** (t / d)) * 0.2) * (t / d) ** 2 * env(len(t), 0.05, 0.02)


def water(d=2):
    n = int(d * SR)
    y, t = np.zeros(n + SR), 0.0
    while t < d:
        b = bubble(rng.uniform(0.02, 0.06), rng.uniform(700, 2100)) * rng.uniform(0.05, 0.3)
        i = int(t * SR)
        y[i:i + len(b)] += b
        t += rng.exponential(1 / 48)
    return (y[:n] + band(d, 2400, 2100, 1.1)[:n] * 0.16) * env(n, 0.12, 0.2) * 0.6


def rub(d=1.5, rate=1.6):
    """Fingers in wet hair: soft strokes, `rate` a second."""
    t = T(d)
    return band(d, 2100, 1700, 0.8)[:len(t)] * (0.5 - 0.5 * np.cos(2 * np.pi * rate * t)) ** 1.6 * env(len(t), 0.05, 0.1) * 0.34


def zap(d=0.3):
    t = T(d)
    return sweep(2400 * np.exp(-t * 9) + 300) * np.exp(-t * 11) * env(len(t), 0.002, 0.05) * 0.3


def snore(d=1.2):
    t = T(d)
    return band(d, 180, 120, 0.7)[:len(t)] * (0.55 + 0.45 * np.sin(2 * np.pi * 26 * t)) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.5 * 0.5


def slam(d=0.5):
    t = T(d)
    return (sweep(70 + 90 * np.exp(-t * 40)) * np.exp(-t * 12) + band(d, 1600, 500, 1.2)[:len(t)] * np.exp(-t * 30) * 0.6) * env(len(t), 0.001, 0.08) * 0.9


def yawn(d=2.6, pitch=290):
    """A breath in and a long 'aaah' that goes down. pitch: a woman 290, a man 150, a dog 620."""
    t = T(d)
    v = np.clip((t / d - 0.4) / 0.6, 0, 1)
    f0 = pitch * (1.22 - 0.62 * v) * (1 + 0.012 * np.sin(2 * np.pi * 5.2 * t))
    ph, y = 2 * np.pi * np.cumsum(f0) / SR, np.zeros(len(t))
    grow = pitch / 290
    for k in range(1, 16):
        a = sum(g * np.exp(-((k * f0 - f * grow ** 0.35) / w) ** 2) for f, w, g in ((760, 190, 1.0), (1180, 230, 0.55), (2750, 420, 0.16)))
        y += a * np.sin(k * ph)
    shape = v ** 0.35 * (1 - v) ** 0.9 * 1.7
    breath = band(d, 700, 1900, 0.8)[:len(t)] * np.sin(np.pi * np.clip(t / d / 0.44, 0, 1)) ** 1.4 * 0.34
    return (y * shape * 0.5 + breath + band(d, 1300, 600, 0.9)[:len(t)] * shape * 0.12) * env(len(t), 0.05, 0.15) * 0.62


def steps(d=2, rate=4, metal=0, flop=0):
    """Feet on a track, `rate` a second: sneakers, metal, or flip-flops."""
    y, t, k = np.zeros(int(d * SR) + SR), 0.0, 0
    while t < d - 0.03:
        q = T(0.12)
        if flop:
            g = band(0.12, 1300 if k % 2 else 1700, 700, 1.0)[:len(q)] * np.exp(-q * 75) * 0.8 + np.sin(2 * np.pi * 150 * q) * np.exp(-q * 60) * 0.4
        elif metal:
            g = (np.sin(2 * np.pi * (190 + 14 * (k % 2)) * q) * np.exp(-q * 42) + 0.35 * np.sin(2 * np.pi * 1130 * q) * np.exp(-q * 90)) * 0.5
        else:
            g = sweep(80 + 60 * np.exp(-q * 60)) * np.exp(-q * 38) * 0.6 + band(0.12, 900, 500, 1.0)[:len(q)] * np.exp(-q * 90) * 0.35
        i = int(t * SR)
        y[i:i + len(g)] += g * env(len(g), 0.001, 0.02) * (1 if k % 2 else 0.85)
        t += 1 / rate
        k += 1
    return y[:int(d * SR)] * 0.6


def crowd(d=3):
    """Many people far away: no words, a wave that breathes."""
    t = T(d)
    slow = np.interp(t, np.linspace(0, d, max(3, int(d * 3))), rng.uniform(0.55, 1, max(3, int(d * 3))))
    return (band(d, 760, 900, 0.75)[:len(t)] + 0.6 * band(d, 1500, 1700, 0.5)[:len(t)]) * slow * env(len(t), 0.25, 0.4) * 0.16


def screech(d=0.5):
    t = T(d)
    f = 1050 - 260 * t / d + 24 * np.sin(2 * np.pi * 46 * t)
    return (sweep(f) + 0.5 * sweep(1.51 * f)) * env(len(t), 0.02, 0.05) * 0.13 + band(d, 2600, 1600, 0.5)[:len(t)] * env(len(t), 0.02, 0.05) * 0.16
def boing(d=0.7, f=150):
    """A spring that shoots out and trembles."""
    t = T(d)
    return np.tanh(2.2 * sweep(f * (1 + 1.5 * np.clip(t / 0.16, 0, 1)) + 46 * np.sin(2 * np.pi * 17 * t) * np.exp(-t * 4))) * np.exp(-t * 4.6) * env(len(t), 0.004, 0.1) * 0.5


def ding(d=1.4, note=84):
    """The bell of a lift: two tones, the second lower."""
    t = T(d)
    one = lambda m, at: np.where(t >= at, np.sin(2 * np.pi * 440 * 2 ** ((m - 69) / 12) * (t - at)) * np.exp(-np.maximum(0, t - at) * 4.2), 0)  # noqa: E731
    return (one(note, 0) + 0.35 * one(note + 12, 0) + 0.8 * one(note - 4, 0.22)) * env(len(t), 0.003, 0.2) * 0.32


def clink(d=0.7, note=93):
    """Two glasses that touch."""
    t = T(d)
    return sum(a * np.sin(2 * np.pi * 440 * 2 ** ((note - 69) / 12) * r * t) * np.exp(-t * k) for r, a, k in ((1, 0.6, 9), (1.51, 0.4, 12), (2.32, 0.3, 17), (3.1, 0.2, 26))) * env(len(t), 0.001, 0.05) * 0.4


def crunch(d=0.24):
    """A bite."""
    t = T(d)
    return band(d, 2600, 900, 1.2)[:len(t)] * (0.35 + 0.65 * (rng.random(len(t) // 420 + 2).repeat(420)[:len(t)] > 0.5)) * np.exp(-t * 11) * env(len(t), 0.002, 0.04) * 0.9


def murmur(d=3):
    """People who talk in a full room, no words."""
    t = T(d)
    y = sum(band(d, f, f * 1.1, 0.5)[:len(t)] * (0.5 + 0.5 * np.sin(2 * np.pi * r * t + q)) ** 2 for f, r, q in ((260, 2.1, 0), (420, 3.3, 1), (640, 2.7, 2), (900, 4.1, 3)))
    return y * env(len(t), 0.2, 0.3) * 0.22


def meow(d=0.6):
    t = T(d)
    f = 520 + 330 * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.8
    return (sweep(f) + 0.5 * sweep(2 * f) + 0.25 * sweep(3 * f)) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.7 * 0.22


NOISES = {k: v for k, v in globals().items() if callable(v) and k not in ('T', 'env', 'sweep', 'band')}

# ---------- music ----------
NOTE = dict(C=0, Db=1, D=2, Eb=3, E=4, F=5, Gb=6, G=7, Ab=8, A=9, Bb=10, B=11)


def chord(name):
    root = NOTE[name.rstrip('m79s')]
    third = 3 if name.rstrip('79s').endswith('m') else 5 if name.endswith('s') else 4
    return [root, root + third, root + 7]


def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


def pad(notes, d, bright=4):
    t = T(d)
    y = np.zeros((2, len(t)))
    for m in notes:
        for j, det in enumerate((-0.07, 0.0, 0.07)):
            f = hz(m + det)
            v = sum(np.sin(2 * np.pi * f * k * t + rng.uniform(0, 6)) / k ** 1.35 * np.exp(-k / bright) for k in range(1, 9) if f * k < 9000)
            y[0] += v * (1.2 - 0.4 * j)
            y[1] += v * (0.4 + 0.4 * j)
    return y * env(len(t), min(0.5, d / 3), min(0.6, d / 3)) / (len(notes) * 4)


def pluck(m, d=0.5, bright=5):
    t, f = T(d), hz(m)
    return sum(np.sin(2 * np.pi * f * k * t) / k * np.exp(-t * (3.2 + 2.4 * k)) * np.exp(-k / bright) for k in range(1, 9) if f * k < 9000) * env(len(t), 0.003, 0.04)


def kick(d=0.32):
    t = T(d)
    return sweep(43 + 80 * np.exp(-t * 34)) * np.exp(-t * 10) * env(len(t), 0.001, 0.05)


STYLES = {
    # pad level, bass every (beats), bass level, arpeggio every (beats), its level, octave, kick beats of 4, its level
    'tense': (0.55, 0.5, 0.55, 0.5, 0.10, 12, (0, 2), 0.55), 'sly': (0.35, 1.0, 0.6, 0.5, 0.17, 0, (0,), 0.35), 'still': (0.75, 4.0, 0.35, 1.0, 0.13, 12, (), 0),
    'hope': (0.6, 1.0, 0.45, 0.5, 0.2, 12, (0, 2), 0.4), 'warm': (0.5, 1.0, 0.45, 0.5, 0.22, 0, (0, 2), 0.38), 'curious': (0.35, 1.0, 0.45, 0.5, 0.24, 12, (0, 2.5), 0.4), 'none': (0, 4, 0, 4, 0, 0, (), 0)}
WALK = {'m': [0, -4, 3, -2], 'M': [0, -3, 5, 7]}      # where the bass goes, bar after bar, in a minor and in a major part


def music(spec, total, moment, times):
    n = int(total * SR) + SR
    out, b = np.zeros((2, n)), 60 / spec.get('bpm', 100)
    parts = [(moment(a, times), s, c) for a, s, c in spec['parts']]

    def put(y, at, gain=1.0, pan=0.0):
        i = int(at * SR)
        y = np.stack([y * (1 - pan), y * (1 + pan)]) if y.ndim == 1 else y
        y = y[:, :max(0, n - i)]
        out[:, i:i + y.shape[1]] += y * gain
    for k, (a, style, name) in enumerate(parts):
        end = parts[k + 1][0] if k + 1 < len(parts) else total
        pl, be, bl, ae, al, octave, kicks, kl = STYLES[style]
        minor = 'm' if name.endswith('m') else 'M'
        base, bar, t = chord(name), 0, a
        while t < end - 0.05:
            d = min(4 * b, end - t)
            shift = WALK[minor][bar % 4]
            now = base if shift == 0 else ([base[0] + shift, base[0] + shift + (4 if minor == 'm' and shift != 0 else 3 if shift == -3 else 4), base[0] + shift + 7])
            if pl:
                put(pad([48 + x for x in now] + [60 + now[0]], d + 0.5, 3.4 if style in ('tense', 'still') else 5), t, pl * 0.5)
            for s in np.arange(0, d / b - 0.01, be) if bl else []:
                put(pluck(36 + now[0] % 12, min(0.6, be * b + 0.1), 2.6), t + s * b, bl * (0.9 if s % 1 == 0 else 0.6))
            for j, s in enumerate(np.arange(0, d / b - 0.01, ae)) if al else []:
                put(pluck(60 + octave + now[(j * 2 + bar) % 3] + (12 if j % 4 == 3 else 0), 0.55, 4), t + s * b, al, 0.45 if j % 2 else -0.45)
            for s in kicks:
                if s * b < d - 0.05:
                    put(kick(), t + s * b, kl)
            t += 4 * b
            bar += 1
    return out[:, :int(total * SR)]


def room(x, seconds=1.5, wet=0.2):
    n = int(seconds * SR)
    k = np.random.default_rng(3).normal(0, 1, (2, n)) * np.exp(-np.arange(n) / SR * 5.2 / seconds)
    k = np.stack([np.convolve(q, np.ones(9) / 9, 'same') for q in k])
    size = 1 << int(np.ceil(np.log2(x.shape[1] + n)))
    y = np.fft.irfft(np.fft.rfft(x, size) * np.fft.rfft(k / np.sqrt((k ** 2).sum(1, keepdims=True)), size), size)[:, :x.shape[1]]
    return x + wet * y


def make(spec, times, talk, wav, moment):
    total = times['total']
    n = int(total * SR)
    voice, fx = np.zeros(n + SR), np.zeros((2, n + SR))
    for at, a, sr in talk:
        x = np.interp(np.arange(int(len(a) * SR / sr)) * sr / SR, np.arange(len(a)), a)
        loud = np.sqrt(np.mean(x[np.abs(x) > 0.02 * np.abs(x).max()] ** 2))
        x = np.tanh(x * (0.15 / max(1e-6, loud)) * 1.15) / 1.05
        i = int(at * SR)
        voice[i:i + len(x)] += x[:max(0, n + SR - i)]
    for e in spec.get('fx', []):
        a = moment(e['at'], times)
        args = {k: v for k, v in e.items() if k not in ('s', 'at', 'to', 'gain', 'pan')}
        if 'to' in e:
            args['d'] = moment(e['to'], times) - a
        y = NOISES[e['s']](**args) * e.get('gain', 1)
        i, p = max(0, int(a * SR)), e.get('pan', 0)
        y = y[:max(0, n + SR - i)]
        fx[0, i:i + len(y)] += y * (1 - p)
        fx[1, i:i + len(y)] += y * (1 + p)
    m = np.zeros((2, n))
    if spec.get('music'):
        m = music(spec['music'], total, moment, times)
        m = m / max(1e-6, np.abs(m).max()) * 0.27 * spec['music'].get('gain', 1)
    # the music makes room for the voice
    hop = 441
    lvl = np.sqrt(np.convolve(voice[:n] ** 2, np.ones(2205) / 2205, 'same'))[::hop]
    duck, g = np.zeros(len(lvl)), 0.0
    for i, v in enumerate(lvl):
        want = min(1, v / 0.05)
        g += (want - g) * (0.35 if want > g else 0.035)
        duck[i] = g
    duck = np.interp(np.arange(n), np.arange(len(duck)) * hop, duck)
    bed = room(m * (1 - 0.6 * duck) + fx[:, :n] * 0.42 * (1 - 0.48 * duck), 1.4, 0.15)
    y = bed + voice[:n] * 0.92
    k = int(0.35 * SR)
    y[:, -k:] *= np.linspace(1, 0, k)
    y = np.tanh(y * 0.95)
    with wave.open(str(wav) + '.raw.wav', 'wb') as f:
        f.setnchannels(2)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes((np.clip(y, -1, 1).T * 32000).astype('<i2').tobytes())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(wav) + '.raw.wav', '-af', 'highpass=f=32,loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', str(SR), str(wav)], check=True)
    return dict(voice=voice[:n], bed=bed)
