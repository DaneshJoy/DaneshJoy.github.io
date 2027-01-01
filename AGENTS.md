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

## Prototype فعلی (بدون VitePress)

فایل‌ها: `index.html`، `about.html`، `contact.html`، `projects.html`، `404.html`، `projects/` (صفحهٔ اختصاصی هر پروژه)، `assets/style.css`، `assets/site.js`، `assets/fonts/` (Vazirmatn + OFL)، `assets/images/` (لوگوی DaneshJoy و اسکرین‌شات پروژه‌ها در `assets/images/projects/<slug>/`).

- مسیرها: `/` ، `/about.html` ، `/projects.html` ، `/projects/<slug>.html` ، `/contact.html`، `/404.html`؛ کارت «دوره‌های آموزشی» به `/courses/` می‌رود و پروژه‌های فعلی `persian-calendar` و `markdown-studio` هستند.
- `404.html` صفحهٔ ۴۰۴ مشترک هر دو هاست است (Apache با `ErrorDocument` و GitHub Pages به‌صورت خودکار)؛ چون ممکن است در هر مسیری سرو شود، دارایی‌هایش با مسیر root-absolute (`/assets/...`) لینک شده‌اند.
- لوگو: `assets/images/daneshjoy_logo.png` و `daneshjoy_logo_text.png` اصل فایل‌های کاربر هستند (دست نزن). نسخه‌های وب: `logo-text.png` (۶۰۰px) در Header و `favicon.png` (۶۴px، نشان روی کاشی سفید) به‌عنوان Favicon. Header برنددار (`.site-bar`) در هر سه صفحه؛ لینک برند به `/`.
- تم و زبان در `localStorage` ذخیره می‌شوند؛ `data-theme` و `lang`/`dir` پیش از رندر در Script داخل `<head>` ست می‌شوند تا Flash نباشد.
- ترجمه‌ها در `site.js` (کلید `data-i18n`)؛ متن‌های About/Contact هنوز placeholderاند.
- پیش‌نمایش: `python3 ../workspace-tools/serve.py` → `http://127.0.0.1:8000/`.
- VitePress، Layout مشترک و Display Controls هنوز کامل نشده‌اند (Stage 1/2). Orchestrator در `orchestrator/` است.

## Orchestrator

`orchestrator/` اسکریپت‌های ساخت یکپارچه را نگه می‌دارد (stdlib، بدون Dependency):

- `build-registry.py --root <dir>`: ساخت `courses/data/registry.json` از `course.json`های کنار هم.
- `assemble.py --root <dir> --out <dist>`: مونتاژ سایت، Portal و دوره‌ها در ساختار انتشار؛ کپی به‌جای Symlink.
- `check-links.py --root <dist>`: بررسی لینک‌های داخلی و URLهای Registry؛ باید `0 broken` بدهد.
- `package-cpanel.py --root <dir> [--out dist-cpanel]`: بستهٔ cPanel؛ Build دوره‌های کهنه، `build-registry.py`، `assemble.py`، افزودن `.htaccess` پروفایل، حذف `CNAME`، `check-links.py` + بررسی حساسیت حروف، ZIP در ریشهٔ `daneshjoy-cpanel.zip` و `manifest.txt`.

قاعدهٔ نام: نام پوشهٔ Checkout هر دوره باید برابر `id` در `course.json` باشد.

### پروفایل cPanel

- `.htaccess` فقط در `deploy/cpanel/.htaccess` نگه‌داری می‌شود و فقط `package-cpanel.py` آن را به ریشهٔ بستهٔ cPanel اضافه می‌کند؛ در خروجی GitHub Pages نیست.
- `cleanUrls: false` است؛ Rewrite لازم نیست. `Options -Indexes`، منع dotfiles (`.well-known` باز)، MIMEها، gzip، کش و `ErrorDocument 404 /404.html` در پروفایل است؛ بلوک HTTPS کامنت‌شده است تا پس از AutoSSL فعال شود.
- راهنمای کاربر: `docs/deploy/cpanel.md`.

`.github/workflows/pages.yml` با `workflow_dispatch`، `push` روی `main` همین مخزن، `repository_dispatch` نوع `course-updated` و Cron روزانه (`0 3 * * *`، UTC) اجرا می‌شود: Checkout مخازن زیر `site/`، Build هر دورهٔ دارای `package.json`، سپس Registry، Assemble، Link Check، Upload و Deploy. Ref هر مخزن در `env` بالای Workflow است و بعداً باید به SHA/Tag Pin شود.

هر مخزن دوره `.github/workflows/notify-pages.yml` دارد: Push روی `main` با `gh api` رویداد `course-updated` را به این مخزن می‌فرستد. Secret لازم `PAGES_DISPATCH_TOKEN` است (Fine-grained PAT با دسترسی Contents: Read and write فقط روی `DaneshJoy/DaneshJoy.github.io`). اگر Secret ست نشده یا توکن منقضی شود، Job هشدار/خطا می‌دهد و Cron روزانه سایت را به‌روز نگه می‌دارد (حداکثر یک روز تأخیر).

## وضعیت

Prototype سایت اصلی (سه کارت + دو صفحه)، Orchestrator، Workflow انتشار GitHub Pages و پروفایل/بستهٔ cPanel آماده‌اند. اسناد سطح Workspace در `docs/platform/` آینه شده‌اند. تست واقعی بسته روی هاست cPanel/Apache باقی است.
