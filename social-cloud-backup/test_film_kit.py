"""The film kit (editor-kit/film): only what needs nothing but Python, because the publisher runs every test before every post."""
import contextlib
import datetime
import importlib.util
import io
import json
import os
import re
import sys
import tempfile
import types
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
KIT = HERE / 'editor-kit' / 'film'


def load(name):
    spec = importlib.util.spec_from_file_location(f'film_kit_{name}', KIT / f'{name}.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class FilmKit(unittest.TestCase):
    def test_a_sentence_without_captions_is_said_and_not_written(self):
        plan, before = load('plan'), os.environ.get('FILM')
        with tempfile.TemporaryDirectory() as d:
            os.environ['FILM'] = d
            try:
                spec = plan.reel('sp-x', 'sp', 'Title.', 'Hook', [plan.L('One.'), plan.L('Two.', ['Two.']), plan.L('Three.', show=True)], [plan.S(0, 1, 0)])
            finally:
                os.environ.pop('FILM') if before is None else os.environ.update(FILM=before)
        self.assertEqual([s.get('show') for s in spec['say']], [False, None, True])

    def test_a_film_without_a_voice_is_pictures_sound_music_and_a_few_words(self):
        plan, before = load('plan'), os.environ.get('FILM')
        with tempfile.TemporaryDirectory() as d:
            os.environ['FILM'] = d
            try:
                plan.film('sp-x', 'sp', 'One night here costs $35,000.', [plan.T(0, 'One night here costs|*$35,000.*', 2.4), plan.T(2.6, 'No shower.'), plan.T(4, 'But it has *a window.*')],
                          [plan.V(0, 'a', 1), plan.V(2.5, 'b', 0)], 6, track=281, start=17.8, sound=[plan.H('a', 1, 3, 0, .8)], cover=.6)
                spec = json.loads((Path(d) / 'r' / 'sp-x.json').read_text())
            finally:
                os.environ.pop('FILM') if before is None else os.environ.__setitem__('FILM', before)
        self.assertEqual((spec['voice'], spec.get('say'), spec['seconds'], spec['cover']), (None, None, 6, .6))
        self.assertEqual((spec['hook']['text'], spec['hook']['style'], spec['hook']['to']), ('One night here costs|*$35,000.*', 'clean', 2.4))
        self.assertEqual([(t['at'], t['to'], t['style']) for t in spec['texts']], [(2.6, 3.96, 'clean'), (4, 6, 'clean')])
        self.assertEqual((spec['music']['track'], spec['music']['from']), (281, 17.8))
        self.assertEqual({k: spec['sound'][0][k] for k in ('clip', 'from', 'to', 'at', 'gain')}, {'clip': 'a.mp4', 'from': 1, 'to': 3, 'at': 0, 'gain': .8})

    def test_what_a_reel_says_of_its_voice(self):
        voice_of, ava = load('film').voice_of, 'en-US-AvaMultilingualNeural'
        self.assertEqual(voice_of(dict(voice=None)), 'none')
        self.assertEqual(voice_of(dict(voice='recording')), 'recording')
        self.assertEqual(voice_of(dict(voice=ava)), 'none')                            # named, but it never speaks
        self.assertEqual(voice_of(dict(voice=ava, say=[dict(text='Hi.')])), ava)
        for hidden in (None, 'none', 'recording'):                                       # a synthetic voice is never called anything else
            with self.assertRaises(SystemExit):
                voice_of(dict(voice=hidden, say=[dict(text='Hi.')]))

    def test_a_socialperks_story_says_what_it_has_to_do_with_the_place(self):
        """Owner, 31 December 2026: never off-topic. No film without its moral, no caption that jumps from the story to "Own a bar?"."""
        plan, captions = load('plan'), load('captions')
        lines, shots = ['A tower|*leans.*'] * 5, [('x', (.5, .5, 1), (.5, .5, 1.1))] * 5
        for moral in (None, '', 'a tower that leans is beautiful'):
            with self.assertRaises(SystemExit):
                plan.sp_film('sp-x', 'A tower leans.', lines, shots, page='re', track=1, opens=9, moral=moral)
        said = ('A tower leans.', ['a', 'b', 'c'], 'why')
        rest = ('#a #b #c #d', ['Source'], ['source: fact'], {})
        with self.assertRaises(SystemExit):
            captions.sp_post(*said, 'The tower was closed for eleven years.', *rest)
        captions.pictures = lambda photos: ([], [], '')      # the register of the photographs is in the workspace, not here
        post = captions.sp_post(*said, 'The tower was closed for eleven years.\n\nThe flaw is what people tell their friends.', *rest)
        self.assertIn('tell their friends.', post['body'])

    def test_a_cut_of_an_old_film_is_read_and_stays_inside_it(self):
        past = load('past')
        self.assertEqual(past.parse('a=ID@12.4-15.2'), ('a', 'ID', 12.4, 15.2, (.5, .5), .5, 1.0))
        self.assertEqual(past.parse('a=https://x/y.mp4@1-2@.8>.4,.3,.6'), ('a', 'https://x/y.mp4', 1.0, 2.0, (.8, .4), .3, .6))
        for x in (0, .5, 1):
            left, top, w, h = past.box(640, 480, x, .5, 1)
            self.assertTrue(0 <= left and left + w <= 640 and 0 <= top and top + h <= 480)
            self.assertAlmostEqual(w / h, 9 / 16, delta=.01)

    def test_any_film_can_be_cut_and_only_real_bars_are_taken_away(self):
        film = load('film')
        self.assertEqual(film.parse_cut('a=nasa_tv-Real_Martians_Moment_-_Morpheus@64.2-69.7'), ('a', 'nasa_tv-Real_Martians_Moment_-_Morpheus', 64.2, 69.7, None))
        self.assertEqual(film.parse_cut('b=archive:Item/part_11.mov@816-817.5@.2-.7'), ('b', 'archive:Item/part_11.mov', 816.0, 817.5, (.2, .7)))
        self.assertEqual(film.parse_cut('c=Mars Rover@2020 landing@12-19')[1:4], ('Mars Rover@2020 landing', 12.0, 19.0))
        with self.assertRaises(SystemExit):
            film.parse_cut('a=ID')
        self.assertEqual(film.side_bars(1280, 720, 'crop=1280:720:0:0\ncrop=960:720:160:0'), 'crop=952:720:164:0,')
        self.assertEqual(film.side_bars(1280, 720, 'crop=1000:600:0:60'), '')       # dark on one side: a night, not a bar
        self.assertEqual(film.side_bars(1280, 720, 'crop=1280:720:0:0'), '')
        copies = [('a.mp4', 480, 5), ('a.HD.mov', 720, 40), ('a.ogv', 720, 9), ('a_small.mp4', 360, 2), ('a.txt', 0, 1)]
        self.assertEqual((film.best_copy(copies)[0], film.best_copy(copies, small=True)[0], film.best_copy([])), ('a.HD.mov', 'a_small.mp4', None))
        self.assertEqual(film.archive_file('archive:Item/a b.mov'), 'https://archive.org/download/Item/a%20b.mov')
        self.assertEqual(film.film_file(str(HERE / 'test_film_kit.py')), str(HERE / 'test_film_kit.py'))

    def test_a_line_may_stand_low_and_share_two_pictures(self):
        plan = load('plan')
        said, seen = plan._together('sin-x', ['one|*two*', ('three', 'ink'), ('four', 'deep', .74)],
                                    [('a', (.5, .5, 1), (.6, .5, 1.1)), [plan.V(None, 'b', 1), ('c', (.4, .5, 1), (.5, .5, 1))], plan.V(None, 'd', 2)], [0, 2.6, 5.2, 7.8], 'deep')
        self.assertEqual([(t.get('style'), t.get('y')) for t in said], [('deep', None), ('ink', None), ('deep', .74)])
        self.assertEqual([x['at'] for x in seen], [0, 2.55, 3.85, 5.15])
        self.assertEqual((seen[1]['clip'], seen[2]['photo'], seen[2]['path'][-1][0]), ('b.mp4', 'c.jpg', 1.4))

    def test_every_nasa_film_is_credited(self):
        captions = load('captions')
        post = captions.nasa_post('This X was built to y.', ['a', 'b', 'c'], 'why', ('Would you?', 'Tell us.'), 'A story.', '#a #b #c #d #e', ['NASA', 'JPL'], ['nasa.gov: fact'], ['NASA TV, "One"', 'NASA TV, "Two"'])
        self.assertEqual([c['by'] for c in post['credits']], ['NASA TV, "One"', 'NASA TV, "Two"'])
        self.assertTrue(all('no endorsement' in c['license'] for c in post['credits']))
        self.assertTrue(post['body'].endswith('Pictures and source: NASA.'))

    def test_a_public_domain_tag_counts_only_when_the_archive_gave_it(self):
        past, tag = load('past'), 'http://creativecommons.org/licenses/publicdomain/'
        self.assertTrue(past.free(dict(identifier='tupperware_3', collection=['prelinger'], licenseurl=tag)))
        self.assertTrue(past.free(dict(identifier='gov.archives.arc.65508', collection='FedFlix')))
        self.assertFalse(past.free(dict(identifier='a-perfect-planet', collection=['opensource_movies'], licenseurl=tag)))
        self.assertFalse(past.free(dict(identifier='6164Wonderful', collection=['prelinger'])))

    def test_an_old_document_becomes_paper(self):
        from PIL import Image
        film = load('film')
        with tempfile.TemporaryDirectory() as d:
            film.W = Path(d)
            (Path(d) / 'clips').mkdir()
            Image.new('L', (200, 300), 255).save(Path(d) / 'scan.png')
            film.paper('old', 'scan.png', '1', '0', '0', '1', '.5')
            with Image.open(Path(d) / 'clips' / 'old.jpg') as im:
                self.assertEqual(im.size, (200, 150))
                r, g, b = im.getpixel((100, 75))
        self.assertTrue(r > g > b > 150)                 # warm paper, not white

    def test_a_plan_becomes_a_spec(self):
        plan, before = load('plan'), os.environ.get('FILM')
        with tempfile.TemporaryDirectory() as d:
            os.environ['FILM'] = d
            try:
                plan.reel('sp-x', 'sp', 'Title.', 'Hook', [plan.L('One two.', ['One two.'], y=.5)],
                          [plan.S(0, 52109, 3.9, .44, .42), plan.V('say:1', 'egC', 2, x1=.6, speed=.5, grade='clean'),
                           plan.two('say:1+1', (4151, 2.4, [0, 0, 10, 10]), ('egC', 3, [0, 0, 10, 10])), plan.W(4, 7, 1, [[0, .5, .5, 1]])])
                spec = json.loads((Path(d) / 'r' / 'sp-x.json').read_text())
            finally:
                os.environ.pop('FILM') if before is None else os.environ.__setitem__('FILM', before)
        self.assertEqual([s.get('clip') for s in spec['shots']], ['m52109.mp4', 'egC.mp4', None, 'm7.mp4'])
        self.assertEqual(spec['shots'][1]['path'], [[0, .5, .5, 1.0], [2.0, .6, .5, 1.06]])
        self.assertEqual(spec['shots'][1]['speed'], .5)
        self.assertEqual(load('film').clips_of(spec), ['4151', '52109', '7', 'egC'])

    def test_hoodie_rest_follows_the_filmed_replacement_and_drawn_shop_ending(self):
        photos = load('photos')
        post = dict(cards=['old'])
        plan = dict(shots=[dict(photo='hoodie-new.jpg'), dict(clip='shop-new.mp4')])
        self.assertEqual(photos.hoodie_keys(plan, post), {'new'})
        drawn = dict(shots=[dict(photo='drawing.jpg'), dict(clip='shop-new.mp4')])
        self.assertEqual(photos.hoodie_keys(drawn), {'new'})
        legacy = dict(shots=[dict(photo='hoodie-one.jpg')])
        self.assertEqual(photos.hoodie_keys(legacy, dict(cards=['one', 'two'])), {'one', 'two'})

    def test_hoodie_rest_counts_equivalent_images_on_both_sides_of_the_day(self):
        photos = load('photos')
        shop = {'new': {}, 'alias': {'same': 'new'}, 'old': {}}
        def entry(day, name='other', brand='gms'):
            return (brand, f'2027-01-{day:02}', name, dict(shots=[dict(clip='shop-alias.mp4')]), dict(cards=['old']))
        films = [entry(d) for d in range(1, 6)] + [entry(3, 'self'), entry(3, brand='sp')]
        hits = list(photos.hoodie_conflicts('self', '2027-01-03', {'new', 'old'}, shop, films))
        self.assertEqual(hits, [('new', 'alias', f'2027-01-{d:02}', 'other') for d in (2, 3, 4)])

    def test_a_clip_rests_on_its_own_account_only(self):
        film, day = load('film'), datetime.date(2026, 12, 26)
        uses = [('sp', '2026-12-20', 'salad'), ('gms', '2026-12-25', 'gms-dog'), ('sp', 'rest until 2027-01-20', 'FOOTAGE.md'), ('sp', '2026-11-20', 'old'), ('sp', '', 'no date')]
        self.assertEqual(film.resting(uses, 'sp', day), [('2026-12-20', 'salad'), ('rest until 2027-01-20', 'FOOTAGE.md')])
        self.assertEqual(film.resting(uses, 'sin', day), [])
        self.assertEqual(film.resting(uses, 'sp', datetime.date(2027, 1, 20)), [])

    def test_the_guide_and_the_program_agree(self):
        film = load('film')
        listed = set(re.findall(r'^  ([a-z]+)\b', film.__doc__, re.M)) - {'post'} | {'post'}
        self.assertEqual(listed, set(film.COMMANDS))
        used = set(re.findall(r'\$F ([a-z]+)', (KIT / 'README.md').read_text()))
        self.assertLessEqual(used, set(film.COMMANDS))

    def test_each_item_tool_gets_its_words_in_its_own_order(self):
        words = load('film').item_words
        self.assertEqual(words('europe_photo_item.py', 'reel', 'a.json', 'r/a', 'looked at'), ['reel', 'looked at', 'a.json', 'r/a'])
        self.assertEqual(words('gms_photo_item.py', 'reel', 'a.json', 'r/a', 'looked at'), ['reel', 'a.json', 'r/a', 'looked at'])
        self.assertEqual(words('europe_photo_item.py', 'render', 'a.json', 'r/a'), ['render', 'a.json'])

    def test_the_example_captions_are_complete(self):
        sys.path.insert(0, str(KIT))
        try:
            posts = load('captions').EXAMPLES
        finally:
            sys.path.remove(str(KIT))
        for name, p in posts.items():
            self.assertTrue(p['title'] and p['body'] and p['tags'] and p['model'], name)
            self.assertNotIn('\u2014', json.dumps(p, ensure_ascii=False), name)

    def test_a_photograph_given_to_everybody_is_credited_as_such(self):
        sys.path.insert(0, str(KIT))
        before = os.environ.get('FILM')
        try:
            with tempfile.TemporaryDirectory() as room:
                os.environ['FILM'] = room
                (Path(room) / 'photos.txt').write_text('qk1 inat:607889910\nag1 nasa:PIA23343\nwa1 1562107383-999fee2d5772\ntr1 pexels:20627936\n')
                lines, rights, words = load('captions').pictures({'qk1': 'a quokka', 'ag1': 'a block', 'wa1': 'a tree', 'tr1': 'a train'})
        finally:
            sys.path.remove(str(KIT))
            os.environ.pop('FILM') if before is None else os.environ.__setitem__('FILM', before)
        self.assertEqual(lines[0], 'iNaturalist photo 607889910 (a quokka), given to everybody by its author (CC0)')
        self.assertEqual([r['license'].split(',')[0] for r in rights], ['CC0 1.0', 'NASA media', 'Unsplash License', 'Pexels License'])
        self.assertEqual(lines[3], 'Pexels photo 20627936 (a train), Pexels License')
        self.assertIn('iNaturalist', words)

    def test_a_story_told_already_is_refused(self):
        film = load('film')
        day = lambda n: (datetime.date.today() + datetime.timedelta(n)).isoformat()
        out = [dict(id=f'sin-{day(-6)}-3', brand='sin', date=day(-6), title='This church stands on a million tree trunks.'), dict(id=f'sin-{day(-7)}-12', brand='sin', date=day(-7), title='This statue was built to walk.'),
               dict(id=f'sp-{day(-5)}-6', brand='sp', date=day(-5), title='This machine was built for paperwork.'), dict(id=f'sp-{day(330)}-2', brand='sp', date=day(330), title='A tower of stars for tyres.')]
        usual = 'photographs of this story, read in January'
        kept = [(f'sp-{day(-5)}-6', 'This machine was built for paperwork.', film.story_words(dict(title='This machine was built for paperwork.', body='Edison, his electric pen; Samuel Reilly and tattooing. ' + usual)))]
        kept += [(f'sp-{day(-20 - n)}-1', f'Old story {n}', film.story_words(dict(title='Old', body=usual))) for n in range(6)]

        def told(ident, title, body=''):
            return film.told_already(dict(title=title, body=body), ident, out, kept)
        self.assertEqual(told(f'sin-{day(7)}-15', 'This church stands on a million trees.')[0], f'sin-{day(-6)}-3')
        self.assertIn('edison', told(f'sp-{day(4)}-11', 'This pen became a needle.', 'Edison sold an electric pen. Reilly used it for tattooing. ' + usual)[2])
        self.assertIsNone(told(f'sp-{day(4)}-11', 'A prison gave us the treadmill.', usual))                            # the usual words are in every caption
        self.assertIsNone(told(f'gms-{day(7)}-5', 'This church stands on a million trees.'))                               # another account may
        self.assertIsNone(told(f'sin-{day(-6)}-3', 'This church stands on a million tree trunks.'))                        # itself, queued again with a better picture
        self.assertIsNone(told(f'sin-{day(2)}-2', 'This truck was built to walk.'))                                         # the form that wins is not the story
        self.assertIsNone(told(f'sin-{day(2)}-2', 'This statue walks in the open sea.'))                                    # "this" is no word of a story ("This bridge ends in the open sea", 1 January 2027)
        self.assertEqual(told(f'sin-{day(2)}-2', 'This statue walks.')[2], 'the same first line')
        self.assertIsNone(told(f'sp-{day(9)}-2', 'A tower of stars for tyres.'))                                            # what was set aside was never told

    def test_a_story_is_found_by_its_words_before_it_is_made(self):
        before, files = os.environ.get('FILM'), {
            'real/gate.post.json': dict(brand='sin', date='2026-12-30', slot=4, title='This bridge was built to open.', body='In 1952 a bus jumped the gap of Tower Bridge.'),
            'real/broken.post.json': 'not a caption', 'real/bar.post.json': dict(brand='sp', date='2026-12-29', slot=1, title='A bus that became a bar.'),
            'queue.json': [dict(brand='sin', date='2026-12-01', slot=2, title='The bus nobody stopped.'), dict(brand='sin', date='2026-12-02', slot=3, title='A quiet tower.')]}
        with tempfile.TemporaryDirectory() as room:
            (Path(room) / 'real').mkdir()
            for name, what in files.items():
                (Path(room) / name).write_text(json.dumps(what))
            os.environ['FILM'], real = room, sys.modules.get('film')
            sys.modules['film'] = types.SimpleNamespace(REAL=Path(room) / 'real', BACKUP=Path(room))
            try:
                said = io.StringIO()
                with contextlib.redirect_stdout(said):
                    load('tools').told('sin', 'Bus')
                    load('tools').told('sin', 'bus', 'moon')
            finally:
                sys.modules.pop('film') if real is None else sys.modules.__setitem__('film', real)
                os.environ.pop('FILM') if before is None else os.environ.__setitem__('FILM', before)
        self.assertEqual(said.getvalue().splitlines(), ['2026-12-01 2 The bus nobody stopped.', '2026-12-30 4 This bridge was built to open.', '2 posts of sin speak of Bus', '0 posts of sin speak of bus, moon'])

    def test_the_market_is_the_country_of_the_story(self):
        sys.path.insert(0, str(KIT.parent))
        try:
            import gms_photo_item as gms
        finally:
            sys.path.remove(str(KIT.parent))
        self.assertEqual(gms.with_market('#Otters #BestFriendGift', 'Police stopped the traffic.', 'Singapore, March 2022'), '#Otters #Singapore #BestFriendGift')
        self.assertEqual(gms.with_market('#Quokka #Australia #GiftForHer', 'x', 'Singapore'), '#Quokka #Australia #GiftForHer')
        self.assertIn(gms.with_market('#Hug #GiftForHer', 'How long should a hug last?').split()[1], gms.MARKET_TAGS)


class TwoQueues(unittest.TestCase):
    """editor-kit/merge_queue.py: films queued by two sessions in the same minutes."""

    def merged(self, *three):
        spec = importlib.util.spec_from_file_location('merge_queue', KIT.parent / 'merge_queue.py')
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        queue, clash = module.merged(*[{'version': 1, 'items': [dict(id=i, t=t) for i, t in side]} for side in three])
        return [(i['id'], i['t']) for i in queue['items']], clash

    def test_what_each_side_did_is_kept(self):
        base = [('a', 1), ('b', 1), ('c', 1), ('d', 1)]
        self.assertEqual(self.merged(base, [('a', 1), ('x', 1), ('b', 2), ('c', 1), ('d', 1)], [('a', 1), ('b', 1), ('c', 3), ('y', 1)]),
                         ([('a', 1), ('x', 1), ('b', 2), ('c', 3), ('y', 1)], []))

    def test_what_we_took_away_stays_away(self):
        self.assertEqual(self.merged([('a', 1), ('b', 1)], [('b', 1)], [('a', 1), ('b', 1), ('n', 1)]), ([('b', 1), ('n', 1)], []))

    def test_the_same_item_changed_twice_is_named(self):
        self.assertEqual(self.merged([('a', 1)], [('a', 2)], [('a', 3)])[1], ['a'])
        self.assertEqual(self.merged([('a', 1)], [('a', 2)], [('a', 2)])[1], [])


if __name__ == '__main__':
    unittest.main()
