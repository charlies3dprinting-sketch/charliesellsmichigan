#!/usr/bin/env python3
"""Assemble the site from src/ into two folders:
   docs/    - the live site (full HTML documents, lead forms on), served by GitHub Pages
   preview/ - the claude.ai preview (index without a document wrapper, lead forms in preview mode)

Pages come from two places:
   src/pages/**.html  - hand-written pages; a JSON comment at the top holds the title, description and so on.
                        src/pages/foo.html becomes /foo.html, src/pages/foo/index.html becomes /foo/
   pagegen.py         - the area and neighborhood guides, written as data and rendered from one template

Run: python3 build.py
"""
import datetime, json, re, shutil, subprocess
from pathlib import Path

import pagegen

ROOT = Path(__file__).parent
SRC = ROOT / "src"

# Once charliesellsmichigan.com's DNS points at GitHub Pages (A records to 185.199.108-111.153, CNAME www to
# charlies3dprinting-sketch.github.io), set this to "charliesellsmichigan.com". Canonical links, the sitemap and
# social previews then switch to the domain, and GitHub redirects the old github.io addresses to it.
CUSTOM_DOMAIN = "charliesellsmichigan.com"
GITHUB_URL = "https://charlies3dprinting-sketch.github.io/charliesellsmichigan/"
SITE_URL = f"https://{CUSTOM_DOMAIN}/" if CUSTOM_DOMAIN else GITHUB_URL

FORM_ENDPOINT = "https://formsubmit.co/ajax/youragentcharlie@gmail.com"
FONTS = "https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@600;700;800;900&family=Libre+Franklin:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap"
FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='12' fill='%23053B4B'/%3E"
           "%3Cpath d='M14 34 32 18l18 16M19 30v18h26V30' fill='none' stroke='%23B0C860' stroke-width='5' stroke-linejoin='round'/%3E%3C/svg%3E")
SCRIPTS = ["data.js", "config.js", "calc.js", "charts.js", "site.js"]
TODAY = datetime.date.today().isoformat()
# run gen_skyline.py first if you change the illustration; run gen_og.py after adding pages to make their share images

header = (SRC / "partials/header.html").read_text()
footer = (SRC / "partials/footer.html").read_text()
skyline = (SRC / "partials/skyline.svg").read_text()


