"""A narrowed editor pool must cover the whole film, not just its lead photo."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SOURCE = Path(__file__).parent / 'videokit3d/reel3d.py'
spec = importlib.util.spec_from_file_location('reviewed_film_renderer', SOURCE)
renderer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(renderer)


class StopBeforeRendering(Exception):
    pass


class ReviewedFilmPool(unittest.TestCase):
    def test_inaccessible_cloud_trust_path_keeps_verified_system_defaults(self):
        with patch.object(renderer.Path, 'is_file', side_effect=PermissionError('root directory')):
            self.assertIsNone(renderer.default_ca_bundle())
        with patch.object(renderer.Path, 'is_file', return_value=False):
            self.assertIsNone(renderer.default_ca_bundle())
        with patch.object(renderer.Path, 'is_file', return_value=True):
            self.assertEqual(renderer.default_ca_bundle(), '/root/.ccr/ca-bundle.crt')

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.cards = [dict(key=str(n), product='design-' + str(n // 2),
                           handle='you-are-not-alone-hoodie', message='A kind message',
                           url='https://example.test/photo-' + str(n) + '.jpg',
                           detail=dict(zoom=1.5, x=50, y=50), hero=n % 2 == 0)
                      for n in range(7)]
        (self.root / 'gms_cards.json').write_text(json.dumps({'cards': self.cards}))
        self.here = patch.object(renderer, 'HERE', self.root)
        self.here.start()
        self.addCleanup(self.here.stop)

    def test_default_registry_is_preserved(self):
        self.assertEqual(renderer.reviewed_card_pool(), self.cards)

    def test_unknown_duplicate_small_or_outside_lead_fails(self):
        for keys, lead in [(['0', '1', '2', 'missing'], None),
                           (['0', '1', '2', '2'], None),
                           (['0', '1'], None),
                           (['0', '1', '2', '3'], '6')]:
            with self.subTest(keys=keys, lead=lead), self.assertRaises(ValueError):
                renderer.reviewed_card_pool(keys, lead)

    def test_mosaic_and_all_scene_images_stay_inside_reviewed_pool(self):
        key = 'gms-2099-01-01-1'
        (self.root / 'queue.json').write_text(json.dumps([
            dict(id=key, brand='gms', slot=1, date='2099-01-01', title='A kind film')]))
        (self.root / 'gms_catalog.json').write_text(json.dumps({'everyday': [
            dict(title='Unreviewed item', images=['https://example.test/unreviewed.jpg'])]}))
        cache = self.root / 'cache'
        cache.mkdir()
        fetched = []

        def fetch(url, path):
            fetched.append(url)
            return path

        selected = [str(n) for n in range(6)]
        with patch.object(renderer, 'ROOT', self.root), patch.object(renderer, 'VK', cache), \
             patch.object(renderer, 'topic_for', return_value=dict(hook='A kind film', points=[['One point']] * 5)), \
             patch.object(renderer, 'shop_price', return_value=('A real product', 'S$69')), \
             patch.object(renderer, 'fetch', side_effect=fetch), \
             patch.object(renderer.subprocess, 'Popen', side_effect=StopBeforeRendering):
            with self.assertRaises(StopBeforeRendering):
                renderer.make_story4(key, card_keys=selected, lead_key='0')
        self.assertEqual(set(fetched), {c['url'] for c in self.cards[:6]})
        config = json.loads((cache / 'cfg' / (key + '.json')).read_text())
        self.assertEqual({Path(p).name for p in config['images']}, {n + '.jpg' for n in selected})
        for scene in config['scenes']:
            photos = scene.get('photos', []) + ([scene['photo']] if 'photo' in scene else [])
            self.assertTrue(all(Path(p['src']).stem in selected for p in photos))


if __name__ == '__main__':
    unittest.main()
