# Daneshjoy Platform — Architecture Specification (v5)

> معماری مرجع اکوسیستم Daneshjoy
> مدل: Multi-Repository Source + Unified Static Deployment
> مخاطب اصلی این سند: AI Harness (Claude Code، Codex، OpenCode) و توسعه‌دهنده انسانی
> وضعیت: تصمیم‌های سطح بالا تأیید شده‌اند؛ جزئیات فنی باید در Prototype اعتبارسنجی شوند.

---

## 0. راهنمای اجرا برای Agent

1. این سند را کامل بخوان، سپس `AGENTS.md` همان Repository را بخوان.
2. اجرا از «مرحله صفر — Audit» شروع می‌شود (فقط خواندن؛ بدون تغییر فایل، نصب پکیج، Branch، Commit یا Push).
3. هر مرحله فقط با تأیید صریح کاربر شروع می‌شود و با «معیار پذیرش» همان مرحله بسته می‌شود (بخش ۱۴).
4. تعارض بین این سند و وضعیت واقعی Repositoryها را گزارش کن؛ بی‌صدا یکی را انتخاب نکن.
5. هر چیزی که در بخش ۱۶ «باید در Prototype تعیین شود» آمده، پیش از پیاده‌سازی نهایی با Prototype اثبات شود.

## 1. چشم‌انداز و الزامات

هدف، یک اکوسیستم وب چندبخشی برای `daneshjoy.ir` یا `daneshjoy.github.io` است. سایت اصلی، دوره‌ها، پروژه‌ها، مقالات و بخش‌های آینده از نظر Source مستقل‌اند، اما در زمان انتشار به **یک وب‌سایت Static یکپارچه** تبدیل می‌شوند.

الزامات:

- سایت اصلی در ریشه دامنه و هر بخش زیر مسیر ثابت خودش قرار دارد.
- هر بخش و هر دوره Repository، تاریخچه Git و چرخه Build/Test مستقل دارد.
- جلسه دوره می‌تواند Markdown، HTML Fragment یا Full HTML Document باشد و همه در Layout و Theme مشترک نمایش داده می‌شوند.
- خروجی نهایی Static است: یک خروجی برای GitHub Pages و یک خروجی برای cPanel؛ مهاجرت بین Hostingها نباید محتوا یا URLهای عمومی را تغییر دهد.
- بدون Backend و Database قابل ارائه است.
- وابستگی‌های ضروری در Build محلی Bundle می‌شوند؛ هیچ وابستگی اجباری به CDN یا API آنلاین وجود ندارد.
- هر دوره به‌صورت مستقل و آفلاین (ZIP) قابل اجرا در کلاس است.
- همه صفحات (Portal و دوره‌ها) روی موبایل، تبلت و دسکتاپ خوب کار می‌کنند و برای ارائه با پروژکتور قابلیت بزرگ‌نمایی و تغییر نمایش دارند (بخش ۱۲).
- دوره‌ها در Portal به‌صورت کارت و با تفکیک **مرکز ارائه‌دهنده** نمایش داده می‌شوند و افزودن مرکز یا انتساب دوره به مرکز بدون تغییر کد انجام می‌شود (بخش ۱۰).

## 2. تصمیم‌های قطعی معماری

| بخش | تصمیم |
|---|---|
| مدل مخازن | Multi-Repository؛ هر بخش Repository مستقل |
| مدل انتشار | Unified Static Deployment |
| سایت اصلی | Repository `website`؛ Home و Orchestration |
| Course Portal | Repository `courses`؛ شامل `centers.json` |
| دوره‌ها | هر دوره Repository مستقل |
| کتابخانه مشترک | `course-kit`؛ پس از Prototype استخراج می‌شود |
| سایت‌ساز و UI | VitePress 1.6.4 + Vue 3 |
| فرمت محتوا | Markdown (فرمت اصلی) و HTML (Fragment و Full Document) |
| محتوای غنی | KaTeX، Shiki، Mermaid، Chart.js؛ Plotly فقط برای نمودارهای پیشرفته و به‌صورت Lazy |
| نمایش HTML | در Layout مشترک؛ iframe پیش‌فرض نیست |
| پردازش HTML | HTML Lesson Compiler در زمان Build |
| Manifest دوره | `course.json` |
| مراکز | `courses/data/centers.json`؛ مرجع یکتای تب‌های Portal |
| مسیرهای عمومی | پایدار و مستقل از Hosting |
| Build | مستقل برای هر Repository؛ Build نهایی از `website` |
| مقصدها | GitHub Pages و cPanel |
| آفلاین | ZIP مستقل هر دوره |
| زبان | فارسی (RTL) پیش‌فرض؛ انگلیسی (LTR) اختیاری |
| Backend/Database | خارج از محدوده |

**اصل معماری:** Source مستقل، مسیر عمومی پایدار، خروجی یکپارچه، Hosting قابل تعویض.

## 3. Workspace محلی

پوشه Workspace فقط محل نگهداری Repositoryهاست و خودش Git Repository نیست.

```text
daneshjoy-workspace/
├── AGENTS.md
├── ARCHITECTURE.md
├── IMPLEMENTATION_PLAN.md
├── website/          # Git مستقل؛ سایت اصلی و Orchestrator
├── courses/          # Git مستقل؛ Course Portal + centers.json
├── python/           # Git مستقل؛ دوره Python
├── machine-learning/ # Git مستقل
├── deep-learning/    # Git مستقل
├── course-kit/       # Git مستقل؛ پس از Prototype
└── workspace-tools/  # ابزارهای محلی؛ در شروع بدون Git
```

