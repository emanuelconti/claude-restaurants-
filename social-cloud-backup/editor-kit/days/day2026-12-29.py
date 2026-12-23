#!/usr/bin/env python3
"""SocialPerks and Sowld, 29 December 2026: Reels (clipreel.py) and posts (europe_photo_item.py). Nothing is drawn here.

    python3 day2026-12-29.py <folder>          <name>.json for clipreel, <name>.post.json for the post
    python3 day2026-12-29.py <folder> frames   also cuts the still frames out of the clips in $CLIPS
"""
import json
import os
import subprocess
import sys
from pathlib import Path

D = '2026-12-29'
S = f'editorial/sources/{D}/'
ROOT = Path(__file__).resolve().parents[2] if 'days' in __file__ else Path('.')
NASA = 'https://images-assets.nasa.gov/image/{0}/{0}~orig.jpg'
KSC = NASA.replace('.jpg', '.JPG')  # older Kennedy photos
LIGHT = {'rassor2': 'eq=contrast=1.3:gamma=1.15:saturation=1.3'}  # flat footage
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
    'bares': reel('sp', '“Next year, fewer bars.” Sure.', '“Next year,|fewer bars.”', AN, [
        shot(0, 'm51534.mp4', 0.1, 0.5), shot('say:1+1.6', 'm51534.mp4', 7.5, 0.5), shot('say:2-0.03', 'm8709.mp4', 4.0), dict(shot('say:3-0.03', 'm344.mp4', 4.6, 0.6), grade='bright'),
        shot('say:4-0.03', 'm51529.mp4', 2.0, 0.5), shot('say:5-0.03', 'm8711.mp4', 5.0, 0.4), shot('say:6-0.03', 'm51537.mp4', 0.3, 0.5)],
        [line('Next year, fewer bars.', pause=1.2),
         line('You said that last year.', 'You said that|last year.'),
         line('And the year before.', 'And the|year before.', pause=0.45),
         line('So, a plan you can keep.', 'So, a plan|you can keep.'),
         line('Same bars. Better company.', 'Same bars.', 'Better company.', style='accent', pause=0.45),
         line('Send this to whoever says it on Thursday.')], 'Send this to whoever|says it on Thursday.', 113),
    'gorron': reel('sp', 'Spain has a word for friends who never pay.', 'Spain has a word|for friends|who never pay.', AV, [
        shot(0, 'm42592.mp4', 8.5, 0.52), shot('say:2-0.03', 'm43256.mp4', 1.0, 0.4), shot('say:3-0.03', 'm12118.mp4', 10.4, 0.45),
        shot('say:4-0.03', 'm18299.mp4', 9.6, 0.5), shot('say:5-0.03', 'm42139.mp4', 1.0, 0.3), shot('say:6-0.03', 'm43254.mp4', 8.1, 0.55),
        shot('say:7-0.03', 'm43262.mp4', 0.1, 0.5)],
        [line('Spain has a word for friends who never pay.'),
         line('El gorrón.', '“El gorrón.”', style='accent', pause=0.45),
         line('The bill comes? Bathroom.', 'The bill comes?', 'Bathroom.', pause=0.4),
         line('The card? In the other jacket.', 'The card?', 'In the other jacket.', pause=0.4),
         line("I'll get the next one!", "“I'll get|the next one!”", voice=AN, pause=0.4),
         line('There is no next one.', 'There is|no next one.', pause=0.5),
         line("No names. Just send it.")], 'No names.|Just send it.', 115, grade='clean'),
    'often': reel('sp', '“Let\'s do this more often.” See you in 2028.', '“Let\'s do this|more often.”', AN, [
        shot(0, 'm4709.mp4', 2.4, 0.6, 0.25, 1.45), shot('say:2-0.03', 'm4661.mp4', 1.0, 0.5), shot('say:3-0.03', 'm42152.mp4', 1.4, 0.5),
        shot('say:4-0.03', 'm42582.mp4', 5.0, 0.62), shot('say:5-0.03', 'm44016.mp4', 9.0, 0.62), shot('say:6-0.03', 'm42629.mp4', 2.0, 0.5),
        shot('say:7-0.03', 'm51527.mp4', 9.0, 0.5)],
        [line("Let's do this more often!", pause=0.35),
         line('See you in twenty twenty eight.', 'See you|in 2028.', style='accent', pause=0.45),
         line('Everybody says yes.', 'Everybody|says yes.'),
         line('Then somebody works. Somebody moves.', 'Then somebody works.', 'Somebody moves.'),
         line('And suddenly it is June.', 'And suddenly|it is June.', pause=0.45),
         line('So pick the day before you ask for the bill.', 'So pick the day', 'before you ask|for the bill.', pause=0.45),
         line('Send this to that group.')], 'Send this|to that group.', 117, grade='clean'),
    'bumble': reel('sin', 'This robot moved to space before you did.', 'This robot|moved to space|before you did.', AV, [
        shot(0, 'bees.mp4', 137.5, 0.62), shot('say:2-0.03', 'bees.mp4', 47.0, 0.55), shot('say:3-0.03', 'bees.mp4', 170.5, 0.55),
        shot('say:4-0.03', 'bees.mp4', 188.5, 0.6), shot('say:5-0.03', 'bees.mp4', 149.0, 0.5), shot('say:6-0.03', 'bees.mp4', 233.0, 0.65),
        shot('say:7-0.03', 'bees.mp4', 77.0, 0.45)],
        [line('This robot moved to space before you did.'),
         line('First, people built it by hand.', 'First, people|built it by hand.'),
         line('Then they checked how loud it is.', 'Then they checked|how loud it is.'),
         line('Because astronauts sleep up there.', 'Because astronauts|sleep up there.', pause=0.45),
         line('Three went up. Bumble, Honey and Queen.', 'Three went up.', 'Bumble, Honey|and Queen.', style='accent', pause=0.4),
         line('Their job? The boring chores.', 'Their job?', 'The boring chores.', pause=0.45),
         line('Which chore would you give them?')], 'Which chore|would you give them?', 119, grade='clean'),
}
for name in ('boss', 'pad'):  # specs written by row 53, footage already checked
    REELS[name] = json.loads((ROOT / f'editorial/real-footage/{name}.json').read_text(encoding='utf-8'))
