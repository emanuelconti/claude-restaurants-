"""Rebuilds the Earth textures in getsowld-site/img.  Only needed to change them; the site already has them.
Sources (keep the credit in the page footer):
  day    NASA Visible Earth, Blue Marble (public domain), via github.com/vasturiano/three-globe example/img/earth-blue-marble.jpg
  night  Solar System Scope (CC BY 4.0), via github.com/mrdoob/three.js examples/textures/planets/earth_night_4096.jpg
  clouds Solar System Scope (CC BY 4.0), blue channel of earth_bump_roughness_clouds_4096.jpg, same folder
WebGL 1 needs power-of-two sizes (4096x2048, 2048x1024, 1024x512): never use other sizes."""
import os, urllib.request
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('TEX_OUT') or os.path.join(HERE, '..', 'getsowld-site', 'img')
CACHE = os.path.join(HERE, '.cache'); os.makedirs(CACHE, exist_ok=True)
SRC = {
    'day.jpg': 'https://raw.githubusercontent.com/vasturiano/three-globe/master/example/img/earth-blue-marble.jpg',
    'night.jpg': 'https://raw.githubusercontent.com/mrdoob/three.js/dev/examples/textures/planets/earth_night_4096.jpg',
    'clouds.jpg': 'https://raw.githubusercontent.com/mrdoob/three.js/dev/examples/textures/planets/earth_bump_roughness_clouds_4096.jpg',
}
for name, url in SRC.items():
    p = os.path.join(CACHE, name)
    if not os.path.exists(p): urllib.request.urlretrieve(url, p)
o = lambda f: os.path.join(OUT, f)
day = Image.open(os.path.join(CACHE, 'day.jpg')).convert('RGB')
day.save(o('earth-day-4k.webp'), quality=80, method=6)
day.resize((2048, 1024), Image.LANCZOS).save(o('earth-day-2k.webp'), quality=82, method=6)
n = np.asarray(Image.open(os.path.join(CACHE, 'night.jpg')).convert('RGB')).astype(np.float32)
lights = Image.fromarray(np.clip((n - np.array([9, 11, 26], dtype=np.float32)) * 1.15, 0, 255).astype(np.uint8))  # city lights only, no blue cast
lights.save(o('earth-night-4k.webp'), quality=74, method=6)
lights.resize((2048, 1024), Image.LANCZOS).save(o('earth-night-2k.webp'), quality=76, method=6)
clouds = Image.open(os.path.join(CACHE, 'clouds.jpg')).convert('RGB').split()[2]
c2 = clouds.resize((2048, 1024), Image.LANCZOS)
c2.save(o('earth-clouds-2k.webp'), quality=50, method=6)
Image.open(o('earth-clouds-2k.webp')).convert('L').resize((1024, 512), Image.LANCZOS).convert('RGB').save(o('earth-clouds-1k.webp'), quality=62, method=6)
for f in sorted(os.listdir(OUT)):
    if f.startswith('earth-') and ('-4k' in f or '-2k' in f or '-1k' in f): print(f, os.path.getsize(o(f)) // 1024, 'KB')
