#!/usr/bin/env python3
"""SocialPerks and Sowld, 5 January 2027: Reels (clipreel.py) and posts (europe_photo_item.py). Nothing is drawn here.

    python3 day2027-01-05.py <folder>          <name>.json for clipreel, <name>.post.json for the post
    python3 day2027-01-05.py <folder> frames   also cuts the still frames out of the clips in $CLIPS
"""
import json
import os
import subprocess
import sys
from pathlib import Path

D = '2027-01-05'
S = f'editorial/sources/{D}/'
ROOT = Path(__file__).resolve().parents[2] if 'days' in __file__ else Path('.')
NASA = 'https://images-assets.nasa.gov/image/{0}/{0}~orig.jpg'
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


REELS = {
    'paquete': reel('sp', 'POV: el regalo de Reyes llega el día 7.', 'POV: el regalo de Reyes|llega el día 7.', EL, [
        shot(0, 'm31139.mp4', 3.6, 0.27), shot('say:2-0.03', 'm4805.mp4', 2.0, 0.5), shot('say:3-0.03', 'm42128.mp4', 1.2, 0.5),
        shot('say:4-0.03', 'm31136.mp4', 2.2, 0.55), shot('say:5-0.03', 'm31136.mp4', 6.2, 0.4), shot('say:6-0.03', 'm4742.mp4', 1.0, 0.5),
        shot('say:7-0.03', 'm42130.mp4', 5.5, 0.28)],
        [line('El regalo de Reyes llega el día siete.'),
         line('Lo pediste el veinte de diciembre.', 'Lo pediste|el 20 de diciembre.'),
         line('En reparto.', '“En reparto.”', voice=AL, style='accent', pause=0.4),
         line('En reparto.', '“En reparto.”', voice=AL, style='accent', pause=0.4),
         line('Sigue en reparto.', '“Sigue en reparto.”', voice=AL, style='accent', pause=0.5),
         line('Y la tienda de abajo lo tenía.', 'Y la tienda de abajo|lo tenía.', pause=0.5),
         line('Mándaselo a quien aún espera un paquete.')], 'Mándaselo a quien|espera un paquete.', 91, grade='clean'),
    'gimnasio': reel('sp', 'El gimnasio en enero: día 1 y día 2.', 'El gimnasio en enero:|día 1 y día 2.', AL, [
        shot(0, 'm52317.mp4', 2.0, 0.78), shot('say:2-0.03', 'm52111.mp4', 5.2, 0.5), shot('say:3-0.03', 'm52102.mp4', 4.6, 0.48),
        shot('say:4-0.03', 'm32794.mp4', 3.2, 0.7), dict(shot('say:5-0.03', 'm44432.mp4', 9.5, 0.45), grade='clean'),
        dict(shot('say:6-0.03', 'm40778.mp4', 0.2, 0.62), grade='clean'), shot('say:7-0.03', 'm26091.mp4', 5.0, 0.3)],
        [line('El gimnasio en enero. Día uno y día dos.'),
         line('Día uno. Eres una máquina.', 'Día 1.', 'Eres una máquina.'),
         line('Te miras. Ya se nota.', 'Te miras.', 'Ya se nota.', pause=0.45),
         line('Día dos.', 'Día 2.', style='accent', pause=0.4),
         line('Te duele hasta reírte.', 'Te duele|hasta reírte.'),
         line('Te duele hasta el pelo.', 'Te duele|hasta el pelo.', pause=0.4),
         line('Día tres. Descanso merecido.')], 'Día 3.|Descanso merecido.', 93, grade='bright'),
    'menu': reel('sp', '3 signs the menu is for tourists.', '3 signs the menu|is for tourists.', AN, [
        shot(0, 'm4154.mp4', 0.5, 0.5), shot('say:2-0.03', 'm1748.mp4', 1.4, 0.35), shot('say:3-0.03', 'm44001.mp4', 1.0, 0.5),
        shot('say:4-0.03', 'm4195.mp4', 10.0, 0.4), shot('say:5-0.03', 'm4650.mp4', 9.0, 0.6),
        shot('say:6-0.03', 'm43984.mp4', 2.0, 0.55)],
        [line('Three signs the menu is for tourists.'),
         line("One. It's only in English.", "1. It's only|in English."),
         line('Two. Every dish has a photo.', '2. Every dish|has a photo.'),
         line("Three. Dinner's ready at six. And the room is empty.", "3. Dinner's|ready at six.", 'And the room|is empty.', pause=0.45),
         line('Put the map away.', 'Put the map away.', style='accent'),
         line('Which bar would you send a friend to?')], 'Which bar would you|send a friend to?', 95, grade='clean'),
    'nobones': reel('sin', 'This robot has no bones.', 'This robot|has no bones.', AN, [
        shot(0, 'soft.mp4', 22.0, 0.55, 0.5, 1.1, 0.8), shot('say:2-0.03', 'soft.mp4', 18.0, 0.55, 0.5, 1.05, 0.8), shot('say:3-0.03', 'soft.mp4', 26.4, 0.45, 0.5, 1.05),
        shot('say:4-0.03', 'soft.mp4', 131.0, 0.55), shot('say:5-0.03', 'soft.mp4', 15.1, 0.4, speed=0.8), shot('say:6-0.03', 'soft.mp4', 29.5, 0.4, speed=0.6)],
        [line('This robot has no bones.'),
         line("It's soft. Like a gummy bear.", "It's soft.", 'Like a gummy bear.', style='accent'),
         line("It doesn't grab. It hugs.", "It doesn't grab.", 'It hugs.', pause=0.4),
         line('They make them by hand, at NASA.', 'They make them by hand,|at NASA.'),
         line('One day, it could build things in space.', 'One day, it could|build things in space.', pause=0.4),
         line('Would you shake its hand?')], 'Would you|shake its hand?', 97),
    'sandbox': reel('sin', 'POV: your job is a giant sandbox.', 'POV: your job is|a giant sandbox.', AV, [
        shot(0, 'slope.mp4', 32.2, 0.5), shot('say:2-0.03', 'slope.mp4', 27.0, 0.25), shot('say:3-0.03', 'slope.mp4', 52.4, 0.35),
        shot('say:4-0.03', 'slope.mp4', 24.6, 0.3), shot('say:5-0.03', 'slope.mp4', 61.6, 0.5), shot('say:6-0.03', 'slope.mp4', 90.2, 0.35),
        shot('say:7-0.03', 'slope.mp4', 101.6, 0.5)],
        [line('Your job is a giant sandbox.'),
         line('You make the sand perfect.', 'You make|the sand perfect.'),
         line('A robot ruins it.', 'A robot ruins it.', style='accent', pause=0.4),
         line('You make it perfect again.', 'You make it|perfect again.', pause=0.4),
         line("Your mum asks what you do all day.", '“So what do you|do all day?”'),
         line("It's for the Moon, mum.", "“It's for the Moon, mum.”", pause=0.45),
         line('Tag someone who would never go home.')], 'Tag someone who|would never go home.', 99),
}