REELS['pad']['grade'] = 'clean'
REELS['often']['hook'].update(y=0.72)
REELS['gorron']['hook'].update(y=0.68)

POSTS = {
    'bares': post('sp', 1, 12, 'native', REELS['bares']['title'],
                  ['You said that last year.|And the year before.', 'Same bars.|Better company.'],
                  fr('bares', ('m51534', 0.3, '0.25,0,0.75,1'), ('m8709', 5), ('m8711', 5.5, '0.2,0,0.7,1'), ('m51537', 0.5, '0.25,0,0.75,1')),
                  'Who says it on Thursday?', 'Send it now.',
                  "Thursday night, five to twelve, somebody at your table will promise it. Glass in hand.\n\nLet them. On the 2nd you'll find them at the usual corner, ordering the usual.\n\nWhat resolution have you broken the most times?",
                  '#newyearseve #resolutions #friends #barcelona #socialperks', mix(51534, 51537, 51529, 8709, 8711, 344), text_y=0.72, box='white', voice=AN),
    'paella': post('sp', 2, 14, 'punch', '3 signs the paella is a trap.',
                   ['1. It arrives in five minutes.', '2. A man outside waves the menu at you.', "3. There's chorizo in it. Run."],
                   [PX.format(16743486), UN.format('1534080564583-6be75777b70a'), UN.format('1559329007-40df8a9345d8'), UN.format('1512058564366-18510be2db19'), UN.format('1623961990059-28356e226a77')],
                   'Valencians, did we miss one?', 'Be gentle. Or not.',
                   'Real paella is cooked when you order it, so you wait. Order olives, talk, wait a bit more. That is the good part.\n\nAnything else has a name in Spain: "arroz con cosas". Rice with things.\n\nWorst one you ever had? City, please.',
                   '#paella #spain #valencia #spanishfood #socialperks', [dict(by='Pexels, photo 16743486', license='Pexels licence')] + UNS, accent=['trap']),
    'gorron': post('sp', 3, 7, 'native', REELS['gorron']['title'],
                   ['“El gorrón.”', 'The bill comes?|Bathroom.', 'The card?|In the other jacket.'],
                   fr('gorron', ('m42592', 9, '0.25,0,0.75,1'), ('m43256', 1.2, '0.15,0,0.65,1'), ('m12118', 11, '0.1,0,0.6,1'), ('m18299', 10.4, '0.3,0,0.8,1'), ('m43262', 0.3, '0.25,0,0.75,1')),
                   'No names.', 'Just send it to them.',
                   'It comes from "de gorra", which means for free. Every group has one, and the group always knows.\n\nThe classic line is "a la próxima pago yo". I\'ll get the next one. Said with real feeling, since about 2019.\n\nIs there a word for it in your language?',
                   '#spain #spanish #friends #tapas #socialperks', mix(42592, 43256, 12118, 18299, 42139, 43254, 43262), text_y=[0.7, 0.72, 0.72, 0.1, 0.72], box='black', voice=AV),
    'martes': post('sp', 4, 4, 'native', 'POV: es 29 y no sabes qué día es.',
                   ['¿Martes?|¿Domingo?', 'Comes a las cinco.', 'Y cenas almendras.|De pie.'],
                   un('1541781774459-bb2af2f05b55', '1435527173128-983b87201f4d', '1482049016688-2d3e1b311543') + [PX.format(3754300)] + un('1520206183501-b80df61043c2'),
                   '¿Qué día es hoy?', 'Sin mirar el móvil.',
                   'Entre Navidad y Nochevieja no existen los días. Existe «ayer», «luego» y «¿queda turrón?».\n\nEs martes, por cierto. De nada.\n\nMándaselo a quien lleve el pijama puesto desde el viernes. Y dile que el bar de abajo está abierto.',
                   '#navidad #findeaño #humor #pijama #socialperks', UNS + [dict(by='Pexels, photo 3754300', license='Pexels licence')], lang='es', text_y=0.7, box='white'),
    'often': post('sp', 5, 6, 'native', REELS['often']['title'],
                  ['Then somebody works.|Somebody moves.', 'And suddenly|it is June.', 'So pick the day|before the bill comes.'],
                  fr('often', ('m4709', 5.5, '0.3,0,0.8,1'), ('m42582', 6, '0.4,0,0.9,1'), ('m44016', 9.5, '0.35,0,0.85,1'), ('m42629', 3, '0.2,0,0.7,1'), ('m4661', 1.5, '0.2,0,0.7,1')),
                  'Send this to that group.', 'With a date in it.',
                  'You hugged at the door. You all meant it. Nobody opened the calendar.\n\nThe trick is boring and it works: nobody asks for the bill until there is a day. Tuesday the 19th, nine o\'clock, same place.\n\nWho have you not seen since summer?',
                  '#friends #friendship #dinner #newyear #socialperks', mix(4709, 4661, 42152, 42582, 44016, 42629, 51527), text_y=0.72, box='white', voice=AN),
    'mercado': post('sp', 6, 1, 'punch', 'Opinión impopular: el mejor bar está en el mercado.',
                    ['Del puesto a la plancha. Cuatro metros.', 'Taburete, codo en la barra y a mirar.'],
                    un('1550989460-0adf9ea622e2', '1598511757337-fe2cafc31ba0', '1525648199074-cee30ba79a4a', '1515443961218-a51367888e4b'),
                    '¿Cuál es tu mercado?', 'Nombre y ciudad.',
                    'A la una menos cuarto, con la bolsa de la compra entre los pies y alguien pidiéndote que te muevas un poquito.\n\nNi carta ni mantel. Preguntas qué hay hoy y comes eso.\n\n¿Estás de acuerdo o eres de mesa y servilleta de tela?',
                    '#mercado #barra #tapas #barrio #socialperks', UNS, lang='es', accent=['mercado']),
    # Sowld
    'boss': post('sin', 1, 12, 'native', REELS['boss']['title'],
                 ['3 small rovers,|made for the Moon.', 'They pick a leader.|It splits the work.', 'No meetings.|No emails.'],
                 fr('boss', ('cadre', 8.2, '0.6,0,1,1'), ('cadre', 10, '0.12,0,0.55,0.78'), ('cadre', 17.4, '0.3,0,0.8,1'), ('cadre', 22, '0.3,0,0.8,1'), ('cadre', 35.2, '0.45,0,0.95,1')),
                 'Send this to your boss.', 'We dare you.',
                 "CADRE, by NASA's Jet Propulsion Laboratory. Each rover is about the size of a carry-on suitcase. People on Earth give the team a goal, and the rovers decide between them who does what.\n\nWould you vote for your boss? Careful, they may read this.",
                 '#robotics #moon #nasa #engineering #robot', nasa('NASA/JPL', 'JPL-20250206-CADREf-0001-Mini_Rovers_Prepped_for_Moon_Journey_UHD'),
                 sources=['NASA JPL, CADRE'], text_y=0.08, box='white', voice=AN),
    'morse': post('sin', 2, 7, 'punch', 'This robot writes Morse code on Mars.',
                  ['The holes in its wheels are letters.', 'J, P, L. Over and over.', 'It uses them to see how far it drove.'],
                  [NASA.format('PIA21486'), NASA.format('PIA16112') + '#crop=0.1,0.25,0.9,1', NASA.format('PIA16111'), NASA.format('PIA16093'), NASA.format('PIA20169') + '#crop=0.3,0.12,0.7,0.6'],
                  'What would your shoes write?', 'Three letters.',
                  'Curiosity was built at the Jet Propulsion Laboratory. JPL. So its wheels print those three letters in the dust, in Morse, at every turn.\n\nIt is also useful: the rover photographs its own tracks to check how far it really moved.\n\nBest signature in engineering. Fight us.',
                  '#mars #curiosity #nasa #robotics #engineering', nasa('NASA/JPL-Caltech', 'PIA21486', 'PIA16112', 'PIA16111', 'PIA16093', 'PIA20169'),
                  sources=['NASA/JPL, Curiosity, 2012'], accent=['Morse']),
    'powered': post('sin', 3, 2, 'native', "Stop saying “AI-powered”. Say what it does.",
                    ['“An AI-powered platform.”|Nobody asks a question.', '“It empties a truck|while you have lunch.”'],
                    un('1556761175-5973dc0f32e7', '1552664730-d307ca884978', '1586528116311-ad8dd3c8310d', '1557804506-669a67965ba0'),
                    'What does yours do?', 'No “AI”. One line.',
                    'The truck is an invented example. The silence after "platform" is not.\n\nTry this: explain it to whoever sits next to you at New Year\'s Eve dinner. If they ask a second question, keep that sentence for investors too.\n\nGeneral advice, no magic.',
                    '#startups #founders #pitch #robotics #europe', UNS, box='black', text_y=0.42),
    'pad': post('sin', 4, 11, 'native', REELS['pad']['title'],
                ["It's a digger.|For Moon dust.", 'The driver is,|basically, playing.'],
                fr('pad', ('rassor2', 141.5, '0.25,0,0.75,1'), ('rassor2', 87.5, '0.25,0,0.75,1'), ('rassor2', 158.5, '0,0,0.5,1'), ('rassor2', 146, '0.25,0,0.75,1')),
                'Send this to your mum.', 'Those hours were training.',
                "RASSOR, tested at NASA's Kennedy Space Center in June 2019. Two drums dig at the same time in opposite directions, so the light robot does not push itself away.\n\nWhich game trained you for this job?",
                '#robotics #gaming #moon #nasa #engineering', nasa('NASA Kennedy', 'KSC-20190605-MH-GEB01_0001-RASSOR_testing_B-roll_and_photos-3222817'),
                sources=['NASA Kennedy Space Center'], text_y=0.72, box='white', voice=AN),
    'bumble': post('sin', 5, 12, 'native', REELS['bumble']['title'],
                   ['People built it|by hand.', 'Then checked|how loud it is.', '3 went up. Bumble,|Honey and Queen.'],
                   fr('bumble', ('bees', 139, '0.38,0,0.88,1'), ('bees', 48, '0.3,0,0.8,1'), ('bees', 171, '0.3,0,0.8,1'), ('bees', 150.5, '0.25,0,0.75,1'), ('bees', 79, '0.2,0,0.7,1')),
                   'Which chore would you give them?', 'One each.',
                   "Astrobee, NASA's flying cubes. Bumble and Honey reached the space station in April 2019, Queen that summer. They float around on little fans, take pictures and help keep track of things.\n\nThe lab in these pictures is on Earth, in California and Texas.\n\nOurs would start with the bins.",
                   '#robotics #space #iss #nasa #robot', nasa('NASA Ames', 'ARC-20190417-AAV3185-AstrobeeResource-BRoll-NASAWeb'),
                   sources=['NASA, Astrobee'], text_y=0.1, box='black', voice=AV),
    'astro': post('sin', 6, 10, 'native', 'This NASA robot dog has its own doghouse.',
                  ['It checks rooms|too loud for people.'],
                  [KSC.format('GRC-2024-C-00349'), KSC.format('GRC-2023-C-11380') + '#crop=0.24,0.2,0.66,0.8', KSC.format('GRC-2024-C-00349') + '#crop=0.05,0.35,0.95,0.98'],
                  'Is Astro a good boy?', 'Rate him, 1 to 10.',
                  "Astro works at NASA's Glenn Research Center in Ohio. He walks around the machines with a camera and a microphone, driven by remote control. Then he goes home to recharge.\n\nSomebody built that little house and put a bone on it. That person gets a 10 as well.",
                  '#robotics #robotdog #nasa #engineering #robot', nasa('NASA/Sara Lowthian-Hanna', 'GRC-2024-C-00349') + nasa('NASA Glenn', 'GRC-2023-C-11380'),
                  sources=['NASA Glenn Research Center'], text_y=0.05, box='white'),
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
