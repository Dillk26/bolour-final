#!/usr/bin/env python3
"""Apply shared SEO blocks to root-level HTML pages."""

import re
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PAGES = {
    "index.html": {
        "title": "Beverly Hills Divorce & Family Law Attorney | Bolour Law, P.C.",
        "description": "Boutique Beverly Hills family law firm handling divorce, custody, support, restraining orders & prenups across Southern California. Call (310) 853-8558.",
        "canonical": "https://www.bolourlaw.com/",
        "og_title": "Beverly Hills Divorce & Family Law Attorney | Bolour Law, P.C.",
    },
    "about.html": {
        "title": "Rebecca Bolour, Esq. | Beverly Hills Family Law Attorney",
        "description": "Meet Rebecca Bolour, Esq., founding attorney of Bolour Law, P.C. — exclusively family law in Beverly Hills. Call (310) 853-8558.",
        "canonical": "https://www.bolourlaw.com/about.html",
        "og_title": "Rebecca Bolour, Esq. | Beverly Hills Family Law Attorney",
    },
    "team.html": {
        "title": "Our Team | Bolour Law, P.C. — Beverly Hills",
        "description": "Meet the Bolour Law, P.C. team led by Rebecca Bolour, Esq., Super Lawyers Rising Star. Beverly Hills family law. Call (310) 853-8558.",
        "canonical": "https://www.bolourlaw.com/team.html",
        "og_title": "Our Team | Bolour Law, P.C.",
    },
    "contact.html": {
        "title": "Contact Bolour Law, P.C. | Beverly Hills Family Law Firm",
        "description": "Contact Bolour Law, P.C. in Beverly Hills. Call (310) 853-8558, email rebecca@bolourlaw.com, or request a confidential consultation.",
        "canonical": "https://www.bolourlaw.com/contact.html",
        "og_title": "Contact Bolour Law, P.C.",
    },
    "privacy.html": {
        "title": "Privacy Policy | Bolour Law, P.C.",
        "description": "Privacy Policy for Bolour Law, P.C. Learn how we collect and protect your information. Call (310) 853-8558 with questions.",
        "canonical": "https://www.bolourlaw.com/privacy.html",
        "og_title": "Privacy Policy | Bolour Law, P.C.",
    },
    "terms.html": {
        "title": "Terms and Conditions | Bolour Law, P.C.",
        "description": "Terms and Conditions for the Bolour Law, P.C. website. General information only — not legal advice. Call (310) 853-8558.",
        "canonical": "https://www.bolourlaw.com/terms.html",
        "og_title": "Terms and Conditions | Bolour Law, P.C.",
    },
}

SCHEMA = """
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": ["LegalService", "Attorney"],
      "@id": "https://www.bolourlaw.com/#firm",
      "name": "Bolour Law, P.C.",
      "description": "Boutique family law firm in Beverly Hills representing clients throughout Southern California in divorce, custody, support, restraining orders, and prenuptial and postnuptial agreements.",
      "url": "https://www.bolourlaw.com/",
      "logo": "https://www.bolourlaw.com/logo-mark.png",
      "image": "https://www.bolourlaw.com/images/og-default.jpg",
      "telephone": "+13108538558",
      "email": "rebecca@bolourlaw.com",
      "priceRange": "$$$",
      "foundingDate": "2024",
      "address": {
        "@type": "PostalAddress",
        "streetAddress": "9701 Wilshire Blvd., Suite 1000",
        "addressLocality": "Beverly Hills",
        "addressRegion": "CA",
        "postalCode": "90212",
        "addressCountry": "US"
      },
      "geo": { "@type": "GeoCoordinates", "latitude": 34.0669, "longitude": -118.4015 },
      "openingHoursSpecification": {
        "@type": "OpeningHoursSpecification",
        "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"],
        "opens": "09:00",
        "closes": "18:00"
      },
      "areaServed": [
        { "@type": "City", "name": "Beverly Hills" },
        { "@type": "City", "name": "Los Angeles" },
        { "@type": "City", "name": "Santa Monica" },
        { "@type": "AdministrativeArea", "name": "Orange County" },
        { "@type": "AdministrativeArea", "name": "Ventura County" }
      ],
      "founder": { "@id": "https://www.bolourlaw.com/#rebecca-bolour" },
      "knowsAbout": ["Divorce", "High-Asset Divorce", "Child Custody", "Child Support", "Spousal Support", "Domestic Violence Restraining Orders", "Prenuptial Agreements", "Postnuptial Agreements", "Family Law Mediation"],
      "sameAs": ["https://www.linkedin.com/in/rebecca-bolour-esq-b689b748"]
    },
    {
      "@type": "Person",
      "@id": "https://www.bolourlaw.com/#rebecca-bolour",
      "name": "Rebecca Bolour",
      "honorificSuffix": "Esq.",
      "jobTitle": "Founding Attorney",
      "worksFor": { "@id": "https://www.bolourlaw.com/#firm" },
      "url": "https://www.bolourlaw.com/about.html",
      "award": "Super Lawyers Rising Star, 2023–present",
      "memberOf": { "@type": "Organization", "name": "State Bar of California" },
      "sameAs": ["https://www.linkedin.com/in/rebecca-bolour-esq-b689b748"],
      "knowsAbout": ["Family Law", "Divorce", "Child Custody", "Mediation"]
    },
    {
      "@type": "WebSite",
      "@id": "https://www.bolourlaw.com/#website",
      "url": "https://www.bolourlaw.com/",
      "name": "Bolour Law, P.C.",
      "publisher": { "@id": "https://www.bolourlaw.com/#firm" }
    }
  ]
}
</script>"""

