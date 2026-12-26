"""Encodes what brand.js rendered into getsowld-site.

    python3 getsowld-src/brand.py /tmp/brand

Writes:
  img/og-logo.jpg       link preview, 1200x630 (og:image and twitter:image point here)
  img/og-globe.jpg, og-cities.jpg, og-earth.jpg, og.jpg      the same image, for anyone who still has an old address
  img/apple-touch-icon.png, img/icon-96.png, icon-192.png, icon-512.png        full-bleed icons (Google takes 48 px and its multiples)
  img/favicon-32.png, favicon.ico (16, 32, 48), img/mark.svg   browser tab icons

The link preview has a new file name so that WhatsApp, LinkedIn and the others fetch it again.
If you change it later, give it a new name again and update og:image in orig.html.
"""
import os
import shutil
import sys

from PIL import Image

src = sys.argv[1] if len(sys.argv) > 1 else '/tmp/brand'
site = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'getsowld-site')
img = os.path.join(site, 'img')

og = Image.open(os.path.join(src, 'og.png')).convert('RGB').resize((1200, 630), Image.LANCZOS)
og.save(os.path.join(img, 'og-logo.jpg'), quality=88, optimize=True, progressive=True, subsampling='4:2:0')
for old in ('og-globe.jpg', 'og-cities.jpg', 'og-earth.jpg', 'og.jpg'):
    shutil.copyfile(os.path.join(img, 'og-logo.jpg'), os.path.join(img, old))

full = Image.open(os.path.join(src, 'icon-full.png')).convert('RGB')
full.resize((180, 180), Image.LANCZOS).save(os.path.join(img, 'apple-touch-icon.png'), optimize=True)
for n in (96, 192, 512):
    full.resize((n, n), Image.LANCZOS).save(os.path.join(img, 'icon-%d.png' % n), optimize=True)

round_ = Image.open(os.path.join(src, 'icon-round.png')).convert('RGBa')
small = lambda n: round_.resize((n, n), Image.LANCZOS).convert('RGBA')
small(32).save(os.path.join(img, 'favicon-32.png'), optimize=True)
small(48).save(os.path.join(site, 'favicon.ico'), sizes=[(16, 16), (32, 32), (48, 48)])
shutil.copyfile(os.path.join(src, 'mark.svg'), os.path.join(img, 'mark.svg'))

for f in ('img/og-logo.jpg', 'img/apple-touch-icon.png', 'img/icon-96.png', 'img/icon-192.png', 'img/icon-512.png', 'img/favicon-32.png', 'favicon.ico', 'img/mark.svg'):
    print(f, os.path.getsize(os.path.join(site, f)), 'bytes')
