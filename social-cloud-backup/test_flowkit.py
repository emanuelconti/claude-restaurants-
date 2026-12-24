"""flowkit (owner, 24 December 2026): captions follow the voice, a clip that says something else is refused,
and Reels with AI-made people reach every network that can declare them."""
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def tool():
    spec = importlib.util.spec_from_file_location('flowkit_assemble', ROOT / 'flowkit' / 'assemble.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def heard(text, step=0.3):
    return [dict(w=w, a=k * step, b=(k + 1) * step) for k, w in enumerate(text.split())]


class Flowkit(unittest.TestCase):
    LINE = 'It worked yesterday. I swear. I touched nothing at all today.'

    def test_a_word_heard_wrong_keeps_its_written_form_and_its_moment(self):
        F = tool()
        placed, alike = F.place(self.LINE, heard(self.LINE.replace('swear', 'square')))
        self.assertGreater(alike, F.SAME)
        self.assertEqual([x['w'] for x in placed], self.LINE.split())
        self.assertTrue(all(x['b'] <= y['a'] + 1e-6 for x, y in zip(placed, placed[1:])))

    def test_other_words_are_not_alike(self):
        F = tool()
        self.assertLess(F.place(self.LINE, heard('hello there my old friend how are you'))[1], F.SAME)
        self.assertEqual(F.place(self.LINE, []), ([], 0.0))

    def test_ai_reels_reach_the_networks_that_declare_them(self):
        code = (ROOT / 'controller.py').read_text(encoding='utf-8')
        self.assertIn("(not x.get('ai_generated') or channel in ('ig','facebook','threads','youtube','tiktok'))", code)

    def test_every_script_is_complete(self):
        for f in sorted((ROOT / 'editorial' / 'cast').glob('*.json')):
            b = json.loads(f.read_text(encoding='utf-8'))
            self.assertIn(b['brand'], ('sp', 'sin', 'gms'), f.name)
            self.assertLessEqual(len(b['title'].split()), 9, f.name)
            for c in b['clips']:
                self.assertLess(c['person'], len(b['people']), f.name)
                self.assertLessEqual(len(c['say'].split()), c['seconds'] * 2.8, (f.name, c['say']))


if __name__ == '__main__':
    unittest.main()
