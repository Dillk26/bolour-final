# SEO Changelog

Record of SEO-related changes. Update when editing shared blocks (header, footer, NAP, disclaimer, CTA).

## 2026-07-12 — Launch cutover + clean URLs

- Added `CNAME` → `www.bolourlaw.com`
- Flipped public pages from `noindex, nofollow` → `index, follow`
- Migrated flat pages to folder URLs: `/about/`, `/team/`, `/contact/`, `/privacy/`, `/terms/`
- Left redirect stubs at old `.html` paths (canonical + meta-refresh)
- Updated sitemap, internal links, and OG/canonical URLs to trailing-slash folder style
- Draft pages (`index2.html`, `practice-areas-preview.html`) remain `noindex`

## 2026-07-11 — Initial SEO overhaul

### Infrastructure
- Added `robots.txt`, `sitemap.xml`, `404.html`, `.nojekyll`
- Added `SEO-AUDIT.md`, `SEO-TODO.md`, `SEO-CHANGELOG.md`
- Sitewide `noindex, nofollow` during dev phase (remove at launch per SEO-TODO.md)
- Production canonicals point to `https://www.bolourlaw.com/...` from day one

### Architecture
- Migrated practice areas hub: `practice-areas.html` → `practice-areas/index.html`
- Created dedicated service pages under `practice-areas/*/index.html`
- Created `faq/index.html`, `locations/index.html`, `locations/los-angeles/index.html`, `blog/index.html`
- `index2.html` and `practice-areas-preview.html` set to `noindex`

### Technical SEO
- JSON-LD `LegalService` / `Attorney` / `WebSite` graph on key pages
- Per-page `BreadcrumbList`, `Service`, and `FAQPage` schema where applicable
- Open Graph and Twitter Card meta on all public pages
- Normalized `tel:+13108538558` sitewide
- Standardized brand to **Bolour Law, P.C.** (comma before P.C.)

### Conversion
- Formspree wiring in `main.js` (placeholder form ID — see SEO-TODO.md)
- Mobile sticky "Call Now" bar (CSS-only)
- Header phone link on mobile
- Trust bar on homepage and service pages
- Attorney-advertising disclaimer in footer

### Shared blocks (keep identical across pages)
- `<header class="site-header">` — logo, nav, CTA
- `<footer class="site-footer">` — NAP, practice links, location links, disclaimer
- `.call-bar` — mobile sticky call CTA
- `#skip-link` — skip to main content
