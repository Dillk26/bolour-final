#!/usr/bin/env python3
"""Generate SEO practice area, location, and FAQ pages for Bolour Law."""

import os
import json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://www.bolourlaw.com"

PAGES = [
    {
        "slug": "divorce",
        "title": "Divorce Attorney in Beverly Hills, CA | Bolour Law, P.C.",
        "description": "Beverly Hills divorce attorney for contested and uncontested cases. Confidential guidance through filing, discovery, and judgment. Call (310) 853-8558.",
        "h1": "Beverly Hills Divorce Attorney",
        "eyebrow": "Dissolution of Marriage",
        "intro": "If you are considering or facing divorce in Beverly Hills or anywhere in Southern California, you need a clear strategy from the first conversation. Bolour Law, P.C. guides clients through every phase of California dissolution — from filing the petition through final judgment — with discretion and partner-level attention.",
        "sections": [
            ("How does divorce work in California?", "California is a no-fault state. Either spouse may file a petition citing irreconcilable differences. The process typically moves through initial filings, financial disclosure, negotiation or litigation, and a final judgment that resolves property, support, and custody if children are involved."),
            ("Contested vs. uncontested divorce", "When spouses agree on major terms, an uncontested path can reduce time and cost. When positions diverge — especially with complex finances or custody disputes — contested litigation or targeted negotiation may be necessary. We help you evaluate which approach fits your facts."),
            ("What to expect in the process", "Most cases include a petition and response, preliminary disclosures, discovery if needed, settlement discussions, and either a marital settlement agreement or trial. Timelines vary with court calendars and complexity."),
        ],
        "faq": [
            ("How long does a California divorce take?", "A straightforward uncontested divorce may conclude in several months. Contested cases with complex assets or custody disputes often take a year or longer depending on court availability and the scope of discovery."),
            ("Do I have to go to court?", "Many divorces resolve through negotiation or mediation without a trial. If disputes remain, court appearances may be required for hearings or trial."),
            ("What is the residency requirement?", "Generally, one spouse must have lived in California for six months and in the county where filing for three months before a petition may be filed."),
        ],
        "related": [("high-asset-divorce", "High-asset divorce"), ("child-custody", "Child custody"), ("property-division", "Property division")],
    },
    {
        "slug": "high-asset-divorce",
        "title": "High-Asset Divorce Attorney – Los Angeles & Beverly Hills | Bolour Law",
        "description": "High-asset divorce attorney in Beverly Hills and Los Angeles. Businesses, real estate, investments, and privacy-focused representation. Call (310) 853-8558.",
        "h1": "High-Asset Divorce Attorney in Los Angeles & Beverly Hills",
        "eyebrow": "Complex Financial Cases",
        "intro": "High-asset divorce in Southern California often involves business interests, executive compensation, real estate portfolios, stock options, trusts, and international holdings. Bolour Law, P.C. represents professionals, business owners, and high-net-worth individuals who need precise financial analysis and discreet advocacy.",
        "sections": [
            ("Why high-asset cases are different", "Beyond standard community-property rules, high-asset matters require tracing separate property, valuing businesses, and coordinating forensic accountants or valuation experts. Support calculations may impute income or account for complex compensation structures."),
            ("Protecting privacy", "Public filings can expose sensitive financial details. We pursue strategies — including stipulated protective orders and confidential settlement structures — to limit unnecessary disclosure when appropriate."),
            ("Business and investment holdings", "Ownership interests, partnerships, and closely held companies demand careful characterization and valuation. We work with qualified experts to present accurate financial pictures to the court or at the negotiating table."),
        ],
        "faq": [
            ("How are businesses divided in a California divorce?", "A business may be valued as community or separate property depending on when it was formed, how it was funded, and whether appreciation is community or separate. Division may involve buyouts, continued co-ownership structures, or sale."),
            ("Can we keep divorce details private?", "Court filings are generally public, but many financial disputes resolve through private negotiation or mediation. Protective orders and careful pleading can reduce exposure of sensitive information."),
            ("Do I need a forensic accountant?", "In cases with complex income, hidden assets, or commingled funds, forensic review often strengthens accurate disclosure and support analysis."),
        ],
        "related": [("property-division", "Property division"), ("spousal-support", "Spousal support"), ("divorce", "Divorce")],
    },
    {
        "slug": "child-custody",
        "title": "Child Custody Lawyer in Los Angeles | Bolour Law, P.C.",
        "description": "Los Angeles child custody lawyer focused on parenting plans, relocation, and children's best interests. Discreet Beverly Hills representation. Call (310) 853-8558.",
        "h1": "Child Custody Lawyer in Los Angeles",
        "eyebrow": "Parenting Plans & Custody",
        "intro": "Child custody disputes require calm, fact-driven advocacy centered on your children's stability and safety. Bolour Law, P.C. represents parents across Los Angeles and Southern California in legal custody, physical custody, parenting schedules, and move-away requests.",
        "sections": [
            ("California's best-interests standard", "Courts evaluate custody based on the child's health, safety, welfare, and the nature of each parent's relationship with the child. There is no presumption that either parent is automatically favored."),
            ("Parenting plans that last", "Detailed parenting plans address legal decision-making, physical schedules, holidays, communication, and dispute resolution. Clear terms reduce future conflict."),
            ("Relocation and move-away cases", "When a parent seeks to relocate with a child, the court weighs the reason for the move, the child's ties to each community, and how parenting time can be preserved."),
        ],
        "faq": [
            ("What is the difference between legal and physical custody?", "Legal custody refers to major decisions about education, health care, and welfare. Physical custody refers to where the child lives and the parenting schedule."),
            ("Can custody orders be modified?", "Yes. A parent may seek modification upon a showing of changed circumstances affecting the child's welfare."),
            ("How does a court view relocation requests?", "Move-away cases are fact-intensive. The court considers the child's best interests, the distance, and whether a workable schedule can be maintained."),
        ],
        "related": [("child-support", "Child support"), ("restraining-orders", "Restraining orders"), ("divorce", "Divorce")],
    },
    {
        "slug": "child-support",
        "title": "Child Support Attorney – Beverly Hills & Los Angeles | Bolour Law, P.C.",
        "description": "California child support attorney in Beverly Hills. Guideline calculations, income analysis, and enforcement. Call (310) 853-8558 for a confidential consultation.",
        "h1": "Child Support Attorney in Beverly Hills & Los Angeles",
        "eyebrow": "Guideline & Enforcement",
        "intro": "Child support in California follows statewide guideline formulas, but the inputs — income, deductions, parenting time, and add-ons — require careful analysis. Bolour Law, P.C. helps clients establish, modify, and enforce support orders grounded in accurate financial disclosure.",
        "sections": [
            ("How guideline support works", "California uses a formula based on each parent's net disposable income and the amount of time the child spends with each parent. Courts may depart from guideline amounts only in limited circumstances."),
            ("Add-ons and special expenses", "Childcare, uninsured health costs, and educational needs may be allocated separately. High-income cases may involve different analytical approaches."),
            ("Enforcement", "When support is not paid, wage garnishment, contempt proceedings, and other remedies may be available."),
        ],
        "faq": [
            ("How is child support calculated in California?", "The guideline formula considers both parents' net disposable income and the percentage of time the child is with each parent, along with applicable deductions."),
            ("Can support be changed later?", "Yes. Either parent may seek modification based on changed circumstances such as income shifts or changes in parenting time."),
            ("What if the other parent hides income?", "Discovery tools, vocational evaluations, and imputed income arguments may apply when income is underreported or voluntarily reduced."),
        ],
        "related": [("spousal-support", "Spousal support"), ("child-custody", "Child custody"), ("modifications", "Post-judgment modifications")],
    },
    {
        "slug": "spousal-support",
        "title": "Spousal Support Attorney – Beverly Hills, CA | Bolour Law, P.C.",
        "description": "Spousal support attorney in Beverly Hills. Temporary and long-term alimony, guideline analysis, and high-income cases. Call (310) 853-8558.",
        "h1": "Spousal Support Attorney in Beverly Hills",
        "eyebrow": "Temporary & Long-Term Support",
        "intro": "Spousal support — sometimes called alimony — may be awarded during and after divorce based on need, ability to pay, marriage length, and the standard of living during marriage. Bolour Law, P.C. advocates for fair support orders in Beverly Hills and throughout Southern California.",
        "sections": [
            ("Temporary vs. long-term support", "Temporary support during the case often follows a guideline formula. Long-term support considers additional statutory factors including marriage duration and documented need."),
            ("High-income and complex earnings", "Executive compensation, bonuses, equity, and self-employment income require detailed review. Support outcomes depend on accurate characterization of earnings."),
            ("Termination and modification", "Support may end upon remarriage, death, or further court order. Changed circumstances can justify modification."),
        ],
        "faq": [
            ("How long does spousal support last?", "Duration depends on marriage length, need, and the parties' circumstances. Short marriages may yield shorter support; long marriages may support longer terms."),
            ("Is spousal support always awarded?", "No. Awards depend on need, ability to pay, and the statutory factors courts must consider."),
            ("Can we negotiate support privately?", "Many spouses resolve support through settlement, which can provide more flexibility than a contested hearing."),
        ],
        "related": [("child-support", "Child support"), ("divorce", "Divorce"), ("high-asset-divorce", "High-asset divorce")],
    },
    {
        "slug": "property-division",
        "title": "Property Division Attorney – Beverly Hills | Bolour Law, P.C.",
        "description": "California property division attorney for real estate, businesses, and investments. Beverly Hills family law firm. Call (310) 853-8558.",
        "h1": "Property Division Attorney in Beverly Hills",
        "eyebrow": "Community & Separate Property",
        "intro": "California is a community property state. Identifying, valuing, and dividing the marital estate — including real estate, retirement accounts, and business interests — is often the most financially significant part of a divorce. Bolour Law, P.C. handles complex characterization and division with precision.",
        "sections": [
            ("Community vs. separate property", "Assets acquired during marriage are generally community property. Property owned before marriage or received by gift or inheritance may be separate, though tracing and commingling issues often arise."),
            ("Valuation challenges", "Real estate, stock portfolios, pensions, and business interests require accurate valuation dates and methodologies."),
            ("Division strategies", "Courts may order sale, offsetting awards, or structured buyouts depending on liquidity and tax considerations."),
        ],
        "faq": [
            ("What is community property in California?", "Generally, property earned or acquired during marriage belongs equally to both spouses, subject to exceptions for separate property and agreements."),
            ("How are retirement accounts divided?", "Qualified domestic relations orders (QDROs) often divide 401(k) and pension benefits without immediate tax penalties when structured correctly."),
            ("Who keeps the house?", "That depends on equity, support needs, children's stability, and whether one spouse can buy out the other's interest or the property must be sold."),
        ],
        "related": [("high-asset-divorce", "High-asset divorce"), ("divorce", "Divorce"), ("prenuptial-agreements", "Prenuptial agreements")],
    },
    {
        "slug": "restraining-orders",
        "title": "Domestic Violence Restraining Order Attorney | Bolour Law",
        "description": "Domestic violence restraining order attorney in Beverly Hills and Los Angeles. Emergency protective orders and DVRO advocacy. Call (310) 853-8558.",
        "h1": "Domestic Violence Restraining Order Attorney",
        "eyebrow": "DVRO & Emergency Orders",
        "intro": "When safety is at risk, swift legal action matters. Bolour Law, P.C. helps clients seek domestic violence restraining orders, respond to requests against them, and coordinate emergency protective measures in Beverly Hills, Los Angeles, and surrounding counties.",
        "sections": [
            ("Types of protective orders", "Emergency protective orders, temporary restraining orders, and long-term domestic violence restraining orders each serve different timelines and standards."),
            ("Who can request a DVRO?", "Protected parties may include spouses, former spouses, cohabitants, dating partners, and certain family members under California law."),
            ("What orders can a court issue?", "Courts may order stay-away provisions, residence exclusion, custody modifications, and firearm restrictions among other remedies."),
        ],
        "faq": [
            ("Who can request a domestic violence restraining order?", "Individuals with qualifying relationships — including spouses, partners, and certain family members — may petition if they have experienced abuse as defined by California law."),
            ("How quickly can a temporary order be obtained?", "Ex parte applications may yield temporary orders quickly when safety concerns are immediate, followed by a hearing for a longer-term order."),
            ("What happens at the DVRO hearing?", "Both parties may present evidence. The court decides whether to issue a restraining order for a specified period."),
        ],
        "related": [("child-custody", "Child custody"), ("divorce", "Divorce"), ("legal-separation", "Legal separation")],
    },
    {
        "slug": "prenuptial-agreements",
        "title": "Prenuptial Agreement Attorney – Beverly Hills | Bolour Law",
        "description": "Beverly Hills prenuptial agreement attorney. Protect assets, clarify expectations, and plan before marriage. Call (310) 853-8558.",
        "h1": "Prenuptial Agreement Attorney in Beverly Hills",
        "eyebrow": "Before Marriage",
        "intro": "A well-drafted prenuptial agreement can clarify how property and support will be handled if a marriage ends. Bolour Law, P.C. drafts and reviews prenups for clients across Southern California who want transparency and protection before saying yes.",
        "sections": [
            ("What a prenup can address", "Prenuptial agreements commonly define separate property, characterize earnings, and establish spousal support terms within legal limits. Child custody and child support cannot be predetermined."),
            ("Timing and fairness", "California law requires adequate time for review and independent counsel for enforceability. Rushed or coerced agreements face greater scrutiny."),
            ("High-asset and professional clients", "Executives, entrepreneurs, and individuals with family wealth often use prenups to protect businesses, inheritances, and future earnings."),
        ],
        "faq": [
            ("What should a California prenuptial agreement include?", "Clear disclosure, voluntary execution, independent counsel, and specific terms on property and support — drafted to comply with California enforceability standards."),
            ("Can a prenup be changed after marriage?", "After marriage, spouses may enter a postnuptial agreement to address many of the same subjects."),
            ("Will a prenup hold up in court?", "Enforceability depends on proper drafting, disclosure, timing, and fairness at signing. Poorly prepared agreements may be challenged."),
        ],
        "related": [("postnuptial-agreements", "Postnuptial agreements"), ("property-division", "Property division"), ("high-asset-divorce", "High-asset divorce")],
    },
    {
        "slug": "postnuptial-agreements",
        "title": "Postnuptial Agreement Attorney in Los Angeles | Bolour Law",
        "description": "Los Angeles postnuptial agreement attorney. Update terms during marriage with clarity and discretion. Call (310) 853-8558.",
        "h1": "Postnuptial Agreement Attorney in Los Angeles",
        "eyebrow": "During Marriage",
        "intro": "Couples sometimes need to clarify financial expectations after marriage — whether due to inheritance, business growth, or reconciliation after difficulty. Bolour Law, P.C. drafts postnuptial agreements for Los Angeles and Beverly Hills clients seeking structured clarity.",
        "sections": [
            ("Prenup vs. postnup", "Both agreements address property and support, but postnuptial agreements are executed during marriage and face distinct enforceability considerations."),
            ("Common use cases", "Protecting a new business, ring-fencing an inheritance, or defining support terms after reconciliation are frequent motivations."),
            ("Independent counsel", "Each spouse should have separate representation to strengthen enforceability and ensure informed consent."),
        ],
        "faq": [
            ("Is a postnuptial agreement enforceable in California?", "Courts scrutinize postnups closely. Proper disclosure, voluntary signing, and independent counsel improve enforceability."),
            ("When should we consider a postnup?", "Major financial changes, business launches, or a desire to clarify expectations during marriage are common triggers."),
            ("Can a postnup address spousal support?", "Yes, within statutory limits, though terms must be fair and comply with California law."),
        ],
        "related": [("prenuptial-agreements", "Prenuptial agreements"), ("divorce", "Divorce"), ("mediation", "Family law mediation")],
    },
    {
        "slug": "mediation",
        "title": "Family Law Mediation – Beverly Hills & Los Angeles | Bolour Law",
        "description": "Family law mediation in Beverly Hills and Los Angeles. Private divorce and custody resolution outside court. Call (310) 853-8558.",
        "h1": "Family Law Mediation in Beverly Hills & Los Angeles",
        "eyebrow": "Private Resolution",
        "intro": "Mediation offers a confidential forum to resolve divorce, custody, support, and property disputes without a public trial. Bolour Law, P.C. serves Southern California clients seeking a structured, discreet alternative to courtroom litigation.",
        "sections": [
            ("How family law mediation works", "A neutral mediator facilitates discussion between parties to reach voluntary agreements. Sessions may address some or all issues in a case."),
            ("Privacy and control", "Unlike court hearings, mediation stays private. Parties retain more control over timing and creative solutions."),
            ("When mediation fits", "Mediation works best when both parties are willing to negotiate in good faith. Safety concerns or extreme power imbalances may require a different approach."),
        ],
        "faq": [
            ("Is mediation binding?", "Agreements reached in mediation become binding when written into a signed stipulation or judgment."),
            ("Do I still need an attorney?", "Many clients consult counsel before, during, and after mediation to understand rights and review proposed terms."),
            ("How long does mediation take?", "Some matters resolve in one or two sessions; complex estates or custody disputes may require multiple meetings."),
        ],
        "related": [("consulting-attorney", "Consulting attorney"), ("divorce", "Divorce"), ("child-custody", "Child custody")],
    },
    {
        "slug": "consulting-attorney",
        "title": "Divorce Consulting & Settlement Attorney | Bolour Law, P.C.",
        "description": "Divorce consulting and settlement counsel in Beverly Hills. Strategic advice without full litigation representation. Call (310) 853-8558.",
        "h1": "Divorce Consulting & Settlement Attorney",
        "eyebrow": "Strategic Counsel",
        "intro": "Not every client needs full litigation representation. Bolour Law, P.C. provides consulting and settlement counsel for individuals who want experienced family law guidance while negotiating directly, mediating, or working with another attorney.",
        "sections": [
            ("What a consulting attorney does", "A consulting attorney explains process, reviews proposals, prepares document drafts, and advises on strategy without appearing as lead counsel in court unless arranged separately."),
            ("Settlement counsel", "We help evaluate settlement packages, identify risks, and structure agreements that align with California law and your priorities."),
            ("Who benefits", "Clients in mediation, uncontested matters, or limited-scope engagements often use consulting counsel to stay informed and protected."),
        ],
        "faq": [
            ("What does a divorce consulting attorney do?", "Provides legal advice, document review, and strategy without handling the entire case unless expanded representation is agreed."),
            ("Can you advise me during mediation?", "Yes. Many clients retain consulting counsel to prepare for sessions and review mediated terms before signing."),
            ("Is consulting less expensive than full representation?", "Often yes for discrete tasks, though total cost depends on complexity and the amount of guidance needed."),
        ],
        "related": [("mediation", "Family law mediation"), ("divorce", "Divorce"), ("prenuptial-agreements", "Prenuptial agreements")],
    },
    {
        "slug": "legal-separation",
        "title": "Legal Separation Attorney – Beverly Hills | Bolour Law, P.C.",
        "description": "Beverly Hills legal separation attorney. Divide property and establish support without dissolving marriage. Call (310) 853-8558.",
        "h1": "Legal Separation Attorney in Beverly Hills",
        "eyebrow": "Alternative to Divorce",
        "intro": "Legal separation allows spouses to live apart and resolve property, support, and custody issues without ending the marriage. Bolour Law, P.C. advises Beverly Hills and Southern California clients when separation — rather than divorce — aligns with personal, financial, or religious considerations.",
        "sections": [
            ("Separation vs. divorce", "A legal separation resolves many of the same issues as divorce but does not terminate marital status. Some clients later convert to divorce; others remain separated."),
            ("Financial and support orders", "Courts may divide property and order support in a separation proceeding similar to dissolution."),
            ("Residency considerations", "Legal separation may be available when residency requirements for divorce have not yet been met."),
        ],
        "faq": [
            ("Why choose legal separation over divorce?", "Reasons may include insurance, religious beliefs, uncertainty about finality, or residency timing."),
            ("Can legal separation be converted to divorce?", "Yes. After a judgment of legal separation, either party may later file for dissolution."),
            ("Do the same property rules apply?", "Generally, community property principles apply to assets acquired during marriage in both dissolution and separation cases."),
        ],
        "related": [("divorce", "Divorce"), ("spousal-support", "Spousal support"), ("restraining-orders", "Restraining orders")],
    },
    {
        "slug": "modifications",
        "title": "Post-Judgment Modification Attorney | Bolour Law, P.C.",
        "description": "Post-judgment modification attorney in Beverly Hills. Child support, custody, and spousal support changes. Call (310) 853-8558.",
        "h1": "Post-Judgment Modification Attorney",
        "eyebrow": "After the Judgment",
        "intro": "Life changes after a family law judgment. Bolour Law, P.C. helps clients seek or defend modifications to custody, support, and related orders when circumstances materially change.",
        "sections": [
            ("Changed circumstances", "Modification generally requires a showing that circumstances have changed since the prior order — such as income shifts, relocation, or a child's evolving needs."),
            ("Custody modifications", "Parents may seek updated parenting plans when schedules, safety, or a child's needs warrant adjustment."),
            ("Support modifications", "Increases or decreases in income, job loss, or changes in parenting time may justify revisiting support orders."),
        ],
        "faq": [
            ("How do I modify a custody order?", "File a request demonstrating changed circumstances affecting the child's best interests."),
            ("Can spousal support be modified?", "If the original order did not waive modification and circumstances have changed, a request may be appropriate."),
            ("How soon can I return to court?", "There is no fixed waiting period, but you must show adequate changed circumstances."),
        ],
        "related": [("child-custody", "Child custody"), ("child-support", "Child support"), ("spousal-support", "Spousal support")],
    },
    {
        "slug": "domestic-partnerships",
        "title": "Domestic Partnership Dissolution Attorney | Bolour Law, P.C.",
        "description": "Domestic partnership dissolution attorney in Beverly Hills. Property, support, and custody for registered partners. Call (310) 853-8558.",
        "h1": "Domestic Partnership Dissolution Attorney",
        "eyebrow": "Registered Domestic Partners",
        "intro": "Dissolving a California domestic partnership involves many parallel issues to divorce — property division, support, and parenting when children are involved. Bolour Law, P.C. guides registered domestic partners through dissolution with the same discretion applied to marital cases.",
        "sections": [
            ("Ending a domestic partnership", "Partners may terminate a registered domestic partnership through a dissolution process addressing property and support."),
            ("Parentage and custody", "When children are involved, parentage, custody, and support follow family law principles similar to divorce cases."),
            ("Financial disclosure", "Full disclosure of assets and debts remains essential to fair resolution."),
        ],
        "faq": [
            ("Is domestic partnership dissolution the same as divorce?", "The process is similar in many respects, though specific filing requirements differ."),
            ("Do community property rules apply?", "Registered domestic partners are generally subject to community property principles for assets acquired during the partnership."),
            ("Can we settle without court?", "Many partners resolve terms by agreement, subject to court approval of the judgment."),
        ],
        "related": [("divorce", "Divorce"), ("parentage", "Parentage"), ("property-division", "Property division")],
    },
    {
        "slug": "parentage",
        "title": "Parentage & Paternity Attorney – Los Angeles | Bolour Law, P.C.",
        "description": "Parentage and paternity attorney in Los Angeles. Establish rights, custody, and support for unmarried parents. Call (310) 853-8558.",
        "h1": "Parentage & Paternity Attorney in Los Angeles",
        "eyebrow": "Unmarried Parents",
        "intro": "Unmarried parents must often establish parentage before custody, visitation, and child support orders can be entered. Bolour Law, P.C. represents mothers and fathers in parentage actions throughout Los Angeles and Southern California.",
        "sections": [
            ("Establishing parentage", "Parentage may be established by voluntary declaration or court order, sometimes involving genetic testing."),
            ("Custody and support after parentage", "Once parentage is confirmed, courts may issue parenting plans and guideline child support."),
            ("Disputes and defenses", "We handle contested parentage matters and related custody or support disputes."),
        ],
        "faq": [
            ("Why is parentage important?", "Legal parentage is the foundation for custody, visitation, and child support orders."),
            ("What is a voluntary declaration of paternity?", "A signed form establishing legal parentage without a court trial, with specific rescission rules."),
            ("Can parentage be challenged?", "Yes, within time limits and under circumstances defined by California law."),
        ],
        "related": [("child-custody", "Child custody"), ("child-support", "Child support"), ("domestic-partnerships", "Domestic partnerships")],
    },
]


