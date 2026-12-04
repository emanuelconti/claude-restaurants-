"""Width, height, duration and audio presence of an MP4, read from its boxes in pure Python.

Used by the publishers when ffprobe is not on the runner (4 December 2026: publish runs stopped installing ffmpeg
and every GMS Reel on YouTube and Facebook was held). The reviewed files were already decoded and measured
(loudness included) by reelkit/approve.py and are bound to the queue by SHA-256."""
from __future__ import annotations

import struct

CONTAINERS = {b"moov", b"trak", b"mdia", b"minf", b"stbl", b"edts", b"udta"}


def _boxes(data: bytes, start: int, end: int):
    i = start
    while i + 8 <= end:
        size, kind = struct.unpack(">I4s", data[i:i + 8])
        head = 8
        if size == 1:
            size = struct.unpack(">Q", data[i + 8:i + 16])[0]; head = 16
        elif size == 0:
            size = end - i
        if size < head:
            break
        yield kind, i + head, i + size
        i += size


def info(path: str) -> dict:
    with open(path, "rb") as f:
        data = f.read()
    out = dict(width=0, height=0, seconds=0.0, audio=False, video=False)
    moov = next(((s, e) for k, s, e in _boxes(data, 0, len(data)) if k == b"moov"), None)
    if not moov:
        raise ValueError("no moov box: not an MP4")
    for kind, s, e in _boxes(data, *moov):
        if kind == b"mvhd":
            v = data[s]
            if v == 1:
                scale, dur = struct.unpack(">IQ", data[s + 20:s + 32])
            else:
                scale, dur = struct.unpack(">II", data[s + 12:s + 20])
            out["seconds"] = dur / scale if scale else 0.0
        elif kind == b"trak":
            handler, w, h = None, 0, 0
            for k2, s2, e2 in _boxes(data, s, e):
                if k2 == b"tkhd":
                    w, h = (x >> 16 for x in struct.unpack(">II", data[e2 - 8:e2]))
                elif k2 == b"mdia":
                    for k3, s3, e3 in _boxes(data, s2, e2):
                        if k3 == b"hdlr":
                            handler = data[s3 + 8:s3 + 12]
            if handler == b"vide":
                out.update(video=True, width=w, height=h)
            elif handler == b"soun":
                out["audio"] = True
    return out
