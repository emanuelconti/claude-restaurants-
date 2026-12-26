"""Three Reels of 31 December 2026 to 2 January 2027, one for each account, on the models people watched. Copy the shape,
never the subject or the clips. Run it with "film.py plans examples.py"; the NASA cuts it needs:

    film.py cut egC="KSC-20240220-MH-FMX01_0001-Emergency_Egress_Basket_Installation-M1746@8-60" \\
                egD="KSC-20240712-VP-MWC01-001-ARTEMIS-360-BASKET-REFRAME-M7145@0-42"
"""
from plan import ANDREW, AVA, L, S, V, reel

if __name__ == '__main__':
    # Sowld, after "This snake was built to look for alien life." (1,550 views): "This X was built to ...", the thing itself close and
    # moving in frame 1, a new turn at every sentence, a joke at the end that names somebody to send it to.
    reel('sin-basket', 'sin', 'This basket was built to leave work fast.', 'This basket|was built|to leave work fast.', [
        L('This basket was built to leave work fast.', at=.15, pause=.2, show=False),
        L('It hangs next to a Moon rocket. A hundred metres up.', ['It hangs next to|a Moon rocket.', '100 metres up.'], pause=.2),
        L('Something wrong? Five people jump in.', ['Something wrong?', '5 people jump in.'], pause=.25),
        L('Four hundred metres of wire.', ['400 metres of wire.'], pause=.2),
        L('Roller coaster brakes.', ['Roller coaster brakes.'], pause=.25),
        L('No goodbye email.', ['No goodbye email.'], pause=.35),
        L('Send this to whoever leaves at five sharp.', ['Send this to whoever|leaves at 5 sharp.'], pause=.6)], [
        V(0, 'egC', 24.1, .61, .5, 1.0, 1.08, dur=2.7),
        V('say:2-0.05', 'egD', 1.5, .60, .5, 1.0, 1.0, dur=1.7), V('say:2+1.65', 'egD', .5, .55, .5, 1.0, 1.08, dur=1.5, speed=.6),
        V('say:3-0.05', 'egD', 7.0, .52, .5, 1.0, 1.06, dur=2.2),
        V('say:4-0.05', 'egD', 11.4, .5, .5, 1.0, 1.0, dur=1.7, speed=1.5),
        V('say:5-0.05', 'egD', 17.0, .5, .5, 1.0, 1.05, dur=1.6),
        V('say:6-0.05', 'egC', 46.0, .5, .5, 1.0, 1.0, dur=1.7, speed=2),
        V('say:7-0.05', 'egD', 36.6, .55, .5, 1.0, 1.05, dur=3.0)],
        voice=ANDREW, rate='+4%', hook_y=.13, size=106, seed=98)

    # SocialPerks, after "I only had a salad." (977 views): a sentence everybody has heard, then what really happened, in lines of
    # two to five words; faces and hands close; the end sends it to the person it is about.
    reel('sp-lastone', 'sp', '“Last one!” It was not the last one.', '“Last one!”', [
        L('Last one!', at=.15, pause=.3, show=False),
        L('It was not the last one.', ['It was not|the last one.'], pause=.25),
        L('And five more!', ['“And 5 more!”'], pause=.2),
        L('Five? In what language?', ['5? In what language?'], pause=.25),
        L('Now smile!', ['“Now smile!”'], pause=.15),
        L('Nobody smiled.', ['Nobody smiled.'], pause=.3),
        L('Tomorrow: stairs. Sideways.', ['Tomorrow: stairs.', 'Sideways.'], pause=.3),
        L("And on Thursday, you're back.", ["And on Thursday,|you're back."], pause=.3),
        L("Send this to whoever can't count.", ["Send this to whoever|can't count."], pause=.6)], [
        S(0, 52109, 3.9, .44, .42, 1.0, 1.06, dur=1.3, grade='night'),
        S('say:2-0.05', 52105, 2.6, .58, .42, 1.0, 1.05, dur=1.7, grade='night'),
        S('say:3-0.05', 52099, 8.2, .59, .36, 1.15, 1.2, dur=1.2, grade='night'),
        S('say:4-0.05', 52107, 3.2, .56, .38, 1.2, 1.3, dur=1.8, grade='night'),
        S('say:5-0.05', 52083, 1.0, .52, .42, 1.1, 1.14, dur=1.1, grade='night'), S('say:6-0.05', 52083, 5.6, .52, .36, 1.5, 1.62, dur=1.4, grade='night'),
        S('say:7-0.05', 52110, 4.0, .57, .60, 1.35, 1.4, dur=2.6, grade='night'),
        S('say:8-0.05', 52087, 2.6, .50, .45, 1.0, 1.05, dur=1.8, grade='night'),
        S('say:9-0.05', 52116, .6, .54, .45, 1.1, 1.16, dur=2.5, grade='night')],
        voice=ANDREW, rate='+8%', hook_y=.68, size=124, seed=94)

    # Good Message Studio, after "How to spot a friend for life" (117 views on Instagram, 197 on YouTube): three small true scenes, close faces.
    reel('gms-forlife3', 'gms', 'How to spot a friend for life, part three', 'How to spot|a friend for life|(part 3)', [
        L('How to spot a friend for life. Part three.', at=.15, pause=.2, show=False),
        L('One. She sings the wrong words. Loudly.', ['1. She sings|the wrong words.', 'Loudly.'], pause=.25),
        L('Two. She orders nothing. Then eats yours.', ['2. She orders nothing.', 'Then eats yours.'], pause=.25),
        L('Three. She tells you before the photo. Not after.', ['3. She tells you|before the photo.', 'Not after.'], pause=.3),
        L('Got one? Send her this. And let her sing.', ['Got one?', 'Send her this.', 'And let her sing.'], pause=.6)], [
        S(0, 42311, .4, .50, .62, 1.15, 1.25, dur=1.5), S('say:1+1.45', 42311, 3.6, .55, .60, 1.2, 1.3, dur=1.3),
        S('say:2-0.05', 43277, .1, .55, .42, 1.0, 1.05, dur=1.2), S('say:2+1.1', 43277, .1, .82, .45, 1.05, 1.1, dur=1.1),
        S('say:2+2.15', 42320, 6.4, .5, .35, 1.1, 1.18, dur=1.4),
        S('say:3-0.05', 44009, 3.0, .46, .5, 1.0, 1.08, dur=1.5), S('say:3+1.6', 44013, 1.0, .76, .45, 1.0, 1.08, dur=1.4),
        S('say:4-0.05', 51252, .2, .5, .42, 1.0, 1.08, dur=1.7, grade='clean'), S('say:4+1.8', 51254, 1.2, .5, .35, 1.05, 1.12, dur=1.4, grade='clean'),
        S('say:5-0.05', 42311, 6.5, .45, .6, 1.15, 1.2, dur=1.6), S('say:5+1.6', 42311, 8.7, .50, .5, 1.0, 1.08, dur=1.8)],
        voice=AVA, rate='+12%', hook_y=.13, size=100, seed=69)
