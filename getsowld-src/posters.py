"""Encodes the rendered posters for the site and refreshes the inline preview.
Usage: python3 getsowld-src/posters.py /tmp/p1400.png /tmp/p860.png   then rebuild with build.py.
       python3 getsowld-src/posters.py --lqip-only /tmp/p860.png      (only the inline preview)"""
import base64, io, os, sys
from PIL import Image  # Pillow with AVIF support (Pillow 11.2+, or pillow-avif-plugin)
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, '..', 'getsowld-site', 'img')
LQIP_ONLY = sys.argv[1] == '--lqip-only'
big, small = (None, sys.argv[2]) if LQIP_ONLY else (sys.argv[1], sys.argv[2])
for size, path in (() if LQIP_ONLY else (('1400', big), ('860', small))):
    im = Image.open(path).convert('RGBA')
    assert im.size == (int(size), int(size)), (path, im.size)
    im.save(os.path.join(IMG, 'earth-%s.avif' % size), quality=55, speed=3)
    im.save(os.path.join(IMG, 'earth-%s.webp' % size), quality=76, alpha_quality=100, method=6)
    print(size, 'avif', os.path.getsize(os.path.join(IMG, 'earth-%s.avif' % size)), 'webp', os.path.getsize(os.path.join(IMG, 'earth-%s.webp' % size)))
# 32 px preview, inlined in the page so the Earth is there in the very first paint.
# Lossless on purpose: lossy WebP halves the colour resolution, and at this size that
# gives the blurred Earth a purple cast and washed-out land. About 2.3 KB.
t = Image.open(small).convert('RGBA').resize((32, 32), Image.LANCZOS)
b = io.BytesIO(); t.save(b, 'WEBP', lossless=True, quality=100, method=6)
open(os.path.join(HERE, 'parts', 'lqip.txt'), 'w').write('data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode())
print('lqip', len(b.getvalue()), 'bytes')
