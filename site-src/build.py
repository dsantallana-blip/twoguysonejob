#!/usr/bin/env python3
"""Static site builder for twoguysonejob.com.

Netlify has no build command: run this locally, commit the output.

    python3 site-src/build.py            # build all pages + sitemap.xml
    python3 site-src/build.py --check    # build, then fail on validation errors

Each page lives in site-src/pages/*.html: a JSON front-matter block inside an
HTML comment, then the page body. Tokens available in bodies:

    {{crumbs}}            breadcrumb trail (from front matter "crumbs")
    {{quote_form}}        quote form, light background
    {{quote_form_dark}}   quote form, inside a dark .qbox
    {{cta:Heading|Text}}  orange call-to-action band
    {{trust}}             trust pills (insurance, HUB, SAM, free estimates)
    {{gallery:KEY|Heading}}  real project photos tagged KEY in site-src/photos.json;
                          renders NOTHING when no photo has that tag yet

Project photos: see seo/11-project-photos.md (add_photos.py optimizes and registers them).

FAQ structured data is generated ONLY from visible .faq-c blocks on the page,
so the markup always matches what visitors see.
"""
import html
import json
import pathlib
import re
import sys
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "site-src" / "pages"
PHOTOS = ROOT / "site-src" / "photos.json"
BASE = "https://twoguysonejob.com"
GA4_ID = "G-1VEKW4QYQM"
PHONE_DISPLAY = "210-827-2125"
PHONE_TEL = "+12108272125"
EMAIL = "dsantallana@twoguysonejob.org"
GBP_URL = "https://share.google/Is62tw3RyjiDjwjsA"
THUMBTACK = "https://www.thumbtack.com/tx/san-antonio/handyman/two-guys-one-job/service/453751895149928453"
INSURANCE = "$1M general liability insurance"
COI = "Certificate of insurance available on request"

HOUSTON_AREAS = [  # within ~20 miles (straight line) of ZIP 77063 — see seo/07-houston-local-strategy.md
    "Houston", "Bellaire", "West University Place", "Sugar Land", "Missouri City", "Stafford",
    "Jersey Village", "Katy", "Richmond", "Pearland", "Cypress", "Pasadena",
]
SA_AREAS = ["San Antonio", "New Braunfels", "Schertz", "Boerne", "Converse", "Universal City",
            "Live Oak", "Leon Valley", "Helotes"]

NAV = [
    ("/houston/", "Houston Assembly", "houston"),
    ("/demolition/", "Demolition", "demolition"),
    ("/junk-removal/", "Junk Removal", "junk"),
    ("/fencing-services/", "Fencing", "fencing"),
    ("/commercial/", "Commercial", "commercial"),
    ("/about/", "About", "about"),
    ("/faq/", "FAQ", "faq"),
]

BUSINESS = {
    "@type": "HomeAndConstructionBusiness",
    "@id": f"{BASE}/#business",
    "name": "Two Guys One Job LLC",
    "alternateName": "Two Guys One Job",
    "url": f"{BASE}/",
    "logo": f"{BASE}/assets/img/logo.jpg",
    "image": f"{BASE}/og-image.jpg",
    "telephone": PHONE_TEL,
    "email": EMAIL,
    "description": ("Owner-operated assembly and installation in Houston, and demolition, junk removal, "
                    "fencing and site clearing in San Antonio, TX. Insured with $1M general liability "
                    "coverage. TX HUB certified. SAM registered. Free estimates."),
    "foundingDate": "2021",
    "slogan": "2 Guys, 1 Job, 0 Worries",
    "address": {"@type": "PostalAddress", "addressLocality": "San Antonio", "addressRegion": "TX", "addressCountry": "US"},
    "areaServed": [{"@type": "City", "name": c, "containedInPlace": {"@type": "State", "name": "Texas"}}
                   for c in ["San Antonio", "Houston"]] + [
                   {"@type": "City", "name": c} for c in HOUSTON_AREAS[1:] + SA_AREAS[1:]],
    "sameAs": [THUMBTACK, "https://www.yelp.com/biz/two-guys-one-job-san-antonio",
               "https://www.homeadvisor.com/rated.TwoGuysOneJob.139925616.html"],
}

