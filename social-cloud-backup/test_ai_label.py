"""Synthetic voices and generated footage are declared on every network (owner, 22 December 2026).

Instagram and Facebook Reels: is_ai_generated. Threads: is_made_with_ai. Sources: developers.facebook.com, Instagram
content publishing, Facebook Reels publishing and Threads posts guides, read on 22 December 2026."""
import ast, contextlib, datetime as dt, io, json, os, sys, tempfile, types, unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'publishers'))
sys.path.insert(0, str(ROOT / 'publishers/gms'))
import reel_common as RC  # noqa: E402
import reel_publish as GR  # noqa: E402
import fb_reel_publish as FR  # noqa: E402
import threads_publish as T  # noqa: E402

RAW = 'https://raw.githubusercontent.com/emanuelconti/claude-restaurants-/abc/reel.mp4'


class AiLabel(unittest.TestCase):
    def folder(self, root, **extra):
        f = Path(root) / '2099-01-01' / 'reel-1'
        f.mkdir(parents=True)
        (f / 'reel.json').write_text(json.dumps(dict(caption='A title', video='reel.mp4', **extra)))
        return f

    def test_only_a_synthetic_voice_or_generated_footage_is_declared(self):
        self.assertTrue(RC.made_with_ai({'voiced': True}))
        self.assertTrue(RC.made_with_ai({'ai_generated': True}))
        for meta in ({}, {'voiced': False}, {'ai_generated': False}, {'voiced': 'no'}):
            self.assertFalse(RC.made_with_ai(meta))

    def test_voices_recorded_from_real_people_are_not_called_ai(self):
        real = {'voiced': True, 'voice_source': 'recording'}
        self.assertFalse(RC.made_with_ai(real))
        self.assertTrue(RC.made_with_ai(dict(real, ai_generated=True)))          # real voices over generated footage
        self.assertTrue(RC.made_with_ai({'voiced': True, 'voice_source': 'synthetic'}))
        self.assertNotIn('is_ai_generated', self.shared_params(**real))

    def shared_params(self, **meta):
        """The container parameters SocialPerks and Sowld send."""
        sent = []
        def call(method, path, token, params=None):
            sent.append((method, path, params or {}))
            return {'data': []} if method == 'GET' and path.endswith('/media') else {'id': 'x', 'permalink': 'https://instagram.com/x'}
        ig = types.SimpleNamespace(call=call, wait_ready=lambda *a: None)
        with tempfile.TemporaryDirectory() as root, patch.dict(os.environ, REEL_PUBLIC_VIDEO_URL=RAW, REEL_PUBLIC_COVER_URL=''), \
             patch.object(RC, 'check_url'), contextlib.redirect_stdout(io.StringIO()):
            RC.publish(ig, 'user', 'handle', 'unit-test-only', str(self.folder(root, **meta)), 'Europe/Madrid', 8)
        return next(p for m, path, p in sent if m == 'POST' and path == 'user/media')

    def test_socialperks_and_sowld_reels(self):
        self.assertEqual(self.shared_params(voiced=True)['is_ai_generated'], 'true')
        self.assertNotIn('is_ai_generated', self.shared_params())

    def sent_when(self, answer, **meta):
        """Every container asked of Instagram when the first one gets this answer."""
        class ApiError(RuntimeError):
            pass
        asked = []
        def call(method, path, token, params=None):
            if method == 'POST' and path.endswith('/media'):
                asked.append(dict(params))
                if len(asked) == 1 and answer:
                    raise ApiError(answer)
            return {'data': []} if method == 'GET' and path.endswith('/media') else {'id': 'x', 'permalink': 'https://instagram.com/x'}
        ig = types.SimpleNamespace(call=call, wait_ready=lambda *a: None, ApiError=ApiError)
        with tempfile.TemporaryDirectory() as root, patch.dict(os.environ, REEL_PUBLIC_VIDEO_URL=RAW, REEL_PUBLIC_COVER_URL=''), \
             patch.object(RC, 'check_url'), contextlib.redirect_stdout(io.StringIO()):
            try:
                RC.publish(ig, 'user', 'handle', 'unit-test-only', str(self.folder(root, **meta)), 'Europe/Madrid', 8)
            except ApiError:
                asked.append('stopped')
        return asked

    def test_a_trial_reel_goes_to_strangers_first_and_never_gets_lost(self):
        first = self.sent_when('', voiced=True, trial=True)
        self.assertEqual(json.loads(first[0]['trial_params']), {'graduation_strategy': 'SS_PERFORMANCE'})
        self.assertNotIn('trial_params', self.sent_when('', voiced=True)[0])
        refused = self.sent_when('POST user/media: Trial reels are not available for this account', trial=True)
        self.assertEqual(['trial_params' in x for x in refused], [True, False])         # the same Reel, for everybody
        for answer in ('Application request limit reached', 'Action is blocked: trial', 'temporarily restricted'):
            self.assertEqual(len(self.sent_when(answer, trial=True)), 2)                 # one request, then it stops
            self.assertEqual(self.sent_when(answer, trial=True)[1], 'stopped')

    def gms_params(self, **meta):
        sent = []
        def call(method, path, token, params=None):
            sent.append((method, path, params or {}))
            return {'data': []} if method == 'GET' and path.endswith('/media') else {'id': 'x', 'permalink': 'https://instagram.com/x'}
        class Answer(io.BytesIO):
            status = 200
        with tempfile.TemporaryDirectory() as root:
            self.folder(root, **meta)
            with patch.dict(os.environ, INSTAGRAM_TOKEN_SOWLD='unit-test-only', GMS_PUBLIC_VIDEO_URL=RAW, REEL_PUBLIC_COVER_URL=''), \
                 patch.object(GR.IG, 'resolve', return_value=('user', 'goodmessage_studio')), patch.object(GR.IG, 'call', side_effect=call), \
                 patch.object(GR.IG, 'wait_ready'), patch('urllib.request.urlopen', return_value=Answer(b'0000ftypisom')), \
                 patch.object(sys, 'argv', ['reel', '--date', '2099-01-01', '--reel-dir', 'reel-1', '--out', root]), \
                 contextlib.redirect_stdout(io.StringIO()):
                GR.main()
        return next(p for m, path, p in sent if m == 'POST' and path == 'user/media')

    def test_gms_instagram_reels(self):
        self.assertEqual(self.gms_params(voiced=True)['is_ai_generated'], 'true')
        self.assertNotIn('is_ai_generated', self.gms_params())

    def facebook_finish(self, **meta):
        sent = []
        def call(method, path, token, params=None):
            params = params or {}
            sent.append((method, path, params))
            if params.get('upload_phase') == 'start':
                return {'video_id': 'v1'}
            if path == 'v1':
                return {'status': {'video_status': 'ready', 'publishing_phase': {'status': 'complete'}}, 'permalink_url': '/reel/v1', 'length': 15}
            return {'name': 'Good Message Studio'}
        with tempfile.TemporaryDirectory() as root:
            self.folder(root, **meta)
            with patch.dict(os.environ, FB_PAGE_TOKEN_GMS='unit-test-only', FB_PAGE_ID_GMS='page'), \
                 patch.object(FR.F, 'page_token', return_value='unit-test-only'), patch.object(FR.F, 'call', side_effect=call), \
                 patch.object(FR.F, 'recent', return_value=[]), patch.object(FR, 'reels', return_value=[]), \
                 patch.object(FR, 'probe', return_value={'seconds': 15}), patch.object(FR, 'upload'), \
                 patch.object(sys, 'argv', ['fb', '--date', '2099-01-01', '--reel-dir', 'reel-1', '--out', root]), \
                 contextlib.redirect_stdout(io.StringIO()):
                FR.main()
        return next(p for _, path, p in sent if p.get('upload_phase') == 'finish')

    def test_facebook_reels(self):
        voiced = self.facebook_finish(voiced=True)
        self.assertEqual((voiced['is_ai_generated'], voiced['video_state']), ('true', 'PUBLISHED'))
        self.assertNotIn('is_ai_generated', self.facebook_finish())

    def test_threads_video_of_a_voiced_reel(self):
        for flag, declared in (('1', True), ('', False)):
            with patch.dict(os.environ, GMS_PUBLIC_VIDEO_URL=RAW, REEL_MADE_WITH_AI=flag):
                mode, params = T.media_params('unused', {}, 'text', None, 'user', 'unit-test-only')
            self.assertEqual((mode, 'is_made_with_ai' in params), ('VIDEO', declared))

    def test_the_publisher_run_receives_the_flag(self):
        import test_controller as C
        from policy import SINGAPORE
        for voiced, flag in ((True, '1'), (False, '')):
            ns, _ = C.RecoveryControllerTests().fixture('threads', at=dt.datetime(2026, 12, 23, 22, 17, tzinfo=SINGAPORE))
            ns['recover_today'], ns['sys'].argv = False, ['controller.py']
            ns['manifest'] = [dict(ns['manifest'][0], kind='reel')]
            ns['made_with_ai'], seen = (lambda folder, v=voiced: v), []
            ns['run'] = lambda *a: seen.append(ns['os'].environ.get('REEL_MADE_WITH_AI')) or (0, 'published: https://example.com/x')
            ns['process_channel']('gms', 'threads')
            self.assertEqual((seen, ns['errors']), ([flag], []))

    def test_controller_reads_the_flag_from_the_reviewed_reel(self):
        tree = ast.parse((ROOT / 'controller.py').read_text())
        fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'made_with_ai')
        scope = {'json': json}
        exec(compile(ast.Module(body=[fn], type_ignores=[]), 'c', 'exec'), scope)
        with tempfile.TemporaryDirectory() as root:
            self.assertTrue(scope['made_with_ai'](self.folder(root, voiced=True)))
            self.assertFalse(scope['made_with_ai'](Path(root) / 'missing'))
        with tempfile.TemporaryDirectory() as root:
            self.assertFalse(scope['made_with_ai'](self.folder(root, voiced=True, voice_source='recording')))


if __name__ == '__main__':
    unittest.main()
