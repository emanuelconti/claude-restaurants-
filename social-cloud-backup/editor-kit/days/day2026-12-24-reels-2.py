#!/usr/bin/env python3
"""SocialPerks, two voiced Reels made on 24 December 2026, afternoon: home (3 January slot 8) and reviews (4 January slot 8).

    CLIPS=<folder> python3 day2026-12-24-reels-2.py    writes the specs in editorial/real-footage and the companion's still frames
"""
import json
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
AN = 'en-US-AndrewMultilingualNeural'


def shot(at, clip, t, x, **k):
    return dict(at=at, clip=f'm{clip}.mp4', crop=[x, 0, 607, 1080], **{'from': t}, **k)


def line(text, *caps, pause=0.3, **k):
    return dict(text=text, pause=pause, **(dict(caps=list(caps)) if caps else dict(show=False)), **k)


REELS = {
    'home': dict(
        brand='sp', title="“I could make this at home.” He couldn't.", voice=AN, rate='+6%', hold=0.9, caps_y=0.7, grade='clean',
        hook=dict(text='“I could make|this at home.”', to='say:1+1.2', y=0.08, size=116),
        texts=[dict(text="He couldn't.", at='say:1+1.2', to='say:2', y=0.7, size=108),
               dict(text='Send this to your home chef.', at='say:9', to=99, y=0.64, size=104)],
        say=[line("I could make this at home. He couldn't."),
             line("It's just eggs and bacon.", "“It's just eggs", 'and bacon.”'),
             line("First, he buys a machine. He'll use it once.", 'First, he buys|a machine.', "He'll use it once."),
             line('The recipe says twenty minutes. That was two hours ago.', 'The recipe says|20 minutes.', 'That was|two hours ago.'),
             line("It's supposed to be pasta. It's soup.", "It's supposed|to be pasta.", "It's soup."),
             line('Friday. Same restaurant. Same order.', 'Friday.', 'Same restaurant.', 'Same order.'),
             line('And he says it again.', 'And he says it again.'),
             line('You know, I could make this at home.', '“You know,', 'I could make|this at home.”'),
             line('Send this to your home chef.')],
        shots=[shot(0, 2431, 5.0, 760), shot('say:1+1.2', 43025, 8.3, 380, grade='bright', punch=0.05),
               shot('say:2-0.05', 43011, 4.0, 640, grade='bright', punch=0.05), shot('say:2+0.75', 43021, 3.5, 600, grade='bright'),
               shot('say:3-0.05', 43014, 6.0, 500, grade='bright', punch=0.05), shot('say:4-0.05', 43018, 7.4, 700, grade='bright'),
               shot('say:4+2.1', 43032, 4.0, 860, grade='bright', punch=0.05), shot('say:5-0.05', 43020, 5.0, 800, grade='bright'),
               shot('say:6-0.05', 2427, 3.0, 500, punch=0.05), shot('say:6+1.75', 2432, 5.0, 900),
               shot('say:7-0.05', 2436, 2.0, 700), shot('say:9-0.05', 43019, 8.6, 720, grade='bright', punch=0.05)],
        music=dict(brand='sp', seed=71, gain=0.36)),
    'reviews': dict(
        brand='sp', title='“I read the reviews.” All four hundred.', voice=AN, rate='+6%', hold=0.9, caps_y=0.7, grade='clean',
        hook=dict(text='“I read|the reviews.”', to='say:2', y=0.08, size=120),
        texts=[dict(text='All four hundred.', at=0, to='say:2', y=0.72, size=92),
               dict(text='Send this to the friend who reads them all.', at='say:8', to=99, y=0.66, size=92)],
        say=[line('I read the reviews. All four hundred.'),
             line('She knows which table wobbles.', 'She knows which|table wobbles.'),
             line("She knows the waiter's name. He's never met her.", "She knows|the waiter's name.", "He's never met her."),
             line("One review says the soup is too hot. It's soup.", 'One review says', 'the soup is too hot.', "It's soup."),
             line('Then she orders what her friend is having.', 'Then she orders', 'what her friend|is having.'),
             line('Four hundred strangers. One friend.', '400 strangers.', 'One friend.'),
             line('The friend wins. Every time.', 'The friend wins.', 'Every time.'),
             line('Send this to the friend who reads them all.')],
        shots=[shot(0, 51258, 3.0, 480), shot('say:1+1.2', 51251, 9.9, 250, punch=0.05),
               shot('say:2-0.05', 51240, 3.0, 540, punch=0.05), shot('say:3-0.05', 2430, 2.4, 1080),
               shot('say:4-0.05', 51239, 3.5, 620, punch=0.05), shot('say:4+2.3', 51244, 0.5, 380, punch=0.08),
               shot('say:5-0.05', 51237, 5.2, 1060), shot('say:6-0.05', 51242, 2.0, 560),
               shot('say:6+1.35', 51246, 0.6, 520, punch=0.05), shot('say:7-0.05', 51243, 3.8, 780, punch=0.05),
               shot('say:8-0.05', 51249, 2.0, 880)],
        music=dict(brand='sp', seed=83, gain=0.36)),
}


