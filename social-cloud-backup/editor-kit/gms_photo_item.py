#!/usr/bin/env python3
"""GMS photo-led carousels, the same way in every session (owner, 20 December 2026: GMS 15-20 posts a day, made
every 3-4 hours; "voi tutti Claude e GPT vi organizzate tra di voi").

    python3 gms_photo_item.py cards 2026-12-22              # cleared cards free that day, least recently shown first
    python3 gms_photo_item.py render spec.json              # every check, then slides + tiktok.mp4 (nothing queued)
    python3 gms_photo_item.py queue spec.json "what you inspected"   # after looking at every slide and the video

spec.json, one post:
    {"date": "2026-12-22", "slot": 7,
     "title": "3 things to tell yourself on a hard day", "hook": "Save these for the next hard day.",
     "points": [["heading", "line", "closing line"], ...],                     3 to 5 points
     "cards": ["everything-will-be-okay-3#crop=0,0.26,1,0.885", "bekind-pink", ...],   cover, then one per point
     "cta_card": "everything-will-be-okay-3#crop=0.08,0.08,0.92,0.92",           blurred behind the last slide
     "body": "The Everything Will Be Okay sweatshirt ... https://goodmessagestudio.com/.",
     "ask": "Which one do you need today?", "close": "Save it for the next hard day.",
     "tags": "#GoodMessageStudio #EverythingWillBeOkay #SelfCare #Singapore #Australia"}

From market date 2026-12-22 (owner, 21 December 2026: easy for anyone, few words, a provocative hook, made to be sent):
    "format": the number of a format in editor-kit/VIRAL_FORMATS.md (1 unpopular opinion ... 6 send this ... 14),
    "layout": "bold" (default: few big words above the photo, the print stays clear), "list" (numbered) or "punch",
    title and hook at most 9 words each, a heading at most 6, a line at most 10, a closing line at most 6, the
    caption at most 70 words before the hashtags; optional "cta_title" (at most 9 words) and "cta_line" (at most 10)
    for the last slide, e.g. "Send this to her."

Checked before anything is drawn, and again before queueing:
- only cards of videokit3d/gms_cards.json (inspected message hoodies, whole message visible), never an image of
  carousels.GMS_EXCLUDED_IMAGES (You Matter, You Are Enough, It's Okay To Have Low Moments);
- no card in another GMS post of the same day, the day before or the day after (owner, 20 December 2026: a photo may
  come back after 2 days, with another crop or layout); one card per slide, only the last slide may repeat the cover;
- the id gms-<date>-<slot> is free and its slot is 1 to 20 (policy.daily_inventory_complete); the title was never used by GMS;
  3 to 5 points that pass carousels.check_topic; at most 5 hashtags; no dash.
"""
import datetime as dt
import glob
import hashlib
import importlib.util
import json
import os
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CODE = HERE.parent                      # publishers/, policy.py
ROOT = HERE.parent                      # queue.json, queue/, editorial/ (a test points these elsewhere)
CARDS = ROOT / 'videokit3d' / 'gms_cards.json'
QUEUE = ROOT / 'queue.json'
SHIP = 'Ships to Singapore, Australia, New Zealand, Hong Kong & Malaysia.'
CTA = dict(title='A good message, every day.', line='Follow for small reminders worth keeping, and worth wearing.',
           pill='@goodmessage_studio')
# Owner, 21 December 2026: "facili e comprensibili da chiunque, poche parole, provocativi, che acchiappino like...
# ispirati a popolari nel web e replica". From this market date every GMS carousel names its format number of
# editor-kit/VIRAL_FORMATS.md and keeps the word ceilings of that guide (content_review.wordy_issues checks the same in
# --validate); older items keep the look they were reviewed with.
VIRAL_FROM = '2026-12-22'
FORMATS = range(1, 15)
MAX_WORDS = dict(title=9, hook=9, heading=6, line=10, punch=6, cta_title=9, cta_line=10, caption=70)
CROP = re.compile(r'^[a-z0-9-]+(#crop=(0(\.\d+)?|1(\.0+)?),(0(\.\d+)?|1(\.0+)?),(0(\.\d+)?|1(\.0+)?),(0(\.\d+)?|1(\.0+)?))?$')


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def cards():
    """Every inspected card; one marked "avoid" (a car shot, a print cut by the photo's edge) is never used here."""
    return {c['key']: c for c in json.loads(CARDS.read_text())['cards']}


