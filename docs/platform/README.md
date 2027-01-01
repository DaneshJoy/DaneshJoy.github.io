# docs/platform — اسناد پلتفرم

نسخهٔ مخزنِ اسناد سطح Workspace. این فایل‌ها مرجع تصمیم‌ها و قواعد چند‌مخزنی هستند و همراه مخزن `DaneshJoy.github.io` نگه‌داری می‌شوند.

| مسیر | سند |
|---|---|
| `architecture/daneshjoy-platform-architecture-v5.md` | سند معماری قطعی (v5) |
| `architecture/ARCHITECTURE.md` | اشاره‌گر به سند بالا |
| `plan/IMPLEMENTATION_PLAN.md` | مراحل، معیار پذیرش و وضعیت |
| `style/TEACHING-PORTAL-STYLE-GUIDE.md` | مرجع UI/UX |
| `workspace/AGENTS.md` | قواعد عمومی چند‌مخزنی |
| `workspace/README.md` | اجرای محلی Workspace |
| `prompts/` | Promptهای ساخت جلسهٔ HTML/Markdown |

> یادداشت انتقال: نسخه‌های ریشهٔ Workspace فعلاً برای Agentها سرجای خود هستند؛ این پوشه نسخهٔ مخزن و قابل انتشار آن‌هاست. هنگام تغییر، هر دو نسخه باید هم‌زمان به‌روز شوند تا واگرایی نگیرند.

## انتشار

- سایت نهایی فقط از همین مخزن روی GitHub Pages منتشر می‌شود.
- اسکریپت‌های ساخت و مونتاژ در `orchestrator/` هستند.
- Workflow در `.github/workflows/pages.yml` است و مخازن Source را با Ref مشخص (پیش‌فرض `main`) Checkout می‌کند.
- `courses/data/registry.json` در زمان Build ساخته می‌شود و Commit نمی‌شود.
- بستهٔ استقرار cPanel با `orchestrator/package-cpanel.py` ساخته می‌شود؛ راهنما: [`../deploy/cpanel.md`](../deploy/cpanel.md).
