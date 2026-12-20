"""Owner, 13 November 2026: Threads paused until 16 November, then one text-only post a day, 20 h apart."""
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'publishers', 'gms'))
os.environ.setdefault('THREADS_TOKEN_GMS', '')
import threads_publish as T
from policy import daily_cap


class ThreadsRule(unittest.TestCase):
    def test_limits(self):
        self.assertEqual(T.THREADS_RESUME, '2026-11-16')
        self.assertEqual(T.MAX_PER_DAY, 1)
        self.assertGreaterEqual(T.MIN_GAP, 20 * 60)

    def test_controller_cap(self):
        self.assertEqual(daily_cap('threads', 8, '2026-11-15'), 0)
        self.assertEqual(daily_cap('threads', 8, '2026-11-16'), 1)
        self.assertEqual(daily_cap('threads', 3, '2026-11-17'), 0)

    def test_text_is_short_and_clean(self):
        text = T.short_caption('One. Two? Three! Four.\n\nSave this.\n\nhttps://goodmessagestudio.com\n\n#sg')
        self.assertEqual(text, 'One. Two? Three!')
        self.assertNotIn('http', text)
        self.assertNotIn('#', text)

    def test_post_is_the_ideas_not_the_title(self):
        meta = {'title': 'Saturday morning ideas for a good day',
                'caption': 'Saturday morning ideas for a good day\n\nA slow Saturday morning sets the tone.\n\n'
                           'Discover hoodies at https://goodmessagestudio.com/.\n\nSave it.\n\n#GoodMessageStudio',
                'points': [['Wake up without an alarm', ['x'], 'y'], ['Breakfast at a kopitiam', ['x'], 'y'],
                           ['A walk in a park', ['x'], 'y'], ['Call your family', ['x'], 'y'],
                           ['Plan nothing until noon', ['x'], 'y']]}
        text = T.threads_text(meta)
        self.assertEqual(text, 'A slow Saturday morning sets the tone. Wake up without an alarm. '
                               'Breakfast at a kopitiam. A walk in a park. Plan nothing until noon.')
        self.assertNotIn('Saturday morning ideas', text)
        self.assertLessEqual(len(text), 280)
        no_points = dict(meta, points=None)
        self.assertEqual(T.threads_text(no_points), 'A slow Saturday morning sets the tone.')

    def test_photo_experiment(self):
        self.assertEqual(T.pick_mode('2026-11-29'), 'TEXT')
        self.assertEqual(T.pick_mode(T.PHOTO_FROM), 'IMAGE')
        self.assertEqual(T.pick_mode('2026-12-01'), 'TEXT')
        self.assertEqual(T.pick_mode('2026-12-02'), 'IMAGE')
        many = [('TEXT', 100)] * 5 + [('IMAGE', 300)] * 5
        self.assertEqual(T.pick_mode('2026-12-01', many), 'IMAGE')
        few_text = [('TEXT', 500)] * 5 + [('IMAGE', 100)] * 5
        self.assertEqual(T.pick_mode('2026-12-02', few_text), 'TEXT')
        self.assertEqual(T.pick_mode('2026-12-02', [('IMAGE', None)] * 9), 'IMAGE')  # no insights: alternate

    def test_slides_only_from_5_december(self):
        # Owner, 4 December 2026 replaces the 13 November text-only rule: carousels (max 3 slides) and videos
        # from FULL_FROM; before that only text or one photo, never a link.
        src = open(T.__file__, encoding='utf-8').read()
        self.assertIn('"media_type": "TEXT"', src)
        self.assertIn('[:3]', src)
        for d in ('2026-11-29', '2026-12-01', '2026-12-04'):
            self.assertIn(T.pick_mode(d), ('TEXT', 'IMAGE'))


if __name__ == '__main__':
    unittest.main()


class ThreadsFull(unittest.TestCase):
    def test_full_threads_from_5_december(self):
        self.assertEqual(T.FULL_FROM, '2026-12-05')
        self.assertEqual(T.FULL_MAX_PER_DAY, 6)  # owner, 20 December: GMS 15-20 a day, a little less on Threads
        self.assertGreaterEqual(T.FULL_GAP, 120)
        os.environ['GMS_PUBLIC_VIDEO_URL'] = 'https://example.com/reel.mp4'
        try:
            mode, params = T.media_params('/x', {}, 'hi', None, 'u', 't')
        finally:
            os.environ.pop('GMS_PUBLIC_VIDEO_URL')
        self.assertEqual((mode, params['media_type'], params['video_url']), ('VIDEO', 'VIDEO', 'https://example.com/reel.mp4'))
