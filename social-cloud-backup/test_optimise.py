"""The four-hour optimiser (owner, 22 December 2026): right groups, no post lost, unknown is never zero."""
import ast
import contextlib
import datetime as dt
import io
import json
import tempfile
import unittest
from pathlib import Path

import optimise as O

ROOT = Path(__file__).resolve().parent
NOW = dt.datetime(2026, 12, 23, 12, tzinfo=dt.timezone.utc)


def snapshot(views, likes=0, hours=48, **extra):
    stamp = (NOW - dt.timedelta(hours=hours)).isoformat()
    return dict(followers=10, taken_at=NOW.isoformat(), posts=[dict(url='ig/1', title='A', stamp=stamp, views=views, likes=likes, comments=0)],
                channels={'youtube': {'posts': [dict(url='yt/1', title='A | goodmessagestudio.com #Shorts', stamp='2026-12-21T10:00:00Z', views='7')]}}, **extra)


class Optimiser(unittest.TestCase):
    def folder(self, root, snap):
        root = Path(root)
        (root / 'performance').mkdir(exist_ok=True)
        (root / 'performance/gms.json').write_text(json.dumps(snap))
        (root / 'queue/gms/2026-12-21/carousel-1').mkdir(parents=True, exist_ok=True)
        (root / 'queue/gms/2026-12-21/carousel-1/carousel.json').write_text(json.dumps(dict(format=3, layout='film')))
        (root / 'queue.json').write_text(json.dumps([dict(id='gms-2026-12-21-1', brand='gms', date='2026-12-21', slot=1, title='A', folder='queue/gms/2026-12-21/carousel-1')]))
        with contextlib.redirect_stdout(io.StringIO()):
            O.main(root, NOW)
        return json.loads((root / 'performance/optimisation.json').read_text())['brands']['gms'], json.loads((root / 'performance/history.json').read_text())

    def test_posts_are_matched_to_their_format_and_the_highest_counter_is_kept(self):
        with tempfile.TemporaryDirectory() as root:
            self.folder(root, snapshot(40))
            result, history = self.folder(root, snapshot(None))   # a later run without the permission must not erase 40
            self.assertEqual(result['instagram']['best'][0]['score'], 40)
            self.assertEqual((result['instagram']['format'][0]['name'], result['instagram']['layout'][0]['name']), ('3', 'film'))
            self.assertEqual(result['youtube']['best'][0], dict(title='A', score=7, url='yt/1', id='gms-2026-12-21-1', format=3, layout='film'))
            self.assertTrue(result['youtube']['kind'][0]['few_posts'])
            self.assertEqual(len(history['followers']['gms']), 1)
            self.assertIn('Followers: 10', (Path(root) / 'performance/OPTIMISATION.md').read_text())

    def test_a_post_that_fell_out_of_the_snapshot_stays_in_the_history(self):
        with tempfile.TemporaryDirectory() as root:
            self.folder(root, snapshot(40))
            _, history = self.folder(root, dict(posts=[], channels={}))
            self.assertEqual(history['posts']['gms']['instagram']['ig/1']['views'], 40)

    def test_young_posts_are_not_compared_and_unknown_is_not_zero(self):
        with tempfile.TemporaryDirectory() as root:
            result, _ = self.folder(root, snapshot(3, hours=5))
            self.assertNotIn('instagram', result)
        self.assertIsNone(O.score({}))
        self.assertEqual(O.score(dict(likes=0)), 0)
        self.assertEqual(O.when(dict(stamp='2026-12-21T05:06:05+0000')).utcoffset(), dt.timedelta(0))


class Refresh(unittest.TestCase):
    def test_numbers_are_refreshed_every_four_hours(self):
        tree = ast.parse((ROOT / 'health_report.py').read_text())
        keep = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'snapshot_due'
                or isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'REFRESH_HOURS']
        scope = {'dt': dt}
        exec(compile(ast.Module(body=keep, type_ignores=[]), 'h', 'exec'), scope)
        due, old = scope['snapshot_due'], lambda h: dict(market_date='d', schema_version=3, taken_at=(NOW - dt.timedelta(hours=h)).isoformat())
        self.assertFalse(due(old(2), 'd', NOW, 3))
        self.assertTrue(due(old(4), 'd', NOW, 3))
        self.assertTrue(due(old(1), 'next day', NOW, 3))
        self.assertTrue(due(old(1), 'd', NOW, 5))
        self.assertTrue(due(dict(market_date='d', schema_version=3), 'd', NOW, 3))


if __name__ == '__main__':
    unittest.main()
