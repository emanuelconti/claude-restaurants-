#!/usr/bin/env python3
"""SocialPerks slots 3, 4, 5, 7 and Sowld slots 4, 5, 7 of 25 December 2026: one-line posts replaced by lists that give
something (owner, 24 December). Writes the specs for europe_photo_item.py; nothing is drawn here.

    python3 day2026-12-25-replace.py <folder>
"""
import json
import sys
from pathlib import Path

D = '2026-12-25'
PX = lambda n: f'https://images.pexels.com/photos/{n}/pexels-photo-{n}.jpeg?auto=compress&w=1600'
NA = lambda n, size='large': f'https://images-assets.nasa.gov/image/{n}/{n}~{size}.jpg'
PEX = [dict(by='Pexels', license='Pexels licence')]
NAS = [dict(by='NASA', license='NASA media, public domain')]
SPM = '3 signs you found a real Barcelona bar: best SocialPerks carousel on Instagram in OPTIMISATION.md (1 like, a tiny sample)'
SIM = 'Ask one customer for honest feedback: best Sowld carousel on Instagram in OPTIMISATION.md (1 like, a tiny sample); numbered list of 24 December'


def post(brand, slot, fmt, box, title, points, photos, cta, line, body, tags, credits, gives, **k):
    return dict(brand=brand, date=D, slot=slot, format=fmt, layout='native', box=box, title=title, points=points, photos=photos,
                cta=dict(title=cta, line=line), body=body, tags=tags, credits=credits, gives=gives,
                model=SPM if brand == 'sp' else SIM, **k)


