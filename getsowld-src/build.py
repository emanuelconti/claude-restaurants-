import re, json, colorsys, math, sys, os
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
hero0, tools0, film0 = (3991, 6636), (6636, 8263), (8263, 14342)
B1, B2, B3, B4 = l44[14529:17607], l44[17607:26348], l44[26348:43004], l44[43004:48576]
B5 = l44[48576:] + '\n' + '\n'.join(L[44:136]) + '\n' + l137[:19]
assert l137[:19] == '</script></section>', l137[:19]
B6, B7, B8, B9 = l137[19:13650], l137[13650:22168], l137[22168:24988], l137[24988:33909]
TOOLS = l44[6636:8263]
assert B9.endswith('</div>') and l137[33909:33921] == '</div></div>'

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

# B2 (customers): the chess photo now opens the triptych, the flower close-up opens the thesis
B2 = swap(B2, 'object-cover object-[50%_30%]" style="position: absolute; height: 100%; width: 100%; inset: 0px; color: transparent;" src="img/8438923.webp"', 'object-cover object-[50%_30%]" style="position: absolute; height: 100%; width: 100%; inset: 0px; color: transparent;" src="img/8438990.webp"')
B2 = swap(B2, 'src="img/8438966.webp"', 'src="img/8438945.webp"')
B4 = swap(B4, 'alt="Grasp and slip" decoding="async" data-nimg="fill" class="object-cover" style="position: absolute; height: 100%; width: 100%; inset: 0px; color: transparent;" src="img/8438945.webp"', 'alt="Grasp and slip" decoding="async" data-nimg="fill" class="object-cover object-[50%_35%]" style="position: absolute; height: 100%; width: 100%; inset: 0px; color: transparent;" src="img/8438975.webp"')
# B4: the hand-off photo is the partner call; 'push and topple' shows a piece being pushed
B4 = swap(B4, 'alt="Push and topple" decoding="async" data-nimg="fill" class="object-cover" style="position: absolute; height: 100%; width: 100%; inset: 0px; color: transparent;" src="img/8438970.webp"', 'alt="Push and topple" decoding="async" data-nimg="fill" class="object-cover object-[58%_50%]" style="position: absolute; height: 100%; width: 100%; inset: 0px; color: transparent;" src="img/8438944.webp"')
# B3: loyalty icons (heart, house, handshake, crown) become lab icons
ICONS = {
  'heart': ('crosshair', '<circle cx="12" cy="12" r="3.2"></circle><path d="M12 2.5v4.2M12 17.3v4.2M2.5 12h4.2M17.3 12h4.2"></path>'),
  'house': ('repeat', '<path d="m17 2 4 4-4 4"></path><path d="M3 11v-1a4 4 0 0 1 4-4h14"></path><path d="m7 22-4-4 4-4"></path><path d="M21 13v1a4 4 0 0 1-4 4H3"></path>'),
  'handshake': ('chart-spline', '<path d="M3 3v16a2 2 0 0 0 2 2h16"></path><path d="M7 16c1.2-3.6 2.4-7 4.6-7 2.4 0 2.2 3.4 4.6 3.4 1.6 0 2.6-2.2 3.8-4.4"></path>'),
  'crown': ('trending-up', '<path d="M22 7 13.5 15.5 8.5 10.5 2 17"></path><path d="M16 7h6v6"></path>'),
}
for old, (name, paths) in ICONS.items():
    i = B3.index('lucide lucide-%s ' % old); a = B3.rindex('<svg', 0, i); b = B3.index('</svg>', i)
    tag = B3[a:B3.index('>', a)+1].replace('lucide-%s ' % old, 'lucide-%s ' % name)
    B3 = B3[:a] + tag + paths + B3[b:]

B1, B2, B3, B4, B5, B6, B7, B8, B9, TOOLS = [tidy(b) for b in (B1, B2, B3, B4, B5, B6, B7, B8, B9, TOOLS)]