SERVICE_OPTIONS = {
    "Houston — assembly & installation": [
        "Playset / swing set assembly", "Gazebo assembly", "Pergola assembly", "Trampoline assembly",
        "Basketball hoop installation", "Furniture assembly", "Fitness equipment assembly",
        "TV mounting / handyman", "Commercial furniture or equipment installation", "Other assembly",
    ],
    "San Antonio — demolition & more": [
        "Demolition (shed, deck, interior, concrete)", "Junk / debris removal", "Fence installation or staining",
        "Site clearing", "Commercial / government project", "Assembly (San Antonio)",
    ],
    "Seasonal": ["Christmas light installation"],
}


def esc(s):
    return html.escape(s, quote=True)


def quote_form(dark=False):
    groups = "".join(
        f'<optgroup label="{esc(g)}">' + "".join(f"<option>{esc(o)}</option>" for o in opts) + "</optgroup>"
        for g, opts in SERVICE_OPTIONS.items())
    form = f'''<form name="quote" method="POST" action="/thank-you/" data-netlify="true" netlify-honeypot="company_website" novalidate>
  <input type="hidden" name="form-name" value="quote">
  <input type="hidden" name="source_page" value="">
  <div class="hp-field" aria-hidden="true"><label>Leave this empty <input name="company_website" tabindex="-1" autocomplete="off"></label></div>
  <div style="display:flex;flex-direction:column;gap:16px">
  <div class="form-grid fgroup">
    <div><label class="fl" for="q-name-{{id}}">Your name <span class="req">*</span></label><input id="q-name-{{id}}" type="text" name="name" autocomplete="name" required></div>
    <div><label class="fl" for="q-phone-{{id}}">Phone <span class="req">*</span></label><input id="q-phone-{{id}}" type="tel" name="phone" autocomplete="tel" inputmode="tel" required></div>
  </div>
  <div class="form-grid fgroup">
    <div><label class="fl" for="q-email-{{id}}">Email</label><input id="q-email-{{id}}" type="email" name="email" autocomplete="email"></div>
    <div><label class="fl" for="q-zip-{{id}}">Job ZIP code <span class="req">*</span></label><input id="q-zip-{{id}}" type="text" name="zip" inputmode="numeric" autocomplete="postal-code" pattern="[0-9]{{5}}" maxlength="5" required></div>
  </div>
  <div class="form-grid fgroup">
    <div><label class="fl" for="q-market-{{id}}">Area <span class="req">*</span></label><select id="q-market-{{id}}" name="market" required>
      <option value="">Select area</option><option>Houston area</option><option>San Antonio area</option><option>Other / not sure</option></select></div>
    <div><label class="fl" for="q-service-{{id}}">Service needed <span class="req">*</span></label><select id="q-service-{{id}}" name="service" required>
      <option value="">Select service</option>{groups}<option>Other</option></select></div>
  </div>
  <div class="form-grid fgroup">
    <div><label class="fl" for="q-brand-{{id}}">Brand / model (assembly jobs)</label><input id="q-brand-{{id}}" type="text" name="brand_model" placeholder="e.g. Backyard Discovery, Gorilla, KidKraft"></div>
    <div><label class="fl" for="q-timing-{{id}}">When do you need it?</label><select id="q-timing-{{id}}" name="timing">
      <option value="">Select timing</option><option>As soon as possible</option><option>This week</option><option>Next week</option><option>This month</option><option>Just getting a price</option></select></div>
  </div>
  <div class="fgroup"><label class="fl" for="q-msg-{{id}}">Job details</label>
    <textarea id="q-msg-{{id}}" name="message" rows="4" placeholder="What needs to be built or removed? Size, surface (grass, concrete, pavers), access, anything that helps us quote."></textarea></div>
  <div class="phint fgroup">📷 <span><strong>Photos = faster quote.</strong> After you send this, text photos to <a href="tel:{PHONE_TEL}" data-loc="form_hint"><strong style="color:var(--accent)">{PHONE_DISPLAY}</strong></a>.</span></div>
  <div class="fstatus" role="status" aria-live="polite"></div>
  <button type="submit" class="btn-sub">Send My Quote Request →</button>
  <p class="fnote fgroup">Free estimates · No obligation · {INSURANCE} (certificate on request) · We never share your information.</p>
  </div>
</form>'''
    form = form.replace("{{id}}", "{id}")
    if dark:
        return '<div class="qbox"><div class="qlabel">Get Your Free Quote</div>' + form + "</div>"
    return form


