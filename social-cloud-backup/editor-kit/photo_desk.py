#!/usr/bin/env python3
"""Choosing photos and points for SocialPerks and Sowld without surprises (25 December 2026). It only reads: nothing is queued.

    python3 photo_desk.py used  <ids>                          the posts of both accounts that already show each photo
    python3 photo_desk.py sheet out.jpg <ids>                  candidates side by side, a red mark at each tenth of the width
    python3 photo_desk.py zoom  out.jpg <id:x0,y0,x1,y1> ...   parts of photos at full detail: brands, names, years, faces
    python3 photo_desk.py sizes <NASA ids>                     the files NASA really has, with their pixels
    python3 photo_desk.py nasa  "two or three words" [n]       NASA's library: id, date, title
    python3 photo_desk.py nasa  <NASA id>                      date, author and official caption, to check a fact
    python3 photo_desk.py look  out.jpg <carousel folders>     every slide of drawn posts, big enough to read
    python3 photo_desk.py said  sp 2026-12-25 2027-01-07       titles and points already used, so that a list does not repeat
    python3 photo_desk.py days  [15]                           Reels of each account day by day, how many are missing, which slots to take
    python3 photo_desk.py turns [4]                            who makes what: the Reels each of the four still owes, and the slots to take
    python3 photo_desk.py order sp 2027-01-08 [2027-01-09]     at what hour each post of a day leaves, and its text box
    python3 photo_desk.py sums  "sp-2027-01-08-[1-8]" [HEAD]   before pushing from a small clone: the files staged (or in a commit)
                                                               are those of queue.json, no id or title twice, every day complete

An id is the number in the address of a Pexels page, a NASA id (nasa:8109563 when it is only digits) or a file of this
folder. Photos already looked at, good and bad, are in PHOTOS.md. How a day is made: README.md.
"""
import datetime as dt
import hashlib
import io
import json
import re
import sys
import urllib.parse
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageDraw, ImageFile, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path[:0] = [str(HERE), str(ROOT)]
import europe_photo_item as E  # noqa: E402

Image.MAX_IMAGE_PIXELS = None  # NASA panoramas go past Pillow's default ceiling
MINUTE = {'sp': 47, 'sin': 23, 'gms': 17}


def ask(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'photo-carousel/1.0'}), timeout=60)


def addresses(i, width=900):
    """Where a photo may be. Some Pexels photos exist only as .png, and NASA lacks some sizes (403 or 404)."""
    if i.isdigit():
        return [f'https://images.pexels.com/photos/{i}/pexels-photo-{i}.{e}?auto=compress&cs=tinysrgb&w={width}' for e in ('jpeg', 'png')]
    i = urllib.parse.quote(i.removeprefix('nasa:'))
    return [f'https://images-assets.nasa.gov/image/{i}/{i}~{s}.jpg' for s in (('medium', 'large', 'orig') if width <= 1000 else ('large', 'orig', 'medium'))]


def photo(i, width=900):
    for p in (Path(i), ROOT / i):
        if p.is_file():
            return Image.open(p).convert('RGB')
    for u in addresses(i, width):
        try:
            with ask(u) as r:
                return Image.open(io.BytesIO(r.read())).convert('RGB')
        except (OSError, ValueError):
            continue
    return None


