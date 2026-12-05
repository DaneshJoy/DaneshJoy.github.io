# راهنمای طراحی Teaching Portal

> مرجع اجرایی برای پورتال، وب‌سایت دوره‌ها، جلسه‌ها و صفحه‌های آموزشی آینده.

## ۱. اصول

- رابط فارسی و RTL-first است: روی عنصر ریشه `lang="fa"` و `dir="rtl"` بگذارید.
- از ویژگی‌های منطقی CSS استفاده کنید: `margin-inline`، `padding-block`، `inset-inline-start/end` و `border-block-end`؛ از `left`، `right` و فاصله‌گذاری افقی فیزیکی اجتناب کنید. تنها استثنای مستند، کارت flat-paper است (§۵): نوار و فیلت‌های آن عمداً با `left`/`right` فیزیکی نوشته می‌شوند تا در RTL و LTR مطابق نمونه بمانند.
- متن فارسی را با `letter-spacing` تغییر ندهید.
- کد، URL، فرمول و نام فنی را با `dir="ltr"` یا `direction:ltr; unicode-bidi:isolate` ایزوله کنید.
- داده و محتوای دوره را از طراحی جدا نگه دارید؛ کارت دوره یا جلسه را برای یک مورد خاص hardcode نکنید.

## ۲. فونت و تایپوگرافی

| کاربرد | مقدار |
| --- | --- |
| متن رابط و فارسی | `"Vazirmatn", system-ui, sans-serif` |
| کد | `ui-monospace, "Courier New", Consolas, monospace` |
| متن پایه | `1rem` |
| متن کوچک | `0.875rem` |
| توضیح کارت | `0.96rem` (دوره) / `0.92rem` (جلسه) |
| عنوان کارت دوره | `1.7rem` |
| عنوان کارت جلسه | `1.3rem` |
| عنوان بخش | `1.75rem` |
| عنوان اصلی | `clamp(1.875rem, 5vw, 3.5rem)` |
| فاصلهٔ خطوط | `1.85` |

عنوان‌ها وزن ۷۰۰ تا ۹۰۰ دارند. توضیحات، metadata و متن کم‌اهمیت از رنگ `--color-muted` استفاده می‌کنند. متن کارت باید کوتاه، آموزشی و قابل اسکن باشد.

## ۳. توکن‌های طراحی

این توکن‌ها مرجع پورتال‌اند و باید برای سایت‌های دوره با همان معنا نگه‌داری شوند.

```css
:root {
  color-scheme: light dark;
  --font-family-base: "Vazirmatn", system-ui, sans-serif;
  --font-family-code: ui-monospace, "Courier New", Consolas, monospace;
  --space-1: .25rem; --space-2: .5rem; --space-3: 1rem;
  --space-4: 1.5rem; --space-5: 2.5rem;
  --radius-sm: .5rem; --radius-md: .75rem; --radius-lg: 1rem;
  --color-bg: light-dark(#f5f7fa, #0d1117);
  --color-surface: light-dark(#eef2f6, #161b22);
  --color-card: light-dark(#ffffff, #1c2333);
  --color-text: light-dark(#1a1a2e, #e6edf3);
  --color-muted: light-dark(#5a6a7a, #8b949e);
  --color-accent: light-dark(#00a67e, #00d9a6);
  --color-accent2: light-dark(#2f6fe0, #4f9cf9);
  --color-accent3: light-dark(#d6336c, #f06292);
  --color-warn: light-dark(#b7791f, #e6b432);
  --color-danger: light-dark(#d93636, #ff5c5c);
  --color-border: light-dark(#d1d9e8, #30363d);
  --gradient: linear-gradient(135deg, #0d1117 0%, #0a1628 50%, #0d1a14 100%);
  --shadow: 0 8px 30px rgba(0, 0, 0, .35);
}

[data-theme="light"] {
  color-scheme: light;
  --gradient: linear-gradient(135deg, #f8f9fa 0%, #edf2f7 50%, #eef3ef 100%);
  --shadow: 0 8px 24px rgba(30, 40, 70, .1);
}
```

رنگ‌ها نقش دارند، نه نام ظاهری: `accent` برای وضعیت اصلی/سبز، `accent2` برای پیوند، تب فعال و کنترل‌های ثانویه، و `danger` فقط برای خطا است.

## ۴. صفحه و Hero

