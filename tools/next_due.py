#!/usr/bin/env python3
"""Seconds until the next unpublished queue job is due, or nothing if none is due within 8 h.

Used by .github/workflows/timer.yml. GitHub runs our 15-minute cron only every few hours, so reels
due at 12:15 UTC went out up to 11 h late. The timer waits for the due time and starts publish.yml.
"""
import calendar
import json
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HORIZON = 8 * 3600


def main() -> None:
    done = json.loads((ROOT / "published.json").read_text())["published"]
    waits = []
    for p in (ROOT / "queue").glob("*.json"):
        if p.stem in done:
            continue
        try:
            due = json.loads(p.read_text())["publish_at"][:16]
            left = calendar.timegm(time.strptime(due, "%Y-%m-%dT%H:%M")) - time.time()
        except Exception:
            continue
        if 0 < left <= HORIZON:
            waits.append(int(left) + 60)
    if waits:
        print(min(waits))


if __name__ == "__main__":
    main()
