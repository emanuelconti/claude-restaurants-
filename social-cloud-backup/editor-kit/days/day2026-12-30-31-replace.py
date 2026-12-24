#!/usr/bin/env python3
"""SocialPerks 30 December slots 2, 4, 6 and 7 and 31 December slots 2, 4, 6 and 7, Sowld 30 December slots 2, 3, 5 and 6 and
31 December slots 2, 3 and 6: one-line posts replaced by lists that give something (owner, 24 December). Writes the specs for
europe_photo_item.py; nothing is drawn here.

    python3 day2026-12-30-31-replace.py <folder>
"""
import json
import sys
from pathlib import Path

PX = lambda n, crop='': f'https://images.pexels.com/photos/{n}/pexels-photo-{n}.jpeg?auto=compress&w=1600' + (f'#crop={crop}' if crop else '')
NA = lambda n, size='large', crop='': f'https://images-assets.nasa.gov/image/{n}/{n}~{size}.jpg' + (f'#crop={crop}' if crop else '')
GIFT = lambda n: f'editorial/sources/2026-12-gifts/{n}.jpg#crop=0.0425,0.038,0.9575,0.681'
PEX = [dict(by='Pexels', license='Pexels licence')]
OWN = PEX + [dict(by='SocialPerks, our own 3D gift', license='own work')]
NAS = [dict(by='NASA, NASA/JPL-Caltech, NASA/JPL-Caltech/MSSS', license='NASA media')]
SALAD = '“I only had a salad.” Every group has one: best SocialPerks post in OPTIMISATION.md on 24 December (12 likes); same table, same argument'
SIGNS = '3 signs you found a real Barcelona bar: best SocialPerks carousel on Instagram in OPTIMISATION.md (1 like, a tiny sample)'
ASK = 'Ask one customer for honest feedback: best Sowld carousel on Instagram in OPTIMISATION.md (1 like, a tiny sample); numbered list of 24 December'


def post(brand, day, slot, fmt, box, title, points, photos, cta, line, body, tags, credits, gives, model, **k):
    return dict(brand=brand, date=f'2026-12-{day}', slot=slot, format=fmt, layout='native', box=box, title=title, points=points,
                photos=photos, cta=dict(title=cta, line=line), body=body, tags=tags, credits=credits, gives=gives, model=model, **k)


