"""Area, neighborhood and hub pages, written as data and rendered from one template.

Numbers come from assets/data.js (medians, rates) and assets/taxes.js (millage), so updating those files updates
every page on the next build. In the text, tokens in double brackets are filled in at build time:
  [[median]]                 the area's median sale price
  [[mills:ID]]               homestead mills for a row in taxes.js      [[nmills:ID]]  non-homestead mills
  [[tax:ID:PRICE]]           estimated yearly homestead tax at PRICE    [[ntax:ID:PRICE]] same, non-homestead
  [[taxdiff:ID1:ID2:PRICE]]  yearly homestead difference between two rows at PRICE ("median" works as a PRICE)
"""
import html
import json
import re

from content_areas import AREAS
from content_guides import GUIDES, LEGIS
from content_spots import SPOTS

E = html.escape
UPDATED = "2026-12-01"
UPDATED_LABEL = "December 2026"


def money(n):
    return "${:,.0f}".format(round(n))


def round10(n):
    return round(n / 10) * 10


class Ctx:
    def __init__(self, site, taxes):
        self.site, self.taxes = site, taxes
        self.rows = {r["id"]: r for r in taxes["rows"]}
        self.areas = {a["id"]: a for a in site["areas"]}
        self.sev = taxes["sevPct"] / 100
        self.extra = {}   # page-level tokens such as [[ratetable]], set by the guide renderer

    def tax(self, row_id, price, non=False):
        r = self.rows[row_id]
        return price * self.sev * (r["non"] if non else r["pre"]) / 1000

    def fill(self, text, median=None):
        def price(p):
            return median if p == "median" else float(p)

        def rep(m):
            parts = m.group(1).split(":")
            k = parts[0]
            if k == "median":
                return money(median)
            if k == "mills":
                return "{:.2f}".format(self.rows[parts[1]]["pre"])
            if k == "nmills":
                return "{:.2f}".format(self.rows[parts[1]]["non"])
            if k == "tax":
                return money(round10(self.tax(parts[1], price(parts[2]))))
            if k == "ntax":
                return money(round10(self.tax(parts[1], price(parts[2]), non=True)))
            if k == "prem":
                return money(round10(self.tax(parts[1], price(parts[2]), non=True) - self.tax(parts[1], price(parts[2]))))
            if k in self.extra:
                return self.extra[k]
            if k == "taxdiff":
                return money(round10(abs(self.tax(parts[1], price(parts[3])) - self.tax(parts[2], price(parts[3])))))
            raise KeyError(m.group(0))
        return re.sub(r"\[\[([^\]]+)\]\]", rep, text)


CHECK_SVG = ('<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="21" fill="none" stroke="currentColor" stroke-width="3"/>'
             '<path d="m14 25 7 7 13-15" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')

PRICE_STEPS = [150000, 200000, 250000, 300000, 350000, 400000, 450000, 500000, 600000, 700000, 800000, 1000000, 1500000]


def alert_card(area, median=None, uid="la", heading=None, blurb=None):
    """Listing-alert lead form. Charlie turns each request into a FlexMLS saved search."""
    pick = next((p for p in PRICE_STEPS if median and p >= median * 1.1), 500000)
    opts = "".join(f'<option value="{money(p)}"{" selected" if p == pick else ""}>{money(p)}</option>' for p in PRICE_STEPS)
    opts += '<option value="No max">No max</option>'
    heading = heading or f"New {area} listings, by email"
    blurb = blurb or (f"I'll set up an MLS search that emails you new {area} listings the day they go active, "
                      "with the price history and taxes I'd want to see. Change it or stop it anytime.")
    return f"""<div class="lead-card" id="alerts">
  <h2>{heading}</h2>
  <p>{blurb}</p>
  <form data-lead="Listing alerts" data-subject="Listing alert request" novalidate>
    <input type="hidden" name="area" value="{E(area)}">
    <div class="field"><label for="{uid}-name">Name</label><div class="input"><input id="{uid}-name" name="name" autocomplete="name"></div></div>
    <div class="field"><label for="{uid}-email">Email</label><div class="input"><input id="{uid}-email" name="email" type="email" autocomplete="email"></div></div>
    <div class="field"><label for="{uid}-phone">Phone (optional)</label><div class="input"><input id="{uid}-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel"></div></div>
    <div class="fields">
      <div class="field"><label for="{uid}-max">Price up to</label><div class="input"><select id="{uid}-max" name="max_price">{opts}</select></div></div>
      <div class="field"><label for="{uid}-beds">Bedrooms</label><div class="input"><select id="{uid}-beds" name="beds"><option>1+</option><option selected>2+</option><option>3+</option><option>4+</option></select></div></div>
    </div>
    <div class="field"><span class="lbl">Type</span><div class="chips">
      <label><input type="checkbox" name="type" value="House" checked><span>House</span></label>
      <label><input type="checkbox" name="type" value="Condo/townhome"><span>Condo</span></label>
      <label><input type="checkbox" name="type" value="Multi-unit"><span>2–4 units</span></label>
    </div></div>
    <p class="lead-err" role="alert"></p>
    <button class="btn btn-green" type="submit">Send me listings</button>
    <p class="fine">No auto-dialer and no spam. Charlie sets these up himself.</p>
  </form>
  <div class="lead-done" hidden tabindex="-1">
    {CHECK_SVG}
    <h3>You're on the list</h3>
    <p>Charlie will build your {E(area)} search and email you to confirm it, usually the same day.</p>
    <p class="note lead-preview" hidden>Preview mode: on the live site this goes straight to Charlie's inbox.</p>
  </div>
</div>"""


