"""How a Reel is written: a plan in a few lines becomes the spec that videokit3d/clipreel.py renders.

    from plan import *
    reel('sp-lastone', 'sp', title='“Last one!” It was not the last one.', hook='“Last one!”',
         say=[L('Last one!', at=.15, pause=.3, show=False),            the hook is already written big: show=False
              L('It was not the last one.', ['It was not|the last one.'], pause=.25), ...],
         shots=[S(0, 52109, 3.9, .44, .42, 1.0, 1.06, dur=1.3), S('say:2-0.05', 52105, 2.6, .58, .42), ...],
         voice=ANDREW, rate='+8%', hook_y=.68, seed=94)

Times: 0 is the first frame; 'say:3' is when the third sentence starts, 'say:3-0.05' a moment before, 'say:3+1.2' later.
x and y are the centre of the picture, 0 to 1 (read them with "film.py marks"); a zoom of 1 is the whole height.
"|" in a caption starts a new line. A sentence without captions is said and not written, and that is how most sentences are
since 26 December 2026 (AUTOMATION_RULES.md, section 0b): the hook, three key words or numbers, the last line, nothing else.
"""
import json
import os
import re
from pathlib import Path

AVA = 'en-US-AvaMultilingualNeural'        # Good Message Studio, rate +8% to +17%
ANDREW = 'en-US-AndrewMultilingualNeural'  # SocialPerks +6% to +8%, Sowld +4% to +5%
MADE = []                                  # names written by this run


def workspace():
    return Path(os.environ.get('FILM', '/tmp/film'))


def L(text, caps=None, pause=.1, **k):
    """One sentence of the voice and the captions it shows. show=False: said, not written. y=.45 moves its captions."""
    line = dict(text=text, pause=pause, **k)
    if caps:
        line['caps'] = caps
    return line


def V(at, clip, start, x=.5, y=.5, z0=1.0, z1=1.06, dur=2.0, x1=None, y1=None, speed=1, grade=None, **k):
    """A shot of a clip cut with "film.py cut" (its name): from second `start`, the camera goes from (x, y, z0) to (x1, y1, z1) in `dur`."""
    shot = dict(at=at, clip=f'{clip}.mp4', path=[[0, x, y, z0], [dur, x if x1 is None else x1, y if y1 is None else y1, z1]], **k)
    shot['from'] = start
    if speed != 1:
        shot['speed'] = speed
    if grade:
        shot['grade'] = grade
    return shot


def S(at, number, start, x=.5, y=.5, z0=1.0, z1=1.06, grade='bright', **k):
    """The same for a Mixkit clip, by its number."""
    return V(at, f'm{number}', start, x, y, z0, z1, grade=grade, **k)


def W(at, clip, start, path, grade=None, **k):
    """A shot whose camera makes several moves: path=[[second, x, y, zoom], ...]. `clip` is a name or a Mixkit number."""
    shot = dict(at=at, clip=f'm{clip}.mp4' if isinstance(clip, int) else f'{clip}.mp4', path=path, **k)
    shot['from'] = start
    if grade:
        shot['grade'] = grade
    return shot


# SocialPerks, since 29 December 2026: the last two shots of every Reel are our own product at work (ours/, filmed on the site)
ASK = 'When are you empty? Write it here. You get the plan.'
# since 30 December 2026 (AUTOMATION_RULES.md, 0h): "citarlo, che vada in bio e inizino a usarlo". The last two sentences of every Reel are END, their shots bio(n)
END = [dict(text='Write your empty hour on SocialPerks. You get the plan.', pause=.45), dict(text='Link in bio.', pause=.9)]


def gift(at, kind, start=1.45, speed=1.5):
    """The friend's phone while our invitation opens: the ribbon with the place's name, the box, the gift inside, the hours it is good for.
    kind: cb cocktail bar, gy gym, ho hotel, re restaurant, sa salon, sh shop, ta tattoo studio, we spa. The finger taps at 1.43, the card is up at 5."""
    return V(at, f'gift-{kind}', start, z0=1, z1=1, speed=speed)


def site(n, kind, start=.8, speed=1.4):
    """Our page at work while sentence number n (ASK) is said: somebody writes when their place is empty and the plan comes.
    kind: cb cocktail bar, gy gym, ho hotel, hs hair salon, re restaurant, sp spa. The address is in sight from the first frame to the last."""
    return [V(f'say:{n}-0.05', f'site-{kind}', start, z0=1, z1=1, speed=speed)]


