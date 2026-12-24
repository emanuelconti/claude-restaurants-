#!/usr/bin/env python3
"""SocialPerks and Sowld posts in the viral style, a batch at a time (owner, 22 December 2026: three times the posts).

    python3 viral_item.py check  batch.json          # every rule, nothing drawn
    python3 viral_item.py render batch.json sheet.jpg # slides in queue/<brand>/<date>/carousel-<slot> and one contact sheet
    python3 viral_item.py queue  batch.json "what you looked at"   # after looking at every slide

batch.json: a list of
  {"brand": "sp" | "sin", "date": "2026-12-24", "slot": 3, "format": 6, "lang": "es" | "en",
   "title": "at most 9 words", "accent": ["the word", "in colour"], "points": ["0 to 3 lines", "at most 10 words"],
   "photos": ["cover", "one per point"],     Unsplash id (free licence) or https URL, optionally #crop=x0,y0,x1,y1
   "cta_title": "the answer", "cta_line": "one easy action", "body": "caption text", "tags": "#at #most #5",
   "sources": ["where a fact comes from"], "credits": "authors, when the licence asks for them"}

Checked: words (content_review), titles never used before by the account, a free slot from 1 to 8, a format number of
VIRAL_FORMATS.md, at most 5 hashtags, no dash, no photo the account showed in the last 14 days or in another post of the
batch, a source for every post of format 12 (a story is true or it is not posted).
"""
import datetime as dt
import glob
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path[:0] = [str(HERE), str(ROOT)]
PILL = {'sp': '@trysocialperks', 'sin': '@sowld_robotics'}
LOOK = {'sp': 'sp', 'sin': 'sowld'}
DAYS = 14


def words(t):
    return len(re.findall(r"[\w$%'’]+", t or ''))


def photo_key(src):
    src = src.split('#')[0].split('?')[0]
    m = re.search(r'\d{10,13}-[0-9a-f]{12}', src)
    return m.group(0) if m else src.rsplit('/', 1)[-1]


def shown(brand, day, own=()):
    """Every photo id or file name in the account's posts of the 14 days before and after that day,
    except the folders being drawn now (own)."""
    out = {}
    d0 = dt.date.fromisoformat(day)
    for n in range(-DAYS + 1, DAYS):
        d = (d0 + dt.timedelta(days=n)).isoformat()
        for f in glob.glob(str(ROOT / 'queue' / brand / d / '**' / '*.json'), recursive=True):
            if Path(f).parent in own:
                continue
            text = Path(f).read_text(errors='ignore')
            for i in re.findall(r'\d{10,13}-[0-9a-f]{12}', text):
                out.setdefault(i, d)
            for i in re.findall(r'[\w.-]+\.(?:jpg|jpeg|png)', text):
                out.setdefault(i, d)
    return out


def caption(x):
    return '\n\n'.join([x['title'], x['body']] + ([x['credits']] if x.get('credits') else []) + [x['tags']])


def problems(batch):
    queue = json.loads((ROOT / 'queue.json').read_text())
    p, used, titles, slots = [], {}, set(), set()
    own = {folder(x) for x in batch if {'brand', 'date', 'slot'} <= set(x)}
    for x in batch:
        me = f"{x.get('brand')}-{x.get('date')}-{x.get('slot')}"
        miss = [k for k in ('brand', 'date', 'slot', 'format', 'title', 'accent', 'points', 'photos', 'cta_title', 'body', 'tags') if k not in x]
        if miss:
            p.append(f'{me}: missing {miss}'); continue
        if x['brand'] not in PILL or not 1 <= x['slot'] <= 8 or x['format'] not in range(1, 18):
            p.append(f'{me}: brand, slot 1 to 8 or format 1 to 17 is wrong')
        import content_review
        if x['date'] >= content_review.USEFUL_FROM:
            p += [f'{me}: {i}' for i in content_review.useful_problems(x)]
        if any(q['id'] == me for q in queue) or me in slots:
            p.append(f'{me}: the slot is taken')
        slots.add(me)
        t = (x['brand'], x['title'].strip().lower())
        if t in titles or any((q['brand'], q['title'].strip().lower()) == t for q in queue):
            p.append(f'{me}: title already used')
        titles.add(t)
        if words(x['title']) > 9 or words(x['cta_title']) > 9 or words(x.get('cta_line')) > 10 or any(words(t) > 10 for t in x['points']):
            p.append(f'{me}: too many words on a slide')
        body = caption(x).rsplit('\n\n', 1)[0]
        if len(body.split()) > 70:
            p.append(f'{me}: caption has {len(body.split())} words, at most 70')
        if not 1 <= len(x['tags'].split()) <= 5:
            p.append(f'{me}: 1 to 5 hashtags')
        if re.search('[\u2013\u2014]', json.dumps([x['title'], x['points'], x['cta_title'], x.get('cta_line'), x['body']], ensure_ascii=False)):
            p.append(f'{me}: a dash')
        if len(x['points']) > 3 or len(x['photos']) != len(x['points']) + 1:
            p.append(f'{me}: 0 to 3 points, and one photo for the cover plus one per point')
        if x['format'] == 12 and not x.get('sources'):
            p.append(f'{me}: a true story needs its sources')
        seen = shown(x['brand'], x['date'], own)
        for s in x['photos']:
            k = photo_key(s)
            if k in seen:
                p.append(f'{me}: photo {k} was shown on {seen[k]}')
            if used.get((x['brand'], k), me) != me:
                p.append(f'{me}: photo {k} is also in {used[(x["brand"], k)]}')
            used[(x['brand'], k)] = me
    return p