def basename(url):
    return url.split('?')[0].split('#')[0].rsplit('/', 1)[-1]


def words(text):
    return len(re.findall(r"[\w$%'’]+", text or ''))


def viral_problems(spec):
    """The 21 December rules a writer can fix: a named format, a short hook, few words on every slide."""
    p = []
    if spec.get('format') not in FORMATS or isinstance(spec.get('format'), bool):
        p.append(f'format must be the number (1 to 14) of a format in editor-kit/VIRAL_FORMATS.md, got {spec.get("format")!r}')
    if spec.get('layout', 'bold') not in ('bold', 'list', 'punch'):
        p.append('layout must be bold (few big words above the photo), list (the same, numbered) or punch; the small '
                 'classic print is for items before ' + VIRAL_FROM)
    for k in ('title', 'hook', 'cta_title', 'cta_line'):
        if k in spec and words(spec[k]) > MAX_WORDS[k]:
            p.append(f'{k} has {words(spec[k])} words, at most {MAX_WORDS[k]}: {spec[k]!r}')
    for i, pt in enumerate(spec.get('points', []), 1):
        for text, k in zip(pt if isinstance(pt, list) else [], ('heading', 'line', 'punch')):
            if words(text) > MAX_WORDS[k]:
                p.append(f'point {i} {k} has {words(text)} words, at most {MAX_WORDS[k]}: {text!r}')
    if all(k in spec for k in ('title', 'hook', 'body', 'ask', 'close', 'tags')):
        n = words(caption(spec).rsplit('\n\n', 1)[0])
        if n > MAX_WORDS['caption']:
            p.append(f'caption has {n} words before the hashtags, at most {MAX_WORDS["caption"]}')
    return p


def shown_on(day):
    """Card keys whose photo is in any GMS post of that day (carousel.json, reel.json, any JSON of the day)."""
    names = {basename(c['url']): k for k, c in cards().items()}
    out = {}
    for f in glob.glob(str(ROOT / 'queue' / 'gms' / day / '**' / '*.json'), recursive=True):
        text = Path(f).read_text(errors='ignore')
        for name, key in names.items():
            if name in text:
                out.setdefault(key, set()).add(Path(f).parent.name)
    return out


def shift(day, n):
    return (dt.date.fromisoformat(day) + dt.timedelta(days=n)).isoformat()


def queue_items():
    return json.loads(QUEUE.read_text())


def gms_slots():
    """policy.daily_inventory_complete: a GMS day from GMS_MAX_FROM holds up to 20 items (owner, 20 December 2026)."""
    return 20


