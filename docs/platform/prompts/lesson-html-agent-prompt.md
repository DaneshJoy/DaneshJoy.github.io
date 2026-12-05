# Prompt: Markdown → Lesson HTML (external agent)

Use this when lesson content is authored outside the workspace (ChatGPT, Claude, another
repo) and the result will be dropped into `courses/<course>/docs/lessons/html/` for integration here.

**Default first:** ordinary prose lessons are Markdown — use
`lesson-markdown-agent-prompt.md`. This HTML prompt is only for lessons that need a layout or
behaviour Markdown cannot express.

## Why a fragment, not a page

Per `daneshjoy-platform-architecture-v5.md` §11.3 and `TEACHING-PORTAL-STYLE-GUIDE.md`, every
lesson is rendered inside one shared layout: title, session ribbon, breadcrumbs, sidebar,
theme toggle and Display Controls all come from `course.json` + the layout. A generated
`<!doctype html>` page would duplicate that chrome and fight the theme. So the deliverable is
`format: "html"`, `htmlMode: "fragment"`: **content markup only, zero page shell.**

Lesson CSS and JS are allowed (§11.4) but live in sibling files, scoped and lifecycle-managed —
never inline, never a standalone page. **Current pilot status:** the renderer loads
`<lesson-id>.html`, strips inline scripts/handlers, and renders it; sibling
`<lesson-id>.css`/`.js` loading and the `mount`/`unmount` API are Stage 1 work, so do not rely
on them yet. An iframe is the documented exception only for content that genuinely needs
isolation (full apps, WebGL); it loses the shared theme and Display Controls, so it is the last
resort, not the default.

## Why sibling files and not manifest fields

`course.json` lesson entries have no `css`/`js` fields, and adding them is a schema change in
`course-kit` + `build-registry.py`. The intended contract is that the build discovers
`<lesson-id>.css` and `<lesson-id>.js` next to `<lesson-id>.html` (inside
`docs/lessons/html/`). No schema change, nothing to forget in the manifest, and a lesson that
has no CSS/JS simply has no such file. From `v1.0` the entry page is a Markdown stub
`docs/lessons/<lesson-id>.md` containing `<HtmlLesson id="<lesson-id>" />`, so the public URL
stays `/courses/<course>/lessons/<lesson-id>.html`.

## What to hand over (and what not to)

**Hand over:** the prompt below, the lesson list, the source Markdown, the style contract in
the appendix, and the lesson assets. If one real lesson is already finished, hand that over
too — a worked example is the strongest style signal there is.

**Do not hand over:** `assets/course.css`, `courses/assets/portal.css`, the font files, or
`centers.json`. Copying a stylesheet in invites `:root` duplication, a second font stack, and
hardcoded colors that ignore the theme. The full `TEACHING-PORTAL-STYLE-GUIDE.md` is also the
wrong input: two thirds of it is portal cards, tab bars, ribbons and the theme toggle, and an
agent given that document will try to rebuild them *inside* a lesson.

The stylesheet is not the style. The style is a small set of promises the layout already
keeps: one font stack, one token vocabulary, one theme mechanism, one scale. The agent only
needs the promises, not the implementation.

Rule of thumb: **the agent writes structure and behaviour; the project writes appearance.**
A content lesson carries zero design decisions, so its output automatically looks right. Only
an interactive widget gets scoped CSS, and even then only through tokens.

---

## Copy-paste prompt

