#!/usr/bin/env python3
"""SocialPerks and Sowld, 7 January 2027: Reels (clipreel.py) and posts (europe_photo_item.py). Nothing is drawn here.

    python3 day2027-01-07.py <folder>          <name>.json for clipreel, <name>.post.json for the post
    python3 day2027-01-07.py <folder> frames   also cuts the still frames out of the clips in $CLIPS
"""
import json
import os
import subprocess
import sys
from pathlib import Path

D = '2027-01-07'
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


SIGNS = '3 signs you found a real Barcelona bar: best SocialPerks list in OPTIMISATION.md (1 like, a tiny sample); numbered list of 24 December'
ASK = 'Ask one customer for honest feedback: best useful Sowld post in OPTIMISATION.md (1 like, a tiny sample); numbered list of 24 December'
PX = 'https://images.pexels.com/photos/{0}/pexels-photo-{0}.jpeg?auto=compress&w=1600'

REELS = {
    'ready': reel('sp', "“I'm ready.” She's still in a towel.", "“I'm ready.”", AV, [
        shot(0, 'm51177.mp4', 3.0, 0.66), shot('say:2-0.03', 'm51177.mp4', 9.0, 0.66), shot('say:3-0.03', 'm52057.mp4', 1.0, 0.3),
        shot('say:4-0.03', 'm40585.mp4', 3.5, 0.45), shot('say:5-0.03', 'm42733.mp4', 12.0, 0.2), shot('say:6-0.03', 'm4573.mp4', 1.6, 0.7), shot('say:7-0.03', 'm52042.mp4', 4.0, 0.5)],
        [line("I'm ready!", pause=0.45),
         line("She's still in a towel.", "She's still|in a towel.", voice=AN),
         line('Table at nine. It is ten to nine.', 'Table at 9.', "It's 8:50.", voice=AN),
         line('Just the eyes. Two minutes.', '“Just the eyes.”', '“2 minutes.”'),
         line('Earrings. No, the other ones.', '“Earrings.”', '“No, the other ones.”'),
         line("I'm not wearing this. Start again.", "“I'm not wearing this.”", 'Start again.', style='accent', pause=0.45),
         line('Send this to her. She is almost ready.', voice=AN)], "Send this to her.|She's almost ready.", 201, grade='clean'),
    'looking': reel('sp', "“I'm only looking.” The courier knows her name.", "“I'm only looking.”", AV, [
        shot(0, 'm42133.mp4', 6.9, 0.55, 0.45, 1.12), shot('say:2-0.03', 'm42123.mp4', 4.0, 0.8), shot('say:3-0.03', 'm42136.mp4', 6.0),
        shot('say:4-0.03', 'm31155.mp4', 4.6, 0.42), shot('say:5-0.03', 'm42130.mp4', 5.7, 0.33), shot('say:6-0.03', 'm42125.mp4', 2.3, 0.4), shot('say:7-0.03', 'm42122.mp4', 9.6, 0.8)],
        [line("I'm only looking.", pause=0.45),
         line('First day of the sales. Midnight.', 'First day|of the sales.', 'Midnight.', voice=AN),
         line('One lamp. Fifty percent off.', '“One lamp.”', '“50% off.”'),
         line('Three days later. Knock knock.', '3 days later.', 'Knock, knock.', voice=AN),
         line('The courier knows her name.', 'The courier|knows her name.', voice=AN, style='accent'),
         line("And the box? It's not the lamp.", 'And the box?', "It's not the lamp.", voice=AN, pause=0.45),
         line('Tag the one who was only looking.', voice=AN)], 'Tag the one who|was “only looking”.', 203),
    'fries': reel('sp', "“I'm not hungry.” Hide your fries.", "“I'm not hungry.”", AV, [
        shot(0, 'm3537.mp4', 9.0, 0.3), shot('say:2-0.03', 'm3533.mp4', 2.2, 0.1), shot('say:3-0.03', 'm3539.mp4', 4.6, 0.55),
        shot('say:4-0.03', 'm3549.mp4', 1.0), shot('say:5-0.03', 'm3533.mp4', 7.6, 0.6), shot('say:6-0.03', 'm372.mp4', 5.2, 0.45), shot('say:7-0.03', 'm3537.mp4', 1.0, 0.75)],
        [line("I'm not hungry.", pause=0.45),
         line('Hide your fries.', 'Hide your fries.', voice=AN),
         line('Just one. To taste.', '“Just one.”', '“To taste.”'),
         line('That was eleven.', 'That was eleven.', voice=AN, style='accent'),
         line('Are you going to finish that?', '“Are you going|to finish that?”'),
         line('Yes. I was.', 'Yes.', 'I was.', voice=AN, pause=0.5),
         line('Send this to your fries thief.', voice=AN)], 'Send this to|your fries thief.', 205),
    'jar': reel('sin', 'Two screws stopped NASA for months.', 'Two screws stopped|NASA for months.', AN, [
        shot(0, 'osi.mp4', 25.8, 0.35), shot('say:2-0.03', 'osib.mp4', 14.3, 0.42), shot('say:3-0.03', 'osib.mp4', 204.6, 0.52),
        shot('say:4-0.03', 'osi.mp4', 64.0, 0.6), shot('say:5-0.03', 'osi.mp4', 34.0, 0.5), shot('say:6-0.03', 'osi.mp4', 70.4, 0.55), shot('say:7-0.03', 'osi.mp4', 108.4, 0.35), shot('say:8-0.03', 'osi.mp4', 124.8, 0.42)],
        [line('Two screws stopped NASA for months.'),
         line('A robot flew to this asteroid.', 'A robot flew|to this asteroid.'),
         line('It came home with a full box.', 'It came home|with a full box.', y=0.28),
         line('Thirty five screws. Two would not move.', '35 screws.', "2 wouldn't move."),
         line('No hammer. No drill. No touching.', 'No hammer.', 'No drill.', 'No touching.', style='accent'),
         line('So they built a new screwdriver. Just for this.', 'So they built|a new screwdriver.', 'Just for this.'),
         line('Then it opened.', 'Then it opened.', pause=1.0),
         line('What are you stuck on?')], 'What are|you stuck on?', 207),
    'twin': reel('sin', 'This Mars rover never left Earth.', 'This Mars rover|never left Earth.', AV, [
        shot(0, 'tw2.mp4', 122.2, 0.55), shot('say:2-0.03', 'tw2.mp4', 14.2, 0.5), shot('say:3-0.03', 'tw1.mp4', 5.4, 0.55),
        shot('say:4-0.03', 'tw2.mp4', 32.6, 0.55), shot('say:5-0.03', 'tw1.mp4', 20.0, 0.62), shot('say:6-0.03', 'tw2.mp4', 126.0, 0.4), shot('say:7-0.03', 'tw2.mp4', 57.5, 0.5)],
        [line('This Mars rover never left Earth.'),
         line('Its twin got the trip.', 'Its twin|got the trip.'),
         line('This one got a garage in California.', 'This one got a garage', 'in California.'),
         line('Same size. Same wheels.', 'Same size.', 'Same wheels.'),
         line('Its job? Make the mistakes first.', 'Its job?', 'Make the mistakes|first.', style='accent'),
         line('They named it Optimism.', 'They named it|OPTIMISM.', pause=0.45),
         line('Mars, or the garage?')], 'Mars,|or the garage?', 209),
    'question': reel('sin', '“Quick question.” There goes your afternoon.', '“Quick question.”', AV, [
        shot(0, 'm4872.mp4', 0.5, 0.35), shot('say:2-0.03', 'm41639.mp4', 1.0, 0.72), shot('say:3-0.03', 'm4872.mp4', 6.6, 0.42),
        shot('say:4-0.03', 'm4547.mp4', 5.0, 0.5), shot('say:5-0.03', 'm4607.mp4', 10.0, 0.66), shot('say:6-0.03', 'm39852.mp4', 5.0), shot('say:7-0.03', 'm39854.mp4', 1.6)],
        [line('Quick question!', pause=0.4),
         line('You had the bug. You almost had it.', 'You had the bug.', 'Almost.', voice=AN),
         line('It has eleven parts.', 'It has 11 parts.', voice=AN, style='accent'),
         line("Let's get everyone in a room.", "“Let's get everyone|in a room.”"),
         line("It's five o'clock.", "It's 5 o'clock.", voice=AN),
         line('So. Where was the bug?', 'So...', 'where was the bug?', voice=AN, pause=0.5),
         line('Send this to the quick question person.', voice=AN)], 'Send this to the|“quick question” person.', 211),
}
for n in ('jar', 'twin'):
    REELS[n]['hook'].update(size=88)


