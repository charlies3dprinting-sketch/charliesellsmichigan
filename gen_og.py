#!/usr/bin/env python3
"""Make the 1200x630 share images (Facebook, texts, search) for every page into assets/og/.
Run after adding pages: python3 gen_og.py   (needs: pip install playwright && playwright install chromium)
Then run build.py so docs/ picks them up."""
import base64
import html
from pathlib import Path

from playwright.sync_api import sync_playwright

import build

ROOT = Path(__file__).parent
OUT = ROOT / "assets/og"
FONTS = ROOT / "tools/fonts"


def b64(p):
    return base64.b64encode(p.read_bytes()).decode()


FACES = "".join(
    f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(data:font/woff2;base64,{b64(FONTS / f'{stem}-latin-{w}-normal.woff2')}) format('woff2')}}"
    for fam, stem, ws in [("Big Shoulders Display", "big-shoulders-display", [800, 900]), ("Libre Franklin", "libre-franklin", [500, 700])]
    for w in ws)
HEADSHOT = b64(ROOT / "assets/img/headshot.jpg")
SKYLINE = (ROOT / "src/partials/skyline.svg").read_text()

TEMPLATE = """<!doctype html><html><head><meta charset="utf-8"><style>{faces}
*{{box-sizing:border-box;margin:0}}
body{{width:1200px;height:630px;overflow:hidden;background:linear-gradient(180deg,#053B4B 0%,#0B5469 72%,#157A8F 100%);font-family:'Libre Franklin';color:#EEF6F5;position:relative}}
.in{{position:absolute;left:72px;right:72px;top:62px}}
.k{{font-weight:700;font-size:24px;letter-spacing:.09em;text-transform:uppercase;color:#B0C860}}
h1{{font-family:'Big Shoulders Display';font-weight:900;text-transform:uppercase;line-height:.95;font-size:{size}px;margin-top:14px;max-width:780px}}
.who{{position:absolute;right:72px;top:60px;display:flex;align-items:center;gap:14px}}
.who img{{width:76px;height:76px;border-radius:50%;border:3px solid #B0C860;object-fit:cover}}
.who b{{display:block;font-family:'Big Shoulders Display';font-weight:800;font-size:30px;text-transform:uppercase;line-height:1}}
.who span{{font-size:17px;color:#A6C7CC}}
.sky{{position:absolute;left:0;right:0;bottom:0;height:200px}}
.sky svg{{width:100%;height:200px;display:block}}
.bar{{position:absolute;left:0;right:0;bottom:0;height:46px;background:#032A36;display:flex;align-items:center;justify-content:space-between;padding:0 72px;font-size:19px;font-weight:700}}
.bar i{{font-style:normal;color:#B0C860}}
</style></head><body>
<div class="who"><img src="data:image/jpeg;base64,{headshot}"><div><b>Charlie Cook</b><span>Household Real Estate</span></div></div>
<div class="in"><div class="k">{kicker}</div><h1>{title}</h1></div>
<div class="sky">{skyline}</div>
<div class="bar"><span>Ypsilanti · Ann Arbor · Washtenaw County</span><i>(734) 347-0870</i></div>
</body></html>"""

KICKERS = {"home": "REALTOR® · Loan originator · Investor", "buy": "Calculator", "sell": "Home value", "invest": "Calculator",
           "rent-vs-buy": "Calculator", "about": "Meet your agent", "neighborhoods": "Neighborhood guides", "guides": "Guides & tools"}


def main():
    pages, _ = build.all_pages()
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = {}
    for path, meta, _ in pages:
        if meta.get("noindex"):
            continue
        key = meta.get("og", "home")
        title = meta.get("og_title") or meta.get("h1") or meta["title"].split("|")[0].strip()
        kicker = KICKERS.get(key) or {"areas": "Neighborhood guide", "guides": "Free guide"}.get(meta.get("nav"), "Charlie Sells Michigan")
        jobs[key] = (title, kicker)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1200, "height": 630})
        for key, (title, kicker) in jobs.items():
            size = 100 if len(title) <= 22 else 84 if len(title) <= 34 else 70 if len(title) <= 48 else 60
            pg.set_content(TEMPLATE.format(faces=FACES, headshot=HEADSHOT, skyline=SKYLINE, size=size,
                                           title=html.escape(title), kicker=html.escape(kicker)), wait_until="load")
            pg.evaluate("document.fonts.ready")
            pg.screenshot(path=str(OUT / f"{key}.jpg"), type="jpeg", quality=86)
            print("og", key)
        b.close()


if __name__ == "__main__":
    main()
