"""Daily creator numbers through Meta's official Business Discovery API. No browser, no login page.
Secrets: IG_DISCOVERY_TOKEN (Facebook-login token) and IG_DISCOVERY_USER_ID (our linked Instagram id).
Writes data/creators.json (latest) and data/followers.csv (history). Never prints the token.
Meta does not give other people's share counts here, so those stay "not checked"."""
import csv, datetime as dt, json, os, pathlib, re, statistics, sys, time, urllib.error, urllib.parse, urllib.request

HERE = pathlib.Path(__file__).parent
DATA = HERE / "data"
API = "https://graph.facebook.com/v25.0/"
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
BASE = "id,caption,permalink,timestamp,media_product_type,like_count,comments_count,view_count"


def handles(text):
    out = []
    for line in text.splitlines():
        m = re.match(r"\*\*(Every day|Mon/Thu|Tue/Fri|Wed/Sat)[^*]*\*\*(.*)", line)
        if m:
            out += re.findall(r"[a-z0-9_][a-z0-9_.]+", m.group(2))
    return list(dict.fromkeys(out))


def call(user, me, token, fields):
    q = f"business_discovery.username({user}){{followers_count,media_count,media.limit(25){{{fields}}}}}"
    url = API + me + "?" + urllib.parse.urlencode({"fields": q, "access_token": token})
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            return json.load(r)["business_discovery"], None
    except urllib.error.HTTPError as e:
        try:
            err = json.load(e).get("error", {})
        except Exception:
            err = {}
        return None, {"code": err.get("code", e.code), "message": str(err.get("message", "")).replace(token, "***")[:160]}
    except Exception as e:
        return None, {"code": type(e).__name__, "message": "no answer"}


def shape(user, d, now):
    rows = []
    for m in d.get("media", {}).get("data", []):
        if m.get("media_product_type") not in (None, "REELS") or m.get("view_count") is None:
            continue
        age = (now - dt.datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z")).total_seconds() / 86400
        rows.append({"link": m.get("permalink"), "days_old": round(age, 1), "views": m["view_count"],
                     "likes": m.get("like_count"), "comments": m.get("comments_count"),
                     "reposts": m.get("reposts_count"), "caption": (m.get("caption") or "")[:200]})
    base = [r["views"] for r in rows if 1.2 <= r["days_old"] <= 60]
    typical = statistics.median(base) if base else None
    hot = [dict(r, times_typical=round(r["views"] / typical, 1)) for r in rows
           if typical and r["days_old"] <= 10 and r["views"] >= 2 * typical and r["views"] >= 20000]
    return {"handle": user, "followers": d.get("followers_count"), "typical_views": typical,
            "breakouts": sorted(hot, key=lambda r: -r["times_typical"])}


def main():
    token, me = os.environ.get("IG_DISCOVERY_TOKEN", ""), os.environ.get("IG_DISCOVERY_USER_ID", "")
    if not token or not me:
        print("Instagram discovery is not set up yet; nothing to do.")
        return 0
    now = dt.datetime.now(dt.timezone.utc)
    today = now.astimezone(IST).date().isoformat()
    DATA.mkdir(exist_ok=True)
    latest = DATA / "creators.json"
    if latest.exists() and json.loads(latest.read_text()).get("date") == today:
        print("Already read today.")
        return 0
    fields, good, bad = BASE + ",reposts_count", [], []
    for user in handles((HERE / "watchlist.md").read_text()):
        d, err = call(user, me, token, fields)
        if err and err["code"] == 100 and "reposts_count" in err["message"]:
            fields = BASE
            d, err = call(user, me, token, fields)
        if err:
            bad.append({"handle": user, **err})
            if err["code"] in (4, 17, 32, 190, 200, 10):  # limit reached, or token/permission problem
                break
        else:
            good.append(shape(user, d, now))
        time.sleep(2)
    if not good:
        print("No creator could be read:", bad[:2])
        return 1
    latest.write_text(json.dumps({"date": today, "read_at": now.isoformat(timespec="seconds"),
                                  "creators": good, "not_read": bad}, ensure_ascii=False, indent=1))
    hist = DATA / "followers.csv"
    new = not hist.exists()
    with hist.open("a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["date", "handle", "followers", "typical_views"])
        w.writerows([today, g["handle"], g["followers"], g["typical_views"]] for g in good)
    print(f"Read {len(good)} creators, {len(bad)} not read.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
