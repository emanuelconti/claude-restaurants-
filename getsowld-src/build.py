import re, json, colorsys, math, sys, os, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blocks import match_end
B = os.path.dirname(os.path.abspath(__file__))
P = lambda f: open(os.path.join(B, 'parts', f), encoding='utf-8').read()
S = open(os.path.join(B, 'orig.html'), encoding='utf-8').read()
L = S.split('\n')
l44, l137 = L[43], L[136]

# ---------------------------------------------------------------- colour system: SocialPerks violet -> Pampero night / mist / signal
def remap_rgb(r, g, b, a):
    hh, ll, ss = colorsys.rgb_to_hls(r/255, g/255, b/255); hue = hh*360
    if ss > .35 and 95 <= hue <= 178:                         # neon greens -> muted sea
        R, G, Bl = colorsys.hls_to_rgb(160/360, ll, min(ss*.38, .3))
        return round(R*255), round(G*255), round(Bl*255)
    if ss <= .2 or not (216 <= hue <= 335): return None
    if ll <= .2:   nh, ns, nl = 216, min(ss, .35), ll          # violet blacks -> night
    elif ll >= .9: nh, ns, nl = 45, min(ss*.4, .3), ll         # lavender tints -> warm paper
    elif a <= .35: nh, ns, nl = 205, .22, ll                   # soft glows -> cool mist
    elif hue < 236: nh, ns, nl = 190, .08, ll                  # blue lines -> mist
    else:          nh, ns, nl = 9, min(ss, .78), ll            # violet accents -> signal red
    R, G, Bl = colorsys.hls_to_rgb(nh/360, nl, ns)
    return round(R*255), round(G*255), round(Bl*255)

HEX = re.compile(r'(?<![\w-])#([0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{4}|[0-9a-fA-F]{3})(?![\w-])')
RGB = re.compile(r'rgba?\(\s*(\d+)\s*[, ]\s*(\d+)\s*[, ]\s*(\d+)\s*(?:[,/]\s*([\d.]+%?))?\s*\)')
SKIP_IDS = set()
def remap_text(t):
    def hx(m):
        h = m.group(1)
        if ('#'+h) in SKIP_IDS: return m.group(0)
        full = ''.join(c*2 for c in h) if len(h) in (3, 4) else h
        r, g, b = int(full[0:2], 16), int(full[2:4], 16), int(full[4:6], 16)
        a = int(full[6:8], 16)/255 if len(full) == 8 else 1
        n = remap_rgb(r, g, b, a)
        if not n: return m.group(0)
        out = '#%02x%02x%02x' % n
        if len(full) == 8: out += full[6:8]
        return out
    def rg(m):
        r, g, b = int(m.group(1)), int(m.group(2)), int(m.group(3)); al = m.group(4)
        a = 1.0
        if al: a = float(al[:-1])/100 if al.endswith('%') else float(al)
        n = remap_rgb(r, g, b, a)
        if not n: return m.group(0)
        return ('rgba(%d,%d,%d,%s)' % (n[0], n[1], n[2], al)) if al else ('rgb(%d,%d,%d)' % n)
    return RGB.sub(rg, HEX.sub(hx, t))

def remap_css(css):  # only declaration blocks, never selectors (class names carry colours)
    return re.sub(r'\{([^{}]*)\}', lambda m: '{'+remap_text(m.group(1))+'}', css)

ATTR = re.compile(r'\b(style|fill|stroke|stop-color|color|flood-color)="([^"]*)"')
def remap_markup(h):
    return ATTR.sub(lambda m: '%s="%s"' % (m.group(1), remap_text(m.group(2))), h)

# ---------------------------------------------------------------- pieces of the original page
hdr_end = match_end(l44, 93)
B5 = l44[48576:] + '\n' + '\n'.join(L[44:136]) + '\n' + l137[:19]
assert l137[:19] == '</script></section>', l137[:19]
B7 = l137[13650:22168]

# ---------------------------------------------------------------- edits inside the kept blocks
# B5 (experiment readouts): lab css re-coloured as instruments on a night chart
lab_css_from = B5.index('<style>'); lab_css_to = B5.index('</style>')
lab_css = B5[lab_css_from:lab_css_to]
lab_css = lab_css.replace('filter:grayscale(1) contrast(1.15) brightness(.8) sepia(.25) hue-rotate(185deg) saturate(2)', 'filter:grayscale(1) contrast(1.12) brightness(.82)')
lab_css = lab_css.replace('background:#3ddc97;box-shadow:0 0 8px #3ddc97', 'background:#e5533d;box-shadow:0 0 8px #e5533d')
lab_css = lab_css.replace('rgb(calc(30 + 210*var(--v)) calc(40 + 120*var(--v)*var(--v)) calc(110 + 145*(1 - var(--v))))', 'rgb(calc(20 + 222*var(--v)) calc(28 + 165*var(--v)*var(--v)) calc(38 + 130*var(--v)*var(--v)))')
lab_css = lab_css.replace('rgb(30 40 255),rgb(135 70 180),rgb(240 160 110)', 'rgb(20 28 38),rgb(131 69 70),rgb(242 193 168)')
lab_css = lab_css.replace('rgba(160,130,255,var(--v))', 'rgba(229,83,61,var(--v))')
lab_css = lab_css.replace('linear-gradient(180deg,#b18cff,#6f8dff)', 'linear-gradient(180deg,#e5533d,#7a2a1f)')
lab_css = lab_css.replace('.lab-b{stroke:#b18cff', '.lab-b{stroke:#e5533d')
lab_css = remap_css(lab_css)
B5 = B5[:lab_css_from] + lab_css + B5[lab_css_to:]

def tidy(block):
    block = remap_markup(block)
    return block

def swap(block, old, new):
    assert block.count(old) == 1, (old, block.count(old))
    return block.replace(old, new)

# B5: the rail reads its width after layout (ResizeObserver) and runs only on screen. Its old measure() forced a full
# layout while the page was still being parsed, the longest freeze before the first paint on a phone.
B5 = swap(B5, "drag=null, vis=true, hold=0,", "drag=null, vis=!('IntersectionObserver' in window), hold=0,")
B5 = swap(B5, "  measure(); if(window.ResizeObserver) new ResizeObserver(measure).observe(track); else addEventListener('resize',measure);", "  if(window.ResizeObserver) new ResizeObserver(measure).observe(track); else { addEventListener('resize',measure); setTimeout(measure,0); }")
B5 = swap(B5, "  put(); raf=requestAnimationFrame(step);\n})();", "  put(); if(vis) raf=requestAnimationFrame(step);\n})();")

