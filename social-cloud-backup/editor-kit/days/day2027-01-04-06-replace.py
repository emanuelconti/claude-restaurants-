#!/usr/bin/env python3
"""SocialPerks and Sowld, 4, 5 and 6 January: the one-line posts still in the queue replaced by lists that give something
(owner, 24 December). Writes the specs for europe_photo_item.py; nothing is drawn here.

    python3 day2027-01-04-06-replace.py <folder>
"""
import json
import sys
from pathlib import Path

PX = lambda n, crop='': f'https://images.pexels.com/photos/{n}/pexels-photo-{n}.jpeg?auto=compress&w=1600' + (f'#crop={crop}' if crop else '')
PXL = lambda n, crop='': PX(n, crop).replace('w=1600', 'w=2400')  # a crop of a wide photo needs more pixels
PNG = lambda n, crop='': PX(n, crop).replace('.jpeg?', '.png?').replace('auto=compress', 'auto=compress&fm=jpg')  # photos the site keeps only as .png
NA = lambda n, size='large', crop='': f'https://images-assets.nasa.gov/image/{n}/{n}~{size}.jpg' + (f'#crop={crop}' if crop else '')
SRC = lambda n, crop='': f'editorial/sources/{n}.jpg' + (f'#crop={crop}' if crop else '')
GIFT = lambda n: f'editorial/sources/2026-12-gifts/{n}.jpg#crop=0.0425,0.038,0.9575,0.681'
PEX = [dict(by='Pexels', license='Pexels licence')]
OWN = PEX + [dict(by='SocialPerks, our own 3D gift', license='own work')]
NAS = [dict(by='NASA, NASA/JPL-Caltech', license='NASA media')]
SALAD = '“I only had a salad.” Every group has one: best SocialPerks post in OPTIMISATION.md on 24 December (12 likes); same table, same argument'
SIGNS = '3 signs you found a real Barcelona bar: best SocialPerks carousel on Instagram in OPTIMISATION.md (1 like, a tiny sample)'
ASK = 'Ask one customer for honest feedback: best Sowld carousel on Instagram in OPTIMISATION.md (1 like, a tiny sample); numbered list of 24 December'


def post(brand, day, slot, fmt, box, title, points, photos, cta, line, body, tags, credits, gives, model, **k):
    return dict(brand=brand, date=f'2027-01-{day:02d}', slot=slot, format=fmt, layout='native', box=box, title=title, points=points,
                photos=photos, cta=dict(title=cta, line=line), body=body, tags=tags, credits=credits, gives=gives, model=model, **k)


