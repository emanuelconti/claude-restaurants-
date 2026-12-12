"""Owner, 12 December 2026: Reel captions follow the spoken words."""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / 'videokit3d'))
try:
    import voicestory
except ModuleNotFoundError:  # numpy/soundfile missing on a bare runner
    voicestory = None


@unittest.skipIf(voicestory is None, 'voicestory deps missing')
class AlignCaps(unittest.TestCase):
    def test_caption_starts_on_its_word(self):
        words = [(0.0, 'The'), (0.3, 'ones'), (0.6, 'a'), (0.7, 'friend'), (1.0, 'sent'), (1.3, 'were'),
                 (1.5, 'worth'), (1.9, 'at'), (2.0, 'least'), (2.3, 'sixteen'), (2.8, 'percent'), (3.2, 'more.')]
        out = voicestory.align_caps(['The ones', 'worth', 'at least', '16% more.'], words, 3.6, 10.0)
        self.assertEqual(out[0][0], 10.0)
        self.assertAlmostEqual(out[1][0], 11.5)
        self.assertAlmostEqual(out[2][0], 11.9)
        self.assertTrue(all(a[0] < b[0] for a, b in zip(out, out[1:])))
        self.assertAlmostEqual(out[-1][1], 13.72)

    def test_repeated_word_is_not_taken_twice(self):
        words = [(0.0, 'About'), (0.4, 'as'), (0.6, 'strong'), (1.0, 'as'), (1.2, 'quitting'), (1.7, 'smoking.')]
        out = voicestory.align_caps(['About as strong', 'as quitting', 'smoking.'], words, 2.3, 0.0)
        self.assertAlmostEqual(out[1][0], 1.0)
        self.assertAlmostEqual(out[2][0], 1.7)

    def test_no_word_timings_falls_back_in_order(self):
        out = voicestory.align_caps(['one', 'two words', 'three'], [], 2.0, 0.0)
        self.assertEqual([round(a, 2) for a, _ in out], [0.0, 0.5, 1.5])


if __name__ == '__main__':
    unittest.main()
