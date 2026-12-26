#!/usr/bin/env python3
"""SocialPerks and Sowld, 8 January 2027: Reels (clipreel.py) and posts (europe_photo_item.py). Nothing is drawn here.

    python3 day2027-01-08.py <folder>          <name>.json for clipreel, <name>.post.json for the post
    python3 day2027-01-08.py <folder> frames   also cuts the still frames out of the clips in $CLIPS
"""
import json
import os
import subprocess
import sys
from pathlib import Path

D = '2027-01-08'
S = f'editorial/sources/{D}/'
ROOT = Path(__file__).resolve().parents[2] if 'days' in __file__ else Path('.')
NASA = 'https://images-assets.nasa.gov/image/{0}/{0}~orig.jpg'
KSC = NASA.replace('.jpg', '.JPG')  # older Kennedy photos
LIGHT = {}
AN, AV, EM = 'en-US-AndrewMultilingualNeural', 'en-US-AvaMultilingualNeural', 'en-US-EmmaMultilingualNeural'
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


SIGNS = '3 signs you found a real Barcelona bar: best SocialPerks list in OPTIMISATION.md (1 like, a tiny sample); numbered list of 24 December'
ASK = 'Ask one customer for honest feedback: best useful Sowld post in OPTIMISATION.md (1 like, a tiny sample); numbered list of 24 December'
PX = 'https://images.pexels.com/photos/{0}/pexels-photo-{0}.jpeg?auto=compress&w=1600'

