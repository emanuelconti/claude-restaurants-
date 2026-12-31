#!/usr/bin/env python3
"""GMS photo-led carousels, the same way in every session (owner, 20 December 2026: GMS 15-20 posts a day, made
every 3-4 hours; "voi tutti Claude e GPT vi organizzate tra di voi").

    python3 gms_photo_item.py cards 2026-12-22              # cleared cards free that day, least recently shown first
    python3 gms_photo_item.py render spec.json              # every check, then slides + tiktok.mp4 (nothing queued)
    python3 gms_photo_item.py queue spec.json "what you inspected"   # after looking at every slide and the video
    python3 gms_photo_item.py redraw spec.json              # a queued post not yet published, drawn again in place
    python3 gms_photo_item.py requeue spec.json "what changed, what you inspected"   # same id and publish_order

    python3 gms_photo_item.py check spec.json               # the companion and caption of a Reel, nothing drawn
    python3 gms_photo_item.py reel spec.json <folder with reel.mp4 and cover.jpg> "what you inspected"

"reel" queues a Reel of real footage made with videokit3d/clipreel.py. Its spec is a film spec (below) plus "voice" (a
Microsoft voice name, or "recording" for real people) and "footage" (the clips and their licence); the film post is drawn
as the companion carousel, which is never posted, so the 2-day card rule does not apply to it.

A card with "frame" in gms_cards.json (a shop photo with a rounded white border, that fraction of each side) is always
cropped inside it, whatever crop the spec gives, so its white corners never reach a slide.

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

Posts that give something (owner, 24 December 2026): "layout": "list" with 3 to 5 points (texts to copy, signs, things
to say), "gives" (what she can do after it) and "model" (the post with real numbers it follows). In a list the same
hoodie may come back on every slide with another crop, so one or two cards are enough. The one-photo "film" post with 0
to 2 points is now only the companion of a Reel.

One photo, one post (owner, 22 December 2026: three times the posts on every account). With "layout": "film" the points are
0 to 3 plain strings, so a post is a hook and its answer on ONE card: "points": [], "cards": ["dwmyh-pink"],
"cta_card": "dwmyh-pink", "cta_title": "the answer", "accent": ["words", "in", "colour"]. The 32 cleared cards then fill 16
posts a day under the 2-day rule instead of 4. Film posts get a real short film (videokit3d/punchfilm.py) for YouTube
instead of a slide show, whose 64 Shorts had a median of 0 views.

Checked before anything is drawn, and again before queueing:
- only cards of videokit3d/gms_cards.json (inspected message hoodies, whole message visible), never an image of
  carousels.GMS_EXCLUDED_IMAGES (You Matter, You Are Enough, It's Okay To Have Low Moments);
- no card in another GMS post of the same day, the day before or the day after (owner, 20 December 2026: a photo may
  come back after 2 days, with another crop or layout); one card per slide, only the last slide may repeat the cover;
- the id gms-<date>-<slot> is free and its slot is one of the day (policy.most_slots); the title was never used by GMS;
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
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CODE = HERE.parent                      # publishers/, policy.py
ROOT = HERE.parent                      # queue.json, queue/, editorial/ (a test points these elsewhere)
CARDS = ROOT / 'videokit3d' / 'gms_cards.json'
QUEUE = ROOT / 'queue.json'
SHIP = 'Free tracked shipping: Singapore, Australia, New Zealand, Hong Kong & Malaysia.'
CTA = dict(title='A good message, every day.', line='Follow for small reminders worth keeping, and worth wearing.',
           pill='@goodmessage_studio')
# Owner, 21 December 2026: "facili e comprensibili da chiunque, poche parole, provocativi, che acchiappino like...
# ispirati a popolari nel web e replica". From this market date every GMS carousel names its format number of
# editor-kit/VIRAL_FORMATS.md and keeps the word ceilings of that guide (content_review.wordy_issues checks the same in
# --validate); older items keep the look they were reviewed with.
VIRAL_FROM = '2026-12-22'
FORMATS = range(1, 22)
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
        p.append(f'format must be the number (1 to 21) of a format in editor-kit/VIRAL_FORMATS.md, got {spec.get("format")!r}')
    if spec.get('layout', 'bold') not in ('bold', 'list', 'punch', 'film'):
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
    """Card keys whose photo is in any GMS post of that day (carousel.json, reel.json, any JSON of the day).

    The companion carousel of a Reel is never posted, so its photos stay free; the Reel's own photos do count."""
    names = {basename(c['url']): k for k, c in cards().items()}
    companions = {(ROOT / i['folder']).resolve() for i in queue_items() if i.get('brand') == 'gms' and i.get('kind') == 'reel' and i.get('folder')} if QUEUE.exists() else set()
    out = {}
    for f in glob.glob(str(ROOT / 'queue' / 'gms' / day / '**' / '*.json'), recursive=True):
        if Path(f).resolve().parent in companions:
            continue
        text = Path(f).read_text(errors='ignore')
        for name, key in names.items():
            if name in text:
                out.setdefault(key, set()).add(Path(f).parent.name)
    return out


