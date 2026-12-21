#!/usr/bin/env python3
"""Build the NJ Car Guide static site into the repository root.

Only posts whose publish date (schedule.py) is on or before today, in New York
time, are built. A scheduled GitHub Actions job reruns this so queued posts go
live on their dates.  Usage: python3 src/build.py [--date YYYY-MM-DD]
"""
import datetime as dt, os, re, shutil, sys
from zoneinfo import ZoneInfo

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(SRC)
sys.path.insert(0, SRC)

from layout import page, dealer_box, crumbs, crumbs_ld, esc, D, BASE, REPO, SITE, ADDRESS, PHONE, INDEXNOW_KEY
from art import card_art, icon_art, hero_scene
from guides import GUIDES
from cars import CARS
import schedule
from photos import PHOTOS

today = dt.datetime.now(ZoneInfo("America/New_York")).date()
if "--date" in sys.argv:
    today = dt.date.fromisoformat(sys.argv[sys.argv.index("--date") + 1])

for g in GUIDES: g["section"] = "guides"
for c in CARS: c["section"] = "cars"
ALL = {p["slug"]: p for p in GUIDES + CARS + schedule.extra_posts()}
for slug, p in ALL.items():
    p["date"] = schedule.DATES.get(slug)
    if p["date"] is None:
        raise SystemExit(f"No publish date for {slug} in schedule.py")
LIVE = {s: p for s, p in ALL.items() if p["date"] <= today}
live_guides = sorted((p for p in LIVE.values() if p["section"] == "guides"), key=lambda p: p["date"], reverse=True)
PUBLISHER = {"@type": "Organization", "name": SITE, "url": BASE,
             "logo": {"@type": "ImageObject", "url": BASE + "assets/logo.png", "width": 512, "height": 512}}


def title(t):
    """Add the site name to a title unless that pushes it past what Google shows."""
    full = f"{t} | {SITE}"
    return full if len(full) <= 65 else t


live_cars = sorted((p for p in LIVE.values() if p["section"] == "cars"), key=lambda p: p["date"], reverse=True)


def href(p, root):
    return f"{root}{p['section']}/{p['slug']}.html"


def art(p, root="../"):
    ph = PHOTOS.get(p["slug"])
    if ph:
        return (f'<img class="photo" src="{root}assets/photos/{ph[0]}" alt="{esc(ph[1])} photographed at Exoticar Auto Group in Paterson, NJ" '
                f'width="800" height="480" loading="lazy" decoding="async">')
    if p["section"] == "cars":
        return card_art(p["kind"], p["bg"])
    return icon_art(p["icon"], p["bg"])


def nice_date(d):
    return d.strftime("%B %-d, %Y")


def card(p, root):
    return (f'<a class="card" href="{href(p, root)}">{art(p, root)}<div class="txt">'
            f'<h3>{esc(p["short"])}</h3><p>{esc(p["desc"][:150].rsplit(" ", 1)[0])}…</p>'
            f'<span class="meta">{p["mins"]} min read</span></div></a>')


def unlink_unpublished(html):
    """Turn links to posts that are not live yet into plain text."""
    def fix(m):
        slug = m.group(2)
        return m.group(0) if slug in LIVE else m.group(3)
    return re.sub(r'<a href="(?:\.\./)?(guides|cars)/([a-z0-9-]+)\.html">(.*?)</a>', lambda m: fix(m), html)


def fill_links(html, p, root):
    heading, text, links = p["dealer"]
    box = dealer_box(heading, text, [(t, D[k]) for t, k in links])
    html = html.replace("{dealer}", box)
    return unlink_unpublished(html)


