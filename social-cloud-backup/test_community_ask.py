import datetime, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'publishers' / 'gms'))
import carousels as C


class CommunityAsk(unittest.TestCase):
    """4 Dec 2026: one community question per caption, copied from the top-20 research."""
    CAP = ("Title\n\nHook line.\n\nHook line. Everyday friendship. Discover message hoodies at https://goodmessagestudio.com/."
           "\n\n" + C.CAPTION_SAVE + "\n\n" + C.SHIPS_LINE + "\n\n#goodmessagestudio")

    def test_ask_before_save_and_hook_once(self):
        out = C.market_caption(self.CAP, datetime.date(2026, 12, 7))
        asks = [a for a in C.COMMUNITY_ASKS if a in out]
        self.assertEqual(len(asks), 1)
        self.assertLess(out.index(asks[0]), out.index(C.CAPTION_SAVE))
        self.assertEqual(out.count('Hook line.'), 1)
        self.assertIn(C.CAPTION_SAVE, out)  # Facebook swaps the save line for the shop link

    def test_idempotent(self):
        d = datetime.date(2026, 12, 8)
        once = C.market_caption(self.CAP, d)
        self.assertEqual(C.market_caption(once, d), once)
        later = C.market_caption(once, datetime.date(2026, 12, 9))  # another day adds local tags, never a second ask
        self.assertEqual(sum(later.count(a) for a in C.COMMUNITY_ASKS), 1)


if __name__ == '__main__':
    unittest.main()
