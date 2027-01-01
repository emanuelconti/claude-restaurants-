"""What goes with a Reel: the companion post (never published on its own) and the caption. In the workspace, posts.py:

    from captions import SNAKE, SALAD, FRIEND, GO, gms, story
    POSTS = {'sin-basket': dict(...), 'sp-lastone': dict(...), 'gms-forlife3': gms(...)}

SocialPerks and Sowld: title at most 9 words, three points of at most 10, caption at most 70 words with the title and before the
hashtags, 5 hashtags. Good Message Studio: title, hook and cta at most 9 words, 4 hashtags (the brand's own is added). No dashes.
SocialPerks never states its terms: no price, no percentage, no trial, no promise.
"""
import json
from pathlib import Path

SNAKE = 'Sowld Reel "This snake was built to look for alien life." (1,550 views, the best of all three accounts: performance/VIEWS.md)'
SALAD = 'SocialPerks Reel “I only had a salad.” Every group has one. (23 December 2026, 977 views, the best of the account: performance/VIEWS.md)'
FRIEND = 'gms-forlife.json, "How to spot a friend for life" (117 views on Instagram, 197 on YouTube): performance/VIEWS.md'
QUIET = '“If your friend has been quiet lately” (225 views, the best of Good Message Studio): one small thing to do for a friend, no pressure'
SHOP = 'https://goodmessagestudio.com/'


GRAVITY = 'Sowld Reel "This hole was built to switch off gravity." (26 December 2026, almost 30,000 views in a day as the owner read them: performance/VIEWS.md)'
GO = '{OWN} With SocialPerks your best clients invite a friend. You only pay after a new client has come and paid you: trysocialperks.com, link in bio.'
SHORT = GO.replace('With SocialPerks your', 'Your')       # for a story that needs the room: 70 words in all
OWN = dict(re='Own a restaurant?', ho='Run a hotel?', cb='Own a bar?', gy='Run a studio?', sa='Own a salon?', we='Own a spa?', sh='Own a shop?', ta='Own a tattoo studio?')
FOR = dict(re='#restaurantowner', ho='#hotelowner', cb='#barowner', gy='#studioowner', sa='#salonowner', we='#spaowner', sh='#shopowner', ta='#tattoostudio')
TWO = 'Any two: 10% off.'      # goodmessagestudio.com, 31 December 2026: "One for you, one for a friend: buy any two and 10% comes off automatically at checkout"


def own(text, film):
    """The question to whoever owns such a place, chosen by the gift the film ends with (offer-KIND)."""
    kind = next((str(x.get('clip'))[6:8] for x in film.get('shots', []) if str(x.get('clip')).startswith('offer-')), 're')
    return text.replace('{OWN}', OWN[kind])


def story(title, points, gives, frames, body, tags, sources, facts, **k):
    """A true story for SocialPerks (sections 0f and 6 of AUTOMATION_RULES.md). body: two short sentences, then GO, then the source.
    facts: where each fact was read, one line each. frames: the five shots of the plan, from 0, that become the pictures."""
    return dict(title=title, format=19, model=GRAVITY, points=points, gives=gives, frames=frames,
                cta=dict(title='When are you empty?', line='Write the hour on the site. You get the plan.'),
                body=body, tags=tags + ' #socialperks', sources=sources, facts=facts, **k)


CURIOSITA = ('@curiosita.lab on Instagram (110K followers), the page the owner showed on 29 December 2026: a question about you, one big drawing, almost no words. '
             'The way of telling only: every picture, word and noise is ours')


def drawn(*a, **k):
    """The same for a film drawn full screen (drawkit/scenes, drawkit/clips.py): counted apart from real footage in performance/OPTIMISATION.md."""
    return dict(story(*a), **dict(dict(format=18, model=CURIOSITA, scene='drawn', engine='drawkit/clips.py (drawn and animated in code) with videokit3d/clipreel.py',
                footage=['No footage: every picture is our own drawing, and the site at work at the end'],
                credits=[dict(by='SocialPerks, drawn and animated in code (drawkit)', license='Our own work')]), **k))


def gms(title, hook, cta, body, ask, close, tags, card, model=FRIEND, **k):
    """card: a key of videokit3d/gms_cards.json, the hoodie photo of the companion ("gms_photo_item.py cards <date>" lists the free ones)."""
    return dict(title=title, hook=hook, cta_title=cta, body=f'{body} {SHOP}', ask=ask, close=close, tags=f'#GoodMessageStudio {tags}',
                cards=[card], cta_card=card, model=model, **k)



def again(name, title, spec=None, **k):
    """The caption of a second opening (plan.again): what the first film says, under another title. name: the film it comes from.
    spec: the plan of the new film; the five pictures are taken from it by themselves (or give frames=)."""
    old = json.loads((Path(__file__).resolve().parents[2] / 'editorial' / 'real-footage' / f"{name.split('-', 1)[1]}.post.json").read_text())
    for gone in ('brand', 'date', 'slot', 'photos', 'voice', 'layout', 'text_y'):
        old.pop(gone, None)
    if spec:
        real = [i for i, x in enumerate(spec['shots']) if 'stack' not in x and not str(x.get('clip', '')).startswith(('gift-', 'site-', 'book'))]
        old['frames'] = [real[0]] + [real[1 + round(i * (len(real) - 2) / 3)] for i in range(4)] if len(real) > 4 else list(range(5))
    return dict(old, **dict(k, title=title))

