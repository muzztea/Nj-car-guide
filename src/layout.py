"""Shared page layout for NJ Car Guide."""
import html, json, os

SITE = "NJ Car Guide"
# GitHub Pages URL paths are case-sensitive and follow the repository name,
# so the workflow passes the real name in SITE_REPO.
REPO = os.environ.get("SITE_REPO") or "Nj-car-guide"
BASE = f"https://muzztea.github.io/{REPO}/"
DEALER = "https://www.exoticarag.com"
D = {
    "home": DEALER + "/",
    "inv": DEALER + "/cars-for-sale-in-Paterson-NJ/used_cars",
    "u10": DEALER + "/search-cars/cheap-cars-under-10000-dollars-Paterson-NJ",
    "u15": DEALER + "/search-cars/deals-on-cars-under-15000-dollars",
    "u20": DEALER + "/search-cars/deals-on-cars-under-20000-dollars",
    "o20": DEALER + "/search-cars/deals-on-cars-over-20000-dollars",
    "reduced": DEALER + "/search-cars/price-reduced-deals-used-cars-Exoticar-Auto-Group",
    "featured": DEALER + "/search-cars/featured-used-cars-Exoticar-Auto-Group",
    "finder": DEALER + "/find-car-for-me",
    "finance": DEALER + "/Dealer-Websites/Exoticar-Auto-Group-NJ/finance.aspx?IsGeneric=0&",
    "warranty": DEALER + "/used-car-warranty-service-contracts-Paterson-NJ",
    "contact": DEALER + "/contact-Exoticar-Auto-Group",
    "directions": DEALER + "/driving-directions-to-Exoticar-Auto-Group",
}
ADDRESS = "82-88 Essex St., Paterson, NJ 07501"
PHONE = "(718) 790-7476"
PHONE_TEL = "+17187907476"

# Search engine verification codes: paste the content="..." value from
# Google Search Console / Bing Webmaster Tools here.
VERIFY = {"google-site-verification": "r5IhX8IM039M1JUj3HW8GjIXCmtw4bLgesf2Vc6KVtk", "msvalidate.01": ""}
# IndexNow key (Bing and others). build.py writes <key>.txt at the site root.
INDEXNOW_KEY = "474d0a851d5e08f4b5d1a61317cf385d"

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400&display=swap" rel="stylesheet">')

NAV = [("Guides", "guides/"), ("Car reviews", "cars/"), ("Price calculator", "tools/out-the-door-calculator.html"), ("About", "about.html")]


def esc(s):
    return html.escape(s, quote=True)


def page(path, title, desc, body, *, root, jsonld=None, og_type="website", wide=False, image=None):
    """path: output path relative to site root, root: '../' prefix to reach site root."""
    url = BASE + (path[:-10] if path.endswith("index.html") else path)
    image = image or BASE + "assets/share.png"
    verify = "".join(f'<meta name="{n}" content="{esc(v)}">\n' for n, v in VERIFY.items() if v)
    nav = "".join(f'<a href="{root}{h}">{esc(t)}</a>' for t, h in NAV)
    ld = ""
    if jsonld:
        for obj in (jsonld if isinstance(jsonld, list) else [jsonld]):
            ld += '<script type="application/ld+json">' + json.dumps(obj).replace("</", "<\\/") + "</script>"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="{SITE}">
<meta property="og:image" content="{image}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
{verify}
<link rel="alternate" type="application/rss+xml" title="{SITE}" href="{root}feed.xml">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
{FONTS}
<link rel="stylesheet" href="{root}style.css">
{ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="wrap bar">
    <a class="logo" href="{root}index.html" aria-label="{SITE} home">{logo_svg()}<span>NJ <b>Car</b> Guide</span></a>
    <nav class="nav" aria-label="Main">{nav}</nav>
  </div>
</header>
<main id="main"{' class="wide"' if wide else ''}>
{body}
</main>
{footer(root)}
</body>
</html>
"""


def logo_svg():
    return ('<svg class="mark" viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="9" fill="#e3311d"/>'
            '<path d="M7 25.5c0-2 1.4-3.3 3.4-3.7l4.2-.8 3.6-4.2c.8-.9 1.9-1.4 3.1-1.4h4.5c1.3 0 2.5.6 3.3 1.7l2.6 3.6 1.6.4c1.4.4 2.3 1.6 2.3 3v1.9c0 .8-.6 1.5-1.4 1.5H8.4c-.8 0-1.4-.6-1.4-1.4z" fill="#fff"/>'
            '<circle cx="13.5" cy="27.5" r="3.3" fill="#121417" stroke="#fff" stroke-width="1.6"/><circle cx="27.5" cy="27.5" r="3.3" fill="#121417" stroke="#fff" stroke-width="1.6"/></svg>')


def footer(root):
    return f"""<footer class="foot">
  <div class="wrap cols">
    <div>
      <a class="logo" href="{root}index.html">{logo_svg()}<span>NJ <b>Car</b> Guide</span></a>
      <p>Plain-English car buying guides and model reviews for New Jersey drivers. Published by <a href="{D['home']}">Exoticar Auto Group</a>, a used car dealer in Paterson, NJ.</p>
    </div>
    <div>
      <h2>Guides</h2>
      <a href="{root}guides/bad-credit-car-loans-nj.html">Bad credit car loans in NJ</a>
      <a href="{root}guides/nj-car-sales-tax-title-registration-fees.html">NJ taxes and MVC fees</a>
      <a href="{root}guides/used-car-inspection-checklist.html">Used car inspection checklist</a>
      <a href="{root}guides/nj-used-car-lemon-law.html">NJ used car lemon law</a>
      <a href="{root}tools/out-the-door-calculator.html">Out-the-door price calculator</a>
    </div>
    <div>
      <h2>Shop used cars in Paterson</h2>
      <a href="{D['inv']}" rel="nofollow">Exoticar Auto Group inventory</a>
      <a href="{D['u10']}" rel="nofollow">Used cars under $10,000</a>
      <a href="{D['finance']}" rel="nofollow">Apply for financing</a>
      <a href="{D['warranty']}" rel="nofollow">Used car warranties</a>
      <p class="addr">{ADDRESS}<br>{PHONE}</p>
    </div>
  </div>
  <div class="wrap legal">Information is general and can change. Always confirm fees, laws and vehicle history before you buy. <a href="{root}privacy.html">Privacy policy</a></div>
</footer>"""


def dealer_box(heading, text, links):
    a = "".join(f'<a class="btn{" ghost" if i else ""}" href="{h}">{esc(t)}</a>' for i, (t, h) in enumerate(links))
    return f"""<aside class="dealer">
  <div>
    <p class="kicker">Shopping in North Jersey?</p>
    <h2>{esc(heading)}</h2>
    <p>{text}</p>
    <div class="btns">{a}</div>
  </div>
  <p class="dealer-addr"><b>Exoticar Auto Group</b><br>{ADDRESS}<br>{PHONE}</p>
</aside>"""


def crumbs(root, items):
    """items: list of (label, href or None)."""
    parts = [f'<a href="{root}index.html">Home</a>']
    for label, href in items:
        parts.append(f'<a href="{root}{href}">{esc(label)}</a>' if href else f'<span aria-current="page">{esc(label)}</span>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + '<span class="sep">/</span>'.join(parts) + '</nav>'


def crumbs_ld(items):
    out = [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE}]
    for i, (label, href) in enumerate(items, 2):
        out.append({"@type": "ListItem", "position": i, "name": label, "item": BASE + href})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": out}