- بدنه: `background:var(--color-bg)`، `color:var(--color-text)` و فونت پایه.
- پوسته: `max-inline-size:75rem; margin-inline:auto; padding-inline:1.5rem`.
- Hero با `--gradient`، `border-block-end:1px solid var(--color-border)` و glow بسیار ملایم ساخته می‌شود.
- عنوان اصلی سنگین است؛ واژهٔ تأکیدی می‌تواند `--color-accent` داشته باشد.
- در موبایل، padding پوسته به `1rem` کاهش یابد؛ صفحه نباید اسکرول افقی داشته باشد.

## ۵. کارت flat-paper (مرجع قطعی: `course-card-flat.html` و `session-card-flat.html`)

کارت دوره (پورتال) و کارت جلسه (صفحهٔ دوره) دقیقاً یک زبان «کاغذ تخت» دارند و **هم‌اندازه‌اند**: `max-width: 480px`، `min-height: 240px`. هر کارت یک wrapper قابل‌کلیک/محیط (`<a class="course">` یا `li.session`) است که یک `.card` (برگ کاغذ) را در خود دارد؛ سایهٔ curl روی wrapper است تا همیشه پشت برگ بماند.

```css
:root {
  --c2: light-dark(#5b2be0, #8d73ff);   /* تنها متغیر accent؛ کارت‌ها override می‌کنند */
  --paper-top: light-dark(#fafaf9, #2a323d);
  --paper: light-dark(#f4f5f4, #232b35);
  --paper-edge: light-dark(rgba(255,255,255,.7), rgba(255,255,255,.07));
  --paper-mid: light-dark(rgba(40,55,70,.3), rgba(0,0,0,.55));
  --curl: light-dark(rgba(40,55,70,.5), rgba(0,0,0,.8));
  --tab: light-dark(#e2e7ea, #323c49);   /* نوار؛ بدون سایه و گرادیان */
  --card-muted: light-dark(#5b6168, #a4aebd);
  --tag-bg: light-dark(#e9ecec, #2c3541);
  --tag-in-dark: light-dark(rgba(120,140,155,.25), rgba(0,0,0,.45));
  --tag-in-light: light-dark(rgba(255,255,255,.9), rgba(255,255,255,.06));
  /* --paper-noise: SVG feTurbulence با alpha 0.07 به‌صورت data URI؛ در assets/portal.css */
  --r: .9375rem;   /* 15px */
  --f: 1rem;       /* شعاع فیلت مقعر، 16px */
  --tab-h: 2.5rem; /* ارتفاع نوار، 40px */
  /* --session-accent: در هر دوره محلی تعریف می‌شود و کارت جلسه از آن می‌خواند. */
}

.course, .session {
  position: relative;
  display: block;
  inline-size: 100%;
  max-inline-size: 30rem;          /* 480px */
  justify-self: center;            /* وسط‌چین در شبکه */
  color: inherit;
  text-decoration: none;
  transition: transform .25s ease;
}
.course:hover, .session:hover { transform: translateY(-4px) rotate(-.4deg); }
.course:focus-visible {
  outline: 3px solid var(--c2);
  outline-offset: 8px;
  border-radius: var(--r);
}
/* سایهٔ دو گوشهٔ پیچ‌خورده؛ فقط روی wrapper */
.course::before, .course::after,
.session::before, .session::after {
  content: "";
  position: absolute;
  z-index: -1;
  bottom: 16px;
  inline-size: 38%;
  block-size: 20%;
  box-shadow: 0 16px 14px var(--curl);
  pointer-events: none;
}
.course::before, .session::before { left: 12px;  transform: rotate(-3.5deg); }
.course::after,  .session::after  { right: 12px; transform: rotate(3.5deg); }

.card {
  position: relative;
  display: flex;
  flex-direction: column;
  block-size: 100%;                /* هم‌قد شدن کارت‌های یک ردیف */
  min-block-size: 15rem;        /* 240px */
  border-radius: var(--r);
  padding: calc(var(--tab-h) + 1.375rem) 1.875rem 1.75rem;
  background:
    var(--paper-noise),
    linear-gradient(165deg, var(--paper-top), var(--paper));
  box-shadow: inset 0 0 0 1px var(--paper-edge), 0 8px 10px -6px var(--paper-mid);
}

/* نوار کارت دوره: بالا-چپ فیزیکی */
.tab {
  position: absolute; top: 0; left: 0;
  block-size: var(--tab-h);
  padding: 0 1.25rem 0 1.375rem;
  display: flex; align-items: center; gap: .5rem;
  background: var(--tab);
  border-radius: var(--r) 0 var(--f) 0;
  color: var(--c2);
  font-size: .85rem; font-weight: 700; white-space: nowrap;
}
.tab::before, .tab::after {
  content: "";
  position: absolute;
  inline-size: var(--f); block-size: var(--f);
  background: radial-gradient(circle at 100% 100%, transparent calc(var(--f) - .5px), var(--tab) var(--f));
}
.tab::before { top: 0; right: calc(-1 * var(--f) + .5px); }
.tab::after  { left: 0; bottom: calc(-1 * var(--f) + .5px); }

/* نوار کارت جلسه: بالا-راست فیزیکی، فقط شماره */
.num {
  position: absolute; top: 0; right: 0;
  block-size: var(--tab-h);
  padding: 0 1.375rem 0 1.5rem;
  display: flex; align-items: center;
  background: var(--tab);
  border-radius: 0 var(--r) 0 var(--f);
}
.num b { font-size: 1.2rem; font-weight: 800; line-height: 1; color: var(--session-accent); }
.num::before, .num::after {
  content: "";
  position: absolute;
  inline-size: var(--f); block-size: var(--f);
  background: radial-gradient(circle at 0 100%, transparent calc(var(--f) - .5px), var(--tab) var(--f));
}
.num::before { top: 0; left: calc(-1 * var(--f) + .5px); }
.num::after  { right: 0; bottom: calc(-1 * var(--f) + .5px); }

/* محتوای کارت دوره */
.head { display: flex; align-items: center; justify-content: space-between; gap: 1rem; min-block-size: 3.5rem; }
.title { margin: 0; font-size: 1.7rem; font-weight: 800; line-height: 1.4; overflow-wrap: anywhere; }
.icon { inline-size: 3.125rem; block-size: 3.125rem; flex: none; color: var(--c2); }
.line { block-size: 3px; border: 0; border-radius: 3px; margin: 1.25rem 0 1.125rem; background: var(--c2); }
.desc { margin: 0 0 1rem; color: var(--card-muted); font-size: .96rem; line-height: 1.8;
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.tags { display: flex; flex-wrap: wrap; gap: .5rem; margin: auto 0 0; padding: 0; list-style: none; }
.tags li {
  padding: 4px 14px; border-radius: 999px; background: var(--tag-bg); font-size: .8rem; font-weight: 500;
  box-shadow: inset 2px 2px 4px var(--tag-in-dark), inset -2px -2px 4px var(--tag-in-light);
}

/* محتوای کارت جلسه */
.session .title { font-size: 1.3rem; line-height: 1.5; }
.session .line { margin: 1.125rem 0 .875rem; background: var(--session-accent); }
.session .desc { font-size: .92rem; line-height: 1.85; white-space: normal; overflow-wrap: anywhere; }
```

