import sys
import unittest
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent / 'editor-kit'))
import photo_carousel as P  # noqa: E402


def spec(brand, heading='Only the rules'):
    return dict(brand=brand, title='A title', points=[[heading, 'A line.', 'A punch.']] * 5,
                cta=dict(title='Save the story.', line='A line.', pill='@handle'), photos=[], caption='')


class Glyphs(unittest.TestCase):
    """20 December 2026: the cover's "swipe →" printed a NO GLYPH box, because the brand fonts are latin subsets."""

    def test_the_check_sees_a_missing_arrow(self):
        for b in P.BRANDS.values():
            self.assertEqual(P.missing_glyphs('swipe →', b['body']), '→')
            self.assertEqual(P.missing_glyphs('«14,00 €» é ñ ü ’', b['body']), '')

    def test_a_slide_with_a_missing_glyph_is_refused(self):
        self.assertEqual(P.glyph_issues(spec('sp')), [])
        self.assertTrue(P.glyph_issues(spec('sp', 'Then → now')))
        with self.assertRaises(ValueError):
            P.render(spec('gms', 'Then → now'), '/nonexistent/never-written')

    def test_cover_draws_the_arrow_without_a_glyph(self):
        self.assertNotIn('→', P.SWIPE)
        img = Image.new('RGB', (1600, 1600), (90, 110, 130))
        for brand in P.BRANDS:
            self.assertEqual(P.slide_cover(P.BRANDS[brand], 'A title', img).size, (P.W, P.H))


if __name__ == '__main__':
    unittest.main()
