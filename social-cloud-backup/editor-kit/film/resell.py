"""resell.py ID ...: gives a queued SocialPerks film the last seconds that sell (plan.ending: our own page while the gift opens, "Your best clients invite a friend", then "You only
pay after a new client has come and paid you." and the finger on the link) and the caption that goes with them, without touching the story or the music (owner, 31 December 2026).
    FILM=... python3 editor-kit/film/resell.py look ID ...        what would change: the second of the cut, the kind of place, the caption with its number of words
    FILM=... python3 editor-kit/film/resell.py do "what was looked at (40+ letters)" ID ...
The first part of the film is copied as it is (it is cut where the old ending begins, on a key frame); a post that is already out is refused.
    ... resell.py thread "what was looked at (40+ letters)" ID ...        # says the last lines of the story again (w/thread.json: {id: ["last line"]}, or the last two, three ...) so that the
    ... resell.py turns ID ...                                            # product follows from the story; `turns` renders only those lines (r/turn-NAME, ten seconds each): look, then `thread`

Good Message Studio (the hoodie, 2.65 seconds, then its real page in the shop): the film is rendered again, because it gets longer.
    ... resell.py plan gms-2027-01-02-7 gms-2027-01-02-6=reviewed-dec05-4 ...      # =KEY: another hoodie, when the old one is not on sale. Writes r/NAME.json, puts it in w/rq.txt
    ... resell.py look gms-...                                                     # the caption
    ... resell.py do "what was looked at (40+ letters)" gms-...                    # after the render (tools.py lane) and a look at it"""
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OURS = HERE / 'ours'
sys.path[:0] = [str(HERE), str(HERE.parent), str(ROOT / 'videokit3d'), str(ROOT)]
import captions
import plan

WORK = Path(os.environ['FILM']) / 'ends'
GOES = ('site-', 'gift-', 'bio', 'offer-')
sha = lambda f: hashlib.sha256(Path(f).read_bytes()).hexdigest()


def run(*a, **k):
    return subprocess.run([str(x) for x in a], check=True, capture_output=True, **k).stdout


def parameters(film):
    """The two headers a player needs to read the pictures: a cut without encoding again is right only when they are the same in both parts."""
    raw = run('ffmpeg', '-v', 'error', '-i', film, '-map', '0:v', '-c', 'copy', '-bsf:v', 'h264_mp4toannexb', '-frames:v', '1', '-f', 'h264', '-')
    return [n for n in re.split(b'\x00\x00\x00\x01|\x00\x00\x01', raw)[1:] if n[0] & 31 in (7, 8)][:2]


def tail(kind, frames, turn=None):
    """offer-KIND.mp4 (3.4 s) and bioPay.mp4, exactly so many frames, encoded with the settings of clipreel.py; turn = (film, frames): the last lines said again, before them."""
    WORK.mkdir(parents=True, exist_ok=True)
    out = WORK / (f'end-{kind}-{frames}.mp4' if not turn else f'end-{kind}-{Path(turn[0]).parent.name}.mp4')
    if not turn and out.exists() and out.stat().st_mtime > max((OURS / f'offer-{kind}.mp4').stat().st_mtime, (OURS / 'bioPay.mp4').stat().st_mtime):
        return out
    same = 'setpts=PTS-STARTPTS,fps=30,scale=1080:1920,format=yuv420p'
    raw = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', str(OURS / f'offer-{kind}.mp4'), '-i', str(OURS / 'bioPay.mp4'), *(['-i', str(turn[0])] if turn else []), '-filter_complex',
                            f'[0:v]trim=0:3.4,{same}[a];[1:v]{same}[b];' + (f'[2:v]trim=end_frame={turn[1]},{same}[t];[t][a][b]concat=n=3' if turn else '[a][b]concat=n=2')
                            + ':v=1:a=0,format=yuv420p[v]', '-map', '[v]', '-frames:v', str(frames), '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'], stdout=subprocess.PIPE)
    run('ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', '1080x1920', '-r', '30', '-i', '-', '-r', '30', '-c:v', 'libx264', '-preset', 'medium', '-crf', '21',
        '-maxrate', '7M', '-bufsize', '14M', '-pix_fmt', 'yuv420p', out, stdin=raw.stdout)
    assert raw.wait() == 0
    return out