def bio(n, kind):
    """The three steps while END is said (its first sentence is number n): the empty hour is written on our page, the plan comes, a finger
    touches the link in our bio. kind: like site(). The finger is drawkit/scenes/bio.js, clip bioTap (4 seconds)."""
    return [V(f'say:{n}-0.05', f'site-{kind}', 1.0, z0=1, z1=1, speed=.95), V(f'say:{n}+2.2', f'site-{kind}', 5.85, z0=1, z1=1),
            V(f'say:{n + 1}-0.1', 'bioTap', 0, z0=1, z1=1)]


def N(noise, at, gain=1, **k):
    """A noise of a drawn scene, by its name in drawkit/soundtrack.py: reel(..., noises=[N('boing', .66), N('ding', 'say:2+0.5', note=81)])."""
    return dict(s=noise, at=at, gain=gain, **k)


def P(at, photo, path, **k):
    """A still photo (in clips/), only where no footage exists: the two winners have none."""
    return dict(at=at, photo=f'{photo}.jpg', path=path, **k)


def two(at, above, below, grade='bright'):
    """Two pictures, one above the other. Each is (clip name or Mixkit number, second, [x, y, width, height] in pixels of the clip)."""
    def one(v):
        return {'clip': f'm{v[0]}.mp4' if isinstance(v[0], int) else f'{v[0]}.mp4', 'from': v[1], 'crop': v[2]}
    return dict(at=at, grade=grade, stack=[one(above), one(below)])


def reel(name, brand, title, hook, say, shots, voice=ANDREW, rate='+6%', hook_to='say:2-0.05', hook_y=.61, size=108,
         caps_y=.7, hold=.7, seed=1, gain=.36, texts=(), **k):
    """Writes r/<name>.json in the workspace. hook_y: at most .61 with three lines, .68 with two, .70 with one (or .13, at the top)."""
    say = [s if 'caps' in s or 'show' in s else dict(s, show=False) for s in say]
    written = sum(len(s.get('caps') or [1]) for s in say if s.get('show', True))
    if written > 3:
        print(f'{name}: {written} captions. The picture tells it (section 0b): keep the three words or numbers that cannot be filmed')
    spec = dict(brand=brand, title=title, voice=voice, rate=rate, hold=hold, caps_y=caps_y,
                hook=dict(text=hook, to=hook_to, y=hook_y, size=size), say=say, shots=shots,
                music=dict(brand=brand, seed=seed, gain=gain), **k)
    if texts:
        spec['texts'] = list(texts)
    out = workspace() / 'r' / f'{name}.json'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(spec, indent=1, ensure_ascii=False) + '\n')
    MADE.append(name)
    print(name, len(shots), 'shots,', sum(len(s['text'].split()) for s in say), 'words')
    return spec


def T(at, text, to=None, **k):
    """A line on the screen of a film without a voice: from second `at` until the next one (or `to`). *Heavy* words between asterisks, "|" a new line.
    style='ink': nearly black letters, for a picture that is white where they lie. style='deep': white letters on a darker shade, for
    machinery or scaffolding behind them."""
    return dict(at=at, text=text, **(dict(to=to) if to else {}), **k)


