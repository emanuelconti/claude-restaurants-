#!/usr/bin/env python3
"""SocialPerks and Sowld, 30 December 2026: Reels (clipreel.py) and posts (europe_photo_item.py). Nothing is drawn here.

    python3 day2026-12-30.py <folder>          <name>.json for clipreel, <name>.post.json for the post
    python3 day2026-12-30.py <folder> frames   also cuts the still frames out of the clips in $CLIPS
"""
import json
import os
import subprocess
import sys
from pathlib import Path

D = '2026-12-30'
S = f'editorial/sources/{D}/'
ROOT = Path(__file__).resolve().parents[2] if 'days' in __file__ else Path('.')
NASA = 'https://images-assets.nasa.gov/image/{0}/{0}~orig.jpg'
KSC = NASA.replace('.jpg', '.JPG')  # older Kennedy photos
LIGHT = {}
AL, EL, AN, AV = 'es-ES-AlvaroNeural', 'es-ES-ElviraNeural', 'en-US-AndrewMultilingualNeural', 'en-US-AvaMultilingualNeural'
FRAMES = {}  # file name -> (clip, second)


def fr(name, *shots):
    out = []
    for k, (clip, t, *crop) in enumerate(shots, 1):
        FRAMES[f'{name}-{k}.jpg'] = (clip, t)
        out.append(f'{S}{name}-{k}.jpg' + (f'#crop={crop[0]}' if crop else ''))
    return out


def shot(at, clip, t, x=0.5, y=0.5, z=1.0, speed=1):
    return dict(at=at, clip=clip, speed=speed, path=[[0, x, y, z], [4, x, y, z + 0.05]], **{'from': t})


def line(text, *caps, pause=0.3, **k):
    return dict(text=text, pause=pause, **(dict(caps=list(caps)) if caps else dict(show=False)), **k)


def mix(*n):
    return [dict(by='Mixkit clips ' + ', '.join(map(str, n)), license='Mixkit Stock Video Free License')]


def nasa(who, *n):
    return [dict(by=f'{who}: ' + ', '.join(n), license='NASA media, public domain')]


UN = 'https://images.unsplash.com/photo-{}?w=1600&q=85'
UNS = [dict(by='Unsplash', license='Unsplash licence')]


def un(*ids):
    return [UN.format(i) for i in ids]


def post(brand, slot, fmt, layout, title, points, photos, cta, line, body, tags, credits, **k):
    if 'voice' in k:
        k['footage'] = [c['by'] for c in credits]
    return dict(brand=brand, date=D, slot=slot, format=fmt, layout=layout, title=title, points=points, photos=photos,
                cta=dict(title=cta, line=line), body=body, tags=tags, credits=credits, **k)


def reel(brand, title, hook, voice, shots, say, end, seed, **k):
    return dict(brand=brand, title=title, voice=voice, rate=k.pop('rate', '+5%'), hold=1.1, caps_y=0.7,
                hook=dict(text=hook, to='say:2-0.03', y=0.1, size=96), shots=shots, say=say,
                texts=[dict(text=end, at=f'say:{len(say)}', to=99, y=0.7, size=88)],
                music=dict(brand=brand, seed=seed, gain=0.35), **k)


PX = 'https://images.pexels.com/photos/{0}/pexels-photo-{0}.jpeg?auto=compress&w=1600'

