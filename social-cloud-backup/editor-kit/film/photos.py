#!/usr/bin/env python3
"""Great photographs for the films without a voice (rule 0i): find one, look at it, fetch it, give it more sky above.

    $P editor-kit/film/photos.py ids  OUT.jpg ID ID ...                small copies of unsplash.com photographs by id, on one sheet
    $P editor-kit/film/photos.py get  name=ID ...                      the same, whole size, as clips/name.jpg (ids: editorial/real-footage/GREAT_PHOTOS.md)
    $P editor-kit/film/photos.py find OUT.jpg "words" "words" ...      24 photographs of NASA's library for each search, with their ids
    $P editor-kit/film/photos.py nasa name=ID ...                      a photograph of NASA by id, whole size, as clips/name.jpg
    $P editor-kit/film/photos.py wild OUT.jpg "Setonix brachyurus" ... animals and plants by their LATIN NAME (quokka, kea, wombat, otter, durian ...): photographs
                                                                       their authors gave to everybody (CC0: a shop may use them too) on iNaturalist, the
                                                                       most liked first, with id and size. Then: get name=inat:381349742
    $P editor-kit/film/photos.py get name=pexels:5194487 ...           a photograph of pexels.com by the number at the end of its address (free for a shop too). The numbers come from a web
                                                                       search limited to pexels.com ("shinkansen platform"); `ids OUT.jpg pexels:5194487 ...` shows them
    $P editor-kit/film/photos.py sky  name=NEW:.4:.06[:.45] ...        more empty sky ABOVE a photograph, saved as clips/NEW.jpg, so that the
                                                                       words stand over nothing: how much (part of its height), the strip that
                                                                       is mirrored, how soon it fades. For smooth skies, haze and walls
    $P editor-kit/film/photos.py clouds name=NEW:.35[:x0-x1@y,...]     the same for a sky WITH CLOUDS: the sky itself mirrored, sharp where it
                                                                       touches the photograph and softer the higher it goes. How much must not
                                                                       be more than the free sky. x0-x1@y: columns where a spire or a tree stands
                                                                       against the sky from the height y down (flat tops: y below zero, @-.06)
    $P editor-kit/film/photos.py turn NEW=name:left:.47:.59            a photograph that turns on the screen until what lies on its side stands up (the man on
                                                                       the Moon's wall, 1 January 2027): clips/NEW.mp4, 3.4 seconds. left or right: the edge
                                                                       that goes down; the middle of the thing (share of the width) before and after the turn
    $P editor-kit/film/photos.py look OUT.jpg HEIGHT COLUMNS name ...  pictures of clips/ on one sheet, with their sizes
    $P editor-kit/film/photos.py places OUT.jpg "neuschwanstein" ...   photographs of a place BY ITS NAME: public code on GitHub that writes the place beside an
                                                                       unsplash address. Best guesses first, ids in OUT.txt. Many are wrong: take only
                                                                       what you recognise. Ten searches a minute: up to nine places, in the background
    $P editor-kit/film/photos.py free sp 2027-01-05                    the places of GREAT_PHOTOS.md this account may show that day (seven days of rest)
    $P editor-kit/film/photos.py rest sp-name 2027-01-05 ...           which photographs of a plan are on the same account within seven days: change them
    $P editor-kit/film/photos.py rooms sp 2027-01-05 7 [name ...]      for each picture of clips/ the days on which this account may show it: look
                                                                       BEFORE you write the last line, a room already shown costs a new plan
    $P editor-kit/film/photos.py write                                 after the films are queued: every photograph they show gets its row in GREAT_PHOTOS.md
    $P editor-kit/film/photos.py found "Hallstatt, two sides" ID ...   a good photograph you found and did not use gets its row there too, as "free"

$FILM is the workspace, as for film.py. The number of every photograph fetched is kept in photos.txt there: the caption helpers and `rest` read it. The photograph itself is never touched: `sky` only adds above it. If the subject touches the
upper edge its tip comes back mirrored as a dark stain: choose another picture, or leave it as it is.
"""
import collections
import datetime
import io
import fcntl
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

