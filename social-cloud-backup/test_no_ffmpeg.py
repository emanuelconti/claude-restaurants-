"""Publish runners may have no ffmpeg (4 December 2026): YouTube and Facebook Reels must still probe the video."""
import glob, sys, unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE / 'publishers' / 'gms'))


class NoFfmpeg(unittest.TestCase):
    def video(self):
        files = sorted(glob.glob(str(HERE / 'queue' / 'gms' / '*' / 'reel-*' / 'reel.mp4')))
        if not files:
            self.skipTest('no reviewed Reel in the queue')
        return files[-1]

    def test_mp4_boxes_give_size_duration_and_audio(self):
        import mp4info as M
        i = M.info(self.video())
        self.assertEqual((i['width'], i['height']), (1080, 1920))
        self.assertTrue(i['audio']); self.assertTrue(7 <= i['seconds'] <= 45.5)   # media_checks.check_video, voiced

    def test_publishers_probe_without_ffprobe(self):
        import youtube_publish as Y, fb_reel_publish as FR
        v = self.video()
        with patch('shutil.which', return_value=None):
            w, h, s = Y.probe(v)
            self.assertEqual((w, h), (1080, 1920))
            self.assertGreater(FR.probe(v)['seconds'], 7)


if __name__ == '__main__':
    unittest.main()