def shift(day, n):
    return (dt.date.fromisoformat(day) + dt.timedelta(days=n)).isoformat()


def queue_items():
    return json.loads(QUEUE.read_text())


def gms_slots(day):
    """policy.most_slots: thirty a day until 15 January 2027, then twenty (owner, 20 and 30 December 2026)."""
    return _load('policy_for_gms_slots', CODE / 'policy.py').most_slots('gms', day)


def problems(spec, folder_must_be_free=True, companion=False):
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
    if not (isinstance(slot, int) and 1 <= slot <= gms_slots(day)):
        p.append(f'slot {slot!r} must be 1 to {gms_slots(day)}')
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
    film = spec.get('layout') == 'film'
    if film:
        if not (isinstance(pts, list) and len(pts) <= 3 and all(isinstance(x, str) and 0 < words(x) <= 10 for x in pts)):
            return p + ['film points must be 0 to 3 strings of at most 10 words']
        if not spec.get('cta_title'):
            p.append('a film post needs cta_title: the answer to the hook')
    elif not (isinstance(pts, list) and 3 <= len(pts) <= 5 and all(isinstance(x, list) and len(x) == 3 for x in pts)):
        return p + ['points must be 3 to 5 lists of [heading, line, closing line]']
    if day >= VIRAL_FROM:
        p += viral_problems(spec)
    content_review = _load('content_review_for_gms_item', CODE / 'content_review.py')
    if day >= content_review.USEFUL_FROM and not companion:
        p += content_review.useful_problems(spec)  # owner, 24 December 2026: never an empty post
    C = _load('gms_carousels_for_item', CODE / 'publishers' / 'gms' / 'carousels.py')
    if not film:
        topic = dict(title=spec['title'], hook=spec['hook'], points=[[h, [l], c] for h, l, c in pts])
        p += [e for e in C.check_topic(dict(topic, points=topic['points'] * (1 if len(pts) >= 5 else 2)))]  # check_topic wants 5 to 8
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
    # A list gives 3 to 5 things and only 32 cards exist: in a list one hoodie may fill the post, each slide its own crop.
    parts = keys if spec.get('layout') != 'list' else list(spec['cards'])
    if len(set(parts)) != len(parts):
        p.append('a card repeats inside the post (only the last slide may repeat the cover)')
    if key_of(spec['cta_card']) in keys[1:] and spec.get('layout') != 'list':
        p.append('the last slide may repeat the cover card only')
    for d in () if companion else (shift(day, -1), day, shift(day, 1)):
        used = shown_on(d)
        for k in set(keys + [key_of(spec['cta_card'])]):
            where = used.get(k, set()) - ({f'carousel-{slot}'} if d == day and not folder_must_be_free else set())
            if where:
                p.append(f'{k} is already in GMS {d} ({", ".join(sorted(where))})')
    return p


