#!/usr/bin/env python3
"""Generate FAQ, location, and blog index pages."""

import os
import json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://www.bolourlaw.com"

FAQ = [
    ("How do I file for divorce in California?", "Filing begins with submitting a petition for dissolution in the appropriate superior court, serving your spouse, and exchanging preliminary financial disclosures. A Beverly Hills divorce attorney can help you choose the correct court and build a strategy from the first filing.", "practice-areas/divorce/"),
    ("How is child support calculated in California?", "California uses a statewide guideline formula based on each parent's net disposable income and parenting time. Add-ons such as childcare and health insurance may apply.", "practice-areas/child-support/"),
    ("What is a domestic violence restraining order?", "A DVRO is a court order that can require an abuser to stay away from you, your home, your children, and your workplace. Emergency orders may be available on short notice.", "practice-areas/restraining-orders/"),
    ("What should a California prenuptial agreement include?", "A prenup should include full financial disclosure, voluntary execution with adequate time to review, independent counsel for each party, and clear terms on property and support within legal limits.", "practice-areas/prenuptial-agreements/"),
    ("What is the difference between mediation and litigation?", "Mediation is a private, voluntary process with a neutral facilitator. Litigation is a court-driven process with formal hearings and a judge's decision if parties cannot agree.", "practice-areas/mediation/"),
    ("What does a divorce consulting attorney do?", "A consulting attorney provides legal advice, document review, and strategy without serving as lead trial counsel — often during mediation or limited-scope engagements.", "practice-areas/consulting-attorney/"),
    ("How is property divided in a California divorce?", "California generally divides community property equally. Separate property remains with the owning spouse, though tracing commingled assets can be complex.", "practice-areas/property-division/"),
    ("Can custody orders be modified?", "Yes. Either parent may seek modification upon a showing of changed circumstances affecting the child's best interests.", "practice-areas/modifications/"),
    ("What is legal separation?", "Legal separation resolves support, property, and custody without ending the marriage. Some clients later convert to divorce.", "practice-areas/legal-separation/"),
    ("Does Bolour Law handle high-asset divorce?", "Yes. We represent clients with complex business interests, real estate, investments, and privacy concerns throughout Southern California.", "practice-areas/high-asset-divorce/"),
    ("Where is Bolour Law located?", "Our office is at 9701 Wilshire Blvd., Suite 1000, Beverly Hills, CA 90212. We serve clients throughout Southern California.", "contact.html"),
    ("How do I request a confidential consultation?", "Call (310) 853-8558 or submit the contact form on our website. We respond promptly and treat every inquiry with discretion.", "contact.html"),
]

LOCATIONS = [
    ("los-angeles", "Los Angeles", "Los Angeles County family law matters are typically filed in the appropriate Los Angeles Superior Court branch depending on residence. Bolour Law, P.C. represents Los Angeles clients from our Beverly Hills office with in-person meetings, virtual consultations, and court appearances as needed.", "Los Angeles Superior Court — family law filings depend on the parties' residence within LA County. <!-- TODO: Verify courthouse assignment for client's address -->"),
    ("santa-monica", "Santa Monica", "Santa Monica clients facing divorce or custody matters often work with our Beverly Hills team for a discreet, partner-level experience without sacrificing accessibility to Westside courts.", "West Los Angeles area family law courts serve many Santa Monica residents."),
    ("culver-city", "Culver City", "We advise Culver City professionals and families on divorce, custody, and support from our Wilshire Boulevard office, emphasizing efficient resolution and privacy.", "Culver City matters are generally heard in Los Angeles County family law courts."),
    ("west-hollywood", "West Hollywood", "West Hollywood clients benefit from our nearby Beverly Hills location for confidential consultations on dissolution, restraining orders, and prenuptial planning.", "Proximity to Beverly Hills allows convenient in-office meetings."),
    ("encino", "Encino", "Encino and San Fernando Valley clients rely on Bolour Law, P.C. for custody disputes, high-asset dissolution, and post-judgment modifications with courtroom-ready advocacy.", "San Fernando Valley family law matters are typically filed in Valley courthouses. <!-- TODO: Verify courthouse -->"),
    ("woodland-hills", "Woodland Hills", "From Woodland Hills to Beverly Hills, we provide full-service family law representation with virtual and in-person access.", "Woodland Hills residents generally file in LA County's Valley courthouses."),
    ("van-nuys", "Van Nuys", "Van Nuys clients receive the same boutique attention as our Beverly Hills base — clear strategy, responsive communication, and discretion.", "Van Nuys is served by San Fernando Valley family law court branches."),
    ("chatsworth", "Chatsworth", "We represent Chatsworth clients in divorce, parentage, support, and restraining order matters across the Valley and greater Los Angeles.", "Chatsworth family law filings are handled in LA County superior courts."),
    ("orange-county", "Orange County", "Orange County clients with matters in Los Angeles courts or seeking Beverly Hills counsel for high-asset or high-profile cases work with us through structured virtual and in-person engagement.", "Some Orange County residents may file in OC courts; others have LA County ties."),
    ("ventura-county", "Ventura County", "Ventura County clients consult Bolour Law, P.C. for Southern California family law strategy, particularly when matters connect to Los Angeles venues or require specialized financial analysis.", "Venue depends on residence and where the case is filed."),
]

