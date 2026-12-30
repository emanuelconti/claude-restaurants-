"""SocialPerks and Sowld photo posts: the rules the tool checks before a post enters the queue (owner, 22 December 2026)."""
import copy, json, subprocess, sys, tempfile, unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image

sys.path[:0] = [str(Path(__file__).resolve().parent / d) for d in ('editor-kit', 'publishers')]
import europe_photo_item as E  # noqa: E402
import photo_carousel as P  # noqa: E402

PX = 'https://images.pexels.com/photos/{0}/pexels-photo-{0}.jpeg?w=1800'
GOOD = dict(brand='sp', date='2099-01-10', slot=3, format=6, layout='native', title='No nos ha tocado el Gordo.',
            points=[['Paga el que menos pidió.', 'Así nadie calcula el postre.'], ['Paga el último en llegar.', 'La próxima vez llega a tiempo.'],
                    ['Paga quien eligió el sitio.', 'Y el mes que viene elige otro.']],
            gives='Three fair ways to decide who pays tonight.', model='3 signs you found a real Barcelona bar, best SP carousel',
            photos=[PX.format(n) for n in (1, 2, 3, 4, 5)],
            cta=dict(title='¿A quién le toca hoy?', line='Mándaselo.'), body='El décimo no ha salido. La cuenta sí.',
            tags='#amigos #barcelona', credits=[dict(by='Pexels, photo 1', license='Pexels licence')])