POSTS = {
    # 30 December, SocialPerks
    'sp-30-2-faltan': post('sp', 30, 2, 15, 'black', '6 cosas que siempre faltan en Nochevieja', [
        ['Hielo.', 'Compra el doble. Y hazle sitio hoy en el congelador.'],
        ['Uvas de más.', 'Siempre llega alguien sin las suyas.'],
        ['Un segundo abridor.', 'El primero desaparece a las diez.'],
        ['Sillas.', 'Cuéntalas hoy. Cuenta también la del escritorio.'],
        ['Un cargador a la vista.', 'A las doce y cinco, todos al móvil. Al uno por ciento.'],
        ['La vuelta a casa.', 'Decide hoy cómo volvéis. A las cinco nadie decide bien.']],
        [PX(8879619), PX(11931271), PX(15624465, '0,0.1,1,0.933'), PX(3513203, '0.1,0,0.5,0.625'), PX(7193573), PX(5208772, '0,0.06,1,0.893'), PX(9174340, '0.3,0,0.833,1'), PX(4667189)],
        '¿Quién trae el hielo?', 'Etiquétalo. Así no hay excusas.',
        'Mañana a las once de la noche alguien abrirá el congelador y se hará el silencio.\n\nGuarda la lista, repártela en el grupo y que cada uno traiga una cosa.\n\n¿Qué faltó en tu última Nochevieja?',
        '#nochevieja #cenadenochevieja #amigos #planes #socialperks', PEX,
        'Can split six things between the guests today, so that nothing is missing tomorrow night.', SALAD, lang='es',
        text_y=[0.72, 0.74, 0.04, 0.04, 0.04, 0.04, 0.04, 0.74]),
    'sp-30-4-luck': post('sp', 30, 4, 15, 'bare', "5 lucky rules for New Year's Eve in Spain", [
        ['Wear something red.', "Underwear, mostly. Some say it only works if it's a gift."],
        ['Put gold in your glass.', 'A ring in the cava. Then one gulp. Not the ring.'],
        ['Eat 12 grapes.', 'One per chime. The hard part is not laughing.'],
        ['Right foot first.', 'Your first step after midnight. Literally.'],
        ['Eat lentils.', "They look like small coins. That's the whole theory."]],
        [PX(6224340), PX(6139354, '0.3,0,0.833,1'), PX(14930215, '0,0.1,1,0.933'), PX(13672739, '0,0.1,1,0.933'), PX(5716265, '0.3,0,0.833,1'), PX(13322408, '0,0,1,0.9375'), PX(6113255)],
        'Which one are you trying?', 'Do all five. Just in case.',
        "Nobody in Spain will swear that it works. Nobody skips it either.\n\nFind something red today: tomorrow the shops close early.\n\nWhat does your family do at midnight?",
        '#spain #nochevieja #newyearseve #traditions #socialperks', PEX,
        "Knows the five lucky things people do in Spain at New Year's Eve and can prepare them today.", SIGNS, lang='en',
        sources=['The Local Spain'], text_y=[0.72, 0.04, 0.74, 0.74, 0.04, 0.4, 0.74]),
    'sp-30-6-local': post('sp', 30, 6, 16, 'black', '5 cosas que tu local puede dejar listas hoy', [
        ['El horario del 1 y del 6.', 'Súbelo hoy a Google, en «horario especial».'],
        ['El mensaje del contestador.', '«Volvemos el día 2». Treinta segundos y cero llamadas perdidas.'],
        ['Las reservas de enero.', 'Deja el enlace abierto. Se reserva desde el sofá.'],
        ['Un regalo para Reyes.', 'Una cena, diez clases, un mes.'],
        ['La foto del equipo.', 'Hoy estáis todos. Súbela mañana y da las gracias.']],
        [PX(3752747, '0.24,0,0.773,1'), PX(16723181, '0,0.167,1,1'), PX(18186513), PX(8279460), GIFT('es-bar-rise'), PX(33934080), GIFT('es-cafe-closed')],
        'Prueba gratis.', 'trysocialperks.com',
        'Diez minutos antes del servicio y te vas tranquilo a cenar con los tuyos.\n\nEl regalo lo vendes tú, desde un enlace o un QR: tu cliente te paga en el momento y la otra persona viene con todo pagado. Nos quedamos el 10 %. Nada más.\n\n¿Cuál te falta?',
        '#hosteleria #restaurantes #negociolocal #reyes #socialperks', OWN,
        'A venue owner can leave five things ready today, before the holiday closes the door.', SIGNS, lang='es',
        text_y=[0.04, 0.76, 0.04, 0.04, 0.045, 0.74, 0.045]),
    'sp-30-7-dia1': post('sp', 30, 7, 15, 'bare', '5 planes para el 1 de enero sin reservar', [
        ['Churros antes de dormir.', 'Algunas churrerías abren de madrugada. Mira hoy cuál.'],
        ['El Concierto de Año Nuevo.', 'Desde Viena, a las 11:15. En la tele y en pijama.'],
        ['El primer baño del año.', 'En la Barceloneta, hacia mediodía. Se bañan ellos. Tú lleva café.'],
        ['Las sobras de la cena.', 'Invita a dos. Nadie quiere cocinar.'],
        ['Una peli con manta.', 'Elígela hoy. El día 1 nadie se pone de acuerdo.']],
        [PX(5716212, '0,0.167,1,1'), PX(14627085, '0.015,0,0.985,1'), PX(7095728, '0,0.1,1,0.933'), PX(4570836, '0.1,0,0.633,1'), PX(6728528, '0,0,1,0.833'), PX(7314970, '0,0.1,1,0.933'), PX(3764547)],
        '¿Con quién pasas el día 1?', 'Mándaselo. Ya tenéis plan.',
        'El día 1 casi todo está cerrado y medio grupo sigue durmiendo.\n\nCinco planes que cuestan poco o nada. Y ninguno pide reserva.\n\n¿Qué hacéis vosotros cada 1 de enero?',
        '#añonuevo #1deenero #barcelona #planes #socialperks', PEX,
        'Has five plans for New Year\'s Day that need no booking and cost little or nothing.', SIGNS, lang='es',
        text_y=[0.74, 0.74, 0.72, 0.74, 0.04, 0.04, 0.74]),
    # 31 December, SocialPerks
    'sp-31-2-buenano': post('sp', 31, 2, 14, 'bare', '5 señales de un buen año en tu bar', [
        ['Alguien pide «lo de siempre».', 'Y tú ya lo estás poniendo.'],
        ['Te eligieron para celebrar.', 'Un cumpleaños, un trabajo, un sí.'],
        ['Los de siempre traen gente nueva.', 'Nadie recomienda un sitio que le da igual.'],
        ['Te sabes los nombres.', 'De los clientes, de sus hijos y del perro.'],
        ['El equipo brinda junto.', 'Hoy, antes de abrir. Cinco minutos, todos.']],
        [PX(6284885, '0.2,0,0.733,1'), PX(9050571), PX(9543873, '0.13,0,0.663,1'), PX(4920887, '0.25,0,0.783,1'), PX(15175097, '0,0.05,1,0.883'), PX(4349746, '0.36,0,0.893,1'), GIFT('es-bar-closed2')],
        'Para Reyes, que regalen tu bar.', 'Prueba gratis: trysocialperks.com',
        'El último día del año se cuentan estas cosas, no las mesas.\n\n¿Tienes un local? Haz hoy la foto del equipo. ¿Eres cliente? Díselo a tu camarero antes de las uvas.\n\nY para Reyes, tu bar también se regala: te lo pagan a ti en el momento y nosotros nos quedamos el 10 %.',
        '#hosteleria #bares #camareros #reyes #socialperks', OWN,
        'A bar owner can see in five signs what went well this year and has one thing to do with the team today.', SIGNS, lang='es',
        text_y=[0.72, 0.74, 0.76, 0.76, 0.76, 0.03, 0.045]),
    'sp-31-4-mensajes': post('sp', 31, 4, 15, 'bare', '6 mensajes de feliz año que sí contestan', [
        ['«¿Te acuerdas de aquella cena?»', 'Para quien no ves desde verano. Contesta seguro.'],
        ['«Te debo una comida. ¿El día 9?»', 'Para quien te ayudó. Con fecha, no «un día».'],
        ['«Gracias por lo de marzo.»', 'Para quien estuvo. Sabe de qué hablas.'],
        ['«Te echo de menos. ¿Café en enero?»', 'Para la amiga que vive lejos. Por vídeo también vale.'],
        ['Una foto vuestra de este año.', 'Sin texto. No hace falta.'],
        ['«Ya estoy en casa.»', 'Para tu madre, a las seis. El más importante.']],
        [PX(3775160, '0.36,0,0.893,1'), PX(27177294, '0,0,0.533,1'), PX(11566309, '0,0.1,1,0.933'), PX(9789298), PX(18457617, '0,0.167,1,1'), PX(3585088, '0,0.05,1,0.883'), PX(8036690, '0,0.05,1,0.883'), PX(1452130, '0,0,1,0.833')],
        '¿Cuál mandas primero?', 'Cópialo y cambia el nombre.',
        '«Feliz año a todos» no lo contesta nadie. Una frase para una sola persona, sí.\n\nCopia una y mándala antes de la cena. A medianoche todos escriben a la vez.\n\n¿A quién le debes un mensaje desde verano?',
        '#nochevieja #felizaño #mensajes #amigos #socialperks', PEX,
        'Can copy six short New Year messages that people really answer, one for each kind of person.', SALAD, lang='es',
        text_y=[0.74, 0.74, 0.04, 0.74, 0.04, 0.03, 0.74, 0.03]),
    'sp-31-6-words': post('sp', 31, 6, 15, 'bare', '6 words you need tonight in Spain', [
        ['Nochevieja.', '“Old night”. The 31st of December.'],
        ['Cuartos.', 'Four double chimes. Hands off the grapes.'],
        ['Campanadas.', 'The twelve that count. One grape for each.'],
        ['Cotillón.', 'The party after midnight, and the bag with the paper hats.'],
        ['Recena.', 'Second dinner, hours after the first one.'],
        ['¡Feliz año!', 'With two kisses. Even people you just met.']],
        [PX(6224722, '0.4,0,0.933,1'), PX(13970777), PX(36112312, '0,0.1,1,0.933'), PX(11512094, '0,0,1,0.704'), PX(6113239, '0,0.05,1,0.883'), PX(36361401), PX(6224720, '0.2,0,0.733,1'), PX(14916319)],
        'Which one is new to you?', 'Save it. Midnight is close.',
        'Somebody will shout one of these at you tonight, with a mouth full of grapes.\n\nLearn them before dinner and you will look like you have lived here for years.\n\nWhich Spanish word did you learn this year?',
        '#spain #learnspanish #nochevieja #barcelona #socialperks', PEX,
        "Understands the six words everybody uses in Spain on New Year's Eve, before midnight.", SIGNS, lang='en',
        text_y=[0.74, 0.74, 0.74, 0.74, 0.04, 0.04, 0.74, 0.74]),
    'sp-31-7-resaca': post('sp', 31, 7, 17, 'bare', '5 mitos de la resaca, desmontados', [
        ['«Lo malo es mezclar.»', 'Cuenta cuánto bebes, no en qué orden.'],
        ['«Un café y como nuevo.»', 'Quita el sueño, no la resaca. Ni sirve para conducir.'],
        ['«Una caña y se pasa.»', 'Alivia un rato y la alarga.'],
        ['«Una ducha fría y listo.»', 'Espabila. La resaca sigue ahí.'],
        ['«Un paracetamol antes de dormir.»', 'Con alcohol puede dañar el hígado. Pregunta en la farmacia.']],
        [PX(6113299, '0,0.08,1,0.913'), PX(9756280), PX(6234106), PX(18553045), PX(5699778), PX(5722880), PX(10061393)],
        'Lo único que funciona: tiempo.', 'Y beber menos. Vuelve en metro.',
        'Esta noche alguien te va a dar un remedio infalible. Ninguno de estos cinco lo es.\n\nUn vaso de agua entre copa y copa ayuda a ir más despacio. Y si alguien se pone mal, llama al 112.\n\n¿Qué remedio te vendieron a ti?',
        '#nochevieja #resaca #mitos #salud #socialperks', PEX,
        'Knows which five hangover remedies do not work, and which one is dangerous, before the night starts.', SIGNS, lang='es',
        sources=['NIAAA, Hangovers'], text_y=[0.74, 0.74, 0.74, 0.74, 0.74, 0.74, 0.74]),
    # 30 December, Sowld
    'sin-30-2-investors': post('sin', 30, 2, 15, 'bare', '5 lines for your year-end investor update', [
        ['One number that moved.', 'Hours without a fault, units shipped, pilots signed. Pick one.'],
        ['What you built.', 'One photo of the real thing beats a paragraph.'],
        ['What broke.', 'Say it before somebody else does. Then say the fix.'],
        ['Money left, in months.', 'They all wonder. Nobody likes to ask.'],
        ['One thing you need.', 'A name, a part, a first customer. Never “any help”.']],
        [PX(1425146, '0.36,0,0.893,1'), PX(19544232, '0,0.167,1,1'), PX(8294561), PX(34404298, '0,0.25,1,0.954'), PX(33795954), PX(5279361), PX(30309577)],
        'Which line is hardest?', 'Write it today. Send it in January.',
        'Quiet days are good for this: twenty minutes, five lines, no slides.\n\nPeople can only help with what they know.\n\nThis is general advice. Check what your own agreement asks you to report.\n\nWhat would be your sixth line?',
        '#startups #robotics #founders #hardware #investors', PEX,
        'A founder can write the year-end update to investors in twenty minutes with five ready lines.', ASK, lang='en',
        text_y=[0.04, 0.76, 0.74, 0.03, 0.04, 0.74, 0.04]),
    'sin-30-3-marsdriving': post('sin', 30, 3, 15, 'white', '5 rules for driving on Mars', [
        ['No live steering.', 'A command takes 3 to 22 minutes to arrive.'],
        ['Send the whole day at once.', 'Usually one chance a day to send orders.'],
        ['Slow is fine.', "Perseverance's top speed: 152 metres an hour."],
        ["There's no GPS.", 'It compares photos to know how far it really moved.'],
        ['Check your wheels.', 'Curiosity photographs its own. There are holes.']],
        [NA('PIA26574', crop='0.524,0,1,1'), NA('PIA23214'), NA('PIA24741', crop='0.08,0,0.68,1'), NA('PIA26379', crop='0,0,0.6,1'), NA('PIA17945', 'orig', '0,0,0.687,1'), NA('PIA17751', 'orig', '0.2,0,0.788,1'), NA('PIA23240')],
        'Would you pass the test?', 'At least parking is free.',
        'Every drive on Mars starts as a list of instructions written on Earth.\n\nThe team sends the route, waits, and finds out from the photos how it went.\n\nWhat would you do with one message a day?',
        '#mars #nasa #rover #robotics #space', NAS,
        'Understands in five rules how a rover is really driven on Mars, from signal delay to worn wheels.', ASK, lang='en',
        sources=['NASA/JPL-Caltech'], cover='5 rules for driving on|Mars', text_y=[0.04, 0.72, 0.74, 0.74, 0.04, 0.74, 0.74]),
    'sin-30-5-closinglab': post('sin', 30, 5, 16, 'black', 'Closing the lab? 5 things to do first', [
        ['Leave batteries at about 40%.', 'Not full, not empty. Somewhere cool and dry.'],
        ['Unplug the chargers.', 'Nobody will be there to smell the smoke.'],
        ['Rest the arm on something.', 'Without power, some arms fall under their own weight.'],
        ['Push your code.', "If the only copy is on the robot, it isn't a copy."],
        ['Write down where you stopped.', "One line on the whiteboard. In January you won't remember."]],
        [PX(35280311, '0.08,0,0.613,1'), PX(698485, '0.22,0,0.722,1'), PX(18358118, '0.2,0,0.9,0.583'), PX(34194562, '0.2,0,0.733,1'), PX(19895773, '0.3,0,0.833,1'), PX(5310564, '0.3,0,0.833,1'), PX(34578079)],
        'What did you forget last year?', 'Ten minutes. Then go home.',
        'The robot will be fine until January. The batteries, the code and the mug on the bench, maybe not.\n\nSave this and walk round the lab once before you lock the door.\n\nWhat else is on your list?',
        '#robotics #engineering #lab #makers #holidays', PEX,
        'Can close a robotics lab for the holidays in ten minutes without finding dead batteries or lost code in January.', ASK, lang='en',
        sources=['Battery University'], text_y=[0.74, 0.74, 0.74, 0.74, 0.74, 0.74, 0.04]),
    'sin-30-6-armsafety': post('sin', 30, 6, 15, 'bare', '5 rules for standing near a robot arm', [
        ['Find the red button first.', 'Before you look at the robot.'],
        ["Stopped doesn't mean off.", 'It may be waiting for a signal. Then it moves.'],
        ['Stay outside its full reach.', 'The arm, the gripper and what it holds.'],
        ['Teach it slowly.', 'The usual limit is 250 millimetres a second.'],
        ['Lock the power before you touch it.', 'Your padlock, your key, your pocket.']],
        [PX(34194570, '0.34,0,0.873,1'), PX(19667586, '0,0.0625,1,1'), PX(8438863, '0,0,1,0.833'), PX(34207360, '0.36,0,0.893,1'), PX(8438990, '0.467,0,1,1'), PX(36740854), PX(9242174, '0.2,0,0.733,1')],
        'Who needs to read this?', 'Send it to the whole workshop.',
        'A robot arm does not know that you are there.\n\nThis is the short list, for visitors and for anyone on their first day. The rules of your own site come first.\n\nWhich one do people forget most?',
        '#robotics #safety #automation #engineering #manufacturing', PEX,
        'Knows five safety rules before standing next to an industrial robot for the first time.', ASK, lang='en',
        sources=['OSHA Technical Manual'], text_y=[0.04, 0.74, 0.74, 0.74, 0.76, 0.74, 0.74]),
    # 31 December, Sowld
    'sin-31-2-pitchdeck': post('sin', 31, 2, 17, 'bare', '5 things to delete from your pitch deck', [
        ['The word “revolutionary”.', 'Put a number there instead.'],
        ['The render.', 'A shaky video of the real robot says more.'],
        ['The trillion-dollar market.', 'Say who pays first, and how much.'],
        ['“We have no competitors.”', "You do. Sometimes it's a person with a broom."],
        ['The file name final_v9_REAL.', "Company, month, year. That's all."]],
        [PX(9432955), PX(32267578), PX(3862372, '0.3,0,0.833,1'), PX(8374286), PX(5591860), PX(17846111), PX(6234107)],
        'What goes first?', 'Ten minutes, before the party.',
        'Nobody has ever asked for a longer pitch deck.\n\nOpen yours, delete these five things and read it once out loud. It gets better every time something leaves.\n\nWhat did you cut from yours?',
        '#startups #pitchdeck #robotics #founders #hardware', PEX,
        'A founder can make the pitch deck clearer today by deleting five precise things.', ASK, lang='en',
        text_y=[0.04, 0.04, 0.64, 0.76, 0.74, 0.74, 0.04]),
    'sin-31-3-nightshift': post('sin', 31, 3, 15, 'bare', "5 robots that work through New Year's Eve", [
        ['The arm on the space station.', 'Out there all night. Sixteen sunrises in one day.'],
        ['Hera.', 'Flying around two asteroids since November. Nobody there to say cheers.'],
        ['BepiColombo.', 'Eight years to Mercury together. This month the two probes split up.'],
        ['About 4,000 ocean floats.', 'They sink two kilometres, measure, and come back every ten days.'],
        ['Your robot vacuum.', 'The confetti is its problem.']],
        [NA('iss073e0695491', crop='0.4,0,0.933,1'), NA('iss071e384199'), NA('LRC-2022-0926-H1_P_DART-000397', crop='0.3,0,0.593,0.55'), NA('GSFC_20171208_Archive_e001545', 'orig', '0.275,0,0.725,1').replace('.jpg', '.png'), PX(33262065), PX(8566455, '0.07,0,0.67,1'), NA('iss054e002538', crop='0.2,0,0.65,1')],
        'Which one deserves a toast?', 'Send it to whoever works tonight.',
        "While we count to twelve, they just carry on.\n\nSlide three is real: the same two asteroids on the screen of NASA's DART team, minutes before impact in 2022.\n\nAre you working tonight too? Say hi below.",
        '#space #robots #newyearseve #esa #nasa', [dict(by='NASA, NASA/JHUAPL/Carnegie Institution', license='NASA media')] + PEX,
        "Discovers five robots that are at work tonight, two of them with news from this very month.", ASK, lang='en',
        sources=['ESA', 'Argo'], text_y=[0.76, 0.74, 0.04, 0.04, 0.74, 0.04, 0.76]),
    'sin-31-6-resolutions': post('sin', 31, 6, 15, 'black', '5 resolutions for people who build robots', [
        ['Label every cable.', "In March you won't remember which one is which."],
        ['Film every test.', 'The strange fault always happens off camera.'],
        ['Change one thing at a time.', 'Change three and you learn nothing.'],
        ['Read the datasheet before you plug it in.', 'The magic smoke only comes out once.'],
        ["Show it before it's ready.", 'A stranger finds the problem in a minute.']],
        [PX(9242166, '0.24,0,0.773,1'), PX(4480525), PX(10217696, '0,0.05,1,0.883'), PX(7869033, '0.3,0,0.833,1'), PX(9242178, '0.3,0,0.833,1'), PX(9242175, '0.2,0,0.733,1'), PX(7927357, '0.4,0,0.933,1')],
        'Which one will you break first?', 'See you in February.',
        'Pick one. Changing five habits at once breaks rule number three.\n\nWrite it on a piece of tape and stick it on the bench, where you will see it in March.\n\nWhich one did you already promise last year?',
        '#robotics #makers #engineering #hardware #newyear', PEX,
        'Has five working habits that save hours on the next robot, and picks one for January.', ASK, lang='en',
        text_y=[0.74, 0.04, 0.74, 0.74, 0.74, 0.04, 0.74]),
}

if __name__ == '__main__':
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for name, spec in POSTS.items():
        (out / f'{name}.json').write_text(json.dumps(spec, indent=1, ensure_ascii=False), encoding='utf-8')