def write(rel, content):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def article_page(p):
    root = "../"
    sec_label = "Guides" if p["section"] == "guides" else "Car reviews"
    path = f"{p['section']}/{p['slug']}.html"
    items = [(sec_label, f"{p['section']}/"), (p["short"], None)]
    body = fill_links(p["body"], p, root)
    ph = PHOTOS.get(p["slug"])
    if ph:
        body = (f'<p class="photo-note">Photo: a {esc(ph[1])} at <a href="{D["home"]}">Exoticar Auto Group</a> in Paterson. '
                f'Inventory changes often, so <a href="{D["inv"]}">see what is on the lot today</a>.</p>') + body
    related = [ALL[s] for s in p.get("related", []) if s in LIVE]
    more = [q for q in (live_guides + live_cars) if q["slug"] != p["slug"] and q not in related]
    related = (related + more)[:4]
    rel_html = "".join(f'<a class="rel" href="{href(q, root)}">{esc(q["short"])}</a>' for q in related)
    side = ""
    if p["section"] == "cars":
        spec = "".join(f"<dt>{esc(k)}</dt><dd>{esc(v)}</dd>" for k, v in p["specs"])
        side += f'<div class="box"><h2>At a glance</h2><dl class="spec">{spec}</dl></div>'
        good = "".join(f"<li>{esc(x)}</li>" for x in p["good"])
        bad = "".join(f"<li>{esc(x)}</li>" for x in p["bad"])
        body = f'<div class="verdict"><div class="good"><h3>What we like</h3><ul>{good}</ul></div><div class="bad"><h3>Watch out for</h3><ul>{bad}</ul></div></div>' + body
    side += (f'<div class="sticky"><div class="box"><h2>Keep reading</h2>{rel_html}</div>'
             f'<div class="box" style="margin-top:22px"><h2>Shop in Paterson</h2>'
             f'<a class="rel" rel="nofollow" href="{D["inv"]}">Used cars for sale</a><a class="rel" rel="nofollow" href="{D["u10"]}">Cars under $10,000</a>'
             f'<a class="rel" rel="nofollow" href="{D["finance"]}">Get pre-approved</a><a class="rel" rel="nofollow" href="{D["finder"]}">Ask us to find a car</a></div></div>')
    hero = f"""<section class="art-hero"><div class="wrap">
<div>{crumbs(root, items)}<h1>{esc(p['title'])}</h1><p class="lede">{esc(p['lede'])}</p>
<p class="by">By the {SITE} team · {nice_date(p['date'])} · {p['mins']} min read</p></div>
<div class="pic">{art(p)}</div></div></section>"""
    content = f'{hero}<div class="wrap article"><article class="prose">{body}</article><aside class="side">{side}</aside></div>'
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": p["title"], "description": p["desc"],
           "datePublished": p["date"].isoformat(), "dateModified": p["date"].isoformat(),
           "author": {"@type": "Organization", "name": SITE, "url": BASE + "about.html"},
           "publisher": PUBLISHER, "inLanguage": "en-US",
           "image": BASE + (f"assets/photos/{ph[0]}" if ph else "assets/share.png"),
           "mainEntityOfPage": BASE + path},
          crumbs_ld([(sec_label, f"{p['section']}/"), (p["short"], path)])]
    write(path, page(path, title(p['title']), p["desc"], content, root=root, jsonld=ld, og_type="article",
                     image=(BASE + f"assets/photos/{ph[0]}") if ph else None))