قواعد:

- هر پوشه پروژه `.git` مستقل دارد؛ Workspace root ندارد.
- Git Submodule استفاده نمی‌شود و Repositoryها داخل هم Clone نمی‌شوند.
- هیچ دستور Git در Workspace root اجرا نمی‌شود (مگر تشخیص ساختار با اطمینان از نبود `.git`).
- هر عملیات Git از داخل Git root دقیق همان Repository اجرا می‌شود.
- تغییر یک Repository نباید Source Repository دیگر را تغییر دهد.

### 3.1 نام Repository سایت اصلی در GitHub

برای آدرس `https://daneshjoy.github.io/` باید Remote با نام دقیق `daneshjoy.github.io` باشد؛ نام پوشه محلی می‌تواند `website/` بماند. با نام `website` سایت به‌صورت Project Site زیر `/website/` منتشر می‌شود که برای ریشه مناسب نیست. در cPanel نام Repository بی‌اثر است.

## 4. معماری URL عمومی

| بخش | مسیر |
|---|---|
| Home | `/` |
| Course Portal | `/courses/` |
| نمای یک مرکز در Portal | `/courses/?center=<id>` |
| Python | `/courses/python/` |
| Machine Learning | `/courses/machine-learning/` |
| Deep Learning | `/courses/deep-learning/` |
| Projects / Articles / About | `/projects/` ، `/articles/` ، `/about/` |

- Hostname فقط در `daneshjoy.ir` و `daneshjoy.github.io` فرق دارد؛ مسیرها یکسان‌اند.
- URL دوره **هرگز** به مرکز وابسته نیست (`/courses/python/` نه `/courses/shahed/python/`)؛ چون یک دوره ممکن است در چند مرکز ارائه شود یا مرکزش عوض شود.
- لینک‌های داخلی از یک قرارداد URL مرکزی یا root-relative استفاده می‌کنند؛ فرض Hosting یا دامنه در لینک‌ها ممنوع است.

## 5. تفکیک مسئولیت Repositoryها

### 5.1 `website`

Home و بخش‌های عمومی؛ Header/Footer/Navigation سطح سایت؛ فایل پیکربندی بخش‌ها و مسیرها؛ Orchestration (Checkout، Build، Assemble، اعتبارسنجی، انتشار). سورس جلسات دوره‌ها را نگه نمی‌دارد و دستی کپی نمی‌کند.

### 5.2 `courses` — Course Portal

- صفحه کارت‌ها، تب مراکز، جستجو و فیلتر (بخش ۱۰).
- مالک `data/centers.json`.
- دریافت Registry تجمیع‌شده در زمان Build.
- Build مستقل با Base Path برابر `/courses/`.

### 5.3 Repository هر دوره

محتوای جلسات؛ `course.json` (شامل مرکز/مراکز دوره)؛ Assetها و کامپوننت‌های اختصاصی؛ وابستگی نسخه‌بندی‌شده به `course-kit`؛ Build و تست مستقل با Base Path نهایی (مثلاً `/courses/python/`)؛ ZIP آفلاین.

### 5.4 `course-kit`

Theme، Layout و Components مشترک؛ Content Renderer و HTML Lesson Compiler؛ قرارداد CSS/JS جلسه؛ Navigation؛ **Display Controls** (بخش ۱۲)؛ ابزارهای Validation (از جمله Schema مشترک `course.json`)؛ دستورالعمل مرجع Agentها. پس از اثبات نیاز در Prototype استخراج می‌شود، نه زودتر.

### 5.5 بخش‌های آینده

`projects` و `articles` Repository مستقل خواهند داشت؛ افزودن آن‌ها ساختار دوره‌ها را تغییر نمی‌دهد. هر بخش قرارداد Build و خروجی مشخص دارد.

## 6. Unified Static Deployment

### مرحله A — Build مستقل Sourceها

هر Repository با نسخه مشخص ابزار و Dependencyهای قفل‌شده Build می‌شود و خروجی مستقل و قابل شناسایی (مثلاً `.output/`) دارد. هر Source با Base Path نهایی خود Build می‌شود:

| Source | Base Path |
|---|---|
| Website | `/` |
| Courses Portal | `/courses/` |
| هر دوره | `/courses/<course-id>/` |
| Projects / Articles | `/projects/` ، `/articles/` |

### مرحله B — Assemble

Orchestrator در `website`: (۱) Commit/Tag مشخص هر Source را Checkout می‌کند؛ (۲) نسخه Node و Package Manager را کنترل می‌کند؛ (۳) Dependencyها را نصب می‌کند؛ (۴) `course.json` دوره‌ها را جمع و `registry.json` می‌سازد (بخش ۹)؛ (۵) هر Source را با Base Path نهایی Build می‌کند؛ (۶) خروجی‌ها را بدون برخورد Namespace در `dist/` می‌چیند؛ (۷) ساختار و لینک‌ها را اعتبارسنجی می‌کند؛ (۸) Artifact مقصد را آماده می‌کند.

```text
dist/
├── index.html
├── assets/
├── courses/
│   ├── index.html        # Portal
│   ├── assets/
│   ├── python/
│   └── machine-learning/
├── projects/
├── articles/
└── about/
```

### 6.1 جلوگیری از برخورد Assetها

- Assetهای هر بخش داخل مسیر همان بخش می‌مانند؛ پوشه عمومی مشترک با نام‌های تکراری ممنوع است.
- مسیرهای `/assets/...` باید با Base Path سازگار باشند؛ نام فایل‌های CSS، فونت و تصویر در Build نهایی آزمایش می‌شود.
- `index.html` بخش‌ها روی هم نوشته نمی‌شوند.

