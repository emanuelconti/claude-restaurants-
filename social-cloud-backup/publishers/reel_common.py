"""Shared Instagram Reel publication for every brand (owner, 5 November 2026).

Used by publishers/<brand>/reel_publish.py with that brand's own ig_publish
module (token, account identity, API host), its own market timezone and cap.
It publishes only the reviewed, hash-verified MP4 served from the immutable
commit URL the controller passes in REEL_PUBLIC_VIDEO_URL, with the reviewed
cover frame from REEL_PUBLIC_COVER_URL. Same rules as the carousel publishers:
exact-caption dedupe against the account, the brand's local daily cap, and any
Meta answer that says blocked, limit, spam, restricted or temporarily stops.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import sys
import urllib.request
from zoneinfo import ZoneInfo


def check_url(url: str, magic) -> None:
    """The public asset must be served directly (no redirect) and be the expected file type."""
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k):
            return None
    opener = urllib.request.build_opener(NoRedirect)
    with opener.open(urllib.request.Request(url, headers={"Range": "bytes=0-63"}), timeout=60) as response:
        if response.status not in (200, 206):
            raise RuntimeError(f"public asset answered {response.status}")
        header = response.read(64)
    if not magic(header):
        raise RuntimeError("public asset is not the expected file type")


def made_with_ai(meta: dict) -> bool:
    """A synthetic voice or generated footage: Meta asks us to declare it (owner, 22 December 2026).

    Realistic AI audio or video that is not declared is left out of the recommendations, so the label protects the
    reach. Real photos, graphics, type and code music need no label, and neither do voices recorded from real people
    ("voice_source": "recording", for example mission control during a landing): calling those AI would be false."""
    synthetic = meta.get("voiced") is True and meta.get("voice_source") != "recording"
    return synthetic or meta.get("ai_generated") is True


def trial_refused(message: str) -> bool:
    """A Reel with "trial": true is shown first to people who do not follow the account; Instagram shares it with the
    followers by itself when it does well (Meta, IG User Media reference, trial_params, read on 27 December 2026). It is
    meant for an account whose followers do not react: its first viewers decide how far a Reel goes. Only an answer about
    the parameter itself is tried again without it: a block, a limit or a spam warning always stops the run."""
    text = message.lower()
    stop = any(word in text for word in ("block", "limit", "spam", "restrict", "temporar"))
    return not stop and ("trial" in text or "graduation" in text or "invalid parameter" in text)


REFUSED = "strangers refused, nothing sent:"  # policy.STRANGERS_REFUSED: the controller closes that lane for a day


def strangers_refused(message: str) -> bool:
    """The answer is about trial Reels only (owner, 29 December 2026: up to 30 a day, the old jokes only for strangers).

    Meta keeps a ceiling of trial Reels of its own and does not publish it: "limit" next to "trial" closes the lane for
    strangers and nothing else. A block, a spam warning or a restriction is about the account and always stops the channel."""
    text = message.lower()
    account = any(word in text for word in ("block", "spam", "restrict", "temporar"))
    return not account and ("trial" in text or "graduation" in text)


def publish(IG, user: str, username: str, token: str, folder: str, timezone: str, daily_cap: int) -> None:
    meta = json.load(open(os.path.join(folder, "reel.json"), encoding="utf-8"))
    only_strangers = meta.get("strangers_only") is True
    if only_strangers and meta.get("trial") is not True:
        sys.exit("strangers_only without trial: nothing published")
    video_url = os.environ.get("REEL_PUBLIC_VIDEO_URL", "")
    cover_url = os.environ.get("REEL_PUBLIC_COVER_URL", "")
    if not video_url.startswith("https://raw.githubusercontent.com/emanuelconti/claude-restaurants-/"):
        sys.exit("immutable reviewed reel URL missing: nothing published")
    print(f"account: @{username}")
    recent = IG.call("GET", f"{user}/media", token, {"fields": "caption,permalink,timestamp", "limit": 50}).get("data", [])
    first = meta["caption"].split("\n", 1)[0].strip()
    done = next((m for m in recent if (m.get("caption") or "").strip().startswith(first)), None)
    if done:
        print(f"already published: {done.get('permalink')}")
        return
    local = ZoneInfo(timezone)
    now = dt.datetime.now(dt.timezone.utc)
    stamps = [dt.datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z") for m in recent if m.get("timestamp")]
    today = sum(1 for t in stamps if t.astimezone(local).date() == now.astimezone(local).date())
    if today >= daily_cap:
        print(f"daily cap: the account already has {today} posts today, nothing published")
        return
    check_url(video_url, lambda h: h[4:8] == b"ftyp")
    params = {"media_type": "REELS", "video_url": video_url, "caption": meta["caption"], "share_to_feed": "true"}
    if made_with_ai(meta):
        params["is_ai_generated"] = "true"  # Instagram shows "AI info"
    if cover_url:
        check_url(cover_url, lambda h: h[:3] == b"\xff\xd8\xff")
        params["cover_url"] = cover_url
    if meta.get("trial") is True:
        params["trial_params"] = json.dumps({"graduation_strategy": "SS_PERFORMANCE"})
    try:
        try:
            item = IG.call("POST", f"{user}/media", token, params)
        except IG.ApiError as error:
            if only_strangers and trial_refused(str(error)):  # also "invalid parameter": here nothing was published yet
                print(f"{REFUSED} {str(error)[:300]}")
                return
            if only_strangers or "trial_params" not in params or not trial_refused(str(error)):
                raise
            params.pop("trial_params")  # nothing was published: the same Reel goes out for everybody
            print("trial not available on this account: sent as an ordinary Reel")
            item = IG.call("POST", f"{user}/media", token, params)
        IG.wait_ready(item["id"], token, 900)
        media = IG.call("POST", f"{user}/media_publish", token, {"creation_id": item["id"]})
    except IG.ApiError as error:
        if not only_strangers or not strangers_refused(str(error)):
            raise
        print(f"{REFUSED} {str(error)[:300]}")  # never on the profile instead: that is the point of this lane
        return
    info = IG.call("GET", media["id"], token, {"fields": "permalink,media_type,media_product_type"})
    with open(os.path.join(folder, "published.json"), "w") as fh:
        json.dump({"media_id": media["id"], "permalink": info.get("permalink"), "media_product_type": info.get("media_product_type")}, fh, indent=1)
    print(f"published: {info.get('permalink')}")