def index_page():
    root = ""
    latest = sorted(LIVE.values(), key=lambda p: (p["date"], p["section"] == "guides"), reverse=True)
    lead = latest[0]
    grid_g = [p for p in live_guides if p is not lead]
    grid_c = [p for p in live_cars if p is not lead]
    trim = lambda xs: xs[:6] if len(xs) >= 6 else xs[:3] if len(xs) >= 3 else xs
    guides_cards = "".join(card(p, root) for p in trim(grid_g))
    car_cards = "".join(card(p, root) for p in trim(grid_c))
    body = f"""
<section class="hero">{hero_scene()}
  <div class="wrap">
    <h1>Buy your next car like you know the business.</h1>
    <p class="lede">Honest used car guides, model reviews and money tips for drivers in Paterson and across North Jersey.</p>
    <div class="btns"><a class="btn" href="guides/">Read the guides</a><a class="btn ghost" href="tools/out-the-door-calculator.html">Price a car in NJ</a></div>
  </div>
</section>

<section class="band">
  <div class="wrap feature">
    <a href="{href(lead, root)}" aria-label="{esc(lead['short'])}">{art(lead, root)}</a>
    <div>
      <p class="note" style="font-weight:700;color:var(--redink);margin-bottom:6px">Newest</p>
      <h2><a href="{href(lead, root)}" style="color:inherit;text-decoration:none">{esc(lead['title'])}</a></h2>
      <p>{esc(lead['lede'])}</p>
      <a class="btn" href="{href(lead, root)}">Read it</a>
    </div>
  </div>
</section>

<section class="band soft">
  <div class="wrap">
    <div class="head"><h2>Buying guides</h2><p>Money, paperwork and the stuff dealers don't always explain.</p><a class="more" href="guides/">All guides</a></div>
    <div class="grid">{guides_cards}</div>
  </div>
</section>

<section class="band dark">
  <div class="wrap">
    <div class="head"><h2>Used car reviews</h2><p>What breaks, what lasts and what to check on the cars North Jersey actually drives.</p><a class="more" href="cars/" style="color:#ff7a66">All reviews</a></div>
    <div class="grid">{car_cards}</div>
  </div>
</section>

<section class="band red">
  <div class="wrap feature">
    <div>
      <h2>What will that car really cost in New Jersey?</h2>
      <p>Add the 6.625% sales tax, MVC title and registration, and dealer fees in seconds, and see an estimated monthly payment.</p>
      <a class="btn ghost" href="tools/out-the-door-calculator.html">Open the calculator</a>
      <div class="stats">
        <div class="stat"><b>6.625%</b><span>NJ sales tax on vehicles</span></div>
        <div class="stat"><b>$60</b><span>MVC title fee ($85 with a loan)</span></div>
        <div class="stat"><b>$46.50</b><span>Typical used car registration</span></div>
      </div>
    </div>
    {icon_art("calc", "#b3200f")}
  </div>
</section>

<section class="band">
  <div class="wrap">{dealer_box("Ready to look at cars?", "Our guides are published by Exoticar Auto Group, a used car dealer in Paterson with financing for every credit situation. Browse what's on the lot today.", [("See cars for sale", D["inv"]), ("Cars under $10,000", D["u10"]), ("Get pre-approved", D["finance"])])}</div>
</section>
"""
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": SITE, "url": BASE, "inLanguage": "en-US", "publisher": PUBLISHER},
          {"@context": "https://schema.org", **PUBLISHER},
          {"@context": "https://schema.org", "@type": "AutoDealer", "name": "Exoticar Auto Group", "url": D["home"],
           "telephone": PHONE, "address": {"@type": "PostalAddress", "streetAddress": "82-88 Essex St.",
                                           "addressLocality": "Paterson", "addressRegion": "NJ", "postalCode": "07501", "addressCountry": "US"}}]
    write("index.html", page("index.html", f"{SITE}: Used car buying guides and reviews for New Jersey",
                             "Plain-English used car buying guides, model reviews, NJ tax and fee explainers and a free out-the-door price calculator for drivers in Paterson and North Jersey.",
                             body, root=root, jsonld=ld))


def list_page(section, label, intro, items):
    root = "../"
    path = f"{section}/index.html"
    cards = "".join(card(p, root) for p in items)
    body = (f'<section class="pagehead"><div class="wrap">{crumbs(root, [(label, None)])}<h1>{esc(label)}</h1><p>{esc(intro)}</p></div></section>'
            f'<section class="band soft"><div class="wrap"><div class="grid">{cards}</div></div></section>'
            f'<section class="band"><div class="wrap">{dealer_box("Shopping for a used car in North Jersey?", "Exoticar Auto Group in Paterson has affordable used cars and financing for all credit levels.", [("See cars for sale", D["inv"]), ("Get pre-approved", D["finance"])])}</div></section>')
    write(path, page(path, title(label), intro, body, root=root, jsonld=crumbs_ld([(label, f"{section}/")])))