```text
You are converting course material into lesson files for the Daneshjoy teaching platform
(Persian, RTL, static site, one shared layout for every lesson).

I will give you: the course id, the lesson list (id, Persian title, English title, source
file), the source Markdown files, and which lessons are interactive.

## Two lesson kinds

- CONTENT lesson (default): HTML fragment only. No CSS, no JS.
- INTERACTIVE lesson: HTML fragment + one scoped CSS file + one JS file. Only when the source
  needs behaviour (quiz, slider, step-through demo, diagram control). Never invent
  interactivity the source does not ask for.

## Deliverable

For each lesson, one HTML *fragment*, not a web page.

Forbidden in the HTML: <!doctype>, <html>, <head>, <body>, <title>, <meta>, <link>, <style>,
<script>, and any inline style="" attribute. Also forbidden: site chrome — no header, footer,
nav, sidebar, breadcrumbs, theme toggle, page <h1>, lesson-number ribbon, table of contents,
or next/previous links. The platform supplies all of that. A lesson may have its own small
widget (including a small tab group), but never page-level chrome: no second header, no theme
toggle, no zoom/Display Controls, no language switcher, no breadcrumbs, no session ribbon.

CSS goes in <lesson-id>.css, JS in <lesson-id>.js. Never inline either.

Output package:

  lessons-package/
    manifest.json
    <lesson-id>.html
    <lesson-id>.css        (interactive only)
    <lesson-id>.js         (interactive only)
    assets/<lesson-id>/<asset-file>

manifest.json is one array of lesson entries using exactly the project's fields, no extras:

  { "lessons": [
      { "id": "01-introduction",
        "title": { "fa": "…", "en": "…" },
        "summary": { "fa": "…", "en": "…" },
        "file": "lessons/01-introduction.md",
        "format": "html",
        "htmlMode": "fragment" } ] }

Integration then creates the entry stub `docs/lessons/01-introduction.md` containing
`<HtmlLesson id="01-introduction" />` and places the fragment at
`docs/lessons/html/01-introduction.html`. The public URL stays
`/courses/<course>/lessons/01-introduction.html`.

Do not add css/js fields — the build discovers sibling files by name. `id` is ASCII
kebab-case and equals the HTML filename stem. `summary` is 1–2 sentences per language; the
English title/summary is a faithful rendering of the Persian, not a new idea.

## HTML rules

**Sanitizer:** the build runs an allowlist sanitizer (parse5) over every fragment before it is
rendered. Allowed elements are semantic lesson markup (headings h2–h6, `p`, lists, `table`,
`pre`/`code`, `figure`/`img`, `a`, `aside`, `bdi`, …); allowed attributes are
`class, id, dir, lang, title, href, src, alt, width, height, loading, decoding, colspan,
rowspan, scope, rel, target` plus `data-*`. Everything else is dropped or unwrapped:
`script/style/iframe/object/embed/svg/math/form/template`, `srcdoc`, `style`, `on*`,
`xlink:*`, `javascript:`/`data:` URLs, and external image `src`. Do not rely on inline CSS or
JS inside the fragment.

1. Exactly one root element:
   <div class="l-lesson l-<lesson-id>" data-lesson="<lesson-id>"> … </div>
   The build check (`npm run check:html`) rejects a fragment that sanitizes to anything other
   than exactly one top-level `div.l-lesson` element.
2. Headings start at <h2> (the lesson title is <h1>, supplied by the layout). Never skip a
   level. Anchors, if needed, get ASCII kebab-case ids prefixed with the lesson id.
3. Preserve the source: order, headings, numbers, formulas, examples, warnings, code output
   and emphasis. Do not rewrite, summarise, translate, reorder, or delete. Do not add
   introductions, conclusions, exercises, facts, or filler of your own. If something is
   ambiguous, keep it as-is and list it in your report.
4. Persian text is plain text; the layout sets dir="rtl". Use <bdi> around inline Latin
   tokens that could disturb bidi (variable names, file paths, English terms inside a Persian
   sentence). Never rely on spaces or punctuation tricks for direction.
5. Code blocks: <pre><code dir="ltr" class="language-<lang>">…</code></pre>, with <, > &
   escaped. No syntax-highlight spans, no line numbers, no copy buttons. (VitePress Shiki and
   its copy button apply to Markdown lessons, not to HTML fragments.)
6. Tables: real <table> with <caption> or a preceding <h3>, <thead>, and <th scope="col"> /
   <th scope="row">. Wrap wide tables in <div class="l-table-wrap">. No layout tables.
7. Images: relative paths only — assets/<lesson-id>/<file> — ASCII lowercase kebab-case
   filenames. Every <img> needs alt (empty alt only if purely decorative), width and height
   when known, loading="lazy", decoding="async". No external URLs, no hotlinks, no base64.
   Use <figure> + <figcaption> when the source had a caption.
8. Notes and warnings: <aside class="l-note"> with <p><strong>نکته:</strong> …</p> (or
   «هشدار»). No invented colored boxes, badges, or icon systems.
9. No emoji as icons or decoration. Inline SVG only if the source truly needs a diagram, and
   then aria-hidden="true" with an adjacent text description.
10. Math: write formulas as HTML (<var>, <sub>, <sup>, <span dir="ltr">). If LaTeX is
    unavoidable, keep it in <code dir="ltr"> and add <!-- needs-math: … -->. Never load a
    formula library. HTML fragments are not processed by KaTeX; if a lesson needs real math
    (inline/display), author it as Markdown (`$...$` / `$$...$$`) instead of an HTML fragment.
11. Interactivity hooks: use data-l-* attributes and elements inside the root. Do not rely on
    ids the platform might reuse; if you need ids, prefix them <lesson-id>--.
12. Accessibility: descriptive link text (no "اینجا کلیک کنید"), foreign-language quotes get
    lang="en" (or the right code), no meaning carried by color alone.
13. File hygiene: UTF-8 without BOM, LF line endings, 2-space indent, no trailing whitespace.
14. Keep each lesson under ~1500 lines. If a source is longer, split at natural <h2>
    boundaries into numbered lesson ids and say so in the report.

## CSS rules (interactive lessons only)

C1. Every selector starts with the lesson root class:
      .l-01-intro .panel { … }        correct
      .panel { … }                    forbidden (leaks into every lesson)
    Forbidden selectors: bare elements (h2, ul, table), *, :root, html, body, and any class
    not under the root prefix.
C2. Prefix everything you invent: custom properties --l-<lesson-id>-*, keyframes
    l-<lesson-id>-*, and animation names accordingly.
C3. No @import, no @font-face, no url() to a remote host, no CDN. Fonts, images and icons come
    from the project or from assets/<lesson-id>/. Never set font-family: the layout's stack is
    inherited, including inside SVG <text>. Inline SVG uses stroke/fill="currentColor" so it
    follows the theme; never bake theme-dependent colors into a raster image.
C4. Colors only from the existing tokens: var(--color-text), --color-muted, --color-bg,
    --color-surface, --color-card, --color-border, --color-accent, --color-accent2,
    --color-warn, --color-danger. For translucency use color-mix(in srgb, var(--color-text)
    10%, transparent). No hardcoded hex or rgb() — a fixed color ignores dark mode.
    If you truly need a new color, define it as a scoped custom property with
    light-dark(<light>, <dark>) and pick values that pass AA in both themes.
C5. Never write @media (prefers-color-scheme) for colors: the layout uses color-scheme +
    light-dark() so the user's explicit theme choice wins. prefers-reduced-motion is the only
    media query you may use.
C6. Sizes in rem/em/%/ch/clamp(); px only for borders, outlines and hairlines. Never set
    font-size on the root or on html/body (the platform scales the root for Display Controls),
    and never give the root a fixed width or height.
C7. Logical properties: margin-inline, padding-block, inset-inline-start/end, border-inline-*.
    No left/right/top/bottom for layout. (The one physical exception, the flat-paper card
    ribbon, belongs to the layout — never reproduce it.)
C8. No position: fixed (the theme toggle and Display Controls live there). absolute inside the
    lesson root or sticky within it is fine.
C9. Never overflow-x: hidden on the root — put overflow-x: auto on the specific wrapper
    (.l-table-wrap, code blocks, wide figures).
C10. Wrap animation and transition in @media (prefers-reduced-motion: no-preference), and never
     let motion be the only carrier of meaning.
C11. Canvas/SVG: size it with CSS (inline-size: 100%, aspect-ratio), set the backing store from
     getBoundingClientRect() × devicePixelRatio, and redraw on ResizeObserver — fixed pixel
     canvas sizes break the 80–200% zoom.

## JS rules (interactive lessons only)

J1. ES module with exactly two named exports:
      export function mount(root, context) { … }
      export function unmount(root, context) { … }
    mount may be async. unmount must be safe to call twice and after a failed mount, and must
    leave no listener, timer, observer or animation frame behind.
J2. `context` is not a stable public API yet: read only what you need, feature-detect
    everything, assume fields may be missing.
J3. Touch only root and its descendants. No document.querySelector, no getElementById, no
    window globals, no new globals, no globals leaking from module scope that outlive unmount.
    root.ownerDocument is allowed only for matchMedia or navigator.clipboard when genuinely
    required — list it in the report.
J4. Cleanup: listeners via one AbortController per mount ({ signal }) and abort() in unmount;
    timers collected and cleared; IntersectionObserver/ResizeObserver disconnected;
    requestAnimationFrame cancelled.
J5. No eval, no new Function, no innerHTML/insertAdjacentHTML with data, no remote fetch, no
    import from a URL, no third-party library unless I approve it and it is vendored locally.
J6. No localStorage/sessionStorage with global keys; if persistence is needed, prefix the key
    l-<lesson-id>-.
J7. Progressive enhancement: without JS the lesson is still complete and readable. JS only
    adds behaviour; meaning-carrying content lives in the HTML.
J8. Accessibility: real <button>/<input>/<select> elements, keyboard operable, visible
    focus-visible, labels and aria-* where needed, no tabindex greater than 0. Respect
    prefers-reduced-motion in JS-driven animation too.
J9. No setInterval polling; no animation loop running while the lesson is hidden
    (pause on document visibility change, resume on mount).
J10. If the source needs a real app (physics canvas, WebGL, heavy library), do not ship it as a
     fragment: keep the static fallback, add <!-- needs-app: … -->, and say in the report that
     the integrator must decide full-document/iframe.

## Self-check before you answer

- No doctype/html/head/body/style/script/inline style in any HTML file.
- No absolute or external URLs; every image path exists inside the package.
- Every <img> has alt; every <table> has a header row or column; headings start at h2 and
  never skip a level.
- In every .css: every selector starts with .l-<lesson-id>; no @import, @font-face, http url,
  hex/rgb color, font-family, prefers-color-scheme, bare element selector, *, :root, html or
  body.
- In every .js: no document./window. lines outside the ones listed in the report; mount and
  unmount both exported; every addEventListener has a matching cleanup.
- Persian text unchanged in meaning and wording, except for the manifest's English fields.
- manifest.json parses as JSON and uses only the fields listed above.

## Report

After the files: lesson id → source file mapping, which lessons are interactive and why, the
CSS/JS files produced, anything left as needs-interactivity / needs-math / needs-app, any
content you were unsure about, any remote image the integrator must download, any source file
you split, and every root.ownerDocument use.

Do not edit course.json. Do not build, style, or preview the lesson as a standalone page.
```

