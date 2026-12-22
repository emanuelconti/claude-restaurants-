#!/usr/bin/env python3
"""3D Reel for a reviewed queue item with videokit3d (owner, 26 November 2026). Editor tool, never run by the publisher.

    bash social-cloud-backup/videokit3d/setup.sh /tmp/vk3
    python social-cloud-backup/videokit3d/reel3d.py <item-id> [<item-id> ...]      # VK3=/tmp/vk3 by default

Default style "film" (owner, 5 December 2026; film9x16.html): a white open with an iridescent sphere and the
topic's photos spiralling round it under the title, then one point at a time, alternately on black over a vortex
of the topic's photos with a small monospace label, or on white under one photo as a clean card, and a white
brand end card. VK_STYLE=sea renders the older look (reel3d.html: a golden or moonlit sea, floating panels, bloom). Palette, layout,
camera orbit and music change with every item. The topic (with its photo_ids or photo_urls) comes from the
day's editorial file. Writes queue/<brand>/<date>/reel-<slot>/{reel.mp4, reel.json, cover.jpg} and a contact
sheet in $VK3/sheets to inspect before reelkit/approve.py. About 3 minutes per Reel on 4 cores."""
import glob, hashlib, json, os, shutil, subprocess, sys, urllib.request
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
VK = Path(os.environ.get('VK3', '/tmp/vk3'))
PUB = ROOT / 'publishers'
FPS, BEAT = 30, 0.65
STARTS = [round(BEAT * 4 * k, 2) for k in range(7)]   # hook + 5 points, end card at STARTS[6]
SECONDS = STARTS[6] + 3.0
# Use the cloud's custom trust bundle when present; otherwise retain verified
# platform/SSL_CERT_FILE defaults on an available local renderer host.
def default_ca_bundle():
    candidate = '/root/.ccr/ca-bundle.crt'
    try:
        return candidate if Path(candidate).is_file() else None
    except OSError:
        # A non-root hosted runner cannot stat /root. Importing the editor
        # still works, with the verified system/SSL_CERT_FILE trust defaults.
        return None


CA = default_ca_bundle()

PALETTES = {
    'dusk':   dict(top='#120d33', horizon='#a8506a', ground='#0c0819', glow='#ff9f62', frame='#fff6ec', particles=['#ffd29a', '#ff9fb0', '#b9a8ff']),
    'night':  dict(top='#05070f', horizon='#24305e', ground='#04060c', glow='#7fb4ff', frame='#f1f4ff', particles=['#9fc3ff', '#ffe3a3', '#c7b2ff']),
    'golden': dict(top='#211638', horizon='#b8613a', ground='#140c18', glow='#ffb870', frame='#fffaf0', particles=['#ffe2a8', '#ffc38a', '#fff1d6']),
    'dawn':   dict(top='#33366e', horizon='#b06f86', ground='#211a2e', glow='#ffd0dc', frame='#ffffff', particles=['#ffffff', '#ffd6e4', '#e8dcff']),
    'teal':   dict(top='#071c26', horizon='#2f8f9a', ground='#06141b', glow='#9ff3e8', frame='#effffd', particles=['#b9fff4', '#ffe7b0', '#a8d8ff']),
}
BRANDS = {
    'sp':  dict(palettes=['dusk', 'golden', 'night', 'teal'], accent='#ffd24a', accentInk='#15161b', serif=False, logo='sp-mark.png',
                name='SocialPerks', cta='trysocialperks.com', small='Llévate a un amigo a tu sitio favorito.'),
    'sin': dict(palettes=['night', 'teal', 'dusk', 'golden'], accent='#c8955a', accentInk='#ffffff', serif=False, logo='sin-mark.png',
                name='Sincronia', cta='Follow @sincronia.live', small='Funding readiness for European founders.'),
    'gms': dict(palettes=['dawn', 'dusk', 'golden', 'dawn'], accent='#c81a5c', accentInk='#ffffff', serif=True, logo='gms-logo.png',
                name='Good Message Studio', cta='goodmessagestudio.com', small='Link in bio'),
}
LAYOUTS = ['zigzag', 'left', 'zigzag', 'right']          # the older "sea" style, VK_STYLE=sea
# Owner, 27 November 2026: GMS gets story films (story3d.html: night city, a message of light, the real hoodie, a heart of lights), not photo panels.
STORY_BRANDS = {'gms'}
# Owner, 5 December 2026: every Reel of every brand in the style of the SocialPerks product film (white,
# iridescent sphere, black photo vortex, monospace labels, clean photo cards), each brand on its own topics.
# film-dark opens the points on black, film-light on a white photo card; learning picks between them.
FILM_LAYOUTS = ['film-dark', 'film-light']
STYLE = os.environ.get('VK_STYLE', 'film')


def fetch(url, path):
    # Cached by slot (p0.jpg...): after a topic's photos change, never reuse the old picture under the new
    # URL. On 4 December an excluded hoodie survived two re-renders that way while reel.json listed clean URLs.
    tag = path.with_suffix('.url')
    if path.exists() and (not tag.exists() or tag.read_text() != url):
        path.unlink()
    tag.write_text(url)
    if not path.exists():
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        import ssl
        data = urllib.request.urlopen(req, context=ssl.create_default_context(cafile=CA), timeout=60).read()
        path.write_bytes(data)
    im = Image.open(path).convert('RGB')
    if max(im.size) > 1400:
        im.thumbnail((1400, 1400)); im.save(path, quality=90)
    return path


def topic_for(item):
    import re
    name = f"gms-{item['date']}.txt" if item['brand'] == 'gms' else f"europe-{item['date']}.txt"
    text, dec, i = (ROOT / 'editorial' / name).read_text(), json.JSONDecoder(), 0
    while True:
        m = re.compile(r'(sp |sin |)\{').search(text, i)
        if not m:
            raise SystemExit(f"{item['id']}: topic not found")
        obj, i = dec.raw_decode(text, m.start() + len(m.group(1)))
        if (m.group(1).strip() or 'gms') == item['brand'] and obj['title'] == item['title']:
            return obj