def film(name, brand, title, lines, shots, seconds, track=None, start=0, gain=.7, sound=(), y=.145, size=84, first=94, voice=None, duck=.55, rise=.02, fade=1.4, cover=None, hush=(), **k):
    """A film without a synthetic voice (AUTOMATION_RULES.md, 0i): real pictures, their own sound, real music, one short line at a time.

    lines: [T(0, 'The most expensive|hotel *ever built.*'), T(2.6, ...), ...], the first one is the title of the cover. track: number of a piece of
    Mixkit's free music, from its second `start` (film/tools.py music finds and measures them). sound: [H('clip', from, to, at, gain)], what the clip
    really sounds like. voice='recording' only when real people are heard in it. hush: [[7.6, 9.4]], the music stops there and comes back."""
    if seconds < 13:
        print(f'{name}: {seconds} seconds. Never under 13 (owner, 31 December 2026): one more line, or the last picture longer')
    lines = [dict(x) for x in lines]
    for x, nxt in zip(lines, lines[1:] + [dict(at=seconds)]):
        x.setdefault('to', nxt['at'] if nxt['at'] == seconds else round(nxt['at'] - .04, 2))
        words = len(x['text'].replace('|', ' ').split())
        if words / (x['to'] - x['at']) > 3.4:
            print(f"{name}: too fast to read, {words} words in {x['to'] - x['at']:.1f} s: {x['text']}")
    total = sum(len(x['text'].replace('|', ' ').split()) for x in lines)
    if total > 48:
        print(f'{name}: {total} words. Keep 25 to 45: the picture tells it')
    look = lambda x, z: dict(style=x.pop('style', 'clean'), y=x.pop('y', y), size=x.pop('size', z), **x)  # noqa: E731
    spec = dict(brand=brand, title=title, voice=voice, seconds=seconds, hook={k: v for k, v in look(lines[0], first).items() if k != 'at'}, texts=[look(x, size) for x in lines[1:]],
                shots=shots, **k)
    if not .12 <= spec['hook'].get('y', y) <= .76:
        print(f"{name}: the first line stands at {spec['hook']['y']}: between .12 and .76, or the render refuses it (the grid of the profile cuts it)")
    if track:
        spec['music'] = dict(track=track, **{'from': start}, gain=gain, duck=duck, rise=rise, fade=fade)
        if hush:
            spec['music']['hush'] = [list(x) for x in hush]
    if sound:
        spec['sound'] = list(sound)
    if cover is not None:
        spec['cover'] = cover
    out = workspace() / 'r' / f'{name}.json'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(spec, indent=1, ensure_ascii=False) + '\n')
    MADE.append(name)
    print(name, f'{seconds} s,', len(shots), 'shots,', total, 'words on the screen')
    return spec


def H(clip, start, stop, at=0, gain=1.0, fade=.25, rise=.05):
    """What is really heard in a clip cut with "film.py cut": its seconds start to stop, at second `at` of the film."""
    return dict(clip=f'{clip}.mp4', **{'from': start}, to=stop, at=at, gain=gain, fade=fade, rise=rise)


# ---------------------------------------------------------------- the three films of every day (EVERY_DAY.md)

def _together(name, lines, shots, edges, style):
    """One line and one moving frame for every stretch between two `edges`. A line is 'words', ('words', 'ink') or ('words', 'deep', .74), the last number being how low it stands
    when the thing itself is high in the picture; a frame is ('photo', (x, y, zoom), (x, y, zoom), ...) or a clip ready made with S(None, ...) or V(None, ...), which goes on the
    screen at its turn; [a frame, a frame] shares one line between two pictures."""
    if not len(lines) == len(shots) == len(edges) - 1:
        raise SystemExit(f'{name}: {len(lines)} lines, {len(shots)} pictures, {len(edges) - 1} places: they must be as many')
    said, seen = [], []
    for i, (one, shot) in enumerate(zip(lines, shots)):
        a, b = edges[i], edges[i + 1]
        words, look, *low = one if isinstance(one, tuple) else (one, style)
        said.append(T(round(a + (.05 if i else 0), 2), words, round(b - .1, 2), style=look, **(dict(y=low[0]) if low else {})))
        both = shot if isinstance(shot, list) else [shot]
        for j, frame in enumerate(both):
            start = a + (b - a) * j / len(both)
            at, long = round(start - (.05 if start else 0), 2), (b - a) / len(both) + .1
            if isinstance(frame, dict):
                seen.append(dict(frame, at=at))
            else:
                photo, *path = frame
                seen.append(P(at, photo, [[round(long * k / max(1, len(path) - 1), 2), *q] for k, q in enumerate(path)]))
    return said, seen


def _music(name, opens, on):
    """The second of the piece where the film starts, so that it opens at second `on` of the film."""
    if opens < on:
        raise SystemExit(f'{name}: this piece opens at {opens}, before the picture it belongs to ({on}): take another opening or another piece')
    return round(opens - on, 2)


# The gift of our own page that belongs to each kind of place (ours/offer-KIND.mp4): the kind is the one the fifth line speaks to
GIFT = dict(cb='cb', gy='gy', ho='ho', hs='sa', re='re', sp='we', sh='sh', ta='ta')


