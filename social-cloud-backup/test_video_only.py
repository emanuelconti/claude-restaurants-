"""Owner, 26 December 2026: "prendi i video che fanno piu' views, sempre, ogni giorno, e replica quelli, non quelli che fanno 0"."""
import datetime as dt
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE / 'editor-kit'), str(HERE)]
import move_reel as V  # noqa: E402
import policy as P  # noqa: E402

DAY = '2026-12-27'


def item(brand, day, slot, reel=False, **k):
    x = dict(id=f'{brand}-{day}-{slot}', brand=brand, date=day, slot=slot, title=f'{brand} {day} {slot}', folder=f'queue/{brand}/{day}/carousel-{slot}', sha256={}, **k)
    return dict(x, kind='reel', reel_dir=f'reel-{slot}', reel_sha256={}) if reel else x


class VideosOnly(unittest.TestCase):
    def test_only_reels_go_out_where_a_reel_can_go(self):
        items = [item('gms', DAY, 1), item('gms', DAY, 2, True), item('gms', DAY, 3)]
        for channel in ('ig', 'facebook', 'youtube'):
            self.assertEqual(P.next_item(items, 'gms', channel, DAY, {})['slot'], 2)
            self.assertIsNone(P.next_item(items, 'gms', channel, DAY, {f'gms-{DAY}-2:{channel}': 'success'}), channel)
        self.assertEqual(P.next_item([x for x in items if x.get('kind') != 'reel'], 'gms', 'pinterest', DAY, {})['slot'], 1)
        self.assertEqual(P.next_item(items, 'gms', 'threads', DAY, {f'gms-{DAY}-2:threads': 'success'})['slot'], 1)
        old = [dict(x, date='2026-12-25') for x in items]
        self.assertEqual(P.next_item(old, 'gms', 'ig', '2026-12-25', {f'gms-{DAY}-2:ig': 'success'})['slot'], 1)

    def test_a_day_needs_a_reel_and_the_ceilings_stay(self):
        day = lambda reels, others, brand='sp': [item(brand, DAY, n, n <= reels) for n in range(1, reels + others + 1)]
        for good in (day(1, 0), day(8, 0), day(1, 7), day(20, 0, 'gms')):
            self.assertTrue(P.daily_inventory_complete(good, DAY))
        for bad in ([], day(0, 8), day(9, 0), day(21, 0, 'gms'), day(2, 0) + day(1, 0)):
            self.assertFalse(P.daily_inventory_complete(bad, DAY))
        self.assertTrue(P.daily_inventory_complete(day(10, 0), '2027-01-16'))
        self.assertFalse(P.daily_inventory_complete(day(11, 0), '2027-01-16'))
        for brand, channel, most in (('sp', 'ig', 8), ('sin', 'ig', 8), ('gms', 'ig', 16), ('gms', 'youtube', 6), ('gms', 'threads', 6), ('gms', 'pinterest', 4)):
            self.assertEqual(P.daily_cap(channel, 99, DAY, brand), most)

    def test_few_posts_are_spread_up_to_the_evening(self):
        out = lambda posts, slots: [due for due in range(1, slots + 1) if P.paced(due, posts, slots) > P.paced(due - 1, posts, slots)]
        self.assertEqual(out(4, 8), [2, 4, 6, 8])
        self.assertEqual(out(1, 8), [5])
        self.assertEqual(out(8, 16), [2, 4, 6, 8, 10, 12, 14, 16])
        for slots in (6, 8, 16):
            for posts in range(0, 21):
                due = [P.paced(n, posts, slots) for n in range(slots + 1)]
                self.assertTrue(all(a <= n for n, a in enumerate(due)), 'never before its hour')
                self.assertEqual(due[-1], posts if 0 < posts < slots else slots)
                self.assertEqual([P.leaves(k, posts, slots) + 1 for k in range(min(posts, slots))], [n for n in range(1, slots + 1) if due[n] > due[n - 1]][:posts])

    def test_the_hours_of_a_day_follow_its_reels(self):
        items = [item('sp', DAY, n, n in (1, 4)) for n in range(1, 9)]
        at = lambda hour: dt.datetime(2026, 12, 27, hour, 47, tzinfo=P.timezone_for('sp'))
        self.assertEqual([P.slots_due(at(h), 'sp', 'ig', items, {}) for h in (10, 12, 13, 14, 17, 19, 20, 22)], [0, 0, 1, 1, 1, 1, 2, 2])
        # a carousel that went out before the rule counts among the posts of the day
        self.assertEqual(P.planned(items, 'sp', 'ig', DAY, {f'sp-{DAY}-2:ig': 'success'}), 3)
        self.assertEqual(P.slots_due(dt.datetime(2026, 12, 25, 22, 47, tzinfo=P.timezone_for('sp')), 'sp', 'ig', items, {}), 8)