REELS = {
    'dog': reel('sp', '“I missed you!” She means the dog.', '“I missed you!”', AV, [
        shot(0, 'm42715.mp4', 0.3, 0.34), shot('say:2-0.03', 'm42727.mp4', 9.0, 0.36), shot('say:3-0.03', 'm42719.mp4', 17.2, 0.34),
        shot('say:4-0.03', 'm42722.mp4', 3.0, 0.3), shot('say:5-0.03', 'm42735.mp4', 4.4), shot('say:6-0.03', 'm42725.mp4', 5.0, 0.6), shot('say:7-0.03', 'm42735.mp4', 9.0)],
        [line('I missed you so much!', pause=0.4),
         line('She means the dog.', 'She means|the dog.', voice=AN, y=0.83),
         line('You? You got a nod.', 'You?', 'You got a nod.', voice=AN),
         line('He gets a massage.', 'He gets a massage.', voice=AN),
         line("Who's the best boy?", "“Who's the|best boy?”", y=0.83),
         line('Not you.', 'Not you.', voice=AN, style='accent', pause=0.6, y=0.83),
         line('Send this to the friend who visits your dog.', voice=AN)], 'Send this to the friend|who visits your dog.', 221, grade='clean'),
    'news': reel('sp', "“I've got news.” Then she drinks her coffee.", "“I've got news.”", AV, [
        shot(0, 'm41863.mp4', 0.2), shot('say:2-0.03', 'm41814.mp4', 12.2, 0.42), shot('say:3-0.03', 'm41849.mp4', 5.6, 0.52),
        shot('say:4-0.03', 'm41864.mp4', 0.1, 0.5), shot('say:5-0.03', 'm41846.mp4', 12.4, 0.62), shot('say:6-0.03', 'm41813.mp4', 3.6, 0.6), shot('say:7-0.03', 'm41811.mp4', 4.6, 0.4)],
        [line("I've got news.", pause=0.5),
         line('Then she drinks her coffee. Slowly.', 'Then she drinks|her coffee.', 'Slowly.', voice=AN),
         line('A job? A baby? Are you moving?', '“A job?”', '“A baby?”', '“Are you moving?”', voice=EM),
         line('Wait. She has an egg.', 'Wait.', 'She has an egg.', voice=AN, pause=0.6),
         line('Okay. So.', '“Okay. So...”', pause=0.5),
         line('I bought a plant.', '“I bought a plant.”', style='accent', pause=0.7),
         line('Tag the friend who does this.', voice=AN)], 'Tag the friend|who does this.', 223),
    'onephoto': reel('sp', '“Just one photo.” She took forty.', '“Just one photo.”', AV, [
        shot(0, 'm51248.mp4', 1.0, 0.45), shot('say:2-0.03', 'm51235.mp4', 3.6, 0.45), shot('say:3-0.03', 'm51254.mp4', 0.6),
        shot('say:4-0.03', 'm51245.mp4', 6.6, 0.5), shot('say:5-0.03', 'm51236.mp4', 3.4, 0.42), shot('say:6-0.03', 'm51250.mp4', 8.0, 0.45), shot('say:7-0.03', 'm51247.mp4', 6.4, 0.45)],
        [line('Just one photo!', pause=0.4),
         line('That was number one. Of forty.', 'That was number 1.', 'Of 40.', voice=AN),
         line('Wait. My eyes were closed.', '“Wait.”', '“My eyes were closed.”'),
         line('Now a funny one.', '“Now a funny one.”'),
         line('The soup is cold.', 'The soup is cold.', voice=AN, pause=0.5),
         line('And she posts the first one.', 'And she posts...', 'the first one.', voice=AN, style='accent', pause=0.5),
         line('Send this to your photographer.', voice=AN)], 'Send this to|your photographer.', 225, grade='clean'),
    'fall': reel('sin', 'This is how falling from the Moon looks.', 'This is how falling|from the Moon looks.', AN, [
        shot(0, 'fall.mp4', 19.9, 0.34), shot('say:2-0.03', 'fall.mp4', 60.0, 0.62), shot('say:3-0.03', 'fall.mp4', 50.0, 0.3),
        shot('say:4-0.03', 'fall.mp4', 1.0, 0.16), shot('say:5-0.03', 'fall.mp4', 484.0, 0.35), shot('say:6-0.03', 'fall.mp4', 563.0, 0.45, speed=2), shot('say:7-0.03', 'fall.mp4', 640.0, 0.5), shot('say:8-0.03', 'fall.mp4', 655.0, 0.45)],
        [line('This is how falling from the Moon looks.'),
         line('Real window. Four people inside.', 'Real window.', '4 people inside.'),
         line('That glow is air, burning hot.', 'That glow is air.', 'Burning hot.', style='accent'),
         line('Almost forty thousand kilometres an hour.', 'Almost 40,000 km/h.'),
         line('First, two small parachutes.', 'First, 2 small|parachutes.'),
         line('Then, three big ones.', 'Then, 3 big ones.', pause=0.7),
         line('Ten days. Then the Pacific.', '10 days.', 'Then the Pacific.', pause=0.4),
         line('Window seat, or aisle?')], 'Window seat,|or aisle?', 227, grade='clean'),
    'drill': reel('sin', "This robot drills the Moon by blowing.", 'This robot drills|the Moon by blowing.', AV, [
        shot(0, 'lister.mp4', 27.4, 0.42), shot('say:2-0.03', 'lms.mp4', 2.0, 0.5), shot('say:3-0.03', 'lms.mp4', 7.0, 0.4, 0.3, 1.3),
        shot('say:4-0.03', 'lister.mp4', 29.0, 0.4, 0.4, 1.25), shot('say:5-0.03', 'lister.mp4', 20.0, 0.42), shot('say:6-0.03', 'lms.mp4', 40.0, 0.62), shot('say:7-0.03', 'lister.mp4', 33.0, 0.42)],
        [line('This robot drills the Moon by blowing.'),
         line("Real video. That's its shadow.", 'Real video.', "That's its shadow."),
         line('And that dot? You live there.', 'And that dot?', 'You live there.', style='accent'),
         line('It blows gas. The dust flies away.', 'It blows gas.', 'The dust flies away.'),
         line('The needle sinks. About a metre.', 'The needle sinks.', 'About 1 metre.'),
         line("Why? To take the Moon's temperature.", 'Why?', "To take the Moon's|temperature."),
         line('Warm, or cold? Take a guess.')], 'Warm, or cold?|Take a guess.', 229),
    'sew': reel('sin', "Someone sewed this spaceship's coat.", "Someone sewed|this spaceship's coat.", AN, [
        shot(0, 'sew.mp4', 19.95, 0.5, speed=0.8), shot('say:2-0.03', 'sew.mp4', 17.55, 0.6), shot('say:3-0.03', 'sew.mp4', 79.6, 0.3),
        shot('say:4-0.03', 'sew.mp4', 91.4, 0.5), shot('say:5-0.03', 'sew.mp4', 121.0, 0.5), shot('say:6-0.03', 'sew.mp4', 151.0, 0.5), shot('say:7-0.03', 'sew.mp4', 143.0, 0.5)],
        [line("Someone sewed this spaceship's coat."),
         line("It's going to Jupiter. It's cold there.", "It's going to Jupiter.", "It's cold there."),
         line('So first, paper patterns. Like a dress.', 'First, paper patterns.', 'Like a dress.'),
         line('Then a sewing machine. A normal one.', 'Then a sewing machine.'),
         line('Then they dress it. By hand.', 'Then they dress it.', 'By hand.'),
         line("Your grandma's job. Bigger client.", "Your grandma's job.", 'Bigger client.', style='accent', pause=0.5),
         line('Send this to someone who sews.')], 'Send this to|someone who sews.', 231),
}
for n in ('fall', 'drill', 'sew'):
    REELS[n]['hook'].update(size=88)


