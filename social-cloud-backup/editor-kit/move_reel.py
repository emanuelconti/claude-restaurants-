#!/usr/bin/env python3
"""A queued Reel goes out earlier (owner, 26 December 2026: "prendi i video che fanno piu' views ... non quelli che fanno 0").

    python3 move_reel.py sp-2027-01-07-5 sp-2026-12-26-4 "why this one goes first, and what you looked at"
    python3 move_reel.py sp-2026-12-30-3 sp-2026-12-30-21 "why it goes to strangers only"     slots 21 to 40 (owner, 29 December 2026)

Slots 21 to 40 are the lane for strangers: Instagram shows the Reel only to people who do not follow the account, and never on the
profile. An old joke, or a second opening of a good video, is tried there. The line empties by itself: what does not leave on its day
leaves on the next one, so a Reel with a date in its words does not belong there.
The Reel leaves its day and takes a free slot, or the slot of a carousel that is not out yet (that post leaves the queue;
git keeps it). Nothing published is ever touched, and the day it leaves keeps at least one Reel. A Reel on hold takes its hold along. Before moving, read the caption
and the words for a date or a day of the week that would be wrong on the new day. The two specs in editorial/ follow the Reel.
"""
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))
import policy  # noqa: E402

LAST_STRANGER = 40


def slots(brand, day):
    """The slots of a day on the profile: thirty until 15 January 2027 (owner), then its hours, twenty for GMS."""
    return policy.most_slots(brand, day)


def stranger(brand, slot, day):
    return policy.strangers(dict(brand=brand, slot=slot, date=day))


def parts(item_id, to=True):
    m = re.fullmatch(r'(sp|sin|gms)-(\d{4}-\d\d-\d\d)-(\d{1,2})', item_id)
    last = slots(m.group(1), m.group(2)) if m and to else 30      # a day of the burst had more than its hours: from there, never to there
    if not m or not (1 <= int(m.group(3)) <= last or int(m.group(3)) <= LAST_STRANGER and stranger(m.group(1), int(m.group(3)), m.group(2))):
        sys.exit(f'{item_id}: write brand-date-slot, slot 1 to {last}, or {policy.STRANGERS_SLOT} to {LAST_STRANGER} for strangers only ({", ".join(policy.STRANGERS_BRANDS)})')
    if to and stranger(m.group(1), int(m.group(3)), m.group(2)) and not policy.strangers_cap(m.group(1), m.group(2)):
        sys.exit(f'{item_id}: the lane of the trial Reels is closed since 30 December 2026 (owner: everything as an ordinary Reel). Choose a slot of the profile.')
    return m.group(1), m.group(2), int(m.group(3))


def bring(folders):
    """A small clone keeps queue/ out of the disk: these folders come to it first, or git would not see them leave."""
    folders = [f for f in folders if not (ROOT / f).exists()]
    if not folders:
        return
    git = lambda *a: subprocess.run(['git', '-C', str(ROOT.parent), *a], capture_output=True, text=True)
    if git('config', 'core.sparseCheckout').stdout.strip() == 'true':
        git('sparse-checkout', 'add', *(f'/{ROOT.name}/{f}/' for f in folders))


def sha(folder):
    return {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(folder.iterdir()) if f.is_file()}


