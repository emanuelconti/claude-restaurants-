"""clones.py: the people of our own photos in a scene. Two people made of paper stand in for them here."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'editor-kit' / 'film'))
import clones as c  # noqa: E402


def paper_people(folder):
    who = {}
    for key, colour in (('stranger-red', (220, 0, 0)), ('stranger-blue', (0, 0, 220))):
        im = Image.new('RGBA', (400, 500), (0, 0, 0, 0))
        ImageDraw.Draw(im).rectangle([100, 50, 300, 499], fill=colour + (255,))
        im.save(folder / f'{key}.webp', lossless=True)
        who[key] = dict(product='Paper', message='Hi.', handle='paper', colour='Red', print=[0.3, 0.4, 0.7, 0.6], cut=['bottom'], level=0, size=[400, 500], px=160)
    (folder / 'people.json').write_text(json.dumps(who), encoding='utf-8')


class Clones(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        paper_people(self.dir)
        self.stop = patch.object(c, 'PEOPLE', self.dir)
        self.stop.start()
        c.cutout.cache_clear()
        c.small.cache_clear()

    def tearDown(self):
        self.stop.stop()
        shutil.rmtree(self.dir)

    def scene(self, **k):
        return dict(dict(seconds=0.4, back=dict(color=[255, 255, 255]), camera=[[0, 1.0]], grain=0,
                         people=[dict(who='stranger-red', x=0.5, y=0.5, print=0.4, shadow=0)]), **k)

    def test_the_print_is_the_measure(self):
        fr = c.picture(self.scene(), 0, next(c.places(self.scene())), None)
        self.assertEqual(fr.size, (1080, 1920))
        self.assertGreater(fr.getpixel((540, 960))[0], 200)           # the middle of the print is at x, y
        self.assertEqual(fr.getpixel((540, 960))[2] < 40, True)
        self.assertEqual(fr.getpixel((60, 960)), (255, 255, 255))     # and nobody where there is nobody
        wide = [x for x in range(1080) if fr.getpixel((x, 960))[2] < 60]
        self.assertAlmostEqual((wide[-1] - wide[0]) / 1080, 0.4 * 0.5 / 0.4, delta=0.02)   # the print is 0.4 of the frame, the body 1.25 prints

    def test_people_come_and_go(self):
        people = [dict(who='stranger-red', x=0.5), dict(who='stranger-blue', x=0.2, at=1, to=2, **{'in': 'split', 'out': 'pop'}, of=0)]
        self.assertIsNone(c.spot(people, 1, 0.9))
        first, later = c.spot(people, 1, 1.0), c.spot(people, 1, 1.6)
        self.assertGreater(first[0], 0.3)                              # it comes out of the first one
        self.assertAlmostEqual(later[0], 0.2)
        self.assertEqual(later[3], 1.0)
        self.assertLess(c.spot(people, 1, 1.97)[3], 0.5)               # and fades while it goes
        self.assertIsNone(c.spot(people, 1, 2.0))

    def test_the_end_of_a_photo_is_told(self):
        self.assertIn('bottom', c.shown_edges(self.scene())[0])
        low = self.scene(people=[dict(who='stranger-red', x=0.5, y=0.9, print=0.8)])
        self.assertEqual(c.shown_edges(low), [])
        hidden = self.scene(people=[dict(who='stranger-red', x=0.5, y=0.5, print=0.4, hidden=['bottom'])])
        self.assertEqual(c.shown_edges(hidden), [])

    def test_the_line_being_read_stays_in_the_light(self):
        s = self.scene(seconds=2, people=[dict(who='stranger-red', x=0.5, y=0.5, print=0.4, shadow=0, read=[[0, 2, 1]])])
        fr = c.picture(s, 30, next(c.places(s)), None)
        first, last = fr.getpixel((540, 960 - 160))[0], fr.getpixel((540, 960 + 100))[0]
        self.assertGreater(first, last + 60)

    def test_everybody_real_has_picture_page_and_print(self):
        real = HERE / 'videokit3d' / 'people'
        who = json.loads((real / 'people.json').read_text(encoding='utf-8'))
        cards = json.loads((HERE / 'videokit3d' / 'gms_cards.json').read_text(encoding='utf-8'))
        pages = {x['handle'] for x in cards['cards']}
        for key, p in who.items():
            self.assertTrue((real / f'{key}.webp').exists(), key)
            self.assertIn(p['handle'], pages, key)                     # never an excluded hoodie
            x0, y0, x1, y1 = p['print']
            self.assertTrue(0 <= x0 < x1 <= 1 and 0 <= y0 < y1 <= 1, key)
            self.assertEqual((real / f'{key}-place.webp').exists(), p.get('place', True), key)

    @unittest.skipUnless(shutil.which('ffmpeg'), 'needs ffmpeg')
    def test_a_scene_becomes_a_clip_with_its_sounds(self):
        s = self.scene(people=[dict(who='stranger-red', x=0.5, y=0.5, print=0.4), dict(who='stranger-blue', x=0.8, y=0.5, print=0.3, at=0.1, **{'in': 'pop'})], weather=dict(rain=0.5), flash=[0.2])
        out = self.dir / 'a.mp4'
        with patch.dict(os.environ, {'PEOPLE': str(self.dir)}):
            c.render(s, out)
        self.assertGreater(out.stat().st_size, 5000)
        if shutil.which('ffprobe'):
            seen = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,width,height', '-of', 'csv=p=0', str(out)], capture_output=True, text=True).stdout
            self.assertIn('video,1080,1920', seen)
            self.assertIn('audio', seen)


if __name__ == '__main__':
    unittest.main()