class Rules(unittest.TestCase):
    def issues(self, items=(), shown=None, **change):
        spec = dict(copy.deepcopy(GOOD), **change)
        with patch.object(E, 'recent_photos', return_value=shown or {}):
            return ' | '.join(E.problems(spec, list(items)))

    def test_a_good_post_passes(self):
        self.assertEqual(self.issues(), '')

    def test_too_many_words_dashes_and_html_codes_are_refused(self):
        self.assertIn('title has 10 words', self.issues(title='uno dos tres cuatro cinco seis siete ocho nueve diez'))
        self.assertIn('point 1 has 11 words', self.issues(points=['a b c d e f g h i j k'] + GOOD['points'][1:]))
        self.assertIn('caption has', self.issues(body='palabra ' * 70))
        self.assertIn('no dashes', self.issues(body='Uno \u2014 dos.'))
        self.assertIn('no dashes', self.issues(body='Pan &amp; vino.'))

    def test_a_post_that_gives_nothing_is_refused(self):
        self.assertIn('1 points', self.issues(points=['Mira el móvil.'], photos=GOOD['photos'][:3]))
        self.assertIn('point 1 says nothing', self.issues(points=['Mira el móvil.'] + GOOD['points'][1:]))
        self.assertIn('promises 5, the post has 3', self.issues(title='5 formas de pagar la cena'))
        self.assertIn('"gives" is missing', self.issues(gives=''))
        self.assertIn('"model" is missing', self.issues(model=''))
        self.assertEqual(self.issues(points=['Una sola línea.'], photos=GOOD['photos'][:3], voice='recording'), '')  # a Reel's companion

    def test_a_socialperks_post_never_states_the_terms_while_they_change(self):
        self.assertIn('states our terms', self.issues(body='Nos quedamos el 10 % de los regalos que vendas.'))
        self.assertIn('states our terms', self.issues(cta=dict(GOOD['cta'], title='Prueba gratis.')))

    def test_eight_points_fit_in_the_ten_slides_instagram_takes(self):
        many = dict(points=[['La cosa número tal.', 'Y el porqué.']] * 8, photos=[PX.format(n) for n in range(1, 11)])
        self.assertEqual(self.issues(title='8 señales de un bar bueno', **many), '')
        self.assertIn('1 to 8 points', self.issues(points=many['points'] + many['points'][:1], photos=[PX.format(n) for n in range(1, 12)]))

    def test_replace_keeps_the_slot_and_never_touches_a_published_post(self):
        with tempfile.TemporaryDirectory() as t, patch.object(E, 'ROOT', Path(t)):
            root, out = Path(t), Path(t) / 'queue/sp/2099-01-10/carousel-3'
            out.mkdir(parents=True)
            for n in range(1, 6):
                (out / f'slide-0{n}.jpg').write_text(str(n))
            (out / 'carousel.json').write_text(json.dumps({'title': GOOD['title']}))
            (root / 'queue.json').write_text(json.dumps([dict(id='sp-2099-01-10-3', brand='sp', date='2099-01-10', slot=3, title='Vieja', qa='x', sha256={})]))
            E.replace([GOOD], 'looked at')
            item, = json.loads((root / 'queue.json').read_text())
            self.assertEqual((item['id'], item['slot'], item['title'], len(item['sha256'])), ('sp-2099-01-10-3', 3, GOOD['title'], 6))
            (root / 'state.json').write_text(json.dumps({'sp-2099-01-10-3:ig': 'success'}))
            with self.assertRaises(AssertionError):
                E.replace([GOOD], 'looked at')

    def test_drawing_over_an_old_post_leaves_nothing_of_it(self):
        def draw(spec, out):
            (out / 'slide-01.jpg').write_text('new')
            meta = json.loads((out / 'carousel.json').read_text()) if (out / 'carousel.json').exists() else {}
            (out / 'carousel.json').write_text(json.dumps(dict(meta, title=spec['title'])))
        with tempfile.TemporaryDirectory() as t, patch.object(E, 'ROOT', Path(t)), patch.object(P, 'render', side_effect=draw):
            out = Path(t) / 'queue/sp/2099-01-10/carousel-3'
            out.mkdir(parents=True)
            (out / 'slide-09.jpg').write_text('old')
            (out / 'carousel.json').write_text(json.dumps(dict(title='Vieja', photo_pages=['the author of a photo that is gone'])))
            E.render(GOOD)
            self.assertEqual(sorted(f.name for f in out.iterdir()), ['carousel.json', 'slide-01.jpg'])
            self.assertNotIn('photo_pages', json.loads((out / 'carousel.json').read_text()))

    def test_the_writer_may_choose_the_lines_of_the_cover(self):
        self.assertEqual(self.issues(cover='No nos ha tocado|el Gordo.'), '')
        self.assertIn('"cover" is the title itself', self.issues(cover='Otra frase|cualquiera.'))
        drawn = []
        with tempfile.TemporaryDirectory() as t, patch.object(E, 'ROOT', Path(t)):
            out = Path(t) / 'queue/sp/2099-01-10/carousel-3'
            out.mkdir(parents=True)
            with patch.object(P, 'render', side_effect=lambda spec, o: (drawn.append(spec['title']), (o / 'carousel.json').write_text(json.dumps(dict(title=spec['title']))))):
                E.render(dict(GOOD, cover='No nos ha tocado|el Gordo.'))
            self.assertEqual((drawn, json.loads((out / 'carousel.json').read_text())['title']), (['No nos ha tocado|el Gordo.'], GOOD['title']))

    def test_sources_and_reuse(self):
        self.assertIn('not a source', self.issues(photos=['https://example.com/a.jpg', *GOOD['photos'][1:]]))
        self.assertIn('already in sp', self.issues(shown={'2': '2099-01-02/carousel-1'}))
        self.assertEqual(E.photo_key(PX.format(77) + '#crop=0,0,1,0.5'), '77')
        self.assertEqual(E.photo_key('https://images-assets.nasa.gov/image/PIA06739/PIA06739~orig.jpg'), 'pia06739')

    def test_photos_of_a_rejected_post_are_free_and_those_of_a_held_one_are_not(self):
        with tempfile.TemporaryDirectory() as t, patch.object(E, 'ROOT', Path(t)):
            for slot in (1, 7, 8):
                d = Path(t) / f'queue/sin/2099-01-12/carousel-{slot}'
                d.mkdir(parents=True)
                (d / 'carousel.json').write_text(json.dumps({'photo_sources': [PX.format(slot)]}))
            reason = {'sin-2099-01-12-7': 'Look, not approval. Any session: rebuild it.', 'sin-2099-01-12-8': 'Rejected. Not to be published. Replace it.'}
            (Path(t) / 'editorial_holds.json').write_text(json.dumps({'holds': {k: {'reason': v} for k, v in reason.items()}}))
            self.assertEqual(sorted(E.recent_photos('sin', '2099-01-10')), ['1', '7'])

    def test_photos_of_posts_a_sparse_clone_keeps_out_of_the_disk_are_still_seen(self):
        """24 December 2026: after a merge queue/ was empty in a sparse clone, and every photo looked free."""
        def git(*a):
            subprocess.run(['git', '-C', t, '-c', 'user.name=t', '-c', 'user.email=t@example.com', *a], check=True, capture_output=True)
        with tempfile.TemporaryDirectory() as t, patch.object(E, 'ROOT', Path(t)), patch.object(E, 'LEFT_OUT', {}):
            for slot in (1, 7):
                d = Path(t) / f'queue/sin/2099-01-12/carousel-{slot}'
                d.mkdir(parents=True)
                (d / 'carousel.json').write_text(json.dumps({'title': 'caffè', 'photo_sources': [PX.format(slot)]}, ensure_ascii=False), encoding='utf-8')
            (Path(t) / 'note.txt').write_text('stays')
            git('init', '-q')
            git('add', '-A')
            git('commit', '-qm', 'two posts')
            git('sparse-checkout', 'set', '--no-cone', '/note.txt')
            self.assertFalse((Path(t) / 'queue').exists())
            self.assertEqual(E.recent_photos('sin', '2099-01-10'), {'1': '2099-01-12/carousel-1', '7': '2099-01-12/carousel-7'})
            self.assertEqual(sorted(E.recent_photos('sin', '2099-01-10', skip=Path(t) / 'queue/sin/2099-01-12/carousel-7')), ['1'])
            self.assertEqual(E.recent_photos('sin', '2099-02-20'), {})
            self.assertEqual(E.recent_photos('sp', '2099-01-10'), {})

    def test_slot_and_title_are_free(self):
        old = dict(id='sp-2099-01-10-3', brand='sp', date='2099-01-10', slot=3, title='Otro')
        self.assertIn('is taken', self.issues([old]))
        self.assertIn('already used the title', self.issues([dict(old, id='sp-2098-01-01-1', date='2098-01-01', title=GOOD['title'])]))

    def test_the_source_line_reads_well(self):
        one, two = E.caption(dict(GOOD, sources=['NASA'])), E.caption(dict(GOOD, sources=['NASA', 'ESA']))
        self.assertIn('Source: NASA.', one)
        self.assertIn('Sources: NASA; ESA.', two)
        self.assertIn('Fuente: AEP.', E.caption(dict(GOOD, lang='es', sources=['AEP'])))
        self.assertIn('Fuentes: AEP; OMS.', E.caption(dict(GOOD, lang='es', sources=['AEP', 'OMS'])))
        self.assertTrue(one.startswith(GOOD['title']) and one.endswith(GOOD['tags']))

    def test_creative_commons_authors_are_named_with_the_licence(self):
        cc = [dict(by=n, license=f'CC BY 2.0, https://www.flickr.com/photos/{n}', in_caption=True) for n in ('Ana', 'Leo')]
        self.assertIn('Fotos (CC BY 2.0): Ana; Leo.', E.caption(dict(GOOD, lang='es', credits=cc)))
        self.assertIn('Photos: Ana; NASA.', E.caption(dict(GOOD, credits=[cc[0], dict(by='NASA', license='Public domain', in_caption=True)])))


