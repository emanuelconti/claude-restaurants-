"""Read-only exclusion checks shared by validation, publication and coverage."""
import importlib.util
import json
import re
from functools import lru_cache
from pathlib import Path

PRODUCTS = ('you-matter-hoodie', 'you-are-enough-hoodie',
            'you matter hoodie', 'you are enough hoodie',
            'its-okay-to-have-low-moments-hoodie', "it's okay to have low moments hoodie")


class EditorialReviewRequired(RuntimeError):
    """A human/content stop, never evidence of a platform restriction."""


def editorial_hold_issues(root, items):
    """Explicit item review stops; never platform restrictions or hash approvals.

    Keep old assets/receipts intact while an owner brief changes. Rehashing an
    item cannot clear its stop: an editor must review the replacement first.
    """
    items = list(items)
    path = Path(root) / 'editorial_holds.json'
    if not items or not path.exists():
        return []
    try:
        registry = json.loads(path.read_text())
        assert registry['version'] == 1 and isinstance(registry['holds'], dict)
        issues = []
        for item in items:
            hold = registry['holds'].get(item['id'])
            if hold is None:
                continue
            assert hold['brand'] == item['brand'] and hold['date'] == item['date']
            assert isinstance(hold['reason'], str) and hold['reason'].strip()
            issues.append(item['id'] + ': ' + hold['reason'])
        return issues
    except (ValueError, KeyError, TypeError, AssertionError, OSError):
        return ['Editorial hold registry invalid; operator review required']


@lru_cache(maxsize=4)
def excluded_images(root):
    source = Path(root) / 'publishers/gms/carousels.py'
    spec = importlib.util.spec_from_file_location('gms_review_catalog', source)
    catalog = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(catalog)
    images = tuple(getattr(catalog, 'GMS_EXCLUDED_IMAGES', ()))
    if not images:
        raise ValueError('GMS excluded-image registry missing; editorial review required')
    return images


def gms_review_issues(root, items, banned_images=None):
    root = Path(root)
    items = [x for x in items if x['brand'] == 'gms' and x['date'] >= '2026-12-05']
    if not items:
        return []
    banned = excluded_images(root) if banned_images is None else banned_images
    issues = []
    for item in items:
        folders = {root / item['folder']}
        if item.get('kind') == 'reel':
            folders.add(root / 'queue/gms' / item['date'] / item.get('reel_dir', 'reel'))
        for folder in sorted(folders):
            if not folder.resolve().is_relative_to((root / 'queue').resolve()):
                raise ValueError('Metadata folder escapes the reviewed queue')
            files = sorted(folder.rglob('*.json'))
            if not files:
                issues.append(item['id'] + ': missing media provenance metadata')
            for path in files:
                text = path.read_text().lower().replace('\u2019', "'")
                if any(p in text for p in PRODUCTS) or any(p in text for p in banned):
                    issues.append(item['id'] + ': excluded product reference in ' + str(path.relative_to(root)))
    return issues


# Owner, 16 December 2026: "nessuno deve fare uscire caroselli cosi brutti". A carousel is photo-led like the
# 8-10 December ones (queue/sin/2026-12-08): a real photo is the main element of the slides. Text-only slides
# (a flat background with words) are allowed at most twice per carousel (e.g. the last call-to-action slide).
PHOTO_LED_FROM = '2026-12-16'
MAX_TEXT_ONLY_SLIDES = 2
# Hold of 19 December 2026: the carousel that travels with a Reel is a carousel too. From the 20 December items on,
# Reel companions are checked like every other carousel (16-19 December companions are published and left alone).
REEL_COMPANIONS_FROM = '2026-12-20'


def slide_is_text_only(path):
    """True when two colours cover most of the slide: a flat background with type, no photo."""
    from PIL import Image
    with Image.open(path) as im:
        q = im.convert('RGB').resize((54, 68)).quantize(colors=256, method=Image.Quantize.MEDIANCUT)
        hist = sorted(q.histogram(), reverse=True)
    return (hist[0] + hist[1]) / sum(hist) >= 0.6


