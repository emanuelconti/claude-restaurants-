"""The link of a post opens the hoodie it shows and says which post it was."""
import json
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'publishers', 'gms'))
import shop_link as S  # noqa: E402

ONE = 'https://goodmessagestudio.com/products/you-are-not-alone-hoodie?utm_source=facebook&utm_medium=reel&utm_campaign=gms-2026-12-29-4'


class ShopLink(unittest.TestCase):
    def test_the_last_hoodie_shown_is_the_page(self):
        self.assertEqual(S.link(['be-kind', 'you-are-not-alone-4'], 'gms-2026-12-29-4', 'facebook', 'reel'), ONE)

    def test_a_post_without_a_hoodie_opens_the_shop(self):
        self.assertEqual(S.link([], 'gms-1', 'pinterest', 'pin'), 'https://goodmessagestudio.com?utm_source=pinterest&utm_medium=pin&utm_campaign=gms-1')
        self.assertEqual(S.link(['never seen'], 'gms-1', 'pinterest', 'pin'), S.link(None, 'gms-1', 'pinterest', 'pin'))

    def test_every_card_has_a_page(self):
        with open(S.CARDS, encoding='utf-8') as fh:
            for card in json.load(fh)['cards']:
                self.assertRegex(S.handle([card['key']]) or '', r'^[a-z-]+$', card['key'])

    def test_the_plain_address_becomes_the_link_once(self):
        text = 'A hug. https://goodmessagestudio.com/\n\n#Hugs https://goodmessagestudio.com'
        self.assertEqual(S.with_link(text, ONE), f'A hug. {ONE}\n\n#Hugs https://goodmessagestudio.com')
        self.assertEqual(S.with_link('Shop: https://goodmessagestudio.com.', ONE), f'Shop: {ONE}.')

    def test_a_text_without_address_gets_one_and_a_full_link_stays(self):
        self.assertTrue(S.with_link('A hug.', ONE).endswith('\n\nShop now: ' + ONE))
        full = 'See https://goodmessagestudio.com/products/be-kind-rainbow-hoodie'
        self.assertEqual(S.with_link(full, ONE), full)

    def test_the_cards_come_from_the_post_of_the_reel(self):
        with tempfile.TemporaryDirectory() as out:
            os.makedirs(os.path.join(out, '2026-12-29', 'carousel-4'))
            with open(os.path.join(out, '2026-12-29', 'carousel-4', 'carousel.json'), 'w', encoding='utf-8') as fh:
                json.dump({'cards': ['you-are-not-alone-4']}, fh)
            self.assertEqual(S.companion(out, '2026-12-29', 4), ['you-are-not-alone-4'])
            self.assertEqual(S.companion(out, '2026-12-29', 5), [])


if __name__ == '__main__':
    unittest.main()