def board(out, cells, cols, w, h, marks=False):
    """Labelled pictures on one white sheet."""
    s = Image.new('RGB', (w * cols, (h + 28) * max(1, -(-len(cells) // cols))), 'white')
    d, full = ImageDraw.Draw(s), ImageFont.load_default(20)
    for k, (label, im) in enumerate(cells):
        f = ImageFont.load_default(min(20, int(20 * (w - 8) / full.getlength(label))))  # long NASA names stay in their cell
        im.thumbnail((w - 6, h), Image.LANCZOS)
        x, y = k % cols * w + 3, k // cols * (h + 28) + 26
        s.paste(im, (x, y))
        d.text((x, y - 25), label, font=f, fill='black')
        for t in range(1, 10) if marks else ():
            d.line([(x + im.width * t // 10, y), (x + im.width * t // 10, y + (14 if t == 5 else 7))], fill='red', width=2)
    s.save(out, quality=88)


def sheet(out, ids):
    ids = list(dict.fromkeys(ids))
    with ThreadPoolExecutor(8) as ex:
        got = list(zip(ids, ex.map(photo, ids)))
    cells = [(i, im) for i, im in got if im]
    board(out, cells, *((4, 500, 620) if len(cells) <= 12 else (8, 260, 320)), marks=True)
    lost = [i for i, im in got if not im]
    print(f'{len(cells)} photos in {out}' + (f'; not found: {" ".join(lost)}' if lost else ''))


def zoom(out, parts):
    def cut(a):
        i, box = a.rsplit(':', 1)
        im = photo(i, 2400)
        if not im:
            sys.exit(f'{i} not found')
        x0, y0, x1, y1 = (float(v) for v in box.split(','))
        part = im.crop((round(x0 * im.width), round(y0 * im.height), round(x1 * im.width), round(y1 * im.height)))
        k = min(634 / part.width, 660 / part.height)
        return f'{i} {part.width}x{part.height}', part.resize((max(1, round(part.width * k)), max(1, round(part.height * k))), Image.LANCZOS)
    with ThreadPoolExecutor(6) as ex:
        cells = list(ex.map(cut, parts))
    board(out, cells, min(3, len(cells)), 640, 660)
    print(f'{len(cells)} parts in {out}')


def pixels(url):
    """Width and height, from the first bytes only."""
    p = ImageFile.Parser()
    with ask(url) as r:
        while not p.image and (b := r.read(65536)):
            p.feed(b)
    return p.image.size if p.image else None


def sizes(ids):
    for i in ids:
        i = i.removeprefix('nasa:')
        with ask('https://images-api.nasa.gov/asset/' + urllib.parse.quote(i)) as r:
            files = [x['href'].replace('http://', 'https://').replace(' ', '%20') for x in json.load(r)['collection']['items']]
        rows = [(m[1], pixels(u)) for u in files if (m := re.search(r'~(orig|large|medium)\.(?:jpe?g|png)$', u, re.I))]
        print(i, ' '.join(f'{n} {p[0]}x{p[1]}' for n, p in rows if p) or 'no picture')


def nasa(text, n=12):
    def search(**q):
        with ask('https://images-api.nasa.gov/search?' + urllib.parse.urlencode(q)) as r:
            return json.load(r)['collection']['items']
    one = search(nasa_id=text) if ' ' not in text else []
    for it in one or search(q=text, media_type='image', page_size=n)[:int(n)]:
        d = it['data'][0]
        print(d['nasa_id'], '|', d.get('date_created', '')[:10], '|', d.get('secondary_creator') or d.get('photographer') or d.get('center', ''), '|', d['title'][:110])
        if one:
            print(re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', d.get('description', '')))[:2000])


def look(out, folders):
    cells = [('/'.join(f.parts[-4:]), Image.open(f).convert('RGB')) for d in folders for f in sorted(Path(d).glob('slide-*.jpg'))]
    if not cells:
        sys.exit('no slides there: draw the post first')
    board(out, cells, 4, 486, 600)
    print(f'{len(cells)} slides in {out}')


def queued():
    return json.loads((ROOT / 'queue.json').read_text(encoding='utf-8'))


def posts(brand, first, last='9999-12-31'):
    """(folder, carousel.json) of every queued or published post between two days, also those a sparse clone keeps in git."""
    days = [f'queue/{brand}/{d}' for d in sorted({x['date'] for x in queued() if x['brand'] == brand and first <= x['date'] <= last})]
    out = E.left_out(days) if days else {}
    out.update({str(f.relative_to(ROOT)): f.read_text(encoding='utf-8') for d in days for f in (ROOT / d).glob('*/carousel.json')})
    return [(p.rsplit('/', 1)[0], json.loads(t)) for p, t in sorted(out.items())]


def used(ids):
    since = str(dt.date.today() - dt.timedelta(E.REUSE_DAYS + 7))
    where = {}
    for b in E.HANDLE:
        for folder, c in posts(b, since):
            for s in c.get('photo_sources') or []:
                if isinstance(s, str):
                    where.setdefault(E.photo_key(s), []).append(folder.removeprefix('queue/'))
    for i in dict.fromkeys(ids):
        print(i, ', '.join(sorted(set(where.get(i.removeprefix('nasa:').lower(), [])))) or 'free')


def said(brand, first, last):
    for folder, c in posts(brand, first, last):
        print(folder.removeprefix('queue/'), '|', c.get('title'))
        for x in c.get('points') or []:
            print('    ', x if isinstance(x, str) else ' / '.join(y if isinstance(y, str) else ' '.join(map(str, y)) for y in x))


GOAL, AFTER = dict(sp=15, sin=15, gms=15), 10  # good Reels a day on the profile until policy.HOLIDAY_TO, then ten (owner, 30 December 2026, section 0g); the hours of the day are the ceiling
# Everybody makes videos, each one its own part (owner, 26 December 2026, evening; AUTOMATION_RULES.md, section 3): brand, first and last slot.
SHARE = {'Claude 96': ('gms', 1, 8), 'Claude 879': ('sp', 1, 15), 'Claude mim': ('sin', 1, 15), 'Codex': ('gms', 9, 16)}


def goal_of(brand, day):
    import policy
    return min(GOAL[brand] if day <= policy.HOLIDAY_TO else AFTER, len(policy.post_hours(brand, day)))


def days(n=15):
    """From today in each market: the Reels queued and how many are missing. Carousels do not go out any more: each one is a slot to fill."""
    import policy
    now, items = dt.datetime.now(dt.timezone.utc), queued()
    for k in range(int(n)):
        row = []
        for b in ('sp', 'sin', 'gms'):
            day = str(policy.local_now(now, b).date() + dt.timedelta(k))
            mine = [x.get('kind') == 'reel' for x in items if x['brand'] == b and x['date'] == day and not policy.strangers(x)]
            line = sum(x['brand'] == b and x['date'] == day and policy.strangers(x) for x in items)
            goal = goal_of(b, day)
            row.append(f'{b} {day}: {sum(mine)} Reels' + (f', {goal - sum(mine)} MISSING' if sum(mine) < goal else f', room for {room}' if (room := len(policy.post_hours(b, day)) - sum(mine)) > 0 else '') + (f' ({len(mine) - sum(mine)} carousels to replace)' if not all(mine) else '') + (f', {line} for strangers' if line else ''))
        print(' | '.join(f'{x:<62}' for x in row).rstrip())


def turns(n=4):
    """What each of the four owes from today on: its Reels already queued, how many are missing and in which slots. A list is an empty slot."""
    import policy
    now, items = dt.datetime.now(dt.timezone.utc), queued()
    for who, (b, first, last) in SHARE.items():
        for k in range(int(n)):
            day = str(policy.local_now(now, b).date() + dt.timedelta(k))
            hours = len(policy.post_hours(b, day))
            slots = range(first, min(last, hours) + 1)
            made = {x['slot'] for x in items if x['brand'] == b and x['date'] == day and x.get('kind') == 'reel' and x['slot'] in slots}
            goal = min(len(slots), round(goal_of(b, day) * len(slots) / hours))
            owes = max(0, goal - len(made))
            print(f'{who:<11} {b:<3} {day}: {len(made)} of {goal} Reels' + (f', {owes} MISSING, slots free {", ".join(str(x) for x in slots if x not in made)}' if owes else ''))


def order(brand, first, last=None):
    import policy
    items = queued()
    box = {f: c.get('box', '') for f, c in posts(brand, first, last or first)}
    for day in sorted({x['date'] for x in items if x['brand'] == brand and first <= x['date'] <= (last or first)}):
        both = [x for x in items if x['brand'] == brand and x['date'] == day]
        mine, state, hours = policy.lane(both, False), {}, policy.post_hours(brand, day)
        total = policy.planned(mine, brand, 'ig', day, {}) if day >= policy.VIDEO_FROM else len(mine)
        print(f'{day}: {len(mine)} posts, {total} go out, {len(hours)} hours')
        for k in range(len(mine)):
            x = policy.next_item(mine, brand, 'ig', day, state)
            if not x:
                break
            state[x['id'] + ':ig'] = 1
            slot = policy.leaves(k, total, len(hours)) if day >= policy.VIDEO_FROM else k
            reel = x.get('kind') == 'reel'
            print(f"  {hours[slot]:02d}:{MINUTE[brand]}" if slot < len(hours) else '  no hour', 'Reel    ' if reel else 'carousel', x['slot'], '-' if reel else box.get(x['folder'], ''), x['title'])
        for x in sorted((x for x in mine if x['id'] + ':ig' not in state), key=lambda x: x['slot']):
            print('  stays in carousel', x['slot'], box.get(x['folder'], ''), x['title'])
        for x in sorted(policy.lane(both, True), key=lambda x: x['slot']):
            print('  for strangers', x['slot'], x['title'])


def sums(pattern, tree=''):
    """What controller.py --validate checks, for the posts of a small clone, which has no old slides on the disk."""
    import policy
    git = E.git
    whole, bad = json.loads(git('show', f'{tree}:./queue.json') or b'[]'), []
    for what, key in ('id', lambda x: x['id']), ('title', lambda x: (x['brand'], x['title'])):
        bad += [f'{what} used twice: {k}' for k, n in Counter(map(key, whole)).items() if n > 1]
    for b, day in sorted({(x['brand'], x['date']) for x in whole}):
        if not policy.daily_inventory_complete([x for x in whole if x['brand'] == b and x['date'] == day], day):
            bad.append(f'{b} {day}: the day needs a Reel and different slots, up to its ceiling')
    items, want = [x for x in whole if re.fullmatch(pattern, x['id'])], {}
    if not items:
        sys.exit(f'no post of queue.json is called {pattern}')
    for x in items:
        want.update({f"{x['folder']}/{n}": h for n, h in x['sha256'].items()})
        want.update({f"{x['folder'].rsplit('/', 1)[0]}/{x['reel_dir']}/{n}": h for n, h in (x.get('reel_sha256') or {}).items()})
    folders = sorted({p.rsplit('/', 1)[0] for p in want})
    rows = git(*(('ls-tree', '-r', tree) if tree else ('ls-files', '-s')), '--', *folders).decode().splitlines()
    have = {path: next(f for f in row.split() if len(f) == 40) for row, path in (r.split('\t', 1) for r in rows)}
    bad += [f'{p}: ' + ('missing' if p in want else 'not in queue.json') for p in sorted(set(want) ^ set(have))]
    here = set(git('cat-file', '--batch-all-objects', '--unordered', '--batch-check=%(objectname)').decode().split())
    E.bring(set(have.values()) - here)
    got = io.BytesIO(git('cat-file', '--batch', input=''.join(have[p] + '\n' for p in sorted(have)).encode()))
    for p in sorted(have):
        text = got.read(int(got.readline().split()[2]) + 1)[:-1]
        if p in want and hashlib.sha256(text).hexdigest() != want[p]:
            bad.append(f'{p}: changed after it was queued')
    print('\n'.join([*bad, f'{len(items)} posts, {len(want)} files, {len(bad)} wrong']))
    if bad:
        sys.exit(1)


def main(argv):
    does = dict(used=lambda *a: used(a), sheet=lambda out, *a: sheet(out, a), zoom=lambda out, *a: zoom(out, a), sizes=lambda *a: sizes(a),
                nasa=nasa, look=lambda out, *a: look(out, a), said=said, days=days, turns=turns, order=order, sums=sums)
    if not argv or argv[0] not in does or (len(argv) < 2 and argv[0] not in ('days', 'turns')):
        sys.exit(__doc__)
    does[argv[0]](*argv[1:])


if __name__ == '__main__':
    main(sys.argv[1:])
