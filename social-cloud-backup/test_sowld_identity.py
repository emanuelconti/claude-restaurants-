import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('sowld_ig', Path(__file__).parent / 'publishers' / 'sin' / 'ig_publish.py')
IG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(IG)

class IdentityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.cache = Path(self.tmp.name) / 'ig_id.txt'
        self.patch = patch.object(IG, 'ID_FILE', str(self.cache))
        self.patch.start()
        self.addCleanup(self.patch.stop)

    def test_rename_keeps_verified_identity_and_current_handle(self):
        with patch.object(IG, 'call', return_value={'id': IG.SINCRONIA_KNOWN_ID, 'username': 'renamed_sowld'}) as call:
            self.assertEqual(IG.account('test', None), (IG.SINCRONIA_KNOWN_ID, 'renamed_sowld'))
            call.assert_any_call('GET', IG.SINCRONIA_KNOWN_ID, 'test', {'fields': 'id,username'})

    def test_stale_env_cache_and_argument_cannot_select_another_account(self):
        self.cache.write_text('other-cache-id')
        with patch.dict(os.environ, {'SINCRONIA_IG_ID': 'other-env-id'}), patch.object(IG, 'call', return_value={'id': IG.SINCRONIA_KNOWN_ID, 'username': 'sowld'}) as call:
            self.assertEqual(IG.resolve_id('test', 'other-given-id'), IG.SINCRONIA_KNOWN_ID)
            self.assertEqual(call.call_count, 1)
            self.assertEqual(call.call_args.args[1], IG.SINCRONIA_KNOWN_ID)

    def test_wrong_returned_identity_rejected(self):
        with patch.object(IG, 'call', return_value={'id': 'wrong', 'username': 'sincronia.live'}):
            with self.assertRaisesRegex(IG.ApiError, 'identity mismatch'):
                IG.account('test', None)

    def test_platform_error_preserved_without_retry_or_fallback(self):
        with patch.object(IG, 'call', side_effect=IG.ApiError('Meta temporarily restricted')) as call:
            with self.assertRaisesRegex(IG.ApiError, 'temporarily restricted'):
                IG.resolve_id('test', None)
            self.assertEqual(call.call_count, 1)

if __name__ == '__main__':
    unittest.main()
