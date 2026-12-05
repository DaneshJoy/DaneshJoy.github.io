# Prompt: Markdown → Lesson Markdown (external agent)

Use this when lesson content is authored outside the workspace (ChatGPT, Claude, another
repo) and the result will be dropped into `courses/<course>/docs/lessons/`.

Markdown is the default lesson format. The page shell — header, sidebar, theme toggle,
Display Controls, breadcrumbs — belongs to the site. The lesson owns its prose, structure,
math, code, diagrams and the small set of registered components. Do not produce a page, an
MDX module, or a bundle of HTML/CSS/JS. If a lesson genuinely needs custom layout or
behaviour, it is an HTML lesson: see `lesson-html-agent-prompt.md` instead.

Reference implementation: `python-for-datascience/docs/lessons/00-sample-showcase.md`.

## Why Markdown and not MDX

- The stack is VitePress 1.6.4 + Vue 3 and it parses Markdown. MDX, React and JSX are not
  installed and must not be introduced.
- KaTeX, Shiki, Mermaid, containers and the lesson components are wired into the Markdown
  pipeline only. Raw HTML inside Markdown passes through, but it is **not** processed by
  KaTeX or Mermaid and it is **not** sanitized; do not use raw HTML for content.
- Components are already registered globally (`ChartJs`, `Video`, `Quiz`, `Ltr`,
  `HtmlLesson`). There are no imports in a lesson file.
- A lesson is a normal `.md` page: one `h1`, then `h2`/`h3` sections. The layout does not add
  a title of its own, so the `h1` is the visible lesson title; the sidebar label comes from
  `course.json` and the browser title from frontmatter `title`.

## What to hand over (and what not to)

**Hand over:** the course id, the lesson list (`id`, Persian title, English title, source
file), the source Markdown, the lesson assets, and a note for each lesson that needs a
video, chart, quiz or diagram.

**Do not hand over:** `assets/course.css`, fonts, `centers.json`, an HTML page, MDX, a
`package.json`, or a new library. Copying a stylesheet in invites a second font stack,
duplicate tokens and colors that ignore dark mode. The site already owns appearance.

## Copy-paste prompt

```text
You are converting course material into Markdown lesson files for the Daneshjoy teaching
platform (Persian, RTL, static site, VitePress 1.6.4, one shared layout for every lesson).

I will give you: the course id, the lesson list (id, Persian title, English title, source
file), the source Markdown, the assets, and which lessons need video/chart/quiz/diagram.

## Deliverable

For each lesson, one Markdown file plus its assets:

  lessons-package/
    <lesson-id>.md
    assets/<lesson-id>/<asset-file>

The file goes to docs/lessons/<lesson-id>.md. `<lesson-id>` is ASCII kebab-case, stable, and
equal to the filename stem. Never rename a published id.

Every lesson is registered in course.json (the integrator does this; propose the entry):

  { "id": "01-introduction",
    "title": { "fa": "مقدمه", "en": "Introduction" },
    "summary": { "fa": "…", "en": "…" },
    "file": "lessons/01-introduction.md",
    "format": "markdown" }

No `htmlMode` for Markdown. `file` is relative to `docs/`; the public URL is
`/courses/<course>/lessons/<lesson-id>.html`.

## Frontmatter and headings

- Frontmatter is optional and limited to `title` (and optionally `description`):
      ---
      title: عنوان فارسی جلسه
      ---
  `title` sets the browser title; the sidebar label comes from `course.json`. Keep them
  identical, and never put sidebar/order/layout config in frontmatter.
- Start the body with exactly one `#` — the lesson title, matching `title.fa`.
- Use `##` for main sections and `###` for subsections. Never skip a level.
- No manual anchors or ids; VitePress generates them.
- No page chrome: no header, footer, nav, breadcrumbs, theme toggle, Display Controls,
  lesson ribbon, table of contents, or prev/next links.

## Text and direction

- The page is RTL (`lang="fa-IR"`, `dir="rtl"`). Write Persian prose normally.
- English identifiers, paths, commands and code-ish tokens go in backticks:
      نرخ یادگیری را با `learning_rate` تنظیم کنید.
- An English word or short phrase in Persian prose goes in `<bdi>` so it cannot disturb the
  bidi order: `<bdi>gradient descent</bdi>`. Never use spaces or LRM/RLM characters to fake
  direction.
