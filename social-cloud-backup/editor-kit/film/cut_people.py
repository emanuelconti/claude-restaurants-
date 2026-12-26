#!/usr/bin/env python3
"""cut_people.py: a new product photo becomes a person for clones.py (videokit3d/people/). Rarely needed: 28 are ready.

    python3 cut_people.py models                              downloads the two models once (1.2 GB) into $MODELS (/tmp/models)
    python3 cut_people.py PHOTO KEY product=... message=... handle=... colour=... print=x0,y0,x1,y1 cut=bottom,right level=0

print: the box of the printed words, in shares of the photo (0 to 1). cut: the sides where the photo ends on the person's body.
level: the degrees that make a crooked print straight. Only photos cleared for Good Message Studio (videokit3d/gms_cards.json):
the whole message readable, no car, no excluded product.

What it does, on this machine and free: BiRefNet portrait (MIT) cuts the person out, the colour of the old place is taken off the
edge, LaMa (Apache 2.0) fills the place without the person. One photo at a time: the first model needs 6 GB of memory.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent
PEOPLE = Path(os.environ.get('PEOPLE', HERE.parents[1] / 'videokit3d' / 'people'))
MODELS = Path(os.environ.get('MODELS', '/tmp/models'))
FROM = {'person.onnx': 'https://github.com/danielgatis/rembg/releases/download/v0.0.0/BiRefNet-portrait-epoch_150.onnx',
        'place.onnx': 'https://huggingface.co/Carve/LaMa-ONNX/resolve/main/lama_fp32.onnx'}


def model(name):
    import onnxruntime as ort
    o = ort.SessionOptions()
    o.enable_cpu_mem_arena = o.enable_mem_pattern = False
    return ort.InferenceSession(str(MODELS / name), o, providers=['CPUExecutionProvider'])


def matte(im):
    """How much of every pixel is the person, 0 to 255."""
    s = model('person.onnx')
    x = np.asarray(im.resize((1024, 1024), Image.LANCZOS), np.float32) / 255
    x = ((x - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]).transpose(2, 0, 1)[None].astype(np.float32)
    y = s.run(None, {s.get_inputs()[0].name: x})[-1].squeeze()
    if y.min() < 0 or y.max() > 1:
        y = 1 / (1 + np.exp(-y))
    return Image.fromarray((np.clip(y, 0, 1) * 255).astype(np.uint8)).resize(im.size, Image.LANCZOS)


def spread(v, r):
    """Mean over a square of side 2r+1."""
    for axis in (0, 1):
        c = np.cumsum(np.pad(v, [(r + 1, r) if k == axis else (0, 0) for k in (0, 1)], mode='edge').astype(np.float64), axis=axis)
        n = v.shape[axis]
        v = ((c[2 * r + 1:] - c[:n]) if axis == 0 else (c[:, 2 * r + 1:] - c[:, :n])) / (2 * r + 1)
    return v.astype(np.float32)


def clean_edge(im, al):
    """The half-seen pixels of the edge still carry the old place: they take the colour of the person next to them."""
    a = np.asarray(al, np.float32) / 255
    inside = np.where(a > 0.97, 1.0, 0.0).astype(np.float32)
    rgb = np.asarray(im, np.float32)
    r = max(3, im.width // 260)
    w = spread(inside, r)
    near = np.stack([spread(rgb[..., c] * inside, r) for c in range(3)], -1) / np.maximum(w, 1e-3)[..., None]
    edge = ((a <= 0.97) & (w > 0.02))[..., None]
    out = np.where(edge, near, rgb)
    a = np.clip((a - 0.06) / 0.88, 0, 1)
    return Image.merge('RGBA', [*Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).split(), Image.fromarray((a * 255).astype(np.uint8))])


def empty_place(im, al):
    """The photo without the person."""
    s = model('place.onnx')
    m = al.point(lambda v: 255 if v > 8 else 0).resize((512, 512)).filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.MaxFilter(5))
    x = np.asarray(im.resize((512, 512), Image.LANCZOS), np.float32).transpose(2, 0, 1)[None] / 255
    hole = (np.asarray(m, np.float32)[None, None] > 127).astype(np.float32)
    y = s.run(None, dict(zip([i.name for i in s.get_inputs()], (x, hole))))[0][0].transpose(1, 2, 0)
    fill = Image.fromarray(np.clip(y * (255 if y.max() <= 1.5 else 1), 0, 255).astype(np.uint8)).resize(im.size, Image.LANCZOS)
    out = im.copy()
    out.paste(fill, (0, 0), m.resize(im.size, Image.BILINEAR).filter(ImageFilter.GaussianBlur(max(3, im.width // 220))))
    return out


def add(photo, key, card, al=None):
    im = Image.open(photo).convert('RGB')
    al = al or matte(im)
    PEOPLE.mkdir(parents=True, exist_ok=True)
    clean_edge(im, al).save(PEOPLE / f'{key}.webp', quality=88, method=6)
    empty_place(im, al).save(PEOPLE / f'{key}-place.webp', quality=80, method=6)
    file = PEOPLE / 'people.json'
    who = json.loads(file.read_text(encoding='utf-8')) if file.exists() else {}
    x0, _, x1, _ = card['print']
    who[key] = dict(card, size=list(im.size), px=round((x1 - x0) * im.width))
    file.write_text(json.dumps(who, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print(key, im.size, 'print', who[key]['px'], 'px')


if __name__ == '__main__':
    if sys.argv[1:] == ['models']:
        MODELS.mkdir(parents=True, exist_ok=True)
        for name, url in FROM.items():
            if not (MODELS / name).exists():
                subprocess.run(['curl', '-sSL', '--fail', '-o', str(MODELS / name), url], check=True)
    elif len(sys.argv) > 3:
        c = dict(a.split('=', 1) for a in sys.argv[3:])
        add(sys.argv[1], sys.argv[2], dict(product=c['product'], message=c['message'], handle=c['handle'], colour=c['colour'],
                                           print=[float(v) for v in c['print'].split(',')], cut=[v for v in c.get('cut', '').split(',') if v],
                                           level=float(c.get('level', 0))))
    else:
        sys.exit(__doc__)