def static_pages():
    for rel, name in [("style.css", "style.css")]:
        shutil.copyfile(os.path.join(SRC, name), os.path.join(OUT, rel))
    from layout import logo_svg
    write("favicon.svg", logo_svg().replace('class="mark" ', 'xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"', ""))
    write(".nojekyll", "")
    write(f"{INDEXNOW_KEY}.txt", INDEXNOW_KEY)
    privacy = f"""<section class="pagehead"><div class="wrap">{crumbs('', [('Privacy', None)])}<h1>Privacy policy</h1><p>What this site collects, and what it doesn't.</p></div></section>
<div class="wrap article"><article class="prose">
<h2>The short version</h2><p>We don't ask for your name, email or phone number, there are no sign-up forms on this site, and we don't sell or share personal information.</p>
<h2>What gets collected</h2><ul><li><b>Hosting.</b> This site is hosted on GitHub Pages. Like any web host, GitHub may log basic technical data such as IP addresses to keep the service secure.</li>
<li><b>Fonts.</b> Pages load fonts from Google Fonts, which receives your IP address and browser details.</li>
<li><b>Tools.</b> The price calculator runs entirely in your browser. Nothing you type is sent anywhere.</li></ul>
<h2>Advertising and analytics</h2><p>We may add privacy-respecting analytics or ads (such as Google AdSense) in the future to cover costs. If we do, third parties may use cookies to show ads based on your visits to this and other sites, and this page will be updated to say so. You can opt out of personalized Google ads at <a href="https://adssettings.google.com/" rel="nofollow">Google Ads Settings</a>.</p>
<h2>Links to other sites</h2><p>Guides link to outside sources and to our publisher, Exoticar Auto Group. Those sites have their own privacy policies.</p>
<h2>Contact</h2><p>Questions about this policy: <a href="{D['contact']}">contact Exoticar Auto Group</a> or call {PHONE}.</p>
<p><i>Last updated December 21, 2026.</i></p>
</article></div>"""
    write("privacy.html", page("privacy.html", title("Privacy policy"), f"How {SITE} handles your data: no sign-ups, no tracking forms, and nothing sold.", privacy, root=""))
    # calculator
    with open(os.path.join(SRC, "calculator.html"), encoding="utf-8") as f:
        calc = f.read()
    root = "../"
    path = "tools/out-the-door-calculator.html"
    calc = calc.replace("{crumbs}", crumbs(root, [("Out-the-door calculator", None)]))
    calc = calc.replace("{dealer}", dealer_box("Found a car you like?", "Exoticar Auto Group in Paterson will give you an itemized out-the-door price on any car in stock, and can pre-approve you online.", [("See cars for sale", D["inv"]), ("Get pre-approved", D["finance"])]))
    calc = unlink_unpublished(calc)
    write(path, page(path, f"NJ out-the-door car price calculator (tax, title, registration) | {SITE}",
                     "Free New Jersey car price calculator: add 6.625% sales tax, MVC title and registration fees, dealer doc fee and trade-in, and estimate your monthly payment.",
                     calc, root=root, jsonld=[{"@context": "https://schema.org", "@type": "WebApplication", "name": "NJ out-the-door car price calculator",
                                               "applicationCategory": "FinanceApplication", "operatingSystem": "Any", "url": BASE + path,
                                               "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}},
                                              crumbs_ld([("Out-the-door calculator", path)])]))
    # about
    about = f"""<section class="pagehead"><div class="wrap">{crumbs('', [('About', None)])}<h1>About {SITE}</h1><p>Straight answers for people buying a used car in New Jersey.</p></div></section>
<div class="wrap article"><article class="prose">
<h2>Who we are</h2>
<p>{SITE} is published by <a href="{D['home']}">Exoticar Auto Group</a>, an independent used car dealer at {ADDRESS}. We sell cars every day, and we answer the same questions every day: how financing works with bad credit, what the MVC charges, which models hold up and what to check before you sign. This site is where we write those answers down.</p>
<h2>How we write</h2>
<ul>
<li>We explain things the way we would to a friend, without sales talk.</li>
<li>State fees and laws come from New Jersey's MVC, Division of Taxation and Division of Consumer Affairs, and we note the date we checked them.</li>
<li>Model reviews cover the downsides as well as the strengths, even for cars we sell.</li>
</ul>
<h2>Shop with us</h2>
<p>If a guide helped and you're ready to look at cars, <a href="{D['inv']}">see our current inventory</a>, <a href="{D['finance']}">apply for financing online</a> or <a href="{D['contact']}">get in touch</a>. You can reach the dealership at {PHONE}.</p>
</article><aside class="side"><div class="box"><h2>Exoticar Auto Group</h2><p>{ADDRESS}<br>{PHONE}</p><a class="rel" href="{D['directions']}">Driving directions</a><a class="rel" href="{D['contact']}">Contact</a></div></aside></div>"""
    write("about.html", page("about.html", f"About {SITE}", f"{SITE} is a used car buying resource for New Jersey drivers, published by Exoticar Auto Group in Paterson, NJ.", about, root=""))
    nf = f'<section class="pagehead"><div class="wrap"><h1>That page took a wrong turn.</h1><p>It may have moved. Try the <a href="/{REPO}/guides/" style="color:#fff">guides</a> or the <a href="/{REPO}/" style="color:#fff">home page</a>.</p></div></section>'
    write("404.html", page("404.html", f"Page not found | {SITE}", "Page not found.", nf, root=f"/{REPO}/"))


def sitemap():
    newest = max(p["date"] for p in LIVE.values())
    urls = [("", newest), ("guides/", newest), ("cars/", newest), ("tools/out-the-door-calculator.html", None), ("about.html", None), ("privacy.html", None)]
    urls += [(f"{p['section']}/{p['slug']}.html", p["date"]) for p in LIVE.values()]
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u, d in urls:
        xml.append(f"  <url><loc>{BASE}{u}</loc>" + (f"<lastmod>{d.isoformat()}</lastmod>" if d else "") + "</url>")
    xml.append("</urlset>")
    write("sitemap.xml", "\n".join(xml) + "\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /src/\n\nSitemap: {BASE}sitemap.xml\n")


def feed():
    from email.utils import format_datetime
    items = sorted(LIVE.values(), key=lambda p: p["date"], reverse=True)[:20]
    stamp = lambda d: format_datetime(dt.datetime(d.year, d.month, d.day, 9, tzinfo=ZoneInfo("America/New_York")))
    out = ['<?xml version="1.0" encoding="UTF-8"?>', '<rss version="2.0"><channel>',
           f"<title>{SITE}</title><link>{BASE}</link><description>Used car buying guides and reviews for New Jersey drivers.</description><language>en-us</language>"]
    for p in items:
        url = f"{BASE}{p['section']}/{p['slug']}.html"
        out.append(f"<item><title>{esc(p['title'])}</title><link>{url}</link><guid>{url}</guid><pubDate>{stamp(p['date'])}</pubDate><description>{esc(p['desc'])}</description></item>")
    out.append("</channel></rss>")
    write("feed.xml", "\n".join(out) + "\n")


def main():
    for d in ("guides", "cars", "tools"):
        shutil.rmtree(os.path.join(OUT, d), ignore_errors=True)
    for p in LIVE.values():
        article_page(p)
    index_page()
    list_page("guides", "Buying guides", "Financing, taxes and fees, paperwork and inspection tips for buying a used car in New Jersey.", live_guides)
    list_page("cars", "Used car reviews", "Honest reviews of popular used cars: what to look for, what goes wrong and who each one suits.", live_cars)
    static_pages()
    sitemap()
    feed()
    queued = sorted((p for p in ALL.values() if p["slug"] not in LIVE), key=lambda p: p["date"])
    print(f"Built {len(LIVE)} posts for {today}. {len(queued)} queued; next: " + (f"{queued[0]['slug']} on {queued[0]['date']}" if queued else "none"))


if __name__ == "__main__":
    main()