def value_card(area):
    return f"""<div class="mini-card">
  <h3>Selling in {area}?</h3>
  <p>Get a value range built from recent {area} sales and a net sheet with Michigan transfer tax and title costs.</p>
  <a class="btn btn-ink btn-sm" href="sell.html#value">What's my home worth?</a>
</div>"""


def byline():
    return f"""<div class="byline"><img src="assets/img/headshot.jpg" alt="" width="44" height="44" loading="lazy">
<span>By <b>Charlie Cook</b>, REALTOR® with Household Real Estate and licensed loan originator · Updated {UPDATED_LABEL}</span></div>"""


def toc(items):
    lis = "".join(f'<li><a href="#{i}">{E(t)}</a></li>' for i, t in items)
    return f'<nav class="toc" aria-label="On this page"><b>On this page</b><ol>{lis}</ol></nav>'


def faq_html(faqs, title):
    det = "".join(f"<details{' open' if i == 0 else ''}><summary>{E(q)}</summary><p>{a}</p></details>" for i, (q, a) in enumerate(faqs))
    return f'<section class="faq-sec" aria-labelledby="faq"><h2 id="faq">{title}</h2><div class="faq">{det}</div></section>'


def sources_html(srcs, sev=47):
    lis = "".join(f'<li><a href="{E(u)}" target="_blank" rel="noopener">{E(l)}</a></li>' for l, u in srcs)
    return (f'<div class="sources"><b>Sources</b><ul>{lis}</ul><p class="updated">Market figures are for the periods shown. '
            f'Tax estimates use 2025 millage and assume taxable value resets to about {sev}% of the price the year after a sale; your bill will differ.</p></div>')


def tax_table(ctx, row_ids, price, caption):
    rows = []
    for rid in row_ids:
        r = ctx.rows[rid]
        rows.append(f"<tr><td>{E(r['unit'])}<small>{E(r['school'])}</small></td><td>{r['pre']:.2f}</td>"
                    f"<td>{money(round10(ctx.tax(rid, price)))}</td><td>{r['non']:.2f}</td><td>{money(round10(ctx.tax(rid, price, True)))}</td></tr>")
    return f"""<div class="tbl-wrap"><table class="tbl">
<caption class="visually-hidden">{E(caption)}</caption>
<thead><tr><th>Where the house is</th><th>Homestead mills</th><th>Yearly tax, homestead</th><th>Rental mills</th><th>Yearly tax, rental</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table></div>
<p class="tbl-note">Estimated taxes the year after you buy a {money(price)} home: about {ctx.taxes['sevPct']}% of the price times the 2025 millage. Homestead means it's your primary residence (you file Michigan's Principal Residence Exemption); rentals and second homes pay the rental rate. <a href="property-tax-calculator/?place={row_ids[0]}&amp;price={round(price)}#calculator">Run your own numbers</a>.</p>"""


COMMUTE_LABELS = [("a2", "Downtown Ann Arbor, U-M and Michigan Medicine"), ("emu", "EMU and downtown Ypsilanti"),
                  ("dtw", "Detroit Metro Airport (DTW)"), ("det", "Downtown Detroit")]


def commute_table(c):
    rows = "".join(f"<tr><td>{E(label)}</td><td>about {c[k]} min</td></tr>" for k, label in COMMUTE_LABELS if k in c)
    return f"""<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Drive to</th><th>Typical time</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="tbl-note">Rough drive times outside rush hour, from the middle of the area. Check your own route at the time you'd drive it.</p>"""


def nearby_cards(ctx, ids, current):
    out = []
    for aid in ids:
        if aid == current:
            continue
        a = AREAS_BY_ID.get(aid) or SPOTS_BY_ID.get(aid) or GUIDES_BY_ID.get(aid)
        if not a:
            continue
        sa = ctx.areas.get(a.get("data_id", ""))
        fig = f'<span class="fig">{money(sa["median"])} median</span>' if sa else ""
        out.append(f'<a class="card-link" href="{a["slug"]}/"><b>{E(a["name"])}</b>{fig}<span>{E(a["card"])}</span><em>Read the guide</em></a>')
    return '<div class="cards">' + "".join(out) + "</div>"


AREAS_BY_ID = {a["slug"]: a for a in AREAS}
SPOTS_BY_ID = {s["slug"]: s for s in SPOTS}
GUIDES_BY_ID = {g["slug"]: g for g in GUIDES}


