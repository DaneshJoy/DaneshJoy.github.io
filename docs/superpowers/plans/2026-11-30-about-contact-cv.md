# About and Contact Update Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace About placeholders with a concise bilingual CV-based profile and add the requested social IDs, LinkedIn URL, and location to Contact.

**Architecture:** Keep the existing static HTML and `site.js` dictionary-based translation pattern. Add semantic About sections and contact rows; retain user-provided contact details, and link to the GitHub and Google Scholar profiles listed on the CV. Do not copy the private PDF into the repository.

**Tech Stack:** HTML, CSS already in `website/assets/style.css`, vanilla JavaScript i18n, Python preview tooling, headless Chrome.

**Spec:** `/shared/daneshjoy-workspace/daneshjoy-platform-architecture-v5.md` §4, §12, §15.2; `/shared/daneshjoy-workspace/TEACHING-PORTAL-STYLE-GUIDE.md` §1, §7, §9.

## Global Constraints

- Keep Persian (`lang="fa"`, `dir="rtl"`) as the default and support English (`lang="en"`, `dir="ltr"`).
- Use logical CSS properties and local assets; do not introduce online dependencies.
- Keep mixed-direction URLs and identifiers isolated as LTR.
- Do not expose or copy the private CV PDF into the repository.
- Preserve existing email addresses and the user-supplied LinkedIn URL.
- Do not run Git commands at Workspace root; do not push or deploy.

## Review Focus

- CV facts and dates are transferred accurately; test both language renderings against the PDF text.
- User-supplied LinkedIn URL wins over the different LinkedIn URL printed in the CV; test the rendered href exactly.
- Social handle is text, not a fabricated platform-specific destination; verify exact spelling in both languages.
- Long Persian/English content does not overflow at mobile width; inspect 360px screenshots.
- All added links use valid HTTPS/mailto targets and the workspace link checker reports no broken internal links.

---

### Task 1: Update About and Contact pages

**Files:**
- Modify: `website/about.html`
- Modify: `website/contact.html`
- Modify: `website/assets/site.js`
- Verify: assembled workspace preview with `workspace-tools/check-links.py`

**Interfaces:**
- Consumes: existing `data-i18n`, `data-i18n-aria`, `site.js` language toggle and shared page styles.
- Produces: semantic About sections and Contact entries, all translated through the existing dictionaries.

- [ ] Replace the About placeholder with a profile summary, education (BSc 2004–2009, MSc 2010–2012, PhD 2014–2021), work/teaching roles (Parsiss 2011–2022, lecturer/freelancer 2021–present, Visio Impulse 2022–2026), selected AI/software skills, honors, GitHub, and Google Scholar. Preserve the CV's stated facts; translate to Persian for `fa`.
- [ ] Add Contact entries for Rubika/Bale/Telegram ID `SAEED_MHQ`, LinkedIn `https://www.linkedin.com/in/saeed-mohagheghi`, and location «دانشگاه شاهد، دانشکده فنی، طبقه سوم», retaining both existing mailto links.
- [ ] Add corresponding fa/en dictionary keys in `site.js`; keep URLs and social ID LTR-isolated.
- [ ] Verify both pages in fa and en using headless Chrome at desktop and 360px viewport; confirm all text and exact links, with no horizontal overflow.
- [ ] Run `python3 workspace-tools/check-links.py`; expected: `0 broken`.
