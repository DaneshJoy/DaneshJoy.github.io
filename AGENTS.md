# website/ — سایت اصلی و Orchestrator

Base Path: `/` — Remote GitHub باید `daneshjoy.github.io` باشد، نه `website`. با نام `website` سایت زیر `/website/` منتشر می‌شود که برای ریشه غلط است. نام پوشه محلی می‌تواند `website` بماند.

## مسئولیت

- Home و بخش‌های عمومی؛ Header/Footer/Navigation سطح سایت.
- پیکربندی بخش‌ها، Base Pathها و URLها (مرجع مرکزی لینک‌ها).
- Orchestration: Checkout نسخه‌های Pin‌شده، کنترل Node/Package Manager، نصب Dependency، جمع‌آوری `course.json`ها و ساخت `registry.json`، Build هر Source، Assemble در `dist/`، اعتبارسنجی لینک‌ها، آماده‌سازی Artifact.

## ممنوع

- نگه‌داری یا کپی دستی سورس جلسات دوره‌ها.
- تغییر Source مخازن دیگر؛ فقط Checkout نسخه Pin‌شده.
- Hardcode نام یا ID مرکز/دوره.

## قواعد

- ساختار `dist/` طبق بخش ۶ سند معماری؛ Asset هر بخش داخل مسیر خودش، بدون Namespace مشترک.
- Sourceها با SHA/Tag Pin می‌شوند؛ `main` تنها مرجع انتشار نیست.
- برای هر انتشار ثبت کن: Commit هر مخزن، نسخه Node/Package Manager، Lockfile، Build Target، Base Pathها، نتیجه تست.
- `CNAME` فقط در Artifact مقصد GitHub Pages؛ در خروجی cPanel نباشد.
- Deploy، Push و Merge فقط با تأیید کاربر.

## وضعیت

Scaffold. Home، پیکربندی بخش‌ها و Orchestrator هنوز ساخته نشده (Stage 3).