def area_page(ctx, a):
    sa = ctx.areas[a["data_id"]]
    median = sa["median"]
    main_row = a["tax_rows"][0]
    yoy = sa.get("yoy")
    yoy_txt = "flat" if yoy == 0 else (("+" if yoy > 0 else "−") + f"{abs(yoy):.1f}%") if yoy is not None else "—"
    f = lambda t: ctx.fill(t, median)
    sections = a["sections"]
    toc_items = [(s["id"], s["toc"]) for s in sections] + [("taxes", "Property taxes"), ("schools", "Schools"),
                                                            ("commute", "Getting around"), ("faq", "Questions")]
    body = []
    for s in sections:
        body.append(f'<h2 id="{s["id"]}">{E(s["h2"])}</h2>' + f(s["html"]))
        if s["id"] == a.get("market_after", ""):
            body.append(market_block(ctx, a, sa))
    tax_rows = a["tax_rows"]
    body.append(f'<h2 id="taxes">Property taxes in {E(a["name"])}</h2>' + f(a["taxes_html"]) +
                tax_table(ctx, tax_rows, median, f"Property tax estimates for {a['name']}"))
    body.append(f'<h2 id="schools">Schools</h2>' + f(a["schools_html"]) +
                '<p>School boundaries don\'t follow city and township lines, so confirm any address with the district before you count on a school. '
                'The state\'s <a href="https://www.mischooldata.org/" target="_blank" rel="noopener">MI School Data</a> site has enrollment, test results and spending for every district.</p>')
    body.append(f'<h2 id="commute">Getting around</h2>' + f(a["commute_html"]) + commute_table(a["commute"]))
    body.append('<div class="take"><h3><img src="assets/img/headshot.jpg" alt="" width="34" height="34" loading="lazy">Charlie\'s take</h3>' + f(a["take_html"]) + "</div>")
    body.append(faq_html([(q, f(ans)) for q, ans in a["faqs"]], f"Questions about {E(a['name'])}"))
    counties = {ctx.rows[rid]["county"] for rid in a["tax_rows"]}
    tax_srcs = [x for x in ctx.taxes["sources"] if any(c in x["label"] for c in counties)]
    body.append(sources_html(a["sources"] + [(x["label"], x["url"]) for x in tax_srcs], ctx.taxes["sevPct"]))

    content = f"""<main id="main">
  <section class="page-hero">
    <div class="wrap">
      {{{{crumbs}}}}
      <span class="kicker">{E(a['kicker'])}</span>
      <h1>{E(a['h1'])}</h1>
      <p class="lede">{f(a['lede'])}</p>
      <div class="hero-facts">
        <div><b>{money(median)}</b><span>median sale price, {E(sa['period'])}</span></div>
        <div><b>{yoy_txt}</b><span>change from a year earlier ({E(sa['source'])})</span></div>
        <div><b>{ctx.rows[main_row]['pre']:.1f}</b><span>homestead mills, {E(ctx.rows[main_row]['unit'])}</span></div>
        <div><b>{money(round10(ctx.tax(main_row, median)))}</b><span>est. yearly taxes on a median-priced home after a sale</span></div>
      </div>
      <div class="hero-actions">
        <a class="btn btn-green" href="#alerts">Get new {E(a['name'])} listings</a>
        <a class="btn btn-ghost" href="sell.html#value">What's my home worth?</a>
      </div>
    </div>
    {{{{skyline}}}}
  </section>
  <section class="section">
    <div class="wrap guide">
      <article class="prose">
        {byline()}
        {f(a['intro'])}
        {''.join(body)}
      </article>
      <aside class="guide-aside">
        {toc(toc_items)}
        {value_card(a['name'])}
        {alert_card(a['name'], median)}
      </aside>
    </div>
  </section>
  <section class="section" aria-labelledby="nearby">
    <div class="wrap">
      <div class="section-head"><h2 id="nearby">Compare nearby</h2><p>Same budget, different trade-offs. Every guide uses the same tax math so you can line them up.</p></div>
      {nearby_cards(ctx, a['nearby'], a['slug'])}
      <p style="margin-top:20px"><a class="btn btn-line" href="neighborhoods/">See every area side by side</a></p>
    </div>
  </section>
</main>"""
    meta = {
        "title": a["title"], "description": a["description"], "nav": "areas", "scripts": ["area.js"],
        "cta_title": a.get("cta_title", f"Want to see {a['name']} in person?"),
        "cta_text": a.get("cta_text", "I'll drive you through the streets that fit your budget and show you what the taxes, the commute and the houses really look like. No pressure, no obligation."),
        "cta_topic": "Buying", "crumbs": [["Neighborhoods", "neighborhoods/index.html"], [a["name"], a["slug"] + "/index.html"]],
        "faq": [(q, f(ans)) for q, ans in a["faqs"]], "article": True, "h1": a["h1"], "og": a["slug"],
        "og_title": a.get("og_title", a["h1"]), "updated": UPDATED, "published": UPDATED, "priority": "high",
    }
    return (a["slug"] + "/index.html", meta, content)


