"""The shop link of a post: the very hoodie it shows, with the id of the post in it, so Shopify says which post brings visits and
carts (owner, 26 December 2026: "devono portare ad andare in sito e a vendere"). Used by the Facebook Reels and the pins.

    https://goodmessagestudio.com/products/you-are-not-alone-hoodie?utm_source=facebook&utm_medium=reel&utm_campaign=gms-2026-12-29-4
"""
import json
import os
import re

SHOP = "https://goodmessagestudio.com"
CARDS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "videokit3d", "gms_cards.json")


def handle(cards):
    """The page of the last hoodie the post shows (its closing card), or None. An excluded product has no card, so no page."""
    try:
        with open(CARDS, encoding="utf-8") as fh:
            known = {c["key"]: c.get("handle") for c in json.load(fh)["cards"]}
    except (OSError, ValueError, KeyError):
        return None
    return next((known[k] for k in reversed(cards or []) if known.get(k)), None)


def link(cards, item, source, medium):
    page = handle(cards)
    return f"{SHOP}{'/products/' + page if page else ''}?utm_source={source}&utm_medium={medium}&utm_campaign={item}"


def with_link(message, url):
    """The text with this link in place of the plain address of the shop; at the end when the text has none."""
    plain = re.compile(re.escape(SHOP) + r"(?:/(?=\s|$)|(?![/\w?]))")
    if plain.search(message):
        return plain.sub(lambda _: url, message, count=1)
    return message if SHOP in message else f"{message}\n\nShop now: {url}"


def companion(out, date, slot):
    """The cards of the post a Reel belongs to."""
    try:
        with open(os.path.join(out, date, f"carousel-{slot}", "carousel.json"), encoding="utf-8") as fh:
            return json.load(fh).get("cards") or []
    except (OSError, ValueError):
        return []