class Reels(unittest.TestCase):
    def test_reel_json_declares_the_voice_as_it_is(self):
        import reel_common as F
        for voice, declared in (('en-US-AndrewMultilingualNeural', True), ('recording', False)):
            meta = E.reel_meta(dict(copy.deepcopy(GOOD), voice=voice), 12.345)
            self.assertEqual((meta['voiced'], meta['seconds'], meta['title']), (True, 12.35, GOOD['title']))
            self.assertTrue(meta['caption'].startswith(GOOD['title'] + '\n'))
            self.assertEqual(F.made_with_ai(meta), declared, voice)

    def test_a_film_without_a_voice_says_so_and_is_not_called_ai(self):
        import reel_common as F
        from policy import reel_tells_its_voice
        meta = E.reel_meta(dict(copy.deepcopy(GOOD), voice='none'), 19.1)
        self.assertEqual((meta['voiced'], meta['voice'], 'voice_source' in meta), (False, 'none', False))
        self.assertFalse(F.made_with_ai(meta))
        self.assertTrue(F.made_with_ai(dict(meta, ai_generated=True)))               # pictures made by a model are declared all the same
        self.assertTrue(reel_tells_its_voice(meta, '2026-12-31'))

    def test_a_reel_enters_the_queue_with_its_companion_and_hashes(self):
        import media_checks as M
        spec = dict(copy.deepcopy(GOOD), voice='recording')
        with tempfile.TemporaryDirectory() as root:
            root = Path(root)
            comp, made = root / 'queue/sp/2099-01-10/carousel-3', root / 'made'
            comp.mkdir(parents=True), made.mkdir()
            for n in ('carousel.json', *(f'slide-0{k}.jpg' for k in range(1, 6))):
                (comp / n).write_text('x')
            (made / 'reel.mp4').write_text('video')
            Image.new('RGB', (1080, 1920)).save(made / 'cover.jpg')
            (root / 'queue.json').write_text('[]\n')
            with patch.object(E, 'ROOT', root), patch.object(M, 'check_video', return_value=dict(seconds=12.0, mean_db=-17.0, peak_db=-3.0)):
                E.queue_reel(spec, made, 'Contact sheet looked at, every shot and every line of text.')
                with self.assertRaises(AssertionError):
                    E.queue_reel(dict(spec, slot=9), made, 'x')
            item = json.loads((root / 'queue.json').read_text())[0]
            self.assertEqual((item['id'], item['kind'], item['reel_dir'], sorted(item['reel_sha256'])), ('sp-2099-01-10-3', 'reel', 'reel-3', ['cover.jpg', 'reel.json', 'reel.mp4']))
            self.assertEqual(len(item['sha256']), 6)
            self.assertIn('12.0 s', item['reel_qa'])

    def test_a_queued_reel_cut_again_keeps_its_place_and_a_published_one_never_changes(self):
        import media_checks as M
        spec = dict(copy.deepcopy(GOOD), voice='recording')
        with tempfile.TemporaryDirectory() as root:
            root = Path(root)
            comp, made = root / 'queue/sp/2099-01-10/carousel-3', root / 'made'
            comp.mkdir(parents=True), made.mkdir()
            for n in ('carousel.json', *(f'slide-0{k}.jpg' for k in range(1, 6))):
                (comp / n).write_text('x')
            (made / 'reel.mp4').write_text('first cut')
            Image.new('RGB', (1080, 1920)).save(made / 'cover.jpg')
            old = [dict(id='sp-2099-01-10-3', brand='sp', slot=3, title='Vieja', kind='reel', publish_order=2, reel_sha256={}), dict(id='sp-2099-01-10-4', brand='sp', slot=4, title='Otra')]
            (root / 'queue.json').write_text(json.dumps(old))
            with patch.object(E, 'ROOT', root), patch.object(M, 'check_video', return_value=dict(seconds=12.0, mean_db=-17.0, peak_db=-3.0)):
                E.queue_reel(spec, made, 'Contact sheet looked at, every shot and every line of text.')
                items = json.loads((root / 'queue.json').read_text())
                self.assertEqual([x['id'] for x in items], ['sp-2099-01-10-3', 'sp-2099-01-10-4'])
                self.assertEqual((items[0]['title'], items[0]['publish_order'], len(items[0]['reel_sha256'])), (GOOD['title'], 2, 3))
                self.assertEqual(items[1], old[1])
                with self.assertRaises(AssertionError):
                    E.queue_reel(dict(spec, slot=4), made, 'the list that leaves is not named')
                (root / 'state.json').write_text(json.dumps({'sp-2099-01-10-3:ig': 'success'}))
                with self.assertRaises(AssertionError):
                    E.queue_reel(spec, made, 'already out')

    def test_a_reel_takes_the_slot_of_a_queued_list_by_its_name(self):
        # Owner, 26 December 2026: replicate the videos people watch, not the lists that stay at 0.
        import media_checks as M
        spec = dict(copy.deepcopy(GOOD), voice='recording')
        with tempfile.TemporaryDirectory() as root:
            root = Path(root)
            comp, made = root / 'queue/sp/2099-01-10/carousel-3', root / 'made'
            comp.mkdir(parents=True), made.mkdir()
            for n in ('carousel.json', *(f'slide-0{k}.jpg' for k in range(1, 6))):
                (comp / n).write_text('x')
            (made / 'reel.mp4').write_text('video')
            Image.new('RGB', (1080, 1920)).save(made / 'cover.jpg')
            lists = [dict(id=f'sp-2099-01-10-{n}', brand='sp', date='2099-01-10', slot=n, title=t, publish_order=n) for n, t in ((3, '5 trucos'), (4, '5 señales'))]
            path = root / 'queue.json'
            path.write_text(json.dumps(lists))
            with patch.object(E, 'ROOT', root), patch.object(M, 'check_video', return_value=dict(seconds=12.0, mean_db=-17.0, peak_db=-3.0)):
                for wrong in (spec, dict(spec, instead_of='5 señales')):
                    with self.assertRaises(AssertionError):
                        E.queue_reel(wrong, made, 'the list that leaves is named, or nothing happens')
                E.queue_reel(dict(spec, instead_of='5 trucos'), made, 'Contact sheet looked at, every shot and every line of text.')
                items = json.loads(path.read_text())
                self.assertEqual([(x['id'], x.get('kind')) for x in items], [('sp-2099-01-10-3', 'reel'), ('sp-2099-01-10-4', None)])
                self.assertEqual((items[0]['title'], 'publish_order' in items[0], '5 trucos' in items[0]['qa']), (GOOD['title'], False, True))
                (root / 'queue/sp/2099-01-10/carousel-4').mkdir()
                for n in ('carousel.json', *(f'slide-0{k}.jpg' for k in range(1, 6))):
                    (root / 'queue/sp/2099-01-10/carousel-4' / n).write_text('x')
                E.queue_reel(dict(spec, slot=4, instead_of='5 señales'), made, 'Videos only: the last list of a day leaves like the others.')
                self.assertEqual([x.get('kind') for x in json.loads(path.read_text())], ['reel', 'reel'])


