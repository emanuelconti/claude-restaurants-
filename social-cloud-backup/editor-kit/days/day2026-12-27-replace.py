#!/usr/bin/env python3
"""SocialPerks 25 December slot 2 and 27 December slots 2 to 8, Sowld 25 December slots 3 and 6 and 27 December slots 2 to 6:
one-line posts replaced by lists that give something (owner, 24 December). Writes the specs for europe_photo_item.py;
nothing is drawn here.

    python3 day2026-12-27-replace.py <folder>
"""
import json
import sys
from pathlib import Path

PX = lambda n, crop='': f'https://images.pexels.com/photos/{n}/pexels-photo-{n}.jpeg?auto=compress&w=1600' + (f'#crop={crop}' if crop else '')
NA = lambda n, size='large', crop='': f'https://images-assets.nasa.gov/image/{n}/{n}~{size}.jpg' + (f'#crop={crop}' if crop else '')
PEX = [dict(by='Pexels', license='Pexels licence')]
NAS = [dict(by='NASA', license='NASA media, public domain')]
SALAD = '“I only had a salad.” Every group has one: best SocialPerks post in OPTIMISATION.md on 24 December (12 likes); same table, same argument'
SIGNS = '3 signs you found a real Barcelona bar: best SocialPerks carousel on Instagram in OPTIMISATION.md (1 like, a tiny sample)'
ASK = 'Ask one customer for honest feedback: best Sowld carousel on Instagram in OPTIMISATION.md (1 like, a tiny sample); numbered list of 24 December'


def post(brand, day, slot, fmt, box, title, points, photos, cta, line, body, tags, credits, gives, model, **k):
    return dict(brand=brand, date=f'2026-12-{day}', slot=slot, format=fmt, layout='native', box=box, title=title, points=points,
                photos=photos, cta=dict(title=cta, line=line), body=body, tags=tags, credits=credits, gives=gives, model=model, **k)


POSTS = {
    'sp-25-2-forgot': post('sp', 25, 2, 15, 'bare', 'Forgot a present? 5 you can still send', [
        ['Dinner at their favourite place.', 'Many places sell it online. It lands on their phone.'],
        ['A ticket for a spring concert.', 'Send the screenshot. The waiting is half the present.'],
        ['A promise with a date.', '“Saturday the 9th, I cook.” Without a date, it is air.'],
        ['Your year in ten photos.', 'One album, one message. Grandparents cry with this one.'],
        ['A month of something.', 'Gym, films, coffee at the corner. Thirty days of you.']],
        [PX(3958809), PX(3171204), PX(39006350), PX(12673656, '0,0,1,0.833'), PX(7331674), PX(6205530), PX(3958807)],
        'Who did you forget?', 'Send it before dessert.',
        'It is Christmas, the shops are shut, and you have just remembered someone.\n\nAll five fit in a phone message. No wrapping, no queue.\n\nWhich one would you like to get?',
        '#christmas #giftideas #lastminute #barcelona #socialperks', PEX,
        'Can send a real present today, from the phone, with every shop closed.', SIGNS, lang='en', text_y=[0.05, 0.03, 0.03, 0.01, 0.72, 0.05, 0.05]),
    'sin-25-3-home': post('sin', 25, 3, 14, 'bare', "5 robots that won't be home for Christmas", [
        ['Voyager 2.', 'Left in 1977. Still the only robot that ever visited Neptune.'],
        ['Opportunity.', 'Planned for 90 days on Mars. It lasted almost 15 years.'],
        ['Cassini.', 'Thirteen years around Saturn. Then it dived in, to protect the moons.'],
        ['Ingenuity.', 'A helicopter planned for 5 flights on Mars. It made 72.'],
        ['Curiosity.', "On Mars since 2012. This week it broke Opportunity's record."]],
        [NA('PIA22928', 'orig'), NA('PIA01492'), NA('PIA18079'), NA('PIA21345', 'orig'), NA('PIA24547', 'orig'), NA('PIA19808', crop='0.4,0,0.882,1'), NA('PIA26716')],
        'Which one would you call?', 'Merry Christmas to all five.',
        'On 23 December Curiosity reached 5,112 Martian days of work, one more than Opportunity. No robot has worked longer on another world.\n\nThe first photo shows the tracks Opportunity left behind. The last one is an antenna in California that talks to robots this far away.',
        '#space #robots #nasa #mars #christmas', [dict(by='NASA/JPL-Caltech, Space Science Institute, Cornell, ASU, MSSS', license='NASA media')],
        'Can name five robots working or resting far from Earth, and what each one did.', ASK, lang='en',
        sources=['NASA/JPL', 'NASA, 23 December 2026: Curiosity becomes the longest-operating mission on the surface of Mars'], text_y=[0.04, 0.72, 0.72, 0.72, 0.72, 0.72, 0.05]),
    'sin-25-6-hard': post('sin', 25, 6, 15, 'white', '5 easy things robots find really hard', [
        ['Folding a towel.', 'Cloth changes shape every time you touch it.'],
        ['Picking up a glass.', 'Many cameras that measure distance see straight through it.'],
        ['Opening a door.', 'Push, pull or slide? You know at a glance.'],
        ['Walking over the edge of a carpet.', 'One centimetre. You never notice it. A robot can trip.'],
        ['Finding your keys.', 'You remember the room. A robot has to search it all.']],
        [PX(8294567, '0,0,1,0.833'), PX(8055695), PX(18723112), PX(8511036), PX(10488435), PX(16199096), PX(8566449)],
        'Which one would you teach first?', 'Write the number below.',
        "Chess is easy for a computer. A towel isn't.\n\nHans Moravec wrote it in 1988: a computer can play draughts like an adult, but the skills of a one-year-old are the hard part. Today we call it Moravec's paradox.\n\nWhat else do you do without thinking?",
        '#robotics #robots #ai #engineering #moravec', PEX,
        'Can explain why a robot that plays chess still cannot fold a towel, with five examples.', ASK, lang='en',
        sources=['Hans Moravec, Mind Children, 1988', 'Google Research, Learning to See Transparent Objects'], text_y=[0.02, 0.05, 0.05, 0.72, 0.05, 0.05, 0.04]),
}

if __name__ == '__main__':
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for name, spec in POSTS.items():
        (out / f'{name}.json').write_text(json.dumps(spec, indent=1, ensure_ascii=False), encoding='utf-8')