- A whole English paragraph, quote or list goes in an `<Ltr>` block on its own lines:
      <Ltr>
      This paragraph is English and must read left-to-right.
      </Ltr>
- Use Persian punctuation (، ؛ ؟ «») and keep the source's digits and wording. Do not
  translate, summarise, reorder or rewrite the lesson.
- Links: internal lesson links are relative and include `.html`
  (`[جلسهٔ بعد](./02-variables.html)`). External links need descriptive text and a real
  `https:` URL. No `javascript:` links.

## Math (KaTeX)

- Inline: `$E = mc^2$` — no space immediately inside the dollars.
- Display: `$$` on its own lines:
      $$
      \int_0^1 x^2\,dx = \frac{1}{3}
      $$
- Only `$` / `$$` delimiters are enabled. `\(...\)` and `\[...\]` do not work.
- A `$` that is not math (prices, shell variables) must be escaped: `\$5`.
- Keep Persian words outside formulas. `\text{...}` is for short labels and may not shape
  Persian correctly; prefer symbols and explain in prose.
- Equation numbers via `\tag{1}` if the source numbers them.
- A malformed formula fails `npm run build`. Fix the formula; do not "escape" it into text.

## Code (Shiki)

- Fenced block with a language:
      ```python
      df = pd.read_csv("data.csv")
      ```
- Line numbers, when useful: ` ```python:line-numbers `
- Highlight lines with braces: ` ```python:line-numbers {2,4-6} `
- The copy button and LTR direction are automatic; never add `dir` or copy markup.
- Inline code is for identifiers and short snippets; long code belongs in a fence.
- Do not paste syntax-highlight spans, line numbers, or copy buttons into the file.

## Diagrams (Mermaid)

- A fenced block with the `mermaid` language:
      ```mermaid
      flowchart LR
        A[دادهٔ خام] --> B[پاک‌سازی]
        B --> C[تحلیل]
      ```
- Supported families include flowchart, sequence, class and ER. Prefer `LR`/`RL` for wide
  diagrams and keep labels short.
- Do not set Mermaid themes or `%%{init}%%` config; the component follows the site theme.
- Do not paste an SVG or a screenshot of a diagram when the source can be expressed in
  Mermaid.

## Components (already registered; no import)

Component tags must start at the beginning of a line and be separated from prose by a blank
line. Attributes use Vue syntax; JSON props are safest in single quotes.

Chart.js — `type` (required), `data` (required), `options` (optional), `summary` (optional,
used as the accessible description and visible caption):

    <ChartJs
      type="bar"
      summary="نمونهٔ نمودار میله‌ای با دادهٔ آزمایشی"
      :data='{ "labels": ["فروردین", "اردیبهشت"], "datasets": [{ "label": "نمونه", "data": [12, 19] }] }'
    />

Use the standard Chart.js `data`/`options` shape. Omit colors unless the source needs them;
the component supplies RTL legend/tooltip defaults. Keep one chart per question and always
provide a `summary`.

Video (Aparat) — `id` (required), `title` (optional), `label` (optional):

    <Video id="abc123" title="عنوان ویدیو" />

`id` is the hash in `https://www.aparat.com/v/<id>`. The video is online-only: it loads on
click, shows an "online only" note, and is not available in the offline ZIP. Every lesson
must still make sense without it.

Quiz — `question` (required), `options` (required array), `answer` (required, zero-based
index), `explanation` (optional):

    <Quiz
      question="کدام تابع طول یک لیست را برمی‌گرداند؟"
      :options='["len()", "count()", "size()"]'
      :answer="0"
      explanation="len() طول هر شیء اندازه‌دار را برمی‌گرداند."
    />

Options are plain text, not HTML. `answer` must be a valid index. There is no storage and no
grading; the component is a self-check.

Ltr — a block-level English wrapper:

    <Ltr>
    English paragraph.
    </Ltr>

## Containers

Use the built-in VitePress containers; do not invent colored boxes:

    ::: tip نکته
    متن نکته.
    :::

    ::: warning هشدار
    متن هشدار.
    :::

    ::: info مثال
    متن مثال.
    :::

    ::: info تمرین
    متن تمرین.
    :::

    ::: details پاسخ تمرین
    این بخش باز و بسته می‌شود.
    :::

