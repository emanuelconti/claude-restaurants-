#!/usr/bin/env python3
"""Voiced explainer reel (owner, 11 Dec 2026): an AI voice explains, big words appear one chunk at a time
in sync with the voice, the picture changes with every sentence. 1080x1920, 30 fps, H.264 + AAC.

  python3 voice_reel.py script.json out.mp4

script.json: {"engine": "elevenlabs", "voice_id": "<ElevenLabs voice id>"  (or "voice": "en-US-AndrewMultilingualNeural" for free Edge TTS), "rate": "+6%", "accent": ["SocialPerks", "gratis"],
              "end": "trysocialperks.com",
              "scenes": [{"text": "Ogni locale ha ore vuote.", "image": "/path/quiet.jpg"}, ...]}
Free neural voice: Microsoft Edge TTS (edge-tts). Most natural: en-US-AndrewMultilingualNeural / en-US-AvaMultilingualNeural (English), es-ES-XimenaNeural (Spanish). Never the old it-IT/es-ES 'Diego/Alvaro' voices (owner: horrible). Word timings drive the captions.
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


def eleven(text, voice_id, out, model='eleven_multilingual_v2'):
    """ElevenLabs TTS with character timestamps -> word timings. Key: header xi-api-key (env ELEVENLABS_API_KEY,
    or injected by the session proxy)."""
    import base64, urllib.request, ssl
    body = json.dumps(dict(text=text, model_id=model,
                           voice_settings=dict(stability=0.45, similarity_boost=0.8, style=0.35, use_speaker_boost=True))).encode()
    req = urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{voice_id}/with-timestamps?output_format=mp3_44100_128',
                                 data=body, headers={'xi-api-key': os.environ.get('ELEVENLABS_API_KEY', 'proxy-injected'),
                                                     'Content-Type': 'application/json'})
    ca = '/root/.ccr/ca-bundle.crt'
    ctx = ssl.create_default_context(cafile=ca) if os.path.exists(ca) else ssl.create_default_context()
    d = json.load(urllib.request.urlopen(req, timeout=120, context=ctx))
    open(out, 'wb').write(base64.b64decode(d['audio_base64']))
    a = d.get('normalized_alignment') or d['alignment']
    words, cur, t0 = [], '', None
    for ch, st, en in zip(a['characters'], a['character_start_times_seconds'], a['character_end_times_seconds']):
        if ch.isspace():
            if cur: words.append(dict(t=t0, d=en - t0, w=cur)); cur = ''
            continue
        if not cur: t0 = st
        cur += ch; last = en
    if cur: words.append(dict(t=t0, d=last - t0, w=cur))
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
    if spec.get('engine') == 'elevenlabs':
        words = eleven(text, spec['voice_id'], f'{tmp}/v.mp3', spec.get('model', 'eleven_multilingual_v2'))
    else:
        words = asyncio.run(tts(text, spec.get('voice', 'en-US-AndrewMultilingualNeural'), spec.get('rate', '+0%'), f'{tmp}/v.mp3'))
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
    # music bed under the voice (original tones from music3d.py), ducked while the voice speaks
    here = os.path.dirname(os.path.abspath(__file__))
    subprocess.run([sys.executable, os.path.join(here, 'music3d.py'), spec.get('music', 'sp'), str(spec.get('seed', 7)),
                    f'{total:.2f}', str(spec.get('beat', 0.5)), f'{dur:.2f}', f'{tmp}/m.wav'], check=True)
    af = ("[1:a]aresample=44100,apad,volume=1.0,asplit=2[v][key];"
          "[2:a]volume=0.55[m];[m][key]sidechaincompress=threshold=0.03:ratio=9:attack=20:release=350[md];"
          "[v][md]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.95[a]")
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{tmp}/bg.mp4', '-i', f'{tmp}/v.mp3', '-i', f'{tmp}/m.wav',
                    '-vf', f"ass={tmp}/c.ass", '-filter_complex', af, '-map', '0:v', '-map', '[a]', '-t', f'{total:.2f}',
                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p',
                    '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], check=True)
    print(json.dumps(dict(out=out, seconds=round(total, 1), words=len(words), scenes=len(parts))))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