# B5: the four cameras show the same moment of our own scene (the pouch as it leaves the pads), each with its box around it
def cam_mark(x0, y0, x1, y1):
    c = round(.24*min(x1-x0, y1-y0), 1); mx, my = (x0+x1)/2, (y0+y1)/2
    return ('<path d="M%g,%gV%gH%g M%g,%gH%gV%g M%g,%gV%gH%g M%g,%gH%gV%g" fill="none" stroke="#7fa2ff" stroke-width="1.6"/>' % (x0, y0+c, y0, x0+c, x1-c, y0, x1, y0+c, x1, y1-c, y1, x1-c, x0+c, y1, x0, y1-c)
        + '<line x1="%g" y1="0" x2="%g" y2="110" stroke="#7fa2ff" stroke-width=".6" stroke-dasharray="2 2"/><circle cx="%g" cy="%g" r="2.2" fill="none" stroke="#c9a7ff" stroke-width="1"/>' % (mx, mx, mx, my))
for n, (name, box) in enumerate((('WRIST', (50, 45, 91, 82)), ('TOP', (54, 45, 93, 79)), ('SIDE', (64, 34, 89, 85)), ('FRONT', (54, 36, 93, 89))), 1):
    B5, hits = re.subn(r'<div class="lab-cam"><img src="[^"]+"([^>]*)><svg ([^>]*)>(?:(?!</svg>).)*</svg><span class="lab-cl">CAM%d · %s</span>' % (n, name),
        lambda m: '<div class="lab-cam"><img src="img/cam-%d.webp"%s><svg %s>%s</svg><span class="lab-cl">CAM%d · %s</span>' % (n, m.group(1), m.group(2), cam_mark(*box), n, name), B5, flags=re.S)
    assert hits == 2, (name, hits)      # the rail holds its panels twice, so that it can turn without an end
assert 'img/8' not in B5
# B7 (the chat): one of the three ready questions is an investor's
B7 = swap(B7, 'We need data on how parts fail', 'I invest in robotics. Are you raising?')

B5, hits = re.subn(r'(<h2)[^>]*>(?:(?!</h2>).)*</h2>', r'\1 class="sx-h2">What every experiment <em>records.</em></h2>', B5, count=1, flags=re.S); assert hits == 1
B5, B7 = tidy(B5), tidy(B7)
# the rail moves by one animation the browser runs by itself (parts/rail.js), no longer by a script at every frame
B5, hits = re.subn(r"\n\(function\(\)\{\n  var rail=document\.querySelector\('#lab-rec \.lab-rail'\).*?\n\}\)\(\);\n(?=</script>)", lambda m: P('rail.js'), B5, count=1, flags=re.S); assert hits == 1
# the chat is laid out with the rest of the page: rendered only on arrival, it changed the page's height under the reader's thumb
assert B7.count('class="sp-cv-on sp-cv-off" style="contain-intrinsic-size: auto 1196px;"') <= 1
B7 = re.sub(r'class="sp-cv-on sp-cv-off" style="contain-intrinsic-size: [^"]*"', 'class="sp-cv-on"', B7)

# ---------------------------------------------------------------- new head
head_meta = '\n'.join(L[19:41])  # lines 20..41: duplicate description, agent meta, theme colour, icons, og, twitter, canonical
head_meta = head_meta.replace('<meta name="description" content="Sowld is developing autonomous robotic systems that learn through physical experimentation, to understand how objects behave, interact and fail.">\n', '', 1)
head_meta = head_meta.replace('<meta name="theme-color" content="#07060f">', '<meta name="theme-color" content="#04070d">')
assert '#04070d' in head_meta
head_meta, hits = re.subn(r'<link rel="icon"[^>]*>\n?', '', head_meta); assert hits == 2, hits
head_meta = head_meta.replace('<link rel="apple-touch-icon"', '''<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48">
<link rel="icon" href="/img/icon-96.png" type="image/png" sizes="96x96">
<link rel="icon" href="/img/icon-192.png" type="image/png" sizes="192x192">
<link rel="icon" href="/img/mark.svg" type="image/svg+xml" sizes="any">
<link rel="apple-touch-icon"''', 1)
ABOUT = 'Sowld is developing autonomous robotic systems that learn through physical experimentation: touching, pushing, grasping and measuring how real objects behave, interact and fail.'
head_meta += '\n<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': [
    {'@type': 'WebSite', '@id': 'https://getsowld.com/#site', 'url': 'https://getsowld.com/', 'name': 'Sowld', 'inLanguage': 'en', 'publisher': {'@id': 'https://getsowld.com/#company'}},
    {'@type': 'Organization', '@id': 'https://getsowld.com/#company', 'name': 'Sowld', 'url': 'https://getsowld.com/', 'logo': {'@type': 'ImageObject', 'url': 'https://getsowld.com/img/icon-512.png', 'width': 512, 'height': 512},
     'image': 'https://getsowld.com/img/og-logo.jpg', 'slogan': 'Engineering machines that discover physical reality.', 'description': ABOUT, 'email': 'sowld.team@gmail.com',
     'location': {'@type': 'Place', 'address': {'@type': 'PostalAddress', 'addressLocality': 'Barcelona', 'addressCountry': 'ES'}},
     'knowsAbout': ['Robotics', 'Robot learning', 'Physical intelligence', 'Tactile sensing']}]}, ensure_ascii=False, separators=(',', ':')) + '</script>'

def mini(css):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    css = re.sub(r'\s*\n\s*', '', css)
    css = re.sub(r'\s*([{};,>])\s*', r'\1', css)
    css = css.replace(';}', '}')
    return css

big_css = remap_css(L[15])
detect = L[17].replace('if(matchMedia("(prefers-reduced-motion: reduce)").matches)d.classList.add("sw-rm")', 'if(matchMedia("(prefers-reduced-motion: reduce)").matches)d.classList.add("sw-rm");d.classList.add("sx-js")')
assert 'sx-js' in detect
lite_css = remap_text(L[18])

head = '''<!doctype html>
<!-- Built by getsowld-src/build.py. Change the sources there and rebuild: getsowld-src/README.md -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Sowld · Engineering physical intelligence</title>
%s
%s
<link rel="preload" href="img/earth-860.avif" as="image" type="image/avif" media="(max-width: 899px)" fetchpriority="high">
<link rel="preload" href="img/earth-1400.avif" as="image" type="image/avif" media="(min-width: 900px)" fetchpriority="high">
<link rel="preload" href="fonts/libre-baskerville.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/libre-baskerville-italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/jost.woff2" as="font" type="font/woff2" crossorigin>
<style>
.sowld-format{white-space:nowrap;line-height:1}
%s
</style>
<style>%s</style>
%s
%s
%s
</head>''' % (L[6], L[7], big_css, mini(P('sx.css')) + mini(P('stage.css')) + mini(P('open.css')).replace('LQIP', P('lqip.txt').strip()), detect + '\n<script>' + P('viewport.js').strip() + '</script>\n<script>' + P('fonts.js').strip() + '</script>', lite_css, head_meta)