EXAMPLES = {
    'sin-basket': dict(
        title='This basket was built to leave work fast.', format=12, model=SNAKE,
        points=['It hangs 100 metres up,|next to a Moon rocket.', '400 metres of wire.|Roller coaster brakes.', 'Five people.|No goodbye email.'],
        gives='how the crew and the pad team get away from a Moon rocket in a hurry',
        frames=[0, 2, 4, 6, 7],                    # the shots of the plan, from 0, that become the five pictures: cover, three points, last
        cta=dict(title='Who leaves at five sharp?', line='Send this to them.'),
        body='The escape baskets at launch pad 39B in Florida, beside the rocket that goes to the Moon. Four of them, up to five people each.\n\n'
             'Something wrong? Jump in, slide down about 400 metres of wire, brake with magnets like a roller coaster. An armoured truck waits at the bottom.\n\n'
             'Best way home ever?',
        tags='#space #nasa #artemis #work #engineering', sources=['NASA'],
        footage=['NASA: KSC-20240220-MH-FMX01_0001-Emergency_Egress_Basket_Installation-M1746 (seconds 31 to 34, 53 to 57)',
                 'NASA: KSC-20240712-VP-MWC01-001-ARTEMIS-360-BASKET-REFRAME-M7145 (seconds 0 to 4, 7 to 10, 11 to 14, 17 to 19, 36 to 40)'],
        credits=[dict(by='NASA, emergency egress baskets at launch pad 39B, Kennedy Space Center, 20 February and 12 July 2024', license='NASA media, public domain')]),
    'sp-lastone': dict(                            # Mixkit clips: footage and credits are filled in by themselves
        title='“Last one!” It was not the last one.', model=SALAD,
        points=['“And 5 more!”|In what language?', '“Now smile!”|Nobody smiled.', 'Tomorrow: stairs.|Sideways.'],
        gives='a laugh to send to the trainer who says “last one” and then asks for five more', frames=[0, 2, 5, 6, 7],
        cta=dict(title="Who can't count?", line='Send this to your trainer.'),
        body='Every trainer knows how to count. They just choose not to.\n\nYou said never again. You were back on Thursday. That is how you know they are good.\n\n'
             'How many “last ones” does yours give you?',
        tags='#gym #personaltrainer #workout #friends #socialperks'),
    'gms-forlife3': gms(
        'How to spot a friend for life, part three', 'She sings the wrong words. Loudly.', 'Got one? Send her this.',
        'She orders nothing, then eats yours. She tells you before the photo, not after. On our hoodie: You Are Not Alone.',
        'Which one is yours: one, two or three?', 'Got one? Send her this. And let her sing.',
        '#FriendForLife #BestFriends #Singapore #Australia', 'you-are-not-alone-4', format=14),
}


# ---------------------------------------------------------------- the three films of every day (EVERY_DAY.md): sp_film, sin_film, gms_film of plan.py

MARZ = ('@gatewaytomarz on Instagram, the page the owner showed on 30 December 2026 (14.2, 4.4 and 3.1 million views): the real thing filmed very close, filling the picture, '
        'few words. The way of telling only: every picture is free to use and named below')
MADE = 'Our own page at work, filmed on our site'


def pictures(photos):
    """{'the name it has in clips/': 'what it shows'} becomes the lines of the notes, the rights and the words of the caption. The number of each photograph is
    the one photos.py wrote down when it fetched it (photos.txt in the workspace), so nobody copies a number by hand."""
    import os
    known = dict(line.split(None, 1) for line in (Path(os.environ.get('FILM', '/tmp/film')) / 'photos.txt').read_text().splitlines() if line.strip())
    lines, by = [], []
    for name, what in photos.items():
        number = known.get(name, '').strip()
        if not number:
            raise SystemExit(f'{name}: photos.txt does not know its number. Fetch it with photos.py get, or nasa')
        who = 'NASA' if number.startswith('nasa:') else 'iNaturalist' if number.startswith('inat:') else 'Pexels' if number.startswith('pexels:') else 'Unsplash'
        lines.append({'NASA': f'NASA photo {number[5:]} ({what})', 'iNaturalist': f'iNaturalist photo {number[5:]} ({what}), given to everybody by its author (CC0)',
                      'Pexels': f'Pexels photo {number[7:]} ({what}), Pexels License', 'Unsplash': f'Unsplash, photo {number} ({what}), Unsplash License'}[who])
        if who not in by:
            by.append(who)
    free = {'NASA': 'NASA media, public domain; no endorsement', 'iNaturalist': 'CC0 1.0, public domain dedication', 'Unsplash': 'Unsplash License, free for commercial use',
            'Pexels': 'Pexels License, free for commercial use'}
    rights = [dict(by=f'{who}, {next(iter(photos.values()))}', license=free[who]) for who in by]
    return lines, rights, f"Photos: {', '.join(by)}."