قواعد:

- **هم‌اندازه‌بودن اجباری است:** هر دو کارت `max-width: 480px` و `min-height: 240px` دارند؛ در شبکه، کارت‌ها وسط‌چین می‌شوند.
- **یک رنگ accent، بدون گرادیان:** کارت دوره همهٔ عناصر رنگی‌اش را از `--c2` می‌گیرد و کارت جلسه از `--session-accent`؛ هر دو یک مقدار تک‌رنگ‌اند و گرادیان فقط برای سطح کاغذ مجاز است.
- **رنگ accent کارت دوره** از `centers.json` (رنگ مرکز اول) روی wrapper به‌صورت `--center` ست می‌شود و `--c2` آن را می‌خواند؛ رنگ مرکز در CSS/JS هاردکد نمی‌شود. برای اینکه برچسب ۱۳.۶px نوار AA بماند، `--c2` در تم روشن ۱۰٪ با سیاه و در تم تاریک ۵۰٪ با سفید مخلوط می‌شود (تک‌رنگ، بدون گرادیان). دورهٔ چندمرکزی فقط مرکز اول را در نوار/accent دارد.
- **رنگ accent کارت جلسه** از `--session-accent` محلی همان دوره در `assets/course.css` می‌آید؛ از `centers.json` استنتاج یا کپی نمی‌شود.
- **نوار (ribbon):** ارتفاع ۴۰px، پس‌زمینهٔ `--tab`، بدون سایه و بدون گرادیان. دو فیلت مقعر با `radial-gradient` به شعاع ۱۶px و هم‌پوشانی `0.5px`، دقیقاً هم‌رنگ نوار. دوره: بالا-چپ، `border-radius: var(--r) 0 var(--f) 0`، آیکن کلاه فارغ‌التحصیلی + نام مرکز/accent. جلسه: بالا-راست آینه‌ای، `border-radius: 0 var(--r) 0 var(--f)`، فقط شمارهٔ جلسه (ارقام فارسی) به‌صورت bold ۱.۲rem؛ واژهٔ «جلسه» فقط در `aria-label` می‌آید.
- **محتوای کارت دوره (به ترتیب):** ردیف سر (عنوان ۱.۷rem/۸۰۰ سمت راست، آیکن خطی ۵۰px سمت چپ)، خط accent ۳px، توضیح یک‌خطی ۰.۹۶rem با `text-overflow: ellipsis`، و tagها به‌صورت pillهای inset که با `margin: auto 0 0` به پایین کارت چسبیده‌اند.
- **محتوای کارت جلسه:** عنوان ۱.۳rem/۸۰۰، خط accent ۳px، توضیح کوتاه ۰.۹۲rem. کارت جلسه وقتی `file` دارد لینک به صفحهٔ ساخته‌شدهٔ همان جلسه (`lessons/*.html`) است و همان برگ و نوار را دارد؛ بدون `file` لینک نمی‌شود.
- **دسترس‌پذیری:** آیکن‌ها `aria-hidden="true"`؛ hover معادل `focus-visible`؛ زیر `prefers-reduced-motion` هم ترنزیشن و هم `transform` hover حذف می‌شود.
- **فاصلهٔ شبکه:** row-gap حداقل `2.5rem` تا سایهٔ curl بریده نشود.