# ---------------------------------------------------------------- new header
# The mark in its blue, the owner's logo (26 December 2026): each stroke runs from #1f6bff at its top to #5a2df0 at its bottom.
# The header and the footer each draw it, so each gets its own gradient id.
def mark(gid):
    return ('<svg viewBox="0 0 100 90" width="26" height="26" aria-hidden="true" focusable="false">'
            '<defs><linearGradient id="%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f6bff"/><stop offset="1" stop-color="#5a2df0"/></linearGradient></defs>'
            '<g fill="none" stroke="url(#%s)" stroke-width="10.5" stroke-linecap="round"><path d="M66 17.5H35a18.5 18.5 0 0 0 0 37h20"/><path d="M39 36h19a18 18 0 0 1 0 36H28"/></g><circle cx="79" cy="17.5" r="5.3" fill="#2a63ff"/><circle cx="15" cy="72.5" r="5.3" fill="#5a2df0"/></svg>') % (gid, gid)
LOGO_A = '<a class="sx-logo" href="#top" aria-label="Sowld, back to the top">%s<b><span>SOWLD</span><span>PHYSICAL INTELLIGENCE</span></b></a>'
LOGO = LOGO_A % mark('sx-mk-hd')
header = '''<header class="sx-hd"><div class="sx-hd-in">%s<nav class="sx-nav" aria-label="Main"><a href="#film">The film</a><a href="#learn">Watch it learn</a><a href="#cell">The first cell</a><a href="#plan">The plan</a><a href="#team">Team</a><a href="#faq">Questions</a></nav><a class="sx-pill sx-pill-l sx-hd-cta" href="#invest">Investors</a><button class="sx-burger" type="button" aria-label="Open menu"><i aria-hidden="true"></i></button></div></header>''' % LOGO

# ---------------------------------------------------------------- hero
# The cities on the globe. Their lights are in earth.js (sxCities, the same order); their names are text, here. All alike:
# a white light and the name beside it, no lines and no "Based in" (22 December 2026: it read as one place only).
# parts/sx.js seats them and moves them with their lights. The last two values: the side of its light a name stands on
# (l, r), and the pixels it is moved down (or up, with a minus) to stay clear of its neighbour.
CITIES = [('Manchester', -2.24, 53.48, 'l', -4), ('London', -.13, 51.51, 'l', 4), ('Barcelona', 2.17, 41.39, 'l', 0), ('San Francisco', -122.42, 37.77, 'r', 0)]
_src = open(os.path.join(B, 'earth.js'), encoding='utf-8').read()
assert json.loads(re.sub(r'(?<![0-9])\.', '0.', re.search(r'window\.sxCities=(\[\[.*?\]\]);', _src).group(1))) == [[c[1], c[2]] for c in CITIES], 'the cities here and in earth.js differ'
def city(i):
    name, _lon, _lat, side, dy = CITIES[i]
    return '<span class="sx-city" data-city="%d" data-side="%s" data-dy="%d" style="--d:%dms">%s</span>' % (i, side, dy, i*140, name)
PLAY = '<svg viewBox="0 0 12 14" width="10" height="12" aria-hidden="true" focusable="false"><path d="M1 1.4v11.2L11 7z" fill="currentColor"/></svg>'
hero = '''<section class="sx-hero" id="top" aria-labelledby="sx-h1">
<div class="sx-stars" aria-hidden="true"></div>
<div class="sx-globe" aria-hidden="true"><picture><source media="(max-width: 899px)" srcset="img/earth-860.avif" type="image/avif"><source media="(max-width: 899px)" srcset="img/earth-860.webp" type="image/webp"><source srcset="img/earth-1400.avif" type="image/avif"><img src="img/earth-1400.webp" alt="" width="1400" height="1400" fetchpriority="high" decoding="async" onload="var i=this,g=i.parentNode.parentNode;(i.decode?i.decode():Promise.resolve()).catch(function(){}).then(function(){g.classList.add('sx-ready')})"></picture><canvas></canvas>CITY_NAMES</div>
<div class="sx-hero-in">
<p class="sx-eyebrow">Engineering physical intelligence</p>
<h1 class="sx-h1" id="sx-h1">Machines that discover <em>physical reality.</em></h1>
<p class="sx-lead">Sowld is developing autonomous robotic systems that learn through physical experimentation: touching, pushing, grasping and measuring how real objects behave, interact and fail.</p>
<div class="sx-ctas"><a class="sx-pill sx-pill-l" href="#film" data-film>PLAY_ICONWatch the film</a><a class="sx-pill sx-pill-o" href="#invest">For investors</a></div>
<p class="sx-now">We are raising a first round from angels and funds.</p>
</div>
</section>'''.replace('CITY_NAMES', ''.join(city(i) for i in range(len(CITIES)))).replace('PLAY_ICON', PLAY)

# The film (docs/sowld/video in the private repository emanuelconti/sowld renders it). It is a concept film and the page
# says so: every image a render, the data illustrative, the first cell in development. The still is the frame at 3.00 s,
# where the silent film starts, so the one takes the place of the other without a jump. parts/sx.js plays it.
FILM_SAYS = ('What the film says: Robots learn by copying people. Every move needs a human in the loop. And no one demonstrates failure. '
  'Sowld takes the human out of the loop. It pushes, and learns where it tips. It grasps, and learns when it slips. It squeezes, and learns how it deforms. '
  'It drops, and learns where it breaks. Every failure becomes data. Touch. Sense. Model. Improve. No demonstrations, no teleoperation. '
  'Others scale by recording people. Sowld scales by running experiments. Every robot that touches the world needs to know how it behaves. We\u2019ll find out.')
film = '''<section class="sx-film" id="film" aria-labelledby="sx-film-t">
<p class="sx-giant" aria-hidden="true"><span>41°23′15″N</span> <span>2°10′07″E</span></p>
<h2 class="sx-vh" id="sx-film-t">The film</h2>
<div class="sx-film-in">
<div class="sx-film-box"><picture><source media="(max-width: 899px)" srcset="img/film-860.avif" type="image/avif"><source media="(max-width: 899px)" srcset="img/film-860.webp" type="image/webp"><source srcset="img/film-1600.avif" type="image/avif"><img src="img/film-1600.webp" alt="A robot arm hangs from strings like a puppet. On the picture: Robots learn by copying people." width="1600" height="900" loading="lazy" decoding="async"></picture><video width="1920" height="1080" preload="none" muted playsinline aria-label="The Sowld film" aria-describedby="sx-film-s"></video></div>
<a class="sx-pill sx-pill-l sx-film-go" href="film/sowld-1080.mp4" data-small="film/sowld-720.mp4">%s<span>Play with sound</span><small>0:55</small></a>
</div>
<div class="sx-film-row"><p>A concept film: every image is a render and the data is illustrative. The first experiment cell is in development in Barcelona.</p><button class="sx-hold sx-film-hold" type="button" aria-label="Pause the film"><i aria-hidden="true"></i></button></div>
<p class="sx-vh" id="sx-film-s">%s</p>
</section>''' % (PLAY, FILM_SAYS)

