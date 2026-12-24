"""Photo-led carousels for every brand (owner, 16 December 2026: "nessuno deve fare uscire caroselli cosi brutti").

The look of the carousels before 15 December (queue/sin/2026-12-08/carousel-1): a full-bleed photo cover with a big
white title, then one point per slide, the words on paper at the top and a real photo filling the rest, and a last
slide with the handle over a darkened photo. Every slide carries a photo, so content_review.text_only_carousel_issues
always passes.

    python3 photo_carousel.py spec.json out_folder

spec.json: {"brand": "sowld|sp|gms", "title": "...", "points": [[heading, line, punch] x5],
            "photos": [7 sources: Unsplash id "1544982560-63ad67a35c23" or an https URL or a local path],
            "cta": {"title": "...", "line": "...", "pill": "@handle"}, "caption": "...", "credits": "...",
            "layout": "classic" (default) | "punch" (one huge line over a full photo) | "native" (the words in white
            boxes on the plain photo, like a caption typed in the app; a point may be ["the thing", "why or how"], drawn numbered; "text_y" 0-1 or one per slide moves them; "box"
            white, black or bare changes the look from post to post; a "|" in the words starts a new line) |
            "bold" (few big words above the photo, no numbers) | "list" (the same, numbered) | "film" (the look of
            videokit3d/punchfilm.py: the words over the photo's own blurred colours, the whole photo as a card under
            them; best for GMS prints),
            "accent": ["words", "in colour"]   optional, for punch and film: the one or two words that carry the hook}
punch and film take 0 to 5 points: a post with no points is a hook and its answer, two slides (owner, 22 December).
"""
import hashlib
import itertools
import json
import math
import os
import sys
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
PUB = HERE.parent / 'publishers'
W, H = 1080, 1350
CACHE = Path(os.environ.get('PHOTO_CACHE', '/tmp/photo-carousel-cache'))

BRANDS = {
    'sowld': dict(label='SOWLD', paper=(246, 246, 250), ink=(16, 17, 26), muted=(96, 98, 112), accent=(88, 86, 233),
                  display=PUB / 'sin/fonts/InterTight-latin.ttf', body=PUB / 'sin/fonts/Inter-latin.ttf', serif=False,
                  mark=None, upper=True),
    'sp': dict(label='SOCIALPERKS', paper=(251, 250, 249), ink=(20, 20, 28), muted=(104, 100, 112), accent=(214, 31, 120),
               display=PUB / 'sp/fonts/InterTight-latin.ttf', body=PUB / 'sp/fonts/Inter-latin.ttf', serif=False,
               mark=Path('/home/user/socialperks/public/icons/icon-512.png'), upper=True),
    'gms': dict(label='GOOD MESSAGE STUDIO', paper=(250, 246, 240), ink=(32, 28, 26), muted=(92, 86, 80), accent=(206, 28, 98),
                display=PUB / 'gms/fonts/DMSerifDisplay-Regular.ttf', body=PUB / 'gms/fonts/Inter-latin.ttf', serif=True,
                mark=PUB / 'gms/assets/gms-mark.png', upper=False),
}

# The one or two words that carry the hook, in colour over a photo (owner, 22 December 2026).
ACCENT = {
    'sowld': dict(fill=(150, 156, 255), path=None), 'sp': dict(fill=(255, 104, 176), path=None),
    'gms': dict(fill=(255, 143, 184), path=PUB / 'gms/fonts/DMSerifDisplay-Italic.ttf'),
}

_f = {}


def font(path, size, weight=None):
    k = (str(path), size, weight)
    if k not in _f:
        f = ImageFont.truetype(str(path), size)
        if weight:
            try:
                f.set_variation_by_axes([weight])
            except Exception:
                pass
        _f[k] = f
    return _f[k]


