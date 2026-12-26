"""Voiced 3D story Reel in one command (owner, 11 December 2026): Kokoro voice (free, no account, commercial use
allowed), three.js mannequin scenes (voicestory3d.html), captions synced to the voice, an original music bed ducked
under the voice.

    bash social-cloud-backup/videokit3d/setup.sh /tmp/vk3        # once per session
    python3 social-cloud-backup/videokit3d/voicestory.py story.json out.mp4

story.json: {"voice": "am_michael", "lang": "en-us", "speed": 1.0, "accent": "#3a2be0", "accent2": "#8b80ff",
  "logo": "path.png", "endLine": "...", "endChip": "@socialperks", "music": "sp", "seed": 11, "sources": [...],
  "beats": [{"kind": "alone|coins|bill|turn|pass|chain|crowd|number|two|end", "say": "text the voice reads",
             "caps": ["1-3 words", "on screen", ...], "big": "+3,900%", "count": [100000, 4000000]}]}
Kinds are the sets in voicestory3d.html. Write numbers as words in "say" and as digits in "caps".
Voices: am_michael, af_heart (EN), em_alex, ef_dora (ES), ff_siwis (FR), im_nicola, if_sara (IT).
Owner, 12 December 2026: Reels without a voice were "un disastro"; the voice is ON by default again, with the
Microsoft neural voices (engine "edge", needs speech.platform.bing.com): "voice": "en-US-AndrewMultilingualNeural"
(SocialPerks, Sowld) or "en-US-AvaMultilingualNeural" (GMS). Captions follow the spoken word timings. Kokoro stays
as "engine": "kokoro". VS_VOICE=0 makes a music-only cut (never for publishing).
Owner, 13 December 2026 ("più animate e con voce così"): "layout": "paper" renders voicepaper.html instead, the
tutorial look he sent (paper background, the sentence building word by word with the voice, accent words in an
italic serif, stamps, numbers, polaroids, chat, checklists, step cards, halftone wipes). Paper beat kinds and keys:
stamp {big}, number {big, count, sub}, photos {imgs: [paths], notes}, chat {who, lines: [{from: them|me, text}]},
list {title, items}, steps {title, items}, vs {items: [left, right]}; any beat may carry "label" ("// 02 · the hook")
and "accentWords" (words drawn in the serif). Top level: "endAccent" (the end line's serif words), "comment" (a
"Comment X" pill, only when we really send something). Example: stories/sp-tupperware-paper.json.
"""
import json, os, shutil, subprocess, sys, urllib.request
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.environ.get('VK3', '/tmp/vk3')
KDIR = os.environ.get('KOKORO_DIR', os.path.expanduser('~/.cache/kokoro'))
REL = 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
SR = 24000
GAP = 0.22


def kokoro():
    os.makedirs(KDIR, exist_ok=True)
    for f in ('kokoro-v1.0.onnx', 'voices-v1.0.bin'):
        p = os.path.join(KDIR, f)
        if not os.path.exists(p):
            print('downloading', f, flush=True)
            urllib.request.urlretrieve(REL + f, p + '.part'); os.replace(p + '.part', p)
    from kokoro_onnx import Kokoro
    return Kokoro(os.path.join(KDIR, 'kokoro-v1.0.onnx'), os.path.join(KDIR, 'voices-v1.0.bin'))


EDGE_DEFAULT = {'en': 'en-US-AndrewMultilingualNeural', 'es': 'en-US-AndrewMultilingualNeural',
                'fr': 'fr-FR-VivienneMultilingualNeural', 'it': 'it-IT-GiuseppeMultilingualNeural'}


def _norm(w):
    import unicodedata
    w = unicodedata.normalize('NFKD', w.lower())
    return ''.join(c for c in w if c.isalnum())


def align_caps(caps, words, d, start):
    """Times for on-screen captions from the spoken words of one beat.

    caps: the 1-3 word captions in order; words: [(t, w)] spoken word starts relative to the clip; d: clip length;
    start: absolute time of the clip. A caption starts on the spoken word it begins with (looked for a few words
    ahead), else at its share of the spoken words. Returns [(t0, t1)] absolute, monotonic, covering the clip."""
    words = [(t, x) for t, w in words for x in str(w).split()]  # the voice service gives "in 2011" as one word
    n = max(1, len(words))
    toks = [max(1, len(c.split())) for c in caps]
    tot = sum(toks); acc = 0; i = 0; starts = []
    for c, k in zip(caps, toks):
        guess = min(n - 1, round(acc / tot * n)) if words else 0
        first = _norm(c.split()[0]) if c.split() else ''
        hit = None
        for j in range(i, min(len(words), max(i, guess) + 4)):
            sw = _norm(words[j][1])
            if first and sw and (sw == first or (len(first) >= 4 and (sw.startswith(first[:4]) or first.startswith(sw[:4])))):
                hit = j; break
        j = hit if hit is not None else max(i, guess)
        t = words[j][0] if words and j < len(words) else d * acc / tot
        if starts and t <= starts[-1]:
            t = starts[-1] + 0.05
        starts.append(min(t, max(0.0, d - 0.15)))
        i = j + k if words else i; acc += k  # skip the words this caption shows
    starts[0] = 0.0
    ends = starts[1:] + [d]
    return [(round(start + a, 3), round(start + b + 0.12, 3)) for a, b in zip(starts, ends)]