def cta(heading, text):
    return f'''<div class="sec bg-acc"><div class="cta-sec">
  <h2 class="cta-h">{heading}</h2><p class="cta-p">{text}</p>
  <div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap">
    <a href="/request-a-quote/" class="btn-wh">Get Your Free Quote →</a>
    <a href="tel:{PHONE_TEL}" class="btn-owh" data-loc="cta_band">📞 {PHONE_DISPLAY}</a>
  </div>
</div></div>'''


TRUST = ('<div class="trust-row"><span>✓ Insured — $1M general liability</span><span>✓ TX HUB certified</span>'
         '<span>✓ Certificate of insurance on request</span><span>✓ SAM registered</span><span>✓ Free estimates</span><span>✓ Owner-operated since 2021</span></div>')


def load_photos():
    if not PHOTOS.exists():
        return []
    return json.loads(PHOTOS.read_text(encoding="utf-8"))["photos"]


def gallery(key, heading):
    """Section of real project photos tagged `key`; empty string if there are none."""
    items = [p for p in load_photos() if key in p.get("tags", [])]
    if not items:
        return ""
    figs = []
    for p in items:
        src = "/assets/img/projects/" + p["file"]
        cap = esc(p["caption"]) + (f' <span class="pcity">{esc(p["city"])}</span>' if p.get("city") else "")
        figs.append(f'<figure class="pfig"><button class="gbtn" data-lb="{src}" data-label="{esc(p["caption"])}">'
                    f'<img src="{src}" alt="{esc(p["alt"])}" width="{p["width"]}" height="{p["height"]}" loading="lazy" decoding="async"></button>'
                    f'<figcaption>{cap}</figcaption></figure>')
    return (f'<div class="sec bg-fog"><div class="sec-in"><div class="tc mb32"><div class="slabel"><div class="ln"></div>'
            f'<span>Real Projects</span></div><h2 class="st" style="color:var(--black)">{esc(heading)}</h2>'
            f'<p style="color:var(--ash);margin-top:8px">Photos of our own completed jobs.</p></div>'
            f'<div class="pgallery">{"".join(figs)}</div></div></div>')


