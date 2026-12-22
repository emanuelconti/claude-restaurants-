"""Followers and per-post insights of our own Instagram accounts, read-only (owner, 22 December 2026).

Every snapshot (every 4 hours) used to say "0 likes" and nothing else for Good Message Studio and Sowld. This asks for
the numbers that show whether Instagram distributes a post at all: followers of the account, views, reach, saves and
shares of the last posts. A token without the insights permission is asked once per snapshot, then left alone, and the
missing numbers stay null (never zero).
"""
from __future__ import annotations

METRICS = "views,reach,saved,shares"
RECENT = 25


def followers(call, user: str, token: str) -> dict:
    try:
        out = call("GET", str(user), token, {"fields": "followers_count,media_count"})
    except Exception as error:
        return {"followers": None, "media_count": None, "followers_error": type(error).__name__}
    return {"followers": out.get("followers_count"), "media_count": out.get("media_count")}


def insights(call, posts: list, token: str, metrics: str = METRICS, recent: int = RECENT) -> tuple:
    """({media id: {views, reach, saves, shares}}, error or None): stops at the first refusal."""
    out = {}
    for p in posts[:recent]:
        try:
            data = call("GET", f"{p['id']}/insights", token, {"metric": metrics}).get("data", [])
        except Exception as error:
            return out, str(error).replace(token, "[redacted]")[:300]
        row = {}
        for item in data:
            value = (item.get("values") or [{}])[0].get("value", (item.get("total_value") or {}).get("value"))
            if isinstance(value, (int, float)) and not isinstance(value, bool):
                row["saves" if item.get("name") == "saved" else item.get("name")] = value
        out[p["id"]] = row
    return out, None
