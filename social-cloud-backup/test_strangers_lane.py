"""Owner, 29 December 2026: "non possiamo farne postare anche per ora per vacanze tipo un 30 al giorno a profilo?"

The profile keeps the right Reels; the old ones and the second openings go out as trial Reels, only to people who do not
follow the account. What must never happen: one of them on the profile, a refusal that stops the channel, a Reel lost.
"""
import contextlib
import datetime as dt
import io
import json
import os
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE / 'editor-kit'), str(HERE / 'publishers'), str(HERE)]
import move_reel as V  # noqa: E402
import policy as P  # noqa: E402
import reel_common as RC  # noqa: E402
import test_controller as C  # noqa: E402

MADRID = P.timezone_for('sp')
DAY = '2027-01-05'
OPEN = (('2026-12-29', 1), ('2026-12-30', 4), ('2026-12-31', 8), ('2027-01-02', 12), ('2027-01-04', 15), ('2027-01-16', 8))   # the numbers of 30 December, before it was closed
RAW = 'https://raw.githubusercontent.com/emanuelconti/claude-restaurants-/' + 'a' * 40 + '/reel.mp4'


def reel(slot, day=DAY, brand='sp', **k):
    return dict(id=f'{brand}-{day}-{slot}', brand=brand, date=day, slot=slot, title=f'{day} {slot}', kind='reel', reel_dir=f'reel-{slot}',
                folder=f'queue/{brand}/{day}/carousel-{slot}', sha256={}, reel_sha256={}, **k)


class TheLaneIsClosed(unittest.TestCase):
    """Owner, 30 December 2026: "non si possono mettere in normali?" The rest of this file keeps the lane in working order, in case it opens again."""
    def test_no_reel_leaves_as_a_trial(self):
        self.assertEqual({P.strangers_cap('sp', d) for d in ('2026-12-30', '2026-12-31', '2027-01-05', '2027-01-16', '2027-06-01')}, {0})
        for day, hour in (('2026-12-30', 23), ('2026-12-31', 23), (DAY, 23)):
            self.assertEqual(P.strangers_due(dt.datetime.fromisoformat(f'{day}T{hour}:47').replace(tzinfo=MADRID), 'sp', 0, 99), 0)
        self.assertEqual(len(P.post_hours('sp', '2027-01-15')), 15, 'the profile keeps its fifteen')

    def test_nothing_is_moved_there(self):
        # the slots from 21 of a day from 31 December on are ordinary ones (owner: thirty a day on each profile), until 15 January
        self.assertEqual(V.parts('sp-2027-01-05-21'), ('sp', '2027-01-05', 21))
        self.assertFalse(P.strangers(reel(21)))
        self.assertTrue(P.strangers(reel(21, '2026-12-30')))
        for beyond in ('sp-2027-01-05-31', 'sp-2027-01-16-21', 'gms-2027-01-16-21'):
            with self.assertRaises(SystemExit):
                V.parts(beyond)


@patch.object(P, 'STRANGERS_STEPS', OPEN)
class TheNumbers(unittest.TestCase):
    def test_thirty_a_day_until_15_january_then_a_few_less(self):
        # Owner, 30 December 2026: "almeno fino al 10/15 facciamone uscire tantissimi, poi sempre tanti al giorno ma pochi meno".
        self.assertEqual([len(P.post_hours('sp', d)) for d in ('2026-12-29', '2026-12-30', '2027-01-15', '2027-01-16')], [8, 15, 15, 10])
        self.assertEqual([P.strangers_cap('sp', d) for d in ('2026-12-28', '2026-12-29', '2026-12-30', '2027-01-15', '2027-01-16', '2027-03-01')], [0, 1, 4, 15, 8, 8])
        self.assertEqual(len(P.post_hours('sp', '2027-01-15')) + P.strangers_cap('sp', '2027-01-15'), 30)
        steps = [n for _, n in P.STRANGERS_STEPS[:-1]]
        self.assertEqual(steps, sorted(steps), 'the number grows day by day')
        self.assertEqual(P.strangers_cap('gms', DAY), 0)

    def test_they_are_spread_over_the_day(self):
        at = lambda h, sent, waiting: P.strangers_due(dt.datetime(2027, 1, 5, h, 47, tzinfo=MADRID), 'sp', sent, waiting)
        self.assertEqual([at(h, 0, 99) for h in (8, 9, 16, 23)], [0, 1, 8, 15])
        self.assertEqual([at(h, 0, 3) for h in (9, 12, 17, 23)], [0, 1, 2, 3])
        self.assertEqual(at(23, 0, 0), 0)
        self.assertEqual(at(23, 2, 1), 3)                                     # those already out count in the number of the day

    def test_the_lane_is_a_line_and_nothing_in_it_is_lost(self):
        items = [reel(22), reel(21), reel(21, '2027-01-03'), reel(21, '2027-01-06'), reel(1), reel(21, brand='sin')]
        line = lambda state: [x['id'] for x in P.strangers_line(items, 'sp', 'ig', DAY, state)]
        self.assertEqual(line({}), ['sp-2027-01-03-21', f'sp-{DAY}-21', f'sp-{DAY}-22'])
        self.assertEqual(line({'sp-2027-01-03-21:ig': 'success: x'}), [f'sp-{DAY}-21', f'sp-{DAY}-22'])

    def test_the_day_of_the_profile_does_not_count_them(self):
        self.assertTrue(P.daily_inventory_complete([reel(1), *(reel(n) for n in range(21, 41))], DAY))
        self.assertFalse(P.daily_inventory_complete([reel(n) for n in range(21, 25)], DAY))      # a day needs one for the profile
        self.assertFalse(P.daily_inventory_complete([reel(1), reel(21), reel(21)], DAY))
        self.assertEqual(P.slots_due(dt.datetime(2027, 1, 5, 23, 47, tzinfo=MADRID), 'sp', 'ig', P.lane([reel(1), reel(21)], False), {}), 1)


