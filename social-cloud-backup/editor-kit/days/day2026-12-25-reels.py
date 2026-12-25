#!/usr/bin/env python3
"""SocialPerks, two voiced Reels made on 25 December 2026, morning: friends (5 January slot 8) and great (6 January slot 7).

    CLIPS=<folder> python3 day2026-12-25-reels.py    writes the specs in editorial/real-footage and the companion's still frames
"""
import json
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
AN = 'en-US-AndrewMultilingualNeural'


def shot(at, clip, t, x, **k):
    return dict(at=at, clip=f'm{clip}.mp4', crop=[x, 0, 607, 1080], **{'from': t}, **k)


def two(at, a, b, **k):
    """Two views, one above the other: (clip, second, x, y, width)."""
    return dict(at=at, clip=f'm{a[0]}.mp4', **{'from': a[1]}, **k, stack=[
        {'clip': f'm{c}.mp4', 'from': t, 'crop': [x, y, w, round(w * 960 / 1080)]} for c, t, x, y, w in (a, b)])


def line(text, *caps, pause=0.3, **k):
    return dict(text=text, pause=pause, **(dict(caps=list(caps)) if caps else dict(show=False)), **k)


REELS = {
    'friends': dict(
        brand='sp', title="“We're just friends.” Sure you are.", voice=AN, rate='+6%', hold=1.0, caps_y=0.7, grade='bright',
        hook=dict(text="“We're|just friends.”", to='say:2', y=0.08, size=120),
        texts=[dict(text='Sure you are.', at='say:1+1.15', to='say:2', y=0.72, size=100),
               dict(text='Send this to your two “just friends”.', at='say:8', to=99, y=0.7, size=96)],
        say=[line("We're just friends. Sure you are."),
             line('Dinner for two. Candles. Roses.', 'Dinner for two.', 'Candles.', 'Roses.'),
             line("She laughs at all his jokes. They're not good jokes.", 'She laughs|at all his jokes.', "They're not|good jokes."),
             line("He hasn't looked at the menu once.", "He hasn't looked", 'at the menu once.'),
             line('The waiter knows. The whole group chat knows.', 'The waiter knows.', 'The whole|group chat knows.'),
             line("Only two people don't.", "Only two people|don't."),
             line('And then, one night. Just friends.', 'And then,|one night.', '“Just friends.”', pause=0.7, y=0.86),
             line('Send this to your two just friends.')],
        shots=[shot(0, 51643, 6.6, 545), shot('say:2-0.05', 51638, 1.0, 640, punch=0.05), shot('say:2+1.85', 51640, 1.0, 1313),
               shot('say:3-0.05', 51639, 0.0, 60, punch=0.05), shot('say:3+1.9', 51636, 5.6, 1060),
               shot('say:4-0.05', 51641, 6.5, 1040, punch=0.05), shot('say:5-0.05', 51642, 6.0, 420),
               shot('say:5+1.2', 51637, 1.6, 900), shot('say:6-0.05', 51643, 15.5, 480, punch=0.05),
               two('say:7-0.05', (51645, 2.6, 380, 0, 1200), (51647, 3.6, 900, 0, 1000)),
               shot('say:8-0.05', 51645, 18.0, 860)],
        music=dict(brand='sp', seed=97, gain=0.36)),
    'great': dict(
        brand='sp', title="“Everything's great, thanks.” It was not great.", voice=AN, rate='+6%', hold=0.9, caps_y=0.72, grade='warm',
        hook=dict(text="“Everything's|great, thanks.”", to='say:2', y=0.06, size=116),
        texts=[dict(text='It was not great.', at='say:1+1.5', to='say:2', y=0.74, size=100),
               dict(text='Send this to the friend who always says “great”.', at='say:8', to=99, y=0.7, size=90)],
        say=[line("Everything's great, thanks. It was not great."),
             line('The cake is dry. Desert dry.', 'The cake is dry.', 'Desert dry.'),
             line('The whole table knows.', 'The whole table|knows.'),
             line('Then the waiter comes. Is everything okay?', 'Then the waiter|comes.', '“Is everything okay?”'),
             line('Nobody breathes.', 'Nobody breathes.', pause=0.6),
             line('Delicious! Thank you so much.', '“Delicious!', 'Thank you|so much.”', y=0.82),
             line('The next day, the truth comes out. For forty minutes.', 'The next day,', 'the truth|comes out.', 'For 40 minutes.'),
             line('Send this to the friend who always says great.')],
        shots=[shot(0, 42162, 0.7, 800), shot('say:1+1.5', 42158, 3.6, 640, punch=0.05),
               shot('say:2-0.05', 42156, 2.0, 540, punch=0.05), shot('say:3-0.05', 42157, 0.0, 740),
               shot('say:4-0.05', 44019, 1.7, 1100, grade='clean', punch=0.05), shot('say:4+1.25', 42157, 6.6, 740),
               shot('say:5-0.05', 42158, 4.8, 640, punch=0.08), shot('say:6-0.05', 42162, 0.3, 800, punch=0.05),
               shot('say:7-0.05', 40526, 7.4, 60, grade='clean', punch=0.05), shot('say:7+1.9', 40526, 6.4, 1200, grade='clean'),
               shot('say:8-0.05', 42157, 1.6, 740)],
        music=dict(brand='sp', seed=109, gain=0.36)),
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
        'friends': post('friends', '2027-01-05', 8, ['Dinner for two. Candles. Roses.', "She laughs at all his jokes. They're not good.",
                                                    "He hasn't looked at the menu once.", "Everybody knows. Only two people don't."],
                        [(51643, 6.6, 0.17), (51638, 2.0, 0.3), (51639, 0.3, 0.0), (51641, 7.0, 0.5), (51642, 6.5, 0.18), (51645, 7.6, 0.27)],
                        ('And then, one night. “Just friends.”', 'Send this to your two “just friends”.'),
                        'One table, two chairs, zero menus opened. The whole group is waiting for the announcement.\n\nWho are your two “just friends”? Tag them both.',
                        '#justfriends #datenight #friends #restaurant #socialperks', [51643, 51638, 51640, 51639, 51636, 51641, 51642, 51637, 51645, 51647], text_y=0.7, box='white'),
        'great': post('great', '2027-01-06', 7, ['The cake is dry. Desert dry.', 'The whole table knows.', "“Is everything okay?” Nobody breathes.", '“Delicious! Thank you so much.”'],
                      [(42158, 4.0, 0.3), (42156, 3.0, 0.2), (42157, 0.5, 0.3), (42157, 7.0, 0.3), (42162, 0.6, 0.38), (40526, 8.5, 0.0)],
                      ('The next day, the truth comes out.', 'Send this to the friend who always says “great”.'),
                      'Three seconds of courage needed. Zero found. Dessert reviewed the next day, in full, to everyone except the waiter.\n\nBe honest: have you ever said it?',
                      '#foodie #friends #restaurant #relatable #socialperks', [42162, 42158, 42156, 42157, 44019, 40526], text_y=[0.7, 0.7, 0.7, 0.7, 0.78, 0.7], box='black'),
    }
    out = ROOT / 'editorial/real-footage'
    for n in REELS:
        for name, spec in ((f'{n}.json', REELS[n]), (f'{n}.post.json', posts[n])):
            (out / name).write_text(json.dumps(spec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