### 6.2 بازتولیدپذیری

برای هر انتشار ثبت می‌شود: Commit/Tag هر Repository، نسخه Node و Package Manager، Lockfileها، Build Target، Base Pathها، و زمان و نتیجه تست‌ها. Sourceها با SHA یا Tag Pin می‌شوند؛ Branch شناور (مانند `main`) تنها مرجع انتشار نیست.

## 7. انعطاف Hosting

**GitHub Pages:** Repository نهایی `daneshjoy.github.io`؛ انتشار `dist/` با GitHub Actions؛ `CNAME` فقط در Artifact همین مقصد؛ Repositoryهای دوره Pages canonical ندارند (Preview مستقل با URL غیرcanonical مجاز است).

**cPanel:** همان ساختار در `public_html/` به‌صورت ZIP/Artifact؛ بدون نیاز به Node، Python، Database یا Process دائمی روی سرور؛ اگر `cleanUrls` استفاده شود، Rewrite/Fallback روی Apache واقعی آزمایش شود؛ `.htaccess` فقط در Profile cPanel؛ `CNAME` در خروجی cPanel نباشد.

**قاعده:** Build Target فقط مسیر و Packaging را تعیین می‌کند؛ محتوای Markdown/HTML و URLهای داخلی بین Hostingها یکسان می‌ماند.

## 8. Trigger و هماهنگی انتشار

شروع ساده و قابل اعتماد: اجرای دستی Workflow از `website`، اجرای زمان‌بندی‌شده برای بررسی تغییر Sourceها، Pin کردن SHA/Tag، و ثبت Manifest انتشار. بعداً `repository_dispatch` یا GitHub App برای Trigger خودکار.

- Repositoryهای Public: Checkout ساده؛ Private: Token یا GitHub App با حداقل مجوز.
- Secretها در Source، Log یا Artifact عمومی نمی‌آیند.
- Deploy به GitHub Pages و Upload به cPanel دو Job/Workflow مجزا با حداقل مجوزند.

## 9. Registry دوره‌ها

Portal برای نمایش کاتالوگ نباید در Browser از چند Repository Fetch زنده کند.

- هر دوره `course.json` را در Source نگه می‌دارد.
- Orchestrator در زمان Build از Commitهای Pin‌شده `course.json`ها را جمع می‌کند و با `courses/data/centers.json` **Validate** و ادغام می‌کند.
- خروجی `registry.json` (تولیدی؛ Commit نمی‌شود) ورودی Build Portal است و به‌صورت Static در Bundle قرار می‌گیرد.
- لینک هر دوره همیشه URL canonical آن (`/courses/<id>/`) است.
- در توسعه محلی بدون Orchestrator، Portal از `courses/data/fixtures/` (دوره‌های نمونه) استفاده می‌کند.

### 9.1 قواعد Validation (Build در صورت نقض شکست می‌خورد)

- `id` دوره یکتا، kebab-case و برابر نام پوشه/مسیر عمومی؛ بعد از انتشار تغییر نمی‌کند.
- هر دوره حداقل یک مرکز دارد و هر مقدار `centers` باید در `centers.json` موجود باشد (پیام خطا نام دوره و ID نامعتبر را بگوید).
- `id` مراکز یکتا و پایدار است (بخش ۱۰.۱).
- فیلدهای `title` و `summary` دست‌کم برای `defaultLocale` پر باشند.
- `status: "draft"` دوره‌ها در Build نهایی production به Registry نمی‌روند.

## 10. Course Portal: مراکز، کارت‌ها، تب‌ها و جستجو

### 10.1 فایل مراکز — `courses/data/centers.json`

مرجع یکتای مراکز؛ تب‌های Portal فقط از روی همین فایل ساخته می‌شوند (هیچ نام مرکزی در کد Hardcode نیست).

```json
{
  "schemaVersion": 1,
  "centers": [
    {
      "id": "shahed",
      "title": { "fa": "دانشگاه شاهد", "en": "Shahed University" },
      "shortTitle": { "fa": "شاهد", "en": "Shahed" },
      "order": 10,
      "color": "#0f766e",
      "logo": "centers/shahed.svg",
      "hideWhenEmpty": true
    },
    {
      "id": "acecr-sharif",
      "title": { "fa": "جهاد دانشگاهی صنعتی شریف", "en": "ACECR – Sharif University of Technology" },
      "shortTitle": { "fa": "جهاد شریف", "en": "ACECR Sharif" },
      "order": 20,
      "color": "#1d4ed8",
      "logo": "centers/acecr-sharif.svg",
      "hideWhenEmpty": true
    }
  ]
}
```

قواعد: `id` فقط حروف کوچک انگلیسی، عدد و خط تیره، و بعد از انتشار **تغییر نمی‌کند** (در URL و `course.json` استفاده می‌شود)؛ `order` ترتیب تب‌ها؛ `logo` و `color` اختیاری؛ نام انگلیسی مراکز قابل ویرایش است و باید با کاربر تأیید شود.

### 10.2 انتساب دوره به مرکز — در `course.json`

```json
{
  "schemaVersion": 1,
  "id": "python",
  "title": { "fa": "آموزش پایتون", "en": "Python Programming" },
  "summary": { "fa": "مبانی برنامه‌نویسی با پایتون", "en": "Python programming fundamentals" },
  "centers": ["shahed"],
  "tags": ["python", "programming"],
  "level": "beginner",
  "cover": "assets/cover.webp",
  "status": "published",
  "order": 10,
  "defaultLocale": "fa",
  "locales": ["fa", "en"],
  "lessons": []
}
```