class ThePublisher(unittest.TestCase):
    """publishers/reel_common.py with a false Instagram: what it asks for, and what it says when it is refused."""
    def send(self, step='', answer='', **meta):
        class ApiError(RuntimeError):
            pass
        asked, said = [], io.StringIO()
        def call(method, path, token, params=None):
            if method == 'POST':
                asked.append((path.split('/')[-1], params))
                if step == path.split('/')[-1]:
                    raise ApiError(f'POST {path}: {answer}')
            return {'data': []} if method == 'GET' and path.endswith('/media') else {'id': 'x', 'permalink': 'https://instagram.com/x'}
        def ready(*a):
            if step == 'ready':
                raise ApiError(answer)
        ig = types.SimpleNamespace(call=call, wait_ready=ready, ApiError=ApiError)
        with tempfile.TemporaryDirectory() as root, patch.dict(os.environ, REEL_PUBLIC_VIDEO_URL=RAW, REEL_PUBLIC_COVER_URL=''), patch.object(RC, 'check_url'):
            (Path(root) / 'reel.json').write_text(json.dumps(dict(caption='A title\n\nWords', title='A title', voiced=True, **meta)))
            with contextlib.redirect_stdout(said):
                try:
                    RC.publish(ig, 'user', 'handle', 'unit-test-only', root, 'Europe/Madrid', 30)
                except ApiError:
                    asked.append('stopped')
        return asked, said.getvalue()

    def test_a_reel_for_strangers_never_goes_on_the_profile(self):
        asked, said = self.send(trial=True, strangers_only=True)
        self.assertIn('published: https://instagram.com/x', said)
        self.assertEqual(json.loads(asked[0][1]['trial_params']), {'graduation_strategy': 'SS_PERFORMANCE'})
        for step, answer in (('media', 'Trial reels are not available for this account'), ('media', 'Invalid parameter'), ('ready', 'container 1: trial reel not eligible'),
                             ('media', 'You have reached the limit of trial reels'), ('media_publish', 'Too many trial reels, limit reached')):
            asked, said = self.send(step, answer, trial=True, strangers_only=True)
            self.assertIn(RC.REFUSED, said, answer)
            self.assertNotIn('published:', said, answer)
            self.assertTrue(all('trial_params' in p for name, p in asked if name == 'media'), 'never sent again without its lane')
            self.assertEqual(sum(name == 'media' for name, _ in asked), 1)

    def test_a_warning_about_the_account_still_stops_everything(self):
        for answer in ('Action is blocked', 'temporarily restricted: trial', 'Application request limit reached', 'spam: trial'):
            asked, said = self.send('media', answer, trial=True, strangers_only=True)
            self.assertEqual((len(asked), asked[-1]), (2, 'stopped'), answer)
            self.assertNotIn(RC.REFUSED, said)

    def test_the_flag_alone_is_a_mistake(self):
        with self.assertRaises(SystemExit):
            self.send(strangers_only=True)

    def test_controller_and_publisher_use_the_same_words(self):
        self.assertEqual(RC.REFUSED, P.STRANGERS_REFUSED)
        self.assertFalse(any(x in RC.REFUSED for x in ('published:', 'published (public):')))


