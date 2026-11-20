# charliesellsmichigan.com

Charlie Cook's real estate site: Household Real Estate, Ypsilanti and Ann Arbor.

- `docs/` is the live site. GitHub Pages serves it at https://charliesellsmichigan.com.
- `src/pages/` holds each page's content; `src/partials/` holds the shared header, footer, booking dialog and skyline.
- `assets/` holds the styles, scripts, images and `data.js` (contact info, stats, rates, area prices).

## Making changes
1. Edit `assets/data.js` for numbers (rate, stats, area medians), or the files in `src/` for wording.
2. If you change `gen_skyline.py`, run `python3 gen_skyline.py`.
3. Run `python3 build.py` to regenerate `docs/`, then commit and push.

Lead forms post to FormSubmit and arrive at youragentcharlie@gmail.com.
