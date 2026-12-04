"""Pinterest must never depend on an expiring upload host."""
import os
import sys
import unittest
from unittest.mock import patch
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'publishers', 'gms'))
import pinterest_publish as P

BASE = 'https://raw.githubusercontent.com/emanuelconti/claude-restaurants-/' + 'a' * 40 + '/social-cloud-backup/queue/gms/2026-12-04/carousel-2'

class PinterestAssets(unittest.TestCase):
    def test_pinned_assets_preserve_order_and_encode_names(self):
        with patch.object(P.G, 'public_url', side_effect=AssertionError('temporary upload forbidden')):
            self.assertEqual(P.slide_urls(['slide-01.jpg', 'shop photo.jpg'], BASE + '/'),
                             [BASE + '/slide-01.jpg', BASE + '/shop%20photo.jpg'])

    def test_missing_mutable_and_foreign_base_fail_closed(self):
        for base in ('', BASE.replace('a'*40, 'main'), BASE.replace('raw.githubusercontent.com', 'uguu.se'), BASE.replace('/gms/', '/sp/')):
            with self.subTest(base=base), self.assertRaises(RuntimeError):
                P.slide_urls(['slide-01.jpg'], base)

    def test_empty_and_traversal_images_rejected(self):
        for names in ([], ['../secret'], ['/tmp/image.jpg'], ['..'], ['a\\b.jpg'], ['']):
            with self.subTest(names=names), self.assertRaises(RuntimeError):
                P.slide_urls(names, BASE)

if __name__ == '__main__':
    unittest.main()
