#!/usr/bin/env python3
"""MANUAL bespoke: McKinley Elementary School (100006311), Billings,
1906 J.G. Link, eight-room school; 2015 renovation/addition nearly
doubling size (new gym).
NPS Text+Photos PDFs = 'Unknown Asset' (not digitized, listed 2021);
sculpted from secondary photos viewed (followthelight exterior: original
block + cupola + balcony entrance + grouped-window addition; Hulteng
addition corner: banded red/yellow brick, grouped 5-light windows, low
hip, stone basement) + district nomination/Cushing Terrell/Montana Mint
summaries, labeled secondary. Evidence: 2 stories over raised stone
basement, red brick with light stone banding/quoins, tall individual sash
on original, hipped shingle roof wide eaves, small central cupola,
chimney, arched entrance with balcony above; addition banded brick,
grouped windows, lower hip roof.
Footprint Overture is the whole present complex (74.5x63.1m bbox):
main bar u -36..26.7 (NE az55), v -27.7..-5.8; SE wing u -9.8..20.4,
v -5.8..33.1 (gym/addition). Model follows polygon; original block =
SW portion of main bar (u<-2), principal facade NW (N 31st St, v=-22
face), cupola over original. Heights: eave 9.8 (Overture ML 9.81),
ridge 13.0, cupola top 15.6; addition eave 8.6/ridge 10.8.
Local: u NE az55, v SE.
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
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'bb6b623e-c6b3-4215-8b00-d9fc43dc5ec5','version':2,
  'outline':[[-108.5171024,45.786545],[-108.5171333,45.7865301],[-108.5170426,45.7864391],[-108.517007,45.7864563],[-108.5169954,45.7864447],[-108.5167534,45.7865621],[-108.5164669,45.7862748],[-108.5161736,45.7864171],[-108.5163469,45.7865909],[-108.5163205,45.7866037],[-108.5164351,45.7867187],[-108.5163686,45.7867509],[-108.5164631,45.7868457],[-108.516526,45.7868152],[-108.516559,45.7868318],[-108.5167738,45.7867278],[-108.5168173,45.7867715],[-108.5169188,45.7867224],[-108.5168762,45.7866796],[-108.5171192,45.7865619],[-108.5171024,45.786545]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100006311", "bb6b623e-c6b3-4215-8b00-d9fc43dc5ec5"
A = math.radians(55); EU = (math.sin(A), math.cos(A)); EV = (math.cos(A), -math.sin(A))
def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 9.8, 13.0
# footprint polygon in uv (from Overture ring, rounded)
POLY = [(-33.0,-19.8),(-36.0,-19.9),(-36.0,-7.6),(-32.6,-7.6),(-32.6,-6.0),
        (-9.8,-5.8),(-9.8,32.9),(17.9,33.1),(17.9,9.6),(20.4,9.7),(20.4,-5.8),
        (26.7,-5.8),(26.7,-18.6),(20.7,-18.6),(19.7,-21.6),(-0.6,-21.8),
        (-0.6,-27.6),(-10.1,-27.7),(-10.1,-21.9),(-33.0,-22.1)]
def hip_roof(B, u0, u1, v0, v1, eave, top, inset, mat="roof"):
    # hipped roof in uv frame, ridge along u
    vm = (v0 + v1) / 2
    B.roof_quad(mat, (T(u0, v0), eave), (T(u1, v0), eave), (T(u1 - inset, vm), top), (T(u0 + inset, vm), top))
    B.roof_quad(mat, (T(u1, v1), eave), (T(u0, v1), eave), (T(u0 + inset, vm), top), (T(u1 - inset, vm), top))
    B.g.triangle(mat, P(T(u1, v0), eave), P(T(u1, v1), eave), P(T(u1 - inset, vm), top))
    B.g.triangle(mat, P(T(u0, v1), eave), P(T(u0, v0), eave), P(T(u0 + inset, vm), top))
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # walls around full polygon; height by zone (original bar vs addition)
    for i in range(len(POLY)):
        u0, v0 = POLY[i]; u1, v1 = POLY[(i + 1) % len(POLY)]
        if math.hypot(u1 - u0, v1 - v0) < 0.4: continue
        seg = S(u0, v0, u1, v1)
        # centroid of this edge's zone for outward test
        mu, mv = (u0 + u1) / 2, (v0 + v1) / 2
        B.c = T(-18, -14) if (mv < -4 and mu < 0) else T(5, 12) if mv > -4 else T(14, -13)
        h = EAVE if mv < -4 else 8.6
        B.wall(seg[0], seg[1], h, "wall")
        B.strip(seg[0], seg[1], 0, 1.25, "trim", 0.07)        # stone basement
        B.strip(seg[0], seg[1], h - 0.4, h, "trim", 0.12)     # eave cornice
        if mv > -4:  # addition yellow-brick banding (Hulteng photo)
            for bh in (3.1, 6.3):
                B.strip(seg[0], seg[1], bh, bh + 0.55, "trim", 0.05)
        else:        # original stone stringcourses
            for bh in (4.15, 7.35):
                B.strip(seg[0], seg[1], bh, bh + 0.24, "trim", 0.05)
    B.c = T(-18, -14)
    # roofs: original main bar (SW), NE main-bar addition, SE wing
    hip_roof(B, -36.4, 0.5, -22.5, -5.4, EAVE, RIDGE, 7.5)
    hip_roof(B, -4.5, 27.1, -22.2, -5.4, 8.9, 11.2, 7.0)
    hip_roof(B, -10.5, 0.5, -28.1, -21.5, 8.9, 10.6, 4.0)  # NW notch bay roof
    # SE wing: low hip, ridge along v -> rotate by swapping roles
    u0, u1, v0, v1, eave, top, inset = -10.2, 20.8, -6.2, 33.5, 8.6, 10.9, 9.0
    um = (u0 + u1) / 2
    B.roof_quad("roof", (T(u1, v0), eave), (T(u1, v1), eave), (T(um, v1 - inset), top), (T(um, v0 + inset), top))
    B.roof_quad("roof", (T(u0, v1), eave), (T(u0, v0), eave), (T(um, v0 + inset), top), (T(um, v1 - inset), top))
    g.triangle("roof", P(T(u0, v1), eave), P(T(u1, v1), eave), P(T(um, v1 - inset), top))
    g.triangle("roof", P(T(u1, v0), eave), P(T(u0, v0), eave), P(T(um, v0 + inset), top))
    # cupola over original block + chimney
    cu, cv = -19, -14
    for seg in [S(cu - 2.0, cv - 2.0, cu + 2.0, cv - 2.0), S(cu + 2.0, cv - 2.0, cu + 2.0, cv + 2.0),
                S(cu + 2.0, cv + 2.0, cu - 2.0, cv + 2.0), S(cu - 2.0, cv + 2.0, cu - 2.0, cv - 2.0)]:
        B.c = T(cu, cv); B.wall(seg[0], seg[1], 14.5, "trim", 12.7, 0)
        B.rect(seg[0], seg[1], 0.5, 1.7, 13.0, 14.25, mullions=2)
    B.c = T(-18, -14)
    hip_roof(B, cu - 2.4, cu + 2.4, cv - 2.4, cv + 2.4, 14.5, 15.6, 2.0)
    c = T(-11, -14); yaw = math.atan2(-EU[1], EU[0])
    g.box("wall", [c[0], 13.6, -c[1]], [1.0, 2.4, 1.0], yaw=yaw)  # chimney
    # --- principal NW facade (v=-22, original): tall sash, entrance+balcony
    nw = S(-33, -22.1, -10.1, -21.9)
    def at(u, u0, u1): return (u - u0) / (u1 - u0)
    for u in (-30.5, -27.5, -24.5, -19.5, -16.5, -13.5):
        for h0 in (1.85, 5.05, 8.0):
            hh = h0 + (1.55 if h0 > 7 else 2.1)
            B.rect(nw[0], nw[1], at(u, -33, -10.1), 1.35, h0, hh, mullions=1)
        B.rect(nw[0], nw[1], at(u, -33, -10.1), 1.1, 0.3, 1.0, mullions=1)
    # entrance bay at u=-22: arch door, balcony above, paired windows
    B.arch(nw[0], nw[1], at(-22, -33, -10.1), 1.9, 0.3, 3.6)
    B.steps(nw[0], nw[1], at(-22, -33, -10.1), w=2.6, top=0.4, n=2)
    seg = S(-23.6, -23.0, -20.4, -23.0)
    B.wall(seg[0], seg[1], 4.55, "trim", 4.35, 0)             # balcony slab edge
    B.strip(seg[0], seg[1], 5.35, 5.48, "trim", 0)
    for i in range(9):
        t = i / 8; x = seg[0][0] + (seg[1][0] - seg[0][0]) * t; y = seg[0][1] + (seg[1][1] - seg[0][1]) * t
        B.column(x, y, 4.55, 5.4, r=0.045, mat="trim", square=True)
    B.rect(nw[0], nw[1], at(-22, -33, -10.1), 2.2, 5.05, 7.15, mullions=1)
    B.rect(nw[0], nw[1], at(-22, -33, -10.1), 1.6, 8.0, 9.55, mullions=1)
    # stone quoins at original corners (NW face ends)
    for u in (-32.7, -10.4):
        B.rect(nw[0], nw[1], at(u, -33, -10.1), 0.75, 1.25, EAVE - 0.4, mat="trim", trim=False, mullions=0)
    # NE main-bar NW face: grouped windows (addition character)
    nw2 = S(-0.6, -21.8, 19.7, -21.6)
    for u in (2.5, 7.5, 12.5, 17.0):
        for h0 in (1.9, 5.2):
            B.rect(nw2[0], nw2[1], at(u, -0.6, 19.7), 3.4, h0, h0 + 2.0, mullions=3)
    # SE wing faces: grouped banded windows
    B.c = T(5, 12)
    sw_wing = S(-9.8, 32.9, -9.8, -5.8)   # SW face of wing
    se_wing = S(17.9, 33.1, 17.9, 9.6)    # NE face
    end_wing = S(-9.8, 32.9, 17.9, 33.1)  # SE end
    for seg, n in [(sw_wing, 6), (se_wing, 4), (end_wing, 5)]:
        for i in range(n):
            t = (i + 0.5) / n
            for h0 in (1.9, 5.0):
                B.rect(seg[0], seg[1], t, 3.2, h0, h0 + 1.95, mullions=3)
    B.door(end_wing[0], end_wing[1], 0.5, w=2.2, h0=0.2, h1=3.2, double=True, transom=True)
    # SW end of original + SE face of main bar (playground side): tall sash
    B.c = T(-18, -14)
    sw_end = S(-36, -7.6, -36, -19.9)
    for t in (0.3, 0.7):
        for h0 in (1.85, 5.05):
            B.rect(sw_end[0], sw_end[1], t, 1.5, h0, h0 + 2.1, mullions=1)
    se_bar = S(-32.6, -6.0, -9.8, -5.8)
    for i in range(6):
        t = (i + 0.5) / 6
        for h0 in (1.85, 5.05):
            B.rect(se_bar[0], se_bar[1], t, 1.6, h0, h0 + 2.1, mullions=1)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "McKinley Elementary School", GERS, B,
      [0.58, 0.30, 0.22, 1], [0.42, 0.32, 0.26, 1], [0.17, 0.21, 0.27, 1], EAVE, 15.6,
      "Manual bespoke; NPS Text/Photos PDFs not digitized (Unknown Asset) - sculpted from secondary exterior photos (original+addition) + summaries (labeled). 1906 original SW main bar: red brick, stone banding/quoins, tall sash, hip roof eave 9.8/ridge 13.0m, cupola 15.6m, balcony entrance NW; banded-brick grouped-window addition NE + SE gym wing lower hip 8.6m. Footprint = whole present complex 74.5x63.1m Overture (addition included, flagged). No generator, no photo textures.",
      texture="brick")