POSTS = {
    # 4 January, SocialPerks
    'sp-04-2-cabalgata': post('sp', 4, 2, 15, 'white', 'Cabalgata mañana: 6 trucos para verla bien', [
        ['Llegad una hora antes.', 'La primera fila se gana esperando.'],
        ['Llevad una bolsa.', 'Los bolsillos se llenan enseguida.'],
        ['Escribid vuestro número en una tarjeta.', 'En su bolsillo, por si os perdéis.'],
        ['Pactad un punto de encuentro.', 'El árbol grande, por ejemplo.'],
        ['Id en metro.', 'Con el centro cortado, el coche no llega.'],
        ['Reservad la cena.', 'A las nueve, medio barrio busca mesa.']],
        [PX(15062591, '0.425,0,1,1'), PX(30109959, '0,0.167,1,1'), PX(8670031, '0,0,1,0.833'), PX(6276139, '0,0,1,0.833'), PX(29379514, '0,0.1,1,0.933'), PX(29210886, '0.45,0,0.983,1'), PX(11794317, '0.2,0,0.733,1'), PX(34745538, '0,0,1,0.833')],
        '¿Melchor, Gaspar o Baltasar?', 'Di el tuyo. Y guárdalo para mañana.',
        'Salida a las 18:00 en la Ciutadella. Después: 18:55 Colom, 19:45 Mercat de Sant Antoni, 20:50 avinguda Maria Cristina. Las horas son del Ajuntament; mañana, míralas otra vez.\n\nLos Reyes llegan antes, a las 16:30, al Portal de la Pau.\n\n¿Dónde os ponéis vosotros?',
        '#reyesmagos #cabalgata #barcelona #planesconniños #socialperks', PEX,
        'A family can see the Barcelona parade tomorrow without losing a place, a child or dinner.', SIGNS, lang='es',
        sources=['Ajuntament de Barcelona'], text_y=[0.74, 0.04, 0.02, 0.03, 0.74, 0.04, 0.04, 0.76]),
    'sp-04-4-excusas': post('sp', 4, 4, 15, 'black', '6 excusas para no salir y qué contestar', [
        ['«Estoy cansada.»', 'Cenar se hace sentado. Te recojo a las ocho.'],
        ['«No tengo nada que ponerme.»', 'Ven en chándal. Yo también.'],
        ['«Estoy a dieta.»', 'Tienen ensalada. Yo pido el postre.'],
        ['«Hace frío.»', 'Dentro hay calefacción. Y croquetas.'],
        ['«Estoy sin un euro.»', 'Hoy invito yo. La próxima, tú.'],
        ['«Es lunes.»', 'Por eso hay mesa.']],
        [PX(16704509, '0,0,1,0.833'), PX(6632934, '0.36,0,0.893,1'), PX(8454342, '0,0,1,0.833'), PX(7601411, '0,0.167,1,1'), PX(6210572, '0,0,1,0.833'), PX(12001949, '0.25,0,0.783,1'), PX(9773757, '0,0,1,0.844'), PX(17303315, '0,0.0625,1,1')],
        '¿«Mejor la semana que viene»?', 'Vale. ¿Martes o jueves?',
        'La excusa llega siempre a las siete, con la mesa ya reservada.\n\nGuárdate estas seis respuestas. Son cortas y no ofenden a nadie.\n\n¿Cuál te ponen siempre a ti?',
        '#amigos #planes #cenaconamigos #humor #socialperks', PEX,
        'Has a short, kind answer ready for the six excuses friends use to stay at home.', SALAD, lang='es',
        text_y=[0.72, 0.03, 0.03, 0.76, 0.76, 0.02, 0.05, 0.76]),
    'sp-04-6-local': post('sp', 4, 6, 14, 'white', 'Antes de reservar, miran 6 cosas de tu local', [
        ['Las fotos.', '¿Sale un plato o la persiana?'],
        ['El horario.', 'El del día 6 también. ¿Abres?'],
        ['La carta.', 'Con precios, y que se lea en el móvil.'],
        ['La última reseña.', 'Y si la has contestado.'],
        ['El botón de reservar.', 'Dos toques. No una llamada que nadie coge.'],
        ['Si se puede regalar.', 'Cena para dos: la pagan hoy y vienen en enero.']],
        [PX(5706110, '0,0,1,0.833'), PX(8951603, '0.17,0,0.703,1'), PX(16023652, '0,0.167,1,1'), PX(5953631, '0.08,0,0.613,1'), PX(5706115, '0,0,1,0.833'), PX(6963601, '0.23,0,0.763,1'), PX(36747296), GIFT('es-rest-closed')],
        '¿Cuántas de las 6 tienes?', 'La sexta se prueba gratis: trysocialperks.com',
        'Quien busca mesa decide en el móvil. Cinco las arreglas esta noche.\n\nLa sexta la ponemos nosotros: vendes tu cena para dos con un enlace. Tu cliente te paga en el momento y la otra persona viene con todo pagado. Nos quedamos el 10 % de los regalos que vendas. Empezar son 290 €: ese 10 % por adelantado.',
        '#hosteleria #restaurantes #barcelona #reyes #socialperks', OWN,
        'A venue owner can check tonight the six things people look at before they book.', SIGNS, lang='es',
        text_y=[0.03, 0.02, 0.76, 0.04, 0.02, 0.76, 0.04, 0.03]),
    'sp-04-7-bar': post('sp', 4, 7, 15, 'black', '6 things that surprise you in a Spanish bar', [
        ['Dinner is at nine.', 'At seven the kitchen is still asleep.'],
        ['The bread is on the bill.', "You didn't order it. You can say no."],
        ['You pay at the end.', 'Five rounds, one bill.'],
        ["That's not a fight.", "That's two friends agreeing."],
        ['Kids out at eleven.', "They're having dinner too."],
        ['“Que aproveche.”', 'A stranger says it to your plate. Say “gracias”.']],
        [PX(52065, '0.24,0,0.773,1'), PX(67468, '0.1,0,0.633,1'), PX(5242826, '0.13,0,0.663,1'), PX(1269042, '0.3,0,0.833,1'), PX(5529903, '0.27,0,0.803,1'), PX(34935559, '0.03,0,0.95,0.92'), PX(1672150), PX(13229768, '0,0.167,1,1')],
        'Which one got you?', 'Send it to whoever lands next.',
        "Nobody forgot you and nothing is closed. It just happens in another order.\n\nDon't want the bread? Say “sin pan, gracias” before it lands.\n\nWhat surprised you on your first night?",
        '#spain #travelspain #tapas #barcelona #socialperks', PEX,
        'A visitor knows six things that feel strange in a Spanish bar and what to do about them.', SIGNS, lang='en',
        sources=['The Local Spain'], text_y=[0.04, 0.03, 0.74, 0.03, 0.76, 0.02, 0.04, 0.76]),
    # 4 January, Sowld
    'sin-04-2-land': post('sin', 4, 2, 15, 'black', '6 strange ways to land on another world', [
        ['Bounce.', 'Airbags. Spirit bounced 28 times, today in 2004.'],
        ['Use a jetpack.', 'Perseverance, on cables, in 2021.'],
        ['Fall for two hours.', 'Huygens: 2 h 27 min under parachutes, onto Titan.'],
        ['Touch and leave.', 'OSIRIS-REx: five seconds on an asteroid. 121 grams home.'],
        ['Crash on purpose.', 'Deep Impact hit a comet. This is the flash.'],
        ['Land without legs.', "NEAR wasn't built to land. It did, at 6 km/h."]],
        [NA('PIA22813', 'large', '0.07,0,0.93,1'), NA('KSC-03pd1062', 'large', '0.28,0,0.813,1'), NA('PIA24319', 'orig', '0.275,0,0.725,1'), NA('KSC-97PC1022', 'orig', '0.23,0,0.763,1'), NA('Bennu_Sample2', 'large', '0,0,0.783,1'), NA('PIA02137', 'orig', '0.1,0,0.9,1'), NA('PIA18177', 'large', '0.14,0,0.747,1'), NA('PIA24316', 'orig', '0.25,0,0.7,1')],
        'Which one would you dare?', "We'd bounce.",
        'Twenty-three years ago today a rover reached Mars inside a ball of airbags. Three weeks later its twin did the same.\n\nThe cover, 2, 6 and the last picture are illustrations. The others are photographs.\n\nWhich landing would you watch live?',
        '#space #nasa #mars #robots #history', NAS,
        'Knows six real ways a robot has touched another world, one with today as its anniversary.', ASK, lang='en',
        sources=['NASA', 'JPL', 'ESA'], cover='6 strange ways to land|on another world', text_y=[0.78, 0.74, 0.8, 0.74, 0.3, 0.72, 0.02, 0.42]),
    'sin-04-3-jobs': post('sin', 4, 3, 15, 'white', "7 robot jobs that don't need a PhD", [
        ['Robot operator.', 'Takes over when it gets stuck.'],
        ['Field technician.', 'Fixes it where it broke.'],
        ['Machinist.', 'Turns the drawing into a real part.'],
        ['Test driver.', 'Tries to break it. Writes down how.'],
        ['3D designer.', 'Draws the part on Monday. Holds it on Tuesday.'],
        ['Technical writer.', 'Explains it to people who never saw one.'],
        ['Safety officer.', 'Decides where the yellow line goes.']],
        [PX(40049039, '0,0.167,1,1'), PX(8981858, '0,0,1,0.833'), PX(6720531, '0.25,0,0.783,1'), PX(29393030, '0.112,0,0.645,1'), NA('GRC-2021-C-00496', 'large', '0.3,0,0.833,1'), PX(19149826, '0.08,0,0.613,1'), PX(6615294, '0.1,0,0.633,1'), PX(34718926, '0.25,0,0.783,1'), PX(8438979, '0,0,1,0.833')],
        'Which one would you take?', 'Send it to someone changing jobs.',
        "Somebody designs the brain. Everybody else keeps the robot working.\n\nIn the US the usual way in for a robotics technician is a two-year degree, says the Bureau of Labor Statistics. Not a PhD.\n\nWhich of these is already your job?",
        '#robotics #careers #jobs #engineering #stem', PEX + [dict(by='NASA/GRC/Bridget Caswell', license='NASA media')],
        'Somebody changing jobs sees seven real ways into robotics without a PhD.', ASK, lang='en',
        sources=['US Bureau of Labor Statistics', 'O*NET'], text_y=[0.76, 0.02, 0.02, 0.02, 0.03, 0.76, 0.74, 0.04, 0.05]),
    'sin-04-5-demo': post('sin', 4, 5, 15, 'bare', 'Robot demo tomorrow? Pack these 6 things', [
        ['Tape.', 'For the cable, the floor and the thing that falls off.'],
        ['Hex keys. All of them.', 'The one you need is always the missing one.'],
        ['Full batteries.', 'Charge them tonight. Take a spare.'],
        ['A longer cable.', 'The socket is always too far.'],
        ['Cable ties.', 'A loose cable waits for an audience.'],
        ['A backup video.', "If it won't move, show it moving."]],
        [PX(26804169, '0,0.167,1,1'), PX(5691627, '0,0,1,0.833'), PX(36694134, '0.45,0,0.983,1'), PX(3639037, '0.235,0,0.768,1'), PX(28190367, '0.25,0,0.85,1'), PX(5544612, '0,0.05,1,0.883'), PX(17115906, '0,0.1,1,0.933'), PX(8294618, '0.13,0,0.663,1')],
        'Break a leg.', "Not the robot's.",
        "The robot gets all the attention. The plug, the screw and the cable decide the day.\n\nPut these six in one bag tonight and leave it by the door.\n\nWhat do you always forget?",
        '#robotics #demo #startups #engineering #makers', PEX,
        'Packs one bag tonight and does not lose a robot demo to a missing screw or cable.', ASK, lang='en',
        text_y=[0.68, 0.04, 0.04, 0.8, 0.8, 0.8, 0.8, 0.8]),
    'sin-04-6-names': post('sin', 4, 6, 15, 'black', '6 Mars robots named by schoolkids', [
        ['Sojourner.', 'By a 12-year-old. It means “traveler”.'],
        ['Spirit.', 'By a girl of nine, born in Siberia.'],
        ['Opportunity.', 'Same girl, same essay. Nearly 10,000 entries.'],
        ['Curiosity.', 'By a sixth grader. It beat 9,000 names.'],
        ['Perseverance.', 'By a seventh grader. One of 28,000 essays.'],
        ['Ingenuity.', 'By a high school student. It flew 72 times.']],
        [NA('PIA23882', 'large', '0.2,0,0.733,1'), NA('PIA01122', 'orig', '0.15,0,0.885,1'), NA('PIA03231', 'orig', '0.62,0.2,0.909,0.9'), NA('PIA17759', 'large', '0.13,0,0.78,1'), NA('PIA20602', 'large', '0,0,1,0.9375'), NA('PIA25681', 'large', '0.253,0,1,1'), NA('PIA24466', 'large', '0.323,0,1,1'), NA('PIA15277', 'large', '0.03,0,0.563,1')],
        'What would you call one?', 'One word. Tell us why.',
        "Since the first rover, the names of NASA's Mars robots come from school essays.\n\nThe cover is the real helicopter, before it left. Picture 2 is a montage, 6 an illustration.\n\nWhat would your word be?",
        '#mars #nasa #space #robots #stem', [dict(by='NASA/JPL-Caltech, NASA/JPL-Caltech/MSSS', license='NASA media')],
        'Knows who really named six Mars robots, a good story to tell a child tonight.', ASK, lang='en',
        sources=['NASA', 'JPL'], cover='6 Mars robots|named by schoolkids', text_y=[0.04, 0.03, 0.04, 0.76, 0.04, 0.04, 0.76, 0.03]),
    # 5 January, SocialPerks
    'sp-05-2-reyes': post('sp', 5, 2, 15, 'white', 'Noche de Reyes: 7 cosas que no pueden faltar', [
        ['Los zapatos.', 'Con nombre, si sois muchos.'],
        ['Agua para camellos.', 'Un cubo lleno. Vienen de lejos.'],
        ['Algo para los Reyes.', 'Leche y galletas. La noche es larga.'],
        ['Pilas.', 'Mañana casi todo está cerrado.'],
        ['Unas tijeras.', 'Los juguetes vienen con alambre.'],
        ['Bolsa para el papel.', 'A las nueve no se ve el suelo.'],
        ['El móvil cargado.', 'La cara al abrir dura dos segundos.']],
        [PXL(5686475, '0,0.167,1,1'), PXL(3932941, '0.14,0,0.673,1'), PXL(17708486, '0.31,0,0.844,1'), PXL(9341468, '0,0.167,1,1'), PXL(3639037, '0.235,0,0.768,1'), PXL(6074019, '0,0.167,1,1'), PXL(10342990, '0.1,0,0.633,1'), PXL(10853959, '0.42,0,0.953,1'), PXL(6295229, '0.4,0,0.933,1')],
        '¿Un regalo que no ocupa?', 'Una cena cabe en el zapato.',
        'Lista para esta noche, antes de acostar a nadie.\n\nLos zapatos van donde se vean: junto al árbol, la ventana o la puerta. Los tuyos también cuentan.\n\n¿Qué les dejáis vosotros a los camellos?',
        '#reyesmagos #nochedereyes #navidad #familia #socialperks', PEX,
        'A family has the seven small things ready before the most awaited night of the year.', SIGNS, lang='es',
        cover='Noche de Reyes:|7 cosas que no|pueden faltar', text_y=[0.04, 0.76, 0.78, 0.04, 0.76, 0.03, 0.78, 0.04, 0.04]),
    'sp-05-4-dormir': post('sp', 5, 4, 15, 'black', '5 trucos para dormir a un niño esta noche', [
        ['Volved andando.', 'La cabalgata emociona. El paseo cansa.'],
        ['Cenad pronto.', 'Con hambre y nervios no duerme nadie.'],
        ['Un cuento largo.', 'Con tu voz más aburrida.'],
        ['La frase mágica.', '«Si estás despierto, pasan de largo.»'],
        ['Acuéstate tú también.', 'Mañana te despiertan a las siete.']],
        [PXL(5801240, '0.42,0,0.953,1'), PXL(12721058, '0,0.167,1,1'), PXL(11369126, '0.33,0,0.863,1'), PXL(5895047, '0,0.1,1,0.933'), PXL(5895044, '0.2,0,0.733,1'), PXL(7938244, '0.1,0,0.633,1'), PXL(6715103, '0.3,0,0.833,1')],
        '¿Ya duerme?', 'Os toca una cena para dos.',
        'La noche en que nadie quiere dormir.\n\nGuárdate la lista para las nueve, cuando la cama quede muy lejos.\n\n¿A qué hora se durmió el vuestro el año pasado?',
        '#reyesmagos #nochedereyes #padres #familia #socialperks', PEX,
        'Parents have five small tricks to get an excited child to sleep tonight.', SIGNS, lang='es',
        text_y=[0.72, 0.03, 0.03, 0.03, 0.76, 0.76, 0.03]),
    'sp-05-6-carta': post('sp', 5, 6, 14, 'white', '6 señales de que tu carta pide cambios', [
        ['Nadie la lee entera.', 'Más de dos páginas es un libro.'],
        ['La misma pregunta.', '«¿Qué lleva?» Escríbelo debajo.'],
        ['Tres platos no salen nunca.', 'Ocupan nevera y memoria.'],
        ['El plato estrella está escondido.', 'Ponlo el primero.'],
        ['Nada de temporada.', 'Una pizarra lo arregla en un minuto.'],
        ['De noche no se lee.', 'Prueba tú, a las diez y sin gafas.']],
        [PXL(37593671, '0,0.167,1,1'), PXL(16011383, '0,0.167,1,1'), PXL(36799163, '0.3,0,0.75,1'), PXL(33685474, '0.35,0,0.95,1'), PNG(12258207, '0,0.1,1,0.933'), PXL(5531294, '0,0,1,0.869'), PXL(6874217, '0,0,1,0.833'), GIFT('es-leo-closed')],
        'Y le falta una línea: «Regala una cena».', 'Se prueba gratis: trysocialperks.com',
        'Abre tu carta como si fuera la primera vez.\n\nLa línea que falta la ponemos nosotros: vendes tu cena para dos con un enlace. Tu cliente te paga en el momento y la otra persona viene con todo pagado. Nos quedamos el 10 % de los regalos que vendas. Empezar son 290 €: ese 10 % por adelantado.',
        '#hosteleria #restaurantes #barcelona #carta #socialperks', OWN,
        'A restaurant owner can see in two minutes what to change in the menu.', SIGNS, lang='es',
        text_y=[0.72, 0.03, 0.78, 0.03, 0.76, 0.02, 0.76, 0.03]),
    'sp-05-7-alone': post('sp', 5, 7, 15, 'black', 'Table for one? 6 ways to love it', [
        ['Sit at the bar.', 'Front row, and the barman talks.'],
        ['Go early.', 'At one, the best table is free.'],
        ['Order the messy dish.', 'Nobody is watching you.'],
        ['Phone in the coat.', 'You came to eat, not to scroll.'],
        ['Bring a book.', 'The waiter will ask what it is.'],
        ['Let the waiter choose.', '“What would you eat today?”']],
        [PXL(29394560), PXL(9566259, '0,0.1,1,0.933'), PXL(3926205, '0.38,0,0.879,1'), PXL(5953591, '0,0.05,1,0.883'), PXL(8113000, '0,0.1,1,0.933'), PXL(9474925, '0.4,0,0.933,1'), PXL(6248867, '0.28,0,0.813,1'), PXL(26612772)],
        'Where would you go alone?', "One place. We're taking notes.",
        "Eating alone isn't waiting for somebody. It's dinner with nobody stealing your chips.\n\nAt the door, one sentence is enough: “One, at the bar if you can.”\n\nWhere do you go when it's only you?",
        '#solodining #foodie #barcelona #tapas #socialperks', PEX,
        'Someone who feels awkward eating alone gets six simple ways to enjoy it.', SALAD, lang='en',
        text_y=[0.04, 0.03, 0.76, 0.03, 0.76, 0.03, 0.76, 0.03]),
    # 5 January, Sowld
    'sin-05-2-nasa': post('sin', 5, 2, 15, 'white', '6 free things NASA gives to everybody', [
        ['Posters.', 'Print this one. Or fourteen trips to other worlds.'],
        ['3D models.', 'You can print the Pillars of Creation at home.'],
        ['Books.', '“Earth at Night”: 200 pages, free to download.'],
        ['Their software.', 'Hundreds of programs. Some only for the US.'],
        ['NASA+.', 'Live launches, with no ads.'],
        ['The photos.', "Use them. Just say they're from NASA."]],
        [NA('SLS_MAF_20260401_ArtemisIILaunch_10', 'large', '0.27,0,0.803,1'), NA('EARTH_DAY_2019_WEB', 'orig', '0,0.08,1,0.705'), NA('GSFC_20171208_Archive_e000842', 'large', '0.13,0,0.88,1'), NA('iss035e017286', 'large', '0.2,0,0.733,1'), NA('GSFC_20171208_Archive_e002034', 'large', '0.42,0,0.958,1'), NA('SLS_MAF_20260401_ArtemisIILaunch_03', 'large', '0.25,0,0.783,1'), NA('art002e009567', 'large', '0.36,0,0.96,1'), NA('PIA06193', 'orig', '0.2955,0,0.7045,1')],
        'Which one first?', 'Poster, book or launch?',
        "Search each name with the word NASA and open NASA's own page. The logo and pictures of people have their own rules.\n\nLook at picture 7 again. The tiny light beside the Moon is us.\n\nWhich one didn't you know?",
        '#nasa #space #science #stem #free', NAS + [dict(by='NASA, ESA, Hubble Heritage Team (STScI/AURA)', license='NASA media')],
        'Somebody who loves space finds six free things from NASA, with the limits said plainly.', ASK, lang='en',
        sources=['NASA'], text_y=[0.76, 0.78, 0.76, 0.03, 0.76, 0.78, 0.04, 0.04]),
    'sin-05-3-investor': post('sin', 5, 3, 15, 'black', '6 investor questions, translated', [
        ['“Why a robot?”', 'Would a cheaper tool do it?'],
        ['“How many work today?”', 'Outside your lab, with no engineer.'],
        ['“Who fixes it?”', 'At 3 am, 400 km away.'],
        ['“What does it cost?”', 'This one. Not the thousandth.'],
        ['“Who has paid?”', 'Paid. Not “loved it”.'],
        ['“What if a giant copies it?”', "What do you know that they don't?"]],
        [PXL(6814535, '0.27,0,0.803,1'), PXL(36766001, '0.2,0,0.65,1'), PXL(8134018, '0.42,0,0.953,1'), PXL(16856088, '0.28,0,0.813,1'), PXL(4427923, '0.3,0,0.833,1'), PXL(8761536, '0.45,0,0.983,1'), PXL(7876099, '0.42,0,0.953,1'), PXL(6814536, '0,0,0.533,1')],
        'Which one scares you?', 'Answer it out loud before they ask.',
        "The top line is what they say. The bottom line is what they want to know.\n\nWrite one honest sentence for each. If one is hard, that's your work for the week.\n\nWhich one caught you the first time?",
        '#startups #robotics #founders #pitch #hardware', PEX,
        'A robotics founder knows what six investor questions really ask and can prepare the answers.', ASK, lang='en',
        cover='6 investor questions,|translated', text_y=[0.76, 0.76, 0.76, 0.76, 0.76, 0.76, 0.76, 0.76]),
    'sin-05-5-films': post('sin', 5, 5, 17, 'bare', '6 things films get wrong about robots', [
        ['They never fall.', 'Real ones fall. A lot.'],
        ['They see in red.', 'They see numbers. No colour filter.'],
        ['They have a plan.', 'They have a to-do list. You wrote it.'],
        ['They never stop.', 'Most need a plug within hours.'],
        ['They fix themselves.', 'Somebody holds the screwdriver.'],
        ['They panic.', 'It\'s painted on.']],
        [PXL(14025956), PXL(10482131), PXL(9026734), PXL(8566521, '0,0.0625,1,1'), PNG(36847304, '0.1,0,0.9,1'), PXL(17502664), PXL(4102557), PXL(8294659)],
        'Which film got it right?', "One title. We'll watch it.",
        "Films need a hero or a villain. A real robot needs a charger, a flat floor and a person with a screwdriver.\n\nNo robot was hurt in these pictures. One stood very close to the edge.\n\nWhich film got it right?",
        '#robots #movies #scifi #robotics #tech', PEX,
        'A film fan learns six ways real robots differ from the ones on screen.', ASK, lang='en',
        text_y=[0.03, 0.03, 0.76, 0.76, 0.78, 0.76, 0.02, 0.76]),
    'sin-05-6-trust': post('sin', 5, 6, 15, 'white', '6 ways a robot can earn your trust', [
        ['It slows down.', 'Fast is for empty rooms.'],
        ['It waits its turn.', 'You first. Always.'],
        ['You see it coming.', 'A flag, a light. No surprises.'],
        ["It asks when it's lost.", 'Stopping beats guessing.'],
        ['It has a red button.', 'And you can reach it.'],
        ['It looks like a robot.', 'Nobody takes it for a person.']],
        [PXL(6153344), PXL(8386434, '0.28,0,0.813,1'), PXL(8438922, '0.3,0,0.833,1'), PXL(8566570, '0.33,0.14,0.786,0.9'), PXL(11446856, '0,0.167,1,1'), PXL(3525397, '0,0.1,1,0.803'), PXL(35280155, '0.1,0,0.89,0.66'), PXL(8439089, '0.36,0,0.894,1')],
        'What would make you trust one?', 'One word is enough.',
        "Trust doesn't come from a demo. It comes from a hundred boring days.\n\nIf you build robots, this is a checklist. If you meet one in a corridor, it's the least you can ask.\n\nWhat would make you trust one?",
        '#robotics #robots #design #safety #tech', PEX,
        'A robot maker gets six design choices that make people feel safe next to the machine.', ASK, lang='en',
        text_y=[0.04, 0.76, 0.76, 0.76, 0.03, 0.62, 0.76, 0.76]),
}

if __name__ == '__main__':
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for name, spec in POSTS.items():
        (out / f'{name}.json').write_text(json.dumps(spec, indent=1, ensure_ascii=False), encoding='utf-8')