- `centers` آرایه است: یک دوره می‌تواند در چند مرکز نمایش داده شود (در هر دو تب ظاهر می‌شود و روی کارت هر دو Badge دارد).
- فیلدهای جدید نسبت به نسخه قبلی: `summary`، `centers`، `tags`، `level`، `cover`، `status`، `order`. فیلدهای اختیاری مقدار پیش‌فرض دارند؛ فقط `id`، `title`، `centers` و `lessons` الزامی‌اند.
- Schema در `course-kit` نگه‌داری می‌شود و هر دوره آن را در Build خودش هم Validate می‌کند.

### 10.3 رفتار صفحه `/courses/`

- ساختار صفحه: عنوان ← نوار جستجو ← تب‌ها ← شبکه کارت‌ها.
- تب‌ها: «همه دوره‌ها» (پیش‌فرض و اولین تب) + یک تب برای هر مرکز در `centers.json` به ترتیب `order`؛ روی هر تب تعداد دوره‌ها نمایش داده می‌شود.
- مرکزی که دوره ندارد و `hideWhenEmpty: true` دارد، تبی ندارد؛ با اولین دوره‌اش تب خودکار ظاهر می‌شود.
- **جستجو سراسری است:** با تایپ عبارت، همه دوره‌ها (فارغ از تب فعلی) جستجو می‌شوند؛ تب‌ها تعداد نتایج هر مرکز را نشان می‌دهند و انتخاب تب، نتایج را به همان مرکز محدود می‌کند. روی کارت نتایج، Badge مرکز همیشه دیده می‌شود.
- جستجو روی: عنوان (fa/en)، خلاصه، Tagها، نام مراکز. نرمال‌سازی فارسی: یکسان‌سازی «ي/ی» و «ك/ک»، حذف اعراب و نیم‌فاصله، تبدیل ارقام فارسی/عربی به لاتین، و Case-insensitive برای انگلیسی. در ابتدا جستجوی ساده Substring کافی است؛ کتابخانه (مثل MiniSearch) فقط اگر لازم شد و فقط Bundle محلی.
- وضعیت در URL نگهداری می‌شود: `/courses/?center=shahed&q=پایتون` (قابل Bookmark و اشتراک). مقدار `center` نامعتبر به «همه» برمی‌گردد.
- Prerender: همه کارت‌ها در HTML تولیدشده (SSG) هستند؛ بدون JavaScript هم فهرست «همه دوره‌ها» دیده می‌شود و Tab/Search فقط Progressive Enhancement است.
- حالت‌های خالی: «دوره‌ای در این مرکز نیست» و «نتیجه‌ای برای جستجو پیدا نشد» با دکمه پاک‌کردن جستجو.
- اختیاری و بعداً: فیلتر Tag و Level، و صفحه پیش‌رندرشده هر مرکز.

### 10.4 کارت دوره

کل کارت یک لینک واحد به `/courses/<id>/` است. محتوا: تصویر Cover (با Placeholder در نبودن)، عنوان، خلاصه (حداکثر ۳ خط)، Badge مراکز (نام کوتاه + رنگ)، Tagها، سطح، تعداد جلسات، نشان زبان‌ها (FA/EN). اگر ZIP آفلاین موجود باشد، لینک جداگانه دانلود روی کارت می‌تواند اضافه شود.

- شبکه Responsive با CSS Grid: `repeat(auto-fill, minmax(min(100%, 16rem), 1fr))`؛ موبایل ۱ ستون، تبلت ۲، دسکتاپ ۳ تا ۴.
- Focus واضح، هدف لمسی حداقل ۴۴px، و مقدار `alt` برای تصاویر.

### 10.5 دسترس‌پذیری تب‌ها

الگوی ARIA: `role="tablist"`، `tab`، `tabpanel` با `aria-selected` و `aria-controls`؛ جابه‌جایی با کلیدهای جهت‌دار (در RTL جهت‌ها معکوس منطقی شوند)، `Home`/`End`، و Tab key روی تب فعال؛ اعلان تعداد نتایج با `aria-live="polite"`.

### 10.6 تغییر مراکز بدون کد

- **افزودن مرکز:** یک آیتم در `centers.json` ← Build مجدد ← تب جدید.
- **انتساب دوره:** افزودن/ویرایش `centers` در `course.json` همان دوره.
- **حذف مرکز:** فقط وقتی هیچ دوره‌ای به آن ارجاع ندارد (Validation در غیر این صورت شکست می‌خورد).
- تغییر `centers.json` فقط Build `courses` را لازم دارد؛ تغییر `course.json` فقط Registry و Portal را دوباره می‌سازد، نه Build کل دوره را.

## 11. معماری محتوای هر دوره

### 11.1 ساختار نمونه

پیاده‌سازی‌شده در پایلوت `python-for-datascience` (VitePress 1.6.4):

```text
python-for-datascience/
├── docs/                         # srcDir
│   ├── index.md                  # صفحهٔ دوره
│   ├── lessons/
│   │   ├── 00-sample-showcase.md
│   │   ├── 00-html-sample.md     # Entry؛ فقط <HtmlLesson id="00-html-sample" />
│   │   └── html/
│   │       └── 00-html-sample.html   # Source خام HTML؛ Route نیست
│   └── assets/                   # Assetهای درس
│       └── images/
├── .vitepress/
│   ├── config.mts
│   └── theme/
│       ├── index.ts
│       ├── components/           # Mermaid, ChartJs, Video, Quiz, Ltr, HtmlLesson
│       └── styles/custom.css
├── course.json
├── package.json
├── package-lock.json
├── scripts/
└── AGENTS.md
```