`tip`, `info`, `warning`, `danger` and `details` exist. The word after the type is the
title; without one, the default English label is shown. Do not nest containers deeper than
one level.

## Tables, images, links

- Tables are real Markdown tables with a header row. Keep them narrow; wide tables scroll
  inside their own wrapper, not the page.
- Images are local and relative to the lesson file:
      ![توضیح تصویر](../assets/images/<lesson-id>/diagram.svg)
  Course-wide assets may sit directly in `../assets/images/`. ASCII lowercase kebab-case
  filenames; alt text is required. Never use external image URLs, hotlinks or base64. If
  exact dimensions are needed, a single `<img>` with `alt`, `width`, `height` and
  `loading="lazy"` is allowed; otherwise prefer Markdown.
- Do not add captions by inventing layout. A short italic line under the image is enough.
- Internal links use `.html`; absolute domain names are forbidden. External links are
  allowed only when the source really cites them.

## Forbidden

- MDX, JSX, React, Vue SFC syntax, `import`/`export`, `<script>`, `<style>`, inline
  `style="..."`, `on*` handlers, `<iframe>` (use `Video`), `v-html`.
- Raw HTML for layout or decoration. The only HTML you should need is `<bdi>`, `<Ltr>`, the
  components above and a simple `<img>`; raw HTML is not processed by KaTeX/Mermaid and is
  not sanitized.
- New dependencies, CDN URLs, web fonts, analytics, remote fetch.
- Fixed pixel sizes for text/containers, `user-scalable=no`, emoji as icons.
- Rewriting or deleting educational content; inventing facts, exercises or examples.
- More than one `h1`; skipped heading levels; page-level chrome.

## Self-check before you answer

- One `#` matching `title.fa`; headings never skip a level.
- No MDX/JSX/import/script/style/iframe/on*/inline style; no external assets.
- Every `$` is intentional math or escaped (`\$`); every display formula closes.
- Code fences have a language; line numbers/highlights are only where they help.
- Mermaid is a fenced block, not an SVG screenshot and not a theme override.
- Component props match the reference; `Quiz.answer` is a valid zero-based index;
  `ChartJs.summary` is present.
- Images exist in the package, are relative, and have alt text.
- Internal links end in `.html`; Persian wording and order are unchanged.
- Each lesson is under ~1500 lines; split at natural `h2` boundaries into numbered lesson
  ids and say so in the report.

Return the Markdown files, the assets, and the proposed `course.json` entries.
```

## Component reference (exact props)

| Component | Required | Optional | Notes |
|---|---|---|---|
| `ChartJs` | `type`, `data` | `options`, `summary` | Lazy-loads Chart.js; RTL defaults; client-only; summary is the accessible label |
| `Video` | `id` | `title`, `label` | Aparat hash; click-to-load; online-only; offline shows a note and link |
| `Quiz` | `question`, `options`, `answer` | `explanation` | Zero-based `answer`; no storage; keyboard accessible |
| `Ltr` | — | — | `<div dir="ltr" lang="en">`; block content |
| `HtmlLesson` | `id` | — | Not for Markdown lessons; only the entry stub of an HTML lesson |

Containers are native VitePress (`::: tip`, `::: info`, `::: warning`, `::: danger`,
`::: details`); they add no JavaScript.

## Build gates the integrator runs

- `npm run build` runs `check:html` first (for HTML lessons) and then VitePress. A broken
  KaTeX formula fails the build; a missing image or an unknown component shows up as a build
  error or a literal tag in the output.
- `npm run preview` serves the site under `/courses/<course>/`; check the lesson there, not
  by opening the file directly.
- Offline ZIP: everything except the Aparat iframe must work with the network blocked.

## Notes for the integrator

- Copy the Markdown file to `docs/lessons/`; put assets under
  `docs/assets/images/<lesson-id>/`; add the `course.json` entry; rebuild.
- Keep `course.json` order as the source of lesson order. Do not sort by filename.
- If a lesson needs custom CSS/JS or a full-document layout, stop: author it as an HTML
  lesson with `lesson-html-agent-prompt.md` instead of smuggling it into Markdown.
- Existing educational content is never rewritten by integration; only paths and manifest
  fields are added.