POSTS = {
    'paquete': post('sp', 1, 4, 'native', REELS['paquete']['title'],
                    ['Lo pediste|el 20 de diciembre.', '“En reparto.”', 'Y la tienda de abajo|lo tenía.'],
                    fr('paquete', ('m31139', 4, '0.2,0,0.7,1'), ('m4805', 3, '0.25,0,0.75,1'), ('m31136', 3, '0.3,0,0.8,1'), ('m4742', 2), ('m42130', 6, '0.15,0,0.65,1')),
                    '¿Quién espera un paquete?', 'Mándaselo.',
                    'Esta noche hay cabalgata y tu regalo sigue de gira por un polígono.\n\nTodavía hay tiendas abiertas. La de tu calle, por ejemplo. Y te lo envuelven.\n\n¿Qué te falta por comprar? Aquí no juzgamos.',
                    '#reyesmagos #regalos #barrio #humor #socialperks', mix(31139, 4805, 42128, 31136, 4742, 42130), lang='es',
                    text_y=0.72, voice=f'{EL}, {AL}'),
    'carbon': post('sp', 2, 6, 'punch', 'Mándaselo al amigo que merece carbón.',
                   ['«La próxima la pago yo.» No la pagó.', 'Se come tus patatas. «Yo no pedí.»'],
                   un('1466978913421-dad2ebd01d17', '1470337458703-46ad1756a187', '1659690402718-ea07d943fd42', '1514362545857-3bc16c4c7d1b'),
                   'Este año, carbón.', 'Sin decir nada más.',
                   'Todos tenemos uno. Y todos le perdonamos, porque es el que más nos hace reír.\n\nMañana es Reyes. Envíaselo hoy, que aún está a tiempo de invitar a algo.',
                   '#reyesmagos #carbon #amigos #humor #socialperks', UNS, lang='es', accent=['carbón']),
    'gimnasio': post('sp', 3, 13, 'native', REELS['gimnasio']['title'],
                     ['Día 1.|Eres una máquina.', 'Día 2.|Te duele hasta reírte.'],
                     fr('gimnasio', ('m52317', 3, '0.35,0,0.85,1'), ('m52111', 6, '0.25,0,0.75,1'), ('m44432', 10, '0.2,0,0.7,1'), ('m26091', 6, '0.05,0,0.55,1')),
                     'Día 3. Descanso merecido.', 'Etiqueta a tu compañero.',
                     'Bajar las escaleras el día 2 debería ser deporte olímpico.\n\n¿En qué día vas tú? Si es el cero, también vale. El roscón es mañana y tampoco vamos a mentir.',
                     '#gimnasio #enero #agujetas #humor #socialperks', mix(52317, 52111, 52102, 32794, 44432, 40778, 26091), lang='es',
                     text_y=0.72, voice=AL),
    'tomorrow': post('sp', 4, 12, 'punch', 'Spain opens its Christmas presents tomorrow.',
                     ['Tonight, kids leave their shoes out.', 'Three Kings fill them while everyone sleeps.'],
                     un('1511527661048-7fe73d85e9a4') + fr('tomorrow', ('m3525', 2), ('m42124', 8)) + un('1583422409516-2895a77efded'),
                     'Santa or the Three Kings?', 'No middle.',
                     'The 5th of January is the big night here. Parades, sweets flying at your head, and shoes by the window.\n\nPlenty of families now do both, Santa and the Kings. Smart kids.\n\nWhich one came to your house?',
                     '#spain #threekings #barcelona #christmas #socialperks', UNS + mix(3525, 42124), sources=['spain.info, Three Kings parades']),
    'menu': post('sp', 5, 14, 'native', REELS['menu']['title'],
                 ["1. It's only|in English.", '2. Every dish|has a photo.', '3. Dinner is ready at six.'],
                 fr('menu', ('m4154', 1), ('m1748', 1.5, '0.1,0,0.6,1'), ('m44001', 2), ('m4195', 12), ('m43984', 3, '0.25,0,0.75,1')),
                 'Which bar would you send a friend to?', 'One name. Go.',
                 'In Spain most kitchens wake up for dinner around half past eight. If yours is serving at six, look who is eating.\n\nNo shame, we have all had that paella.\n\nNow be useful: name one bar you would send a friend to.',
                 '#spain #barcelona #spanishfood #travel #socialperks', mix(4154, 1748, 44001, 4195, 4650, 43984), text_y=0.1, box='black', voice=AN),
    'nadie': post('sp', 6, 2, 'punch', 'Deja de decir «en enero no sale nadie».',
                  ['Sí salen. Van donde ya conocen.', 'Di: «todavía no nos conocen».'],
                  un('1517248135467-4c7edcad34c4', '1514933651103-005eec06c04b', '1472851294608-062f824d29cc', '1445116572660-236099ec97a0'),
                  '¿Te conocen en tu barrio?', 'Sé sincero.',
                  'Pasado mañana se acaban las fiestas y empieza la frase de siempre.\n\nMira el bar de tu calle un jueves de enero. Alguien lo está llenando.\n\n¿Quieres que sea el tuyo? Hablemos: https://www.trysocialperks.com/',
                  '#hosteleria #negociolocal #barrio #enero #socialperks', UNS, lang='es', accent=['nadie']),
    # Sowld
    'nobones': post('sin', 1, 7, 'native', REELS['nobones']['title'],
                    ["It's soft.|Like a gummy bear.", "It doesn't grab.|It hugs."],
                    fr('nobones', ('soft', 22.6, '0.25,0,0.75,1'), ('soft', 18.4, '0.3,0,0.8,1'), ('soft', 27.4, '0.2,0,0.7,1'), ('soft', 29.6, '0.2,0,0.7,1')),
                    'Would you shake its hand?', 'Yes or no.',
                    "A soft gripper from NASA's Langley Research Center in Virginia. The idea: gentle robot hands that help put structures together in space.\n\nRobots learned to be strong a long time ago. Gentle is the hard part.\n\nWould you shake its hand?",
                    '#robotics #softrobotics #nasa #engineering #robot', nasa('NASA Langley', 'LRC_2022_B701_V_Odd_Jobs_for_Space_Soft_Robots_V0001304'),
                    sources=['NASA Langley Research Center'], text_y=0.74, voice=AN),
    'viking': post('sin', 2, 12, 'punch', 'One wrong command ended this Mars robot.',
                   ['It was built to last 90 days.', 'It lasted six years.', 'Then Earth sent a bad command.'],
                   [NASA.format(i) for i in ('PIA09703', 'PIA00563', 'PIA00567', 'PIA00395', 'PIA00384')],
                   'What did you break on a Friday?', 'Confess below.',
                   'Viking 1 landed on Mars in July 1976. On 11 November 1982 a faulty command went up from Earth, and it never answered again.\n\nSo whatever you deployed last week: it could be worse. And much further away.',
                   '#mars #nasa #robotics #space #engineering', nasa('NASA/JPL', 'PIA09703', 'PIA00563', 'PIA00567', 'PIA00395', 'PIA00384'),
                   sources=['NASA, Viking 1'], accent=['wrong']),
    'rivals': post('sin', 3, 2, 'native', "Stop saying 'we have no competitors'.",
                   ['Somebody does|the job today.', 'Even if it is Excel.|Or a tired cousin.'],
                   un('1519389950473-47ba0277781c', '1484480974693-6ca0a78fb36b', '1516321318423-f06f85e504b3', '1493857671505-72967e2e2760'),
                   'Say who. Then say why you win.', 'Who is yours? One word.',
                   'An investor hears "no competitors" and thinks "no customers", or "no homework".\n\nSo name the rival. The spreadsheet, the intern, the thing people already put up with.\n\nWho are you really up against?',
                   '#startups #founders #pitch #fundraising #europe', UNS, box='black', text_y=0.4),
    'sandbox': post('sin', 4, 4, 'native', REELS['sandbox']['title'],
                    ['You make|the sand perfect.', 'A robot ruins it.', '“It is for|the Moon, mum.”'],
                    fr('sandbox', ('slope', 33, '0.25,0,0.75,1'), ('slope', 27.6, '0.05,0,0.55,1'), ('slope', 53.4, '0.1,0,0.6,1'), ('slope', 91, '0.1,0,0.6,1'), ('slope', 102.5, '0.25,0,0.75,1')),
                    'Who would never go home?', 'Tag them.',
                    'NASA Glenn, Ohio, 2021. The SLOPE Lab is a room full of fake Moon soil where the wheels of the VIPER rover learned not to get stuck.\n\nSomebody gets paid to prepare that sand. We checked: we are jealous.',
                    '#robotics #nasa #moon #engineering #dreamjob', nasa('NASA Glenn', 'GRC-2022-CM-0102'), sources=['NASA Glenn Research Center'],
                    text_y=0.72, voice=AV),
    'talks': post('sin', 5, 9, 'punch', 'A robot that talks, or one that listens?',
                  ['Talks: explains why the vase is broken.', 'Listens: already swept it up.'],
                  [NASA.format(i) for i in ('iss034e007386', 'iss030e148256', 'iss063e084515', 'iss075e0190299')],
                  'Talks or listens?', 'No middle.',
                  'Same question works for coworkers, by the way.\n\nThe ones in the photos work on the space station: Robonaut 2, golden helmet and all, and the Astrobees, the flying cubes.\n\nWhich one do you take home?',
                  '#robotics #robot #nasa #tech #futuretech', nasa('NASA', 'iss034e007386', 'iss030e148256', 'iss063e084515', 'iss075e0190299'),
                  sources=['NASA'], accent=['talks', 'listens']),
    'honest': post('sin', 6, 1, 'native', 'Unpopular opinion: robots should look like robots.',
                   ['Fake skin?|Creepy.', 'Visible screws?|Honest.'],
                   [NASA.format(i) for i in ('NHQ202410240007', 'JSC2003-00263', 'iss072e593717', 'NHQ202410240004')],
                   'Agree, or do you want eyelashes?', 'Tell us below.',
                   'Nobody needs a washing machine with a smile. A robot that looks like a machine tells you what it is.\n\nIn the photos: Robonaut, built by NASA, and an Astrobee with tentacle arms. No eyelashes on either.',
                   '#robotics #robot #design #humanoid #tech', nasa('NASA', 'NHQ202410240007', 'JSC2003-00263', 'iss072e593717', 'NHQ202410240004'),
                   sources=['NASA'], box='white', text_y=0.72),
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
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', f"{os.environ['CLIPS']}/{clip}.mp4", '-frames:v', '1',
                            '-q:v', '3', str(ROOT / S / f)], check=True)