# ---------------------------------------------------------------- new head
marks = json.load(open(os.path.join(B, 'parts', 'chart_marks.json')))
head_meta = '\n'.join(L[19:41])  # lines 20..41: duplicate description, agent meta, theme colour, icons, og, twitter, canonical
head_meta = head_meta.replace('<meta name="description" content="Sowld is developing autonomous robotic systems that learn through physical experimentation, to understand how objects behave, interact and fail.">\n', '', 1)
head_meta = head_meta.replace('<meta name="theme-color" content="#07060f">', '<meta name="theme-color" content="#04070d">')
assert '#04070d' in head_meta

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
</head>''' % (L[6], L[7], big_css, mini(P('sx.css')) + mini(P('open.css')).replace('LQIP', P('lqip.txt').strip()), detect + '\n<script>' + P('viewport.js').strip() + '</script>\n<script>' + P('fonts.js').strip() + '</script>', lite_css, head_meta)

# ---------------------------------------------------------------- new header
MARK = '<svg viewBox="0 0 100 90" width="26" height="26" aria-hidden="true" focusable="false"><g fill="none" stroke="currentColor" stroke-width="10.5" stroke-linecap="round"><path d="M66 17.5H35a18.5 18.5 0 0 0 0 37h20"/><path d="M39 36h19a18 18 0 0 1 0 36H28"/></g><circle cx="79" cy="17.5" r="5.3" fill="currentColor"/><circle cx="15" cy="72.5" r="5.3" fill="currentColor"/></svg>'
LOGO = '<a class="sx-logo" href="#top" aria-label="Sowld, back to the top">%s<b><span>SOWLD</span><span>PHYSICAL INTELLIGENCE</span></b></a>' % MARK
header = '''<header class="sx-hd"><div class="sx-hd-in">%s<nav class="sx-nav" aria-label="Main"><a href="#film">The film</a><a href="#system">How it works</a><a href="#experiment">One experiment</a><a href="#models">What it learns</a><a href="#plans">Partners</a><a href="#faq">Questions</a></nav><a class="sx-pill sx-pill-l sx-hd-cta" href="#agent">Talk to us</a><button class="sx-burger" type="button" aria-label="Open menu"><i aria-hidden="true"></i></button></div></header>''' % LOGO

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
<div class="sx-ctas"><a class="sx-pill sx-pill-l" href="#agent">Talk to us</a><a class="sx-pill sx-pill-o" href="#film" data-film>PLAY_ICONWatch the film</a></div>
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
<div class="sx-film-row"><p>A concept film: every image is a render and the data is illustrative. The first experiment cell is in development in Barcelona.</p><button class="sx-film-hold" type="button" aria-label="Pause the film"><i aria-hidden="true"></i></button></div>
<p class="sx-vh" id="sx-film-s">%s</p>
</section>''' % (PLAY, FILM_SAYS)

thesis = '''<section class="sx-thesis" id="thesis" aria-labelledby="sx-thesis-t">
<div class="sx-wrap sx-thesis-grid">
<div class="sx-stack sx-rv"><figure class="sx-ph sx-ph-a"><img src="img/8438966.webp" alt="A robot hand holding a flower without crushing it" width="1200" height="801" loading="lazy" decoding="async"></figure><figure class="sx-ph sx-ph-b"><img src="img/3913017.webp" alt="An engineer checking a 3D model on screen" width="700" height="467" loading="lazy" decoding="async"></figure><p class="sx-cap">Stock photos, for illustration.</p></div>
<div class="sx-copy sx-rv">
<p class="sx-eyebrow">The thesis</p>
<h2 class="sx-h2" id="sx-thesis-t">Physical knowledge, <em>learned first hand.</em></h2>
<p class="sx-p">Sowld is developing autonomous robotic systems that learn through physical experimentation. Our approach combines robotic hardware, machine learning and multimodal sensing to understand how objects behave, interact and fail under real-world conditions.</p>
<p class="sx-p">Our goal is to enable machines to acquire physical knowledge independently. The experiment cell that will run these experiments is being designed in Barcelona.</p>
<a class="sx-pill sx-pill-o" href="#system">How it works</a>
</div>
</div>
</section>'''

