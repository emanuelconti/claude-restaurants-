"""tools.py: the small helpers of a night of films. From social-cloud-backup with $FILM set, like film.py.

    T="$P editor-kit/film/tools.py"
    $T told sin taj minaret                    FIRST OF ALL, before a story is read and its photographs are looked for: every post of this account (title, caption and facts) that has ALL these words.
                                              Ask with the name of the thing and with one rarer word: on 1 January 2027 two films were ready when the queue said "told already"
    $T free sp 43243-43275 44006 ...          which Mixkit numbers this account (sp, sin, gms) may show today: 20 days of rest
    $T served 41300 41301 ...                 which of them have a 1080p file (that is the free licence), and brings their light copies
    $T sheet w/a.jpg 130 6 41300 41301 ...    one row a clip, 6 frames each with its second: how clips are chosen
    $T ask NAME ...                           the voices, asked again until all are there (the service often drops the line): in the background
    $T when NAME ...                          at which second every word is said: what is drawn lands on its word
    $T light NAME ...                         the light copy of clips/NAME.mp4 (clones.py makes none, and a preview needs it)
    $T lane                                   renders the names written in w/rq.txt one after the other; two lanes at most, nothing heavy beside them
    $T peek r/NAME/reel.mp4 w/p.jpg 8 170 0.05 1.8 3.6 ...     the finished film at these seconds, or 0:28:1.8 (from, to, every)
    $T previews NAME ...                      previews two at a time, any number, in the background: r/NAME/s.jpg, then "all previews done"
    $T drafts w/d.jpg NAME ...                the previews of several films on one sheet, one row each (the five pictures of the story, three moments of each)
    $T brands w/b.jpg NAME NAME               the photographs of two films (three at most) as the film frames them, big enough to read a name on a box, a helmet or a cassette: BEFORE the render
    $T rows w/r.jpg NAME ...                  finished films, a row of 13 moments each: six films on a sheet, LOOK AT IT before they go in the queue
    $T thread w/t.jpg sp 2027-01-05 2027-01-08     every queued film of those days: first line, the turn, the line that ties it to who buys. A film is judged by these, never by its caption
    $T levels NAME ...                        loudness and peak of the finished films (ours: about -15 LUFS, peak under -1.3)
$T hear FILM 76 100 [FILM 0 12 ...]       the words said in those seconds of a film: a narrator (then its sound is not used) or a countdown (then it is, with voice='recording')
    $T softer NAME 1.2                        the finished film 1.2 dB lower (-0.5: half a dB louder; 0: only its peaks are held under -1.3; "0 0.6" holds them harder, for a quiet piece with sudden strokes): only the sound is written again
    $T tracks sp 2027-01-05 [HOW_MANY]        music this account has not used for ten days, nor another for two, and the second where each piece opens
    $T opens 123 697 ...                      the same for pieces of mixkit.co/free-stock-music that are not in tracks.tsv yet: fetched, measured, added to it
"""
import datetime
import fcntl
import hashlib
import io
import json
import os
import pickle
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
WORK = Path(os.environ.get('FILM', '/tmp/film'))
CLIP = 'https://assets.mixkit.co/videos/{0}/{0}-{1}.mp4'


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M:%S')


def free(brand, *spans):
    import film
    past, yes, no = film.history(), [], []
    for span in spans:
        a, _, b = span.partition('-')
        for n in range(int(a), int(b or a) + 1):
            (no if film.resting(past.get(str(n), []), brand) else yes).append(str(n))
    print('free for', brand + ':', *yes)
    print('resting:', *no)


def served(*numbers):
    def one(n):
        code = subprocess.run(['curl', '-s', '-o', '/dev/null', '-w', '%{http_code}', '-m', '10', '-r', '0-10', CLIP.format(n, 1080)], capture_output=True, text=True).stdout
        if code != '206':
            return None
        light = WORK / 'clips360' / f'm{n}.mp4'
        if not light.exists():
            part = light.with_suffix('.part')
            subprocess.run(['curl', '-s', '-m', '25', '-o', str(part), CLIP.format(n, 360)])
            if part.exists() and part.stat().st_size > 20000:
                part.rename(light)
        return n
    (WORK / 'clips360').mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(12) as many:
        good = [n for n in many.map(one, numbers) if n]
    print('free for a shop too:', *good or ['none'])
    if len(good) < len(set(numbers)):
        print('PERSONAL USE ONLY, never in a Reel, even if its preview opens:', *[n for n in dict.fromkeys(numbers) if n not in good])


