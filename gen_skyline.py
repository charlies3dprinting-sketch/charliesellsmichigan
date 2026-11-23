#!/usr/bin/env python3
"""Draws the Ann Arbor -> Ypsi dusk skyline used across the site. Writes src/partials/skyline.svg.

Left to right: Old West Side houses, downtown Ann Arbor and Main Street, Burton Memorial Tower,
the Michigan Theater with its vertical sign and marquee, the Huron River trees, the Ypsilanti Water Tower
(stone shaft, domed cap, the bust and the American and Greek flags out front), the Freight House with a train, Cross Street
storefronts and Historic East Side houses. On phones the middle third (Burton Tower to the Freight House) stays in view.
"""
import random
from pathlib import Path

random.seed(48197)
W, GROUND = 1440, 244
SIL, FAR, FAR_TREE = "#032833", "#0A4658", "#073D4C"
WIN, CREAM = "#E4F1B5", "#EEF6F5"
PINE, PINE2, LEAF = "#98AC44", "#B0C860", "#0D4A3E"
SIGN = "#0E5A6E"
FONT_D = "Big Shoulders Display, Impact, sans-serif"
FONT_B = "Libre Franklin, Arial, sans-serif"
out = []
a = out.append


def windows(x, y, w, h, cols, rows, p=0.5, arched=False):
    cw, rh = w / cols, h / rows
    for c in range(cols):
        for r in range(rows):
            if random.random() < p:
                wx, wy = x + c * cw + cw * 0.28, y + r * rh + rh * 0.22
                ww, wh = cw * 0.44, rh * 0.56
                op = random.choice([0.95, 0.8, 0.6])
                if arched:
                    a(f'<path d="M{wx:.1f} {wy+wh:.1f}V{wy+ww/2:.1f}a{ww/2:.1f} {ww/2:.1f} 0 0 1 {ww:.1f} 0V{wy+wh:.1f}Z" fill="{WIN}" opacity="{op}"/>')
                else:
                    a(f'<rect x="{wx:.1f}" y="{wy:.1f}" width="{ww:.1f}" height="{wh:.1f}" fill="{WIN}" opacity="{op}"/>')


def pine(x, h, color=PINE):
    w = h * 0.42
    a(f'<path d="M{x} {GROUND-h}L{x-w*0.5:.1f} {GROUND-h*0.45:.1f}h{w*0.2:.1f}L{x-w*0.62:.1f} {GROUND-h*0.12:.1f}h{w*1.24:.1f}L{x+w*0.3:.1f} {GROUND-h*0.45:.1f}h{w*0.2:.1f}Z" fill="{color}"/>')
    a(f'<rect x="{x-2}" y="{GROUND-h*0.12:.1f}" width="4" height="{h*0.12:.1f}" fill="{SIL}"/>')


def tree(x, r, color=LEAF):
    a(f'<rect x="{x-2}" y="{GROUND-r*1.2:.1f}" width="4" height="{r*1.2:.1f}" fill="{SIL}"/>')
    a(f'<circle cx="{x}" cy="{GROUND-r*1.7:.1f}" r="{r}" fill="{color}"/><circle cx="{x-r*0.6:.1f}" cy="{GROUND-r*1.3:.1f}" r="{r*0.75:.1f}" fill="{color}"/><circle cx="{x+r*0.6:.1f}" cy="{GROUND-r*1.3:.1f}" r="{r*0.75:.1f}" fill="{color}"/>')


def house(x, w, wall_h, roof_h, porch=True):
    """Gable-front house with a porch, the Old West Side / Historic East Side kind."""
    top = GROUND - wall_h
    a(f'<path d="M{x} {top}L{x + w/2:.1f} {top - roof_h}L{x + w} {top}V{GROUND}H{x}Z" fill="{SIL}"/>')
    a(f'<path d="M{x-3} {top+1}L{x + w/2:.1f} {top - roof_h - 2}L{x + w + 3} {top+1}" stroke="{SIL}" stroke-width="3" fill="none"/>')
    a(f'<rect x="{x + w/2 - 3:.1f}" y="{top - roof_h*0.55:.1f}" width="6" height="7" fill="{WIN}" opacity="0.8"/>')
    for k, wx in enumerate((x + w*0.2, x + w*0.62)):
        if random.random() < 0.8:
            a(f'<rect x="{wx:.1f}" y="{top + 6}" width="{w*0.18:.1f}" height="11" fill="{WIN}" opacity="{random.choice([0.9, 0.7])}"/>')
    if porch:
        a(f'<path d="M{x-4} {GROUND-22}h{w+8}l-4 -5h{-w}Z" fill="{SIL}"/>')
        a(f'<rect x="{x + w*0.58:.1f}" y="{GROUND-17}" width="{w*0.2:.1f}" height="11" fill="{WIN}" opacity="0.85"/>')


