#!/usr/bin/env python3
"""Weekly token renewal (owner, 4 December 2026: "il rinnovo automatico, senza il mio intervento").

Run by .github/workflows/social-token-renewal.yml on the default branch, every week and on demand.

- Threads GMS long-lived token (THREADS_TOKEN_GMS inside the SOCIAL_BACKUP_ENV JSON secret): refreshed with
  grant_type=th_refresh_token, which moves its expiry about 60 days forward. If the API returns a different
  string, the SOCIAL_BACKUP_ENV secret is rewritten with it (every other key unchanged).
- Pinterest GMS (PINTEREST_REFRESH_TOKEN_GMS secret, or the same key in SOCIAL_BACKUP_ENV): a refresh_token
  grant; when Pinterest hands back a new refresh token (continuous refresh), it is saved over the old one.
  A PINTEREST_TOKEN_GMS access token in SOCIAL_BACKUP_ENV is replaced by the fresh one too.

Secrets are written with `gh secret set` (value on stdin, never on the command line) using GH_TOKEN, which
must be allowed to write repository secrets (the default workflow token is not). Nothing secret is printed:
every new value is masked first, and only names and expiry dates appear in the log.
Exit 1 when a token could not be renewed or a needed write could not be made, so the run turns red.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

THREADS_URL = "https://graph.threads.net/refresh_access_token"


def mask(value: str) -> None:
    if value and os.environ.get("GITHUB_ACTIONS"):
        print("::add-mask::" + value, flush=True)


def http_json(url: str) -> dict:
    with urllib.request.urlopen(url, timeout=60) as r:
        return json.loads(r.read().decode())


def until(seconds) -> str:
    try:
        return (dt.date.today() + dt.timedelta(seconds=int(seconds))).isoformat()
    except (TypeError, ValueError):
        return "unknown"


def renew_threads(cfg: dict, log: list, errors: list, get=http_json) -> bool:
    """True when cfg changed (a new token string to save)."""
    token = str(cfg.get("THREADS_TOKEN_GMS", "")).strip()
    if not token:
        log.append("THREADS_TOKEN_GMS: not in SOCIAL_BACKUP_ENV, nothing to renew")
        return False
    try:
        out = get(THREADS_URL + "?" + urllib.parse.urlencode({"grant_type": "th_refresh_token", "access_token": token}))
    except urllib.error.HTTPError as e:
        errors.append(f"THREADS_TOKEN_GMS: refresh refused (HTTP {e.code}); a new login is needed")
        return False
    except Exception as e:  # network
        errors.append(f"THREADS_TOKEN_GMS: refresh failed ({type(e).__name__})")
        return False
    new = str(out.get("access_token") or "").strip()
    if not new:
        errors.append("THREADS_TOKEN_GMS: refresh answered without a token")
        return False
    mask(new)
    log.append(f"THREADS_TOKEN_GMS: renewed, valid until about {until(out.get('expires_in'))}"
               + ("" if new != token else " (same value, extended in place: nothing to save)"))
    if new != token:
        cfg["THREADS_TOKEN_GMS"] = new
        return True
    return False


def renew_pinterest(cfg: dict, log: list, errors: list, call=None) -> tuple[bool, str | None]:
    """(cfg changed, new refresh token to save as its own secret or None)."""
    refresh = (os.environ.get("PINTEREST_REFRESH_TOKEN_GMS") or str(cfg.get("PINTEREST_REFRESH_TOKEN_GMS", ""))).strip()
    for k in ("PINTEREST_APP_ID_GMS", "PINTEREST_APP_SECRET_GMS"):
        if not os.environ.get(k) and cfg.get(k):
            os.environ[k] = str(cfg[k])
    if not refresh:
        if cfg.get("PINTEREST_TOKEN_GMS"):
            errors.append("Pinterest: only an access token is saved, no refresh token; one Pinterest login is needed once")
        else:
            log.append("Pinterest: no credentials, nothing to renew")
        return False, None
    if not os.environ.get("PINTEREST_APP_SECRET_GMS"):
        errors.append("Pinterest: PINTEREST_APP_SECRET_GMS missing, cannot refresh")
        return False, None
    if call is None:
        import pinterest_oauth
        call = pinterest_oauth.token_call
    try:
        out = call({"grant_type": "refresh_token", "refresh_token": refresh})
    except SystemExit as e:  # token_call exits with the HTTP reason (no secret in it)
        errors.append(f"Pinterest: refresh refused ({str(e)[:120]})")
        return False, None
    access = str(out.get("access_token") or "").strip()
    if not access:
        errors.append("Pinterest: refresh answered without an access token")
        return False, None
    mask(access)
    changed = False
    if cfg.get("PINTEREST_TOKEN_GMS") and cfg["PINTEREST_TOKEN_GMS"] != access:
        cfg["PINTEREST_TOKEN_GMS"] = access
        changed = True
    new_refresh = str(out.get("refresh_token") or "").strip()
    mask(new_refresh)
    exp = out.get("refresh_token_expires_in")
    log.append(f"Pinterest: access token renewed (about {until(out.get('expires_in'))})"
               + (f"; refresh token valid until about {until(exp)}" if exp else ""))
    if new_refresh and new_refresh != refresh:
        log.append("Pinterest: a new refresh token was issued and must be saved")
        if not os.environ.get("PINTEREST_REFRESH_TOKEN_GMS") and cfg.get("PINTEREST_REFRESH_TOKEN_GMS"):
            cfg["PINTEREST_REFRESH_TOKEN_GMS"] = new_refresh
            return True, None
        return changed, new_refresh
    return changed, None


def save_secret(name: str, value: str, errors: list, run=subprocess.run) -> None:
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    if not os.environ.get("GH_TOKEN"):
        errors.append(f"{name}: new value NOT saved: the secret SECRETS_WRITE_TOKEN is missing "
                      "(the old value still works until its old expiry)")
        return
    p = run(["gh", "secret", "set", name, "--repo", repo], input=value, text=True, capture_output=True)
    if p.returncode:
        errors.append(f"{name}: saving refused ({(p.stderr or '').strip()[:160]})")
    else:
        print(f"{name}: new value saved", flush=True)


def main() -> int:
    raw = os.environ.get("SOCIAL_BACKUP_ENV", "")
    if not raw.strip():
        print("SOCIAL_BACKUP_ENV is empty: nothing to renew")
        return 1
    cfg = json.loads(raw)
    log, errors = [], []
    env_changed = renew_threads(cfg, log, errors)
    p_changed, p_refresh = renew_pinterest(cfg, log, errors)
    for line in log:
        print(line, flush=True)
    if env_changed or p_changed:
        save_secret("SOCIAL_BACKUP_ENV", json.dumps(cfg), errors)
    if p_refresh:
        save_secret("PINTEREST_REFRESH_TOKEN_GMS", p_refresh, errors)
    for e in errors:
        print("::error::" + e, flush=True)
    print("tokens ok" if not errors else f"{len(errors)} problem(s)", flush=True)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
