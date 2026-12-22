"""What works, measured again every four hours (owner, 22 December 2026: "ottimizza ogni 3-4 ore").

health_report.py calls main() after it refreshed the snapshots; nothing here publishes or changes the queue.
- performance/history.json keeps every measured post with its highest counters, because a snapshot holds only the last
  30 to 50 posts of a channel;
- performance/optimisation.json and performance/OPTIMISATION.md say, per account and channel, which kind (Reel or carousel),
  format (editor-kit/VIRAL_FORMATS.md), layout and hour did best, the three best posts, and the followers.

The sessions that make the posts read OPTIMISATION.md first, make two variations of the best and drop what stays under the
median. A group under 10 posts is marked "few posts": a direction to try, never a proof.

    python3 optimise.py          # rebuild the files from the snapshots on disk
"""
import datetime as dt
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from statistics import median

BRANDS = ('gms', 'sp', 'sin')
DAYS = 14        # window of the report
MATURE = 24      # hours before a post counts in a comparison
KEEP = 120       # days kept in the history
FEW = 10


def number(value):
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def clean(title):
    """A YouTube title carries the shop address after the reviewed title."""
    return re.sub(r'\s*\|\s*goodmessagestudio\.com.*$', '', title or '').strip()


def measured(snapshot):
    """(channel, post) for every post of a snapshot, with the same counters everywhere; None means not measured."""
    rows = [('instagram', p, p) for p in snapshot.get('posts', [])]
    for channel, entry in (snapshot.get('channels') or {}).items():
        rows += [(channel, p, p.get('public_interactions') or p) for p in entry.get('posts', [])]
    for channel, p, c in rows:
        if not p.get('url') or not p.get('stamp'):
            continue
        yield channel, dict(url=p['url'], title=clean(p.get('title')), stamp=p['stamp'], views=number(p.get('views', c.get('views'))),
                            likes=number(c.get('likes')), comments=number(c.get('comments', c.get('replies'))),
                            shares=number(p.get('shares', c.get('reposts'))), saves=number(p.get('saves')))


def remember(history, brand, snapshot):
    for channel, p in measured(snapshot):
        old = history.setdefault(brand, {}).setdefault(channel, {}).setdefault(p.pop('url'), {})
        for k, v in p.items():
            if k in ('title', 'stamp'):
                old[k] = v
            elif v is not None:
                old[k] = max(v, old.get(k) or 0)


def describe(root, items):
    """Reviewed title -> what kind of post it was, from the queue and the item's own metadata."""
    out = {}
    for x in items:
        meta = {}
        for path in (root / 'queue' / x['brand'] / x['date'] / x.get('reel_dir', 'reel') / 'reel.json' if x.get('kind') == 'reel' else None,
                     root / x['folder'] / 'carousel.json'):
            if path and path.exists():
                for k, v in json.loads(path.read_text(encoding='utf-8')).items():
                    meta.setdefault(k, v)
        out[x['brand'], x['title']] = dict(id=x['id'], kind='Reel' if x.get('kind') == 'reel' else 'carousel', format=meta.get('format'),
                                           layout=meta.get('scene') or meta.get('layout') or 'other')
    return out


def score(p):
    """Views when the channel gives them, otherwise the public interactions."""
    if p.get('views') is not None:
        return p['views']
    seen = [p[k] for k in ('likes', 'comments', 'shares', 'saves') if p.get(k) is not None]
    return sum(seen) if seen else None


def when(p):
    s = p['stamp'].replace('Z', '+00:00')
    return dt.datetime.fromisoformat(re.sub(r'([+-]\d\d)(\d\d)$', r'\1:\2', s))


def groups(posts, key):
    out = defaultdict(list)
    for p in posts:
        k = key(p)
        if k is not None:
            out[k].append(score(p))
    rows = [dict(name=str(k), posts=len(v), median=median(v), best=max(v), few_posts=len(v) < FEW) for k, v in out.items()]
    return sorted(rows, key=lambda r: (-r['median'], -r['best'], r['name']))


