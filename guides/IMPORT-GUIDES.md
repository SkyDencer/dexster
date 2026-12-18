# راهنمای ایمپورت کانفیگ‌ها (IMPORT GUIDES)

هر خط توی `share-links/*.txt` **یک لینک share کامله** — کافیه کپی کنی و به کلاینت برسی. اگه کلاینت لینک رو قبول نکرد، بخش JSON پایین رو استفاده کن.

## ماتریس پشتیبانی پروتکل

| کلاینت | vless | vmess | trojan | ss | hysteria v1 | hysteria2 | tuic |
|---|---|---|---|---|---|---|---|
| **V2rayNG** (اندروید) | ✅ | ✅ | ✅ | ✅ | ⚠️ (xray core) | ❌ | ❌ |
| **V2rayPSI** (آیفون) | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ |
| **V2rayBox** (آیفون) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| **v2rayN** (ویندوز) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Qv2ray** (دسکتاپ) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| **v2ray client** (ویندوز) | ✅ | ✅ | ✅ | ✅ | ⚠️ | ⚠️ | ❌ |
| **sing-box** (همه‌جا) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| **mihomo / Clash Meta** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

> جمع‌های این رپو بیشتر **trojan + ss + hysteria** هستن. اگه کلاینتت Hysteria2/Tuic نمی‌خوره، یا V2rayBox (آیفون) یا sing-box/mihomo بذار.

---

## 1) V2rayNG (اندروید) — رایگان

### یه لینک رو ایمپورت کن
1. هر خط `share-links/all.txt` رو **کپی** کن
2. به V2rayNG برو (یا از منوی سیستم) → **Share/Import** → `Import link`
   - روی اندروید: لینک رو «Share» بده و V2rayNG رو انتخاب کن — خودکار اضافه می‌شه
   - داخل اپ: منوی ⋮ → **Import** → **Import from clipboard / QR / file**
3. فایل txt کامل هم قابل ایمپورته: ⋮ → Import → **Import from file** → فایل `trojan.txt` رو انتخاب کن (هر خط = یک کانفیگ)

### سابسکریپشن (بهترین حالت)
1. ⋮ → **Subscription → Add**
2. URL رو بچسبان: مثلاً یکی از `subs/subscriptions.txt` یا هر خط `subs/subscriptions.txt` رو به‌صورت گروهی: V2rayNG هر URL رو جدا اضافه می‌کنه، پس **دونه‌دونه** add کن (یا از طریق share یه فایل txt با ۱۳ URL به اپ بفر).
3. **Refresh** → همه کانفیگ‌ها آپدیت می‌شن
4. **Real delay / Test latency**: منوی ⋮ → **Test latency (all)** یا روی هر کانفیگ → تست تاخیر واقعی. نتیجه کنار هر کانفیگ نمایش داده می‌شه و مرتب‌سازی بر اساس latency ممکنه.

### نکته
- V2rayNG برای Hysteria2/Tuic نیست → اگه کانفیگ h2 انتخاب کردی core رو **mihomo** بذار (Settings → Core → mihomo) یا از V2rayBox استفاده کن.

---

## 2) V2rayPSI (آیفون)

V2rayPSI (پسوند `v2rayPSI` یا مشابه، از کانال‌های عمومی آیفون) بیشتر **vless / vmess / ss / ssr / trojan** می‌خوره:

### ایمپورت لینک
1. لینک رو کپی کن
2. اپ رو باز کن → **Import** (آیکون +) → **From clipboard** — یا لینک رو از Safari/پیام «Open in V2rayPSI» بده
3. فایل txt: **Import → From file** (با Files)

### سابسکریپشن
- **Settings / Subscriptions → Add** → URL رو وارد کن → **Sync/Update**

### محدودیت
- Hysteria/Hysteria2/Tuic **نیست** → فقط لینک‌های `trojan.txt`، `shadowsocks.txt`، `vless.txt` رو استفاده کن (یا V2rayBox بذار که همه رو داره).

---

## 3) V2rayBox (آیفون) — همه‌پروتکله ✔

V2rayBox (بازsource: `XIU2/V2rayBox`) با Xray core **vless/vmess/trojan/ss/hysteria/hysteria2/tuic** رو کامل می‌خوره — بهترین انتخاب برای این رپو روی آیفون:
- **Import** → **From Clipboard / File / URL** (سابسکریپشن هم همان‌جاست)
- برای هر پروتکل هم **share link** و هم **JSON** قبول می‌کنه

---

## 4) v2rayN (ویندوز)

### افزودن سابسکریپشن گروهی (۱۳ ساب یکجا)
1. منو: **Subscription → Subscription Group → Add**
2. در قسمت **URL**: همه‌ی ۱۳ URL `subs/subscriptions.txt` رو **با هم paste** کن (هر خط = یک ساب) — v2rayN خودش جدا می‌کنه
3. **Subscription → Update All Subscriptions**
4. **Settings → Advanced**: `Concurrent` پینگ رو روی **۵–۱۰** بذار (نه بیشتر؛ اگه ۶-هزار کانفیگ رو همزمان پینگ بگیری نت می‌خفه می‌شه)
5. **Latency → Test latency** یا **Real latency** (real = از کانفیگ، دقیق‌تر ولی کندتر)

