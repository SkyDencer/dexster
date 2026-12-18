# V2Ray Config — آرشیو منظم کانفیگ‌های V2Ray/Xray

مجموعه‌ی کامل کانفیگ‌های پراکسی که روی سیستم شخصی (ویندوز) جمع‌آوری شده‌اند: خروجی گرفته‌شده از **دیتابیس GUI نرم‌افزار v2rayN** (۶٬۹۷۵ پروفایل)، **سابسکریپشن‌های ثبت‌شده** (۱۸ گروه) و **کانفیگ‌های کلاینت محلی** — دسته‌بندی‌شده بر اساس پروتکل، dedupe‌شده و آماده‌ی ایمپورت در هر کلاینت.

> ⚠️ این رپو **پابلیک** است. کانفیگ‌ها عمدتاً از منابع پابلیک (ساب‌های barry-far) گرفته شده‌اند و احتمالاً زیادی از دست‌رس‌نابوده (مردگان) هستند. قبل از استفاده حتماً با `test/` پینگ بگیرید. توکن‌های سابسکریپشن‌های خصوصی (atrvatam) **ماسک** شده‌اند.

## آمار (آخرین دامپ: ۲۰۲۶-۱۲-۱۸)

| پروتکل | تعداد لینک (بعد از dedupe) | فایل |
|---|---|---|
| Trojan | 4٬727 | `share-links/trojan.txt` |
| Shadowsocks | 1٬175 | `share-links/shadowsocks.txt` |
| Hysteria v1 | 779 | `share-links/hysteria.txt` |
| VLESS | 27 | `share-links/vless.txt` |
| Hysteria2 | 51 | `share-links/hysteria2.txt` |
| Tuic | 1 | `share-links/tuic.txt` |
| کلاینت محلی | 6 | `share-links/local-client.txt` |
| **جمع** | **6٬772** | `share-links/all.txt` |

- ۲٬۷۹۹ endpoint یکتا (host:port)
- ۶٬۹۷۵ رکورد خام: `configs.jsonl` (هر خط یک JSON: پروتکل، سرور، remark، سابسکریپشن مبدأ، لینک، فیلدهای کامل)
- آمار کامل: `stats.json`

## ساختار رپو

```
├── index.html                ← صفحه‌ی GitHub Pages: تست زنده + کپی چندتایی (skydencer.github.io/v2ray-config)
├── README.md                 ← همین فایل
├── guides/
│   ├── IMPORT-GUIDES.md      ← چطوری توی v2rayPSI / V2rayNG / V2rayBox / v2rayN / Qv2ray / sing-box ایمپورت کنی
│   └── SOURCES.md            ← همه‌چیز از کجا اومده (لینک منابع + سابسکریپشن‌ها)
├── subs/
│   ├── subscriptions.txt     ← ۱۳ سابسکریپشن (هر خط یک URL) — قابل ایمپورت مستقیم
│   └── subs.json            ← متادیتا هر ساب (نوع، تعداد کانفیگ، پروتکل‌ها)
├── share-links/              ← لینک‌های share قابل ایمپورت (هر خط یک کانفیگ)
├── configs.jsonl             ← داده‌ی کامل هر کانفیگ (machine-readable)
├── stats.json
└── test/
    ├── test.html            ← UI تمیز: لیست ساب‌ها، تست پینگ/رسیدگی، کپی
    └── test.py             ← تست‌ر TCP واقعی (latency همه‌ی endpoints)
```

## شروع سریع

**📱 روی گوشی:** صفحه‌ی آماده‌ی تست و انتخاب بهترین کانفیگ‌ها:
👉 **https://skydencer.github.io/v2ray-config/** (GitHub Pages — تست زنده سابات، لیست بهترین‌ها با پینگ پایین، کپی چندتایی به کلیپ‌بورد)

1. **ایمپورت توی کلاینت:**
   - گوشی (اندروید): **V2rayNG** — یه لینک از هر خط `share-links/*.txt` رو کپی/شی어 کن → خودکار ایمپورت می‌شه؛ یا `subs/subscriptions.txt` رو به‌عنوان ساب URL اضافه کن. راهنمای کامل: [`guides/IMPORT-GUIDES.md`](guides/IMPORT-GUIDES.md)
   - ویندوز: **v2rayN** → `Subscription → Subscription Group → Add` (URL رو paste کن) یا ایمپورت از فایل.
2. **تست سریع (بدون نصب هیچی):** `test/test.html` رو با مرورگر باز کن — لیست سابسکریپشن‌ها، تست رسیدگی/پینگ (DNS + port reachability) و دکمه‌های کپی.
3. **تست کامل (latency واقعی TCP):**
   ```
   python test/test.py --top 20
   ```
   خروجی: جدول ۲۰ endpoint با پینگ کمتر از همه + `test/test-results.json`.
4. **به‌روزرسانی سابسکریپشن‌ها:** سابات barry-far زنده هستند؛ URL هاشون توی `subs/subscriptions.txt` و سوابق کامل توی `guides/SOURCES.md`.

## از کجا اومدن؟

کوتاه: ۱۱ ساب پابلیک **barry-far/V2ray-Config** + ۲ سابسکریپشن **atrvatam** (توکن ماسک) + ۵ گروه محلی v2rayN + ۶ کانفیگ کلاینت شخصی → توی `v2rayN/guiConfigs/guiNDB.db` جمع شدن → این رپو. جزئیات کامل: [`guides/SOURCES.md`](guides/SOURCES.md).

همچنین رجیستری شبکه‌ی پروژه‌ی neshan (`neshan_research_engine`، P-66) ۳٬۶۱۶ کانفیگ egress داره که sealed at rest هستن و اینجا بازمنتشر **نمیشن** — فقط تعدادشون ثبت شده (جزئیات در SOURCES.md).

## امانت

- MIT-style: برای استفاده‌ی شخصی. کانفیگ‌ها مالکیت سابسکریپشن/کانال مبدأ رو دارن؛ فقط برای استفاده‌ی شخصی.
- تست‌ها رو آرام انجام بدید (timeout و workers کم)؛ سرورهای عمومی رو hammer نکنید.
