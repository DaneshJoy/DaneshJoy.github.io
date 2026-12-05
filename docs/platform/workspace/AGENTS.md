# AGENTS.md — Daneshjoy Workspace

قواعد عمومی چند‌Repository. هر Agent پیش از هر کار این فایل و سند معماری را می‌خواند.

## مراجع

| فایل | نقش |
|---|---|
| `daneshjoy-platform-architecture-v5.md` | سند معماری قطعی (مرجع نهایی) |
| `ARCHITECTURE.md` | اشاره‌گر به سند بالا؛ جایگزین آن نیست |
| `IMPLEMENTATION_PLAN.md` | مراحل، معیار پذیرش و وضعیت فعلی |
| `TEACHING-PORTAL-STYLE-GUIDE.md` | مرجع UI/UX: فونت، توکن، تب، تم، دسترس‌پذیری |
| `<repo>/AGENTS.md` | قواعد همان Repository |

## ترتیب کار

1. سند معماری را کامل بخوان، سپس `AGENTS.md` همین پوشه، سپس `AGENTS.md` مخزنی که تغییر می‌دهی.
2. از «مرحله ۰ — Audit» شروع کن: فقط خواندن؛ بدون تغییر فایل، نصب پکیج، Branch، Commit یا Push.
3. هر مرحله فقط با تأیید صریح کاربر شروع می‌شود و با معیار پذیرش همان مرحله در `IMPLEMENTATION_PLAN.md` بسته می‌شود.
4. تعارض بین سند و وضعیت واقعی مخازن را گزارش کن؛ بی‌صدا یکی را انتخاب نکن.

## ساختار Workspace

این پوشه Git Repository نیست. هر زیرپوشه پروژه Git مستقل خودش را دارد (پس از `git init`).

| پوشه | نقش | Base Path | مرکز | وضعیت |
|---|---|---|---|---|
| `website/` | Home + Orchestrator | `/` | — | scaffold |
| `courses/` | Course Portal + `centers.json` | `/courses/` | — | scaffold |
| `ai-bme-intro/` | دوره | `/courses/ai-bme-intro/` | `shahed` | draft |
| `electric-electronic-circuits/` | دوره | `/courses/electric-electronic-circuits/` | `shahed` | draft |
| `english-for-bme/` | دوره | `/courses/english-for-bme/` | `shahed` | draft |
| `spr/` | دوره | `/courses/spr/` | `shahed` | draft |
| `machine-learning/` | دوره | `/courses/machine-learning/` | `jd-sharif` | draft |
| `deep-learning/` | دوره | `/courses/deep-learning/` | `jd-sharif` | draft |
| `python-for-datascience/` | دوره | `/courses/python-for-datascience/` | `jd-sharif` | draft |
| `course-kit/` | کتابخانه مشترک | — | — | deferred (Stage 6) |
| `workspace-tools/` | ابزار محلی، بدون Git | — | — | empty |

کاتالوگ واقعی دوره‌ها = `course.json` هر دوره + `courses/data/centers.json`. جدول بالا فقط وضعیت Workspace است و منبع داده نیست.

## پیش‌نمایش

```bash
python3 workspace-tools/build-registry.py   # ساخت courses/data/registry.json
python3 workspace-tools/serve.py            # http://127.0.0.1:8000/ (Portal: /courses/)
python3 workspace-tools/check-links.py      # بررسی لینک‌های داخلی (بدون 404)
```

`serve.py` با `preview.py` شکل نهایی `dist/` را در یک پوشه موقت با Symlink می‌سازد: سایت در `/`، Portal در `/courses/`، هر دوره در `/courses/<id>/`؛ `.git` سرو نمی‌شود. اگر دورهٔ `.vitepress/dist` ساخته باشد، صفحه‌های ساخته‌شده (`lessons/`، `labs/`، `code/`) و Assetهایشان کنار `index.html` کارت همان دوره سرو می‌شوند تا کارت‌های جلسه به صفحهٔ واقعی لینک شوند؛ اگر منابع درس از آخرین Build جدیدتر باشند، `npm run build` همان دوره خودکار اجرا می‌شود و پاسخ‌ها با `Cache-Control: no-store` فرستاده می‌شوند.

## قواعد Git

- Git Submodule ممنوع؛ مخازن داخل هم Clone نمی‌شوند.
- هیچ دستور Git در Workspace root اجرا نکن؛ `git add .` در root ممنوع.
- هر عملیات Git از داخل root همان Repository.
- تغییر یک Repository نباید Source Repository دیگر را تغییر دهد؛ Source را بین مخازن کپی نکن.
- Deploy، Push، Merge و عملیات مخرب فقط با تأیید صریح کاربر.

## قواعد محتوا و UI

- نام/ID مراکز و لیست تب‌ها فقط از `courses/data/centers.json`؛ Hardcode ممنوع. `id` منتشرشده مرکز یا دوره تغییر نمی‌کند.
- URL دوره مستقل از مرکز و Hosting: `/courses/<id>/`.
- لینک داخلی root-relative یا از قرارداد URL مرکزی؛ دامنه یا Hosting را در لینک فرض نکن.
- اندازه ثابت پیکسلی برای متن/کانتینر ننویس؛ `rem`/`em`/`clamp()`؛ `user-scalable=no` ممنوع.
- Asset و فونت محلی؛ CDN یا API آنلاین اجباری ممنوع.
- UI طبق `TEACHING-PORTAL-STYLE-GUIDE.md`؛ RTL-first با `lang="fa"`، `dir="rtl"` و ویژگی‌های منطقی CSS.
- کارت دوره/جلسه دقیقاً طبق §۵ راهنمای استایل و نمونه‌های `course-card-flat.html` / `session-card-flat.html`: `<a class="course">` یا `li.session` که یک `.card` هم‌اندازه (max 480px، min 240px، radius 15px) با بافت نویز، حلقهٔ 1px، سایهٔ curl و نوار 40px در بالا-چپ (دوره) / بالا-راست (جلسه) با دو فیلت مقعر دارد. کارت دوره یک accent تک‌رنگ `--c2` دارد که از `centers.json` (مرکز اول) می‌آید؛ کارت جلسه accent تک‌رنگ خودش را از `--session-accent` محلی هر دوره می‌گیرد. گرادیان accent ممنوع است.
- محتوای آموزشی موجود را بدون درخواست کاربر بازنویسی یا حذف نکن.
- Secret را چاپ یا Commit نکن.

## گزارش پایان کار

- دقیقاً بگو چه چیزی اجرا شد و چه چیزی اجرا نشد؛ تستی که اجرا نشده را موفق اعلام نکن.
- فهرست فایل‌های تغییر‌یافته و مخزن هرکدام را بده.
