"""Owner, 21 December 2026: short, easy posts for every brand (content_review.wordy_issues)."""
import json, tempfile, unittest
from pathlib import Path
import content_review as C


class ShortPosts(unittest.TestCase):
    def item(self, root, title, points, caption, date='2026-12-22'):
        f = Path(root) / 'queue/gms' / date / 'carousel-1'; f.mkdir(parents=True)
        (f / 'carousel.json').write_text(json.dumps(dict(title=title, points=points, caption=caption)))
        return dict(id=f'gms-{date}-1', date=date, folder=f'queue/gms/{date}/carousel-1')

    def test_short_passes_long_fails(self):
        with tempfile.TemporaryDirectory() as r:
            ok = self.item(r, 'Unpopular opinion: no gifts still means a gift', [['Send this to her', [], '']], 'Short.\n\n#a #b')
            self.assertEqual(C.wordy_issues(r, [ok]), [])
        with tempfile.TemporaryDirectory() as r:
            bad = self.item(r, 'One two three four five six seven eight nine ten', [['a b c d e f g h i j k', [], '']], ' '.join(['w'] * 71))
            self.assertEqual(len(C.wordy_issues(r, [bad])), 3)

    def test_older_days_untouched(self):
        with tempfile.TemporaryDirectory() as r:
            old = self.item(r, ' '.join(['w'] * 20), [], '', date='2026-12-21')
            self.assertEqual(C.wordy_issues(r, [old]), [])


if __name__ == '__main__':
    unittest.main()
