#!/usr/bin/env python3
"""SocialPerks and Sowld, 2 January 2027: Reels (clipreel.py) and posts (europe_photo_item.py). Nothing is drawn here.

    python3 day2027-01-02.py <folder>          <name>.json for clipreel, <name>.post.json for the post
    python3 day2027-01-02.py <folder> frames   also cuts the still frames out of the clips in $CLIPS
"""
import json
import os
import subprocess
import sys
from pathlib import Path

D = '2027-01-02'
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
    'split': reel('sp', "“Let's split the bill.” You had water.", "“Let's split|the bill.”", AV, [
        shot(0, 'm44011.mp4', 10.9, 0.45), shot('say:2-0.03', 'm42982.mp4', 0.2, 0.82, grade='bright'), shot('say:3-0.03', 'm42775.mp4', 6.6, 0.5),
        shot('say:4-0.03', 'm44015.mp4', 0.9, 0.56), shot('say:5-0.03', 'm42161.mp4', 2.6, 0.32), shot('say:6-0.03', 'm51644.mp4', 8.6, 0.55), shot('say:7-0.03', 'm51238.mp4', 4.6, 0.72)],
        [line("Let's split the bill.", voice=AN, pause=0.4),
         line('You had water.', 'You had water.'),
         line('He had the wine.', 'He had the wine.'),
         line('And the pizza.', 'And the pizza.'),
         line('And half of your dessert.', 'And half|of your dessert.', pause=0.4),
         line('But sure. Same price for everyone.', 'But sure.', 'Same price|for everyone.', style='accent', pause=0.45),
         line('Send this to the friend who always says it.')], 'Send this to the friend|who always says it.', 157),
    'dance': reel('sp', "“I don't dance.” Two songs later.", "“I don't dance.”", AV, [
        shot(0, 'm43992.mp4', 4.6, 0.78), shot('say:2-0.03', 'm350.mp4', 1.0, 0.45), shot('say:3-0.03', 'm42299.mp4', 2.2, 0.45),
        shot('say:4-0.03', 'm40367.mp4', 7.6, 0.47), shot('say:5-0.03', 'm46896.mp4', 2.4, 0.5, grade='bright'), shot('say:6-0.03', 'm42299.mp4', 6.2, 0.44)],
        [line("I don't dance.", pause=0.45),
         line('Song one. Only the shoulders.', 'Song 1.', 'Only|the shoulders.', voice=AN),
         line('Song two. Oh no. She knows this one.', 'Song 2.', 'Oh no.', 'She knows|this one.', voice=AN),
         line('Please give her some space.', 'Please give her|some space.', voice=AN, style='accent'),
         line("It's four in the morning. She's not leaving.", "It's 4|in the morning.", "She's not leaving.", voice=AN, pause=0.4),
         line("Tag the friend who doesn't dance.")], "Tag the friend|who doesn't dance.", 159),
    'cat': reel('sin', 'NASA beamed a cat video across space.', 'NASA beamed a cat video|across space.', AN, [
        dict(at=0, clip='dsoc.mp4', path=[[0, 0.37, 0.5, 1.0], [1.0, 0.37, 0.5, 1.0], [1.8, 0.6, 0.5, 1.03]], **{'from': 12.9}), shot('say:2-0.03', 'dsoc.mp4', 31.3, 0.34), shot('say:3-0.03', 'dsoc2.mp4', 22.6, 0.5),
        shot('say:4-0.03', 'dsoc.mp4', 22.6, 0.74), shot('say:5-0.03', 'dsoc.mp4', 111.5, 0.88), shot('say:6-0.03', 'dsoc.mp4', 88.6, 0.62), shot('say:7-0.03', 'dsoc.mp4', 148.6, 0.55)],
        [line('NASA beamed a cat video across space.', pause=0.35),
         line('December 2023. The star is called Taters.', 'December 2023.', 'The star|is called Taters.'),
         line('It came from a spacecraft, 31 million kilometres away.', 'It came from|a spacecraft,', '31 million|kilometres away.'),
         line('By laser. In 101 seconds.', 'By laser.', 'In 101 seconds.'),
         line('Then the telescope sent it to the lab, over the internet.', 'Then the telescope|sent it to the lab,', 'over the internet.'),
         line('That was the slow part.', 'That was|the slow part.', style='accent', pause=0.5),
         line('Which video would you send?')], 'Which video|would you send?', 161),
    'florida': reel('sin', "This isn't the Moon. It's Florida.", "This isn't the Moon.|It's Florida.", AV, [
        shot(0, 'ipex.mp4', 43.0, 0.48, 0.5, 1.3), shot('say:2-0.03', 'ipex.mp4', 94.5, 0.4), shot('say:3-0.03', 'ipex.mp4', 239.5, 0.33),
        shot('say:4-0.03', 'ipex.mp4', 107.2, 0.45), shot('say:5-0.03', 'ipex.mp4', 125.0, 0.6), shot('say:6-0.03', 'ipex.mp4', 303.6, 0.55), shot('say:7-0.03', 'ipex.mp4', 116.5, 0.42)],
        [line("This isn't the Moon. It's Florida.", pause=0.35),
         line('The dust is fake. The dark is a curtain.', 'The dust is fake.', 'The dark|is a curtain.'),
         line('The sun is a very big lamp.', 'The sun is|a very big lamp.'),
         line('But the robot is real.', 'But the robot|is real.', style='accent'),
         line('It digs with two spinning drums.', 'It digs with|two spinning drums.'),
         line('The dream? Ten tonnes of real Moon.', 'The dream?', '10 tonnes|of real Moon.', pause=0.45),
         line('Did it fool you?')], 'Did it|fool you?', 163),
}
REELS['split']['hook'].update(y=0.74)
for n in ('cat', 'florida'):
    REELS[n]['hook'].update(size=84)


