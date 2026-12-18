#!/usr/bin/env python3
"""
build_feed.py — standalone feed fetcher for the v2ray-config repo.
Runs anywhere (Windows Task Scheduler, any VPS, Vercel function, cron):

  python feed/build_feed.py            # fetch sources -> data/feed.json
  python feed/build_feed.py --push     # + git commit/push (uses your git credential store)

No dependencies beyond stdlib. Sources: feed/feed_sources.json
  - subs:      any V2Ray subscription URL (plain or base64 payloads)
  - channels:  PUBLIC telegram channels (scraped from the t.me/s/<name> web preview;
               private channels are NOT scrapeable)
"""
import json, re, base64, sys, time, subprocess, os, datetime
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "feed", "feed_sources.json")
OUT = os.path.join(ROOT, "data", "feed.json")

LINK_RE = re.compile(
    r"(?:vless|vmess|trojan|ss|ssr|tuic|hysteria|hy2|reality|grpc|sh)://[^\s\"'<>]+",
    re.I,
)
def links_from_text(txt):
    return [m.strip().rstrip('.,;') for m in LINK_RE.findall(txt or "")]

def http_get(url, proxy=None, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; v2ray-config-feed)"})
    if proxy:
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({"http": proxy, "https": proxy}))
    else:
        opener = urllib.request.build_opener()
    with opener.open(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")

def fetch_sub(url, proxy):
    """subscription URL -> links (plain lines or base64 payload)."""
    txt = http_get(url, proxy)
    found = links_from_text(txt)
    if found:
        return found
    # try base64 payload
    cleaned = "".join(txt.split())
    pad = "=" * (-len(cleaned) % 4)
    try:
        dec = base64.b64decode(cleaned + pad).decode("utf-8", "replace")
        found = links_from_text(dec)
        if found:
            return found
    except Exception:
        pass
    return []

def fetch_channel(name, proxy):
    """public telegram channel -> links in recent messages (t.me/s web preview)."""
    try:
        html = http_get(f"https://t.me/s/{name}", proxy)
    except Exception as e:
        print(f"  ! channel {name}: {e}")
        return []
    # strip tags, keep message text
    text = re.sub(r"<[^>]+>", "\n", html)
    return links_from_text(text)

def main():
    args = set(sys.argv[1:])
    cfg = json.load(open(SRC, encoding="utf-8"))
    proxy = cfg.get("proxy") or None
    items, seen = [], set()
    def add(links, src):
        for lk in links:
            if lk in seen:
                continue
            seen.add(lk)
            items.append({"link": lk, "src": src,
                          "proto": (lk.split(":", 1)[0].lower()),
                          "host": (lk.split("//", 1)[-1].split("/")[0][:60])})
        # keep newest-first: newest appended last -> we reverse at the end
    ok_sources, fail_sources = 0, 0
    for i, url in enumerate(cfg.get("subs", [])):
        label = url[:60]
        try:
            found = fetch_sub(url, proxy)
            add(found, f"sub#{i+1}")
            print(f"  sub {label!r}: {len(found)} links")
            ok_sources += 1
        except Exception as e:
            fail_sources += 1
            print(f"  ! sub {label!r}: {e}")
    for name in cfg.get("channels", []):
        found = fetch_channel(name, proxy)
        add(found, f"channel:{name}")
        print(f"  channel {name!r}: {len(found)} links")
        ok_sources += bool(found) or 0
        if not found:
            fail_sources += 1
    items = items[-150:]          # newest first
    feed = {
        "updated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "sources": {"subs": len(cfg.get("subs", [])), "channels": cfg.get("channels", [])},
        "ok_sources": ok_sources, "fail_sources": fail_sources,
        "items": items,
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(feed, f, ensure_ascii=False)
    print(f"OK: {len(items)} unique links -> data/feed.json")
    if "--push" in args:
        env = dict(os.environ)
        # route git through the same proxy when plain egress is blocked
        if proxy:
            env["http_proxy"] = env["https_proxy"] = proxy
        for cmd in (["git", "add", "data/feed.json"],
                    ["git", "commit", "-m", "feed: refresh " + time.strftime("%F %R")],
                    ["git", "push", "origin", "HEAD:development"]):
            r = subprocess.run(cmd, cwd=ROOT, env=env,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            out = r.stdout.decode("utf-8", "replace")
            print("  $", " ".join(cmd[2:]), "->", "OK" if r.returncode == 0 else out.strip().splitlines()[-1] if out.strip() else "OK")
            if r.returncode != 0 and "nothing to commit" not in out:
                break

if __name__ == "__main__":
    main()
