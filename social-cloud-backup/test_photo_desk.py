"""The editors' photo tool on small local examples: no network, no real queue, only Pillow and git."""
import contextlib
import hashlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT / 'editor-kit'), str(ROOT)]
import photo_desk as D  # noqa: E402
from PIL import Image  # noqa: E402


def item(slot, reel=False, **k):
    x = dict(id=f'sp-2027-01-08-{slot}', brand='sp', date='2027-01-08', slot=slot, title=f'Post {slot}', folder=f'queue/sp/2027-01-08/carousel-{slot}', sha256={}, **k)
    return dict(x, kind='reel', reel_dir=f'reel-{slot}') if reel else x


def printed(do, *args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        do(*args)
    return out.getvalue()


class PhotoDesk(unittest.TestCase):
    def test_a_number_is_a_pexels_photo_and_the_rest_is_nasa(self):
        self.assertEqual([u.split('?')[0].rsplit('.', 1)[1] for u in D.addresses('9271980')], ['jpeg', 'png'])
        self.assertIn('/PIA25217/PIA25217~medium.jpg', D.addresses('PIA25217')[0])
        self.assertIn('/PIA25217/PIA25217~large.jpg', D.addresses('PIA25217', 2400)[0])
        self.assertIn('nasa.gov/image/8109563/', D.addresses('nasa:8109563')[0])

    def test_slides_go_on_one_sheet_also_with_a_very_long_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / ('a_very_long_name_' * 8)
            folder.mkdir()
            for k in range(5):
                Image.new('RGB', (1080, 1350), (40 * k, 90, 120)).save(folder / f'slide-{k + 1:02d}.jpg')
            self.assertIn('5 slides', printed(D.look, f'{tmp}/look.jpg', [str(folder)]))
            with Image.open(f'{tmp}/look.jpg') as im:
                self.assertEqual(im.size, (4 * 486, 2 * 628))
            with self.assertRaises(SystemExit):
                D.look(f'{tmp}/empty.jpg', [tmp])

    def test_the_order_of_a_day_is_the_publishers_one(self):
        day = [item(1, True), item(2), item(3, True), item(4, publish_order=6), item(5, True), item(6, publish_order=4)]
        with mock.patch.object(D, 'queued', lambda: day), mock.patch.object(D, 'posts', lambda *a: [(day[5]['folder'], {'box': 'bare'})]):
            rows = printed(D.order, 'sp', '2027-01-08').splitlines()
        self.assertEqual([r.split()[0] for r in rows[1:]], ['10:47', '12:47', '14:47', '17:47', '20:47', '22:47'])
        self.assertEqual(rows[4].split(), '17:47 carousel 6 bare Post 6'.split())
        self.assertTrue(rows[6].endswith('Post 4'))

    def test_used_names_the_posts_that_show_a_photo(self):
        with mock.patch.object(D, 'posts', lambda b, since: [('queue/sp/2027-01-08/carousel-2', {'photo_sources': [
                'https://images.pexels.com/photos/111/pexels-photo-111.jpeg?w=1600#crop=0,0,1,1', 'https://images-assets.nasa.gov/image/PIA1/PIA1~orig.jpg']})] if b == 'sp' else []):
            self.assertEqual(printed(D.used, ['111', 'PIA1', '222']).splitlines(), ['111 sp/2027-01-08/carousel-2', 'PIA1 sp/2027-01-08/carousel-2', '222 free'])

    def test_sums_finds_a_changed_a_missing_and_an_extra_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            git = lambda *a: subprocess.run(['git', '-C', tmp, *a], check=True, capture_output=True)
            git('init', '-q')
            day = [item(1, True), item(2)]
            for x in day:
                (Path(tmp) / x['folder']).mkdir(parents=True)
                (Path(tmp) / x['folder'] / 'slide-01.jpg').write_bytes(b'slide of ' + x['id'].encode())
                x['sha256'] = {'slide-01.jpg': hashlib.sha256(b'slide of ' + x['id'].encode()).hexdigest()}
            (Path(tmp) / 'queue.json').write_text(json.dumps(day))
            git('add', '-A')
            with mock.patch.object(D.E, 'ROOT', Path(tmp)):
                self.assertIn('2 posts, 2 files, 0 wrong', printed(D.sums, 'sp-2027-01-08-[1-8]'))
                (Path(tmp) / day[1]['folder'] / 'slide-01.jpg').write_bytes(b'drawn again')
                (Path(tmp) / day[0]['folder'] / 'slide-01.jpg').unlink()
                (Path(tmp) / day[1]['folder'] / 'slide-02.jpg').write_bytes(b'left behind')
                git('add', '-A')
                out = io.StringIO()
                with contextlib.redirect_stdout(out), self.assertRaises(SystemExit):
                    D.sums('sp-2027-01-08-[1-8]')
        for what in ('carousel-1/slide-01.jpg: missing', 'carousel-2/slide-02.jpg: not in queue.json', 'carousel-2/slide-01.jpg: changed', '3 wrong'):
            self.assertIn(what, out.getvalue())


if __name__ == '__main__':
    unittest.main()