def schema_faq(faq):
    entities = []
    for q, a in faq:
        entities.append({
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a}
        })
    return json.dumps({
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": entities
    }, indent=2)


def render_page(page, depth=2):
    prefix = "../" * depth
    canonical = f"{BASE}/practice-areas/{page['slug']}/"
    breadcrumb_name = page["h1"].split(" in ")[0] if " in " in page["h1"] else page["eyebrow"]

    sections_html = ""
    for h2, p in page["sections"]:
        sections_html += f'      <h2>{h2}</h2>\n      <p>{p}</p>\n'

    faq_html = ""
    for q, a in page["faq"]:
        faq_html += f'        <div class="faq-item"><h3>{q}</h3><p>{a}</p></div>\n'

    related_html = ""
    for slug, label in page["related"]:
        related_html += f'        <a href="{prefix}practice-areas/{slug}/">{label}</a>\n'

    service_schema = json.dumps({
        "@context": "https://schema.org",
        "@type": "Service",
        "name": page["h1"],
        "description": page["description"],
        "provider": {"@id": f"{BASE}/#firm"},
        "areaServed": {"@type": "State", "name": "California"},
        "url": canonical
    }, indent=2)

    breadcrumb_schema = json.dumps({
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE}/"},
            {"@type": "ListItem", "position": 2, "name": "Practice Areas", "item": f"{BASE}/practice-areas/"},
            {"@type": "ListItem", "position": 3, "name": breadcrumb_name, "item": canonical}
        ]
    }, indent=2)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{page['title']}</title>
