"""Slow, backoff-aware Commons API helper.
Usage: python3 -I commons.py search "<query>" | info "<File:Title>" | cat "<Category:Name>"
"""
import json, sys, time, urllib.parse, urllib.request

UA = "CommonsBrollFetcher/1.0 (generic research client)"
API = "https://commons.wikimedia.org/w/api.php"


def call(params):
    params = dict(params, format="json", formatversion="2")
    url = API + "?" + urllib.parse.urlencode(params)
    delay = 5
    for _ in range(8):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode())
        except Exception as e:  # 429 or other
            print(f"# retry after {delay}s: {e}", file=sys.stderr)
            time.sleep(delay)
            delay = min(delay * 2, 120)
    raise SystemExit("gave up")


def main():
    mode, arg = sys.argv[1], sys.argv[2]
    if mode == "search":
        d = call({"action": "query", "list": "search", "srnamespace": 6,
                  "srlimit": 50, "srsearch": arg})
        for x in d["query"]["search"]:
            print(x["title"])
    elif mode == "cat":
        d = call({"action": "query", "list": "categorymembers", "cmtitle": arg,
                  "cmlimit": 200})
        for x in d["query"]["categorymembers"]:
            print(x["title"])
    elif mode == "info":
        d = call({"action": "query", "titles": arg, "prop": "imageinfo",
                  "iiprop": "url|size|extmetadata|mime"})
        for p in d["query"]["pages"]:
            ii = p.get("imageinfo", [{}])[0]
            m = ii.get("extmetadata", {})
            g = lambda k: m.get(k, {}).get("value", "")
            print(json.dumps({"title": p["title"], "w": ii.get("width"), "h": ii.get("height"),
                              "mime": ii.get("mime"), "url": ii.get("url"),
                              "page": ii.get("descriptionurl"),
                              "artist": g("Artist"), "license": g("LicenseShortName"),
                              "desc": g("ImageDescription")[:300], "date": g("DateTimeOriginal")}))


if __name__ == "__main__":
    main()
