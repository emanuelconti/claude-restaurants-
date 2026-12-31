#!/usr/bin/env python3
"""SocialPerks and Sowld photo carousels, the same way in every session (owner, 22 December 2026: three times the posts).

    python3 europe_photo_item.py check  spec.json ...            # every rule below, nothing written
    python3 europe_photo_item.py render spec.json ...            # checks, then the slides (nothing queued)
    python3 europe_photo_item.py queue  "what you looked at" spec.json ...   # after looking at every slide
    python3 europe_photo_item.py replace "what you looked at" spec.json ...  # a queued post, not yet out, with a better one
    python3 europe_photo_item.py reel   "what you looked at" spec.json <folder with reel.mp4 and cover.jpg>   # new, or a queued one cut again
                                                             # it may also take the slot of a queued list: "instead_of": "<title of that list>"

"reel" queues a Reel made with videokit3d/clipreel.py: the post drawn from the same spec is its companion (never posted
on its own), and the spec adds "voice": a Microsoft voice name, or "recording" when the voices are real people, plus an
optional "music". Slot 1 to 15 (policy.py says how many the day has). It measures the video, writes reel.json with the AI flag and adds the queue entry.
Owner, 26 December 2026: Reels like the ones people watched take the slots of the queued lists. The spec names the list
that leaves ("instead_of", its exact title), so nobody removes the wrong one; a published post is never touched. No list goes
out on Instagram any more (policy.VIDEO_FROM), so the last one of a day leaves like the others.

spec.json, one post:
    {"brand": "sp", "date": "2026-12-22", "slot": 4, "format": 6, "layout": "native",
     "title": "No nos ha tocado el Gordo.",                       the hook, at most 9 words
     "points": [["the thing", "why or how"], ...],                3 to 8 slides: the thing at most 10 words, the why 14
     "gives": "what the reader can do after it, or the problem it solves",      (owner, 24 December: never an empty post)
     "model": "the post with real numbers whose structure this follows",        our own title and count, or a public link
     "photos": ["https://images.pexels.com/photos/1/pexels-photo-1.jpeg", ...],   cover, one per point, last slide
     "cta": {"title": "¿A quién le toca hoy?", "line": "Mándaselo."},
     "body": "...", "tags": "#a #b", "sources": ["..."],
     "credits": [{"by": "Pexels, photo 1", "license": "Pexels licence"}], "text_y": 0.12, "box": "white"}

"format" is a number of VIRAL_FORMATS.md; "layout" is native (words as typed in the app; "box"
white, black or bare, never the same two posts in a row; "|" starts a new line) or punch. A title keeps no "|": to choose its lines
on the cover, so that a box does not hide what the photo shows, add "cover": "5 rules for driving on|Mars".
A photo comes from Pexels or Unsplash by its own image address, from NASA's library (images-assets.nasa.gov), or from
a file kept in editorial/sources with its author and licence. Never an AI picture, never a photo this account showed
in the 14 days before.
"""
import datetime as dt
import hashlib
import io
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT))
import policy  # noqa: E402
HANDLE = {'sp': '@trysocialperks', 'sin': '@sowld_robotics'}
LOOK = {'sp': 'sp', 'sin': 'sowld'}
ZONE = {'sp': 'Europe/Madrid', 'sin': 'Europe/Paris'}
HOSTS = ('https://images.pexels.com/photos/', 'https://images.unsplash.com/photo-', 'https://images-assets.nasa.gov/',
         'editorial/sources/')
REUSE_DAYS = 14
LEFT_OUT = {}  # carousel.json files already read from git (left_out)


def words(text):
    return len([w for w in str(text or '').replace('|', ' ').split() if not w.startswith('#')])


def photo_key(src):
    """The photo itself, whatever its size or crop: Pexels number, NASA id, Unsplash id or file name."""
    src = src.split('#')[0].split('?')[0]
    m = re.search(r'pexels\.com/photos/(\d+)/', src) or re.search(r'nasa\.gov/image/([^/]+)/', src)
    return m.group(1).lower() if m else re.sub(r'^photo-', '', src.rsplit('/', 1)[-1]).rsplit('.jp', 1)[0].lower()


def folder(spec):
    return ROOT / 'queue' / spec['brand'] / spec['date'] / f"carousel-{spec['slot']}"