tri = '''<section class="sx-tri" id="system" aria-labelledby="sx-tri-t">
<div class="sx-tri-pin">
<figure class="sx-tri-col sx-tri-l"><img src="img/3862131.webp" alt="" width="700" height="1049" loading="lazy" decoding="async"></figure>
<figure class="sx-tri-col sx-tri-c"><img src="img/8438923.webp" alt="A robot arm at a chess board, next to a person" width="1200" height="801" loading="lazy" decoding="async"></figure>
<figure class="sx-tri-col sx-tri-r"><img src="img/8294600.webp" alt="" width="935" height="1400" loading="lazy" decoding="async"></figure>
<div class="sx-tri-shade" aria-hidden="true"></div>
<div class="sx-tri-txt"><p class="sx-eyebrow">How it works</p><h2 class="sx-h2" id="sx-tri-t">It touches. It measures. <em>It learns how the world behaves.</em></h2></div>
<p class="sx-tri-cap">Stock photos, for illustration.</p>
</div>
</section>'''

mani = '''<section class="sx-mani" aria-labelledby="sx-mani-t">
<div class="sx-wrap sx-mani-grid">
<div class="sx-mani-l sx-rv"><p class="sx-eyebrow">What Sowld is</p><h2 class="sx-h2" id="sx-mani-t">Not a robot <em>for one job.</em></h2><p class="sx-p">Sowld does not build a robot for one task. It builds the physical intelligence every robot needs.</p></div>
<div class="sx-mani-r">
<p class="sx-hl">It <b>touches, pushes and grasps</b> real objects, and measures what happens.</p>
<p class="sx-hl">It learns how they <b>behave, interact and fail</b>, from experiments it runs on its own.</p>
<p class="sx-hl"><b>Failures are data:</b> the part that demonstrations never show.</p>
<p class="sx-eyebrow">The goal</p>
<p class="sx-hl">Machines that <b>acquire physical knowledge</b> independently.</p>
<p class="sx-hl">Others scale by recording more people. <b>Sowld scales by running more experiments.</b></p>
</div>
</div>
</section>'''

def mk(cls, key, em, b):
    l, p = marks['l'][key], marks['p'][key]
    return '<div class="sx-mk %s" style="--x:%.2f%%;--y:%.2f%%;--xp:%.2f%%;--yp:%.2f%%"><i></i><span><em>%s</em><b>%s</b></span></div>' % (cls, l[0], l[1], p[0], p[1], em, b)

exp = '''<section class="sx-exp" id="experiment" aria-labelledby="sx-exp-t">
<div class="sx-wrap sx-exp-head sx-rv"><p class="sx-eyebrow">One experiment</p><h2 class="sx-h2" id="sx-exp-t">From first contact <em>to the slip.</em></h2><p class="sx-p">The arm grasps a soft pouch and tilts it until it slips. Force, touch, sound and vision are recorded all the way, and the model's prediction is checked against what really happened.</p></div>
<figure class="sx-chart" role="img" aria-label="Illustrative chart of one experiment: the grasp moves through force space from first contact to the slip at 4.1 newtons, beyond the 3.6 newtons the model predicted."><div class="sx-chart-box">%s%s%s%s</div>
<dl class="sx-card"><div><dt>In contact</dt><dd>~1.3 s</dd><small>first contact to slip</small></div><div><dt>Slip force</dt><dd>4.1 N</dd><small>the model predicted 3.6 N</small></div><div><dt>Friction</dt><dd>μ 0.38 ± 0.03</dd><small>pouch on the fingertip pads</small></div></dl>
</figure>
<p class="sx-note sx-wrap">Illustrative readout of the planned experiment cell. Values show the format, not results.</p>
</section>''' % (P('chart_l.svg'), P('chart_p.svg'), mk('sx-mk-start', 'start', 'First contact', 'EXP 0142 · SOFT POUCH, 220 G'), mk('sx-mk-slip', 'slip', 'Slip detected', '4.1 N · T 1.32 S'))

