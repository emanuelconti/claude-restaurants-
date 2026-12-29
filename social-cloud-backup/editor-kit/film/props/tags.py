"""The two pours of clip 42773 framed for a phone; the second with a price tag on the stem of each glass.
Use: tags.py SECOND_5 SECOND_45 (seconds of the second shot at which each tag appears)."""
import os, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(os.environ.get('FILM', '/tmp/film'))                    # the film kit's workspace
SRC = HERE / 'clips' / 'm42773.mp4'                                 # Mixkit 42773, 1080p
(HERE / 'w/wine').mkdir(parents=True, exist_ok=True)
FONT = '/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
t5, t45 = float(sys.argv[1]), float(sys.argv[2])


def tag(text, out, paper=(250, 246, 236, 255), ink=(24, 22, 20, 255)):
    """A paper tag on a string, drawn three times larger and reduced."""
    k = 3
    f = ImageFont.truetype(FONT, 104 * k)
    w = int(f.getlength(text)) + 84 * k
    h = 150 * k
    im = Image.new('RGBA', (w + 40 * k, h + 96 * k), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx = im.width // 2
    top = 74 * k
    for dx in (-13, 13):
        d.line([(cx + dx * k * .3, 0), (cx + dx * k * .9, 34 * k), (cx, top + 22 * k)], fill=(236, 226, 205, 235), width=3 * k)
    d.rounded_rectangle((20 * k, top + 6 * k, 20 * k + w, top + h + 6 * k), 16 * k, fill=(0, 0, 0, 70))
    d.rounded_rectangle((20 * k, top, 20 * k + w, top + h), 16 * k, fill=paper)
    d.ellipse((cx - 8 * k, top + 12 * k, cx + 8 * k, top + 28 * k), fill=(70, 60, 48, 255))
    d.text((cx, top + h * .60), text, font=f, fill=ink, anchor='mm')
    im = im.resize((im.width // k, im.height // k), Image.LANCZOS)
    im.save(out)
    return im.size


CROP = 'crop=608:1080:x=380:y=0,scale=1080:1920:flags=lanczos,eq=brightness=0.035:contrast=1.06:saturation=1.12:gamma=1.16'
a, b = HERE / 'w/wine/t5.png', HERE / 'w/wine/t45.png'
s5, s45 = tag('$5', a), tag('$45', b)
c = HERE / 'w/wine/t30.png'
s30 = tag('-30%', c, (206, 32, 41, 255), (255, 255, 255, 255))
for big, folder, scale in ((True, 'clips', ''), (False, 'clips360', ',scale=360:640')):
    size = ['-crf', '15', '-preset', 'veryfast'] if big else ['-crf', '26', '-preset', 'veryfast']
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '3.3', '-t', '2.6', '-i', SRC, '-an', '-vf', CROP + scale + ',fps=30', *size, '-pix_fmt', 'yuv420p', HERE / folder / 'wineA.mp4'], check=True)
    x5, x45 = 283 - s5[0] / 2, 804 - s45[0] / 2
    graph = (f'[0:v]{CROP},fps=30[v];'
             f"[v][1:v]overlay=x={x5}:y='1118-26*exp(-9*(t-{t5}))*cos(14*(t-{t5}))':enable='gte(t,{t5})'[w];"
             f"[w][2:v]overlay=x='{x45}+3.8*t':y='1128-26*exp(-9*(t-{t45}))*cos(14*(t-{t45}))':enable='gte(t,{t45})'{scale}[o]")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '14.3', '-t', '6.15', '-i', SRC, '-i', a, '-i', b, '-an', '-filter_complex', graph, '-map', '[o]', *size, '-pix_fmt', 'yuv420p', HERE / folder / 'wineB.mp4'], check=True)
    # the third shot: the forty-five falls off, a red discount takes its place
    x30, T = 821 - s30[0] / 2, .75
    graph = (f'[0:v]{CROP},setpts=PTS/0.8,fps=30[v];'
             f"[v][1:v]overlay=x={x5}:y=1118[w];"
             f"[w][2:v]overlay=x='{x45}+15+3.0*t':y='1128+2600*pow(max(0,t-{T}),2)'[q];"
             f"[q][3:v]overlay=x='{x30}+3.0*t':y='1128-30*exp(-8*(t-{T + .25}))*cos(14*(t-{T + .25}))':enable='gte(t,{T + .25})'{scale}[o]")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '18.05', '-t', '2.4', '-i', SRC, '-i', a, '-i', b, '-i', c, '-an', '-filter_complex', graph, '-map', '[o]', *size, '-pix_fmt', 'yuv420p', HERE / folder / 'wineC.mp4'], check=True)
print('ok', s5, s45)
