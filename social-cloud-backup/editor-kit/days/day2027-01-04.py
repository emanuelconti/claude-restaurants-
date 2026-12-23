#!/usr/bin/env python3
"""SocialPerks and Sowld, 4 January 2027: Reels (clipreel.py) and posts (europe_photo_item.py). Nothing is drawn here.

    python3 day2027-01-04.py <folder>          <name>.json for clipreel, <name>.post.json for the post
    python3 day2027-01-04.py <folder> frames   also cuts the still frames out of the clips in $CLIPS
"""
import json
import os
import subprocess
import sys
from pathlib import Path

D = '2027-01-04'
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
    'puente': reel('sp', 'English has no word for this week in Spain.', 'English has no word|for this week in Spain.', AN, [
        shot(0, 'm4373.mp4', 3, 0.45), shot('say:2-0.03', 'm4490.mp4', 2, 0.4), shot('say:2+1.7', 'm4061.mp4', 2, 0.25),
        shot('say:3-0.03', 'm914.mp4', 4, 0.45), shot('say:4-0.03', 'm50753.mp4', 1.0, 0.6), shot('say:5-0.03', 'm31399.mp4', 3.6, 0.45),
        shot('say:6-0.03', 'm50752.mp4', 5.6, 0.6), shot('say:7-0.03', 'm4607.mp4', 12, 0.27)],
        [line('English has no word for this week in Spain.'),
         line('Wednesday, the sixth of January, is a holiday.', 'Wednesday 6 January|is a holiday.'),
         line('So, Monday and Tuesday?', 'So, Monday|and Tuesday?'),
         line('Gone.', 'Gone.', style='accent', pause=0.45),
         line("It's called a puente. A bridge.", "It's called|a “puente”.", 'A bridge.', style='accent'),
         line('Two days? Then we say aqueduct.', 'Two days? Then we say|“aqueduct”.', pause=0.4),
         line("Who's at work today? Be honest.")], 'Who is at work today?|Be honest.', 81, grade='clean'),
    'barbero': reel('sp', 'Cambiar de barbero duele más que una ruptura.', 'Cambiar de barbero|duele más que una ruptura.', EL, [
        shot(0, 'm43235.mp4', 5.3, 0.62), shot('say:2-0.03', 'm357.mp4', 0.3, 0.6), shot('say:3-0.03', 'm43236.mp4', 1, 0.35),
        shot('say:4-0.03', 'm43222.mp4', 12.3, 0.55), shot('say:5-0.03', 'm43227.mp4', 6.6, 0.68),
        shot('say:6-0.03', 'm43279.mp4', 3.4, 0.55), shot('say:7-0.03', 'm43235.mp4', 2.6, 0.62)],
        [line('Cambiar de barbero duele más que una ruptura.'),
         line('Fuiste a otro. Solo una vez.', 'Fuiste a otro.', 'Solo una vez.'),
         line('Y hoy vuelves al tuyo.', 'Y hoy vuelves|al tuyo.'),
         line('¿Quién te ha cortado esto?', '“¿Quién te ha|cortado esto?”', voice=AL, style='accent', pause=0.5),
         line('Tú, mirando al suelo.', 'Tú, mirando|al suelo.', pause=0.4),
         line('Él ya lo sabe.', 'Él ya lo sabe.', pause=0.4),
         line('Etiqueta a tu barbero. Y pide perdón.')], 'Etiqueta a tu barbero.|Y pide perdón.', 83, grade='bright'),
    'clave': reel('sp', 'POV: lunes 4 de enero. ¿Cuál era la contraseña?', 'POV: lunes 4 de enero.|¿Cuál era la contraseña?', AL, [
        shot(0, 'm25575.mp4', 0.3, 0.42), shot('say:2-0.03', 'm42653.mp4', 0.4, 0.45), shot('say:3-0.03', 'm25575.mp4', 6.0, 0.55),
        shot('say:4-0.03', 'm39852.mp4', 0.2), shot('say:5-0.03', 'm25585.mp4', 0.2, 0.57), shot('say:6-0.03', 'm39852.mp4', 5.6),
        shot('say:7-0.03', 'm4872.mp4', 3.0, 0.6), shot('say:8-0.03', 'm4607.mp4', 16, 0.3)],
        [line('Cuatro de enero. ¿Cuál era la contraseña?'),
         line('La de siempre.', '“La de siempre.”'),
         line('No.', 'No.', voice=EL, style='accent'),
         line('La de siempre, pero con un uno.', '“La de siempre,|pero con un 1.”'),
         line('Tampoco.', 'Tampoco.', voice=EL, style='accent'),
         line('Cuenta bloqueada.', 'Cuenta bloqueada.', voice=EL, style='accent', pause=0.5),
         line('Bueno. ¿Un café?', '“Bueno.', '¿Un café?”', pause=0.4),
         line('Mándaselo al que hoy también ha entrado así.')], 'Mándaselo a quien|también vuelve hoy.', 85, grade='clean'),
    'breakit': reel('sin', 'They tried to break this robot. On purpose.', 'They tried to break|this robot. On purpose.', AN, [
        shot(0, 'shk.mp4', 129.2, 0.35, speed=0.7), shot('say:2-0.03', 'shk.mp4', 13.0, 0.6), shot('say:3-0.03', 'shk.mp4', 33.6, 0.68),
        shot('say:4-0.03', 'shk.mp4', 58.4, 0.52, 0.45, 1.12), shot('say:5-0.03', 'shk.mp4', 64.0, 0.55), shot('say:5+1.5', 'shk.mp4', 78.6, 0.55),
        shot('say:6-0.03', 'shk.mp4', 138.2, 0.45), shot('say:7-0.03', 'shk.mp4', 29.3, 0.72, speed=0.65)],
        [line('They tried to break this robot. On purpose.'),
         line('They spun it.', 'They spun it.'), line('They shook it.', 'They shook it.'),
         line('They made it stand up on its own.', 'They made it stand up|on its own.'),
         line('They locked it in a chamber with no air.', 'They locked it|in a chamber', 'with no air.', pause=0.45),
         line('Now it lives on Mars.', 'Now it lives|on Mars.', style='accent', pause=0.45),
         line('So, how was your Monday?')], 'So, how was|your Monday?', 87),
    'park': reel('sin', 'POV: you park while everyone is watching.', 'POV: you park while|everyone is watching.', AN, [
        shot(0, 'vip.mp4', 20.0, 0.35, 0.3, 1.24), shot('say:2-0.03', 'vip.mp4', 23.0, 0.55, 0.3, 1.24, 0.8),
        shot('say:3-0.03', 'vip.mp4', 17.0, 0.6, 0.3, 1.24, 0.35), shot('say:4-0.03', 'vip.mp4', 29.0, 0.35, 0.3, 1.24),
        shot('say:5-0.03', 'vip.mp4', 4.75, 0.5, 0.3, 1.24, 0.6), shot('say:6-0.03', 'vip.mp4', 7.9, 0.6, 0.3, 1.24, 0.75),
        shot('say:7-0.03', 'vip.mp4', 32.4, 0.3, 0.3, 1.24)],
        [line('You park while everyone is watching.'),
         line('Slowly.', 'Slowly.', pause=0.4), line('Slower.', 'Slower.', pause=0.4),
         line("You've got loads of space!", '“You’ve got|loads of space!”', voice=AV, style='accent'),
         line('You do not have loads of space.', 'You do not have|loads of space.', pause=0.4),
         line('And this one is practising for the Moon.', 'And this one is practising|for the Moon.', pause=0.4),
         line('Rate the parking from one to ten.')], 'Rate the parking|from 1 to 10.', 89),
}

