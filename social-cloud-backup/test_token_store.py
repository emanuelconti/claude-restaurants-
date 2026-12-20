import base64, json, os, sys, tempfile, unittest
from pathlib import Path
from unittest import mock
sys.path.insert(0, str(Path(__file__).parent))
import token_store as S

DAY = 86400


class TokenStore(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory(); self.path = Path(self.dir.name) / 'tokens.enc.json'
        self.env = mock.patch.dict(os.environ, {}, clear=False); self.env.start()
        for k in ('PINTEREST_REFRESH_TOKEN_GMS', 'PINTEREST_APP_SECRET_GMS', 'PINTEREST_APP_ID_GMS', 'GITHUB_ACTIONS'):
            os.environ.pop(k, None)
        self.calls = []

    def tearDown(self):
        self.env.stop(); self.dir.cleanup()

    def cfg(self, threads='T0', refresh='R0'):
        return {'THREADS_TOKEN_GMS': threads, 'PINTEREST_REFRESH_TOKEN_GMS': refresh, 'PINTEREST_APP_SECRET_GMS': 'appsecret'}

    def get(self, url):
        self.calls.append(url); return {'access_token': f'T{len(self.calls)}', 'expires_in': 60 * DAY}

    def pin(self, form):
        self.calls.append(form['refresh_token'])
        n = len(self.calls)
        return {'access_token': f'A{n}', 'expires_in': 30 * DAY, 'refresh_token': f'R{n}', 'refresh_token_expires_in': 60 * DAY}

    def run_at(self, day, cfg=None):
        cfg = cfg or self.cfg()
        log = S.renew(cfg, self.path, now=1_800_000_000 + day * DAY, get=self.get, pin_call=self.pin)
        return cfg, log

    def test_renewed_values_survive_without_any_secret_write(self):
        # Reproduce the CI fixture whose encoded ciphertext starts with T1.
        # This nonce is fixed only for this test's first store write.
        with mock.patch.object(S.secrets, 'token_bytes', return_value=base64.b64decode('gfKQO0FoFuZYJiqSJH9g/A==')):
            cfg, _ = self.run_at(0)
        self.assertEqual(cfg['THREADS_TOKEN_GMS'], 'T1')
        self.assertTrue(cfg['PINTEREST_TOKEN_GMS'].startswith('A'))
        self.assertNotIn('PINTEREST_REFRESH_TOKEN_GMS', cfg)      # the publisher never rotates it behind the store
        raw = self.path.read_text()
        for secret in ('T1', 'R2', 'A2', 'appsecret'):
            # Match a complete JSON string, not an arbitrary base64 prefix.
            self.assertNotIn(json.dumps(secret), raw)
        # 30 days later, same old secrets: the store's newest values are used and renewed again
        cfg2, _ = self.run_at(30)
        self.assertNotEqual(cfg2['THREADS_TOKEN_GMS'], 'T0')
        self.assertIn('R2', self.calls)                             # Pinterest refreshed with the rotated token, not R0
        self.assertNotIn('R0', self.calls[2:])

    def test_no_refresh_spam_within_a_week(self):
        self.run_at(0); n = len(self.calls)
        self.run_at(1); self.run_at(3)
        self.assertEqual(len(self.calls), n)

    def test_well_past_27_december_still_valid(self):
        for day in range(0, 120, 1):        # four months of hourly-ish runs, one per day here
            cfg, _ = self.run_at(day)
        store = S.unseal(json.loads(self.path.read_text()), self.cfg())
        now = 1_800_000_000 + 119 * DAY
        self.assertGreater(store['threads']['exp'], now + 40 * DAY)
        self.assertGreater(store['pinterest']['access_exp'], now)
        self.assertGreater(store['pinterest']['refresh_exp'], now + 30 * DAY)

    def test_owner_puts_a_new_token_in_the_secret(self):
        self.run_at(0)
        cfg, _ = self.run_at(1, self.cfg(threads='NEW'))
        self.assertIn('NEW', self.calls[-1])                       # the new secret is followed and renewed

    def test_tampered_store_is_ignored(self):
        self.run_at(0)
        box = json.loads(self.path.read_text()); box['tag'] = box['tag'][::-1]; self.path.write_text(json.dumps(box))
        cfg, log = self.run_at(1)
        self.assertTrue(any('unreadable' in l for l in log))

    def test_failure_keeps_old_token(self):
        cfg = self.cfg()
        def bad(url): raise S.urllib.error.URLError('down')
        log = S.renew(cfg, self.path, now=1_800_000_000, get=bad, pin_call=self.pin)
        self.assertEqual(cfg['THREADS_TOKEN_GMS'], 'T0')
        self.assertTrue(any('renewal failed' in l for l in log))


if __name__ == '__main__':
    unittest.main()
