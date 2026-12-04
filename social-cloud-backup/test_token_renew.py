import os, sys, unittest
from pathlib import Path
from unittest import mock
sys.path.insert(0, str(Path(__file__).parent / 'publishers' / 'gms'))
import token_renew as T


class TokenRenew(unittest.TestCase):
    def setUp(self):
        self.env = mock.patch.dict(os.environ, {}, clear=False)
        self.env.start()
        for k in ('PINTEREST_REFRESH_TOKEN_GMS', 'PINTEREST_APP_SECRET_GMS', 'PINTEREST_APP_ID_GMS', 'GH_TOKEN', 'GITHUB_ACTIONS'):
            os.environ.pop(k, None)

    def tearDown(self):
        self.env.stop()

    def test_threads_same_string_needs_no_write(self):
        cfg, log, err = {'THREADS_TOKEN_GMS': 'old'}, [], []
        self.assertFalse(T.renew_threads(cfg, log, err, get=lambda u: {'access_token': 'old', 'expires_in': 5184000}))
        self.assertEqual(err, [])
        self.assertNotIn('old', ' '.join(log))

    def test_threads_new_string_updates_cfg_only(self):
        cfg = {'THREADS_TOKEN_GMS': 'old', 'OTHER': 'x'}
        self.assertTrue(T.renew_threads(cfg, [], [], get=lambda u: {'access_token': 'new', 'expires_in': 1}))
        self.assertEqual(cfg, {'THREADS_TOKEN_GMS': 'new', 'OTHER': 'x'})

    def test_pinterest_new_refresh_token_goes_to_own_secret(self):
        os.environ.update(PINTEREST_REFRESH_TOKEN_GMS='r1', PINTEREST_APP_SECRET_GMS='s', PINTEREST_APP_ID_GMS='1')
        cfg, log, err = {}, [], []
        changed, new = T.renew_pinterest(cfg, log, err, call=lambda f: {'access_token': 'a', 'refresh_token': 'r2',
                                                                         'expires_in': 2592000, 'refresh_token_expires_in': 5184000})
        self.assertEqual((changed, new, err), (False, 'r2', []))
        self.assertNotIn('r2', ' '.join(log))

    def test_missing_writer_token_is_an_error_not_a_print(self):
        err = []
        with mock.patch('builtins.print') as p:
            T.save_secret('X', 'secretvalue', err, run=lambda *a, **k: self.fail('must not run gh'))
        self.assertTrue(err and 'SECRETS_WRITE_TOKEN' in err[0])
        self.assertNotIn('secretvalue', str(p.call_args_list) + err[0])


if __name__ == '__main__':
    unittest.main()