def market_block(ctx, a, sa):
    median = sa["median"]
    extra = a.get("market_extra", "")
    return f"""<div class="fact-grid">
  <div class="fact"><span>Median sale price</span><b>{money(median)}</b><p>{E(sa['period'])}, {E(sa['source'])}</p></div>
  <div class="fact"><span>Cash to close at the median</span><b data-ctc="{median}">—</b><p>3% down conventional, with typical closing costs and prepaids</p></div>
  <div class="fact"><span>Monthly, all-in</span><b data-pay="{median}" data-taxpct="{ctx.sev * ctx.rows[a['tax_rows'][0]]['pre'] / 10:.3f}">—</b><p>Principal, interest, taxes after the reset, insurance and PMI at today's rate</p></div>
  <div class="fact"><span>Taxes after the sale</span><b>{money(round10(ctx.tax(a['tax_rows'][0], median)))}</b><p>a year, homestead, {E(ctx.rows[a['tax_rows'][0]]['unit'])}</p></div>
</div>{ctx.fill(extra, median)}
<p class="tbl-note">Payment figures update with the 30-year rate in the <a href="buy.html">true cost to buy</a> calculator, where you can change every assumption.</p>"""


def spot_page(ctx, s):
    parent = AREAS_BY_ID[s["parent"]]
    sa = ctx.areas[parent["data_id"]]
    median = sa["median"]
    f = lambda t: ctx.fill(t, median)
    toc_items = [(x["id"], x["toc"]) for x in s["sections"]] + [("faq", "Questions")]
    body = [f'<h2 id="{x["id"]}">{E(x["h2"])}</h2>' + f(x["html"]) for x in s["sections"]]
    if s.get("tax_rows"):
        body.append(tax_table(ctx, s["tax_rows"], s.get("tax_price", median), f"Property tax estimates for {s['name']}"))
    if s.get("take_html"):
        body.append('<div class="take"><h3><img src="assets/img/headshot.jpg" alt="" width="34" height="34" loading="lazy">Charlie\'s take</h3>' + f(s["take_html"]) + "</div>")
    body.append(faq_html([(q, f(ans)) for q, ans in s["faqs"]], f"Questions about {E(s['name'])}"))
    body.append(sources_html(s["sources"], ctx.taxes["sevPct"]))
    facts = "".join(f"<div><b>{E(f(b))}</b><span>{E(l)}</span></div>" for b, l in s["facts"])
    content = f"""<main id="main">
  <section class="page-hero">
    <div class="wrap">
      {{{{crumbs}}}}
      <span class="kicker">{E(s['kicker'])}</span>
      <h1>{E(s['h1'])}</h1>
      <p class="lede">{f(s['lede'])}</p>
      <div class="hero-facts">{facts}</div>
      <div class="hero-actions">
        <a class="btn btn-green" href="#alerts">Get {E(s['name'])} listings</a>
        <a class="btn btn-ghost" href="{parent['slug']}/">The {E(parent['name'])} guide</a>
      </div>
    </div>
    {{{{skyline}}}}
  </section>
  <section class="section">
    <div class="wrap guide">
      <article class="prose">
        {byline()}
        {f(s['intro'])}
        {''.join(body)}
      </article>
      <aside class="guide-aside">
        {toc(toc_items)}
        {value_card(s['name'])}
        {alert_card(s['name'], s.get('alert_price', median), heading=s.get('alert_heading'), blurb=s.get('alert_blurb'))}
      </aside>
    </div>
  </section>
  <section class="section" aria-labelledby="nearby">
    <div class="wrap">
      <div class="section-head"><h2 id="nearby">Nearby</h2></div>
      {nearby_cards(ctx, s['nearby'], s['slug'])}
    </div>
  </section>
</main>"""
    meta = {
        "title": s["title"], "description": s["description"], "nav": "areas", "scripts": ["area.js"],
        "cta_title": s.get("cta_title", f"Thinking about {s['name']}?"),
        "cta_text": s.get("cta_text", "Tell me what you're after and I'll show you what's actually available, what it'll cost each month and what to watch out for."),
        "cta_topic": "Buying",
        "crumbs": [["Neighborhoods", "neighborhoods/index.html"], [parent["name"], parent["slug"] + "/index.html"], [s["name"], s["slug"] + "/index.html"]],
        "faq": [(q, f(ans)) for q, ans in s["faqs"]], "article": True, "h1": s["h1"], "og": s["slug"],
        "og_title": s.get("og_title", s["h1"]), "updated": UPDATED, "published": UPDATED, "priority": "high",
    }
    return (s["slug"] + "/index.html", meta, content)


