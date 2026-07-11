#!/usr/bin/env python3
"""Fix asset paths in practice-areas/index.html hub."""

import re

path = "practice-areas/index.html"
with open(path, encoding="utf-8") as f:
    content = f.read()

# Prefix relative assets and root pages
replacements = [
    ('href="index.html"', 'href="../index.html"'),
    ('href="about.html"', 'href="../about.html"'),
    ('href="team.html"', 'href="../team.html"'),
    ('href="contact.html"', 'href="../contact.html"'),
    ('href="privacy.html"', 'href="../privacy.html"'),
    ('href="terms.html"', 'href="../terms.html"'),
    ('href="faq/"', 'href="../faq/"'),
    ('href="locations/"', 'href="../locations/"'),
    ('href="practice-areas.html"', 'href="./"'),
    ('href="practice-areas/"', 'href="./"'),
    ('src="Black Logo.png"', 'src="../Black Logo.png"'),
    ('src="logo-mark-white.png"', 'src="../logo-mark-white.png"'),
    ('href="logo-mark.png"', 'href="../logo-mark.png"'),
    ('href="styles.css"', 'href="../styles.css"'),
    ('src="main.js"', 'src="../main.js"'),
    ('href="practice-areas.html#divorce"', 'href="divorce/"'),
    ('href="practice-areas.html#support"', 'href="child-support/"'),
    ('href="practice-areas.html#property"', 'href="property-division/"'),
    ('href="practice-areas.html#custody"', 'href="child-custody/"'),
    ('href="practice-areas.html#modifications"', 'href="modifications/"'),
    ('href="practice-areas.html#partnerships"', 'href="domestic-partnerships/"'),
    ('href="practice-areas.html#parentage"', 'href="parentage/"'),
    ('href="practice-areas.html#dvro"', 'href="restraining-orders/"'),
    ('href="practice-areas.html#prenup"', 'href="prenuptial-agreements/"'),
    ('href="practice-areas/divorce/"', 'href="divorce/"'),
    ('href="practice-areas/high-asset-divorce/"', 'href="high-asset-divorce/"'),
    ('href="practice-areas/child-custody/"', 'href="child-custody/"'),
    ('href="practice-areas/restraining-orders/"', 'href="restraining-orders/"'),
    ('href="practice-areas/mediation/"', 'href="mediation/"'),
]

for old, new in replacements:
    content = content.replace(old, new)

# SEO head
head_old = """<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Practice Areas — Bolour Law, P.C. | Beverly Hills Family Law</title>
<meta name="description" content="Bolour Law, P.C. provides full-service family law representation: divorce, support, property division, custody, modifications, domestic partnerships, parentage, and restraining orders.">
<link rel="icon" type="image/png" href="../logo-mark.png">
<link rel="stylesheet" href="../styles.css">
</head>"""

head_new = """<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Family Law Practice Areas | Bolour Law, P.C.</title>
<meta name="description" content="Beverly Hills family law practice areas: divorce, high-asset cases, custody, support, restraining orders, prenups, and mediation. Call (310) 853-8558.">
<link rel="canonical" href="https://www.bolourlaw.com/practice-areas/">
<meta name="robots" content="noindex, nofollow">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Bolour Law, P.C.">
<meta property="og:title" content="Family Law Practice Areas | Bolour Law, P.C.">
<meta property="og:description" content="Full-service Beverly Hills family law representation across Southern California.">
<meta property="og:url" content="https://www.bolourlaw.com/practice-areas/">
<meta property="og:image" content="https://www.bolourlaw.com/images/og-default.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="../logo-mark.png">
<link rel="stylesheet" href="../styles.css">
</head>"""

content = content.replace(head_old, head_new)

# Add hub grid after hero paragraph
hub_grid = """
    <div class="pa-hub-grid reveal reveal-d3">
      <a href="high-asset-divorce/">High-Asset Divorce</a>
      <a href="divorce/">Divorce</a>
      <a href="child-custody/">Child Custody</a>
      <a href="restraining-orders/">Restraining Orders</a>
      <a href="prenuptial-agreements/">Prenuptial Agreements</a>
      <a href="mediation/">Mediation</a>
      <a href="consulting-attorney/">Consulting Attorney</a>
      <a href="legal-separation/">Legal Separation</a>
    </div>"""

if "pa-hub-grid" not in content:
    content = content.replace(
        '<p class="reveal reveal-d2">At Bolour Law, P.C. we represent clients in all family law matters, drawing on extensive experience with complex financial and legal issues to resolve cases efficiently.</p>\n  </div>\n</section>',
        '<p class="reveal reveal-d2">At Bolour Law, P.C. we represent clients in all family law matters, drawing on extensive experience with complex financial and legal issues to resolve cases efficiently.</p>' + hub_grid + '\n  </div>\n</section>'
    )

# Add learn more links to sections
learn_more = {
    'id="divorce"': ('divorce/', 'Learn more about divorce'),
    'id="custody"': ('child-custody/', 'Learn more about child custody'),
    'id="dvro"': ('restraining-orders/', 'Learn more about restraining orders'),
    'id="prenup"': ('prenuptial-agreements/', 'Learn more about prenuptial agreements'),
}

with open(path, "w", encoding="utf-8") as f:
    f.write(content)
print("Updated", path)
