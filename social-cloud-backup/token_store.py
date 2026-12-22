"""Self-renewing Threads GMS and Pinterest tokens, with no new secret and no owner step (owner, 5 December 2026).

Why a store: the official docs say a Threads long-lived token refresh (grant_type=th_refresh_token) returns a
token valid 60 days, and our runs saw it return a NEW string while the saved one keeps its old expiry; Pinterest
(since 14 May 2025) issues only continuous refresh tokens, 60 days, rotated on every refresh. So a renewed value
must be kept, and repository secrets cannot be written by the workflow token.

How: the publisher calls renew() at the start of every run. The newest values live in tokens.enc.json in this
repository (public: Instagram fetches the media from it), encrypted and authenticated with a key derived from a secret that already exists and does
not rotate (PINTEREST_APP_SECRET_GMS, else YOUTUBE_CLIENT_SECRET_GMS). Encryption is stdlib only:
HMAC-SHA256 keystream (counter mode) + HMAC-SHA256 tag over nonce and ciphertext (encrypt-then-MAC).
The "Persist publication receipts" step commits the file with state.json.

- Threads: refreshed when the newest value is older than 7 days (never twice within 24 h).
- Pinterest: refreshed when the access token has under 10 days left or the refresh token under 40 days;
  the fresh access token is handed to the Pinterest publisher, which then makes no refresh call of its own.
- If the owner later puts a new token in the secret, the store notices (it records a hash of the secret value
  it started from) and follows the secret again.
Nothing secret is printed; failures leave the run going with the values that still work.
"""
from __future__ import annotations

import base64
import datetime as dt
import hashlib
import hmac
import json
import os
import secrets
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

KEY_SOURCES = ("PINTEREST_APP_SECRET_GMS", "YOUTUBE_CLIENT_SECRET_GMS")
THREADS_URL = "https://graph.threads.net/refresh_access_token"
DAY = 86400


def _h(*parts: bytes) -> str:
    return hashlib.sha256(b"\0".join(parts)).hexdigest()[:16]


def _keys(cfg: dict) -> list[tuple[str, bytes, bytes]]:
    out = []
    for name in KEY_SOURCES:
        v = str(cfg.get(name) or "").strip()
        if v:
            root = hashlib.sha256(b"gms-token-store-v1\0" + v.encode()).digest()
            out.append((name, hmac.new(root, b"enc", "sha256").digest(), hmac.new(root, b"mac", "sha256").digest()))
    return out


def _stream(key: bytes, nonce: bytes, n: int) -> bytes:
    out, i = b"", 0
    while len(out) < n:
        out += hmac.new(key, nonce + i.to_bytes(8, "big"), "sha256").digest()
        i += 1
    return out[:n]


def seal(data: dict, cfg: dict) -> dict:
    name, ek, mk = _keys(cfg)[0]
    nonce = secrets.token_bytes(16)
    plain = json.dumps(data, sort_keys=True).encode()
    ct = bytes(a ^ b for a, b in zip(plain, _stream(ek, nonce, len(plain))))
    tag = hmac.new(mk, nonce + ct, "sha256").digest()
    b64 = lambda x: base64.b64encode(x).decode()
    return {"v": 1, "key": name, "nonce": b64(nonce), "data": b64(ct), "tag": b64(tag)}


def unseal(box: dict, cfg: dict) -> dict | None:
    for name, ek, mk in _keys(cfg):
        if box.get("key") != name:
            continue
        nonce, ct, tag = (base64.b64decode(box[k]) for k in ("nonce", "data", "tag"))
        if not hmac.compare_digest(hmac.new(mk, nonce + ct, "sha256").digest(), tag):
            return None
        return json.loads(bytes(a ^ b for a, b in zip(ct, _stream(ek, nonce, len(ct)))))
    return None


def _get(url: str) -> dict:
    with urllib.request.urlopen(url, timeout=60) as r:
        return json.loads(r.read().decode())


def _pin_call(form: dict) -> dict:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent / "publishers" / "gms"))
    import pinterest_oauth
    try:
        return pinterest_oauth.token_call(form)
    except SystemExit as e:  # token_call exits with the HTTP reason
        raise RuntimeError(str(e)[:160])


def _mask(v: str) -> None:
    if v and os.environ.get("GITHUB_ACTIONS"):
        print("::add-mask::" + v, flush=True)


