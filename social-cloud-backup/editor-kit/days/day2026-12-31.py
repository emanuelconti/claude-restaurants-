#!/usr/bin/env python3
"""SocialPerks and Sowld, 31 December 2026: Reels (clipreel.py) and posts (europe_photo_item.py). Nothing is drawn here.

    python3 day2026-12-31.py <folder>          <name>.json for clipreel, <name>.post.json for the post
    python3 day2026-12-31.py <folder> frames   also cuts the still frames out of the clips in $CLIPS
"""
import json
import os
import subprocess
import sys
from pathlib import Path

D = '2026-12-31'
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


def still(at, photo, *path):
    return dict(at=at, photo=photo, path=[list(k) for k in path])


PX = 'https://images.pexels.com/photos/{0}/pexels-photo-{0}.jpeg?auto=compress&w=1600'

REELS = {
    'uvas': reel('sp', 'Tonight, Spain races to eat 12 grapes.', 'Tonight, Spain races|to eat 12 grapes.', AN, [
        shot(0, 'm4152.mp4', 7.3, 0.5), still('say:2-0.03', 'px39403262.jpg', (0, 0.3, 0.5, 1.0), (3.5, 0.24, 0.4, 1.5)), shot('say:3-0.03', 'm51531.mp4', 0.6, 0.7),
        shot('say:4-0.03', 'm51532.mp4', 1.4, 0.65), shot('say:5-0.03', 'm51540.mp4', 27.2, 0.85)],
        [line('Tonight, all of Spain races to eat twelve grapes.', pause=0.35),
         line('Midnight. Twelve bells. One grape for each one.', 'Midnight.', 'Twelve bells.', 'One grape|for each one.'),
         line('Finish them all, and you get a year of luck.', 'Finish them all,', 'and you get|a year of luck.', style='accent'),
         line('Laugh with your mouth full, and you lose.', 'Laugh with|your mouth full,', 'and you lose.', pause=0.4),
         line('Who in your group always loses?')], 'Who in your group|always loses?', 131),
    'nunca': reel('sp', 'The friend who takes photos is never in them.', 'The friend who takes photos|is never in them.', AN, [
        shot(0, 'm51538.mp4', 0.2, 0.84), shot('say:2-0.03', 'm51539.mp4', 7.6, 0.5, speed=0.7), shot('say:3-0.03', 'm51538.mp4', 3.2, 0.3),
        shot('say:3+1.9', 'm51540.mp4', 8.2, 0.5), shot('say:4-0.03', 'm51538.mp4', 2.3, 0.84)],
        [line('The friend who takes photos is never in them.', pause=0.4),
         line("They're the reason you remember that night.", "They're the reason|you remember", 'that night.', style='accent', y=0.08),
         line("Look at your last ten group photos. Who's missing?", 'Look at your last|ten group photos.', "Who's missing?", pause=0.45),
         line('Tag them. And tonight, take one of them.')], 'Tag them. Tonight,|take one of them.', 133),
    'hora': reel('sp', '“I\'ll only stay an hour.” It\'s 6am.', '“I\'ll only stay|an hour.”', AV, [
        shot(0, 'm42590.mp4', 2.4, 0.5), shot('say:2-0.03', 'm42589.mp4', 7.0, 0.5), shot('say:3-0.03', 'm46875.mp4', 8.4, 0.3),
        shot('say:4-0.03', 'm42591.mp4', 0.3, 0.5), shot('say:5-0.03', 'm4496.mp4', 11.5, 0.05), shot('say:6-0.03', 'm42591.mp4', 6.4, 0.5)],
        [line("I'll only stay an hour.", pause=0.4),
         line('Ten p.m. Coat still on.', '10 p.m.', 'Coat still on.', voice=AN, pause=0.4),
         line("Midnight. She knows the DJ's name.", 'Midnight.', "She knows|the DJ's name.", voice=AN, pause=0.4),
         line("Three a.m. She's teaching the dance.", '3 a.m.', "She's teaching|the dance.", voice=AN, pause=0.4),
         line('Six a.m. Good morning, Barcelona.', '6 a.m.', 'Good morning,|Barcelona.', voice=AN, style='accent', pause=0.45),
         line('Tag your one hour friend.', voice=AN)], 'Tag your|“one hour” friend.', 135),
    'voyager': reel('sin', 'Wish this robot happy new year. Wait two days.', 'Wish this robot happy|new year. Wait two days.', AN, [
        still(0, 'PIA21731.jpg', (0, 0.5, 0.45, 1.0), (3.6, 0.5, 0.42, 1.25)), still('say:2-0.03', 'PIA21747.jpg', (0, 0.5, 0.6, 1.3), (3.5, 0.5, 0.35, 1.05)), shot('say:3-0.03', 'voy.mp4', 3.0, 0.08),
        shot('say:4-0.03', 'voy.mp4', 9.0, 0.3), shot('say:5-0.03', 'voy.mp4', 15.2, 0.62), shot('say:6-0.03', 'voy.mp4', 29.2, 0.95)],
        [line('Wish this robot happy new year. Then wait two days.'),
         line('Voyager 1 left Earth in 1977.', 'Voyager 1', 'left Earth in 1977.'),
         line("Tonight it's one light-day away.", "Tonight it's|one light-day away.", style='accent', pause=0.4),
         line('Your message needs a day. The answer needs another.', 'Your message|needs a day.', 'The answer|needs another.', pause=0.4),
         line('And this is the team when it answers.', 'And this is the team|when it answers.', pause=0.5),
         line('What would you say to it?')], 'What would|you say to it?', 137),
    'test': reel('sin', '“One last test.” It\'s New Year\'s Eve.', '“One last|test.”', AN, [
        shot(0, 'm29985.mp4', 2.0, 0.8), shot('say:2-0.03', 'm29984.mp4', 8.0, 0.12), shot('say:3-0.03', 'm29985.mp4', 9.5, 0.35),
        shot('say:4-0.03', 'm51531.mp4', 5.0, 0.4), shot('say:5-0.03', 'm29995.mp4', 1.0, 0.75), shot('say:6-0.03', 'm4244.mp4', 9.6, 0.5),
        shot('say:7-0.03', 'm29993.mp4', 8.0, 0.25)],
        [line('One last test.', pause=0.4),
         line("It's eight p.m. on New Year's Eve.", '8 p.m.', "New Year's Eve.", voice=AV, pause=0.4),
         line('Nine. It works. Almost.', '9 p.m.', 'It works. Almost.', voice=AV, pause=0.4),
         line('Eleven. Your friends stop calling.', '11 p.m.', 'Your friends|stop calling.', voice=AV, pause=0.4),
         line('Midnight. It passes.', 'Midnight.', 'It passes.', voice=AV, style='accent', pause=0.4),
         line('Nobody saw it. Best party of the year.', 'Nobody saw it.', 'Best party|of the year.', pause=0.45),
         line('Send this to whoever is still at work.')], 'Send this to whoever|is still at work.', 139, grade='clean'),
    'alone': reel('sin', "This robot spends its 15th New Year's alone.", "This robot spends its|15th New Year's alone.", AV, [
        shot(0, 'clues.mp4', 90.0, 0.55), shot('say:2-0.03', 'clues.mp4', 132.5, 0.5), shot('say:3-0.03', 'clues.mp4', 164.0, 0.4),
        shot('say:4-0.03', 'change.mp4', 145.0, 0.55, 0.9, 1.25), shot('say:5-0.03', 'climb.mp4', 126.2, 0.2), shot('say:6-0.03', 'clues.mp4', 138.0, 0.6)],
        [line("This robot spends its fifteenth New Year's alone."),
         line('Curiosity. On Mars since 2012.', 'Curiosity.', 'On Mars since 2012.'),
         line('No fireworks. No neighbours. Just rocks.', 'No fireworks.', 'No neighbours.', 'Just rocks.', style='accent', pause=0.4),
         line('The plan was two years.', 'The plan was|two years.', pause=0.45),
         line('And people on Earth still write to it.', 'And people on Earth|still write to it.', pause=0.45),
         line('Would you last one year there?')], 'Would you last|one year there?', 141),
}
REELS['nunca']['hook'].update(y=0.08, size=80)
REELS['hora']['hook'].update(y=0.76)
REELS['uvas']['hook'].update(size=88)
for n in ('voyager', 'alone'):
    REELS[n]['hook'].update(size=84)