def rewrite(path, **new):
    d = json.loads(path.read_text(encoding='utf-8'))
    d.update({k: v for k, v in new.items() if k in d})
    path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def only_strangers(path, yes):
    """What the publisher reads: a trial Reel that is never sent to the profile when Instagram refuses it."""
    d = json.loads(path.read_text(encoding='utf-8'))
    if bool(d.get('strangers_only')) != yes:
        d.pop('strangers_only', None)
        d.pop('trial', None)
        if yes:
            d.update(trial=True, strangers_only=True)
        path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def move(src, dst, why, empty=False):
    """empty: the day it leaves may stay without a Reel (reserve.py, which looks at the whole day afterwards)."""
    (brand, day, slot), (brand2, day2, slot2) = parts(src, False), parts(dst)
    path, state = ROOT / 'queue.json', ROOT / 'state.json'
    raw = path.read_text(encoding='utf-8')
    items = json.loads(raw)
    out = {k.split(':')[0] for k in json.loads(state.read_text(encoding='utf-8'))} if state.exists() else set()
    item, old = (next((x for x in items if x['id'] == i), None) for i in (src, dst))
    p = []
    if brand != brand2:
        p.append('a Reel stays on its account')
    if not item or item.get('kind') != 'reel':
        p.append(f'{src} is not a queued Reel')
    if old and old.get('kind') == 'reel':
        p.append(f'{dst} is a Reel already: choose the slot of a carousel or a free one')
    p += [f'{i} is already out: a published post is not changed' for i in (src, dst) if i in out]
    if not empty and (day != day2 or stranger(brand2, slot2, day2)) and not stranger(brand, slot, day) and not any(
            x['brand'] == brand and x['date'] == day and x.get('kind') == 'reel' and x['id'] != src and not policy.strangers(x) for x in items):
        p.append(f'{brand} {day} would stay without a Reel')
    if len(why.strip()) < 40:
        p.append('say why this one goes first and what you looked at (40 characters at least)')
    if p:
        sys.exit('not moved:\n- ' + '\n- '.join(p))
    base, base2 = ROOT / 'queue' / brand / day, ROOT / 'queue' / brand / day2
    comp, reel, comp2 = ROOT / item['folder'], base / item['reel_dir'], base2 / f'carousel-{slot2}'
    bring([str(f.relative_to(ROOT)) for f in (comp, reel, *([comp2] if old else []))])
    if old:
        shutil.rmtree(comp2, ignore_errors=True)
    reel2 = next(base2 / f'reel-{n}' for n in [slot2, *range(1, slots(brand, day2) + 1)] if not (base2 / f'reel-{n}').exists() or base2 / f'reel-{n}' == reel)
    comp2.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(comp), str(comp2))
    if reel != reel2:
        shutil.move(str(reel), str(reel2))
    rewrite(comp2 / 'carousel.json', date=day2, slot=slot2)
    rewrite(reel2 / 'reel.json', date=day2, slot=slot2)
    only_strangers(reel2 / 'reel.json', stranger(brand, slot2, day2))
    new = dict(item, id=dst, date=day2, slot=slot2, folder=str(comp2.relative_to(ROOT)), sha256=sha(comp2), reel_dir=reel2.name, reel_sha256=sha(reel2),
               reel_qa=f"{item.get('reel_qa', '').rstrip()} Moved from {src}" + (f", in place of {old['title']!r}" if old else '') + f" (owner, 26 December 2026: videos only). {why.strip()}")
    order = [x.get('publish_order', 0) for x in items if x['brand'] == brand and x['date'] == day2 and x['id'] != src]
    if brand == 'gms':
        new['publish_order'] = old['publish_order'] if old else 1 + max(order + [0])
    else:
        new.pop('publish_order', None)
        if old and 'publish_order' in old:
            new['publish_order'] = old['publish_order']
    kept = [x for x in items if x['id'] not in (src, dst)]
    kept.insert(items.index(old) - (items.index(item) < items.index(old)) if old else len(kept), new)
    if brand == 'gms':  # the posts of a GMS day are numbered 1, 2, 3... with no gap (test_policy)
        for k, x in enumerate(sorted((x for x in kept if x['brand'] == 'gms' and x['date'] == day), key=lambda x: x['publish_order']), 1):
            x['publish_order'] = k
    path.write_text(json.dumps(kept, indent=2, ensure_ascii=False) + ('\n' if raw.endswith('\n') else ''), encoding='utf-8')
    follow(brand, (day, slot), (day2, slot2), item['title'])
    carry_hold(src, dst, day2)
    print(f'{dst}: {item["title"]!r}' + (f' in place of {old["title"]!r}' if old else ''))


def carry_hold(src, dst, day):
    """A Reel on hold stays on hold wherever it goes: holds know posts by name only, and a new name would set it free (29 December 2026)."""
    path = ROOT / 'editorial_holds.json'
    if not path.exists():
        return
    raw = path.read_text(encoding='utf-8')
    d = json.loads(raw)
    hold = d['holds'].pop(src, None)
    if hold:
        d['holds'][dst] = dict(hold, date=day, reason=f'{hold["reason"]} Moved from {src}.')
        path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + ('\n' if raw.endswith('\n') else ''), encoding='utf-8')
        print(f'{dst} is still on hold: {hold["reason"][:120]}')


def follow(brand, was, now, title):
    """The specs the Reel was made from say the new day and slot, so a new cut lands where the Reel is."""
    for f in [*(ROOT / 'editorial' / 'real-footage').glob('*.post.json'), *(ROOT / 'editorial').glob(f'gms-photo-items-{was[0][:7]}/gms-{was[0]}-{was[1]}.json')]:
        d = json.loads(f.read_text(encoding='utf-8'))
        if d.get('title') == title and (d.get('date'), d.get('slot')) == was and d.get('brand', 'gms') == brand:
            text = f.read_text(encoding='utf-8')
            text = re.sub(r'("date":\s*")[^"]*"', rf'\g<1>{now[0]}"', text, count=1)
            text = re.sub(r'("slot":\s*)\d+', rf'\g<1>{now[1]}', text, count=1)
            to = f if f.name.endswith('.post.json') else ROOT / 'editorial' / f'gms-photo-items-{now[0][:7]}' / f'gms-{now[0]}-{now[1]}.json'
            to.parent.mkdir(parents=True, exist_ok=True)
            to.write_text(text, encoding='utf-8')
            if to != f:
                f.unlink()


if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    move(*sys.argv[1:])
