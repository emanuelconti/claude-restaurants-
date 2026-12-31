"""Thirty a day on each profile (owner, 30 December 2026: "io dicevo 30 per profilo [...] i gms non 30 totali"), never two too close, only on Instagram."""
import contextlib, datetime as dt, io, unittest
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
        self.assertLessEqual(P.FULL_MINUTES + P.FULL_GAP + 5, 38)                  # the second round and the receipts fit in the 40 minutes of a run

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


if __name__ == '__main__':
    unittest.main()
