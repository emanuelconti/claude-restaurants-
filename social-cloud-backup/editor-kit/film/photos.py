#!/usr/bin/env python3
"""Great photographs for the films without a voice (rule 0i): find one, look at it, fetch it, give it more sky above.

    $P editor-kit/film/photos.py ids  OUT.jpg ID ID ...                small copies of unsplash.com photographs by id, on one sheet
    $P editor-kit/film/photos.py get  name=ID ...                      the same, whole size, as clips/name.jpg (ids: editorial/real-footage/GREAT_PHOTOS.md)
    $P editor-kit/film/photos.py find OUT.jpg "words" "words" ...      24 photographs of NASA's library for each search, with their ids
    $P editor-kit/film/photos.py nasa name=ID ...                      a photograph of NASA by id, whole size, as clips/name.jpg
    $P editor-kit/film/photos.py sky  name=NEW:.4:.06[:.45] ...        more empty sky ABOVE a photograph, saved as clips/NEW.jpg, so that the
                                                                       words stand over nothing: how much (part of its height), the strip that
                                                                       is mirrored, how soon it fades. For smooth skies, haze and walls
    $P editor-kit/film/photos.py clouds name=NEW:.35[:x0-x1@y,...]     the same for a sky WITH CLOUDS: the sky itself mirrored, sharp where it
                                                                       touches the photograph and softer the higher it goes. How much must not
                                                                       be more than the free sky. x0-x1@y: columns where a spire or a tree stands
                                                                       against the sky from the height y down (flat tops: y below zero, @-.06)
    $P editor-kit/film/photos.py look OUT.jpg HEIGHT COLUMNS name ...  pictures of clips/ on one sheet, with their sizes

$FILM is the workspace, as for film.py. The photograph itself is never touched: `sky` only adds above it. If the subject touches the
upper edge its tip comes back mirrored as a dark stain: choose another picture, or leave it as it is.
"""
import io
import json
import os
import sys
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

Image.MAX_IMAGE_PIXELS = None
MOST = 4200                                                             # pixels on the long side: enough for a slow move on a phone's film


def clips():
    folder = Path(os.environ.get('FILM', '/tmp/film')) / 'clips'
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def fetch(url, seconds=60):
    return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'curl/8'}), timeout=seconds).read()


def picture(data):
    return Image.open(io.BytesIO(data)).convert('RGB')


def unsplash(photo, width, quality):
    return picture(fetch(f'https://images.unsplash.com/photo-{photo}?w={width}&q={quality}&fm=jpg'))