## ۶. تب‌ها و ناوبری

تب‌ها افقی، ساده و با خط زیرین هستند؛ active state باید همیشه قابل‌مشاهده باشد.

```css
.tabs {
  display: flex;
  gap: 0;
  overflow-x: auto;
  overflow-y: hidden;
  border-block-end: 2px solid var(--color-border);
  scrollbar-width: none;
}
.tabs::-webkit-scrollbar { display: none; }
.tabs [role="tab"] {
  flex: 1 0 auto;
  border: 0;
  border-block-end: 2px solid transparent;
  background: transparent;
  color: var(--color-muted);
  padding-block: .5rem;
  padding-inline: 1rem;
  font: inherit;
  font-weight: 600;
  cursor: pointer;
}
.tabs [role="tab"][aria-selected="true"] {
  border-block-end-color: var(--color-accent2);
  color: var(--color-accent2);
}
```

- خط active را با margin منفی بیرون از والد نبرید؛ با `overflow-y:hidden` بریده می‌شود.
- اگر تب‌ها از عرض صفحه بزرگ‌ترند، فقط اسکرول افقی مجاز است و scrollbar نباید دیده شود.
- برای تب‌ها `role="tablist"`، `role="tab"`، `aria-selected` و `aria-controls` به‌کار ببرید.

## ۷. دکمه‌ها و focus

دکمه‌ها از فونت ارثی استفاده می‌کنند، پس‌زمینهٔ `--color-surface` و border `--color-border` دارند. در hover رنگ و border به accent تغییر می‌کند. برای همهٔ عناصر قابل‌تمرکز:

```css
:focus-visible {
  outline: 2px solid var(--color-accent2);
  outline-offset: 2px;
}
```

متن دکمه باید فعل روشن داشته باشد؛ کنترل‌های icon-only حتماً `aria-label` داشته باشند.

## ۸. دکمهٔ تغییر تم

همهٔ سایت‌ها از دو SVG خطی ۲۰×۲۰ (خورشید و ماه) استفاده می‌کنند؛ ایموجی جایگزین مجاز نیست. دکمه گرد ۴۰×۴۰ است، پس‌زمینهٔ card و رنگ متن دارد و در hover به `--color-accent2` می‌رود.

```css
.theme-toggle {
  position: fixed;
  inset-block-start: 14px;
  inset-inline-end: 16px;
  z-index: 110;
  display: grid;
  place-items: center;
  inline-size: 40px;
  block-size: 40px;
  padding: 0;
  border: 1px solid var(--color-border);
  border-radius: 50%;
  background: var(--color-card);
  color: var(--color-text);
  box-shadow: 0 2px 8px rgba(0, 0, 0, .15);
}
.theme-toggle:hover {
  color: var(--color-accent2);
  border-color: color-mix(in srgb, var(--color-accent2) 25%, transparent);
}
.theme-toggle svg {
  inline-size: 20px;
  block-size: 20px;
  fill: none;
  stroke: currentColor;
  stroke-width: 2;
  stroke-linecap: round;
  stroke-linejoin: round;
}
:root[data-theme="light"] .icon-moon,
:root[data-theme="dark"] .icon-sun { display: none; }
```

مکان پیش‌فرض پورتال و وب‌سایت دوره‌ها بالا-راست است (`inset-inline-end`). تم انتخاب‌شده باید پیش از رندر از localStorage خوانده شود تا flash رخ ندهد و تغییر آن پایدار بماند.

