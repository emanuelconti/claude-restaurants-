"""One broken queue item is set aside; the rest is still published, and nothing is ever sent twice."""
import ast
import contextlib
import datetime as dt
import hashlib
import io
import tempfile
import types
import unittest
from pathlib import Path
import test_controller as C
from policy import SINGAPORE, STOP_SIGNALS

SOURCE = (Path(__file__).parent / 'controller.py').read_text()


def verify_block(root, items, argv):
    """Run the controller's own verify function and the loop that uses it."""
    body = ast.parse(SOURCE).body
    start = next(i for i, n in enumerate(body) if isinstance(n, ast.FunctionDef) and n.name == 'verify')
    end = next(i for i, n in enumerate(body) if isinstance(n, ast.For))
    ns = dict(R=root, manifest=items, hashlib=hashlib, Path=Path, sys=types.SimpleNamespace(argv=argv))
    exec(compile(ast.Module(body=body[start:end + 1], type_ignores=[]), 'controller.py', 'exec'), ns)


class BrokenItem(unittest.TestCase):
    def queue(self, root):
        good = root / 'queue/sp/2026-12-23/carousel-1'
        good.mkdir(parents=True)
        (good / 'slide-01.jpg').write_bytes(b'ok')
        digest = hashlib.sha256(b'ok').hexdigest()
        return [dict(id='sp-good', folder='queue/sp/2026-12-23/carousel-1', sha256={'slide-01.jpg': digest}),
                dict(id='sp-missing', folder='queue/sp/2026-12-23/carousel-3', sha256={'slide-01.jpg': digest}),
                dict(id='sp-changed', folder='queue/sp/2026-12-23/carousel-1', sha256={'slide-01.jpg': '0' * 64})]

    def test_publishing_sets_the_broken_items_aside(self):
        with tempfile.TemporaryDirectory() as tmp:
            items, out = self.queue(Path(tmp)), io.StringIO()
            with contextlib.redirect_stdout(out):
                verify_block(Path(tmp), items, ['controller.py'])
            self.assertEqual([x['id'] for x in items if x.get('_broken')], ['sp-missing', 'sp-changed'])
            self.assertEqual(out.getvalue().count('::warning::'), 2)

    def test_validate_and_check_still_fail(self):
        for flag in ('--validate', '--check'):
            with tempfile.TemporaryDirectory() as tmp, self.assertRaises(OSError):
                verify_block(Path(tmp), self.queue(Path(tmp)), ['controller.py', flag])

    def test_next_good_item_goes_out_and_the_broken_one_never_does(self):
        ns, posts = C.RecoveryControllerTests().fixture('ig', at=dt.datetime(2026, 12, 4, 20, 17, tzinfo=SINGAPORE))
        ns['recover_today'], ns['sys'].argv = False, ['controller.py']
        ns['manifest'] = ns['manifest'][:2]
        ns['manifest'][0]['_broken'] = True
        self.assertTrue(ns['process_channel']('gms', 'ig'))
        self.assertFalse(ns['process_channel']('gms', 'ig'))
        self.assertEqual([p['title'] for p in posts], ['Topic 1'])
        self.assertEqual(ns['errors'], [])


class ReadsAreRetriedPublicationsAreNot(unittest.TestCase):
    def call(self, quiet, output):
        fn = next(n for n in ast.parse(SOURCE).body if isinstance(n, ast.FunctionDef) and n.name == 'run')
        calls = []

        def fake(*args, **kw):
            calls.append(args)
            return types.SimpleNamespace(stdout=output, stderr='', returncode=1)
        ns = dict(subprocess=types.SimpleNamespace(run=fake), sys=types.SimpleNamespace(executable='python'), R=Path('/r'),
                  STOP_SIGNALS=STOP_SIGNALS, time=types.SimpleNamespace(sleep=lambda s: None))
        exec(compile(ast.Module(body=[fn], type_ignores=[]), 'controller.py', 'exec'), ns)
        with contextlib.redirect_stdout(io.StringIO()):
            ns['run']('sp', 'x.py', quiet=quiet)
        return len(calls)

    def test_counts(self):
        self.assertEqual(self.call(True, 'connection reset'), 2)
        self.assertEqual(self.call(True, 'temporarily blocked'), 1)
        self.assertEqual(self.call(False, 'connection reset'), 1)


if __name__ == '__main__':
    unittest.main()
