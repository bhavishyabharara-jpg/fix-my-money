#!/usr/bin/env python3
"""
Fix My Money: keep the Instagram token alive, and say loudly when posting is broken.

The page was dark from 2 to 22 Dec 2026 because the 60-day token lapsed and nobody was told.
This runs after every publish attempt and writes metrics/health.json (no secrets in it), which the
daily run reads first. Every 7 days it also asks Instagram to extend the token. Instagram may hand
back a different string; this script cannot store that (secrets are write-only from here), so it
records `renewed_in_place: false` and the daily run asks the owner for a new one before day 60.
"""
import json, os, time, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "metrics" / "health.json"
TOKEN = os.environ.get("IG_ACCESS_TOKEN", "").strip()
DAY = 86400


def get(path: str, **q) -> dict:
    q["access_token"] = TOKEN
    with urllib.request.urlopen(f"https://graph.instagram.com/{path}?{urllib.parse.urlencode(q)}", timeout=60) as r:
        return json.loads(r.read().decode())


def main() -> None:
    now = int(time.time())
    iso = lambda t: time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime(t))
    h = json.loads(OUT.read_text()) if OUT.exists() else {}
    before = json.dumps(h, sort_keys=True)
    try:
        ok = bool(get("me", fields="username").get("username"))
    except Exception as exc:                       # never print the exception: its URL carries the token
        ok = False
        print(f"health: token check failed ({type(exc).__name__})")
    if ok != h.get("token_ok"):
        h["token_ok"], h["since"] = ok, iso(now)
        if ok:
            h.pop("last_refresh_try", None)        # a new token: refresh it on its own clock
            h["token_seen"] = now
    if ok and now - h.get("token_seen", now) > DAY and now - h.get("last_refresh_try", 0) > 7 * DAY:
        h["last_refresh_try"] = now
        try:
            r = get("refresh_access_token", grant_type="ig_refresh_token")
            h["renewed_in_place"] = r.get("access_token") == TOKEN
            if h["renewed_in_place"]:
                h["token_expires"] = iso(now + int(r.get("expires_in", 0)))
            print(f"health: refresh ok, same token: {h['renewed_in_place']}")
        except Exception as exc:
            print(f"health: refresh failed ({type(exc).__name__})")
    if ok and "token_expires" not in h or (ok and h.get("since") == iso(now)):
        h["token_expires"] = iso(now + 59 * DAY)   # a token first seen today; 60 days from generation
    if json.dumps(h, sort_keys=True) != before:
        OUT.write_text(json.dumps(h, indent=2, sort_keys=True) + "\n")
    print("health:", {k: h.get(k) for k in ("token_ok", "since", "token_expires", "renewed_in_place")})


if __name__ == "__main__":
    main()
