import tempfile, unittest
from pathlib import Path
from PIL import Image, ImageDraw
import content_review as C


def slide(path, photo):
    im = Image.new('RGB', (1080, 1350), (20, 20, 26))
    if photo:
        px = im.load()
        for y in range(0, 1350, 6):
            for x in range(0, 1080, 6):
                c = ((x * 7 + y * 3) % 255, (x * y) % 251, (y * 5) % 241)
                for dy in range(6):
                    for dx in range(6):
                        if x + dx < 1080 and y + dy < 1350:
                            px[x + dx, y + dy] = c
    ImageDraw.Draw(im).text((80, 200), 'Words on a slide', fill=(240, 240, 240))
    im.save(path, quality=90)


class PhotoLed(unittest.TestCase):
    def make(self, root, photos):
        folder = Path(root) / 'queue/sp/2026-12-20/carousel-2'
        folder.mkdir(parents=True)
        for i, p in enumerate(photos, 1):
            slide(folder / f'slide-{i:02d}.jpg', p)
        return [dict(id='sp-2026-12-20-2', brand='sp', date='2026-12-20', folder='queue/sp/2026-12-20/carousel-2')]

    def test_text_only_carousel_is_refused(self):
        with tempfile.TemporaryDirectory() as root:
            self.assertTrue(C.text_only_carousel_issues(root, self.make(root, [False] * 7)))

    def test_photo_led_carousel_passes(self):
        with tempfile.TemporaryDirectory() as root:
            self.assertEqual(C.text_only_carousel_issues(root, self.make(root, [True] * 6 + [False])), [])

    def test_reel_companion_is_checked_from_20_december(self):
        with tempfile.TemporaryDirectory() as root:
            items = self.make(root, [False] * 7)
            items[0].update(kind='reel', date='2026-12-20')
            self.assertTrue(C.text_only_carousel_issues(root, items))
            items[0].update(date='2026-12-19')
            self.assertEqual(C.text_only_carousel_issues(root, items), [])

    def test_older_days_are_not_checked(self):
        with tempfile.TemporaryDirectory() as root:
            items = self.make(root, [False] * 7)
            self.assertEqual(C.text_only_carousel_issues(root, items, since='2026-12-21'), [])


if __name__ == '__main__':
    unittest.main()
