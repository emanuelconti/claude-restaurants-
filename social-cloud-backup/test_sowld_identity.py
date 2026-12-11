import ast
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

class ControllerIdentityTests(unittest.TestCase):
    def history(self, brand, output, rc=0):
        source = (Path(__file__).parent / 'controller.py').read_text()
        function = next(n for n in ast.parse(source).body
                        if isinstance(n, ast.FunctionDef) and n.name == 'history')
        scope = {
            'brands': {'sin': ('TOKEN', 'sincronia.live'), 'sp': ('TOKEN', 'socialperks.es')},
            'run': unittest.mock.Mock(side_effect=[(rc, output), (0, 'history')]),
            'parse_ig_history': lambda value: value,
        }
        exec(compile(ast.Module(body=[function], type_ignores=[]), '<controller history>', 'exec'), scope)
        return scope['history'](brand, 'ig')

    def test_pinned_sowld_account_survives_runner_id_redaction(self):
        self.assertEqual(self.history('sin', 'token ok: @renamed_sowld ([REDACTED]), 1 recent post read'), 'history')

    def test_other_brands_still_require_their_expected_handle(self):
        with self.assertRaisesRegex(RuntimeError, 'account check failed'):
            self.history('sp', 'token ok: @wrong_account (123), 1 recent post read')

    def test_sowld_failed_identity_check_stops_before_history(self):
        with self.assertRaisesRegex(RuntimeError, 'account check failed'):
            self.history('sin', 'Instagram account identity mismatch', rc=2)

if __name__ == '__main__':
    unittest.main()
