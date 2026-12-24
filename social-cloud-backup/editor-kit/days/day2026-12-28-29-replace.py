#!/usr/bin/env python3
"""SocialPerks 28 December slots 2, 3, 4, 5, 6 and 8 and 29 December slots 2, 4, 6 and 7, Sowld 28 December slots 2 to 6 and
29 December slots 2, 3 and 6: one-line posts replaced by lists that give something (owner, 24 December). Writes the specs for
europe_photo_item.py; nothing is drawn here.

    python3 day2026-12-28-29-replace.py <folder>
"""
import json
import sys
from pathlib import Path

PX = lambda n, crop='': f'https://images.pexels.com/photos/{n}/pexels-photo-{n}.jpeg?auto=compress&w=1600' + (f'#crop={crop}' if crop else '')
PNG = lambda n, crop='': PX(n, crop).replace('.jpeg', '.png')
NA = lambda n, size='large', crop='': f'https://images-assets.nasa.gov/image/{n}/{n}~{size}.jpg' + (f'#crop={crop}' if crop else '')
GIFT = lambda n: f'editorial/sources/2026-12-gifts/{n}.jpg#crop=0.0425,0.038,0.9575,0.681'
PEX = [dict(by='Pexels', license='Pexels licence')]
OWN = PEX + [dict(by='SocialPerks, our own 3D gift', license='own work')]
NAS = [dict(by='NASA', license='NASA media, public domain')]
SALAD = '“I only had a salad.” Every group has one: best SocialPerks post in OPTIMISATION.md on 24 December (12 likes); same table, same argument'
SIGNS = '3 signs you found a real Barcelona bar: best SocialPerks carousel on Instagram in OPTIMISATION.md (1 like, a tiny sample)'
ASK = 'Ask one customer for honest feedback: best Sowld carousel on Instagram in OPTIMISATION.md (1 like, a tiny sample); numbered list of 24 December'


def post(brand, day, slot, fmt, box, title, points, photos, cta, line, body, tags, credits, gives, model, **k):
    return dict(brand=brand, date=f'2026-12-{day}', slot=slot, format=fmt, layout='native', box=box, title=title, points=points,
                photos=photos, cta=dict(title=cta, line=line), body=body, tags=tags, credits=credits, gives=gives, model=model, **k)