# Owner, 31 December 2026: "andare al target giusto, a livello Singapore ecc per GMS". Every caption carries one hashtag of a
# country we ship to, in turn by title, before the tag of who buys: the five markets of the shop.
MARKET_TAGS = ('#Singapore', '#Australia', '#NewZealand', '#HongKong', '#Malaysia')


MARKET_PLACES = {'#Singapore': ('singapore',), '#Australia': ('australia', 'sydney', 'melbourne', 'tasmania', 'queensland'), '#NewZealand': ('new zealand', 'wānaka', 'wanaka', 'auckland'),
                 '#HongKong': ('hong kong',), '#Malaysia': ('malaysia', 'kuala lumpur', 'borneo')}


def with_market(tags, title, story=''):
    """A story that happens in one of the five countries carries the hashtag of that country; any other story takes them in turn."""
    words = tags.split()
    if any(w.lower() in {m.lower() for m in MARKET_TAGS} for w in words):
        return tags
    import zlib
    told = f'{title} {story}'.lower()
    there = [m for m, places in MARKET_PLACES.items() if any(x in told for x in places)]
    market = there[0] if len(there) == 1 else MARKET_TAGS[zlib.crc32(title.encode()) % len(MARKET_TAGS)]
    return ' '.join(words[:-1] + [market] + words[-1:]) if len(words) > 1 else ' '.join(words + [market])


def caption(spec):
    return '\n\n'.join([spec['title'], spec['hook'], spec['body'], spec['ask'], spec['close'], SHIP, with_market(spec['tags'], spec['title'], f"{spec['hook']} {spec['body']}")])


def photo_urls(spec):
    reg = cards()
    out = []
    for src in list(spec['cards']) + [spec['cta_card']]:
        key, _, crop = src.partition('#')
        url = reg[key]['url'].split('?')[0]
        f = float(reg[key].get('frame', 0))
        if not f:
            out.append(url + (('#' + crop) if crop else ''))
            continue
        # 21 December 2026: rounded white shop frames showed at the corners of point slides; stay inside the frame
        x0, y0, x1, y1 = (float(v) for v in crop[5:].split(',')) if crop else (0, 0, 1, 1)
        box = (max(x0, f), max(y0, f), min(x1, 1 - f), min(y1, 1 - f))
        out.append(url + '#crop=' + ','.join(f'{v:g}' for v in box))
    return out


def render(spec_path):
    spec = json.loads(Path(spec_path).read_text())
    p = problems(spec)
    if p:
        sys.exit('not rendered:\n- ' + '\n- '.join(p))
    draw(spec)
    print('Look at every slide and the video, then: gms_photo_item.py queue', spec_path, '"what you inspected"')


def published(item_id):
    """True when state.json holds a publishing receipt of the item on any channel ("<id>:<channel>")."""
    state = ROOT / 'state.json'
    return state.exists() and any(str(k).split(':')[0] == item_id for k in json.loads(state.read_text()))


def redraw(spec_path):
    """A post already in queue.json but not yet published, drawn again from its corrected spec; the old folder comes
    back if drawing fails. queue.json is untouched until requeue, after looking at every slide again."""
    spec = json.loads(Path(spec_path).read_text())
    p = problems(spec, folder_must_be_free=False)
    item_id = f'gms-{spec.get("date")}-{spec.get("slot")}'
    if not any(i.get('id') == item_id for i in queue_items()):
        p.append(f'{item_id} is not in queue.json: render and queue it instead')
    if published(item_id):
        p.append(f'{item_id} has a publishing receipt in state.json: a published post is not drawn again')
    if p:
        sys.exit('not redrawn:\n- ' + '\n- '.join(p))
    folder = ROOT / 'queue' / 'gms' / spec['date'] / f'carousel-{spec["slot"]}'
    old = Path(tempfile.mkdtemp(prefix=item_id + '-'))
    if folder.exists():
        shutil.move(str(folder), str(old / folder.name))
    try:
        draw(spec)
    except BaseException:
        if folder.exists():
            shutil.rmtree(folder)
        if (old / folder.name).exists():
            shutil.move(str(old / folder.name), str(folder))
        raise
    shutil.rmtree(old)
    print('Look at every slide and the video again, then: gms_photo_item.py requeue', spec_path, '"what changed"')


