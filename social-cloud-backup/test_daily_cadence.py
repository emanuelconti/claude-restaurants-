"""Owner, 12 December 2026: more Reels a day, alternating with carousels, Threads and Pinterest unchanged."""
import datetime as dt
import unittest
from policy import CADENCE_FROM, daily_cap, daily_inventory_complete, next_item, post_hours, target, timezone_for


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


if __name__ == '__main__':
    unittest.main()
