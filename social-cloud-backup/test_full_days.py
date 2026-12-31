"""Thirty a day on each profile (owner, 30 December 2026: "io dicevo 30 per profilo [...] i gms non 30 totali"), never two too close, only on Instagram."""
import contextlib, datetime as dt, io, textwrap, types, unittest
from pathlib import Path
import policy as P
import test_controller as C

DAY, LATER = '2027-01-05', '2027-01-16'
FIRST = {'sp': '09:17', 'sin': '08:53', 'gms': '08:47'}
LAST = {'sp': '23:47', 'sin': '23:23', 'gms': '23:17'}


def reels(brand, n, day=DAY):
    return [dict(id=f'{brand}-{day}-{k}', brand=brand, date=day, slot=k, title=f'{brand} {k}', kind='reel', reel_dir=f'reel-{k}', folder=f'queue/{brand}/{day}/carousel-{k}',
                 sha256={}, reel_sha256={}) for k in range(1, n + 1)]


def at(brand, clock, day=DAY):
    return dt.datetime.fromisoformat(f'{day}T{clock}').replace(tzinfo=P.timezone_for(brand))


class FullDays(unittest.TestCase):
    def test_thirty_places_one_every_half_hour(self):
        for brand in ('sp', 'sin', 'gms'):
            places = P.half_hours(brand, DAY)
            self.assertEqual((len(places), '%02d:%02d' % places[0], '%02d:%02d' % places[-1]), (30, FIRST[brand], LAST[brand]))
            minutes = [h * 60 + m for h, m in places]
            self.assertEqual({b - a for a, b in zip(minutes, minutes[1:])}, {30})
            self.assertEqual(P.timetable(brand, DAY, 30), ['%02d:%02d' % x for x in places])
            self.assertEqual(P.most_slots(brand, DAY), 30)
        self.assertEqual([P.most_slots(b, LATER) for b in ('sp', 'sin', 'gms')], [10, 10, 20])

    def test_a_day_that_fits_its_hours_goes_by_the_hour(self):
        for brand, hours in (('sp', 15), ('sin', 16), ('gms', 16)):
            few, many = reels(brand, hours), reels(brand, hours + 1)
            self.assertFalse(P.full(few, brand, 'ig', DAY, {}))
            self.assertTrue(P.full(many, brand, 'ig', DAY, {}))
            self.assertEqual(P.slots_due(at(brand, '23:59'), brand, 'ig', few, {}), hours)
            self.assertEqual(P.slots_due(at(brand, '23:59'), brand, 'ig', many, {}), hours + 1)
            self.assertEqual(len(P.timetable(brand, DAY, hours + 1)), hours + 1)

    def test_other_networks_and_other_days_keep_theirs(self):
        for channel in ('facebook', 'threads', 'youtube', 'pinterest'):
            self.assertFalse(P.full(reels('gms', 30), 'gms', channel, DAY, {}))
            self.assertLessEqual(P.daily_cap(channel, P.slots_due(at('gms', '23:59'), 'gms', channel, reels('gms', 30), {}), DAY, 'gms'), 16)
        for day in ('2026-12-30', LATER):
            self.assertFalse(P.full(reels('sp', 30, day), 'sp', 'ig', day, {}))
        self.assertTrue(P.daily_inventory_complete(reels('sp', 30), DAY))
        self.assertFalse(P.daily_inventory_complete(reels('sp', 31), DAY))

    def test_the_number_never_runs_ahead_of_the_clock(self):
        for brand in ('sp', 'sin', 'gms'):
            for n in (17, 21, 30):
                day, out = reels(brand, n), []
                for minute in range(0, 24 * 60, 5):
                    due = P.slots_due(at(brand, f'{minute // 60:02d}:{minute % 60:02d}'), brand, 'ig', day, {})
                    out += [minute] * (due - len(out))
                self.assertEqual(len(out), n)
                self.assertGreaterEqual(min(b - a for a, b in zip(out, out[1:])), 30, (brand, n))
        self.assertGreaterEqual(P.FULL_GAP, 20)
        self.assertLessEqual(P.FULL_LAST + 5, 38)                                  # the last Reels and the receipts fit in the 40 minutes of a run

    def fixture(self, n, clock='23:47', out=0, minutes_ago=60):
        now = at('sp', clock)
        ns, posts = C.RecoveryControllerTests().fixture('ig', at=now)
        items, sent = reels('sp', n), []
        for x in items[:out]:
            posts.append(dict(title=x['title'], stamp=(now - dt.timedelta(minutes=minutes_ago)).astimezone(dt.timezone.utc).isoformat()))
            ns['state'][x['id'] + ':ig'] = 'success: x'
        def run(brand, script, *args):
            sent.append(args[args.index('--reel-dir') + 1])
            return 0, 'published: https://example.com/x'
        ns.update(manifest=items, recover_today=False, run=run, brands={'sp': ('TOKEN', 'handle')})
        ns['sys'].argv = ['controller.py']
        stamp = lambda tag: ns['state'].get('last_publish_utc:' + tag)
        ns['receipt_stamps'] = lambda tag: [dict(title='', stamp=stamp(tag))] if stamp(tag) else []      # the controller's own, which the fixture leaves out
        def go():
            with contextlib.redirect_stdout(io.StringIO()):
                return ns['process_channel']('sp', 'ig')
        return ns, sent, go

    def test_the_sixteenth_leaves_and_then_waits(self):
        ns, sent, go = self.fixture(20, out=15)
        self.assertTrue(go())
        self.assertEqual(sent, ['reel-16'])
        self.assertIn('last_publish_utc:sp:ig', ns['state'])
        self.assertFalse(go(), 'never two in the same minutes')
        self.assertEqual((sent, ns['errors']), (['reel-16'], []))

    def test_a_reel_of_ten_minutes_ago_is_enough(self):
        _, sent, go = self.fixture(20, out=3, minutes_ago=10)
        self.assertFalse(go())
        self.assertEqual(sent, [])

    def test_a_block_stops_a_full_day_too(self):
        ns, sent, go = self.fixture(20, out=15)
        ns['state']['platform_block:sp:ig'] = 'Platform restriction'
        self.assertFalse(go())
        self.assertEqual(sent, [])


