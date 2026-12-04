"""Owner's 4 December schedule must reach each channel without exceeding its cap."""
import datetime as dt
import unittest
from policy import daily_cap, daily_inventory_complete, target, timezone_for


class TwoPostRule(unittest.TestCase):
    def test_market_boundaries_and_channel_admission(self):
        for brand, hour, minute in [('sp',14,47),('sin',12,23)]:
            noon = dt.datetime(2026,12,4,hour,minute,tzinfo=timezone_for(brand))
            evening = noon.replace(hour=20)
            for now, expected in [(noon-dt.timedelta(seconds=1),0),(noon,1),
                                  (evening-dt.timedelta(seconds=1),1),(evening,2)]:
                due = target(now,brand)
                self.assertEqual(due,expected)
                for channel in ('ig','youtube','facebook','pinterest'):
                    self.assertEqual(daily_cap(channel,due,'2026-12-04'),expected)
                self.assertEqual(daily_cap('threads',due,'2026-12-04'),int(expected==2))

    def test_gms_three_a_day_threads_one_pinterest_two(self):
        sgt = timezone_for('gms')
        for (h, m), due in [((12,16),0),((12,17),1),((17,16),1),((17,17),2),((20,16),2),((20,17),3),((23,59),3)]:
            now = dt.datetime(2026,12,5,h,m,tzinfo=sgt)
            self.assertEqual(target(now,'gms'),due)
            for channel in ('ig','youtube','facebook'):
                self.assertEqual(daily_cap(channel,due,'2026-12-05','gms'),due)
            self.assertEqual(daily_cap('pinterest',due,'2026-12-05','gms'),min(due,2))
            self.assertEqual(daily_cap('threads',due,'2026-12-05','gms'),due)   # owner, 4 December: Threads every slot
        self.assertEqual(daily_cap('ig',99,'2026-12-05','gms'),3)
        self.assertEqual(daily_cap('ig',99,'2026-12-05','sp'),2)
        self.assertEqual(daily_cap('threads',99,'2026-12-05','gms'),3)
        self.assertEqual(daily_cap('threads',99,'2026-12-04','gms'),1)

    def test_three_item_compact_day(self):
        self.assertTrue(daily_inventory_complete([dict(slot=1,kind='reel'),dict(slot=2),dict(slot=3)],'2026-12-05'))
        self.assertTrue(daily_inventory_complete([dict(slot=1,kind='reel'),dict(slot=2,kind='reel'),dict(slot=3)],'2026-12-05'))
        self.assertFalse(daily_inventory_complete([dict(slot=i,kind='reel') for i in (1,2,3)],'2026-12-05'))

    def test_overdue_slots_cannot_raise_new_caps(self):
        for day in (None,'2026-12-04','2027-01-01'):
            for channel in ('ig','youtube','facebook','pinterest'):
                self.assertEqual(daily_cap(channel,99,day),2)
            self.assertEqual(daily_cap('threads',99,day),1)
        self.assertEqual(daily_cap('threads',8,'2026-11-15'),0)
        self.assertEqual(daily_cap('ig',8,'2026-12-03'),8)

    def test_compact_inventory_requires_both_formats_and_distinct_slots(self):
        compact=[dict(slot=1,kind='reel'),dict(slot=2)]
        self.assertTrue(daily_inventory_complete(compact,'2026-12-04'))
        self.assertFalse(daily_inventory_complete(compact,'2026-12-03'))
        for rows in (compact[:1], [dict(slot=1),dict(slot=2)],
                     [dict(slot=1,kind='reel'),dict(slot=2,kind='reel')],
                     [dict(slot=1,kind='reel'),dict(slot=1)]):
            self.assertFalse(daily_inventory_complete(rows,'2026-12-04'))
        self.assertTrue(daily_inventory_complete([dict(slot=i) for i in range(1,9)],'2026-12-04'))
