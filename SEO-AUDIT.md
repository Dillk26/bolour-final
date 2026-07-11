# SEO Audit — Bolour Law, P.C.

## Before → After Summary

| Area | Before (Jul 2026) | After (Jul 11, 2026) |
|------|-------------------|----------------------|
| Sitemap | Missing | `sitemap.xml` with 35+ canonical URLs |
| robots.txt | Missing | Present, points to production sitemap |
| 404 page | Missing | Branded `404.html` |
| Structured data | None | JSON-LD on homepage, contact, service pages, FAQ |
| Canonical tags | None | Production URLs on all public pages |
| Dev indexing | Uncontrolled | Sitewide `noindex, nofollow` until launch |
| Practice areas | Single anchor page | Hub + 15 dedicated service URLs |
| Location pages | None | Hub + 10 city pages |
| FAQ / Blog | None | `/faq/` live; `/blog/` with draft outlines |
| Contact form | Client-side demo | Formspree-ready (`YOUR_FORM_ID` placeholder) |
| tel: links | `tel:31085385558` | `tel:+13108538558` sitewide |
| Brand string | Mixed PC / P.C. | **Bolour Law, P.C.** standardized |
| Mobile CTA | Consultation only | Sticky call bar + header phone |

## Page Inventory (public)

| URL | Title (chars) | Meta desc (chars) | H1 | Canonical | Schema |
|-----|---------------|-------------------|-----|-----------|--------|
| `/` | 58 | 155 | Beverly Hills Family Law & Divorce Attorney | ✓ | LegalService graph |
| `/about.html` | 52 | 128 | (editorial — TODO tighten) | ✓ | LegalService graph |
| `/team.html` | 42 | 130 | (editorial) | ✓ | LegalService graph |
| `/contact.html` | 48 | 128 | Contact Our Beverly Hills Family Law Firm | ✓ | LegalService graph |
| `/practice-areas/` | 42 | 130 | Full-service family law… | ✓ | — |
| `/practice-areas/*/ ` | 45–58 each | 140–160 each | Keyword H1 each | ✓ | Service + FAQ + Breadcrumb |
| `/faq/` | 32 | 130 | Family Law FAQ | ✓ | FAQPage |
| `/locations/*/` | 48–55 each | 130–150 each | [City] Family Law & Divorce Attorney | ✓ | — |
| `/blog/` | 38 | 130 | Family Law Insights | ✓ | — |
| `/privacy.html` | 35 | 95 | — | ✓ | — |
| `/terms.html` | 38 | 95 | — | ✓ | — |

## Excluded from index (dev/draft)

- `index2.html` — duplicate homepage, `noindex`
- `practice-areas-preview.html` — internal preview, `noindex`
- `practice-areas.html` — redirect stub to `/practice-areas/`

## Remaining gaps (see SEO-TODO.md)

- Formspree account + real form ID
- `CNAME` file at launch only
- Remove `noindex` at launch
- Branded `og-default.jpg` (1200×630)
- Google Business Profile + review URLs in schema
- Image filename cleanup (spaces, competitor badge assets)
- Attorney review of all new copy
- Reconcile experience years (2017 vs. 10+ years)
- Full blog articles (outlines only)
- Rich Results Test verification
- Google Search Console + GA4

## Architecture decisions

- **URL style:** Folder URLs for new content (`practice-areas/divorce/`); legacy root pages remain `.html` until a future migration.
- **Sitemap:** Hand-maintained (not Jekyll auto-gen); `.nojekyll` added to skip Jekyll processing.
- **Dev URL:** Relative asset paths preserved for GitHub Pages project subpath compatibility.
