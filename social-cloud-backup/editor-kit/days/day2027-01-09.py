#!/usr/bin/env python3
"""SocialPerks, 9 January 2027, slots 1 (Reel, clipreel.py) and 2 (list, europe_photo_item.py). Nothing is drawn here.

    python3 day2027-01-09.py <folder>          <name>.json for clipreel, <name>.post.json for the post
    python3 day2027-01-09.py <folder> frames   also cuts the still frames out of the clips in $CLIPS
"""
import importlib.util
import sys
from pathlib import Path

spec = importlib.util.spec_from_file_location('base', Path(__file__).with_name('day2027-01-08.py'))
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)
b.D, b.S = '2027-01-09', 'editorial/sources/2027-01-09/'
b.FRAMES.clear()
shot, line, pc, AN = b.shot, b.line, b.pc, b.AN

b.REELS = {'early': dict(
    b.reel('sp', '“Early night tonight.” They\'re already downstairs.', '“Early night|tonight.”', AN, [
        shot(0, 'm31410.mp4', 0.3, 0.42, speed=0.5), shot('say:2-0.03', 'm31410.mp4', 0.0, 0.0, 0.8, 1.25, speed=0.7), shot('say:2+1.15', 'm31416.mp4', 3.1, 0.24),
        shot('say:3-0.03', 'm31413.mp4', 0.6, 0.38), shot('say:4-0.03', 'm31413.mp4', 7.6, 0.44, 0.2, 1.3), shot('say:5-0.03', 'm4344.mp4', 9.55, 0.45, speed=0.3),
        shot('say:5+1.2', 'm46893.mp4', 6.4, 0.52), shot('say:6-0.03', 'm31414.mp4', 9.0, 0.36), shot('say:7-0.03', 'm31416.mp4', 6.6, 0.5),
        shot('say:8-0.03', 'm31412.mp4', 0.4, 0.68)],
        [line('Early night tonight.', pause=0.4),
         line('Alarm set. Lights off.', 'Alarm set.', 'Lights off.', y=[0.2, 0.7]),
         line("Ten minutes later. One message. We're downstairs.", '10 minutes later.', 'One message.', "“We're downstairs.”"),
         line('He could say no.', 'He could say no.', pause=0.5),
         line('Three a.m. He knows the DJ.', '3 a.m.', 'He knows the DJ.', style='accent'),
         line('Then, the alarm. He remembers everything.', 'Then, the alarm.', 'He remembers|everything.', pause=0.5, y=0.1),
         line('Okay. Tonight. Early night.', '“Okay. Tonight.”', '“Early night.”', pause=0.5),
         line("Send this to whoever's downstairs.")], "Send this to|whoever's downstairs.", 233), grade='bright')}
b.REELS['early']['hook']['y'] = 0.72

G = "5 cosas que pedir en la barra del mercado and 3 signs you found a real Barcelona bar: numbered list of 24 December; best SocialPerks list in OPTIMISATION.md (1 like, a tiny sample)"
b.POSTS = {
    'early': b.post('sp', 1, 6, 'native', b.REELS['early']['title'], ['Alarm set.|Lights off.', '“We\'re downstairs.”', '3 a.m.|He knows the DJ.'],
                    b.fr('early', ('m31410', 0.6, '0.1,0,0.55,1'), ('m31416', 8.0, '0.3,0,0.75,1'), ('m31413', 1.2, '0.15,0,0.6,1'), ('m4344', 11.6, '0.25,0,0.7,1'), ('m31414', 9.6, '0.15,0,0.6,1')),
                    'The next day: “Early night tonight.”', "Send this to whoever's downstairs.",
                    "The plan: pyjamas, eye mask, eight hours.\n\nThe group: already parked outside.\n\nNobody ever tells the story of the night they slept really well.\n\nWho's the friend who's always downstairs? Tag them. They're probably there now.",
                    '#friends #nightout #relatable #weekend #socialperks', b.mix(31410, 31416, 31413, 31412, 31414, 4344, 46893), text_y=0.76, box='white', voice=AN),
    'sinreserva': b.post('sp', 2, 15, 'native', '5 trucos para cenar un sábado sin reserva', [
                         ['Entrad a las ocho.', 'En España casi nadie cena tan pronto. Las mesas sí están.'],
                         ['Preguntad por la barra.', 'Muchos sitios no la reservan. Y ves cómo preparan todo.'],
                         ['Dividid el grupo.', 'Dos mesas pequeñas salen antes que una grande.'],
                         ['Dejad un número de teléfono.', 'Siempre hay alguien que cancela. Que os llamen a vosotros.'],
                         ['Decid a qué hora os vais.', '«A las once, fuera.» Y a las once, fuera de verdad.']],
                         [pc(3851467, 0.25, 0.78), pc(34429971), pc(29394570), pc(9381044, 0.05, 0.58), pc(36715268, 0.4, 0.86), pc(210528, 0.22, 0.75), pc(16374148, 0.3, 0.83)],
                         '¿Quién dijo «no hace falta reservar»?', 'Mándaselo antes de salir.',
                         'Sábado, nueve y media, cuatro personas y ninguna reserva. Todos hemos sido ese grupo.\n\nGuárdalo para la próxima vez. Y si al final os sientan, volved un martes: se acordarán de vosotros.\n\n¿Cuál es tu truco para conseguir mesa?',
                         '#cenar #sabado #restaurantes #planes #socialperks', b.PEX, gives='A group without a booking knows five things to do or say to get a table on a Saturday night.', model=G, lang='es', box='black',
                         text_y=[0.76, 0.04, 0.04, 0.04, 0.8, 0.8, 0.8]),
}

if __name__ == '__main__':
    src = Path(b.__file__).read_text(encoding='utf-8').split("if __name__ == '__main__':", 1)[1]
    exec('if True:' + src, vars(b))
