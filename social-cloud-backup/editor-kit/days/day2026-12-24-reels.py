#!/usr/bin/env python3
"""SocialPerks, two voiced Reels made on 24 December 2026: enough (24 December slot 2) and place (2 January slot 1).

    CLIPS=<folder> python3 day2026-12-24-reels.py    writes the specs in editorial/real-footage and the companion's still frames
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
    'enough': dict(
        brand='sp', title="“I hope there's enough.” He cooked for thirty.", voice=AN, rate='+6%', hold=0.9, caps_y=0.7, grade='warm',
        hook=dict(text="“I hope|there's enough.”", to='say:2', y=0.05, size=112),
        texts=[dict(text='He cooked for thirty.', at=0, to='say:2', y=0.66, size=88),
               dict(text="Send this to whoever's cooking tonight.", at='say:8', to=99, y=0.64, size=100)],
        say=[line("I hope there's enough. He cooked for thirty."),
             line('There are four of us.', 'There are|four of us.'),
             line('This is the starter. So is this.', 'This is the starter.', 'So is this.'),
             line('This is the main course.', 'This is the main course.', pause=0.15),
             line('And this is the other main course.', 'And this is the|other main course.'),
             line("You've eaten nothing! You can't breathe.", "“You've eaten nothing!”", "You can't breathe."),
             line('And then comes dessert.', 'And then|comes dessert.'),
             line("Send this to whoever's cooking tonight.")],
        shots=[shot(0, 43013, 0.4, 700), shot('say:1+1.35', 43023, 2.0, 560, punch=0.05),
               dict(at='say:2-0.05', clip='m42144.mp4', stack=[[0, 130, 960, 853], [960, 130, 960, 853]], **{'from': 2.6}),
               shot('say:3-0.05', 2444, 2.2, 640, grade='clean'), shot('say:3+1.25', 2445, 1, 650, grade='clean', punch=0.05),
               shot('say:4-0.05', 2439, 8.0, 800, grade='clean', punch=0.05), dict(shot('say:5-0.05', 4386, 4, 720, grade='clean'), crop=[720, 20, 467, 830]),
               shot('say:6-0.05', 42157, 1.2, 760), shot('say:7-0.05', 42150, 0.3, 680, punch=0.05), shot('say:8-0.05', 43024, 21.5, 860)],
        music=dict(brand='sp', seed=57, gain=0.36)),
    'place': dict(
        brand='sp', title="“I know a place.” We've walked for an hour.", voice=AN, rate='+6%', hold=0.9, caps_y=0.7, grade='clean',
        hook=dict(text='“I know a place.”', to='say:2', y=0.55, size=116),
        texts=[dict(text="We've walked|for an hour.", at=0, to='say:2', y=0.73, size=88),
               dict(text='Send this to your human map.', at='say:7', to=99, y=0.66, size=108)],
        say=[line("I know a place. We've walked for an hour."),
             line("It's just around the corner. That was three corners ago.", "“It's just around|the corner.”", 'That was|three corners ago.'),
             line("Two more minutes. It's dark now.", '“Two more minutes.”', "It's dark now."),
             line('We arrive. It closed in 2019.', 'We arrive.', 'It closed in 2019.'),
             line('So we sit in the first bar we see.', 'So we sit in the|first bar we see.'),
             line('Best night of the year.', 'Best night|of the year.', y=0.79),
             line('Send this to your human map.')],
        shots=[shot(0, 4670, 2.2, 880), shot('say:2-0.05', 4657, 5.6, 740, punch=0.05), shot('say:2+1.5', 3428, 6.5, 900),
               shot('say:3-0.05', 4670, 9.8, 800, punch=0.05), shot('say:3+1.15', 3429, 1.0, 640),
               shot('say:4-0.05', 3432, 1.2, 1040, grade='bright'), shot('say:5-0.05', 4296, 1.5, 1200),
               shot('say:6-0.05', 4640, 5.6, 640, punch=0.05), shot('say:7-0.05', 4689, 13.0, 650)],
        music=dict(brand='sp', seed=63, gain=0.36)),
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
        'enough': post('enough', '2026-12-24', 2, ['There are four of us.', 'This is the starter. So is this.', "“You've eaten nothing!” You can't breathe."],
                       [(43013, 2.5, 0.3), (42144, 3.5, 0.0), (2444, 2.4, 0.3), (42157, 2.1, 0.33), (42150, 0.7, 0.28)],
                       ('And then comes dessert.', "Send this to whoever's cooking tonight."),
                       'Nobody leaves this house hungry. Nobody leaves without a container of leftovers either.\n\nWho cooks for thirty in your family? Tag them, and say thank you tonight.',
                       '#christmaseve #nochebuena #family #foodie #socialperks', [43013, 43023, 42144, 2444, 2445, 2439, 4386, 42157, 42150, 43024], text_y=0.7, box='white'),
        'place': post('place', '2027-01-02', 1, ['“Around the corner.” That was three corners ago.', "“Two more minutes.” It's dark now.", 'We arrive. It closed in 2019.'],
                      [(4670, 2.8, 0.45), (4657, 6.6, 0.35), (3429, 2.4, 0.3), (3432, 1.9, 0.4), (4689, 13.6, 0.3)],
                      ('First bar we saw. Best night.', 'Send this to your human map.'),
                      'Nobody has ever found the place. Everybody remembers the bar you found instead.\n\nWho is the human map in your group?',
                      '#friends #goingout #barlife #foodie #socialperks', [4670, 4657, 3428, 3429, 3432, 4296, 4640, 4689], text_y=0.7, box='black'),
    }
    out = ROOT / 'editorial/real-footage'
    for n in REELS:
        for name, spec in ((f'{n}.json', REELS[n]), (f'{n}.post.json', posts[n])):
            (out / name).write_text(json.dumps(spec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
