#!/usr/bin/env python3
"""MANUAL bespoke: Northern Hotel, Billings (13000369), 1942/1950/1960.
Photos PDF is NPS not-digitized placeholder (1p, viewed); sculpted from
nomination Section 7 text only, labelled as such. No generic generator.
Evidence: ten-story Modern building, square footprint 133x133ft, two-story
base surmounted by L-shaped eight-story tower at NW corner (wings along
N Broadway west + First Ave North north), approx 129ft incl mechanical
penthouses; reinforced concrete + brick Flemish bond; ground floor polished
rainbow granite, large storefront windows, primary entrances on both street
facades with flat-roofed stainless marquis, canted corner entry at NW with
40ft blade sign; second floor projecting Indiana limestone bands framing
central six windows; upper fenestration north 8/floor pattern 1-6-1, west
11/floor pattern 1-6-3-1, openings 5'4"x4', blond brick connecting windows;
rear inner facades 11 (east) + 6 (south) windows/floor, no blond brick;
east end of north wing 3 window columns; south end of west wing exterior
metal fire escape, 8 landings, flanked by single windows; flat roofs, stone
coping, brick mechanical penthouses east (smaller) + west (larger, NORTHERN
letters, round window); base inside L flat-roofed, south alley wall blank
with vents + 2 recessed entrances, east alley wall blank ends + centre
2/3-story back-of-house section with small windows/doors + small penthouse.
FOOTPRINT: Overture polygon 45.6x40.0m in local axes vs text 40.5x40.5m
(133ft sq) -- oversized ~5m in NW-SE axis, NW corner stepped notch
(1.3x5.9m) read as canted-entry recess; model rooted to footprint outer
planes, flagged. Overture height 39.0m ~= text 129ft (39.3m) incl
penthouses; main eave/parapet set 35.6m, total 39.3m.
Local: x NW->SE (west facade x=-22.8, east x=+22.6), y SW->NE
(south y=-20, north y=+20); rotate -55.3deg to plan.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_common import Builder, footprint, P
import footprints
FOOTPRINTS=[
 {'gersId':'4263403d-ac8c-41ef-91b7-9047375b2e24','version':1,
  'outline':[[-108.5051828,45.7822736],[-108.505546,45.782099],[-108.505213,45.7817614],[-108.5047872,45.7819659],[-108.5051117,45.7822946],[-108.505174,45.7822647],[-108.5051828,45.7822736]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import write_model

REF, GERS = "13000369", "4263403d-ac8c-41ef-91b7-9047375b2e24"
THETA = math.radians(-55.3)
BASE, EAVE, TOTAL = 8.6, 35.6, 39.3
X0, X1, Y0, Y1 = -22.8, 22.6, -20.0, 20.0
IX, IY = -8.8, 6.0          # inner corner of L tower (wing depth ~14m)

def rotate(B):
    c, s = math.cos(THETA), math.sin(THETA)
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            v = bucket[key]
            for i in range(0, len(v), 3):
                px, py = v[i], -v[i + 2]
                v[i], v[i + 2] = px * c - py * s, -(px * s + py * c)

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    ctr = [0, 0]
    # ---- two-story base, following footprint incl NW notch
    base_poly = [[X0, Y0], [X1, Y0], [X1, Y1], [-21.5, Y1], [-21.5, 14.2], [X0, 14.2]]
    for i in range(len(base_poly)):
        a, b = base_poly[i], base_poly[(i + 1) % len(base_poly)]
        B.wall(a, b, BASE, "wall", 0, 0, ref=ctr)
    # rainbow-granite ground floor on street facades (trim material)
    B.strip([X0, Y0], [X0, 14.2], 0, 4.9, "trim", 0.06, ref=ctr)      # west
    B.strip([-21.5, Y1], [X1, Y1], 0, 4.9, "trim", 0.06, ref=ctr)     # north
    B.strip([X0, 14.2], [-21.5, 14.2], 0, 4.9, "trim", 0.06, ref=ctr)
    B.strip([-21.5, 14.2], [-21.5, Y1], 0, 4.9, "trim", 0.06, ref=ctr)
    # header board above north storefronts
    B.strip([-21.5, Y1], [X1, Y1], 4.35, 4.9, "accent", 0.10, ref=ctr)
    B.strip([X0, Y0], [X0, 14.2], 4.55, 4.9, "accent", 0.10, ref=ctr)
    # canted corner entry: diagonal glass wall closing the notch, door in it
    ca, cb = [X0, 14.2], [-21.5, Y1]
    B.wall(ca, cb, 4.9, "accent", 0, 0.02, ref=ctr)
    B.door(ca, cb, 0.5, w=1.3, h0=0.1, h1=3.4, ref=ctr, transom_h=0.5)
    # ---- storefronts + entrances
    west = ([X0, Y0], [X0, 14.2]); wl = 34.2
    def tw(y): return (y - Y0) / wl
    for y in (12.0, 9.0, 6.0, 3.0, -4.0, -6.9, -9.8, -12.7, -15.6, -18.4):
        B.window(west[0], west[1], tw(y), 2.0, 0.75, 4.05, mullions=2, ref=ctr)
    B.door(west[0], west[1], tw(-0.8), w=2.4, h0=0.1, h1=3.6, ref=ctr, transom_h=0.6)
    g.box("trim", [X0 - 1.15, 4.62, 0.8], [2.3, 0.28, 6.4])           # Broadway marquis
    north = ([-21.5, Y1], [X1, Y1]); nl = X1 + 21.5
    def tn(x): return (x + 21.5) / nl
    for x in (-18.5, -15.0, -11.5, -4.0, 0.0, 4.0, 12.0, 16.0, 20.0):
        B.window(north[0], north[1], tn(x), 2.0, 0.75, 4.05, mullions=2, ref=ctr)
    B.door(north[0], north[1], tn(-7.8), w=2.4, h0=0.1, h1=3.6, ref=ctr, transom_h=0.6)
    g.box("trim", [-7.8, 4.62, -(Y1 + 1.15)], [6.4, 0.28, 2.3])       # First Ave marquis
    B.door(north[0], north[1], tn(8.0), w=1.8, h0=0.1, h1=3.4, ref=ctr, transom_h=0.5)
    g.box("trim", [8.0, 4.45, -(Y1 + 0.7)], [3.4, 0.22, 1.4])         # secondary canopy
    # 40ft blade sign at NW corner above canted entry
    g.box("accent", [-23.15, 11.0, -20.15], [0.42, 12.2, 2.1])
    for i in range(7):
        g.box("trim", [-23.42, 6.2 + i * 1.55, -20.15], [0.12, 0.9, 1.55])
    # ---- L tower walls (8 stories above base)
    tower = [([X0, Y0], [X0, Y1]), ([X0, Y1], [X1, Y1]),          # west, north outer
             ([X1, Y1], [X1, IY]), ([X1, IY], [IX, IY]),          # east end, inner south
             ([IX, IY], [IX, Y0]), ([IX, Y0], [X0, Y0])]          # inner east, south end
    tctr = [-15, 12]
    for a, b in tower:
        # ref inside nearest wing
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        ref = [-15, my] if mx < IX + 1 and my < IY else [mx, 13]
        if a == [IX, Y0]:
            ref = [-15, -10]
        B.wall(a, b, EAVE, "wall", BASE, 0, ref=ref)
        B.strip(a, b, EAVE - 0.32, EAVE + 0.12, "trim", 0.09, ref=ref)  # stone coping
    # roofs: L tower slab + base roof inside L
    for poly, h in [([[X0, Y0], [IX, Y0], [IX, IY], [X1, IY], [X1, Y1], [X0, Y1]], EAVE - 0.05),
                    ([[IX, Y0], [X1, Y0], [X1, IY], [IX, IY]], BASE - 0.05)]:
        B.roof_slab(poly, h, "roof")
    B.strip([IX, Y0], [X1, Y0], BASE - 0.3, BASE + 0.1, "trim", 0.08, ref=[6, -7])
    B.strip([X1, Y0], [X1, IY], BASE - 0.3, BASE + 0.1, "trim", 0.08, ref=[6, -7])
    # ---- upper fenestration
    north_x = [-17.5, -12, -8, -4, 0, 4, 8, 17.5]                  # 1-6-1
    west_y = [17.5, 13.5, 10.2, 6.9, 3.6, 0.3, -3.0, -7.5, -10.8, -14.1, -17.4]  # 1-6-3-1
    floors = [(5.9, 7.53)] + [(BASE + i * 3.375 + 0.85, BASE + i * 3.375 + 2.48) for i in range(8)]
    nseg = ([X0, Y1], [X1, Y1]); wseg = ([X0, Y0], [X0, Y1])
    for fi, (h0, h1) in enumerate(floors):
        # blond-brick panel connecting central six (street facades)
        B.rect(nseg[0], nseg[1], (0 - X0) / (X1 - X0), 21.0, h0 + 0.38, h1 - 0.38, "trim", 0.03, ref=[0, 13])
        B.rect(wseg[0], wseg[1], (5.2 - Y0) / 40.0, 18.0, h0 + 0.38, h1 - 0.38, "trim", 0.03, ref=[-15, 5])
        if fi == 0:  # Indiana limestone bands framing floor-2 central six
            for seg, t, wdt, ref in [(nseg, (0 - X0) / (X1 - X0), 23.5, [0, 13]),
                                     (wseg, (5.2 - Y0) / 40.0, 20.5, [-15, 5])]:
                B.rect(seg[0], seg[1], t, wdt, h1 + 0.22, h1 + 0.55, "trim", 0.12, ref=ref)
                B.rect(seg[0], seg[1], t, wdt, h0 - 0.55, h0 - 0.22, "trim", 0.12, ref=ref)
        for x in north_x:
            B.window(nseg[0], nseg[1], (x - X0) / (X1 - X0), 1.22, h0, h1, ref=[0, 13])
        for y in west_y:
            B.window(wseg[0], wseg[1], (y - Y0) / 40.0, 1.22, h0, h1, ref=[-15, 5])
    # rear inner facades, 8 tower floors: east inner 11, south inner 6
    eseg = ([IX, Y0], [IX, IY]); sseg = ([IX, IY], [X1, IY])
    for i in range(8):
        h0 = BASE + i * 3.375 + 0.85; h1 = h0 + 1.63
        for k in range(11):
            y = -18.0 + k * 2.25
            B.window(eseg[0], eseg[1], (y - Y0) / (IY - Y0), 0.9, h0, h1, ref=[-15, -7])
        for k in range(6):
            x = -4.0 + k * 4.8
            B.window(sseg[0], sseg[1], (x - IX) / (X1 - IX), 1.22, h0, h1, ref=[6, 13])
        # east end of north wing: 3 columns (normal / small square / vertical)
        end = ([X1, IY], [X1, Y1])
        B.window(end[0], end[1], (17 - IY) / 14.0, 1.22, h0, h1, ref=[6, 13])
        B.window(end[0], end[1], (13 - IY) / 14.0, 0.8, h0 + 0.35, h0 + 1.15, ref=[6, 13])
        B.window(end[0], end[1], (9 - IY) / 14.0, 0.8, h0, h1, ref=[6, 13])
        # south end of west wing: single windows flanking fire escape
        send = ([IX, Y0], [X0, Y0])
        for x in (-20.0, -11.5):
            B.window(send[0], send[1], (x - IX) / (X0 - IX), 1.0, h0, h1, ref=[-15, -10])
    # fire escape: 8 landings + stepped diagonal stairs, south end wall
    for i in range(8):
        h = BASE + i * 3.375 + 0.55
        g.box("accent", [-15.8, h, -(Y0 - 0.75)], [5.6, 0.14, 1.5])
        g.box("accent", [-15.8, h + 0.95, -(Y0 - 1.45)], [5.6, 0.07, 0.07])
        if i < 7:
            for s in range(7):
                g.box("accent", [-18.1 + s * 0.72, h + 0.35 + s * 0.44, -(Y0 - 0.75)],
                      [0.78, 0.09, 1.1])
    g.box("accent", [-13.2, BASE - 1.2, -(Y0 - 0.75)], [0.12, 2.6, 0.12])  # retractable drop
    # ---- penthouses
    def penthouse(x0, x1, y0, y1, top):
        c = [(x0 + x1) / 2, (y0 + y1) / 2]
        for a, b in [([x0, y1], [x1, y1]), ([x1, y1], [x1, y0]),
                     ([x1, y0], [x0, y0]), ([x0, y0], [x0, y1])]:
            B.wall(a, b, top, "wall", EAVE, 0, ref=c)
        B.roof_slab([[x0, y0], [x1, y0], [x1, y1], [x0, y1]], top + 0.02, "roof")
        return c
    penthouse(-20.0, -11.0, -2.0, 10.0, TOTAL)                      # west, larger
    B.rect([-20, -2], [-20, 10], 0.5, 9.0, 37.6, 38.7, "trim", 0.08, ref=[-15.5, 4])  # NORTHERN band
    B.disc([-20, 10], [-11, 10], 0.5, 1.1, 37.6, "accent", 0.08, ref=[-15.5, 4])      # round window N
    B.door([-20, 10], [-11, 10], 0.18, w=1.0, h0=EAVE, h1=EAVE + 2.2, ref=[-15.5, 4])
    for y in (0.5, 4.0, 7.5):
        B.window([-11, -2], [-11, 10], (y + 2) / 12.0, 1.0, 36.6, 38.0, ref=[-15.5, 4])
    B.door([-11, -2], [-20, -2], 0.5, w=1.0, h0=EAVE, h1=EAVE + 2.2, ref=[-15.5, 4])
    penthouse(12.0, 20.0, 9.0, 17.0, 38.4)                          # east, smaller
    B.disc([20, 9], [20, 17], 0.5, 1.6, 37.7, "trim", 0.08, ref=[16, 13])            # logo disc E
    for x in (13.5, 15.5, 17.5, 19.0):
        B.window([12, 9], [20, 9], (x - 12) / 8.0, 0.9, 36.6, 37.9, ref=[16, 13])
    B.door([12, 17], [20, 17], 0.5, w=1.0, h0=EAVE, h1=EAVE + 2.2, ref=[16, 13])
    B.door([20, 9], [12, 9], 0.12, w=1.0, h0=EAVE, h1=EAVE + 2.2, ref=[16, 13])
    # ---- alley base walls: south blank + vents + end entrances
    sbase = ([X0, Y0], [IX, Y0])
    for x in (-18, -13):
        B.rect(sbase[0], sbase[1], (x - X0) / (IX - X0), 0.9, 5.6, 6.4, "accent", 0.07, ref=[-15, -10])
    for x in (IX + 3, X1 - 3):
        seg = ([IX, Y0], [X1, Y0])
        B.door(seg[0], seg[1], (x - IX) / (X1 - IX), w=1.4, h0=0.1, h1=3.0, ref=[6, -7])
    for x in (0, 8, 16):
        seg = ([IX, Y0], [X1, Y0])
        B.rect(seg[0], seg[1], (x - IX) / (X1 - IX), 0.9, 5.8, 6.6, "accent", 0.07, ref=[6, -7])
    # east alley centre back-of-house: raised 3rd story + small penthouse
    g.box("wall", [X1 - 1.6, (BASE + 11.6) / 2, 0], [3.2, 11.6 - BASE, 13.0])
    g.box("roof", [X1 - 1.6, 11.68, 0], [3.5, 0.16, 13.3])
    g.box("wall", [X1 - 2.2, 12.6, 0], [2.4, 1.9, 4.5])
    ebase = ([X1, Y0], [X1, IY])
    for y in (-4.5, -2.0, 0.5, 3.0, 5.0):
        B.window(ebase[0], ebase[1], (y - Y0) / (IY - Y0), 0.95, 5.5, 7.3, ref=[6, -7])
        B.window(ebase[0], ebase[1], (y - Y0) / (IY - Y0), 0.95, 9.2, 10.9, ref=[6, -7])
    for y in (-14, 0):
        B.rect(ebase[0], ebase[1], (y - Y0) / (IY - Y0), 2.4, 0.5, 3.4, "trim", 0.07, ref=[6, -7])  # infilled
    B.door(ebase[0], ebase[1], ( -8 - Y0) / (IY - Y0), w=2.0, h0=0.1, h1=3.2, ref=[6, -7])
    B.door(ebase[0], ebase[1], (4.8 - Y0) / (IY - Y0), w=1.1, h0=0.1, h1=3.0, ref=[6, -7])
    # base-roof mechanical vents
    for x, y in [(2, -12), (14, -4), (6, 2)]:
        g.box("accent", [x, BASE + 0.55, -y], [1.6, 1.1, 1.6])
    rotate(B)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Northern Hotel", GERS, B,
                [0.48, 0.30, 0.24, 1], [0.38, 0.37, 0.36, 1], [0.16, 0.20, 0.24, 1],
                EAVE, TOTAL,
                "Manual bespoke from nomination Section 7 text only (Photos PDF is NPS "
                "not-digitized placeholder). 10-story Modern: 2-story granite-fronted base, "
                "L-shaped 8-story brick tower NW, marquis entrances, canted corner + 40ft "
                "blade sign, 1-6-1 north / 1-6-3-1 west fenestration, limestone floor-2 "
                "bands, fire escape south end, brick penthouses; eave 35.6m total 39.3m "
                "(text ~129ft incl penthouses). Footprint 45.6x40.0m vs text 133ft sq + NW "
                "notch flagged. No generator, no photo textures.",
                texture="brick")
