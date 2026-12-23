#!/usr/bin/env python3
"""SocialPerks and Sowld, 6 January 2027: Reels (clipreel.py) and posts (europe_photo_item.py). Nothing is drawn here.

    python3 day2027-01-06.py <folder>          <name>.json for clipreel, <name>.post.json for the post
    python3 day2027-01-06.py <folder> frames   also cuts the still frames out of the clips in $CLIPS
"""
import json
import os
import subprocess
import sys
from pathlib import Path

D = '2027-01-06'
S = f'editorial/sources/{D}/'
ROOT = Path(__file__).resolve().parents[2] if 'days' in __file__ else Path('.')
NASA = 'https://images-assets.nasa.gov/image/{0}/{0}~orig.jpg'
KSC = NASA.replace('.jpg', '.JPG')  # older Kennedy photos
LIGHT = {'last': 'eq=brightness=0.06:contrast=1.15:gamma=1.35:saturation=1.2', 'luna': 'eq=gamma=1.4:saturation=1.15'}  # filmed in the dark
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
    'ultimo': reel('sp', 'Spain has a name for the last slice.', 'Spain has a name|for the last slice.', AV, [
        shot(0, 'm44010.mp4', 6.5, 0.3, 0.5, 1.0, 0.35), shot('say:2-0.03', 'm44012.mp4', 0.2, 0.4), shot('say:3-0.03', 'm44005.mp4', 0.5, 0.5),
        shot('say:4-0.03', 'm43261.mp4', 5.0, 0.35), shot('say:5-0.03', 'm43261.mp4', 8.2, 0.45), shot('say:6-0.03', 'm44010.mp4', 1.7, 0.45),
        shot('say:7-0.03', 'm44014.mp4', 5.2, 0.45)],
        [line('Spain has a name for the last slice.'),
         line('La de la vergüenza. The one of shame.', '“La de la vergüenza.”', 'The one of shame.', style='accent'),
         line('Everybody wants it.', 'Everybody|wants it.'),
         line('Nobody touches it.', 'Nobody|touches it.', pause=0.4),
         line('You have it. No, no. You.', '“You have it.”', '“No, no. You.”', voice=AN),
         line('Then you look away for one second.', 'Then you look away|for one second.', pause=0.45),
         line('Who steals it in your group?')], 'Who steals it|in your group?', 101, grade='clean'),
    'despues': reel('sp', '«Después de Reyes.» Pues mañana es después.', '«Después de Reyes.»|Pues mañana es después.', AL, [
        shot(0, 'm41209.mp4', 3.0, 0.55), shot('say:2-0.03', 'm42160.mp4', 3.6, 0.55), shot('say:3-0.03', 'm52115.mp4', 0.4, 0.45),
        shot('say:4-0.03', 'm42656.mp4', 1.0, 0.4), shot('say:5-0.03', 'm39782.mp4', 2.0, 0.5), shot('say:6-0.03', 'm4043.mp4', 8.0, 0.5),
        shot('say:7-0.03', 'm12132.mp4', 3.0, 0.5)],
        [line('Después de Reyes. Pues mañana es después.'),
         line('La dieta.', 'La dieta.', pause=0.4),
         line('El gimnasio.', 'El gimnasio.', pause=0.4),
         line('El correo que no contestaste.', 'El correo que|no contestaste.', pause=0.4),
         line('Y esa cena pendiente desde octubre.', 'Y esa cena pendiente|desde octubre.', style='accent', pause=0.4),
         line('Empieza por la cena.', 'Empieza por la cena.', pause=0.45),
         line('Mándaselo a quien te la debe.')], 'Mándaselo a|quien te la debe.', 103, grade='clean'),
    'siempre': reel('sp', '«¿Lo de siempre?» Mejor que un te quiero.', '«¿Lo de siempre?»|Mejor que un te quiero.', EL, [
        shot(0, 'm43255.mp4', 3.0, 0.45), shot('say:2-0.03', 'm43258.mp4', 0.5, 0.55), shot('say:3-0.03', 'm43252.mp4', 0.5, 0.5),
        shot('say:4-0.03', 'm43258.mp4', 6.3, 0.55), shot('say:5-0.03', 'm4385.mp4', 3.0, 0.4), shot('say:6-0.03', 'm43250.mp4', 1.0, 0.4)],
        [line('¿Lo de siempre? Mejor que un te quiero.'),
         line('No has dicho ni hola.', 'No has dicho|ni hola.'),
         line('Y tu café ya está hecho.', 'Y tu café|ya está hecho.'),
         line('Saben que antes de las nueve no hablas.', 'Saben que antes de las 9|no hablas.', pause=0.4),
         line('Eso no te lo da ninguna aplicación.', 'Eso no te lo da|ninguna app.', style='accent', pause=0.45),
         line('¿Cuál es tu sitio? Dilo aquí.')], '¿Cuál es tu sitio?|Dilo aquí.', 105, grade='clean'),
    'cake': reel('sin', 'This helicopter got a goodbye cake.', 'This helicopter got|a goodbye cake.', AN, [
        shot(0, 'last.mp4', 28.2, 0.5), shot('say:2-0.03', 'last.mp4', 22.6, 0.5), shot('say:3-0.03', 'last.mp4', 14.2, 0.55),
        shot('say:4-0.03', 'last.mp4', 18.6, 0.6), shot('say:5-0.03', 'last.mp4', 26.0, 0.5, speed=0.6), shot('say:6-0.03', 'last.mp4', 256.6, 0.5),
        shot('say:7-0.03', 'last.mp4', 84.5, 0.45)],
        [line('This helicopter got a goodbye cake.'),
         line('NASA built it for five flights.', 'NASA built it|for 5 flights.'),
         line('It flew seventy two. On Mars.', 'It flew 72.', 'On Mars.', style='accent'),
         line('Then one landing went wrong.', 'Then one landing|went wrong.', pause=0.45),
         line('So its team came in for one last shift.', 'So its team came in|for one last shift.'),
         line('They clapped for a robot on another planet.', 'They clapped for a robot|on another planet.', pause=0.45),
         line('Would you cry? Be honest.')], 'Would you cry?|Be honest.', 107, grade='bright'),
    'grover': reel('sin', 'Two students took a robot to Greenland.', 'Two students took|a robot to Greenland.', AV, [
        shot(0, 'grover.mp4', 1.0, 0.56), shot('say:2-0.03', 'grover.mp4', 40.0, 0.5), shot('say:3-0.03', 'grover.mp4', 92.0, 0.5),
        shot('say:4-0.03', 'grover.mp4', 113.0, 0.45), shot('say:5-0.03', 'grover.mp4', 125.2, 0.4, speed=0.6), shot('say:6-0.03', 'grover.mp4', 135.0, 0.45)],
        [line('Two students took a robot to Greenland.'),
         line('Five weeks on the ice.', '5 weeks|on the ice.'),
         line('Freezing wind. Tiny screws.', 'Freezing wind.', 'Tiny screws.', style='accent', pause=0.4),
         line('This was the office.', 'This was|the office.', pause=0.4),
         line('In the end, someone drove it from Idaho. By satellite.', 'In the end, someone|drove it from Idaho.', 'By satellite.', pause=0.45),
         line('Would you go? Yes or no.')], 'Would you go?|Yes or no.', 109, grade='clean'),
    'almost': reel('sin', '“Almost done.” Every engineer says it.', '“Almost done.”|Every engineer says it.', AN, [
        shot(0, 'luna.mp4', 57.0, 0.62), shot('say:2-0.03', 'luna.mp4', 211.0, 0.4), shot('say:3-0.03', 'luna.mp4', 289.5, 0.45),
        shot('say:4-0.03', 'luna.mp4', 264.8, 0.6), shot('say:5-0.03', 'luna.mp4', 191.0, 0.55), shot('say:6-0.03', 'luna.mp4', 100.0, 0.6),
        shot('say:7-0.03', 'luna.mp4', 319.9, 0.5)],
        [line('Almost done. Every engineer says it.'),
         line('Nine in the morning. Almost done.', '9 a.m.', '“Almost done.”'),
         line('Lunch. Almost done.', 'Lunch.', '“Almost done.”'),
         line('Midnight. One screw left over.', 'Midnight.', 'One screw left over.', style='accent', pause=0.45),
         line('Nobody knows where it goes.', 'Nobody knows|where it goes.', pause=0.45),
         line("It works. Don't touch it.", 'It works.', "Don't touch it.", pause=0.45),
         line("Send this to them. They're almost done.")], "Send this to them.|They're almost done.", 111, grade='bright'),
}