def px(*ids):
    return [PX.format(str(i).split('#')[0]) + ('#' + i.split('#')[1] if '#' in str(i) else '') for i in ids]


def pxc(*ids):
    return [dict(by='Pexels, photos ' + ', '.join(str(i).split('#')[0] for i in ids), license='Pexels licence')]



WAITER = ('36799163#crop=0.2,0,0.85,1', 1398266, 3951672, 5332487, 4921156)
TABLE = (16051801, 10428139, 19343312, 14565658, 41550843)
REYES = ('11012494#crop=0,0.24,1,1', 6333152, 10326691, 9461261)
SAT = (35290683, 31869847, 8560279, 4047903)
LARGE = NASA.replace('~orig', '~large')  # some NASA pictures only have the original

POSTS = {
    'camarero': post('sp', 2, 14, 'native', '3 frases que todo camarero ha oído hoy.',
                     ['«¿La cocina|sigue abierta?»', '«Somos cuatro.|Bueno, siete.»', '«¿Nos cobras|por separado?»'],
                     px(*WAITER), '¿Cuál es la peor?', 'Camareros, os leemos.',
                     'Son las cuatro y cuarto, la plancha está fría y entra alguien con una sonrisa: «solo picar algo».\n\nNo somos inocentes. La de «somos cuatro, bueno, siete» la hemos dicho todos.\n\nHoy, al pedir la cuenta, di «gracias» mirando a los ojos. Y cuéntanos la mejor que has oído.',
                     '#camareros #hosteleria #bares #restaurantes #socialperks', pxc(*WAITER), lang='es', text_y=0.7, box='white'),
    'split': post('sp', 3, 12, 'native', REELS['split']['title'],
                  ['He had the wine.|And the pizza.', 'And half|of your dessert.', 'But sure. Same price|for everyone.'],
                  fr('split', ('m44011', 11.0, '0.2,0,0.7,1'), ('m44015', 1.8, '0.3,0,0.8,1'), ('m42161', 4.3, '0.05,0,0.55,1'), ('m51644', 9.6, '0.3,0,0.8,1'), ('m51238', 5.0, '0.5,0,1,1')),
                  'Send this to the friend who always says it.', 'They still owe you a dessert.',
                  'It is never the one who had water. It is always the one waving for a second bottle.\n\nNobody says a word, everybody does the maths in silence, and you pay for a pizza you only smelled.\n\nSplit it equally or pay for what you had? Choose a side.',
                  '#splitthebill #friends #dinner #foodie #socialperks', mix(44011, 42982, 42775, 44015, 42161, 51644, 51238), text_y=0.72, box='white', voice=AV),
    'mesa': post('sp', 4, 5, 'punch', 'Pick a table. It says a lot about you.',
                 ['1. The window: you came to watch people.', '2. The dark corner: you came to gossip.', "3. Outside, in January: you're from here."],
                 px(*TABLE), '1, 2 or 3?', "Tag who's sitting with you.",
                 'There is a fourth type: the one who walks past six empty tables, sits down, looks around and says “should we move?”\n\nWe love that person. We also know their coat never leaves their shoulders.\n\nWhich table is yours?',
                 '#restaurants #friends #barcelona #foodie #socialperks', pxc(*TABLE), accent=['a lot']),
    'dance': post('sp', 5, 12, 'native', REELS['dance']['title'],
                  ['Song 1.|Only the shoulders.', 'Song 2. Oh no.|She knows this one.', 'Please give her|some space.'],
                  fr('dance', ('m43992', 5.2, '0.5,0,1,1'), ('m350', 2.9, '0.15,0,0.65,1'), ('m42299', 2.6, '0.25,0,0.75,1'), ('m40367', 8.8, '0.2,0,0.75,1'), ('m42299', 7.9, '0.1,0,0.6,1')),
                  "Tag the friend who doesn't dance.", 'We have videos.',
                  'She came “for one drink”. She said her feet hurt. She asked for a chair.\n\nThen the first two seconds of that song, and she handed you her bag without looking at you.\n\nWhat is the song that does this to you? Name it.',
                  '#saturdaynight #dancing #friends #party #socialperks', mix(43992, 350, 42299, 40367, 46896), text_y=0.72, box='black', voice=AV),
    'reyes': post('sp', 6, 4, 'native', 'POV: quedan 4 días y cero regalos.',
                  ['Tu madre: «este año|no hace falta nada».', 'Traducción:|sí hace falta.'],
                  px(*REYES), '¿Quién sigue a cero?', 'Confiesa. No estás solo.',
                  'Has abierto once pestañas. Has mirado unos calcetines durante ocho minutos. Has escrito «¿qué le compramos a mamá?» y nadie contesta.\n\nPista: lleva meses pidiéndote lo mismo. Que vayáis a comer juntos, sin prisa y sin móvil.\n\n¿Cuántos te faltan?',
                  '#reyes #reyesmagos #regalos #familia #socialperks', pxc(*REYES), lang='es', text_y=0.7, box='black'),
    # Sowld
    'cat': post('sin', 1, 12, 'native', REELS['cat']['title'],
                ['December 2023. The star|is called Taters.', '31 million kilometres.|101 seconds.', 'Then the internet|was the slow part.'],
                fr('cat', ('dsoc', 14.3, '0.3,0,0.85,1'), ('dsoc', 32.6, '0.15,0,0.7,1'), ('dsoc', 23.4, '0.45,0,1,1'), ('dsoc', 89.5, '0.47,0,0.97,1'), ('dsoc', 149.0, '0.3,0,0.85,1')),
                'Which video would you send?', 'The whole galaxy is watching.',
                'The test was a new laser link on the Psyche spacecraft. They could have sent a chart. They sent an orange cat chasing a laser dot, so the laser carried a laser.\n\nTaters belongs to somebody on the team. Best employee of the month ever?',
                '#nasa #cats #space #engineering #robotics', nasa('NASA/JPL-Caltech', 'JPL-20231218-DSOCf-0001', 'JPL-20250918-PSYCHEf-0001'),
                sources=['NASA/JPL, 18 December 2023; NPR'], text_y=0.72, box='white', voice=AN),
    'luna': post('sin', 2, 12, 'punch', 'On 2 January, a robot missed the Moon.',
                 ['1959. Luna 1 aimed for a direct hit.', 'It missed by about 6,000 km.', "So it went around the Sun. It's still there."],
                 [LARGE.format('iss060e008815') + '#crop=0.28,0,0.72,0.75', LARGE.format('iss074e0431854') + '#crop=0.2,0.2,0.8,0.8', LARGE.format('iss072e364168') + '#crop=0.3,0,0.85,1', LARGE.format('GSFC_20171208_Archive_e000790'), NASA.format('PIA18142') + '#crop=0,0,1,0.92'],
                 'Best miss in history?', 'Tell us your most useful mistake.',
                 'The Soviet team wanted to crash into the Moon. A timing error sent the probe past it, and it became the first machine ever to orbit the Sun.\n\nThey renamed it “Dream”. That is how you handle a failed test.\n\nWhat went wrong for you, and turned out better?',
                 '#onthisday #space #moon #engineering #robotics', nasa('NASA; NASA/SDO', 'iss060e008815', 'iss074e0431854', 'iss072e364168', 'e000790', 'PIA18142'),
                 sources=['NASA, Luna 1'], accent=['missed']),
    'snow': post('sin', 3, 12, 'native', 'On Mars, snowflakes are cubes.',
                 ["They're dry ice,|not water.", 'Smaller than the width|of a hair.', 'No camera has ever|filmed one falling.'],
                 [NASA.format(i) for i in ('PIA26517', 'PIA17636', 'PIA18832', 'PIA22870', 'PIA22349')],
                 'Snowball fight on Mars?', 'Yes or no. Bring gloves.',
                 'It only falls in the coldest places, at the poles, at night, under clouds. Our robots would not survive there, so scientists worked out the shape from the way dry ice freezes.\n\nThe white in these pictures is real Martian frost and ice, seen from orbit.',
                 '#mars #snow #nasa #space #robotics', nasa('NASA/JPL-Caltech/University of Arizona', 'PIA26517', 'PIA17636', 'PIA18832', 'PIA22870', 'PIA22349'),
                 sources=['NASA/JPL, Winter Wonderland on Mars, 2022'], text_y=0.1, box='white'),
    'florida': post('sin', 4, 12, 'native', REELS['florida']['title'],
                    ['The dust is fake.|The sun is a lamp.', 'But the robot|is real.', 'It digs with|two spinning drums.'],
                    fr('florida', ('ipex', 44.0, '0.25,0.1,0.75,0.9'), ('ipex', 241.0, '0.05,0,0.65,1'), ('ipex', 108.0, '0.15,0,0.75,1'), ('ipex', 127.0, '0.3,0,0.9,1'), ('ipex', 305.0, '0.3,0,0.9,1')),
                    'Did it fool you?', 'Be honest.',
                    'Kennedy Space Center has a room with fake Moon soil, big rocks and one blinding light, because on the Moon the shadows are the real enemy.\n\nThe robot is IPEx, a digger of about 30 kg. Ten tonnes is the goal, not a result.\n\nWhat gave it away?',
                    '#moon #robotics #nasa #engineering #hardware', nasa('NASA', 'KSC-20240830-MH-GEB01-0001'),
                    sources=['NASA, IPEx'], text_y=0.1, box='black', voice=AV),
    'parcels': post('sin', 5, 12, 'punch', 'A robot left ten parcels on Mars.',
                    ['Dropped one by one, like a courier.', 'Inside: rock, dust and Martian air.', 'Nobody has come to collect them.'],
                    [LARGE.format('PIA25681') + '#crop=0.35,0.1,1,1', NASA.format('PIA25340'), LARGE.format('PIA25738') + '#crop=0,0,0.3,1', LARGE.format('PIA25736') + '#crop=0.3,0.05,0.9,0.95', LARGE.format('PIA25663') + '#crop=0.6,0,1,1'],
                    'Sorry, you were out.', 'What would you order from Mars?',
                    'Perseverance put ten sample tubes on the ground between December 2022 and January 2023, as a backup, and photographed each one like a delivery driver.\n\nThe mission to bring them home lost its money. So they wait, in the cold, very patiently.',
                    '#mars #perseverance #nasa #robotics #space', nasa('NASA/JPL-Caltech/MSSS', 'PIA25681', 'PIA25340', 'PIA25738', 'PIA25736', 'PIA25663'),
                    sources=['NASA/JPL; The Planetary Society'], accent=['ten parcels']),
    'sabado': post('sin', 6, 9, 'native', 'Saturday, 2 January: laptop or sofa?',
                   ['Laptop: “just one email.”|Four hours later.', 'Sofa: your best idea|shows up here.'],
                   px(*SAT), 'No middle. Choose.', "“Laptop on the sofa” doesn't count.",
                   'Every founder says they rested over the holidays. Every founder also has a screwdriver in their pyjama pocket.\n\nWe are not judging. The bug you chased for three weeks usually gives up while you are looking at the ceiling.\n\nWhere are you reading this?',
                   '#founders #startups #hardware #engineering #weekend', pxc(*SAT), box='black', text_y=0.1),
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