# ---------------------------------------------------------------- pictures: our own renders, from the film's scene
def pic(name, alt, w, h, phone=None, cls='', lazy=True, tag='s', upto=899):
    """The AVIF and the WebP of a picture; phone=(w, h) when phones get their own crop, name-s (or name-p), up to that width."""
    m = ''
    if phone: m = ''.join('<source media="(max-width: %dpx)" srcset="img/%s-%s.%s" type="image/%s" width="%d" height="%d">' % (upto, name, tag, x, x, *phone) for x in ('avif', 'webp'))
    return '<picture>%s<source srcset="img/%s.avif" type="image/avif"><img src="img/%s.webp" alt="%s" width="%d" height="%d"%s%s decoding="async"></picture>' % (m, name, name, alt, w, h, ' class="%s"' % cls if cls else '', ' loading="lazy"' if lazy else '')
def at(*ids):   # old addresses that people may have kept: they land on the section that took the place of theirs
    return ''.join('<span class="sx-at" id="%s"></span>' % i for i in ids)

# the three facts, each with its source. Checked on 24 December 2026; never add one without a link.
FACTS = [('$60M', 'raised by Mecka in October 2026, led by Sequoia, to record how people move and train robots with it.', 'Tech Funding News', 'https://techfundingnews.com/mecka-ai-raises-60m-from-sequoia-and-nvidia-to-pay-people-to-teach-robots-how-humans-move/'),
         ('3,000 h', 'of robot touch is roughly what one research team could gather from the public datasets.', 'IEEE Spectrum', 'https://spectrum.ieee.org/tactile-data-robots'),
         ('6 months', 'were enough for European robotics start-ups to raise more than in the two years before.', 'Sifted', 'https://sifted.eu/articles/european-robotics-startups-raised-more-in-six-months-than-past-two-years-combined')]
gap = """<section class="sx-gap" id="thesis" aria-labelledby="sx-gap-t">
<div class="sx-wrap sx-gap-grid">
<figure class="sx-shot sx-shot-tall sx-rv">%s</figure>
<div class="sx-copy sx-rv">
<p class="sx-eyebrow">The gap</p>
<h2 class="sx-h2" id="sx-gap-t">Nobody demonstrates <em>failure.</em></h2>
<p class="sx-p">Robots learn by copying people: someone guides the arm, or is filmed doing the job. That teaches what a person does. It does not teach when a box starts to slip, or how hard is too hard, because a good demonstration never shows it.</p>
<p class="sx-p">Every robot that touches the world needs to know it. Sowld builds machines that find out by themselves.</p>
</div>
</div>
<div class="sx-wrap"><dl class="sx-facts sx-rv">%s</dl></div>
</section>""" % (pic('puppet', 'A robot arm held up by strings, like a puppet, over a red box', 1200, 1500, (800, 1000)),
  ''.join('<div><dt>%s</dt><dd>%s <a href="%s" target="_blank" rel="noopener">%s</a></dd></div>' % (n, t, u, src) for n, t, src, u in FACTS))

# The middle picture is whole and never moves; the two at its sides lie on it, each with the black gap on its inner edge,
# and slide out as the page scrolls. Nothing changes size, so no phone has to draw a picture again while it opens
# (24 December 2026: the middle one used to grow, and an iPhone redrew it at every step).
# The three are photographs, the only ones on the page besides the portraits, and the owner's choice (24 December 2026: with
# the film's own renders it looked like the video again). photos.py cuts them; the line under them says what they are.
# Their tall cuts are for a phone held upright (540 px, as in sx.css): a tablet and a phone on its side get the wide ones.
tri = """<section class="sx-tri" id="system" aria-labelledby="sx-tri-t">%s
<div class="sx-tri-pin">
<figure class="sx-tri-col sx-tri-c">%s</figure>
<figure class="sx-tri-col sx-tri-l">%s</figure>
<figure class="sx-tri-col sx-tri-r">%s</figure>
<div class="sx-tri-shade" aria-hidden="true"></div>
<div class="sx-tri-txt"><p class="sx-eyebrow">How it learns</p><h2 class="sx-h2" id="sx-tri-t">Nobody gets good at chess <em>by watching.</em></h2><p class="sx-p">You have to play, and sometimes lose. Sowld lets machines learn the physical world the same way.</p></div>
<p class="sx-tri-cap">Stock photos, for illustration.</p>
</div>
</section>""" % (at('ambassador-point'), pic('tri-chess', 'A robot arm and a man with a white beard at the same chess board', 2400, 1602, (1170, 2532), tag='p', upto=540),
  pic('tri-hands', 'Hands comparing samples on a table of light', 1080, 1800, (600, 2532), tag='p', upto=540), pic('tri-robot', 'A small white robot and its reflection', 1080, 1800, (600, 2532), tag='p', upto=540))

# The four behaviours, one movement each. They were a section with this address before 24 December 2026, and the owner asked for
# them back (1 January 2027). Each card rests on a still that keeps the trace of its movement, and its clip ends on the still's
# own last position: parts/sx.js plays one at a time. moves/ has the clips, moves.py made them and the stills.
# The words keep the order of the plan: slip is what the first cell starts with, the other three come next.
MOVES = [('slip', 'Slip', 'Held too lightly, <span>it slides out.</span>', 'How light is too light?', 'A robot hand loses a red box: the trace runs from its fingers down to the table'),
         ('tip', 'Tip', 'Pushed too far, <span>it falls over.</span>', 'How far is too far?', 'A robot hand pushes a tall cylinder: the trace shows it leaning, then lying on its side'),
         ('deform', 'Deform', 'Squeezed too hard, <span>it stays bent.</span>', 'How hard is too hard?', 'Two robot fingers press a soft pouch: it gives in the middle, and the trace shows its first shape'),
         ('break', 'Break', 'Dropped from too high, <span>it shatters.</span>', 'How high is too high?', 'A robot hand lets go of a tile: the trace follows it down to the table, where it lies in pieces')]
def clip(name):   # the address changes with the file, so no browser shows an old clip under a new still
    f = open(os.path.join(B, '..', 'getsowld-site', 'moves', name + '.mp4'), 'rb').read()
    return 'moves/%s.mp4?v=%s' % (name, hashlib.md5(f).hexdigest()[:8])
def move(i, name, title, what, ask, alt):
    return """<li class="sx-rv" style="--i:%d" data-clip="%s"><div class="sx-mv-box">%s<video width="544" height="680" preload="none" muted playsinline aria-hidden="true" tabindex="-1"></video><button class="sx-mv-go" type="button" aria-label="Play the clip: %s"></button></div><h3>%s</h3><p>%s</p><p class="sx-mv-q">%s</p></li>""" % (
        i, clip(name), pic('move-' + name, alt, 720, 900, (480, 600), upto=540), title.lower(), title, what, ask)