def swap(film, at, kind, out, turn=None, end=None):
    """film with its pictures changed from second `at` to the end; the sound stays the very same."""
    info = json.loads(run('ffprobe', '-v', 'error', '-select_streams', 'v', '-count_packets', '-show_entries', 'stream=nb_read_packets', '-of', 'json', film))
    total, first = int(info['streams'][0]['nb_read_packets']), round(at * 30)
    keys = [float(x.strip(',\n ')) for x in run('ffprobe', '-v', 'error', '-select_streams', 'v', '-skip_frame', 'nokey', '-show_entries', 'frame=pts_time', '-of', 'csv=p=0', film).decode().split()]
    near = min(keys, key=lambda k: abs(k - at))
    assert abs(near - at) < .07, f'no key frame at {at}: {keys}'
    first = round(near * 30)
    end = tail(kind, total - first, (turn, round(end * 30) - first) if turn else None)
    assert parameters(film) == parameters(end), f'{film}: made with other settings, render it again'
    with tempfile.TemporaryDirectory(dir=WORK) as td:
        td = Path(td)
        # the key frame is closed (x264 starts a new group there): what comes before it in the file is what is seen before it
        run('ffmpeg', '-y', '-v', 'error', '-i', film, '-map', '0:v', '-c', 'copy', '-frames:v', first, '-video_track_timescale', '15360', td / 'a.mp4')
        (td / 'l.txt').write_text(f"file '{td / 'a.mp4'}'\nfile '{end}'\n")
        run('ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', td / 'l.txt', '-i', film, '-map', '0:v', '-map', '1:a', '-c', 'copy', '-video_track_timescale', '15360',
            '-movflags', '+faststart', out)
    got = json.loads(run('ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v', '-show_entries', 'stream=nb_read_frames', '-of', 'json', out))
    assert int(got['streams'][0]['nb_read_frames']) == total, (got, total)
    return near


def sold(body, kind, go=None, cuts=()):
    """The body of the caption with the new words: the story stays, the old request and the line about the photographs go (NASA keeps its credit)."""
    for old, new in cuts:
        assert old in body or new in body, f'{old!r} is not in this caption'        # the shorter words may be there already
        body = body if new in body else body.replace(old, new)
    parts = [p for p in body.split('\n\n') if 'trysocialperks.com' not in p]
    about = lambda p: re.match(r'(Photos|Film|Film and photos|Pictures|Photo): ', p)
    credit = [re.match(r'[^:]*: [^.]*NASA[^.]*\.', p)[0] for p in parts if about(p) and re.match(r'[^:]*: [^.]*NASA[^.]*\.', p)]
    return '\n\n'.join([*[p for p in parts if not about(p)], (go or captions.GO).replace('{OWN}', captions.OWN[kind]), *credit])


def found(item):
    """(plan file, plan, caption file, caption spec) of a queued film, by its title."""
    p, c = None, None
    for f in sorted((ROOT / 'editorial/real-footage').glob('*.json')):
        try:
            s = json.loads(f.read_text(encoding='utf-8'))
        except ValueError:
            continue
        if isinstance(s, dict) and s.get('title') == item['title'] and s.get('brand') == item['brand']:
            if f.name.endswith('.post.json'):
                c = f, s
            elif 'shots' in s:
                p = f, s
    if not p and item['title'] in NAMES:        # the title changed after the film was made: w/names.json {title: name of the plan}
        f = ROOT / 'editorial/real-footage' / f"{NAMES[item['title']]}.json"
        p = f, json.loads(f.read_text(encoding='utf-8'))
    return p, c


KINDS = {v: k for k, v in {**captions.FOR, 'x1': '#hairsalon', 'x2': '#gymowner', 'x3': '#pilatesstudio', 'x4': '#cocktailbar', 'x5': '#spa', 'x6': '#wellness', 'x7': '#boutiquehotel',
                           'x8': '#luxuryhotel', 'x9': '#hotel', 'y1': '#restaurant'}.items()}
