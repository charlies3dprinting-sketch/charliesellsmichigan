# charliesellsmichigan.com

Charlie Cook's real estate site: Household Real Estate, Ypsilanti and Ann Arbor.

- `docs/` is the live site, served by GitHub Pages. Don't edit it by hand; `build.py` regenerates it.
- `src/pages/` holds the hand-written pages (home, buy, sell, invest, rent vs. buy, about, 404).
- `content_areas.py`, `content_spots.py` and `content_guides.py` hold the town guides, neighborhood guides and long-form guides as data. `pagegen.py` renders them from one template, plus the neighborhood hub and guides index.
- `src/partials/` holds the shared header, footer, booking dialog and skyline.
- `assets/` holds styles, scripts and images:
  - `data.js`: contact info, Zillow stats, the 30-year rate and each area's median sale price.
  - `taxes.js`: every 2025 millage rate. The tax calculator and every tax figure on every page read from it.
  - `og/`: the 1200×630 share images, one per page.

## Making changes
1. Numbers: edit `assets/data.js` (rate, stats, area medians) or `assets/taxes.js` (millage). Every page picks them up on the next build.
2. Words: edit the `content_*.py` files or `src/pages/`. In content files, `[[mills:ypsi-city]]`, `[[tax:a2-city:350000]]` and similar tokens fill in live numbers (see the top of `pagegen.py`).
3. New page: add it to a content file, then run `python3 gen_og.py` to make its share image.
4. If you change `gen_skyline.py`, run `python3 gen_skyline.py`.
5. Run `python3 build.py` to regenerate `docs/` (needs Node for reading the data files), then commit and push.

## SEO setup
- Every page gets a canonical URL, Open Graph tags, a share image and JSON-LD (RealEstateAgent, breadcrumbs, FAQ, Article).
- `build.py` writes `docs/sitemap.xml` and `docs/robots.txt`.
- **The domain:** charliesellsmichigan.com currently uses GoDaddy forwarding with masking, which shows the site inside a frame and can't serve deep links like /ypsilanti/. Until the DNS points here, canonical URLs use the github.io address so Google indexes real pages. When GoDaddy replaces the forwarding with A records 185.199.108.153, .109, .110, .111 and a `www` CNAME to `charlies3dprinting-sketch.github.io`, set `CUSTOM_DOMAIN = "charliesellsmichigan.com"` in `build.py`, rebuild, push, and add the domain in the repo's Pages settings. GitHub then redirects the old addresses.

## Leads
All forms post to FormSubmit and arrive at youragentcharlie@gmail.com. Subjects tell you what came in:
- "Listing alert request: <area>": set up a FlexMLS saved search for them.
- "Tax check request", "Seller net sheet request", "First-time buyer question", "Investor list signup".
- Booking requests from the "Book a call" dialog.

## Fair housing
Area pages describe places, houses, taxes, rules and commutes. They never describe who lives somewhere, call an area safe or family-friendly, or rate schools; they link to official sources instead. Keep new copy that way.
