#!/usr/bin/env python3
"""SocialPerks 1 January slots 2, 4, 6 and 7, 2 January slots 2, 4, 6 and 7, 3 January slots 2, 3, 5, 6 and 7; Sowld 1 January
slots 2, 3 and 6, 2 January slots 2, 3, 5 and 6, 3 January slots 2 to 6: one-line posts replaced by lists that give something
(owner, 24 December). Writes the specs for europe_photo_item.py; nothing is drawn here.

    python3 day2027-01-01-03-replace.py <folder>
"""
import json
import sys
from pathlib import Path

PX = lambda n, crop='': f'https://images.pexels.com/photos/{n}/pexels-photo-{n}.jpeg?auto=compress&w=1600' + (f'#crop={crop}' if crop else '')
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
    # 1 January, SocialPerks
    'sp-01-2-open': post('sp', 1, 2, 15, 'white', 'Barcelona on 1 January: 5 things open today', [
        ['Sagrada Família, 9 to 2.', 'Same hours on the 6th. Tickets online only.'],
        ['Park Güell, 9:30 to 5:30.', 'Open every day of the year. Book a time slot.'],
        ['La Pedrera, 11 am to 8:30 pm.', 'Gaudí for people who slept in.'],
        ['Casa Batlló, from 9 am.', 'Every day of the year. Today too.'],
        ['The metro, all day.', "It hasn't stopped since yesterday morning."]],
        [PX(4570837, '0,0,1,0.833'), PX(16023515), PX(4947788, '0,0,0.9,0.75'), PX(17590503, '0.17,0,0.77,1'), PX(17686978, '0,0,1,0.833'), PX(6642546, '0,0.1,1,0.933'), PX(35385490, '0,0.167,1,1')],
        'Where do you start?', 'Send this to whoever just woke up.',
        "Most shops and museums are closed today. These are not.\n\nWe took the hours from the official pages in December. Have a last look before you leave home.\n\nWhat are you doing on day one?",
        '#barcelona #newyearsday #gaudi #visitbarcelona #socialperks', PEX,
        'Knows five things that are open in Barcelona on New Year\'s Day, with the hours.', SIGNS, lang='en',
        sources=['official sites of the four places', 'Barcelona Urbana'], text_y=[0.05, 0.74, 0.04, 0.74, 0.74, 0.04, 0.74]),
    'sp-01-4-propositos': post('sp', 1, 4, 15, 'black', '5 propósitos que puedes cumplir hoy mismo', [
        ['Bebe un vaso de agua.', 'Primer propósito del año: hecho.'],
        ['Da las gracias a quien recogió anoche.', 'O friega tú lo que queda.'],
        ['Sal a dar una vuelta.', 'Diez minutos también cuentan.'],
        ['Contesta a los que te felicitaron.', 'A las doce no había cobertura. Ahora sí.'],
        ['Acuéstate antes de las once.', 'Nadie te espera.']],
        [PX(12176606, '0,0.12,1,0.953'), PX(6443432, '0.12,0,0.653,1'), PX(4499400, '0,0.1,1,0.933'), PX(41579470, '0,0,1,0.833'), PX(6443380, '0,0.1,1,0.933'), PX(6940881, '0,0.05,1,0.86'), PX(19417000, '0,0.167,1,1')],
        '¿Cuál has hecho ya?', 'Los demás, después de la siesta.',
        'Los propósitos grandes pueden esperar al lunes. Estos cinco caben en el día de hoy, con sueño y todo.\n\nEmpieza por el vaso de agua.\n\n¿A quién le toca fregar en tu casa?',
        '#añonuevo #propositos #1deenero #planes #socialperks', PEX,
        'Has five resolutions that can really be finished today, without waiting for Monday.', SALAD, lang='es',
        text_y=[0.05, 0.74, 0.04, 0.74, 0.74, 0.72, 0.05]),
    'sp-01-6-fotos': post('sp', 1, 6, 15, 'bare', '5 cosas que hacer con las fotos de anoche', [
        ['Haz un álbum compartido.', 'Un enlace y cada uno sube las suyas.'],
        ['Manda a cada uno la suya.', 'La buena. El mejor mensaje de hoy.'],
        ['Quédate con dos de cada veinte.', 'Las otras dieciocho son la misma.'],
        ['Pregunta antes de publicar.', 'La de las seis, mejor no.'],
        ['Imprime una.', 'El archivo se pierde. El papel, no.']],
        [PX(7149141, '0,0.08,1,0.783'), PX(5429025, '0,0.167,1,1'), PX(6421580, '0,0,1,0.9375'), PX(4597991, '0,0,1,0.833'), PX(37279663, '0,0,0.533,1'), PX(3228729, '0,0.03,1,0.863'), PX(3228710, '0,0,0.533,1')],
        '¿Quién tiene las buenas?', 'Etiquétalo. Que las suelte ya.',
        'Hay cuatrocientas fotos de anoche repartidas en siete móviles. En una semana nadie se acuerda.\n\nDiez minutos hoy y se quedan para siempre.\n\n¿Quién hizo la mejor?',
        '#nochevieja #fotos #amigos #añonuevo #socialperks', PEX,
        'Can sort, share and save the photos of New Year\'s Eve today in five short steps.', SALAD, lang='es',
        text_y=[0.04, 0.04, 0.04, 0.04, 0.03, 0.03, 0.74]),
    'sp-01-7-kings': post('sp', 1, 7, 15, 'black', "Christmas isn't over in Spain: 5 things left", [
        ['The Kings land by boat.', 'Barcelona, the 5th, 4:30 pm. The parade starts at 6.'],
        ['Shoes by the door.', "Everybody's, that same night. And water for the camels."],
        ['Presents on the 6th.', 'In many homes the Kings bring them, not Santa.'],
        ['A cake with a king inside.', 'Find him: you wear the crown. Find the bean: you pay.'],
        ['The sales, from the 7th.', 'Most big shops wait for the Kings to leave.']],
        [PX(7007275, '0.05,0,0.9,1'), PX(35636500, '0.46,0,0.993,1'), PX(1909015, '0,0.1375,1,1'), PX(6288758, '0,0,1,0.833'), PX(10597608), PX(5705102, '0.13,0,0.663,1'), PX(3355002, '0,0.167,1,1')],
        'Which one are you staying for?', 'Save it. Five days to go.',
        "In Spain the tree stays up until the 6th of January, and nobody starts a diet before the 7th.\n\nIf you are here this week, you get a second Christmas. With cake.\n\nDo the Kings know your address?",
        '#spain #threekings #reyesmagos #barcelona #socialperks', PEX,
        'Knows the five things that still happen in Spain between today and the 7th of January.', SIGNS, lang='en',
        sources=['Ajuntament de Barcelona', 'National Geographic España', 'NPR'], text_y=[0.05, 0.04, 0.05, 0.04, 0.04, 0.74, 0.05]),
    # 1 January, Sowld
    'sin-01-2-2027': post('sin', 1, 2, 15, 'white', '5 robots to watch in 2027', [
        ['Hera drops two probes.', '16 and 30 January, by the asteroid NASA hit.'],
        ['BepiColombo gets to work.', 'At Mercury, from April. The trip took eight years.'],
        ['Lucy meets a Trojan.', '11 August. No robot has ever seen one up close.'],
        ['MMX reaches Mars.', 'In summer. Japan wants a piece of its moon Phobos.'],
        ['VIPER hunts for ice.', 'On the Moon, late in the year, if its lander passes a first test.']],
        [NA('PIA26680', crop='0.4,0,0.85,1'), NA('PIA25329', 'orig', '0.03,0,0.48,1'), NA('PIA10359', 'orig'), NA('KSC-20210901-PH-GEB01_0002', crop='0.3,0,0.833,1'), NA('PIA10368'), NA('GRC-2019-C-09937', crop='0.38,0,0.913,1'), NA('PIA13277', 'orig', '0.23,0,0.68,1')],
        'Which one will you follow?', 'Save it. Space dates move.',
        "Five robots, five dates, all in one year.\n\nEvery one of these left Earth, or will, to answer one question that no person can go and check.\n\nWhich answer do you want first?",
        '#space #robots #2027 #nasa #esa', NAS,
        'Has five space robots to follow in 2027, each one with its date and what it will do.', ASK, lang='en',
        sources=['JAXA', 'ESA', 'NASA', 'SwRI'], text_y=[0.05, 0.74, 0.74, 0.74, 0.74, 0.74, 0.04]),
    'sin-01-3-january': post('sin', 1, 3, 15, 'bare', 'January belongs to robots: 5 dates', [
        ['Arrokoth, 1 January 2019.', 'New Horizons passes the farthest world ever visited.'],
        ['Spirit, 4 January 2004.', 'It lands on Mars for 90 days. It works for six years.'],
        ['Titan, 14 January 2005.', 'The farthest landing ever. Huygens saw this on the way down.'],
        ['Uranus, 24 January 1986.', 'Voyager 2 flies past. Nobody has been back.'],
        ['“Robot”, 25 January 1921.', 'A play opens in Prague. The word never leaves.']],
        [NA('PIA04928', crop='0,0.05,1,0.969'), SRC('2027-01-01/arrokoth-1', '0.2,0,0.7625,1'), NA('PIA05040', 'orig', '0.1,0,0.9,1'), NA('PIA08113', crop='0.4,0,0.9775,1'), NA('PIA00346', 'orig'), PX(13331292, '0,0.05,1,0.883'), NA('PIA21120', 'orig', '0.2,0,0.8256,1')],
        'Which one would you watch live?', 'Save it for the 25th.',
        "It is the month when nobody wants to go to work. They did.\n\nThe last date is our favourite: a word from a Czech play, and we still use it for everything with a motor.\n\nWhich January date is missing here?",
        '#space #robots #nasa #history #robotics', [dict(by='NASA/JPL, NASA/JHUAPL/SwRI, ESA/NASA/JPL/University of Arizona', license='NASA media', in_caption=True)] + PEX,
        'Knows five January dates that changed what robots can do, from Prague in 1921 to the edge of the solar system.', ASK, lang='en',
        sources=['NASA/JPL', 'ESA', 'MIT Press Reader'], text_y=[0.05, 0.76, 0.04, 0.74, 0.74, 0.74, 0.04]),
    'sin-01-6-kit': post('sin', 1, 6, 15, 'black', 'Got a robot kit? 5 things to do first', [
        ['Count the parts.', 'Do it now. The shop can still help.'],
        ['Read the last page first.', "See what you're building before the first screw."],
        ['Charge the batteries tonight.', 'Tomorrow you build. You don\'t wait.'],
        ['Spin every motor on its own.', "Before it's buried under six other parts."],
        ['Take a photo at every step.', 'For the day you take it apart.']],
        [PX(7868892, '0.36,0,0.893,1'), PX(17301204, '0.28,0,0.776,1'), PX(5805485, '0,0.12,1,0.953'), PX(19810747, '0.3,0,0.833,1'), PX(7869045, '0.36,0,0.893,1'), PX(9242803, '0.42,0,0.953,1'), PX(7869134, '0.46,0,0.993,1')],
        'What are you building?', 'Show us the box. Then the robot.',
        "The box is open, the parts are on the sofa and somebody has already lost a screw.\n\nTwenty minutes of this today, and tomorrow it moves on the first try. Or the second.\n\nWhat was in your box this year?",
        '#robotics #stem #makers #electronics #diy', PEX,
        'Can start a robot kit without losing parts, wasting a day or burying a dead motor.', ASK, lang='en',
        text_y=[0.04, 0.74, 0.04, 0.04, 0.04, 0.04, 0.04]),
    # 2 January, SocialPerks
    'sp-02-2-museos': post('sp', 2, 2, 15, 'white', '5 museos gratis mañana en Barcelona', [
        ['MNAC, de 10 a 15.', 'Pinturas de hace 900 años, en un palacio de Montjuïc.'],
        ['El Born, de 10 a 19.', 'Las calles de 1700, bajo un mercado de hierro.'],
        ['Pavelló Mies, de 10 a 18.', 'Mármol, agua y silencio. Sin reserva.'],
        ['MUHBA Plaça del Rei, de 10 a 20.', 'La Barcelona romana está debajo del Gòtic.'],
        ['Ciències Naturals, de 10 a 20.', 'Fósiles y animales. El plan si hay niños.']],
        [PX(18803552, '0.175,0,0.775,1'), PX(14513878, '0.1,0,0.7,1'), PX(12663741, '0,0,1,0.9375'), PX(17345893, '0.2,0,0.8,1'), PX(10936417, '0.2,0,0.84,1'), PX(2726724, '0.2,0,0.733,1'), PX(26424659, '0.467,0,1,1')],
        '¿Con quién vas mañana?', 'Mándaselo ya. Así no hay excusa.',
        'Mañana es el primer domingo del mes y estos cinco no cobran entrada.\n\nHorarios mirados en sus webs en diciembre: dales un vistazo antes de salir. El Picasso también es gratis, pero solo con reserva.\n\n¿Con cuál empiezas?',
        '#barcelona #museos #gratis #planesbarcelona #socialperks', PEX,
        'Knows five Barcelona museums that are free tomorrow, with the opening hours of each one.', SIGNS, lang='es',
        sources=['webs de los cinco museos', 'Ajuntament de Barcelona'], text_y=[0.68, 0.74, 0.03, 0.03, 0.03, 0.74, 0.04]),
    'sp-02-4-tables': post('sp', 2, 4, 15, 'black', '5 restaurant tables, from worst to best', [
        ['By the toilet door.', 'You will meet everybody. Twice.'],
        ['In the middle of the room.', "Everyone's bag touches your chair."],
        ['By the front door, in January.', 'A free breeze with every new guest.'],
        ['Two stools at the bar.', 'Best view of the kitchen.'],
        ['The corner, by the window.', 'Two walls, one street. Ask for it when you book.']],
        [PX(2387675, '0.25,0,0.783,1'), PX(5338294, '0,0.1,1,0.933'), PX(5865152, '0.1,0,0.633,1'), PX(1636365, '0.4,0,0.933,1'), PX(5864797, '0.2,0,0.733,1'), PX(18702705), PX(18447739, '0,0.1,1,0.933')],
        'Which one do you always get?', 'Send it to whoever books.',
        'Same food, same bill, five very different evenings.\n\nWhen you book, add one line: “a quiet corner, if you have one.” Asking is free, and somebody has to sit there.\n\nWhich table is yours?',
        '#restaurants #eatingout #foodie #dinner #socialperks', PEX,
        'Knows which table to ask for, which ones to avoid and the line to write when booking.', SIGNS, lang='en',
        text_y=[0.04, 0.74, 0.03, 0.74, 0.03, 0.74, 0.05]),
    'sp-02-6-fechas': post('sp', 2, 6, 15, 'white', '5 fechas de enero para llenar tu local', [
        ['La cabalgata, el 5.', 'Chocolate caliente al acabar.'],
        ['La comida de Reyes, el 6.', 'Roscón de postre y mesa larga.'],
        ['Las rebajas, desde el 7.', 'Pasan por tu puerta con bolsas. Menú rápido.'],
        ['San Antón, el 17.', 'Cae en domingo. Terraza con agua para perros.'],
        ['Los calçots, el 31.', 'Ese domingo es la gran fiesta en Valls.']],
        [PX(5386754, '0.05,0,0.583,1'), PX(35085043, '0,0.0625,1,1'), PX(5591206, '0.1,0,0.633,1'), PX(6567651, '0.35,0,0.883,1'), PX(5990704, '0.15,0,0.683,1'), PX(11022270, '0,0.1,1,0.933'), GIFT('es-rest-open')],
        '¿Y los días sin fiesta?', 'Que tus clientes regalen una cena.',
        'Para las tres primeras basta un cartel en la puerta.\n\nEl resto del mes, vende la cena como regalo. Tu cliente te paga en el momento y la otra persona viene con todo pagado. Nos quedamos el 10 % de los regalos que vendas. Empezar son 290 €: ese 10 % por adelantado.',
        '#restaurantes #hosteleria #enero #barcelona #socialperks', OWN,
        'Has five January dates to plan for, each with one simple thing to offer that day.', SIGNS, lang='es',
        sources=['Ajuntament de Barcelona', 'Diari Més'], text_y=[0.73, 0.03, 0.74, 0.74, 0.03, 0.03, 0.03]),
    'sp-02-7-regalos': post('sp', 2, 7, 15, 'bare', '5 regalos de Reyes que nadie devuelve', [
        ['Una cena con fecha puesta.', '«Cuando quieras» acaba en nunca.'],
        ['Arreglarle la bici.', 'O la lámpara. Eso que lleva meses roto.'],
        ['Tu libro, con tus notas.', 'El que has subrayado tú.'],
        ['Una mañana sin hijos.', 'Te los llevas tú al bosque.'],
        ['El plato de su madre.', 'Hecho por ti. Pide la receta en secreto.']],
        [PX(6074028, '0,0.05,1,0.883'), PX(19721743, '0,0.05,1,0.883'), PX(1154089, '0.24,0,0.773,1'), PX(3832028, '0,0.14,1,0.973'), PX(6034398, '0,0.1,1,0.933'), PX(34941860, '0,0.05,1,0.883'), PX(6533978, '0.36,0,0.893,1')],
        '¿Cuál querrías tú?', 'Mándalo a quien siempre te regala calcetines.',
        'Quedan cuatro días para Reyes y las tiendas ya dan miedo.\n\nNinguno de estos cinco lleva ticket regalo. El primero se compra desde el sofá: pregunta en tu restaurante de siempre si venden cenas para regalar.\n\n¿Qué es lo mejor que te han regalado sin caja?',
        '#reyesmagos #regalos #ideasregalo #enero #socialperks', PEX,
        'Has five last minute presents that need no shop, and knows how to make each one work.', SALAD, lang='es',
        text_y=[0.04, 0.74, 0.74, 0.74, 0.74, 0.04, 0.03]),
    # 2 January, Sowld
    'sin-02-2-spy': post('sin', 2, 2, 15, 'white', 'Spy on a space robot: 5 free pages', [
        ["Perseverance's newest photos.", 'Straight from Mars. You can vote for the best one.'],
        ["The rover's map.", 'Every dot is where a drive ended.'],
        ['DSN Now.', 'Who is talking to Earth, updated every five seconds.'],
        ["Voyager's distance counter.", 'Both probes, counted live.'],
        ["NASA's Eyes.", 'The solar system in 3D, in your browser.']],
        [NA('PIA25136', crop='0.2,0,0.8,1'), NA('PIA26479', crop='0.4,0,1,1'), NA('PIA26402', crop='0.1,0,0.843,1'), NA('PIA24163', crop='0.2,0,0.8,1'), NA('PIA14111', 'orig', '0.2,0,0.8,1'), NA('PIA10969', 'orig', '0.05,0,0.85,1'), NA('PIA25137', crop='0.2,0,0.8,1')],
        'Which one do you open first?', 'Save it for a slow Monday.',
        "No app, no account, no money. Type these names into any search engine:\n\nMars 2020 raw images. Perseverance location map. DSN Now. Where are Voyager 1 and 2 now. NASA's Eyes.\n\nTell us what you saw.",
        '#space #nasa #mars #voyager #robots', NAS,
        'Can follow working space robots tonight on five free NASA pages, and knows what to type to find them.', ASK, lang='en',
        sources=['NASA', 'NASA/JPL'], text_y=[0.68, 0.03, 0.74, 0.03, 0.74, 0.03, 0.04]),
    'sin-02-3-weather': post('sin', 2, 3, 15, 'black', '5 weather reports from other worlds', [
        ['Mars: cube-shaped snow.', 'Dry ice, each cube thinner than a hair.'],
        ['Venus: acid rain that never lands.', 'It evaporates about 30 km up. The ground is at 467 °C.'],
        ['Titan: showers of methane.', 'They fill rivers, lakes and seas. Minus 179 °C.'],
        ['Neptune: winds over 2,000 km/h.', "Earth's strongest: about 400."],
        ['Jupiter: a storm as wide as Earth.', 'Blowing for at least 190 years.']],
        [NA('PIA14944', 'orig', '0.1,0,0.9,1'), NA('PIA22463', 'orig', '0.35,0,0.85,1'), NA('PIA00124', 'orig', '0.2,0,1,1'), NA('PIA21615', 'orig', '0.12,0,0.879,1'), NA('PIA02210', 'orig', '0.1,0,0.9,1'), NA('PIA01384', crop='0.32,0,0.995,1'), NA('iss056e150297', crop='0.15,0,0.6,1')],
        'Still angry about the rain?', 'Send it to whoever checks the forecast twice.',
        "Every one of these reports came from a robot. Nobody has ever stood in this weather.\n\nOn the cover, a hurricane at Saturn's north pole. Its colours and those of Venus are added. On the last slide, one of ours, seen from the space station.\n\nWhere would you take an umbrella?",
        '#space #planets #nasa #weather #robots', NAS,
        'Knows five real weather facts from Mars, Venus, Titan, Neptune and Jupiter that make our rain look kind.', ASK, lang='en',
        sources=['NASA', 'BIRA-IASB', 'UPC'], text_y=[0.68, 0.74, 0.74, 0.74, 0.74, 0.74, 0.04]),
    'sin-02-5-programs': post('sin', 2, 5, 15, 'white', '5 free programs to design a robot', [
        ['KiCad, for the circuit board.', 'Then send the file to a factory.'],
        ['FreeCAD, for the body.', 'Change one size, the rest follows.'],
        ['Gazebo, to crash it safely.', 'Break the simulated one first.'],
        ['MuJoCo, to teach it to walk.', 'DeepMind opened its code in 2022.'],
        ['OpenCV, to give it eyes.', 'It finds faces, lines and colours.']],
        [PX(3913016, '0.02,0,0.553,1'), PX(3520679, '0.3,0,0.833,1'), PX(19871842), PX(29393022, '0.25,0,0.783,1'), PX(8295061, '0,0.04,1,0.873'), PX(8982662, '0.2,0,0.8,1'), PX(35673128, '0,0.05,1,0.883')],
        'What would you build?', 'Save it for the first rainy Sunday.',
        'A robot can be drawn, crashed and repaired before you buy a single screw. All five are free, and their code is open.\n\nStart with the body: draw a wheel today, print it tomorrow.\n\nWhat do you use that is missing here?',
        '#robotics #opensource #makers #engineering #stem', PEX,
        'Has the five free programs that cover the board, the body, the tests, the walk and the eyes of a robot.', ASK, lang='en',
        sources=['the five projects', 'Google DeepMind'], text_y=[0.68, 0.76, 0.76, 0.76, 0.03, 0.76, 0.78]),
    'sin-02-6-kitchen': post('sin', 2, 6, 15, 'black', '5 robot tricks from your kitchen drawer', [
        ['Straws and string: a hand.', 'Pull the string and a finger bends.'],
        ['Coffee and a balloon: a gripper.', 'Suck the air out and it goes hard.'],
        ['Lemons: a battery.', 'Four or five, copper and zinc: a small LED lights up.'],
        ['Rubber bands: a rover.', "Add cardboard. NASA's plans are free."],
        ['Marshmallows and a cup: a lander.', 'Two astronauts, one drop. Nobody may fall out.']],
        [PX(37067674, '0.13,0,0.663,1'), PX(15049105, '0,0.05,1,0.883'), PX(2847764, '0,0.1,1,0.933'), PX(7965992, '0,0.1,1,0.933'), PX(7054722, '0.3,0,0.75,1'), PX(5794871, '0.2,0,0.733,1'), PX(7869087, '0.2,0,0.733,1')],
        'Which one tomorrow?', "It's Sunday. Clear the kitchen table.",
        "University labs built the second one: a balloon of ground coffee that picks up almost any shape.\n\nThe marshmallows are the astronauts. The lemons are the battery, so don't eat them afterwards.\n\nWhat else is in your drawer?",
        '#robotics #stem #kids #makers #diy', PEX,
        'Can build five working robot parts this weekend with things that are already in the kitchen.', ASK, lang='en',
        sources=['NASA/JPL', 'University of Chicago', 'Science Buddies', 'Panasonic'], text_y=[0.6, 0.74, 0.74, 0.74, 0.74, 0.74, 0.74]),
}

if __name__ == '__main__':
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for name, spec in POSTS.items():
        (out / f'{name}.json').write_text(json.dumps(spec, indent=1, ensure_ascii=False), encoding='utf-8')
