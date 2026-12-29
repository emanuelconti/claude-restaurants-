"""tools.py: the small helpers of a night of films. From social-cloud-backup with $FILM set, like film.py.

    T="$P editor-kit/film/tools.py"
    $T free sp 43243-43275 44006 ...          which Mixkit numbers this account (sp, sin, gms) may show today: 20 days of rest
    $T served 41300 41301 ...                 which of them have a 1080p file (that is the free licence), and brings their light copies
    $T sheet w/a.jpg 130 6 41300 41301 ...    one row a clip, 6 frames each with its second: how clips are chosen
    $T ask NAME ...                           the voices, asked again until all are there (the service often drops the line): in the background
    $T when NAME ...                          at which second every word is said: what is drawn lands on its word
    $T light NAME ...                         the light copy of clips/NAME.mp4 (clones.py makes none, and a preview needs it)
    $T lane                                   renders the names written in w/rq.txt one after the other; two lanes at most, nothing heavy beside them
    $T peek r/NAME/reel.mp4 w/p.jpg 8 170 0.05 1.8 3.6 ...     the finished film at these seconds, or 0:28:1.8 (from, to, every)
    $T levels NAME ...                        loudness and peak of the finished films (ours: about -15.5 LUFS, peak under -4)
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
        print('a 1080p file:', *[n for n in many.map(one, numbers) if n])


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


def lane():
    waiting, idle = WORK / 'w' / 'rq.txt', 0
    waiting.parent.mkdir(parents=True, exist_ok=True)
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
    todo = dict(free=free, served=served, sheet=sheet, ask=ask, when=when, light=light, lane=lane, peek=peek, levels=levels)
    if len(sys.argv) < 2 or sys.argv[1] not in todo:
        sys.exit(__doc__)
    todo[sys.argv[1]](*sys.argv[2:])