def requeue(spec_path, qa):
    """After redraw: the same queue.json entry, in the same place and publish_order, with the new sha256 and a dated
    line on what changed and what was inspected."""
    spec = json.loads(Path(spec_path).read_text())
    p = problems(spec, folder_must_be_free=False)
    day, slot = spec['date'], spec['slot']
    item_id = f'gms-{day}-{slot}'
    folder = ROOT / 'queue' / 'gms' / day / f'carousel-{slot}'
    kept = ROOT / 'editorial' / f'gms-photo-items-{day[:7]}' / f'{item_id}.json'
    items = queue_items()
    at = [n for n, i in enumerate(items) if i.get('id') == item_id]
    if not at:
        p.append(f'{item_id} is not in queue.json: use queue')
    if published(item_id):
        p.append(f'{item_id} has a publishing receipt in state.json: a published post is not changed')
    if not (folder / 'tiktok.mp4').exists() or not list(folder.glob('slide-*.jpg')):
        p.append(f'redraw first: {folder.relative_to(ROOT)} has no slides or no tiktok.mp4')
    elif not kept.exists() or json.loads(kept.read_text()) != spec:
        p.append(f'redraw first: {kept.relative_to(ROOT)} is not this spec')
    if len(qa.strip()) < 40:
        p.append('qa: say what changed and what you inspected (every slide, the video), at least 40 characters')
    if p:
        sys.exit('not requeued:\n- ' + '\n- '.join(p))
    entry = items[at[0]]
    entry['title'] = spec['title']
    entry['sha256'] = {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(folder.iterdir()) if f.is_file()}
    entry['qa'] = (entry.get('qa', '').rstrip() + f' Redrawn {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC, cards '
                   + ', '.join(list(spec['cards']) + [spec['cta_card']]) + ': ' + qa.strip())
    raw = QUEUE.read_text()
    QUEUE.write_text(json.dumps(items, indent=2, ensure_ascii=False) + ('\n' if raw.endswith('\n') else ''))
    print('requeued', item_id, 'publish_order', entry.get('publish_order'))


def draw(spec, short=True):
    """Slides, carousel.json and tiktok.mp4 in queue/gms/<date>/carousel-<slot>; the spec is kept in editorial/."""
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
    if spec.get('accent') and pspec['layout'] in ('film', 'punch'):
        pspec['accent'] = spec['accent']
    names = P.render(pspec, str(folder))
    meta = json.loads((folder / 'carousel.json').read_text())
    meta.update(date=day, slot=slot, points=spec['points'], photos=photos, cards=list(spec['cards']) + [spec['cta_card']])
    if viral:
        meta.update(format=spec['format'], layout=pspec['layout'], gives=spec.get('gives', ''), model=spec.get('model', ''))
    if pspec['layout'] == 'film' and short:
        meta['short'] = 'punchfilm'
    (folder / 'carousel.json').write_text(json.dumps(meta, ensure_ascii=False, indent=1))
    if not short:  # the companion of a Reel: the Reel is its video
        pass
    elif pspec['layout'] == 'film':
        film_short(spec, photos, folder / 'tiktok.mp4')
    else:
        shutil.move(CR.build(str(folder), names), folder / 'tiktok.mp4')
    if (folder / 'music.wav').exists():
        os.remove(folder / 'music.wav')
    keep = ROOT / 'editorial' / f'gms-photo-items-{day[:7]}'
    keep.mkdir(parents=True, exist_ok=True)
    (keep / f'gms-{day}-{slot}.json').write_text(json.dumps(spec, ensure_ascii=False, indent=1) + '\n')
    print(f'rendered {folder.relative_to(ROOT)}: ' + ' '.join(sorted(os.listdir(folder))))


