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

## استقرار روی cPanel (هاست اشتراکی)

```bash
python website/orchestrator/package-cpanel.py --root .   # Git Bash ویندوز: python
```

بستهٔ آمادهٔ آپلود در `dist-cpanel/daneshjoy-cpanel.zip` ساخته می‌شود (کل سایت در ریشهٔ ZIP، همراه `.htaccess` مخصوص cPanel و بدون `CNAME`) و `manifest.txt` کنار آن ثبت انتشار را نگه می‌دارد. مراحل آپلود و Extract در cPanel File Manager، تنظیم HTTPS، چک‌لیست بررسی پس از انتشار و عیب‌یابی در [`website/docs/deploy/cpanel.md`](website/docs/deploy/cpanel.md) آمده است. روی سرور به Node، Python، پایگاه داده یا Process دائمی نیازی نیست.

راهنمای هر پوشه در `README.md` همان پوشه است (`website/`، `courses/`، هر دوره و `workspace-tools/`).

## چرا نباید `website/index.html` را مستقیم باز کرد؟

سایت از چند مخزن مستقل ساخته می‌شود. کارت «دوره‌های آموزشی» به `/courses/` و کارت‌های Portal به `/courses/<id>/` می‌روند که **در مخزن دیگری** هستند.

- باز کردن `index.html` با دوبار کلیک (`file://`) → کارت‌ها و فایل‌های `/assets/` کار نمی‌کنند.
- اجرای `python3 -m http.server` داخل `website/` → ظاهر سایت درست است، اما `/courses/` وجود ندارد.

`serve.py` با `preview.py` شکل نهایی `dist/` را در یک پوشهٔ موقت می‌سازد (سایت در `/`، Portal در `/courses/`، هر دوره در `/courses/<id>/`) و همان چیزی است که باید محلی تست شود. `.git` هیچ مخزنی سرو نمی‌شود.

## افزودن یا به‌روزرسانی توکن GitHub

این توکن برای احراز هویت و ایجاد دسترسی بین مخازن GitHub و ارسال رویداد `repository_dispatch` به مخزن اصلی استفاده می‌شود تا پس از Push تغییرات در هر یک از مخازن دوره‌ها، فرآیند Build و Deploy خودکار سایت اصلی در GitHub Pages فعال شود.

1. **ساخت یا به‌روزرسانی توکن (Personal Access Token) در گیتهاب:**

   -  Settings → Developer settings → Personal access tokens → Fine-grained tokens
   - Repository access: Only **`DaneshJoy/DaneshJoy.github.io`**
   - مجوز `Contents: Read and write` را در بخش Permissions اضافه کنید.

2. **باز کردن ترمینال:**

   - مطمئن شوید GitHub CLI نصب و احراز هویت شده است:

   ```
   gh auth status
   ```

3. **اجرای دستور زیر** برای ثبت یا به‌روزرسانی توکن در تمام Repositoryها (در Git Bash):

   ```bash
   read -rsp "Token: " PAGES_DISPATCH_TOKEN; echo
   for r in courses ai-bme-intro python-for-datascience spr machine-learning deep-learning electric-electronic-circuits english-for-bme; do
     gh secret set PAGES_DISPATCH_TOKEN --repo "DaneshJoy/$r" --body "$PAGES_DISPATCH_TOKEN" && echo "set: $r"
   done
   unset PAGES_DISPATCH_TOKEN
   ```

4. **وارد کردن توکن جدید:**

   - پس از اجرای دستور، در مقابل پیام `Token:` توکن جدید را Paste کرده و Enter بزنید.
   - هنگام وارد کردن، مقدار توکن نمایش داده نمی‌شود.

5. **بررسی اعتبار توکن:**

   دستور زیر را اجرا کنید و توکن جدید را وارد کنید:

   ```
   read -rsp "Token: " TOKEN
   echo
   
   GH_TOKEN="$TOKEN" gh auth status
   
   unset TOKEN
   ```

   در صورت موفقیت، وضعیت احراز هویت و اعتبار توکن نمایش داده می‌شود.

**نکته:** مقدار Secretهای ذخیره‌شده در GitHub قابل مشاهده نیست. اجرای مجدد دستور `gh secret set` مقدار قبلی را با توکن جدید جایگزین می‌کند.

## مراجع

`AGENTS.md` (قواعد Workspace)، `daneshjoy-platform-architecture-v5.md` (سند معماری)، `IMPLEMENTATION_PLAN.md` (مراحل و وضعیت)، `TEACHING-PORTAL-STYLE-GUIDE.md` (UI).
