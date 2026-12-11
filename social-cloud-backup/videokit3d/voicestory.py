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


def main(spec_path, out):
    spec = json.load(open(spec_path))
    k = kokoro()
    lead = 0.35
    audio = [np.zeros(int(SR * lead), dtype=np.float32)]
    t = lead
    beats = []
    for b in spec['beats']:
        a, sr = k.create(b['say'], voice=spec.get('voice', 'am_michael'), speed=spec.get('speed', 1.0), lang=spec.get('lang', 'en-us'))
        # trim leading/trailing silence so captions sit on the words
        nz = np.where(np.abs(a) > 0.01)[0]
        a = a[max(0, nz[0] - 600): nz[-1] + 1200] if len(nz) else a
        d = len(a) / SR
        caps = b.get('caps') or [b['say']]
        w = [max(3, len(c)) for c in caps]
        tot = sum(w); c0 = t; cl = []
        for c, wi in zip(caps, w):
            c1 = c0 + d * wi / tot
            cl.append(dict(text=c, t0=round(c0, 3), t1=round(c1 + 0.12, 3), accent=c in b.get('accent', [])))
            c0 = c1
        beat = dict(kind=b['kind'], t0=round(t - (0.0 if not beats else GAP / 2), 3), caps=cl)
        for key in ('big', 'bigAt', 'count'):
            if key in b: beat[key] = b[key]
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
    sf.write(f'{tmp}/v.wav', v / max(1e-6, np.abs(v).max()) * 0.92, SR)
    cfg = dict(accent=spec.get('accent', '#3a2be0'), accent2=spec.get('accent2', '#8b80ff'), seed=spec.get('seed', 7),
               endLine=spec.get('endLine', ''), endChip=spec.get('endChip', ''), endStart=round(end_start, 3), beats=beats,
               adWords=spec.get('adWords'), locale=spec.get('locale', 'en-US'))
    if spec.get('logo'):
        shutil.copy(spec['logo'], f'{tmp}/logo' + os.path.splitext(spec['logo'])[1]); cfg['logo'] = f'vs_{name}/logo' + os.path.splitext(spec['logo'])[1]
    json.dump(cfg, open(f'{tmp}/cfg.json', 'w'))
    shutil.copy(os.path.join(HERE, 'voicestory3d.html'), CACHE)
    if not os.path.isfile(os.path.join(CACHE, 'fonts', 'InterTight-latin.ttf')):  # a cache made by other scenes may lack these
        shutil.copytree(os.path.join(HERE, 'fonts'), os.path.join(CACHE, 'fonts'), dirs_exist_ok=True)
    if os.environ.get('VS_PREVIEW'):
        ts = [round((b['t0'] + b['t1']) / 2, 2) for b in beats] + [round(total - 0.5, 2)]
        js = ("const{chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});"
              "const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('CONSOLE',m.text())});"
              f"await p.goto('http://localhost:8765/voicestory3d.html?cfg=vs_{name}/cfg.json');await p.waitForFunction(()=>window.ready===true,null,{{timeout:90000}});"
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
        procs = [subprocess.Popen(['node', 'render.js', f'voicestory3d.html?cfg=vs_{name}/cfg.json', f'{total:.3f}', '1080', '1920',
                                   str(i * step), str(min(frames, (i + 1) * step)), f'{tmp}/frames'], cwd=CACHE) for i in range(P)]
        for p in procs: p.wait()
    finally:
        srv.terminate()
    subprocess.run([sys.executable, os.path.join(HERE, 'music3d.py'), spec.get('music', 'sp'), str(spec.get('seed', 7)),
                    f'{total:.2f}', str(spec.get('beat', 0.5)), f'{end_start:.2f}', f'{tmp}/m.wav'], check=True)
    # Owner, 11 December 2026 (evening): the synthetic voice sounds like a robot. By default the Reel carries
    # only the on-screen text and the music; the voice still paces the beats. VS_VOICE=1 brings it back.
    if os.environ.get('VS_VOICE') == '1':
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