def grab(film, second, width):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{float(second):.2f}', '-i', str(film), '-frames:v', '1', '-vf', f'scale={width}:-2', '-f', 'image2pipe', '-c:v', 'mjpeg', '-'], capture_output=True).stdout
    from PIL import Image
    try:
        return Image.open(io.BytesIO(r)).convert('RGB')
    except Exception:
        return None


def rows_of(rows, width, out):
    from PIL import Image
    rows = [r for r in rows if any(r)]
    if not rows:
        sys.exit('nothing to see: no such clip, or a film that is still being written')
    high = [max(i.height for i in r if i) for r in rows]
    page = Image.new('RGB', (width * max(map(len, rows)), sum(high) + 2 * len(high)))
    y = 0
    for r, h in zip(rows, high):
        for x, i in enumerate(r):
            if i:
                page.paste(i, (x * width, y))
        y += h + 2
    page.save(WORK / out, quality=84)
    print(WORK / out, page.size)


def sheet(out, width, per, *numbers):
    from PIL import ImageDraw
    width, per = int(width), int(per)

    def one(job):
        n, k = job
        f = WORK / 'clips360' / (f'm{n}.mp4' if n.isdigit() else f'{n}.mp4')
        long = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)], capture_output=True, text=True).stdout or 0)
        t = max(.1, long * (k + .5) / per)
        im = grab(f, t, width)
        if im:
            ImageDraw.Draw(im).text((4, 4), f'{n} {t:.1f}/{long:.0f}', fill='yellow')
        return im
    with ThreadPoolExecutor(4) as many:
        ims = list(many.map(one, [(n, k) for n in numbers for k in range(per)]))
    rows_of([ims[i:i + per] for i in range(0, len(ims), per)], width, out)


def peek(film, out, cols, width, *when):
    from PIL import ImageDraw
    cols, width = int(cols), int(width)
    film = film if Path(film).is_absolute() else WORK / film
    if ':' in when[0]:
        a, b, step = map(float, when[0].split(':'))
        when = [a + i * step for i in range(int((b - a) / step) + 1)]
    with ThreadPoolExecutor(4) as many:
        ims = list(many.map(lambda t: grab(film, t, width), when))
    for t, i in zip(when, ims):
        if i:
            d = ImageDraw.Draw(i)
            d.rectangle((0, 0, 46, 14), fill=(0, 0, 0))
            d.text((3, 1), f'{float(t):.1f}', fill=(255, 255, 0))
    rows_of([ims[i:i + cols] for i in range(0, len(ims), cols)], width, out)


def ask(*names):
    left = list(names)
    for _ in range(8):
        again = []
        for n in left:
            said = (subprocess.run([sys.executable, str(HERE / 'film.py'), 'voices', n], capture_output=True, text=True).stdout.strip().split('\n') or [''])[-1]
            print(now(), said[:160], flush=True)
            if 'ready' not in said:
                again.append(n)
        left = again
        if not left:
            break
        time.sleep(5)
    print('left:', *left, flush=True)


def when(*names):
    for n in names:
        spec = json.loads((WORK / 'r' / f'{n}.json').read_text())
        for i, s in enumerate(spec['say'], 1):
            key = f"{s.get('voice', spec['voice'])}|{s.get('rate', spec.get('rate'))}|{s['text']}"
            f = Path('/tmp/clipreel-voice') / (hashlib.sha256(key.encode()).hexdigest()[:24] + '.pkl')
            if not f.exists():
                print(n, i, 'not ready')
                continue
            sound, words = pickle.loads(f.read_bytes())
            print(n, i, f'{len(sound) / 24000:.2f}s', ' '.join(f'{w}@{t:.1f}' for t, w in words))


def light(*names):
    for n in names:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(WORK / 'clips' / f'{n}.mp4'), '-vf', 'scale=360:640', '-an', '-crf', '26', '-preset', 'veryfast', str(WORK / 'clips360' / f'{n}.mp4')], check=True)
        print(n, 'light copy made')