@patch.object(P, 'STRANGERS_STEPS', OPEN)
class TheController(unittest.TestCase):
    def fixture(self, items, answer='published: https://example.com/x', at=None):
        now = at or dt.datetime(2027, 1, 5, 23, 47, tzinfo=MADRID)
        ns, posts = C.RecoveryControllerTests().fixture('ig', at=now)
        sent = []
        def run(brand, script, *args):
            sent.append(args[args.index('--reel-dir') + 1])
            return (1, answer) if answer.startswith('Instagram:') else (0, answer)
        ns.update(manifest=items, recover_today=False, run=run, brands={'sp': ('TOKEN', 'handle')})
        ns['sys'].argv = ['controller.py']
        return ns, posts, sent

    def go(self, ns, strangers):
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            return ns['process_channel']('sp', 'ig', strangers), said.getvalue()

    def test_each_lane_takes_its_own(self):
        ns, posts, sent = self.fixture([reel(1), reel(21), reel(22, '2027-01-04')])
        self.assertTrue(self.go(ns, False)[0])
        self.assertTrue(self.go(ns, True)[0])
        self.assertEqual(sent, ['reel-1', 'reel-22'])                           # the oldest of the line
        self.assertEqual(ns['state']['strangers_sent:sp:ig'], f'{DAY} 1')
        self.assertFalse(self.go(ns, False)[0])                                 # the profile has nothing left: it never takes from the line
        self.assertTrue(self.go(ns, True)[0])
        self.assertEqual(sent, ['reel-1', 'reel-22', 'reel-21'])
        self.assertFalse(self.go(ns, True)[0])
        self.assertEqual(ns['errors'], [])

    def test_the_number_of_the_day_holds_even_if_the_history_does_not_show_them(self):
        test_day = '2026-12-29'
        ns, posts, sent = self.fixture([reel(1, test_day), reel(21, test_day), reel(22, test_day)], at=dt.datetime(2026, 12, 29, 23, 47, tzinfo=MADRID))
        self.assertTrue(self.go(ns, True)[0])
        self.assertFalse(self.go(ns, True)[0])
        self.assertEqual(sent, ['reel-21'])                                     # one, as a test

    def test_those_in_the_history_do_not_take_the_place_of_the_profile(self):
        items = [reel(1), reel(2), *(reel(n) for n in range(21, 31))]
        ns, posts, sent = self.fixture(items)
        posts += [dict(title=x['title'], stamp='2027-01-05T12:00:00+00:00') for x in items if x['slot'] > 20]
        self.assertTrue(self.go(ns, False)[0])
        self.assertTrue(self.go(ns, False)[0])
        self.assertEqual(sent, ['reel-1', 'reel-2'])

    def test_a_refusal_closes_the_lane_for_a_day_and_nothing_else(self):
        ns, posts, sent = self.fixture([reel(1), reel(21)], P.STRANGERS_REFUSED + ' POST user/media: You have reached the limit of trial reels')
        done, said = self.go(ns, True)
        self.assertFalse(done)
        self.assertEqual(ns['errors'], [])
        self.assertNotIn('platform_block:sp:ig', ns['state'])
        self.assertNotIn(f'sp-{DAY}-21:ig', ns['state'])                        # it waits in its line
        self.assertIn('::warning::', said)
        self.assertFalse(self.go(ns, True)[0])
        self.assertEqual(sent, ['reel-21'])                                     # not asked again for a day
        ns['run'] = lambda *a: (0, 'published: https://example.com/x')
        self.assertTrue(self.go(ns, False)[0])
        self.assertTrue(P.strangers_rest(ns['state'], 'sp:ig', dt.datetime(2027, 1, 6, 22, 0, tzinfo=dt.timezone.utc)))
        self.assertFalse(P.strangers_rest(ns['state'], 'sp:ig', dt.datetime(2027, 1, 6, 23, 0, tzinfo=dt.timezone.utc)))

    def test_an_unclear_answer_waits_without_stopping_the_profile(self):
        ns, posts, sent = self.fixture([reel(1), reel(21)], 'Instagram: container 1: ERROR')
        self.assertFalse(self.go(ns, True)[0])
        self.assertTrue(ns['state'][f'sp-{DAY}-21:ig'].startswith('held:'))
        self.assertEqual(ns['errors'], [])
        ns['run'] = lambda *a: (0, 'published: https://example.com/x')
        self.assertTrue(self.go(ns, False)[0])

    def test_a_block_stops_both(self):
        ns, posts, sent = self.fixture([reel(1), reel(21)], 'Instagram: Action is blocked')
        self.assertFalse(self.go(ns, True)[0])
        self.assertIn('platform_block:sp:ig', ns['state'])
        self.assertEqual(len(ns['errors']), 1)
        self.assertFalse(self.go(ns, False)[0])
        self.assertEqual(sent, ['reel-21'])


