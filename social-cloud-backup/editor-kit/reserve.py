#!/usr/bin/env python3
"""Reels that are not good enough go back to the reserve: nothing is thrown away, nothing published is touched.

    python3 reserve.py "why (40 characters at least)" sp-2026-12-31-1 sp-2026-12-31-2 ...     these Reels
    python3 reserve.py "why" sp 2026-12-31 2027-01-03                                         every Reel of an account in those days

Owner, 30 December 2026: only exceptional videos go out. Each Reel takes the first free place of the reserve (ten a day from
1 December 2027 on) with a hold that says why; a hold it already has stays. The day it leaves may stay empty: a hole is better than
a bad video. A day never keeps one Reel alone with nothing beside it (test_reels_cards.py wants two posts): put the new one in, or take that one too.
"""
import datetime
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path[:0] = [str(HERE), str(ROOT)]
import move_reel  # noqa: E402
import policy  # noqa: E402

FIRST, A_DAY = datetime.date(2027, 12, 1), 10


def queue():
    return json.loads((ROOT / 'queue.json').read_text(encoding='utf-8'))


def reels(brand, first, last):
    out = {k.split(':')[0] for k in json.loads((ROOT / 'state.json').read_text(encoding='utf-8'))}
    return [x['id'] for x in sorted(queue(), key=lambda x: (x['date'], x['slot'])) if x['brand'] == brand and first <= x['date'] <= last
            and x.get('kind') == 'reel' and x['id'] not in out and not policy.strangers(x)]


def free_place(brand):
    taken, day = {(x['date'], x['slot']) for x in queue() if x['brand'] == brand}, FIRST
    while True:
        slot = next((s for s in range(1, A_DAY + 1) if (day.isoformat(), s) not in taken), None)
        if slot:
            return f'{brand}-{day.isoformat()}-{slot}'
        day += datetime.timedelta(1)


def hold(item_id, why):
    path = ROOT / 'editorial_holds.json'
    raw = path.read_text(encoding='utf-8')
    d = json.loads(raw)
    if item_id not in d['holds']:
        now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        d['holds'][item_id] = dict(brand=item_id.split('-')[0], date=item_id.split('-', 1)[1].rsplit('-', 1)[0], reason=why, registered_at_utc=now)
        path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + ('\n' if raw.endswith('\n') else ''), encoding='utf-8')


def main(why, ids):
    left = {(i.split('-')[0], i.split('-', 1)[1].rsplit('-', 1)[0]) for i in ids}
    for src in ids:
        dst = free_place(src.split('-')[0])
        move_reel.move(src, dst, why, empty=True)
        hold(dst, why)
    for brand, day in sorted(left):
        rest = [x for x in queue() if x['brand'] == brand and x['date'] == day and not policy.strangers(x)]
        if any(x.get('kind') == 'reel' for x in rest) and len(rest) < 2:
            print(f'NOTE {brand} {day}: one Reel alone. Add a post or take that one too, or the tests stop every account.')


if __name__ == '__main__':
    if len(sys.argv) < 3 or len(sys.argv[1]) < 40:
        sys.exit(__doc__)
    main(sys.argv[1], reels(*sys.argv[2:5]) if sys.argv[2] in ('sp', 'sin', 'gms') else sys.argv[2:])
