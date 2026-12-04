"""Read-only exclusion checks shared by validation, publication and coverage."""
import importlib.util
from functools import lru_cache
from pathlib import Path

PRODUCTS = ('you-matter-hoodie', 'you-are-enough-hoodie',
            'you matter hoodie', 'you are enough hoodie',
            'its-okay-to-have-low-moments-hoodie', "it's okay to have low moments hoodie")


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