BLOG_POSTS = [
    ("how-to-file-for-divorce-california", "How to File for Divorce in California: A Step-by-Step Guide", "Filing for divorce in California starts with understanding residency, choosing the right court, and preparing your petition and disclosures."),
    ("child-support-calculated-california", "How Is Child Support Calculated in California?", "California's guideline formula turns income, deductions, and parenting time into a support figure — but the details matter."),
    ("spousal-support-california", "Spousal Support in California: How Much and For How Long?", "Temporary and long-term spousal support depend on income, marriage length, and statutory factors."),
    ("prenuptial-agreement-california", "What Should a California Prenuptial Agreement Include?", "Disclosure, timing, and independent counsel are the foundation of an enforceable prenup."),
    ("prenup-vs-postnup", "Prenup vs. Postnup: Which One Do You Need?", "Both agreements clarify financial expectations — but timing and enforceability differ."),
    ("dvro-los-angeles-county", "How to Get a Domestic Violence Restraining Order in Los Angeles County", "Safety-first steps for obtaining emergency and long-term protective orders."),
    ("emergency-custody-orders", "Emergency Custody Orders in California: What Qualifies?", "When a child's safety requires immediate court intervention."),
    ("high-asset-divorce-california", "High-Asset Divorce in California: Protecting Businesses, Real Estate, and Investments", "Complex estates demand early financial analysis and privacy planning."),
    ("community-vs-separate-property", "Community Property vs. Separate Property in California", "Characterization rules affect every high-stakes dissolution."),
    ("mediation-vs-litigation", "Divorce Mediation vs. Litigation: Cost, Timeline, and Privacy", "Comparing two paths to resolution for discretion-minded clients."),
    ("divorce-consulting-attorney", "What Does a Divorce Consulting Attorney Do — and When Do You Need One?", "Strategic counsel without full litigation representation."),
    ("choose-family-law-attorney-los-angeles", "How to Choose a Family Law Attorney in Los Angeles", "Practical criteria for evaluating experience, fit, and discretion — without relying on unsupported rankings."),
]


def shell(depth, title, description, canonical, body, extra_schema=""):
    prefix = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="noindex, nofollow">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Bolour Law, P.C.">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE}/images/og-default.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{prefix}logo-mark.png">
<link rel="stylesheet" href="{prefix}styles.css">
{extra_schema}
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header" id="header">
  <div class="wrap nav-inner">
    <a class="brand" href="{prefix}index.html" aria-label="Bolour Law home">
      <span class="brand-mark"><img src="{prefix}Black Logo.png" alt="Bolour Law, P.C. monogram"></span>
      <span class="brand-text">
        <span class="brand-name">Bolour Law, P.C.</span>
        <span class="brand-sub">Family Law · Beverly Hills</span>
      </span>
    </a>
    <nav class="nav-links">
      <a href="{prefix}practice-areas/">Practice Areas</a>
      <a href="{prefix}about.html">About</a>
      <a href="{prefix}team.html">Our Team</a>
      <a href="{prefix}contact.html">Contact</a>
    </nav>
    <a href="tel:+13108538558" class="btn btn-pine nav-phone">(310) 853-8558</a>
    <a href="{prefix}contact.html" class="btn btn-pine nav-cta">Schedule a Consultation</a>
    <button class="nav-toggle" aria-label="Open menu"><span></span><span></span><span></span></button>
  </div>