def edge_say(text, voice, rate, tries=10):
    """Microsoft neural TTS: (float32 mono at SR, [(t, word)]). Retries: the service sometimes sends no audio."""
    import asyncio, tempfile, time
    import certifi
    if os.path.exists('/root/.ccr/ca-bundle.crt'):
        certifi.where = lambda: '/root/.ccr/ca-bundle.crt'
    import edge_tts

    async def run(path):
        c = edge_tts.Communicate(text, voice, rate=rate, boundary='WordBoundary', proxy=os.environ.get('HTTPS_PROXY'))
        ws = []
        with open(path, 'wb') as f:
            async for ch in c.stream():
                if ch['type'] == 'audio':
                    f.write(ch['data'])
                elif ch['type'] == 'WordBoundary':
                    ws.append((ch['offset'] / 1e7, ch['text']))
        return ws
    err = None
    for k in range(tries):
        with tempfile.TemporaryDirectory() as td:
            try:
                ws = asyncio.run(asyncio.wait_for(run(f'{td}/a.mp3'), 45))  # some days it answers in 15 s, and it can hang without an answer (26 December): then ask again
                subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{td}/a.mp3', '-ac', '1', '-ar', str(SR), f'{td}/a.wav'], check=True)
                a, _ = sf.read(f'{td}/a.wav', dtype='float32')
                return a, ws
            except Exception as e:  # noqa: BLE001 - the service is flaky; try again
                err = e; time.sleep(min(30, 3 + 4 * k))
    raise RuntimeError(f'edge-tts failed for {voice}: {err}')


