#!/usr/bin/env python3
"""SocialPerks and Sowld, 1 January 2027: Reels (clipreel.py) and posts (europe_photo_item.py). Nothing is drawn here.

    python3 day2027-01-01.py <folder>          <name>.json for clipreel, <name>.post.json for the post
    python3 day2027-01-01.py <folder> frames   also cuts the still frames out of the clips in $CLIPS
"""
import json
import os
import subprocess
import sys
from pathlib import Path

D = '2027-01-01'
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


def shot(at, clip, t, x=0.5, y=0.5, z=1.0, speed=1, **k):
    return dict(at=at, clip=clip, speed=speed, path=[[0, x, y, z], [4, x, y, z + 0.05]], **{'from': t}, **k)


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
    'photos': reel('sp', "POV: last night's photos just arrived.", "POV: last night's|photos just arrived.", AV, [
        shot(0, 'm39786.mp4', 1.6, 0.52), shot('say:2-0.03', 'm51528.mp4', 3.4, 0.5), shot('say:3-0.03', 'm51536.mp4', 1.4, 0.88, speed=0.6),
        shot('say:4-0.03', 'm51533.mp4', 5.3, 0.55), shot('say:5-0.03', 'm51541.mp4', 26.0, 0.9), shot('say:6-0.03', 'm8741.mp4', 7.0, 0.35)],
        [line("Last night's photos just arrived.", pause=0.4),
         line('Photo one. Everyone looks great.', 'Photo 1.', 'Everyone|looks great.', voice=AN),
         line('Photo twelve. What was so funny?', 'Photo 12.', 'What was|so funny?', voice=AN),
         line("Photo thirty. He still can't breathe.", 'Photo 30.', "He still|can't breathe.", voice=AN),
         line('Photo fifty. Nobody remembers this one.', 'Photo 50.', 'Nobody remembers|this one.', voice=AN, style='accent', pause=0.45),
         line('Send this to whoever took them.')], 'Send this to|whoever took them.', 143),
    'resaca': reel('sp', 'In Spain, your hangover is a wave.', 'In Spain, your hangover|is a wave.', AN, [
        shot(0, 'm5016.mp4', 0.0, 0.45), shot('say:2-0.03', 'm50754.mp4', 0.8, 0.5), shot('say:3-0.03', 'm1090.mp4', 1.0, 0.5),
        shot('say:4-0.03', 'm1090.mp4', 14.0, 0.7), shot('say:5-0.03', 'm39780.mp4', 9.5, 0.33), shot('say:6-0.03', 'm2592.mp4', 1.0, 0.3), shot('say:7-0.03', 'm50754.mp4', 9.3, 0.76)],
        [line('In Spain, your hangover is a wave.', pause=0.35),
         line('The word is resaca.', 'The word is|“resaca”.', style='accent'),
         line("It's also what a wave does after it lands.", "It's also|what a wave does", 'after it lands.'),
         line('It goes back, and takes everything with it.', 'It goes back,', 'and takes everything|with it.'),
         line('Your voice. Your energy. Your plans.', 'Your voice.', 'Your energy.', 'Your plans.'),
         line('The cure? Sun, sunglasses, silence.', 'The cure?', 'Sun, sunglasses,|silence.', pause=0.45),
         line('Send this to someone who needs silence.')], 'Send this to someone|who needs silence.', 145),
    'newme': reel('sp', '“New year, new me.” It lasted two days.', '“New year,|new me.”', AV, [
        shot(0, 'm52088.mp4', 0.6, 0.6, grade='bright'), shot('say:2-0.03', 'm52112.mp4', 0.2, 0.52, grade='bright'), shot('say:3-0.03', 'm52097.mp4', 2.9, 0.45, grade='bright'),
        shot('say:4-0.03', 'm44008.mp4', 0.2, 0.5), shot('say:5-0.03', 'm44020.mp4', 1.2, 0.72), shot('say:6-0.03', 'm44009.mp4', 5.4, 0.6)],
        [line('New year, new me.', pause=0.4),
         line('January first. Big plans.', '1 January.', 'Big plans.', voice=AN),
         line('January second. Bigger plans.', '2 January.', 'Bigger plans.', voice=AN),
         line('January third. One message: pizza?', '3 January.', 'One message:|“Pizza?”', voice=AN, style='accent', pause=0.35),
         line('Same me. Very happy me.', 'Same me.', 'Very happy me.', pause=0.4),
         line('Tag the friend who sends that message.', voice=AN)], 'Tag the friend who|sends that message.', 147),
    'hand': reel('sin', "NASA's first picture of Mars was coloured by hand.", "NASA's first picture of Mars|was coloured by hand.", AN, [
        shot(0, 'marc.mp4', 54.0, 0.5), shot('say:2-0.03', 'marc.mp4', 9.0, 0.45), shot('say:3-0.03', 'marc.mp4', 18.5, 0.5),
        shot('say:4-0.03', 'marc.mp4', 62.5, 0.62), shot('say:5-0.03', 'marc.mp4', 45.0, 0.35), still('say:6-0.03', 'hand-frame.jpg', (0, 0.25, 0.5, 1.0), (4.0, 0.72, 0.5, 1.0)), shot('say:7-0.03', 'marc.mp4', 81.0, 0.5)],
        [line("NASA's first picture of Mars was coloured by hand.", pause=0.35),
         line('July 1965. A spacecraft sends numbers, not a photo.', 'July 1965.', 'A spacecraft|sends numbers,', 'not a photo.'),
         line("The computer is slow. The engineers can't wait.", 'The computer|is slow.', "The engineers|can't wait."),
         line('So they buy pastels.', 'So they|buy pastels.', style='accent'),
         line('And colour Mars by numbers, on the wall.', 'And colour Mars|by numbers,', 'on the wall.'),
         line('Today it hangs at NASA. In a frame.', 'Today it hangs|at NASA.', 'In a frame.', pause=0.5),
         line('Would you have waited?')], 'Would you|have waited?', 149),
    'chaos': reel('sin', 'First test: chaos. Then it flew on Mars.', 'First test: chaos.|Then it flew on Mars.', AV, [
        shot(0, 'heli.mp4', 17.5, 0.33), shot('say:2-0.03', 'heli.mp4', 37.4, 0.72), shot('say:3-0.03', 'heli.mp4', 70.5, 0.49, 0.75, 1.35),
        shot('say:4-0.03', 'heli.mp4', 163.5, 0.54), shot('say:5-0.03', 'flight1.mp4', 14.0, 0.5, 0.8, 2.0), shot('say:6-0.03', 'flight1.mp4', 34.5, 0.5, 0.8, 1.5), shot('say:7-0.03', 'heli.mp4', 218.0, 0.54)],
        [line('First test: chaos. Then it flew on Mars.', pause=0.35),
         line('December 2014. Nobody told it where to go.', 'December 2014.', 'Nobody told it|where to go.'),
         line('2016. Same room. Air as thin as on Mars.', '2016.', 'Same room.', 'Air as thin|as on Mars.'),
         line('2018. It climbs, it turns, it lands.', '2018.', 'It climbs, it turns,|it lands.'),
         line('April 2021. This is Mars.', 'April 2021.', 'This is Mars.', style='accent', pause=0.45, y=0.14),
         line('Five flights planned. Seventy two done.', '5 flights planned.', '72 done.', pause=0.45, y=0.14),
         line("What's your first test this year?")], "What's your|first test this year?", 151),
    'skate': reel('sin', 'NASA took a robot snake ice skating.', 'NASA took a robot snake|ice skating.', AN, [
        shot(0, 'eelsreel.mp4', 60.5, 0.55), shot('say:2-0.03', 'eels.mp4', 60.0, 0.35), shot('say:3-0.03', 'eelsreel.mp4', 294.0, 0.5),
        shot('say:4-0.03', 'eelsreel.mp4', 252.0, 0.5), shot('say:5-0.03', 'eelsreel.mp4', 303.0, 0.35), shot('say:6-0.03', 'eelsreel.mp4', 78.0, 0.6)],
        [line('NASA took a robot snake ice skating.', pause=0.35),
         line('A normal ice rink, in Pasadena.', 'A normal ice rink,', 'in Pasadena.'),
         line('Then a ski slope. No lift pass.', 'Then a ski slope.', 'No lift pass.'),
         line('Four metres long. A hundred kilos.', '4 metres long.', '100 kilos.'),
         line('The dream? The ice on a moon of Saturn.', 'The dream?', 'The ice on|a moon of Saturn.', style='accent', pause=0.45),
         line('Would you share the rink with it?')], 'Would you share|the rink with it?', 153),
}
REELS['photos']['hook'].update(y=0.74)
for n in ('hand', 'chaos', 'skate', 'resaca'):
    REELS[n]['hook'].update(size=84)


