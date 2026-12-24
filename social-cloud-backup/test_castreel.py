"""Cast Reels (owner, 24 December 2026): captions follow the voice, a clip that says something else is refused, AI is declared."""
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def tool():
    spec = importlib.util.spec_from_file_location('castreel', ROOT / 'videokit3d' / 'castreel.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def heard(text, start=0.5, step=0.3):
    return [(start + k * step, start + (k + 1) * step, w) for k, w in enumerate(text.split())]


class CastReel(unittest.TestCase):
    LINE = 'It worked yesterday. I swear. I touched nothing at all today.'

    def test_a_word_heard_wrong_keeps_its_written_form_and_its_moment(self):
        C = tool()
        placed, alike = C.place(self.LINE, heard(self.LINE.replace('swear', 'square')))
        self.assertGreater(alike, C.SAME)
        self.assertEqual([w for _, _, w in placed], self.LINE.split())
        self.assertTrue(all(a[1] <= b[0] + 1e-6 for a, b in zip(placed, placed[1:])))

    def test_a_clip_that_says_something_else_is_refused(self):
        C = tool()
        spec = dict(brand='sin', title='x', hook={'text': 'x', 'to': 9}, cta='Tag him',
                    clips=[{'file': 'a.mp4', 'say': self.LINE}, {'file': 'b.mp4', 'say': self.LINE}])
        film, wrong = C.plan(spec, [heard(self.LINE, step=0.4), heard(self.LINE, step=0.4)], [(720, 1280, 8.0)] * 2)
        self.assertEqual(wrong, [])
        self.assertEqual(len(film['shots']), 2)
        self.assertLessEqual(film['hook']['to'], film['shots'][1]['at'])        # title and request never overlap
        self.assertTrue(all(x['at'] < x['to'] <= film['seconds'] + 0.001 for x in film['texts']))
        _, wrong = C.plan(spec, [heard('hello there my friend'), heard(self.LINE)], [(720, 1280, 8.0)] * 2)
        self.assertIn('generate it again', wrong[0])

    def test_every_brief_is_complete(self):
        for f in sorted((ROOT / 'editorial' / 'cast').glob('*.json')):
            b = json.loads(f.read_text(encoding='utf-8'))
            self.assertIn(b['brand'], ('sp', 'sin', 'gms'), f.name)
            self.assertLessEqual(len(b['title'].split()), 9, f.name)
            self.assertTrue(2 <= len(b['clips']) <= 4, f.name)
            for c in b['clips']:
                self.assertIn(c['seconds'], (4, 6, 8), f.name)
                self.assertLessEqual(len(c['say'].split()), c['seconds'] * 2.8, (f.name, c['say']))
                self.assertLess(c['person'], len(b['people']), f.name)
            self.assertNotIn('\u2014', f.read_text(encoding='utf-8'), f.name)

    def test_the_item_tools_pass_the_ai_flag_on(self):
        for name in ('europe_photo_item.py', 'gms_photo_item.py'):
            self.assertIn("{'ai_generated': True} if spec.get('ai_generated')", (ROOT / 'editor-kit' / name).read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()