class StayingRuns(unittest.TestCase):
    """On a full day a run stays and sends each Reel at its own minute; the next one follows at once."""
    def setUp(self):
        text = (Path(C.__file__).parent / 'controller.py').read_text()
        lines = text[text.index(' # Owner, 30 December 2026: thirty a day on each profile. A run started'):text.index(' # Owner, 30 December 2026: on a morning of rush the same run')]
        self.stays = compile(textwrap.dedent('\n'.join(l[1:] for l in lines.split('\n'))), 'controller.py', 'exec')

    def day(self, amounts, state=None, errors=None, first=True):
        """Runs one after the other for a day, on a clock of our own: what left and when, and how long each run was."""
        items = [x for b, n in amounts.items() for x in reels(b, n)]
        state, errors, left, runs = {} if state is None else state, [] if errors is None else errors, {b: [] for b in amounts}, []
        clock = [min(at(b, FIRST[b]) for b in amounts).astimezone(dt.timezone.utc) - dt.timedelta(minutes=40)]
        end = max(at(b, '23:59') for b in amounts).astimezone(dt.timezone.utc)
        ahead = lambda minutes: clock.__setitem__(0, clock[0] + dt.timedelta(minutes=minutes))

        class Now(dt.datetime):
            @classmethod
            def now(cls, tz=None):
                return clock[0].astimezone(tz)

        def process(b, channel):
            now = clock[0]; ahead(.1)
            mine = [x for x in items if x['brand'] == b]
            out = [x for x in mine if state.get(x['id'] + ':ig')]
            if b not in amounts or len(out) >= min(len(mine), P.slots_due(now, b, 'ig', mine, state)) or P.since_last(b, now, state) < P.FULL_GAP - 1: return False
            state[mine[len(out)]['id'] + ':ig'], state['last_publish_utc:' + b + ':ig'] = 'success: x', now.isoformat(timespec='seconds')
            left[b].append(now); ahead(.8)
            return True

        while clock[0] < end and len(runs) < 200:
            began = clock[0]; ahead(5.5)
            for b in amounts: process(b, 'ig')
            exec(self.stays, dict(dt=types.SimpleNamespace(datetime=Now, timezone=dt.timezone), time=types.SimpleNamespace(sleep=lambda s: ahead(s / 60)),
                 minutes_gone=lambda root: (clock[0] - began).total_seconds() / 60, R=Path('.'), os=types.SimpleNamespace(environ={'BACKUP_BRAND': 'all'}),
                 sys=types.SimpleNamespace(argv=['controller.py']), lane=P.lane, manifest=items, selected_brands=P.selected_brands, cron='', errors=errors,
                 state=state, recover=False, process_channel=process, print=lambda *a, **k: None))
            ahead(.5); runs.append((clock[0] - began).total_seconds() / 60)
            if not P.goes_on(items, clock[0], state): ahead(45)
        return left, runs

    def test_thirty_leave_each_near_its_minute_on_every_profile(self):
        for amounts in ({'gms': 17}, {'sp': 22, 'sin': 21}, {'sp': 30}, {'sp': 30, 'sin': 30, 'gms': 30}):
            left, runs = self.day(amounts)
            for b, n in amounts.items():
                self.assertEqual(len(left[b]), n, (b, amounts))
                places = P.timetable(b, DAY, n)
                late = [(t.astimezone(P.timezone_for(b)) - at(b, p)).total_seconds() / 60 for t, p in zip(left[b], places)]
                self.assertLess(max(late), 18, (b, amounts)); self.assertGreaterEqual(min(late), 0)
                self.assertGreaterEqual(min((y - x).total_seconds() / 60 for x, y in zip(left[b], left[b][1:])), P.FULL_GAP - 1)
            self.assertLessEqual(max(runs), 38)
            self.assertLess(len(runs), 60)

    def test_a_late_start_is_made_up_little_by_little(self):
        self.assertEqual(P.next_in(reels('sp', 30), 'sp', at('sp', '14:00'), {}), 0)
        state = {'last_publish_utc:sp:ig': at('sp', '13:55').isoformat()}
        self.assertEqual(P.next_in(reels('sp', 30), 'sp', at('sp', '14:00'), state), P.FULL_GAP - 5)

    def test_nothing_to_wait_for(self):
        full = reels('sp', 20)
        self.assertEqual(P.next_in(full, 'sp', at('sp', '09:00'), {}), 17)
        self.assertIsNone(P.next_in(reels('sp', 15), 'sp', at('sp', '12:00'), {}), 'a day that fits its hours')
        self.assertIsNone(P.next_in(full, 'sp', at('sp', '23:50'), {x['id'] + ':ig': 'success' for x in full}), 'all out')
        self.assertIsNone(P.next_in(full, 'sp', at('sp', '12:00'), {'platform_block:sp:ig': 'Platform restriction'}), 'a block stops the profile')

    def test_a_profile_that_cannot_send_does_not_call_run_after_run(self):
        now, full = at('sp', '14:00'), reels('sp', 30)
        self.assertFalse(P.goes_on(full, now, {'last_publish_utc:sp:ig': (now - dt.timedelta(minutes=P.FULL_STUCK + 5)).isoformat()}))
        self.assertTrue(P.goes_on(full, now, {'last_publish_utc:sp:ig': (now - dt.timedelta(minutes=9)).isoformat()}))
        self.assertTrue(P.goes_on(full, at('sp', '08:50'), {}))
        self.assertFalse(P.goes_on(full, at('sp', '05:00'), {}))
        left, runs = self.day({'sp': 30}, errors=['sp:ig: stopped'])
        self.assertLessEqual(max(runs), 12, 'a run does not stay for a profile that went wrong')

    def test_the_workflow_asks_before_calling_the_next_run(self):
        flow = Path(C.__file__).parent.parent / '.github/workflows/social-cloud-backup.yml'
        if not flow.exists(): self.skipTest('the words of the workflow are not in this checkout')
        last = flow.read_text().split('- name: Arm the next server-side recovery')[1]
        self.assertLess(last.index('social-cloud-watchdog.yml --repo'), last.index('next_run.py'), 'the timer first: it is the net')
        self.assertIn('[ "$RUN_WENT" = success ]', last)
        import next_run
        full, now = reels('sp', 30), at('sp', '14:00')
        self.assertEqual([next_run.answer(full, t, {}) for t in (at('sp', '08:50'), at('sp', '03:00'))], ['now', 'timer'])
        self.assertEqual(next_run.answer(reels('sp', 12), now, {}), 'timer')


if __name__ == '__main__':
    unittest.main()
