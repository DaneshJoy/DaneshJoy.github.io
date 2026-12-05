# orchestrator — ساخت و مونتاژ سایت یکپارچه

سه اسکریپت استاندارد‌کتابخانه‌ای که خروجی نهایی `dist/` را می‌سازند. هر سه `--root` می‌گیرند: پوشه‌ای که `website/`، `courses/` و پوشهٔ هر دوره (با نام برابر `id` در `course.json`) کنار هم هستند.

```bash
# از ریشهٔ Workspace
python3 website/orchestrator/build-registry.py --root .   # courses/data/registry.json
python3 website/orchestrator/assemble.py --root . --out dist
python3 website/orchestrator/check-links.py --root dist   # باید 0 broken بدهد
```

در GitHub Actions، مرحلهٔ Checkout هر مخزن را زیر `site/` می‌گذارد (`site/website`، `site/courses`، `site/<id>`)، دوره‌های دارای `package.json` را Build می‌کند، سپس همین سه دستور را با `--root site` اجرا می‌کند.

`build-registry.py` نام پوشهٔ هر دوره را با `id` آن یکی می‌داند؛ بنابراین نام مخزن GitHub هر دوره باید برابر `id` باشد.

`assemble.py` جایگزین Symlink با کپی است و برای دورهٔ دارای `.vitepress/dist`، صفحهٔ ساخته‌شده و Assetها را کنار `index.html` و `assets/` همان دوره ادغام می‌کند. دورهٔ بدون Build دست‌نخورده کپی می‌شود.

مسیرهای قدیمی Project Pages در `website/` به‌صورت صفحهٔ Redirect نگه‌داری می‌شوند و همراه فایل‌های سایت کپی می‌شوند.