def text_only_carousel_issues(root, items, since=PHOTO_LED_FROM):
    held = {i.split(':', 1)[0] for i in editorial_hold_issues(root, items)}
    issues = []
    for item in items:
        if item['date'] < since or item['id'] in held:
            continue
        if item.get('kind') == 'reel' and item['date'] < max(since, REEL_COMPANIONS_FROM):
            continue
        folder = Path(root) / item['folder']
        slides = sorted(folder.glob('slide-*.jpg'))
        flat = [p.name for p in slides if slide_is_text_only(p)]
        if len(flat) > MAX_TEXT_ONLY_SLIDES:
            issues.append(f"{item['id']}: {len(flat)} of {len(slides)} slides are text-only; carousels must be photo-led (owner 16 December)")
    return issues


# Owner, 21 December 2026: "facili e comprensibili da chiunque, non troppe parole, provocativi, che acchiappino like".
# From 22 December every new item of every brand is short enough to read in a scroll: a hook title of at most
# 9 words, slide points of at most 10 words, a caption of at most 70 words before the hashtags.
SHORT_FROM = '2026-12-22'
MAX_TITLE_WORDS = 9
MAX_POINT_WORDS = 10
MAX_CAPTION_WORDS = 70


def _words(text):
    return len([w for w in str(text or '').split() if not w.startswith('#')])


def wordy_issues(root, items, since=SHORT_FROM):
    import json
    issues = []
    for item in items:
        if item['date'] < since:
            continue
        folder = Path(root) / item['folder']
        meta_path = folder / 'carousel.json'
        if not meta_path.exists():
            continue
        meta = json.loads(meta_path.read_text(encoding='utf-8'))
        title = meta.get('title') or item.get('title', '')
        if _words(title) > MAX_TITLE_WORDS:
            issues.append(f"{item['id']}: title has {_words(title)} words (max {MAX_TITLE_WORDS}, owner 21 December: short hooks)")
        for k, p in enumerate(meta.get('points') or [], 1):
            text = p[0] if isinstance(p, (list, tuple)) else (p.get('title') if isinstance(p, dict) else p)
            if _words(text) > MAX_POINT_WORDS:
                issues.append(f"{item['id']}: point {k} has {_words(text)} words (max {MAX_POINT_WORDS})")
        cap = (meta.get('caption') or '').strip()
        body = cap.rsplit('\n\n', 1)[0] if cap.rsplit('\n\n', 1)[-1].lstrip().startswith('#') else cap
        if _words(body) > MAX_CAPTION_WORDS:
            issues.append(f"{item['id']}: caption has {_words(body)} words before the hashtags (max {MAX_CAPTION_WORDS})")
    return issues


# Owner, 24 December 2026: "i caroselli devono avere senso, risolvere un problema o proporre cose tipo 5 cose che...,
# 8 segnali...". A carousel that only makes a joke, or whose slides say nothing, is refused before it is queued.
# Reels keep their own style. Posts queued before the rule are listed in useful_baseline.json: they still go out if
# nobody replaces them, so the number of posts a day never drops; a replaced post (new title) has to pass.
USEFUL_FROM = '2026-12-25'
MIN_POINTS, MIN_POINT_TEXT, MAX_WHY_WORDS = 3, 5, 14
SPELLED = {w: n for n, ws in {3: 'three tres tre', 4: 'four cuatro quattro', 5: 'five cinco cinque', 6: 'six seis sei',
                              7: 'seven siete sette', 8: 'eight ocho otto'}.items() for w in ws.split()}


def point_text(point):
    """All the words of one point: a string, [heading, why] or [heading, line, closing line]."""
    parts = point if isinstance(point, (list, tuple)) else [point]
    return ' '.join(' '.join(x) if isinstance(x, (list, tuple)) else str(x) for x in parts if x).replace('|', ' ')


def promised(title):
    """The number a title promises when it opens with it: "5 señales de..." gives 5."""
    first = str(title or '').strip('¿¡"\'“‘« ').split(' ')[0].lower()
    return int(first) if first.isdigit() and 2 <= int(first) <= 10 else SPELLED.get(first)