## ۹. دسترس‌پذیری، حالت‌ها و کیفیت

- کنتراست متن، border، focus و active state را در هر دو تم بررسی کنید.
- وضعیت‌های loading، empty و error را با card/state-message مستقل نمایش دهید.
- انیمیشن‌ها کوتاه باشند و نباید تنها راه انتقال معنا باشند.
- متن manifest یا محتوای خارجی را raw HTML رندر نکنید.
- برای محتوا و کد mixed-direction، `dir` عنصر را بر اساس خود محتوا تعیین کنید.

## ۱۰. چک‌لیست پیش از انتشار

- [ ] هر دو تم روشن و تیره خوانا هستند و انتخاب تم حفظ می‌شود.
- [ ] کنترل تم icon-only، ۴۰×۴۰ و دارای `aria-label` است.
- [ ] تب فعال خط زیرین رنگی و قابل‌مشاهده دارد؛ اسکرول عمودی کنارش دیده نمی‌شود.
- [ ] viewport ۳۶۰px اسکرول افقی ناخواسته ندارد.
- [ ] focus-visible برای لینک، دکمه، ورودی و تب مشخص است.
- [ ] متن فارسی letter-spacing ندارد و کد/فرمول LTR isolate است.
- [ ] کارت‌ها و متن‌های طولانی overflow یا شکست نامناسب ندارند.
- [ ] خروجی build و آزمون‌های همان مخزن موفق‌اند.

## ۱۱. پل تم VitePress (صفحه‌های ساخته‌شدهٔ جلسه)

صفحه‌های VitePress هر دوره همان تم پورتال را دارند؛ رنگ اختصاصی دوره فقط در کارت جلسهٔ صفحهٔ فرود می‌ماند.

- **کلیدهای ذخیره‌سازی:** پوسته در `localStorage["theme"]` با مقدار `light`/`dark` و زبان در `localStorage["lang"]` با مقدار `fa`/`en`. هر دو با `try/catch`. بدون مقدار ذخیره‌شده، پوسته از `prefers-color-scheme` می‌آید.
- **پیش از رندر:** در `head` ویترپرس یک Script درون‌خطی اول، `data-theme` و کلاس `dark` را روی `<html>` ست می‌کند؛ `appearance: false` جلوی Switch و Script داخلی VitePress را می‌گیرد.
- **دکمه‌ها:** دکمهٔ پوسته همان دکمهٔ گرد ۴۰×۴۰ خورشید/ماه پورتال است (کلاس `theme-toggle` و آیکن‌های `icon-sun`/`icon-moon`) و دکمهٔ زبان همان Pill با کلاس `lang-toggle`. هر دو در انتهای Navbar داخل `.nav-toggles` می‌نشینند، نه به‌صورت fixed، تا با عنوان صفحهٔ جلسه برخورد نکنند.
- **بازرندر نمودارها:** با `appearance: false` مقدار `isDark` ویترپرس ثابت `false` می‌ماند. در دوره‌هایی که `HtmlLesson` به `isDark` گوش می‌دهد و رویداد `themechange` را برای Scriptهای نمودار می‌فرستد (فعلاً spr)، دکمهٔ پوسته علاوه بر کلاس و `data-theme`، مقدار `isDark` را هم از `useData()` به‌روز می‌کند تا نمودارها بدون Reload با پالت جدید بازرندر شوند.
- **نگاشت توکن‌ها:** `--vp-c-bg` ← پس‌زمینهٔ پورتال، `--vp-c-bg-alt`/`--vp-c-bg-soft` ← `--color-surface`، `--vp-c-bg-elv` ← `--color-card`، `--vp-c-text-1/2/3` ← متن/کم‌رنگ، `--vp-c-divider/border/gutter` ← `--color-border`، `--vp-c-brand-1/2/3` و `--vp-c-brand-soft` ← `--color-accent2`، `--vp-c-tip/success` ← `--color-accent`، `--vp-c-warning/caution` ← `--color-warn`، `--vp-c-danger` ← `--color-danger`، `--vp-c-important` ← `--color-accent3`، `--vp-c-note` ← `--color-accent2`.
- **رنگ دوره:** هیچ رنگ برندی مخصوص دوره در VitePress ست نمی‌شود؛ `--session-accent` فقط در `assets/course.css` صفحهٔ فرود می‌ماند.
- **پیش‌نمایش:** پایداری تم بین پورتال، صفحهٔ دوره و جلسه فقط روی یک Origin معنا دارد؛ با `workspace-tools/serve.py` روی `http://127.0.0.1:8000` آزمایش شود، نه با Dev Server ویترپرس.