POSTS = {
    'sp-frases': post('sp', 3, 15, 'black', '5 frases para cambiar de tema en la mesa', [
        ['«¿De quién era esta receta?»', 'Se acaba la pelea. Ahora toca hablar de la abuela.'],
        ['«¿Cuál fue tu primer trabajo?»', 'Todo el mundo tiene una historia. Casi siempre es mala.'],
        ['«¿Os acordáis de aquel viaje?»', 'Cada uno lo cuenta distinto. Da para media hora.'],
        ['«¿Qué canción ponemos?»', 'Quien discutía ya está buscando la suya en el móvil.'],
        ['«¿Quién quiere café?»', 'Media mesa se levanta. La discusión se queda sentada.']],
        [PX(5638744), PX(5638752), PX(5638812), PX(5638818), PX(5638815), PX(3754296), PX(5638819)],
        '¿Cuál usas hoy?', 'Guárdalas antes del postre.',
        'Siempre sale el tema. Siempre antes del turrón.\n\nGuarda estas cinco frases y suelta una cuando alguien suba la voz.\n\n¿Qué tema está prohibido en tu mesa?',
        '#navidad #familia #sobremesa #cenasfamiliares #socialperks', PEX,
        'Can stop an argument at the Christmas table with a sentence to copy.', lang='es', text_y=0.6),
    'sp-invitado': post('sp', 4, 14, 'white', '5 señales de que volverán a invitarte', [
        ['Llegas diez minutos tarde.', 'A la hora exacta, quien cocina todavía está en la ducha.'],
        ['Traes hielo.', 'Siempre falta y nadie se acuerda de comprarlo.'],
        ['Pruebas la salsa rara.', 'Alguien la hizo con miedo. Le acabas de arreglar el día.'],
        ['Preguntas «¿dónde van los platos?»', 'Si dices «¿ayudo?», siempre te responden que no.'],
        ['Te vas a tiempo.', 'Primer bostezo en el sofá: abrigo, besos y a casa.']],
        [PX(6954052), PX(6954050), PX(4667190), PX(372888), PX(3951673), PX(4047830), PX(6954048)],
        '¿Cuántas cumples?', 'Mándaselo a quien nunca trae hielo.',
        'Hoy comes en casa de alguien. Mañana puede que también, si haces esto.\n\n¿Cuántas cumples de cinco? Sin mentir.',
        '#navidad #invitados #amigos #cenas #socialperks', PEX,
        'Knows five small things to do today as a guest, so the hosts want them back.', lang='es'),
    'sp-juegos': post('sp', 5, 15, 'bare', '5 juegos de sobremesa sin cartas ni pantallas', [
        ['Dos verdades y una mentira.', 'Cada uno cuenta tres cosas. Los demás buscan la falsa.'],
        ['¿Quién soy?', 'Un nombre en un papel, en la frente. Solo preguntas de sí o no.'],
        ['Películas con mímica.', 'Un minuto y sin hablar. Señalar el póster no vale.'],
        ['Palabras encadenadas.', 'Casa, sapo, pozo. Quien se quede en blanco recoge la mesa.'],
        ['La historia a medias.', 'Cada uno añade una frase. Nadie sabe cómo acaba.']],
        [PX(6224643), PX(6224711), PX(6224714), PX(6224717), PX(6224689), PX(6224692), PX(6224645)],
        '¿Cuál jugáis hoy?', 'Guárdalo para después del café.',
        'Para esa hora en la que ya no cabe más turrón y todos miran el móvil.\n\nNo hace falta comprar nada: papel, boli y poca vergüenza.\n\n¿A qué se juega en tu casa?',
        '#sobremesa #juegos #navidad #familia #socialperks', PEX,
        'Can start one of five games at the table right now, with nothing to buy.', lang='es', text_y=0.6),
    'sp-leftovers': post('sp', 7, 15, 'black', '5 things to make with Christmas leftovers', [
        ['Garlic prawns.', 'Hot oil, garlic, chilli. Cooked prawns need one minute.'],
        ['Rice with real stock.', 'Boil the prawn shells for twenty minutes. That water is the flavour.'],
        ['Toast for dinner.', 'Last bits of cheese, tomato, any salad. Nobody cooks tonight.'],
        ['Hot chocolate.', 'Melt the chocolates nobody picked into hot milk.'],
        ["Tomorrow's breakfast.", 'Yogurt, then the fruit and nuts still on the table.']],
        [PX(5638751), PX(8879618), PX(16743489), PX(8230018), PX(372884), PX(8230017), PX(3754301)],
        'Which one first?', 'Send it to whoever has the fridge.',
        'Nobody needs turkey sandwiches until January.\n\nFive easy ones, from the prawns to the chocolates nobody picked.\n\nWhat is always left over at your place?',
        '#leftovers #christmasfood #easyrecipes #foodie #socialperks', PEX,
        'Can turn five usual Christmas leftovers into something to eat today or tomorrow.', lang='en'),
    'sin-failures': post('sin', 4, 17, 'white', '5 robot failures that teach you to build', [
        ['Mars Climate Orbiter mixed two unit systems.', 'Write the unit next to every number you send.'],
        ["InSight's digger couldn't dig on Mars.", 'The sand clumped. Test on the worst ground, not the nicest.'],
        ['Spirit got stuck in soft soil.', 'Engineers copied the trap on Earth. Keep a twin to test on.'],
        ["Genesis never opened its parachute.", 'A switch was designed in backwards. Make parts that fit only one way.'],
        ["Galileo's big antenna never opened.", 'It used the small one instead. Always build a plan B.']],
        [NA('PIA24263', 'orig'), NA('KSC-98pc1084', 'orig'), NA('PIA23373', 'orig'), NA('PIA12103', 'medium'), NA('KSC-01pp1298', 'orig'), NA('PIA23616') + '#crop=0,0,0.5,1', NA('PIA24099', 'orig')],
        'What did your worst bug teach you?', 'Save it before your next build.',
        "The best engineers alive made these mistakes. You can skip them.\n\nWhich one have you already made?",
        '#robotics #engineering #nasa #robots #maker', NAS,
        'Can check their own build against five real failures and the fix for each.', sources=['NASA Science and NASA/JPL mission pages'], text_y=0.58),
    'sin-start': post('sin', 5, 15, 'black', '5 free ways to start robotics this week', [
        ['Build a circuit without buying parts.', 'Tinkercad Circuits simulates an Arduino in your browser.'],
        ['Read a real textbook.', 'Modern Robotics has a free preprint online, with videos.'],
        ['Learn the software many robots run.', 'The ROS 2 tutorials start with a small turtle on screen.'],
        ['Study a Mars rover.', "JPL's Open Source Rover plans are free. Only the parts cost money."],
        ['Take a Stanford class at home.', 'Introduction to Robotics, CS223A. Online, at no charge.']],
        [NA('KSC-20220526-PH-JBS01_0134'), NA('KSC-20220523-PH-JBS01_0078'), PX(10326694), NA('KSC-20220523-PH-JBS01_0009'), NA('KSC-20220526-PH-JBS01_0043'), PX(4047828), NA('KSC-20220526-PH-JBS01_0069')],
        'Which one do you open first?', 'Save it for a slow day.',
        'You have a few free days and a laptop. That is enough to start.\n\nAll five are free. Search the name and you are in.\n\nWhat would you add?',
        '#robotics #learnrobotics #arduino #ros2 #engineering', NAS + PEX,
        'Can start learning robotics today with five free, named resources.', sources=['Tinkercad', 'Northwestern University', 'ROS', 'NASA/JPL', 'Stanford SEE'], text_y=0.62),
    'sin-demo': post('sin', 7, 15, 'bare', '5 questions to ask any robot demo video', [
        ['Is it playing at real speed?', 'Look in the corner for 1x, 4x or 10x.'],
        ['Is somebody steering it?', 'If nobody says "autonomous", ask who holds the controls.'],
        ['How many tries did it take?', 'One perfect take can hide fifty bad ones.'],
        ['Has it seen this room before?', 'A new room is the real exam.'],
        ['What happens when it fails?', 'Good teams show the fall, and how it gets up.']],
        [NA('NHQ202410240015'), NA('KSC-20190605-PH_KLS02_0051'), NA('KSC-20190605-PH_KLS02_0067'), NA('KSC-20190605-PH_KLS02_0023'), NA('iss060e007162'), NA('KSC-20190605-PH_KLS02_0095'), NA('NHQ202410240016')],
        'Which question gets skipped most?', 'Send it to the friend who shares robot videos.',
        'A robot folds a shirt and everybody claps. Ask these five things first.\n\nIn the photos: three real NASA robots, Robonaut 2, RASSOR and Astrobee.\n\nWhich one would you ask us?',
        '#robotics #robots #ai #physicalai #engineering', NAS,
        'Can judge any robot video in a minute with five questions.', text_y=0.62),
}

if __name__ == '__main__':
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for name, spec in POSTS.items():
        (out / f'{name}.json').write_text(json.dumps(spec, indent=1, ensure_ascii=False), encoding='utf-8')
