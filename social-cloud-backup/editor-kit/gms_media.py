"""GMS media for one day: the per-slot Short (tiktok.mp4) for all eight carousels.
    pyenv/bin/python spgen/gms_media.py 2026-12-06      (run from $SCR)"""
import importlib.util, json, os, sys
from pathlib import Path
SCR = Path(__file__).resolve().parent.parent
D = sys.argv[1]
sys.path.insert(0, str(SCR / 'social/social-cloud-backup/publishers/gms')); sys.argv = ['x']
spec = importlib.util.spec_from_file_location('cr', SCR / 'spgen/carousel_reel_gms.py')
cr = importlib.util.module_from_spec(spec); spec.loader.exec_module(cr)
for slot in range(1, 9):
    f = SCR / f'social/social-cloud-backup/queue/gms/{D}/carousel-{slot}'
    dst = cr.build(str(f), json.load(open(f / 'carousel.json'))['slides'])
    os.replace(dst, f / 'tiktok.mp4'); os.remove(f / 'music.wav'); print(slot, 'short ok')
