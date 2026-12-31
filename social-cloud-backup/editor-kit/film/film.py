#!/usr/bin/env python3
"""film.py: from an idea to a queued Reel of real footage, made like the ones people watch. README.md in this folder comes first.

  setup                                   folders of the workspace, fonts, what is missing
  nasa "words" ...                        films of the NASA library: complete id, date, what it shows
  fetch small a="ID" b="ID"               light copies, to look at: nasa/a-small.mp4
  look FILM OUT.jpg STEP [COLS FROM TO]   a strip of a whole film, one picture every STEP seconds
  cut a="ID@12-19" ...                    those seconds in 1080p, ready as clip "a" (its second 0 is second 12 of the film)
  scan OUT STEP 52000-53000 ...           Mixkit: one picture every STEP numbers, to find a series
  series OUT 52083-52118 ...              the clips of a series that are free (they have a 1080p file), with their picture
  strip OUT.jpg 52083 52087 ...           ten moments of each clip
  marks OUT.jpg COLS 52083:1.2,3.0 a:4    those moments big, a mark every tenth of the width: the x of a crop
  paper NAME FILE PAGE [X0 Y0 X1 Y1]      an old document (patent, letter; PDF or picture) as paper: clips/NAME.jpg, cut to those shares
  plans FILE.py                           writes the specs (examples.py shows how)
  used NAME ...                           clips of these plans the same account showed in the last 20 days
  voices NAME ...                         the voice, cut sentence by sentence and kept
  preview NAME ...                        light previews, five at once: r/NAME/s.jpg, three pictures of every shot
  render NAME ...                         the real ones, two at once: r/NAME/reel.mp4, cover.jpg, stills.jpg
  finals OUT.jpg NAME ...                 covers and stills side by side
  big OUT.jpg NAME STEP [COLS WIDTH]      big pictures of a finished Reel
  post NAME DATE SLOT check               companion post and caption, dry run
  post NAME DATE SLOT "what was looked at"  ... and into the queue (NAME starts with sp-, sin- or gms-)

The workspace is $FILM (/tmp/film if not set); a relative name of a picture lands there.
"""
import asyncio
import datetime
import hashlib
import io
import json
import os
import pickle
import re
import runpy
import subprocess
import sys
import tempfile
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
BACKUP = HERE.parents[1]                       # social-cloud-backup
REAL = BACKUP / 'editorial' / 'real-footage'   # the plans of every Reel already made
DAYS = 20                                      # a clip rests this long on the same account
TALL = os.environ.get('TALL', '1080')          # TALL=1920: a 4K film is cut tall enough to fill a phone without being enlarged
W = Path(os.environ.get('FILM', '/tmp/film'))


def here(name):
    p = Path(name)
    return p if p.is_absolute() else W / p


def spec_of(name):
    return json.loads((W / 'r' / f'{name}.json').read_text())


def clips_of(spec):
    """Every picture source of a plan: numbers of Mixkit clips as '52083', names of NASA cuts as they are."""
    out = []
    for shot in spec.get('shots', []):
        for part in [shot, *[p for p in shot.get('stack', []) if isinstance(p, dict)]]:
            if part.get('clip'):
                stem = part['clip'].rsplit('.', 1)[0]
                out.append(stem[1:] if re.fullmatch(r'm\d+', stem) else stem)
    return sorted(set(out))


def get(url, out, seconds=60):
    """Downloads to a side file first, so a cut download never looks like a good one."""
    out = Path(out)
    if out.exists() and out.stat().st_size > 500:
        return True
    part = out.with_name(out.name + '.part')
    done = subprocess.run(['curl', '-sf', '--max-time', str(seconds), '-o', str(part), url]).returncode == 0
    if done and part.exists() and part.stat().st_size > 500:
        part.replace(out)
        return True
    part.unlink(missing_ok=True)
    return False


def probe(film):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height:format=duration',
                        '-of', 'csv=p=0', str(film)], capture_output=True, text=True)
    return r.stdout.replace('\n', ' ').strip()


def seconds_of(film):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(film)], capture_output=True, text=True)
    return float(r.stdout or 0)


