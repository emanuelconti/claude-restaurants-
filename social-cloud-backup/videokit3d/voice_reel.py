#!/usr/bin/env python3
"""Voiced explainer reel (owner, 11 Dec 2026): an AI voice explains, big words appear one chunk at a time
in sync with the voice, the picture changes with every sentence. 1080x1920, 30 fps, H.264 + AAC.

  python3 voice_reel.py script.json out.mp4

script.json: {"voice": "it-IT-DiegoNeural", "rate": "+6%", "accent": ["SocialPerks", "gratis"],
              "end": "socialperkses.com",
              "scenes": [{"text": "Ogni locale ha ore vuote.", "image": "/path/quiet.jpg"}, ...]}
Free neural voice: Microsoft Edge TTS (edge-tts). Word timings drive the captions.
"""
import asyncio, json, os, re, subprocess, sys, tempfile

import certifi
if os.path.exists('/root/.ccr/ca-bundle.crt'):
    certifi.where = lambda: '/root/.ccr/ca-bundle.crt'
import edge_tts

W, H, FPS = 1080, 1920, 30
FONT = 'Inter Display Black'


async def tts(text, voice, rate, out):
    c = edge_tts.Communicate(text, voice, rate=rate, boundary='WordBoundary', proxy=os.environ.get('HTTPS_PROXY'))
    words = []
    with open(out, 'wb') as f:
        async for ch in c.stream():
            if ch['type'] == 'audio':
                f.write(ch['data'])
            elif ch['type'] == 'WordBoundary':
                words.append(dict(t=ch['offset'] / 1e7, d=ch['duration'] / 1e7, w=ch['text']))
    return words


def ass_time(t):
    h, r = divmod(max(t, 0), 3600); m, s = divmod(r, 60)
    return f'{int(h)}:{int(m):02d}:{s:05.2f}'


def chunks(words, scene_texts):
    """Groups of 1-3 words; a chunk never crosses a sentence end."""
    ends = set()
    i = 0
    for st in scene_texts:   # index of the last word of each sentence
        n = len(re.findall(r"[\w'’€%]+", st))
        i += n; ends.add(i - 1)
    out, cur = [], []
    for k, w in enumerate(words):
        cur.append(k)
        if len(cur) == 3 or k in ends or (len(cur) == 2 and len(w['w']) > 7):
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    return out


def main(spec_path, out):
    spec = json.load(open(spec_path))
    tmp = tempfile.mkdtemp(prefix='vreel-')
    text = ' '.join(s['text'] for s in spec['scenes'])
    words = asyncio.run(tts(text, spec.get('voice', 'it-IT-DiegoNeural'), spec.get('rate', '+6%'), f'{tmp}/v.mp3'))
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{tmp}/v.mp3']))
    end_card = 2.2
    total = dur + end_card
    # scene start times from word timings
    counts = [len(re.findall(r"[\w'’€%]+", s['text'])) for s in spec['scenes']]
    starts, k = [], 0
    for c in counts:
        starts.append(0 if k == 0 else words[min(k, len(words) - 1)]['t'] - 0.15); k += c
    bounds = starts + [dur]
    # video: each scene a slow push-in on its photo, dark gradient for legibility
    parts = []
    for i, s in enumerate(spec['scenes']):
        d = bounds[i + 1] - bounds[i] + (end_card if i == len(spec['scenes']) - 1 else 0)
        frames = max(int(d * FPS), 1)
        z = '1.0+0.0009*on' if i % 2 == 0 else '1.12-0.0009*on'
        vf = (f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},"
              f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS},"
              f"eq=brightness=-0.12:saturation=1.08,"
              f"drawbox=x=0:y=0:w=iw:h=ih:color=black@0.28:t=fill")
        p = f'{tmp}/s{i}.mp4'
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-i', s['image'], '-vf', vf, '-frames:v', str(frames),
                        '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-r', str(FPS), p], check=True)
        parts.append(p)
    open(f'{tmp}/list.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/list.txt', '-c', 'copy', f'{tmp}/bg.mp4'], check=True)
    # captions: big centred chunks, pop-in, accent words in yellow
    accent = {a.lower() for a in spec.get('accent', [])}
    ass = [
        '[Script Info]', 'ScriptType: v4.00+', f'PlayResX: {W}', f'PlayResY: {H}', '',
        '[V4+ Styles]',
        'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
        f'Style: Cap,{FONT},118,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,6,3,5,80,80,0,1',
        f'Style: End,{FONT},84,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,4,2,5,80,80,0,1',
        '', '[Events]', 'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
    groups = chunks(words, [s['text'] for s in spec['scenes']])
    for gi, g in enumerate(groups):
        t0 = words[g[0]]['t']
        t1 = words[groups[gi + 1][0]]['t'] if gi + 1 < len(groups) else dur
        txt = []
        for k in g:
            w = words[k]['w'].upper()
            if words[k]['w'].lower().strip('.,!?') in accent:
                w = '{\\c&H00D7FF&}' + w + '{\\c&HFFFFFF&}'
            txt.append(w)
        body = '{\\fscx78\\fscy78\\t(0,110,\\fscx104\\fscy104)\\t(110,180,\\fscx100\\fscy100)}' + ' '.join(txt)
        ass.append(f'Dialogue: 0,{ass_time(t0)},{ass_time(t1)},Cap,,0,0,0,,{body}')
    ass.append(f"Dialogue: 0,{ass_time(dur)},{ass_time(total)},End,,0,0,0,,{{\\fad(200,0)}}{spec.get('end', '')}")
    open(f'{tmp}/c.ass', 'w').write('\n'.join(ass))
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{tmp}/bg.mp4', '-i', f'{tmp}/v.mp3',
                    '-vf', f"ass={tmp}/c.ass", '-af', 'apad', '-t', f'{total:.2f}',
                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p',
                    '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], check=True)
    print(json.dumps(dict(out=out, seconds=round(total, 1), words=len(words), scenes=len(parts))))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