def marked(text, accent):
    """punchfilm marks accent words with asterisks; the specs list them."""
    keys = {re.sub(r'\W', '', w).lower() for a in accent or [] for w in a.split()}
    return ' '.join(f'*{w}*' if re.sub(r'\W', '', w).lower() in keys and re.sub(r'\W', '', w) else w for w in text.split())


def film_short(spec, photos, out):
    """The same post as a film of 5 to 9 seconds: hook, points (or the print up close), answer. Music only, no voice."""
    sys.path.insert(0, str(CODE / 'videokit3d'))
    import punchfilm
    acc = spec.get('accent')
    scenes = [dict(text=marked(spec['title'], acc), photo=photos[0])]
    scenes += [dict(text=marked(t, acc), photo=u) for t, u in zip(spec['points'], photos[1:])]
    if len(scenes) == 1:
        scenes.append(dict(text=marked(spec['hook'], acc), photo=photos[-1]))
    seed = int(hashlib.sha256(spec['title'].encode()).hexdigest()[:6], 16) % 997
    punchfilm.render(dict(brand='gms', seed=seed, scenes=scenes,
                          end=dict(text=marked(spec['cta_title'], acc), pill=CTA['pill'])), str(out))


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
        print(f'NOT YET A COMPLETE DAY: GMS {day} needs at least one Reel '
              '(policy.daily_inventory_complete); controller.py --validate fails until it has one.')


def reel_folder_for(day, slot):
    """reel-<slot>: the publisher accepts reel-1 to reel-20 (controller.reel_folder, owner 26 December 2026: videos
    only, so a GMS day may be twenty Reels). A folder already taken gives the first free number; queue.json says which."""
    base = ROOT / 'queue' / 'gms' / day
    return next((base / f'reel-{n}' for n in [slot, *range(1, gms_slots(day) + 1)] if not (base / f'reel-{n}').exists()), None)


def check(spec_path):
    """The checks of a Reel's companion and caption: nothing is drawn, nothing is queued."""
    spec = json.loads(Path(spec_path).read_text())
    me = f"gms-{spec.get('date')}-{spec.get('slot')}"
    old = next((i for i in queue_items() if i.get('id') == me), None)
    p = problems(spec, folder_must_be_free=old is None, companion=True)
    if old and published(me):
        p.append(f'{me} has a publishing receipt in state.json: a published post is not changed')
    if old and old.get('kind') != 'reel' and spec.get('instead_of') != old['title']:
        p.append(f'{me} is a queued list: to take its place write "instead_of": "{old["title"]}"')
    if p:
        sys.exit('not ready:\n- ' + '\n- '.join(p))
    print(me, 'ok')