def site_data():
    """Read window.SITE and window.TAXES from the asset files, so numbers live in one place."""
    js = ("global.window={};require('./assets/data.js');require('./assets/taxes.js');"
          "process.stdout.write(JSON.stringify({site:window.SITE,taxes:window.TAXES}))")
    out = subprocess.run(["node", "-e", js], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def hand_pages():
    """Every hand-written page under src/pages, as (output path, meta, content)."""
    pages = []
    for f in sorted((SRC / "pages").rglob("*.html")):
        rel = f.relative_to(SRC / "pages").as_posix()
        raw = f.read_text()
        m = re.match(r"\s*<!--(\{.*?\})-->\s*", raw, re.S)
        meta = json.loads(m.group(1))
        pages.append((rel, meta, raw[m.end():]))
    return pages


def url_for(path):
    """Public URL of an output path: index.html -> site root, foo/index.html -> foo/."""
    if path == "index.html":
        return SITE_URL
    if path.endswith("/index.html"):
        return SITE_URL + path[: -len("index.html")]
    return SITE_URL + path


def rel_root(path, meta=None):
    # The 404 page is served at whatever address was missing, so it links absolutely.
    if meta and meta.get("absolute"):
        return SITE_URL
    return "../" * path.count("/")


RELATIVE = re.compile(r'((?:href|src)=")(?!https?:|mailto:|tel:|sms:|#|data:|/|\{)')


def rebase(html, root):
    """Point relative links and assets at the site root for pages that live in a folder."""
    return RELATIVE.sub(lambda m: m.group(1) + root, html) if root else html


# GoDaddy's masked forwarding wraps the site in a frame with no mobile viewport, so phones lay it out
# 980px wide and shrink it. When that happens, this switches on the phone layout and scales it back up.
FRAMED_PHONE_JS = """<script>
(function () {
  function fit() {
    var d = document.documentElement, framed;
    try { framed = window.self !== window.top; } catch (e) { framed = true; }
    var w = window.innerWidth, sw = screen.width;
    if (framed && w >= 900 && sw && sw <= 600) {
      var z = w / sw;
      d.classList.add("fm"); d.style.zoom = z;
      d.style.setProperty("--fm-w", (w / z) + "px"); d.style.setProperty("--fm-h", (window.innerHeight / z) + "px");
    } else if (d.classList.contains("fm")) {
      d.classList.remove("fm"); d.style.zoom = "";
    }
  }
  fit(); window.addEventListener("resize", fit);
})();
</script>"""

FM_OVERRIDES = """
/* Framed-phone mode (see build.py): fixed sizes for values that normally scale with the viewport */
html.fm { --step-4: 2.4rem; --step-5: 3rem; }
html.fm .home-hero h1 { font-size: 2.8rem; }
html.fm .stat b { font-size: 2rem; }
html.fm .stats-row .stat b { font-size: 2.6rem; }
html.fm .promise blockquote { font-size: 1.9rem; }
html.fm .readout .big b { font-size: 3rem; }
html.fm .readout .pair .big b { font-size: 2.2rem; }
html.fm .skyline { height: 170px; }
html.fm .page-hero .skyline { height: 120px; }
html.fm dialog.book { width: calc(var(--fm-w) - 24px); max-height: calc(var(--fm-h) - 24px); }
"""


def framed_phone_css(css):
    """Repeat every phone-width @media (max-width) block under html.fm so the framed-phone mode gets the phone layout."""
    out = []
    for m in re.finditer(r"@media\s*\(max-width:\s*(\d+)px\)\s*\{", css):
        if int(m.group(1)) < 390:
            continue
        i, depth = m.end(), 1
        while depth:
            depth += {"{": 1, "}": -1}.get(css[i], 0)
            i += 1
        body = css[m.end():i - 1]
        for rule in re.finditer(r"([^{}]+)\{([^{}]*)\}", body):
            sels = []
            for sel in rule.group(1).split(","):
                sel = sel.strip()
                if not sel:
                    continue
                if sel in ("html", ":root"):
                    sels.append("html.fm")
                else:
                    sels.append("html.fm " + sel)
            out.append(", ".join(sels) + " {" + rule.group(2) + "}")
    return css + "\n/* ---- framed-phone mode, generated by build.py ---- */\n" + "\n".join(out) + "\n" + FM_OVERRIDES


def attr(s):
    return str(s).replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


# The agent, as structured data. Every page carries it so search engines tie the pages to one local business.
def agent_ld(site):
    areas = ["Ypsilanti", "Ypsilanti Township", "Ann Arbor", "Pittsfield Township", "Saline", "Dexter", "Chelsea", "Milan",
             "Belleville", "Superior Township", "Washtenaw County"]
    return {
        "@type": "RealEstateAgent",
        "@id": SITE_URL + "#charlie",
        "name": "Charlie Cook, REALTOR",
        "alternateName": "Charlie Sells Michigan",
        "url": SITE_URL,
        "image": SITE_URL + "assets/img/headshot.jpg",
        "logo": SITE_URL + "assets/img/hre-logo.png",
        "telephone": "+1-734-347-0870",
        "email": site["email"],
        "priceRange": "Free consultation",
        "address": {"@type": "PostalAddress", "streetAddress": "41800 Hayes Rd", "addressLocality": "Clinton Township",
                    "addressRegion": "MI", "postalCode": "48038", "addressCountry": "US"},
        "areaServed": [{"@type": "City" if "Township" not in a and "County" not in a else "AdministrativeArea",
                        "name": a + ", MI"} for a in areas],
        "parentOrganization": {"@type": "RealEstateAgent", "name": "Household Real Estate", "url": "https://householdrealestate.com/"},
        "knowsAbout": ["Home buying", "Home selling", "Rental property investing", "Mortgage lending", "Michigan property taxes"],
        "sameAs": [site["links"]["zillow"], site["links"]["facebook"], "https://householdrealestate.com/a/charliecook/"],
    }


def page_ld(path, meta, site):
    url = url_for(path)
    graph = [agent_ld(site)]
    graph.append({"@type": "WebPage", "@id": url, "url": url, "name": meta["title"], "description": meta["description"],
                  "inLanguage": "en-US", "isPartOf": {"@type": "WebSite", "@id": SITE_URL + "#site", "url": SITE_URL,
                                                       "name": "Charlie Sells Michigan"},
                  "about": {"@id": SITE_URL + "#charlie"}, "dateModified": meta.get("updated", TODAY),
                  "primaryImageOfPage": SITE_URL + "assets/og/" + meta.get("og", "home") + ".jpg"})
    crumbs = meta.get("crumbs")
    if crumbs:
        items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE_URL}]
        for i, (name, p) in enumerate(crumbs, start=2):
            items.append({"@type": "ListItem", "position": i, "name": name, "item": url_for(p)})
        graph.append({"@type": "BreadcrumbList", "itemListElement": items})
    if meta.get("article"):
        graph.append({"@type": "Article", "headline": meta.get("h1", meta["title"]), "description": meta["description"],
                      "author": {"@id": SITE_URL + "#charlie"}, "publisher": {"@id": SITE_URL + "#charlie"},
                      "datePublished": meta.get("published", TODAY), "dateModified": meta.get("updated", TODAY),
                      "mainEntityOfPage": url, "image": SITE_URL + "assets/og/" + meta.get("og", "home") + ".jpg"})
    if meta.get("faq"):
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}
            for q, a in meta["faq"]]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, separators=(",", ":")).replace("</", "<\\/")