FOOTER_NEW = """<footer class="site-footer">
  <div class="wrap">
    <div class="footer-top">
      <div class="footer-brand">
        <div class="footer-logo-wrap">
          <img class="footer-logo" src="logo-mark-white.png" alt="Bolour Law, P.C. monogram" width="56" height="56" loading="lazy">
        </div>
        <p class="footer-nap"><strong>Bolour Law, P.C.</strong><br>9701 Wilshire Blvd., Suite 1000<br>Beverly Hills, CA 90212<br><a href="tel:+13108538558">(310) 853-8558</a></p>
      </div>
      <div class="footer-col">
        <h4>Explore</h4>
        <a href="practice-areas/">Practice Areas</a>
        <a href="about.html">About</a>
        <a href="team.html">Our Team</a>
        <a href="contact.html">Contact</a>
        <a href="faq/">FAQ</a>
      </div>
      <div class="footer-col">
        <h4>Practice</h4>
        <a href="practice-areas/divorce/">Divorce</a>
        <a href="practice-areas/high-asset-divorce/">High-Asset Divorce</a>
        <a href="practice-areas/child-custody/">Child Custody</a>
        <a href="practice-areas/restraining-orders/">Restraining Orders</a>
        <a href="practice-areas/mediation/">Mediation</a>
      </div>
      <div class="footer-col">
        <h4>Service Area</h4>
        <a href="locations/">All Locations</a>
        <a href="locations/los-angeles/">Los Angeles</a>
        <a href="locations/santa-monica/">Santa Monica</a>
        <a href="locations/west-hollywood/">West Hollywood</a>
      </div>
    </div>
    <div class="footer-bottom">
      <p>© 2026 Bolour Law, P.C. All rights reserved.</p>
      <div class="footer-legal">
        <a href="privacy.html">Privacy Policy</a>
        <a href="terms.html">Terms and Conditions</a>
      </div>
    </div>
    <p class="disclaimer">The information on this website is for general informational purposes only and does not constitute legal advice. No attorney-client relationship is formed by contacting Bolour Law, P.C. or submitting a contact form. This website complies with California attorney advertising rules.</p>
  </div>
</footer>

<a href="tel:+13108538558" class="call-bar" aria-label="Call Bolour Law at 310-853-8558">Call Now · (310) 853-8558</a>
<script src="main.js" defer></script>"""


def make_head(meta):
    schema = SCHEMA if meta.get("schema", True) else ""
    return f"""<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{meta['title']}</title>
<meta name="description" content="{meta['description']}">
<link rel="canonical" href="{meta['canonical']}">
<meta name="robots" content="noindex, nofollow">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Bolour Law, P.C.">
<meta property="og:title" content="{meta['og_title']}">
<meta property="og:description" content="{meta['description']}">
<meta property="og:url" content="{meta['canonical']}">
<meta property="og:image" content="https://www.bolourlaw.com/images/og-default.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="logo-mark.png">
<link rel="stylesheet" href="styles.css">
{schema}
</head>"""


def update_header(content):
    if 'class="skip-link"' not in content:
        content = content.replace("<body>", '<body>\n<a class="skip-link" href="#main">Skip to content</a>', 1)
    # Add nav phone and wrap main if missing
    if 'nav-phone' not in content:
        content = content.replace(
            '<a href="contact.html" class="btn btn-pine nav-cta">Schedule a Consultation</a>',
            '<a href="tel:+13108538558" class="btn btn-pine nav-phone">(310) 853-8558</a>\n    <a href="contact.html" class="btn btn-pine nav-cta">Schedule a Consultation</a>'
        )
    if 'href="tel:+13108538558" class="btn btn-brass mm-cta">Call' not in content:
        content = content.replace(
            '<a href="contact.html" class="btn btn-brass mm-cta">Schedule a Consultation</a>',
            '<a href="tel:+13108538558" class="btn btn-brass mm-cta">Call (310) 853-8558</a>\n  <a href="contact.html" class="btn btn-brass mm-cta">Schedule a Consultation</a>'
        )
    return content


def update_footer(content):
    # Replace footer block
    m = re.search(r'<footer class="site-footer">.*?</footer>\s*<script src="main.js"></script>', content, re.DOTALL)
    if m:
        content = content[:m.start()] + FOOTER_NEW + content[m.end():]
    return content


def update_head(content, meta):
    m = re.search(r'<head>.*?</head>', content, re.DOTALL)
    if m:
        content = content[:m.start()] + make_head(meta) + content[m.end():]
    return content


def main():
    for filename, meta in PAGES.items():
        path = os.path.join(ROOT, filename)
        with open(path, encoding="utf-8") as f:
            content = f.read()
        content = update_head(content, meta)
        content = update_header(content)
        content = update_footer(content)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print("Updated", filename)


if __name__ == "__main__":
    main()
