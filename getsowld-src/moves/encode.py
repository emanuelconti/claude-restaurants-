"""The four clips of #models and their stills, from the pictures render.cjs made: python3 getsowld-src/moves/encode.py FOLDER
The still is the last frame of the clip with the trace of the movement laid under the hand and the object, so when the clip
fades out only the trace appears. Needs Pillow 11.3 or later, numpy and ffmpeg (libx264). Then run build.py."""
import json, os, subprocess, sys
import numpy as np
from PIL import Image
SRC = sys.argv[1]; SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'getsowld-site')
def read(f, grey=False): return np.asarray(Image.open(os.path.join(SRC, f)).convert('L' if grey else 'RGB'), dtype=np.float32) / 255
def mask(f): return read(f, True)[..., None]
os.makedirs(os.path.join(SITE, 'moves'), exist_ok=True); jobs = []
for name, plan in json.load(open(os.path.join(SRC, 'plan.json'))).items():
    end = read(name + '-end.png'); thing = mask(name + '-end-m.png'); hand = mask(name + '-end-h.png'); o = end.copy()
    for i, (_, strong) in enumerate(plan['traces']):
        m = mask('%s-t%d-m.png' % (name, i)) * strong * (1 - hand); o = o * (1 - m) + read('%s-t%d.png' % (name, i)) * m
    o = Image.fromarray(((o * (1 - thing) + end * thing).clip(0, 1) * 255 + .5).astype('uint8'))
    for tag, w, h, qa, qw in (('', 720, 900, 62, 82), ('-s', 480, 600, 60, 80)):
        im = o.resize((w, h), Image.LANCZOS); f = os.path.join(SITE, 'img', 'move-%s%s.' % (name, tag))
        im.save(f + 'avif', quality=qa, speed=3, subsampling='4:4:4'); im.save(f + 'webp', quality=qw, method=6)
        print(name + tag, os.path.getsize(f + 'avif'), os.path.getsize(f + 'webp'))
    # sRGB written in the file: the clip then has the colours of the still on every browser. aq-mode 3 keeps the dark wall smooth
    jobs.append((name, subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', os.path.join(SRC, name + '-%03d.png'), '-an',
        '-vf', 'scale=544:680:flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp:in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p', '-c:v', 'libx264', '-profile:v', 'high', '-preset', 'veryslow',
        '-crf', '21', '-x264-params', 'aq-mode=3:aq-strength=1.1:keyint=60', '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'iec61966-2-1',
        '-movflags', '+faststart', os.path.join(SITE, 'moves', name + '.mp4')])))
for name, p in jobs:
    if p.wait(): sys.exit('ffmpeg failed on ' + name)
    print(name + '.mp4', os.path.getsize(os.path.join(SITE, 'moves', name + '.mp4')))