def crumbs_html(crumbs):
    parts = []
    for i, (name, href) in enumerate(crumbs):
        if href and i < len(crumbs) - 1:
            parts.append(f'<a href="{href}">{esc(name)}</a>')
        else:
            parts.append(f'<span aria-current="page">{esc(name)}</span>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + '<span aria-hidden="true">›</span>'.join(parts) + "</nav>"


def faq_schema(body, url):
    qa = re.findall(r'<div class="faq-q">(.*?)</div>\s*<div class="faq-a">(.*?)</div>', body, re.S)
    if not qa:
        return None
    strip = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()
    return {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
        {"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in qa]}


def render(meta, body):
    path = meta["path"]
    url = BASE + path
    title = meta["title"]
    desc = meta["description"]
    noindex = meta.get("noindex", False)
    active = meta.get("nav", "")
    form_n = [0]

    def next_form(dark):
        form_n[0] += 1
        return quote_form(dark).replace("{id}", str(form_n[0]))

    body = body.replace("{{crumbs}}", crumbs_html(meta.get("crumbs", [])) if meta.get("crumbs") else "")
    body = re.sub(r"\{\{quote_form_dark\}\}", lambda m: next_form(True), body)
    body = re.sub(r"\{\{quote_form\}\}", lambda m: next_form(False), body)
    body = re.sub(r"\{\{cta:(.*?)\|(.*?)\}\}", lambda m: cta(m.group(1), m.group(2)), body)
    body = body.replace("{{trust}}", TRUST)
    body = re.sub(r"\{\{gallery:([a-z0-9-]+)\|(.*?)\}\}", lambda m: gallery(m.group(1), m.group(2)), body)

    graph = [BUSINESS, {
        "@type": "WebSite", "@id": f"{BASE}/#website", "url": f"{BASE}/", "name": "Two Guys One Job",
        "publisher": {"@id": f"{BASE}/#business"}}]
    page = {"@type": meta.get("page_type", "WebPage"), "@id": url + "#webpage", "url": url, "name": title,
            "description": desc, "isPartOf": {"@id": f"{BASE}/#website"}, "about": {"@id": f"{BASE}/#business"},
            "inLanguage": "en-US"}
    if meta.get("crumbs"):
        bc = {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, **({"item": BASE + h} if h else {"item": url})}
            for i, (n, h) in enumerate(meta["crumbs"])]}
        page["breadcrumb"] = {"@id": url + "#breadcrumb"}
        graph.append(bc)
    graph.append(page)
    if meta.get("service"):
        s = meta["service"]
        areas = HOUSTON_AREAS if s.get("market") == "houston" else SA_AREAS if s.get("market") == "san-antonio" else HOUSTON_AREAS + SA_AREAS
        graph.append({"@type": "Service", "@id": url + "#service", "name": s["name"], "serviceType": s["type"],
                      "description": desc, "url": url, "provider": {"@id": f"{BASE}/#business"},
                      "areaServed": [{"@type": "City", "name": a} for a in areas]})
    if not noindex:
        fs = faq_schema(body, url)
        if fs:
            graph.append(fs)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)

    nav_links = "\n      ".join(
        f'<a href="{h}"{" aria-current=\"page\"" if k == active else ""}>{n}</a>' for h, n, k in NAV)
    mob_links = "\n    ".join(f'<a href="{h}">{n}</a>' for h, n, k in NAV)
    robots = "noindex, follow" if noindex else "index, follow, max-image-preview:large"
    og_img = BASE + meta.get("og_image", "/og-image.jpg")
    group = meta.get("content_group", "other")

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
{"" if noindex else f'<link rel="canonical" href="{url}">'}
<meta name="theme-color" content="#D4691E">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Two Guys One Job LLC">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="{esc(meta.get('og_title', title))}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Two Guys One Job — assembly and installation in Houston, demolition and more in San Antonio">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(meta.get('og_title', title))}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{og_img}">
<link rel="icon" href="/assets/img/logo.webp" type="image/webp">
<link rel="apple-touch-icon" href="/assets/img/logo.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Fraunces:ital,wght@0,700;1,600&display=swap" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Fraunces:ital,wght@0,700;1,600&display=swap"></noscript>
<link rel="stylesheet" href="/assets/css/site.css">
<!-- Google Analytics 4 (gtag.js). GTM-NGCGFXXV only wraps this same GA4 ID, so it is NOT installed: one tag = no double counting. -->
<script async src="https://www.googletagmanager.com/gtag/js?id={GA4_ID}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{GA4_ID}',{{content_group:'{group}'}});</script>
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
<a class="skip-link" href="#main-content">Skip to main content</a>
<header role="banner">
<nav aria-label="Main navigation">
  <div class="nav-inner">
    <a class="nav-logo" href="/">
      <img src="/assets/img/logo.webp" alt="Two Guys One Job LLC logo" width="52" height="52">
      <div><div class="logo-name">Two Guys One Job</div><div class="logo-sub">Houston · San Antonio</div></div>
    </a>
    <div class="nav-links">
      {nav_links}
      <a href="tel:{PHONE_TEL}" class="nav-cta" data-copy data-loc="header">📞 {PHONE_DISPLAY}</a>
    </div>
    <button class="hamburger" aria-label="Open menu" aria-expanded="false" aria-controls="mm" id="menu-btn"><span></span><span></span><span></span></button>
  </div>
  <div class="mob-menu" id="mm">
    {mob_links}
    <a href="/request-a-quote/">Get a Free Quote</a>
    <a href="tel:{PHONE_TEL}" class="mob-cta" data-loc="mobile_menu">📞 Call / Text {PHONE_DISPLAY}</a>
  </div>
