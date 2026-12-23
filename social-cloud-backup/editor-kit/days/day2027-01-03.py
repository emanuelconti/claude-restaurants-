#!/usr/bin/env python3
"""SocialPerks and Sowld, 3 January 2027: the posts, written for europe_photo_item.py (nothing is drawn here).

    python3 day2027-01-03.py <folder>     writes one spec per post; then europe_photo_item.py check, render, queue
The Reels are editorial/real-footage/friolera.json, cinco.json (SocialPerks) and swim.json (Sowld).
"""
import json
import sys
from pathlib import Path

D = '2027-01-03'
S = f'editorial/sources/{D}/'
PX = 'https://images.pexels.com/photos/{0}/pexels-photo-{0}.jpeg?w=1800'
NASA = 'https://images-assets.nasa.gov/image/{0}/{0}~orig.jpg'
MIX = 'Mixkit Stock Video Free License'


def px(*n):
    return [dict(by=f'Pexels, photo {i}', license='Pexels licence') for i in n]


def nasa(*n):
    return [dict(by='NASA/JPL-Caltech: ' + ', '.join(n), license='NASA media, public domain')]


def cc(name, lic):
    return dict(by=name, license=lic, in_caption=lic.startswith('CC BY'))


def post(brand, slot, fmt, layout, title, points, photos, cta, line, body, tags, credits, **k):
    return dict(brand=brand, date=D, slot=slot, format=fmt, layout=layout, title=title, points=points, photos=photos,
                cta=dict(title=cta, line=line), body=body, tags=tags, credits=credits, **k)