def useful_problems(meta):
    """What stops a carousel from being worth a swipe. meta: title, points, gives, model."""
    points = meta.get('points') or []
    issues = []
    if len(points) < MIN_POINTS:
        issues.append(f'{len(points)} points: a carousel gives at least {MIN_POINTS} things (better 5 to 8); a joke or a single line is a Reel')
    for k, point in enumerate(points, 1):
        if _words(point_text(point)) < MIN_POINT_TEXT:
            issues.append(f'point {k} says nothing ({point_text(point)!r}): the thing, then why or how, in at least {MIN_POINT_TEXT} words')
        if isinstance(point, (list, tuple)) and len(point) == 2 and _words(point[1]) > MAX_WHY_WORDS:
            issues.append(f'point {k}: the why has {_words(point[1])} words, at most {MAX_WHY_WORDS}')
    n = promised(meta.get('title'))
    if n and points and n != len(points):
        issues.append(f'the title promises {n}, the post has {len(points)}')
    if _words(meta.get('gives')) < 5:
        issues.append('"gives" is missing: one sentence, the problem it solves or what the reader can do after it')
    if len(str(meta.get('model') or '').strip()) < 15:
        issues.append('"model" is missing: the post with real numbers whose structure this one follows (our own title and count, or a public link)')
    return issues


def useful_baseline(root):
    path = Path(root) / 'useful_baseline.json'
    return json.loads(path.read_text(encoding='utf-8'))['queued_before_the_rule'] if path.exists() else {}


def useful_issues(root, items, since=USEFUL_FROM):
    old, issues = useful_baseline(root), []
    for item in items:
        if item['date'] < since or item.get('kind') == 'reel' or old.get(item['id']) == item.get('title'):
            continue
        path = Path(root) / item['folder'] / 'carousel.json'
        if path.exists():
            issues += [f"{item['id']}: {x}" for x in useful_problems(json.loads(path.read_text(encoding='utf-8')))]
    return issues


# Owner, 25 December 2026: the terms of SocialPerks are being rewritten. A post written now may go out before or after the change,
# so it states none of them: the idea and trysocialperks.com, no price or percentage of ours, no free trial. Whoever publishes
# the new site rewrites section 6 of AUTOMATION_RULES.md and this pattern together.
OFFER = re.compile(r"(?:we take|we keep|nos quedamos|nos llevamos|nuestro)\W+(?:\w+\W+){0,3}?(?:\d+|ten|diez) ?(?:%|percent|por ciento)"
                   r"|(?:\d+|ten|diez) ?(?:%|percent|por ciento) (?:of|del?) (?:[\w'’]+ ){0,3}?(?:gifts?|regalos?|ventas|sales)"
                   r"|(?:€ ?(?:49|290)|(?<![\d.,])(?:49|290) ?(?:€|euros?))(?!\w)"
                   r"|\btry (?:it|us|socialperks) (?:for )?free|\bfree trial|\bprueba gratis|\bpru[eé]ba(?:lo|la|nos)? gratis|\bse prueba gratis|\bprobar(?:lo|la)? (?:es )?gratis|\bgratis: trysocialperks"
                   r"|\b(?:sin tarjeta|no card)\b", re.I)


def offer_words(text):
    """The words of a SocialPerks text that state our terms, or an empty string."""
    found = OFFER.search(' '.join(str(text).replace('|', ' ').split()))
    return found.group(0) if found else ''


def still_to_replace(root, items, today):
    """The old-style carousels that are still queued and not out yet, nearest day first."""
    state = Path(root) / 'state.json'
    out = {str(k).split(':')[0] for k in json.loads(state.read_text(encoding='utf-8'))} if state.exists() else set()
    old = useful_baseline(root)
    return sorted((x['date'], x['brand'], x['slot'], x['title']) for x in items
                  if old.get(x['id']) == x['title'] and x['date'] >= today and x.get('kind') != 'reel' and x['id'] not in out)


if __name__ == '__main__':
    # python3 content_review.py todo [sp|sin|gms]: what to replace first, so no slot is wasted on an empty post
    import datetime as dt
    import sys
    here, brand = Path(__file__).resolve().parent, sys.argv[2] if len(sys.argv) > 2 else None
    rows = [r for r in still_to_replace(here, json.loads((here / 'queue.json').read_text(encoding='utf-8')), dt.date.today().isoformat())
            if brand in (None, r[1])]
    print('\n'.join(f'{b}-{d}-{s}  {t}' for d, b, s, t in rows) or 'nothing left to replace')
