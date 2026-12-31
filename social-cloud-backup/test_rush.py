"""A morning of rush (owner, 30 December 2026): Instagram goes by the clock of the last Reel, and a run downloads only what it needs."""
import datetime as dt, os, sys, tempfile, textwrap, types, unittest
from pathlib import Path
from unittest.mock import patch
import policy as P
from days_in_play import folders, in_play

UTC = dt.timezone.utc


class Rush(unittest.TestCase):
    def setUp(self):
        change = patch.object(P, 'RUSH_DAYS', ('2026-12-30',))
        change.start()
        self.addCleanup(change.stop)

    def test_minutes_between_two_reels(self):
        morning, later = dt.datetime(2026, 12, 30, 9, tzinfo=UTC), dt.datetime(2026, 12, 30, 12, tzinfo=UTC)
        self.assertTrue(8 <= P.RUSH_GAP < P.RUSH_LATER)          # the owner: many, but the profile must not be blocked
        for brand in ('sp', 'sin', 'gms'):
            self.assertEqual((P.rush_gap(brand, morning), P.rush_gap(brand, later)), (P.RUSH_GAP, P.RUSH_LATER))

    def test_only_instagram_and_only_that_day(self):
        self.assertTrue(P.rush('sp', 'ig', '2026-12-30'))
        for channel, day in (('ig', '2026-12-31'), ('facebook', '2026-12-30'), ('threads', '2026-12-30'), ('youtube', '2026-12-30')):
            self.assertFalse(P.rush('gms', channel, day))
        self.assertFalse(P.hurry('sp', dt.datetime(2026, 12, 31, 9, tzinfo=UTC)))

    def test_a_day_keeps_its_ceiling(self):
        reels = [dict(brand='sp', slot=n, kind='reel', date='2026-12-30') for n in range(1, 21)]
        self.assertTrue(P.daily_inventory_complete(reels, '2026-12-30'))
        self.assertFalse(P.daily_inventory_complete(reels, '2027-01-16'))
        self.assertLessEqual(P.RUSH_MOST + max(n for _, n in P.STRANGERS_STEPS), 40)       # Instagram takes 50 a day from an app, by its older page

    def test_the_time_of_a_job_starts_with_its_checkout(self):
        # A whole checkout takes ten minutes: counted from the first line of the program, a run could pass its 40 minutes and lose the receipts.
        with tempfile.TemporaryDirectory() as root:
            self.assertGreaterEqual(P.minutes_gone(root), P.RUSH_MINUTES)                 # unknown start: no other round
            os.mkdir(os.path.join(root, '.git'))
            open(os.path.join(root, '.git', 'description'), 'w').close()
            began = os.stat(os.path.join(root, '.git', 'description')).st_mtime
            self.assertAlmostEqual(P.minutes_gone(root, began + 13 * 60), 13, places=3)
        self.assertLessEqual(P.RUSH_MINUTES + P.RUSH_GAP + 5, 38)                          # the last round and the receipts fit

    def test_a_closed_lane_is_not_visited(self):
        # 30 December, 09:11 UTC: a Reel on hold in the closed lane ended the round of every profile, and the run in red.
        text = (Path(P.__file__).parent / 'controller.py').read_text()
        loop = textwrap.dedent(text[text.index(' def in_a_hurry():'):text.index('if errors:raise SystemExit')])
        for open_lane, wanted in ((0, {False}), (4, {True, False})):
            seen, rounds = [], iter((0, 0, 99))
            exec(loop, dict(os=os, sys=types.SimpleNamespace(argv=['controller.py']), dt=dt, cron='', recover=False, errors=[], R=Path('.'),
                            time=types.SimpleNamespace(sleep=lambda s: None), minutes_gone=lambda root: next(rounds), RUSH_MINUTES=24, RUSH_GAP=8,
                            selected_brands=lambda c, b: ('sp', 'sin', 'gms'), hurry=lambda b, now: True, local_now=P.local_now, STRANGERS_BRANDS=('sp',),
                            strangers_cap=lambda b, day: open_lane, process_channel=lambda b, c, lane: seen.append((b, lane)) or True))
            self.assertEqual({lane for b, lane in seen}, wanted)
            self.assertEqual([b for b, lane in seen if not lane], ['sp', 'sin', 'gms'] * 2)

    def test_strangers_leave_in_the_morning_too(self):
        early = dt.datetime(2026, 12, 30, 8, tzinfo=UTC)
        self.assertEqual(P.strangers_due(early, 'sp', 0, 7), P.strangers_cap('sp', '2026-12-30'))


class DaysInPlay(unittest.TestCase):
    ITEMS = [dict(id='sp-2026-12-20-1', brand='sp', date='2026-12-20', slot=1), dict(id='sp-2026-12-20-21', brand='sp', date='2026-12-20', slot=21),
             dict(id='gms-2026-12-28-3', brand='gms', date='2026-12-28', slot=3), dict(id='sin-2026-12-31-1', brand='sin', date='2026-12-31', slot=1),
             dict(id='sp-2027-01-02-1', brand='sp', date='2027-01-02', slot=1), dict(id='sp-2027-01-02-21', brand='sp', date='2027-01-02', slot=21)]
    TODAY = dt.date(2026, 12, 30)

    def test_the_days_around_today_and_the_line_that_waits(self):
        self.assertEqual(folders(self.ITEMS, {}, self.TODAY), ['/social-cloud-backup/queue/gms/2026-12-28/', '/social-cloud-backup/queue/sin/2026-12-31/', '/social-cloud-backup/queue/sp/2026-12-20/'])

    def test_a_reel_already_shown_to_strangers_is_not_needed(self):
        self.assertFalse(in_play(self.ITEMS[1], {'sp-2026-12-20-21:ig': 'success: x'}, self.TODAY))
        self.assertTrue(in_play(self.ITEMS[1], {}, self.TODAY))


if __name__ == '__main__':
    unittest.main()
