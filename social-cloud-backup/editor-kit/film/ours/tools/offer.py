"""offer.py KIND ...: the film of the friend's phone (gift-KIND.mp4) with our own line in place of its title, 3.4 seconds: offer-KIND.mp4.

    python3 editor-kit/film/ours/tools/offer.py re cb ho gy sa we sh ta

"With SocialPerks, your best clients invite a friend": the picture is our own page while the gift opens (filmgift.mjs), only faster, and the words are in the page's own letters."""
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

OURS = Path(__file__).resolve().parents[1]
FONTS = OURS.parent / 'props' / 'fonts'
W, H, FPS = 1080, 1920, 30
LONG = 3.4
LINES = [('With SocialPerks,', 'baskerville.ttf'), ('your best clients', 'baskerville.ttf'), ('invite a friend', 'baskerville-i.ttf')]     # the name first: it answers the last line of the story
SIZE, TOP, STEP = 76, 118, 94


def when(t):
    """Second of the first film for second t of this one: the box for a moment, then it opens quickly, then the card stays."""
    if t < .35:
        return 1.2 + t
    if t < 2.35:
        return 1.55 + (t - .35) * 1.72
    return min(7.2, 4.99 + (t - 2.35))


def main(kind):
    src, out = OURS / f'gift-{kind}.mp4', OURS / f'offer-{kind}.mp4'
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(src), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    film = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    fonts = [ImageFont.truetype(str(FONTS / f), SIZE) for _, f in LINES]
    mask = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(mask)
    for i, (words, _) in enumerate(LINES):
        d.text(((W - d.textlength(words, font=fonts[i])) / 2, TOP + i * STEP), words, font=fonts[i], fill=255)
    mask = np.asarray(mask, np.float32)[..., None] / 255
    make = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                             '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p', str(out)], stdin=subprocess.PIPE)
    for n in range(round(LONG * FPS)):
        f = film[min(len(film) - 1, round(when(n / FPS) * FPS))].astype(np.float32).copy()
        a, b = 96, 246                                                          # the page's own title: its ground is flat from side to side
        left, right = f[a:b, 8:40].mean(1, keepdims=True), f[a:b, W - 40:W - 8].mean(1, keepdims=True)
        x = np.linspace(0, 1, W, dtype=np.float32)[None, :, None]
        f[a:b] = left * (1 - x) + right * x
        light = f[110:246, 60:W - 60].mean() / 255
        dark = np.clip((.62 - light) / .3, 0, 1)                                # the ground goes from cream to nearly black: so do the letters, the other way
        ink = np.array([20, 18, 16], np.float32) * (1 - dark) + np.array([255, 253, 248], np.float32) * dark
        strength = 1 if light > .7 or light < .3 else max(.25, abs(light - .5) * 5)
        f = f * (1 - mask * strength) + ink * mask * strength
        make.stdin.write(np.clip(f + .5, 0, 255).astype(np.uint8).tobytes())
    make.stdin.close()
    make.wait()
    print(out.name, make.returncode)


for k in sys.argv[1:]:
    main(k)
