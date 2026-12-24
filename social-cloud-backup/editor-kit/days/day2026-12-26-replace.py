#!/usr/bin/env python3
"""SocialPerks and Sowld slots 3 to 7 of 26 December 2026: one-line posts replaced by lists that give something (owner,
24 December). Writes the specs for europe_photo_item.py; nothing is drawn here.

    python3 day2026-12-26-replace.py <folder>
"""
import json
import sys
from pathlib import Path

D = '2026-12-26'
PX = lambda n, crop='': f'https://images.pexels.com/photos/{n}/pexels-photo-{n}.jpeg?auto=compress&w=1600' + (f'#crop={crop}' if crop else '')
NA = lambda n, size='large', crop='': f'https://images-assets.nasa.gov/image/{n}/{n}~{size}.jpg' + (f'#crop={crop}' if crop else '')
PEX = [dict(by='Pexels', license='Pexels licence')]
NAS = [dict(by='NASA', license='NASA media, public domain')]
SALAD = '“I only had a salad.” Every group has one: best SocialPerks post in OPTIMISATION.md on 24 December (12 likes); same table, same argument'
SIGNS = '3 signs you found a real Barcelona bar: best SocialPerks carousel on Instagram in OPTIMISATION.md (1 like, a tiny sample)'
ASK = 'Ask one customer for honest feedback: best Sowld carousel on Instagram in OPTIMISATION.md (1 like, a tiny sample); numbered list of 24 December'


def post(brand, slot, fmt, box, title, points, photos, cta, line, body, tags, credits, gives, model, **k):
    return dict(brand=brand, date=D, slot=slot, format=fmt, layout='native', box=box, title=title, points=points, photos=photos,
                cta=dict(title=cta, line=line), body=body, tags=tags, credits=credits, gives=gives, model=model, **k)


