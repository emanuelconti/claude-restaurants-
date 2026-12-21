"""Read-only exclusion checks shared by validation, publication and coverage."""
import importlib.util
import json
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