Image.MAX_IMAGE_PIXELS = None
MOST = 4200                                                             # pixels on the long side: enough for a slow move on a phone's film


def clips():
    folder = Path(os.environ.get('FILM', '/tmp/film')) / 'clips'
    folder.mkdir(parents=True, exist_ok=True)
    return folder


@contextmanager
def alone():
    """Several `wild` and `get` may run at the same time: each one waits for its turn to write photos.txt and w/wild.json, and adds to what the others wrote."""
    with open(clips().parent / 'photos.lock', 'w') as turn:
        fcntl.flock(turn, fcntl.LOCK_EX)
        yield


def fetch(url, seconds=60):
    return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'curl/8'}), timeout=seconds).read()


def picture(data):
    return Image.open(io.BytesIO(data)).convert('RGB')


def unsplash(photo, width, quality):
    return picture(fetch(f'https://images.unsplash.com/photo-{photo}?w={width}&q={quality}&fm=jpg'))


def nasa(photo):
    """The largest picture NASA keeps under this id."""
    files = [x['href'].replace('http://', 'https://') for x in json.loads(fetch('https://images-api.nasa.gov/asset/' + urllib.parse.quote(photo)))['collection']['items']]
    files = [f for f in files if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    best = next((f for f in files if '~orig' in f), None) or next((f for f in files if '~large' in f), files[0])
    return picture(fetch(urllib.parse.quote(best, safe=':/~')))


def wild(out, *animals):
    """Photographs of animals and plants that their authors gave to everybody (CC0) on inaturalist.org: free for a shop too, no name to be written. What `get`
    may fetch is only what was found here, with its licence read in the answer."""
    memo = clips().parent / 'w' / 'wild.json'
    memo.parent.mkdir(parents=True, exist_ok=True)
    known, tiles = {}, []
    for animal in animals:
        ask = dict(taxon_name=animal, photo_license='cc0', photos='true', order_by='votes', per_page=40)
        for wait in (0, 20, 40):                                        # the address of a cloud machine is shared: a "slow down" is waited for, never pushed through
            time.sleep(wait)
            try:
                seen, n = json.loads(fetch('https://api.inaturalist.org/v1/observations?' + urllib.parse.urlencode(ask), 30))['results'], 0
                break
            except Exception as error:                                  # noqa: BLE001
                seen, n = [], 0
                print(animal, 'NOT ANSWERED', str(error)[:80])
        for one in seen:
            for shot in one['photos'][:3]:
                size = shot.get('original_dimensions') or {}
                if n < 16 and shot.get('license_code') == 'cc0' and max(size.get('width') or 0, size.get('height') or 0) >= 1600:
                    n += 1
                    known[str(shot['id'])] = dict(url=shot['url'], what=animal, place=one.get('place_guess') or '')
                    tiles.append((f"{shot['id']} {size['width']}x{size['height']}", shot['url']))
                    print(shot['id'], f"{size['width']}x{size['height']}", animal, '|', (one.get('place_guess') or '')[:60])
        tiles += [('', None)] * (-len(tiles) % 8)
    with alone():
        memo.write_text(json.dumps({**(json.loads(memo.read_text()) if memo.exists() else {}), **known}))
    got = tried(lambda x: (x[0], picture(fetch(re.sub(r'/square\.', '/medium.', x[1]), 25)) if x[1] else Image.new('RGB', (8, 8))), tiles)
    return sheet(out, [x for x in got if not isinstance(x, str)], 8, 240, 220)


def given(photo):
    """One of those photographs, whole (iNaturalist keeps 2048 pixels)."""
    memo = clips().parent / 'w' / 'wild.json'
    one = json.loads(memo.read_text()).get(photo.removeprefix('inat:')) if memo.exists() else None
    if not one:
        raise ValueError('look for it with "wild" first: the licence is read there')
    return picture(fetch(re.sub(r'/square\.', '/original.', one['url'])))


def pexels(photo, width=3000):
    """A photograph of pexels.com by its number (Pexels License: free for a shop too, no name to be written). Some exist only as .png."""
    i, why = photo.removeprefix('pexels:'), None
    for kind in ('jpeg', 'png'):
        try:
            return picture(fetch(f'https://images.pexels.com/photos/{i}/pexels-photo-{i}.{kind}?auto=compress&cs=tinysrgb&w={width}'))
        except Exception as e:
            why = why or e
    raise why


def save(im, name):
    if max(im.size) > MOST:
        im.thumbnail((MOST, MOST), Image.LANCZOS)
    im.save(clips() / f'{name}.jpg', quality=94, subsampling=0)
    return f'{name} {im.width}x{im.height}'


def tried(job, wanted):
    """Each on its own: one that is missing is named and the others arrive."""
    def one(x):
        try:
            return job(x)
        except Exception as error:                                      # noqa: BLE001
            return f'{x}: NOT FETCHED, {str(error)[:80]}'
    with ThreadPoolExecutor(6) as pool:
        return list(pool.map(one, wanted))


def sheet(out, tiles, columns, width, height):
    """tiles: (words above it, picture)."""
    o = Image.new('RGB', (columns * width, height * -(-len(tiles) // columns)), 'black')
    d = ImageDraw.Draw(o)
    for k, (words, im) in enumerate(tiles):
        x, y = width * (k % columns), height * (k // columns)
        im.thumbnail((width - 6, height - 20))
        o.paste(im, (x, y + 15))
        d.text((x + 2, y + 2), words, fill='yellow')
    o.save(out, quality=87)
    return f'{out} {o.width}x{o.height}'


def sky(im, more, strip, fade=.45, seed=7):
    """More empty sky above `im`: its own upper strip, mirrored, more and more blurred towards the top, with a little grain."""
    w, h = im.size
    extra, band = int(more * h), max(8, int(strip * h))
    src = np.asarray(im.convert('RGB'))
    k = np.arange(extra) % (2 * band)
    up = src[np.where(k < band, k, 2 * band - 1 - k)][::-1]             # the row that touches the photograph is its own first row
    whole = Image.fromarray(np.vstack([up, src[:band * 2]]))
    small = whole.resize((max(1, w // 8), max(1, whole.height // 8)), Image.BILINEAR).filter(ImageFilter.GaussianBlur(w / 8 / 40))
    soft = np.asarray(small.resize(whole.size, Image.BICUBIC))[:extra].astype(np.float32)
    far = np.clip(np.arange(extra)[::-1] / (extra * fade), 0, 1)[:, None, None] ** .8
    out = up.astype(np.float32) * (1 - far) + (soft + np.random.default_rng(seed).normal(0, 2.2, (extra, w, 1))) * far
    return Image.fromarray(np.vstack([out.clip(0, 255).astype(np.uint8), src]))


def clouds(im, more, things=()):
    """More sky above a sky with clouds. `things`: (x0, x1, y) = what stands against the sky, a cone with no width at the height y of the
    photograph and its whole width .12 lower: filled from both sides before the sky is mirrored, or it comes back upside down."""
    w, h = im.size
    n = int(more * h)
    s = np.asarray(im.crop((0, 0, w, n))).astype(np.float32).copy()
    for a, b, at in things:
        x0, x1 = a * w, b * w
        c = (x0 + x1) / 2
        for r in range(n):
            half = int((x1 - x0) / 2 * min(1, max(0, (r / h - at) / .12)))
            m = 2 * half
            if m < 2:
                continue
            l, q = int(c) - half, int(c) + half
            left, right = s[r][max(0, l - m):l][::-1], s[r][q:min(w, q + m)][::-1]
            left = right if len(left) < 40 else left
            right = left if len(right) < 40 else right
            left, right = (np.concatenate([v, v[::-1]] * (m // (2 * len(v)) + 1))[:m] for v in (left, right))
            t = np.linspace(0, 1, m)[:, None]
            t = t * t * (3 - 2 * t)
            s[r][l:q] = left * (1 - t) + right * t
    base = Image.fromarray(s.clip(0, 255).astype(np.uint8)).transpose(Image.FLIP_TOP_BOTTOM)
    soft = [0, 8, 24, 60, 120]
    layers = np.stack([np.asarray(base if r == 0 else base.filter(ImageFilter.GaussianBlur(r * w / 4200))).astype(np.float32) for r in soft])
    y = np.arange(n)
    k = (n - 1 - y) / max(1, n - 1) * (len(soft) - 1)
    i = np.minimum(k.astype(int), len(soft) - 2)
    f = (k - i)[:, None, None]
    top = layers[i, y] * (1 - f) + layers[i + 1, y] * f + np.random.default_rng(5).normal(0, 1.6, (n, w, 1))
    return Image.fromarray(np.vstack([top.clip(0, 255).astype(np.uint8), np.asarray(im)]))


def book():
    """{name in clips/: number}: what `get`, `nasa`, `sky` and `clouds` wrote down."""
    f = clips().parent / 'photos.txt'
    return dict(x.split(None, 1) for x in f.read_text().splitlines() if x.strip()) if f.exists() else {}


def note(**names):
    f = clips().parent / 'photos.txt'
    with alone():
        f.write_text('\n'.join(f'{a} {b}' for a, b in {**book(), **{a: b for a, b in names.items() if b}}.items()) + '\n')


def uses(brand=None):
    """{number of a photograph: [(brand, day, film)]} from the captions of every film made; the names NASA gives count too."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import film
    out = {}
    for who, day, name, _, post in film.films():
        if day and (brand is None or who == brand):
            for line in post.get('footage') or []:
                for i in {*re.findall(r'\d{10,13}-[0-9a-f]{12}', str(line)), *re.findall(r'NASA photo ([\w-]+)', str(line)), *('inat:' + x for x in re.findall(r'iNaturalist photo (\d+)', str(line))),
                          *('pexels:' + x for x in re.findall(r'Pexels photo (\d+)', str(line)))}:
                    out.setdefault(i, []).append((who, day, name))
    return out


def near(day, when, days=7):
    return abs((datetime.date.fromisoformat(when) - datetime.date.fromisoformat(day)).days) < days


def free(brand, day):
    seen = uses(brand)
    for line in LIBRARY.read_text().splitlines():
        cells = [c.strip() for c in line.strip('| ').split('|')]
        ids = re.findall(r'\d{10,13}-[0-9a-f]{12}', cells[1]) if len(cells) > 2 else []
        yes = [i for i in ids if not any(near(day, d) for _, d, _ in seen.get(i, []))]
        if yes:
            last = max((d for i in yes for _, d, _ in seen.get(i, [])), default=None)
            print(f"{cells[0]} | {', '.join(yes)} | {'last on this account ' + last if last else 'never on this account'}")


def hoodie_keys(plan, post=None):
    """Use the filmed ending. A replacement by resell.py can leave the old cards in .post.json."""
    keys = set()
    shop_ending = False
    for shot in plan.get('shots') or []:
        for field, prefix, suffix in [('photo', 'hoodie-', '.jpg'), ('clip', 'shop-', '.mp4')]:
            value = shot.get(field) or ''
            if isinstance(value, str) and value.startswith(prefix) and value.endswith(suffix):
                keys.add(value[len(prefix):-len(suffix)])
                if field == 'clip':
                    shop_ending = True
    # Older films can have several cards but only one named hoodie shot.
    if not shop_ending and post:
        keys.update(post.get('cards') or [])
    return keys


def hoodie_conflicts(name, day, keys, shop, films):
    def picture(key):
        return shop.get(key, {}).get('same', key)

    for who, when, other, plan, post in films:
        if who != 'gms' or not when or other == name or not near(day, when, 2):
            continue
        shown = hoodie_keys(plan, post)
        for key in sorted(keys):
            matches = sorted(c for c in shown if c in shop and picture(c) == picture(key))
            if matches:
                yield key, key if key in matches else matches[0], when, other


def rest(name, day):
    spec = json.loads((clips().parent / 'r' / f'{name}.json').read_text())
    known, seen, bad = book(), uses(spec['brand']), 0
    for photo in sorted({s['photo'].rsplit('.', 1)[0] for s in spec['shots'] if s.get('photo') and not s['photo'].startswith('hoodie-')}):
        number = known.get(photo, '').removeprefix('nasa:')
        if not number:
            print(f'{name}: {photo} has no number in photos.txt')
        for _, when, other in seen.get(number, []) if number else []:
            if near(day, when) and other not in (name, name.split('-', 1)[-1]):
                bad += 1
                print(f'{name}: CHANGE {photo}, this account shows it on {when} ({other})')
    keys = hoodie_keys(spec) if spec['brand'] == 'gms' else set()
    if keys:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import film
        shop = json.loads((Path(__file__).resolve().parent / 'ours' / 'hoodies' / 'hoodies.json').read_text())
        for hoodie, shown, when, other in hoodie_conflicts(name, day, keys, shop, film.films()):
            bad += 1
            what = 'it' if hoodie == shown else f'the same photograph ({shown})'
            print(f'{name}: CHANGE the hoodie {hoodie}, {what} is shown on {when} ({other}): two days of rest')
    if not bad:
        print(name, 'nothing repeated')


def rooms(brand, day, days=7, *names):
    """For each photograph of clips/ the days, from `day` on, on which the account may show it."""
    seen, by, first = uses(brand), {}, datetime.date.fromisoformat(day)
    for name, number in book().items():
        if not names or name in names:
            by.setdefault(number.removeprefix('nasa:'), []).append(name)
    for number, same in sorted(by.items(), key=lambda x: x[1]):
        days_ = [(first + datetime.timedelta(i)).isoformat() for i in range(int(days))]
        yes = [d[5:] for d in days_ if not any(near(d, w) for _, w, _ in seen.get(number, []))]
        print('/'.join(same), '| free', ' '.join(yes) if len(yes) < len(days_) else 'always', '| shown', ' '.join(sorted({w[5:] for _, w, _ in seen.get(number, [])})) or 'never')


LIBRARY = Path(__file__).resolve().parents[2] / 'editorial/real-footage/GREAT_PHOTOS.md'


def add(rows, nasa=False):
    """Rows at the end of the first table of GREAT_PHOTOS.md, or of the second one, NASA's."""
    text = LIBRARY.read_text()
    first, middle, second = text.partition('\nNot to be used: the "Lite dataset"')
    if nasa:
        second = second.rstrip('\n') + '\n' + ''.join(r + '\n' for r in rows)
    else:
        first = first.rstrip('\n') + '\n' + ''.join(r + '\n' for r in rows)
    LIBRARY.write_text(first + middle + second)


def write():
    """One row for each film whose photographs are not in the list yet."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import film
    known = LIBRARY.read_text()
    for who, day, name, _, post in sorted(film.films(), key=lambda x: x[1]):
        for nasa, form in ((False, r'photo (\d{10,13}-[0-9a-f]{12}) \((.*)\)'), (True, r'NASA photo ([\w-]+) \((.*)\)'), (True, r'iNaturalist photo (\d+) \((.*)\), given'),
                           (False, r'Pexels photo (\d+) \((.*)\), Pexels License')):
            new = {m[1]: re.sub(r'[;,] more (sky|room) above it', '', m[2]) for line in post.get('footage') or [] for m in [re.search(form, str(line))] if m and m[1] not in known}
            if new and day >= '2026-12-31':
                full = name if name.startswith(who + '-') else f'{who}-{name}'
                when = datetime.date.fromisoformat(day)
                row = f"| {'; '.join(new.values()).replace('|', '/')} | {', '.join(('inat:' if 'iNaturalist' in form else 'pexels:' if 'Pexels' in form else '') + i for i in new)} | {full}, {when.day} {when:%B} |"
                add([row], nasa)
                known += row
                print(row[:200])


def found(what, *ids):
    known = LIBRARY.read_text()
    new = [i for i in ids if i not in known]
    print(f'{what}: {len(new)} new, {len(ids) - len(new)} already there')
    if new:
        add([f"| {what} | {', '.join(new)} | free |"], nasa=not re.fullmatch(r'\d{10,13}-[0-9a-f]{12}|pexels:\d+', new[0]))


def places(out, *names):
    """Numbers of Unsplash photographs that public code on GitHub writes beside the name of a place."""
    memo = clips().parent / 'w' / 'gh'
    memo.mkdir(parents=True, exist_ok=True)
    rows = []
    for place in names:
        kept = memo / (re.sub(r'\W+', '-', place.lower()) + '.json')
        if not kept.exists():
            r = subprocess.run(['gh', 'api', '-X', 'GET', 'search/code', '-f', f'q="images.unsplash.com" {place}', '-f', 'per_page=60', '-H', 'Accept: application/vnd.github.text-match+json'],
                               capture_output=True, text=True, timeout=50)
            if r.returncode:
                print(place, 'REFUSED', r.stderr[:160].replace('\n', ' '))
                continue
            kept.write_text(json.dumps([[m['fragment'] for m in i.get('text_matches', [])] for i in json.loads(r.stdout)['items']]))
            time.sleep(6.2)
        words, score = [w for w in re.findall(r'\w+', place.lower()) if len(w) > 3] or [place.lower()], collections.Counter()
        for fragment in (f for found in json.loads(kept.read_text()) for f in found):
            for m in re.finditer(r'photo-(\d{10,13}-[0-9a-f]{12})', fragment):
                beside = fragment.lower()[max(0, m.start() - 160):m.end() + 160]
                hit = sum(w in beside for w in words)
                if hit:
                    score[m[1]] += hit / len(words) * (1.5 if hit == len(words) else .6)
        rows += [(place, i) for i, _ in score.most_common(8)] + [(place, None)] * max(0, 8 - len(score))
    Path(out).with_suffix('.txt').write_text(''.join(f'{p}\t{i}\n' for p, i in rows if i))
    got = dict(x for x in tried(lambda i: (i, unsplash(i, 360, 65)), sorted({i for _, i in rows if i})) if not isinstance(x, str))
    tiles = [(f'{p} {i[:13]}' if i else '', got[i].copy() if i in got else Image.new('RGB', (10, 10))) for p, i in rows]
    print(sheet(out, tiles, 8, 230, 200) if tiles else 'nothing found')


def turned(second, side, before, after, width, wide, height):
    """What Image.transform needs to draw the photograph at this second: it stays still, turns in one second, then comes slowly closer. The frame is always full."""
    u = max(0, min(1, second - .25))
    e = u * u * (3 - 2 * u)
    way = 1 if side == 'left' else -1
    angle, cx, cy = way * np.pi / 2 * e, (before + (after - before) * e) * width, (.5 + .03 * e) * height
    c, s = abs(np.cos(angle)), abs(np.sin(angle))
    need = max((1080 * c + 1920 * s) / 2 / min(cx, wide - cx), (1080 * s + 1920 * c) / 2 / min(cy, height - cy)) * (1.004 + .024 * max(0, second - 1.25))
    a, b = np.cos(angle) / need, np.sin(angle) / need
    return (a, -b, cx - a * 540 + b * 960, b, a, cy - b * 540 - a * 960)


def turn(photo, new, side='left', before=.5, after=.5):
    """The edge `side` goes down. Behind the head there must be room for the words: the photograph is mirrored there for a quarter of its width."""
    src = np.asarray(Image.open(photo).convert('RGB'))
    if side == 'right':
        src, before, after = src[:, ::-1], 1 - before, 1 - after       # one way only: the other one is its mirror, mirrored back at the end
    height, width = src.shape[:2]
    img = Image.fromarray(np.pad(src, ((0, 0), (0, int(width * .24)), (0, 0)), mode='reflect'))
    full, light = clips() / f'{new}.mp4', clips().parent / 'clips360' / f'{new}.mp4'
    pipe = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '30', '-i', '-', '-vf', ('hflip,' if side == 'right' else '') + 'format=yuv420p',
                             '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15', '-g', '30', str(full)], stdin=subprocess.PIPE)
    for k in range(102):
        pipe.stdin.write(np.asarray(img.transform((1080, 1920), Image.AFFINE, turned(k / 30, 'left', before, after, width, img.width, height), resample=Image.BICUBIC)).tobytes())
    pipe.stdin.close()
    pipe.wait()
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(full), '-vf', 'scale=360:-2', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '24', '-g', '15', str(light)], check=True)
    return full


def main(what, *rest):
    if what == 'ids':
        got = [x for x in tried(lambda i: (i, pexels(i, 420) if i.startswith('pexels:') else unsplash(i, 420, 70)), rest[1:])]
        print(*[x for x in got if isinstance(x, str)], sheet(rest[0], [x for x in got if not isinstance(x, str)], 8, 230, 250), sep='\n')
    elif what in ('get', 'nasa'):
        job = (lambda i: given(i) if i.startswith('inat:') else pexels(i) if i.startswith('pexels:') else unsplash(i, MOST, 90)) if what == 'get' else nasa
        known = book()

        def one(a):
            name, number = a.split('=', 1)
            before = known.get(name)
            if before and before != ('nasa:' if what == 'nasa' else '') + number and (clips() / f'{name}.jpg').exists():
                return f'{name}: NOT FETCHED, that name is already the photograph {before} (a plan may still need it): take another name'
            return save(job(number), name)
        done = tried(one, rest)
        print(*done, sep='\n')
        note(**{a.split('=', 1)[0]: ('nasa:' if what == 'nasa' else '') + a.split('=', 1)[1] for a, d in zip(rest, done) if 'NOT FETCHED' not in d})
    elif what == 'find':
        tiles = []
        for q in rest[1:]:
            print('##', q)
            for i in json.loads(fetch('https://images-api.nasa.gov/search?media_type=image&page_size=24&q=' + urllib.parse.quote(q), 20))['collection']['items'][:24]:
                thumb = next((x['href'] for x in i.get('links', []) if 'thumb' in x['href']), None)
                if thumb:
                    tiles.append((i['data'][0]['nasa_id'], thumb.replace('http://', 'https://')))
                    print('  ', i['data'][0]['nasa_id'], '|', i['data'][0].get('title', '')[:70])
        got = tried(lambda x: (x[0][:34], picture(fetch(urllib.parse.quote(x[1], safe=':/~'), 20))), tiles)
        print(sheet(rest[0], [x for x in got if not isinstance(x, str)], 8, 230, 200))
    elif what == 'sky':
        for a in rest:
            name, how = a.split('=', 1)
            new, more, strip, *fade = how.split(':')
            print(save(sky(Image.open(clips() / f'{name}.jpg'), float(more), float(strip), *map(float, fade)), new))
            note(**{new: book().get(name)})
    elif what == 'turn':
        for a in rest:
            new, how = a.split('=', 1)
            name, edge, before, after = how.split(':')
            print(turn(clips() / f'{name}.jpg', new, edge, float(before), float(after)))
    elif what == 'clouds':
        for a in rest:
            name, how = a.split('=', 1)
            new, more, *there = how.split(':')
            things = [(*map(float, x.partition('@')[0].split('-')), float(x.partition('@')[2] or 0)) for x in there[0].split(',')] if there else []
            print(save(clouds(Image.open(clips() / f'{name}.jpg').convert('RGB'), float(more), things), new))
            note(**{new: book().get(name)})
    elif what == 'look':
        out, height, columns = rest[0], int(rest[1]), int(rest[2])
        tiles = [(f'{n} {i.width}x{i.height}', i.convert('RGB')) for n in rest[3:] for i in [Image.open(clips() / f'{n}.jpg')]]
        print(sheet(out, tiles, columns, height, height + 20))
    elif what == 'places':
        places(*rest)
    elif what == 'wild':
        print(wild(*rest))
    elif what == 'free':
        free(*rest)
    elif what == 'rooms':
        rooms(*rest)
    elif what == 'write':
        write()
    elif what == 'found':
        found(*rest)
    elif what == 'rest':
        for name, day in zip(rest[::2], rest[1::2]):
            globals()['rest'](name, day)
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    if len(sys.argv) < 3 and sys.argv[1:] != ['write']:
        sys.exit(__doc__)
    main(*sys.argv[1:])
