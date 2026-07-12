#!/usr/bin/env python3
"""Migrate flat .html pages to clean folder URLs and prepare launch."""

import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Pages to migrate: about.html → about/index.html
MIGRATE = ["about", "team", "contact", "privacy", "terms"]

# Link replacements applied to ALL html files (order matters — longer first)
LINK_MAP = [
    ("about.html", "about/"),
    ("team.html", "team/"),
    ("contact.html", "contact/"),
    ("privacy.html", "privacy/"),
    ("terms.html", "terms/"),
    # Homepage references
    ('href="index.html"', 'href="/"'),
    ('href="../index.html"', 'href="/"'),
    ('href="../../index.html"', 'href="/"'),
]


def write_redirect(old_name, new_path):
    """Stub at old .html path that redirects to folder URL."""
    content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta http-equiv="refresh" content="0; url={new_path}">
<link rel="canonical" href="https://www.bolourlaw.com{new_path}">
<meta name="robots" content="noindex, follow">
<title>Redirecting…</title>
</head>
<body>
<p><a href="{new_path}">Continue</a></p>
</body>
</html>
"""
    path = os.path.join(ROOT, old_name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Redirect stub: {old_name} → {new_path}")


def fix_asset_paths(content, depth):
    """Prefix relative asset paths for nested pages (depth=1 → ../)."""
    prefix = "../" * depth
    assets = [
        "styles.css",
        "main.js",
        "logo-mark.png",
        "logo-mark-white.png",
        "Black Logo.png",
        "bolour Law logo-01.png",
        "super-lawyers.jpg",
        "SUPER LAWYERS.jpg",
    ]
    for asset in assets:
        # Only rewrite when not already prefixed
        content = re.sub(
            rf'(href|src)="(?!\.\./|/|https?:){re.escape(asset)}"',
            rf'\1="{prefix}{asset}"',
            content,
        )
    # Common image badges with spaces / special chars — catch remaining relative imgs
    content = re.sub(
        r'(src=")(?!\.\./|/|https?:)([^"]+\.(?:png|jpg|jpeg|webp|svg|gif))(")',
        rf'\1{prefix}\2\3',
        content,
        flags=re.IGNORECASE,
    )
    return content


def apply_link_map(content, from_nested=False):
    """Rewrite internal .html links to folder URLs."""
    for old, new in LINK_MAP:
        content = content.replace(f'href="{old}"', f'href="{new}"')
        content = content.replace(f'href="../{old}"', f'href="/{new}"' if new.endswith("/") else f'href="/{new}"')
        content = content.replace(f'href="../../{old}"', f'href="/{new}"')

    # After migration, nested pages should use absolute-from-root paths for consistency
    # Convert relative folder links that we already use
    replacements = [
        # Canonical / OG production URLs
        ("https://www.bolourlaw.com/about.html", "https://www.bolourlaw.com/about/"),
        ("https://www.bolourlaw.com/team.html", "https://www.bolourlaw.com/team/"),
        ("https://www.bolourlaw.com/contact.html", "https://www.bolourlaw.com/contact/"),
        ("https://www.bolourlaw.com/privacy.html", "https://www.bolourlaw.com/privacy/"),
        ("https://www.bolourlaw.com/terms.html", "https://www.bolourlaw.com/terms/"),
        # Schema person URL
        ('"url": "https://www.bolourlaw.com/about.html"', '"url": "https://www.bolourlaw.com/about/"'),
        # contact form anchors
        ("contact.html#contact", "contact/#contact"),
        ("contact.html#contactForm", "contact/#contact"),
        ("../contact.html#contact", "/contact/#contact"),
        ("../../contact.html#contact", "/contact/#contact"),
    ]
    for old, new in replacements:
        content = content.replace(old, new)

    # Root-relative nav for migrated pages when from_nested
    if from_nested:
        content = content.replace('href="practice-areas/"', 'href="/practice-areas/"')
        content = content.replace('href="about/"', 'href="/about/"')
        content = content.replace('href="team/"', 'href="/team/"')
        content = content.replace('href="contact/"', 'href="/contact/"')
        content = content.replace('href="faq/"', 'href="/faq/"')
        content = content.replace('href="locations/"', 'href="/locations/"')
        content = content.replace('href="blog/"', 'href="/blog/"')
        content = content.replace('href="privacy/"', 'href="/privacy/"')
        content = content.replace('href="terms/"', 'href="/terms/"')

    return content


def flip_robots(content):
    return content.replace(
        'content="noindex, nofollow"',
        'content="index, follow"',
    )


def migrate_page(name):
    src = os.path.join(ROOT, f"{name}.html")
    dest_dir = os.path.join(ROOT, name)
    dest = os.path.join(dest_dir, "index.html")
    if not os.path.exists(src):
        print(f"Skip missing: {name}.html")
        return

    with open(src, encoding="utf-8") as f:
        content = f.read()

    content = apply_link_map(content, from_nested=True)
    content = fix_asset_paths(content, depth=1)
    content = flip_robots(content)

    # Ensure root-relative homepage brand link
    content = content.replace('href="/" aria-label', 'href="/" aria-label')

    os.makedirs(dest_dir, exist_ok=True)
    with open(dest, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Migrated {name}.html → {name}/index.html")

    write_redirect(f"{name}.html", f"/{name}/")


def update_all_html():
    """Walk every HTML file and apply link map + robots flip (except redirect stubs)."""
    for dirpath, _, filenames in os.walk(ROOT):
        if "/.git" in dirpath or "/scripts" in dirpath:
            continue
        for fn in filenames:
            if not fn.endswith(".html"):
                continue
            path = os.path.join(dirpath, fn)
            # Skip redirect stubs we just wrote (tiny files with refresh)
            with open(path, encoding="utf-8") as f:
                content = f.read()
            if 'http-equiv="refresh"' in content and fn in [f"{n}.html" for n in MIGRATE]:
                continue
            if fn == "practice-areas.html" and 'http-equiv="refresh"' in content:
                # Keep practice-areas redirect; update target is already fine
                content = flip_robots(content) if "noindex" in content else content
                # leave as redirect
                continue

            original = content
            content = apply_link_map(content, from_nested=False)
            # Flip robots on public pages; keep noindex on drafts
            if fn in ("index2.html", "practice-areas-preview.html"):
                if 'name="robots"' not in content:
                    content = content.replace(
                        "<head>",
                        '<head>\n<meta name="robots" content="noindex, nofollow">',
                        1,
                    )
                else:
                    content = content.replace(
                        'content="index, follow"',
                        'content="noindex, nofollow"',
                    )
            elif fn != "404.html":
                content = flip_robots(content)
            else:
                # 404 stays noindex
                content = content.replace(
                    'content="index, follow"',
                    'content="noindex, nofollow"',
                )
                if 'name="robots"' not in content:
                    pass

            # Fix root index homepage links that still say index.html in brand
            if path.endswith("/index.html") and "/practice-areas/" in path.replace(ROOT, ""):
                # practice-areas hub uses ../ — convert root pages to absolute
                content = content.replace('href="../about.html"', 'href="/about/"')
                content = content.replace('href="../team.html"', 'href="/team/"')
                content = content.replace('href="../contact.html"', 'href="/contact/"')
                content = content.replace('href="../privacy.html"', 'href="/privacy/"')
                content = content.replace('href="../terms.html"', 'href="/terms/"')
                content = content.replace('href="../index.html"', 'href="/"')
                content = content.replace('href="../faq/"', 'href="/faq/"')
                content = content.replace('href="../locations/', 'href="/locations/')

            # Nested practice-area / location / faq / blog pages
            rel = os.path.relpath(path, ROOT)
            depth = rel.count(os.sep)
            if depth >= 1 and fn == "index.html" and not rel.startswith("about/") and not rel.startswith("team/") and not rel.startswith("contact/") and not rel.startswith("privacy/") and not rel.startswith("terms/"):
                content = content.replace('href="../about.html"', 'href="/about/"')
                content = content.replace('href="../team.html"', 'href="/team/"')
                content = content.replace('href="../contact.html"', 'href="/contact/"')
                content = content.replace('href="../../about.html"', 'href="/about/"')
                content = content.replace('href="../../team.html"', 'href="/team/"')
                content = content.replace('href="../../contact.html"', 'href="/contact/"')
                content = content.replace('href="../../privacy.html"', 'href="/privacy/"')
                content = content.replace('href="../../terms.html"', 'href="/terms/"')
                content = content.replace('href="../privacy.html"', 'href="/privacy/"')
                content = content.replace('href="../terms.html"', 'href="/terms/"')
                content = content.replace('href="../../index.html"', 'href="/"')
                content = content.replace('href="../index.html"', 'href="/"')
                content = content.replace('href="../../contact.html#contact"', 'href="/contact/#contact"')
                content = content.replace('href="../contact.html#contact"', 'href="/contact/#contact"')
                content = content.replace('href="../../faq/"', 'href="/faq/"')
                content = content.replace('href="../faq/"', 'href="/faq/"')
                content = content.replace('href="../../locations/', 'href="/locations/')
                content = content.replace('href="../locations/', 'href="/locations/')
                content = content.replace('href="../../practice-areas/', 'href="/practice-areas/')
                # Keep practice-areas relative links within practice-areas tree when already relative
                if "practice-areas/" in rel and rel != "practice-areas/index.html":
                    # sibling services use relative paths like ../divorce/ — leave those
                    content = content.replace('href="../../practice-areas/"', 'href="/practice-areas/"')
                elif rel.startswith("faq/") or rel.startswith("blog/") or rel.startswith("locations/"):
                    content = content.replace('href="../practice-areas/"', 'href="/practice-areas/"')
                    content = content.replace('href="../../practice-areas/"', 'href="/practice-areas/"')

            if content != original:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(content)
                print(f"Updated links: {rel}")


def write_cname():
    path = os.path.join(ROOT, "CNAME")
    with open(path, "w", encoding="utf-8") as f:
        f.write("www.bolourlaw.com\n")
    print("Wrote CNAME")


def write_sitemap():
    urls = [
        "/",
        "/about/",
        "/team/",
        "/contact/",
        "/practice-areas/",
        "/practice-areas/divorce/",
        "/practice-areas/high-asset-divorce/",
        "/practice-areas/child-custody/",
        "/practice-areas/child-support/",
        "/practice-areas/spousal-support/",
        "/practice-areas/property-division/",
        "/practice-areas/restraining-orders/",
        "/practice-areas/prenuptial-agreements/",
        "/practice-areas/postnuptial-agreements/",
        "/practice-areas/mediation/",
        "/practice-areas/consulting-attorney/",
        "/practice-areas/legal-separation/",
        "/practice-areas/modifications/",
        "/practice-areas/domestic-partnerships/",
        "/practice-areas/parentage/",
        "/faq/",
        "/locations/",
        "/locations/los-angeles/",
        "/locations/santa-monica/",
        "/locations/culver-city/",
        "/locations/west-hollywood/",
        "/locations/encino/",
        "/locations/woodland-hills/",
        "/locations/van-nuys/",
        "/locations/chatsworth/",
        "/locations/orange-county/",
        "/locations/ventura-county/",
        "/blog/",
        "/privacy/",
        "/terms/",
    ]
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        "<!-- Update lastmod whenever a page is added or meaningfully changed -->",
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for u in urls:
        lines.append(
            f"  <url><loc>https://www.bolourlaw.com{u}</loc><lastmod>2026-07-12</lastmod></url>"
        )
    lines.append("</urlset>")
    path = os.path.join(ROOT, "sitemap.xml")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("Updated sitemap.xml")


def update_404():
    path = os.path.join(ROOT, "404.html")
    with open(path, encoding="utf-8") as f:
        content = f.read()
    content = apply_link_map(content)
    content = content.replace('href="index.html"', 'href="/"')
    content = content.replace('href="contact.html"', 'href="/contact/"')
    content = content.replace('href="practice-areas/"', 'href="/practice-areas/"')
    if 'name="robots"' not in content:
        content = content.replace(
            "<head>",
            '<head>\n<meta name="robots" content="noindex, nofollow">',
            1,
        )
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated 404.html")


def main():
    write_cname()
    for name in MIGRATE:
        migrate_page(name)
    update_all_html()
    write_sitemap()
    update_404()

    # Update practice-areas.html redirect target (already /practice-areas/)
    pa = os.path.join(ROOT, "practice-areas.html")
    if os.path.exists(pa):
        write_redirect("practice-areas.html", "/practice-areas/")

    print("Done.")


if __name__ == "__main__":
    main()