- هر دوره Build و Lockfile مستقل دارد؛ Sourceهای مشترک بعداً از `course-kit` نسخه‌بندی می‌شوند، نه با کپی.
- Source خام HTML در `docs/lessons/html/` می‌ماند تا با Route تولیدشدهٔ `lessons/<id>.html` برخورد نکند.

### 11.2 Manifest

`course.json` مرجع اطلاعات دوره (بخش ۱۰.۲) و ترتیب جلسات است. هر Lesson شناسه پایدار، عنوان، فایل و فرمت صریح دارد. `file` نسبت به `docs/` (یعنی `srcDir`) است:

```json
"lessons": [
  { "id": "01-introduction", "title": { "fa": "مقدمه", "en": "Introduction" },
    "file": "lessons/01-introduction.md", "format": "markdown" },
  { "id": "02-variables", "title": { "fa": "متغیرها", "en": "Variables" },
    "file": "lessons/02-variables.md", "format": "html", "htmlMode": "fragment" }
]
```

- برای جلسهٔ HTML، `file` همان Entry Markdown است که `<HtmlLesson id="…" />` را رندر می‌کند؛ Source خام در `docs/lessons/html/<id>.html` است و `format`/`htmlMode` نوع آن را مشخص می‌کند.
- `id` پایدار و یکتا در کل دوره است؛ Route عمومی از `file` ساخته می‌شود: `lessons/01-introduction.md` با `cleanUrls: false` به `/courses/<course-id>/lessons/01-introduction.html` می‌رسد.

### 11.3 Markdown و HTML

- Markdown فرمت اصلی و از Pipeline VitePress عبور می‌کند؛ همهٔ قابلیت‌های Markdown (KaTeX، Shiki، Mermaid، Container، Vue Component) فقط در همین مسیر فعال‌اند.
- HTML خام داخل Markdown توسط markdown-it عبور می‌کند اما Pluginهای Markdown روی آن اجرا نمی‌شوند؛ برای محتوای پیشرفته (فرمول، نمودار، ویدیو) از Component استفاده شود.
- HTML Fragment فقط محتوای جلسه است؛ Entry آن یک صفحهٔ Markdown با `<HtmlLesson>` است. Full HTML Document را Compiler Parse و به قرارداد داخلی Lesson تبدیل می‌کند.
- هر سه نوع در Layout مشترک نمایش داده می‌شوند؛ iframe فقط برای محتوای نیازمند ایزولاسیون واقعی.
- `v-html` راهکار اجرای Script نیست. یک Allowlist Sanitizer (parse5) در زمان Build روی Fragment اجرا می‌شود: فقط Element/Attribute مجاز می‌مانند؛ `script`، `iframe`، `srcdoc`، `on*`، `javascript:`، `xlink:*` و URL خارجی در `src` حذف می‌شوند. خروجی Sanitize‌شده در SSR و Client یکسان است و `parse5` در Bundle کلاینت نمی‌آید. تخطی از قرارداد «یک Root با کلاس `l-lesson`» با `npm run check:html` Build را می‌شکند.
- ویدیوی Aparat آنلاین‌محور است: Click-to-load، 16:9، Lazy، با یادداشت صریح و لینک جایگزین؛ در ZIP آفلاین نمایش داده نمی‌شود.

### 11.4 CSS و JavaScript اختصاصی

- CSS جلسه Scoped یا Namespace شده است؛ Selector سراسری بدون استثنای مستند ممنوع.
- JavaScript جلسه API `mount(root, context)` و `unmount(root, context)` دارد؛ Listener، Timer و Observer هنگام خروج آزاد می‌شوند و دسترسی DOM به Root همان Lesson محدود است.
- HTML/JS ناشناس در همان Origin قابل اعتماد نیست؛ ایزوله یا رد می‌شود.
- وابستگی‌های ضروری محلی و Bundle‌شدنی‌اند.
- محتوای جلسه باید با مقیاس‌دهی نمایش (بخش ۱۲) سازگار باشد: اندازه‌ها با `rem`/`em`/`clamp()` و بدون عرض/ارتفاع ثابت پیکسلی برای متن و کانتینرها.

### 11.5 محتوای غنی (پایلوت VitePress 1.6.4)

| قابلیت | پیاده‌سازی | نکته |
|---|---|---|
| ریاضی | `@mdit/plugin-katex@0.25.2` + `katex@0.16.47` | `$...$` و `$$...$$`؛ Plugin خطا را به `.katex-error` تبدیل می‌کند، بنابراین یک Wrapper روی Ruleهای `math_inline`/`math_block` فرمول خراب را به خطای Build تبدیل می‌کند؛ CSS محلی Bundle می‌شود |
| کد | Shiki داخلی VitePress | Copy Button، `:line-numbers`، Highlight خط `{n}`، دو تم؛ بدون وابستگی اضافه |
| نمودار جریان | Fence Rule کوچک + `Mermaid.vue` با Import پویا | `mermaid@12` فقط در صفحه‌ای که Diagram دارد بارگذاری می‌شود؛ تم روشن/تیره |
| نمودار داده | `ChartJs.vue` با `chart.js/auto` و Import پویا | RTL در Legend/Tooltip؛ `ResizeObserver`؛ خلاصهٔ متنی برای دسترس‌پذیری |
| نمودار پیشرفته | `PlotlyChart.vue` (تعویق‌افتاده) | فقط اگر درس واقعی به 3D/Heatmap نیاز داشت؛ Chunk جدا و Lazy |
| ویدیو | `Video.vue` (Aparat) | آنلاین‌محور؛ Click-to-load؛ بدون وابستگی در Bundle |
| Note/Warning/Example/Exercise | Containerهای داخلی `::: tip` / `::: warning` / `::: details` | Example/Exercise فعلاً با همان Containerها؛ Component جدا فقط در صورت نیاز |
| تعامل | `Quiz.vue` | بدون ذخیره‌سازی؛ دسترس‌پذیر با کیبورد؛ `<noscript>` |