moves = """<section class="sx-moves" id="models" aria-labelledby="sx-mv-t">
<div class="sx-wrap">
<div class="sx-mv-head sx-rv"><div><p class="sx-eyebrow">What it learns</p><h2 class="sx-h2" id="sx-mv-t">From a slip <em>to a break.</em></h2></div><p class="sx-p">Four things go wrong when robots handle objects. Each one has a limit. Sowld looks for it by trying, and keeps the number.</p></div>
<ul class="sx-mv">%s</ul>
<div class="sx-mv-row"><p class="sx-note">Renders of the experiments we plan. The first cell starts with slip. Tip, deform and break come next.</p><button class="sx-hold" type="button" aria-label="Pause the clips"><i aria-hidden="true"></i></button></div>
</div>
</section>""" % ''.join(move(i, *x) for i, x in enumerate(MOVES))

def side(kind, title):
    return """<article class="sxl-side" data-side="%s">
<div class="sxl-view">%s<canvas class="sxl-pic" aria-hidden="true"></canvas>
<div class="sxl-top"><h3>%s</h3><p class="sxl-cnt">0 / 10</p></div><p class="sxl-now"><b></b><span></span></p></div>
<div class="sxl-know"><p class="sxl-why"></p><p class="sxl-num"><b>0%%</b><span>of grips it can predict</span></p>
%s<div class="sxl-gauge"><canvas class="sxl-strip" aria-hidden="true"></canvas>%s<p class="sxl-ax" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20 N</span></p></div></div>
</article>""" % ((kind, pic('pouch', '', 960, 540), title) + (('<p class="sxl-you"><output>8.0 N</output><button class="sx-pill sx-pill-l" type="button">Grip</button></p>', '<input class="sxl-drag" type="range" min="0" max="20" step="0.1" value="8" aria-label="Your grip, in newtons">') if kind == 'copy' else ('', '')))
def stage():
    """second half of the demo: the physics layer between any grasp model and a robot (stage/stage.js, parts/stage.*)"""
    still = lambda n, alt, head, text: '<figure>%s<figcaption><b>%s</b>%s</figcaption></figure>' % (pic(n, alt, 1200, 900), head, text)
    h = P('stage.html').replace('stage/stage.js"', 'stage/stage.js?v=6468e67f"')
    h = h.replace('MARK', mark('sxs-mk')).replace('POSTER', pic('stage', '', 1600, 762, (900, 1125)))
    return h.replace('STILLS', still('stage-1', 'A robot hand loses a pouch: the forces on the fingers are drawn in red', 'The grasp model alone', 'It says where to hold the pouch. One squeeze for everything, and the pouch slips.')
      + still('stage-2', 'The same hand holds the pouch inside the friction cones, drawn in blue', 'With Sowld in between', 'A light touch and a small tug find the friction. The grip then follows the weight.')
      + still('stage-3', 'The hand holds a taller bag of the same film', 'A new object, first try', 'Same slippery film, another shape. What it learned carries over. All of it simulated.')).strip()
learn = """<section class="sx-learn" id="learn" aria-labelledby="sx-learn-t" data-sheet="img/pouch-l" data-small="img/pouch-s">%s
<div class="sx-wrap sx-learn-head sx-rv"><p class="sx-eyebrow">Watch it learn</p><h2 class="sx-h2" id="sx-learn-t">One copies the person. <em>One learns the object.</em></h2><p class="sx-p">A soft pouch nobody has held before. Too light a grip and it slips, too hard and it is crushed. Both get ten tries. Which one can tell you what the next grip will do?</p></div>
<div class="sx-wrap"><div class="sxl">%s%s</div>
<div class="sxl-foot"><p class="sxl-res" aria-live="polite"></p><p class="sxl-acts"><button class="sx-pill sx-pill-l" type="button" data-you>Your turn</button><button class="sx-pill sx-pill-o" type="button" data-again>Another object</button></p></div>
<p class="sx-note">It runs in your browser, live. The method is real: Bayesian experimental design, each try the one expected to teach the most. The pouch is simulated and the pictures are renders. The first cell will do this with real objects.</p>
STAGE
<p class="sx-note">The robot, the objects and the numbers are simulated too, with the friction we set for each surface. Sensing slip by touch is known science. The bet is to turn it into knowledge that any robot can reuse.</p></div>
</section>""".replace('STAGE', stage().replace('%', '%%')) % (at('experiment'), side('copy', 'It copies a careful person'), side('try', 'It runs its own experiments'))

mani = """<section class="sx-mani" aria-labelledby="sx-mani-t">
<div class="sx-wrap sx-mani-grid">
<div class="sx-mani-l sx-rv"><p class="sx-eyebrow">Why it grows</p><h2 class="sx-h2" id="sx-mani-t">Not a robot <em>for one job.</em></h2><p class="sx-p">Sowld builds the physical knowledge every robot needs, whoever makes the robot.</p></div>
<div class="sx-mani-r">
<p class="sx-hl">An object is <b>measured once.</b> Every robot that meets it can use the answer, so nobody pays to learn it twice.</p>
<p class="sx-hl">Others scale by recording more people. <b>Sowld scales by running more experiments,</b> day and night.</p>
<p class="sx-hl">Every failure is kept. <b>That library is what we will own.</b></p>
<p class="sx-hl">Our bet: the companies that build robots are <b>the customers, not the competition.</b></p>
</div>
</div>
</section>"""

# the first cell, with its parts named. x, y on the wide picture and on the phones' crop, in %%; None: not in the crop
PINS = [('An arm you can buy', 'Version zero uses parts that exist', 47.2, 29.7, 63.5, 36.9, 'r'),
        ('Force, in the wrist', 'How hard it pushes, in every direction', 36.6, 61.6, 38.0, 62.0, 'l'),
        ('Fingertips that feel', 'Pressure, and the first hint of a slip', 36.7, 75.7, 38.2, 75.9, 'l'),
        ('Cameras that see depth', 'Four views of every try, on one clock', 76.6, 24.2, 28.2, 21.2, 'r'),
        ('Objects it has never met', 'It picks what to try next', 49.7, 87.3, 69.5, 87.4, 'r')]
cell = """<section class="sx-cell" id="cell" aria-labelledby="sx-cell-t">
<div class="sx-wrap sx-cell-head sx-rv"><p class="sx-eyebrow">The first cell</p><h2 class="sx-h2" id="sx-cell-t">Built from parts <em>you can buy.</em></h2><p class="sx-p">An arm, a table and four senses: force, touch, sound and sight. It is designed. It is not built yet, and that is what the first money is for.</p></div>
<figure class="sx-cell-fig"><div class="sx-cell-pic">%s<ol class="sx-pins">%s</ol></div>
<figcaption>Render of the planned cell.</figcaption></figure>
</section>""" % (pic('cell', 'The planned experiment cell: a robot arm on a table between two posts with cameras, and three objects to test', 2160, 1010, (900, 1020)),
  ''.join('<li class="sx-pin sx-pin-%s" style="--x:%.1f%%;--y:%.1f%%;--xp:%.1f%%;--yp:%.1f"><i aria-hidden="true">%d</i><span><b>%s</b><small>%s</small></span></li>' % (sd, x, y, xp, yp, n, t, d) for n, (t, d, x, y, xp, yp, sd) in enumerate(PINS, 1)))
records = """<div class="sx-night-sec sp-night sx-records"><div class="mx-auto w-full max-w-5xl">%s</div></div>""" % B5

