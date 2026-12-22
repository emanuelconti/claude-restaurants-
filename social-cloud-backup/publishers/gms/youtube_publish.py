#!/usr/bin/env python3
"""YouTube Shorts for Good Message Studio: the day's reel uploaded as a Short. OFF by default.

    python3 youtube_publish.py --date 2026-11-02              # dry run (the default): checks, uploads nothing
    python3 youtube_publish.py --date 2026-11-02 --publish    # only when GMS_YOUTUBE_ENABLED=1

Needs, in the environment (names only; values never printed):
- YOUTUBE_CLIENT_ID_GMS, YOUTUBE_CLIENT_SECRET_GMS: an OAuth client of a Google Cloud
  project with the YouTube Data API v3 enabled;
- YOUTUBE_REFRESH_TOKEN_GMS: a refresh token for the Good Message Studio channel with
  the scopes youtube.upload and youtube.readonly (one consent by the owner);
- GMS_YOUTUBE_ENABLED=1: set by the owner once the channel and rights are confirmed;
- GMS_YOUTUBE_PRIVACY (optional): "private" by default. Google keeps videos uploaded by
  an unverified project private anyway; set "public" only after the project passes
  Google's API audit.

Rules from channel_guard.py: 6 uploads a day at most, 60 minutes since the last upload,
20 minutes since the last Instagram/Facebook post, stop on any pushback word.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import carousels as C  # noqa: E402
import mp4info as M4  # noqa: E402
import channel_guard as G  # noqa: E402


def open_text(path: str) -> str:
    with open(path, encoding="utf-8") as fh:
        return fh.read()

API = "https://www.googleapis.com/youtube/v3"
UPLOAD = "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status"
NEEDED = ("YOUTUBE_CLIENT_ID_GMS", "YOUTUBE_CLIENT_SECRET_GMS", "YOUTUBE_REFRESH_TOKEN_GMS")


def probe(path: str) -> tuple:
    if not shutil.which("ffprobe"):   # publish runners may not install ffmpeg: read the MP4 boxes instead
        i = M4.info(path)
        return i["width"], i["height"], i["seconds"]
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                          "-show_entries", "format=duration", "-of", "json", path], capture_output=True, text=True, check=True)
    info = json.loads(out.stdout)
    s = info["streams"][0]
    return int(s["width"]), int(s["height"]), float(info["format"]["duration"])


def access_token() -> str:
    form = {"client_id": os.environ["YOUTUBE_CLIENT_ID_GMS"].strip(), "client_secret": os.environ["YOUTUBE_CLIENT_SECRET_GMS"].strip(),
            "refresh_token": os.environ["YOUTUBE_REFRESH_TOKEN_GMS"].strip(), "grant_type": "refresh_token"}
    tok = G.http("POST", "https://oauth2.googleapis.com/token", form=form).get("access_token")
    if not tok:
        raise RuntimeError("Google did not return an access token (refresh token revoked or expired?)")
    return tok


def recent_stamps(token: str) -> tuple:
    ch = G.http("GET", f"{API}/channels?part=snippet,contentDetails&mine=true", token).get("items", [])
    if not ch:
        raise RuntimeError("no YouTube channel on this account")
    uploads = ch[0]["contentDetails"]["relatedPlaylists"]["uploads"]
    items = G.http("GET", f"{API}/playlistItems?part=contentDetails&maxResults=10&playlistId={uploads}", token).get("items", [])
    stamps = [dt.datetime.fromisoformat(i["contentDetails"]["videoPublishedAt"].replace("Z", "+00:00"))
              for i in items if i.get("contentDetails", {}).get("videoPublishedAt")]
    return ch[0]["snippet"].get("title", "?"), stamps


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--date", required=True)
    ap.add_argument("--out", default=os.path.join(HERE, "out"))
    ap.add_argument("--publish", action="store_true", help="really upload (needs GMS_YOUTUBE_ENABLED=1)")
    ap.add_argument("--carousel-slot", type=int, help="upload this rendered carousel as a Short slideshow instead of the reel")
    ap.add_argument("--reel-dir", default="reel", help="the reviewed reel folder of the day (reel, reel-7, ...)")
    args = ap.parse_args()

    if args.carousel_slot:  # owner, 2 Nov 2026: every Good Message Studio post also on YouTube
        import tiktok_publish as TT
        folder = os.path.join(args.out, args.date, f"carousel-{args.carousel_slot}")
        meta = json.loads(open_text(os.path.join(folder, "carousel.json")))
        meta["video"] = "tiktok.mp4"
        if not os.path.exists(os.path.join(folder, meta["video"])):
            raise RuntimeError("Approved prebuilt Short is missing: nothing uploaded")
    else:
        if os.path.basename(args.reel_dir) != args.reel_dir:
            sys.exit("invalid reel folder: nothing uploaded")
        folder = os.path.join(args.out, args.date, args.reel_dir)
        meta = json.loads(open_text(os.path.join(folder, "reel.json")))
    video = os.path.join(folder, meta["video"])
    w, h, seconds = probe(video)
    if h <= w or seconds > 60:
        sys.exit(f"not a Short: {w}x{h}, {seconds:.1f} s (needs vertical and at most 60 s): nothing uploaded")
    # Every new GMS Short must have the approved audible soundtrack.
    if shutil.which("ffprobe") and shutil.which("ffmpeg"):
        audio = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0",
                                "-show_entries", "stream=codec_type", "-of", "csv=p=0", video],
                               capture_output=True, text=True, check=True).stdout.strip()
        if audio != "audio":
            sys.exit("Approved Short has no audio track: nothing uploaded")
        level = subprocess.run(["ffmpeg", "-hide_banner", "-i", video, "-vn", "-af", "volumedetect",
                                "-f", "null", "-"], capture_output=True, text=True, check=True).stderr
        if "mean_volume: -inf" in level or "mean_volume:" not in level:
            sys.exit("Approved Short soundtrack is silent or unreadable: nothing uploaded")
    else:   # no ffmpeg on this runner: the track must exist; its loudness was decoded and measured at approval
        if not M4.info(video)["audio"]:
            sys.exit("Approved Short has no audio track: nothing uploaded")
    # The owner (2 November 2026): every Short must point to the shop, so the site is in the
    # title (the only text shown under a Short) and on the first line of the description.
    title = (meta["title"][:62] + " | goodmessagestudio.com #Shorts")[:100]
    parts = [p.strip() for p in meta["caption"].split("\n\n") if p.strip()]
    description = "\n\n".join(["Shop now: goodmessagestudio.com (tap the link on our channel page, @goodmessage_studio)"] + [p for p in parts[1:] if C.CAPTION_SHARE not in p])[:4900]
    privacy = os.environ.get("GMS_YOUTUBE_PRIVACY", "public").strip() or "public"  # owner, 2 Nov 2026: always public
    print(f"plan: 1 Short, {w}x{h}, {seconds:.1f} s, title {title!r}, privacy {privacy}")

    gaps = G.missing(*NEEDED)
    if gaps:
        print("YouTube not connected: missing " + ", ".join(gaps) + ". Dry run only, nothing uploaded.")
        return
    try:
        token = access_token()
        channel, stamps = recent_stamps(token)
        print(f"channel ok: {channel}, {len(stamps)} recent uploads read")
        if not args.publish:
            print("dry run: nothing uploaded (pass --publish, with GMS_YOUTUBE_ENABLED=1)")
            return
        if not G.enabled("youtube"):
            print("YouTube is OFF (GMS_YOUTUBE_ENABLED is not 1): nothing uploaded")
            return
        G.check_limits(stamps, "YouTube")
        G.check_cross_channel()
        size = os.path.getsize(video)
        init = G.http("POST", UPLOAD, token, body={
            "snippet": {"title": title, "description": description, "categoryId": "26",
                        "tags": ["goodmessagestudio", "singapore", "australia", "newzealand", "hongkong", "malaysia", "kindness", "hoodie", "giftideas"]},
            "status": {"privacyStatus": privacy, "selfDeclaredMadeForKids": False,
                       # Owner, 22 December 2026: disclose AI where platforms ask. A synthetic voice or any generated
                       # footage is declared as altered/synthetic media (YouTube: the label does not lower reach).
                       "containsSyntheticMedia": bool(meta.get("voiced") or meta.get("ai_generated"))}},
            headers={"X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)})
        location = init.get("_headers", {}).get("Location") or init.get("_headers", {}).get("location")
        if not location:
            raise RuntimeError("YouTube did not return an upload address")
        with open(video, "rb") as fh:
            done = G.http("PUT", location, token, data=fh.read(), headers={"Content-Type": "video/mp4"}, timeout=600)
        status = G.http("GET", API + "/videos?part=status&id=" + done["id"], token).get("items", [])
        if not status or status[0]["status"].get("privacyStatus") != "public":
            raise RuntimeError("Upload accepted but public visibility was not confirmed. Stop for review; do not upload again.")
        print(f"published ({privacy}): https://www.youtube.com/shorts/{done.get('id')}")
    except G.Stop as stop:
        sys.exit(str(stop))
    except RuntimeError as error:
        sys.exit(f"YouTube: {error}")


if __name__ == "__main__":
    main()
