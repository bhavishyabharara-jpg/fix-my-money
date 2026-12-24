#!/usr/bin/env python3
"""On-demand reading of the newest posts, separate from the once-a-day snapshot. Writes metrics/live.json."""
import json, time
import metrics as m

FIELDS = ["views", "reach", "saved", "shares", "ig_reels_avg_watch_time", "ig_reels_video_view_total_time"]


def main() -> None:
    if not m.TOKEN:
        return
    me = m.get("me", {"fields": "followers_count,media_count"})
    pub = json.loads(m.STATE.read_text())["published"]
    out = {"read_at": time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime()),
           "followers": me.get("followers_count"), "posts": me.get("media_count"), "reels": []}
    for key in sorted(pub, key=lambda k: pub[k].get("at", ""))[-6:]:
        mid = pub[key].get("media_id")
        if not mid:
            continue
        b = m.get(mid, {"fields": "like_count,comments_count,timestamp,permalink"})
        out["reels"].append({"key": key, "posted_at": b.get("timestamp"), "permalink": b.get("permalink"),
                             "likes": b.get("like_count"), "comments": b.get("comments_count"),
                             **{f: m.insight(mid, f) for f in FIELDS}})
    (m.OUT / "live.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out))


main()