def main(spec_path, out):
    spec = json.load(open(spec_path))
    engine = spec.get('engine', 'edge')
    k = kokoro() if engine == 'kokoro' else None
    evoice = spec.get('voice') if engine == 'edge' and '-' in str(spec.get('voice', '')) else \
        EDGE_DEFAULT.get(str(spec.get('lang', 'en'))[:2], EDGE_DEFAULT['en'])
    lead = 0.35
    audio = [np.zeros(int(SR * lead), dtype=np.float32)]
    t = lead
    beats = []
    for b in spec['beats']:
        if engine == 'kokoro':
            a, sr = k.create(b['say'], voice=spec.get('voice', 'am_michael'), speed=spec.get('speed', 1.0), lang=spec.get('lang', 'en-us'))
            ws = []
        else:
            a, ws = edge_say(b['say'], evoice, spec.get('rate', '+4%'))
        # trim leading/trailing silence so captions sit on the words
        nz = np.where(np.abs(a) > 0.01)[0]
        cut = max(0, nz[0] - 600) if len(nz) else 0
        a = a[cut: nz[-1] + 1200] if len(nz) else a
        ws = [(max(0.0, wt - cut / SR), w) for wt, w in ws]
        d = len(a) / SR
        caps = b.get('caps') or [b['say']]
        cl = [dict(text=c, t0=c0, t1=c1, accent=c in b.get('accent', []))
              for c, (c0, c1) in zip(caps, align_caps(caps, ws, d, t))]
        beat = dict(kind=b['kind'], t0=round(t - (0.0 if not beats else GAP / 2), 3), caps=cl,
                    words=[dict(t=round(t + wt, 3), w=w) for wt, w in ws])
        for key in ('big', 'bigAt', 'count', 'sub', 'label', 'kindLabel', 'accentWords', 'notes', 'who', 'lines', 'title', 'items', 'step', 'values', 'pick'):
            if key in b: beat[key] = b[key]
        if b.get('imgs'):
            beat['imgs'] = b['imgs']
        beats.append(beat)
        audio += [a.astype(np.float32), np.zeros(int(SR * GAP), dtype=np.float32)]
        t += d + GAP
    voice_end = t
    for i, b in enumerate(beats):
        b['t1'] = beats[i + 1]['t0'] if i + 1 < len(beats) else voice_end + 0.4
    end_start = voice_end + 0.4
    total = end_start + spec.get('endHold', 2.6)
    beats[-1]['t1'] = end_start
    v = np.concatenate(audio)
    v = np.concatenate([v, np.zeros(int(SR * (total - len(v) / SR + 0.2)), dtype=np.float32)])
    name = os.path.splitext(os.path.basename(out))[0]
    tmp = os.path.join(CACHE, 'vs_' + name); shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    page = 'voicepaper.html' if spec.get('layout') == 'paper' else 'voicestory3d.html'
    for b in beats:  # photos of the paper layout travel with the cfg
        if b.get('imgs'):
            names = []
            for j, src in enumerate(b['imgs']):
                dst = f"img{len(os.listdir(tmp))}_{j}{os.path.splitext(src)[1]}"
                shutil.copy(src, os.path.join(tmp, dst)); names.append(dst)
            b['imgs'] = names
    sf.write(f'{tmp}/v.wav', v / max(1e-6, np.abs(v).max()) * 0.92, SR)
    cfg = dict(accent=spec.get('accent', '#3a2be0'), accent2=spec.get('accent2', '#8b80ff'), seed=spec.get('seed', 7),
               endLine=spec.get('endLine', ''), endChip=spec.get('endChip', ''), endStart=round(end_start, 3), beats=beats,
               adWords=spec.get('adWords'), locale=spec.get('locale', 'en-US'),
               endAccent=spec.get('endAccent'), comment=spec.get('comment'), footer=spec.get('footer', True))
    if spec.get('logo'):
        shutil.copy(spec['logo'], f'{tmp}/logo' + os.path.splitext(spec['logo'])[1]); cfg['logo'] = f'vs_{name}/logo' + os.path.splitext(spec['logo'])[1]
    json.dump(cfg, open(f'{tmp}/cfg.json', 'w'))
    shutil.copy(os.path.join(HERE, page), CACHE)
    if not all(os.path.isfile(os.path.join(CACHE, 'fonts', f)) for f in ('InterTight-latin.ttf', 'InstrumentSerif-Italic.ttf', 'BigShoulders-Bold.ttf', 'GeistMono-Regular.ttf')):
        shutil.copytree(os.path.join(HERE, 'fonts'), os.path.join(CACHE, 'fonts'), dirs_exist_ok=True)  # a cache made by other scenes may lack these
    if os.environ.get('VS_PREVIEW'):
        ts = [round((b['t0'] + b['t1']) / 2, 2) for b in beats] + [round(total - 0.5, 2)]
        js = ("const{chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});"
              "const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('CONSOLE',m.text())});"
              f"await p.goto('http://localhost:8765/{page}?cfg=vs_{name}/cfg.json');await p.waitForFunction(()=>window.ready===true,null,{{timeout:90000}});"
              f"for(const t of {json.dumps(ts)}){{const s=Date.now();await p.evaluate(t=>window.render(t),t);await p.screenshot({{path:'{tmp}/prev_'+t+'.jpg',quality:80,type:'jpeg'}});console.log(t,Date.now()-s,'ms')}}await b.close()}})()")
        open(f'{CACHE}/prev.js', 'w').write(js)
        srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8765'], cwd=CACHE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        import time; time.sleep(1)
        try: subprocess.run(['node', 'prev.js'], cwd=CACHE, check=False)
        finally: srv.terminate()
        print('preview', tmp); return
    # render frames on every core
    srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8765'], cwd=CACHE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        import time; time.sleep(1)
        frames = int(round(total * 30)); P = os.cpu_count() or 4; step = (frames + P - 1) // P
        procs = [subprocess.Popen(['node', 'render.js', f'{page}?cfg=vs_{name}/cfg.json', f'{total:.3f}', '1080', '1920',
                                   str(i * step), str(min(frames, (i + 1) * step)), f'{tmp}/frames'], cwd=CACHE) for i in range(P)]
        for p in procs: p.wait()
    finally:
        srv.terminate()
    subprocess.run([sys.executable, os.path.join(HERE, 'music3d.py'), spec.get('music', 'sp'), str(spec.get('seed', 7)),
                    f'{total:.2f}', str(spec.get('beat', 0.5)), f'{end_start:.2f}', f'{tmp}/m.wav'], check=True)
    # Owner, 12 December 2026: a Reel without a voice is a disaster. The voice is on unless VS_VOICE=0.
    if os.environ.get('VS_VOICE', '1') != '0':
        af = ("[1:a]aresample=44100,apad,asplit=2[v][key];"
              "[2:a]volume=0.5[m];[m][key]sidechaincompress=threshold=0.03:ratio=9:attack=20:release=400[md];"
              "[v][md]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.2:LRA=9[a]")
    else:
        af = "[2:a]aresample=44100,apad,loudnorm=I=-15:TP=-1.5:LRA=9[a]"
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-framerate', '30', '-i', f'{tmp}/frames/f%05d.jpg', '-i', f'{tmp}/v.wav', '-i', f'{tmp}/m.wav',
                    '-filter_complex', af, '-map', '0:v', '-map', '[a]', '-t', f'{total:.2f}',
                    '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-pix_fmt', 'yuv420p',
                    '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-movflags', '+faststart', out], check=True)
    print(json.dumps(dict(out=out, seconds=round(total, 1), beats=len(beats), sources=spec.get('sources', []))))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