def px(*ids):
    return [PX.format(str(i).split('#')[0]) + ('#' + i.split('#')[1] if '#' in str(i) else '') for i in ids]


def pxc(*ids):
    return [dict(by='Pexels, photos ' + ', '.join(str(i).split('#')[0] for i in ids), license='Pexels licence')]


UVAS = (6224340, 24277434, 6224687, 6224715, 6224647)
MENSAJE = (7283501, 26863813, 27177294, 5429025)
BAR = (23384613, 39315019, 8230015, 2530373)
DECK = (9432955, 6913190, 7413915, 8374286, 6913195)
ERROR = (7927357, 19895773, 34404298, 9242166)

POSTS = {
    'uvas': post('sp', 1, 12, 'native', REELS['uvas']['title'],
                 ['Midnight.|Twelve bells.', 'One grape|for each one.', 'Laugh with your mouth full,|and you lose.'],
                 fr('uvas', ('m4152', 8.5, '0.22,0,0.72,1'), ('m51531', 1.6, '0.35,0,0.85,1'), ('m51532', 3.5, '0.5,0,1,1'), ('m51540', 27.9, '0.5,0,1,1')),
                 'Who in your group always loses?', 'Tag them before midnight.',
                 'Four bells in, someone looks at someone. That is it. Two people with six grapes each and no way back.\n\nPro tip from every Spanish grandmother: small ones, no seeds.\n\nHow many can you do in thirty six seconds?',
                 '#spain #newyearseve #12grapes #barcelona #socialperks', mix(4152, 51531, 51532, 51540) + pxc(39403262), text_y=0.72, box='white', voice=AN),
    'quien': post('sp', 2, 5, 'punch', '¿Quién eres comiendo las uvas?',
                  ['1. Las tiene peladas desde las ocho.', '2. Empieza en los cuartos. Todos los años.', '3. Se ríe en la quinta y pierde.'],
                  px(*UVAS), '¿1, 2 o 3?', 'Y etiqueta al 2.',
                  'Cada 31 de diciembre alguien grita «¡que todavía no, que son los cuartos!» con cuatro uvas ya en la boca.\n\nEsa persona está en tu grupo. Si no sabes quién es, tenemos una mala noticia.\n\n¿Con qué número te quedas?',
                  '#nochevieja #uvas #campanadas #amigos #socialperks', pxc(*UVAS), lang='es', accent=['uvas']),
    'nunca': post('sp', 3, 6, 'native', REELS['nunca']['title'],
                  ["They're the reason|you remember that night.", 'Look at your last ten|group photos.', "Who's missing?"],
                  fr('nunca', ('m51538', 0.9, '0.55,0,1,1'), ('m51539', 5.7, '0.05,0,0.55,1'), ('m51538', 4.1, '0.2,0,0.7,1'), ('m51540', 8.8, '0.3,0,0.8,1'), ('m51540', 20.2, '0.38,0,0.88,1')),
                  'Tag them.', 'And tonight, take one of them.',
                  'Everybody has 200 photos from last summer thanks to one person. That person has a blurry elbow and half a forehead.\n\nTonight, at some point, ask for the phone. Take five. One will be good.\n\nWho is it in your group?',
                  '#friends #friendship #newyearseve #photos #socialperks', mix(51538, 51539, 51540), text_y=0.74, box='black', voice=AN),
    'mensaje': post('sp', 4, 2, 'native', 'Deja de mandar «feliz año» copiado y pegado.',
                    ['Nadie contesta|a una cadena.', 'Prueba con esto: «¿te acuerdas|de aquella cena?»'],
                    px(*MENSAJE), 'Mándaselo a una persona.', 'Solo a una.',
                    'A las doce y cinco te van a llegar treinta mensajes iguales, con copas y con brillos. No vas a contestar ni a tres.\n\nPero si alguien te escribe «¿te acuerdas de aquella cena?», contestas en el acto. Y acabáis quedando.\n\n¿A quién se lo mandas hoy?',
                    '#nochevieja #felizaño #amigos #whatsapp #socialperks', pxc(*MENSAJE), lang='es', text_y=0.1, box='white'),
    'hora': post('sp', 5, 12, 'native', REELS['hora']['title'],
                 ['10 p.m.|Coat still on.', "Midnight. She knows|the DJ's name.", '6 a.m.|Good morning, Barcelona.'],
                 fr('hora', ('m42590', 10), ('m42589', 8), ('m46875', 8.6, '0.1,0,0.55,1'), ('m4496', 14, '0,0,0.5,1'), ('m42591', 0.6)),
                 'Tag your “one hour” friend.', 'They are getting ready now.',
                 'She has work tomorrow. She is tired. She only came to say hi.\n\nNine hours later she is asking a stranger where they sell churros at this time.\n\nNever trust the coat. Who is this in your group?',
                 '#friends #nightout #barcelona #newyearseve #socialperks', mix(42589, 42590, 42591, 46875, 4496), text_y=0.72, box='white', voice=AV),
    'bar': post('sp', 6, 10, 'punch', 'Tu 2026 en un solo bar: ¿cuál?',
                ['Donde celebraste algo pequeño.', 'Donde ya saben cómo te llamas.'],
                px(*BAR), 'Di su nombre.', 'Que hoy lo lean ellos.',
                'No el más bonito. El de verdad: el de las cañas del jueves, el de la mala noticia, el de «una y nos vamos».\n\nHoy cierran tarde y mañana abren igual. Déjales el nombre aquí abajo y diles por qué.\n\n¿Cuál fue el tuyo?',
                '#bardebarrio #nochevieja #bares #2026 #socialperks', pxc(*BAR), lang='es', accent=['bar:']),
    # Sowld
    'voyager': post('sin', 1, 12, 'native', REELS['voyager']['title'],
                    ['Voyager 1 left Earth|in 1977.', "Tonight it's one|light-day away.", 'This is the team|when it answers.'],
                    [NASA.format('PIA21731'), NASA.format('PIA21747')] + fr('voyager', ('voy', 3.6, '0,0,0.45,1'), ('voy', 30.4, '0.55,0,1,1'), ('voy', 16.7, '0.35,0,0.85,1')),
                    'What would you say to it?', 'Keep it short.',
                    "A day for your message to get there, a day for the answer. This autumn it stopped sending data for weeks. In December NASA got it talking again.\n\nThe cheering: April 2024, after five months without readable data. The first photo: its test model.\n\nYour best message, below.",
                    '#voyager1 #nasa #space #robotics #engineering', nasa('NASA/JPL-Caltech', 'JPL-20240425-VOYAGEf-0001', 'PIA21731', 'PIA21747'),
                    sources=['NASA, December 2026'], text_y=0.08, box='white', voice=AN),
    'deck': post('sin', 2, 14, 'native', '3 things to delete from your deck tonight.',
                 ['1. The word|“revolutionary”.', '2. The slide|nobody asks about.', '3. The file called|final_v9_REAL.'],
                 px(*DECK), 'What are you deleting?', 'One word.',
                 'Ten minutes, before the party. Your January self opens the laptop on the 11th and says thank you.\n\nWe would keep the photo of the prototype held together with tape. That one always gets a question.\n\nGeneral advice, no promises. What goes first?',
                 '#startups #founders #pitchdeck #robotics #europe', pxc(*DECK), box='black', text_y=0.1),
    'sunrise': post('sin', 3, 7, 'punch', 'This robot gets 16 sunrises a day.',
                    ["It's an arm. 17 metres long.", 'It works outside the space station.', 'No coat. No coffee.'],
                    [NASA.format(i) for i in ('iss073e0490038', 'iss073e0695491', 'iss054e002538', 'iss074e0519830', 'iss073e0299808')],
                    'Best sunrise of your 2026?', 'Where was it?',
                    "Canadarm2. The station goes around the Earth about every 90 minutes, so the sun comes up again before you finish a film.\n\nIt was built in Canada, and it grabs spaceships for a living.\n\nYou probably saw two sunrises this year. One was on purpose. Tell us about it.",
                    '#space #iss #robotics #canadarm2 #sunrise', nasa('NASA', 'iss073e0490038', 'iss073e0695491', 'iss054e002538', 'iss074e0519830', 'iss073e0299808'),
                    sources=['NASA; Canadian Space Agency'], accent=['16']),
    'test': post('sin', 4, 6, 'native', REELS['test']['title'],
                 ['9 p.m.|It works. Almost.', '11 p.m. Your friends|stop calling.', 'Midnight.|It passes.'],
                 fr('test', ('m29985', 10, '0.4,0,0.9,1'), ('m29984', 9.7, '0.05,0,0.55,1'), ('m51531', 5.6, '0.15,0,0.65,1'), ('m29995', 1.2, '0.4,0,0.9,1'), ('m29993', 10, '0.1,0,0.6,1')),
                 'Send this to whoever is still at work.', 'Then call them.',
                 'You said you would leave at eight. Then the number on the screen moved, just a bit, in the right direction.\n\nEvery robot you admire has a night like this behind it, and a cold pizza.\n\nWhat was your last test of 2026?',
                 '#engineering #robotics #startuplife #hardware #newyearseve', mix(29984, 29985, 29993, 29995, 51531, 4244), text_y=0.74, box='black', voice=AN),
    'alone': post('sin', 5, 12, 'native', REELS['alone']['title'],
                  ['No fireworks.|No neighbours.', 'The plan was|two years.', 'People on Earth|still write to it.'],
                  fr('alone', ('clues', 91.5, '0.3,0,0.8,1'), ('clues', 166, '0.2,0,0.7,1'), ('change', 146, '0.3,0.3,0.75,1'), ('climb', 125.7, '0,0,0.5,1'), ('clues', 140, '0.35,0,0.85,1')),
                  'Would you last one year there?', 'Yes or no.',
                  "Curiosity, on Mars since August 2012. Its team sends it a list of jobs, it does them, it sends back photos. A long distance relationship that works.\n\nIts wheels have holes in them. It keeps going.\n\nWhat would you miss first?",
                  '#mars #curiosity #nasa #robotics #newyearseve', nasa('NASA/JPL-Caltech/MSSS', 'JPL-20230208-MSLf-0001', 'JPL-20210816-MSLf-0001-2160', 'JPL-20230803-MARSf-0001'),
                  sources=['NASA, Curiosity'], text_y=0.08, box='white', voice=AV),
    'error': post('sin', 6, 11, 'native', 'Your 2026 in one error message. Go.',
                  ['“Works on|my machine.”', '“Battery low|since June.”'],
                  px(*ERROR), 'Your turn.', 'Funniest one wins.',
                  'Ours is "device not found". It was in the other hand.\n\nNo long reviews, no lessons learned. One line, the kind that shows up at 2am with no explanation.\n\nWe will read them all tomorrow, slowly, with coffee.',
                  '#engineering #programmerhumor #robotics #startup #2026', pxc(*ERROR), box='white', text_y=0.7),
}

POSTS['uvas']['photos'].insert(2, PX.format(39403262))  # the grapes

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