COL = '<div class="sp-cv-col mx-auto flex w-full max-w-5xl flex-col gap-12 sm:gap-20 lg:gap-24">'
light1 = '<div class="sx-paper">%s%s%s%s</div></div>' % (COL, B3, B2, B1)
mist = '<div class="sx-mist">%s<div class="mx-auto w-full max-w-5xl">%s</div></div>' % (P('topo.svg'), B4)
night1 = '<div class="sx-night-sec sp-night"><div class="mx-auto w-full max-w-5xl">%s</div></div>' % B5
light2 = '<div class="sx-paper">%s%s%s</div><div class="sx-tools">%s</div></div>' % (COL, B6, B8, TOOLS)
cta = '''<section class="sx-cta" aria-labelledby="sx-cta-t">
<img class="sx-cta-img" src="img/8438970.webp" alt="A robot arm handing a flower to a person" width="1200" height="801" loading="lazy" decoding="async">
<div class="sx-cta-in sx-rv"><p class="sx-eyebrow">Research partners</p><h2 class="sx-h2" id="sx-cta-t">Run the first experiments <em>with us.</em></h2>
<div class="sx-glass"><div><span>First experiment cell</span><b>Barcelona, 2027</b><small>Target: first half of the year</small></div><div><p>We are looking for the first research partners: robot makers and AI labs with objects their robots struggle with.</p><a class="sx-pill sx-pill-l" href="#agent">Become a research partner</a></div></div>
</div>
</section>'''
night2 = '<div class="sx-night-sec sp-night"><div class="mx-auto flex w-full max-w-5xl flex-col gap-20 sm:gap-28">%s%s</div></div>' % (B7, B9)

footer = '''<footer class="sx-ft">
<div class="sx-ft-in">
<div>%s<p class="sx-ft-claim">Engineering machines that discover physical reality.</p></div>
<div><h3>Navigation</h3><ul><li><a href="#film">The film</a></li><li><a href="#system">How it works</a></li><li><a href="#experiment">One experiment</a></li><li><a href="#ambassador-point">Four steps</a></li><li><a href="#models">What it learns</a></li><li><a href="#places">Who it is for</a></li><li><a href="#plans">Partners</a></li><li><a href="#faq">Questions</a></li></ul></div>
<div><h3>Contact</h3><ul><li><a href="mailto:sowld.team@gmail.com">sowld.team@gmail.com</a></li><li><a href="#agent">Talk to us</a></li><li><a href="#agent">Careers</a></li><li><span>Barcelona</span></li></ul></div>
<div><h3>Credits</h3><ul><li><span>Earth: NASA Visible Earth, Blue Marble</span></li><li><span>Night lights and clouds: Solar System Scope, CC BY 4.0</span></li><li><span>Photos: stock, for illustration</span></li></ul></div>
</div>
<div class="sx-ft-base"><p>© 2026 Sowld. All rights reserved.</p><p>Sowld is in development. Numbers on this site are design targets or illustrations, not results.</p></div>
</footer>''' % LOGO.replace('class="sx-logo"', 'class="sx-logo"')

body = '\n'.join(['<body class="min-h-full">', header, '<main id="main">', hero, film, thesis, tri, mani, exp, light1, mist, night1, light2, cta, night2, '</main>', footer])

# ---------------------------------------------------------------- scripts
data_js = L[137]
main_js = '\n'.join(L[138:603])
# 1. the old hero (glass sphere) goes: the Earth replaces it
a = main_js.index('/* ---------- hero: glass sphere'); b = main_js.index('/* ---------- agent: particle sphere')
main_js = main_js[:a] + main_js[b:]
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
scripts = data_js + '\n' + main_js + '\n<script>' + earth_js + '\n' + P('sx.js') + '</script>'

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