def photo(src):
    """A source may end in "#crop=x0,y0,x1,y1" (fractions of the photo) to leave out an edge, such as a car badge
    or a rounded supplier frame; the source itself stays the shop's URL, so provenance checks still read it."""
    src, _, frag = src.partition('#')
    CACHE.mkdir(parents=True, exist_ok=True)
    if os.path.exists(src):
        im = Image.open(src).convert('RGB')
    else:
        url = src if src.startswith('http') else f'https://images.unsplash.com/photo-{src}?w=1600&q=85&fit=max'
        p = CACHE / (hashlib.sha1(url.encode()).hexdigest()[:16] + '.jpg')
        if not p.exists():
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            p.write_bytes(urllib.request.urlopen(req, timeout=60).read())
        im = Image.open(p).convert('RGB')
    if frag.startswith('crop='):
        x0, y0, x1, y1 = (float(v) for v in frag[5:].split(','))
        assert 0 <= x0 < x1 <= 1 and 0 <= y0 < y1 <= 1, 'crop fractions must lie inside the photo'
        im = im.crop((round(x0 * im.width), round(y0 * im.height), round(x1 * im.width), round(y1 * im.height)))
    return im


def cover(img, w, h, fy=0.45):
    r = max(w / img.width, h / img.height)
    im = img.resize((math.ceil(img.width * r), math.ceil(img.height * r)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = int(min(max(fy * im.height - h / 2, 0), im.height - h))
    return im.crop((x, y, x + w, y + h))


def wrap(text, f, max_w):
    words, lines, cur = text.split(), [], ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if f.getlength(t) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def fit(text, path, smax, smin, max_w, max_lines, weight=None):
    for s in range(smax, smin - 1, -2):
        f = font(path, s, weight)
        ls = wrap(text, f, max_w)
        if len(ls) <= max_lines:
            return f, ls
    f = font(path, smin, weight)
    return f, wrap(text, f, max_w)


def centred(d, lines, f, y, fill, lead=1.12):
    for ln in lines:
        d.text(((W - f.getlength(ln)) / 2, y), ln, font=f, fill=fill)
        y += f.size * lead
    return y


def _key(word):
    return ''.join(c for c in word.lower() if c.isalnum())


def rich(d, brand, text, accent, path, smax, smin, max_w, max_lines, weight, fill, top=None, bottom=None, lead=1.06):
    """Centred lines with the accent words in the brand's colour (GMS also in its italic). Returns (y0, y1).
    The type shrinks until it fits, and until no single short word is left alone on the last line."""
    marks = {_key(w) for a in (accent or []) for w in a.split()}
    a = ACCENT[brand]
    for size in range(smax, smin - 1, -2):
        fonts = {False: font(path, size, weight), True: font(a['path'] or path, size, weight if not a['path'] else None)}
        space = fonts[False].getlength(' ')
        lines, cur, width = [], [], 0.0
        for w in text.split():
            acc = _key(w) in marks and bool(_key(w))
            ww = fonts[acc].getlength(w)
            if cur and width + space + ww > max_w:
                lines.append((cur, width))
                cur, width = [], 0.0
            width += (space if cur else 0) + ww
            cur.append((w, acc, ww))
        lines.append((cur, width))
        alone = len(lines) > 1 and len(lines[-1][0]) == 1 and lines[-1][1] < max_w * 0.3
        if len(lines) <= max_lines and max(x[1] for x in lines) <= max_w and not alone:
            break
    height = len(lines) * size * lead
    y = top if top is not None else bottom - height
    y0 = y
    for words_, width in lines:
        x = (W - width) / 2
        for w, acc, ww in words_:
            d.text((x, y), w, font=fonts[acc], fill=a['fill'] if acc else fill)
            x += ww + space
        y += size * lead
    return y0, y


def gradient(w, h, rgb, a0, a1):
    g = Image.new('L', (1, h))
    for y in range(h):
        g.putpixel((0, y), int(a0 + (a1 - a0) * (y / max(1, h - 1)) ** 1.4))
    layer = Image.new('RGBA', (w, h), rgb + (0,))
    layer.putalpha(g.resize((w, h)))
    return layer


def mark_row(img, b, y, light):
    d = ImageDraw.Draw(img)
    col = (255, 255, 255) if light else b['ink']
    f = font(b['body'], 26, 700)
    label = b['label']
    tw = f.getlength(label) + 6 * len(label)
    x = (W - tw) / 2
    d.line([(x - 120, y + 14), (x - 30, y + 14)], fill=col, width=2)
    d.line([(x + tw + 30, y + 14), (x + tw + 120, y + 14)], fill=col, width=2)
    for ch in label:
        d.text((x, y), ch, font=f, fill=col)
        x += f.getlength(ch) + 6


def logo(b, size):
    spare = PUB / 'sp/assets/mark.png'
    if b['label'] == 'SOCIALPERKS' and not Path(b['mark']).exists() and spare.exists():
        m = Image.new('RGBA', (size, size), (255, 255, 255, 255))   # the transparent mark on its white tile
        k = int(size * 0.74)
        m.alpha_composite(Image.open(spare).convert('RGBA').resize((k, k), Image.LANCZOS), ((size - k) // 2, (size - k) // 2))
    elif b['mark'] and Path(b['mark']).exists():
        m = Image.open(b['mark']).convert('RGBA').resize((size, size), Image.LANCZOS)
    else:
        m = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        d = ImageDraw.Draw(m)
        d.rounded_rectangle([0, 0, size - 1, size - 1], radius=size // 4, fill=b['accent'] + (255,))
        f = font(BRANDS['sowld']['display'], int(size * 0.68), 850)
        d.text(((size - f.getlength('S')) / 2, size * 0.08), 'S', font=f, fill=(255, 255, 255))
    mask = Image.new('L', (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, size - 1, size - 1], radius=size // 4, fill=255)
    out = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    out.paste(m, (0, 0), mask)
    return out


def missing_glyphs(text, path):
    """Characters of text that the font cannot draw: they would print as a "NO GLYPH" box.

    The brand fonts are latin subsets, so an arrow or an emoji typed into a slide is the risk. A missing character
    renders as the font's .notdef box, the same bitmap as a code point no font has."""
    f = font(path, 40)
    notdef = f.getmask('\U0010FFFD')
    box = (notdef.size, bytes(notdef))
    out = []
    for ch in dict.fromkeys(text):
        if ch.isspace():
            continue
        m = f.getmask(ch)
        if (m.size, bytes(m)) == box:
            out.append(ch)
    return ''.join(out)


def spoken(text):
    """The words without the "|" that only marks a new line."""
    return ' '.join(str(text).replace('|', ' ').split())


def glyph_issues(spec):
    """Every word the slides draw, checked against the font that draws it."""
    b = BRANDS[spec['brand']]
    texts = [(spec['title'], b['display']), (b['label'], b['body']), (SWIPE, b['body']),
             (spec['cta']['title'], b['display']), (spec['cta']['line'], b['body']), (spec['cta']['pill'], b['body'])]
    for pt in spec['points']:
        if spec.get('layout') in ('punch', 'native', 'film'):
            texts += [(pt, b['display'])] if isinstance(pt, str) else [(x, b['display']) for x in pt[:2]]
            continue
        heading, line, punch = pt
        texts += [(heading.upper() if b['upper'] else heading, b['display']), (line, b['body']), (punch, b['body'])]
    issues = []
    for text, path in texts:
        bad = missing_glyphs(text, path)
        if bad:
            issues.append(f'{Path(path).name} cannot draw {bad!r} in {text!r}')
    return issues


SWIPE = 'swipe'


def swipe_hint(d, b, y, fill):
    # The latin font subsets have no arrow glyph (a typed "\u2192" printed a NO GLYPH box until 20 December 2026),
    # so the arrow is drawn as lines.
    fs = font(b['body'], 26, 500)
    tw, gap, aw = fs.getlength(SWIPE), 16, 30
    x = (W - (tw + gap + aw)) / 2
    d.text((x, y), SWIPE, font=fs, fill=fill)
    top, bottom = fs.getbbox('x')[1], fs.getbbox('x')[3]
    cy = y + (top + bottom) / 2
    x0 = x + tw + gap
    x1 = x0 + aw
    d.line([(x0, cy), (x1 - 2, cy)], fill=fill, width=3)
    d.line([(x1 - 10, cy - 8), (x1, cy), (x1 - 10, cy + 8)], fill=fill, width=3, joint='curve')


def slide_cover(b, title, img, brand=None, accent=None):
    if b['serif']:
        # GMS: the hoodie print must stay readable, so the photo sits on top and the title on paper below it.
        s = Image.new('RGB', (W, H), b['paper'])
        ph = cover(img, W, 900, 0.4).convert('RGBA')
        ph.alpha_composite(gradient(W, 160, b['paper'], 0, 255), (0, 900 - 160))
        s.paste(ph.convert('RGB'), (0, 0))
        mark_row(s, b, 870, False)
        d = ImageDraw.Draw(s)
        f, ls = fit(title, b['display'], 88, 56, W - 160, 3, None)
        centred(d, ls, f, 930, b['ink'], 1.08)
        swipe_hint(d, b, H - 70, b['muted'])
        return s
    s = cover(img, W, H, 0.42).convert('RGBA')
    s.alpha_composite(gradient(W, 800, (8, 8, 14), 0, 240), (0, H - 800))
    d = ImageDraw.Draw(s)
    if accent:
        # Owner, 22 December 2026: the hook is the picture's headline: bigger, with the word that hurts in colour.
        s.alpha_composite(gradient(W, 900, (6, 6, 12), 0, 150), (0, H - 900))
        y, _ = rich(d, brand, title, accent, b['display'], 118, 70, W - 130, 4, 850, (255, 255, 255), bottom=H - 120, lead=1.04)
    else:
        f, ls = fit(title, b['display'], 92, 60, W - 150, 4, 800)
        y = H - 130 - len(ls) * f.size * 1.06
        centred(d, ls, f, y, (255, 255, 255), 1.06)
    mark_row(s, b, int(y - 70), True)
    swipe_hint(d, b, H - 70, (235, 235, 240))
    return s.convert('RGB')


def slide_point(b, n, heading, line, punch, img):
    s = Image.new('RGB', (W, H), b['paper'])
    top = 470
    ph = cover(img, W, H - top + 160, 0.5).convert('RGBA')
    ph.alpha_composite(gradient(W, 200, b['paper'], 255, 0), (0, 0))
    s.paste(ph.convert('RGB'), (0, top - 160))
    d = ImageDraw.Draw(s)
    lg = logo(b, 52)
    s.paste(lg, ((W - 52) // 2, 44), lg)
    d.line([((W - 52) / 2 - 110, 70), ((W - 52) / 2 - 24, 70)], fill=b['ink'], width=2)
    d.line([((W + 52) / 2 + 24, 70), ((W + 52) / 2 + 110, 70)], fill=b['ink'], width=2)
    head = f'{n}. ' + (heading.upper() if b['upper'] else heading)
    f, ls = fit(head, b['display'], 64 if b['serif'] else 56, 40, W - 160, 2, 800)
    y = centred(d, ls, f, 140, b['ink'], 1.08) + 10
    fb, lb = fit(line, b['body'], 38, 28, W - 180, 2, 450)
    y = centred(d, lb, fb, y, b['muted'], 1.25) + 8
    fp = font(b['body'], 36, 750)
    centred(d, [punch], fp, y, b['accent'])
    return s


def slide_point_bold(b, n, heading, line, punch, img, numbered):
    """Owner, 21 December 2026 ("poche parole... che acchiappino like"): the few words big enough to read in a
    second, no small print; the photo starts under the words and still fills most of the slide."""
    s = Image.new('RGB', (W, H), b['paper'])
    head = (f'{n}. ' if numbered else '') + (heading.upper() if b['upper'] else heading)
    f, ls = fit(head, b['display'], 96 if b['serif'] else 86, 60, W - 140, 3, 800)
    for size in range(f.size, 59, -2):  # no single short word alone on the last line ("us.")
        if len(ls) == 1 or len(ls[-1].split()) > 1:
            break
        f2 = font(b['display'], size, 800)
        ls2 = wrap(head, f2, W - 140)
        if len(ls2) <= 3 and (len(ls2) == 1 or len(ls2[-1].split()) > 1):
            f, ls = f2, ls2
            break
    fb, lb = fit(line, b['body'], 46, 34, W - 160, 2, 500)
    fp = font(b['body'], 46, 750)
    y0 = 130
    bottom = y0 + len(ls) * f.size * 1.06 + 12 + len(lb) * fb.size * 1.22 + 10 + fp.size * 1.15
    top = int(max(310, bottom - 70))
    ph = cover(img, W, H - top, 0.5).convert('RGBA')
    ph.alpha_composite(gradient(W, 200, b['paper'], 255, 0), (0, 0))
    s.paste(ph.convert('RGB'), (0, top))
    d = ImageDraw.Draw(s)
    lg = logo(b, 52)
    s.paste(lg, ((W - 52) // 2, 44), lg)
    d.line([((W - 52) / 2 - 110, 70), ((W - 52) / 2 - 24, 70)], fill=b['ink'], width=2)
    d.line([((W + 52) / 2 + 24, 70), ((W + 52) / 2 + 110, 70)], fill=b['ink'], width=2)
    y = centred(d, ls, f, y0, b['ink'], 1.06) + 12
    y = centred(d, lb, fb, y, b['muted'], 1.22) + 10
    centred(d, [punch], fp, y, b['accent'])
    return s


def slide_film(b, brand, text, accent, img, cover_slide=False):
    """Owner, 22 December 2026: the look of our films as a slide. The words sit on the photo's own colours, blurred and
    deepened; the whole photo, print included, is a card under them, so nothing covers the message on the hoodie."""
    small = cover(img, 108, 135, 0.5).filter(ImageFilter.GaussianBlur(7))
    hsv = small.convert('HSV')
    h_, s_, v_ = hsv.split()
    hsv = Image.merge('HSV', (h_, s_.point(lambda v: min(255, int(v * 1.55 + 8))), v_))
    bg = hsv.convert('RGB').resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(10)).convert('RGBA')
    light = sum(small.convert('L').histogram()[i] * i for i in range(256)) / (108 * 135 * 255)
    bg.alpha_composite(Image.new('RGBA', (W, H), (18, 12, 18, int(255 * min(0.60, 0.26 + 0.42 * light)))))
    bg.alpha_composite(gradient(W, 620, (14, 10, 16), 110, 0), (0, 0))
    d = ImageDraw.Draw(bg)
    _, y1 = rich(d, brand, text, accent, b['display'], 128 if not b['serif'] else 132, 72, W - 120, 3, 850 if not b['serif'] else None,
                 (255, 255, 255), top=74, lead=1.0 if b['serif'] else 1.04)
    top = int(y1 + 46)
    room = H - top - (92 if cover_slide else 60)
    r_ = min((W - 110) / img.width, room / img.height)
    pic = cover(img, W - 110, room, 0.5) if img.height * r_ < room * 0.82 or img.width * r_ < (W - 110) * 0.8 else \
        img.resize((round(img.width * r_), round(img.height * r_)), Image.LANCZOS)
    mask = Image.new('L', (pic.width * 2, pic.height * 2), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, mask.width - 1, mask.height - 1], radius=72, fill=255)
    mask = mask.resize(pic.size, Image.LANCZOS)
    x, y = (W - pic.width) // 2, top + (room - pic.height) // 2
    shadow = Image.new('L', (W, H), 0)
    shadow.paste(mask.point(lambda v: int(v * 0.6)), (x, y + 20))
    shade = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    shade.putalpha(shadow.filter(ImageFilter.GaussianBlur(26)))
    bg.alpha_composite(shade)
    bg.paste(pic, (x, y), mask)
    if cover_slide:
        swipe_hint(ImageDraw.Draw(bg), b, H - 62, (240, 236, 240))
    return bg.convert('RGB')


def slide_answer(b, brand, cta, accent, img):
    """The last slide of a punch or film post: the answer to the hook, big, over the same picture out of focus."""
    s = cover(img, W, H, 0.5).filter(ImageFilter.GaussianBlur(20)).convert('RGBA')
    s.alpha_composite(Image.new('RGBA', (W, H), (10, 8, 14, 150)))
    lg = logo(b, 118)
    s.alpha_composite(lg, ((W - 118) // 2, 250))
    d = ImageDraw.Draw(s)
    _, y = rich(d, brand, cta['title'], accent, b['display'], 124, 66, W - 130, 4, 850 if not b['serif'] else None, (255, 255, 255), top=430, lead=1.04)
    if cta.get('line'):
        fb, lb = fit(cta['line'], b['body'], 44, 32, W - 200, 2, 500)
        y = centred(d, lb, fb, y + 24, (236, 234, 240), 1.25)
    fp = font(b['body'], 38, 750)
    tw = fp.getlength(cta['pill'])
    y += 46
    d.rounded_rectangle([(W - tw) / 2 - 46, y, (W + tw) / 2 + 46, y + 84], radius=42, fill=b['accent'])
    d.text(((W - tw) / 2, y + 19), cta['pill'], font=fp, fill=(255, 255, 255))
    return s.convert('RGB')


def slide_cta(b, cta, img):
    s = cover(img, W, H, 0.5).filter(ImageFilter.GaussianBlur(14)).convert('RGBA')
    s.alpha_composite(Image.new('RGBA', (W, H), (8, 8, 14, 185)))
    lg = logo(b, 150)
    s.alpha_composite(lg, ((W - 150) // 2, 360))
    d = ImageDraw.Draw(s)
    f, ls = fit(cta['title'], b['display'], 76, 50, W - 180, 2, 800)
    y = centred(d, ls, f, 570, (255, 255, 255), 1.08) + 16
    fb, lb = fit(cta['line'], b['body'], 32, 26, W - 220, 3, 450)
    y = centred(d, lb, fb, y, (232, 232, 238), 1.3) + 40
    fp = font(b['body'], 36, 750)
    tw = fp.getlength(cta['pill'])
    d.rounded_rectangle([(W - tw) / 2 - 44, y, (W + tw) / 2 + 44, y + 78], radius=39, fill=b['accent'])
    d.text(((W - tw) / 2, y + 18), cta['pill'], font=fp, fill=(255, 255, 255))
    return s.convert('RGB')


# Owner, 21 December 2026: "facili e comprensibili da chiunque, non troppe parole, provocativi, che acchiappino like".
# Word ceilings every carousel must respect; the "punch" layout (one huge line over a full photo per slide) is the
# default for new carousels.
MAX_WORDS = dict(title=9, punch=10, heading=6, line=14, kicker=6)


def word_issues(spec):
    n = lambda t: len(spoken(t).split())
    issues = []
    if n(spec['title']) > MAX_WORDS['title']:
        issues.append(f"title has {n(spec['title'])} words, at most {MAX_WORDS['title']}")
    for i, pt in enumerate(spec['points'], 1):
        if spec.get('layout') in ('punch', 'native', 'film'):
            t = pt if isinstance(pt, str) else pt[0]
            if n(t) > MAX_WORDS['punch']:
                issues.append(f'slide {i + 1} has {n(t)} words, at most {MAX_WORDS["punch"]}')
            if spec.get('layout') == 'native' and not isinstance(pt, str) and n(pt[1]) > MAX_WORDS['line']:
                issues.append(f'slide {i + 1}: the why has {n(pt[1])} words, at most {MAX_WORDS["line"]}')
        else:
            h, l, k = pt
            for text, key in ((h, 'heading'), (l, 'line'), (k, 'kicker')):
                if n(text) > MAX_WORDS[key]:
                    issues.append(f'point {i} {key} has {n(text)} words, at most {MAX_WORDS[key]}')
    return issues


def slide_punch(b, text, img, n=None, total=None, brand=None, accent=None):
    """One huge line over a full photo: readable in one second, like the viral text-over-photo posts."""
    s = cover(img, W, H, 0.45).convert('RGBA')
    s.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 70)))
    s.alpha_composite(gradient(W, 900, (6, 6, 10), 0, 225), (0, H - 900))
    d = ImageDraw.Draw(s)
    if accent is not None:
        rich(d, brand, text, accent, b['display'], 118, 66, W - 130, 4, 850, (255, 255, 255), bottom=H - 130, lead=1.04)
    else:
        f, ls = fit(text, b['display'], 104, 66, W - 140, 4, 850)
        y = H - 170 - len(ls) * f.size * 1.04
        centred(d, ls, f, y, (255, 255, 255), 1.04)
    if n:
        fs = font(b['body'], 28, 700)
        label = f'{n}/{total}'
        d.text(((W - fs.getlength(label)) / 2, 60), label, font=fs, fill=(255, 255, 255))
    return s.convert('RGB')


LOOSE = set("a al con de del e el en la las lo los o por que se su tu un una y no the a an of to and or for in on at is my your il lo di da che e un".split())


def balanced(text, f, n, max_w):
    """The same number of lines, as even as possible, none ending on an article or a preposition."""
    words = text.split()
    if n <= 1 or len(words) <= n:
        return wrap(text, f, max_w)
    best = None
    for cut in itertools.combinations(range(1, len(words)), n - 1):
        ls = [' '.join(words[i:j]) for i, j in zip((0,) + cut, cut + (len(words),))]
        w = [f.getlength(x) for x in ls]
        if max(w) > max_w:
            continue
        loose = sum(x.split()[-1].lower().strip('«"\'') in LOOSE or x.split()[-1].isdigit() for x in ls[:-1])  # "45 km" stays whole
        ends = sum(x[-1] in '.,:;?!»' for x in ls[:-1])  # a line that ends where the sentence pauses reads best
        score = (max(w) - min(w)) / max_w + 0.5 * loose - 0.35 * ends
        if best is None or score < best[0]:
            best = (score, ls)
    return best[1] if best else wrap(text, f, max_w)


def text_boxes(img, lines, f, y, ink, paper, pad=(30, 14), radius=22):
    """Lines centred in their own boxes that touch each other, the look of a caption typed in the app."""
    d = ImageDraw.Draw(img, 'RGBA')
    asc, desc = f.getmetrics()
    h = asc + desc
    step = h + 2 * pad[1] - 10
    for k, ln in enumerate(lines):
        w = f.getlength(ln)
        x = (W - w) / 2
        d.rounded_rectangle([x - pad[0], y + k * step, x + w + pad[0], y + k * step + h + 2 * pad[1]], radius=radius, fill=paper)
    for k, ln in enumerate(lines):
        d.text(((W - f.getlength(ln)) / 2, y + k * step + pad[1]), ln, font=f, fill=ink)
    return y + len(lines) * step + 10


BOXES = {'white': ((14, 14, 18, 255), (255, 255, 255, 255)), 'black': ((255, 255, 255, 255), (12, 12, 16, 235)), 'bare': None}


def slide_native(b, text, img, y=0.14, note='', size=84, box='white', note_lines=2):
    """Owner, 22 December 2026: posts die because they look machine-made. The plain photo, no brand frame, the words
    in white boxes as a person would type them in the app; the handle small at the bottom."""
    s = cover(img, W, H, 0.45)
    size = size + 14 if box == 'bare' else size
    if '|' in text:  # the writer chose the lines
        ls = [x.strip() for x in text.split('|')]
        f = next(f for f in (font(b['display'], z, 750) for z in range(size, 40, -2)) if max(map(f.getlength, ls)) <= W - 190)
    else:
        f, ls = fit(text, b['display'], size, 58, W - 190, 4, 750)
        ls = balanced(text, f, len(ls), W - 190)
    asc, desc = f.getmetrics()
    tall = len(ls) * (asc + desc + 18) + 10
    if note:
        fn, ln = fit(note, b['display'], 52, 40, W - 220, note_lines, 700)
        ln = balanced(note, fn, len(ln), W - 220) if note_lines > 2 else ln
        tall += 24 + len(ln) * (sum(fn.getmetrics()) + 10) + 10
    top = min(max(int(y * H), 60), H - tall - 110)  # the words never reach the handle at the bottom
    if BOXES[box]:
        end = text_boxes(s, ls, f, top, *BOXES[box])
    else:  # white letters with a dark edge, no box
        d = ImageDraw.Draw(s)
        for k, row in enumerate(ls):
            d.text(((W - f.getlength(row)) / 2, top + 14 + k * (asc + desc + 6)), row, font=f, fill=(255, 255, 255), stroke_width=9, stroke_fill=(10, 10, 14))
        end = top + len(ls) * (asc + desc + 6) + 24
    if note:
        text_boxes(s, ln, fn, end + 14, (255, 255, 255, 255), b['accent'] + (255,), pad=(24, 10), radius=18)
    d = ImageDraw.Draw(s)
    fh = font(b['body'], 30, 650)
    tag = HANDLES[b['label']]
    x = (W - fh.getlength(tag)) / 2
    d.text((x + 1, H - 74), tag, font=fh, fill=(0, 0, 0))
    d.text((x, H - 76), tag, font=fh, fill=(255, 255, 255))
    return s


HANDLES = {'SOWLD': '@sowld_robotics', 'SOCIALPERKS': '@trysocialperks', 'GOOD MESSAGE STUDIO': '@goodmessage_studio'}


def render(spec, out):
    b = BRANDS[spec['brand']]
    issues = word_issues(spec) + glyph_issues(spec)
    if issues:
        raise ValueError('; '.join(issues))
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob('slide-*.jpg'):
        old.unlink()
    imgs = [photo(p) for p in spec['photos']]
    assert len(imgs) == len(spec['points']) + 2, 'one photo per slide: cover, each point, the last slide'
    layout = spec.get('layout', 'classic')
    assert layout in ('classic', 'punch', 'native', 'bold', 'list', 'film'), 'layout must be classic, punch, native, bold, list or film'
    accent, brand = spec.get('accent'), spec['brand']
    assert accent is None or (isinstance(accent, list) and all(isinstance(a, str) for a in accent)), 'accent is a list of words'
    if layout == 'film':
        slides = [slide_film(b, brand, spec['title'], accent or [], imgs[0], cover_slide=True)]
        slides += [slide_film(b, brand, pt if isinstance(pt, str) else pt[0], accent or [], imgs[i]) for i, pt in enumerate(spec['points'], 1)]
        slides.append(slide_answer(b, brand, spec['cta'], accent or [], imgs[-1]))
        return save(slides, spec, out, layout)
    if layout == 'native':
        ys = spec.get('text_y', 0.14)
        ys = ys if isinstance(ys, list) else [ys] * len(imgs)
        box = spec.get('box', 'white')
        slides = [slide_native(b, spec['title'], imgs[0], ys[0], size=92, box=box)]
        # Owner, 24 December 2026: a point that gives something is [the thing, why or how]: number and thing big, the why under it.
        slides += [slide_native(b, pt, imgs[i], ys[i], box=box) if isinstance(pt, str) else
                   slide_native(b, f'{i}. {pt[0]}', imgs[i], ys[i], pt[1], box=box, note_lines=3) for i, pt in enumerate(spec['points'], 1)]
        slides.append(slide_native(b, spec['cta']['title'], imgs[-1], ys[-1], spec['cta']['line'], box=box))
        return save(slides, spec, out, layout)
    slides = [slide_cover(b, spec['title'], imgs[0], brand, accent)]
    if layout == 'punch':
        k = len(spec['points'])
        numbered = spec.get('numbers', accent is None) and k > 1
        slides += [slide_punch(b, pt if isinstance(pt, str) else pt[0], imgs[i], i if numbered or accent is None else None, k, brand, accent)
                   for i, pt in enumerate(spec['points'], 1)]
        if accent is not None:
            slides.append(slide_answer(b, brand, spec['cta'], accent, imgs[-1]))
            return save(slides, spec, out, layout)
    elif layout in ('bold', 'list'):
        # GMS: the few words above the photo, so the hoodie's printed message stays clear of any overlay.
        slides += [slide_point_bold(b, i, *pt, imgs[i], layout == 'list') for i, pt in enumerate(spec['points'], 1)]
    else:
        slides += [slide_point(b, i, *pt, imgs[i]) for i, pt in enumerate(spec['points'], 1)]
    slides.append(slide_cta(b, spec['cta'], imgs[-1]))
    return save(slides, spec, out, layout)


def save(slides, spec, out, layout):
    names = []
    for i, s in enumerate(slides, 1):
        n = f'slide-{i:02d}.jpg'
        s.save(out / n, quality=90, optimize=True)
        names.append(n)
    meta = json.loads((out / 'carousel.json').read_text()) if (out / 'carousel.json').exists() else {}
    meta.update(title=spec['title'], slides=names, caption=spec['caption'], photo_sources=spec['photos'],
                photo_credits=spec.get('credits', ''), look=(layout + ' (owner 21 December 2026)') if layout != 'classic' else 'photo-led (owner 16 December 2026)')
    (out / 'carousel.json').write_text(json.dumps(meta, indent=2, ensure_ascii=False) + '\n')
    return names


if __name__ == '__main__':
    print(render(json.load(open(sys.argv[1])), sys.argv[2]))
