# IMPLEMENTATION_PLAN.md

مرجع مراحل: بخش ۱۴ سند `daneshjoy-platform-architecture-v5.md`. این فایل وضعیت را نگه می‌دارد.

## وضعیت فعلی

- مرحله ۰ (Audit) انجام شد (فقط‌خواندنی)؛ گزارش تعارض‌ها و تصمیم‌ها در همین فایل و سند معماری ثبت شده است.
- هفت دورهٔ کاتالوگ (چهار دوره در `shahed`، سه دوره در `jd-sharif`) با `status: "published"`. هر هفت دوره اکنون `package.json` و اسکریپت Build دارند؛ از جمله `electric-electronic-circuits`، `machine-learning` و `deep-learning` که دیگر scaffold نیستند.
- `ai-bme-intro`: ده جلسهٔ واقعی Markdown، راهنمای کد، شش فایل پایتون، سه نوت‌بوک و آزمایشگاه HTML (`search_lab.html`) وارد شد؛ `course.json` بازنویسی شد و `npm run build` سبز است.
- `english-for-bme`: ۱۲ جلسه وارد شد — ده واحد Markdown انگلیسی (LTR با `pageClass: en-lesson`)، واحد نگارش آکادمیک، و جلسهٔ HTML فلش‌کارت. `scripts/build-vocab.mjs` دادهٔ ۱۳۲ واژه را از جدول «New Vocabulary» همان واحدها می‌سازد و Plugin Build آن را بدون `fetch` تزریق می‌کند؛ `npm run check:html` و `npm run build` سبز هستند.
- `deep-learning`: درس آماده‌سازی محیط محلی با پشتیبانی GPU (`kind: "setup"`)، ۱۵ جلسهٔ HTML بر پایهٔ نوت‌بوک‌های اجرایی با خروجی‌های حفظ‌شده (متن، جدول و تصویرهای PNG) و کارت کدهای دوره (`kind: "guide"`، راهنمای uv/Jupyter) وارد شد؛ محیط اجرا به دو محیط جداگانه تفکیک شد: محیط اصلی `DL` با `requirements.txt` برای جلسه‌های ۱ تا ۱۴ و محیط Hugging Face `DL-HF` با `.venv-hf` و `requirements-hf.txt` برای جلسهٔ ۱۵؛ مستندات `Docs` (فایل‌های ۰۲ تا ۰۸) و تصاویر مرتبط در جلسه‌ها قرار گرفتند؛ `npm run check:html`، `npm run check:code` و `npm run build` سبز هستند.
- پایلوت Stage 2 در `python-for-datascience`: VitePress 1.6.4 Markdown-first با KaTeX، Shiki (Copy/Line Number)، Mermaid، Chart.js، کامپوننت‌های `Video` (Aparat آنلاین)، `Quiz`، `Ltr`، `HtmlLesson`، RTL با `postcss-rtlcss`، و دو جلسهٔ نمونه. `npm ci`، `npm run check:html` و `npm run build` سبز؛ فرمول خراب عمداً Build را می‌شکند؛ Sanitizer Allowlist (parse5) در Build اجرا می‌شود و `parse5` در Bundle کلاینت نیست؛ سه مسیر پایلوت با `vitepress preview` کد ۲۰۰ دادند.
- Prototype سایت اصلی: `website/index.html` (سه کارت: دوره‌ها → `/courses/`، درباره من، ارتباط با من)، `about.html`، `contact.html`؛ تم روشن/تیره و زبان fa/en با `localStorage`؛ فونت Vazirmatn محلی.
- Prototype Portal: `courses/index.html` با تب «همه دوره‌ها» + یک تب برای هر مرکز، جستجوی سراسری، کارت‌ها، دو زبان، دو تم؛ داده از `data/registry.json` تولیدی (`workspace-tools/build-registry.py`).
- Prototype صفحه دوره: در هفت مخزن `index.html` + `assets/` (CSS/JS/فونت/لوگو/فاوآیکون)؛ داده از `course.json` خودِ مخزن خوانده می‌شود؛ fa/en، دو تم، شمارش جلسه و حالت خالی. هفت فایل HTML/CSS/JS بایت‌یکسان‌اند.
- لوگو: `website/assets/images/` (اصل فایل‌های کاربر + `logo-text.png` ۶۰۰px و `favicon.png` ۶۴px تولیدشده). سایت، Portal و صفحات دوره Header برنددار دارند؛ فاوآیکون در همهٔ صفحات.
- پیش‌نمایش: `python3 workspace-tools/serve.py` (چیدمان نهایی `dist/` با `preview.py`؛ `.git` و `node_modules` سرو نمی‌شوند) و `python3 workspace-tools/check-links.py` برای بررسی لینک‌ها. آخرین اجرا: ۱۲ صفحه، ۹۰ لینک، ۰ خراب.
- استقرار cPanel (نیمهٔ cPanel از مرحلهٔ ۵): پروفایل `website/deploy/cpanel/.htaccess`، اسکریپت `website/orchestrator/package-cpanel.py` و راهنمای `website/docs/deploy/cpanel.md` آماده شد؛ صفحهٔ ۴۰۴ مشترک (`website/404.html`) به خروجی هر دو هاست اضافه شد. آخرین ساخت محلی: `dist-cpanel/daneshjoy-cpanel.zip` با ۱۶۵۶ فایل و هر هفت دورهٔ built؛ `check-links`: ۱۶۳ صفحه، ۲۳۵۴ لینک، ۰ خراب؛ بررسی حساسیت حروف: ۲۳۴۷ ارجاع، ۰ mismatch. تست واقعی بسته روی هاست cPanel/Apache انجام نشده است.
- `course-kit` استخراج نشده (Stage 6)؛ `workspace-tools` بدون Git.