- قاعدهٔ Lazy: Mermaid/Chart.js/Plotly نباید در صفحهٔ بدون همان Component در Network دیده شوند.
- اندازهٔ Chunkها در گزارش Build ثبت می‌شود؛ اضافه‌شدن Plotly نیازمند تأیید و بودجهٔ حجم است.

## 12. تجربه کاربری: Responsive، بزرگ‌نمایی و حالت ارائه

اعمال برای Portal، دوره‌ها و Home؛ پیاده‌سازی مشترک در `course-kit` (و تا قبل از استخراج، در Prototype Python و `courses`).

### 12.1 Responsive

- Mobile-first؛ Breakpointهای پیشنهادی: ≤ 640px (موبایل)، 641–1024px (تبلت)، ≥ 1025px (دسکتاپ)؛ طراحی بر اساس محتوا و `clamp()` است نه فقط عرض دستگاه.
- `<meta name="viewport" content="width=device-width, initial-scale=1">`؛ **غیرفعال‌کردن Zoom مرورگر (`user-scalable=no`) ممنوع است.**
- Navigation جلسات: روی دسکتاپ Sidebar؛ روی موبایل و تبلت Drawer قابل بازشدن؛ تب‌های مراکز روی عرض کم، افقی Scroll‌پذیر با Scroll-snap و نشانگر ادامه (یا تبدیل به Select).
- جدول، کد و فرمول داخل کانتینر `overflow-x: auto` Scroll می‌شوند؛ Scroll افقی کل صفحه ممنوع است.
- Logical CSS Properties (`margin-inline`، `padding-block`، …) و `dir` صحیح؛ کد و فرمول همیشه LTR.
- RTL در VitePress 1.6.4 آزمایشی است: `dir: 'rtl'` + `postcss-rtlcss` در حالت `combined` با Prefixهای `:where([dir="ltr"])` و `:where([dir="rtl"])`. Propertyهای منطقی دست نمی‌خورند؛ استثناهای فیزیکی (کارت flat-paper) با `/*rtl:begin:ignore*/` علامت می‌خورند تا دوبار Flip نشوند.
- کد، KaTeX و Mermaid با `direction: ltr` و `unicode-bidi: isolate` ایزوله می‌شوند؛ اصطلاح انگلیسی داخل متن فارسی با `<bdi>` یا `<Ltr>`.
- فرمول Display و جدول عریض فقط داخل Wrapper خودشان Scroll می‌شوند؛ صفحه Scroll افقی نمی‌گیرد.
- فونت‌ها و Assetها محلی؛ تصاویر `max-width: 100%` و Lazy.
- Print CSS برای جلسات.

### 12.2 Display Controls (کنترل نمایش)

یک پنل/دکمه ثابت و کم‌مزاحمت (و کلیدهای میانبر) در همه صفحات:

| کنترل | رفتار |
|---|---|
| بزرگ‌نمایی متن/رابط | مقیاس ۸۰٪ تا ۲۰۰٪ در گام‌های ۱۰٪ با CSS Variable مثل `--ui-scale` روی `font-size` ریشه (همه اندازه‌ها بر پایه `rem`)؛ دکمه‌های +، −، بازنشانی؛ میانبر `+`، `-`، `0` |
| حالت ارائه (Projector) | یک Preset: فونت بزرگ‌تر، کنتراست بالا، مخفی‌شدن Sidebar و عناصر اضافی، عرض محتوای بیشتر؛ ورود/خروج با دکمه و میانبر `P` |
| عرض محتوا | باریک / عادی / عریض |
| پوسته | روشن / تیره / کنتراست بالا |
| تمام‌صفحه | Fullscreen API؛ میانبر `F` |

- انتخاب‌ها در `localStorage` ذخیره می‌شود (همیشه با try/catch؛ نبودن مقدار ذخیره‌شده نباید صفحه را خراب کند). مقدار پیش‌فرض بدون ذخیره: ۱۰۰٪ و پوسته مطابق `prefers-color-scheme`.
- میانبرها هنگام تایپ در Input/Textarea/Select غیرفعال‌اند و با کلیدهای مرورگر/افزونه تداخل نمی‌کنند.
- Display Controls بخشی از Bundle هر دوره است؛ در ZIP آفلاین بدون Portal یا شبکه کار می‌کند.
- **در VitePress 1.6.4:** `--ui-scale` روی `font-size` ریشه، محتوای rem-based را مقیاس می‌دهد؛ Chrome تم پیش‌فرض عمدتاً px-based است. رفتار ۲۰۰٪ و Presentation باید در Prototype اندازه‌گیری و در صورت نیاز Override شود (بخش ۱۶).
- **Presentation Mode فقط یک Preset نمایش است، نه سیستم اسلاید**؛ Study Mode و Presentation Mode برای Markdown و HTML یکسان‌اند و جلسه‌ها را نمی‌شکنند.
- ضرورتی به Slide Mode جدا نیست و پیچیدگی اضافه نمی‌کند.

### 12.3 معیارهای کیفیت نمایش