POSTS = {
    'sp-mensajes': post('sp', 3, 15, 'black', '5 mensajes que cierran un plan en el grupo', [
        ['«El viernes a las nueve. ¿Quién viene?»', 'Con «a ver si quedamos» no viene nadie. Con una hora, sí.'],
        ['«¿Japonés o pizza?»', 'Dos opciones se votan. Diez se discuten hasta marzo.'],
        ['«Reservo a las seis para quien diga sí.»', 'Con una hora límite contesta hasta el que lee y calla.'],
        ['«¿Alguien no come algo?»', 'Pregúntalo antes. En la mesa ya es tarde para todos.'],
        ['«Reservado. Es aquí.»', 'Manda la ubicación y fija el mensaje arriba del grupo.']],
        [PX(4350223, '0.41,0,0.943,1'), PX(8775040), PX(8951534), PX(4353623), PX(36799159), PX(40242718), PX(8921561)],
        '¿En qué grupo hace falta?', 'Mándaselo y que elijan ya.',
        'Cuarenta y siete mensajes, tres encuestas y nadie ha reservado.\n\nCopia estos cinco, en este orden, y el plan queda cerrado hoy.\n\n¿Quién organiza siempre en tu grupo?',
        '#amigos #planes #cenas #whatsapp #socialperks', PEX,
        'Can close a plan with friends today by copying five messages in order.', SIGNS, lang='es', text_y=[0.03, 0.6, 0.6, 0.6, 0.6, 0.08, 0.6]),
    'sp-tarde': post('sp', 4, 15, 'white', '5 trucos para el amigo que llega tarde', [
        ['Dile media hora antes.', 'La mesa es a las nueve. En su chat, a las ocho y media.'],
        ['Quedad dentro, no en la puerta.', 'Sentado y con algo de beber, esperar ya es un plan.'],
        ['Pide sin esperar.', 'Croquetas al centro a la hora acordada. Quien tarda las come frías.'],
        ['Dale una misión.', 'Si lleva la tarta, el grupo entero le escribe.'],
        ['Pide su ubicación en directo.', '«Estoy llegando» y el punto sigue en su casa.']],
        [PX(7346178), PX(13915357), PX(3535065), PX(14734398, '0,0,1,0.86'), PX(7180271), PX(4389259), PX(7346176)],
        '¿Quién es en tu grupo?', 'Mándaselo sin decir nada.',
        'Todos queremos a alguien que llega tarde. Y todos hemos cenado pan mientras tanto.\n\nPrueba uno en la próxima cena y cuéntanos si funciona.\n\n¿Cuánto son «cinco minutos» en tu grupo?',
        '#amigos #cenas #impuntual #planes #socialperks', PEX,
        'Can get a late friend to the table on time with five small tricks.', SALAD, lang='es', text_y=[0.1, 0.64, 0.68, 0.04, 0.12, 0.68, 0.12]),
    'sp-gifts': post('sp', 5, 14, 'bare', '5 gifts for people who have everything', [
        ['Dinner at their usual table.', 'Pay it in advance. They only bring their appetite.'],
        ['The tasting menu they keep postponing.', 'Give the menu, not the money. Money ends up in petrol.'],
        ['A night off for new parents.', 'Dinner for two, and you stay with the baby.'],
        ['Ten coffees at the bar downstairs.', "Ten small mornings. They'll think of you at every one."],
        ['A class you take together.', 'Cooking, pottery, wine. Half of the gift is you.']],
        [PX(6248882), PX(12798432), PX(38958593), PX(17873690), PX(4920852), PX(8721234), PX(17746293)],
        'Who gets which one?', 'Save it for the Three Kings.',
        "“Don't buy me anything” means one thing: no more candles.\n\nIn Spain the presents come on 6 January, so there's still time.\n\nWhich one would you actually want?",
        '#giftideas #reyesmagos #barcelona #foodie #socialperks', PEX,
        'Can pick a present that is not an object for five kinds of people.', SIGNS, lang='en', text_y=[0.6, 0.06, 0.05, 0.7, 0.62, 0.62, 0.64]),
    'sp-cuenta': post('sp', 6, 15, 'white', '5 formas de pagar la cuenta sin líos', [
        ['A partes iguales.', 'Vale si habéis pedido parecido. Nadie discute por un café.'],
        ['Uno paga, los demás Bizum.', 'Foto del tique y dinero enviado antes de levantarse.'],
        ['El vino, aparte.', 'Quien no bebe no tiene por qué pagar la botella.'],
        ['Bote desde el principio.', 'Todos ponen lo mismo. Cuando se acaba, a casa.'],
        ['Hoy tú, mañana yo.', 'Para dos que se ven mucho. Y sin calculadora.']],
        [PX(5242813), PX(4920855), PX(5332483), PX(3951670), PX(3943729), PX(5242818), PX(23496892)],
        '¿Cuál usáis vosotros?', 'Mándalo al grupo hoy mismo.',
        'El momento más tenso de la cena no es elegir el sitio. Es cuando llega la cuenta.\n\nElegid una de estas cinco antes de pedir, no después.\n\n¿Quién saca la calculadora en tu mesa?',
        '#amigos #cenas #lacuenta #bizum #socialperks', PEX,
        'Can split the bill without an argument by choosing one of five ways before ordering.', SALAD, lang='es', text_y=[0.68, 0.03, 0.1, 0.1, 0.1, 0.7, 0.7]),
    'sp-barra': post('sp', 7, 15, 'black', '5 formas de llenar la barra un martes', [
        ['Un plato que solo sale en la barra.', 'Quien lo prueba se lo cuenta a la mesa de al lado.'],
        ['Un sitio puesto para quien viene solo.', 'Cubierto listo y gancho para el abrigo. Comer solo deja de dar corte.'],
        ['Taburetes con respaldo.', 'Sin respaldo piden la cuenta. Con respaldo, otra ronda.'],
        ['Un nombre nuevo cada martes.', 'A quien llamas por su nombre no se cambia de bar.'],
        ['La barra, de regalo.', '«Dos menús en la barra.» Te pagan hoy y vienen en enero.']],
        [PX(11911798), PX(21327986), PX(18397573), PX(9566086), PX(7594131), PX(27530558), PX(14305477)],
        '¿Cuál pruebas primero?', 'Prueba el 5 gratis: trysocialperks.com',
        'La barra es lo primero que se ve desde la calle. Vacía, también.\n\nEmpieza por la más barata: aprenderte un nombre.\n\nLa quinta la montamos contigo. El cliente te paga a ti y nosotros nos quedamos el 10 % de los regalos que vendas.\n\n¿Qué hace que te quedes en una barra?',
        '#hosteleria #bares #restaurantes #negociolocal #socialperks', PEX,
        'Whoever runs a bar can try five ways to fill the counter on a quiet day.', SIGNS, lang='es', text_y=[0.64, 0.6, 0.6, 0.05, 0.68, 0.6, 0.6]),
    'sin-photos': post('sin', 3, 14, 'bare', '5 real photos no person could take', [
        ["A robot's selfie on Mars.", 'Perseverance took 62 pictures with the camera on its arm. 2024.'],
        ['A sunset on Mars is blue.', 'Fine dust lets the blue light through. Curiosity, 2015.'],
        ['Everyone you know is in that dot.', 'Big dot: Earth. Small dot: the Moon. Cassini, from Saturn, 2013.'],
        ['Saturn, with the Sun behind it.', 'Same robot, same day. Cassini joined 141 pictures to make it.'],
        ['Pluto has a heart.', 'New Horizons travelled nine years for this. Colours enhanced.']],
        [NA('PIA21641'), NA('PIA26344', crop='0.4,0,0.968,1'), NA('PIA19400', 'orig'), NA('PIA17170', 'orig'), NA('PIA17172'), NA('PIA19952'), NA('PIA20012', 'orig')],
        'Which one would you frame?', 'Send it to a space lover.',
        "The cover is Jupiter's south pole, seen by Juno. Betsy Asher Hall and Gervasio Robles joined the pictures and enhanced the colours.\n\nNobody has been to any of these places. Robots went, and sent the pictures home.",
        '#space #robots #nasa #mars #robotics', [dict(by='NASA/JPL-Caltech, SwRI, MSSS, Space Science Institute, Johns Hopkins APL; cover processed by Betsy Asher Hall and Gervasio Robles', license='NASA media')],
        'Can name five real photos taken by robots, and the robot behind each one.', ASK, lang='en', sources=['NASA/JPL Photojournal'], text_y=[0.03, 0.68, 0.1, 0.08, 0.03, 0.02, 0.1]),
    'sin-hands': post('sin', 4, 14, 'black', '5 robot hands and what each is for', [
        ['Two fingers.', 'The simplest one. Strong, cheap and easy to control.'],
        ['Five fingers.', 'For tools made for people. Hard to build, harder to control.'],
        ['A snare.', "Three cables close around a pin. The space station's arm grabs like this."],
        ['Gecko pads.', 'They stick without glue. Tested on the space station in 2025.'],
        ['No hand at all.', 'A drill, a camera, a sander. Often better than fingers.']],
        [PX(8439085), PX(16544054), NA('jsc2004e03468', 'orig'), NA('iss035e014462'), NA('iss072e593734'), PX(34194565), PX(8439084)],
        'Which one is missing?', 'Send it to a robot builder.',
        'A robot is only as useful as its hand.\n\nWe left out one you have surely seen: the suction cup. Fast on flat boxes, useless on a sponge.\n\nWhat else is missing?',
        '#robotics #robothand #engineering #automation #robots', NAS + PEX,
        'Can choose the right kind of robot hand for a job from five real ones.', ASK, lang='en', sources=['NASA', 'Canadian Space Agency'], text_y=[0.06, 0.03, 0.72, 0.7, 0.74, 0.03, 0.66]),
    'sin-check': post('sin', 5, 15, 'white', '5 things to check before blaming the code', [
        ['The battery.', 'Low voltage looks exactly like a software bug. Measure it.'],
        ['The loose cable.', 'Wiggle every connector while it runs. The bad one confesses.'],
        ['The shared ground.', "Two boards without a common ground don't hear each other."],
        ['The units.', 'Degrees or radians? Millimetres or metres? Say them out loud.'],
        ['The last thing you changed.', 'Undo it. If it works again, you found it.']],
        [PX(5023563), PX(5806812), PX(5023565), PX(32894960), PX(5023567), PX(5023561), PX(5023562)],
        'Which one got you last time?', 'Save it for the next long night.',
        'The robot moved yesterday. Today it stares at you.\n\nBefore you rewrite anything, check these five. They take ten minutes and one multimeter.\n\nWhat would you put at number six?',
        '#robotics #arduino #electronics #engineering #maker', PEX,
        'Can find a common robot fault in ten minutes, before touching the code.', ASK, lang='en', text_y=[0.66, 0.1, 0.1, 0.1, 0.1, 0.1, 0.66]),
    'sin-words': post('sin', 6, 15, 'black', '6 robot words, explained in one line', [
        ['Actuator.', 'The muscle. It turns power into movement.'],
        ['Degrees of freedom.', 'How many ways it can move. Your arm has seven.'],
        ['Payload.', 'How much it can carry. Ask for it with the arm stretched out.'],
        ['SLAM.', 'It draws the map and finds itself on it, at the same time.'],
        ['Teleoperation.', 'A person is driving it from somewhere else. Always ask.'],
        ['Sim to real.', 'It learns in a simulator first. Real floors are ruder.']],
        [PX(8439006), PX(34207359), NA('iss073e0657546'), NA('s119e006589', crop='0,0,1,0.95'), NA('PIA26168'), NA('iss035e030794', crop='0.07,0,0.601,1'), NA('KSC-20190605-PH_KLS02_0091'), PX(8439009)],
        'Which word is next?', 'Save it for your next robot video.',
        'Every robot video uses these words. Almost nobody explains them.\n\nSix lines and you can follow the whole conversation.\n\nWrite a word in the comments and we explain it in one line too.',
        '#robotics #robots #engineering #ai #learnrobotics', NAS + PEX,
        'Can follow a conversation about robots after six words, one line each.', ASK, lang='en', text_y=[0.6, 0.62, 0.62, 0.62, 0.03, 0.7, 0.62, 0.62]),
    'sin-say': post('sin', 7, 15, 'bare', '5 things to say instead of “it should work”', [
        ['“It worked nine times out of ten.”', 'Now people know what to expect. And what to fix.'],
        ['“It works on this floor.”', 'Say where it works. Nobody gets a surprise on carpet.'],
        ["“I don't know. I'll know by Tuesday.”", 'A date calms people down more than a guess.'],
        ["“Here's the video of it failing.”", 'Ten seconds of video replace an hour of meeting.'],
        ['“I need one part: this one.”', 'Name it. Somebody has it in a drawer.']],
        [PX(9242848), PX(9242849), PX(9242852), PX(9242850), PX(9242834), PX(9242856), PX(9242842)],
        'Which one do you need today?', 'Send it to your engineer. With love.',
        '“It should work” is what we say when we are not sure.\n\nThese five say what you know and what you need, so somebody can help.\n\nWhat does your team say?',
        '#engineering #startup #teamwork #robotics #founders', PEX,
        'Can replace a vague promise with one of five sentences that say what is known.', ASK, lang='en', text_y=0.6),
}

if __name__ == '__main__':
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for name, spec in POSTS.items():
        (out / f'{name}.json').write_text(json.dumps(spec, indent=1, ensure_ascii=False), encoding='utf-8')
