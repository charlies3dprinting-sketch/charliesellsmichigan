#!/usr/bin/env python3
"""Draws the Ann Arbor -> Ypsi dusk skyline used across the site. Writes src/partials/skyline.svg.
Left to right roughly follows the map: downtown Ann Arbor and a campus clock tower, the theater marquee,
Kerrytown brick, Tree Town, the Depot Town freight house with a train, the Ypsilanti water tower, Water Street.
"""
import random
from pathlib import Path

random.seed(48197)
W, GROUND = 1440, 244
SIL, FAR, FAR_TREE = "#032833", "#0A4658", "#073D4C"
WIN, CREAM = "#FFE7A3", "#F3EBD3"
PINE, PINE2, LEAF = "#98AC44", "#B0C860", "#0D4A3E"
SIGN = "#0E5A6E"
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


a(f'<svg class="skyline" viewBox="0 0 {W} 260" preserveAspectRatio="xMidYMax slice" role="img" aria-label="Illustrated skyline from downtown Ann Arbor to Depot Town and the Ypsilanti water tower at dusk">')

# stars and moon
for _ in range(26):
    a(f'<circle cx="{random.uniform(0, W):.0f}" cy="{random.uniform(6, 70):.0f}" r="{random.choice([1, 1.2, 1.6])}" fill="{CREAM}" opacity="{random.choice([0.35, 0.5, 0.7])}"/>')
a(f'<path d="M1206 22a18 18 0 1 0 14 30a14 14 0 1 1 -14 -30Z" fill="{CREAM}" opacity="0.9"/>')

# far layer: distant rooftops and tree line
x = 0
while x < W:
    w = random.randint(34, 80); h = random.randint(36, 96)
    a(f'<rect x="{x}" y="{GROUND-h}" width="{w}" height="{h}" fill="{FAR}"/>')
    x += w + random.randint(-6, 10)
for i in range(0, W + 30, 26):
    a(f'<circle cx="{i}" cy="{GROUND-14-random.randint(0, 12)}" r="{random.randint(14, 22)}" fill="{FAR_TREE}"/>')

# downtown Ann Arbor
for (bx, bw, bh, cols, rows) in [(64, 46, 110, 3, 6), (112, 58, 150, 4, 8), (172, 40, 128, 2, 7), (214, 64, 182, 4, 10), (280, 50, 124, 3, 6)]:
    a(f'<rect x="{bx}" y="{GROUND-bh}" width="{bw}" height="{bh}" fill="{SIL}"/>')
    a(f'<rect x="{bx-3}" y="{GROUND-bh}" width="{bw+6}" height="5" fill="{SIL}"/>')
    windows(bx + 4, GROUND - bh + 10, bw - 8, bh - 22, cols, rows, 0.42)

# campus clock tower
a(f'<rect x="344" y="62" width="40" height="{GROUND-62}" fill="{SIL}"/>')
a(f'<rect x="338" y="58" width="52" height="10" fill="{SIL}"/><rect x="350" y="38" width="28" height="22" fill="{SIL}"/>')
a(f'<path d="M350 38L364 20L378 38Z" fill="{SIL}"/>')
a(f'<circle cx="364" cy="86" r="11" fill="{CREAM}"/><path d="M364 86V79M364 86l5 3" stroke="{SIL}" stroke-width="2" stroke-linecap="round"/>')
for wy in range(110, 230, 18):
    a(f'<rect x="352" y="{wy}" width="5" height="11" fill="{WIN}" opacity="0.7"/><rect x="371" y="{wy}" width="5" height="11" fill="{WIN}" opacity="0.55"/>')
pine(410, 78)

# theater with a vertical blade sign and a bulb marquee
a(f'<rect x="446" y="128" width="168" height="{GROUND-128}" fill="{SIL}"/><rect x="440" y="124" width="180" height="6" fill="{SIL}"/>')
windows(460, 134, 140, 26, 6, 1, 0.8, arched=True)
a(f'<rect x="496" y="44" width="30" height="120" rx="3" fill="{SIGN}" stroke="{CREAM}" stroke-width="2"/>')
for i, ch in enumerate("SOLD"):
    a(f'<text x="511" y="{76+i*25}" text-anchor="middle" font-family="Big Shoulders Display, Impact, sans-serif" font-weight="900" font-size="22" fill="{CREAM}">{ch}</text>')
for i, by in enumerate(range(50, 162, 9)):
    a(f'<circle class="bulb b{i%2}" cx="499.5" cy="{by}" r="1.8" fill="{WIN}"/><circle class="bulb b{(i+1)%2}" cx="522.5" cy="{by}" r="1.8" fill="{WIN}"/>')
a(f'<rect x="452" y="164" width="156" height="42" fill="{SIGN}" stroke="{CREAM}" stroke-width="2"/>')
a(f'<text x="530" y="180" text-anchor="middle" font-family="Libre Franklin, Arial, sans-serif" font-weight="700" font-size="8.5" letter-spacing="2" fill="{WIN}">NOW SHOWING</text>')
a(f'<text x="530" y="199" text-anchor="middle" font-family="Big Shoulders Display, Impact, sans-serif" font-weight="900" font-size="17" fill="{CREAM}">YOUR NEXT HOME</text>')
for i, bx in enumerate(range(456, 606, 8)):
    a(f'<circle class="bulb b{i%2}" cx="{bx}" cy="167.5" r="1.8" fill="{WIN}"/><circle class="bulb b{(i+1)%2}" cx="{bx}" cy="202.5" r="1.8" fill="{WIN}"/>')
