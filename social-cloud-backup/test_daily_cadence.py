"""Owner, 12 December 2026: more Reels a day, alternating with carousels, Threads and Pinterest unchanged."""
import datetime as dt
import unittest
from policy import CADENCE_FROM, CADENCE_HOURS, daily_cap, daily_inventory_complete, next_item, post_hours, target, timezone_for


class DailyCadence(unittest.TestCase):
    def test_room_for_each_account_from_the_13th(self):
        self.assertEqual(CADENCE_FROM, '2026-12-13')
        self.assertEqual(len(post_hours('sp', '2026-12-13')), 6)
        self.assertEqual(len(post_hours('gms', '2026-12-13')), 6)
        self.assertEqual(len(post_hours('sin', '2026-12-13')), 3)
        self.assertEqual(len(post_hours('sp', '2026-12-12')), 2)   # today keeps the old two slots
        late = dt.datetime(2026, 12, 13, 23, 59, tzinfo=timezone_for('sp'))
        self.assertEqual(target(late, 'sp'), 6)
        self.assertEqual(daily_cap('ig', 99, '2026-12-13', 'sp'), 6)
        self.assertEqual(daily_cap('ig', 99, '2026-12-13', 'sin'), 3)

    def test_threads_and_pinterest_never_grow(self):
        self.assertEqual(daily_cap('threads', 6, '2026-12-13', 'gms'), 3)
        self.assertEqual(daily_cap('pinterest', 6, '2026-12-13', 'gms'), 2)
        self.assertEqual(daily_cap('youtube', 6, '2026-12-13', 'gms'), 6)

    def test_reels_and_carousels_alternate_reel_first(self):
        day = '2026-12-13'
        items = [dict(id=f'sp-{i}', brand='sp', date=day, slot=i, kind=k)
                 for i, k in enumerate(['carousel', 'reel', 'reel', 'carousel', 'reel'], 1)]
        state, order = {}, []
        while (item := next_item(items, 'sp', 'ig', day, state)):
            order.append(item['kind'])
            state[item['id'] + ':ig'] = 'success:'
        self.assertEqual(order, ['reel', 'carousel', 'reel', 'carousel', 'reel'])

    def test_a_day_holds_two_to_six_with_both_formats(self):
        day = '2026-12-13'
        mix = lambda reels, carousels: [dict(slot=i, kind='reel') for i in range(reels)] + \
            [dict(slot=10 + i) for i in range(carousels)]
        self.assertTrue(daily_inventory_complete(mix(3, 1), day))
        self.assertTrue(daily_inventory_complete(mix(5, 1), day))
        self.assertTrue(daily_inventory_complete(mix(1, 2), day))
        self.assertFalse(daily_inventory_complete(mix(6, 1), day))
        self.assertFalse(daily_inventory_complete(mix(4, 0), day))
        self.assertFalse(daily_inventory_complete(mix(0, 3), day))

    def test_a_slot_every_hour_until_15_january_then_ten(self):
        # Owner, 22 December 2026: the triple on every account for the holidays, as a rule that ends by itself. 30 December:
        # "almeno fino al 10/15 ... tantissimi, poi sempre tanti al giorno ma pochi meno".
        for brand in ('sp', 'sin'):
            # Owner, 29 December 2026: from the 30th a slot every hour, "tipo un 30 al giorno" with the lane for strangers.
            for day, slots in (('2026-12-22', 8), ('2026-12-29', 8), ('2026-12-30', 15 if brand == 'sp' else 16), ('2027-01-15', 15 if brand == 'sp' else 16), ('2027-01-16', 10)):
                hours = post_hours(brand, day)
                self.assertEqual((len(hours), list(hours)), (slots, sorted(set(hours))), (brand, day))
                self.assertEqual(daily_cap('ig', 99, day, brand), slots)
        self.assertEqual(len(post_hours('gms', '2026-12-25')), 16)
        mix = lambda reels, carousels: [dict(slot=i, kind='reel') for i in range(reels)] + \
            [dict(slot=10 + i) for i in range(carousels)]
        self.assertTrue(daily_inventory_complete(mix(2, 5), '2026-12-24'))
        self.assertFalse(daily_inventory_complete(mix(0, 7), '2026-12-24'))
        self.assertTrue(daily_inventory_complete(mix(2, 8), '2027-01-16'))
        self.assertFalse(daily_inventory_complete(mix(3, 8), '2027-01-16'))


if __name__ == '__main__':
    unittest.main()