# ---------------------------------------------------------------- hub: every area side by side + the matcher
def hub_page(ctx):
    data = []
    for a in AREAS:
        sa = ctx.areas[a["data_id"]]
        r = ctx.rows[a["tax_rows"][0]]
        low = min(a["tax_rows"], key=lambda rid: ctx.rows[rid]["pre"])
        data.append({"id": a["slug"], "name": a["name"], "median": sa["median"], "yoy": sa.get("yoy"), "period": sa["period"],
                     "mills": r["pre"], "unit": r["unit"], "lowMills": ctx.rows[low]["pre"], "lowUnit": ctx.rows[low]["unit"] + ", " + ctx.rows[low]["school"],
                     "commute": a["commute"], "tags": a["tags"], "why": a["match_why"], "card": a["card"],
                     "schools": sorted({ctx.rows[rid]["school"].split(" (")[0] for rid in a["tax_rows"]})})
    rows = []
    for d in sorted(data, key=lambda x: x["median"]):
        t = ctx.tax(next(a for a in AREAS if a["slug"] == d["id"])["tax_rows"][0], 350000)
        yoy = "—" if d["yoy"] is None else (("+" if d["yoy"] > 0 else "") + f"{d['yoy']:.1f}%")
        rows.append(f'<tr><td><a href="{d["id"]}/">{E(d["name"])}</a><small>{E(d["period"])}</small></td>'
                    f'<td data-v="{d["median"]}">{money(d["median"])}</td><td data-v="{d["yoy"] or 0}">{yoy}</td>'
                    f'<td data-v="{d["mills"]}">{d["mills"]:.1f}<small>{E(d["unit"])}</small></td>'
                    f'<td data-v="{round(t)}">{money(round10(t))}</td>'
                    f'<td data-v="{d["commute"]["a2"]}">{d["commute"]["a2"]} min</td><td data-v="{d["commute"]["dtw"]}">{d["commute"]["dtw"]} min</td>'
                    f'<td>{E(", ".join(d["schools"]))}</td></tr>')
    table = f"""<div class="tbl-wrap"><table class="tbl" id="compare">
<caption class="visually-hidden">Ann Arbor and Ypsilanti area towns compared</caption>
<thead><tr><th>Area</th><th><button type="button" data-sort="1">Median price</button></th><th><button type="button" data-sort="2">1-yr change</button></th>
<th><button type="button" data-sort="3">Homestead mills</button></th><th><button type="button" data-sort="4">Tax on $350K</button></th>
<th><button type="button" data-sort="5">To Ann Arbor</button></th><th><button type="button" data-sort="6">To DTW</button></th><th>School districts</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table></div>
<p class="tbl-note">Medians from Redfin and Zillow for the periods shown under each name. Taxes are estimates for the main taxing unit the year after a sale, homestead, using 2025 millage. Drive times are rough, outside rush hour. Tap a column to sort.</p>"""

    cards = []
    for a in AREAS:
        sa = ctx.areas[a["data_id"]]
        cards.append(f'<a class="card-link" href="{a["slug"]}/"><b>{E(a["name"])}</b><span class="fig">{money(sa["median"])} median</span><span>{E(a["card"])}</span><em>Read the guide</em></a>')
    spots = []
    for s in SPOTS:
        spots.append(f'<a class="card-link" href="{s["slug"]}/"><b>{E(s["name"])}</b><span>{E(s["card"])}</span><em>Read the guide</em></a>')

    match_json = json.dumps(data).replace("</", "<\\/")
    faqs = [
        ("What's the cheapest place to live near Ann Arbor?",
         "By median sale price, the City of Ypsilanti is the least expensive place in this guide, at " + money(ctx.areas["ypsi"]["median"]) +
         " (" + ctx.areas["ypsi"]["period"] + "). It also has the highest tax rate in Washtenaw County, so compare the monthly cost, not just the price. "
         "Ypsilanti Township, Belleville and Milan are the next tier, and condos in Ann Arbor itself can come in lower than any of them."),
        ("What's the best place to live between Ann Arbor and Detroit?",
         "It depends which end you drive to more often. Ypsilanti and Ypsilanti Township sit about 15 to 20 minutes from Ann Arbor and 20 from the airport. "
         "Belleville and Van Buren Township are closer to Detroit Metro Airport and the I-275 corridor, with Wayne County's lower tax rates. "
         "Use the matcher above with your actual commute and I'll send you real listings."),
        ("Which towns near Ann Arbor have the lowest property taxes?",
         "Townships almost always beat cities. In Washtenaw County, many township addresses run 33 to 40 homestead mills while the cities run 47 to 63. "
         "Pittsfield Township with Ann Arbor schools, for example, is about 12.6 mills below the City of Ann Arbor. The <a href=\"property-tax-calculator/\">property tax calculator</a> has every 2025 rate."),
        ("Why do you list school districts but not school ratings?",
         "Fair housing rules keep agents from steering buyers toward or away from areas, so I give you the facts and the official sources and let you decide. "
         "The state's MI School Data site has test results, enrollment and spending for every district and school."),
    ]
    content = f"""<main id="main">
  <section class="page-hero">
    <div class="wrap">
      {{{{crumbs}}}}
      <span class="kicker">Neighborhood guides · Washtenaw County and nearby</span>
      <h1>Where to live near Ann Arbor and Ypsilanti</h1>
      <p class="lede">Nine towns, six neighborhoods, one set of math. Compare prices, property taxes, school districts and commutes side by side, or answer four questions and let the matcher narrow it down.</p>
      <div class="hero-actions">
        <a class="btn btn-green" href="#matcher">Find my match</a>
        <a class="btn btn-ghost" href="#compare-sec">Compare every area</a>
      </div>
    </div>
    {{{{skyline}}}}
  </section>

  <section class="section" id="matcher" aria-labelledby="match-title">
    <div class="wrap">
      <div class="section-head"><h2 id="match-title">Find your area</h2><p>Your budget, your commute and what you care about. The matcher scores every area on real medians and drive times.</p></div>
      <div class="matcher">
        <form class="match-q" id="match-form" onsubmit="return false">
          <div class="budget-row">
            <label class="lbl" for="m-budget">Your price range, up to</label>
            <output id="m-budget-out" for="m-budget">$375,000</output>
            <input type="range" id="m-budget" min="150000" max="900000" step="5000" value="375000">
          </div>
          <div class="field">
            <span class="lbl">Where do you drive most?</span>
            <div class="chips">
              <label><input type="radio" name="m-to" value="a2" checked><span>Ann Arbor / U-M</span></label>
              <label><input type="radio" name="m-to" value="emu"><span>Ypsi / EMU</span></label>
              <label><input type="radio" name="m-to" value="dtw"><span>Metro Airport</span></label>
              <label><input type="radio" name="m-to" value="det"><span>Detroit</span></label>
              <label><input type="radio" name="m-to" value="none"><span>I work from home</span></label>
            </div>
          </div>
          <div class="field">
            <label class="lbl" for="m-max">Longest drive you'd put up with</label>
            <div class="input"><select id="m-max"><option value="15">15 minutes</option><option value="20">20 minutes</option><option value="30" selected>30 minutes</option><option value="45">45 minutes</option><option value="99">Doesn't matter</option></select></div>
          </div>
          <div class="field">
            <span class="lbl">What matters most? Pick any.</span>
            <div class="chips" id="m-tags">
              <label><input type="checkbox" value="walkable"><span>Walk to a downtown</span></label>
              <label><input type="checkbox" value="historic"><span>Older, historic houses</span></label>
              <label><input type="checkbox" value="newer"><span>Newer construction</span></label>
              <label><input type="checkbox" value="water"><span>Lake or river</span></label>
              <label><input type="checkbox" value="smalltown"><span>Small-town feel</span></label>
              <label><input type="checkbox" value="lowtax"><span>Lower property taxes</span></label>
              <label><input type="checkbox" value="trails"><span>Trails and parks</span></label>
              <label><input type="checkbox" value="transit"><span>Bus to Ann Arbor</span></label>
            </div>
          </div>
        </form>
        <div class="match-out" id="match-out" aria-live="polite"></div>
      </div>
      <div class="lead-card" style="margin-top:28px;max-width:760px" id="alerts">
        <h2>Send me listings in my matches</h2>
        <p>I'll set up one MLS search across your top areas and email new listings the day they hit. You can change the areas anytime.</p>
        <form data-lead="Listing alerts (matcher)" data-subject="Listing alert request" novalidate>
          <input type="hidden" name="area" id="m-areas" value="">
          <input type="hidden" name="max_price" id="m-price" value="">
          <div class="fields">
            <div class="field"><label for="mh-name">Name</label><div class="input"><input id="mh-name" name="name" autocomplete="name"></div></div>
            <div class="field"><label for="mh-email">Email</label><div class="input"><input id="mh-email" name="email" type="email" autocomplete="email"></div></div>
          </div>
          <div class="field"><label for="mh-phone">Phone (optional)</label><div class="input"><input id="mh-phone" name="phone" type="tel" autocomplete="tel"></div></div>
          <p class="lead-err" role="alert"></p>
          <button class="btn btn-green" type="submit" style="width:auto">Send me these listings</button>
        </form>
        <div class="lead-done" hidden tabindex="-1">{CHECK_SVG}<h3>You're on the list</h3><p>Charlie will build the search and email you to confirm it.</p><p class="note lead-preview" hidden>Preview mode: on the live site this goes straight to Charlie's inbox.</p></div>
      </div>
    </div>
  </section>

  <section class="section" id="compare-sec" aria-labelledby="cmp-title">
    <div class="wrap">
      <div class="section-head"><h2 id="cmp-title">Every area, side by side</h2><p>Sorted by median price. The tax column is the one most people miss: it's what you'll pay the year after you buy, not what the seller pays now.</p></div>
      {table}
    </div>
  </section>

  <section class="section" aria-labelledby="towns-title">
    <div class="wrap">
      <div class="section-head"><h2 id="towns-title">Town guides</h2></div>
      <div class="cards">{''.join(cards)}</div>
    </div>
  </section>

  <section class="section" aria-labelledby="spots-title">
    <div class="wrap">
      <div class="section-head"><h2 id="spots-title">Neighborhood guides</h2><p>Street-level guides to the places people ask me about most.</p></div>
      <div class="cards">{''.join(spots)}</div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="prose" style="max-width:820px">{faq_html(faqs, "Common questions")}</div>
    </div>
  </section>
</main>
<script type="application/json" id="match-data">{match_json}</script>"""
    meta = {
        "title": "Best Places to Live Near Ann Arbor & Ypsilanti (2026 Guide)",
        "description": "Compare Ypsilanti, Ann Arbor, Saline, Dexter, Chelsea, Pittsfield, Milan and Belleville: median prices, property taxes, school districts and commutes, plus a neighborhood matcher.",
        "nav": "areas", "scripts": ["area.js", "match.js"],
        "cta_title": "Still deciding where to look?",
        "cta_text": "Tell me your budget and where you drive. In 15 minutes I'll narrow it to two or three areas and show you what's actually for sale there.",
        "cta_topic": "Buying", "crumbs": [["Neighborhoods", "neighborhoods/index.html"]], "faq": faqs, "og": "neighborhoods",
        "og_title": "Where to live near Ann Arbor & Ypsilanti", "updated": UPDATED, "priority": "high",
    }
    return ("neighborhoods/index.html", meta, content)


