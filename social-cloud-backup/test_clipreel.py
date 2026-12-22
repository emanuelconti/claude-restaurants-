"""Reels cut from real photos and footage (owner, 22 December 2026): captions, words on screen and one tiny real render."""
import importlib.util, json, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT / 'videokit3d'), str(ROOT / 'editor-kit')]
import clipreel as C  # noqa: E402
from PIL import Image  # noqa: E402

READY = shutil.which('ffmpeg') and importlib.util.find_spec('soundfile')


class ClipReel(unittest.TestCase):
    def test_captions_are_short_and_never_end_on_a_loose_word(self):
        self.assertEqual(C.chunks("There's no English word for this."), ["There's no English", 'word for this.'])
        self.assertEqual(C.chunks('No legs. It screws itself forward.')[0], 'No legs.')
        for part in C.chunks('Send this to the one who always stays last, at the table of the house.'):
            self.assertTrue(1 <= len(part.split()) <= 4, part)
            self.assertNotIn(part.split()[-1].lower(), C.pc.LOOSE)

    def test_words_and_photos_fill_the_frame(self):
        img = Image.new('RGB', (800, 600), (90, 110, 130))
        for move in ('in', 'out', 'left', 'right', 'up', 'down'):
            for p in (0, 1):
                self.assertEqual(C.photo_frame(img, dict(move=move), p).size, (C.W, C.H))
        layer = C.boxes('Touchdown confirmed.', 'sin', 'accent', 92, 0.7)
        self.assertEqual((layer.size, layer.mode), ((C.W, C.H), 'RGBA'))
        self.assertGreater(layer.getbbox()[1], 0.68 * C.H)

    def test_the_camera_travels_and_stays_inside_the_photo(self):
        path = [[0, 0.1, 0.5, 1], [2, 0.1, 0.5, 1], [3, 0.9, 0.9, 4]]
        self.assertEqual(C.camera(path, 1), [0.1, 0.5, 1])
        self.assertEqual(C.camera(path, 9), [0.9, 0.9, 4])
        self.assertAlmostEqual(C.camera(path, 2.5)[2], 2)
        self.assertAlmostEqual(C.camera(path, 2.25, ease=False)[0], 0.3)
        img = Image.new('RGB', (6000, 5000), (180, 90, 40))
        levels = C.looks(img, path)
        self.assertGreater(len(levels), 1)
        for t in (0, 2.2, 2.6, 5):
            frame = C.path_frame(levels, img.size, dict(path=path), t)
            self.assertEqual((frame.size, frame.getpixel((0, 0)), frame.getpixel((C.W - 1, C.H - 1))), ((C.W, C.H), (180, 90, 40), (180, 90, 40)))

    @unittest.skipUnless(READY, 'ffmpeg and soundfile are needed for the render')
    def test_a_real_render_is_a_publishable_file(self):
        with tempfile.TemporaryDirectory() as t:
            t = Path(t)
            Image.new('RGB', (900, 1200), (200, 120, 60)).save(t / 'a.jpg')
            subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'testsrc=s=640x360:r=30:d=1', '-f', 'lavfi', '-i', 'sine=440:d=1', '-shortest', str(t / 'c.mp4')], check=True)
            spec = dict(brand='sin', title='A title', seconds=0.8, hook=dict(text='A title', to=0.4),
                        shots=[dict(at=0, clip=str(t / 'c.mp4'), **{'from': 0}, crop=[100, 0, 200, 360]), dict(at=0.4, photo=str(t / 'a.jpg'), move='in')],
                        sound=[dict(clip=str(t / 'c.mp4'), **{'from': 0}, to=0.8, at=0)])
            (t / 's.json').write_text(json.dumps(spec))
            C.main(t / 's.json', t / 'out')
            info = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,width,height,r_frame_rate', '-of', 'json', str(t / 'out/reel.mp4')]))['streams']
            self.assertEqual({s['codec_name'] for s in info}, {'h264', 'aac'})
            v = next(s for s in info if s['codec_name'] == 'h264')
            self.assertEqual((v['width'], v['height'], v['r_frame_rate']), (1080, 1920, '30/1'))
            self.assertEqual(Image.open(t / 'out/cover.jpg').size, (1080, 1920))


if __name__ == '__main__':
    unittest.main()