- در بزرگ‌نمایی ۲۰۰٪ هیچ محتوایی بریده یا غیرقابل دسترس نمی‌شود و Scroll افقی صفحه ایجاد نمی‌شود (Reflow).
- کنتراست متن حداقل AA، و در حالت کنتراست بالا AAA تا حد ممکن.
- متن پایه در حالت ارائه روی نمایشگر ۱۹۲۰×۱۰۸۰ از چند متری خوانا باشد (پیشنهاد: ≥ ۲۴px معادل).
- کنترل‌های نمایش با کیبورد و صفحه‌خوان قابل استفاده‌اند.

## 13. تست و تضمین کیفیت

**هر Repository:** نصب با Lockfile؛ Lint/Typecheck؛ Build مستقل؛ اعتبارسنجی Manifest؛ تست لینک و Asset؛ تست صفحات Markdown و HTML؛ RTL/LTR؛ Responsive؛ Navigation و Display Controls.

**محتوای غنی (هر دوره):**
- فرمول Inline/Display درست رندر شود؛ فرمول نامعتبر Build را بشکند؛ فرمول در متن RTL ایزوله بماند.
- کد: Highlight، Copy Button، Line Number، Highlight خط، LTR و Scroll فقط داخل Block.
- Mermaid: Flowchart/Sequence/Class/ER در هر دو تم؛ بدون Layout Shift؛ موبایل بدون Scroll افقی صفحه.
- Chart.js رندر و Resize شود؛ Plotly فقط در صفحهٔ استفاده‌کننده بارگذاری شود؛ هر دو خلاصهٔ متنی داشته باشند.
- HTML Wrapper: Fragment و Full Document در Layout مشترک؛ Script Inline اجرا نشود؛ Listener/Timer/Observer آزاد شود.
- Sanitizer: Fixtureهای مخرب (`srcdoc`، `on*`، `javascript:`، `xlink:*`، URL خارجی در `src`) پاک شوند؛ Fragment بدون Root یکتا با کلاس `l-lesson` Build را بشکند.
- Lazy: Mermaid/Chart/Plotly در صفحهٔ بدون آن‌ها در Network نباشند.

**Portal (`courses`):**
- Validation: مرکز نامعتبر، دوره بدون مرکز، `id` تکراری باید Build را شکست دهند.
- با داده نمونه (حداقل دو مرکز، یک دوره چندمرکزی، یک مرکز خالی، یک دوره Draft) تب‌ها، شمارنده‌ها و پنهان‌شدن مرکز خالی درست باشد.
- جستجو: متن فارسی با «ي/ی»، ارقام فارسی، نیم‌فاصله و عبارت انگلیسی؛ سراسری بودن نتایج و شمارنده تب‌ها.
- URL: `?center=` و `?q=` ذخیره و بازیابی شوند؛ مقدار نامعتبر به «همه» برگردد.
- بدون JavaScript لیست «همه دوره‌ها» دیده شود.
- Viewportهای ۳۶۰، ۷۶۸، ۱۲۸۰ و ۱۹۲۰ و بزرگ‌نمایی ۲۰۰٪ (ترجیحاً با Playwright و Screenshot).
- تست کیبورد تب‌ها در RTL.

**Orchestrator:** Checkout نسخه‌های دقیق؛ Build هر بخش با Base Path درست؛ عدم برخورد Asset؛ وجود همه مسیرهای canonical؛ اعتبارسنجی لینک‌ها پس از Assemble؛ فایل‌های مختص Hosting؛ Preview خروجی؛ تست GitHub Pages؛ تست ZIP روی cPanel یا Apache محلی؛ ثبت Manifest نسخه‌ها در گزارش انتشار.

**آفلاین (هر دوره):** قطع درخواست‌های شبکه خارجی؛ بررسی فونت، تصویر، فرمول، نمودار، تعامل و Display Controls؛ اجرا با Local HTTP Server؛ عدم وابستگی به Portal یا دوره‌های دیگر.

## 14. نقشه راه و معیار پذیرش

| مرحله | کار | معیار پذیرش |
|---|---|---|
| ۰ — Audit | شناسایی Repositoryها، وضعیت Git و Branchها، ساختار Workspace، وضعیت Repository سایت اصلی؛ **بدون هیچ تغییر** | گزارش مکتوب؛ هیچ فایل/Branch/Commit تغییر نکرده |
| ۱ — Prototype محتوا (Python) | Layout مشترک، HTML Fragment، Full Document، CSS Isolation، JS Lifecycle، Navigation از Manifest، RTL، Responsive، Display Controls | HTML Fragment و Full Document در یک Layout؛ Route/URL Markdown با Placeholder اثبات شود؛ بزرگ‌نمایی و حالت ارائه کار کند |
| ۱b — Prototype Portal | `centers.json`، کارت‌ها، تب‌ها، جستجو، Validation با داده نمونه (بدون Orchestrator) | تست‌های Portal بخش ۱۳ با Fixture پاس می‌شوند |
| ۲ — Build مستقل | VitePress 1.6.4 Markdown-first، محتوای غنی (KaTeX/Shiki/Mermaid/Chart.js)، HTML Wrapper، Base Path، ZIP آفلاین | Markdown، فرمول، کد، Mermaid، نمودار، ویدیو، Componentها و HTML Wrapper زیر `/courses/<id>/` و آفلاین (به‌جز Aparat آنلاین) درست کار کنند؛ Plotly در صورت افزودن Lazy باشد |
| ۳ — Website Repo | Repository مستقل؛ Home؛ تعریف بخش‌ها و URLها؛ Orchestrator اولیه با دو Source آزمایشی | Orchestrator دو Source را Pin و Build می‌کند |
| ۴ — Unified Assembly | Checkout نسخه‌های Pin‌شده؛ جمع‌آوری `course.json` و ساخت `registry.json`؛ Build Portal و Python؛ Assemble به `dist/` | `/`، `/courses/`، `/courses/python/` و تب‌های مراکز با داده واقعی درست‌اند |
| ۵ — دو Hosting Profile | GitHub Pages و cPanel؛ Artifactها؛ مقایسه رفتار URL و Asset | هر دو مقصد URLها و محتوای یکسان دارند |
| ۶ — Course Kit و Template | استخراج Theme، Components، Display Controls، Schema؛ نسخه‌بندی؛ Template دوره جدید (شامل `centers`)؛ Reusable Workflow | دوره جدید از Template بدون کپی دستی ساخته می‌شود |
| ۷ — توسعه | دوره‌ها و مراکز بیشتر، Projects، Articles، About، Trigger خودکار | افزودن مرکز/دوره فقط با ویرایش JSON |

