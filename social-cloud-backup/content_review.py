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
