"""Owner, 13 December 2026: more animated voiced Reels, the paper layout (voicepaper.html)."""
import json, re, unittest
from pathlib import Path

VK = Path(__file__).resolve().parent / 'videokit3d'


class PaperLayout(unittest.TestCase):
    def test_story_kinds_are_drawn(self):
        html = (VK / 'voicepaper.html').read_text()
        known = set(re.search(r"\[('stamp'[^\]]+)\]\.includes\(k\)", html).group(1).replace("'", '').replace(' ', '').split(','))
        for path in VK.glob('stories/*.json'):
            spec = json.loads(path.read_text())
            if spec.get('layout') != 'paper':
                continue
            self.assertTrue(spec.get('sources'), f'{path.name}: every fact needs a source')
            self.assertEqual(spec.get('engine', 'edge'), 'edge', f'{path.name}: published Reels use the Microsoft voice')
            for b in spec['beats']:
                self.assertIn(b['kind'], known, f'{path.name}: kind {b["kind"]} has no paper scene')
                self.assertTrue(b.get('say') and b.get('caps'), f'{path.name}: a beat needs words and captions')

    def test_fonts_ship_with_the_kit(self):
        for f in ('InstrumentSerif-Italic.ttf', 'BigShoulders-Bold.ttf', 'GeistMono-Regular.ttf'):
            self.assertTrue((VK / 'fonts' / f).is_file(), f)

    def test_voicestory_picks_the_page(self):
        src = (VK / 'voicestory.py').read_text()
        self.assertIn("'voicepaper.html' if spec.get('layout') == 'paper'", src)


if __name__ == '__main__':
    unittest.main()