def caption(spec):
    parts = [spec['title'], spec['body']]
    if spec.get('sources'):
        name = ('Fuente', 'Fuentes') if spec.get('lang') == 'es' else ('Source', 'Sources')
        parts.append(f"{name[len(spec['sources']) > 1]}: {'; '.join(spec['sources'])}.")
    by = list(dict.fromkeys(c['by'] for c in spec['credits'] if c.get('in_caption')))
    if by:  # Creative Commons asks for the name of the licence beside the authors
        cc = {c['license'].split(',')[0] for c in spec['credits'] if c.get('in_caption')}
        cc = f' ({cc.pop()})' if len(cc) == 1 and min(cc).startswith('CC ') else ''
        parts.append(('Fotos' if spec.get('lang') == 'es' else 'Photos') + cc + ': ' + '; '.join(by) + '.')
    return '\n\n'.join(parts + [spec['tags']])


def git(*a, **k):
    return subprocess.run(['git', '-C', str(ROOT), *a], capture_output=True, **k).stdout


def bring(ids):
    """Files a small clone has left on GitHub, fetched in one go: git by itself asks for them one at a time."""
    if ids and git('config', 'remote.origin.promisor').strip() == b'true':
        git('-c', 'fetch.negotiationAlgorithm=noop', 'fetch', '-q', '--no-tags', '--no-write-fetch-head', '--recurse-submodules=no',
            '--filter=blob:none', '--stdin', 'origin', input='\n'.join(sorted(set(ids))).encode() + b'\n')


def left_out(folders):
    """{path: text} of the carousel.json files a sparse clone keeps out of the disk, read from git and fetched in one go.
    After a merge or a branch switch queue/ is empty there: the photo rule used to find nothing and pass (24 December 2026)."""
    rows = [r.split('\t', 1) for r in git('ls-files', '-t', '-s', '--', *folders).decode().splitlines() if r.startswith('S ')]
    want = {path: row.split()[2] for row, path in rows if path.endswith('/carousel.json') and path not in LEFT_OUT and not (ROOT / path).exists()}
    if want:
        bring(want.values())
        got, texts = io.BytesIO(git('cat-file', '--batch', input='\n'.join(sorted(set(want.values()))).encode() + b'\n')), {}
        while head := got.readline().split():
            if len(head) == 3:
                texts[head[0].decode()] = got.read(int(head[2]) + 1)[:-1].decode('utf-8')
        gone = [path for path, i in want.items() if i not in texts]
        if gone:
            sys.exit(f'{len(gone)} posts around this day cannot be read from git (first: {gone[0]}): the 14-day photo rule cannot run, nothing done')
        LEFT_OUT.update({path: texts[i] for path, i in want.items()})
    return {path: text for path, text in LEFT_OUT.items() if path.rsplit('/', 2)[0] in folders and not (ROOT / path).exists()}


def recent_photos(brand, day, skip=None):
    """Photo keys this account shows from 14 days before to 14 days after a day, with where.
    A post the owner rejected for good ("Not to be published") is never shown, so its photos are free."""
    out, d0 = {}, dt.date.fromisoformat(day)
    holds = ROOT / 'editorial_holds.json'
    holds = json.loads(holds.read_text(encoding='utf-8'))['holds'] if holds.exists() else {}
    rejected = {k for k, v in holds.items() if 'Not to be published' in v.get('reason', '')}
    days = [f'queue/{brand}/{d0 + dt.timedelta(n)}' for n in range(-REUSE_DAYS, REUSE_DAYS + 1)]
    posts = left_out(days)
    posts.update({str(f.relative_to(ROOT)): f.read_text(encoding='utf-8') for d in days for f in (ROOT / d).glob('*/carousel.json')})
    for path, text in posts.items():
        date, name = path.split('/')[2:4]
        if f"{brand}-{date}-{name.rsplit('-', 1)[-1]}" in rejected or (ROOT / path).parent == skip:
            continue
        for s in json.loads(text).get('photo_sources') or []:
            if isinstance(s, str):
                out[photo_key(s)] = f'{date}/{name}'
    return out