def queue_reel(spec_path, source, qa):
    """A clipreel.py Reel with its companion; a synthetic voice is declared in reel.json, a real recording is not AI.
    A slot that holds a carousel not yet out, or an older cut of the Reel, is taken in place with its publish_order
    (owner, 26 December 2026: videos only). A published post is never changed."""
    spec = json.loads(Path(spec_path).read_text())
    me = f"gms-{spec.get('date')}-{spec.get('slot')}"
    old = next((i for i in queue_items() if i.get('id') == me), None)
    p = problems(spec, folder_must_be_free=old is None, companion=True)
    if old and published(me):
        p.append(f'{me} has a publishing receipt in state.json: a published post is not changed')
    if old and old.get('kind') != 'reel' and spec.get('instead_of') != old['title']:
        p.append(f'{me} is a queued list: to take its place write "instead_of": "{old["title"]}"')
    if spec.get('layout') != 'film':
        p.append('the companion of a Reel uses layout film')
    if not spec.get('voice') or not spec.get('footage'):
        p.append('a Reel needs "voice" and "footage" (clips and licence)')
    if len(qa.strip()) < 40:
        p.append('qa: say what you inspected (every shot, the words, the sound), at least 40 characters')
    base = ROOT / 'queue' / 'gms' / str(spec.get('date'))
    out = base / old['reel_dir'] if old and old.get('kind') == 'reel' else reel_folder_for(spec['date'], spec['slot'])
    if not out:
        p.append(f'the day already has {gms_slots(spec['date'])} Reel folders')
    if p:
        sys.exit('not queued:\n- ' + '\n- '.join(p))
    sys.path.insert(0, str(CODE))
    import media_checks as M
    day, slot = spec['date'], spec['slot']
    comp = ROOT / 'queue' / 'gms' / day / f'carousel-{slot}'
    for folder in (comp, out) if old else ():  # nothing of the post that leaves its place stays behind
        shutil.rmtree(folder, ignore_errors=True)
    draw(spec, short=False)
    out.mkdir()
    for n in ('reel.mp4', 'cover.jpg'):
        shutil.copyfile(Path(source) / n, out / n)
    info = M.check_video(out / 'reel.mp4', new_reel=True, voiced=True)
    voice = dict(voiced=False) if spec['voice'] == 'none' else dict(voiced=True, voice_source='recording' if spec['voice'] == 'recording' else 'synthetic')   # none: AUTOMATION_RULES.md, 0i
    meta = dict(date=day, title=spec['title'], video='reel.mp4', cover='cover.jpg', seconds=round(info['seconds'], 2), caption=caption(spec),
                layout='footage', **voice, voice=spec['voice'],
                engine=spec.get('engine', 'videokit3d/clipreel.py (real footage full screen)'), music=spec.get('music', 'videokit3d/music3d.py, original track written in code'),
                format=spec['format'], slot=slot, sources=[], footage=spec['footage'], **({'scene': spec['scene']} if spec.get('scene') else {}))   # "drawn": ranked apart from real footage
    (out / 'reel.json').write_text(json.dumps(meta, indent=2, ensure_ascii=False) + '\n')
    M.check_reel_folder(out, spec['title'])
    items, raw = queue_items(), QUEUE.read_text()
    sha = lambda folder: {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(folder.iterdir()) if f.is_file()}
    at = next((n for n, i in enumerate(items) if i.get('id') == me), len(items))
    items[at:at + 1] = [dict(id=me, brand='gms', date=day, slot=slot, title=spec['title'], folder=f'queue/gms/{day}/carousel-{slot}',
                      sha256=sha(comp), qa='Companion of the Reel, never posted on its own. ' + qa.strip(), market_timezone='Asia/Singapore',
                      publish_order=old['publish_order'] if old else 1 + max([i.get('publish_order', 0) for i in items if i.get('brand') == 'gms' and i.get('date') == day] + [0]),
                      kind='reel', reel_dir=out.name, reel_sha256=sha(out),
                      reel_qa=f"{qa.strip()} {info['seconds']:.1f} s 1080x1920 30 fps, mean {info['mean_db']} dB, peak {info['peak_db']} dB.")]
    QUEUE.write_text(json.dumps(items, indent=2, ensure_ascii=False) + ('\n' if raw.endswith('\n') else ''))
    print('Reel queued', me, 'publish_order', items[at]['publish_order'], *([f"in place of {old['title']!r}"] if old else []))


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
    elif len(sys.argv) >= 3 and sys.argv[1] == 'redraw':
        redraw(sys.argv[2])
    elif len(sys.argv) >= 4 and sys.argv[1] == 'requeue':
        requeue(sys.argv[2], sys.argv[3])
    elif len(sys.argv) >= 3 and sys.argv[1] == 'check':
        check(sys.argv[2])
    elif len(sys.argv) >= 5 and sys.argv[1] == 'reel':
        queue_reel(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        sys.exit(__doc__)
