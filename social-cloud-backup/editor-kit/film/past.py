#!/usr/bin/env python3
"""past.py: films of the past in the public domain, found, looked at and made sharp enough for a whole phone screen.

  find "words" ...                       films in the public domain on archive.org: id, year, rights, what they show
  fetch NAME=ID ...                      the light copy of a film, to look at: $FILM/nasa/NAME.mp4 (then film.py look, film.py strip)
  cut NAME=ID@12.4-15.2@.55 ...          those seconds as clip NAME, upright, 1080x1920, enlarged by a small model
  try OUT.jpg NAME=ID@12.4@.55 ...       one frame of each, enlarged: to choose the second and the x before cutting

ID is what `find` prints, a file (a film of a journal, or of NASA in few lines) or a link that ends in .mp4,
.mpeg or .mov. The last number is the middle of the upright cut, as a share of the width; `.55,.4,.8` also gives the middle of its
height and how much of the height it takes (.8 = closer), and `.8>.45` follows something that crosses the picture. About one second
of work for each frame, 24 frames a second: a shot of two seconds takes less than a minute with four processors, so run `cut` in
the background and cut only what the plan needs.

Rights: only what `find` calls public domain (Prelinger Archives with their licence, US National Archives, films made by the US
government) or CC BY with the authors in the caption. A film of a museum, a broadcaster or a company uploaded by somebody is not
free because it is there, and a newer scan of the Prelinger Archives without a licence on its page is not free either.
The model is realesr-general-x4v3 (Real-ESRGAN, Xintao Wang and others, BSD 3-Clause licence), three parts sharp and seven soft.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.parse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL = HERE.parents[1] / 'videokit3d' / 'models' / 'enlarge.onnx'
W = Path(os.environ.get('FILM', '/tmp/film'))
FPS, LINES = 24, int(os.environ.get('LINES_IN', 360))
FREE = '(collection:prelinger OR collection:FedFlix OR identifier:gov.* OR title:"US National Archives" OR subject:"National Archives and Records Administration")'


def curl(url, seconds=40):
    return subprocess.run(['curl', '-sL', '--max-time', str(seconds), url], capture_output=True, text=True).stdout


def free(d):
    """The archive itself says it, not whoever uploaded it: series of the BBC and recordings of children's channels are there with the
    same "public domain" tag. The Prelinger Archives give their films away with that licence; what the US government filmed is free."""
    where = d.get('collection') or []
    where = where if isinstance(where, list) else [where]
    ours = 'prelinger' in where and 'publicdomain' in str(d.get('licenseurl'))
    return ours or 'FedFlix' in where or str(d.get('identifier')).startswith('gov.') or 'US National Archives' in str(d.get('title'))


def find(*queries):
    def ask(q):
        url = 'https://archive.org/advancedsearch.php?' + urllib.parse.urlencode(
            {'q': f'mediatype:movies AND {FREE} AND ({q})', 'rows': 14, 'output': 'json', 'sort[]': 'downloads desc'})
        url += ''.join('&fl[]=' + f for f in ('identifier', 'title', 'year', 'licenseurl', 'description', 'collection'))
        try:
            return q, json.loads(curl(url))['response']['docs']
        except Exception as e:
            return q, [dict(identifier=f'no answer: {e}')]
    with ThreadPoolExecutor(6) as ex:
        for q, found in ex.map(ask, queries):
            print('##', q)
            for d in found:
                text = d.get('description') or ''
                text = re.sub(r'<[^>]+>', ' ', ' '.join(text) if isinstance(text, list) else text)
                sure = 'public domain' if free(d) else 'READ ITS PAGE for the rights'
                print(f"{d['identifier']} | {d.get('title', '')} | {d.get('year', '')} | {sure} | {' '.join(text.split())[:160]}")


def files_of(film):
    """(link, lines) of every copy of a film, best first."""
    if re.match(r'https?://', film) or Path(film).exists():
        return [(film, LINES)]
    out = []
    for f in json.loads(curl('https://archive.org/metadata/' + urllib.parse.quote(film)) or '{}').get('files', []):
        if f['name'].lower().endswith(('.mp4', '.mpeg', '.mpg', '.mov')) and int(f.get('size') or 0) < 2.5e9:
            link = f"https://archive.org/download/{urllib.parse.quote(film)}/{urllib.parse.quote(f['name'])}"
            out.append((link, int(f.get('height') or 0), 'mpeg' not in f['name'].lower(), int(f.get('size') or 0)))
    return [(x[0], x[1]) for x in sorted(out, key=lambda x: (-min(x[1], 1080), x[2], -x[3]))]


def fetch(*jobs):
    def one(job):
        name, _, film = job.partition('=')
        out = W / 'nasa' / f'{name}.mp4'
        out.parent.mkdir(parents=True, exist_ok=True)
        copies = [x for x in files_of(film) if x[0].endswith('.mp4')]
        for link, _ in sorted(copies, key=lambda x: (x[1] < 360, x[1])):
            if subprocess.run(['curl', '-sfL', '--max-time', '100', '-o', str(out), link]).returncode == 0:
                r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height:format=duration', '-of', 'csv=p=0', str(out)],
                                   capture_output=True, text=True).stdout.replace('\n', ' ').strip()
                return f'{name} {r}'
        out.unlink(missing_ok=True)
        return f'{name}: not fetched, is the id complete? ({film})'
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(one, jobs):
            print(r, flush=True)


def parse(job):
    """NAME=ID@12.4-15.2@.55,.5,1 -> name, film, first and last second, x, y, share of the height."""
    name, _, rest = job.partition('=')
    film, span, where = (rest.rsplit('@', 2) + ['.5'])[:3] if rest.count('@') > 1 else (*rest.rsplit('@', 1), '.5')
    a, _, b = span.partition('-')
    parts = where.split(',')
    x, y, tall = parts + ['.5', '1'][len(parts) - 1:]
    x0, _, x1 = x.partition('>')
    return name, film, float(a), float(b or a), (float(x0), float(x1 or x0)), float(y), float(tall)


def box(width, height, x, y, tall):
    """The upright cut (left, top, width, height) of a picture without its dark edges: always inside it, 9 by 16."""
    h = min(height, height * tall)
    w = h * 9 / 16
    if w > width:
        w, h = width, width * 16 / 9
    left, top = min(max(0, x * width - w / 2), width - w), min(max(0, y * height - h / 2), height - h)
    return tuple(int(v) for v in (round(left), round(top), int(w) // 2 * 2, int(h) // 2 * 2))


def frames(film, a, b, x, y, tall):
    """The frames of a cut as an array: progressive, 24 a second, square points, without the dark edges of the film."""
    import numpy as np
    seen = subprocess.run(['ffmpeg', '-hide_banner', '-ss', str(a), '-t', str(max(.6, b - a)), '-i', film, '-vf', "scale='trunc(iw*sar/2)*2':ih,setsar=1,cropdetect=limit=24:round=2:reset=0", '-f', 'null', '-'],
                          capture_output=True, text=True).stderr
    found = re.findall(r'crop=(\d+):(\d+):(\d+):(\d+)', seen)
    size = re.search(r'Video:.*?, (\d{3,4})x(\d{3,4})(?: \[SAR (\d+):(\d+))?', seen)
    if not size:
        raise SystemExit(f'cannot read {film}: {seen[-200:]}')
    w, h = int(size[1]) * int(size[3] or 1) // int(size[4] or 1) // 2 * 2, int(size[2])
    cw, ch, cx, cy = map(int, found[-1]) if found else (w, h, 0, 0)
    if cw < w * .6 or ch < h * .6:      # a dark shot, not a dark edge
        cw, ch, cx, cy = w, h, 0, 0
    cw, ch, cx, cy = cw - 8, ch - 8, cx + 4, cy + 4
    (left, top, bw, bh), (right, *_) = box(cw, ch, x[0], y, tall), box(cw, ch, x[1], y, tall)
    out_h = min(LINES, bh)
    out_w = out_h * 9 // 16 // 2 * 2
    n = max(1, round((b - a) * FPS))
    x_of = f"{cx + left}+({right - left})*min(1\\,n/{max(1, n - 1)})"
    clean = 'fieldmatch,yadif=deint=interlaced,decimate,' if film.endswith(('.mpeg', '.mpg')) else ''
    chain = f"{clean}fps={FPS},scale='trunc(iw*sar/2)*2':ih,setsar=1,crop={bw}:{bh}:'{x_of}':{cy + top},scale={out_w}:{out_h}:flags=lanczos"
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a), '-i', film, '-frames:v', str(n), '-vf', chain, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(raw[:len(raw) // (out_w * out_h * 3) * out_w * out_h * 3], np.uint8).reshape(-1, out_h, out_w, 3)


def enlarger():
    try:
        import onnxruntime as ort
    except ImportError:
        raise SystemExit('first: pip install onnxruntime')
    o = ort.SessionOptions()
    o.intra_op_num_threads = int(os.environ.get('THREADS', os.cpu_count() or 4))
    s = ort.InferenceSession(str(MODEL), o)

    def big(img):
        import numpy as np
        y = s.run(None, {'x': (img.astype('float32') / 255).transpose(2, 0, 1)[None]})[0][0]
        return (np.clip(y, 0, 1) * 255).astype('uint8').transpose(1, 2, 0)
    return big


def best(film):
    copies = files_of(film)
    if not copies:
        raise SystemExit(f'no film: is the id complete? {film}')
    return copies[0][0]


def cut(*jobs):
    import numpy as np
    big = enlarger()
    for job in jobs:
        name, film, a, b, *where = parse(job)
        full, light = W / 'clips' / f'{name}.mp4', W / 'clips360' / f'{name}.mp4'
        for f in (full, light):
            f.parent.mkdir(parents=True, exist_ok=True)
        film = best(film)
        with tempfile.TemporaryDirectory() as td:
            if film.startswith('http'):     # the piece first: reading a link twice is slow
                piece = f'{td}/piece.mkv'
                subprocess.run(['timeout', '110', 'ffmpeg', '-v', 'error', '-ss', str(max(0, a - 3)), '-t', str(b - a + 5), '-i', film, '-an', '-c:v', 'ffv1', piece])
                film, a, b = piece, min(a, 3), min(a, 3) + b - a
            pictures, last, done = frames(film, a, b, *where), None, None
            pipe = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', '-vf', f'fps=30,format=yuv420p',
                                     '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-g', '30', str(full)], stdin=subprocess.PIPE)
            for img in pictures:
                if last is None or np.abs(img.astype('int16') - last).mean() > .35:     # a doubled frame is not worked twice
                    last, done = img.astype('int16'), big(img)
                    if done.shape[:2] != (1920, 1080):
                        from PIL import Image
                        done = np.asarray(Image.fromarray(done).resize((1080, 1920), Image.LANCZOS))
                pipe.stdin.write(done.tobytes())
            pipe.stdin.close()
            pipe.wait()
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(full), '-vf', 'scale=360:-2', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '24', '-g', '15', str(light)], check=True)
        print(name, len(pictures), 'frames', flush=True)


def attempt(out, *jobs):
    from PIL import Image, ImageDraw
    big, row = enlarger(), []
    for job in jobs:
        name, film, a, _, *where = parse(job)
        got = frames(best(film), a, a + .05, *where)
        img = Image.fromarray(big(got[0])).resize((432, 768), Image.LANCZOS)
        ImageDraw.Draw(img).text((8, 8), f'{name} {a}', fill='yellow')
        row.append(img)
    cols = min(6, len(row))
    wall = Image.new('RGB', (432 * cols, 768 * -(-len(row) // cols)))
    for k, img in enumerate(row):
        wall.paste(img, (432 * (k % cols), 768 * (k // cols)))
    path = Path(out) if Path(out).is_absolute() else W / out
    wall.save(path, quality=88)
    print(path, wall.size)


COMMANDS = {'find': find, 'fetch': fetch, 'cut': cut, 'try': attempt}

if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] not in COMMANDS:
        raise SystemExit(__doc__)
    COMMANDS[sys.argv[1]](*sys.argv[2:])