STEPS = [('First half of 2027', 'The first cell runs', 'Built in Barcelona around one question: when does a grasp slip? It is judged on objects it has never met, sent by two research partners.'),
         ('Second half of 2027', 'Someone pays for it', 'Paid pilots on slip, from that one cell. A test set is published, so that anyone can check the predictions. A second cell only when demand asks for it.'),
         ('2028', 'Others build on it', 'Pilots turn into yearly licences and an API: a robot maker asks our models before its robot touches the object. Tip, deform and break come next.')]
EARN = [('Pilots', 'Your objects, slip first: a few weeks of experiments, the data and a written report.'),
        ('Licences', 'Yearly licences for the recordings and the models, to train and test robots. Measured once, licensed many times.'),
        ('API', 'Ask the models how an object will behave, before a robot touches it.')]
plan = """<section class="sx-paper sx-plan" id="plan" aria-labelledby="sx-plan-t">%s
<div class="sx-box">
<div class="sx-plan-head"><div class="sx-rv"><p class="sx-eyebrow">The plan</p><h2 class="sx-h2" id="sx-plan-t">One cell first. <em>Then a library.</em></h2></div>
<div class="sx-today sx-rv"><p><b>Today</b> there is a thesis, the design of the cell, and the method you can run on this page.</p><p><b>Not yet:</b> a built cell, a customer, revenue. Every date and number below is a target.</p></div></div>
<ol class="sx-steps">%s</ol>
<div class="sx-earn"><div class="sx-rv"><h3>How it earns</h3><p>Who pays is still a hypothesis: robot makers and AI labs first, then packaging and materials. The first pilots are there to prove it or to kill it.</p></div><dl>%s</dl></div>
</div>
</section>""" % (at('plans', 'places', 'customers'),
  ''.join('<li class="sx-rv" style="--i:%d"><p>%s</p><h3>%s</h3><span>%s</span></li>' % (i, *x) for i, x in enumerate(STEPS)),
  ''.join('<div class="sx-rv"><dt>%s</dt><dd>%s</dd></div>' % x for x in EARN))

# The team. Every fact is in the founders' business plan or deck (24 and 20 December 2026); two are public and were checked on
# 24 December 2026: Nexans' sales (its 2025 results: 6.1 billion euros at standard metal prices) and Ridwaan's post with the
# size of the team (marsworks.sites.sheffield.ac.uk). The engineers' present employers are not named here. Only the three
# founders are on the page, nobody else (the owner, 24 December 2026). In each card: what one remembers, where it was done, what the person does here.
PEOPLE = [('kanishk', 'Kanishk', 'Co-founder &amp; CTO', 'Precision robotics',
           'Automated the assembly of medical optics to under a thousandth of a millimetre.',
           [('Georgia Tech', 'MS in Robotics. Trained controllers by imitation and reinforcement learning, for a soft arm and for Cassie, a robot that walks on two legs.'),
            ('Medical devices', 'The assembly runs on Stewart platforms, with a patent application on file. Also built real-time vision for an FDA-regulated product.'),
            ('Construction', 'A four-legged robot with an arm that marks building sites to within 3&nbsp;mm.')],
           'Designs how the arm and gripper are controlled, and how the cell measures every contact.'),
          ('ridwaan', 'Ridwaan Joomun', 'Co-founder &amp; Chief Engineer', 'Robotics and autonomy',
           'Chief Engineer of a team of more than 50 students that builds Mars rovers.',
           [('Project MarsWorks', 'Led the work on the rover\u2019s mapping, navigation and path planning, then became Chief Engineer.'),
            ('Computer vision', 'Built a visual tracking system in Python and ROS&nbsp;2.'),
            ('University of Sheffield', 'Studies mechatronic and robotic engineering. Has won three hackathons.')],
           'Brings motion planning and visual tracking together, so that the cell can reset itself between trials.'),
          ('emanuel', 'Emanuel Conti', 'Co-founder &amp; CEO', 'Barcelona',
           'Went from M&amp;A at a \u20ac6&nbsp;billion industrial group to building and launching a product alone.',
           [('Nexans, Paris', 'M&amp;A at the headquarters of the listed cable group, which sold more than \u20ac6&nbsp;billion in 2025.'),
            ('Esade and CEMS', 'MSc Fellow at Esade and part of its eWorks accelerator in 2026. Studied at WU Vienna through CEMS.'),
            ('SocialPerks', 'Built alone: the product, an AI agent that works in eight languages, an iPhone app on the App Store and a network of venues in Spain and Italy.')],
           'Leads fundraising and defines the first pilots with robotics labs.')]
def person(i, pic_name, name, role, field, best, record, does):
    return """<article class="sx-rv" style="--i:%d"><div class="sx-who">%s<div><p class="sx-role">%s<span>%s</span></p><h3>%s</h3></div></div><p class="sx-best">%s</p><dl>%s</dl><p class="sx-does"><b>At Sowld</b>%s</p></article>""" % (
        i, pic('face-' + pic_name, 'Portrait of ' + name, 432, 432, cls='sx-face'), role, field, name, best, ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % x for x in record), does)
SEAT = [('Real robots', 'Has trained robot policies on real hardware, not only in simulation.'),
        ('Research', 'Has published on manipulation, contact or world models.'),
        ('Leadership', 'Has led a team and taken a robot system to real use.')]
team = """<section class="sx-mist sx-team" id="team" aria-labelledby="sx-team-t">%s
<div class="sx-box">
<div class="sx-team-head sx-rv"><p class="sx-eyebrow">The founders</p><h2 class="sx-h2" id="sx-team-t">Why this team <em>can build it.</em></h2></div>
<div class="sx-people">%s</div>
<article class="sx-seat sx-rv"><div><p class="sx-role">Open seat</p><h3>Chief scientist</h3><p>Robot learning and physical modelling. The person who decides what the machine asks the world first.</p><p class="sx-seat-go"><a class="sx-pill sx-pill-d" href="#agent">This is me</a><a class="sx-link" href="#agent">I know someone</a></p></div><dl>%s</dl></article>
</div>
</section>""" % (P('topo.svg'), ''.join(person(i, *x) for i, x in enumerate(PEOPLE)), ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % x for x in SEAT))

# The way in for investors: what they get and in which order, then the request. No amount on the page (docs/sowld: private).
ROAD = [('Investor materials', 'Business plan, technical plan, use of funds and milestones, shared in confidence.'),
        ('Call with the founders', 'Twenty minutes on the questions the plan leaves open.'),
        ('Technical session', 'The design of the cell, with the engineers behind it.')]
