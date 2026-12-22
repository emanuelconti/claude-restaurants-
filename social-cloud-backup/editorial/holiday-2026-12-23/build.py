"""Holiday carousels of 23 December 2026 (owner, 22 December: three times the posts). Real Open Images photos (CC BY 2.0).

    python3 build.py <folder with the Open Images csv files and im/>      run from social-cloud-backup/
"""
import csv, json, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'editor-kit'))
import photo_carousel as pc
pc.BRANDS['sp']['mark'] = Path(__file__).parent / 'socialperks-icon-512.png'  # the app icon served by socialperkses.com
OI = Path(sys.argv[1]); DAY = '2026-12-23'; SRC = Path('editorial/sources/2026-12-23-holiday')
S = json.loads((Path(__file__).parent / 'specs.json').read_text())
ids = {p.split('#')[0] for s in S for p in s['photos']}
info = {}
for f in ('val-img.csv', 'test-img.csv'):
    for r in csv.DictReader(open(OI / f)):
        if r['ImageID'] in ids: info[r['ImageID']] = r
assert ids == set(info), ids - set(info)
assert all('/by/2.0' in r['License'] for r in info.values())
(ROOT / SRC).mkdir(parents=True, exist_ok=True)
for i in ids: shutil.copy(OI / 'im' / f'{i}.jpg', ROOT / SRC / f'{i}.jpg')
for s in S:
    own = list(dict.fromkeys(p.split('#')[0] for p in s['photos']))
    names = list(dict.fromkeys(info[i]['Author'].strip() for i in own))
    lead = 'Fotos' if s['lang'] == 'es' else 'Photos'
    s = dict(s, layout='punch', photos=[str(ROOT / SRC / (p.split('#')[0] + '.jpg')) + ('#' + p.split('#')[1] if '#' in p else '') for p in s['photos']],
             caption=s['title'] + '\n\n' + s['body'] + f"\n\n{lead} (CC BY 2.0): " + ', '.join(names) + '.\n\n' + s['tags'],
             credits='Open Images (Flickr, CC BY 2.0): ' + '; '.join(f"{info[i]['Author'].strip()} {info[i]['OriginalLandingURL']}" for i in own))
    out = ROOT / 'queue' / {'sowld': 'sin', 'sp': 'sp'}[s['brand']] / DAY / f"carousel-{s['slot']}"
    pc.render(s, out)
    m = json.loads((out / 'carousel.json').read_text())
    m.update(date=DAY, slot=s['slot'], format=s['format'], layout='punch', points=s['points'],
             photo_sources=[p.replace(str(ROOT) + '/', '') for p in s['photos']])
    (out / 'carousel.json').write_text(json.dumps(m, indent=2, ensure_ascii=False) + '\n')
    print(out.relative_to(ROOT), len(m['slides']))
