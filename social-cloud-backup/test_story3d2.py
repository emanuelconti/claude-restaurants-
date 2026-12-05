"""videokit3d story3d-2: the GMS film 'a message across the bay' keeps the owner's video rules (27 November 2026)."""
import importlib.util, unittest
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('reel3d', HERE / 'videokit3d' / 'reel3d.py')
R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
TOPIC = dict(title='Making friends in your twenties and thirties', hook='New friends can come at any age.',
             points=[['Join a class'], ['Say yes to invites'], ['Be the one who asks'], ['Show up again'], ['Be patient']])


class Story(unittest.TestCase):
    def test_reel_length_and_beats(self):
        self.assertTrue(15 <= R.STORY_SECONDS <= 30)
        t = R.STORY_TIMES
        self.assertLess(t['depart'], t['arrive']); self.assertLess(t['arrive'], t['rise'])
        self.assertLess(t['rise'], t['wave2']); self.assertLess(t['wave2'], t['heart']); self.assertLess(t['heart'], t['end'])
        self.assertGreaterEqual(R.STORY_SECONDS - t['end'], 3.0)   # the brand end card stays readable
        for k in ('depart', 'rise', 'wave2', 'end'):                 # cuts land on bars of the music
            self.assertAlmostEqual(t[k] / (R.BEAT * 4) % 1, 0, places=6)

    def test_hook_from_frame_one_and_one_line_at_a_time(self):
        lines = R.story_lines(TOPIC, 'Enjoy the little things.')
        self.assertEqual(lines[0]['a'], 0.0)
        self.assertEqual(lines[0]['text'], TOPIC['hook'])
        self.assertTrue(3 <= len(lines) <= 6)
        for a, b in zip(lines, lines[1:]):
            self.assertLessEqual(a['b'], b['a'])                     # never two lines on screen together
        self.assertTrue(lines[-1]['msg']); self.assertLess(lines[-1]['b'], R.STORY_TIMES['end'])

    def test_long_hook_falls_back_to_title(self):
        t = dict(TOPIC, hook='x' * 60)
        self.assertEqual(R.story_lines(t, 'm')[0]['text'], TOPIC['title'])

    def test_scene_file_and_contact_sheet(self):
        html = (HERE / 'videokit3d' / 'story3d-2.html').read_text()
        self.assertIn('window.render', html); self.assertIn('window.ready = true', html)
        self.assertEqual(len(R.STORY_PICKS), 12)
        self.assertTrue(all(0 <= x < R.STORY_SECONDS for x in R.STORY_PICKS))

    def test_cards_are_real_message_hoodies_and_rotate(self):
        import json as J, tempfile
        cards = J.loads((HERE / 'videokit3d' / 'gms_cards.json').read_text())['cards']
        self.assertGreaterEqual(len({c['product'] for c in cards}), 4)
        # Shopify exposes current-store photos on both its CDN and the shop's
        # own /cdn/shop path. Keep the known store/domain boundary explicit.
        allowed = ('https://cdn.shopify.com/s/files/1/1052/5442/0827/',
                   'https://goodmessagestudio.com/cdn/shop/files/')
        self.assertTrue(all(c['url'].startswith(allowed) for c in cards))
        old = R.ROOT
        with tempfile.TemporaryDirectory() as d:
            R.ROOT = Path(d)
            first = R.pick_card(5)
            f = Path(d) / 'queue' / 'gms' / '2099-01-01' / 'reel-7'; f.mkdir(parents=True)
            (f / 'reel.json').write_text(J.dumps(dict(photos=[dict(card=first['key'])])))
            self.assertNotEqual(R.pick_card(5)['key'], first['key'])
        R.ROOT = old

    def test_gift_scene_story3d_3(self):
        html = (HERE / 'videokit3d' / 'story3d-3.html').read_text()
        self.assertIn('window.render', html); self.assertIn('window.ready = true', html)
        for g in R.GIFT_PALETTES.values():
            self.assertEqual(len(g['balloons']), 3)
            for k in ('top', 'horizon', 'duskTop', 'duskHorizon', 'sun', 'box', 'ribbon', 'wallA', 'wallB', 'wallC'):
                self.assertIn(k, g)
        self.assertIn('story3d-3.html', (HERE / 'videokit3d' / 'reel3d.py').read_text())

    def test_story3d_4_product_film(self):
        html = (HERE / 'videokit3d' / 'story3d-4.html').read_text()
        self.assertIn('window.render', html); self.assertIn('window.ready = true', html)
        self.assertNotIn('HEART', html); self.assertNotIn('heartMat', html)
        cards = __import__('json').loads((HERE / 'videokit3d' / 'gms_cards.json').read_text())['cards']
        self.assertTrue(all('handle' in c and 'detail' in c for c in cards))
        self.assertEqual({c['handle'] for c in cards}, set(R.S4_PALETTES))

    def test_no_heart_in_any_gms_film(self):
        for f in ('story3d.html', 'story3d-2.html', 'story3d-3.html'):
            self.assertIn('no hearts', (HERE / 'videokit3d' / f).read_text())

    def test_font_family_is_not_the_generic_serif_keyword(self):
        import re
        for f in (HERE / 'videokit3d').glob('*.html'):
            self.assertIsNone(re.search(r'font-family: Serif[;,]', f.read_text()), f.name)

    def test_scene_choice_learns_and_explores(self):
        import json as J, tempfile
        old = R.ROOT
        with tempfile.TemporaryDirectory() as d:
            R.ROOT = Path(d); posts = []
            for k, (sc, v) in enumerate([('story3d-3', 40)] * 3 + [('story3d-4', 5)] * 3):
                f = Path(d) / 'queue' / 'gms' / f'2026-11-1{k}' / 'reel-1'; f.mkdir(parents=True)
                (f / 'reel.json').write_text(J.dumps(dict(title=f'T{k}', scene=sc)))
                posts.append(dict(title=f'T{k} | x', stamp='2026-11-01T00:00:00Z', views=v))
            (Path(d) / 'performance').mkdir(); (Path(d) / 'performance' / 'gms.json').write_text(J.dumps(dict(channels=dict(youtube=dict(posts=posts)))))
            old_scenes = R.SCENES_GMS; R.SCENES_GMS = ['story3d-4', 'story3d-3']
            self.assertEqual(R.choose_scene('gms', 1)[0], 'story3d-3')
            self.assertIn('explore', R.choose_scene('gms', 3)[1])
            R.SCENES_GMS = old_scenes
            self.assertIn(R.choose_scene('gms', 3)[0], R.SCENES_GMS)
        R.ROOT = old

    def test_story_layout_is_not_learned_as_a_reel3d_layout(self):
        self.assertNotIn('story3d-2', R.LAYOUTS)


if __name__ == '__main__':
    unittest.main()