def folder(x):
    return ROOT / 'queue' / x['brand'] / x['date'] / f"carousel-{x['slot']}"


def render(batch, sheet):
    import photo_carousel as P
    from PIL import Image
    p = problems(batch)
    if p:
        sys.exit('not rendered:\n- ' + '\n- '.join(p))
    rows = []
    for x in batch:
        f = folder(x)
        P.render(dict(brand=LOOK[x['brand']], title=x['title'], points=x['points'], photos=x['photos'] + [x['photos'][0]],
                      layout='punch', accent=x['accent'], caption=caption(x), credits=x.get('credits', ''),
                      cta=dict(title=x['cta_title'], line=x.get('cta_line', ''), pill=PILL[x['brand']])), str(f))
        meta = json.loads((f / 'carousel.json').read_text())
        meta.update(date=x['date'], slot=x['slot'], points=x['points'], format=x['format'], layout='punch', gives=x.get('gives', ''), model=x.get('model', ''), accent=x['accent'],
                    lang=x.get('lang', 'en'), sources=x.get('sources', []), photo_pages=x.get('photo_pages', []))
        (f / 'carousel.json').write_text(json.dumps(meta, indent=2, ensure_ascii=False) + '\n')
        rows.append(sorted(f.glob('slide-*.jpg')))
    w, h, cols = 216, 270, 10
    cells = [s for r in rows for s in r + [None] * (0 if len(r) >= 5 else 5 - len(r))]
    im = Image.new('RGB', (cols * w, h * ((len(cells) + cols - 1) // cols)), 'white')
    for k, s in enumerate(cells):
        if s:
            im.paste(Image.open(s).resize((w - 4, h - 4)), ((k % cols) * w + 2, (k // cols) * h + 2))
    im.save(sheet, quality=88)
    print(f'{len(batch)} posts drawn; look at {sheet}, then queue')


def queue(batch, qa):
    p = problems(batch)
    if len(qa) < 40:
        p.append('say what you looked at, at least 40 characters')
    if p:
        sys.exit('not queued:\n- ' + '\n- '.join(p))
    path = ROOT / 'queue.json'
    raw = path.read_text()
    items = json.loads(raw)
    for x in batch:
        f = folder(x)
        items.append(dict(id=f"{x['brand']}-{x['date']}-{x['slot']}", brand=x['brand'], date=x['date'], slot=x['slot'], title=x['title'],
                          folder=str(f.relative_to(ROOT)), qa='Photo-led, editor-kit/viral_item.py. ' + qa,
                          sha256={n.name: hashlib.sha256(n.read_bytes()).hexdigest() for n in sorted(f.iterdir()) if n.is_file()}))
    path.write_text(json.dumps(items, indent=2, ensure_ascii=False) + ('\n' if raw.endswith('\n') else ''))
    print('queued', len(batch))


if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    batch = json.loads(Path(sys.argv[2]).read_text())
    if sys.argv[1] == 'check':
        print('\n'.join(problems(batch)) or 'ok')
    elif sys.argv[1] == 'render':
        render(batch, sys.argv[3])
    elif sys.argv[1] == 'queue':
        queue(batch, sys.argv[3])
