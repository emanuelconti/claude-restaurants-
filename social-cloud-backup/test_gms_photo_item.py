"""editor-kit/gms_photo_item.py: the checks every session runs before a GMS photo carousel is drawn or queued."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('gms_photo_item', HERE / 'editor-kit' / 'gms_photo_item.py')
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)

BASE = 'https://cdn.shopify.com/s/files/1/1052/5442/0827/files/'


class GmsPhotoItemChecks(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        cards = [dict(key=k, product='P', message='M.', url=BASE + f'{k}.jpg?v=1', note='worn', handle='h', detail={}, hero=False)
                 for k in ('a', 'b', 'c', 'd', 'e', 'f')]
        cards.append(dict(key='car', product='P', message='M.', url=BASE + 'car.jpg?v=1', note='worn', handle='h', detail={},
                          hero=False, avoid='car shot'))
        (root / 'videokit3d').mkdir()
        (root / 'videokit3d' / 'gms_cards.json').write_text(json.dumps({'cards': cards}))
        day_before = root / 'queue' / 'gms' / '2026-12-21' / 'carousel-1'
        day_before.mkdir(parents=True)
        (day_before / 'carousel.json').write_text(json.dumps({'photos': [BASE + 'a.jpg#crop=0,0,1,1']}))
        (root / 'queue.json').write_text(json.dumps([dict(id='gms-2026-12-21-1', brand='gms', date='2026-12-21', slot=1,
                                                          title='An old title')]))
        self.saved = (G.ROOT, G.CARDS, G.QUEUE)
        G.ROOT, G.CARDS, G.QUEUE = root, root / 'videokit3d' / 'gms_cards.json', root / 'queue.json'

    def tearDown(self):
        G.ROOT, G.CARDS, G.QUEUE = self.saved
        self.tmp.cleanup()

    def spec(self, **change):
        s = dict(date='2026-12-22', slot=2, title='Free. Still the best gift.', hook='Three things that cost nothing.',
                 format=5, layout='list',
                 points=[['Her name, said warmly.', 'People remember it.', 'One second.'],
                         ['"Home safe?"', 'Two words.', 'Every time.'],
                         ['A fast reply.', 'Beats a long silence.', 'Today.']],
                 cards=['b', 'c#crop=0,0.1,1,0.9', 'd', 'e'], cta_card='b#crop=0.1,0.1,0.9,0.9',
                 body='Find it at https://goodmessagestudio.com/.', ask='Which one first?', close='Send it to a friend.',
                 tags='#GoodMessageStudio #BeKind #Kindness #Singapore #NewZealand')
        s.update(change)
        return s

    def test_a_clean_post_passes(self):
        self.assertEqual(G.problems(self.spec()), [])

    def test_a_card_from_the_day_before_is_refused(self):
        self.assertTrue(any('a is already in GMS 2026-12-21' in p for p in G.problems(self.spec(cards=['a', 'c', 'd', 'e'], cta_card='a'))))

    def test_the_companion_of_a_reel_is_never_posted_so_its_photo_stays_free(self):
        G.QUEUE.write_text(json.dumps([dict(id='gms-2026-12-21-1', brand='gms', date='2026-12-21', slot=1, title='An old title', kind='reel',
                                            folder='queue/gms/2026-12-21/carousel-1')]))
        self.assertEqual(G.shown_on('2026-12-21'), {})
        reel = G.ROOT / 'queue/gms/2026-12-21/reel-1'
        reel.mkdir()
        (reel / 'reel.json').write_text(json.dumps({'photos': [BASE + 'a.jpg']}))
        self.assertIn('a', G.shown_on('2026-12-21'))

    def test_the_companion_of_a_footage_reel_may_use_a_busy_card_but_keeps_every_other_rule(self):
        s = self.spec(layout='film', points=[], cards=['a'], cta_card='a', cta_title='Tag her.')
        self.assertTrue(any('already in GMS' in p for p in G.problems(s)))
        self.assertEqual(G.problems(s, companion=True), [])
        self.assertTrue(any('already used' in p for p in G.problems(dict(s, title='An old title'), companion=True)))

    def test_a_reel_of_a_high_slot_gets_a_folder_the_publisher_accepts(self):
        self.assertEqual(G.reel_folder_for('2026-12-21', 16).name, 'reel-16')
        (G.ROOT / 'queue/gms/2026-12-21/reel-16').mkdir()
        self.assertEqual(G.reel_folder_for('2026-12-21', 16).name, 'reel-1')
        for n in [*range(1, 16), *range(17, 21)]:
            (G.ROOT / f'queue/gms/2026-12-21/reel-{n}').mkdir()
        self.assertIsNone(G.reel_folder_for('2026-12-21', 16))

    def test_a_reel_takes_the_place_of_a_queued_carousel_and_never_of_a_published_one(self):
        """Owner, 26 December 2026: videos only."""
        import sys
        from unittest.mock import patch
        from PIL import Image
        sys.path.insert(0, str(HERE))
        import media_checks as M
        day, made, comp = '2026-12-27', G.ROOT / 'made', G.ROOT / 'queue/gms/2026-12-27/carousel-4'
        made.mkdir(), comp.mkdir(parents=True)
        (made / 'reel.mp4').write_text('video')
        Image.new('RGB', (1080, 1920)).save(made / 'cover.jpg')
        for n in ('slide-05.jpg', 'tiktok.mp4'):
            (comp / n).write_text('the old post')
        near = [dict(id=f'gms-{day}-{n}', brand='gms', date=day, slot=n, title=f'Post {n}', publish_order=k) for k, n in enumerate((3, 4, 5), 1)]
        G.QUEUE.write_text(json.dumps(near))
        s = self.spec(date=day, slot=4, layout='film', points=[], cards=['a'], cta_card='a', cta_title='Tag her.', voice='en-US-AvaMultilingualNeural', footage=['clip'])
        (G.ROOT / 's.json').write_text(json.dumps(s))
        with self.assertRaises(SystemExit):
            G.queue_reel(G.ROOT / 's.json', made, 'The list that leaves is not named: nothing happens.')
        (G.ROOT / 's.json').write_text(json.dumps(dict(s, instead_of='Post 4')))

        def drawn(spec, short=True):
            comp.mkdir(parents=True, exist_ok=True)
            (comp / 'slide-01.jpg').write_text('new')
        with patch.object(G, 'draw', drawn), patch.object(M, 'check_video', return_value=dict(seconds=12.0, mean_db=-17.0, peak_db=-3.0)):
            G.queue_reel(G.ROOT / 's.json', made, 'Every shot of the final cut looked at, words and sound.')
            items = json.loads(G.QUEUE.read_text())
            self.assertEqual([(x['id'], x['publish_order'], x.get('kind')) for x in items],
                             [(f'gms-{day}-3', 1, None), (f'gms-{day}-4', 2, 'reel'), (f'gms-{day}-5', 3, None)])
            self.assertEqual(sorted(items[1]['sha256']), ['slide-01.jpg'])   # nothing of the old post is left
            self.assertEqual(items[1]['reel_dir'], 'reel-4')
            G.queue_reel(G.ROOT / 's.json', made, 'A second cut of the same Reel, every shot looked at again.')
            self.assertEqual(json.loads(G.QUEUE.read_text())[1]['reel_dir'], 'reel-4')
            told = lambda: json.loads((G.ROOT / f'queue/gms/{day}/reel-4/reel.json').read_text())  # noqa: E731
            self.assertEqual((told()['voiced'], told()['voice']), (True, 'en-US-AvaMultilingualNeural'))
            (G.ROOT / 's.json').write_text(json.dumps(dict(s, instead_of='Post 4', voice='none')))      # 30 December 2026: real pictures, music, a few words
            G.queue_reel(G.ROOT / 's.json', made, 'A third cut without a voice, every shot looked at again.')
            self.assertEqual((told()['voiced'], told()['voice'], 'voice_source' in told()), (False, 'none', False))
            (G.ROOT / 'state.json').write_text(json.dumps({f'gms-{day}-4:threads': 'success'}))
            with self.assertRaises(SystemExit):
                G.queue_reel(G.ROOT / 's.json', made, 'It is already out on one network: never changed.')

    def test_avoided_cards_repeats_and_six_tags_are_refused(self):
        self.assertTrue(any('marked avoid' in p for p in G.problems(self.spec(cards=['car', 'c', 'd', 'e'], cta_card='car'))))
        self.assertTrue(any('repeats' in p for p in G.problems(self.spec(layout='bold', cards=['b', 'c', 'c', 'e']))))
        self.assertTrue(any('cover card only' in p for p in G.problems(self.spec(layout='bold', cta_card='d'))))
        self.assertTrue(any('1 to 5 hashtags' in p for p in G.problems(self.spec(tags='#a #b #c #d #e #f'))))
        self.assertTrue(any('already used' in p for p in G.problems(self.spec(title='An old title'))))
        self.assertTrue(any('not in videokit3d' in p for p in G.problems(self.spec(cards=['b', 'zz', 'd', 'e']))))

    def test_a_list_may_use_one_hoodie_with_a_new_crop_on_every_slide(self):
        crops = ['b', 'b#crop=0,0,1,0.8', 'b#crop=0,0.2,1,1', 'b#crop=0.1,0.1,0.9,0.9']
        self.assertEqual(G.problems(self.spec(cards=crops, cta_card='b')), [])
        self.assertTrue(any('repeats' in p for p in G.problems(self.spec(cards=crops[:3] + crops[2:3], cta_card='b'))))

    def test_five_points_are_accepted(self):
        more = self.spec()['points'] + [['A song she loves.', 'Send the link alone.', 'No words needed.'], ['Her favourite snack.', 'Leave it on the desk.', 'Walk away.']]
        self.assertEqual(G.problems(self.spec(points=more, cards=['b', 'c', 'd', 'e', 'c#crop=0,0,1,0.9', 'd#crop=0,0,1,0.9'])), [])

    def test_from_christmas_day_a_post_gives_something(self):
        film = dict(date='2026-12-25', layout='film', points=[], cards=['b'], cta_card='b', cta_title='Tag her.')
        self.assertTrue(any('0 points' in p for p in G.problems(self.spec(**film))))
        self.assertEqual(G.problems(self.spec(**film), companion=True), [])
        self.assertEqual(G.problems(self.spec(date='2026-12-25', gives='Three free ways to make a friend feel seen.',
                                              model='How to write a Christmas card, 10 views on YouTube')), [])

    def test_queue_adds_one_entry_in_the_next_publish_order_and_keeps_the_file_ending(self):
        import contextlib, io
        spec = self.spec(slot=3)
        folder = G.ROOT / 'queue' / 'gms' / '2026-12-22' / 'carousel-3'
        folder.mkdir(parents=True)
        for name in ('slide-01.jpg', 'tiktok.mp4', 'carousel.json'):
            (folder / name).write_bytes(name.encode())
        path = G.ROOT / 'spec.json'
        path.write_text(json.dumps(spec))
        before = json.loads(G.QUEUE.read_text())
        before.append(dict(id='gms-2026-12-22-1', brand='gms', date='2026-12-22', slot=1, title='A Reel', publish_order=1, kind='reel'))
        G.QUEUE.write_text(json.dumps(before, indent=2))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            G.queue(str(path), 'every slide and the video inspected, cards b c d e, message readable')
        items = json.loads(G.QUEUE.read_text())
        self.assertEqual(items[-1]['id'], 'gms-2026-12-22-3')
        self.assertEqual(items[-1]['publish_order'], 2)
        self.assertEqual(sorted(items[-1]['sha256']), ['carousel.json', 'slide-01.jpg', 'tiktok.mp4'])
        self.assertFalse(G.QUEUE.read_text().endswith('\n'))
        with self.assertRaises(SystemExit):
            with contextlib.redirect_stdout(io.StringIO()):
                G.queue(str(path), 'again')

    def test_from_22_december_a_post_names_its_format_and_keeps_to_few_words(self):
        # owner, 21 December 2026: "facili e comprensibili da chiunque, poche parole, provocativi"
        self.assertTrue(any('format must be the number' in p for p in G.problems(self.spec(format='how-to'))))
        self.assertTrue(any('format must be the number' in p for p in G.problems(self.spec(format=22))))
        self.assertTrue(any('title has 10 words' in p for p in G.problems(self.spec(title='Ten words is far too many for a cover, really'))))
        long_point = ['Say a warm thank you to people by name.', 'It takes one second.', 'Do it.']
        self.assertTrue(any('point 1 heading has 9 words' in p for p in G.problems(self.spec(points=[long_point] + self.spec()['points'][1:]))))
        self.assertTrue(any('layout must be' in p for p in G.problems(self.spec(layout='classic'))))
        self.assertTrue(any('cta_title has' in p for p in G.problems(self.spec(cta_title='Send this to the friend who always hosts the dinner'))))
        self.assertTrue(any('caption has' in p for p in G.problems(self.spec(body=' '.join(['word'] * 60)))))
        self.assertEqual(G.viral_problems(dict(format=4, layout='bold', title='POV: she says fine', hook='Short.',
                                               points=[['a b', 'c', 'd']])), [])

    def test_the_caption_keeps_the_ships_line_and_ends_with_the_tags(self):
        cap = G.caption(self.spec())
        self.assertIn(G.SHIP, cap)
        self.assertTrue(cap.endswith('#NewZealand'))

    def test_a_card_with_a_white_frame_is_always_cropped_inside_it(self):
        # 21 December 2026: rounded white shop frames showed at the corners of point slides
        reg = json.loads(G.CARDS.read_text())
        for c in reg['cards']:
            if c['key'] in ('c', 'd'):
                c['frame'] = 0.035
        G.CARDS.write_text(json.dumps(reg))
        urls = G.photo_urls(self.spec())
        self.assertEqual(urls[0], BASE + 'b.jpg')
        self.assertEqual(urls[1], BASE + 'c.jpg#crop=0.035,0.1,0.965,0.9')
        self.assertEqual(urls[2], BASE + 'd.jpg#crop=0.035,0.035,0.965,0.965')
        self.assertEqual(urls[4], BASE + 'b.jpg#crop=0.1,0.1,0.9,0.9')

    def test_requeue_keeps_the_entry_in_place_and_a_published_post_is_never_redrawn(self):
        import contextlib, io
        spec = self.spec()
        folder = G.ROOT / 'queue' / 'gms' / '2026-12-22' / 'carousel-2'
        folder.mkdir(parents=True)
        for name in ('slide-01.jpg', 'tiktok.mp4', 'carousel.json'):
            (folder / name).write_bytes(b'new ' + name.encode())
        kept = G.ROOT / 'editorial' / 'gms-photo-items-2026-12'
        kept.mkdir(parents=True)
        (kept / 'gms-2026-12-22-2.json').write_text(json.dumps(spec))
        path = G.ROOT / 'spec.json'
        path.write_text(json.dumps(spec))
        items = json.loads(G.QUEUE.read_text()) + [
            dict(id='gms-2026-12-22-1', brand='gms', date='2026-12-22', slot=1, title='A Reel', publish_order=1),
            dict(id='gms-2026-12-22-2', brand='gms', date='2026-12-22', slot=2, title=spec['title'], publish_order=2,
                 sha256={'slide-01.jpg': 'old'}, qa='First look.'),
            dict(id='gms-2026-12-22-3', brand='gms', date='2026-12-22', slot=3, title='Third', publish_order=3)]
        G.QUEUE.write_text(json.dumps(items, indent=2) + '\n')
        with contextlib.redirect_stdout(io.StringIO()):
            G.requeue(str(path), 'cards c and d cropped inside their frames, every slide and the video inspected')
        after = json.loads(G.QUEUE.read_text())
        self.assertEqual([i['id'] for i in after], [i['id'] for i in items])
        entry = after[2]
        self.assertEqual(entry['publish_order'], 2)
        self.assertEqual(sorted(entry['sha256']), ['carousel.json', 'slide-01.jpg', 'tiktok.mp4'])
        self.assertTrue(entry['qa'].startswith('First look. Redrawn '))
        self.assertTrue(G.QUEUE.read_text().endswith('\n'))
        (G.ROOT / 'state.json').write_text(json.dumps({'gms-2026-12-22-2:ig': {'id': '1'}}))
        for call in (lambda: G.redraw(str(path)), lambda: G.requeue(str(path), 'x' * 50)):
            with self.assertRaises(SystemExit) as e:
                call()
            self.assertIn('publishing receipt', str(e.exception))


if __name__ == '__main__':
    unittest.main()