POSTS = {
    'puente': post('sp', 1, 7, 'native', REELS['puente']['title'],
                   ['Wednesday 6 January is a holiday.', 'So, Monday and Tuesday? Gone.', "It's called a “puente”. A bridge."],
                   fr('puente', ('m4373', 4), ('m4490', 3), ('m50753', 1.8), ('m31399', 5), ('m4607', 13, '0.05,0,0.5,1')),
                   'Who is at work today?', 'Be honest.',
                   'Three Kings Day falls on a Wednesday. So half the office built a bridge from the weekend. Two days off in a row? People jokingly call it an "acueducto".\n\nAre you on the bridge, or answering emails for everyone who is?',
                   '#spain #barcelona #spanish #puente #socialperks', mix(4373, 4490, 4061, 914, 50753, 31399, 50752, 4607),
                   text_y=0.72, voice=AN),
    'camello': post('sp', 2, 4, 'punch', 'POV: eres el camello de los Reyes.',
                    ['Trabajas una noche al año.', 'Pero qué noche.', 'Y de premio: un cubo de agua.'],
                    fr('camello', ('m4285', 1.2), ('m4285', 3.4), ('m4285', 7.6), ('m4285', 9.6), ('m4285', 5.2)),
                    '¿Tú qué le dejas?', 'Agua, pan o turrón.',
                    'Mañana por la noche, muchas casas dejan un cubo de agua en el balcón. Y por la mañana está medio vacío.\n\n¿Qué dejabais en tu casa? En la nuestra, turrón. Del duro, el que no quería nadie.',
                    '#reyesmagos #nochedereyes #navidad #humor #socialperks', mix(4285), lang='es'),
    'barbero': post('sp', 3, 1, 'native', REELS['barbero']['title'],
                    ['Fuiste a otro.|Solo una vez.', '“¿Quién te ha|cortado esto?”', 'Tú, mirando al suelo.'],
                    fr('barbero', ('m43235', 6, '0.3,0,0.8,1'), ('m357', 1), ('m43222', 13, '0.35,0,0.85,1'), ('m43227', 7, '0.45,0,0.95,1'), ('m43279', 3.6, '0.3,0,0.8,1')),
                    'Él ya lo sabe.', 'Etiqueta a tu barbero.',
                    'Una traición de diez euros y se te nota en la nuca.\n\n¿Cuántos años llevas con el mismo? Aquí hay quien ha cambiado de piso, de trabajo y de pareja, pero no de barbero.',
                    '#barbero #barberia #pelo #humor #socialperks', mix(43235, 357, 43236, 43222, 43227, 43279), lang='es',
                    text_y=0.72, voice=f'{EL}, {AL}'),
    'propone': post('sp', 4, 6, 'native', 'Mándaselo a la amiga que propone y nunca viene.',
                    ['«Tenemos que vernos.»|Lo dijo en marzo.', '«Esta semana, seguro.»|Era otra semana.'],
                    fr('propone', ('m51234', 10.6, '0.28,0,0.78,1'), ('m51234', 6.0, '0.5,0,1,1'), ('m51234', 1.0, '0.5,0,1,1'), ('m51234', 14.6, '0.25,0,0.75,1')),
                    'Hoy elige ella el sitio.', 'Envíaselo sin decir nada.',
                    'Todas tenemos una. La queremos muchísimo. La vemos dos veces al año.\n\nSi estás leyendo esto y eres tú: jueves, a las ocho. Ya está dicho.',
                    '#amigas #planes #humor #amistad #socialperks', mix(51234), lang='es', box='black', text_y=0.7),
    'clave': post('sp', 5, 4, 'native', REELS['clave']['title'],
                  ['“La de siempre.”|No.', '“La de siempre,|pero con un 1.”', 'Cuenta bloqueada.'],
                  fr('clave', ('m25575', 1), ('m42653', 1), ('m39852', 1), ('m25585', 1), ('m4872', 4)),
                  'Bueno. ¿Un café?', 'Mándaselo a quien vuelve hoy.',
                  'Dos semanas de vacaciones y la cabeza formateada.\n\n¿Qué se te ha olvidado hoy a ti? La contraseña, el nombre del nuevo, cómo se madruga... Te leemos.',
                  '#lunes #oficina #vueltaaltrabajo #humor #socialperks', mix(25575, 42653, 39852, 25585, 4872, 4607), lang='es',
                  text_y=0.72, voice=f'{AL}, {EL}'),
    'nota': post('sp', 6, 10, 'punch', 'Tu local un martes: ¿del 1 al 10?',
                 ['Un 2: tú, la radio y la puerta.', 'Un 10: ya no se oye la radio.'],
                 fr('nota', ('m43236', 3), ('m2597', 1), ('m4672', 9), ('m43236', 10)),
                 'Sé sincero. ¿Qué nota?', 'Solo el número.',
                 'Mañana es martes. Víspera de Reyes, sí, pero martes.\n\nPon tu nota en los comentarios. Sin nombre de local, prometemos no preguntar.\n\nY si quieres que suba, hablemos: https://www.trysocialperks.com/',
                 '#negociolocal #hosteleria #barberia #comercio #socialperks', mix(43236, 2597, 4672), lang='es'),
    # Sowld
    'breakit': post('sin', 1, 12, 'native', REELS['breakit']['title'],
                    ['They spun it.|They shook it.', 'They locked it|in a chamber with no air.', 'Now it lives on Mars.'],
                    fr('breakit', ('shk', 130), ('shk', 14), ('shk', 79), ('shk', 139), ('shk', 30)),
                    'So, how was your Monday?', 'Worse than this?',
                    'NASA, California, September to December 2019. Perseverance was spun, shaken and shut in a vacuum chamber. It landed on Mars in February 2021.\n\nBetter to fail in a room than millions of kilometres from the nearest screwdriver.\n\nHow was your Monday?',
                    '#robotics #nasa #mars #engineering #space', nasa('NASA/JPL-Caltech', 'JPL-20200518-M2020f-0001'),
                    sources=['NASA/JPL-Caltech'], text_y=0.72, voice=AN),
    'splits': post('sin', 2, 12, 'native', 'This robot splits in half. On purpose.',
                   ['One half stays up|and holds the rope.', 'The other half|goes down the cliff.'],
                   [NASA.format('PIA24109') + '#crop=0.42,0,0.96,1', NASA.format('PIA24109') + '#crop=0.0,0.0,0.45,0.75', NASA.format('PIA24110'),
                    NASA.format('PIA24109') + '#crop=0.5,0.3,0.95,1'],
                   'Which half are you?', 'Tag the other one.',
                   'DuAxel, a NASA prototype, tested in the Mojave Desert. The rope is also its power cable and its phone line.\n\nWould you go down, or hold the rope?',
                   '#robotics #nasa #robot #engineering #space', nasa('NASA/JPL-Caltech', 'PIA24109', 'PIA24110'),
                   sources=['NASA/JPL-Caltech'], box='bare', text_y=0.08),
    'coworker': post('sin', 3, 5, 'native', 'Pick your new coworker: 1, 2 or 3.',
                     ['1. Never blinks|on video calls.', '2. Fixes everything.|Never comes down.', '3. A hugger.|Sorry.'],
                     [NASA.format(i) for i in ('iss030e148273', 'iss030e135163', 'iss073e0422335', 'iss072e593737', 'iss030e135187')],
                     '1, 2 or 3?', 'Just the number.',
                     'All three are real, and all three have worked on the space station: Robonaut 2, Dextre and an Astrobee with tentacle arms.\n\nWho sits next to you?',
                     '#robotics #nasa #robot #office #tech',
                     nasa('NASA', 'iss030e148273', 'iss030e135163', 'iss073e0422335', 'iss072e593737', 'iss030e135187'),
                     sources=['NASA'], box='white', text_y=0.1),
    'park': post('sin', 4, 4, 'native', REELS['park']['title'],
                 ['Slowly. Slower.', '“You’ve got|loads of space!”', 'You do not have|loads of space.'],
                 fr('park', ('vip', 21, '0.1,0,0.6,0.8'), ('vip', 23.3, '0.25,0,0.75,0.8'), ('vip', 29.3, '0.1,0,0.6,0.8'), ('vip', 5.3, '0.25,0,0.75,0.8'), ('vip', 33, '0.1,0,0.6,0.8')),
                 'Rate the parking from 1 to 10.', 'Be kind.',
                 'This is a prototype of VIPER, a NASA Moon rover, practising how to roll off its lander at Johnson Space Center.\n\nWho is the person in your life who always says "you have loads of space"? Tag them.',
                 '#robotics #nasa #moon #engineering #parking', nasa('NASA', 'VIPERMoonRoverEgressTest'), sources=['NASA'],
                 text_y=0.1, voice=f'{AN}, {AV}'),
    'worked': post('sin', 5, 4, 'native', 'POV: it worked all night. Then investors arrived.',
                   ['23:00. Perfect.', '10:00. It only turns left.'],
                   [NASA.format('KSC-20260520-PH-CSH01-0080'), NASA.format('KSC-20260519-PH-JBS01_0008'),
                    NASA.format('KSC-20260520-PH-CSH01-0021'), NASA.format('PIA22061')],
                   'What broke in your last demo?', 'Confess below.',
                   'Every robot knows when somebody important walks in. We have no proof. Only experience.\n\nPhotos: students and engineers at NASA, doing what we all do the night before.',
                   '#startups #robotics #founders #demo #buildinpublic',
                   nasa('NASA', 'KSC-20260520-PH-CSH01-0080', 'KSC-20260519-PH-JBS01_0008', 'KSC-20260520-PH-CSH01-0021', 'PIA22061'), box='black'),
    'named': post('sin', 6, 7, 'punch', 'A sixth grader named this Mars robot.',
                  ['NASA asked schools for ideas.', 'She wrote one word: Curiosity.'],
                  [NASA.format('PIA16239'), NASA.format('PIA14258'), NASA.format('PIA20316'), NASA.format('PIA19807')],
                  'What would you have called it?', 'Best name gets our respect.',
                  '2009. A student from Kansas wins the essay contest, and a robot the size of a car gets its name. It is still driving on Mars.\n\nWrong answers welcome too.',
                  '#mars #nasa #curiosity #robotics #space',
                  nasa('NASA/JPL-Caltech', 'PIA16239', 'PIA14258', 'PIA20316', 'PIA19807'), sources=['NASA/JPL-Caltech']),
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