</header>
<div class="mobile-menu">
  <a href="{prefix}index.html">Home</a>
  <a href="{prefix}practice-areas/">Practice Areas</a>
  <a href="{prefix}about.html">About</a>
  <a href="{prefix}team.html">Our Team</a>
  <a href="{prefix}contact.html">Contact</a>
  <a href="tel:+13108538558" class="btn btn-brass mm-cta">Call (310) 853-8558</a>
  <a href="{prefix}contact.html" class="btn btn-brass mm-cta">Schedule a Consultation</a>
</div>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-top">
      <div class="footer-brand">
        <div class="footer-logo-wrap">
          <img class="footer-logo" src="{prefix}logo-mark-white.png" alt="Bolour Law, P.C. monogram" width="56" height="56" loading="lazy">
        </div>
        <p class="footer-nap"><strong>Bolour Law, P.C.</strong><br>9701 Wilshire Blvd., Suite 1000<br>Beverly Hills, CA 90212<br><a href="tel:+13108538558">(310) 853-8558</a></p>
      </div>
      <div class="footer-col">
        <h4>Explore</h4>
        <a href="{prefix}practice-areas/">Practice Areas</a>
        <a href="{prefix}faq/">FAQ</a>
        <a href="{prefix}contact.html">Contact</a>
      </div>
      <div class="footer-col">
        <h4>Practice</h4>
        <a href="{prefix}practice-areas/divorce/">Divorce</a>
        <a href="{prefix}practice-areas/child-custody/">Child Custody</a>
        <a href="{prefix}practice-areas/mediation/">Mediation</a>
      </div>
      <div class="footer-col">
        <h4>Service Area</h4>
        <a href="{prefix}locations/">All Locations</a>
        <a href="{prefix}locations/los-angeles/">Los Angeles</a>
      </div>
    </div>
    <div class="footer-bottom">
      <p>© 2026 Bolour Law, P.C. All rights reserved.</p>
      <div class="footer-legal">
        <a href="{prefix}privacy.html">Privacy Policy</a>
        <a href="{prefix}terms.html">Terms and Conditions</a>
      </div>
    </div>
    <p class="disclaimer">The information on this website is for general informational purposes only and does not constitute legal advice. No attorney-client relationship is formed by contacting Bolour Law, P.C. This website complies with California attorney advertising rules.</p>
  </div>
</footer>
<a href="tel:+13108538558" class="call-bar" aria-label="Call Bolour Law">Call Now · (310) 853-8558</a>
<script src="{prefix}main.js" defer></script>
</body>
</html>"""


def faq_schema():
    entities = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a, _ in FAQ]
    return f'<script type="application/ld+json">\n{json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": entities}, indent=2)}\n</script>'


def gen_faq():
    items = ""
    for q, a, link in FAQ:
        items += f'      <div class="faq-item"><h3>{q}</h3><p>{a} <a href="../{link}" class="tlink">Learn more →</a></p></div>\n'
    body = f"""
<section class="page-hero">
  <div class="wrap">
    <div class="breadcrumb reveal"><a href="../index.html">Home</a> <span>/</span> <span>FAQ</span></div>
    <span class="eyebrow reveal">Questions & Answers</span>
    <h1 class="reveal reveal-d1">Family Law FAQ</h1>
    <p class="reveal reveal-d2">Clear answers to common questions about divorce, custody, support, and family law in Beverly Hills and Southern California.</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="faq-list reveal">
{items}
    </div>
    <p class="reviewed-by reveal" style="margin-top:2rem"><em>Reviewed by Rebecca Bolour, Esq.</em></p>
  </div>
</section>
<section class="cta-band">
  <div class="wrap reveal">
    <h2>Still have <em>questions?</em></h2>
    <p>Call for a confidential consultation about your situation.</p>
    <div class="cta-actions">
      <a href="tel:+13108538558" class="btn btn-brass">Call (310) 853-8558</a>
      <a href="../contact.html" class="btn btn-ghost-cream">Contact Us</a>
    </div>
  </div>
</section>"""
    path = os.path.join(ROOT, "faq", "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(shell(1, "Family Law FAQ | Bolour Law, P.C.", "Answers to common Beverly Hills and Los Angeles family law questions. Divorce, custody, support, DVROs, and prenups. Call (310) 853-8558.", f"{BASE}/faq/", body, faq_schema()))


def gen_locations_hub():
    links = "".join(f'      <a href="{slug}/">{name} Family Law</a>\n' for slug, name, _, _ in LOCATIONS)
    body = f"""