def px(*ids):
    return [PX.format(str(i).split('#')[0]) + ('#' + i.split('#')[1] if '#' in str(i) else '') for i in ids]


def pxc(*ids):
    return [dict(by='Pexels, photos ' + ', '.join(str(i).split('#')[0] for i in ids), license='Pexels licence')]



CERRADO = (29626516, 19787802, 39658462, 12919910)
VIVOS = (23495695, 3419651, 5716200, '8526713#crop=0.4,0.2,1,1', 4047832)
PLAN = (6954047, 5638748, 5638750, 5638816)
PROMISE = (3912369, 3861960, 31121900, 1181345, 33984280)
GIFT = (31862950, 40645008, 38709543, 6754854)

POSTS = {
    'photos': post('sp', 1, 4, 'native', REELS['photos']['title'],
                   ['Photo 1.|Everyone looks great.', 'Photo 12.|What was so funny?', "Photo 30.|He still can't breathe."],
                   fr('photos', ('m8741', 9.1, '0,0,0.62,1'), ('m51528', 5.8, '0.3,0,0.8,1'), ('m51536', 2.7, '0.5,0,1,1'), ('m51533', 7.5, '0.4,0,0.9,1'), ('m51541', 27.0, '0.5,0,1,1')),
                   'Send this to whoever took them.', 'They know what they did.',
                   'It is one in the afternoon. The chat has 84 new photos and you are in 11 of them, all from the same angle, all mid sentence.\n\nRule of the group: nobody deletes, nobody posts without asking, and the blurry one becomes the group picture.\n\nWho took yours?',
                   '#newyearsday #friends #groupchat #photos #socialperks', mix(39786, 8741, 51528, 51533, 51536, 51541), text_y=0.72, box='white', voice=AV),
    'cerrado': post('sp', 2, 12, 'punch', 'Hoy solo abre el bar que te quiere.',
                    ['Media ciudad con la persiana bajada.', 'Y de repente, una luz encendida.'],
                    px(*CERRADO), '¿Qué bar abre hoy en tu barrio?', 'Dilo aquí. Alguien lo está buscando.',
                    'Sales a por pan. No hay pan. Das la vuelta a la manzana con la cara de ayer y entonces la ves: la cafetera encendida y tres personas en silencio.\n\nHoy ese bar es un servicio público.\n\n¿Cuál está abierto cerca de ti? Déjalo escrito y salvas a un vecino.',
                    '#1deenero #añonuevo #bardebarrio #café #socialperks', pxc(*CERRADO), lang='es', accent=['te quiere.']),
    'resaca': post('sp', 3, 7, 'native', REELS['resaca']['title'],
                   ['The word is|“resaca”.', "It's also what a wave does|after it lands.", 'It goes back, and takes|everything with it.'],
                   fr('resaca', ('m5016', 1.7, '0.2,0,0.7,1'), ('m50754', 2.4, '0.25,0,0.75,1'), ('m1090', 4.8, '0.3,0,0.8,1'), ('m1090', 19.6, '0.45,0,0.95,1'), ('m50754', 9.7, '0.4,0,0.9,1')),
                   'Send this to someone who needs silence.', 'No voice notes today.',
                   'Same word for both. The sea does it all day, you do it on the first of January.\n\nSo nobody in Spain is a mess this morning. We are just water going back out.\n\nWhat do you call it in your language?',
                   '#spain #spanishwords #resaca #newyearsday #socialperks', mix(5016, 1090, 50754, 39780, 2592), sources=['RAE, Diccionario de la lengua española, “resaca”'], text_y=0.72, box='white', voice=AN),
    'vivos': post('sp', 4, 5, 'punch', '¿Qué superviviente de Nochevieja eres?',
                  ['1. Se acuerda de todo. Da miedo.', '2. Pregunta: «¿cómo volví a casa?»', '3. No contesta hasta el día 3.'],
                  px(*VIVOS), '¿1, 2 o 3?', 'Y etiqueta al que se acuerda de todo.',
                  'En cada grupo hay uno que hoy se levanta fresco, ha desayunado y tiene vídeos. Ese es el peligroso.\n\nTrátalo bien. Invítalo a un café. Lo que sabe no tiene precio.\n\n¿Con qué número has amanecido?',
                  '#añonuevo #resaca #nochevieja #amigos #socialperks', pxc(*VIVOS), lang='es', accent=['superviviente']),
    'newme': post('sp', 5, 12, 'native', REELS['newme']['title'],
                  ['2 January.|Bigger plans.', '3 January. One message:|“Pizza?”', 'Same me.|Very happy me.'],
                  fr('newme', ('m52088', 2.3, '0.35,0,0.85,1'), ('m52097', 3.5, '0.2,0,0.7,1'), ('m44008', 0.6, '0.2,0,0.7,1'), ('m44020', 1.9, '0.4,0,0.9,1'), ('m44009', 8.2, '0.3,0,0.8,1')),
                  'Tag the friend who sends that message.', 'You will say yes.',
                  'Nobody has ever answered “no, I have a plan” to a margherita with friends. The gym will be there on Monday. It is very patient.\n\nOur prediction: the message arrives on Sunday, around eight, with no hello.\n\nHow long does yours last?',
                  '#newyearnewme #pizza #friends #resolutions #socialperks', mix(52088, 52097, 52112, 44008, 44009, 44020), text_y=0.72, box='black', voice=AV),
    'plan': post('sp', 6, 6, 'native', 'Mándaselo a tu primer plan de 2027.',
                 ['Sin «a ver si|quedamos».', 'Con día, con hora|y con postre.'],
                 px(*PLAN), 'Escríbele: «¿el jueves?»', 'Solo eso. Ya está.',
                 'Tienes a alguien al que llevas desde octubre diciendo «tenemos que vernos». Los dos lo decís en serio. Ninguno pone fecha.\n\nHoy es el día perfecto: nadie trabaja, todos miran el móvil y nadie tiene excusa.\n\n¿Con quién lo estrenas?',
                 '#añonuevo #amigos #planes #cena #socialperks', pxc(*PLAN), lang='es', text_y=0.1, box='white'),
    # Sowld
    'hand': post('sin', 1, 12, 'native', REELS['hand']['title'],
                 ['A spacecraft sent numbers,|not a photo.', "The engineers|couldn't wait.", 'So they bought pastels.'],
                 fr('hand', ('marc', 55, '0.1,0,0.9,1'), ('marc', 10, '0.1,0,0.9,1'), ('marc', 19.5, '0.1,0,0.9,1'), ('marc', 64, '0.2,0,1,1')) + [S + 'hand-frame.jpg#crop=0.2,0,0.75,1'],
                 'Would you have waited?', 'Honest answers only.',
                 'Mariner 4, the first close look at Mars. The team at JPL printed the data on paper strips, picked a colour for each range of numbers and started.\n\nTheir drawing got on television before the official picture did.\n\nBest use of a coffee break in history?',
                 '#mars #nasa #mariner4 #engineering #robotics', nasa('NASA/JPL-Caltech', 'JPL-20250710-MARINRs-0001'),
                 sources=['NASA/JPL, First TV Image of Mars; Scientific American'], text_y=0.72, box='white', voice=AN),
    'snowman': post('sin', 3, 12, 'punch', "A robot spent New Year's Day with a snowman.",
                    ['1 January 2019. 6.6 billion kilometres away.', 'Mission control waited for one signal.', 'Everyone else wore a party hat.'],
                    [S + 'arrokoth-1.jpg#crop=0.1,0,0.9,1', S + 'arrokoth-2.jpg', NASA.format('NHQ201901010015').replace('orig', 'large'), NASA.format('NHQ201901010010').replace('orig', 'large'), NASA.format('NHQ201901010002').replace('orig', 'large')],
                    'Beat that party.', 'Where did you wake up today?',
                    "The robot is New Horizons. The snowman is Arrokoth, 36 km tall, the most distant thing a spacecraft has ever visited. The flyby was at 00:33 in Maryland, right after the toast.\n\nThe colours are real, a bit stronger than your eyes would see.\n\nBest place you ever were on 1 January?",
                    '#newhorizons #space #nasa #robotics #newyearsday', nasa('NASA/JHUAPL/SwRI; NASA/Bill Ingalls', 'Arrokoth', 'NHQ201901010015', 'NHQ201901010010', 'NHQ201901010002'),
                    sources=['NASA, New Horizons'], accent=['snowman.']),
    'promise': post('sin', 2, 5, 'native', 'Founders: pick one promise for 2027.',
                    ['1. Talk to ten customers|before building.', '2. Show the|ugly prototype.', "3. Say what|it can't do yet."],
                    px(*PROMISE), '1, 2 or 3?', 'Only one. That is the game.',
                    'Ten promises last until Tuesday. One can last until December.\n\nOurs is number 3. It is the hardest one to say out loud, and it starts the best conversations.\n\nGeneral advice, no magic. Which one is yours?',
                    '#founders #startups #hardware #robotics #europe', pxc(*PROMISE), box='black', text_y=0.1),
    'chaos': post('sin', 4, 13, 'native', REELS['chaos']['title'],
                  ['December 2014.|Nobody told it where to go.', '2018. It climbs,|it turns, it lands.', '5 flights planned.|72 done.'],
                  fr('chaos', ('heli', 20.5, '0,0,0.5,1'), ('heli', 38.5, '0.5,0,1,1'), ('heli', 168.0, '0.3,0,0.78,1'), ('flight1', 25, '0.3,0.3,0.7,0.95'), ('heli', 230, '0.3,0,0.78,1')),
                  "What's your first test this year?", 'It is allowed to be ugly.',
                  'Ingenuity, the Mars helicopter. The room is a vacuum chamber in California: they took out almost all the air to copy Mars.\n\nSix years from the first bounce to the first flight on another planet.\n\nKeep the video of your first test. You will want it later.',
                  '#ingenuity #mars #nasa #robotics #engineering', nasa('NASA/JPL-Caltech/ASU/MSSS', 'JPL-20220623-TECHf-0001', 'JPL-20210419-TECHf-0001'),
                  sources=['NASA/JPL'], text_y=0.1, box='white', voice=AV),
    'skate': post('sin', 5, 12, 'native', REELS['skate']['title'],
                  ['Then a ski slope.|No lift pass.', '4 metres long.|100 kilos.', 'The dream? The ice|on a moon of Saturn.'],
                  fr('skate', ('eelsreel', 63.0, '0.25,0,0.85,1'), ('eelsreel', 297.0, '0.25,0,0.75,1'), ('eelsreel', 255.0, '0.2,0,0.75,1'), ('eelsreel', 306.0, '0.1,0,0.65,1'), ('eelsreel', 81.0, '0.4,0,1,1')),
                  'Would you share the rink with it?', 'Yes or no.',
                  'Its name is EELS. It moves with screws all along its body, and the team needed real ice, so they went to the local rink.\n\nThe goal is Enceladus, where water shoots out through cracks. For now it is a prototype, not a mission.\n\nImagine being the ice rink guy that day.',
                  '#eels #robotics #nasa #enceladus #engineering', nasa('NASA/JPL-Caltech', 'JPL-20240508-EELSf-0001', 'JPL-20240508-EELSf-0002'),
                  sources=['NASA/JPL, EELS'], text_y=0.1, box='black', voice=AN),
    'gift': post('sin', 6, 11, 'punch', 'Tell me an engineer opened this gift.',
                 ['The warranty lasted nine minutes.', "One screw left over. We don't discuss it."],
                 px(*GIFT), 'What did you open first?', 'Screwdriver stories below.',
                 'It worked perfectly. That was the problem: you had no reason to look inside.\n\nNow it is in fourteen pieces on the kitchen table and somebody is asking when lunch is.\n\nIt will go back together. Almost all of it.',
                 '#engineering #maker #hardware #robotics #newyearsday', pxc(*GIFT), accent=['engineer']),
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
