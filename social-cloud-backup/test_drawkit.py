"""The drawn Reels (drawkit/): what can be checked with only numpy, without a voice, a browser or the network."""
import json
import re
import sys
import unittest
from pathlib import Path

KIT = Path(__file__).resolve().parent / 'drawkit'
sys.path.insert(0, str(KIT))
import drawkit  # noqa: E402
import soundtrack  # noqa: E402

SPECS = sorted((KIT / 'scenes').glob('*.json'))


def spoken_by_nobody(spec):
    """The seconds of a script as if every word lasted a third of a second."""
    t, lines = spec.get('lead', 0.12), {}
    for x in spec['say']:
        ws = [[w, round(t + i / 3, 3), round(t + (i + 1) / 3, 3)] for i, w in enumerate(x['text'].split())]
        lines[x['id']] = dict(a=t, b=ws[-1][2], words=ws)
        t = ws[-1][2] + x.get('pause', 0.2)
    return dict(total=t + spec.get('tail', 1), lines=lines)


class Drawkit(unittest.TestCase):
    def test_moments(self):
        times = dict(total=10, lines={'boil': dict(a=2.0, b=4.0, words=[['The', 2.0, 2.2], ['tongue,', 2.2, 4.0]])})
        for said, second in ((3, 3), ('1.5', 1.5), ('boil', 2), ('boil:0.5', 3), ('boil+0.2', 2.2), ('boil/tongue', 2.2), ('boil/tongue-0.1', 2.1), ('boil:1+0.5', 4.5), ('end-1', 9)):
            self.assertAlmostEqual(drawkit.moment(said, times), second, 6, said)
        with self.assertRaises(SystemExit):
            drawkit.moment('boil/water', times)

    def test_every_scene_is_complete(self):
        self.assertGreaterEqual(len(SPECS), 3)
        for f in SPECS:
            with self.subTest(f.name):
                spec = json.loads(f.read_text(encoding='utf-8'))
                times = spoken_by_nobody(spec)
                self.assertEqual(len(times['lines']), len(spec['say']), 'two sentences have the same id')
                self.assertTrue(spec['voice'].startswith('en-'), 'a synthetic voice speaks English only')
                for js in [f.with_suffix('.js'), *(f.parent / p for p in spec.get('parts', []))]:
                    self.assertTrue(js.exists(), js)
                for p in spec.get('pictures', {}).values():
                    self.assertTrue(p.startswith('../../editorial/sources/'), p)
                for x in spec['fx']:
                    self.assertIn(x['s'], soundtrack.NOISES)
                    a = drawkit.moment(x['at'], times)
                    self.assertLess(a, times['total'])
                    if 'to' in x:
                        self.assertGreater(drawkit.moment(x['to'], times), a, x)
                for at, style, chord in spec['music']['parts']:
                    drawkit.moment(at, times)
                    self.assertIn(style, soundtrack.STYLES)
                    self.assertEqual(len(soundtrack.chord(chord)), 3)

    def test_the_words_on_the_screen_are_few(self):
        """Section 0b of AUTOMATION_RULES.md: a hook of at most seven words, no caption under every sentence."""
        for f in SPECS:
            with self.subTest(f.name):
                self.assertLessEqual(len(json.loads(f.read_text(encoding='utf-8'))['title'].split()), 7)
                self.assertLessEqual(len(re.findall(r"\bwords\('", f.with_suffix('.js').read_text(encoding='utf-8'))), 7)

    def test_every_noise_is_a_sound(self):
        import numpy as np
        for name, make in soundtrack.NOISES.items():
            if name in ('make', 'music', 'room', 'pad', 'pluck', 'kick', 'chord', 'hz'):
                continue
            with self.subTest(name):
                y = make(d=0.4)
                self.assertTrue(np.isfinite(y).all())
                self.assertGreater(np.abs(y).max(), 0.01)
                self.assertLess(np.abs(y).max(), 4)

    def test_music_follows_the_parts(self):
        import numpy as np
        times = dict(total=4.0, lines={'a': dict(a=0.1, b=1.0, words=[['a', 0.1, 1.0]]), 'b': dict(a=2.0, b=3.0, words=[['b', 2.0, 3.0]])})
        y = soundtrack.music(dict(bpm=120, parts=[['a', 'tense', 'Dm'], ['b', 'none', 'Dm']]), 4.0, drawkit.moment, times)
        self.assertEqual(y.shape, (2, 4 * soundtrack.SR))
        self.assertGreater(np.abs(y[:, :soundtrack.SR]).max(), 5 * np.abs(y[:, int(3.4 * soundtrack.SR):]).max())


if __name__ == '__main__':
    unittest.main()