</nav>
</header>
<div class="sticky-cta">
  <a href="tel:{PHONE_TEL}" class="scall" aria-label="Call Two Guys One Job">📞 Call Now</a>
  <a href="/request-a-quote/" class="squote" aria-label="Get a free quote">📋 Free Quote</a>
</div>
<main id="main-content">
{body.strip()}
</main>
<footer>
  <div class="fin">
    <div>
      <div class="flogo"><img src="/assets/img/logo.webp" alt="" width="44" height="44" loading="lazy"><div class="fbn">Two Guys One Job LLC</div></div>
      <p class="fdesc">Owner-operated assembly and installation in Houston. Demolition, junk removal, fencing and site clearing in San Antonio. Insured with {INSURANCE}.</p>
      <div class="hub-badge">✓ TX HUB Certified</div> <div class="hub-badge">✓ SAM Registered</div>
      <div class="fphone"><a href="tel:{PHONE_TEL}" data-loc="footer">{PHONE_DISPLAY}</a></div>
      <div class="femail"><a href="mailto:{EMAIL}" data-loc="footer">{EMAIL}</a></div>
    </div>
    <div>
      <div class="fct">Houston Assembly</div>
      <a href="/houston/playset-assembly/" class="fl2">Playset &amp; Swing Set Assembly</a>
      <a href="/houston/gazebo-pergola-assembly/" class="fl2">Gazebo &amp; Pergola Assembly</a>
      <a href="/houston/trampoline-assembly/" class="fl2">Trampoline Assembly</a>
      <a href="/houston/basketball-hoop-installation/" class="fl2">Basketball Hoop Installation</a>
      <a href="/houston/furniture-assembly/" class="fl2">Furniture Assembly</a>
      <a href="/houston/fitness-equipment-assembly/" class="fl2">Fitness Equipment Assembly</a>
      <a href="/houston/handyman-services/" class="fl2">Handyman &amp; TV Mounting</a>
      <a href="/houston/commercial-installation/" class="fl2">Commercial Installation</a>
    </div>
    <div>
      <div class="fct">San Antonio Services</div>
      <a href="/demolition/" class="fl2">Demolition</a>
      <a href="/junk-removal/" class="fl2">Junk &amp; Debris Removal</a>
      <a href="/fencing-services/" class="fl2">Fencing &amp; Staining</a>
      <a href="/site-clearing/" class="fl2">Site Clearing</a>
      <a href="/commercial/" class="fl2">Commercial &amp; Government</a>
    </div>
    <div>
      <div class="fct">Company</div>
      <a href="/about/" class="fl2">About Us</a>
      <a href="/faq/" class="fl2">FAQ</a>
      <a href="/request-a-quote/" class="fl2">Get a Quote</a>
      <a href="{GBP_URL}" class="fl2" rel="noopener" target="_blank">Google Business Profile</a>
      <a href="{THUMBTACK}" class="fl2" rel="noopener" target="_blank">Reviews on Thumbtack</a>
    </div>
  </div>
  <div class="fbot">
    <span>© <span id="yr">{date.today().year}</span> Two Guys One Job LLC · Houston &amp; San Antonio, TX · Est. 2021</span>
    <span>Insured ($1M general liability; COI on request) · TX HUB Certified · SAM Registered · Minority-Owned</span>
  </div>