def analyse(history, info, now, zones):
    out = {}
    for brand in BRANDS:
        for channel, posts in history.get(brand, {}).items():
            rows = []
            for url, p in posts.items():
                age = (now - when(p)).total_seconds() / 3600
                if MATURE <= age <= DAYS * 24 and score(p) is not None:
                    rows.append(dict(p, url=url, **info.get((brand, p['title']), {})))
            if any(p.get('views') is not None for p in rows):
                rows = [p for p in rows if p.get('views') is not None]   # views and likes are never ranked together
            if not rows:
                continue
            rows.sort(key=score, reverse=True)
            out.setdefault(brand, {})[channel] = dict(
                measure='views' if any(p.get('views') is not None for p in rows) else 'likes, comments, shares',
                posts=len(rows), total=sum(map(score, rows)), median=median(map(score, rows)), at_zero=sum(score(p) == 0 for p in rows),
                best=[dict(title=p['title'], score=score(p), url=p['url'], id=p.get('id'), format=p.get('format'), layout=p.get('layout'))
                      for p in rows[:3] if score(p)],
                kind=groups(rows, lambda p: p.get('kind')), format=groups(rows, lambda p: p.get('format')),
                layout=groups(rows, lambda p: p.get('layout')), hour=groups(rows, lambda p: f"{when(p).astimezone(zones[brand]).hour:02d}"))
    return out


def text(result, followers, now):
    lines = ['# What works now', '', f"Written by optimise.py, {now:%Y-%m-%d %H:%M} UTC. Posts from {MATURE} hours to {DAYS} days old. "
             'Groups marked * have fewer than 10 posts: a direction to try, not a proof.', '',
             'Before making new posts: two variations of the best ones, nothing like the groups at the bottom.', '']
    show = lambda rows: ', '.join(f"{r['name']}{'*' if r['few_posts'] else ''} {r['median']:g} (n={r['posts']}, best {r['best']})" for r in rows[:6])
    for brand in BRANDS:
        f = followers.get(brand) or []
        lines += [f'## {brand}', '', 'Followers: ' + (f"{f[-1][1]} (was {f[0][1]} on {f[0][0][:10]})" if f else 'not measured yet') + '.', '']
        for channel, r in (result.get(brand) or {}).items():
            lines.append(f"**{channel}** ({r['measure']}): {r['posts']} posts, {r['total']} in all, median {r['median']:g}, {r['at_zero']} at zero.")
            lines += [f"- best: {b['score']} · {b['title']}" + (f" (format {b['format']})" if b['format'] else '') for b in r['best']]
            if r['total']:
                lines += [f'- median by {k}: ' + show(r[k]) for k in ('kind', 'format', 'layout', 'hour') if r[k]]
            lines.append('')
    return '\n'.join(lines).rstrip() + '\n'


def main(root=None, now=None):
    root = Path(root or Path(__file__).resolve().parent)
    now = now or dt.datetime.now(dt.timezone.utc)
    sys.path.insert(0, str(root))
    from policy import timezone_for
    folder = root / 'performance'
    path = folder / 'history.json'
    data = json.loads(path.read_text(encoding='utf-8')) if path.exists() else {'posts': {}, 'followers': {}}
    for brand in BRANDS:
        file = folder / f'{brand}.json'
        if not file.exists():
            continue
        snapshot = json.loads(file.read_text(encoding='utf-8'))
        remember(data['posts'], brand, snapshot)
        if snapshot.get('followers') is not None and snapshot.get('taken_at'):
            days = data['followers'].setdefault(brand, [])
            if days and days[-1][0][:10] == snapshot['taken_at'][:10]:
                days.pop()
            days.append([snapshot['taken_at'], snapshot['followers']])
    for channels in data['posts'].values():
        for posts in channels.values():
            for url in [u for u, p in posts.items() if (now - when(p)).days > KEEP]:
                del posts[url]
    result = analyse(data['posts'], describe(root, json.loads((root / 'queue.json').read_text(encoding='utf-8'))), now,
                     {b: timezone_for(b) for b in BRANDS})
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False, sort_keys=True) + '\n', encoding='utf-8')
    (folder / 'optimisation.json').write_text(json.dumps(dict(written=now.isoformat(timespec='seconds'), days=DAYS, brands=result), indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    (folder / 'OPTIMISATION.md').write_text(text(result, data['followers'], now), encoding='utf-8')
    print('Optimiser: ' + ', '.join(f"{b} {c} n={r['posts']} median {r['median']:g}" for b, cs in result.items() for c, r in cs.items()))


if __name__ == '__main__':
    main()