# ---------------------------------------------------------------- guides and calculators
def rate_table(ctx):
    rows = []
    for r in sorted(ctx.taxes["rows"], key=lambda r: (r["county"] != "Washtenaw", not r["unit"].startswith("City"), r["unit"], r["school"])):
        rows.append(f'<tr><td>{E(r["unit"])}<small>{E(r["school"])}{" · Wayne Co." if r["county"] == "Wayne" else ""}</small></td>'
                    f'<td data-v="{r["pre"]}">{r["pre"]:.4f}</td><td data-v="{r["non"]}">{r["non"]:.4f}</td>'
                    f'<td data-v="{round(ctx.tax(r["id"], 300000))}">{money(round10(ctx.tax(r["id"], 300000)))}</td></tr>')
    return f"""<div class="tbl-wrap" style="max-height:640px"><table class="tbl" id="rates-table">
<caption class="visually-hidden">2025 total millage by city, township and school district</caption>
<thead><tr><th>City or township · school district</th><th><button type="button" data-sort="1">Homestead mills</button></th>
<th><button type="button" data-sort="2">Non-homestead</button></th><th><button type="button" data-sort="3">Tax on $300K</button></th></tr></thead>
<tbody>{''.join(rows)}</tbody></table></div>
<p class="tbl-note">2025 summer plus winter totals. A few parcels with school transfer rates or special community college splits aren't listed; your tax bill shows the exact rate.</p>"""