REELS = {
    'ahora': reel('sp', 'In Spain, “now” never means now.', 'In Spain, “now”|never means now.', AV, [
        shot(0, 'm43251.mp4', 5.0, 0.5), shot('say:2-0.03', 'm43246.mp4', 5.0, 0.42), shot('say:3-0.03', 'm43259.mp4', 1.6, 0.2),
        shot('say:4-0.03', 'm43253.mp4', 5.0, 0.68), shot('say:5-0.03', 'm43251.mp4', 7.2, 0.44), shot('say:6-0.03', 'm43245.mp4', 0.3, 0.5)],
        [line('In Spain, now never means now.'),
         line('Ahora means: in a while.', '“Ahora”:', 'in a while.', pause=0.4),
         line('Ahora mismo: ten minutes.', '“Ahora mismo”:', 'ten minutes.', pause=0.4),
         line("Ahora voy: I haven't moved.", '“Ahora voy”:', "I haven't moved.", pause=0.4),
         line('And luego? Never.', 'And “luego”?', 'Never.', style='accent', pause=0.5),
         line('Send this to whoever is coming now.')], 'Send this to whoever|is coming “now”.', 121, grade='clean'),
    'todo': reel('sp', '“Tell me everything.” Cancel your afternoon.', '“Tell me|everything.”', AN, [
        shot(0, 'm12121.mp4', 2.0, 0.42), shot('say:2-0.03', 'm12122.mp4', 0.2, 0.6), shot('say:3-0.03', 'm12128.mp4', 0.5, 0.62),
        shot('say:4-0.03', 'm12120.mp4', 3.0, 0.5), shot('say:5-0.03', 'm12129.mp4', 0.0, 0.14), shot('say:6-0.03', 'm12127.mp4', 2.4, 0.4),
        shot('say:7-0.03', 'm12124.mp4', 5.5, 0.52)],
        [line('Tell me everything.', voice=AV, pause=0.4),
         line('Cancel your afternoon.', 'Cancel|your afternoon.', style='accent'),
         line('First, the short version. Forty minutes.', 'First, the short version.', 'Forty minutes.'),
         line('Then the names. All of them.', 'Then the names.', 'All of them.', pause=0.4),
         line('And the ending? Nothing happened.', 'And the ending?', '“Nothing happened.”', pause=0.5),
         line('Worth every minute.', 'Worth|every minute.'),
         line('Who gets your long version?')], 'Who gets your|long version?', 123, grade='clean'),
    'postre': reel('sp', '“Let\'s share a dessert.” It\'s a trap.', '“Let\'s share|a dessert.”', AV, [
        shot(0, 'm41235.mp4', 2.0, 0.5), shot('say:2-0.03', 'm41230.mp4', 0.3, 0.7), shot('say:3-0.03', 'm41224.mp4', 1.5, 0.55),
        shot('say:4-0.03', 'm41234.mp4', 4.6, 0.45), shot('say:5-0.03', 'm41230.mp4', 5.3, 0.0), shot('say:6-0.03', 'm41233.mp4', 1.0, 0.36),
        shot('say:7-0.03', 'm41236.mp4', 7.0, 0.5)],
        [line("Let's share a dessert.", pause=0.35),
         line("It's a trap.", "It's a trap.", style='accent', voice=AN),
         line('One cake. Two forks. No rules.', 'One cake. Two forks.', 'No rules.', voice=AN),
         line("I'm full, she says.", '“I\'m full,”|she says.', voice=AN, pause=0.4),
         line('She is not full.', 'She is|not full.', voice=AN, pause=0.45),
         line("Look at your phone once. It's gone.", 'Look at your|phone once.', "It's gone.", voice=AN, pause=0.45),
         line('Send this to your dessert thief.', voice=AN)], 'Send this to your|dessert thief.', 125),
    'selfie': reel('sin', 'Nobody was there to take this photo.', 'Nobody was there|to take this photo.', AN, [
        shot(0, 'selfie.mp4', 125.0, 0.72), shot('say:2-0.03', 'selfie.mp4', 50.5, 0.62), shot('say:3-0.03', 'selfie.mp4', 54.6, 0.6),
        shot('say:4-0.03', 'selfie.mp4', 36.2, 0.47), shot('say:5-0.03', 'selfie.mp4', 60.0, 0.4, 0.3, 1.5), shot('say:6-0.03', 'selfie.mp4', 125.5, 0.72, 0.1, 1.15)],
        [line('Nobody was there to take this photo.'),
         line('The robot did. With its arm.', 'The robot did.', 'With its arm.'),
         line('One click? No. Sixty two photos.', 'One click? No.', '62 photos.', pause=0.4),
         line('Glued into one, back on Earth.', 'Glued into one,|back on Earth.', pause=0.4),
         line('And look who photobombed. A helicopter.', 'And look who|photobombed.', 'A helicopter.', style='accent', pause=0.45),
         line('How many do you take before you post?')], 'How many do you take|before you post?', 127),
    'ayer': reel('sin', '“It worked yesterday.” Nobody touched it.', '“It worked|yesterday.”', AN, [
        shot(0, 'm29987.mp4', 2.0, 0.62), shot('say:2-0.03', 'm29994.mp4', 5.2, 0.2), shot('say:3-0.03', 'm29994.mp4', 11.2, 0.3),
        shot('say:4-0.03', 'm2381.mp4', 8.0, 0.5), shot('say:5-0.03', 'm29981.mp4', 1.5, 0.12), shot('say:6-0.03', 'm29988.mp4', 0.5, 0.6),
        shot('say:7-0.03', 'm29983.mp4', 6.0, 0.6)],
        [line('It worked yesterday.', pause=0.4),
         line('Nobody touched it.', 'Nobody|touched it.', style='accent', voice=AV, pause=0.4),
         line('Okay. Somebody touched one thing.', 'Okay.', 'Somebody touched|one thing.', voice=AV, pause=0.4),
         line('Which thing?', 'Which thing?', pause=0.4),
         line('Nobody remembers.', 'Nobody|remembers.', voice=AV, pause=0.5),
         line('Three hours later: it was unplugged.', 'Three hours later:', 'it was unplugged.', pause=0.5),
         line('Send this to whoever touched it.')], 'Send this to whoever|touched it.', 129, grade='clean'),
}