class MoveAReel(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        far = '2027-01-08'
        self.items = [item('sp', DAY, 1, True), item('sp', DAY, 2, publish_order=2), item('sp', far, 1, True), item('sp', far, 3, True)]
        for x in self.items:
            f = self.root / x['folder']
            f.mkdir(parents=True)
            (f / 'carousel.json').write_text(json.dumps(dict(title=x['title'], date=x['date'], slot=x['slot'])))
            if x.get('kind') == 'reel':
                r = f.with_name(x['reel_dir'])
                r.mkdir()
                (r / 'reel.json').write_text(json.dumps(dict(title=x['title'], date=x['date'], slot=x['slot'])))
                (r / 'reel.mp4').write_text(x['id'])
        (self.root / 'queue' / 'sp' / DAY / 'carousel-2' / 'slide-07.jpg').write_text('old')
        specs = self.root / 'editorial' / 'real-footage'
        specs.mkdir(parents=True)
        (specs / 'fries.post.json').write_text(json.dumps(dict(brand='sp', date=far, slot=3, title=f'sp {far} 3'), indent=1))
        self.save()
        self.patches = [patch.object(V, 'ROOT', self.root), patch.object(V, 'bring', lambda folders: None)]
        for x in self.patches:
            x.start()

    def tearDown(self):
        for x in self.patches:
            x.stop()
        self.tmp.cleanup()

    def save(self):
        (self.root / 'queue.json').write_text(json.dumps(self.items))

    WHY = 'The closest to the salad Reel: goes first, every shot looked at.'

    def test_it_takes_the_place_of_a_carousel_with_its_files_and_its_specs(self):
        V.move('sp-2027-01-08-3', f'sp-{DAY}-2', self.WHY)
        items = json.loads((self.root / 'queue.json').read_text())
        self.assertEqual([x['id'] for x in items], [f'sp-{DAY}-1', f'sp-{DAY}-2', 'sp-2027-01-08-1'])
        x = items[1]
        self.assertEqual((x['title'], x['date'], x['slot'], x['kind'], x['reel_dir'], x['publish_order']), ('sp 2027-01-08 3', DAY, 2, 'reel', 'reel-2', 2))
        self.assertEqual(sorted(p.name for p in (self.root / x['folder']).iterdir()), ['carousel.json'])
        reel = self.root / 'queue' / 'sp' / DAY / 'reel-2'
        self.assertEqual(json.loads((reel / 'reel.json').read_text())['date'], DAY)
        self.assertEqual(V.sha(reel), x['reel_sha256'])
        self.assertFalse((self.root / 'queue/sp/2027-01-08/reel-3').exists())
        spec = json.loads((self.root / 'editorial/real-footage/fries.post.json').read_text())
        self.assertEqual((spec['date'], spec['slot']), (DAY, 2))

    def test_what_is_out_a_reel_and_the_last_reel_of_a_day_are_never_touched(self):
        for src, dst, state in (('sp-2027-01-08-3', f'sp-{DAY}-2', {f'sp-{DAY}-2:ig': 'success'}), ('sp-2027-01-08-3', f'sp-{DAY}-2', {'sp-2027-01-08-3:ig': 'success'}),
                                ('sp-2027-01-08-3', f'sp-{DAY}-1', {}), (f'sp-{DAY}-1', 'sp-2027-01-08-4', {}), (f'sp-{DAY}-2', 'sp-2027-01-08-4', {}), ('sp-2027-01-08-3', f'sp-{DAY}-9', {})):
            (self.root / 'state.json').write_text(json.dumps(state))
            with self.assertRaises(SystemExit, msg=(src, dst, state)):
                V.move(src, dst, self.WHY)
        self.assertEqual(json.loads((self.root / 'queue.json').read_text()), self.items)


if __name__ == '__main__':
    unittest.main()
