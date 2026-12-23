#!/usr/bin/env python3
"""A voiced punch-film Reel with its companion carousel, queued and held for the owner's listening.

    python3 punch_reel.py spec.json sheet.jpg            # draws reel-<slot> and carousel-<slot>, then look at the sheet
    python3 punch_reel.py queue spec.json "what you saw" # queue entry, plus the item-only hold (owner, 12-13 December)

spec.json: {"brand": "gms|sp|sin", "date", "slot" 1-8, "format", "title", "scenes": [punchfilm scenes; the first one's text is
the title], "end": {"text", "say"}, "body", "tags", "sources": [], "credits": "", "seed": 1}
The film comes from videokit3d/punchfilm.py with the brand's Microsoft neural voice. The voice is realistic synthetic
audio, so reel.json says "voiced": true and publishers/ai_disclosure.py declares it on every channel.
"""
import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path[:0] = [str(HERE), str(ROOT), str(ROOT / 'videokit3d')]
LOOK = {'gms': 'gms', 'sp': 'sp', 'sin': 'sowld'}
PILL = {'gms': '@goodmessage_studio', 'sp': '@trysocialperks', 'sin': '@sowld_robotics'}
SHIP = 'Ships to Singapore, Australia, New Zealand, Hong Kong & Malaysia.'
HOLD = ("Owner 12-13 December requires the owner's own complete listening before a Reel is approved; no machine check "
        'substitutes for it. New voiced punch film; released only when the owner says OK.')


def paths(x):
    day = ROOT / 'queue' / x['brand'] / x['date']
    return day / f"reel-{x['slot']}", day / f"carousel-{x['slot']}"


def draw(x, sheet):
    import cv2
    import photo_carousel as P
    import punchfilm as F
    ident = f"{x['brand']}-{x['date']}-{x['slot']}"
    assert not any(q['id'] == ident for q in json.loads((ROOT / 'queue.json').read_text())), ident + ' is already queued'
    assert F.plain(x['scenes'][0]['text']) == x['title'], 'the first scene is the title'
    reel, comp = paths(x)
    reel.mkdir(parents=True, exist_ok=True)
    end = dict(x['end'], pill=PILL[x['brand']])
    info = F.render(dict(brand=LOOK[x['brand']], voice=True, seed=x.get('seed', 7), scenes=x['scenes'], end=end, endHold=1.8),
                    str(reel / 'reel.mp4'), str(reel / 'cover.jpg'))
    cv2.imwrite(sheet, info['sheet'], [cv2.IMWRITE_JPEG_QUALITY, 86])
    parts = [x['title'], x['body']] + ([x['credits']] if x.get('credits') else []) + ([SHIP] if x['brand'] == 'gms' else []) + [x['tags']]
    caption = '\n\n'.join(parts)
    photos = [s['photo'] for s in x['scenes']]
    accent = [w for s in x['scenes'] + [x['end']] for w, a in F.tokens(s['text']) if a]
    (reel / 'reel.json').write_text(json.dumps(dict(
        date=x['date'], title=x['title'], video='reel.mp4', cover='cover.jpg', seconds=info['seconds'], caption=caption, layout='punch',
        scene='punchfilm', voiced=True, voice=info['voice'], engine='videokit3d/punchfilm.py (real photos in perspective, words on the spoken word)',
        music='videokit3d/music3d.py, original track written in code', sources=x.get('sources', []), format=x['format'],
        photos=[dict(url=p) for p in photos], approved=False, audio_review='Not yet listened to by the owner; held in editorial_holds.json.'),
        indent=1, ensure_ascii=False))
    P.render(dict(brand=LOOK[x['brand']], title=x['title'], points=[F.plain(s['text']) for s in x['scenes'][1:]], photos=photos + [photos[0]],
                  layout='film' if x['brand'] == 'gms' else 'punch', accent=accent, caption=caption, credits=x.get('credits', ''),
                  cta=dict(title=F.plain(x['end']['text']), line='', pill=PILL[x['brand']])), str(comp))
    meta = json.loads((comp / 'carousel.json').read_text())
    meta.update(date=x['date'], slot=x['slot'], format=x['format'], points=[F.plain(s['text']) for s in x['scenes'][1:]])
    (comp / 'carousel.json').write_text(json.dumps(meta, indent=2, ensure_ascii=False) + '\n')
    print(ident, info['seconds'], 's')


def queue(x, qa):
    import media_checks as M
    assert len(qa) >= 40, 'say what you looked at'
    reel, comp = paths(x)
    info = M.check_video(reel / 'reel.mp4', new_reel=True, voiced=True)
    M.check_reel_folder(reel, x['title'])
    path = ROOT / 'queue.json'
    raw = path.read_text()
    items = json.loads(raw)
    ident = f"{x['brand']}-{x['date']}-{x['slot']}"
    assert not any(q['id'] == ident for q in items)
    sha = lambda f, names: {n: hashlib.sha256((f / n).read_bytes()).hexdigest() for n in names}
    entry = dict(id=ident, brand=x['brand'], date=x['date'], slot=x['slot'], title=x['title'], folder=str(comp.relative_to(ROOT)),
                 sha256=sha(comp, sorted(p.name for p in comp.iterdir())), qa='Companion of the Reel, never posted as a carousel. ' + qa,
                 kind='reel', reel_dir=reel.name, reel_sha256=sha(reel, ['reel.mp4', 'reel.json', 'cover.jpg']),
                 reel_qa=f"{qa} {info['seconds']:.1f} s 1080x1920 30 fps, mean {info['mean_db']} dB, peak {info['peak_db']} dB.")
    if x['brand'] == 'gms':
        entry['publish_order'] = 1 + max([i.get('publish_order', 0) for i in items if i['brand'] == 'gms' and i['date'] == x['date']] + [0])
        entry['market_timezone'] = 'Asia/Singapore'
    items.append(entry)
    path.write_text(json.dumps(items, indent=2, ensure_ascii=False) + ('\n' if raw.endswith('\n') else ''))
    hp = ROOT / 'editorial_holds.json'
    hraw = hp.read_text()
    holds = json.loads(hraw)
    holds['holds'][ident] = dict(brand=x['brand'], date=x['date'], reason=HOLD,
                                 registered_at_utc=dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'))
    hp.write_text(json.dumps(holds, indent=2, ensure_ascii=False) + ('\n' if hraw.endswith('\n') else ''))
    print('queued and held', ident)


if __name__ == '__main__':
    if len(sys.argv) == 4 and sys.argv[1] == 'queue':
        queue(json.loads(Path(sys.argv[2]).read_text()), sys.argv[3])
    elif len(sys.argv) == 3:
        draw(json.loads(Path(sys.argv[1]).read_text()), sys.argv[2])
    else:
        sys.exit(__doc__)