### ایمپورت فایل/لینک
- منو: **Import → Import from file** → هر `share-links/*.txt`
- یا کپی لینک → **Import → From clipboard**

### ساخت JSON از فایل (برای core xray)
v2rayN خودش از profile به JSON برای core می‌زنه — چیزی لازم نیست.

---

## 5) Qv2ray / v2ray client (ویندوز/مک/لینوکس)

### Qv2ray
- **Import** → **From URL / From Clipboard / From File** — لینک share و txt مستقیم قبول می‌کنه.
- سابسکریپشن: **Tools → Add Subscription**

### v2ray client (json-based)
لینک share رو **نمی‌خواد**؛ باید JSON درست کنی. قالب برای هر پروتکل (روی `outbounds`):

**VLESS (Reality):**
```json
{ "tag": "vless1", "protocol": "vless",
  "settings": { "vnext": [ { "address": "HOST", "port": PORT,
    "users": [ { "id": "UUID", "flow": "xtls-rprx-vision", "security": "reality",
      "realitySettings": { "serverName": "SNI", "fingerprint": "FINGERPRINT",
                           "publicKey": "PBK", "shortId": "SID", "spiderX": "/" } } ] } ] },
  "streamSettings": { "network": "tcp" } }
```

**Trojan:**
```json
{ "tag": "trojan1", "protocol": "trojan",
  "settings": { "servers": [ { "address": "HOST", "port": PORT, "password": "***" } ] },
  "streamSettings": { "network": "tcp|ws|grpc",
    "tlsSettings": { "serverName": "SNI", "allowInsecure": true, "fingerprint": "chrome" },
    "wsSettings": { "path": "PATH", "headers": { "Host": "REQUEST_HOST" } } } }
```

**Shadowsocks:**
```json
{ "tag": "ss1", "protocol": "shadowsocks",
  "settings": { "servers": [ { "address": "HOST", "port": PORT,
    "method": "aes-128-gcm", "password": "***" } ] } }
```

مقدارها رو از `configs.jsonl` (فیلدهای `host/port/sni/fingerprint/public_key/short_id/flow/ss_method/...`) بردار.

---

## 6) sing-box / mihomo (Clash Meta) — چندسکویی ✔

### sing-box (هر لینک → outbound)
```json
// vless
{ "type": "vless", "tag": "v1", "server": "HOST", "server_port": PORT,
  "uuid": "UUID", "flow": "xtls-rprx-vision",
  "tls": { "enabled": true, "server_name": "SNI", "insecure": true,
           "utls": { "enabled": true, "fingerprint": "chrome" },
           "reality": { "enabled": true, "public_key": "PBK", "short_id": "SID", "fingerprint": "chrome" } } }
// trojan
{ "type": "trojan", "server": "HOST", "server_port": PORT, "password": "***",
  "tls": { "enabled": true, "server_name": "SNI", "insecure": true } }
// shadowsocks
{ "type": "shadowsocks", "server": "HOST", "server_port": PORT,
  "method": "aes-128-gcm", "password": "***" }
// hysteria2
{ "type": "hysteria2", "server": "HOST", "server_port": PORT, "password": "***",
  "tls": { "enabled": true, "server_name": "SNI", "insecure": true } }
```

### mihomo / Clash Meta (yaml)
```yaml
proxies:
  - { name: "vless-1", type: vless, server: HOST, port: PORT, uuid: UUID,
      udp: true, tls: true, skip-cert-verify: true, servername: SNI,
      reality-opts: { public-key: PBK, short-id: SID, fingerprint: chrome },
      flow: xtls-rprx-vision }
  - { name: "trojan-1", type: trojan, server: HOST, port: PORT, password: PASS,
      udp: true, tls: true, skip-cert-verify: true, servername: SNI }
  - { name: "ss-1", type: ss, server: HOST, port: PORT, cipher: aes-128-gcm,
      password: PASS, udp: true }
  - { name: "h2-1", type: hysteria2, server: HOST, port: PORT, password: PASS,
      tls: { enabled: true, insecure: true, sni: SNI } }
```

---

## 7) تست — کدوم کانفیگ زنده‌ست؟

- **تسریع در مرورگر (DNS + رسیدگی پورت):** `test/test.html` رو باز کن
- **پینگ واقعی TCP (همه‌ی ۲٬۷۹۹ endpoint):**
  ```
  python test/test.py --top 30
  ```
  خروجی: جدول بهترین‌ها + `test/test-results.json` (پایه برای «فقط زنده‌ها رو نگه دار» — `--out` + فیلتر دستی)

## 8) خطاهای رایج

| مشکل | راه‌حل |
|---|---|
| `unknown protocol` / لینک قبول نمی‌شه | کلاینت قدیمی → core رو به آخرین xray/mihomo ارتقا بده |
| کانفیگ وصل می‌شه ولی نت نمیره | سرور مرده/تغییر IP — تست latency بگیر؛ از `all.txt` کانفیگ دیگه‌ی همون سرور رو امتحان کن |
| Hysteria2 وصل نمی‌شه | H2 به UDP/443 حساسه؛ روی ویندوز/آیفون با **mihomo/sing-box** بهتر از Xray است |
| IPv6 error | کلاینت رو روی IPv4-only بذار (خیاری `IPv6: off` در v2rayN/mihomo) |