def ending(at, page):
    """The last 6.6 seconds of a SocialPerks film since 31 December 2026 (owner: the films must bring people who buy). "Your best clients invite a friend", said by our own page
    while the gift opens on the friend's phone; then "You only pay after a new client has come and paid you.", our profile and a finger on the link."""
    return [V(at, f'offer-{GIFT[page]}', 0, z0=1, z1=1), V(round(at + 3.4, 2), 'bioPay', 0, z0=1, z1=1)]


# Owner, 31 December 2026, evening: "molti sono fuori luogo, non devono essere mai fuori luogo". A SocialPerks film is made only with its moral written first:
# one sentence that says how the story is about a friend told or invited, a small gift that moves people, or an hour that is quiet. The fifth line says it to
# the owner, and the caption says it too (captions.sp_post).
MORAL_WORDS = ('friend', 'invit', 'gift', 'quiet', 'empty', 'tell', 'told', 'recommend', 'word of mouth', 'introduc', 'guest', 'regular', 'brought', 'bring')


def sp_film(name, title, lines, shots, page, track, opens, gain=.8, style='deep', cover=.8, longer=(), moral=None):
    """SocialPerks, 19.7 seconds: five lines on five moving photographs of a real place: four tell a thing hardly anybody knows, for everybody, never an advertisement; the fifth
    turns to the empty hour of who is watching; then our own page and what it costs (ending). page: the kind of place the fifth line speaks to: 'cb' a cocktail bar,
    're' a restaurant, 'ho' a hotel, 'hs' a hair salon, 'sp' a spa, 'gy' a Pilates studio, 'sh' a shop, 'ta' a tattoo studio; the caption asks the same question.
    `opens`: the second where the music opens; it falls on the first cut. longer={1: 3.0}."""
    if not moral or not any(w in moral.lower() for w in MORAL_WORDS):
        raise SystemExit(f'{name}: moral= is missing or says nothing about a friend told or invited, a gift or a quiet hour. Without it the story is off-topic '
                         '(AUTOMATION_RULES.md, 0k): choose another story, never a curiosity that only ends in "Own a bar?"')
    edges = [0]
    for i in range(len(lines)):
        edges.append(round(edges[-1] + dict(longer).get(i, 2.6 if i else 2.7), 2))
    said, seen = _together(name, lines, shots, edges, style)
    end = edges[-1]
    return film(name, 'sp', title, said, seen + ending(end, page), round(end + 6.6, 2), track=track, start=_music(name, opens, edges[1]), gain=gain, cover=cover)


SLOW = (0, 2.75, 5.5, 8.3, 11.1, 14.1)      # sin_film(..., edges=SLOW): 14.1 seconds, when three lines or more have nine words


def sin_film(name, title, lines, shots, track, opens, gain=.75, style='deep', cover=.8, edges=(0, 2.6, 5.2, 7.85, 10.4, 13.3), sound=(), voice=None):
    """Sowld, 13.3 seconds: "This X was built to ..." in five lines on five moving frames, the last one a question to who is watching. The music opens on the first cut.
    sound: what the machine really sounds like (H); voice='recording' when somebody is heard in it. First listen: tools.py hear says whether it is a narrator."""
    said, seen = _together(name, lines, shots, list(edges), style)
    said[-1]['to'] = edges[-1]
    return film(name, 'sin', title, said, seen, edges[-1], track=track, start=_music(name, opens, edges[1]), gain=gain, cover=cover, sound=sound, voice=voice)


