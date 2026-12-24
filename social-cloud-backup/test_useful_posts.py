"""Owner, 24 December 2026: every carousel solves a problem or gives something (content_review.useful_*)."""
import json, tempfile, unittest
from pathlib import Path
import content_review as C

META = dict(title='5 signs of a good bar', points=[['The menu is short.', 'Fewer dishes, fresher food.']] * 5,
            gives='You can pick a good bar from the street.', model='3 signs you found a real Barcelona bar')


class UsefulPosts(unittest.TestCase):
    def test_numbers_in_a_title(self):
        for title, n in (('5 things', 5), ('¿8 señales?', 8), ('Tres frases', 3), ('“Five texts', 5), ('2026 is here', None), ('One friend', None), ('', None)):
            self.assertEqual(C.promised(title), n, title)

    def test_every_shape_of_point_is_read(self):
        self.assertEqual(C.point_text('a|b'), 'a b')
        self.assertEqual(C.point_text(['h', ['l', 'm'], 'k']), 'h l m k')

    def test_only_new_carousels_are_checked(self):
        with tempfile.TemporaryDirectory() as r:
            items = []
            for slot, day, title, kind in ((1, '2026-12-24', 'Before', None), (2, '2026-12-26', 'Old', None), (3, '2026-12-26', 'New', None),
                                           (4, '2026-12-26', 'A Reel', 'reel'), (5, '2026-12-26', META['title'], None)):
                f = Path(r) / f'queue/sp/{day}/carousel-{slot}'
                f.mkdir(parents=True)
                (f / 'carousel.json').write_text(json.dumps(META if slot == 5 else dict(title=title, points=['Mira el móvil.'])))
                items.append(dict(id=f'sp-{day}-{slot}', brand='sp', date=day, slot=slot, title=title, kind=kind, folder=f'queue/sp/{day}/carousel-{slot}'))
            (Path(r) / 'useful_baseline.json').write_text(json.dumps({'queued_before_the_rule': {'sp-2026-12-26-2': 'Old'}}))
            self.assertEqual({x.split(':')[0] for x in C.useful_issues(r, items)}, {'sp-2026-12-26-3'})
            self.assertEqual(C.still_to_replace(r, items, '2026-12-25'), [('2026-12-26', 'sp', 2, 'Old')])
            self.assertEqual(C.still_to_replace(r, items, '2026-12-27'), [])
            items[1]['title'] = 'Changed'  # a replaced post has to pass
            self.assertIn('sp-2026-12-26-2', {x.split(':')[0] for x in C.useful_issues(r, items)})


if __name__ == '__main__':
    unittest.main()