POSTS = {
    # 28 December, SocialPerks (Santos Inocentes, the Spanish day of pranks)
    'sp-28-2-inocentadas': post('sp', 28, 2, 15, 'black', '5 inocentadas que no enfadan a nadie', [
        ['El móvil en finés.', 'Cambia el idioma. Y apunta antes cómo se vuelve atrás.'],
        ['El monigote en la espalda.', 'Papel, celo y una palmadita. Nunca falla.'],
        ['La mesa a nombre de Inocente.', 'Reserva para todos y deja que pregunte tu amigo.'],
        ['El menú de Nochevieja a 400 euros.', 'Mándalo al grupo. El de verdad, un minuto después.'],
        ['Un papelito bajo el ratón.', 'No se mueve. Al darle la vuelta lee: «¡Inocente!».']],
        [PX(4923035, '0,0,1,0.833'), PX(33736848, '0,0.167,1,1'), PX(7015915), PX(19766948, '0.22,0,0.753,1'), PX(6184767), PX(5745010, '0.27,0,0.803,1'), PX(5234250, '0,0,1,0.833')],
        '¿A quién se la haces?', 'Mándaselo después, no antes.',
        'Hoy, 28 de diciembre, está permitido.\n\nLa regla es una: si no se arregla en un minuto, no es una broma.\n\n¿Cuál te han hecho a ti?',
        '#santosinocentes #inocentadas #bromas #amigos #socialperks', PEX,
        'Can play five harmless jokes today, each one ready in two minutes.', SIGNS, lang='es',
        text_y=[0.03, 0.05, 0.72, 0.05, 0.72, 0.04, 0.7]),
    'sp-28-3-prankday': post('sp', 28, 3, 15, 'bare', "Spain's prank day is today: 5 things to know", [
        ["It isn't the 1st of April.", "In Spain the jokes come on 28 December. That's today."],
        ['Check your back.', 'The classic is a paper doll, taped on without you noticing.'],
        ['Read the news twice.', 'Some newspapers slip in a fake story, just for today.'],
        ['One town throws flour and eggs.', 'Ibi, near Alicante. A mock army runs the town until sunset.'],
        ['If you fall for it, smile.', "They'll call you “inocente”. It's nothing personal."]],
        [PX(16374127, '0.22,0,0.753,1'), PX(29988784, '0,0,1,0.833'), PX(15686338), PX(7255370, '0.3,0,0.833,1'), PX(784633, '0,0,1,0.833'), PX(5055262, '0,0.1,1,0.933'), PX(6974933, '0.233,0,0.767,1')],
        'Did you fall for one today?', 'Tell us which one.',
        "If something sounds too strange today, wait five minutes.\n\n28 December is Santos Inocentes, Spain's own April Fools'. Friends, offices and newspapers all play.\n\nHas anyone got you yet?",
        '#spain #barcelona #santosinocentes #livinginspain #socialperks', PEX,
        'A visitor or newcomer understands the strange jokes of today and does not fall for them.', SIGNS, lang='en',
        sources=['Ajuntament de Barcelona, Sants Innocents', 'Euronews, Els Enfarinats of Ibi'], text_y=[0.68, 0.74, 0.05, 0.74, 0.74, 0.03, 0.74]),
    'sp-28-4-nochevieja': post('sp', 28, 4, 15, 'white', '5 preguntas antes de reservar la Nochevieja', [
        ['«¿Qué entra en el precio?»', 'Vino, cava, uvas y cotillón. O solo el plato.'],
        ['«¿Hasta cuándo puedo cancelar?»', 'Alguien del grupo se pondrá malo. Siempre pasa.'],
        ['«¿A qué hora sale el postre?»', 'Si llega a las doce y diez, mal plan.'],
        ['«¿Se ven las campanadas?»', 'Pide la mesa que mira a la tele.'],
        ['«¿Cuándo hay que irse?»', 'Unos recogen a la una. Otros ponen música.']],
        [PX(5847900, '0.42,0,0.95,1'), PX(5083578, '0,0.1,1,0.933'), PX(9832717, '0.08,0,0.613,1'), PX(30748774, '0,0.167,1,1'), PX(9807275, '0,0.05,1,0.883'), PX(3771124, '0.45,0,0.983,1'), PX(3171736, '0,0,1,0.833')],
        '¿Quién llama?', 'El que lee esto, llama.',
        'Quedan tres días y en el grupo nadie ha llamado.\n\nCopia estas cinco preguntas. Se hacen en dos minutos y te ahorran la sorpresa cuando llega la cuenta.\n\n¿Cenas fuera o en casa?',
        '#nochevieja #cenadenochevieja #planes #amigos #socialperks', PEX,
        'Can call a restaurant today and know the real price, the cancellation and the end of the New Year dinner.', SIGNS, lang='es',
        text_y=[0.04, 0.04, 0.74, 0.04, 0.74, 0.74, 0.74]),
    'sp-28-5-nye': post('sp', 28, 5, 17, 'black', "5 New Year's Eve mistakes in Barcelona", [
        ['Looking for dinner on the night.', 'Many places serve one set menu that night. Book today.'],
        ['Eating the grapes too early.', "Four double chimes come first. Those don't count."],
        ['Arriving at Montjuïc at midnight.', 'The free show starts at 11:50 pm, on Avinguda Maria Cristina.'],
        ['Waiting for a taxi home.', 'The metro runs all night on the 31st.'],
        ['Making shopping plans for the morning.', "Most shops are shut on the 1st. The beach isn't."]],
        [PX(10515226, '0,0,1,0.833'), PX(734562), PX(7903978, '0,0.1,1,0.933'), PX(6446807, '0.25,0,0.755,1'), PX(12919925, '0,0.167,1,1'), PX(34998186, '0.3,0,0.833,1'), PX(18068018, '0,0.1,1,0.933')],
        'Where will you be at midnight?', 'Send this to your group.',
        "Grapes, chimes, fireworks, metro: New Year's Eve here has its own rules.\n\nSave this for the 31st. You will want it at about 11:40 pm.\n\nWho are you spending it with?",
        '#barcelona #newyearseve #thingstodoinbarcelona #spain #socialperks', PEX,
        "Knows five things that spoil New Year's Eve in Barcelona and how to avoid each one.", SIGNS, lang='en',
        sources=['Ajuntament de Barcelona, Nadal 2026', 'TMB, Christmas timetable 2026'], text_y=[0.03, 0.04, 0.03, 0.74, 0.04, 0.04, 0.04]),
    'sp-28-6-uvas': post('sp', 28, 6, 16, 'bare', '5 trucos para acabar las 12 uvas', [
        ['Pélalas y quita las pepitas.', 'Por la tarde. A las doce ya no hay tiempo.'],
        ['Elige las pequeñas.', 'Dan la misma suerte y caben mejor.'],
        ['Espera a que acaben los cuartos.', 'Primero suenan cuatro dobles. Las uvas vienen después.'],
        ['Una uva por campanada.', 'Tienes unos tres segundos. Mastica y no hables.'],
        ['A los pequeños, nunca enteras.', 'Menores de cinco años: peladas y en cuartos, a lo largo.']],
        [PX(30879319, '0,0.1,1,0.933'), PX(5424676, '0.35,0,0.883,1'), PX(1098537, '0.3,0,0.75,1'), PX(35350508, '0,0.08,1,0.913'), PX(5946087, '0,0.12,1,0.953'), PX(5083238, '0.13,0,0.663,1'), PX(14822892, '0,0.08,1,0.913')],
        '¿Tú llegas a las doce?', 'Mándaselo a quien se queda en ocho.',
        'Cada año alguien llega a la octava campanada con la boca llena y mirando al techo.\n\nEste año no vas a ser tú. Guárdalo para el 31.\n\n¿Cuántas te comiste el año pasado?',
        '#nochevieja #uvas #campanadas #trucos #socialperks', PEX,
        'Can finish the twelve grapes on time and knows how to give them safely to small children.', SIGNS, lang='es',
        sources=['Asociación Española de Pediatría'], text_y=[0.72, 0.03, 0.72, 0.03, 0.72, 0.03, 0.03]),
    'sp-28-8-questions': post('sp', 28, 8, 15, 'black', '5 questions better than “How are you?”', [
        ['“What made you laugh this week?”', 'Nobody answers “fine, and you?” to this one.'],
        ['“What did you change your mind about?”', 'It was a long year. Everybody has one.'],
        ['“Where would you take me for dinner?”', 'You learn their taste. And you get a plan.'],
        ['“Who do you miss?”', 'Ask it late. Then let them talk.'],
        ['“What are you looking forward to?”', "If there's nothing, book something together."]],
        [PX(6621646), PX(696218, '0.46,0,0.993,1'), PX(5055745, '0.12,0,0.7,1'), PX(10594753, '0,0,1,0.833'), PX(6565249, '0,0.12,1,0.953'), PX(5966307, '0.2,0,0.733,1'), PX(1269025, '0.07,0,0.603,1')],
        'Which one would you answer?', 'Try one tonight.',
        'You ask “how are you?”, they say “fine”, and that was the conversation.\n\nChange the question. Pick one of these five and ask it at the next dinner.\n\nWhich one would you like to be asked?',
        '#friends #dinner #conversation #barcelona #socialperks', PEX,
        'Has five questions to start a real conversation at the next dinner.', SALAD, lang='en',
        text_y=[0.04, 0.72, 0.72, 0.72, 0.72, 0.72, 0.72]),
    # 29 December, SocialPerks
    'sp-29-2-paella': post('sp', 29, 2, 14, 'bare', '5 signs the paella is a trap', [
        ['Ten paellas on a photo board.', 'Same board on every door? Probably the same freezer.'],
        ['It arrives in ten minutes.', 'Cooked for you, it takes at least twenty.'],
        ['They sell it for one.', 'Real ones usually start at two people.'],
        ["It's neon yellow.", 'Saffron gives gold. Neon is food colouring.'],
        ['Someone outside calls you in.', "Good rice places don't need to."]],
        [PX(32629172), PX(17699592), PX(916416, '0,0,0.8,1'), PX(6183909, '0,0.1,1,0.933'), PX(33041124, '0.25,0,0.7,1'), PX(17126646, '0.35,0,0.8,1'), PX(24906297, '0.2,0,0.733,1')],
        'Where did you eat the best one?', 'Drop the name. We all need it.',
        "The good signs are boring: a short menu, two people minimum, twenty minutes of waiting and a full room at lunch.\n\nSave it for your next day by the sea.\n\nDid you fall for one? We won't tell.",
        '#paella #spain #barcelona #foodtips #socialperks', PEX,
        'Can tell a real paella from a frozen one before ordering.', SIGNS, lang='en',
        text_y=[0.04, 0.03, 0.72, 0.03, 0.72, 0.74, 0.72]),
    'sp-29-4-cierra': post('sp', 29, 4, 15, 'bare', '5 cosas de 5 minutos para cerrar el año', [
        ['Reserva la primera cena de enero.', 'Enero se hace corto cuando tiene un viernes apuntado.'],
        ['Borra cien fotos.', 'Capturas, recibos y el mismo plato seis veces.'],
        ['Llama a quien no has visto.', 'Cinco minutos. Acaban siendo veinte y no pasa nada.'],
        ['Devuelve lo prestado.', 'El libro, el táper y los veinte euros.'],
        ['Busca los vales sin usar.', 'En los cajones y en el correo: escribe «regalo».']],
        [PX(3783513, '0.28,0,0.813,1'), PX(323503, '0.27,0,0.803,1'), PX(17579541, '0,0.15,1,0.983'), PX(10397353, '0,0.15,1,0.983'), PX(7054537), PX(7318933, '0.27,0,0.803,1'), PX(19696524, '0,0.1,1,0.933')],
        '¿Cuál haces ahora?', 'Con una ya cuenta.',
        'Hoy es 29 y casi todo está parado. Buen día para cinco cosas pequeñas.\n\nNinguna pasa de cinco minutos. La tercera es la que más se agradece.\n\n¿Cuál llevas todo el año dejando para mañana?',
        '#findeaño #planes #amigos #barcelona #socialperks', PEX,
        'Can finish five small things left behind this year, each in five minutes.', SIGNS, lang='es',
        text_y=[0.03, 0.72, 0.03, 0.03, 0.72, 0.03, 0.72]),
    'sp-29-6-mercado': post('sp', 29, 6, 15, 'bare', '5 cosas que pedir en la barra del mercado', [
        ['«¿Qué ha llegado hoy?»', 'Lo mejor no está en la carta. Está en el hielo.'],
        ['Gambas a la plancha.', 'Las ves crudas y las comes a los cinco minutos.'],
        ['Un plato de cuchara.', 'Garbanzos, callos o cap i pota. Mejor por la mañana.'],
        ['Un pincho de tortilla.', 'Pregunta si está recién hecha. Cambia todo.'],
        ['Un vermut con aceitunas.', 'A la una, de pie y sin prisa.']],
        [PX(17626644, '0.3,0,0.833,1'), PX(19443554, '0.2,0,0.8,1'), PX(20923043), PX(12896844, '0.15,0,0.683,1'), PX(14941247, '0,0.1,1,0.933'), PX(4109905, '0,0,1,0.833'), PX(17070805, '0,0.05,1,0.883')],
        '¿Cuál es tu mercado?', 'Escríbelo abajo. Vamos.',
        'Un sitio sin reserva, con el pescado a dos metros y un taburete que no combina con nada.\n\nGuarda la lista para el sábado y ve por la mañana: después queda menos.\n\n¿Con quién irías?',
        '#mercado #tapas #vermut #comerbien #socialperks', PEX,
        'Knows what to order at the bar of a market, from what came in today to the vermouth.', SIGNS, lang='es',
        text_y=[0.74, 0.72, 0.03, 0.74, 0.03, 0.74, 0.04]),
    'sp-29-7-dudas': post('sp', 29, 7, 15, 'black', '¿Vender regalos en tu local? 5 dudas, respondidas', [
        ['«¿Cuánto cuesta probar?»', 'Nada. Sin tarjeta: 30 días o los 3 primeros regalos.'],
        ['«¿Y después?»', '290 €: nuestro 10 % por adelantado de tus primeros 2.900 €.'],
        ['«¿Quién cobra?»', 'Tú. El cliente te paga a ti en el momento.'],
        ['«¿Y si vendo poco?»', 'A los 90 días puedes pedir la parte que no hayamos ganado.'],
        ['«¿Qué recibe la otra persona?»', 'Un mensaje con una caja 3D y el nombre de tu local.']],
        [PX(6205523, '0,0,1,0.91'), PX(4473399, '0.4,0,0.933,1'), PX(5900077, '0.42,0,0.953,1'), PX(5835018, '0.4,0,0.933,1'), PX(3752746, '0.08,0,0.613,1'), GIFT('es-bar-closed'), GIFT('es-brunch-open')],
        'Prueba gratis.', 'trysocialperks.com',
        'Una cena, diez clases, un mes de gimnasio: tu cliente lo compra desde un enlace o un QR, y quien lo recibe viene con todo pagado.\n\nNosotros nos quedamos el 10 % de los regalos que vendes. Nada más.\n\nReyes es el 6 de enero. ¿Qué regalarían de tu local?',
        '#hosteleria #negociolocal #restaurantes #reyes #socialperks', OWN,
        'A venue owner has the five answers needed to decide about selling gifts: price, who is paid, what if little is sold.', SIGNS, lang='es',
        text_y=[0.72, 0.72, 0.74, 0.04, 0.04, 0.045, 0.045]),
    # 28 December, Sowld
    'sin-28-2-films': post('sin', 28, 2, 15, 'black', '5 robot films worth your evening', [
        ['WALL·E (2008).', 'A robot alone with our rubbish. Almost no words at first.'],
        ['The Wild Robot (2024).', 'Lost on an island, she raises an orphan gosling.'],
        ['Robot Dreams (2023).', 'A dog builds a friend in New York. No dialogue at all.'],
        ['Robot & Frank (2012).', 'A retired thief plans one more break-in, with his care robot.'],
        ['The Iron Giant (1999).', 'A boy hides a giant robot. A flop then, a classic now.']],
        [PX(9807271, '0,0.12,1,0.953'), PX(128421, '0.2,0,0.733,1'), PX(4272085, '0.3,0,0.94,1'), PX(18672597, '0,0.12,1,0.953'), PX(4021565, '0.25,0,0.783,1'), PX(4013157, '0,0.02,1,0.77'), PX(3853993, '0.4,0,0.933,1')],
        'Which one is missing?', 'Add it below.',
        'Five evenings sorted, until New Year.\n\nEach one asks a better question about robots than most headlines do.\n\nWhich one made you cry? Be honest.',
        '#robots #movies #thewildrobot #walle #robotics', PEX,
        'Has five good films about robots to choose from tonight, with one reason for each.', ASK, lang='en',
        text_y=[0.03, 0.04, 0.03, 0.04, 0.74, 0.76, 0.74]),
    'sin-28-3-words': post('sin', 28, 3, 15, 'bare', '5 tech words with a strange origin', [
        ['Robot, 1920.', 'From a Czech play. “Robota” meant forced work.'],
        ['Robotics, 1941.', 'Isaac Asimov wrote it in a short story.'],
        ['Android, 1728.', 'Greek for “man-like”, almost three centuries before the phone.'],
        ['Cyborg, 1960.', 'Invented for astronauts, not for films.'],
        ['Bug, 1878.', 'Edison already had bugs. The famous moth came in 1947.']],
        [PX(8294568), PX(713149, '0.3,0,0.833,1'), PX(26626985, '0.27,0,0.803,1'), PX(12341611, '0.25,0,0.85,1'), NA('S84-27562', crop='0.1,0,0.9,1'), PX(1126785), PX(8294555)],
        'Which one surprised you?', 'Send it to someone who loves words.',
        "The moth is real: in 1947 engineers found one inside a Harvard computer and taped it into the logbook. But the word was already old.\n\nWhich tech word would you like to trace back?",
        '#robotics #words #technology #robots #etymology', PEX + NAS,
        'Knows where five words of technology come from and has a story to tell with each.', ASK, lang='en',
        sources=['IEEE Spectrum', 'Guinness World Records', 'The Encyclopedia of Science Fiction'], text_y=[0.72, 0.72, 0.04, 0.72, 0.74, 0.74, 0.72]),
    'sin-28-4-senses': post('sin', 28, 4, 15, 'white', '5 senses a robot needs, and what gives them', [
        ['Sight.', 'A depth camera: colour, plus the distance of every point.'],
        ['Touch.', 'A force sensor. It stops the grip before the flower breaks.'],
        ['Balance.', 'A chip called IMU. Your phone has one too.'],
        ['Where its own arms are.', 'Encoders: one in every joint, counting every small turn.'],
        ['Distance in the dark.', 'Lidar: it times the echo of its own light.']],
        [PX(8566444, '0,0,1,0.938'), PX(8294565, '0,0,1,0.833'), PX(8438971, '0,0.15,1,0.983'), PX(404153, '0.1,0,0.61,1'), PX(8439004, '0.2,0,0.733,1'), PX(6249821), PX(7323809, '0.2,0,0.65,1')],
        'Which sense would you add?', 'Smell counts.',
        'Your hand alone has about 17,000 touch sensors. A robot starts from zero: somebody has to add every single one.\n\nSave it: it is the short list for almost any machine that moves.\n\nWhich one do you think is hardest to build?',
        '#robotics #sensors #engineering #robots #howitworks', PEX,
        'Can name the part that gives a robot sight, touch, balance, position and distance.', ASK, lang='en',
        sources=['Vallbo and Johansson, 1984, touch sensors of the human hand'], text_y=[0.03, 0.72, 0.05, 0.04, 0.04, 0.72, 0.72]),
    'sin-28-5-builds': post('sin', 28, 5, 16, 'black', '5 first robots to build in January', [
        ['A car that follows a line.', 'Two motors, two light sensors and black tape on the floor.'],
        ['A brush that walks.', 'A toothbrush head, a phone motor and a small battery.'],
        ['An arm with four small motors.', 'Cut it from cardboard first. Print it later.'],
        ['A car that avoids walls.', 'One ultrasonic sensor. It listens for its own echo.'],
        ['A plant that asks for water.', 'A moisture sensor and a light. Small, and useful every day.']],
        [PX(7869047, '0.25,0,0.783,1'), PX(7868836, '0.27,0,0.803,1'), PX(7263032), PX(36564994), PX(11579194, '0.27,0,0.803,1'), PX(7219566, '0,0.15,1,0.983'), PX(39712877)],
        'Which one first?', 'Start with the brush. One evening.',
        'A new year, a free table and a few cheap parts. Each one teaches you what the next one needs: motors, sensors, then decisions.\n\nNobody has to buy a big kit for this.\n\nWhich one would you build with a child?',
        '#robotics #arduino #maker #diy #stem', PEX,
        'Can choose a first robot to build in January and knows the few parts it takes.', ASK, lang='en',
        text_y=[0.03, 0.04, 0.74, 0.74, 0.74, 0.03, 0.74]),
    'sin-28-6-kids': post('sin', 28, 6, 15, 'bare', '5 questions kids ask about robots, answered', [
        ['“Does it get tired?”', 'No. But its battery does, so it has to stop too.'],
        ['“Does it hurt when it falls?”', 'No. It can notice the bump. It cannot feel pain.'],
        ['“Does it know my name?”', 'It can store it. Knowing you is something else.'],
        ['“Can it be my friend?”', "You can like it a lot. It can't like you back."],
        ['“Will robots take over the world?”', 'Not on their own. People decide what they are for.']],
        [PX(8832849, '0.17,0,0.703,1'), PX(8294691, '0,0,0.533,1'), PX(8294556), PX(8294790, '0.33,0,0.863,1'), PX(8294681, '0.12,0,0.653,1'), PX(8294811, '0.28,0,0.813,1'), PX(8294815, '0.2,0,0.733,1')],
        'What did yours ask?', 'Write it exactly as they said it.',
        'If somebody under ten got a robot this Christmas, these are coming.\n\nShort answers, true ones, ready for the back seat of the car.\n\nWhich question left you without words?',
        '#robots #kids #parenting #robotics #stem', PEX,
        'A parent has a short, true answer to five questions children ask about robots.', ASK, lang='en',
        text_y=[0.72, 0.04, 0.72, 0.03, 0.72, 0.74, 0.03]),
    # 29 December, Sowld
    'sin-29-2-messages': post('sin', 29, 2, 15, 'black', "5 messages hidden on NASA's Mars rovers", [
        ['Curiosity signs the ground.', 'Holes in its wheels print JPL in Morse code.'],
        ["Sherlock Holmes's address.", "It's on a piece of astronaut visor. It doubles as a geocache."],
        ['Almost 11 million names.', 'On three chips, each the size of a fingernail. Maybe yours.'],
        ['A dinosaur on the colour chart.', 'Around it, the motto: “Two worlds, one beginning.”'],
        ['A plate for health workers.', 'Earth, held up by a staff and a snake. Added in 2020.']],
        [NA('PIA24542', crop='0.413,0,1,1'), NA('PIA16111', 'orig', '0.2,0,1,1'), NA('PIA24261', crop='0.02,0,0.457,1'), NA('PIA23769', crop='0.2,0,0.8,1'),
         NA('PIA24178', 'orig', '0.12,0,0.877,1'), NA('PIA23921', crop='0.18,0,0.82,1'), NA('PIA23828', crop='0.27,0,0.72,1')],
        'What would you have written?', 'Six words, no more.',
        'The first one is on Curiosity, the other four travel on Perseverance.\n\nEngineers hide small things where only people who look will find them. Some do a job too: the marks of the wheels help the rover measure how far it has driven.',
        '#mars #nasa #space #robotics #perseverance', [dict(by='NASA/JPL-Caltech, MSSS', license='NASA media')],
        'Can find five small messages in photos of the Mars rovers and tell what each one says.', ASK, lang='en',
        sources=['NASA/JPL-Caltech'], text_y=[0.76, 0.76, 0.03, 0.76, 0.4, 0.76, 0.76]),
    'sin-29-3-specs': post('sin', 29, 3, 15, 'bare', "5 numbers to read on a robot's spec sheet", [
        ['Payload.', 'What it can lift. The gripper counts as weight too.'],
        ['Reach.', 'How far the arm gets. Measure your table before you buy.'],
        ['Repeatability.', 'How well it returns to the same point. Not accuracy.'],
        ['Runtime.', 'Ask for it with a load, not standing still.'],
        ['The IP rating.', 'Two digits: first for dust, second for water.']],
        [PX(29320998, '0.07,0,0.603,1'), PX(27810161, '0,0.1,1,0.933'), PX(8438977, '0,0,1,0.833'), PX(8762844, '0.3,0,0.833,1'), PX(19730401, '0.3,0,0.9,1'), PX(8956445, '0.1,0,0.633,1'), PX(15603042)],
        'Which one do you check first?', 'Save it for the next trade fair.',
        "A video shows you the best minute of a robot. The spec sheet shows you the rest of the day.\n\nFive numbers are enough to know if it can do your job. If one is missing, ask for it in writing.",
        '#robotics #engineering #automation #industry #robots', PEX,
        'Can read a robot data sheet and ask the seller for the five numbers that matter.', ASK, lang='en',
        text_y=[0.72, 0.03, 0.74, 0.74, 0.03, 0.04, 0.03]),
    'sin-29-6-zoo': post('sin', 29, 6, 15, 'white', "5 animals in NASA's robot zoo", [
        ['Astrobee, the bee.', 'Three flying cubes in the Space Station: Honey, Queen and Bumble.'],
        ['RoboSimian, the ape.', 'Four limbs, each good for walking and for grabbing.'],
        ['Hedgehog.', 'A cube with spikes, made to hop across comets and asteroids.'],
        ['The mole.', 'Made to dig five metres into Mars. The soil said no.'],
        ['Astro, the dog.', 'Inspects a very loud building. It recharges in its own doghouse.']],
        [NA('iss071e046284', crop='0.25,0,0.783,1'), NA('iss069e010815', crop='0.467,0,1,1'), NA('PIA18791', crop='0.3,0,0.833,1'), NA('PIA18536', 'orig'),
         NA('PIA23896', 'orig', '0.1,0,0.9,1'), NA('GRC-2024-C-00349'), NA('iss073e1232174', crop='0.3,0,0.833,1')],
        'Which one would you adopt?', 'Write its name below.',
        'Nature solved walking, hopping and digging long ago. So engineers copy it, and then they copy the name too.\n\nThe bees work on the Space Station. The dog works in Ohio, where the noise would hurt human ears.\n\nWhich animal is still missing?',
        '#nasa #robots #space #robotics #animals', [dict(by='NASA, NASA/JPL-Caltech', license='NASA media')],
        'Can name five NASA robots that copy an animal and what each one is for.', ASK, lang='en',
        sources=['NASA', 'NASA/JPL-Caltech'], text_y=[0.03, 0.72, 0.72, 0.8, 0.74, 0.02, 0.74]),
}

if __name__ == '__main__':
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for name, spec in POSTS.items():
        (out / f'{name}.json').write_text(json.dumps(spec, indent=1, ensure_ascii=False), encoding='utf-8')
