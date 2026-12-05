# Daneshjoy Workspace

## اجرای محلی

```bash
python3 workspace-tools/build-registry.py   # فقط بعد از تغییر course.json یا centers.json
python3 workspace-tools/serve.py            # http://127.0.0.1:8000/
```

| مسیر | چیست |
|---|---|
| `http://127.0.0.1:8000/` | سایت اصلی (خانه، درباره من، ارتباط با من) |
| `http://127.0.0.1:8000/courses/` | Portal دوره‌ها (تب مراکز، جستجو، کارت‌ها) |
| `http://127.0.0.1:8000/courses/<id>/` | صفحهٔ هر دوره |

بررسی لینک‌ها: `python3 workspace-tools/check-links.py` (باید `0 broken` بدهد).

## پایلوت VitePress (python-for-datascience و ai-bme-intro)

```bash
cd python-for-datascience
npm ci
npm run check:html # Sanitizer و قرارداد Root
npm run build      # .vitepress/dist
npm run preview    # http://127.0.0.1:4173/courses/python-for-datascience/
```

```bash
cd ai-bme-intro
npm ci
npm run build      # ۱۰ جلسه، کد، نوت‌بوک و آزمایشگاه
npm run preview    # http://127.0.0.1:4173/courses/ai-bme-intro/
```

`serve.py` برای دوره‌هایی که `.vitepress/dist` دارند، صفحه‌های ساخته‌شده (`lessons/`، `labs/`، `code/`) را کنار `index.html` کارت همان دوره سرو می‌کند؛ کارت هر جلسه به صفحهٔ واقعی همان جلسه لینک است. اگر منابع درس از آخرین Build جدیدتر باشند، پیش از سرو `npm run build` را خودکار اجرا می‌کند؛ بعد از تغییر جلسه‌ها فقط `serve.py` را دوباره اجرا کنید. پاسخ‌ها `Cache-Control: no-store` هستند.

راهنمای هر پوشه در `README.md` همان پوشه است (`website/`، `courses/`، هر دوره و `workspace-tools/`).

## چرا نباید `website/index.html` را مستقیم باز کرد؟

سایت از چند مخزن مستقل ساخته می‌شود. کارت «دوره‌های آموزشی» به `/courses/` و کارت‌های Portal به `/courses/<id>/` می‌روند که **در مخزن دیگری** هستند.

- باز کردن `index.html` با دوبار کلیک (`file://`) → کارت‌ها و فایل‌های `/assets/` کار نمی‌کنند.
- اجرای `python3 -m http.server` داخل `website/` → ظاهر سایت درست است، اما `/courses/` وجود ندارد.

`serve.py` با `preview.py` شکل نهایی `dist/` را در یک پوشهٔ موقت می‌سازد (سایت در `/`، Portal در `/courses/`، هر دوره در `/courses/<id>/`) و همان چیزی است که باید محلی تست شود. `.git` هیچ مخزنی سرو نمی‌شود.

## مراجع

`AGENTS.md` (قواعد Workspace)، `daneshjoy-platform-architecture-v5.md` (سند معماری)، `IMPLEMENTATION_PLAN.md` (مراحل و وضعیت)، `TEACHING-PORTAL-STYLE-GUIDE.md` (UI).