<meta name="description" content="{page['description']}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="noindex, nofollow">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Bolour Law, P.C.">
<meta property="og:title" content="{page['title']}">
<meta property="og:description" content="{page['description']}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE}/images/og-default.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{prefix}logo-mark.png">
<link rel="stylesheet" href="{prefix}styles.css">
<script type="application/ld+json">
{service_schema}
</script>
<script type="application/ld+json">
{breadcrumb_schema}
</script>
<script type="application/ld+json">
{schema_faq(page['faq'])}
</script>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header" id="header">
  <div class="wrap nav-inner">
    <a class="brand" href="{prefix}index.html" aria-label="Bolour Law home">
      <span class="brand-mark"><img src="{prefix}Black Logo.png" alt="Bolour Law, P.C. monogram" width="48" height="48"></span>
      <span class="brand-text">
        <span class="brand-name">Bolour Law, P.C.</span>
        <span class="brand-sub">Family Law · Beverly Hills</span>
      </span>
    </a>
    <nav class="nav-links">
      <a href="{prefix}practice-areas/" class="active">Practice Areas</a>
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
<section class="page-hero">
  <div class="wrap">
    <div class="breadcrumb reveal"><a href="{prefix}index.html">Home</a> <span>/</span> <a href="{prefix}practice-areas/">Practice Areas</a> <span>/</span> <span>{breadcrumb_name}</span></div>
    <span class="eyebrow reveal">{page['eyebrow']}</span>
    <h1 class="reveal reveal-d1">{page['h1']}</h1>
    <p class="reveal reveal-d2">{page['intro']}</p>
    <div class="trust-bar reveal reveal-d3">
      <span>Exclusively Family Law</span>
      <span>Super Lawyers Rising Star Since 2023</span>
      <span>Boutique, Partner-Level Attention</span>
    </div>
    <div class="hero-actions reveal reveal-d3" style="margin-top:1.5rem">
      <a href="tel:+13108538558" class="btn btn-pine">Call (310) 853-8558 for a Confidential Consultation</a>
      <a href="{prefix}contact.html#contactForm" class="btn btn-ghost">Request a Consultation</a>
    </div>
  </div>
