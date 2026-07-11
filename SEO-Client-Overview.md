# Bolour Law, P.C. — Website SEO Overview

**Prepared for:** Bolour Law, P.C.  
**Date:** July 11, 2026  
**Production domain (target):** [www.bolourlaw.com](https://www.bolourlaw.com)  
**Current preview:** [dillk26.github.io/bolour-final](https://dillk26.github.io/bolour-final/)

This document explains how the new website has been prepared for search engines and lead generation, what is already in place, and what still requires your input before the site goes live on your domain.

---

## Your goals (in order of priority)

Based on your SEO questionnaire and intake, the site is built to support:

1. **Phone calls and consultations** — the primary conversion goal  
2. **Contact form submissions** — secondary lead source  
3. **Strong rankings for your brand name** — “Bolour Law,” “Bolour Law P.C.,” “Rebecca Bolour”  
4. **Visibility for priority practice areas** — especially high-asset divorce, custody, prenuptial/postnuptial agreements, domestic violence restraining orders, and divorce filing  
5. **Local visibility** — Beverly Hills first, then Los Angeles and surrounding communities  

All SEO work follows **white-hat** practices: no keyword stuffing, no fake reviews in search markup, and no unsupported “best” or “#1” claims (California attorney advertising rules).

---

## Why the site is not on Google yet (on purpose)

The site currently lives on a **development URL** (`dillk26.github.io/bolour-final`) while design and SEO are finalized.

Every page includes a **“do not index”** instruction (`noindex`) so Google does not rank the preview site or compete with your real domain. This is intentional and will be removed **only when** `www.bolourlaw.com` is connected and you are ready to launch.

Your production URLs, sitemap, and structured data already point to `https://www.bolourlaw.com/...` so the transition is clean.

---

## What has been optimized

### 1. Site structure — more pages, clearer focus

Previously, all practice areas lived on **one long page** with jump links (e.g. `#divorce`). Search engines treat dedicated pages much better than sections on a single page.

**Now:**

| Section | What we built |
|--------|----------------|
| **Homepage** | Keyword-focused headline for Beverly Hills family law and divorce |
| **Practice areas hub** | Overview at `/practice-areas/` with links to each service |
| **15 service pages** | Individual pages for divorce, high-asset divorce, child custody, child/spousal support, property division, restraining orders, prenuptial/postnuptial agreements, mediation, consulting attorney, legal separation, modifications, domestic partnerships, and parentage |
| **FAQ** | Common questions with answers linking to relevant services |
| **Locations** | Hub plus 10 area pages (Los Angeles, Santa Monica, West Hollywood, Encino, Woodland Hills, Van Nuys, Chatsworth, Culver City, Orange County, Ventura County) |
| **Blog** | Index page with **12 article outlines** ready for full drafts after your approval |

Each priority service targets its own search phrases so pages do not compete against each other.

---

### 2. On-page SEO — what Google reads on each page

For every public page we added or updated:

- **Unique page title** — primary keyword first, brand at the end (under ~60 characters)  
- **Meta description** — summary with a call to action and phone number (~140–160 characters)  
- **One clear H1 heading** — includes the main topic (e.g. “Beverly Hills Divorce Attorney”)  
- **Educational body copy** — process-focused content written for your audience (discretion, complexity, Southern California)  
- **FAQ sections** on service pages — real questions and answers (also used for rich results)  
- **Internal links** — related services cross-linked with descriptive text  

**Example homepage focus:**  
*Beverly Hills family law attorney · divorce attorney Beverly Hills*

**Example priority pages:**

- High-asset divorce — Los Angeles & Beverly Hills  
- Child custody — Los Angeles  
- Domestic violence restraining orders  
- Prenuptial / postnuptial agreements  
- Family law mediation  
- Divorce consulting & settlement counsel  

---

### 3. Technical SEO — behind-the-scenes foundations

| Item | Purpose |
|------|---------|
| **sitemap.xml** | Tells Google every page on the site (35+ URLs) |
| **robots.txt** | Allows crawling and points to the sitemap |
| **404 page** | Branded error page with phone number and navigation |
| **Canonical URLs** | Each page declares its official `www.bolourlaw.com` address |
| **Open Graph tags** | Controls how links look when shared (Facebook, LinkedIn, iMessage, etc.) |
| **Structured data (JSON-LD)** | Machine-readable business info: firm name, address, phone, attorney, services, FAQs |
| **Consistent NAP** | Name, address, phone identical sitewide — critical for Google Maps / local pack |
| **Mobile call bar** | Fixed “Call Now” button on phones |
| **Skip link & accessibility** | Better usability (also supports SEO indirectly) |

**Structured data includes (where applicable):**

- Law firm / attorney (`LegalService`, `Attorney`)  
- Rebecca Bolour (`Person`) — Super Lawyers Rising Star, State Bar  
- Service pages (`Service` + `FAQPage` + breadcrumbs)  
- FAQ page (`FAQPage`)  

We **did not** add review star markup from your on-site Google quotes — Google discourages that for law firms and it can trigger penalties. Your reviews remain visible on the page; they should continue to live on your **Google Business Profile** for map rankings.

---

### 4. Local SEO

- **Footer and contact page** use one consistent listing:  
  **Bolour Law, P.C. · 9701 Wilshire Blvd., Suite 1000, Beverly Hills, CA 90212 · (310) 853-8558**  
- **Location pages** describe how you serve each community from the Beverly Hills office  
- **Contact page** includes map embed, office hours (Mon–Fri 9–6, pending your confirmation), and service area list  
- Phone numbers are **tap-to-call** on mobile (`tel:+13108538558`)

---

### 5. Conversion optimization (SEO + leads)

SEO brings visitors; these features turn visits into calls and inquiries:

- **Primary CTA:** “Call (310) 853-8558 for a Confidential Consultation”  
- **Secondary CTA:** Contact form (Formspree — see below)  
- **Trust bar** on key pages: exclusively family law · Super Lawyers Rising Star since 2023 · boutique attention  
- **Attorney advertising disclaimer** in the footer on all pages  

---

### 6. Contact form (in progress — your action)

The form is built and styled. It needs a **free Formspree account** (~5 minutes) to deliver submissions to `rebecca@bolourlaw.com`:

1. Sign up at [formspree.io](https://formspree.io)  
2. Create a form → notification email: `rebecca@bolourlaw.com`  
3. Copy your form URL (e.g. `https://formspree.io/f/abc123`)  
4. We replace one placeholder line in the site code and redeploy  

**Free tier:** typically 50 submissions/month — sufficient for most boutique firms.

---

## What still needs to be done before launch

Grouped by who typically handles each item.

### A. Launch & domain (technical — when you are ready to go live)

| Step | Status |
|------|--------|
| Connect `www.bolourlaw.com` to GitHub Pages (DNS + `CNAME` file) | **Not started** |
| Enable HTTPS on GitHub Pages | **After DNS** |
| Remove `noindex` from all pages so Google can index the site | **At launch only** |
| Submit sitemap in **Google Search Console** | **After launch** |
| Request indexing for homepage + top service pages | **After launch** |
| Optional: **Bing Webmaster Tools**, **GA4** analytics | **After launch** |

**Important:** Do not connect the custom domain until you have reviewed the site on the preview URL and approved the copy.

---

### B. Your firm — accounts, listings, and assets

| Item | Why it matters |
|------|----------------|
| **Formspree** setup | Contact form emails |
| **Google Business Profile** — confirm NAP matches the site exactly | Map pack / “near me” rankings |
| **Google Business Profile URL** | Replace placeholder “view reviews” link |
| **Direct Google review link** | For contact page + review generation |
| **Branded social share image** (`og-default.jpg`, 1200×630) | Professional appearance when the site is shared |
| **Avvo / State Bar profile URLs** (if applicable) | Trust signals in structured data |
| **Official Super Lawyers Rising Star badge** | Replace generic image; follow their usage rules |
| **Bar association badges** | Current homepage images may be from another firm’s filenames — confirm memberships and supply licensed assets |
| **Office hours** | Confirm Mon–Fri 9–6 or provide correct hours |

---

### C. Attorney review & compliance (required before indexing)

| Item | Notes |
|------|-------|
| **Review all new page copy** | Divorce, custody, high-asset, FAQ, location pages, etc. |
| **Reconcile experience statement** | Site mentions both “since 2017” and “over 10 years” — pick one accurate figure for everywhere |
| **Confirm permission** for three on-site Google review quotes | Keep quotes; do not add schema markup for them |
| **Confirm office coordinates** | Used in structured data for maps |

We use **“confidential consultation”** — not “free consultation” — unless you confirm consultations are free.

---

### D. Content & growth (post-launch, ongoing)

| Item | Status |
|------|--------|
| **12 blog articles** | Outlines only — full drafts after your approval |
| **Citation building** | Avvo, Justia, FindLaw, Yelp, Apple Maps — NAP must match exactly |
| **Review generation** | Steady growth beyond current Google reviews |
| **Google Business Profile** | Categories, services, photos, posts |
| **Rich Results Test** | Verify structured data after launch |

---

## How this maps to your target keywords

| Priority keyword theme | Primary page |
|------------------------|--------------|
| Family law attorney Beverly Hills | Homepage |
| Divorce attorney Beverly Hills | `/practice-areas/divorce/` |
| High-asset divorce California / LA | `/practice-areas/high-asset-divorce/` |
| Child custody lawyer Los Angeles | `/practice-areas/child-custody/` |
| Domestic violence restraining order attorney | `/practice-areas/restraining-orders/` |
| Prenuptial / postnuptial agreement attorney | `/practice-areas/prenuptial-agreements/`, `/practice-areas/postnuptial-agreements/` |
| Family law mediation Beverly Hills / LA | `/practice-areas/mediation/` |
| Divorce consulting attorney | `/practice-areas/consulting-attorney/` |
| How to file for divorce in California | Blog outline (pending draft) |
| “Best family law attorney” type queries | Blog outline — informational, compliant approach |

**Branded searches** (Bolour Law, Rebecca Bolour) are supported through consistent naming, attorney bio pages, and structured data.

---

## Recommended launch sequence

```
1. Review preview site + approve copy          ← You
2. Set up Formspree + test form                ← You (in progress)
3. Supply GBP URL, review link, badges, og image ← You
4. Attorney sign-off on all new content        ← You
5. Connect www.bolourlaw.com + HTTPS           ← Technical
6. Remove noindex + submit sitemap             ← Technical
7. Google Search Console + GBP alignment       ← You + technical
8. Publish blog posts over time                ← Ongoing
```

---

## Where to find technical detail in the project

| File | Audience |
|------|----------|
| **This document** | Client / stakeholder summary |
| `SEO-TODO.md` | Checklist for remaining human tasks |
| `SEO-AUDIT.md` | Before/after technical audit |
| `SEO-CHANGELOG.md` | Developer log of what changed |

---

## Summary

The new Bolour Law website is **structurally and technically prepared for SEO** on `www.bolourlaw.com`: dedicated service and location pages, proper titles and descriptions, sitemap, structured data, local NAP consistency, and phone-first conversion paths.

The site is **deliberately hidden from Google** on the dev URL until launch. Remaining work is mostly **your inputs** (Formspree, Google Business Profile, asset approvals, attorney review) plus a **short technical cutover** when you are ready to point the domain.

Once live and indexed, rankings build over weeks and months — especially with ongoing blog content, reviews, and citation consistency. The foundation is in place to support that growth.

---

*Questions or changes to positioning/copy should go through attorney review before the noindex flag is removed.*