def sp_post(title, points, gives, body, tags, sources, facts, photos, frames=(0, 1, 2, 3, 4), more=()):
    """SocialPerks. title: at most nine words. points: three, at most ten words each. gives: what whoever watches takes away (a note of ours, not published).
    body: two or three short sentences, then an empty line and the sentence that ties them to what we sell (refused without it), 33 words at most in all. tags: four, ours is added. sources: names, the first is written in the caption. facts: 'site: what it says'.
    photos: {'name in clips/': 'what it shows'}. frames: the five pictures of the plan, counted from 0, that become the slides. more: other footage, as a line."""
    if len([x for x in body.split('\n\n') if x.strip()]) < 2:
        raise SystemExit(f'{title}: the caption jumps from the story to "Own a bar?". Body = the story, an empty line, then one short sentence that ties it to what we sell '
                         '("Quiet is something to offer to the right people."), as the fifth line of the film does (AUTOMATION_RULES.md, 0k)')
    lines, rights, words = pictures(photos)
    p = story(title, list(points), gives, list(frames), f'{body}\n\n{GO}' + (f'\n\n{words}' if 'NASA' in words else ''), tags, list(sources), list(facts))
    return dict(p, model=MARZ, footage=[*more, *lines, MADE], credits=rights)


def sin_post(title, points, gives, ask, body, tags, sources, facts, photos, frames=(0, 1, 2, 3, 4), more=()):
    """Sowld. ask: ('a question to who is watching', 'three words more'). tags: five. The rest as sp_post, without our page: this account sells nothing."""
    lines, rights, words = pictures(photos)
    return dict(title=title, format=12, model=MARZ, points=list(points), gives=gives, frames=list(frames), cta=dict(title=ask[0], line=ask[1]),
                body=f'{body}\n\n{words} Source: {sources[0]}.', tags=tags, sources=list(sources), facts=list(facts), footage=[*more, *lines], credits=rights)


WON = 'Sowld Reel "This hole was built to switch off gravity." (26 December 2026, almost 30,000 views in a day as the owner read them: performance/VIEWS.md)'


def nasa_post(title, points, gives, ask, body, tags, sources, facts, films, photos=None, frames=(0, 1, 2, 3, 4)):
    """Sowld, a film of real NASA footage (with photographs too, if there are some). films: ['NASA TV, "Real Martians Moment: LDSD", 2015', ...], each one is credited.
    body: 52 words at most, the kit adds the question and "Pictures and source: NASA." and the whole caption stays under 70. sources[0] is the one that is written."""
    lines, rights = (pictures(photos)[:2] if photos else ([], []))
    return dict(title=title, format=12, model=WON, points=list(points), gives=gives, frames=list(frames), cta=dict(title=ask[0], line=ask[1]), body=f'{body}\n\nPictures and source: {sources[0]}.',
                tags=tags, sources=list(sources), facts=list(facts), footage=[*films, *lines], credits=[*(dict(by=f, license='NASA media, public domain; no endorsement') for f in films), *rights])


# Who looks for such a thing (owner, 31 December 2026: captions and hashtags for the people who buy)
BUYS = {'You are not alone.': '#BestFriendGift', 'Imperfection is natural.': '#OversizedHoodie', 'Everything will be okay.': '#GiftForHer', 'Be kind.': '#GiftForFriends',
        'Do what makes you happy.': '#GiftForHer', 'Enjoy the little things.': '#GiftIdeas', 'Peace starts with us.': '#GiftIdeas'}


def buy(message, page):
    """The line that sells: the message of the hoodie and where it is. On Facebook the publisher adds the link of that very hoodie, which can be touched (publishers/gms/shop_links)."""
    return f"{message.rstrip('.').title()}, the {'sweatshirt' if 'sweatshirt' in page else 'hoodie'}: {SHOP} (link in bio)"


def gms_post(title, hook, told, ask, close, tags, hoodie, sources, facts, photos, more=()):
    """Good Message Studio. title, hook: at most nine words. told: 15 to 18 words, no more. ask: a question. close: no longer written (the offer of the shop takes its place). tags: three, the
    brand's own is added: one of the story, one of who buys (#GiftForHer, #BestFriendGift, #GiftIdeas), one of a country we ship to. hoodie: the key given to gms_film; its message is written by itself. The whole caption stays under 70 words."""
    book = json.loads((Path(__file__).resolve().parent / 'ours' / 'hoodies' / 'hoodies.json').read_text())
    message, page = book[hoodie]['message'], book[hoodie]['page']
    lines, rights, words = pictures(photos)
    p = gms(title, hook, message, '', ask, TWO, tags, hoodie, model=MARZ, footage=[*more, *lines], credits=rights, sources=list(sources), facts=list(facts))
    return dict(p, body=f'{told}\n\n{buy(message, page)}\n\n' + (f'{words} ' if 'NASA' in words else '') + f'Source: {sources[0]}.')