def learned(b, h):
    """Owner, 27 November 2026: every Reel learns from the last ones. Views of published Reels (YouTube Shorts and
    Instagram, from performance/<brand>.json) are matched by title to their reel.json; palette and layout with the
    best mean views (at least 2 samples each, 6 in all, posts older than 48 h) are reused two times in three, the
    third explores the hash choice. Returns (palette_name or None, layout or None, note)."""
    import datetime as dt, glob
    try:
        perf = json.loads((ROOT / 'performance' / f'{b}.json').read_text())
    except Exception:
        return None, None, 'explore: no performance file'
    cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=48)
    views = {}
    for ch in ('youtube', 'instagram', 'ig'):
        for p in (perf.get('channels', {}).get(ch) or {}).get('posts', []):
            v = p.get('views') if p.get('views') is not None else p.get('plays')
            try:
                v = float(v); t = dt.datetime.fromisoformat(p['stamp'].replace('Z', '+00:00').replace('+0000', '+00:00'))
            except Exception:
                continue
            if t <= cutoff:
                key = p.get('title', '').split(' | ')[0].strip().lower()
                views.setdefault(key, []).append(v)
    by_pal, by_lay = {}, {}
    for f in glob.glob(str(ROOT / 'queue' / b / '*' / 'reel*' / 'reel.json')):
        try:
            r = json.loads(Path(f).read_text())
        except Exception:
            continue
        v = views.get(r.get('title', '').strip().lower())
        if not v:
            continue
        pal = r.get('palette_name') or next((n for n, d in PALETTES.items() if d['horizon'] in r.get('engine', '')), None)
        lay = r.get('layout') or next((l for l in sorted(set(LAYOUTS + FILM_LAYOUTS), key=len, reverse=True) if f"layout {l}" in r.get('engine', '')), None)
        m = sum(v) / len(v)
        if pal in B_PALS(b): by_pal.setdefault(pal, []).append(m)
        if lay in LAYOUTS: by_lay.setdefault(lay, []).append(m)
    def best(d):
        ok = {k: sum(x) / len(x) for k, x in d.items() if len(x) >= 2}
        if sum(len(x) for x in d.values()) < 6 or not ok:
            return None
        k = max(ok, key=ok.get)
        allm = [y for x in d.values() for y in x]
        return k if ok[k] > sum(allm) / len(allm) else None
    if h % 3 == 0:
        return None, None, 'explore: one in three Reels tries something new'
    bp, bl = best(by_pal), best(by_lay)
    note = f'learned from {sum(len(x) for x in by_pal.values())} measured Reels: palette {bp or "no winner"}, layout {bl or "no winner"}'
    return bp, bl, note


def B_PALS(b):
    return BRANDS[b]['palettes']


