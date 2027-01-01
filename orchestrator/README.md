# orchestrator — ساخت و مونتاژ سایت یکپارچه

سه اسکریپت پایهٔ استاندارد‌کتابخانه‌ای که خروجی نهایی `dist/` را می‌سازند، به‌علاوهٔ `package-cpanel.py` که همان مراحل را برای بستهٔ هاست اشتراکی cPanel بسته‌بندی می‌کند. همه `--root` می‌گیرند: پوشه‌ای که `website/`، `courses/` و پوشهٔ هر دوره (با نام برابر `id` در `course.json`) کنار هم هستند.

```bash
# از ریشهٔ Workspace
python3 website/orchestrator/build-registry.py --root .   # courses/data/registry.json
python3 website/orchestrator/assemble.py --root . --out dist
python3 website/orchestrator/check-links.py --root dist   # باید 0 broken بدهد

# بستهٔ cPanel (خروجی در dist-cpanel/)
python3 website/orchestrator/package-cpanel.py --root .
```

در GitHub Actions، مرحلهٔ Checkout هر مخزن را زیر `site/` می‌گذارد (`site/website`، `site/courses`، `site/<id>`)، دوره‌های دارای `package.json` را Build می‌کند، سپس همین سه دستور را با `--root site` اجرا می‌کند.

`build-registry.py` نام پوشهٔ هر دوره را با `id` آن یکی می‌داند؛ بنابراین نام مخزن GitHub هر دوره باید برابر `id` باشد.

`assemble.py` جایگزین Symlink با کپی است و برای دورهٔ دارای `.vitepress/dist`، صفحهٔ ساخته‌شده و Assetها را کنار `index.html` و `assets/` همان دوره ادغام می‌کند. دورهٔ بدون Build دست‌نخورده کپی می‌شود.

مسیرهای قدیمی Project Pages در `website/` به‌صورت صفحهٔ Redirect نگه‌داری می‌شوند و همراه فایل‌های سایت کپی می‌شوند.

`package-cpanel.py` دوره‌های VitePress که منابعشان جدیدتر از آخرین Build است را دوباره Build می‌کند (`npm ci` در صورت نبود `node_modules`)، سپس `build-registry.py`، `assemble.py` و `check-links.py` را اجرا می‌کند، پروفایل `website/deploy/cpanel/.htaccess` را به ریشهٔ سایت اضافه می‌کند، `CNAME` را حذف می‌کند، حساسیت به بزرگی/کوچکی حروف مسیرها را بررسی می‌کند (سرور لینوکسی case-sensitive است) و محتویات را در ریشهٔ `dist-cpanel/daneshjoy-cpanel.zip` می‌نویسد؛ `manifest.txt` کنار ZIP (و نه داخل آن) برای ثبت انتشار ساخته می‌شود. راهنمای آپلود در `docs/deploy/cpanel.md` است.
