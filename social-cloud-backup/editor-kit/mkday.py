#!/usr/bin/env python3
"""Rebuilt editor pipeline (27 Nov 2026). One day of carousels per brand from a dayNN.py text file.

    mkday.py topics day28.py          # build topic dicts, check them, write editorial files
    mkday.py render day28.py sp       # render carousels into queue/sp/<date>/carousel-<slot>
    mkday.py queue day28.py sp "qa text"   # add queue.json entries with sha256 of every file
"""
import datetime as dt, hashlib, importlib.util, json, os, re, subprocess, sys
from pathlib import Path

SCR = Path(__file__).resolve().parent.parent
ROOT = SCR / 'social' / 'social-cloud-backup'
PY = str(SCR / 'pyenv' / 'bin' / 'python')
GMS_TAIL = " Everyday friendship and thoughtful gifts in Singapore, Australia, New Zealand, Hong Kong and Malaysia. Discover message hoodies at https://goodmessagestudio.com/."
SIN_TAIL = " Practical preparation for European founders. General guidance, not a promise of funding."


def load(day):
    spec = importlib.util.spec_from_file_location('day', day)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def blocks(path):
    text = path.read_text()
    dec = json.JSONDecoder()
    i, out = 0, []
    while True:
        m = re.compile(r'(sp |sin |)\{').search(text, i)
        if not m:
            return out
        obj, end = dec.raw_decode(text, m.start() + len(m.group(1)))
        out.append(((m.group(1).strip() or 'gms'), obj))
        i = end


def ids(brand, rows):
    cat = dict(l.split() for l in (SCR / 'spgen' / f'cat-{brand}.txt').read_text().split('\n') if l.strip())
    return [[cat[str(i)] for i in r] for r in rows]


def build(m):
    sp_ph, sin_ph = ids('sp', m.SP_PH), ids('sin', m.SIN_PH)
    tpl_eu = [o for b, o in blocks(ROOT / 'editorial' / f'europe-{m.TEMPLATE}.txt')]
    tpl_sin = [o for b, o in blocks(ROOT / 'editorial' / f'europe-{m.TEMPLATE}.txt') if b == 'sin']
    tpl_gms = [o for b, o in blocks(ROOT / 'editorial' / f'gms-{m.TEMPLATE}.txt')]
    out = {'sp': [], 'sin': [], 'gms': []}
    for title, hook, cap, cta, tags, pts in m.SP:
        out['sp'].append(dict(title=title, hook=hook, photos='life', point_sets=[p[3] for p in pts], cta=cta,
                              hashtags=tags, caption=cap, points=[[h, [l], c] for h, l, c, _ in pts],
                              cover_photo_id=sp_ph[len(out['sp'])][0], photo_ids=sp_ph[len(out['sp'])]))
    for i, (title, hook, cap, pts) in enumerate(m.SIN):
        t = tpl_sin[i % len(tpl_sin)]
        tail = '' if 'not a promise of funding' in cap else SIN_TAIL
        d = dict(title=title, hook=hook, photos='work', point_sets=[p[3] for p in pts], cta=False,
                 caption=cap + tail, points=[[h, [l], c] for h, l, c, _ in pts],
                 cover_photo_id=sin_ph[i][0], photo_ids=sin_ph[i])
        if t.get('hashtags'):
            d['hashtags'] = t['hashtags']
        out['sin'].append(d)
    # Owner, 4 December 2026: varied real photos of the shop every day, never the template's same five.
    # The point photos rotate through carousels.GMS_HEROES (excluded products already filtered out there);
    # a day file can pin a topic's photos with GMS_PHOTOS = {index: [url, ...]} (e.g. the product it names).
    sys.path.insert(0, str(ROOT / 'publishers' / 'gms'))
    import carousels as GC
    heroes = list(GC.GMS_HEROES)
    start = dt.date.fromisoformat(m.D).toordinal() * 11
    pinned = getattr(m, 'GMS_PHOTOS', {})
    for i, (title, hook, tags, pts) in enumerate(m.GMS):
        t = dict(tpl_gms[i])
        t.update(title=title, hook=hook, points=[[h, [l], c] for h, l, c in pts], caption=hook + GMS_TAIL,
                 hashtags='#GoodMessageStudio ' + tags)
        n = len(t.get('photo_urls') or []) or 5
        t['photo_urls'] = list(pinned.get(i) or [heroes[(start + i * n + k) % len(heroes)] for k in range(n)])
        out['gms'].append(t)
    return out


def all_titles():
    q = json.loads((ROOT / 'queue.json').read_text())
    return {(x['brand'], x['title'].strip().lower()) for x in q}