def prepare():
    """Copy the scene, the music and the brand fonts and marks into the videokit3d cache."""
    (VK / 'fonts').mkdir(parents=True, exist_ok=True); (VK / 'assets').mkdir(exist_ok=True)
    for f in ('reel3d.html', 'film9x16.html', 'story3d.html', 'story3d-2.html', 'story3d-3.html', 'story3d-4.html', 'music3d.py'):
        shutil.copy(HERE / f, VK / f)
    for f in (HERE / 'fonts').glob('*'):
        shutil.copy(f, VK / 'fonts' / f.name)
    for f in (PUB / 'gms' / 'fonts').glob('*.ttf'):
        shutil.copy(f, VK / 'fonts' / f.name)
    # Brand marks live with the brand publishers; a cache already holding them (copied by the editor) is fine.
    for src, dst in ((PUB / 'sp' / 'assets' / 'mark.png', 'sp-mark.png'), (PUB / 'gms' / 'assets' / 'gms-logo-1024.png', 'gms-logo.png')):
        if src.exists():
            shutil.copy(src, VK / 'assets' / dst)
    try:
        sys.path.insert(0, str(PUB / 'sin'))
        import brand as SB
        SB.mark(512).save(VK / 'assets' / 'sin-mark.png')
    except Exception as e:
        print('sin mark skipped:', e)
    subprocess.Popen([sys.executable, '-m', 'http.server', '8765'], cwd=VK, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def make(item_id):
    queue = json.loads((ROOT / 'queue.json').read_text())
    item = next(x for x in queue if x['id'] == item_id)
    b, slot = item['brand'], item['slot']
    B = BRANDS[b]
    topic = topic_for(item)
    h = int(hashlib.sha256(item_id.encode()).hexdigest()[:8], 16)
    assets = VK / 'assets' / item_id
    assets.mkdir(parents=True, exist_ok=True)
    photos, sources = [], []
    scene = os.environ.get('VK_SCENE') or ('story3d.html' if b in STORY_BRANDS else 'reel3d.html')
    if b == 'gms' and scene == 'story3d.html':
        # Owner, 28 November 2026: never the same two pictures, products not everywhere.
        # One real product per film, from the whole shop catalogue, never one used in the last 8 films.
        cat = json.loads((HERE / 'gms_catalog.json').read_text())
        recent, recent_products, metas = set(), [], []
        for f in glob.glob(str(ROOT / 'queue' / 'gms' / '*' / 'reel*' / 'reel.json')):
            try:
                m = json.loads(Path(f).read_text())
            except Exception:
                continue
            if m.get('date', '') < item['date'] and m.get('date', '') >= '2026-11-20' or (m.get('date') == item['date'] and f'reel-{slot}' not in f):
                metas.append(m)
        for m in sorted(metas, key=lambda m: m.get('date', ''))[-12:]:
            for p in m.get('photos', []):
                recent.add(p.get('url'))
        for m in sorted(metas, key=lambda m: m.get('date', ''))[-3:]:
            recent_products += [p.get('product') for p in m.get('photos', []) if p.get('product')]
        group = cat['message'] if (h % 3 or not cat.get('everyday')) else cat['everyday']
        skip = set(cat.get('too_bright', []))
        pool = [(pr, u) for pr in group for u in pr['images'] if u not in recent and u not in skip and pr['title'] not in recent_products] \
            or [(pr, u) for pr in group for u in pr['images'] if u not in skip and pr['title'] not in recent_products] \
            or [(pr, u) for pr in group for u in pr['images'] if u not in skip]
        prod, u = pool[(h >> 3) % len(pool)]
        photos.append(fetch(u, assets / 'p0.jpg')); sources.append(dict(url=u, product_photo=True, product=prod['title'], product_url=prod['url']))
    elif b == 'gms' and scene.startswith('film'):
        # Owner, 5 December 2026 (VIDEO_FILM_TASKS.md row 5): the film look for GMS, with the owner-cleared message
        # hoodies of gms_cards.json only: the day's lead product first (a different one in each Reel), then other products.
        cards = reviewed_card_pool()
        lead = pick_card(h, item['date'], f"{item['date']}/reel-{slot}", cards=cards)
        mine = [c for c in cards if c['product'] == lead['product']]
        rest = sorted([c for c in cards if c['product'] != lead['product']], key=lambda c: (h + cards.index(c) * 31) % 97)
        seen, chosen = set(), []
        for c in [lead] + rest:
            if c['product'] not in seen:
                seen.add(c['product']); chosen.append(c)
        chosen = (chosen[:1] + [c for c in mine if c is not lead][:1] + chosen[1:])[:6]
        for k, c in enumerate(chosen):
            photos.append(fetch(c['url'], assets / f'p{k}.jpg'))
            sources.append(dict(url=c['url'], card=c['key'], product=c['product'], product_photo=True))
        lead_product = lead['product']
    elif b == 'gms':
        urls = [u for u in topic['photo_urls']]
        hero = 'https://cdn.shopify.com/s/files/1/1052/5442/0827/files/gm-boat-back.jpg'
        urls = [urls[(h + k) % len(urls)] for k in range(len(urls))]
        urls = [hero if urls[0] != hero else urls[1]] + urls
        for k, u in enumerate(urls[:6]):
            photos.append(fetch(u, assets / f'p{k}.jpg')); sources.append(dict(url=u, product_photo=True))
    else:
        for k, pid in enumerate(topic['photo_ids'][:6]):
            photos.append(fetch(f'https://images.unsplash.com/photo-{pid}?w=1400&q=85&auto=format&fit=crop', assets / f'p{k}.jpg'))
            sources.append(dict(unsplash=pid, slide=f'slide-0{k + 1}.jpg'))
    lp, ll, learn_note = learned(b, h)
    pal_name = lp or B['palettes'][(slot // 2 + h) % len(B['palettes'])]
    pal = dict(PALETTES[pal_name], accent=B['accent'], accentInk=B['accentInk'])
    lines = [dict(text=topic['title'])] + [dict(text=p[0], num=f'0{k + 1}') for k, p in enumerate(topic['points'])]
    long_hook = len(topic['title']) > 34
    if scene == 'reel3d.html' and STYLE == 'film' and not os.environ.get('VK_SCENE'):
        scene = 'film9x16.html'          # owner, 5 December 2026: the film look is the default (GMS story films keep their own path)
    if scene.startswith('film'):
        layout = ll if ll in FILM_LAYOUTS else FILM_LAYOUTS[(h >> 8) % 2]
    else:
        layout = ll if ll in LAYOUTS else LAYOUTS[(h >> 8) % 4]
    cfg = dict(seed=h, palette=pal, sunX=((h >> 4) % 100 - 50) / 160, layout=layout, gap=13 + (h >> 12) % 5,
               orbit=0.35 + ((h >> 16) % 30) / 100, bloom=0.35 if b == 'gms' else 0.5,
               photos=[f'assets/{item_id}/{p.name}' for p in photos], lines=lines, serif=B['serif'],
               hookTop=250, hookSize=96 if long_hook else 116, lineTop=280, lineSize=104 if not B['serif'] else 110,
               starts=STARTS, seconds=SECONDS,
               end=dict(logo=f'assets/{B["logo"]}', name=B['name'], cta=B['cta'], small=B['small']),
               particles=pal['particles'], beat=BEAT,
               cardOffset=0 if b == 'gms' else 1)   # SP/Sin: photos[0] is the cover, point k uses photos[k] like its slide
    (VK / 'cfg').mkdir(exist_ok=True)
    (VK / 'cfg' / f'{item_id}.json').write_text(json.dumps(cfg, ensure_ascii=False))
    frames = VK / 'frames' / item_id
    shutil.rmtree(frames, ignore_errors=True)
    total = round(SECONDS * FPS)
    procs = int(os.environ.get('VK_PROCS', '4'))
    step = (total + procs - 1) // procs
    ps = [subprocess.Popen(['node', 'render.js', f'{scene}?cfg=cfg/{item_id}.json', str(SECONDS), '1080', '1920', str(a), str(min(a + step, total)), str(frames)], cwd=VK)
          for a in range(0, total, step)]
    if any(p.wait() for p in ps):
        raise SystemExit(f'{item_id}: frame render failed')
    folder = ROOT / 'queue' / b / item['date'] / f'reel-{slot}'
    folder.mkdir(parents=True, exist_ok=True)
    wav = VK / 'frames' / f'{item_id}.wav'
    subprocess.run([sys.executable, str(VK / 'music3d.py'), b, str(h % 997), str(SECONDS), str(BEAT), str(STARTS[6]), str(wav)], check=True)
    mp4 = folder / 'reel.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', str(frames / 'f%05d.jpg'), '-i', str(wav),
                    '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
                    '-g', '60', '-r', str(FPS), '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', '-t', f'{SECONDS:.3f}',
                    '-movflags', '+faststart', str(mp4)], check=True)
    Image.open(frames / ('f00045.jpg' if scene.startswith('film') else 'f00015.jpg')).convert('RGB').save(folder / 'cover.jpg', quality=92)
    meta = json.loads((ROOT / item['folder'] / 'carousel.json').read_text())
    reel = dict(date=item['date'], title=item['title'], video='reel.mp4', cover='cover.jpg', seconds=round(SECONDS, 2), caption=meta['caption'],
                music=f'videokit3d music3d.py {b} style, seed {h % 997} (original, tones written in code, rights-cleared)',
                engine=f'videokit3d {scene} (Three.js, {"no bloom" if scene.startswith("film") else "bloom"}, frame-by-frame), palette {pal}, layout {cfg["layout"]}',
                palette_name=pal_name, layout=cfg['layout'], learning=learn_note,
                photos=sources, scenes=['hook'] + [p[0] for p in topic['points']] + ['end card'])
    if b == 'gms' and scene.startswith('film'):
        reel.update(scene='film', lead_product=lead_product)
    (folder / 'reel.json').write_text(json.dumps(reel, ensure_ascii=False, indent=1))
    picks = [0, 15, 45] + [round((STARTS[k] + 0.9) * FPS) for k in range(1, 6)] + [round((STARTS[k] + 2.2) * FPS) for k in (1, 3)] + [round((STARTS[6] + 0.4) * FPS), total - 5]
    ims = [Image.open(frames / f'f{p:05d}.jpg').resize((270, 480)) for p in picks]
    sheet = Image.new('RGB', (270 * 6, 480 * 2), 'white')
    for k, im in enumerate(ims):
        sheet.paste(im, ((k % 6) * 270, (k // 6) * 480))
    (VK / 'sheets').mkdir(exist_ok=True)
    sheet.save(VK / 'sheets' / f'{item_id}.jpg', quality=85)
    shutil.rmtree(frames)
    wav.unlink()
    print(item_id, 'ok', SECONDS, flush=True)

# ---------- story3d-2: "a message across the bay", the week's new GMS film (27 November 2026) ----------
# A night city on the bay, one lonely lit window (hook, frame one), a message of light crossing the water, the real
# message hoodie rising from the sea as a glowing card, the city switching on, the lights flying into a heart, brand end.
STORY_TIMES = dict(depart=2.6, arrive=5.6, rise=7.8, wave2=10.4, heart=12.6, end=15.6)   # on bars of 4 x 0.65 s
STORY_SECONDS = 19.6
STORY_PALETTES = {
    'harbour': dict(top='#03050f', horizon='#1d2350', fog='#080b22', wall='#0d1226', warm='#ffc874', cool='#bcd6ff', pink='#ff8fb8', water='#03060f', moon='#dfe8ff', orb='#ffe0a8'),
    'violet':  dict(top='#06030f', horizon='#3a1d55', fog='#120a26', wall='#140d26', warm='#ffd09a', cool='#d9c8ff', pink='#ff7fb0', water='#05030c', moon='#f1e6ff', orb='#ffd6e6'),
    'teal':    dict(top='#020a10', horizon='#163f4f', fog='#071a22', wall='#0a1a22', warm='#ffd38a', cool='#aef3ea', pink='#ff9cc4', water='#020a0e', moon='#e3fbff', orb='#fff0c2'),
}
# story3d-3 "a gift that flies" (30 November 2026): golden hour, a gift under balloons crosses the rooftops to a friend's balcony.
GIFT_PALETTES = {
    'rose':  dict(top='#4a6fb5', horizon='#ffc58f', duskTop='#1e1838', duskHorizon='#f08aa0', sun='#ffd29a', box='#e8508c', ribbon='#ffd27a',
                  balloons=['#ff7fb0', '#fff4ea', '#ffcf6e'], wallA='#e9d6c8', wallB='#cdbbb0', wallC='#f2e3d3'),
    'mint':  dict(top='#3f7fb8', horizon='#ffd6a0', duskTop='#1a2240', duskHorizon='#e98fb0', sun='#ffe0a8', box='#3fb8a0', ribbon='#ffffff',
                  balloons=['#ffb3c8', '#bff0e4', '#ffe08a'], wallA='#efe2d6', wallB='#d6c8bc', wallC='#e9dccb'),
}
STORY_PICKS = [0, 0.5, 1.5, 3.5, 4.6, 6.3, 8.5, 9.8, 11.5, 13.8, 15.2, 17.5]


def reviewed_card_pool(keys=None, lead_key=None):
    """An editor may narrow a film to exact, reviewed registry entries only. A card marked "avoid" (a car shot, a
    print cut by the photo's edge; 20 December 2026) never enters a film."""
    cards = [c for c in json.loads((HERE / 'gms_cards.json').read_text())['cards'] if not c.get('avoid')]
    if keys is not None:
        if len(set(keys)) != len(keys) or len(keys) < 4:
            raise ValueError('A reviewed film pool needs at least four distinct photo keys')
        known = {c['key'] for c in cards}
        if set(keys) - known:
            raise ValueError('Unknown photo in reviewed film pool')
        cards = [c for c in cards if c['key'] in keys]
    if lead_key is not None and lead_key not in {c['key'] for c in cards}:
        raise ValueError('Lead photo is outside the reviewed film pool')
    return cards


def pick_card(h, date=None, self_dir=None, cards=None):
    """Owner, 28-30 November 2026: a different real product in each Reel. The lead product of a Reel is its
    reel.json lead_product (story3d-4) or its card photo (older scenes). Products already leading another Reel of
    the same day are skipped (Reels being re-rendered now, VK_REDO, count only once redone); then the least used
    lead product, then the least used photo; ties go by the item hash."""
    import glob
    cards = reviewed_card_pool() if cards is None else cards
    redo = {x.strip() for x in os.environ.get('VK_REDO', '').split(',') if x.strip()}
    redo_dirs = {f"/{r.split('-', 1)[1][:10]}/reel-{r.rsplit('-', 1)[1]}/" for r in redo if r.count('-') >= 4}
    used, used_prod, today = {c['key']: 0 for c in cards}, {}, set()
    for f in glob.glob(str(ROOT / 'queue' / 'gms' / '*' / 'reel*' / 'reel.json')):
        try:
            r = json.loads(Path(f).read_text())
        except Exception:
            continue
        if self_dir and f'/{self_dir}/' in f:
            continue   # the Reel being made now
        if any(d in f for d in redo_dirs) and r.get('scene') != 'story3d-4':
            continue   # an old Reel about to be replaced
        photos = r.get('photos', [])
        prod = r.get('lead_product') or next((ph.get('product') or next((c['product'] for c in cards if ph.get('url') == c['url'] or ph.get('card') == c['key']), None) for ph in photos), None)
        for ph in photos[:1]:
            for c in cards:
                if ph.get('url') == c['url'] or ph.get('card') == c['key']:
                    used[c['key']] += 1
        if prod:
            used_prod[prod] = used_prod.get(prod, 0) + 1
            if date and f'/{date}/' in f:
                today.add(prod)
    pool = [c for c in cards if c['product'] not in today] or cards
    return min(pool, key=lambda c: (used_prod.get(c['product'], 0), used[c['key']], (h + cards.index(c) * 7919) % 97))


def story_card(spec, item_id):
    """--card <reviewed slide path, relative to social-cloud-backup>:x0,y0,x1,y1, or card:<key> from gms_cards.json
    -> real product photo in the cache."""
    if spec.startswith('card:'):
        c = next(c for c in json.loads((HERE / 'gms_cards.json').read_text())['cards'] if c['key'] == spec[5:])
        out = VK / 'assets' / item_id; out.mkdir(parents=True, exist_ok=True)
        (out / 'card.jpg').unlink(missing_ok=True)   # never reuse a cached card from an earlier render of this item
        fetch(c['url'], out / 'card.jpg')
        return out / 'card.jpg', dict(url=c['url'], card=c['key'], product=c['product'], product_photo=True)
    path, _, box = spec.partition(':')
    im = Image.open(ROOT / path).convert('RGB')
    crop = [int(v) for v in box.split(',')] if box else [0, 0, im.width, im.height]
    out = VK / 'assets' / item_id; out.mkdir(parents=True, exist_ok=True)
    im.crop(crop).save(out / 'card.jpg', quality=95)
    return out / 'card.jpg', dict(slide=path, crop=crop, product_photo=True)


def story_lines(topic, message):
    hook = topic['hook'] if len(topic.get('hook', '')) <= 40 else topic['title']
    pts = [p[0] for p in topic['points']]
    pick = [pts[i] for i in (0, 2, 3) if i < len(pts)]
    T = STORY_TIMES
    slots = [(0.0, T['depart'] - 0.1), (T['depart'] + 0.1, T['arrive'] - 0.5), (T['arrive'] - 0.3, T['rise'] - 0.1), (T['rise'] + 0.2, T['wave2'] - 0.1)]
    lines = [dict(text=hook, a=0.0, b=slots[0][1], top=230, size=100 if len(hook) > 26 else 112)]
    for (a, b), text in zip(slots[1:], pick):
        lines.append(dict(text=text, a=a, b=b, top=240, size=94 if len(text) > 20 else 104 if len(text) > 16 else 112))
    lines.append(dict(text=message, a=T['heart'] + 0.4, b=T['end'] - 0.1, top=1440, size=86 if len(message) > 18 else 100, msg=True))   # one line, never a lone last word
    return lines


def make_story(item_id, card, message, cta='Gift the message', scene='story3d-2'):
    queue = json.loads((ROOT / 'queue.json').read_text())
    item = next(x for x in queue if x['id'] == item_id)
    b, slot = item['brand'], item['slot']
    if b != 'gms':
        raise SystemExit('story3d-2 is a Good Message Studio film')
    B = BRANDS[b]
    topic = topic_for(item)
    h = int(hashlib.sha256(item_id.encode()).hexdigest()[:8], 16)
    if not card:
        c = pick_card(h, item['date'], f"{item['date']}/reel-{slot}"); card, message = f"card:{c['key']}", message or c['message']
    card_path, card_src = story_card(card, item_id)
    if scene == 'story3d-2' and card_src.get('card'):   # product finale with the live price
        c = next(c for c in json.loads((HERE / 'gms_cards.json').read_text())['cards'] if c['key'] == card_src['card'])
        pname, pprice = shop_price(c['handle'])
    pal_name = list(STORY_PALETTES)[h % len(STORY_PALETTES)]
    pal = dict(STORY_PALETTES[pal_name], accent=B['accent'])
    lines = story_lines(topic, message)
    cfg = dict(seed=h, palette=pal, moonX=(1 if (h >> 4) & 1 else -1) * (0.45 + ((h >> 5) % 15) / 100),   # the moon stays to one side, never over the heart
                farX=4 + (h >> 10) % 9, waveSpeed=14, bloom=0.55,
               cardW=4.6, cardDist=11.5, heartScale=1.0, times=STORY_TIMES, card=f'assets/{item_id}/card.jpg', lines=lines,
               end=dict(logo=f'assets/{B["logo"]}', name=B['name'], cta=cta, small=B['cta']))
    if scene == 'story3d-2' and card_src.get('card'):
        cfg['product'] = dict(name=pname, price=pprice, ship='Ships to SG · AU · NZ · HK · MY')
        for l in cfg['lines']:
            if l.get('msg'): l['top'] = 300   # the message sits above the product finale
    if scene == 'story3d-3':
        gname = list(GIFT_PALETTES)[(h >> 3) % len(GIFT_PALETTES)]
        cfg.update(gift=GIFT_PALETTES[gname], sunX=((h >> 6) % 50 - 25) / 100, farX=6 + (h >> 9) % 4, bloom=0.45, cardW=3.2, cardDist=8.5)
        pal_name = f'gift-{gname}'
    (VK / 'cfg').mkdir(exist_ok=True)
    (VK / 'cfg' / f'{item_id}.json').write_text(json.dumps(cfg, ensure_ascii=False))
    frames = VK / 'frames' / item_id
    shutil.rmtree(frames, ignore_errors=True)
    total = round(STORY_SECONDS * FPS)
    procs = int(os.environ.get('VK_PROCS', '4'))
    step = (total + procs - 1) // procs
    ps = [subprocess.Popen(['node', 'render.js', f'{scene}.html?cfg=cfg/{item_id}.json', str(STORY_SECONDS), '1080', '1920', str(a), str(min(a + step, total)), str(frames)], cwd=VK)
          for a in range(0, total, step)]
    if any(p.wait() for p in ps):
        raise SystemExit(f'{item_id}: frame render failed')
    folder = ROOT / 'queue' / b / item['date'] / f'reel-{slot}'
    folder.mkdir(parents=True, exist_ok=True)
    wav = VK / 'frames' / f'{item_id}.wav'
    subprocess.run([sys.executable, str(VK / 'music3d.py'), b, str(h % 997), str(STORY_SECONDS), str(BEAT), str(STORY_TIMES['end']), str(wav)], check=True)
    mp4 = folder / 'reel.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', str(frames / 'f%05d.jpg'), '-i', str(wav),
                    '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
                    '-g', '60', '-r', str(FPS), '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', '-t', f'{STORY_SECONDS:.3f}',
                    '-movflags', '+faststart', str(mp4)], check=True)
    Image.open(frames / 'f00015.jpg').convert('RGB').save(folder / 'cover.jpg', quality=92)
    meta = json.loads((ROOT / item['folder'] / 'carousel.json').read_text())
    reel = dict(date=item['date'], title=item['title'], video='reel.mp4', cover='cover.jpg', seconds=STORY_SECONDS, caption=meta['caption'],
                music=f'videokit3d music3d.py {b} style, seed {h % 997} (original, tones written in code, rights-cleared)',
                engine=(f'videokit3d {scene}.html (Three.js film-story: golden-hour balconies, a gift under balloons flies to a friend, the hoodie card rises from the box, dusk, confetti heart; bloom, frame-by-frame), palette {pal_name}' if scene == 'story3d-3' else f'videokit3d story3d-2.html (Three.js film-story: night bay city, lonely window, light message, hoodie card, city lights, heart; bloom, frame-by-frame), palette story2-{pal_name}'),
                scene=scene, palette_name=(pal_name if scene == 'story3d-3' else f'story2-{pal_name}'), layout=scene, learning=f'{scene} scene: compared against the other scenes by views per Reel',
                photos=[card_src], lines=[l['text'] for l in lines] + [B['name'], cta, B['cta']],
                scenes=(['hook: a wrapped gift on a balcony', 'the gift lifts off under balloons', 'it lands on a friend\'s balcony', 'the lid pops, the real hoodie rises as a card', 'dusk, windows light up', 'confetti becomes a heart', 'end card'] if scene == 'story3d-3' else ['hook: lonely lit window', 'message of light crosses the bay', 'far window lights up', 'real hoodie rises as a card', 'city lights up', 'lights become a heart', 'end card']))
    (folder / 'reel.json').write_text(json.dumps(reel, ensure_ascii=False, indent=1))
    picks = [min(round(x * FPS), total - 1) for x in STORY_PICKS]
    sheet = Image.new('RGB', (270 * 6, 480 * 2), 'white')
    for k, p in enumerate(picks):
        sheet.paste(Image.open(frames / f'f{p:05d}.jpg').resize((270, 480)), ((k % 6) * 270, (k // 6) * 480))
    (VK / 'sheets').mkdir(exist_ok=True)
    sheet.save(VK / 'sheets' / f'{item_id}.jpg', quality=85)
    shutil.rmtree(frames)
    wav.unlink()
    print(item_id, 'ok', scene, STORY_SECONDS, flush=True)



# ---------- story3d-4 "the message, up close" (owner, 1 December 2026: no hearts, more real photos, exceptional) ----------
S4_PALETTES = {
    'enjoy-the-little-things-hoodie': dict(bgA='#dfe9ff', bgB='#7f9fe0', bgC='#1f2f6b', accentText='#ffffff', ctaInk='#1f3a8a'),
    'do-what-makes-you-happy-hoodie': dict(bgA='#ffe0ec', bgB='#f58fb3', bgC='#7a2c55', accentText='#ffffff', ctaInk='#c81a5c'),
    'be-kind-rainbow-hoodie':         dict(bgA='#fde7d6', bgB='#e9a47a', bgC='#6b3a2a', accentText='#ffffff', ctaInk='#8a4a2a'),
    'peace-starts-with-us-hoodie':    dict(bgA='#e6efe9', bgB='#93b8a2', bgC='#24453a', accentText='#ffffff', ctaInk='#24453a'),
    # 4 December 2026: the new CJ message hoodies. You Matter, You Are Enough and It's Okay To Have Low Moments are excluded from every film
    # (owner: 'Dear/To the person behind me' print of You Are Enough Co., IP report risk on Meta).
    'imperfection-is-natural-hoodie': dict(bgA='#fde4d4', bgB='#e8a07e', bgC='#2a2f55', accentText='#ffffff', ctaInk='#2a2f55'),
    'you-are-not-alone-hoodie':       dict(bgA='#e0f5ef', bgB='#86cdb9', bgC='#6b1f3a', accentText='#ffffff', ctaInk='#6b1f3a'),
    'everything-will-be-okay-sweatshirt': dict(bgA='#e3e8ff', bgB='#8ea0e8', bgC='#1b2552', accentText='#ffffff', ctaInk='#1b2552'),
}
# Owner, 30 November 2026: only films at the story3d-4 level go out. story3d-2/3 lost their heart ending and close on an
# empty skyline, so they stay out of the rotation until they get a product finale; new scenes join this list when ready.
SCENES_GMS = ['story3d-4', 'film', 'story3d-4-fast', 'story3d-2']   # 5 December: 'film' (film9x16.html, VIDEO_FILM_TASKS row 5) alternates with the story films   # 4 December: story3d-4-fast, the viral quick-cut format   # 1 December: story3d-2 (65 views, the best Reel so far, n=1) is back with a product finale


def shop_price(handle):
    """The live price of a product from goodmessagestudio.com (never a remembered one): one products.json read per
    hour, retried on 429, currency checked on the product page JSON only when that answers."""
    import ssl, time
    cache = VK / 'shop_products.json'
    if not cache.exists() or time.time() - cache.stat().st_mtime > 3600:
        for k in range(5):
            try:
                req = urllib.request.Request('https://goodmessagestudio.com/products.json?limit=250', headers={'User-Agent': 'Mozilla/5.0'})
                cache.write_bytes(urllib.request.urlopen(req, context=ssl.create_default_context(cafile=CA), timeout=40).read()); break
            except Exception:
                if k == 4: raise
                time.sleep(20 * (k + 1))
    d = next(x for x in json.loads(cache.read_text())['products'] if x['handle'] == handle)
    p = float(d['variants'][0]['price'])   # the shop's currency is SGD (checked 30 November 2026 on the product pages)
    return d['title'], f"S${p:.0f}" if p == int(p) else f"S${p:.2f}"


def choose_scene(b, h):
    """Daily self-optimisation of the film itself: mean YouTube/Instagram views per scene (reel.json 'scene',
    posts older than 48 h, at least 2 per scene and 6 in all). Two Reels in three take the best scene, the third
    explores; with too little data story3d-4 leads two in three."""
    import datetime as dt, glob
    views = {}
    try:
        perf = json.loads((ROOT / 'performance' / f'{b}.json').read_text())
        cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=48)
        for ch in ('youtube', 'instagram', 'ig'):
            for p in (perf.get('channels', {}).get(ch) or {}).get('posts', []):
                try:
                    v = float(p.get('views') if p.get('views') is not None else p.get('plays'))
                    t = dt.datetime.fromisoformat(p['stamp'].replace('Z', '+00:00').replace('+0000', '+00:00'))
                except Exception:
                    continue
                if t <= cutoff:
                    views.setdefault(p.get('title', '').split(' | ')[0].strip().lower(), []).append(v)
    except Exception:
        pass
    by = {}
    for f in glob.glob(str(ROOT / 'queue' / b / '*' / 'reel*' / 'reel.json')):
        try:
            r = json.loads(Path(f).read_text())
        except Exception:
            continue
        sc = r.get('scene') or ('story3d' if 'story3d.html' in r.get('engine', '') else None)
        v = views.get(r.get('title', '').strip().lower())
        if sc in SCENES_GMS and v:
            by.setdefault(sc, []).append(sum(v) / len(v))
    ok = {k: sum(x) / len(x) for k, x in by.items() if len(x) >= 2}
    if h % 3 == 0 and len(SCENES_GMS) > 1:
        return SCENES_GMS[(h // 3) % len(SCENES_GMS)], 'explore: one in three Reels tries another scene'
    if sum(len(x) for x in by.values()) >= 6 and ok:
        best = max(ok, key=ok.get)
        return best, f'learned: {best} has the best mean views ({ok[best]:.1f}) over {sum(len(x) for x in by.values())} measured Reels'
    if 'film' not in ok:   # owner, 5 December 2026: alternate the story films with the film look until it is measured
        return ('film', 'alternation: the film look until it has 2 measured Reels') if (h >> 1) % 2 else \
               ('story3d-4', 'alternation: story3d-4 until the film look has 2 measured Reels')
    return 'story3d-4', 'not enough measured Reels per scene yet: story3d-4 leads'


def make_story4(item_id, cta='Gift the message', learning='', fast=False, card_keys=None, lead_key=None):
    queue = json.loads((ROOT / 'queue.json').read_text())
    item = next(x for x in queue if x['id'] == item_id)
    b, slot = item['brand'], item['slot']
    if b != 'gms':
        raise SystemExit('story3d-4 is a Good Message Studio film')
    B = BRANDS[b]
    topic = topic_for(item)
    h = int(hashlib.sha256(item_id.encode()).hexdigest()[:8], 16)
    cards = reviewed_card_pool(card_keys, lead_key)
    lead = (next(c for c in cards if c['key'] == lead_key) if lead_key else
            pick_card(h, item['date'], f"{item['date']}/reel-{slot}", cards))
    mine = [c for c in cards if c['product'] == lead['product']]
    others = [c for c in cards if c['product'] != lead['product']]
    name, price = shop_price(lead['handle'])
    assets = VK / 'assets' / item_id
    shutil.rmtree(assets, ignore_errors=True); assets.mkdir(parents=True)
    src = {}
    for c in cards:
        fetch(c['url'], assets / f"{c['key']}.jpg"); src[c['key']] = f"assets/{item_id}/{c['key']}.jpg"
    worn = [c for c in mine if not c.get('hero')] or mine
    hero = next((c for c in mine if c.get('hero')), mine[0])
    # never the same photo twice in a row: the lead product (worn, then its print up close, then clean) alternates with
    # other message hoodies; a product with a single photo still gets four different shots
    alt = sorted(others, key=lambda c: (h + cards.index(c) * 31) % 97)
    seq = [worn[0], hero, alt[0], worn[-1] if len(worn) > 1 and worn[-1] is not worn[0] else alt[1 % len(alt)]]
    photo = lambda c, detail=False: dict(src=src[c['key']], **(c['detail'] if detail else {}))
    pts = [p[0] for p in topic['points']]
    pick = [pts[i] for i in (0, 2, 3) if i < len(pts)]
    hook = topic['hook'] if len(topic.get('hook', '')) <= 44 else topic['title']
    size = lambda t, big, small: small if len(t) > 22 else big
    rest = [o for o in others if o is not seq[2] and o is not seq[3]] + [seq[2], seq[3]]
    # Owner, 4 December 2026: never the same few photos. The mosaic shows 4 other real shop products (caps, tees,
    # beanies, joggers, hoodies) from gms_catalog.json "everyday", none used in the last 12 GMS films, 4 different products.
    import glob
    cat = json.loads((HERE / 'gms_catalog.json').read_text())
    recent_ev = []
    for f in sorted(glob.glob(str(ROOT / 'queue' / 'gms' / '*' / 'reel*' / 'reel.json')))[-12:]:
        try:
            recent_ev += [ph.get('url') for ph in json.loads(Path(f).read_text()).get('photos', []) if ph.get('everyday')]
        except Exception:
            pass
    # An explicit reviewed pool covers every scene, including the mosaic.
    # Do not silently add an unselected catalogue image to that film.
    ev_pool = [] if card_keys is not None else [(pr, u) for pr in cat.get('everyday', []) for u in pr['images']]
    ev_pool = sorted(ev_pool, key=lambda x: (x[1] in recent_ev, (h + ev_pool.index(x) * 7919) % 1009))
    ev_pick, seen = [], set()
    for pr, u in ev_pool:
        if pr['title'] not in seen and len(ev_pick) < 4:
            seen.add(pr['title']); ev_pick.append((pr, u))
    ev_src = []
    for k, (pr, u) in enumerate(ev_pick):
        fetch(u, assets / f'ev{k}.jpg'); ev_src.append(dict(src=f'assets/{item_id}/ev{k}.jpg'))
    mosaic = ev_src if len(ev_src) == 4 else [photo(c) for c in rest if c in others][:3] + [photo(hero)]
    scenes = [dict(at=0.0, kind='photo', photo=photo(seq[0]), line=dict(text=hook, top=170, size=size(hook, 104, 92))),
              dict(at=2.6, kind='photo', photo=photo(seq[1], True), line=dict(text=pick[0], num='01', top=160, size=size(pick[0], 108, 92))),
              dict(at=5.2, kind='photo', photo=photo(seq[2]), line=dict(text=pick[1], num='02', top=160, size=size(pick[1], 108, 92))),
              dict(at=7.8, kind='photo', photo=photo(seq[3]), line=dict(text=pick[2], num='03', top=160, size=size(pick[2], 108, 92))),
              dict(at=10.4, kind='mosaic', photos=mosaic, line=dict(text=lead['message'], top=1560, size=96, msg=True)),
              dict(at=13.0, kind='hero', photo=photo(hero))]
    if fast:
        # story3d-4-fast (owner, 4 December 2026: "spettacolari, ispirati a quelli già virali"): the viral
        # "dear person behind me" format. Hook, then a cut on every second beat through 7 different message
        # hoodies (back print, every other one up close), each message as kinetic type, then mosaic and product.
        byp = {}
        for c in sorted(cards, key=lambda c: (h + cards.index(c) * 53) % 101):
            byp.setdefault(c['product'], c)
        run = [byp[lead['product']]] + [c for p_, c in byp.items() if p_ != lead['product']]
        run = (run * 2)[:7]
        scenes = [dict(at=0.0, kind='photo', photo=photo(worn[0]), line=dict(text=hook, top=170, size=size(hook, 104, 92)))]
        for k, c in enumerate(run):
            scenes.append(dict(at=round(BEAT * 3 + k * BEAT * 2, 2), kind='photo', photo=photo(c, k % 2 == 1),
                               line=dict(text=c['message'], top=160, size=size(c['message'], 104, 88), msg=True)))
        scenes += [dict(at=round(BEAT * 3 + 7 * BEAT * 2, 2), kind='mosaic', photos=mosaic, line=dict(text=lead['message'], top=1560, size=96, msg=True)),
                   dict(at=13.0, kind='hero', photo=photo(hero))]
        seq = seq + run
    cfg = dict(seed=h, bar=BEAT * (2 if fast else 4), endAt=15.6, palette=S4_PALETTES[lead['handle']], images=sorted(set(src.values()) | {m['src'] for m in ev_src}), scenes=scenes,
               product=dict(name=name, price=price, ship='Ships to SG · AU · NZ · HK · MY'),
               end=dict(logo=f'assets/{B["logo"]}', name=B['name'], cta=cta, small=B['cta']))
    (VK / 'cfg').mkdir(exist_ok=True)
    (VK / 'cfg' / f'{item_id}.json').write_text(json.dumps(cfg, ensure_ascii=False))
    frames = VK / 'frames' / item_id
    shutil.rmtree(frames, ignore_errors=True)
    total = round(STORY_SECONDS * FPS)
    procs = int(os.environ.get('VK_PROCS', '4'))
    step = (total + procs - 1) // procs
    ps = [subprocess.Popen(['node', 'render.js', f'story3d-4.html?cfg=cfg/{item_id}.json', str(STORY_SECONDS), '1080', '1920', str(a), str(min(a + step, total)), str(frames)], cwd=VK)
          for a in range(0, total, step)]
    if any(p.wait() for p in ps):
        raise SystemExit(f'{item_id}: frame render failed')
    folder = ROOT / 'queue' / b / item['date'] / f'reel-{slot}'
    folder.mkdir(parents=True, exist_ok=True)
    wav = VK / 'frames' / f'{item_id}.wav'
    subprocess.run([sys.executable, str(VK / 'music3d.py'), b, str(h % 997), str(STORY_SECONDS), str(BEAT), '15.6', str(wav)], check=True)
    mp4 = folder / 'reel.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', str(frames / 'f%05d.jpg'), '-i', str(wav),
                    '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
                    '-g', '60', '-r', str(FPS), '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', '-t', f'{STORY_SECONDS:.3f}',
                    '-movflags', '+faststart', str(mp4)], check=True)
    Image.open(frames / 'f00015.jpg').convert('RGB').save(folder / 'cover.jpg', quality=92)
    meta = json.loads((ROOT / item['folder'] / 'carousel.json').read_text())
    used = list(seq) + [c for c in cards if src[c['key']] in [m['src'] for m in mosaic]]
    reel = dict(date=item['date'], title=item['title'], video='reel.mp4', cover='cover.jpg', seconds=STORY_SECONDS, caption=meta['caption'],
                music=f'videokit3d music3d.py {b} style, seed {h % 997} (original, tones written in code, rights-cleared)',
                engine='videokit3d story3d-4.html (product film: real Shopify photos as 3D perspective cards, print close-ups, mosaic of 4 rotating real shop products, live SGD price, kinetic type on the beat; frame-by-frame)',
                scene='story3d-4-fast' if fast else 'story3d-4', palette_name=f"s4-{lead['handle']}", layout='story3d-4', learning=learning or 'story3d-4',
                photos=[dict(url=c['url'], card=c['key'], product=c['product'], product_photo=True) for c in {c['key']: c for c in used}.values()]
                       + [dict(url=u, product=pr['title'], product_url=pr['url'], product_photo=True, everyday=True) for pr, u in ev_pick],
                lead_product=lead['product'], price=price, price_checked='live goodmessagestudio.com product JSON at render time',
                lines=[hook] + pick + [lead['message'], name, price, 'Ships to SG · AU · NZ · HK · MY', B['name'], cta, B['cta']],
                scenes=['hook: worn hero shot tilts in', 'print close-up', 'second shot', 'clean product shot', 'mosaic of 4 other real shop products, rotating', 'product, live price, shipping', 'end card'])
    (folder / 'reel.json').write_text(json.dumps(reel, ensure_ascii=False, indent=1))
    picks = [min(round(x * FPS), total - 1) for x in (0, 0.5, 2.9, 3.8, 5.6, 8.2, 9.6, 11.0, 12.2, 13.8, 15.0, 17.5)]
    sheet = Image.new('RGB', (270 * 6, 480 * 2), 'white')
    for k, p in enumerate(picks):
        sheet.paste(Image.open(frames / f'f{p:05d}.jpg').resize((270, 480)), ((k % 6) * 270, (k // 6) * 480))
    (VK / 'sheets').mkdir(exist_ok=True)
    sheet.save(VK / 'sheets' / f'{item_id}.jpg', quality=85)
    shutil.rmtree(frames)
    wav.unlink()
    print(item_id, 'ok story3d-4', lead['product'], price, flush=True)


if __name__ == '__main__':
    import argparse, time
    ap = argparse.ArgumentParser()
    ap.add_argument('ids', nargs='+')
    ap.add_argument('--scene', default='auto', choices=['auto', 'film', 'story3d-2', 'story3d-3', 'story3d-4', 'story3d-4-fast'], help='auto: story3d for GMS, reel3d for the others (VK_SCENE overrides)')
    ap.add_argument('--card', help='story3d-2: omit to rotate the real products of gms_cards.json, or card:<key>, or a reviewed slide crop such as queue/gms/<date>/carousel-7/slide-05.jpg:0,490,1080,1350')
    ap.add_argument('--message', help="story3d-2: the hoodie's message as the last line, e.g. 'Enjoy the little things.'")
    ap.add_argument('--cta', default='Gift the message')
    ap.add_argument('--card-keys', help='story3d-4: comma-separated reviewed registry keys for every scene')
    ap.add_argument('--lead-card', help='story3d-4: lead key within the reviewed pool')
    a = ap.parse_args()
    prepare()
    time.sleep(1)
    for i in a.ids:
        scene, why = a.scene, ''
        if scene == 'auto' and i.startswith('gms-'):   # GMS: the film is chosen every day from measured views
            scene, why = choose_scene('gms', int(hashlib.sha256(i.encode()).hexdigest()[:8], 16))
        if scene in ('story3d-4', 'story3d-4-fast'):
            make_story4(i, a.cta, why, fast=scene == 'story3d-4-fast',
                        card_keys=a.card_keys.split(',') if a.card_keys else None, lead_key=a.lead_card)
        elif scene in ('story3d-2', 'story3d-3'):
            make_story(i, a.card, a.message, a.cta, scene)
        elif scene == 'film':
            os.environ['VK_SCENE'] = 'film9x16.html'
            try:
                make(i)
            finally:
                os.environ.pop('VK_SCENE', None)
        else:
            make(i)