def storefront(x, w, h, cols, brackets=True):
    """Two- or three-story Italianate brick commercial block: arched upper windows, bracketed cornice, lit shop window."""
    top = GROUND - h
    a(f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="{SIL}"/>')
    a(f'<rect x="{x-3}" y="{top-2}" width="{w+6}" height="6" fill="{SIL}"/>')
    if brackets:
        for bx in range(int(x + 2), int(x + w - 2), 7):
            a(f'<rect x="{bx}" y="{top+4}" width="3" height="4" fill="{SIL}"/>')
    windows(x + 3, top + 11, w - 6, h - 46, cols, 2 if h > 80 else 1, 0.8, arched=True)
    a(f'<rect x="{x+5}" y="{GROUND-25}" width="{w-10}" height="19" fill="{WIN}" opacity="0.32"/>')
    a(f'<rect x="{x+3}" y="{GROUND-29}" width="{w-6}" height="4" fill="{SIL}"/>')


a(f'<svg class="skyline" viewBox="0 0 {W} 260" preserveAspectRatio="xMidYMax slice" role="img" '
  f'aria-label="Illustrated dusk skyline from Ann Arbor to Ypsilanti: Burton Tower, the Michigan Theater, the Ypsilanti Water Tower and the Freight House with a train">')
a('<defs><radialGradient id="flood" cx="50%" cy="100%" r="70%"><stop offset="0" stop-color="#E4F1B5" stop-opacity="0.2"/>'
  '<stop offset="1" stop-color="#E4F1B5" stop-opacity="0"/></radialGradient></defs>')

# stars and moon
for _ in range(26):
    a(f'<circle cx="{random.uniform(0, W):.0f}" cy="{random.uniform(6, 70):.0f}" r="{random.choice([1, 1.2, 1.6])}" fill="{CREAM}" opacity="{random.choice([0.35, 0.5, 0.7])}"/>')
a(f'<path d="M1226 22a18 18 0 1 0 14 30a14 14 0 1 1 -14 -30Z" fill="{CREAM}" opacity="0.9"/>')

# far layer: distant rooftops and a tree line
x = 0
while x < W:
    w = random.randint(34, 80); h = random.randint(30, 84)
    a(f'<rect x="{x}" y="{GROUND-h}" width="{w}" height="{h}" fill="{FAR}"/>')
    x += w + random.randint(-6, 14)
for i in range(0, W + 30, 26):
    a(f'<circle cx="{i}" cy="{GROUND-14-random.randint(0, 12)}" r="{random.randint(14, 22)}" fill="{FAR_TREE}"/>')

# ---- ANN ARBOR ------------------------------------------------------------
# Old West Side houses
house(8, 34, 34, 20); tree(56, 16)
# downtown: Tower Plaza (the tall ribbed one) and mid-rises
a(f'<rect x="118" y="38" width="38" height="{GROUND-38}" fill="{SIL}"/><rect x="114" y="34" width="46" height="7" fill="{SIL}"/>')
for rx in range(122, 156, 6):
    for ry in range(48, 236, 9):
        if random.random() < 0.45:
            a(f'<rect x="{rx}" y="{ry}" width="3" height="5" fill="{WIN}" opacity="{random.choice([0.9, 0.7, 0.55])}"/>')
for (bx, bw, bh, cols, rows) in [(76, 38, 104, 3, 6), (164, 54, 132, 4, 8), (222, 44, 112, 3, 7), (270, 50, 92, 3, 5)]:
    a(f'<rect x="{bx}" y="{GROUND-bh}" width="{bw}" height="{bh}" fill="{SIL}"/>')
    a(f'<rect x="{bx-3}" y="{GROUND-bh}" width="{bw+6}" height="5" fill="{SIL}"/>')
    windows(bx + 4, GROUND - bh + 10, bw - 8, bh - 22, cols, rows, 0.42)
# Main Street blocks
storefront(324, 44, 78, 3); storefront(370, 34, 92, 2); storefront(406, 34, 70, 2)

# Burton Memorial Tower: square limestone shaft, recessed window bands, clock, belfry, green copper roof
BX, BW, BTOP = 452, 46, 64
STONE, STONE_D, STONE_S = "#A9CCD3", "#86AEB8", "#0E4A5C"
a(f'<ellipse cx="{BX+BW/2}" cy="{GROUND}" rx="60" ry="120" fill="url(#flood)"/>')
a(f'<rect x="{BX}" y="{BTOP}" width="{BW}" height="{GROUND-BTOP}" fill="{STONE}"/>')
a(f'<rect x="{BX+BW-9}" y="{BTOP}" width="9" height="{GROUND-BTOP}" fill="{STONE_D}"/>')
for sx in (BX + 9, BX + 20.5, BX + 32):
    a(f'<rect x="{sx}" y="{BTOP+30}" width="5" height="{GROUND-BTOP-44}" fill="{STONE_S}" opacity="0.75"/>')
    for wy in range(BTOP + 34, GROUND - 16, 11):
        if random.random() < 0.45:
            a(f'<rect x="{sx+1}" y="{wy}" width="3" height="5" fill="{WIN}" opacity="0.9"/>')
a(f'<circle cx="{BX+BW/2}" cy="{BTOP+16}" r="8" fill="{CREAM}" stroke="{STONE_D}" stroke-width="2"/>')
a(f'<path d="M{BX+BW/2} {BTOP+16}V{BTOP+10.5}M{BX+BW/2} {BTOP+16}l4 2.5" stroke="{SIL}" stroke-width="1.6" stroke-linecap="round"/>')
a(f'<rect x="{BX-3}" y="{BTOP-4}" width="{BW+6}" height="5" fill="{STONE_D}"/>')
a(f'<rect x="{BX+3}" y="{BTOP-30}" width="{BW-6}" height="27" fill="{STONE}"/>')
a(f'<rect x="{BX+BW-10}" y="{BTOP-30}" width="7" height="27" fill="{STONE_D}"/>')
for ox in (BX + 9, BX + 19, BX + 29):
    a(f'<path d="M{ox} {BTOP-7}V{BTOP-22}a3.5 3.5 0 0 1 7 0V{BTOP-7}Z" fill="{STONE_S}"/>')
a(f'<rect x="{BX}" y="{BTOP-34}" width="{BW}" height="5" fill="{STONE_D}"/>')
a(f'<path d="M{BX-1} {BTOP-33}L{BX+BW/2} {BTOP-48}L{BX+BW+1} {BTOP-33}Z" fill="#B0C860"/>')
a(f'<path d="M{BX+BW/2} {BTOP-48}L{BX+BW+1} {BTOP-33}H{BX+BW/2}Z" fill="#98AC44"/>')

# Michigan Theater: tan brick center bay with three arched windows, stepped parapet, corner turrets,
# vertical MICHIGAN sign and a bulb marquee, between two-story brick neighbors
TAN, TAN_D, BRICK = "#2C7F93", "#1D687C", "#0E4E60"
a(f'<rect x="508" y="174" width="52" height="{GROUND-174}" fill="{BRICK}"/><rect x="505" y="171" width="58" height="5" fill="#0A4252"/>')
a(f'<rect x="652" y="178" width="58" height="{GROUND-178}" fill="{BRICK}"/><rect x="649" y="175" width="64" height="5" fill="#0A4252"/>')
for (fx, fw) in ((508, 52), (652, 58)):
    windows(fx + 2, 182, fw - 4, 24, 3, 1, 0.9, arched=True)
    a(f'<rect x="{fx+4}" y="{GROUND-22}" width="{fw-8}" height="16" fill="{WIN}" opacity="0.4"/>')
a(f'<path d="M562 142H588V134L606 122L624 134V142H650V{GROUND}H562Z" fill="{TAN}"/>')
a(f'<circle cx="606" cy="133" r="3.2" fill="{CREAM}"/>')
for tx in (560, 644):
    a(f'<rect x="{tx}" y="132" width="10" height="{GROUND-132}" fill="{TAN_D}"/><circle cx="{tx+5}" cy="131" r="5.5" fill="{TAN_D}"/><rect x="{tx+4}" y="122" width="2" height="5" fill="{TAN_D}"/>')
for wx in (575, 597, 619):
    a(f'<path d="M{wx} 196V160a6 6 0 0 1 12 0V196Z" fill="{WIN}" opacity="0.85"/><path d="M{wx+6} 156V196M{wx} 176H{wx+12}" stroke="{TAN_D}" stroke-width="1.2"/>')
# vertical sign
a(f'<rect x="536" y="34" width="26" height="172" rx="3" fill="#3F5E10" stroke="{CREAM}" stroke-width="1.6"/>')
for i, ch in enumerate("MICHIGAN"):
    a(f'<text x="549" y="{58+i*19.5:.1f}" text-anchor="middle" font-family="{FONT_D}" font-weight="900" font-size="17" fill="{CREAM}">{ch}</text>')
for i, by in enumerate(range(40, 202, 8)):
    a(f'<circle class="bulb b{i%2}" cx="539.5" cy="{by}" r="1.5" fill="{WIN}"/><circle class="bulb b{(i+1)%2}" cx="558.5" cy="{by}" r="1.5" fill="{WIN}"/>')
# marquee
a(f'<rect x="542" y="200" width="128" height="24" fill="{SIL}" stroke="{CREAM}" stroke-width="1.6"/>')
a(f'<text x="606" y="210" text-anchor="middle" font-family="{FONT_B}" font-weight="700" font-size="6.5" letter-spacing="1.6" fill="{WIN}">NOW SHOWING</text>')
a(f'<text x="606" y="220.5" text-anchor="middle" font-family="{FONT_D}" font-weight="900" font-size="10" letter-spacing="0.4" fill="{CREAM}">YOUR NEXT HOME</text>')
for i, bx in enumerate(range(545, 670, 6)):
    a(f'<circle class="bulb b{i%2}" cx="{bx}" cy="202.5" r="1.4" fill="{WIN}"/><circle class="bulb b{(i+1)%2}" cx="{bx}" cy="221.5" r="1.4" fill="{WIN}"/>')
a(f'<rect x="576" y="226" width="60" height="18" fill="{WIN}" opacity="0.45"/>')

# ---- HURON RIVER, TREE TOWN ----------------------------------------------------
tree(724, 17); pine(748, 60, PINE2); tree(772, 15)

# ---- YPSILANTI -------------------------------------------------------------
# Ypsilanti Water Tower: tapered limestone shaft, corbelled band with round windows, tall slate dome
LIME, LIME_D, LIME_L, SLATE, SLATE_L = "#B3D3C9", "#8DB3A8", "#9CC2B7", "#0B4E62", "#1B6A80"
a(f'<ellipse cx="830" cy="{GROUND}" rx="66" ry="150" fill="url(#flood)"/>')
a(f'<path d="M798 {GROUND}L802 102H858L862 {GROUND}Z" fill="{LIME}"/>')
a(f'<path d="M846 102H858L862 {GROUND}H849Z" fill="{LIME_D}"/>')
for cy in range(110, GROUND - 3, 7):
    a(f'<path d="M801 {cy}H859" stroke="{LIME_L}" stroke-width="0.9" opacity="0.8"/>')
a(f'<path d="M818 {GROUND}V229a6 6 0 0 1 12 0V{GROUND}Z" fill="#0E4A5C"/>')
for (wx, wy) in ((815, 116), (837, 116)):
    a(f'<circle cx="{wx}" cy="{wy}" r="3.6" fill="#0E4A5C" stroke="{LIME_D}" stroke-width="1.2"/>')
a(f'<rect x="796" y="94" width="68" height="8" fill="{LIME_D}"/><rect x="799" y="102" width="62" height="3" fill="#76A094"/>')
a(f'<path d="M800 94V66C800 30 860 30 860 66V94Z" fill="{SLATE}"/>')
a(f'<path d="M842 36C856 42 860 54 860 66V94H846V66C846 52 846 42 842 36Z" fill="#083D4D"/>')
for k, sy in enumerate(range(44, 94, 6)):
    a(f'<path d="M{801 if sy > 56 else 806} {sy}Q830 {sy+2.5} {859 if sy > 56 else 854} {sy}" stroke="{SLATE_L}" stroke-width="0.9" fill="none"/>')
a(f'<rect x="828" y="27" width="4" height="7" fill="{SLATE}"/>')
# bust of Demetrios Ypsilantis and the two flagpoles out front
a(f'<rect x="826" y="{GROUND-16}" width="8" height="16" fill="#E6F1EF"/><rect x="824" y="{GROUND-17}" width="12" height="3" fill="#E6F1EF"/>')
a(f'<path d="M824 {GROUND-17}q6 -7 12 0Z" fill="#E6F1EF"/><circle cx="830" cy="{GROUND-23}" r="3.2" fill="#E6F1EF"/>')
for (px, flag) in ((812, "us"), (848, "gr")):
    a(f'<path d="M{px} {GROUND}V186" stroke="#C9DCDD" stroke-width="1.2"/>')
    fx, fy = px + 0.6, 187
    if flag == "us":
        # the American flag stays red, white and blue
        for s in range(7):
            a(f'<rect x="{fx}" y="{fy + s*1.3:.1f}" width="14" height="1.3" fill="{"#B8333B" if s % 2 == 0 else "#F5F9F8"}"/>')
        a(f'<rect x="{fx}" y="{fy}" width="6" height="5.2" fill="#24407A"/>')
        continue
    for s in range(9):
        a(f'<rect x="{fx}" y="{fy + s*1.0:.1f}" width="14" height="1" fill="{"#2D6DB5" if s % 2 == 0 else "#F5F9F8"}"/>')
    a(f'<rect x="{fx}" y="{fy}" width="5" height="5" fill="#2D6DB5"/><path d="M{fx+2.5} {fy}V{fy+5}M{fx} {fy+2.5}H{fx+5}" stroke="#F5F9F8" stroke-width="1"/>')

# Freight House: long brick depot with a deep overhanging roof and a painted sign
a(f'<path d="M878 194L894 178H1006L1022 194Z" fill="#0B3F4E"/>')
a(f'<rect x="888" y="193" width="126" height="{GROUND-193}" fill="#4E6B22"/>')
for dx in (900, 938, 976):
    a(f'<rect x="{dx}" y="208" width="24" height="36" fill="#3B5419"/><path d="M{dx} 208l24 36M{dx+24} 208l-24 36" stroke="#5E7F2A" stroke-width="1.2"/>')
a(f'<rect x="914" y="196" width="76" height="10" rx="1.5" fill="{CREAM}"/>')
a(f'<text x="952" y="203.8" text-anchor="middle" font-family="{FONT_B}" font-weight="800" font-size="6.8" letter-spacing="1.3" fill="#3B5419">FREIGHT HOUSE</text>')
a(f'<path d="M1022 194h8v50h-8Z" fill="{SIL}"/>')

# Cross Street storefronts
storefront(1036, 54, 96, 3); storefront(1092, 46, 112, 3); storefront(1140, 60, 84, 3); storefront(1202, 44, 100, 2)
# Historic East Side houses
tree(1262, 18); house(1284, 40, 40, 24); pine(1342, 70, PINE2); house(1362, 36, 34, 22); tree(1420, 20); pine(1440, 60)

# rail line
a(f'<rect x="0" y="{GROUND}" width="{W}" height="3" fill="#0A2F3A"/>')
for tx in range(0, W, 14):
    a(f'<rect x="{tx}" y="{GROUND+3}" width="8" height="2" fill="#0A2F3A"/>')

# train: two cars and a locomotive, rolling in to stop at the Freight House
a('<g class="train"><g class="train-in">')
for i in range(2):
    cx = 884 + i * 92
    a(f'<rect x="{cx}" y="218" width="88" height="22" rx="3" fill="{SIGN}"/><rect x="{cx}" y="218" width="88" height="4" rx="2" fill="#16748C"/>')
    for k in range(5):
        a(f'<rect x="{cx+8+k*15.5}" y="225" width="9" height="7" rx="1" fill="{WIN}" opacity="0.9"/>')
    a(f'<circle cx="{cx+14}" cy="241" r="3.2" fill="{SIL}"/><circle cx="{cx+74}" cy="241" r="3.2" fill="{SIL}"/>')
a(f'<path d="M1070 240V222q0-6 6-6h68q14 0 20 12l6 12Z" fill="{PINE2}"/>')
a(f'<rect x="1080" y="222" width="13" height="9" rx="1" fill="{SIL}"/><rect x="1099" y="222" width="13" height="9" rx="1" fill="{SIL}"/><path d="M1140 220h8l9 11h-17Z" fill="{SIL}"/>')
a(f'<rect x="1070" y="233" width="100" height="3" fill="{PINE}"/>')
a(f'<circle cx="1084" cy="241" r="3.2" fill="{SIL}"/><circle cx="1130" cy="241" r="3.2" fill="{SIL}"/><circle cx="1156" cy="241" r="3.2" fill="{SIL}"/>')
a(f'<circle cx="1167" cy="233" r="2.4" fill="{CREAM}"/>')
a('</g></g>')

# Huron River with a kayak
a(f'<rect x="0" y="{GROUND+6}" width="{W}" height="12" fill="#0B5A70"/>')
for wx in range(10, W, 46):
    a(f'<path d="M{wx} {GROUND+12}q6 -3 12 0" stroke="#5FB4CF" stroke-width="1.2" fill="none" opacity="0.6"/>')
a(f'<path d="M688 253q22 6 44 0q-22 -3 -44 0Z" fill="{PINE2}"/><circle cx="710" cy="247.5" r="2.6" fill="{SIL}"/><path d="M700 245l20 7" stroke="{CREAM}" stroke-width="1.4" stroke-linecap="round"/>')
a('</svg>')

Path(__file__).parent.joinpath("src/partials/skyline.svg").write_text("".join(out))
print("skyline written,", sum(len(x) for x in out), "bytes")