<section class="page-hero">
  <div class="wrap">
    <div class="breadcrumb reveal"><a href="../index.html">Home</a> <span>/</span> <span>Locations</span></div>
    <span class="eyebrow reveal">Service Area</span>
    <h1 class="reveal reveal-d1">Southern California Family Law Service Areas</h1>
    <p class="reveal reveal-d2">Bolour Law, P.C. is based in Beverly Hills and represents clients throughout Los Angeles, Orange County, Ventura County, and surrounding communities.</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="pa-hub-grid reveal">
{links}
    </div>
  </div>
</section>"""
    path = os.path.join(ROOT, "locations", "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(shell(1, "Service Areas | Bolour Law, P.C.", "Beverly Hills family law firm serving Los Angeles, Santa Monica, West Hollywood, Encino, Orange County, and Ventura County. Call (310) 853-8558.", f"{BASE}/locations/", body))


def gen_location(slug, name, intro, court_note):
    body = f"""
<section class="page-hero">
  <div class="wrap">
    <div class="breadcrumb reveal"><a href="../../index.html">Home</a> <span>/</span> <a href="../">Locations</a> <span>/</span> <span>{name}</span></div>
    <span class="eyebrow reveal">{name}, California</span>
    <h1 class="reveal reveal-d1">{name} Family Law &amp; Divorce Attorney</h1>
    <p class="reveal reveal-d2">{intro}</p>
  </div>
</section>
<section class="section prose-section">
  <div class="wrap prose reveal">
    <h2>How we serve {name} clients</h2>
    <p>Consultations are available in our Beverly Hills office at 9701 Wilshire Blvd., Suite 1000, by phone, and via secure video. We appear in court as your matter requires.</p>
    <h2>Courts &amp; venue</h2>
    <p>{court_note}</p>
    <h2>Priority services for {name} clients</h2>
    <p>We regularly assist {name} clients with <a href="../../practice-areas/divorce/">divorce</a>, <a href="../../practice-areas/high-asset-divorce/">high-asset dissolution</a>, <a href="../../practice-areas/child-custody/">child custody</a>, <a href="../../practice-areas/restraining-orders/">restraining orders</a>, and <a href="../../practice-areas/prenuptial-agreements/">prenuptial agreements</a>.</p>
    <p class="reviewed-by"><em>Reviewed by Rebecca Bolour, Esq.</em></p>
  </div>
</section>
<section class="cta-band">
  <div class="wrap reveal">
    <h2>Discuss your {name} family law matter</h2>
    <div class="cta-actions">
      <a href="tel:+13108538558" class="btn btn-brass">Call (310) 853-8558</a>
      <a href="../../contact.html" class="btn btn-ghost-cream">Request a Consultation</a>
    </div>
  </div>
</section>"""
    path = os.path.join(ROOT, "locations", slug, "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    title = f"{name} Family Law & Divorce Attorney | Bolour Law, P.C."
    desc = f"{name} family law and divorce attorney. Beverly Hills-based Bolour Law, P.C. serves {name} and Southern California. Call (310) 853-8558."
    with open(path, "w", encoding="utf-8") as f:
        f.write(shell(2, title, desc, f"{BASE}/locations/{slug}/", body))


def gen_blog():
    items = ""
    for slug, title, intro in BLOG_POSTS:
        items += f'      <li><strong>{title}</strong>{intro} <em>(Draft outline — pending attorney approval)</em></li>\n'
    body = f"""
<section class="page-hero">
  <div class="wrap">
    <div class="breadcrumb reveal"><a href="../index.html">Home</a> <span>/</span> <span>Blog</span></div>
    <span class="eyebrow reveal">Insights</span>
    <h1 class="reveal reveal-d1">Family Law Insights</h1>
    <p class="reveal reveal-d2">Educational articles on California divorce, custody, support, and family law — written for discretion-minded readers.</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <ol class="blog-outline reveal">
{items}
    </ol>
    <p class="reviewed-by" style="margin-top:2rem"><em>Full articles will be published after attorney review.</em></p>
  </div>
</section>"""
    path = os.path.join(ROOT, "blog", "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(shell(1, "Family Law Blog | Bolour Law, P.C.", "California family law articles on divorce, custody, support, prenups, and mediation from Bolour Law, P.C. Call (310) 853-8558.", f"{BASE}/blog/", body))


def main():
    gen_faq()
    gen_locations_hub()
    for loc in LOCATIONS:
        gen_location(*loc)
    gen_blog()
    print("Generated FAQ, locations, and blog pages")


if __name__ == "__main__":
    main()
