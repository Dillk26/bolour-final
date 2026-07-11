# SEO TODO — Human Actions Required

Items that cannot be completed in code alone. Check off as each is done.

## Launch cutover (Task 5)

1. **DNS:** `www` CNAME → `dillk26.github.io`; apex A/ALIAS records → GitHub Pages so `bolourlaw.com` redirects to `www`.
2. **Add `CNAME` file** containing `www.bolourlaw.com` only at launch; enable **Enforce HTTPS** in GitHub Pages settings once the certificate issues.
3. **Remove sitewide `noindex, nofollow`** meta and switch every page to `index, follow`.
4. Confirm canonicals, sitemap, schema, and OG URLs all read `https://www.bolourlaw.com/...` and match live URLs.
5. Verify production domain in **Google Search Console**, submit `sitemap.xml`, request indexing for homepage and priority service pages.
6. Check `site:dillk26.github.io` — if any dev URLs were indexed, add stubs with canonical + meta-refresh to production.

## Accounts & integrations

- [ ] Create **Formspree** account and replace `YOUR_FORM_ID` in `main.js` with the real form endpoint; confirm submissions reach rebecca@bolourlaw.com.
- [ ] Verify domain in **Google Search Console** and submit sitemap.
- [ ] Add site to **Bing Webmaster Tools**.
- [ ] Set up **GA4** and add tracking snippet when property ID is available.

## Google Business Profile

- [ ] Confirm NAP matches site exactly: Bolour Law, P.C. · 9701 Wilshire Blvd., Suite 1000, Beverly Hills, CA 90212 · (310) 853-8558
- [ ] Add `{{GBP_URL}}` — firm's actual Google Maps listing URL (replace TODO placeholders in contact page and schema)
- [ ] Add `{{REVIEW_URL}}` — direct "leave us a Google review" link
- [ ] Optimize categories (Family Law Attorney, Divorce Lawyer), services list, photos, posts

## Content & legal review

- [ ] **Attorney review** of all new SEO copy before removing noindex
- [ ] Reconcile **"since 2017" vs. "over 10 years"** experience claim — use one figure sitewide
- [ ] Confirm **LACBA** and **Beverly Hills Bar Association** memberships; replace competitor-sourced badge images with firm's licensed assets
- [ ] Obtain official **Super Lawyers Rising Star** badge files and follow usage guidelines
- [ ] Confirm written **client permission** for the three on-site Google review quotes
- [ ] Confirm **office hours** (currently assumed Mo–Fr 9:00–18:00)
- [ ] Verify **geo coordinates** for 9701 Wilshire Blvd., Suite 1000 (schema uses 34.0669, -118.4015 — confirm via Google Maps)
- [ ] Supply branded **og-default.jpg** (1200×630) for social sharing
- [ ] Add **Avvo** and **State Bar** profile URLs to schema `sameAs` if they exist

## Post-launch

- [ ] Run all pages through [Google Rich Results Test](https://search.google.com/test/rich-results)
- [ ] Build consistent citations (Avvo, Justia, FindLaw, Yelp, Apple Maps) matching NAP
- [ ] Review-generation plan via {{REVIEW_URL}}
- [ ] Publish blog post drafts (outlines in `/blog/`) after attorney approval