</footer>
<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Photo viewer">
  <button class="lightbox-close" aria-label="Close photo viewer">×</button>
  <div class="lightbox-imgs"><img id="lb-img1" src="data:," alt=""><img id="lb-img2" src="data:," alt="" style="display:none"></div>
  <div class="lightbox-label" id="lb-label"></div>
</div>
<script src="/assets/js/site.js" defer></script>
</body>
</html>
'''


def out_file(path):
    if path.endswith(".html"):
        return ROOT / path.lstrip("/")
    rel = path.strip("/")
    return ROOT / (rel + "/index.html" if rel else "index.html")


def load_pages():
    pages = []
    for f in sorted(SRC.glob("*.html")):
        txt = f.read_text(encoding="utf-8")
        m = re.match(r"\s*<!--(.*?)-->(.*)", txt, re.S)
        if not m:
            sys.exit(f"{f.name}: missing front matter")
        meta = json.loads(m.group(1))
        pages.append((f.name, meta, m.group(2)))
    return pages


def validate(built):
    errors = []
    paths = {m["path"] for _, m, _ in built}
    static = {"/request-a-quote/", "/thank-you/"}
    for p in load_photos():
        for k in ("file", "alt", "caption", "width", "height", "tags"):
            if not p.get(k):
                errors.append(f"photos.json: {p.get('file')} missing {k}")
        if not (ROOT / "assets/img/projects" / p.get("file", "")).exists():
            errors.append(f"photos.json: file not found {p.get('file')}")
    for name, meta, html_out in built:
        t, d = meta["title"], meta["description"]
        if not (20 <= len(t) <= 65):
            errors.append(f"{name}: title length {len(t)}")
        if not (70 <= len(d) <= 160):
            errors.append(f"{name}: description length {len(d)}")
        if html_out.count("<h1") != 1:
            errors.append(f"{name}: {html_out.count('<h1')} h1 tags")
        for href in re.findall(r'href="(/[^"#?]*)', html_out):
            if href.startswith("/assets/") or href in ("/og-image.jpg",):
                if not (ROOT / href.lstrip("/")).exists():
                    errors.append(f"{name}: missing asset {href}")
                continue
            if href not in paths | static:
                errors.append(f"{name}: broken internal link {href}")
        for src in re.findall(r'src="(/[^"]+)"', html_out):
            if not (ROOT / src.lstrip("/")).exists():
                errors.append(f"{name}: missing image {src}")
        if "{{" in html_out or "{PHONE}" in html_out or "{EMAIL}" in html_out:
            errors.append(f"{name}: unreplaced template token")
        m = re.search(r'<script type="application/ld\+json">(.*?)</script>', html_out, re.S)
        json.loads(m.group(1))
    titles = [m["title"] for _, m, _ in built]
    for t in set(titles):
        if titles.count(t) > 1:
            errors.append(f"duplicate title: {t}")
    return errors


def write_sitemap(built):
    today = date.today().isoformat()
    urls = sorted((m["path"] for _, m, _ in built if not m.get("noindex")), key=lambda p: (p != "/", p))
    body = "\n".join(f"  <url>\n    <loc>{BASE}{p}</loc>\n    <lastmod>{today}</lastmod>\n  </url>" for p in urls)
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                                       '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                       f"{body}\n</urlset>\n", encoding="utf-8")
    return len(urls)


def main():
    built = []
    for name, meta, body in load_pages():
        out = render(meta, body)
        f = out_file(meta["path"])
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(out, encoding="utf-8")
        built.append((name, meta, out))
    n = write_sitemap(built)
    print(f"built {len(built)} pages; sitemap.xml has {n} URLs")
    errs = validate(built)
    for e in errs:
        print("ERROR", e)
    if errs and "--check" in sys.argv:
        sys.exit(1)


if __name__ == "__main__":
    main()