def picture(film, second, width):
    from PIL import Image
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{second:.2f}', '-i', str(film), '-frames:v', '1', '-vf', f'scale={width}:-2',
                          '-f', 'image2pipe', '-c:v', 'mjpeg', '-q:v', '4', '-'], capture_output=True).stdout
    return Image.open(io.BytesIO(raw)).convert('RGB') if raw else Image.new('RGB', (width, width * 9 // 16))


def wall(pictures, cols, out, label=18, limit=(1800, 1700), marks=False):
    """[(text, picture)] on one sheet, small enough to be read at once."""
    from PIL import Image, ImageDraw, ImageFont
    w, h = max(p.width for _, p in pictures) + 3, max(p.height for _, p in pictures) + 3
    sheet = Image.new('RGB', (cols * w, -(-len(pictures) // cols) * h), (24, 24, 24))
    draw, font = ImageDraw.Draw(sheet), ImageFont.load_default(label)
    for k, (text, p) in enumerate(pictures):
        x, y = (k % cols) * w, (k // cols) * h
        sheet.paste(p, (x, y))
        if marks:
            for m in range(1, 10):
                draw.line((x + p.width * m // 10, y + p.height - (16 if m == 5 else 9), x + p.width * m // 10, y + p.height), fill=(255, 255, 0), width=2)
        draw.rectangle((x, y, x + draw.textlength(text, font=font) + 6, y + label + 4), fill=(0, 0, 0))
        draw.text((x + 3, y), text, font=font, fill=(255, 255, 0))
    sheet.thumbnail(limit)
    out = here(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out, quality=82)
    print(out, sheet.size, len(pictures))


# ---------------------------------------------------------------- workspace

def setup():
    for d in ('clips', 'clips360', 'nasa', 'thumbs', 'r'):
        (W / d).mkdir(parents=True, exist_ok=True)
    missing = []
    for module, package in (('PIL', 'pillow'), ('numpy', 'numpy'), ('certifi', 'certifi'), ('edge_tts', 'edge-tts'), ('soundfile', 'soundfile')):
        try:
            __import__(module)
        except ImportError:
            missing.append(package)
    if missing:
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', *missing], check=True)
    if subprocess.run(['which', 'ffmpeg', 'ffprobe', 'curl'], capture_output=True).returncode:
        sys.exit('ffmpeg, ffprobe or curl is missing')
    subprocess.run(['bash', str(BACKUP / 'editor-kit' / 'bootstrap.sh'), 'fonts'], check=True)
    print('workspace', W, 'ready')


# ---------------------------------------------------------------- NASA

def nasa(*queries):
    def ask(q):
        r = subprocess.run(['curl', '-s', '--max-time', '25', 'https://images-api.nasa.gov/search?media_type=video&page_size=12&q=' + urllib.parse.quote(q)],
                           capture_output=True, text=True).stdout
        try:
            return q, [i['data'][0] for i in json.loads(r)['collection']['items']]
        except Exception as e:
            return q, [dict(nasa_id=f'no answer: {e}')]
    noted = (REAL / 'FOOTAGE.md').read_text() + ''.join(f.read_text() for f in REAL.glob('*.post.json'))
    with ThreadPoolExecutor(6) as ex:
        for q, found in ex.map(ask, queries):
            print('##', q)
            for d in found:
                print(('IN FOOTAGE.md, read it there first: ' if d['nasa_id'] in noted else '') + d['nasa_id'], '|', d.get('date_created', '')[:10], '|',
                      ' '.join((d.get('description') or d.get('title') or '').split())[:170])


def nasa_file(nasa_id, *sizes):
    r = subprocess.run(['curl', '-s', '--max-time', '25', 'https://images-api.nasa.gov/asset/' + urllib.parse.quote(nasa_id)], capture_output=True, text=True).stdout
    try:
        files = [x['href'].replace('http://', 'https://') for x in json.loads(r)['collection']['items']]
    except Exception:
        return None
    for size in sizes:
        for f in files:
            if f.endswith(f'~{size}.mp4'):
                return urllib.parse.quote(urllib.parse.unquote(f), safe=':/~')
    return next((urllib.parse.quote(urllib.parse.unquote(f), safe=':/~') for f in files if f.endswith('.mp4')), None)


def fetch(size, *jobs):
    def one(job):
        name, _, nasa_id = job.partition('=')
        url = nasa_file(nasa_id, size)
        out = W / 'nasa' / f'{name}-{size}.mp4'
        return name, probe(out) if url and get(url, out, 100) else f'no file: is the id complete? {nasa_id}'
    with ThreadPoolExecutor(5) as ex:
        for r in ex.map(one, jobs):
            print(*r)


def cut(*jobs):
    """Encoded again on purpose: a plain copy starts at the nearest key frame, and every second of the plan would be wrong."""
    def one(job):
        name, _, rest = job.partition('=')
        nasa_id, _, span = rest.rpartition('@')
        a, _, b = span.partition('-')
        url = nasa_file(nasa_id, *(('orig', 'large') if int(TALL) > 1080 else ('large', 'orig')))
        if not url:
            return name, 'no file: is the id complete?'
        full, light = W / 'clips' / f'{name}.mp4', W / 'clips360' / f'{name}.mp4'
        tall = min(int(TALL), int((probe(url).split(' ')[0].split(',') + ['0', '1080'])[1] or 1080))      # its own sound stays with it: engines, water, a countdown
        r = subprocess.run(['timeout', '110', 'ffmpeg', '-y', '-v', 'error', '-ss', a, '-t', str(float(b) - float(a)), '-i', url, '-map', '0:v:0', '-map', '0:a:0?', '-ac', '2', '-c:a', 'aac', '-b:a', '192k', '-vf',
                            f'fps=30,format=yuv420p,scale=-2:{max(1080, tall)}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-g', '30', str(full)], capture_output=True, text=True)
        if r.returncode:
            full.unlink(missing_ok=True)
            return name, 'not cut: ' + (r.stderr[-160:] or 'too slow, ask for fewer seconds')
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(full), '-vf', 'scale=640:-2', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '24', '-g', '15', str(light)], check=True)
        return name, probe(full)
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(one, jobs):
            print(*r, flush=True)


# ---------------------------------------------------------------- Mixkit (only the public files of the clips)

def mixkit(number, what):
    return f'https://assets.mixkit.co/videos/{number}/{number}-{what}'


def numbers(spans, step=1):
    out = []
    for s in spans:
        a, _, b = s.partition('-')
        out += range(int(a), int(b or a) + 1, step)
    return out


def thumb(n):
    f = W / 'thumbs' / f'{n}.jpg'
    return f if get(mixkit(n, 'thumb-360-0.jpg'), f, 15) else None


def sheets(out, found, cols, rows, size, label):
    from PIL import Image
    pictures = []
    for n, f in found:
        try:
            p = Image.open(f).convert('RGB')
        except Exception:
            continue
        p.thumbnail(size)
        pictures.append((str(n), p))
    for k in range(0, len(pictures), cols * rows):
        wall(pictures[k:k + cols * rows], cols, f'{out}-{k // (cols * rows)}.jpg', label, (2100, 1900))


def scan(out, step, *spans):
    asked = numbers(spans, int(step))
    with ThreadPoolExecutor(8) as ex:
        found = [(n, f) for n, f in zip(asked, ex.map(thumb, asked)) if f]
    print(len(asked), 'asked,', len(found), 'with a picture')
    sheets(out, found, 12, 10, (167, 109), 17)


def series(out, *spans):
    """Free licence = the 1080p file answers. 403 is the Restricted licence: never use that clip."""
    known = W / 'free.json'
    codes = json.loads(known.read_text()) if known.exists() else {}
    asked = numbers(spans)

    def code(n):
        if str(n) not in codes:
            codes[str(n)] = subprocess.run(['curl', '-s', '-o', '/dev/null', '-w', '%{http_code}', '-I', '--max-time', '15', mixkit(n, '1080.mp4')],
                                           capture_output=True, text=True).stdout
        return thumb(n) if codes[str(n)] == '200' else None
    with ThreadPoolExecutor(8) as ex:
        found = [(n, f) for n, f in zip(asked, ex.map(code, asked)) if f]
    known.write_text(json.dumps(codes))
    print(len(asked), 'asked,', len(found), 'free; the others answered', sorted({codes[str(n)] for n in asked} - {'200'}))
    sheets(out, found, 7, 6, (296, 186), 26)


def light(n):
    return get(mixkit(n, '360.mp4'), W / 'clips360' / f'm{n}.mp4')


def film_of(name):
    """A clip by its Mixkit number or by the name given to "cut": the light copy, which is enough to look at."""
    if re.fullmatch(r'\d+', name):
        light(name)
        name = 'm' + name
    return next((f for f in (W / 'clips360' / f'{name}.mp4', W / 'clips' / f'{name}.mp4', W / 'nasa' / f'{name}.mp4', here(name)) if f.exists()), here(name))


def strip(out, *names):
    def row(n):
        f = film_of(n)
        d = seconds_of(f) if f.exists() else 0
        return [(f'{n} {t:.1f}' if k == 0 else f'{t:.1f}', picture(f, t, 196)) for k, t in enumerate(d * (i + .3) / 10 for i in range(10))]
    with ThreadPoolExecutor(4) as ex:
        wall([p for r in ex.map(row, names) for p in r], 10, out, 20, (1980, 1900))


def marks(out, cols, *jobs):
    wanted = [(n, float(t)) for n, _, ts in (j.partition(':') for j in jobs) for t in ts.split(',')]
    with ThreadPoolExecutor(6) as ex:
        list(ex.map(film_of, {n for n, _ in wanted}))
        pictures = list(ex.map(lambda j: (f'{j[0]} {j[1]:.1f}', picture(film_of(j[0]), j[1], 480)), wanted))
    wall(pictures, int(cols), out, 20, (1960, 1900), marks=True)


def look(film, out, step, cols='10', start='0', stop=None):
    film, step, start = here(film), float(step), float(start)
    stop = float(stop or seconds_of(film) - .1)
    from PIL import Image
    with tempfile.TemporaryDirectory(dir=W) as d:
        subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(start), '-t', str(stop - start), '-i', str(film), '-vf',
                        f'select=isnan(prev_selected_t)+gte(t-prev_selected_t\\,{step - .001}),scale=240:-2', '-vsync', 'vfr', d + '/%04d.jpg'], check=True)
        pictures = [(f'{start + k * step:.1f}', Image.open(f).convert('RGB').copy()) for k, f in enumerate(sorted(Path(d).glob('*.jpg')))]
    wall(pictures, int(cols), out)


def paper(name, source, page='1', *box):
    """Black ink on warm paper from the scan of an old document in the public domain. A camera then travels on it: P() with a path."""
    import numpy as np
    from PIL import Image, ImageFilter
    if str(source).lower().endswith('.pdf'):
        with tempfile.TemporaryDirectory(dir=W) as d:
            subprocess.run(['pdftoppm', '-r', '300', '-f', page, '-l', page, '-gray', '-png', str(here(source)), d + '/p'], check=True)
            im = Image.open(next(iter(sorted(Path(d).glob('*.png'))))).convert('L').copy()
    else:
        im = Image.open(here(source)).convert('L')
    x0, y0, x1, y1 = [float(v) for v in box] or (0, 0, 1, 1)
    im = im.crop((int(x0 * im.width), int(y0 * im.height), int(x1 * im.width), int(y1 * im.height))).filter(ImageFilter.GaussianBlur(.8))
    ink, r = 1 - np.asarray(im, np.float32) / 255, np.random.default_rng(3)
    h, w = ink.shape

    def cloud(step, size):
        small = Image.fromarray(r.normal(128, size, (h // step + 2, w // step + 2)).clip(0, 255).astype(np.uint8))
        return np.asarray(small.resize((w, h), Image.BICUBIC), np.float32) / 255 - .5
    sheet = np.array([243, 232, 208], np.float32) * (1 + .05 * cloud(3, 26) + .09 * cloud(160, 40))[..., None]
    out = W / 'clips' / f'{name}.jpg'
    Image.fromarray((sheet * (1 - ink[..., None]) + np.array([28, 24, 22]) * ink[..., None]).clip(0, 255).astype(np.uint8)).save(out, quality=92)
    print(out, (w, h))


# ---------------------------------------------------------------- plans

def plans(path):
    sys.path.insert(0, str(HERE))
    runpy.run_path(str(here(path) if here(path).exists() else Path(path)), run_name='__main__')


def history():
    """{clip: [(brand, date, reel)]} from the plans of every Reel already made, plus the paragraphs of FOOTAGE.md that name a rest."""
    out = {}
    for f in REAL.glob('*.json'):
        if f.name.endswith('.post.json'):
            continue
        try:
            plan = json.loads(f.read_text())
        except ValueError:
            continue
        post = f.with_name(f.stem + '.post.json')
        day = json.loads(post.read_text()).get('date', '') if post.exists() else ''
        for c in clips_of(plan) if isinstance(plan, dict) else []:
            if c.isdigit():     # the names of NASA cuts are free words: "nasa" says which films were already used
                out.setdefault(c, []).append((plan.get('brand', '?'), day, f.stem))
    brands = {'SocialPerks': 'sp', 'Sowld': 'sin', 'Good Message Studio': 'gms'}
    months = {m: k for k, m in enumerate('January February March April May June July August September October November December'.split(), 1)}
    for block in re.split(r'\n\s*\n|\n(?=\*\*|Used by|\||#)', (REAL / 'FOOTAGE.md').read_text()):
        text = ' '.join(block.split())
        rest = re.search(r'not (?:again )?before (\d+) ([A-Z][a-z]+)', text)
        who = next((b for name, b in brands.items() if name in text[:120]), None)
        if not rest or not who or rest[2] not in months:
            continue
        month, now = months[rest[2]], datetime.date.today()
        until = datetime.date(now.year + (month < now.month - 6) - (month > now.month + 6), month, int(rest[1]))
        for c in set(re.findall(r'\b\d{3,5}\b', re.split(r'Free by the same test|\*\*Free|Still free', text)[0])):
            out.setdefault(c, []).append((who, 'rest until ' + until.isoformat(), 'FOOTAGE.md'))
    return out


def films():
    """Every Reel already made: (brand, day, short name, its plan, its caption). The day is the one of the queue, because a film may have been moved; what is no longer
    in the queue keeps the day written with its caption."""
    days, out = {}, []
    for i in json.loads((BACKUP / 'queue.json').read_text()):
        if i.get('kind') == 'reel':
            days.setdefault((i['brand'], i['title']), i['date'])
    for f in REAL.glob('*.post.json'):
        try:
            post, plan = json.loads(f.read_text()), json.loads(f.with_name(f.name.replace('.post.json', '.json')).read_text())
        except (OSError, ValueError):
            continue
        if isinstance(plan, dict) and plan.get('brand'):
            out.append((plan['brand'], days.get((plan['brand'], post.get('title'))) or post.get('date') or '', f.name[:-10], plan, post))
    return out


def resting(uses, brand, today=None):
    """Of the uses of one clip, those that forbid it to this account today."""
    today = today or datetime.date.today()
    out = []
    for who, when, where in uses:
        if who != brand:
            continue
        if when.startswith('rest until '):
            if datetime.date.fromisoformat(when[11:]) > today:
                out.append((when, where))
        elif when and abs((datetime.date.fromisoformat(when) - today).days) < DAYS:
            out.append((when, where))
    return out


def used(*names):
    past = history()
    for name in names:
        spec = spec_of(name)
        hits = {}
        for c in clips_of(spec):
            for when, where in resting(past.get(c, []), spec['brand']):
                if where not in (name, name.split('-', 1)[-1]):
                    hits.setdefault(f'{when} ({where})', []).append(c)
        print(name, 'nothing repeated' if not hits else 'CHANGE, the same account showed them: ' + '; '.join(f'{", ".join(cs)}: {why}' for why, cs in hits.items()))


def voices(*names):
    """One request a Reel (the whole script), cut at the silences and kept where clipreel.py looks. The service often drops a
    request: after 20 seconds without a sound it is asked again, twice whole and then a sentence at a time."""
    sys.path.insert(0, str(BACKUP / 'videokit3d'))
    import certifi
    if Path('/root/.ccr/ca-bundle.crt').exists():
        certifi.where = lambda: '/root/.ccr/ca-bundle.crt'
    import edge_tts
    import numpy as np
    import soundfile as sf
    import voicestory as vs
    kept = Path(tempfile.gettempdir()) / 'clipreel-voice'
    kept.mkdir(exist_ok=True)

    def place(text, voice, rate):
        return kept / (hashlib.sha256(f'{voice}|{rate}|{text}'.encode()).hexdigest()[:24] + '.pkl')

    def letters(s):
        return re.sub(r'[^a-z0-9]', '', s.lower())

    async def ask(text, voice, rate):
        with tempfile.TemporaryDirectory() as d:
            async def listen():
                words = []
                service = edge_tts.Communicate(text, voice, rate=rate, boundary='WordBoundary', proxy=os.environ.get('HTTPS_PROXY'))
                stream = service.stream().__aiter__()
                with open(f'{d}/a.mp3', 'wb') as f:
                    while True:
                        try:
                            part = await asyncio.wait_for(stream.__anext__(), 20)
                        except StopAsyncIteration:
                            break
                        if part['type'] == 'audio':
                            f.write(part['data'])
                        elif part['type'] == 'WordBoundary':
                            words.append((part['offset'] / 1e7, part['duration'] / 1e7, part['text']))
                return words
            words = await asyncio.wait_for(listen(), 150)
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{d}/a.mp3', '-ac', '1', '-ar', str(vs.SR), f'{d}/a.wav'], check=True)
            return sf.read(f'{d}/a.wav', dtype='float32')[0], words

    def sentences(sound, words, lines):
        """The words go to the sentences by their letters; the cut is the quietest 60 thousandths of a second between two of them."""
        spans, k, sr = [], 0, vs.SR
        for text in lines:
            want, got, first = letters(text), '', k
            while k < len(words) and len(got) < len(want):
                got += letters(words[k][2])
                k += 1
            if got != want:
                raise ValueError(f'words do not match: {want!r} {got!r}')
            spans.append((first, k - 1))
        loud = np.convolve(np.abs(sound), np.ones(int(.06 * sr)) / int(.06 * sr), 'same')
        cuts = [0]
        for (_, last), (nxt, _) in zip(spans, spans[1:]):
            a, b = int((words[last][0] + words[last][1]) * sr), int(words[nxt][0] * sr)
            if b - a < int(.02 * sr):
                a, b = a - int(.05 * sr), b + int(.02 * sr)
            cuts.append(a + int(np.argmin(loud[a:max(b, a + 1)])))
        cuts.append(len(sound))
        out = []
        for i, (first, last) in enumerate(spans):
            a = max(cuts[i], int((words[first][0] - .12) * sr))
            b = min(cuts[i + 1], int((words[last][0] + words[last][1] + .35) * sr))
            piece, n = sound[a:b].copy(), int(.008 * sr)
            piece[:n] *= np.linspace(0, 1, n)
            piece[-n:] *= np.linspace(1, 0, n)
            out.append((piece, [(w[0] - a / sr, w[2]) for w in words[first:last + 1]]))
        return out

    async def run():
        bad = []
        for name in names:
            spec = spec_of(name)
            lines = [(s['text'], s.get('voice', spec['voice']), s.get('rate', spec.get('rate'))) for s in spec['say']]
            for k in range(6):
                need = [s for s in lines if not place(*s).exists()]
                if not need:
                    break
                for some in ([need] if k < 2 else [[s] for s in need]):       # twice the whole script, then a sentence at a time: a short request gets through more easily
                    start = time.time()
                    try:
                        sound, words = await ask(' '.join(s[0] for s in some), some[0][1], some[0][2])
                        for s, piece in zip(some, sentences(sound, words, [s[0] for s in some])):
                            place(*s).write_bytes(pickle.dumps(piece))
                    except Exception as e:
                        print(name, len(some), 'sentences', type(e).__name__, str(e)[:110], round(time.time() - start), 's', flush=True)
                        await asyncio.sleep(3)
            ready = all(place(*s).exists() for s in lines)
            print(name, 'ready' if ready else 'NOT READY: ask again', len(lines), 'sentences', flush=True)
            bad += [] if ready else [name]
        return bad
    if asyncio.run(run()):
        sys.exit(1)


# ---------------------------------------------------------------- pictures of the plan

def bring(names, small):
    """The Mixkit files these plans need: light copies for a preview, 1080p for the real one."""
    want, whole = set(), set()
    for n in names:
        spec = spec_of(n)
        want |= {c for c in clips_of(spec) if c.isdigit()}
        whole |= {p['clip'] for s in spec['shots'] for p in s.get('stack', []) if isinstance(p, dict) and p.get('crop')} | {s['clip'] for s in spec['shots'] if s.get('crop')}
        for s in spec['shots']:
            if s.get('photo') and small and not (W / 'clips360' / s['photo']).exists() and (W / 'clips' / s['photo']).exists():
                (W / 'clips360' / s['photo']).symlink_to(W / 'clips' / s['photo'])
    with ThreadPoolExecutor(6) as ex:
        if small:
            list(ex.map(light, want))
            for clip in whole:      # a crop in pixels is written for the 1080p file: the preview needs that one too
                stem = clip.rsplit('.', 1)[0]
                if re.fullmatch(r'm\d+', stem):
                    get(mixkit(stem[1:], '1080.mp4'), W / 'clips' / clip)
                f = W / 'clips360' / clip
                f.unlink(missing_ok=True)
                f.symlink_to(W / 'clips' / clip)
        else:
            list(ex.map(lambda n: get(mixkit(n, '1080.mp4'), W / 'clips' / f'm{n}.mp4'), want))
    folder = W / ('clips360' if small else 'clips')
    for track in {t for n in names if (t := (spec_of(n).get('music') or {}).get('track'))}:      # real music, free for social media (mixkit.co/license)
        (W / 'music').mkdir(exist_ok=True)
        if not get(f'https://assets.mixkit.co/music/{track}/{track}.mp3', W / 'music' / f'{track}.mp3'):
            sys.exit(f'no music {track}')
    for clip in {c for n in names for c in clips_of(spec_of(n)) if not c.isdigit()}:        # our own product at work: ours/gift-*.mp4, ours/site-*.mp4
        mine, there = HERE / 'ours' / f'{clip}.mp4', folder / f'{clip}.mp4'
        if mine.exists() and not there.exists():
            there.parent.mkdir(parents=True, exist_ok=True)
            there.symlink_to(mine)
    gone = sorted({n for n in want if not (folder / f'm{n}.mp4').exists()})
    if gone:
        sys.exit(f'no file for {gone}: restricted, or no answer. Try "series" on them')


def draw(names, flag, folder, at_once, seconds):
    env = dict(os.environ, CLIPS=str(W / folder))

    def one(n):
        t = time.time()
        try:
            r = subprocess.run([sys.executable, 'videokit3d/clipreel.py', str(W / 'r' / f'{n}.json'), str(W / 'r' / n), flag], cwd=BACKUP, env=env,
                               capture_output=True, text=True, timeout=seconds)
            text, code = (r.stdout + r.stderr).strip(), r.returncode
        except subprocess.TimeoutExpired:
            text, code = f'stopped after {seconds} seconds', 1
        (W / 'r' / f'{n}.txt').write_text(text + '\n')
        note = re.search(r'the title is cut.*', text)
        print(n, code, f'{time.time() - t:.0f}s', (note[0] if note else text.splitlines()[-1] if text else '')[:220], flush=True)
        return n if code else None
    with ThreadPoolExecutor(at_once) as ex:
        return [n for n in ex.map(one, names) if n]


def preview(*names):
    from PIL import Image
    bring(names, small=True)
    bad = draw(names, '--sheet', 'clips360', 5, 170)
    for n in names:
        if n not in bad:
            i = Image.open(W / 'r' / n / 'sheet.jpg')
            i.thumbnail((1500, 1500))
            i.save(W / 'r' / n / 's.jpg', quality=82)
            print(W / 'r' / n / 's.jpg', i.size)
    if bad:
        sys.exit(f'not drawn: {bad}')


def render(*names):
    bring(names, small=False)
    bad = draw(names, '--stills', 'clips', 2, 600)
    if bad:
        sys.exit(f'not rendered: {bad}')


def finals(out, *names):
    from PIL import Image
    rows = []
    for n in names:
        a, b = Image.open(W / 'r' / n / 'cover.jpg'), Image.open(W / 'r' / n / 'stills.jpg')
        rows.append([p.resize((round(p.width * 640 / p.height), 640)) for p in (a, b)])
    sheet = Image.new('RGB', (max(a.width + b.width for a, b in rows), 650 * len(rows)))
    for k, (a, b) in enumerate(rows):
        sheet.paste(a, (0, 650 * k))
        sheet.paste(b, (a.width, 650 * k))
    sheet.save(here(out), quality=84)
    print(here(out), sheet.size)


def big(out, name, step, cols='6', width='300'):
    """The label is the second: under "4.0" there is the picture shown at 4.0."""
    film = W / 'r' / name / 'reel.mp4'
    step = float(step)
    with ThreadPoolExecutor(4) as ex:
        times = [k * step for k in range(int(seconds_of(film) / step) + 1)]
        pictures = list(ex.map(lambda t: (f'{t:.1f}', picture(film, t, int(width))), times))
    wall(pictures, int(cols), out)


# ---------------------------------------------------------------- the queue

def all_posts():
    """POSTS of every posts*.py in the workspace (examples_posts.py shows how)."""
    sys.path.insert(0, str(HERE))
    out = {}
    for f in sorted(W.glob('posts*.py')):
        out.update(runpy.run_path(str(f))['POSTS'])
    return out


def clean_frame(shot):
    """The shot as it was filmed, no captions, 4:5 around the same centre."""
    from PIL import Image
    second = shot.get('from', 0) + .5 * shot.get('speed', 1)
    if 'photo' in shot:
        i = Image.open(W / 'clips' / shot['photo']).convert('RGB')
    else:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(second), '-i', str(W / 'clips' / shot['clip']), '-frames:v', '1', '-f', 'image2pipe', '-c:v', 'mjpeg', '-q:v', '2', '-'],
                             capture_output=True, check=True).stdout
        i = Image.open(io.BytesIO(raw)).convert('RGB')
    _, x, y, zoom = shot['path'][0]
    h = min(i.height, i.width * 5 / 4) / max(1, zoom)
    w = h * 4 / 5
    x0, y0 = min(max(0, x * i.width - w / 2), i.width - w), min(max(0, y * i.height - h / 2), i.height - h)
    return i.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((1080, 1350), Image.LANCZOS)


def item_words(tool, step, spec, folder, *said):
    """The two item tools want the words of "reel" in a different order: what was looked at comes first in europe_photo_item.py, last in gms_photo_item.py."""
    if step != 'reel':
        return [step, spec]
    return [step, spec, folder, *said] if tool.startswith('gms') else [step, *said, spec, folder]


def voice_of(film, name='this film'):
    """What reel.json will say of its voice: the name of the synthetic one that says its sentences (always declared as AI), "recording"
    when real people are heard in it, "none" when there is no voice at all (AUTOMATION_RULES.md, 0i)."""
    if film.get('say'):
        if film.get('voice') in (None, 'none', 'recording'):
            sys.exit(f'{name} has sentences of a synthetic voice: its plan must name that voice, and the Reel is declared')
        return film['voice']
    return 'recording' if film.get('voice') == 'recording' else 'none'


SHORTEST = 13


def post(name, day, slot, *words):
    said = ' '.join(words)
    if not said:
        sys.exit('say what was looked at (40 letters or more), or "check"')
    entry, film = dict(all_posts()[name]), spec_of(name)
    if float(film.get('seconds') or 99) < SHORTEST:
        sys.exit(f"{name}: {film['seconds']} seconds. Never under {SHORTEST} (owner, 31 December 2026): one more line to the story, or the last picture longer")
    if '{OWN}' in entry.get('body', ''):
        from captions import own
        entry['body'] = own(entry['body'], film)
    voice = voice_of(film, name)
    if film.get('music', {}).get('track'):
        entry['music'] = f"Mixkit, free stock music, track {film['music']['track']}"
    before = {}

    def write(path, data):
        """Remembers what was there: a check, or a refusal, leaves the repository as it was."""
        before.setdefault(path, path.read_bytes() if path.exists() else None)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data.encode() if isinstance(data, str) else data)

    def undo():
        for path, data in before.items():
            if data is None:
                path.unlink(missing_ok=True)
                if not any(path.parent.iterdir()):
                    path.parent.rmdir()
            else:
                path.write_bytes(data)
    mixkit_line = 'Mixkit clips ' + ', '.join(c for c in clips_of(film) if c.isdigit())
    now = next((i for i in json.loads((BACKUP / 'queue.json').read_text()) if i['id'] == f"{film['brand']}-{day}-{slot}"), None)
    if now and now.get('kind') != 'reel':
        entry['instead_of'] = now['title']
    today = datetime.datetime.now(datetime.timezone.utc).strftime('%-d %B %Y')
    if film['brand'] == 'gms':
        short, tool, steps = name, 'gms_photo_item.py', [['check']] if said == 'check' else [['reel', said]]
        spec = dict(date=day, layout='film', slot=int(slot), format=entry.pop('format', 12), points=[], voice=voice,
                    footage=[*([f'{mixkit_line}: they have the 1080p file of the Mixkit Stock Video Free License (tried on {today})'] if any(c.isdigit() for c in clips_of(film)) else []),
                             *(entry.pop('footage', None) or [])], **entry)       # what else is in it: a photograph, a film of NASA, our own drawing
        where = BACKUP / 'editorial' / f'gms-photo-items-{day[:7]}' / f'gms-{day}-{slot}.json'
    else:
        short, tool, steps = name.split('-', 1)[1], 'europe_photo_item.py', [['check']] if said == 'check' else [['render'], ['reel', said]]
        other = REAL / f'{short}.post.json'
        if other.exists():
            old = json.loads(other.read_text())
            if (old.get('brand'), old.get('date'), str(old.get('slot'))) != (film['brand'], day, str(slot)):
                sys.exit(f'{other.name} belongs to {old.get("brand")} {old.get("date")} {old.get("slot")}: give the Reel another name')
        d = BACKUP / 'editorial' / 'sources' / f'{day}-{short}'
        bring([name], small=False)
        photos = []
        for k, n in enumerate(entry.pop('frames'), 1):
            if 'stack' in film['shots'][n]:
                sys.exit(f'frames: shot {n} is two pictures in one, choose another')
            jpg = io.BytesIO()
            clean_frame(film['shots'][n]).save(jpg, 'JPEG', quality=90)
            write(d / f'{short}-{k}.jpg', jpg.getvalue())
            photos.append(f'editorial/sources/{day}-{short}/{short}-{k}.jpg')
        source = entry.pop('footage', None) or [mixkit_line]
        rights = entry.pop('credits', None) or [dict(by=mixkit_line, license='Mixkit Stock Video Free License')]
        write(d / 'README.md', f'Frames of the Reel "{entry["title"]}" ({film["brand"]}, {day}, slot {slot}), cropped to 4:5 for its companion post.\n'
              + ''.join(f'- {s}\n' for s in source) + ''.join(f'- {r["by"]}. {r["license"]}\n' for r in rights))
        spec = dict(brand=film['brand'], date=day, slot=int(slot), format=entry.pop('format', 6), layout='native', photos=photos, credits=rights, footage=source,
                    voice=voice, text_y=entry.pop('text_y', .66), **entry)
        where = REAL / f'{short}.post.json'
    text = json.dumps(spec, indent=1, ensure_ascii=False) + '\n'
    write(where, text)
    for step, *rest in steps:
        r = subprocess.run([sys.executable, f'editor-kit/{tool}', *item_words(tool, step, str(where), str(W / 'r' / name), *rest)], cwd=BACKUP, capture_output=True, text=True)
        print(name, step, 'ok' if r.returncode == 0 else 'REFUSED', (r.stdout + r.stderr).strip()[-900:])
        if r.returncode or step == 'check':
            undo()
            sys.exit(r.returncode)
    (REAL / f'{short}.json').write_text(json.dumps(film, indent=1, ensure_ascii=False) + '\n')
    (REAL / f'{short}.post.json').write_text(text)


COMMANDS = dict(setup=setup, nasa=nasa, fetch=fetch, look=look, cut=cut, scan=scan, series=series, strip=strip, marks=marks, paper=paper, plans=plans, used=used,
                voices=voices, preview=preview, render=render, finals=finals, big=big, post=post)

if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        sys.exit(__doc__)
    COMMANDS[sys.argv[1]](*sys.argv[2:])