def renew(cfg: dict, path: Path, now: float | None = None, get=_get, pin_call=_pin_call) -> list[str]:
    """Update cfg in place with the newest working tokens; rewrite the store when something changed."""
    now = now if now is not None else dt.datetime.now(dt.timezone.utc).timestamp()
    log: list[str] = []
    if not _keys(cfg):
        return ["token store: no key source in the secrets; tokens used as saved"]
    store, changed = {}, False
    if path.exists():
        try:
            store = unseal(json.loads(path.read_text()), cfg) or {}
            if not store:
                log.append("token store: unreadable with the current key; starting again from the secrets")
        except Exception as e:
            log.append(f"token store: unreadable ({type(e).__name__}); starting again from the secrets")
    for v in store.values():
        if isinstance(v, dict):
            for k in ("token", "access", "refresh"):
                _mask(str(v.get(k) or ""))
    when = lambda s: dt.datetime.fromtimestamp(s, dt.timezone.utc).date().isoformat()

    # ---- Threads GMS
    secret = str(cfg.get("THREADS_TOKEN_GMS") or "").strip()
    if secret:
        t = store.get("threads") or {}
        if t.get("base") != _h(secret.encode()):
            t = {"base": _h(secret.encode()), "token": secret, "at": 0, "exp": 0}
            changed = True
        if now - t.get("at", 0) >= 7 * DAY and now - t.get("issued", 0) >= DAY:
            try:
                out = get(THREADS_URL + "?" + urllib.parse.urlencode({"grant_type": "th_refresh_token", "access_token": t["token"]}))
                new = str(out.get("access_token") or "").strip()
                if not new:
                    raise RuntimeError("no token in the answer")
                _mask(new)
                t.update(token=new, at=now, issued=now, exp=now + int(out.get("expires_in") or 0))
                changed = True
                log.append(f"Threads GMS: token renewed, valid until about {when(t['exp'])}")
            except (urllib.error.URLError, RuntimeError, ValueError) as e:
                code = getattr(e, "code", "")
                log.append(f"Threads GMS: renewal failed ({type(e).__name__} {code}); the saved token is used")
        cfg["THREADS_TOKEN_GMS"] = t["token"]
        store["threads"] = t

    # ---- Pinterest GMS
    secret = str(cfg.get("PINTEREST_REFRESH_TOKEN_GMS") or "").strip()
    if secret and cfg.get("PINTEREST_APP_SECRET_GMS"):
        # the workflow sets these names to "" when the separate secrets are absent: fill them from the JSON secret
        for k in ("PINTEREST_APP_SECRET_GMS", "PINTEREST_APP_ID_GMS"):
            if cfg.get(k) and not os.environ.get(k, "").strip():
                os.environ[k] = str(cfg[k])
        p = store.get("pinterest") or {}
        if p.get("base") != _h(secret.encode()):
            p = {"base": _h(secret.encode()), "refresh": secret, "access": "", "access_exp": 0, "refresh_exp": 0}
            changed = True
        if p.get("access_exp", 0) - now < 10 * DAY or (p.get("refresh_exp") and p["refresh_exp"] - now < 40 * DAY):
            try:
                out = pin_call({"grant_type": "refresh_token", "refresh_token": p["refresh"]})
                access = str(out.get("access_token") or "").strip()
                if not access:
                    raise RuntimeError("no access token in the answer")
                _mask(access)
                p.update(access=access, access_exp=now + int(out.get("expires_in") or 0))
                if out.get("refresh_token"):
                    _mask(str(out["refresh_token"]))
                    p["refresh"] = str(out["refresh_token"])
                    p["refresh_exp"] = now + int(out.get("refresh_token_expires_in") or 60 * DAY)
                changed = True
                log.append(f"Pinterest GMS: tokens renewed; access until about {when(p['access_exp'])}"
                           + (f", refresh until about {when(p['refresh_exp'])}" if p.get("refresh_exp") else ""))
            except (urllib.error.URLError, RuntimeError, ValueError) as e:
                log.append(f"Pinterest GMS: renewal failed ({type(e).__name__}: {str(e)[:60]}); the saved tokens are used")
        if p.get("access") and p.get("access_exp", 0) > now:
            cfg["PINTEREST_TOKEN_GMS"] = p["access"]
            cfg.pop("PINTEREST_REFRESH_TOKEN_GMS", None)   # the publisher must not rotate it behind the store
            os.environ.pop("PINTEREST_REFRESH_TOKEN_GMS", None)
        else:
            cfg["PINTEREST_REFRESH_TOKEN_GMS"] = p["refresh"]
        store["pinterest"] = p

    if changed:
        path.write_text(json.dumps(seal(store, cfg), indent=1) + "\n")
        log.append("token store: saved (encrypted)")
    return log