def tt_table():
    rows = []
    for p in [150000, 200000, 250000, 300000, 350000, 400000, 500000, 600000, 750000, 1000000]:
        units = -(-p // 500)
        rows.append(f"<tr><td>{money(p)}</td><td>{money(units * 3.75)}</td><td>{money(units * 0.55)}</td><td><b>{money(units * 4.30)}</b></td></tr>")
    return ('<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Sale price</th><th>State</th><th>County</th><th>Total</th></tr></thead><tbody>'
            + "".join(rows) + "</tbody></table></div>")


def vs_table(ctx):
    y, a, t = ctx.areas["ypsi"], ctx.areas["a2"], ctx.areas["ypsitwp"]
    def row(label, vy, vt, va):
        return f"<tr><td>{label}</td><td>{vy}</td><td>{vt}</td><td>{va}</td></tr>"
    r = ctx.rows
    body = "".join([
        row("Median sale price", money(y["median"]) + f"<small>{E(y['period'])}</small>", money(t["median"]) + f"<small>ZIP 48197, {E(t['period'])}</small>",
            money(a["median"]) + f"<small>{E(a['period'])}</small>"),
        row("Homestead mills (2025)", f"{r['ypsi-city']['pre']:.2f}", f"{r['ypsi-twp-ycs']['pre']:.2f}<small>with Ypsilanti schools</small>", f"{r['a2-city']['pre']:.2f}"),
        row("Est. taxes at the median, after a sale", money(round10(ctx.tax('ypsi-city', y['median']))), money(round10(ctx.tax('ypsi-twp-ycs', t['median']))),
            money(round10(ctx.tax('a2-city', a['median'])))),
        row("Monthly payment at the median", f'<span data-pay="{y["median"]}" data-taxpct="{ctx.sev * r["ypsi-city"]["pre"] / 10:.3f}">—</span>',
            f'<span data-pay="{t["median"]}" data-taxpct="{ctx.sev * r["ypsi-twp-ycs"]["pre"] / 10:.3f}">—</span>',
            f'<span data-pay="{a["median"]}" data-taxpct="{ctx.sev * r["a2-city"]["pre"] / 10:.3f}">—</span>'),
        row("School district", "Ypsilanti Community Schools", "Ypsilanti, Lincoln or Van Buren", "Ann Arbor Public Schools"),
        row("Drive to downtown Ann Arbor", "about 15 min", "about 20 min", "—"),
        row("Drive to Detroit Metro Airport", "about 20 min", "about 20 min", "about 28 min"),
        row("City income tax", "None", "None", "None"),
    ])
    return f"""<div class="tbl-wrap"><table class="tbl"><thead><tr><th></th><th>City of Ypsilanti</th><th>Ypsilanti Township</th><th>City of Ann Arbor</th></tr></thead>
<tbody>{body}</tbody></table></div>
<p class="tbl-note">Monthly payment: 3% down conventional at today's 30-year rate, with taxes after the reset, insurance and PMI. Medians from Redfin and Zillow.</p>"""


def guide_page(ctx, g):
    ctx.extra = {"sev": str(ctx.taxes["sevPct"]), "cpi": str(ctx.taxes["cpi2026"]), "legis": LEGIS,
                 "ypsimedian": money(ctx.areas["ypsi"]["median"]), "a2median": money(ctx.areas["a2"]["median"])}
    if g.get("special") == "taxcalc":
        ctx.extra["ratetable"] = rate_table(ctx)
    if g.get("special") == "transfer":
        ctx.extra["tttable"] = tt_table()
    if g.get("special") == "vs":
        ctx.extra["vstable"] = vs_table(ctx)
    f = lambda t: ctx.fill(t, None)
    faqs = [(q, f(a)) for q, a in g["faqs"]]
    related = nearby_cards(ctx, g["related"], g["slug"])
    content = f"""<main id="main">
  <section class="page-hero">
    <div class="wrap">
      {{{{crumbs}}}}
      <span class="kicker">{E(g['kicker'])}</span>
      <h1>{E(g['h1'])}</h1>
      <p class="lede">{f(g['lede'])}</p>
    </div>
    {{{{skyline}}}}
  </section>
  <section class="section">
    <div class="wrap guide">
      <article class="prose">
        {byline()}
        {f(g['body'])}
        {faq_html(faqs, "Questions")}
        {sources_html(g['sources'], ctx.taxes['sevPct'])}
      </article>
      <aside class="guide-aside">
        {toc(g['toc'])}
        {g['aside']()}
      </aside>
    </div>
  </section>
  <section class="section" aria-labelledby="related">
    <div class="wrap">
      <div class="section-head"><h2 id="related">Keep reading</h2></div>
      {related}
    </div>
  </section>
</main>"""
    ctx.extra = {}
    meta = {
        "title": g["title"], "description": g["description"], "nav": "guides", "scripts": ["area.js"] + g.get("scripts", []),
        "cta_title": g["cta_title"], "cta_text": g["cta_text"], "cta_topic": g.get("cta_topic", ""),
        "crumbs": [["Guides", "guides/index.html"], [g["name"], g["slug"] + "/index.html"]], "faq": faqs, "article": True,
        "h1": g["h1"], "og": g["slug"], "og_title": g["h1"], "updated": UPDATED, "published": UPDATED, "priority": "high",
    }
    return (g["slug"] + "/index.html", meta, content)


def guides_index(ctx):
    tools = [("buy.html", "True cost to buy", "Cash to close and monthly payment with Michigan taxes, FHA, VA and MSHDA."),
             ("sell.html", "Home value & net sheet", "A real value range and what you'd walk away with after every cost."),
             ("invest.html", "Rental deal analyzer", "Cash flow, cap rate, cash-on-cash and BRRRR with real rental taxes."),
             ("rent-vs-buy.html", "Rent vs. buy", "Your net worth both ways, month by month.")]
    gcards = "".join(f'<a class="card-link" href="{g["slug"]}/"><b>{E(g["name"])}</b><span>{E(g["card"])}</span><em>Read the guide</em></a>' for g in GUIDES)
    tcards = "".join(f'<a class="card-link" href="{h}"><b>{E(n)}</b><span>{E(d)}</span><em>Open the calculator</em></a>' for h, n, d in tools)
    acards = "".join(f'<a class="card-link" href="{a["slug"]}/"><b>{E(a["name"])}</b><span>{E(a["card"])}</span><em>Read the guide</em></a>' for a in AREAS + SPOTS)
    content = f"""<main id="main">
  <section class="page-hero">
    <div class="wrap">
      {{{{crumbs}}}}
      <span class="kicker">Guides and calculators</span>
      <h1>Guides &amp; tools</h1>
      <p class="lede">Straight answers on Michigan taxes, first-time buyer programs, rental rules and condos, plus calculators built on real local numbers. Everything here is free and nothing asks for your email to see the answer.</p>
    </div>
    {{{{skyline}}}}
  </section>
  <section class="section"><div class="wrap"><div class="section-head"><h2>Guides</h2></div><div class="cards">{gcards}</div></div></section>
  <section class="section"><div class="wrap"><div class="section-head"><h2>Calculators</h2></div><div class="cards">{tcards}</div></div></section>
  <section class="section"><div class="wrap"><div class="section-head"><h2>Town &amp; neighborhood guides</h2><p><a href="neighborhoods/">Compare them all side by side</a></p></div><div class="cards">{acards}</div></div></section>
</main>"""
    meta = {"title": "Home Buying & Selling Guides for Ann Arbor & Ypsilanti",
            "description": "Free guides and calculators for buying, selling and investing around Ann Arbor and Ypsilanti: property taxes, transfer tax, first-time buyer programs, rental rules and condos.",
            "nav": "guides", "cta_title": "Have a question these don't answer?",
            "cta_text": "Call or text. If I don't know, I'll find out, and you won't get a sales pitch for asking.", "cta_topic": "",
            "crumbs": [["Guides", "guides/index.html"]], "og": "guides", "og_title": "Guides & tools", "updated": UPDATED}
    return ("guides/index.html", meta, content)


def pages(site, taxes):
    ctx = Ctx(site, taxes)
    out = [hub_page(ctx), guides_index(ctx)]
    out += [area_page(ctx, a) for a in AREAS]
    out += [spot_page(ctx, s) for s in SPOTS]
    out += [guide_page(ctx, g) for g in GUIDES]
    return out