def head_bits(path, meta, site):
    t, d = meta["title"], meta["description"]
    url = url_for(path)
    og = SITE_URL + "assets/og/" + meta.get("og", "home") + ".jpg"
    robots = '<meta name="robots" content="noindex">' if meta.get("noindex") else '<meta name="robots" content="index, follow, max-image-preview:large">'
    return f"""<title>{t}</title>
{FRAMED_PHONE_JS}
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{attr(d)}">
{robots}
<link rel="canonical" href="{url}">
<meta property="og:site_name" content="Charlie Sells Michigan">
<meta property="og:title" content="{attr(meta.get('og_title', t))}">
<meta property="og:description" content="{attr(d)}">
<meta property="og:type" content="{'article' if meta.get('article') else 'website'}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="geo.region" content="US-MI">
<meta name="geo.placename" content="Ypsilanti">
<meta name="theme-color" content="#053B4B">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="{rel_root(path, meta)}assets/site.css">
<script>window.ROOT = "{rel_root(path, meta)}";</script>
<script type="application/ld+json">{page_ld(path, meta, site)}</script>"""


def crumbs_html(meta):
    crumbs = meta.get("crumbs")
    if not crumbs:
        return ""
    parts = ['<a href="index.html">Home</a>']
    for name, p in crumbs[:-1]:
        parts.append(f'<a href="{p.replace("index.html", "") or "index.html"}">{name}</a>')
    parts.append(f'<span aria-current="page">{crumbs[-1][0]}</span>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + '<span aria-hidden="true">›</span>'.join(parts) + "</nav>"


def body(path, meta, content):
    h = header
    nav = meta.get("nav")
    if nav:
        h = h.replace(f'data-nav="{nav}"', f'data-nav="{nav}" aria-current="page"')
    f = (footer.replace("{{cta_title}}", meta["cta_title"])
               .replace("{{cta_text}}", meta["cta_text"])
               .replace("{{cta_topic}}", meta.get("cta_topic", "")))
    scripts = "\n".join(f'<script src="assets/{s}"></script>' for s in SCRIPTS + meta.get("scripts", []))
    content = content.replace("{{skyline}}", skyline).replace("{{crumbs}}", crumbs_html(meta))
    html = f"{h}\n{content}\n{f}\n{scripts}\n"
    return rebase(html, rel_root(path, meta))


def write_sitemap(out, pages):
    rows = []
    for path, meta, _ in pages:
        if meta.get("noindex"):
            continue
        pri = "1.0" if path == "index.html" else ("0.8" if meta.get("priority") == "high" else "0.6")
        rows.append(f"  <url><loc>{url_for(path)}</loc><lastmod>{meta.get('updated', TODAY)}</lastmod><priority>{pri}</priority></url>")
    (out / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                                     '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(rows) + "\n</urlset>\n")
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}sitemap.xml\n")


def build(out, live, pages, site):
    out = ROOT / out
    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(ROOT / "assets", out / "assets")
    css_path = out / "assets/site.css"
    css_path.write_text(framed_phone_css(css_path.read_text()))
    (out / "assets/config.js").write_text(
        "/* Generated by build.py */\nwindow.SITE_CONFIG = " + json.dumps({"live": live, "formEndpoint": FORM_ENDPOINT if live else ""}) + ";\n")
    for path, meta, content in pages:
        b = body(path, meta, content)
        target = out / path
        target.parent.mkdir(parents=True, exist_ok=True)
        if path == "index.html" and not live:
            html = head_bits(path, meta, site) + "\n" + b          # artifact wraps this in its own document
        else:
            html = (f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
                    f'<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
                    f"{head_bits(path, meta, site)}\n</head>\n<body>\n{b}</body>\n</html>\n")
        target.write_text(html)
    if live:
        if CUSTOM_DOMAIN:
            (out / "CNAME").write_text(CUSTOM_DOMAIN + "\n")
        (out / ".nojekyll").write_text("")
        write_sitemap(out, pages)
    print("built", out, len(pages), "pages")


def all_pages():
    data = site_data()
    pages = hand_pages() + pagegen.pages(data["site"], data["taxes"])
    paths = [p for p, _, _ in pages]
    dupes = {p for p in paths if paths.count(p) > 1}
    assert not dupes, f"two pages want the same address: {dupes}"
    return pages, data


if __name__ == "__main__":
    pages, data = all_pages()
    build("docs", True, pages, data["site"])
    build("preview", False, pages, data["site"])