def levels(*names):
    def one(n):
        r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(WORK / 'r' / n / 'reel.mp4'), '-vn', '-af', 'loudnorm=print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
        if '{' not in r:
            return f'{n}: not finished'
        d = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
        return f"{n} {d['input_i']} LUFS, peak {d['input_tp']}"
    with ThreadPoolExecutor(3) as many:
        print(*many.map(one, names), sep='\n')


def previews(*names):
    def one(n):
        r = subprocess.run([sys.executable, str(HERE / 'film.py'), 'preview', n], capture_output=True, text=True)
        print(now(), ((r.stdout + r.stderr).strip().split('\n') or [''])[-1][:200], flush=True)
    with ThreadPoolExecutor(2) as many:
        list(many.map(one, names))
    print('all previews done', flush=True)


def drafts(out, *names):
    """The first fifteen pictures of each preview in a row: how six stories are judged at one look."""
    from PIL import Image, ImageDraw
    lines = []
    for n in names:
        im = Image.open(WORK / 'r' / n / 's.jpg')
        w = im.width / 8
        h = im.height / max(1, round(im.height / (w * 16 / 9)))
        cells = [im.crop((int(w * (k % 8)), int(h * (k // 8)), int(w * (k % 8 + 1)), int(h * (k // 8 + 1)))) for k in range(min(15, 8 * round(im.height / h)))]
        cells = [c.resize((130, int(h * 130 / w))) for c in cells]
        d = ImageDraw.Draw(cells[0])
        d.rectangle((0, cells[0].height - 14, 129, cells[0].height), fill=(0, 0, 0))
        d.text((3, cells[0].height - 13), n, fill=(255, 255, 0))
        lines.append(cells)
    rows_of(lines, 130, out)


def brands(out, *names):
    """Every photograph of a plan in its own framing, 390 pixels wide. On 1 January 2027 four films out of twenty-five showed a name nobody had seen on the small sheets."""
    from PIL import Image, ImageDraw
    lines = []
    for n in names[:3]:
        cells, seen = [], set()
        for shot in json.loads((WORK / 'r' / f'{n}.json').read_text())['shots']:
            if not shot.get('photo') or shot['photo'] in seen:
                continue
            seen.add(shot['photo'])
            im = Image.open(WORK / 'clips' / shot['photo']).convert('RGB')
            x, y, near = shot['path'][0][1:4]
            high = min(im.height, im.width * 16 / 9) / near
            wide = high * 9 / 16
            left = min(max(x * im.width - wide / 2, 0), im.width - wide)
            top = min(max(y * im.height - high / 2, 0), im.height - high)
            cells.append(im.crop((int(left), int(top), int(left + wide), int(top + high))).resize((390, 693)))
        if cells:
            d = ImageDraw.Draw(cells[0])
            d.rectangle((0, 679, 389, 693), fill=(0, 0, 0))
            d.text((3, 680), n, fill=(255, 255, 0))
        lines.append(cells)
    rows_of(lines, 390, out)


def rows(out, *names):
    """Thirteen moments of each film: the first two in its first second, the others spread to its end."""
    from PIL import ImageDraw
    import film
    lines = []
    for n in names:
        path = WORK / 'r' / n / 'reel.mp4'
        long = film.seconds_of(path)
        with ThreadPoolExecutor(3) as many:
            lines.append(list(many.map(lambda i: grab(path, [.05, .9][i] if i < 2 else 1.7 + (long - 1.9) * (i - 2) / 10, 132), range(13))))
        if lines[-1][0]:
            d = ImageDraw.Draw(lines[-1][0])
            d.rectangle((0, 220, 131, 234), fill=(0, 0, 0))
            d.text((3, 221), f'{n} {long:.1f}s', fill=(255, 255, 0))
    rows_of(lines, 132, out)


def thread(out, brand, first, last, per='12'):
    """What each queued film says when it turns to who buys (31 December 2026: seven good films were set aside for an hour by somebody who had read only their captions).
    One sheet every `per` films, two on a row; the folders of those days must be on the disk: git sparse-checkout add social-cloud-backup/queue/<brand>/<day>."""
    from PIL import ImageDraw
    import film
    root = HERE.parents[1]
    back = dict(sp=(9.9, 7.6), gms=(7.8, 5.0), sin=(4.5, 1.5))[brand]          # seconds before the end: ending() and shop_ending() in plan.py
    todo = sorted((x for x in json.loads((root / 'queue.json').read_text(encoding='utf-8')) if x['brand'] == brand and x.get('kind') == 'reel' and first <= x['date'] <= last),
                  key=lambda x: (x['date'], x['slot']))

    def one(x):
        path = root / 'queue' / brand / x['date'] / x['reel_dir'] / 'reel.mp4'
        if not path.exists():
            return x['id'], []
        long = film.seconds_of(path)
        return x['id'], [grab(path, t, 230) for t in (1.3, long - back[0], long - back[1])]
    with ThreadPoolExecutor(5) as many:
        found = list(many.map(one, todo))
    away = [i for i, seen in found if not seen]
    if away:
        print('not on this disk:', *away)
    found = [(i, [im.crop((0, 30, 230, 210)) for im in seen]) for i, seen in found if seen and all(seen)]
    for i, seen in found:
        d = ImageDraw.Draw(seen[0])
        d.rectangle((0, 0, 118, 11), fill=(0, 0, 0))
        d.text((2, 0), i, fill=(255, 255, 0))
    for n in range(0, len(found), int(per)):
        page = found[n:n + int(per)]
        rows_of([[im for _, seen in page[k:k + 2] for im in seen] for k in range(0, len(page), 2)], 230, out.replace('.jpg', f'-{n // int(per) + 1}.jpg'))


def softer(name, less, hold='0.76'):
    f = WORK / 'r' / name / 'reel.mp4'
    part = f.with_suffix('.part.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(f), '-c:v', 'copy', '-af', f'volume={-float(less):+}dB,alimiter=limit={hold}:attack=2:release=60:level=disabled', '-c:a', 'aac', '-b:a', '192k', '-aac_tns', '0',
                    '-movflags', '+faststart', str(part)], check=True)
    part.replace(f)
    levels(name)


def told(brand, *words):
    import film
    want, seen = [w.lower() for w in words], set()
    kept = [*film.REAL.glob('*.post.json'), *(film.BACKUP / 'editorial').glob('gms-photo-items-*/gms-*.json')]
    for f in kept:
        try:
            p = json.loads(f.read_text())
        except (OSError, ValueError):
            continue
        if not isinstance(p, dict) or not p.get('title') or (p.get('brand') or 'gms') != brand:
            continue
        text = ' '.join(str(x) for x in [p['title'], p.get('hook') or '', p.get('body') or '', p.get('ask') or '', *(p.get('facts') or [])]).lower()
        if want and all(w in text for w in want):
            seen.add((str(p.get('date')), str(p.get('slot') or ''), p['title']))
    for i in json.loads((film.BACKUP / 'queue.json').read_text()):           # the older posts, of which only the title is known
        if i.get('brand') == brand and want and all(w in i.get('title', '').lower() for w in want):
            seen.add((i['date'], str(i.get('slot') or ''), i['title']))
    for when, slot, title in sorted(seen):
        print(when, slot, title)
    print(len(seen), 'posts of', brand, 'speak of', ', '.join(words))


TRACKS = HERE / 'tracks.tsv'


def tracks(brand, day, most='14'):
    import film
    day, busy = datetime.date.fromisoformat(day), {}
    for who, when, _, plan, _ in film.films():
        t = (plan.get('music') or {}).get('track')
        if t and when and abs((datetime.date.fromisoformat(when) - day).days) < (10 if who == brand else 2):
            busy.setdefault(int(t), (who, when))
    for f in (WORK / 'r').glob('*.json'):                                # and what this workspace is making now, not yet in the queue
        t = (json.loads(f.read_text()).get('music') or {}).get('track')
        if t and not (film.REAL / f.name).exists() and not (film.REAL / f.name.split('-', 1)[-1]).exists():
            busy.setdefault(int(t), ('here', f.stem))
    kept = {x.split('\t')[0]: x.split('\t') for x in TRACKS.read_text().splitlines()[1:] if x}                                    # two sessions may have measured the same piece: one row each
    free = [x for n, x in kept.items() if int(n) not in busy and x[2].strip()]
    free = free[int(day.strftime('%j')) * 7 % max(1, len(free)):] + free[:int(day.strftime('%j')) * 7 % max(1, len(free))]      # not every day the same ones first
    for t, long, where in free[:int(most)]:
        print(f'{t}  {long} s, opens at {where}')
    print(len(free), 'pieces are free,', len(busy), 'rest')


def opens(*numbers):
    import numpy as np
    have = {x.split('\t')[0] for x in TRACKS.read_text().splitlines()[1:]}
    (WORK / 'music').mkdir(parents=True, exist_ok=True)
    import film
    for n in numbers:
        f = WORK / 'music' / f'{n}.mp3'
        if not film.get(f'https://assets.mixkit.co/music/{n}/{n}.mp3', f):
            print(n, 'no such piece')
            continue
        x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(f), '-vn', '-ac', '1', '-ar', '11025', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
        half = 5512
        m = len(x) // half
        if m < 60:
            print(n, 'too short')
            continue
        e = 20 * np.log10(np.sqrt((x[:m * half].reshape(m, half) ** 2).mean(1)) + 1e-6)      # loudness of every half second
        jumps, seen = sorted(((e[k:k + 4].mean() - e[k - 4:k].mean(), k * .5, e[k:k + 20].mean()) for k in range(6, m - 34)), reverse=True), []
        for j in jumps:
            if j[0] >= 2.5 and all(abs(j[1] - s[1]) > 6 for s in seen) and len(seen) < 3:
                seen.append(j)
        line = f'{n}\t{len(x) / 11025:.0f}\t' + '; '.join(f'{s[1]:.1f} (+{s[0]:.0f} dB, {s[2]:.0f})' for s in seen)
        print(line)
        if n not in have:
            TRACKS.write_text(TRACKS.read_text().rstrip('\n') + '\n' + line + '\n')


def hear(*what):
    try:
        import numpy as np
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit('first: pip install faster-whisper (a small model, 75 MB, comes with the first use)')
    model = WhisperModel('tiny.en', device='cpu', compute_type='int8', cpu_threads=2)
    for film, a, b in zip(what[::3], what[1::3], what[2::3]):
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', a, '-t', str(float(b) - float(a)), '-i', film, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout
        said = [f'{s.start + float(a):.1f}-{s.end + float(a):.1f}{s.text}' for s in model.transcribe(np.frombuffer(raw, np.float32))[0] if s.no_speech_prob < .7] if raw else []
        print(film, a, b, '|', ' | '.join(said) or 'nobody speaks')


def lane():
    waiting, idle = WORK / 'w' / 'rq.txt', 0
    waiting.parent.mkdir(parents=True, exist_ok=True)
    for n in (1, 2):                                          # the same two places for everybody: a third lane only slows the other two (four of them, 1 January 2027: 2.9 minutes a film instead of 1.5)
        place = open(WORK / 'w' / f'lane.{n}.lock', 'w')
        try:
            fcntl.flock(place, fcntl.LOCK_EX | fcntl.LOCK_NB)
            break
        except OSError:
            place.close()
    else:
        return print('two lanes are already at work: they take the names of w/rq.txt by themselves', flush=True)
    while idle < 300:                                         # 25 minutes with nothing to do, then it ends by itself
        with open(WORK / 'w' / 'rq.lock', 'w') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            names = waiting.read_text().split() if waiting.exists() else []
            if names:
                waiting.write_text('\n'.join(names[1:]) + ('\n' if names[1:] else ''))
        if not names:
            idle += 1
            time.sleep(5)
            continue
        idle, n = 0, names[0]
        print(now(), 'start', n, flush=True)
        r = subprocess.run([sys.executable, str(HERE / 'film.py'), 'render', n], capture_output=True, text=True)
        print(now(), 'end', n, ((r.stdout + r.stderr).strip().split('\n') or [''])[-1][:200], flush=True)


if __name__ == '__main__':
    todo = dict(free=free, served=served, sheet=sheet, ask=ask, when=when, light=light, lane=lane, peek=peek, hear=hear, levels=levels, previews=previews, drafts=drafts, brands=brands, rows=rows, thread=thread,
                softer=softer, tracks=tracks, opens=opens, told=told)
    if len(sys.argv) < 2 or sys.argv[1] not in todo:
        sys.exit(__doc__)
    todo[sys.argv[1]](*sys.argv[2:])