</section>

<section class="section prose-section">
  <div class="wrap prose reveal">
{sections_html}
    <p class="reviewed-by"><em>Reviewed by Rebecca Bolour, Esq.</em></p>
  </div>
</section>

<section class="section soft">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">Common Questions</span>
      <h2>Frequently asked <em>questions</em></h2>
    </div>
    <div class="faq-list reveal reveal-d1">
{faq_html}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">Related Services</span>
      <h2>Explore related <em>practice areas</em></h2>
    </div>
    <div class="related-links reveal reveal-d1">
{related_html}
    </div>
  </div>
</section>

<section class="cta-band">
  <div class="wrap reveal">
    <h2>Ready to discuss your <em>situation?</em></h2>
    <p>Contact Bolour Law, P.C. for a confidential consultation about your family law matter.</p>
    <div class="cta-actions">
      <a href="tel:+13108538558" class="btn btn-brass">Call (310) 853-8558</a>
      <a href="{prefix}contact.html" class="btn btn-ghost-cream">Request a Consultation <span class="arr">→</span></a>
    </div>
  </div>
</section>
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
        <a href="{prefix}about.html">About</a>
        <a href="{prefix}team.html">Our Team</a>
        <a href="{prefix}contact.html">Contact</a>
        <a href="{prefix}faq/">FAQ</a>
      </div>
      <div class="footer-col">
        <h4>Practice</h4>
        <a href="{prefix}practice-areas/divorce/">Divorce</a>
        <a href="{prefix}practice-areas/high-asset-divorce/">High-Asset Divorce</a>
        <a href="{prefix}practice-areas/child-custody/">Child Custody</a>
        <a href="{prefix}practice-areas/restraining-orders/">Restraining Orders</a>
        <a href="{prefix}practice-areas/mediation/">Mediation</a>
      </div>
      <div class="footer-col">
        <h4>Service Area</h4>
        <a href="{prefix}locations/">All Locations</a>
        <a href="{prefix}locations/los-angeles/">Los Angeles</a>
        <a href="{prefix}locations/santa-monica/">Santa Monica</a>
        <a href="{prefix}locations/west-hollywood/">West Hollywood</a>
      </div>
    </div>
    <div class="footer-bottom">
      <p>© 2026 Bolour Law, P.C. All rights reserved.</p>
      <div class="footer-legal">
        <a href="{prefix}privacy.html">Privacy Policy</a>
        <a href="{prefix}terms.html">Terms and Conditions</a>
      </div>
    </div>
    <p class="disclaimer">The information on this website is for general informational purposes only and does not constitute legal advice. No attorney-client relationship is formed by contacting Bolour Law, P.C. or submitting a contact form. This website complies with California attorney advertising rules.</p>
  </div>
</footer>

<a href="tel:+13108538558" class="call-bar" aria-label="Call Bolour Law at 310-853-8558">Call Now · (310) 853-8558</a>
<script src="{prefix}main.js" defer></script>
</body>
</html>
"""


def main():
    for page in PAGES:
        out_dir = os.path.join(ROOT, "practice-areas", page["slug"])
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "index.html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(render_page(page))
        print(f"Wrote {path}")


if __name__ == "__main__":
    main()