a(f'<rect x="490" y="212" width="80" height="32" fill="{WIN}" opacity="0.35"/>')

# Kerrytown brick
a(f'<rect x="626" y="150" width="74" height="{GROUND-150}" fill="{SIL}"/><path d="M622 150h82l-6 -10h-70Z" fill="{SIL}"/>')
windows(632, 158, 62, 70, 3, 3, 0.7, arched=True)

# Tree Town
tree(718, 20); tree(748, 24); pine(774, 70, PINE2)

# Depot Town freight house
a(f'<path d="M770 192L860 158L952 192Z" fill="#0A3340"/>')
a(f'<rect x="778" y="190" width="166" height="{GROUND-190}" fill="{SIL}"/>')
a(f'<rect x="816" y="196" width="90" height="16" rx="2" fill="{CREAM}"/>')
a(f'<text x="861" y="208" text-anchor="middle" font-family="Libre Franklin, Arial, sans-serif" font-weight="800" font-size="9.5" letter-spacing="1.5" fill="{SIL}">DEPOT TOWN</text>')

# Ypsilanti water tower
a(f'<path d="M962 {GROUND}h48l-6 -20h-36Z" fill="#0D4555"/>')
a(f'<rect x="969" y="80" width="34" height="{GROUND-104}" fill="#0D4555"/><rect x="996" y="80" width="7" height="{GROUND-104}" fill="#1A6377"/>')
for cy in range(92, 220, 14):
    a(f'<path d="M969 {cy}h34" stroke="#0A3A48" stroke-width="1"/>')
a(f'<rect x="962" y="54" width="48" height="30" fill="#0D4555"/><rect x="1002" y="54" width="8" height="30" fill="#1A6377"/>')
for wx in (967, 978, 989, 1000):
    a(f'<path d="M{wx} 76v-9a2.5 2.5 0 0 1 5 0v9Z" fill="{WIN}" opacity="0.85"/>')
a(f'<path d="M960 56Q986 14 1012 56Z" fill="#0D4555"/><path d="M986 26V12" stroke="#0D4555" stroke-width="2.5"/>')

# Water Street / Cross Street storefronts
for (bx, bw, bh) in [(1024, 64, 96), (1092, 52, 122), (1148, 70, 88), (1222, 66, 112)]:
    a(f'<rect x="{bx}" y="{GROUND-bh}" width="{bw}" height="{bh}" fill="{SIL}"/><rect x="{bx-3}" y="{GROUND-bh}" width="{bw+6}" height="6" fill="{SIL}"/>')
    windows(bx + 4, GROUND - bh + 12, bw - 8, bh - 44, 3, 2, 0.75, arched=True)
    a(f'<rect x="{bx+6}" y="{GROUND-26}" width="{bw-12}" height="20" fill="{WIN}" opacity="0.3"/>')
pine(1306, 84); tree(1340, 22); pine(1372, 64, PINE2); tree(1404, 26); pine(1432, 74)

# rail line
a(f'<rect x="0" y="{GROUND}" width="{W}" height="3" fill="#0A2F3A"/>')
for tx in range(0, W, 14):
    a(f'<rect x="{tx}" y="{GROUND+3}" width="8" height="2" fill="#0A2F3A"/>')

# train: three cars and a locomotive, parked at Depot Town
a('<g class="train"><g class="train-in">')
for i in range(3):
    cx = 520 + i * 104
    a(f'<rect x="{cx}" y="214" width="98" height="26" rx="3" fill="{SIGN}"/><rect x="{cx}" y="214" width="98" height="5" rx="2" fill="#16748C"/>')
    for k in range(6):
        a(f'<rect x="{cx+8+k*15}" y="222" width="9" height="8" rx="1" fill="{WIN}" opacity="0.9"/>')
    a(f'<circle cx="{cx+16}" cy="241" r="3.5" fill="{SIL}"/><circle cx="{cx+82}" cy="241" r="3.5" fill="{SIL}"/>')
a(f'<path d="M832 240V218q0-6 6-6h78q14 0 22 14l6 14Z" fill="{PINE2}"/>')
a(f'<rect x="842" y="219" width="14" height="10" rx="1" fill="{SIL}"/><rect x="862" y="219" width="14" height="10" rx="1" fill="{SIL}"/><path d="M916 216h8l10 12h-18Z" fill="{SIL}"/>')
a(f'<rect x="832" y="231" width="112" height="3" fill="{PINE}"/>')
a(f'<circle cx="848" cy="241" r="3.5" fill="{SIL}"/><circle cx="900" cy="241" r="3.5" fill="{SIL}"/><circle cx="930" cy="241" r="3.5" fill="{SIL}"/>')
a(f'<circle cx="942" cy="232" r="2.5" fill="{CREAM}"/>')
a('</g></g>')

# Huron River with a kayak
a(f'<rect x="0" y="{GROUND+6}" width="{W}" height="12" fill="#0B5A70"/>')
for wx in range(10, W, 46):
    a(f'<path d="M{wx} {GROUND+12}q6 -3 12 0" stroke="#5FB4CF" stroke-width="1.2" fill="none" opacity="0.6"/>')
a(f'<path d="M268 253q22 6 44 0q-22 -3 -44 0Z" fill="{PINE2}"/><circle cx="290" cy="247.5" r="2.6" fill="{SIL}"/><path d="M280 245l20 7" stroke="{CREAM}" stroke-width="1.4" stroke-linecap="round"/>')
a('</svg>')

Path(__file__).parent.joinpath("src/partials/skyline.svg").write_text("".join(out))
print("skyline written,", sum(len(x) for x in out), "bytes")
