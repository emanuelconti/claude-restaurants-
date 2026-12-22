"""GitHub being unavailable must not fail a run whose posts are already published."""
import ast
import contextlib
import io
import unittest
import urllib.error
from pathlib import Path


class ReminderIssueNetwork(unittest.TestCase):
    def block(self):
        tree = ast.parse((Path(__file__).parent / 'health_report.py').read_text())
        node = [n for n in tree.body if isinstance(n, ast.If) and 'GH_TOKEN' in ast.dump(n.test)][-1]
        return compile(ast.Module(body=[node], type_ignores=[]), 'health_report.py', 'exec')

    def run_block(self, api, needs):
        out = io.StringIO()
        env = type('os', (), {'environ': {'GH_TOKEN': 'x'}})
        with contextlib.redirect_stdout(out):
            exec(self.block(), {'os': env, 'api': api, 'needs': needs})
        return out.getvalue()

    def test_http_503_is_a_warning(self):
        def api(*args):
            raise urllib.error.HTTPError('https://api.github.com', 503, 'Service Unavailable', {}, None)
        self.assertIn('::warning::queue reminder not updated', self.run_block(api, ['sp: 0 days']))

    def test_reminder_is_still_opened_when_github_answers(self):
        calls = []
        def api(method, path, body=None):
            calls.append((method, path)); return []
        self.assertEqual(self.run_block(api, ['sp: 0 days']), '')
        self.assertIn(('POST', 'issues'), calls)


if __name__ == '__main__':
    unittest.main()
