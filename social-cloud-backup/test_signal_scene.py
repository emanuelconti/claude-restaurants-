"""The drawn scene of an "Explained" Reel: its sound follows the clock of the picture (videokit3d/signal_scene.py)."""
import json
import sys
import tempfile
import unittest
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'videokit3d'))
import signal_scene as S  # noqa: E402


class SignalScene(unittest.TestCase):
    def test_the_sound_rings_when_the_message_leaves_arrives_and_comes_back(self):
        with tempfile.TemporaryDirectory() as t:
            Path(t, 's.json').write_text(json.dumps({'up': 2.0, 'hold': 0.5, 'back': 1.0}), encoding='utf-8')
            S.sound(f'{t}/s.json', f'{t}/s.wav', rate=8000)
            with wave.open(f'{t}/s.wav') as f:
                rate, x = f.getframerate(), np.frombuffer(f.readframes(f.getnframes()), '<i2').astype(float) / 32768
        self.assertEqual((rate, round(len(x) / rate, 2)), (8000, 4.1))  # up + hold + back and the last ring
        loud = lambda a, b: float(np.abs(x[int(a * rate):int(b * rate)]).max())
        for start in (0.0, 2.0, 3.48):
            self.assertGreater(loud(start, start + 0.1), 0.15, start)
        self.assertLess(loud(2.45, 2.55), loud(2.0, 2.1) / 2)  # quiet again before it leaves
        self.assertLessEqual(float(np.abs(x).max()), 1.0)

    def test_pigment_cannot_be_recaptured_before_the_new_cell_arrives(self):
        with tempfile.TemporaryDirectory() as t:
            path = Path(t, 'scene.json')
            path.write_text(json.dumps(dict(kind='pigment_cycle', release=5, arrive=8, captured=7)))
            with self.assertRaisesRegex(ValueError, 'release < arrive < captured'):
                S.main(path, Path(t, 'bad.mp4'))
            self.assertFalse(Path(t, 'bad.mp4').exists())

    def test_pigment_clip_lasts_through_every_cut(self):
        film = HERE / 'editorial/real-footage/tattoo-relay-codex.json'
        if not film.exists():
            self.skipTest('the specs are not in this small clone')
        scene = json.loads((HERE / 'videokit3d/examples/pigment-cycle.json').read_text())
        spec = json.loads(film.read_text())
        shots = spec['shots']
        ends = [s['at'] for s in shots[1:]] + [spec['texts'][-1]['to'] + .05]
        cuts = [(s['from'], s['from'] + (end - s['at']) * s.get('speed', 1))
                for s, end in zip(shots, ends) if s.get('clip') == 'pigment-cycle.mp4']
        self.assertTrue(cuts)
        self.assertTrue(all(0 <= start < end <= scene['seconds'] for start, end in cuts))
        for phase in ('release', 'arrive', 'captured'):
            self.assertTrue(any(start <= scene[phase] <= end for start, end in cuts), phase)

    def test_the_clock_says_what_the_voice_says(self):
        keys = json.loads((HERE / 'videokit3d/examples/signal-mars.json').read_text(encoding='utf-8'))['clock']
        for second, minutes in ((0, 0), (1.92, 1), (2.7, 5), (3.35, 10), (5.35, 22), (9, 22)):
            self.assertAlmostEqual(S.minutes_at(keys, second), minutes, delta=0.1, msg=second)
        shown = [S.minutes_at(keys, k / 30) for k in range(170)]
        self.assertEqual(shown, sorted(shown))  # a clock never goes back

    @unittest.skipUnless((HERE / 'editorial/real-footage/joystick.json').exists(), 'the specs are not in this small clone')
    def test_the_ready_scene_can_be_drawn_again_by_anyone(self):
        scene = json.loads((HERE / 'videokit3d/examples/signal-mars.json').read_text(encoding='utf-8'))
        self.assertEqual({scene['from'], scene['to']}, {p.rsplit('/', 1)[1].replace('~large', '') for p in scene['photos']})
        spec = json.loads((HERE / 'editorial/real-footage/joystick.json').read_text(encoding='utf-8'))
        self.assertIn('signal.mp4', [s.get('clip') for s in spec['shots']])
        ends = max(s['to'] for s in spec['sound'] if s['clip'] == 'signal.wav')
        self.assertLessEqual(ends, scene['up'] + scene['hold'] + scene['back'] + 0.6)


if __name__ == '__main__':
    unittest.main()