POSTS = {
    'ultimo': post('sp', 1, 7, 'native', REELS['ultimo']['title'],
                   ['“La de la vergüenza.”|The one of shame.', 'Everybody wants it.|Nobody touches it.', 'Then you look away|for one second.'],
                   fr('ultimo', ('m44010', 7.0, '0.05,0,0.55,1'), ('m44012', 0.5, '0.15,0,0.65,1'), ('m44005', 1, '0.25,0,0.75,1'), ('m44010', 3, '0.2,0,0.7,1'), ('m44014', 6.4, '0.15,0,0.65,1')),
                   'Who steals it in your group?', 'Tag the thief.',
                   'Croquetas, olives, pizza, it does not matter. The last one always has the same name in Spain: la de la vergüenza.\n\nIt can sit there for twenty minutes while everybody says "no, you".\n\nDoes your language have a word for it?',
                   '#spain #tapas #spanishfood #friends #socialperks', mix(44010, 44012, 44005, 43261, 44014), text_y=0.1, box='black', voice=AV),
    'rebajas': post('sp', 2, 9, 'punch', 'Rebajas mañana: ¿centro comercial o tu calle?',
                    ['Centro comercial: 40 minutos para aparcar.', 'Tu calle: «Esa talla no, cariño».'],
                    un('1445205170230-053b83016050', '1483985988355-763728e1935b', '1567401893414-76b7b1e5a7a5', '1534452203293-494d7ddbf7e0'),
                    '¿Centro o calle?', 'Sin término medio.',
                    'En la tienda de tu calle nadie te dice «te queda ideal» si no es verdad. Porque mañana te vuelven a ver.\n\n¿Dónde vas tú este año? Y si tienes una tienda favorita, déjale aquí el nombre, que en enero se agradece.',
                    '#rebajas #tiendasdebarrio #barrio #enero #socialperks', UNS, lang='es', accent=['calle']),
    'despues': post('sp', 3, 12, 'native', REELS['despues']['title'],
                    ['La dieta.|El gimnasio.', 'Y esa cena pendiente|desde octubre.', 'Empieza por la cena.'],
                    fr('despues', ('m41209', 4, '0.3,0,0.8,1'), ('m42160', 4, '0.3,0,0.8,1'), ('m39782', 3, '0.4,0,0.9,1'), ('m4043', 8, '0.2,0,0.7,1'), ('m12132', 4)),
                    '¿Quién te debe una cena?', 'Mándaselo.',
                    'Llevamos desde el 9 de diciembre diciendo «después de Reyes». Se acabó la excusa.\n\nPropuesta: la dieta puede esperar un día más. La cena con esa persona, no.\n\n¿A quién le debes una? ¿O quién te la debe?',
                    '#reyes #enero #amigos #humor #socialperks', mix(41209, 42160, 52115, 42656, 39782, 4043, 12132), lang='es', text_y=0.72, voice=AL),
    'barber': post('sp', 4, 14, 'punch', '3 signs your barber is a keeper.',
                   ['1. Says no to your bad ideas.', '2. Knows when you want silence.', '3. You moved house. You still go.'],
                   un('1585747860715-2ba37e788b70', '1622286342621-4bd786c2447c', '1599351431202-1e0f0137899a', '1621605815971-fbc98d665033', '1512690459411-b9245aed614b'),
                   'Tag your barber.', 'They earned it.',
                   'Some people cross the whole city for a fifteen minute fade. We get it.\n\nA good barber knows your bad haircut of 2019 and never brings it up.\n\nHow far do you travel for yours? Minutes, please. We are looking for the record.',
                   '#barber #barbershop #haircut #barcelona #socialperks', UNS, accent=['keeper']),
    'siempre': post('sp', 5, 1, 'native', REELS['siempre']['title'],
                    ['No has dicho ni hola.|Y ya está hecho.', 'Saben que antes de las 9|no hablas.'],
                    fr('siempre', ('m43255', 4, '0.2,0,0.7,1'), ('m43252', 1, '0.2,0,0.7,1'), ('m43258', 7, '0.3,0,0.8,1'), ('m4385', 4, '0.1,0,0.6,1')),
                    '¿Cuál es tu sitio?', 'Dilo aquí.',
                    'Hay un día exacto en que dejas de ser cliente y pasas a ser «el del cortado». Nadie te avisa. Pero lo notas.\n\nMañana vuelve la rutina, y eso es lo bueno: vuelve tu bar.\n\n¿Qué es «lo de siempre» para ti?',
                    '#cafe #bardebarrio #barrio #rutina #socialperks', mix(43255, 43258, 43252, 4385, 43250), lang='es', text_y=0.1, voice=EL),
    'juguete': post('sp', 6, 11, 'punch', 'Dime que hoy es 6 sin decirlo.',
                    ['Papel de regalo hasta en el baño.', 'Juguete montado. Sobran tres tornillos.'],
                    un('1549465220-1a8b9238cd48', '1558060370-d644479cb6f7', '1596461404969-9ae70f2830c1', '1530325553241-4f6e7690cf36'),
                    'Te toca: dilo sin decirlo.', 'El mejor, gana.',
                    'Y el tíquet regalo, que nadie sabe dónde está.\n\nTe leemos en los comentarios. Pista: si has desayunado roscón, comido roscón y vas a cenar roscón, ya tienes la tuya.',
                    '#reyesmagos #6deenero #roscon #humor #socialperks', UNS, lang='es', accent=['6']),
    # Sowld
    'cake': post('sin', 1, 12, 'native', REELS['cake']['title'],
                 ['NASA built it|for 5 flights.', 'It flew 72.|On Mars.', 'Its team came in|for one last shift.'],
                 fr('cake', ('last', 29, '0.2,0,0.7,1'), ('last', 24, '0.25,0,0.75,1'), ('last', 19.5, '0.3,0,0.8,1'), ('last', 27, '0.25,0,0.75,1'), ('last', 85.5, '0.2,0,0.7,1')),
                 'Would you cry? Be honest.', 'Yes or no.',
                 "Ingenuity, the Mars helicopter. Last flight: 18 January 2024. On 16 April its team met one more time at NASA's Jet Propulsion Laboratory to read its data together. There was cake.\n\nTell us you have never said thank you to a machine. We won't believe you.",
                 '#mars #nasa #robotics #ingenuity #engineering', nasa('NASA/JPL', 'JPL-20240423-TECHf-0001-Ingenuity Last Downlink BRoll Reel'),
                 sources=['NASA JPL, 2024'], text_y=0.72, voice=AN),
    'dextre': post('sin', 2, 7, 'punch', "The space station's handyman is a robot.",
                   ['Its name is Dextre.', 'It fixes things outside.', 'Astronauts stay in. No suit needed.'],
                   [NASA.format(i) for i in ('iss067e356122', 'KSC-07pd2562', 'iss026e024414', 'iss066e078371', 'iss058e005961')],
                   'What would it fix at your place?', 'One word.',
                   'Two arms, built in Canada, flown up in 2008. People on the ground can drive it while the crew does something else, or sleeps.\n\nOurs would start with that kitchen drawer. And yours?',
                   '#robotics #space #iss #engineering #robot', nasa('NASA', 'iss067e356122', 'KSC-07pd2562', 'iss026e024414', 'iss066e078371', 'iss058e005961'),
                   sources=['NASA; Canadian Space Agency'], accent=['handyman']),
    'money': post('sin', 3, 3, 'native', 'Red flag: “We just need money.”',
                  ['Money for what?|Say it.', 'Green flag:|“We need three tests.”'],
                  un('1554768804-50c1e2b50a6e', '1554224155-6726b3ff858f', '1581091226825-a6a2a5aee158', '1581092160562-40aa08e78837'),
                  'What would you test first?', 'One line.',
                  'Money is not a plan. "Three tests, four months, then we know if it holds" is one.\n\nIt also makes the next question easier, because everybody knows what done looks like.\n\nGeneral advice, no magic. So: what is your next test?',
                  '#startups #founders #hardware #fundraising #europe', UNS, box='black', text_y=0.4),
    'grover': post('sin', 4, 12, 'native', REELS['grover']['title'],
                   ['5 weeks on the ice.', 'Freezing wind.|Tiny screws.', 'Then someone drove it|from Idaho.'],
                   fr('grover', ('grover', 3, '0.33,0,0.83,1'), ('grover', 41, '0.25,0,0.75,1'), ('grover', 93, '0.25,0,0.75,1'), ('grover', 127.5, '0.1,0,0.6,1'), ('grover', 136, '0.2,0,0.7,1')),
                   'Would you go?', 'Yes or no.',
                   'GROVER, spring 2013. Two students from Boise State University tested it at Summit Camp, on the Greenland ice sheet. By the end a professor could steer it by satellite, from Idaho.\n\nYour internship had worse coffee, but better weather.',
                   '#robotics #greenland #nasa #engineering #students', nasa('NASA Goddard', 'GSFC_20130708_GROVER_m11305_Greenland'),
                   sources=['NASA Goddard, 2013'], text_y=0.08, box='white', voice=AV),
    'almost': post('sin', 5, 6, 'native', REELS['almost']['title'],
                   ['Midnight.|One screw left over.', "It works.|Don't touch it."],
                   fr('almost', ('luna', 58, '0.35,0,0.85,1'), ('luna', 265, '0.35,0,0.85,1'), ('luna', 101, '0.35,0,0.85,1'), ('luna', 320, '0.25,0,0.75,1')),
                   'Who is almost done?', 'Send it to them.',
                   "The pit area of NASA's Lunabotics, Florida, May 2022. Student teams, home made Moon diggers, and a lot of zip ties.\n\nWe love every one of them. And we know exactly what time they went to bed.\n\nWhat is your record for \"five more minutes\"?",
                   '#robotics #engineering #lunabotics #students #robot', nasa('NASA Kennedy', 'KSC-20220523-MH-CSH01_0001-Lunabotics_Coverage-3305343'),
                   sources=['NASA Kennedy Space Center'], text_y=0.72, box='black', voice=AN),
    'wheel': post('sin', 6, 12, 'punch', 'A broken wheel made this robot famous.',
                  ['One wheel died. It dragged it.', 'The dirt underneath was white.', 'A clue to ancient water.'],
                  [KSC.format('KSC-03pd1051')] + [NASA.format(i) for i in ('PIA11990', 'PIA09491', 'PIA12002')] + [KSC.format('KSC-03pd1058')],
                  'What broke, and helped you?', 'Tell us below.',
                  'Spirit, on Mars. Its front right wheel quit in 2006, so it drove backwards and pulled it along like a suitcase. In 2007 that trench showed almost pure silica.\n\nA perfect rover would have rolled right over it.',
                  '#mars #nasa #robotics #science #engineering', nasa('NASA', 'KSC-03pd1051', 'PIA11990', 'PIA09491', 'PIA12002', 'KSC-03pd1058'),
                  sources=['NASA/JPL, Spirit rover'], accent=['broken']),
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