def problems(spec, items, new=True):
    import content_review
    p = [f'{k} is missing' for k in ('brand', 'date', 'slot', 'format', 'title', 'points', 'photos', 'cta', 'body', 'tags', 'credits') if not spec.get(k)]
    if p:
        return p
    b, day, slot = spec['brand'], spec['date'], spec['slot']
    if b not in HANDLE:
        return ['brand must be sp or sin (GMS: gms_photo_item.py)']
    dt.date.fromisoformat(day)
    same = [x for x in items if x['brand'] == b and x['date'] == day]
    if new and any(x['slot'] == slot for x in same):
        p.append(f'slot {slot} of {b} {day} is taken')
    if not (isinstance(slot, int) and 1 <= slot <= (most := policy.most_slots(b, day))):
        p.append(f'slot must be 1 to {most}')
    if any(x['brand'] == b and x['title'].strip().lower() == spec['title'].strip().lower() and x['id'] != f'{b}-{day}-{slot}' for x in items):
        p.append('this account already used the title')
    if spec['format'] not in range(1, 22):
        p.append('format must be 1 to 21')
    if spec.get('layout', 'native') not in ('native', 'punch'):
        p.append('layout must be native or punch')
    if spec.get('box', 'white') not in ('white', 'black', 'bare') or '|' in spec['title']:
        p.append('box must be white, black or bare, and the title has no "|"')
    if ' '.join(str(spec.get('cover', spec['title'])).replace('|', ' ').split()) != spec['title']:
        p.append('"cover" is the title itself, only with "|" where a line ends')
    if words(spec['title']) > 9:
        p.append(f"title has {words(spec['title'])} words, at most 9")
    head = lambda x: x if isinstance(x, str) else x[0]
    if any(not isinstance(x, str) and (len(x) != 2 or spec.get('layout', 'native') != 'native') for x in spec['points']):
        return p + ['a point is one line, or ["the thing", "why or how"] with layout native']
    p += [f'point {i} has {words(head(t))} words, at most 10' for i, t in enumerate(spec['points'], 1) if words(head(t)) > 10]
    if day >= content_review.USEFUL_FROM and not spec.get('voice'):  # a Reel's companion is never posted on its own
        p += content_review.useful_problems(spec)
    if not 1 <= len(spec['points']) <= 8 or len(spec['photos']) != len(spec['points']) + 2:
        p.append('1 to 8 points, and one photo for the cover, for each point and for the last slide')
    tags = spec['tags'].split()
    if not (1 <= len(tags) <= 5 and all(t.startswith('#') for t in tags)):
        p.append('1 to 5 hashtags')
    text = caption(spec)
    if words(text.rsplit('\n\n', 1)[0]) > 70:
        p.append(f"caption has {words(text.rsplit(chr(10) * 2, 1)[0])} words before the hashtags, at most 70")
    everything = ' '.join([text, *map(content_review.point_text, spec['points']), spec['cta']['title'], spec['cta']['line']])
    if re.search('[\u2013\u2014]|&(amp|#\\d+|quot);', everything):
        p.append('no dashes and no HTML codes in the words')
    if b == 'sp' and content_review.offer_words(everything):
        p.append(f'"{content_review.offer_words(everything)}" states our terms, and they are changing: the idea and trysocialperks.com, nothing else (AUTOMATION_RULES.md, section 6)')
    for s in spec['photos']:
        if not s.startswith(HOSTS):
            p.append(f'{s[:70]} is not a source this account may use')
        elif s.startswith('editorial/') and not (ROOT / s.split('#')[0]).exists():
            p.append(f"{s} does not exist here. Small clone? git -C {ROOT.parent} sparse-checkout add /{ROOT.name}/{s.split('#')[0].rsplit('/', 1)[0]}/")
    if any(not (c.get('by') and c.get('license')) for c in spec['credits']):
        p.append('every credit needs "by" and "license"')
    used = recent_photos(b, day, skip=folder(spec))
    p += [f'photo {k} is already in {b} {used[k]} (14 days)' for k in dict.fromkeys(map(photo_key, spec['photos'])) if k in used]
    return p


