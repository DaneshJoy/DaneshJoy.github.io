const I18N = {
  fa: {
    home: 'خانه',
    homeTitle: 'سعید محققی',
    aboutDocTitle: 'درباره من — سعید محققی',
    contactDocTitle: 'ارتباط با من — سعید محققی',
    name: 'سعید محققی',
    tagline: '[شعار کوتاه — تکمیل شود]',
    coursesTitle: 'دوره‌های آموزشی',
    coursesDesc: 'فهرست دوره‌ها به تفکیک مرکز ارائه‌دهنده.',
    aboutTitle: 'درباره من',
    aboutDesc: 'سابقه، تحصیلات و حوزه‌های کاری.',
    contactTitle: 'ارتباط با من',
    contactDesc: 'ایمیل و راه‌های ارتباطی.',
    backHome: 'بازگشت به خانه',
    footer: '© ۱۴۰۵ سعید محققی',
    themeLabel: 'تغییر پوسته',
    langLabel: 'تغییر زبان',
    aboutPlaceholder: '[متن درباره من — تکمیل شود]',
    aboutNote: 'این بخش به‌زودی تکمیل می‌شود.',
    contactIntro: 'برای هماهنگی دوره‌ها یا پرسش‌ها، از یکی از ایمیل‌های زیر استفاده کنید.',
    socialTitle: 'شبکه‌های اجتماعی',
    socialPlaceholder: '[به‌زودی — تکمیل شود]',
    sectionsLabel: 'بخش‌ها',
    navLabel: 'ناوبری',
    homeMeta: 'دوره‌های آموزشی، درباره من و راه‌های ارتباطی.',
    aboutMeta: 'درباره سعید محققی.',
    contactMeta: 'راه‌های ارتباط با سعید محققی.',
  },
  en: {
    home: 'Home',
    homeTitle: 'Saeed Mohagheghi',
    aboutDocTitle: 'About Me — Saeed Mohagheghi',
    contactDocTitle: 'Contact Me — Saeed Mohagheghi',
    name: 'Saeed Mohagheghi',
    tagline: '[Short tagline — TBD]',
    coursesTitle: 'Courses',
    coursesDesc: 'All courses, grouped by the center that offers them.',
    aboutTitle: 'About Me',
    aboutDesc: 'Background, education and areas of work.',
    contactTitle: 'Contact Me',
    contactDesc: 'Email and ways to reach me.',
    backHome: 'Back to home',
    footer: '© 2026 Saeed Mohagheghi',
    themeLabel: 'Toggle theme',
    langLabel: 'Switch language',
    aboutPlaceholder: '[About text — TBD]',
    aboutNote: 'This section will be completed soon.',
    contactIntro: 'For course arrangements or questions, use one of the emails below.',
    socialTitle: 'Social links',
    socialPlaceholder: '[Coming soon — TBD]',
    sectionsLabel: 'Sections',
    navLabel: 'Navigation',
    homeMeta: 'Courses, about me and ways to get in touch.',
    aboutMeta: 'About Saeed Mohagheghi.',
    contactMeta: 'How to reach Saeed Mohagheghi.',
  },
};

const root = document.documentElement;
const store = {
  get(k) { try { return localStorage.getItem(k); } catch { return null; } },
  set(k, v) { try { localStorage.setItem(k, v); } catch { /* private mode */ } },
};

function currentLang() {
  const q = new URLSearchParams(location.search).get('lang');
  if (q === 'fa' || q === 'en') return q;
  return store.get('lang') === 'en' ? 'en' : 'fa';
}

function t(key) {
  const lang = root.lang === 'en' ? 'en' : 'fa';
  return (I18N[lang] && I18N[lang][key]) || I18N.fa[key] || key;
}

function applyLang(lang) {
  root.lang = lang;
  root.dir = lang === 'en' ? 'ltr' : 'rtl';

  const page = document.body.dataset.title;
  document.title = (page && I18N[lang][page]) || I18N[lang].homeTitle;

  const metaKey = document.body.dataset.meta;
  const meta = document.querySelector('meta[name="description"]');
  if (metaKey && meta && I18N[lang][metaKey]) meta.content = I18N[lang][metaKey];

  document.querySelectorAll('[data-i18n]').forEach((el) => {
    const key = el.dataset.i18n;
    if (I18N[lang][key] != null) el.textContent = I18N[lang][key];
  });
  document.querySelectorAll('[data-i18n-placeholder]').forEach((el) => {
    const key = el.dataset.i18nPlaceholder;
    if (I18N[lang][key] != null) el.placeholder = I18N[lang][key];
  });
  document.querySelectorAll('[data-i18n-aria]').forEach((el) => {
    const key = el.dataset.i18nAria;
    if (I18N[lang][key] != null) el.setAttribute('aria-label', I18N[lang][key]);
  });

  const langBtn = document.querySelector('.lang-toggle');
  if (langBtn) langBtn.textContent = lang === 'fa' ? 'EN' : 'فا';

  store.set('lang', lang);

  const url = new URL(location.href);
  if (lang === 'fa') url.searchParams.delete('lang');
  else url.searchParams.set('lang', lang);
  history.replaceState(null, '', url);
}

function toggleTheme() {
  const isDark = root.dataset.theme
    ? root.dataset.theme === 'dark'
    : matchMedia('(prefers-color-scheme: dark)').matches;
  const next = isDark ? 'light' : 'dark';
  root.dataset.theme = next;
  store.set('theme', next);
}

document.addEventListener('DOMContentLoaded', () => {
  const savedTheme = store.get('theme');
  if (savedTheme === 'light' || savedTheme === 'dark') root.dataset.theme = savedTheme;
  applyLang(currentLang());

  document.querySelector('.theme-toggle')?.addEventListener('click', toggleTheme);
  document.querySelector('.lang-toggle')?.addEventListener('click', () => {
    applyLang(root.lang === 'en' ? 'fa' : 'en');
  });
});
