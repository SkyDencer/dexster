#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TCP reachability + latency tester for the share-links in this repo.

Stdlib only (no pip installs). Works on Windows/macOS/Linux.

Usage:
    python test/test.py --top 30
    python test/test.py --proto trojan,shadowsocks --limit 200 --workers 20 --timeout 4 --runs 2
    python test/test.py --only-ok            # print only the reachable ones
    python test/test.py --links share-links/all.txt   # custom input

What it does:
  * parses host:port out of every share link in the input (ss links are b64-decoded)
  * dedupes by endpoint, resolves DNS (IPv4 preferred), opens a real TCP connection
  * measures connect latency (best of N runs) — this is the "ping" of the endpoint
  * prints a ranked table + writes JSON next to this script (git-ignored)

Honest note: a successful TCP connect means the port is open; it does NOT prove the
proxy protocol layer works (a vless handshake could still fail). For protocol-level
latency use a client's built-in "real latency" test.
"""
import argparse
import base64
import concurrent.futures as cf
import datetime
import json
import os
import re
import socket
import time

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_LINKS = os.path.join(HERE, "..", "share-links", "all.txt")


def parse_endpoint(link: str):
    """Return (host, port, protocol) or None."""
    link = link.strip()
    m = re.match(r"^([a-zA-Z0-9+.\-]+)://(.+)$", link)
    if not m:
        return None
    proto, body = m.group(1).lower(), m.group(2)
    if proto == "ss":
        raw = body.split("#", 1)[0]
        try:
            dec = base64.urlsafe_b64decode(raw + "=" * (-len(raw) % 4))
            dec = dec.decode("utf-8", "replace")
        except Exception:
            return None
        hostport = dec.rsplit("@", 1)[-1]
        host, _, port = hostport.rpartition(":")
        if host and port.isdigit():
            return host, int(port), "shadowsocks"
        return None
    authority = body.split("?", 1)[0].split("#", 1)[0]
    authority = authority.split("@", 1)[-1]  # drop userinfo
    if authority.startswith("["):  # IPv6
        host, _, port = authority[1:].partition("]")
        port = port.lstrip(":")
    else:
        host, _, port = authority.rpartition(":")
    if not host or not port.isdigit():
        return None
    return host, int(port), proto


def read_links(path):
    out = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                ep = parse_endpoint(line)
                if ep:
                    out.append(ep)
    # dedupe endpoints, remember the protocols seen
    eps = {}
    for host, port, proto in out:
        key = (host, port)
        eps.setdefault(key, set()).add(proto)
    return eps


def test_endpoint(ep, timeout, runs):
    host, port = ep
    t0 = time.perf_counter()
    try:
        infos = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
    except socket.gaierror:
        return {"host": host, "port": port, "status": "dns_fail"}
    dns_ms = (time.perf_counter() - t0) * 1000
    best = None
    last_err = None
    for info in infos:
        family = info[0]
        addr = info[4][0]
        sock = socket.socket(family, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        try:
            for _ in range(runs):
                t0 = time.perf_counter()
                sock.connect((addr, port))
                dt = (time.perf_counter() - t0) * 1000
                best = dt if best is None else min(best, dt)
            break  # this family works, stop trying others
        except OSError as e:
            last_err = str(e)[:60]
        finally:
            try:
                sock.close()
            except Exception:
                pass
    if best is None:
        return {"host": host, "port": port, "status": "unreachable",
                "error": last_err, "dns_ms": round(dns_ms, 1)}
    return {"host": host, "port": port, "status": "ok",
            "ms": round(best, 1), "avg_dns_ms": round(dns_ms, 1)}


def main():
    ap = argparse.ArgumentParser(description="TCP latency tester for v2ray share-links")
    ap.add_argument("--links", default=DEFAULT_LINKS, help="share-links file (default: ../share-links/all.txt)")
    ap.add_argument("--top", type=int, default=30, help="rows in the ranked table (default 30)")
    ap.add_argument("--limit", type=int, default=0, help="test at most N endpoints (0 = all)")
    ap.add_argument("--proto", default="", help="comma-filter, e.g. trojan,shadowsocks (default: all)")
    ap.add_argument("--workers", type=int, default=6, help="concurrent workers (default 6; be polite)")
    ap.add_argument("--timeout", type=float, default=4.0, help="per-connect timeout seconds (default 4)")
    ap.add_argument("--runs", type=int, default=2, help="connect attempts per endpoint (default 2)")
    ap.add_argument("--only-ok", action="store_true", help="print only reachable endpoints")
    ap.add_argument("--out", default=os.path.join(HERE, "test-results.json"), help="JSON output path")
    args = ap.parse_args()

    want = {p.strip() for p in args.proto.split(",") if p.strip()}
    eps = read_links(args.links)
    if want:
        eps = {k: v for k, v in eps.items() if v & want}
    items = sorted(eps.items())
    if args.limit:
        items = items[:args.limit]
    print("testing %d unique endpoints (%d share links) ... workers=%d timeout=%.1fs runs=%d"
          % (len(items), sum(1 for _ in open(args.links, encoding="utf-8")),
             args.workers, args.timeout, args.runs))

    results = []
    done = 0
    with cf.ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futures = [pool.submit(test_endpoint, ep, args.timeout, args.runs) for ep, _ in items]
        for fut in cf.as_completed(futures):
            r = fut.result()
            r["protocols"] = sorted(eps[(r["host"], r["port"])])
            results.append(r)
            done += 1
            if done % 100 == 0:
                print("  ... %d/%d" % (done, len(items)))

    ok = [r for r in results if r["status"] == "ok"]
    ok.sort(key=lambda r: r["ms"])
    dns = [r for r in results if r["status"] == "dns_fail"]
    bad = [r for r in results if r["status"] == "unreachable"]

    print()
    print("%-5s %-32s %-7s %-8s %-8s %s" % ("#", "host", "port", "best ms", "dns ms", "protocols"))
    for i, r in enumerate(ok[:args.top], 1):
        print("%-5d %-32.32s %-7d %-8.1f %-8.1f %s" %
              (i, r["host"], r["port"], r["ms"], r.get("avg_dns_ms", 0), ",".join(r["protocols"])))
    if args.only_ok:
        shown = ok
    else:
        shown = []
    summary = {"tested": len(results), "reachable": len(ok), "unreachable": len(bad),
               "dns_fail": len(dns),
               "best": ok[:args.top],
               "tested_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds")}
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump({"summary": summary, "results": results}, f, indent=1)
    print()
    print("reachable %d / %d  |  unreachable %d  |  dns-fail %d" %
          (len(ok), len(results), len(bad), len(dns)))
    if ok:
        print("best: %s:%d @ %.0f ms" % (ok[0]["host"], ok[0]["port"], ok[0]["ms"]))
    print("json: %s" % args.out)


if __name__ == "__main__":
    main()