KINDS = ['Venture fund', 'Angel investor', 'Family office', 'Corporate investor', 'Accelerator or public programme', 'Other']
invest = """<section class="sx-cta sx-invest" id="invest" aria-labelledby="sx-inv-t">
<div class="sx-cta-in">
<div class="sx-rv"><p class="sx-eyebrow">Investor relations</p><h2 class="sx-h2" id="sx-inv-t">The first round <em>is open.</em></h2>
<p class="sx-p">Sowld is raising from a small group of angels and funds who know robotics, data or deep tech. The round pays for the first cell, the chief scientist and the first research partners.</p>
<ol class="sx-road">%s</ol></div>
%s
<form class="sx-ask sx-rv" novalidate aria-labelledby="sx-ask-t">
<h3 id="sx-ask-t">Request investor access</h3>
<p><label for="ask-n">Full name</label><input id="ask-n" name="name" autocomplete="name" maxlength="120" required></p>
<p><label for="ask-e">Work email</label><input id="ask-e" name="email" type="email" inputmode="email" autocomplete="email" maxlength="160" required></p>
<div class="sx-two"><p><label for="ask-c">Firm <span>optional</span></label><input id="ask-c" name="company" autocomplete="organization" maxlength="160"></p>
<p><label for="ask-k">Investing as</label><select id="ask-k" name="kind">%s</select></p></div>
<p class="sx-hp" aria-hidden="true"><label for="ask-h">Leave empty</label><input id="ask-h" type="checkbox" name="botcheck" tabindex="-1" autocomplete="off"></p>
<button class="sx-pill sx-pill-l" type="submit">Request access</button>
<p class="sx-ask-st" role="status"></p>
<p class="sx-fine">Read by the founders and kept confidential. We use your details only to reply to you. For information only, not an offer of securities.</p>
</form>
</div>
</section>""" % (''.join('<li><b>%s</b><span>%s</span></li>' % x for x in ROAD), pic('hall', 'Many experiment cells working side by side in a dark hall', 2200, 1375, (900, 750), 'sx-cta-img'), ''.join('<option>%s</option>' % k for k in KINDS))

FAQ = [('What is Sowld building?', 'An experiment cell: a robot arm with force, touch, sound and vision that pushes, grasps, presses and drops real objects. It chooses its next try by itself, and builds a model of how each object behaves, interacts and fails. Other robots can then use that model.'),
       ('Is there a working cell today?', 'Not yet. There is the design, the method, which you can <a href="#learn">run on this page</a>, and the plan. The first cell is planned for the first half of 2027, in Barcelona.'),
       ('Are you raising?', 'Yes, a first round from angels and funds who know robotics, data or deep tech. The amount, the use of funds and the milestones are in the investor materials, which we share in confidence: <a href="#invest">request access</a>.'),
       ('Why won\u2019t the big robot companies do this themselves?', 'Some will test their own objects. But a robot company is paid for the jobs its robot can do, and breaking ten thousand packs is not one of them. A measured object is worth the same to every robot, so one shared library costs each of them less than building its own. That is our bet, and the first partners are there to test it.'),
       ('Can\u2019t simulation do this?', 'Simulation is fast and cheap, and we will use it to plan experiments. It is weakest where robots fail: friction, soft materials and breaking. Those numbers have to come from real objects.'),
       ('How is it different from other robotics companies?', 'Most robot learning copies people: demonstrations, teleoperation, video of human hands. That teaches what people do, not how the world responds. Sowld lets the machine run its own experiments, including the failures nobody would demonstrate.'),
       ('Haven\u2019t robots learned from their own tries before?', 'Yes. In 2016 <a href="https://arxiv.org/abs/1509.06825" target="_blank" rel="noopener">Carnegie Mellon</a> taught a robot to grasp from 50,000 of its own tries, and <a href="https://arxiv.org/abs/1603.02199" target="_blank" rel="noopener">Google</a> gathered more than 800,000 grasp attempts with up to 14 arms. Both made one robot grasp better. Sowld keeps what each try reveals about the object, such as the force at which it slips, so the next robot does not learn it again. Reusable physical knowledge is the new part, and our bet is that it costs a fraction of recording people.'),
       ('Does a line have to stop while a robot learns?', 'It should not have to. The slow part, trying things out, is the job of our cell. On the line the robot would only need a light touch and a small tug, inside a normal pick. <a href="downtime/">What each way costs, with sources</a>.'),
       ('Why not just buy a special gripper?', 'Often you should. For a few known objects, all year, a special gripper wins. It stops being enough when new objects keep arriving, or when things that look alike weigh or slide differently. <a href="downtime/#g">When it is enough, and when it is not</a>.'),
       ('Who would pay for it?', 'Our working hypothesis: robot makers and AI labs that need real physical data and models, and companies that need to know how their objects and materials behave when robots handle them. None of these are customers yet.'),
       ('Who owns the data?', 'Data recorded on a partner\u2019s objects is governed by the agreement with that partner. Data from our own experiments is ours, and part of it will be published as open test sets.')]
faq = """<section class="sx-faq" id="faq" aria-labelledby="sx-faq-t"><p class="sx-eyebrow">Questions</p><h2 class="sx-h2" id="sx-faq-t">Asked before <em>the first call.</em></h2><div>%s</div></section>""" % ''.join('<details name="faq"><summary>%s</summary><p>%s</p></details>' % x for x in FAQ)
night2 = '<div class="sx-night-sec sp-night"><div class="mx-auto flex w-full max-w-5xl flex-col gap-20 sm:gap-28">%s%s</div></div>' % (B7, faq)

footer = """<footer class="sx-ft">
<div class="sx-ft-in">
<div>%s<p class="sx-ft-claim">Engineering machines that discover physical reality.</p></div>
<div><h3>Navigation</h3><ul><li><a href="#film">The film</a></li><li><a href="#learn">Watch it learn</a></li><li><a href="#cell">The first cell</a></li><li><a href="#plan">The plan</a></li><li><a href="#team">Team</a></li><li><a href="#invest">Investors</a></li><li><a href="#faq">Questions</a></li></ul></div>
<div><h3>Contact</h3><ul><li><a href="mailto:sowld.team@gmail.com">sowld.team@gmail.com</a></li><li><a href="#agent">Talk to us</a></li><li><a href="#agent">Careers</a></li><li><span>Barcelona</span></li></ul></div>
<div><h3>Credits</h3><ul><li><span>Earth: NASA Visible Earth, Blue Marble</span></li><li><span>Night lights and clouds: Solar System Scope, CC BY 4.0</span></li><li><span>Robot and objects: our own renders</span></li><li><span>Three photographs: Pexels</span></li></ul></div>
</div>
<div class="sx-ft-base"><p>© 2026 Sowld. All rights reserved.</p><p>Sowld is in development. Numbers on this site are design targets or illustrations, not results.</p></div>
</footer>""" % (LOGO_A % mark('sx-mk-ft'))

body = '\n'.join(['<body class="min-h-full">', header, '<main id="main">', hero, film, gap, tri, moves, learn, mani, cell, records, plan, team, invest, night2, '</main>', footer])