### اجرای پایلوت

```bash
cd python-for-datascience
npm ci
npm run check:html   # Sanitizer و قرارداد Root جلسهٔ HTML
npm run build        # check:html + .vitepress/dist
npm run preview      # http://127.0.0.1:4173/courses/python-for-datascience/
```

خروجی Build از طریق `website/orchestrator/assemble.py` در `dist/` مونتاژ می‌شود (مرحلهٔ ۴)؛ `serve.py` همان ساختار را با Symlink پیش‌نمایش می‌دهد.

## شکاف‌های شناخته‌شده

- Stage 1 (Layout مشترک، CSS Isolation، JS Lifecycle، Display Controls، Full HTML Document) هنوز پیاده نشده؛ پایلوت Stage 2 فقط Markdown + HTML Fragment + Theme را اثبات کرد.
- Display Controls و حالت ارائه در پایلوت VitePress وجود ندارد؛ رفتار ۲۰۰٪ روی Chrome عمدتاً px-based تم پیش‌فرض باید اندازه‌گیری شود.
- CSS/JS مجاور جلسهٔ HTML بارگذاری نمی‌شود؛ API `mount`/`unmount` کار Stage 1 است.
- Plotly نصب نشده و فقط سیاست آن ثبت شده است؛ تا نیاز واقعی به 3D/Heatmap، افزودن آن توصیه نمی‌شود.
- جلسه‌های `ai-bme-intro` با Base Path خودشان Build می‌شوند و در `dist/` مونتاژ می‌شوند (مرحلهٔ ۴ انجام شده).
- Validation فعلی فقط در `build-registry.py` و Portal است؛ تطابق Manifest با فایل واقعی درس و یکتایی `id` هنوز تست خودکار ندارد.
- Prerender بدون JS (الزام §10.3) و تست‌های Fixture بخش ۱۳ برای Portal باقی مانده‌اند.
- CSS/JS هر هفت Landing در مخازن کپی شده است؛ با Stage 6 و استخراج `course-kit` جایگزین می‌شود.
- نسخهٔ بصری (Mermaid، Chart.js، تم تیره، بزرگ‌نمایی) در مرورگر واقعی تست نشده؛ فقط خروجی Build و HTTP بررسی شده است.
- Landing موقت `index.html` همچنان صفحهٔ شاخص دوره است و کنار صفحه‌های ساخته‌شدهٔ VitePress در `dist/` کپی می‌شود (طبق `assemble.py`).

## نیازمند تأیید کاربر

- خلاصهٔ دوره‌ها و عنوان `spr` placeholder یا حدسی است؛ نام انگلیسی مراکز حدسی.
- متن About Me و Contact Me (فعلاً فقط نام و دو ایمیل واقعی است).
- نام فایل لوگوها با ID مرکز یکسان نیست (`Shahed_University.svg`، `jdsharif.svg`).
- دو جلسهٔ «نمونه» در `python-for-datascience` با `status: "published"` ثبت شده‌اند؛ فقط برای پایلوت‌اند و پیش از انتشار واقعی باید جایگزین شوند.

## مراحل