@patch.object(P, 'STRANGERS_STEPS', OPEN)
class TheMove(unittest.TestCase):
    WHY = 'An old joke between two friends: tried on strangers, never on the profile again.'

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.items = [reel(1), reel(2)]
        for x in self.items:
            for folder, name in ((self.root / x['folder'], 'carousel.json'), (self.root / 'queue/sp' / DAY / x['reel_dir'], 'reel.json')):
                folder.mkdir(parents=True)
                (folder / name).write_text(json.dumps(dict(title=x['title'], date=DAY, slot=x['slot'])))
        (self.root / 'queue.json').write_text(json.dumps(self.items))
        for p in (patch.object(V, 'ROOT', self.root), patch.object(V, 'bring', lambda folders: None)):
            p.start()
            self.addCleanup(p.stop)
        self.addCleanup(self.tmp.cleanup)

    def flags(self, slot):
        d = json.loads((self.root / f'queue/sp/{DAY}/reel-{slot}/reel.json').read_text())
        return d.get('trial'), d.get('strangers_only')

    def test_the_file_the_publisher_reads_says_strangers_only_and_back(self):
        with contextlib.redirect_stdout(io.StringIO()):
            V.move(f'sp-{DAY}-2', f'sp-{DAY}-21', self.WHY)
            self.assertEqual(self.flags(21), (True, True))
            x = next(x for x in json.loads((self.root / 'queue.json').read_text()) if x['slot'] == 21)
            self.assertEqual((x['reel_dir'], x['reel_sha256']), ('reel-21', V.sha(self.root / f'queue/sp/{DAY}/reel-21')))
            V.move(f'sp-{DAY}-21', f'sp-{DAY}-3', self.WHY)
        self.assertEqual(self.flags(3), (None, None))

    def test_a_reel_on_hold_takes_its_hold_along(self):
        holds = self.root / 'editorial_holds.json'
        was = {f'sp-{DAY}-2': dict(brand='sp', date=DAY, reason='Wrong fact.', registered_at_utc='x'), f'sp-{DAY}-9': dict(brand='sp', date=DAY, reason='Another.', registered_at_utc='y')}
        holds.write_text(json.dumps(dict(version=1, holds=was)))
        with contextlib.redirect_stdout(io.StringIO()):
            V.move(f'sp-{DAY}-2', f'sp-{DAY}-21', self.WHY)
        now = json.loads(holds.read_text())['holds']
        self.assertEqual(sorted(now), [f'sp-{DAY}-21', f'sp-{DAY}-9'])
        self.assertTrue(now[f'sp-{DAY}-21']['reason'].startswith('Wrong fact.'))

    def test_the_last_reel_of_the_profile_stays_and_other_accounts_have_no_such_lane(self):
        with contextlib.redirect_stdout(io.StringIO()):
            V.move(f'sp-{DAY}-2', f'sp-{DAY}-21', self.WHY)
        for src, dst in ((f'sp-{DAY}-1', f'sp-{DAY}-22'), (f'sp-{DAY}-1', f'sp-{DAY}-41'), (f'sin-{DAY}-1', f'sin-{DAY}-21'), (f'gms-{DAY}-1', f'gms-{DAY}-21')):
            with self.assertRaises(SystemExit, msg=dst):
                V.move(src, dst, self.WHY)


class TheQueue(unittest.TestCase):
    def test_what_is_in_the_line_says_so_in_its_own_file(self):
        """The slot is what the controller reads, reel.json what the publisher reads: they must agree."""
        items = json.loads((HERE / 'queue.json').read_text())
        for x in items:
            f = HERE / 'queue' / x['brand'] / x['date'] / x.get('reel_dir', 'reel') / 'reel.json'
            if x.get('kind') == 'reel' and f.exists():
                self.assertEqual(json.loads(f.read_text()).get('strangers_only') is True, P.strangers(x), x['id'])
        self.assertFalse([x['id'] for x in items if P.strangers(x) and x.get('kind') != 'reel'])


if __name__ == '__main__':
    unittest.main()