def nasa(photo):
    """The largest picture NASA keeps under this id."""
    files = [x['href'].replace('http://', 'https://') for x in json.loads(fetch('https://images-api.nasa.gov/asset/' + urllib.parse.quote(photo)))['collection']['items']]
    files = [f for f in files if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    best = next((f for f in files if '~orig' in f), None) or next((f for f in files if '~large' in f), files[0])
    return picture(fetch(urllib.parse.quote(best, safe=':/~')))


def save(im, name):
    if max(im.size) > MOST:
        im.thumbnail((MOST, MOST), Image.LANCZOS)
    im.save(clips() / f'{name}.jpg', quality=94, subsampling=0)
    return f'{name} {im.width}x{im.height}'


def tried(job, wanted):
    """Each on its own: one that is missing is named and the others arrive."""
    def one(x):
        try:
            return job(x)
        except Exception as error:                                      # noqa: BLE001
            return f'{x}: NOT FETCHED, {str(error)[:80]}'
    with ThreadPoolExecutor(6) as pool:
        return list(pool.map(one, wanted))


def sheet(out, tiles, columns, width, height):
    """tiles: (words above it, picture)."""
    o = Image.new('RGB', (columns * width, height * -(-len(tiles) // columns)), 'black')
    d = ImageDraw.Draw(o)
    for k, (words, im) in enumerate(tiles):
        x, y = width * (k % columns), height * (k // columns)
        im.thumbnail((width - 6, height - 20))
        o.paste(im, (x, y + 15))
        d.text((x + 2, y + 2), words, fill='yellow')
    o.save(out, quality=87)
    return f'{out} {o.width}x{o.height}'


def sky(im, more, strip, fade=.45, seed=7):
    """More empty sky above `im`: its own upper strip, mirrored, more and more blurred towards the top, with a little grain."""
    w, h = im.size
    extra, band = int(more * h), max(8, int(strip * h))
    src = np.asarray(im.convert('RGB'))
    k = np.arange(extra) % (2 * band)
    up = src[np.where(k < band, k, 2 * band - 1 - k)][::-1]             # the row that touches the photograph is its own first row
    whole = Image.fromarray(np.vstack([up, src[:band * 2]]))
    small = whole.resize((max(1, w // 8), max(1, whole.height // 8)), Image.BILINEAR).filter(ImageFilter.GaussianBlur(w / 8 / 40))
    soft = np.asarray(small.resize(whole.size, Image.BICUBIC))[:extra].astype(np.float32)
    far = np.clip(np.arange(extra)[::-1] / (extra * fade), 0, 1)[:, None, None] ** .8
    out = up.astype(np.float32) * (1 - far) + (soft + np.random.default_rng(seed).normal(0, 2.2, (extra, w, 1))) * far
    return Image.fromarray(np.vstack([out.clip(0, 255).astype(np.uint8), src]))


def clouds(im, more, things=()):
    """More sky above a sky with clouds. `things`: (x0, x1, y) = what stands against the sky, a cone with no width at the height y of the
    photograph and its whole width .12 lower: filled from both sides before the sky is mirrored, or it comes back upside down."""
    w, h = im.size
    n = int(more * h)
    s = np.asarray(im.crop((0, 0, w, n))).astype(np.float32).copy()
    for a, b, at in things:
        x0, x1 = a * w, b * w
        c = (x0 + x1) / 2
        for r in range(n):
            half = int((x1 - x0) / 2 * min(1, max(0, (r / h - at) / .12)))
            m = 2 * half
            if m < 2:
                continue
            l, q = int(c) - half, int(c) + half
            left, right = s[r][max(0, l - m):l][::-1], s[r][q:min(w, q + m)][::-1]
            left = right if len(left) < 40 else left
            right = left if len(right) < 40 else right
            left, right = (np.concatenate([v, v[::-1]] * (m // (2 * len(v)) + 1))[:m] for v in (left, right))
            t = np.linspace(0, 1, m)[:, None]
            t = t * t * (3 - 2 * t)
            s[r][l:q] = left * (1 - t) + right * t
    base = Image.fromarray(s.clip(0, 255).astype(np.uint8)).transpose(Image.FLIP_TOP_BOTTOM)
    soft = [0, 8, 24, 60, 120]
    layers = np.stack([np.asarray(base if r == 0 else base.filter(ImageFilter.GaussianBlur(r * w / 4200))).astype(np.float32) for r in soft])
    y = np.arange(n)
    k = (n - 1 - y) / max(1, n - 1) * (len(soft) - 1)
    i = np.minimum(k.astype(int), len(soft) - 2)
    f = (k - i)[:, None, None]
    top = layers[i, y] * (1 - f) + layers[i + 1, y] * f + np.random.default_rng(5).normal(0, 1.6, (n, w, 1))
    return Image.fromarray(np.vstack([top.clip(0, 255).astype(np.uint8), np.asarray(im)]))


def main(what, *rest):
    if what == 'ids':
        got = [x for x in tried(lambda i: (i, unsplash(i, 420, 70)), rest[1:])]
        print(*[x for x in got if isinstance(x, str)], sheet(rest[0], [x for x in got if not isinstance(x, str)], 8, 230, 250), sep='\n')
    elif what in ('get', 'nasa'):
        job = (lambda i: unsplash(i, MOST, 90)) if what == 'get' else nasa
        print(*tried(lambda a: save(job(a.split('=', 1)[1]), a.split('=', 1)[0]), rest), sep='\n')
    elif what == 'find':
        tiles = []
        for q in rest[1:]:
            print('##', q)
            for i in json.loads(fetch('https://images-api.nasa.gov/search?media_type=image&page_size=24&q=' + urllib.parse.quote(q), 20))['collection']['items'][:24]:
                thumb = next((x['href'] for x in i.get('links', []) if 'thumb' in x['href']), None)
                if thumb:
                    tiles.append((i['data'][0]['nasa_id'], thumb.replace('http://', 'https://')))
                    print('  ', i['data'][0]['nasa_id'], '|', i['data'][0].get('title', '')[:70])
        got = tried(lambda x: (x[0][:34], picture(fetch(urllib.parse.quote(x[1], safe=':/~'), 20))), tiles)
        print(sheet(rest[0], [x for x in got if not isinstance(x, str)], 8, 230, 200))
    elif what == 'sky':
        for a in rest:
            name, how = a.split('=', 1)
            new, more, strip, *fade = how.split(':')
            print(save(sky(Image.open(clips() / f'{name}.jpg'), float(more), float(strip), *map(float, fade)), new))
    elif what == 'clouds':
        for a in rest:
            name, how = a.split('=', 1)
            new, more, *there = how.split(':')
            things = [(*map(float, x.partition('@')[0].split('-')), float(x.partition('@')[2] or 0)) for x in there[0].split(',')] if there else []
            print(save(clouds(Image.open(clips() / f'{name}.jpg').convert('RGB'), float(more), things), new))
    elif what == 'look':
        out, height, columns = rest[0], int(rest[1]), int(rest[2])
        tiles = [(f'{n} {i.width}x{i.height}', i.convert('RGB')) for n in rest[3:] for i in [Image.open(clips() / f'{n}.jpg')]]
        print(sheet(out, tiles, columns, height, height + 20))
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