---

## Appendix: style contract (paste with the prompt)

This is the part that makes generated files match the project. It replaces handing over the
stylesheet: names and meanings only, no values the layout does not already own.

```text
## Platform style contract — do not restyle the page

The layout owns appearance and chrome. You do not write theme code, fonts, or page-level UI.

Fonts (already loaded by the layout — never add @font-face, @import, or a font-family of your
own; text inside SVG <text> inherits too):
  body text and UI: Vazirmatn, system-ui, sans-serif
  code, formulas, technical literals: ui-monospace, "Courier New", Consolas, monospace
  base size 1rem · small 0.875rem · line-height 1.85 · headings weight 700–900
  section heading 1.75rem

Colors — use the token that matches the role, never a literal color:
  --color-bg        page background
  --color-surface   subtle panel / inset background
  --color-card      raised surface
  --color-text      body text
  --color-muted     secondary text, metadata, captions
  --color-border    hairlines and separators
  --color-accent    primary / success state (green)
  --color-accent2   links, active control, secondary accent (blue)
  --color-accent3   highlight (pink) — sparingly
  --color-warn      warning
  --color-danger    error only, never decoration

Spacing and radius (already defined; reuse instead of inventing values):
  --space-1 .25rem · --space-2 .5rem · --space-3 1rem · --space-4 1.5rem · --space-5 2.5rem
  --radius-sm .5rem · --radius-md .75rem · --radius-lg 1rem

Theme: the layout sets color-scheme and data-theme on the root. Tokens already resolve for
light and dark. If you must invent a color, define it as a scoped custom property with
light-dark(<light>, <dark>) and make both values pass AA. Never write a
@media (prefers-color-scheme) block for colors — it would ignore the user's explicit theme
choice.

Owned by the platform — do not implement, restyle, or duplicate: page header and footer,
breadcrumbs, the session number ribbon, the course/session cards, the tab bar, the theme
toggle, the language switcher, Display Controls (zoom, presentation mode, content width,
fullscreen), print CSS, and the lesson title (<h1>).
```

