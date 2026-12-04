"""Use the canonical renderer and current catalogue from the restored repository."""
import os
from pathlib import Path
import runpy

cache = Path(__file__).resolve().parent
candidates = (cache.parent / 'social' / 'social-cloud-backup', cache.parents[1])
for root in candidates:
    renderer = root / 'videokit3d' / 'reel3d.py'
    if renderer.is_file():
        os.environ.setdefault('VK3', str(cache))
        runpy.run_path(str(renderer), run_name='__main__')
        break
else:
    raise SystemExit('Canonical videokit3d renderer missing; restore the editor workspace first')
