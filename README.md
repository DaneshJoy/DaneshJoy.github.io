# website — سایت اصلی

صفحه‌های خانه، درباره من و ارتباط با من. HTML/CSS استاتیک است و Build جدا ندارد.

## اجرا

از ریشهٔ Workspace:

```bash
python3 workspace-tools/serve.py
```

سپس `http://127.0.0.1:8000/` را باز کنید. کارت «دوره‌های آموزشی» به `/courses/` می‌رود که در مخزن دیگری است.

## چرا مستقیم باز نکنیم؟

- `file://` یا دوبار کلیک روی `index.html`: مسیرهای `/assets/` و `/courses/` کار نمی‌کنند.
- `python3 -m http.server` داخل همین پوشه: ظاهر سایت درست است، اما `/courses/` وجود ندارد.

`serve.py` هر سه بخش (سایت، Portal، دوره‌ها) را در یک ریشهٔ موقت کنار هم سرو می‌کند.

## ساخت خروجی انتشار (Orchestrator)

```bash
python3 website/orchestrator/build-registry.py --root .   # courses/data/registry.json
python3 website/orchestrator/assemble.py --root . --out dist
python3 website/orchestrator/check-links.py --root dist
```

`dist/` همان ساختار GitHub Pages است: سایت در `/`، Portal در `/courses/`، هر دوره در `/courses/<id>/`. انتشار از `.github/workflows/pages.yml` و فقط از همین مخزن (`DaneshJoy.github.io`) انجام می‌شود.

## استقرار روی cPanel

از ریشهٔ Workspace:

```bash
python3 website/orchestrator/package-cpanel.py --root .
```

خروجی در `dist-cpanel/`: فایل `daneshjoy-cpanel.zip` (کل سایت در ریشهٔ ZIP، همراه `.htaccess` مخصوص cPanel و بدون `CNAME`) و `manifest.txt`. راهنمای آپلود، HTTPS، بررسی و عیب‌یابی: [`docs/deploy/cpanel.md`](docs/deploy/cpanel.md).

جزئیات: [`orchestrator/README.md`](orchestrator/README.md) و [`docs/platform/`](docs/platform/).

## ویرایش

- \- **متن‌هایی که دارای ویژگی** `data-i18n` **هستند** (مانند شعار سایت، عنوان‌ها، منوهای ناوبری و توضیحات): باید فایل `website/assets/site.js` را ویرایش کنید (بخش‌های `fa` و `en`)، نه اینکه فقط متن HTML را تغییر دهید. متن موجود در HTML صرفاً به‌عنوان متن جایگزین اولیه، پیش از اجرای JavaScript نمایش داده می‌شود.

  \- **ساختار، تگ‌های HTML و کلاس‌های CSS:** مستقیماً فایل HTML را ویرایش کنید. برای مشاهده تغییرات، فقط کافی است صفحه را Refresh کنید و نیازی به راه‌اندازی مجدد (Restart) نیست.

  \- **اگر می‌خواهید متن HTML برای یک عنصر مرجع اصلی و نهایی باشد:** ویژگی `data-i18n` آن عنصر را حذف کنید تا متن تعریف‌شده در HTML نمایش داده شود و JavaScript آن را بازنویسی نکند.