REELS['ahora']['hook'].update(y=0.72)
REELS['ayer']['hook'].update(y=0.72)
REELS['postre']['hook'].update(y=0.04, size=88)


def px(*ids):
    return [PX.format(str(i).split('#')[0]) + ('#' + i.split('#')[1] if '#' in str(i) else '') for i in ids]


def pxc(*ids):
    return [dict(by='Pexels, photos ' + ', '.join(str(i).split('#')[0] for i in ids), license='Pexels licence')]


HIELO = (8879619, 4667189, 7254237, 9174340, 11931271)
ROJO = (18325680, 6139354, '14754671#crop=0.2,0.35,0.7,1', 17310593, 20375484)
CHURROS = (14627085, 372886, 10061393, 36361401)
SKI = (8430872, 30309577, 8453810, 14756298)
SOLO = (5483233, 5483245, 34578079, 5483236)

POSTS = {
    'ahora': post('sp', 1, 7, 'native', REELS['ahora']['title'],
                  ['“Ahora”:|in a while.', '“Ahora mismo”:|ten minutes.', "“Ahora voy”:|I haven't moved."],
                  fr('ahora', ('m43251', 6, '0.38,0,0.88,1'), ('m43246', 6, '0.17,0,0.67,1'), ('m43259', 2, '0,0,0.5,1'), ('m43253', 6, '0.43,0,0.93,1'), ('m43245', 1, '0.25,0,0.75,1')),
                  'Send this to whoever is coming “now”.', 'They are not coming.',
                  'Four words, one language, zero punctuality. The waiter says "ahora te lo traigo" and you both know there is time for another olive.\n\nNobody is lying. It is a feeling, not a time.\n\nWhich one does your best friend use?',
                  '#spain #spanish #learnspanish #barcelona #socialperks', mix(43251, 43246, 43259, 43253, 43245), text_y=0.72, box='white', voice=AV),
    'hielo': post('sp', 2, 6, 'native', 'Mándaselo a quien mañana trae el hielo.',
                  ['Catorce botellas.|Cero hielo.', '«Yo creía|que lo traías tú.»', '23:10. Alguien corre|a la gasolinera.'],
                  px(*HIELO), 'Hoy. No mañana.', 'Dos bolsas. Mejor tres.',
                  'Pasa cada Nochevieja: hay uvas, hay gorritos, hay cuatro postres. Y a las once alguien abre el congelador y se hace el silencio.\n\nEtiqueta a quien le toca este año. Con cariño y con testigos.',
                  '#nochevieja #amigos #findeaño #humor #socialperks', pxc(*HIELO), lang='es', text_y=0.1, box='black'),
    'todo': post('sp', 3, 12, 'native', REELS['todo']['title'],
                 ['The short version.|Forty minutes.', 'Then the names.|All of them.', '“And then...|nothing happened.”'],
                 fr('todo', ('m12121', 2.5, '0.15,0,0.65,1'), ('m12122', 0.5, '0.35,0,0.85,1'), ('m12128', 1, '0.35,0,0.85,1'), ('m12129', 0.3, '0.15,0,0.65,1'), ('m12124', 6, '0.25,0,0.75,1')),
                 'Who gets your long version?', 'Send it. Clear their diary.',
                 'You said "quick coffee" at five. It is ten past nine, the chairs are on the tables and she has just remembered the most important part.\n\nEverybody has one person who gets the version with the voices.\n\nWho is yours?',
                 '#friends #friendship #storytime #bestfriend #socialperks', mix(12121, 12122, 12128, 12120, 12129, 12127, 12124), text_y=0.72, box='white', voice=AN),
    'rojo': post('sp', 4, 12, 'punch', 'Spain wears red underwear tomorrow night.',
                 ["It's for luck in the new year.", 'The rule: somebody has to give it to you.', 'Nobody checks. Everybody asks.'],
                 px(*ROJO), 'Are you wearing red?', 'Yes, no, or "none of your business".',
                 'On the 30th, every market stall and corner shop has a red corner. Grandmothers buy for the whole family, in bulk, without asking for sizes.\n\nRed socks count. Probably. Ask three Spaniards, get four answers.\n\nWhat is the strangest New Year habit in your country?',
                 '#spain #newyearseve #traditions #barcelona #socialperks', pxc(*ROJO), accent=['red']),
    'postre': post('sp', 5, 3, 'native', REELS['postre']['title'],
                   ['One cake. Two forks.|No rules.', '“I\'m full,”|she says.', "Look at your phone.|It's gone."],
                   fr('postre', ('m41235', 2.5), ('m41224', 2, '0.3,0,0.8,1'), ('m41234', 5, '0.2,0,0.7,1'), ('m41233', 2.5, '0.35,0,0.85,1'), ('m41236', 7.5)),
                   'Send this to your dessert thief.', 'They know who they are.',
                   'The menu closes. "I don\'t want anything, but if you order something..."\n\nThat is not a no. That is a warning.\n\nOrder two spoons and guard the corner with the caramel. Which dessert would you never share?',
                   '#dessert #foodie #friends #cake #socialperks', mix(41235, 41230, 41224, 41234, 41233, 41236), text_y=0.74, box='white', voice=AV),
    'churros': post('sp', 6, 9, 'native', 'Nochevieja: ¿churros a las seis o cama?',
                    ['Churros: tacones en la mano,|chocolate en la camisa.', 'Cama: a las dos|y sin dar explicaciones.'],
                    px(*CHURROS), 'Churros o cama. No hay más.', 'Vota abajo.',
                    'El 1 de enero, a las seis y media, en la churrería hay dos tipos de gente: los que no se han acostado y el señor que ha bajado a por el periódico.\n\n¿Con quién te vas a encontrar tú?',
                    '#nochevieja #churros #añonuevo #chocolate #socialperks', pxc(*CHURROS), lang='es', text_y=0.68, box='black'),
    # Sowld
    'selfie': post('sin', 1, 12, 'native', REELS['selfie']['title'],
                   ['The robot did.|With its arm.', '62 photos,|glued into one.', 'And a helicopter|photobombed.'],
                   fr('selfie', ('selfie', 126, '0.55,0,1,1'), ('selfie', 51, '0.37,0,0.87,1'), ('selfie', 38.5, '0.22,0,0.72,1'), ('selfie', 60, '0.15,0,0.6,1'), ('selfie', 95, '0.2,0,0.7,1')),
                   'How many do you take before you post?', 'Honest number.',
                   "Perseverance took it on 6 April 2021, with a camera on the end of its arm. The little one behind is Ingenuity, the Mars helicopter.\n\nIt isn't vanity: engineers use these pictures to look for wear on the rover.\n\nSo that's our excuse from now on.",
                   '#mars #nasa #robotics #selfie #engineering', nasa('NASA/JPL-Caltech/MSSS', 'JPL-20210625-M2020f-0001-Taking a Selfie on Mars UHD'),
                   sources=['NASA/JPL'], text_y=0.08, box='white', voice=AN),
    'ski': post('sin', 2, 2, 'native', "Founders: don't email investors today.",
                ["They're on a ski lift.|Phone in a glove.", 'Write it today.|Send it on the 11th.'],
                px(*SKI), 'Who was about to press send?', 'Save it as a draft.',
                "It's the 30th. Your best update of the year would land between a hotel bill and a family photo.\n\nWrite it now, while the year is fresh: what you built, what broke, what you need. Then Monday 11 January, in the morning.\n\nGeneral advice. Some investors do read on ski lifts.",
                '#startups #founders #fundraising #robotics #europe', pxc(*SKI), box='white', text_y=0.1),
    'penny': post('sin', 3, 12, 'punch', "There's a 1909 penny on Mars.",
                  ['This robot took it there.', 'It shows how small things are.', 'Shiny when it left Earth. Not now.'],
                  [NASA.format('PIA17365') + '#crop=0.02,0,0.98,1', NASA.format('PIA23240'), NASA.format('PIA15284') + '#crop=0.25,0.4,0.75,0.82', NASA.format('PIA15285'), NASA.format('PIA16131') + '#crop=0.3,0.35,0.75,0.88'],
                  'Heads or tails?', 'Nobody there to flip it.',
                  "It rides on Curiosity, next to the colour chart its camera uses. Geologists put a coin beside a rock so you can see the size. Somebody at NASA did the same, 200 million kilometres away or so.\n\nThe dust on it is Martian.\n\nWhat would you have sent instead?",
                  '#mars #curiosity #nasa #robotics #coin', nasa('NASA/JPL-Caltech/MSSS', 'PIA17365', 'PIA23240', 'PIA15284', 'PIA15285', 'PIA16131'),
                  sources=['NASA/JPL, Curiosity'], accent=['1909', 'penny']),
    'ayer': post('sin', 4, 11, 'native', REELS['ayer']['title'],
                 ['Okay. Somebody touched|one thing.', 'Which thing?|Nobody remembers.', 'Three hours later:|it was unplugged.'],
                 fr('ayer', ('m29987', 2.5, '0.4,0,0.9,1'), ('m29994', 11.5, '0.05,0,0.55,1'), ('m29981', 2, '0,0,0.45,1'), ('m29988', 1, '0.35,0,0.85,1'), ('m29983', 7, '0.35,0,0.85,1')),
                 'Send this to whoever touched it.', 'They know.',
                 'Every lab has the same ghost. It comes at night, moves one cable, and leaves the coffee cup.\n\nThe demo is at ten. It is 9:52.\n\nWhat was the silliest reason your robot stopped working?',
                 '#engineering #robotics #hardware #debugging #startup', mix(29987, 29994, 2381, 29981, 29988, 29983), text_y=0.74, box='black', voice=AN),
    'solo': post('sin', 5, 4, 'native', "POV: only you're in the office on 30 December.",
                 ['The heating is off.|Your jacket is on.', 'Everybody else|is still here.'],
                 px(*SOLO), 'Who else is in today?', 'Say hi below.',
                 'No meetings, no messages, nobody asking "quick question?". By eleven you have fixed the thing that ate all of November.\n\nThen you go to show somebody, and there is only the plant.\n\nWhat are you finishing before midnight tomorrow?',
                 '#founders #startuplife #robotics #engineering #office', pxc(*SOLO), box='white', text_y=0.7),
    'neck': post('sin', 6, 12, 'punch', "This robot has one rule: don't touch its neck.",
                 ["It's written on its back.", 'It lived on the space station.', "Now it's in a museum. Rule still applies."],
                 [NASA.format('NHQ202410240003') + '#crop=0.3,0,1,1', NASA.format('NHQ202410240005') + '#crop=0.3,0.1,0.9,1', NASA.format('iss026e034307'), NASA.format('NHQ202410240010') + '#crop=0.25,0,0.85,1', NASA.format('NHQ202410240001') + '#crop=0.4,0,1,1'],
                 'Would you touch it?', 'Be honest.',
                 'Robonaut 2 went up on the space shuttle Discovery in 2011. Now the two of them share a hangar at the Smithsonian, near Washington. It points at the shuttle all day.\n\nSomebody, at some point, touched the neck. Labels like that always have a story.\n\nWhat label would your robot need?',
                 '#robotics #nasa #space #museum #robot', nasa('NASA/Keegan Barber', 'NHQ202410240001', '3', '5', '10') + nasa('NASA', 'iss026e034307'),
                 sources=['NASA, October 2024'], accent=['neck']),
}

if __name__ == '__main__':
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for name, spec in REELS.items():
        (out / f'{name}.json').write_text(json.dumps(spec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for name, spec in POSTS.items():
        (out / f'{name}.post.json').write_text(json.dumps(spec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    if 'frames' in sys.argv:
        (ROOT / S).mkdir(parents=True, exist_ok=True)
        for f, (clip, t) in FRAMES.items():
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', f"{os.environ['CLIPS']}/{clip}.mp4", '-frames:v', '1', '-vf', LIGHT.get(clip, 'null'),
                            '-q:v', '3', str(ROOT / S / f)], check=True)