def problems(spec, folder_must_be_free=True):
    p = []
    key_of = lambda src: src.split('#')[0]
    for k in ('date', 'slot', 'title', 'hook', 'points', 'cards', 'cta_card', 'body', 'ask', 'close', 'tags'):
        if k not in spec:
            p.append(f'{k} is missing')
    if p:
        return p
    day, slot = spec['date'], spec['slot']
    try:
        dt.date.fromisoformat(day)
    except ValueError:
        return [f'date {day!r} is not YYYY-MM-DD']
    if not (isinstance(slot, int) and 1 <= slot <= gms_slots()):
        p.append(f'slot {slot!r} must be 1 to {gms_slots()}')
    item_id = f'gms-{day}-{slot}'
    items = queue_items()
    if folder_must_be_free and any(i.get('id') == item_id for i in items):
        p.append(f'{item_id} is already in queue.json')
    folder = ROOT / 'queue' / 'gms' / day / f'carousel-{slot}'
    if folder_must_be_free and folder.exists():
        p.append(f'{folder.relative_to(ROOT)} already exists')
    title = spec['title'].strip().lower()
    if any(i.get('brand') == 'gms' and i.get('id') != item_id and str(i.get('title', '')).strip().lower() == title for i in items):
        p.append(f'title already used by GMS: {spec["title"]!r}')
    tags = spec['tags'].split()
    if not (1 <= len(tags) <= 5 and all(t.startswith('#') and len(t) > 1 for t in tags)):
        p.append(f'tags must be 1 to 5 hashtags, got {len(tags)}')
    for k in ('title', 'hook', 'body', 'ask', 'close'):
        if '\u2014' in spec[k] or '\u2013' in spec[k]:
            p.append(f'{k} has a dash')
    pts = spec['points']
    if not (isinstance(pts, list) and 3 <= len(pts) <= 5 and all(isinstance(x, list) and len(x) == 3 for x in pts)):
        return p + ['points must be 3 to 5 lists of [heading, line, closing line]']
    if day >= VIRAL_FROM:
        p += viral_problems(spec)
    C = _load('gms_carousels_for_item', CODE / 'publishers' / 'gms' / 'carousels.py')
    topic = dict(title=spec['title'], hook=spec['hook'], points=[[h, [l], c] for h, l, c in pts])
    p += [e for e in C.check_topic(dict(topic, points=topic['points'] * 2))]
    excluded = tuple(C.GMS_EXCLUDED_IMAGES)
    registry = cards()
    srcs = list(spec['cards']) + [spec['cta_card']]
    if len(spec['cards']) != len(pts) + 1:
        p.append(f'cards: one cover and one per point, {len(pts) + 1} in all, got {len(spec["cards"])}')
    for src in srcs:
        if not CROP.match(src):
            p.append(f'card {src!r} must be a gms_cards.json key, optionally with #crop=x0,y0,x1,y1')
            continue
        c = registry.get(key_of(src))
        if not c:
            p.append(f'{key_of(src)} is not in videokit3d/gms_cards.json')
        elif any(x in c['url'] for x in excluded):
            p.append(f'{key_of(src)} is an excluded design')
        elif c.get('avoid'):
            p.append(f'{key_of(src)} is marked avoid: {c["avoid"]}')
    keys = [key_of(s) for s in spec['cards']]
    if len(set(keys)) != len(keys):
        p.append('a card repeats inside the post (only the last slide may repeat the cover)')
    if key_of(spec['cta_card']) in keys[1:]:
        p.append('the last slide may repeat the cover card only')
    for d in (shift(day, -1), day, shift(day, 1)):
        used = shown_on(d)
        for k in set(keys + [key_of(spec['cta_card'])]):
            where = used.get(k, set()) - ({f'carousel-{slot}'} if d == day and not folder_must_be_free else set())
            if where:
                p.append(f'{k} is already in GMS {d} ({", ".join(sorted(where))})')
    return p


def caption(spec):
    return '\n\n'.join([spec['title'], spec['hook'], spec['body'], spec['ask'], spec['close'], SHIP, spec['tags']])


def photo_urls(spec):
    reg = cards()
    out = []
    for src in list(spec['cards']) + [spec['cta_card']]:
        key, _, crop = src.partition('#')
        out.append(reg[key]['url'].split('?')[0] + (('#' + crop) if crop else ''))
    return out


def render(spec_path):
    spec = json.loads(Path(spec_path).read_text())
    p = problems(spec)
    if p:
        sys.exit('not rendered:\n- ' + '\n- '.join(p))
    sys.path.insert(0, str(CODE / 'publishers' / 'gms'))
    sys.path.insert(0, str(HERE))
    import photo_carousel as P
    CR = _load('carousel_reel_gms_for_item', HERE / 'carousel_reel_gms.py')
    day, slot = spec['date'], spec['slot']
    folder = ROOT / 'queue' / 'gms' / day / f'carousel-{slot}'
    photos = photo_urls(spec)
    viral = day >= VIRAL_FROM
    cta = dict(CTA, title=spec.get('cta_title', CTA['title']), line=spec.get('cta_line', CTA['line']))
    pspec = dict(brand='gms', title=spec['title'], points=spec['points'], photos=photos, caption=caption(spec),
                 cta=cta, credits='', layout=spec.get('layout', 'bold') if viral else 'classic')
    names = P.render(pspec, str(folder))
    meta = json.loads((folder / 'carousel.json').read_text())
    meta.update(date=day, slot=slot, points=spec['points'], photos=photos, cards=list(spec['cards']) + [spec['cta_card']])
    if viral:
        meta.update(format=spec['format'], layout=pspec['layout'])
    (folder / 'carousel.json').write_text(json.dumps(meta, ensure_ascii=False, indent=1))
    video = CR.build(str(folder), names)
    shutil.move(video, folder / 'tiktok.mp4')
    if (folder / 'music.wav').exists():
        os.remove(folder / 'music.wav')
    keep = ROOT / 'editorial' / f'gms-photo-items-{day[:7]}'
    keep.mkdir(parents=True, exist_ok=True)
    (keep / f'gms-{day}-{slot}.json').write_text(json.dumps(spec, ensure_ascii=False, indent=1) + '\n')
    print(f'rendered {folder.relative_to(ROOT)}: ' + ' '.join(sorted(os.listdir(folder))))
    print('Look at every slide and the video, then: gms_photo_item.py queue', spec_path, '"what you inspected"')