def cmd_topics(day):
    m = load(day)
    out = build(m)
    seen = all_titles()
    bad = 0
    if os.environ.get('NOGMS'):
        out.pop('gms')
    for b in [b for b, t in out.items() if not t]:
        out.pop(b)  # a day file may cover one brand only (owner, 11 Dec: GMS gap days)
    for b, topics in out.items():
        assert len(topics) in ((2, 3, 8) if b == 'gms' else (2, 8)), (b, len(topics))
        for t in topics:
            if (b, t['title'].strip().lower()) in seen:
                print('DUPLICATE', b, t['title']); bad += 1
            if not 40 <= len(t.get('caption', '')) <= 700:
                print('CAPTION', b, t['title'], len(t.get('caption', ''))); bad += 1
            if '—' in json.dumps(t, ensure_ascii=False):
                print('EMDASH', b, t['title']); bad += 1
        path = SCR / 'spgen' / f'{b}-{m.D}.json'
        path.write_text(json.dumps(topics, ensure_ascii=False, indent=1))
        r = subprocess.run([PY, '-c', f'''
import json,sys
import carousels as C
bad=0
for t in json.load(open({str(path)!r})):
    e=C.check_topic(t)
    if e: print(t["title"],e); bad+=1
sys.exit(bad)'''], cwd=ROOT / 'publishers' / b, capture_output=True, text=True)
        print(b, 'check', r.returncode, r.stdout.strip()[:2000], r.stderr.strip()[-500:])
        bad += r.returncode
    if bad:
        sys.exit(1)
    eu = '\n\n'.join(f'{b} ' + json.dumps(t, ensure_ascii=False, indent=2) for b in ('sp', 'sin') for t in out.get(b, [])) + '\n'
    if out.get('sp') or out.get('sin'): (ROOT / 'editorial' / f'europe-{m.D}.txt').write_text(eu)
    if 'gms' in out: (ROOT / 'editorial' / f'gms-{m.D}.txt').write_text('\n\n'.join(json.dumps(t, ensure_ascii=False, indent=2) for t in out['gms']) + '\n')
    print('topics ok', m.D)


def cmd_render(day, brand):
    m = load(day)
    src = SCR / 'spgen' / f'{brand}-{m.D}.json'
    cache = SCR / 'cache' / brand
    cache.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, SSL_CERT_FILE='/root/.ccr/ca-bundle.crt')
    code = f'''
import json, datetime as dt
import carousel as K
for slot, t in enumerate(json.load(open({str(src)!r})), 1):
    meta = K.render(dt.date.fromisoformat({m.D!r}), {str(ROOT / 'queue' / brand)!r}, {str(cache)!r}, slot, t)
    print(slot, meta["title"], len(meta["slides"]))
'''
    r = subprocess.run([PY, '-c', code], cwd=ROOT / 'publishers' / brand, env=env)
    sys.exit(r.returncode)


def sha(folder):
    return {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(folder.iterdir())
            if f.is_file() and f.suffix in ('.jpg', '.json', '.mp4')}


def cmd_queue(day, brand, qa):
    m = load(day)
    path = ROOT / 'queue.json'
    q = json.loads(path.read_text())
    prev = max(x['date'] for x in q if x['brand'] == brand and x['date'] < m.D)
    model = {x['slot']: x for x in q if x['brand'] == brand and x['date'] == prev}
    have = {x['id'] for x in q}
    added = 0
    for slot in range(1, 1 + len(json.loads((SCR / 'spgen' / f'{brand}-{m.D}.json').read_text()))):
        iid = f'{brand}-{m.D}-{slot}'
        folder = ROOT / 'queue' / brand / m.D / f'carousel-{slot}'
        meta = json.loads((folder / 'carousel.json').read_text())
        item = {k: v for k, v in model[slot].items() if k not in ('kind', 'reel_dir', 'reel_sha256', 'reel_qa', 'facebook_qa', 'video_qa', 'audio_qa')}
        item.update(id=iid, date=m.D, title=meta['title'], folder=f'queue/{brand}/{m.D}/carousel-{slot}', sha256=sha(folder), qa=qa)
        if brand == 'gms':
            gq = json.loads((SCR / 'spgen' / f'gmsqa-{m.D}.json').read_text()) if (SCR / 'spgen' / f'gmsqa-{m.D}.json').exists() else {}
            item.update({k: v for k, v in gq.get(str(slot), {}).items()})
        if iid in have:
            q = [item if x['id'] == iid else x for x in q]
        else:
            q.append(item); added += 1
    path.write_text(json.dumps(q, ensure_ascii=False, indent=2))
    print(brand, m.D, 'queue items added', added)


if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'topics':
        cmd_topics(sys.argv[2])
    elif c == 'render':
        cmd_render(sys.argv[2], sys.argv[3])
    elif c == 'queue':
        cmd_queue(sys.argv[2], sys.argv[3], sys.argv[4])
