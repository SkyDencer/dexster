# ISSUES / DEFERRED

## DEFERRED-BY-USER: automated feed refresh (cron)
- **Status:** MANUAL MODE (user decision 18-12). Automation deferred — implement later.
- **Current manual flow:** double-click `feed\RunFeed.bat` (or `python feed\build_feed.py --push`)
  → fetches `feed\feed_sources.json` (channels via `t.me/s/<name>` web preview + any subs)
  → writes `data\feed.json` → git push → GitHub Pages refresh → "Live feed" section on the site.
- **Resume point (automation), two options:**
  1. **Windows Task Scheduler (local, recommended):**
     ```
     schtasks /create /sc minute /mo 25 /tn "V2Ray Feed" /tr "python C:\Users\wbkardo-pc1\AppData\Local\hermes\cache\scratch\v2raycfg\repo\feed\build_feed.py --push"
     ```
     (keep the task "run only when user is logged on" so it reuses the git credential store)
  2. **Vercel Hobby cron (15-min)** or any always-on host: run the same `build_feed.py --push`
     (stdlib-only; `feed_sources.json` `proxy` field routes egress through `127.0.0.1:10808` when needed).
- **Add sources** by editing `feed\feed_sources.json` → `subs: [...]` (subscription URLs) and
  `channels: [...]` (PUBLIC Telegram channel usernames only — private channels are not scrapeable).
- No GitHub Actions is used or enabled anywhere in this repo (user decision).