| # | مرحله | معیار پذیرش | وضعیت |
|---|---|---|---|
| ۰ | Audit | گزارش مکتوب؛ هیچ فایل/Branch/Commit تغییر نکرده | ✅ Audit انجام شد (فقط‌خواندنی)؛ فهرست مخازن، تعارض سند با واقعیت و موارد نیازمند تصمیم در «شکاف‌های شناخته‌شده» و «نیازمند تأیید کاربر» ثبت شده است |
| ۱ | Prototype محتوا (Python) | HTML Fragment و Full Document در یک Layout؛ Route/URL Markdown با Placeholder اثبات شود؛ بزرگ‌نمایی و حالت ارائه کار کند | 🟡 HTML Fragment در Layout رندر می‌شود؛ Full Document، JS Lifecycle و Display Controls باقی است |
| ۱a | Prototype صفحه دوره و لینک محلی | `/`، `/courses/` و هر `/courses/<id>/` بدون 404؛ fa/en و دو تم روی همه | ✅ |
| ۱b | Prototype Portal | تست‌های بخش ۱۳ با Fixture پاس می‌شوند | ⬜ |
| ۲ | Build مستقل | Markdown، فرمول، کد، Mermaid، نمودار، ویدیو، Componentها و HTML Wrapper زیر `/courses/<id>/` و آفلاین (به‌جز Aparat) درست کار کنند | 🟡 پایلوت: `npm ci`/`check:html`/`build` سبز، Base Path، Sanitizer، شکست Build روی فرمول خراب، محتوای غنی و HTTP ۲۰۰ تأیید شد؛ ZIP آفلاین، Display Controls و Plotly باقی است |
| ۳ | Website Repo | Orchestrator دو Source را Pin و Build می‌کند | ✅ در واقعیت انجام شده: سایت اصلی (Home/About/Contact/Projects)، Orchestrator و Workflow در `website/`؛ Pin به SHA/Tag همچنان باز است (Refها `main`) |
| ۴ | Unified Assembly | `/`، `/courses/`، `/courses/python-for-datascience/` و تب‌ها با داده واقعی درست‌اند | ✅ `pages.yml` هر هفت دوره را Build، Registry و Assemble می‌کند، `check-links` سبز است و انتشار GitHub Pages فعال است |
| ۵ | دو Hosting Profile | هر دو مقصد URL و محتوای یکسان دارند | 🟡 GitHub Pages فعال است؛ بسته/پروفایل/راهنمای cPanel و `404.html` آماده و محلی تأیید شده؛ تست واقعی روی هاست cPanel/Apache باقی است |
| ۶ | Course Kit و Template | دوره جدید از Template بدون کپی دستی ساخته می‌شود | ⬜ |
| ۷ | توسعه | افزودن مرکز/دوره فقط با ویرایش JSON | ⬜ |

## تصمیم‌های باز (بخش ۱۶)

- Full HTML Document و روش نهایی HTML Compiler؛ CSS Isolation و API `mount`/`unmount` — Stage 1.
- رفتار Display Controls (۲۰۰٪ و Presentation) روی Chrome عمدتاً px-based تم پیش‌فرض VitePress 1.6.4 — Stage 1/2.
- نیاز واقعی به Plotly و بودجهٔ Chunk آن — فقط با درس واقعی.
- توزیع `course-kit` (npm عمومی، GitHub Packages یا Git Tag) و زمان استخراج Theme/Componentها — Stage 6.
- بررسی VitePress 2 Alpha فقط برای RTL بومی و `base: './'`؛ Production تا تأیید روی 1.6.4 می‌ماند.
- روش Pin/Checkout و مدیریت Secret — Stage 3/4.
- Artifact، 404 و Redirect — Stage 5: پروفایل cPanel، `404.html` و بسته‌بندی ZIP انجام شد؛ تست واقعی cPanel/Apache باقی است.
- SSG کارت‌ها همراه Tab/Search سمت کلاینت — Stage 1b.
- کیفیت جستجوی فارسی (Substring یا کتابخانه) — Stage 1b.
- محل نگهداری Cover و لوگوی مراکز — Stage 1b.
- Schema نهایی `registry.json` و Fixture — Stage 1b.

**پاسخ‌داده‌شده در پایلوت:** VitePress 1.6.4 + Markdown-first؛ `file` نسبت به `docs/`؛ `cleanUrls: false` و URL `/lessons/<file>.html`؛ RTL با `dir: 'rtl'` + `postcss-rtlcss` (Prefix‌های `:where([dir])` و Ignore برای KaTeX/کد)؛ KaTeX با `@mdit/plugin-katex@0.25.2`؛ Mermaid/Chart.js با Import پویا؛ Aparat آنلاین‌محور؛ HTML Fragment با Entry Markdown و Sanitize.