def gms_film(name, title, lines, shots, hoodie, track, opens, link=None, gain=.9, style='deep', cover=.8, edges=(0, 2.6, 5.2, 7.85)):
    """Good Message Studio, 14 seconds: a true small story in three lines, for everybody, then the real photograph of the hoodie, 3.1 seconds, with `link` over it: the next sentence
    of the same story, that says what this hoodie has to do with it ("Wear your marks|*like the Moon does.*"; owner, 31 December 2026: "there is no connection with the part before"), then
    its real page in the shop, 3.5 seconds: price, colour, sizes, a finger that puts it in the cart, "Link in bio." (ours/shop-KEY.mp4, tools/filmshop.mjs and tools/shop.py).
    hoodie: a key of ours/hoodies/hoodies.json that is on sale (the same key goes in the caption). The music opens when the hoodie comes."""
    here = Path(__file__).resolve().parent / 'ours' / 'hoodies'
    book = json.loads((here / 'hoodies.json').read_text())
    if hoodie not in book or book[hoodie].get('off'):
        raise SystemExit(f'{name}: {book.get(hoodie, {}).get("off", f"no hoodie {hoodie}")}. There are: {", ".join(k for k in book if not book[k].get("off"))}')
    if not link:
        raise SystemExit(f'{name}: link= is missing: the sentence over the hoodie that goes on from the story')
    one, end = book[hoodie], edges[-1]
    there = workspace() / 'clips' / f'hoodie-{hoodie}.jpg'
    if not there.exists():
        there.parent.mkdir(parents=True, exist_ok=True)
        there.symlink_to(here / f'{hoodie}.jpg')
    said, seen = _together(name, lines, shots, list(edges), style)
    seen += shop_ending(end, hoodie, one['x'])
    said.append(worn(end, link, one.get('words', 'deep')))
    return film(name, 'gms', title, said, seen, round(end + WORN + 3.45, 2), track=track, start=_music(name, opens, end), gain=gain, cover=cover)


WORN = 3.1      # seconds of the hoodie's photograph, with the words that tie it to the story


def worn(at, link, style='deep'):
    """The sentence over the hoodie's photograph (hoodies.json: "words": "ink" for the two photographed on white)."""
    return T(round(at + .05, 2), link, to=round(at + WORN - .15, 2), style=style)


def shop_ending(at, hoodie, x):
    """The hoodie's photograph, then its page in the shop (owner, 31 December 2026: the films must bring people who buy)."""
    return [P(round(at - .05, 2), f'hoodie-{hoodie}', [[0, x, .5, 1.0], [WORN + .1, x, .5, 1.035]]), V(round(at + WORN - .05, 2), f'shop-{hoodie}', 0, z0=1, z1=1)]


def plan_of(name):
    """The spec of a film already made: the workspace's if it is there, else the one kept in the repository (editorial/real-footage/)."""
    kept = Path(__file__).resolve().parents[2] / 'editorial' / 'real-footage' / f"{name.split('-', 1)[1]}.json"
    mine = workspace() / 'r' / f'{name}.json'
    return json.loads((mine if mine.is_file() else kept).read_text())


def again(name, new, title, hook, lines, first, seed, drop=1, without=(), hook_y=.13, size=104, noises=(), **k):
    """The same film with another opening and another title, in an empty slot at least ten days after the first (AUTOMATION_RULES.md, 0h).

    name: the film already made. new: its new name. lines: the sentences that take the place of the first `drop` ones, the first is the new hook.
    first: the shots that take the place of theirs; they count the sentences as they are now ('say:2-0.05' is the second of `lines`).
    without: other sentences of the old film to leave out (numbers of the old film), because the new opening has already said them."""
    old = plan_of(name)
    gone, kept, number = set(range(1, drop + 1)) | set(without), [], {}
    for i, line in enumerate(old['say'], 1):
        if i not in gone:
            kept.append(line)
            number[i] = len(lines) + len(kept)

    def moved(at):
        """'say:4+1.2' of the old film with its new number; None when that sentence is no longer there (a plain 0.1 belongs to the old opening)."""
        m = re.fullmatch(r'say:(\d+)(.*)', str(at))
        return f'say:{number[int(m[1])]}{m[2]}' if m and int(m[1]) in number else None
    look = {x['clip']: x.get('grade') for x in old['shots'] if 'clip' in x}      # a clip of the old film keeps the light it had there
    first = [{k: v for k, v in dict(x, grade=look.get(x.get('clip'), x.get('grade'))).items() if v is not None} for x in first]
    shots = first + [dict(x, at=moved(x['at'])) for x in old['shots'] if moved(x['at'])]
    noise = list(noises) + [dict(x, at=moved(x['at'])) for x in old.get('noises', []) if moved(x['at'])]
    say = [dict(text=lines[0], at=.12, pause=.25, show=False)] + [L(x, pause=.28) if isinstance(x, str) else x for x in lines[1:]] + kept
    return reel(new, old['brand'], title, hook, say, shots, voice=old['voice'], rate=old['rate'], hook_y=hook_y, size=size, caps_y=old['caps_y'],
                hold=old['hold'], seed=seed, gain=old['music'].get('gain', .36), **dict(dict(noises=noise) if noise else {}, **k))