---

## Integration side (what happens here)

1. Drop `<lesson-id>.html`, optional `<lesson-id>.css` / `<lesson-id>.js`, and
   `assets/<lesson-id>/` into the course repo's lesson folder.
2. Merge the `manifest.json` entries into `course.json` → `lessons[]` (order = array order).
3. The lesson renderer must, per lesson: inject the fragment into the layout root, add
   `<link rel="stylesheet">` for the CSS (or import it through the build), and
   `import()` the JS module, calling `mount(root, context)` after insertion and
   `unmount(root, context)` before removal/route change.
4. Run `python3 workspace-tools/build-registry.py` and `python3 workspace-tools/serve.py`,
   then check the lesson at `/courses/<course>/` and run `check-links.py`.

Review is mandatory, not optional: §11.4 says unknown HTML/JS on the same origin is not
trusted. Generated JS is reviewed line by line before merge — no `eval`, no remote requests,
no touching anything outside its root.

Known gaps:

- The lesson renderer/layout is Stage 2 work. Until it exists, these fragments render as
  plain semantic HTML with no lesson styling; the markup is the contract.
- §16 still lists the exact CSS isolation method and the final JS API as open decisions. The
  rules above are the conservative version that works whether isolation ends up being class
  prefixing, `@scope`, or Shadow DOM: nothing global, everything under the root.
- Auto-discovery of sibling `.css`/`.js` is a build convention. If explicit manifest fields
  are wanted later, that is a `course-kit` schema + `build-registry.py` change, not something
  the external agent should assume.
