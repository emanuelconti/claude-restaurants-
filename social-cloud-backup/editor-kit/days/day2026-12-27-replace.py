#!/usr/bin/env python3
"""SocialPerks 25 December slot 2 and 27 December slots 2 to 8, Sowld 25 December slots 3 and 6 and 27 December slots 2 to 6:
one-line posts replaced by lists that give something (owner, 24 December). Writes the specs for europe_photo_item.py;
nothing is drawn here.

    python3 day2026-12-27-replace.py <folder>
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
    'sp-25-2-forgot': post('sp', 25, 2, 15, 'bare', 'Forgot a present? 5 you can still send', [
        ['Dinner at their favourite place.', 'Many places sell it online. It lands on their phone.'],
        ['A ticket for a spring concert.', 'Send the screenshot. The waiting is half the present.'],
        ['A promise with a date.', '“Saturday the 9th, I cook.” Without a date, it is air.'],
        ['Your year in ten photos.', 'One album, one message. Grandparents cry with this one.'],
        ['A month of something.', 'Gym, films, coffee at the corner. Thirty days of you.']],
        [PX(3958809), PX(3171204), PX(39006350), PX(12673656, '0,0,1,0.833'), PX(7331674), PX(6205530), PX(3958807)],
        'Who did you forget?', 'Send it before dessert.',
        'It is Christmas, the shops are shut, and you have just remembered someone.\n\nAll five fit in a phone message. No wrapping, no queue.\n\nWhich one would you like to get?',
        '#christmas #giftideas #lastminute #barcelona #socialperks', PEX,
        'Can send a real present today, from the phone, with every shop closed.', SIGNS, lang='en', text_y=[0.05, 0.03, 0.03, 0.01, 0.72, 0.05, 0.05]),
    'sin-25-3-home': post('sin', 25, 3, 14, 'bare', "5 robots that won't be home for Christmas", [
        ['Voyager 2.', 'Left in 1977. Still the only robot that ever visited Neptune.'],
        ['Opportunity.', 'Planned for 90 days on Mars. It lasted almost 15 years.'],
        ['Cassini.', 'Thirteen years around Saturn. Then it dived in, to protect the moons.'],
        ['Ingenuity.', 'A helicopter planned for 5 flights on Mars. It made 72.'],
        ['Curiosity.', "On Mars since 2012. This week it broke Opportunity's record."]],
        [NA('PIA22928', 'orig'), NA('PIA01492'), NA('PIA18079'), NA('PIA21345', 'orig'), NA('PIA24547', 'orig'), NA('PIA19808', crop='0.4,0,0.882,1'), NA('PIA26716')],
        'Which one would you call?', 'Merry Christmas to all five.',
        'On 23 December Curiosity reached 5,112 Martian days of work, one more than Opportunity. No robot has worked longer on another world.\n\nThe first photo shows the tracks Opportunity left behind. The last one is an antenna in California that talks to robots this far away.',
        '#space #robots #nasa #mars #christmas', [dict(by='NASA/JPL-Caltech, Space Science Institute, Cornell, ASU, MSSS', license='NASA media')],
        'Can name five robots working or resting far from Earth, and what each one did.', ASK, lang='en',
        sources=['NASA/JPL', 'NASA, 23 December 2026: Curiosity becomes the longest-operating mission on the surface of Mars'], text_y=[0.04, 0.72, 0.72, 0.72, 0.72, 0.72, 0.05]),
    'sin-25-6-hard': post('sin', 25, 6, 15, 'white', '5 easy things robots find really hard', [
        ['Folding a towel.', 'Cloth changes shape every time you touch it.'],
        ['Picking up a glass.', 'Many cameras that measure distance see straight through it.'],
        ['Opening a door.', 'Push, pull or slide? You know at a glance.'],
        ['Walking over the edge of a carpet.', 'One centimetre. You never notice it. A robot can trip.'],
        ['Finding your keys.', 'You remember the room. A robot has to search it all.']],
        [PX(8294567, '0,0,1,0.833'), PX(8055695), PX(18723112), PX(8511036), PX(10488435), PX(16199096), PX(8566449)],
        'Which one would you teach first?', 'Write the number below.',
        "Chess is easy for a computer. A towel isn't.\n\nHans Moravec wrote it in 1988: a computer can play draughts like an adult, but the skills of a one-year-old are the hard part. Today we call it Moravec's paradox.\n\nWhat else do you do without thinking?",
        '#robotics #robots #ai #engineering #moravec', PEX,
        'Can explain why a robot that plays chess still cannot fold a towel, with five examples.', ASK, lang='en',
        sources=['Hans Moravec, Mind Children, 1988', 'Google Research, Learning to See Transparent Objects'], text_y=[0.02, 0.05, 0.05, 0.72, 0.05, 0.05, 0.04]),
    # 27 December, SocialPerks
    'sp-27-2-camarero': post('sp', 27, 2, 14, 'black', '5 frases de camarero y qué quieren decir', [
        ['«Ahora mismo voy.»', 'Te ha visto. Tiene tres mesas delante.'],
        ['«¿Ya sabéis?»', 'Es su segunda vuelta. Pedid las bebidas y ganáis tiempo.'],
        ['«Hoy tenemos fuera de carta…»', 'Ha llegado fresco. Pregunta el precio y pídelo.'],
        ['«La cocina está a punto de cerrar.»', 'Si vas a pedir, pide todo ahora.'],
        ['«¿Todo bien?»', 'Es el momento de decirlo, no después en una reseña.']],
        [PX(3801649), PX(30729159), PX(3801701, '0.1,0,0.63,1'), PX(3801451, '0.22,0,0.75,1'), PX(15753262), PX(8921574, '0.27,0,0.8,1'), PX(3769740, '0.25,0,0.78,1')],
        '¿Cuál has oído más?', 'Mándaselo a un camarero.',
        'Llevan ocho horas de pie y aún te preguntan si está todo bien.\n\nSi entiendes lo que dicen, comes mejor y esperas menos.\n\nCamareros, ¿qué frase falta?',
        '#camareros #hosteleria #restaurantes #barcelona #socialperks', PEX,
        'Can read what a waiter is really saying and act on it: order in time, ask the price, complain at the right moment.', SALAD, lang='es',
        text_y=[0.66, 0.05, 0.7, 0.72, 0.05, 0.72, 0.05]),
    'sp-27-3-barcelona': post('sp', 27, 3, 15, 'bare', '5 cheap plans in Barcelona this week', [
        ['Vermouth in the sun.', "One o'clock, a terrace, some olives. That is the whole plan."],
        ['Churros on Carrer de Petritxol.', 'Granja Dulcinea or La Pallaresa. Thick chocolate, cold hands.'],
        ['The beach with a coat on.', 'Barceloneta, a coffee to go, no towels in sight.'],
        ['Sunset from the Carmel Bunkers.', 'Be up there by five. They close at half past.'],
        ['A fork breakfast on Monday.', 'Esmorzar de forquilla: a stew before eleven, at a market bar.']],
        [PX(12678649), PX(7270393), PX(4128504), PX(1377070, '0.42,0,0.95,1'), PX(29792595), PX(9295691), PX(1874675)],
        'Which day are you free?', "Send it to whoever is in town.",
        "Christmas emptied the wallet. The city doesn't mind.\n\nNo booking, no dress code, and the beach and the sunset are free.\n\nWhich one goes first?",
        '#barcelona #thingstodoinbarcelona #cheapplans #vermut #socialperks', PEX,
        'Can fill five free moments between Christmas and New Year in Barcelona, with the hour and the place.', SIGNS, lang='en',
        sources=['Ajuntament de Barcelona, Mercats de forquilla'], text_y=[0.05, 0.04, 0.03, 0.05, 0.05, 0.03, 0.04]),
    'sp-27-4-salir': post('sp', 27, 4, 14, 'white', '5 señales de que necesitas salir hoy', [
        ['Llevas dos días en pijama.', 'El pijama no es el problema. El segundo día, sí.'],
        ['Hablas con la tele.', 'Y te parece que contesta. Un café con alguien lo arregla.'],
        ['Conoces todos los imanes de la nevera.', 'La has abierto diez veces. No es hambre, es aburrimiento.'],
        ['Contestas en dos segundos.', 'Aprovecha: escribe tú y propón hora y sitio.'],
        ['El sofá ya tiene tu forma.', 'Una vuelta de veinte minutos y luego decides.']],
        [PX(4113949), PX(3786637, '0.25,0,0.78,1'), PX(7283704), PX(10379533), PX(6736088, '0,0,1,0.833'), PX(6632932, '0.42,0,0.95,1'), PX(30055290)],
        '¿Cuántas llevas?', 'Con tres, toca bajar al bar.',
        '27 de diciembre. Ni fiesta ni lunes, ni turrón ni verdura.\n\nNo hace falta un planazo. Hace falta ponerse los zapatos y avisar a una persona.\n\n¿A quién avisas?',
        '#navidad #planes #amigos #humor #socialperks', PEX,
        'Can count their own signs and leave the sofa today with one small first step for each.', SALAD, lang='es',
        text_y=[0.66, 0.06, 0.05, 0.7, 0.03, 0.05, 0.72]),
    'sp-27-5-words': post('sp', 27, 5, 15, 'black', '6 words that feed you well in Spain', [
        ['Caña.', 'A small beer from the tap. Stays cold, so order twice.'],
        ['Ración.', 'A full plate to share. A tapa is the small one.'],
        ['Para compartir.', 'Say it and the plate lands in the middle.'],
        ['Menú del día.', 'Starter, main and dessert at one price. Weekday lunch, usually.'],
        ['Sobremesa.', 'The hour of talking after the last plate. The best part.'],
        ['La cuenta, por favor.', 'The bill. It only comes when you ask for it.']],
        [PX(33389174), PX(5530261, '0.17,0,0.7,1'), PX(30496793), PX(16774295), PX(30335673), PX(27176564, '0.3,0,0.83,1'), PX(6816369, '0.3,0.125,1,1'), PX(6605273, '0.3,0,0.83,1')],
        'Which one did you learn first?', 'Save it for your next trip.',
        "Six words and you order like you live here.\n\nNo pointing at the next table, no menu with photos. Say them with a smile. Nobody minds the accent.\n\nWhich word would you add?",
        '#spain #spanishfood #tapas #traveltips #socialperks', PEX,
        'Can order, share, linger and pay in a Spanish bar with six words.', SIGNS, lang='en',
        text_y=[0.05, 0.76, 0.72, 0.72, 0.72, 0.74, 0.04, 0.72]),
    'sp-27-6-abuela': post('sp', 27, 6, 15, 'bare', '5 preguntas para tu abuela antes de irte', [
        ['«¿Cómo os conocisteis?»', 'Hay una versión oficial. Pide la otra.'],
        ['«¿Dónde quedabais a mi edad?»', 'Siempre sale un bar. A veces sigue abierto.'],
        ['«¿Cuánto es un poco de harina?»', 'La receta no está escrita. Grábala cocinando.'],
        ['«¿Quién sale en esta foto?»', 'Apunta los nombres detrás. Solo los sabe ella.'],
        ['«¿Dónde te llevo a comer?»', 'Elige ella. Ponle fecha antes de irte.']],
        [PX(5585289, '0.23,0,0.76,1'), PX(8791256), PX(8153963), PNG(17450216, '0.2,0,0.73,1'), PX(28941717), PX(7653163), PX(5638644, '0.18,0,0.71,1')],
        '¿Cuál le haces hoy?', 'Mándaselo a tus primos.',
        'Mañana cada uno vuelve a su casa y las preguntas se quedan en la mesa.\n\nPon el móvil a grabar, haz una y no interrumpas. Dentro de unos años no la cambias por ningún regalo.\n\n¿Qué le preguntarías tú?',
        '#abuelas #familia #navidad #recuerdos #socialperks', PEX,
        'Can start five conversations with a grandparent today and keep the answers.', SIGNS, lang='es',
        text_y=[0.66, 0.72, 0.72, 0.03, 0.03, 0.7, 0.7]),
    'sp-27-7-reyes': post('sp', 27, 7, 14, 'white', '5 regalos que tu local puede vender en Reyes', [
        ['Cena para dos.', 'El más fácil de regalar: nadie pregunta la talla.'],
        ['Un corte y peinado.', 'Para la madre que nunca pide hora.'],
        ['Un mes de gym.', 'En enero todos quieren empezar. Que empiecen contigo.'],
        ['Diez cafés.', 'Diez visitas. A la tercera ya sabes su nombre.'],
        ['Una clase de lo tuyo.', 'Cócteles, sushi, cerámica. Enseñas lo que ya sabes hacer.']],
        [PX(36729740, '0.33,0,0.78,1'), PX(18014532, '0.23,0,0.76,1'), PX(8834124, '0.1,0,0.63,1'), PX(4853297, '0,0.03,1,0.863'), PX(33537453), PX(16807989, '0.3,0,0.83,1'), GIFT('es-bar-open')],
        '¿Cuál vendes tú?', 'Prueba gratis: trysocialperks.com',
        'Tu cliente elige uno, te paga hoy a ti y se lo manda a quien quiera. La otra persona abre la caja con el nombre de tu local y viene con todo pagado.\n\nNos quedamos el 10 % de los regalos que vendas. Probar es gratis y sin tarjeta: 30 días o los 3 primeros regalos.\n\n¿Cuál venderías tú?',
        '#hosteleria #reyesmagos #peluqueria #gimnasio #socialperks', OWN,
        'A venue owner can pick today a gift to sell for the Three Kings, one for each kind of business.', SIGNS, lang='es',
        text_y=[0.66, 0.04, 0.72, 0.03, 0.03, 0.72, 0.045]),
    'sp-27-8-bar': post('sp', 27, 8, 15, 'black', '5 free ways to help your favourite bar', [
        ["Book, don't just turn up.", 'They buy food for the tables they expect.'],
        ["Cancel when you can't come.", "An empty table at nine doesn't fill itself."],
        ["Write the review while you're there.", 'Two lines and the name of the dish.'],
        ['Go on a Tuesday.', 'Saturday fills itself. Tuesday needs you.'],
        ['Tag them in the photo.', 'Your friends trust you more than an ad.']],
        [PX(29783623, '0.42,0,0.95,1'), PX(2560311), PNG(30774368), PX(7683665), PX(24706252), PX(15010935), PX(16374109, '0.4,0,0.93,1')],
        'Which bar gets this?', 'Send it to them. With love.',
        "January is the quiet month, and a bar remembers who came.\n\nPick one tonight. It takes less than a minute and costs nothing.\n\nWhich bar would you be sad to lose?",
        '#supportlocal #bars #barcelona #hospitality #socialperks', PEX,
        'Can help a bar they love tonight without spending anything, in five concrete ways.', SIGNS, lang='en',
        text_y=[0.04, 0.72, 0.05, 0.74, 0.04, 0.74, 0.04]),
    # 27 December, Sowld
    'sin-27-2-vacuum': post('sin', 27, 2, 16, 'black', 'New robot vacuum? Do these 5 things', [
        ['Pick up the cables first.', 'One charger stops it faster than any wall.'],
        ['Let it map with the lights on.', 'Many see with a camera. In the dark they guess.'],
        ['Empty it after every run.', 'A full bin only moves the dust around.'],
        ['Cut the hair off the brush.', 'Scissors, once a week. More often if there is a dog.'],
        ['Give the dock some space.', 'Half a metre each side. It has to see home.']],
        [PX(8566448), PX(5691500), PX(8566450, '0.1,0,0.7,1'), PX(4112723, '0.3,0,0.9,1'), PX(15094232), PX(8566426, '0.27,0,0.87,1'), PX(8566446, '0.18,0,0.78,1')],
        'What did yours eat first?', 'A sock is the classic.',
        "It isn't broken. It probably met a cable, a dark room or a full bin.\n\nTen minutes before the first run save you an afternoon under the sofa.\n\nDoes yours have a name yet?",
        '#robotvacuum #smarthome #robots #cleaning #robotics', PEX,
        'Can set up a new robot vacuum so that it gets stuck less: five checks, ten minutes.', ASK, lang='en',
        sources=['iRobot, care and dock guides'], text_y=[0.03, 0.03, 0.03, 0.74, 0.74, 0.74, 0.03]),
    'sin-27-3-buying': post('sin', 27, 3, 14, 'bare', 'Buying a home robot? Check 5 things first', [
        ['Who controls it?', 'On its own, or a person watching through its camera?'],
        ['What if the company closes?', 'In 2024 the maker of Moxie closed. Its robots needed the cloud.'],
        ['How long does the battery last?', 'And how long it takes to charge.'],
        ['Where do its pictures go?', 'It carries a camera through your bedroom.'],
        ['Who repairs it?', 'In your country, in your language.']],
        [PX(8294758, '0.1,0,0.63,1'), PX(8294749), PX(8294562), PX(4195333), PX(8294742, '0.05,0,0.58,1'), PX(6755075, '0.25,0,0.78,1'), PX(8294677, '0.1,0,0.63,1')],
        'What would you ask first?', 'Save it before the January sales.',
        "Some home robots call a human for the hard chores: a person sees your kitchen through the robot's camera and moves its arms. The maker of NEO says it openly.\n\nNothing wrong with that. You just want to know before you pay.",
        '#robots #homerobot #smarthome #privacy #robotics', PEX,
        'Can ask a seller five questions that separate a useful home robot from an expensive ornament.', ASK, lang='en',
        sources=['Engadget', 'Axios, 10 December 2024'], text_y=[0.02, 0.76, 0.05, 0.05, 0.72, 0.76, 0.74]),
    'sin-27-4-night': post('sin', 27, 4, 14, 'white', '5 jobs robots do while you sleep', [
        ['Milk the cows.', 'The cow walks in when she wants. Even at 3 a.m.'],
        ['Scrub the airport floor.', "Cincinnati's airport no longer closes at night. Robots help."],
        ['Count the boxes at IKEA.', 'Drones fly the aisles once the store has closed.'],
        ['Watch the sky.', 'Some telescopes work a whole night with nobody there.'],
        ["Carry the hospital's medicines.", 'A cart calls the lift and rolls down the corridor.']],
        [PX(4881678), PX(4910769, '0.24,0,0.77,1'), PX(35254758), PX(38195854), PX(36054429), PX(18311941, '0.23,0,0.76,1'), PX(16816328)],
        'Which job would you give away?', 'The dishes would be a start.',
        "Cows, floors, shelves, stars and medicines. Somebody always had to stay awake for them.\n\nThe drones at IKEA work without anybody holding a remote.\n\nWhich night job should be next?",
        '#robots #automation #nightshift #drones #robotics', PEX,
        'Can name five real jobs that robots already do at night, and where.', ASK, lang='en',
        sources=['Ingka Group (IKEA)', 'Avidbots', 'Aethon', 'University of Maryland Extension'], text_y=[0.05, 0.74, 0.04, 0.04, 0.05, 0.04, 0.05]),
    'sin-27-5-move': post('sin', 27, 5, 14, 'black', '5 ways robots move, and when each wins', [
        ['Wheels.', 'Flat ground. Fast, cheap, and the battery lasts longest.'],
        ['Tracks.', 'Mud, snow and rubble. Slower, and hungrier than wheels.'],
        ['Legs.', 'Stairs and rocks. Spot walks about 90 minutes on a battery.'],
        ['Propellers.', 'When the ground is the problem. Minutes, not hours.'],
        ['No movement at all.', 'A fixed arm, if the work can come to it.']],
        [PX(9026299), PX(8566532), PX(8566471, '0.37,0,0.97,1'), PX(9026286), PX(2100075), PX(16544056, '0.35,0,0.95,1'), PX(8566623)],
        'Which one for your job?', 'Look at the floor first.',
        "Legs look better. Floors are usually flat.\n\nLook at the ground first, then at the hours it has to work, then at the price.\n\nWhich one would you pick for a supermarket?",
        '#robotics #engineering #robots #drones #design', PEX,
        'Can choose how a robot should move by looking at the ground and at the hours of work.', ASK, lang='en',
        sources=['Boston Dynamics, Spot specifications'], text_y=[0.05, 0.04, 0.02, 0.74, 0.04, 0.74, 0.04]),
    'sin-27-6-shelf': post('sin', 27, 6, 14, 'bare', "5 signs you don't need a robot", [
        ['A shelf would solve it.', 'Move the things, not the arm.'],
        ['It happens once a week.', 'A robot earns its place by repeating.'],
        ['Every piece is different.', 'Start with the one that repeats.'],
        ['Nobody has timed it by hand.', 'Measure a person first. Then decide.'],
        ['The first question is what it looks like.', 'Ask what it lifts, how often, how far.']],
        [PX(3913031, '0.13,0,0.66,1'), PX(30361320), PX(6172482, '0.35,0,0.88,1'), PX(9966684), PX(4114778, '0.2,0,0.73,1'), PX(6614748, '0.3,0,0.83,1'), PX(3862618, '0.3,0,0.83,1')],
        'Did your idea pass?', 'Tell us in one line.',
        "A robot is often the expensive answer. Sometimes the right one is a shelf, a slope or a better box.\n\nIf your idea gets through all five, it deserves a prototype.\n\nWhat is it?",
        '#robotics #engineering #startup #prototype #automation', PEX,
        'Can test an idea against five signs before spending money on a robot.', ASK, lang='en',
        text_y=[0.03, 0.04, 0.03, 0.05, 0.74, 0.04, 0.72]),
}

if __name__ == '__main__':
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for name, spec in POSTS.items():
        (out / f'{name}.json').write_text(json.dumps(spec, indent=1, ensure_ascii=False), encoding='utf-8')