def post(name, date, slot, points, frames, cta, body, tags, clips, **k):
    src = f'editorial/sources/{date}-{name}'
    (ROOT / src).mkdir(parents=True, exist_ok=True)
    photos = []
    for n, (clip, t, x) in enumerate(frames, 1):
        f = f'{src}/{name}-{n}.jpg'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', f"{os.environ['CLIPS']}/m{clip}.mp4", '-frames:v', '1', '-q:v', '3', str(ROOT / f)], check=True)
        photos.append(f'{f}#crop={x},0,{round(x + 0.45, 2)},1')
    c = 'Mixkit clips ' + ', '.join(map(str, clips))
    return dict(brand='sp', date=date, slot=slot, format=6, layout='native', title=REELS[name]['title'], points=points, photos=photos,
                cta=dict(title=cta[0], line=cta[1]), body=body, tags=tags, credits=[dict(by=c, license='Mixkit Stock Video Free License')],
                voice=AN, footage=[c], **k)


def main():
    posts = {
        'home': post('home', '2027-01-03', 8, ["“It's just eggs and bacon.”", 'First, he buys a machine. Used once.', "It's supposed to be pasta. It's soup."],
                     [(2431, 6.0, 0.4), (43011, 5.0, 0.3), (43014, 6.5, 0.25), (43020, 6.0, 0.35), (2436, 3.0, 0.35)],
                     ('Friday. Same restaurant. Same order.', 'Send this to your home chef.'),
                     'Three pans, two hours, one new machine. Then he books the same table again.\n\nWho says this at every dinner? Tag them.',
                     '#foodie #homecooking #friends #restaurant #socialperks', [2431, 43025, 43011, 43021, 43014, 43018, 43032, 43020, 2427, 2432, 2436, 43019], text_y=0.7, box='white'),
        'reviews': post('reviews', '2027-01-04', 8, ['She knows which table wobbles.', "“The soup is too hot.” It's soup.", 'Then she orders what her friend is having.'],
                        [(51258, 3.6, 0.25), (51240, 3.5, 0.3), (51244, 0.7, 0.2), (51237, 5.8, 0.45), (51243, 5.0, 0.38)],
                        ('400 strangers. One friend. The friend wins.', 'Send this to the friend who reads them all.'),
                        'Two evenings of research. One “just get the ramen” from a friend. Dinner decided.\n\nWho reads every review in your group?',
                        '#friends #ramen #foodie #goingout #socialperks', [51258, 51251, 51240, 2430, 51239, 51244, 51237, 51242, 51246, 51243, 51249], text_y=0.7, box='black'),
    }
    out = ROOT / 'editorial/real-footage'
    for n in REELS:
        for name, spec in ((f'{n}.json', REELS[n]), (f'{n}.post.json', posts[n])):
            (out / name).write_text(json.dumps(spec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