def queue(spec_path, qa):
    spec = json.loads(Path(spec_path).read_text())
    p = problems(spec, folder_must_be_free=False)
    day, slot = spec['date'], spec['slot']
    item_id = f'gms-{day}-{slot}'
    folder = ROOT / 'queue' / 'gms' / day / f'carousel-{slot}'
    items = queue_items()
    if any(i.get('id') == item_id for i in items):
        p.append(f'{item_id} is already in queue.json')
    if not (folder / 'tiktok.mp4').exists() or not list(folder.glob('slide-*.jpg')):
        p.append(f'render first: {folder.relative_to(ROOT)} has no slides or no tiktok.mp4')
    if len(qa.strip()) < 40:
        p.append('qa: say what you inspected (every slide, the video, the cards), at least 40 characters')
    if p:
        sys.exit('not queued:\n- ' + '\n- '.join(p))
    sha = {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(folder.iterdir()) if f.is_file()}
    entry = dict(id=item_id, brand='gms', date=day, slot=slot, title=spec['title'],
                 folder=f'queue/gms/{day}/carousel-{slot}', sha256=sha,
                 qa='Photo-led (owner 16 December 2026), editor-kit/gms_photo_item.py, spec '
                    f'editorial/gms-photo-items-{day[:7]}/{item_id}.json; cards '
                    + ', '.join(dict.fromkeys(s.split('#')[0] for s in list(spec['cards']) + [spec['cta_card']]))
                    + '. ' + qa.strip(),
                 market_timezone='Asia/Singapore',
                 # the day's posts go out in publish_order 1, 2, 3... with no gap (test_policy)
                 publish_order=1 + max([i.get('publish_order', 0) for i in items
                                        if i.get('brand') == 'gms' and i.get('date') == day] + [0]))
    items.append(entry)  # queue.json grows at the end, as every earlier entry did
    raw = QUEUE.read_text()
    QUEUE.write_text(json.dumps(items, indent=2, ensure_ascii=False) + ('\n' if raw.endswith('\n') else ''))
    print('queued', item_id, 'publish_order', entry['publish_order'])
    day_items = [i for i in items if i.get('brand') == 'gms' and i.get('date') == day]
    policy = _load('policy_for_gms_item', CODE / 'policy.py')
    if not policy.daily_inventory_complete(day_items, day):
        print(f'NOT YET A COMPLETE DAY: GMS {day} needs at least one voiced Reel and one carousel '
              '(policy.daily_inventory_complete); controller.py --validate fails until it has them.')


def free_cards(day):
    near = {}
    for d in (shift(day, -1), day, shift(day, 1)):
        for k in shown_on(d):
            near[k] = d
    last = {}
    for n in range(2, 30):
        d = shift(day, -n)
        for k in shown_on(d):
            last.setdefault(k, d)
    reg = {k: c for k, c in cards().items() if not c.get('avoid')}
    free = [k for k in reg if k not in near]
    free.sort(key=lambda k: last.get(k, '0000'))
    for k in free:
        print(f'{k:32} last shown {last.get(k, "not in 30 days")}   {reg[k]["message"]}  ({reg[k]["note"]})')
    print(f'{len(free)} of {len(reg)} cleared cards free on {day}; busy (day before, same day, day after): {sorted(near)}')


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == 'cards':
        free_cards(sys.argv[2])
    elif len(sys.argv) >= 3 and sys.argv[1] == 'render':
        render(sys.argv[2])
    elif len(sys.argv) >= 4 and sys.argv[1] == 'queue':
        queue(sys.argv[2], sys.argv[3])
    else:
        sys.exit(__doc__)
