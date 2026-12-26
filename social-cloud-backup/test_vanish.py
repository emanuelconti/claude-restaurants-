"""vanish.py: people of a still shot who go and come back. Paper people again, no model needed."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'editor-kit' / 'film'))
import vanish as v  # noqa: E402


class Vanish(unittest.TestCase):
    def test_two_hands_that_touch_stay_two(self):
        m = np.zeros((100, 200), bool)
        m[20:90, 20:40] = m[20:90, 160:180] = True          # two trunks
        m[40:46, 40:160] = True                              # one arm each, hand in hand in the middle
        who = v.whose(m, [[20, 20, 40, 90], [160, 20, 180, 90]])
        self.assertEqual((who[42, 60], who[42, 140]), (1, 2))
        self.assertEqual((who[0, 0], who[60, 30], who[60, 170]), (0, 1, 2))
        self.assertEqual(int((who > 0).sum()), int(m.sum()))

    def test_somebody_is_there_between_two_seconds(self):
        self.assertTrue(v.there([[0, 1], [3, 4]], 0.5))
        self.assertFalse(v.there([[0, 1], [3, 4]], 1.0))
        self.assertTrue(v.there([[0, 1], [3, 4]], 3.0))

    @unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'), 'needs ffmpeg')
    def test_who_goes_leaves_the_place_as_it_was(self):
        d = Path(tempfile.mkdtemp())
        try:
            film = np.full((240, 320, 3), 200, np.uint8)
            film[60:200, 60:100] = (200, 20, 20)
            film[60:200, 220:260] = (20, 20, 200)
            Image.fromarray(film).save(d / 'a.png')
            subprocess.run(['ffmpeg', '-v', 'error', '-loop', '1', '-i', str(d / 'a.png'), '-t', '1', '-r', '10', '-pix_fmt', 'yuv444p', '-c:v', 'libx264', '-qp', '0', str(d / 'a.mp4')], check=True)
            shot = d / 'vanish' / 'two'
            shot.mkdir(parents=True)
            who = np.zeros((240, 320), np.uint8)
            who[60:200, 60:100], who[60:200, 220:260] = 1, 2
            np.savez_compressed(shot / 'who.npz', **{str(i): who for i in range(0, 10, 2)})
            Image.new('RGB', (320, 240), (200, 200, 200)).save(shot / 'place.png')
            (shot / 'shot.json').write_text(json.dumps(dict(name='two', clip=str(d / 'a.mp4'), box=[0, 0, 320, 240], people=[], fps=10, frames=10)))
            scene = dict(shot='two', seconds=0.5, crop=[0, 0, 320, 240], people=[[[0, 0.2]], [[0, 1]]])
            with patch.object(v, 'HOME', d / 'vanish'):
                got = dict(v.stretch((scene, 0, 15, None, {0, 14})))
            self.assertEqual(sorted(got), [0, 14])
            red = lambda im: im.getpixel((270, 1040))  # noqa: E731
            blue = got[14].getpixel((810, 1040))
            self.assertGreater(red(got[0])[0] - red(got[0])[1], 100)            # the red one at the start
            self.assertLess(max(red(got[14])) - min(red(got[14])), 25)          # then only the grey place
            self.assertGreater(blue[2] - blue[0], 100)                          # the blue one never moved
        finally:
            shutil.rmtree(d)


if __name__ == '__main__':
    unittest.main()