def pc(n, x0=None, x1=None):
    return PX.format(n) + (f'#crop={x0},0,{x1},1' if x0 is not None else '')


def gift(n, y0=0.08):
    return f'editorial/sources/2026-12-gifts/{n}.jpg#crop=0,{y0},1,{y0 + 0.703:.3f}'


PEX = [dict(by='Pexels', license='Pexels licence')]

POSTS = {
    'dog': post('sp', 1, 12, 'native', REELS['dog']['title'], ['You?|You got a nod.', 'He gets a massage.', "“Who's the best boy?”|Not you."],
                fr('dog', ('m42715', 1.0, '0.1,0,0.6,1'), ('m42719', 18.0, '0,0,0.5,1'), ('m42722', 5.0, '0.1,0,0.65,1'), ('m42725', 6.0, '0.25,0,0.75,1'), ('m42727', 10.0, '0.2,0,0.7,1')),
                'Send this to the friend who visits your dog.', 'You can sit down too, I guess.',
                "She drove forty minutes. She brought a present. It was a ball.\n\nShe has not asked how you are yet. She asked if he has been eating well.\n\nWe get it. We'd do the same.\n\nWhat's your dog's name? That's the only thing we want to know.",
                '#dog #doglovers #friends #dogsofinstagram #socialperks', mix(42715, 42719, 42722, 42725, 42727, 42735), text_y=0.76, box='white', voice=AV),
    'tortilla': post('sp', 2, 17, 'native', '5 errores que arruinan tu tortilla de patatas', [
                     ['Fuego demasiado fuerte.', 'Ponlo medio. La patata se hace despacio, no se dora.'],
                     ['Trozos enormes.', 'Láminas finas y parecidas. Así se hacen a la vez.'],
                     ['Echar el huevo y correr.', 'Mezcla con la patata y espera diez minutos.'],
                     ['Poner poco aceite.', 'La patata tiene que nadar. Luego lo cuelas y lo guardas.'],
                     ['Cortarla nada más salir.', 'Cinco minutos de reposo y no se rompe.']],
                     [pc(14941249), pc(4910221, 0.25, 0.78), pc(6636764), pc(4110237), pc(10432636, 0.4, 0.93), pc(25049048, 0.02, 0.55), pc(872400)],
                     '¿Con cebolla o sin cebolla?', 'Solo una respuesta. Te leemos.',
                     'Cinco ingredientes y mil formas de liarla.\n\nGuárdalo para esta noche y mándaselo a quien dice «la mía es la mejor».\n\nY si sale mal, siempre queda el bar de abajo: allí llevan años dándole la vuelta.\n\n¿Con cebolla o sin?',
                     '#tortilladepatatas #cocinaespañola #recetas #tapas #socialperks', PEX, gives='Can fix the five usual mistakes in the next Spanish omelette cooked at home.', model=SIGNS, lang='es', box='black', text_y=[0.8, 0.04, 0.8, 0.04, 0.8, 0.04, 0.8]),
    'news': post('sp', 3, 12, 'native', REELS['news']['title'], ['“A job? A baby?|Are you moving?”', 'Wait.|She has an egg.', '“I bought a plant.”'],
                 fr('news', ('m41863', 1.0), ('m41849', 7.0, '0.3,0,0.8,1'), ('m41864', 0.4), ('m41813', 4.6, '0.35,0,0.85,1'), ('m41811', 5.7, '0.2,0,0.7,1')),
                 'Tag the friend who does this.', "Ask about the plant. She's ready.",
                 "Two coffees, one breakfast and twenty minutes of silence. For a plant.\n\nIts name is Paco. It likes the window. There are already sixty photos of it.\n\nWe would still cancel everything to hear the news in person.\n\nWhat's the smallest news you ever announced like this?",
                 '#friends #brunch #coffee #bestfriend #socialperks', mix(41863, 41814, 41849, 41864, 41846, 41813, 41811), text_y=0.76, box='black', voice=AV),
    'valentin': post('sp', 4, 15, 'native', 'San Valentín cae en domingo: 5 cosas que preparar', [
                     ['Abre también a mediodía.', 'El lunes se madruga. Muchos preferirán comer.'],
                     ['Prepara más mesas de dos.', 'Separa las de cuatro y apunta cuántas salen.'],
                     ['Un plan para amigas.', 'No todo son parejas. También quieren celebrar.'],
                     ['Pregunta las alergias ahora.', 'En la reserva, no con el plato en la mesa.'],
                     ['Cena de regalo.', 'La pagan hoy y vienen el 14.']],
                     [pc(20154199), pc(8495947, 0.05, 0.58), pc(16051801), pc(6531477), pc(10934014), gift('es-cunada-open', 0.17), gift('es-cunada-closed', 0.12)],
                     '¿Lo dejas listo hoy?', 'Móntalo: trysocialperks.com',
                     'Faltan cinco semanas. Parece mucho, hasta que todo el mundo llama el mismo jueves.\n\nEl regalo lo vendes tú, desde un enlace o un QR: tu cliente te paga en el momento y la otra persona viene con todo pagado. Se monta en trysocialperks.com.\n\n¿Tú abres ese domingo a mediodía?',
                     '#restaurantes #sanvalentin #hosteleria #negociolocal #socialperks', PEX + [dict(by='SocialPerks, own 3D gift', license='own work')],
                     gives='A restaurant owner knows the five things to set up now for a Valentine that falls on a Sunday.', model=SIGNS, lang='es', box='bare', text_y=0.8,
                     cover='San Valentín cae|en domingo: 5 cosas|que preparar'),
    'onephoto': post('sp', 5, 12, 'native', REELS['onephoto']['title'], ['“Wait. My eyes|were closed.”', '“Now a funny one.”', 'She posts|the first one.'],
                     fr('onephoto', ('m51248', 4.8, '0.25,0,0.75,1'), ('m51254', 0.8), ('m51245', 7.6, '0.3,0,0.8,1'), ('m51250', 8.4, '0.2,0,0.7,1'), ('m51247', 8.4, '0.2,0,0.7,1')),
                     'Send this to your photographer.', 'She deserves the last dumpling.',
                     "Forty photos. Four poses. One bowl of cold ramen.\n\nAnd every group has the one behind the phone who says “done!” and has actually got a good one.\n\nBuy that friend dinner. A warm one.\n\nHow many photos do you take before you post?",
                     '#friends #ramen #foodie #photodump #socialperks', mix(51248, 51235, 51254, 51245, 51236, 51250, 51247), text_y=0.76, box='bare', voice=AV),
    'bcn': post('sp', 6, 17, 'native', '5 mistakes people make on their first Barcelona trip', [
                ['Phone down on the terrace table.', 'Look away for a second and it can be gone. Pocket.'],
                ['No ticket for the Sagrada Família.', 'They sell them online only. Book days before.'],
                ['One T-casual for two people.', 'Ten trips, one person. Each friend needs their own.'],
                ['Swimwear in the old town.', 'Fine by the beach. In the centre, it can be a fine.'],
                ['Eating only on La Rambla.', 'Turn a corner. Then turn another one. Now sit down.']],
                [pc(32422832), pc(7803363), pc(30823574), pc(13082273), pc(25185473), pc(19787802), pc(28826809)],
                'Which one did you make?', 'Save it for the friend who just booked.',
                "Nobody tells you these until it's too late, usually at the ticket machine.\n\nThe T-casual for zone 1 works on the train from the airport, but not at the two airport stops of metro L9.\n\nWhat would you add for a first trip?",
                '#barcelona #spain #traveltips #visitbarcelona #socialperks', PEX, gives='A first-time visitor avoids five mistakes with phones, tickets, transport, clothes and food in Barcelona.', model=SIGNS,
                sources=['TMB', 'Sagrada Família', 'Ajuntament de Barcelona'], lang='en', box='white', text_y=[0.76, 0.8, 0.76, 0.76, 0.04, 0.76, 0.04],
                cover='5 mistakes people make|on their first|Barcelona trip'),
    # Sowld
    'fall': post('sin', 1, 12, 'native', REELS['fall']['title'], ['That glow is air.|Burning hot.', 'First, 2 small|parachutes.', 'Then, 3 big ones.'],
                 fr('fall', ('fall', 21.0, '0.1,0,0.6,1'), ('fall', 51.9, '0.15,0,0.65,1'), ('fall', 486.0, '0.1,0,0.6,1'), ('fall', 598.0, '0.1,0,0.6,1'), ('fall', 646.0, '0,0,0.5,1')),
                 'Window seat, or aisle?', 'Four people had the window.',
                 "10 April 2026. Artemis II comes home from the Moon with four astronauts, at almost 40,000 km/h. This is the real view from the pilot's window.\n\nThe film lasts about twelve minutes. We kept the best seconds.\n\nWould you look, or close your eyes?",
                 '#artemis #nasa #moon #space #engineering', nasa('NASA', 'GP011149'), sources=['NASA', 'AP'], text_y=0.76, box='white', voice=AN),
    'tools': post('sin', 2, 15, 'native', '6 tools to buy before your first robot', [
                  ['A multimeter.', 'It tells you why nothing happens. Usually, the battery.'],
                  ['A full set of hex keys.', 'Robots are held together by tiny hexagons.'],
                  ['Safety glasses.', 'Before the first cut, not after it.'],
                  ['A soldering iron.', 'Twisted wires work until the robot moves.'],
                  ['Good wire cutters.', 'Kitchen scissors are for the kitchen.'],
                  ['A caliper.', 'Measure the hole. Then order the screw.']],
                  [pc(12657532, 0.35, 0.88), pc(6349399, 0.02, 0.55), pc(36694136, 0.45, 0.98), pc(9242279, 0.2, 0.73), pc(7639432, 0.47, 1), pc(6412540, 0.2, 0.73), pc(36003972), pc(3855334, 0.2, 0.73)],
                  'Which one do you always lose?', 'We bet on the hex key.',
                  "You don't need a lab. You need six things and a table nobody else uses.\n\nSave this before you order motors: the motor is no use if you can't measure it, cut the wire or turn the screw.\n\nWhat would you put seventh?",
                  '#robotics #maker #tools #electronics #engineering', PEX, gives='A beginner knows the six basic tools to buy first, and what each one saves them from.', model=ASK, lang='en', box='black',
                  text_y=[0.76, 0.8, 0.04, 0.8, 0.8, 0.8, 0.8, 0.8]),
    'drill': post('sin', 3, 7, 'native', REELS['drill']['title'], ["That's its shadow.|And that dot is Earth.", 'It blows gas.|The dust flies away.', "It takes|the Moon's temperature."],
                  fr('drill', ('lister', 29.0, '0,0,0.8,1'), ('lms', 7.0, '0.1,0,0.9,1'), ('lister', 21.0, '0,0,0.8,1'), ('lms', 42.0, '0.2,0,1,1'), ('lister', 34.0, '0,0,0.8,1')),
                  'Warm, or cold? Take a guess.', 'Write it before you look it up.',
                  "March 2025, Mare Crisium. The lander Blue Ghost carries LISTER, a NASA drill that works with gas: it blows the dust away and a thin probe goes down.\n\nWhen NASA showed this film it was about one metre deep. It was designed to reach three.\n\nVideo courtesy of Firefly Aerospace.",
                  '#moon #nasa #robotics #space #engineering', nasa('NASA / Firefly Aerospace', 'vns_argus_9_lister-video-dynamic.0013', 'LMS_CLPS_BROLL'), sources=['NASA'], text_y=0.76, box='bare', voice=AV),
    'pilot': post('sin', 4, 14, 'native', '5 signs your pilot customer will never buy', [
                  ['They never ask the price.', 'So you ask: “What would this be worth to you?”'],
                  ['You only ever meet one person.', 'Ask who signs. Then invite them to the next test.'],
                  ['The date keeps moving.', '“After the summer” is not a date. Ask for a day.'],
                  ['Nobody asks who will fix it.', 'People who plan to keep it ask that first.'],
                  ['The pilot is free. Forever.', 'Send a small invoice. The answer tells you everything.']],
                  [pc(34207362, 0.3, 0.83), pc(5900187, 0.35, 0.88), pc(5483245, 0.3, 0.83), pc(8581118, 0.25, 0.78), pc(9242911, 0.25, 0.78), pc(6684775, 0.2, 0.73), pc(34207364, 0.25, 0.78)],
                  'How many did you count?', 'Send it to your co-founder. Gently.',
                  "They love it. They say it in every meeting. And nothing ever gets signed.\n\nOne sign is normal. Three, and you are building a free toy for somebody else's demo day.\n\nWhich question do you ask first?",
                  '#startups #founders #hardware #sales #robotics', PEX, gives='A founder can tell in five checks whether a pilot will become a sale, and what to ask next.', model=SIGNS, lang='en', box='white', text_y=[0.04, 0.8, 0.8, 0.8, 0.8, 0.8, 0.8]),
    'sew': post('sin', 5, 7, 'native', REELS['sew']['title'], ["It's going to Jupiter.|It's cold there.", 'Paper patterns.|Like a dress.', "Your grandma's job.|Bigger client."],
                fr('sew', ('sew', 20.4, '0.25,0,0.75,1'), ('sew', 18.4, '0.4,0,0.9,1'), ('sew', 80.4, '0,0,0.5,1'), ('sew', 152.5, '0.25,0,0.75,1'), ('sew', 144.0, '0.25,0,0.75,1')),
                'Send this to someone who sews.', 'They could work in space.',
                "Europa Clipper is on its way to Jupiter, wearing blankets cut and sewn at NASA's Jet Propulsion Laboratory. The room is called the Shield Shop.\n\nThin shiny layers, paper patterns, a sewing machine and very patient hands.\n\nWho taught you to sew on a button?",
                '#nasa #sewing #europaclipper #space #engineering', nasa('NASA/JPL-Caltech', 'JPL-20231206-CLIPPRf-0001'), sources=['NASA/JPL'], text_y=0.76, box='black', voice=AN),
    'home': post('sin', 6, 15, 'native', '5 things at home that NASA helped create', [
                 ['The camera in your phone.', 'In the 1990s NASA needed tiny cameras for spacecraft.'],
                 ['Memory foam.', 'Made for safer aircraft seats. Now you sleep on it.'],
                 ['An ingredient in baby milk.', 'It began with research on algae for long space trips.'],
                 ["Glasses that don't scratch easily.", 'One early coating came from a NASA water filter project.'],
                 ['The shiny emergency blanket.', 'The same idea keeps spacecraft from freezing.']],
                 ['https://images-assets.nasa.gov/image/S84-27031/S84-27031~large.jpg#crop=0.15,0,0.95,1', pc(41268579, 0.1, 0.63), pc(7298235, 0.1, 0.63), pc(17677950, 0.05, 0.58), pc(12353761, 0.2, 0.73), pc(6144433),
                  'https://images-assets.nasa.gov/image/iss073e0299808/iss073e0299808~large.jpg#crop=0.2,0,0.73,1'],
                 'And Velcro? Not NASA.', 'Tang and Teflon neither. Three famous myths.',
                 "Go space, get a better pillow. NASA calls these “spinoffs” and prints a whole magazine about them.\n\nNone of them was the plan. Someone solved a space problem, and somebody else took it home.\n\nHow many of the five do you own?",
                 '#nasa #inventions #space #engineering #technology', PEX + [dict(by='NASA: S84-27031, iss073e0299808', license='NASA media, public domain')], sources=['NASA Spinoff'],
                 gives='Can name five everyday things with NASA research behind them, and three famous ones that are myths.', model=ASK, lang='en', box='bare', text_y=[0.76, 0.8, 0.8, 0.8, 0.04, 0.8, 0.8]),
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
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', f"{os.environ['CLIPS']}/{clip}.mp4", '-frames:v', '1', '-q:v', '3', str(ROOT / S / f)], check=True)