ALSO = dict(x1='sa', x2='gy', x3='gy', x4='cb', x5='we', x6='we', x7='ho', x8='ho', x9='ho', y1='re')


def one(item, given=None, cuts=()):
    import europe_photo_item as E
    where = ROOT / item['folder']
    reel = where.with_name(item.get('reel_dir') or f"reel-{item['slot']}")
    meta = json.loads((reel / 'reel.json').read_text(encoding='utf-8'))
    p, c = found(item)
    shots = p[1]['shots'] if p else []
    old = next((x for x in shots if str(x.get('clip') or '').startswith(GOES)), None)
    at = float(old['at']) if old else None
    page = str(old['clip'])[5:7] if old and str(old['clip']).startswith('site-') else None
    tags = meta['caption'].rsplit('\n\n', 1)[-1].split()
    said = next((ALSO.get(KINDS[t], KINDS[t]) for t in tags if t in KINDS), None)
    kind = given or (plan.GIFT.get(page) if page else None) or (str(old['clip'])[6:8] if old and str(old['clip']).startswith('offer-') else None) or said
    if at is None:      # no plan at hand: the old ending is the last three shots
        keys = [float(x.strip(',\n ')) for x in run('ffprobe', '-v', 'error', '-select_streams', 'v', '-skip_frame', 'nokey', '-show_entries', 'frame=pts_time', '-of', 'csv=p=0', reel / 'reel.mp4').decode().split()]
        at = keys[-3]
    many = lambda t: len(t.rsplit('\n\n', 1)[0].split())
    for go in (captions.GO, captions.SHORT):
        if c:
            spec = dict(c[1], date=item['date'], slot=item['slot'])
            spec['body'] = sold(spec['body'], kind, go, cuts)
            text = E.caption(spec)
        else:
            head, last = meta['caption'].rsplit('\n\n', 1)
            title, body = head.split('\n\n', 1)
            source = [x for x in body.split('\n\n') if re.match('Sources?:', x)]
            text = '\n\n'.join([title, sold('\n\n'.join(x for x in body.split('\n\n') if x not in source), kind, go, cuts), *source, last])
            spec = None
        if many(text) <= 70:
            break
    return dict(reel=reel, where=where, meta=meta, plan=p, spec=(c[0], spec) if c else None, at=at, page=page, said=said, kind=kind, caption=text)


def gms(item, key=None, cuts=(), lines=()):
    """What a queued film of Good Message Studio becomes: its plan with the shop's page at the end, its caption file with the link of the very hoodie."""
    import gms_photo_item as G
    book = json.loads((OURS / 'hoodies/hoodies.json').read_text(encoding='utf-8'))
    f = next((ROOT / 'editorial').glob(f"gms-photo-items-*/{item['id']}.json"))
    spec = json.loads(f.read_text(encoding='utf-8'))
    old = spec['cta_card']
    key = key or old
    assert key in book and not book[key].get('off'), f"{item['id']}: {key} {book.get(key, {}).get('off', 'has no photograph in ours/hoodies')}"
    name = NAMES.get(item['title'])
    plans = {}
    for g in (ROOT / 'editorial/real-footage').glob('gms-*.json'):
        s = json.loads(g.read_text(encoding='utf-8'))
        if isinstance(s, dict) and 'shots' in s and not g.name.endswith('.post.json'):
            plans[g.stem] = s
    name = name or next((n for n, s in plans.items() if s.get('title') == item['title']), None)
    assert name, f"{item['id']}: no plan with the title {item['title']!r}: write its name in w/names.json"
    s = plans[name]
    at = next(i for i, x in enumerate(s['shots']) if str(x.get('photo') or '').startswith(('hoodie-', 'card-')))
    end = round(float(s['shots'][at]['at']) + .05, 2)
    s['texts'] = [t for t in s['texts'] if t['at'] < end - .3]
    assert lines, f'{name}: w/thread.json has no words for the hoodie: [..., the last lines of the story if they change, the sentence over the hoodie]'
    for t, x in zip(s['texts'][1 - len(lines):] if lines[1:] else (), lines):
        t['text'] = x
    s['shots'] = s['shots'][:at] + json.loads(json.dumps(plan.shop_ending(end, key, book[key]['x'])))
    look = {k: v for k, v in (s['texts'][-1] if s['texts'] else s['hook']).items() if k in ('y', 'size')}
    s['texts'].append(dict(look, **json.loads(json.dumps(plan.worn(end, lines[-1], book[key].get('words', 'deep'))))))
    s['seconds'] = round(end + plan.WORN + 3.45, 2)
    body = spec['body']
    for a, b in cuts:
        assert a in body, f'{a!r} is not in this caption'
        body = body.replace(a, b)
    parts = [p for p in body.split('\n\n') if not p.startswith('On the back:')]
    parts = [re.sub(r'^Photos: Unsplash\. ', '', p) for p in parts]
    parts = [p for p in parts if ' https://goodmessagestudio.com' not in p]          # the line that sells, if it is there already
    parts.insert(1, captions.buy(book[key]['message'], book[key]['page']))
    spec.update(body='\n\n'.join(parts), close=captions.TWO, cards=[key if c == old else c for c in spec['cards']], cta_card=key)
    tags = [t for t in spec['tags'].split() if t.lower() not in ('#singapore', '#australia', '#newzealand', '#hongkong', '#malaysia')]
    spec['tags'] = ' '.join([*tags[:3], captions.BUYS[book[key]['message']]])          # ours, the message, the story, who buys it; G.caption adds the market (owner, 31 December)
    return dict(name=name, plan=s, file=f, spec=spec, key=key, caption=G.caption(spec))