def render(spec):
    import photo_carousel as pc
    out = folder(spec)
    for old in [*out.glob('slide-*.jpg'), out / 'carousel.json']:  # a replaced post leaves no slide, author or note behind
        old.unlink(missing_ok=True)
    full = lambda s: str(ROOT / s) if s.startswith('editorial/') else s
    pc.render(dict(brand=LOOK[spec['brand']], layout=spec.get('layout', 'native'), title=spec.get('cover', spec['title']), points=spec['points'],
                   photos=[full(s) for s in spec['photos']], cta=dict(spec['cta'], pill=HANDLE[spec['brand']]),
                   text_y=spec.get('text_y', 0.12), box=spec.get('box', 'white'), caption=caption(spec),
                   credits='; '.join(f"{c['by']} ({c['license']})" for c in spec['credits'])), out)
    path = out / 'carousel.json'
    meta = json.loads(path.read_text(encoding='utf-8'))
    meta.update(title=spec['title'], date=spec['date'], slot=spec['slot'], format=spec['format'], layout=spec.get('layout', 'native'), box=spec.get('box', 'white'),
                points=[pc.spoken(x) if isinstance(x, str) else [pc.spoken(y) for y in x] for x in spec['points']],
                gives=spec.get('gives', ''), model=spec.get('model', ''), photo_sources=spec['photos'], sources=spec.get('sources', []))
    path.write_text(json.dumps(meta, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    return out


def entry(spec, qa):
    out = folder(spec)
    files = {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(out.iterdir()) if f.suffix in ('.jpg', '.json')}
    assert len(files) == len(spec['points']) + 3, f'{out}: render it first'
    return dict(id=f"{spec['brand']}-{spec['date']}-{spec['slot']}", brand=spec['brand'], date=spec['date'], slot=spec['slot'],
                title=spec['title'], folder=str(out.relative_to(ROOT)), sha256=files, qa=qa, market_timezone=ZONE[spec['brand']])


def queue(specs, qa):
    path = ROOT / 'queue.json'
    raw = path.read_text(encoding='utf-8')
    items = json.loads(raw) + [entry(spec, qa) for spec in specs]
    path.write_text(json.dumps(items, indent=2, ensure_ascii=False) + ('\n' if raw.endswith('\n') else ''), encoding='utf-8')


def published(item_id):
    state = ROOT / 'state.json'
    return state.exists() and any(k.split(':')[0] == item_id for k in json.loads(state.read_text(encoding='utf-8')))


def replace(specs, qa):
    """The same slot with a better post: render first, look at every slide, then this. The day keeps its number of posts."""
    path = ROOT / 'queue.json'
    raw = path.read_text(encoding='utf-8')
    items = json.loads(raw)
    for spec in specs:
        me = f"{spec['brand']}-{spec['date']}-{spec['slot']}"
        item = next((x for x in items if x['id'] == me), None)
        assert item and item.get('kind') != 'reel', f'{me} is not a queued carousel'
        assert not published(me), f'{me} is already out: a published post is not changed'
        out = folder(spec)
        files = {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(out.iterdir()) if f.suffix in ('.jpg', '.json')}
        assert len(files) == len(spec['points']) + 3 and json.loads((out / 'carousel.json').read_text(encoding='utf-8'))['title'] == spec['title'], f'{out}: render it first'
        item.update(title=spec['title'], sha256=files, qa=f"Replaces {item['title']!r} (owner, 24 December 2026: posts that give something). {qa}")
    path.write_text(json.dumps(items, indent=2, ensure_ascii=False) + ('\n' if raw.endswith('\n') else ''), encoding='utf-8')


def reel_meta(spec, seconds):
    """reel.json of a Reel made of real footage. A synthetic voice is always declared; a real recording is not AI; "none" is a film without
    any voice, told by its pictures, its own sound, music and a few words on the screen (AUTOMATION_RULES.md, 0i)."""
    voice = dict(voiced=False) if spec['voice'] == 'none' else dict(voiced=True, voice_source='recording' if spec['voice'] == 'recording' else 'synthetic')
    return dict(date=spec['date'], title=spec['title'], video='reel.mp4', cover='cover.jpg', seconds=round(seconds, 2), caption=caption(spec),
                layout='footage', **voice, voice=spec['voice'],
                engine=spec.get('engine', 'videokit3d/clipreel.py (real footage and photos full screen)'), music=spec.get('music', 'videokit3d/music3d.py, original track written in code'),
                format=spec['format'], slot=spec['slot'], sources=spec.get('sources', []), footage=spec.get('footage', []),
                credits=spec['credits'], **({'trial': True} if spec.get('trial') is True else {}),       # shown first to strangers: publishers/reel_common.py
                **({'scene': spec['scene']} if spec.get('scene') else {}))   # "drawn": optimise.py ranks it apart from real footage


def queue_reel(spec, source, qa):
    """A new Reel, a queued one cut again, or one that takes the slot of a queued list ("instead_of"). Never a post already out."""
    import shutil
    import media_checks as M
    comp, me, path = folder(spec), f"{spec['brand']}-{spec['date']}-{spec['slot']}", ROOT / 'queue.json'
    raw = path.read_text(encoding='utf-8')
    items = json.loads(raw)
    at = next((i for i, x in enumerate(items) if x['id'] == me), len(items))
    before = items[at] if at < len(items) else {}
    assert not before or before.get('kind') == 'reel' or before['title'] == spec.get('instead_of'), f'{me} is a queued list: to take its place write "instead_of": "{before.get("title")}"'
    if before and before.get('kind') != 'reel':
        qa = f"{qa} Takes the slot of the list {before['title']!r} (owner, 26 December 2026: Reels like the ones people watched)."
        before = {k: v for k, v in before.items() if k != 'publish_order'}
    assert not published(me), f'{me} is already out: a published post is not changed'
    out, name = comp.with_name(f"reel-{spec['slot']}"), f"reel-{spec['slot']}"
    assert 1 <= spec['slot'] <= policy.most_slots(spec['brand'], spec['date']) and spec.get('voice'), 'a Reel needs a slot of its day and "voice"'   # how many a day holds: policy.daily_inventory_complete
    assert (comp / 'carousel.json').exists(), f'{comp}: render the companion first'
    out.mkdir(parents=True, exist_ok=True)
    for n in ('reel.mp4', 'cover.jpg'):
        shutil.copyfile(Path(source) / n, out / n)
    info = M.check_video(out / 'reel.mp4', new_reel=True, voiced=True)       # 7 to 45 seconds
    (out / 'reel.json').write_text(json.dumps(reel_meta(spec, info['seconds']), indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    M.check_reel_folder(out, spec['title'])
    items[at:at + 1] = [{**before, **entry(spec, 'Companion of the Reel, never posted on its own. ' + qa),
                         'kind': 'reel', 'reel_dir': name, 'reel_sha256': {n: hashlib.sha256((out / n).read_bytes()).hexdigest() for n in ('reel.mp4', 'reel.json', 'cover.jpg')},
                         'reel_qa': f"{qa} {info['seconds']:.1f} s 1080x1920 30 fps, mean {info['mean_db']} dB, peak {info['peak_db']} dB."}]
    path.write_text(json.dumps(items, indent=2, ensure_ascii=False) + ('\n' if raw.endswith('\n') else ''), encoding='utf-8')


def main(argv):
    if len(argv) < 2 or argv[0] not in ('check', 'render', 'queue', 'replace', 'reel'):
        sys.exit(__doc__)
    said = argv[0] in ('queue', 'replace', 'reel')
    what, qa, files = argv[0], argv[1] if said else '', argv[2:] if said else argv[1:]
    if said and (len(qa) < 40 or not files):
        sys.exit('say what you looked at (40 characters at least), then the spec files')
    if what == 'reel':
        if len(files) != 2:
            sys.exit('one spec and the folder with reel.mp4 and cover.jpg')
        files, source = files[:1], files[1]
    specs, items, bad = [json.loads(Path(f).read_text(encoding='utf-8')) for f in files], json.loads((ROOT / 'queue.json').read_text(encoding='utf-8')), False
    seen = {}
    for f, spec in zip(files, specs):
        me = f"{spec.get('brand')}-{spec.get('date')}-{spec.get('slot')}"
        film, old = bool(spec.get('voice')), next((x for x in items if x['id'] == me), None)
        last = 'reel' if film else 'replace'
        swap = what in ('check', 'render', last) and old is not None and ((old.get('kind') == 'reel') == film or film and spec.get('instead_of') == old['title'])
        issues = problems(spec, items, new=not swap) + ([f'{me} is already out'] if swap and published(me) else [])
        if swap and what != last:
            print(f'{me} is queued: this draws over it, finish with "{last}"')
        for k in dict.fromkeys(map(photo_key, spec.get('photos', []))):
            if (spec.get('brand'), k) in seen:
                issues.append(f"photo {k} is also in {seen[spec['brand'], k]}")
            seen[spec.get('brand'), k] = Path(f).stem
        bad |= bool(issues)
        print(Path(f).stem + ':', 'ok' if not issues else '')
        for i in issues:
            print('  -', i)
    if bad:
        sys.exit(1)
    if what == 'render':
        for spec in specs:
            print(render(spec).relative_to(ROOT))
    if what == 'queue':
        queue(specs, qa)
        print(f'{len(specs)} queued')
    if what == 'replace':
        replace(specs, qa)
        print(f'{len(specs)} replaced')
    if what == 'reel':
        queue_reel(specs[0], source, qa)
        print('Reel queued:', f"{specs[0]['brand']}-{specs[0]['date']}-{specs[0]['slot']}")


if __name__ == '__main__':
    main(sys.argv[1:])