POSTS = {
    # SocialPerks
    'sp-2': post('sp', 2, 12, 'punch', 'Find the bean, you pay for the cake.',
                 ['Spain hides two things in this cake.', 'The little king: you wear the crown.', 'The dry bean: you pay.'],
                 [S + 'roscon-1.jpg', S + 'roscon-3.jpg', S + 'roscon-1.jpg#crop=0.1,0,0.95,0.62', S + 'roscon-4.jpg', S + 'roscon-1.jpg'],
                 "Who's paying this year?", 'Tag them before 6 January.',
                 'Roscón de Reyes, every 6 January. Nobody has ever found the bean and stayed quiet about it. Or have you?',
                 '#roscondereyes #spain #spanishfood #threekings #socialperks',
                 [cc('Tamorlan', 'CC BY 3.0'), cc('Juan Emilio Prades Bel', 'CC BY 4.0'), cc('Aleksandr Batrakov', 'CC0')],
                 sources=['NPR']),
    'sp-3': post('sp', 3, 4, 'native', 'POV: dijiste «solo las puntas»',
                 ['«Dos dedos», dijiste.', 'Nadie aclaró de quién.'],
                 [PX.format(3065209), PX.format(7755222), PX.format(3993449), PX.format(3065209)],
                 '«Me encanta.» Y lloraste en casa.', 'Mándaselo a tu amiga.',
                 '¿Cuánto te cortaron cuando pediste dos dedos? Dilo en centímetros, aquí no juzgamos.\n\nY si tu peluquería sí sabe lo que son dos dedos, etiquétala. Se lo merece.',
                 '#peluqueria #pelo #humor #amigas #socialperks', px(3065209, 7755222, 3993449), lang='es', box='white',
                 text_y=0.1),
    'sp-5': post('sp', 5, 9, 'punch', '¿Gimnasio mañana o el lunes que viene?',
                 ['Equipo mañana: ya tiene la mochila hecha.', 'Equipo «el que viene»: lleva tres años diciéndolo.'],
                 [S + 'gym-2.jpg', S + 'gym-1.jpg', S + 'gym-3.jpg', S + 'gym-2.jpg'],
                 '¿De qué equipo eres?', 'Uno u otro. Sin mentir.',
                 'Mañana es el primer lunes del año. El gimnasio lo sabe. Tu sofá también.\n\nEtiqueta a quien dijo «este año sí».',
                 '#gimnasio #enero #propositos #humor #socialperks',
                 [cc('Shixart1985', 'CC BY 2.0'), cc('Lance Cpl. Jason Jimenez, U.S. Marine Corps', 'Public domain')], lang='es'),
    'sp-6': post('sp', 6, 1, 'native', 'Opinión impopular: enero no tiene la culpa.',
                 ['Tu local está vacío. El de enfrente, no.', 'A ese lo recomendó un amigo.'],
                 [S + 'local-1.jpg', S + 'local-2.jpg', S + 'local-3.jpg', S + 'local-4.jpg'],
                 'Un amigo convence más que un anuncio.', '¿Sí o no? Te leemos.',
                 '¿Cuál fue el último sitio al que fuiste porque te lo dijo un amigo? Nosotros aún no recordamos ningún anuncio.\n\nSi el local es tuyo, hablemos: https://www.trysocialperks.com/',
                 '#hosteleria #restaurantes #enero #barcelona #socialperks',
                 [dict(by='Mixkit clips 4195, 4385, 4043', license=MIX)], lang='es', box='black'),
    # Sowld
    'sin-2': post('sin', 2, 12, 'punch', 'This robot took a driving test.',
                  ['Getting out was part of the exam.', 'So was cutting a hole in a wall.'],
                  [NASA.format('PIA19325'), NASA.format('PIA19324'), NASA.format('PIA19326'), NASA.format('PIA19328')],
                  'Pass or fail?', 'Tell us in one word.',
                  'June 2015, DARPA Robotics Challenge, California. Most rivals walked on two legs. RoboSimian has four limbs and uses them all.\n\nHow did your driving test go? Be honest.',
                  '#robotics #robot #nasa #engineering #tech', nasa('PIA19325', 'PIA19324', 'PIA19326', 'PIA19328'),
                  sources=['NASA/JPL-Caltech']),
    'sin-3': post('sin', 3, 9, 'native', 'Flowers from a robot: sweet or creepy?',
                  ["Sweet: it didn't crush the stem.", 'Creepy: somebody had to program this.'],
                  [PX.format(8438979), PX.format(8438970), PX.format(8439089), PX.format(8438979)],
                  'Sweet or creepy?', 'One word in the comments.',
                  'Holding a flower without breaking it is hard. Too soft and it slips, too strong and it snaps. You do it without thinking.\n\nSo, would you say thank you?',
                  '#robotics #robot #ai #engineering #tech', px(8438979, 8438970, 8439089), box='white', text_y=0.7),
    'sin-4': post('sin', 4, 12, 'punch', 'The Mars rover has a twin on Earth.',
                  ['It makes the mistakes first.', 'Its name? OPTIMISM.'],
                  [NASA.format('PIA23965'), NASA.format('PIA24526'), NASA.format('PIA23965') + '#crop=0.3,0.3,0.72,0.85', NASA.format('PIA24526')],
                  'Everyone needs a twin like that.', 'Send this to yours.',
                  'Perseverance drives on Mars. Its full-size copy stays in a yard in California and tries the risky moves before the real one does.\n\nWho makes your mistakes first?',
                  '#mars #nasa #robotics #space #engineering', nasa('PIA23965', 'PIA24526'), sources=['NASA/JPL-Caltech']),
    'sin-5': post('sin', 5, 4, 'native', "POV: you lost. It didn't even blink.",
                  ['It has no face. Somehow it looks smug.'],
                  [PX.format(8438918), PX.format(8438923), PX.format(8438918)],
                  'Ask for a rematch?', 'Yes, or never again.',
                  'Beating you at chess is the easy part for a machine. Picking up the piece without knocking over the others is the hard one.\n\nRematch or not?',
                  '#chess #robotics #ai #robot #engineering', px(8438918, 8438923), box='black'),
    'sin-6': post('sin', 6, 1, 'punch', 'Unpopular opinion: a robot should fall more.',
                  ['A perfect demo teaches nobody.', 'Every crash is a free lesson.'],
                  [PX.format(8294606), PX.format(8294553), PX.format(8294559), PX.format(8294606)],
                  'Agree or disagree?', 'Defend your side below.',
                  'Nobody posts the video where it falls. That is the one we would learn from.\n\nWhat did your last failure teach you?',
                  '#robotics #startups #engineering #robot #buildinpublic', px(8294606, 8294553, 8294559)),
}

if __name__ == '__main__':
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for name, spec in POSTS.items():
        (out / f'{name}.json').write_text(json.dumps(spec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