# ---------------------------------------------------------------- scripts
main_js = '\n'.join(L[138:max(i for i, x in enumerate(L) if x.strip() == '</script>') + 1])     # from line 139 to the last script's end, however long the chat grows
# 1. the old hero (glass sphere) goes: the Earth replaces it
a = main_js.index('/* ---------- hero: glass sphere'); b = main_js.index('/* ---------- agent: particle sphere')
main_js = main_js[:a] + main_js[b:]
# 1b. so do the scripts of the blocks that are no longer here: the stepper, the toggles, the old list of questions
a = main_js.index('/* ---------- four-step pipeline stage'); b = main_js.index('/* ---------- contact: real form')
main_js = main_js[:a] + main_js[b:]
def js_swap(old, new):
    global main_js
    assert main_js.count(old) == 1, (old, main_js.count(old)); main_js = main_js.replace(old, new)
# 1c. the form on the page (#invest, in sx.js) sends through the same service as the dialog
js_swap("  window.sowldContact=openForm;", "  window.sowldContact=openForm; window.sowldSend=sendToSowld; window.sowldMail=mailtoLink;")
# 1d. the dialog knows the two buttons of the open seat, and what to ask there
js_swap("  function openForm(topic){", "  var HINT={'Co-founder seat':'What you have built, and what you would want the machine to find out first.','Introduction':'Who you have in mind, and how we could reach them.'};\n  function openForm(topic){")
js_swap("if(topic) sel.value=topic;", "if(topic) sel.value=topic; if(HINT[topic]) f.querySelector('#sw-m').placeholder=HINT[topic];")
js_swap("var TOPICS=['General','Research partnership','Propose an object','Careers','Press'];", "var TOPICS=['General','Investors','Research partnership','Propose an object','Co-founder seat','Introduction','Careers','Press'];")
js_swap("    if(/career|join/.test(t)) return 'Careers';", "    if(/^this is me/.test(t)) return 'Co-founder seat'; if(/^i know someone/.test(t)) return 'Introduction';\n    if(/career|join/.test(t)) return 'Careers';")
js_swap("var CONTACT=/^(talk to us|", "var CONTACT=/^(talk to us|this is me|i know someone|")
js_swap("/packaging|fail|engineer/i", "/packaging|invest|engineer/i")
# 2. the agent sphere: warm white points, no violet
old_pt = "ctx.fillStyle='rgba('+Math.round(80+90*k)+','+Math.round(120+70*k)+',255,'+(.15+.75*k).toFixed(3)+')';"
assert old_pt in main_js
main_js = main_js.replace(old_pt, "ctx.fillStyle='rgba('+Math.round(150+92*k)+','+Math.round(158+82*k)+','+Math.round(164+68*k)+','+(.15+.75*k).toFixed(3)+')';")
# 3. the old mobile menu goes (sx.js builds the night panel); keep `var reduce`
a = main_js.index('/* ---------- mobile menu (three lines) ---------- */'); b = main_js.index('/* ---------- reveal on scroll')
main_js = main_js[:a] + "var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;\n\n" + main_js[b:]
# 4. the word rise skips the pinned triptych title (its opacity follows the scroll)
old_rv = "if(h.closest('.sp-film')||h.closest('#loop-stage')) return;"
assert old_rv in main_js
main_js = main_js.replace(old_rv, "if(h.closest('.sp-film')||h.closest('#loop-stage')||h.closest('.sx-tri')) return;")
# 4a. on phones a title rises with its block, whole: word by word it was a surface to draw for every word of the page
old_rise = "(function(){\n  if(reduce||!('IntersectionObserver' in window)) return;\n  var io=new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ e.target.setAttribute('data-sp-in','');"
assert main_js.count(old_rise) == 1
main_js = main_js.replace(old_rise, old_rise.replace("if(reduce||", "if(reduce||document.documentElement.classList.contains('sw-lite')||"))
# 4b. the word mask leaves room for the serif's ascenders and descenders (it clipped "experiments")
old_mask = "o.style.cssText='display:inline-block;overflow:hidden;vertical-align:top;padding-bottom:.1em;margin-bottom:-.1em';"
assert old_mask in main_js
main_js = main_js.replace(old_mask, "o.style.cssText='display:inline-block;overflow:hidden;vertical-align:top;padding:.14em 0 .26em;margin:-.14em 0 -.26em';")
# 4c. in-page links go through sxJump (sx.js), which renders the lazy sections first so the target holds still
old_links = "if(t){ e.preventDefault(); t.scrollIntoView({behavior:reduce?'auto':'smooth',block:'start'}); }"
assert main_js.count(old_links) == 1
main_js = main_js.replace(old_links, "if(t){ e.preventDefault(); if(window.sxJump) sxJump(t); else t.scrollIntoView({behavior:reduce?'auto':'smooth',block:'start'}); }")
old_nav = "else { var s=document.querySelector(nav); if(s) s.scrollIntoView({behavior:rm?'auto':'smooth',block:'start'}); }"
assert main_js.count(old_nav) == 1
main_js = main_js.replace(old_nav, "else { var s=document.querySelector(nav); if(s){ if(window.sxJump) sxJump(s); else s.scrollIntoView({behavior:rm?'auto':'smooth',block:'start'}); } }")
# 4d. canvas loops draw their first frame when the page is idle (they are far below the fold), not during the load
old_first = "  requestAnimationFrame(function(n){ frame(n); start(); }); }"
assert main_js.count(old_first) == 1
main_js = main_js.replace(old_first, "  var first=function(){ if(!raf) frame(performance.now()); start(); };\n  if(window.requestIdleCallback) requestIdleCallback(first,{timeout:3000}); else setTimeout(first,700); }")
# 5. the dialog and chat styles follow the palette
print('js hex tokens:', sorted(set(m.group(0) for m in HEX.finditer(main_js))))
main_js = remap_text(main_js)
main_js = main_js.replace("'.sw-dlg h2{font-family:var(--font-heading,inherit);font-size:28px;line-height:1.1;margin:0 40px 6px 0;letter-spacing:-.01em}'", "'.sw-dlg h2{font-family:var(--font-heading,inherit);font-weight:400;font-size:28px;line-height:1.15;margin:0 40px 8px 0;letter-spacing:-.01em}'")

earth_js = open(os.path.join(B, 'earth.js'), encoding='utf-8').read()
assert main_js.startswith('<script>') and main_js.rstrip().endswith('</script>')
scripts = main_js + '\n<script>' + earth_js + '\n' + P('sx.js') + '\n' + P('learn.js') + '\n' + P('stage.js') + '</script>'

html = head + '\n' + body + '\n' + scripts + '\n</body>\n</html>\n'
# the old stylesheet keeps only the rules that can apply to this page (about 300 KB -> 67 KB): see purge.py
import purge
html = purge.purge_page(html)
os.makedirs(os.path.join(B, 'qa-out'), exist_ok=True)
json.dump(purge.DROPPED, open(os.path.join(B, 'qa-out', 'purged.json'), 'w'))
print('css rules kept', purge.stats['kept'], 'dropped', purge.stats['dropped'])
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(B, '..', 'getsowld-site', 'index.html')
open(out, 'w', encoding='utf-8').write(html)
print('written', out, len(html))
