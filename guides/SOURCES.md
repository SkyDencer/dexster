# SOURCES — این کانفیگ‌ها از کجا اومدن؟

(آخرین دامپ: ۲۰۲۶-۱۲-۱۸)

## ۱) منبع اصلی: دیتابیس GUI نرم‌افزار v2rayN (ویندوز)

- **مسیر دقیق فایل:** `C:\Users\wbkardo-pc1\Downloads\v2rayN-windows-64\v2rayN-windows-64\guiConfigs\guiNDB.db` (SQLite)
- جداول: `ProfileItem` (۶٬۹۷۵ پروفایل) + `SubItem` (۱۸ گروه سابسکریپشن) + `ServerStatItem` (نتایج latency قبلی)
- نرم‌افزار: [v2rayN](https://github.com/2dust/v2rayN) (Windows 64-bit)
- نحوه‌ی خروجی‌گیری: dump مستقیم از `ProfileItem` و تبدیل هر رکورد به share-link (فرم `trojan://`, `ss://`, `vless://`, `hysteria2://` و …) — نتیجه‌ی dedupe‌شده در `share-links/` و کامل در `configs.jsonl`.

## ۲) سابسکریپشن‌های ثبت‌شده (۱۸ گروه)

### ساب‌های پابلیک GitHub — ۱۱ عدد (مبدأ اکثر کانفیگ‌ها)
ریپوزیتوری اصلی: **[github.com/barry-far/V2ray-Config](https://github.com/barry-far/V2ray-Config)**

```
https://raw.githubusercontent.com/barry-far/V2ray-Config/refs/heads/main/Sub1.txt
https://raw.githubusercontent.com/barry-far/V2ray-Config/refs/heads/main/Sub2.txt
… Sub3 تا Sub11 (همه در subs/subscriptions.txt)
```
- ۴٬۸۵۷ کانفیگ از این ۱۱ ساب (بیشترین سهم: trojan و hysteria)
- این URLها زنده هستند؛ هر وقت خواستید آپدیت کنید مستقیم از خودِ رپو barry-far بکشید.

### سابسکریپشن API — ۲ عدد (atrvatam) — **توکن ماسک**
- `https://api.atrvatam.com/api-get/[TOKEN-MASKED-full-URL-in-local-copy]` (دو ساب: «sub webkardo» و «Vip Gold»؛ هرکدوم ۲۲ کانفیگ)
- **چرا ماسک؟** این رپو پابلیک است و توکن = دسترسی شخصی به اشتراک. URL کامل بدون ماسک فقط روی سیستم اصلی نگه داشته شده (`full_subs_unmasked.txt` در scratch agent). اگر توکن رو خودت لازم داری از اپ/پنل atrvatam دوباره بگیر.

### گروه‌های محلی (بدون URL) — ۵ عدد
این ۵ گروه داخل v2rayN به‌صورت دستی/لوکال ساخته شده بودند و URL نداشتند: `telegram` (۱۱۵ کانفیگ)، `github` (۶۶۶)، `banger` (۶۹)، `fibr` (۲۲۴)، `tmp` (۵۰۹). کانفیگ‌هایشان در همین رپو حفظ شده.

## ۳) رجیستری شبکه‌ی پروژه‌ی neshan (neshan_research_engine)

- پروژه: `D:\www\aprojects\neshan_research_engine` (خط P-66 — Egress Pool / Network Manager)
- دیتابیس MySQL: `neshan_research` → جداول `egress_configs` (۳٬۶۱۶ سطر: ۲٬۴۸۸ vless / ۷۲۲ ss / ۲۲۷ vmess / ۱۴۳ trojan / ۳۶ hysteria2) و `network_subscriptions` (۱۵ سطر)
- **چرا اینجا نیست؟** مشخصه‌ی کل کانفیگ‌ها در اون دیتابیس **sealed at rest** (رمزنگاری) شده (اصل ۹ P-66: کلیدها هیچ‌وقت unsealed لاگ/خارج نمی‌شن). متریال پایه‌ی همون رجیستری همان کلکسیون v2rayN است، پس بازمنتشر کردنش یعنی دوباره‌چاپ همین رپو. فقط آمارش در `stats.json` ثبت شده.

## ۴) کانفیگ‌های کلاینت محلی (۶ عدد)

- **مسیر:** `C:\Users\wbkardo-pc1\.v2ray-local\` (فایل `client.json` + آزمایش‌های `xray*.json`)
- ۵ outbound VLESS-Reality شخصی (آلمان xorsand.eu، Yandex، CF smrtai) + ۱ Trojan (iloverussia)
- توی `share-links/local-client.txt` ذخیره شدند. این‌ها کانفیگ‌های شخصی هستند و چون رپو پابلیک است، در دسترس عموم قرار می‌گیرند — اگر نگرانید، با `git filter-repo` حذف کنید یا کل رپو رو پرایوت کنید.

## ۵) سایر ردپاها (برای سوابق)

- اپ v2rayN دانلود‌شده: `C:\Users\wbkardo-pc1\Downloads\v2rayN-windows-64\` (شامل `bin/cache.db` و `binConfigs`)
- نصب v2ray/xray شخصی: `C:\Users\wbkardo-pc1\.v2ray-local\v2ray.exe` + `xray\` (فقط runtime؛ کانفیگ فعال همان `client.json` بود)
- خروجی چت‌های قبلی درباره‌ی تست کانفیگ: `C:\Users\wbkardo-pc1\Desktop\chatgpt-export-dexster\` (فقط بحث ابزار، کانفیگ واقعی نداشت)

## بازتولید (چطوری دوباره بسازمش)

1. v2rayN رو باز کن (دیتابیس `guiConfigs/guiNDB.db` آپدیت می‌شه با هر Update Subscription)
2. از `ProfileItem` و `SubItem` خروجی بگیر (SQLite)
3. اسکریپت build (agent scratch: `build_repo.py`) لینک‌ها رو regenerate می‌کنه
4. `python test/test.py` → کانهایی که زنده هستن جداشون