class NativeLook(unittest.TestCase):
    def test_lines_are_even_and_never_end_on_an_article(self):
        f = P.font(P.BRANDS['sp']['display'], 92, 750)
        self.assertEqual(P.balanced('No nos ha tocado el Gordo.', f, 2, P.W - 190), ['No nos ha', 'tocado el Gordo.'])
        self.assertEqual(P.balanced('It still won. Nobody else was running.', f, 1, P.W * 9), ['It still won. Nobody else was running.'])

    def test_words_never_cover_the_handle(self):
        dark = Image.new('RGB', (1080, 1350), (20, 20, 20))
        for note in ('', 'Be honest in the comments.'):
            s = P.slide_native(P.BRANDS['sowld'], 'Would you have seen it?', dark, 0.95, note)
            self.assertEqual(s.size, (P.W, P.H))
            band = s.crop((0, P.H - 100, P.W, P.H - 80)).getextrema()
            self.assertTrue(all(hi < 60 for _, hi in band), band)

    def test_every_box_style_draws_the_note_as_one_line(self):
        dark = Image.new('RGB', (1080, 1350), (20, 20, 20))
        accent = P.BRANDS['sowld']['accent']
        for box in P.BOXES:
            s = P.slide_native(P.BRANDS['sowld'], 'Yes or no?|One word.', dark, 0.1, 'One word in the comments.', box=box)
            ys = [y for y in range(0, P.H, 4) if any(s.getpixel((x, y)) == accent for x in range(300, 780, 12))]
            self.assertTrue(ys and max(ys) - min(ys) < 110, (box, ys[:1], ys[-1:]))

    def test_queue_keeps_the_file_as_it_was_and_binds_every_file(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            (root / 'queue.json').write_text('[\n  {\n    "id": "x"\n  }\n]')
            out = root / 'queue/sp/2099-01-10/carousel-3'
            out.mkdir(parents=True)
            for n in (*(f'slide-0{k}.jpg' for k in range(1, 6)), 'carousel.json'):
                (out / n).write_text(n)
            with patch.object(E, 'ROOT', root):
                E.queue([GOOD], 'Every slide looked at on a contact sheet, words and crops checked.')
            raw = (root / 'queue.json').read_text()
            item = json.loads(raw)[1]
            self.assertFalse(raw.endswith('\n'))
            self.assertEqual((item['id'], sorted(item['sha256']), item['market_timezone']),
                             ('sp-2099-01-10-3', ['carousel.json', *(f'slide-0{k}.jpg' for k in range(1, 6))], 'Europe/Madrid'))


if __name__ == '__main__':
    unittest.main()
