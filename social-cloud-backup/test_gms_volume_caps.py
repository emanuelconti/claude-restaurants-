"""Owner, 20 December 2026: GMS posts 15-20 times a day. A publisher's own ceiling must never be stricter than
policy.py and the controller: an attempt that ends on "daily cap" keeps the item held for two hours and then drops
it, and one that exits "too soon" reads as a platform stop that locks the channel until an operator clears it."""
import os, re, sys, unittest
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, 'publishers', 'gms'))
os.environ.setdefault('THREADS_TOKEN_GMS', '')
import policy
import channel_guard as G
import fb_publish as F
import ig_publish as IG
import threads_publish as T

CONTROLLER = open(os.path.join(HERE, 'controller.py'), encoding='utf-8').read()


def cap(channel, day=policy.GMS_MAX_FROM):
    return policy.daily_cap(channel, len(policy.post_hours('gms', day)), day, 'gms')


class GmsVolumeCaps(unittest.TestCase):
    def test_instagram_and_facebook_take_every_hourly_slot(self):
        self.assertEqual(cap('ig'), 16)
        self.assertEqual(cap('facebook'), 16)
        self.assertGreaterEqual(IG.DAILY_CAP, cap('ig'))
        self.assertGreaterEqual(F.MAX_PER_DAY, cap('facebook'))

    def test_facebook_gap_is_never_stricter_than_the_controller(self):
        controller_gap = int(re.search(r"fb_gap=(\d+) if b=='gms'", CONTROLLER).group(1))
        self.assertLessEqual(F.MIN_GAP, controller_gap)

    def test_threads_youtube_pinterest_ceilings(self):
        self.assertGreaterEqual(T.FULL_MAX_PER_DAY, cap('threads'))
        controller_gap = int(re.search(r"gap_ok\(posts\+receipt_stamps\(tag\),brand_now,(\d+) if", CONTROLLER).group(1))
        self.assertLessEqual(T.FULL_GAP, controller_gap)
        self.assertGreaterEqual(G.DAILY_CAP, max(cap('youtube'), cap('pinterest')))
        self.assertLessEqual(G.MIN_GAP, 0)


if __name__ == '__main__':
    unittest.main()