def pc(n, x0=None, x1=None):
    return PX.format(n) + (f'#crop={x0},0,{x1},1' if x0 is not None else '')


PEX = [dict(by='Pexels', license='Pexels licence')]

POSTS = {
    'ready': post('sp', 1, 12, 'native', REELS['ready']['title'], ["Table at 9.|It's 8:50.", '“Just the eyes.|2 minutes.”', "“I'm not wearing this.”|Start again."],
                  fr('ready', ('m51177', 4.0, '0.4,0,0.95,1'), ('m52057', 2.0, '0.1,0,0.6,1'), ('m40585', 4.5, '0.2,0,0.7,1'), ('m4573', 2.6, '0.45,0,0.95,1'), ('m52042', 5.0, '0.25,0,0.75,1')),
                  "She's almost ready.", 'Send this to her.',
                  "The table is booked for nine. At ten to nine there is a message: “ready!”\n\nThere is a towel on her head and three outfits on the bed.\n\nWe don't mind waiting. We'd just like to order the croquetas.\n\nHow long is your friend's “two minutes”?",
                  '#friends #gettingready #dinner #barcelona #socialperks', mix(51177, 52057, 40585, 42733, 4573, 52042), text_y=0.72, box='white', voice=AV),
    'rebajas': post('sp', 2, 15, 'native', '5 cosas que mirar antes de comprar rebajado', [
                    ['El precio de antes.', 'Debe ser el más bajo de los últimos 30 días.'],
                    ['Si se puede devolver.', 'En tienda decide la tienda. Pregunta antes de pagar.'],
                    ['Si lo compras por internet.', 'Tienes 14 días para devolver casi todo sin explicaciones.'],
                    ['La garantía.', 'Tres años si es nuevo. Las rebajas no la recortan.'],
                    ['El tique.', 'Hazle una foto hoy. La tinta se borra.']],
                    [pc(3567685, 0.42, 0.95), pc(9594693, 0.2, 0.73), pc(6115039, 0.2, 0.73), pc(9461316), pc(5698853, 0.23, 0.77), pc(4959926), pc(5699024, 0.47, 1)],
                    '¿Y si no estuviera rebajado?', '¿Lo comprarías? Entonces sí.',
                    'Hoy empiezan las rebajas en casi toda España. Bajan los precios, no tus derechos.\n\nGuárdalo antes de salir de casa y mándaselo a quien ya está en la cola.\n\n¿Qué necesitas de verdad este año?',
                    '#rebajas #rebajasdeinvierno #compras #ahorro #socialperks', PEX, gives='Can check five rights and prices before paying for something on sale in Spain.', model=SIGNS,
                    sources=['Centro Europeo del Consumidor en España', 'OCU'], lang='es', box='black', text_y=0.04),
    'looking': post('sp', 3, 12, 'native', REELS['looking']['title'], ['“One lamp.|50% off.”', '3 days later.|Knock, knock.', "And the box?|It's not the lamp."],
                    fr('looking', ('m42133', 7.6), ('m42136', 7.0), ('m31155', 6.2, '0.25,0,0.75,1'), ('m42130', 6.2, '0.05,0,0.55,1'), ('m42122', 11.8, '0.5,0,1,1')),
                    'Tag the one who was “only looking”.', 'The courier says hi.',
                    "It starts with one lamp. It ends with four boxes, a pillow shaped like a croissant and still no lamp.\n\nIf you go shopping today, try the shop on your street first. You can touch things. And nobody has to be home between nine and two.\n\nWhat did you buy and never open?",
                    '#sales #rebajas #shopping #friends #socialperks', mix(42133, 42123, 42136, 31155, 42130, 42125, 42122), text_y=0.72, box='bare', voice=AV),
    'tapas': post('sp', 4, 15, 'native', '5 tapas to order on your first night', [
                  ['Patatas bravas.', 'Fried potatoes, spicy sauce. Every bar has its own.'],
                  ['Pimientos de Padrón.', "Small green peppers. Most are mild. One isn't."],
                  ['Gambas al ajillo.', 'Prawns in garlic oil. Ask for bread. You need it.'],
                  ['Jamón and pan con tomate.', 'Together. Always together.'],
                  ['Tortilla de patatas.', 'Eggs and potatoes. Onion or no onion? Careful, people fight.']],
                  [pc(16273762), pc(28490819, 0.2, 0.73), pc(38681379), pc(16273763), pc(24706530), pc(4765652, 0.1, 0.63), pc(38681378)],
                  'Which one goes first?', 'Save it for your next trip.',
                  "First night in Spain, the menu is only in Spanish and the waiter is already looking at you.\n\nSay these five and you eat well. Order two, wait, then order more: nobody orders everything at once here.\n\nOnion in the tortilla: yes or no?",
                  '#tapas #spain #spanishfood #barcelona #socialperks', PEX, gives='Can order five tapas by name on a first night in Spain and knows what each one is.', model=SIGNS,
                  lang='en', box='white', text_y=0.04),
    'fries': post('sp', 5, 12, 'native', REELS['fries']['title'], ['“Just one.|To taste.”', 'That was eleven.', '“Are you going|to finish that?”'],
                  fr('fries', ('m3537', 12.0, '0.1,0,0.6,1'), ('m3539', 5.6, '0.3,0,0.8,1'), ('m3549', 2.0), ('m3533', 8.6, '0.35,0,0.85,1'), ('m372', 6.2, '0.25,0,0.75,1')),
                  'Send this to your fries thief.', 'They know who they are.',
                  "“Do you want your own?” “No, no. I'm not hungry.”\n\nWe have all heard it. And we all know how that plate ends.\n\nThere is only one solution: order two, say nothing, and push one across the table.\n\nWho does this to you?",
                  '#fries #foodie #friends #dinner #socialperks', mix(3533, 3537, 3539, 3549, 372), text_y=0.72, box='black', voice=AV),
    'salon': post('sp', 6, 15, 'native', '5 regalos que tu salón puede vender hoy', [
                  ['Corte y peinado.', 'Para el cumpleaños de enero que nadie recuerda.'],
                  ['Lavado con masaje.', 'Diez minutos con los ojos cerrados. Sin móvil.'],
                  ['Arreglo de barba.', 'Para quien siempre dice «no me regales nada».'],
                  ['Manicura para dos.', 'Dos amigas, la misma tarde, un solo regalo.'],
                  ['Un «gracias» peinado.', 'Para quien cuidó de los niños toda la Navidad.']],
                  [pc(7755659, 0.42, 0.95), pc(3993443), pc(7755486), pc(7518719), pc(7755665, 0.1, 0.63), pc(8834045, 0.25, 0.78), pc(7755657, 0.2, 0.73)],
                  'Prueba gratis.', 'trysocialperks.com',
                  'Los Reyes ya han pasado. Los cumpleaños, no.\n\nEl regalo lo vendes tú, desde un enlace o un QR: tu cliente te paga en el momento y la otra persona viene con todo pagado. Nos quedamos el 10 % de los regalos vendidos. Nada más.\n\n¿Cuál venderías primero?',
                  '#peluqueria #salondebelleza #barberia #negociolocal #socialperks', PEX, gives='A salon owner has five gifts ready to offer in January and knows who each one is for.', model=SIGNS,
                  lang='es', box='bare', text_y=0.72),
    # Sowld
    'jar': post('sin', 1, 12, 'native', REELS['jar']['title'], ["35 screws.|2 wouldn't move.", 'No hammer. No drill.|No touching.', 'So they built|a new screwdriver.'],
                fr('jar', ('osi', 27.0, '0.1,0,0.6,1'), ('osi', 65.0, '0.35,0,0.85,1'), ('osi', 35.0, '0.25,0,0.75,1'), ('osi', 71.5, '0.3,0,0.8,1'), ('osi', 107.5, '0.1,0,0.6,1')),
                'What are you stuck on?', 'Tell us. We may have a screwdriver.',
                "OSIRIS-REx brought pieces of the asteroid Bennu home in September 2023. In October, two of the 35 fasteners refused to move, and only approved tools could go inside the clean box.\n\nThe team made new ones. On 10 January 2024 it opened. Total: 121.6 grams of asteroid.",
                '#nasa #engineering #asteroid #robotics #space', nasa('NASA Johnson', 'OSIRIS-REx Asteroid Sample Curation', 'jsc2023m000188'), sources=['NASA, OSIRIS-REx blog'], text_y=0.72, box='white', voice=AN),
    'motors': post('sin', 2, 15, 'native', '5 motors and what each one is for', [
                   ['Stepper: exact positions.', 'It moves in tiny steps. Look inside a 3D printer.'],
                   ['Brushless: fast and light.', 'It keeps drones in the air. It needs its own controller.'],
                   ['DC with gears: cheap and strong.', 'For wheels. Add a sensor to know how far it went.'],
                   ['Servo: go to this angle.', 'Small arms, steering. The easiest one to start with.'],
                   ['Vibration: just say hello.', 'A tiny off-centre weight. There is one in many phones.']],
                   [pc(22491105), pc(13513543, 0.2, 0.73), pc(31853334, 0.22, 0.75), pc(6779859, 0.25, 0.85), pc(36564994), pc(3912367, 0.3, 0.83), pc(9242816)],
                   'Which one did you burn first?', 'Be honest. We all did.',
                   'Wrong motor, and the robot shakes, gets hot or never moves. Right motor, and nobody notices it at all.\n\nSave this before you order. Then check two numbers on the page: torque and voltage.\n\nWhat are you trying to move?',
                   '#robotics #motors #engineering #maker #electronics', PEX, gives='Can pick the right kind of motor for a first robot before ordering.', model=ASK, lang='en', box='black', text_y=0.04),
    'order': post('sin', 3, 16, 'native', 'Order parts now: 5 checks before Chinese New Year', [
                  ['Ask when they close.', 'In writing. The holiday starts around 5 February.'],
                  ['Count backwards.', 'Making, shipping, customs. Then add one unlucky week.'],
                  ['Order two extra.', 'One breaks. One hides on your own desk.'],
                  ['Send one drawing.', 'One file, one version, one date. Not five emails.'],
                  ['Print it first.', 'A plastic copy shows the mistake before the metal one.']],
                  [pc(14400831, 0.2, 0.73), pc(3861948), pc(3861970, 0.3, 0.83), pc(3912373, 0.2, 0.73), pc(3861975, 0.3, 0.83), pc(32313564), pc(33692749)],
                  'What are you waiting for?', 'Send it to whoever orders the parts.',
                  'Chinese New Year is on 6 February 2027. Many factories slow down before it and take weeks to get back to speed.\n\nIf your prototype needs boards or metal parts from there, this is the week to write the email.\n\nWhat is still missing from your list?',
                  '#hardware #startups #supplychain #prototype #engineering', PEX, gives='A hardware founder knows the five things to do this week so parts arrive before factories close.', model=ASK,
                  sources=['PCBWay and SEKO Logistics, 2027 holiday calendars'], lang='en', box='white', text_y=0.04, cover='Order parts now:|5 checks before|Chinese New Year'),
    'twin': post('sin', 4, 12, 'native', REELS['twin']['title'], ['Its twin got the trip.|This one got a garage.', 'Its job? Make|the mistakes first.', 'They named it|OPTIMISM.'],
                 fr('twin', ('tw2', 123.0, '0.3,0,0.8,1'), ('tw1', 21.0, '0.3,0,0.85,1'), ('tw2', 32.5, '0.3,0,0.8,1'), ('tw2', 127.0, '0.2,0,0.7,1'), ('tw2', 58.5, '0.25,0,0.75,1')),
                 'Mars, or the garage?', 'Pick your side.',
                 "Perseverance is on Mars. Its full-size twin lives at NASA's Jet Propulsion Laboratory and tries the hard moves first, in a yard full of rocks.\n\nNext door lives MAGGIE, the twin of Curiosity. Two rovers, one garage, zero trips.\n\nWho is the OPTIMISM of your team?",
                 '#mars #nasa #rover #robotics #engineering', nasa('NASA/JPL-Caltech', 'JPL-20200904-M2020f-0001', 'JPL-20201006-M2020f-0001'), sources=['NASA/JPL'], text_y=0.72, box='black', voice=AV),
    'question': post('sin', 5, 12, 'native', REELS['question']['title'], ['It has 11 parts.', "“Let's get everyone|in a room.”", 'So... where was the bug?'],
                     fr('question', ('m4872', 1.5, '0.1,0,0.6,1'), ('m4872', 7.6, '0.15,0,0.65,1'), ('m4547', 6.0, '0.25,0,0.75,1'), ('m39852', 6.0), ('m39854', 2.6)),
                     'Send this to the “quick question” person.', 'It will only take a minute.',
                     'You had it. The bug was right there. Then someone leaned over with a coffee and two words.\n\nA small rule that helps: questions go in one list, and the list gets answered at four.\n\nWhat is the longest “quick question” you ever got?',
                     '#engineering #startups #developers #founders #work', mix(4872, 41639, 4547, 4607, 39852, 39854), text_y=0.72, box='bare', voice=AV),
    'proto': post('sin', 6, 14, 'native', '5 signs your prototype is ready to show', [
                  ['It works five times in a row.', 'Once is luck.'],
                  ['A stranger can switch it on.', 'Without you saying a word.'],
                  ['You know what breaks first.', 'And the spare is already on the table.'],
                  ["You can say what it can't do.", 'People trust that more than a perfect demo.'],
                  ['The demo takes three minutes.', 'Short enough to see it twice.']],
                  [pc(9242822, 0.15, 0.68), pc(9242830, 0.2, 0.73), pc(3861973), pc(2517330, 0.2, 0.73), pc(3861962, 0.4, 0.93), pc(3861960, 0.1, 0.63), pc(9242813, 0.05, 0.58)],
                  'How many do you have?', 'Write the number.',
                  "“It's not ready” can be true, or it can be fear. These five tell you which one.\n\nFour out of five? Show it to one person this week. Two? Go back to the bench, no shame.\n\nHow many does yours have today?",
                  '#prototype #hardware #startups #founders #engineering', PEX, gives='Can decide with five checks whether a prototype is ready for its first demo.', model=SIGNS, lang='en', box='bare', text_y=0.72),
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