مراحل ۰ و ۱ پیش از ساخت Orchestrator کامل انجام می‌شوند.

## 15. AI Agent

### 15.1 نقش فایل‌ها

Workspace `AGENTS.md`: قواعد عمومی چند Repository. `website/AGENTS.md`: Orchestration، مسیرها، Build و Deploy. `courses/AGENTS.md`: Portal، Registry و `centers.json`. `<course>/AGENTS.md`: محتوا و قواعد همان دوره. `course-kit/AGENTS.md`: قراردادهای مشترک.

### 15.2 قواعد حیاتی

- Git root واقعی را تشخیص بده و پیش از هر تغییر `git status` همان Repository را ببین؛ هرگز `git add .` در Workspace root.
- Source یک Repository را در Repository دیگر کپی نکن؛ برای تغییر چند Repository ابتدا فهرست تغییرات و دلیل را گزارش کن.
- نسخه Sourceها را Pin کن؛ مسیر canonical را از پیکربندی بخوان (Hardcode پراکنده ممنوع)؛ URL یا Base Path را بدون بررسی همه مقصدها تغییر نده.
- نام مراکز، ID مراکز یا لیست تب‌ها را در کد Hardcode نکن؛ فقط از `centers.json` بخوان. `id` منتشرشده مرکز یا دوره را تغییر نده.
- اندازه‌های ثابت پیکسلی برای متن/کانتینر ننویس؛ `user-scalable=no` اضافه نکن.
- Secretها را چاپ یا Commit نکن.
- Deploy، Push، Merge و عملیات مخرب نیازمند تأیید صریح کاربرند.
- محتوای آموزشی موجود را بدون درخواست کاربر بازنویسی یا حذف نکن.
- تستی که اجرا نشده را موفق اعلام نکن؛ در پایان هر مرحله دقیقاً بگو چه چیزی اجرا و چه چیزی اجرا نشد.

## 16. مواردی که باید در Prototype تعیین شوند

- روش دقیق HTML Compiler؛ روش ایمن CSS Isolation؛ API نهایی JavaScript Lifecycle.
- Base Path و رفتار Assetهای VitePress در مسیرهای تو در تو.
- رفتار Display Controls (۲۰۰٪ و Presentation) روی Chrome عمدتاً px-based تم پیش‌فرض VitePress 1.6.4.
- استراتژی نمودار پیشرفته: آیا درس واقعی به Plotly نیاز دارد و بودجهٔ Chunk آن چیست.
- روش Pin و دریافت Sourceها؛ Orchestration در GitHub Actions؛ مدیریت Secret برای Repository خصوصی.
- Artifactهای GitHub و cPanel؛ سیاست Redirect و 404؛ تست واقعی cPanel/Apache.
- روش پیاده‌سازی SSG برای کارت‌ها همراه با Tab/Search سمت کلاینت در VitePress.
- کیفیت جستجوی فارسی (Substring ساده کافی است یا کتابخانه لازم است).
- نحوه نگهداری Cover و لوگوی مراکز (در `courses` یا در Repository دوره).
- توزیع `course-kit` (npm عمومی، GitHub Packages یا Git Tag) و استخراج Theme/Componentها.
- بررسی VitePress 2 Alpha فقط برای RTL بومی و `base: './'`؛ تا تأیید و تست، Production روی 1.6.4 می‌ماند.
- بارگذاری CSS/JS مجاور HTML Lesson (API `mount`/`unmount`) در Stage 1.

## 17. خلاصه

1. یک سایت مادر با مسیرهای ثابت؛ `website` سایت اصلی و Orchestrator است (Remote: `daneshjoy.github.io` برای User Site).
2. `courses` Portal مستقل است و `centers.json` را نگه می‌دارد؛ هر دوره Repository و `course.json` خودش را دارد و با فیلد `centers` به یک یا چند مرکز منتسب می‌شود.
3. صفحه `/courses/` کارت‌ها را با تب «همه» + یک تب برای هر مرکز نشان می‌دهد؛ جستجو سراسری است.
4. URL دوره‌ها مستقل از مرکز و Hosting است.
5. همه صفحات Responsive‌اند و Display Controls برای بزرگ‌نمایی و حالت ارائه با پروژکتور دارند؛ دوره‌ها آفلاین هم کار می‌کنند.
6. Orchestrator خروجی‌ها را در یک `dist/` جمع می‌کند؛ GitHub Pages و cPanel دو مقصد قابل انتخاب‌اند.
7. Agent ابتدا Audit می‌کند و تغییرات فقط پس از تأیید و با معیار پذیرش هر مرحله انجام می‌شوند.
