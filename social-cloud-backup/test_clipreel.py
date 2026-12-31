"""Reels cut from real photos and footage (owner, 22 December 2026): captions, words on screen and one tiny real render."""
import importlib.util, json, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT / 'videokit3d'), str(ROOT / 'editor-kit')]
import clipreel as C  # noqa: E402
from unittest.mock import patch

from PIL import Image  # noqa: E402

import numpy as np  # noqa: E402

READY = shutil.which('ffmpeg') and importlib.util.find_spec('soundfile')


class ClipReel(unittest.TestCase):
    def test_captions_are_short_and_never_end_on_a_loose_word(self):
        self.assertEqual(C.chunks("There's no English word for this."), ["There's no English", 'word for this.'])
        self.assertEqual(C.chunks('No legs. It screws itself forward.')[0], 'No legs.')
        for part in C.chunks('Send this to the one who always stays last, at the table of the house.'):
            self.assertTrue(1 <= len(part.split()) <= 4, part)
            self.assertNotIn(part.split()[-1].lower(), C.pc.LOOSE)

    def test_a_sentence_never_stays_over_the_next_one(self):
        two = C.spoken(['A sock,', 'on an air vent.'], [(8.0, 8.5), (8.38, 9.28)], 9.34, 0.45)
        self.assertEqual([(x['at'], x['to']) for x in two], [(8.0, 8.38), (8.38, 9.34)])
        self.assertEqual([x['y'] for x in C.spoken(['One,', 'two.'], [(0, 0.5), (0.4, 1)], 9, [0.2, 0.7])], [0.2, 0.7])

    def test_words_and_photos_fill_the_frame(self):
        img = Image.new('RGB', (800, 600), (90, 110, 130))
        for move in ('in', 'out', 'left', 'right', 'up', 'down'):
            for p in (0, 1):
                self.assertEqual(C.photo_frame(img, dict(move=move), p).size, (C.W, C.H))
        layer = C.boxes('Touchdown confirmed.', 'sin', 'accent', 92, 0.7)
        self.assertEqual((layer.size, layer.mode), ((C.W, C.H), 'RGBA'))
        self.assertGreater(layer.getbbox()[1], 0.68 * C.H)

    def test_the_writer_can_choose_where_a_line_breaks(self):
        rows = []
        with patch.object(C.pc, 'text_boxes', side_effect=lambda layer, ls, *a: rows.append(ls)):
            C.boxes("Send this to|your “I'm fine” friend.", 'gms', 'white', 88, 0.7)
        self.assertEqual(rows, [['Send this to', "your “I'm fine” friend."]])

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

    def test_the_title_stays_inside_the_profile_grid(self):
        # The owner's screenshots of 26 December: titles at the top of the cover were cut in the grid.
        hook = dict(text='“I only had a salad.”|Every group has one.', size=96)
        self.assertIsNone(C.grid_cut(dict(hook, y=0.3), 'sp'))
        for y in (0.04, 0.1, 0.8):
            low, high = map(float, C.grid_cut(dict(hook, y=y), 'sp').split(' to '))
            self.assertTrue(0.12 < low < 0.16 < 0.6 < high < 0.85, (y, low, high))
            self.assertIsNone(C.grid_cut(dict(hook, y=low), 'sp'))
            self.assertIsNone(C.grid_cut(dict(hook, y=high), 'sp'))

    def test_clean_words_are_white_letters_without_a_box(self):
        layer = C.boxes('One night here costs|*$35,000.*', 'sp', 'clean', 94, .145)
        self.assertEqual((layer.size, layer.mode), ((C.W, C.H), 'RGBA'))
        ink = layer.getchannel('A').point(lambda v: 255 * (v > 200)).getbbox()
        self.assertTrue(ink[0] >= 60 and ink[2] <= C.W - 60 and ink[1] >= C.GRID[0], ink)
        self.assertGreater(ink[3] - ink[1], 94)                                        # two lines
        solid = [layer.getpixel((x, y)) for y in range(ink[1], ink[3], 6) for x in range(ink[0], ink[2], 6)]
        self.assertLess(sum(p[3] > 200 for p in solid) / len(solid), .35)               # letters, not a filled box
        self.assertIsNone(C.grid_cut(dict(text='One night here costs|*$35,000.*', style='clean', size=94, y=.145), 'sp'))
        ink = C.boxes('Link in *bio.*', 'gms', 'ink', 84, .865); seen = [p for p in ink.crop((0, int(.86 * C.H), C.W, int(.93 * C.H))).getdata() if p[3] > 200]
        self.assertTrue(seen and all(max(p[:3]) < 40 for p in seen), 'style ink: dark letters and no shade, for a white picture')
        shade = [sum(C.boxes('Rate the *parking.*', 'sin', k, 84, .145).getchannel('A').histogram()[90:200]) for k in ('clean', 'deep')]
        self.assertGreater(shade[1], shade[0] * 1.3, 'style deep: the same letters on a darker, wider shade')
        long = C.boxes('Astronauts work down here for six hours at a time', 'sp', 'clean', 84, .145).getchannel('A').point(lambda v: 255 * (v > 200)).getbbox()
        self.assertTrue(long[0] >= 60 and long[2] <= C.W - 60, long)                     # a long line breaks by itself

    def test_two_grades_can_be_joined(self):
        self.assertEqual(C.graded({'grade': 'bright+grey'}), f",{C.GRADES['bright']},{C.GRADES['grey']}")
        self.assertEqual((C.graded({}), C.graded({'grade': None})), ('', ''))

    @unittest.skipUnless(shutil.which('ffmpeg'), 'ffmpeg is needed')
    def test_two_clips_one_above_the_other(self):
        with tempfile.TemporaryDirectory() as t:
            for name, colour in (('a', 'red'), ('b', 'blue')):
                subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', f'color={colour}:s=640x360:r=30:d=0.5', f'{t}/{name}.mp4'], check=True)
            shot = {'clip': f'{t}/a.mp4', 'from': 0, 'stack': [[100, 0, 400, 360], {'clip': f'{t}/b.mp4', 'from': 0.1, 'crop': [0, 0, 400, 360]}]}
            a = C.read_clip(shot, 24)  # longer than either clip: the last frame stays
            self.assertEqual(a.shape, (24, C.H, C.W, 3))
            for f in (0, 23):
                self.assertGreater(int(a[f, 300, 500, 0]), 200)
                self.assertGreater(int(a[f, 1500, 500, 2]), 200)
            seen = C.preview((shot, 0, 24, [], ''))
            self.assertEqual([at for at, _ in seen], [0.13, 0.4, 0.67])
            self.assertTrue(all(fr.getpixel((180, 100))[0] > 200 and fr.getpixel((180, 500))[2] > 200 for _, fr in seen))
            alone = {'stack': [{'clip': f'{t}/a.mp4', 'from': 0, 'crop': [100, 0, 400, 360]}, shot['stack'][1]]}  # each view names its own clip
            self.assertEqual([fr.getpixel((180, 500)) for _, fr in C.preview((alone, 0, 24, [], ''))], [fr.getpixel((180, 500)) for _, fr in seen])

    @unittest.skipUnless(shutil.which('ffmpeg'), 'ffmpeg is needed')
    def test_each_of_two_stacked_clips_has_its_own_grade(self):
        with tempfile.TemporaryDirectory() as t:
            subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'color=0x505050:s=640x360:r=30:d=0.5', f'{t}/a.mp4'], check=True)
            view = {'clip': f'{t}/a.mp4', 'from': 0, 'crop': [100, 0, 400, 360]}
            level = lambda shot: [int(C.read_clip(shot, 2)[1, y, 500, 1]) for y in (300, 1500)]
            top, bottom = level({'stack': [view, dict(view, grade='bright')]})
            self.assertGreater(bottom, top + 15)  # only the view that asks for it
            both = level({'stack': [view, view], 'grade': 'bright'})
            self.assertLess(abs(both[0] - both[1]), 3)  # the grade of the shot goes over the whole picture, once
            self.assertLess(abs(both[0] - bottom), 3)

    @unittest.skipUnless(shutil.which('ffmpeg'), 'ffmpeg is needed')
    def test_a_logo_can_be_filled_from_what_is_around_it(self):
        with tempfile.TemporaryDirectory() as t:
            subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'color=red:s=640x360:r=30:d=0.5', '-vf',
                            'drawbox=x=300:y=160:w=40:h=40:color=blue:t=fill', '-pix_fmt', 'yuv444p', f'{t}/a.mp4'], check=True)
            shot = {'clip': f'{t}/a.mp4', 'from': 0, 'crop': [220, 0, 200, 360]}
            path = {'clip': f'{t}/a.mp4', 'from': 0, 'path': [[0, 0.5, 0.5, 1], [1, 0.5, 0.5, 1]]}
            box = {'hide': [[290, 150, 60, 60]]}
            middle = lambda s: [int(v) for v in C.read_clip(s, 2)[1, C.H // 2, C.W // 2]]
            seen = lambda s: next(C.clip_frames(s, 1)).getpixel((320, 180))
            for before, after in ((middle(shot), middle(dict(shot, **box))), (seen(path), seen(dict(path, **box)))):
                self.assertGreater(before[2], 200)
                self.assertGreater(after[0], 200)
                self.assertLess(after[2], 60)

    def test_a_socialperks_reel_never_states_the_terms_while_they_change(self):
        spec = dict(brand='sp', title='Your January tables', hook={'text': 'Paid today.'}, texts=[{'text': 'Set it up:|trysocialperks.com'}],
                    say=[{'text': 'We take ten percent of the gifts you sell.', 'caps': ['We take 10%']}], shots=[])
        with tempfile.TemporaryDirectory() as t:
            (Path(t) / 'r.json').write_text(json.dumps(spec))
            with self.assertRaises(SystemExit) as stop:
                C.main(Path(t) / 'r.json', Path(t) / 'out')
        self.assertIn('states the terms', str(stop.exception))
        self.assertEqual(C.content_review.offer_words(C.spoken_and_written(dict(spec, say=[{'text': 'Set it up before dinner.'}]))), '')

    def test_karaoke_has_a_layer_for_every_word_and_the_line_never_moves(self):
        ls = C.said_words(['You push', 'forward.'], [(0.0, 'You'), (0.3, 'push'), (0.7, 'forward')], 1.2, 2.0, 9.0, 0.66)
        self.assertEqual([(x['text'], x['style']) for x in ls], [('You push', 'karaoke:0'), ('You push', 'karaoke:1'), ('forward.', 'karaoke:0')])
        self.assertEqual([round(x['at'], 2) for x in ls], [2.0, 2.3, 2.7])
        self.assertTrue(all(a['to'] == b['at'] for a, b in zip(ls, ls[1:])))
        a, b = (C.boxes('You push', 'sp', f'karaoke:{i}', 104, 0.66).getbbox() for i in (0, 1))
        self.assertLessEqual(max(abs(p - q) for p, q in zip(a, b)), 12)   # only the weight of a word changes

    def test_numbers_written_in_figures_keep_the_time_of_the_words(self):
        ls = C.said_words(['the food diaries', 'of 700 people.'], [(0, 'the'), (.2, 'food'), (.5, 'diaries'), (1, 'of'), (1.2, 'seven'), (1.5, 'hundred'), (1.9, 'people')], 2.4, 0, 9, 0.66)
        at = [x['at'] for x in ls]
        self.assertEqual(len(ls), 6)
        self.assertEqual(at, sorted(at))
        self.assertLess(at[-1], 2.4)

    @unittest.skipUnless(READY, 'ffmpeg and soundfile are needed: the publisher runs these tests without soundfile')
    def test_two_people_talk_each_with_a_voice_and_a_colour(self):
        import numpy as np
        from voicestory import SR
        calls, seen = [], []
        say = lambda text, voice, rate, *a: calls.append((text, voice, rate)) or (np.full(SR, 0.5, np.float32), [(0.1, text)])
        with tempfile.TemporaryDirectory() as t, patch.object(C, 'ask_voice', say), \
                patch.object(C, 'spoken', side_effect=lambda *a: seen.append(a[4]) or []):
            Image.new('RGB', (900, 1200), (200, 30, 30)).save(f'{t}/p.jpg')
            spec = {'brand': 'sp', 'title': 'x', 'voice': 'narrator', 'rate': '+4%', 'hook': {'text': 'Pizza?', 'to': 0.5, 'y': 0.2}, 'shots': [{'at': 0, 'photo': f'{t}/p.jpg'}],
                    'say': [{'text': 'Pizza?'}, {'text': 'Had it yesterday.', 'voice': 'friend', 'rate': '+9%', 'style': 'accent'}]}
            Path(t, 's.json').write_text(json.dumps(spec))
            C.main(f'{t}/s.json', f'{t}/out', sheet=True)
            self.assertTrue(Path(t, 'out/sheet.jpg').exists())
        self.assertEqual(calls, [('Pizza?', 'narrator', '+4%'), ('Had it yesterday.', 'friend', '+9%')])
        self.assertEqual(seen, ['white', 'accent'])

    @unittest.skipUnless(READY, 'ffmpeg and soundfile are needed for the render')
    def test_a_real_render_is_a_publishable_file(self):
        with tempfile.TemporaryDirectory() as t:
            t = Path(t)
            Image.new('RGB', (900, 1200), (200, 120, 60)).save(t / 'a.jpg')
            subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'testsrc=s=640x360:r=30:d=1', '-f', 'lavfi', '-i', 'sine=440:d=1', '-shortest', str(t / 'c.mp4')], check=True)
            spec = dict(brand='sin', title='A title', seconds=0.8, hook=dict(text='A title', to=0.4, y=0.2),
                        shots=[dict(at=0, clip=str(t / 'c.mp4'), **{'from': 0}, crop=[100, 0, 200, 360]), dict(at=0.4, photo=str(t / 'a.jpg'), move='in')],
                        sound=[dict(clip=str(t / 'c.mp4'), **{'from': 0}, to=0.8, at=0)])
            (t / 's.json').write_text(json.dumps(spec))
            C.main(t / 's.json', t / 'out')
            info = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,width,height,r_frame_rate', '-of', 'json', str(t / 'out/reel.mp4')]))['streams']
            self.assertEqual({s['codec_name'] for s in info}, {'h264', 'aac'})
            v = next(s for s in info if s['codec_name'] == 'h264')
            self.assertEqual((v['width'], v['height'], v['r_frame_rate']), (1080, 1920, '30/1'))
            self.assertEqual(Image.open(t / 'out/cover.jpg').size, (1080, 1920))
            (t / 's.json').write_text(json.dumps(dict(spec, cover=0.6)))
            C.main(t / 's.json', t / 'out')
            r, g, b = Image.open(t / 'out/cover.jpg').resize((1, 1)).getpixel((0, 0))  # the photo, not the first shot
            self.assertTrue(abs(r - 200) < 20 and abs(g - 120) < 20 and abs(b - 60) < 20, (r, g, b))

    @unittest.skipUnless(READY, 'ffmpeg and soundfile are needed for the render')
    def test_a_film_with_real_sound_and_a_piece_of_music(self):
        with tempfile.TemporaryDirectory() as t:
            t = Path(t)
            subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'testsrc=s=640x360:r=30:d=1.2', '-f', 'lavfi', '-i', 'sine=200:d=1.2', '-shortest', str(t / 'c.mp4')], check=True)
            subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'sine=880:d=3', '-ac', '2', str(t / '7.mp3')], check=True)
            spec = dict(brand='sp', title='A title', seconds=1.0, voice=None, hook=dict(text='A *title*', to=.5, y=.15, style='clean', size=94), texts=[dict(text='Then *this.*', at=.55, to=1.0, y=.15, style='clean', size=84)],
                        shots=[dict(at=0, clip=str(t / 'c.mp4'), **{'from': 0}, path=[[0, .5, .5, 1]])], sound=[dict(clip=str(t / 'c.mp4'), **{'from': 0}, to=1.0, at=0, gain=.4)],
                        music=dict(track=7, **{'from': 1.0}, gain=.6))
            (t / 's.json').write_text(json.dumps(spec))
            with patch.object(C, 'MUSIC', t):
                C.main(t / 's.json', t / 'out')
            raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(t / 'out/reel.mp4'), '-vn', '-ac', '1', '-ar', '8000', '-f', 'f32le', '-'])
            x = np.frombuffer(raw, np.float32)
            tone = lambda hz: abs(np.dot(x, np.exp(-2j * np.pi * hz * np.arange(len(x)) / 8000))) / len(x)  # noqa: E731
            self.assertGreater(min(tone(200), tone(880)), 10 * tone(1500))               # both are heard
            self.assertLess(np.abs(x).max(), 1.0)
            spec['music']['hush'] = [[.3, .7]]                                          # the music stops, the real sound does not
            (t / 's.json').write_text(json.dumps(spec))
            with patch.object(C, 'MUSIC', t):
                C.main(t / 's.json', t / 'out')
            raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(t / 'out/reel.mp4'), '-vn', '-ac', '1', '-ar', '8000', '-f', 'f32le', '-'])
            whole, x = np.frombuffer(raw, np.float32), None
            x = whole[int(.4 * 8000):int(.6 * 8000)]
            self.assertLess(tone(880), tone(200) / 10)
            x = whole[int(.05 * 8000):int(.25 * 8000)]
            self.assertGreater(tone(880), tone(200) / 10)


if __name__ == '__main__':
    unittest.main()