NAMES = json.loads((Path(os.environ['FILM']) / 'w/names.json').read_text(encoding='utf-8')) if (Path(os.environ['FILM']) / 'w/names.json').exists() else {}

THREAD = json.loads((Path(os.environ['FILM']) / 'w/thread.json').read_text(encoding='utf-8')) if (Path(os.environ['FILM']) / 'w/thread.json').exists() else {}


def main_gms(argv):
    """plan, look or do for Good Message Studio."""
    import gms_photo_item as G
    import media_checks as M
    here = Path(os.environ['FILM'])
    given = dict(a.split('=') for a in argv if a.startswith('gms-') and '=' in a)
    ids = [a.split('=')[0] for a in argv if a.startswith('gms-')]
    cuts = json.loads(Path(os.environ['CUTS']).read_text(encoding='utf-8')) if os.environ.get('CUTS') else {}
    queue = ROOT / 'queue.json'
    raw = queue.read_text(encoding='utf-8')
    items = json.loads(raw)
    out = {k.split(':')[0] for k in json.loads(Path(os.environ.get('STATE', ROOT / 'state.json')).read_text(encoding='utf-8'))}
    for i in ids:
        item = next(x for x in items if x['id'] == i)
        if i in out:
            print(i, 'is already out: left as it is')
            continue
        w = gms(item, given.get(i), cuts.get(i, ()), THREAD.get(i, ()))
        words = G.words(w['caption'].rsplit('\n\n', 1)[0])
        print(f"{i} {w['name']} {w['key']} {w['plan']['seconds']} s, {words} words{'  TOO LONG' if words > 70 else ''}")
        if argv[0] == 'look':
            print('   ' + w['caption'].replace('\n\n', '\n   ') + '\n')
        if argv[0] == 'plan':
            there = here / 'clips' / f"hoodie-{w['key']}.jpg"
            if not there.exists():
                there.symlink_to(OURS / 'hoodies' / f"{w['key']}.jpg")
            (here / 'r' / f"{w['name']}.json").write_text(json.dumps(w['plan'], indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
            (here / 'r' / f"{w['name']}.key").write_text(w['key'])
        if argv[0] == 'do':
            qa = argv[1]
            assert len(qa) >= 40 and words <= 70, 'say what you looked at (40 characters at least), and shorten the caption'
            new = here / 'r' / w['name']
            made = json.loads((here / 'r' / f"{w['name']}.json").read_text(encoding='utf-8'))
            assert made['shots'][-1]['clip'] == f"shop-{w['key']}.mp4", 'this film was made with another hoodie'
            info = M.check_video(new / 'reel.mp4', new_reel=True, voiced=True)
            assert abs(info['seconds'] - w['plan']['seconds']) < .15, (info['seconds'], w['plan']['seconds'])
            bad = [p for p in G.problems(w['spec'], folder_must_be_free=False, companion=True) if 'slot' not in p] if hasattr(G, 'problems') else []
            assert not bad, bad
            where = ROOT / item['folder']
            reel = where.with_name(item.get('reel_dir') or f"reel-{item['slot']}")
            for n in ('reel.mp4', 'cover.jpg'):
                (reel / n).write_bytes((new / n).read_bytes())
            meta = json.loads((reel / 'reel.json').read_text(encoding='utf-8'))
            meta.update(caption=w['caption'], seconds=round(info['seconds'], 2))
            meta['footage'] = [x for x in meta.get('footage', []) if 'goodmessagestudio.com' not in x] + ['The real page of this hoodie on goodmessagestudio.com, filmed on 31 December 2026']
            (reel / 'reel.json').write_text(json.dumps(meta, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
            path = where / 'carousel.json'
            card = json.loads(path.read_text(encoding='utf-8'))
            card['caption'] = w['caption']
            if w['key'] != card['cards'][-1]:                # another hoodie: the link on Facebook and the two days of rest go by the companion's cards
                was, url = card['cards'][-1], G.cards()[w['key']]['url']
                old_url = G.cards()[was]['url'].split('#')[0].split('?')[0]
                change = lambda u: url if isinstance(u, str) and u.split('#')[0].split('?')[0] == old_url else u
                card.update(cards=[w['key'] if c == was else c for c in card['cards']], photos=[change(u) for u in card['photos']], photo_sources=[change(u) for u in card['photo_sources']])
            path.write_text(json.dumps(card, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
            w['file'].write_text(json.dumps(w['spec'], indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
            (ROOT / 'editorial/real-footage' / f"{w['name']}.json").write_text(json.dumps(made, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
            item['sha256'] = {n: sha(where / n) for n in item['sha256']}
            item['reel_sha256'] = {n: sha(reel / n) for n in item['reel_sha256']}
            item['reel_qa'] = f"{qa} {info['seconds']:.1f} s 1080x1920 30 fps, mean {info['mean_db']} dB, peak {info['peak_db']} dB."
            queue.write_text(json.dumps(items, indent=2, ensure_ascii=False) + ('\n' if raw.endswith('\n') else ''), encoding='utf-8')
            print('   done')


def turn_of(w, words):
    """Where the last lines begin, and the small plan that says them again on the same photographs."""
    s = w['plan'][1]
    texts = s['texts']
    assert 0 < len(words) <= len(texts), (len(words), len(texts))
    first = texts[-len(words)]['at']
    start = max(float(x['at']) for x in s['shots'] if x['at'] <= first + .02)
    name = 'turn-' + w['plan'][0].stem
    small = {k: v for k, v in s.items() if k not in ('texts', 'shots', 'hook', 'seconds', 'title', 'cover')}
    said = [dict(t, text=x, at=round(max(0, t['at'] - start), 2), to=round(t['to'] - start, 2)) for t, x in zip(texts[-len(words):], words)]
    small.update(title=s['title'], hook={k: v for k, v in said[0].items() if k != 'at'}, texts=said[1:], seconds=round(w['at'] - start, 3), cover=.8,
                 shots=[dict(x, at=round(max(0, x['at'] - start), 3)) for x in s['shots'] if start - .01 <= x['at'] < w['at'] - .1])
    return name, start, small


def main(argv):
    given = dict(a.split('=') for a in argv if re.fullmatch(r'sp-[\d-]+=\w\w', a))
    ids = [a.split('=')[0] for a in argv if re.match(r'sp-\d{4}-', a)]
    cuts = json.loads(Path(os.environ['CUTS']).read_text(encoding='utf-8')) if os.environ.get('CUTS') else {}     # {id: [[words of the story, shorter words], ...]}
    queue = ROOT / 'queue.json'
    raw = queue.read_text(encoding='utf-8')
    items = json.loads(raw)
    state = json.loads(Path(os.environ.get('STATE', ROOT / 'state.json')).read_text(encoding='utf-8'))
    out = {k.split(':')[0] for k in state}
    for i in ids:
        item = next(x for x in items if x['id'] == i)
        if i in out:
            print(i, 'is already out: left as it is')
            continue
        w = one(item, given.get(i), cuts.get(i, ()))
        words = len(w['caption'].rsplit('\n\n', 1)[0].split())
        again = json.loads((Path(os.environ['FILM']) / 'w/thread.json').read_text(encoding='utf-8')).get(i) if argv[0] in ('thread', 'turns') else None
        if argv[0] in ('thread', 'turns'):
            assert again and w['plan'], f'{i}: no words in w/thread.json, or no plan'
            name, start, small = turn_of(w, again)
        if argv[0] == 'turns':
            (Path(os.environ['FILM']) / 'r' / f'{name}.json').write_text(json.dumps(small, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
            print(name, w['kind'], ' / '.join(again).replace('|', ' ').replace('*', ''))
            continue
        print(f"{i} cut at {w['at']} page {w['page']} caption {w['said']} -> {w['kind']}, {words} words{'' if w['plan'] else ', NO PLAN'}{'' if w['spec'] else ', NO CAPTION FILE'}{'  TOO LONG' if words > 70 else ''}")
        if argv[0] == 'look':
            print('   ' + w['caption'].replace('\n\n', '\n   ') + '\n')
            continue
        qa = argv[1]
        assert len(qa) >= 40, 'say what you looked at (40 characters at least)'
        assert words <= 70, 'shorten the caption first'
        new = WORK / f'{i}.mp4'
        if again:
            made = Path(os.environ['FILM']) / 'r' / name / 'reel.mp4'
            assert json.loads(made.parent.with_suffix('.json').read_text(encoding='utf-8')) == json.loads(json.dumps(small)) and made.stat().st_mtime > made.parent.with_suffix('.json').stat().st_mtime, f'{name}: render these words first'
            swap(w['reel'] / 'reel.mp4', start, w['kind'], new, made, w['at'])
            at = w['at']
            for t, x in zip(w['plan'][1]['texts'][-len(again):], again):
                t['text'] = x
        else:
            at = swap(w['reel'] / 'reel.mp4', w['at'], w['kind'], new)
        import media_checks as M
        info = M.check_video(new, new_reel=True, voiced=True)
        os.replace(new, w['reel'] / 'reel.mp4')
        w['meta']['caption'] = w['caption']
        w['meta']['footage'] = [x for x in w['meta'].get('footage', []) if 'Our own page' not in x] + ['Our own page at work, filmed on our site']
        (w['reel'] / 'reel.json').write_text(json.dumps(w['meta'], indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
        path = w['where'] / 'carousel.json'
        card = json.loads(path.read_text(encoding='utf-8'))
        card['caption'] = w['caption']
        path.write_text(json.dumps(card, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
        item['sha256'] = {n: sha(w['where'] / n) for n in item['sha256']}
        item['reel_sha256'] = {n: sha(w['reel'] / n) for n in item['reel_sha256']}
        item['reel_qa'] = f"{qa} {info['seconds']:.1f} s 1080x1920 30 fps, mean {info['mean_db']} dB, peak {info['peak_db']} dB."
        if w['plan']:
            f, s = w['plan']
            s['shots'] = [x for x in s['shots'] if not str(x.get('clip') or '').startswith(GOES)] + [
                plan.shot(x) if hasattr(plan, 'shot') else x for x in plan.ending(at, {v: k for k, v in plan.GIFT.items()}[w['kind']])]
            f.write_text(json.dumps(s, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
        if w['spec']:
            f, s = w['spec']
            f.write_text(json.dumps(s, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
        queue.write_text(json.dumps(items, indent=2, ensure_ascii=False) + ('\n' if raw.endswith('\n') else ''), encoding='utf-8')
        print('   done')


if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] not in ('look', 'do', 'plan', 'turns', 'thread'):
        sys.exit(__doc__)
    (main_gms if any(a.startswith('gms-') for a in sys.argv) else main)(sys.argv[1:])
