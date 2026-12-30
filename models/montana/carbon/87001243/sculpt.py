#!/usr/bin/env python3
"""MANUAL bespoke: Marcus, Dr. Carl, House (87001243), Bridger, c.1921.
Read inventory text + Photos PDF p.1 (looking west, Feb 1987), caption p.2.
Evidence: one-story wood-frame Craftsman bungalow, 1509 sq ft + 105 enclosed porch
+ 160 open porch + 240 garage; concrete/stone foundation, frame walls, gable roof
composition shingles; primary gable oriented north-south, large gable projection
toward street (east) engaging porch beneath primary roof, another projection rear
(west); porch in NE corner, short battered columns on battered cobblestone piers;
two large exterior cobblestone chimneys north+south, raised curvilinear mortar;
exposed rafter ends, decoratively trimmed face boards, bracketed roof supports,
banded windows; band of six 4/4 double-hung in front gable projection; large cottage
window flanked by pair of 4/4 in porch recess; narrow beveled siding, wood shingles
in gable ends; small flat-roofed wood-frame garage NW (photo: right/north, set back,
paneled door, cobblestone pier at its corner).
Photo: low-pitched wide-overhang roofs, front (east) gable left/south with awning
over window band, inset porch centre-right with spindle railing, cobblestone piers
+ north chimney prominent right, garage right rear.
FOOTPRINT: ML polygon 18.9x17.0m L-shape (house+garage merged, no OSM source);
model rooted on east edge (x~9.4), house 13m N-S x 11m deep + garage north.
Heights: ML eave 3.16 retained; manifest total 7.6 rejected (too steep for photo
low pitch) -> ridge 5.9, flagged.
Local: u south->north along east facade (left->right looking west), v west inward.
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
 {'gersId':'a6ab747c-1cfb-43b7-8bbc-4cb0a7c2557f','version':4,
  'outline':[[-108.9158985,45.2941636],[-108.9158945,45.2942805],[-108.91605,45.2942831],[-108.9160489,45.2943163],[-108.916132,45.2943177],[-108.9161353,45.2942204],[-108.9160991,45.2942198],[-108.9161009,45.294167],[-108.9158985,45.2941636]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001243", "a6ab747c-1cfb-43b7-8bbc-4cb0a7c2557f"
EU = (0.0, 1.0); EV = (-1.0, 0.0); ORIGIN = (8.9, -1.2)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 3.16, 5.45

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = T(0, 5)
    def walls(u0, u1, v0, v1, h, mat="wall", h0=0.0):
        for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(seg[0], seg[1], h, mat, h0, 0)
    def cap(u0, u1, v0, v1, h, mat="roof"):
        a, bb, c, d = T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)
        g.quad(mat, P(a, h), P(bb, h), P(c, h), P(d, h), u=3, v=2, normal=[0, 1, 0])
    def tri(p1, p2, p3, mat="wall"):
        g.triangle(mat, P(T(*p1[:2]), p1[2]), P(T(*p2[:2]), p2[2]), P(T(*p3[:2]), p3[2]))
    def quad(p1, p2, p3, p4, mat="roof"):
        B.roof_quad(mat, (T(*p1[:2]), p1[2]), (T(*p2[:2]), p2[2]), (T(*p3[:2]), p3[2]), (T(*p4[:2]), p4[2]))
    def cobble_pier(u, v, h1, w0=0.95):
        # battered: three stacked shrinking stone boxes
        for i, (h0, hh, w) in enumerate([(0, h1*0.4, w0), (h1*0.4, h1*0.75, w0*0.85), (h1*0.75, h1, w0*0.7)]):
            walls(u-w/2, u+w/2, v-w/2, v+w/2, hh, "trim", h0)
        cap(u-w0*0.42, u+w0*0.42, v-w0*0.42, v+w0*0.42, h1+0.07, "trim")

    # ---- main block: south/front-gable portion full depth; NE porch inset ----
    walls(-6.5, 0.6, 0, 11, EAVE)                 # south + centre mass
    walls(0.6, 6.5, 2.4, 11, EAVE)                # north mass behind porch recess
    walls(0.6, 6.5, 0, 0.25, 0.55, "trim")        # porch foundation edge
    for seg in [S(-6.5, 0, 0.6, 0), S(-6.5, 11, -6.5, 0), S(6.5, 11, -6.5, 11), S(6.5, 2.4, 6.5, 11)]:
        B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.06)
    # front gable projection (south, projecting east v=-0.7)
    walls(-6.5, -0.4, -0.7, 0.1, EAVE)
    # ---- primary roof: ridge N-S (along u) at v=5.5, wide overhangs ----
    quad((-7.1, -0.75, EAVE), (7.1, -0.75, EAVE), (7.1, 5.5, RIDGE), (-7.1, 5.5, RIDGE))
    quad((7.1, 11.75, EAVE), (-7.1, 11.75, EAVE), (-7.1, 5.5, RIDGE), (7.1, 5.5, RIDGE))
    tri((6.5, 0.4, EAVE), (6.5, 10.6, EAVE), (6.5, 5.5, RIDGE))     # north shingle gable
    tri((-6.5, 10.6, EAVE), (-6.5, 0.4, EAVE), (-6.5, 5.5, RIDGE))  # south shingle gable
    # front cross-gable over south projection: ridge along v at u=-3.45
    quad((-7.0, -1.45, EAVE), (-3.45, -1.45, 5.35), (-3.45, 5.5, 5.35), (-7.0, 5.5, EAVE))
    quad((0.1, -1.45, EAVE), (0.1, 5.5, EAVE), (-3.45, 5.5, 5.35), (-3.45, -1.45, 5.35))
    tri((-6.5, -0.85, EAVE), (-0.4, -0.85, EAVE), (-3.45, -0.85, 5.35), "trim")  # shingle front gable
    # rear (west) projection gable
    walls(-2.5, 2.5, 11, 12.3, EAVE-0.25)
    quad((-2.9, 12.7, EAVE-0.25), (0.0, 12.7, 4.7), (0.0, 8.0, 4.7), (-2.9, 8.0, EAVE-0.25))
    quad((2.9, 12.7, EAVE-0.25), (2.9, 8.0, EAVE-0.25), (0.0, 8.0, 4.7), (0.0, 12.7, 4.7))
    tri((2.5, 12.3, EAVE-0.25), (-2.5, 12.3, EAVE-0.25), (0.0, 12.3, 4.7))
    # exposed rafter ends along east eave + brackets at gable corners
    for i in range(16):
        u = -6.4 + i * 0.85
        walls(u-0.06, u+0.06, -1.15, -0.55, EAVE+0.02, "trim", EAVE-0.22)
    for u in (-6.3, -0.6, 6.3):
        walls(u-0.09, u+0.09, -1.0, -0.2, EAVE-0.05, "trim", EAVE-0.85)  # bracket
    # ---- east facade: band of six 4/4 in front projection + awning ----
    bf = S(-6.5, -0.7, -0.4, -0.7)
    for i in range(6):
        B.rect(bf[0], bf[1], 0.13 + i * 0.148, 0.68, 1.15, 2.6, mullions=0)
    quad((-6.3, -1.55, 2.95), (-0.6, -1.55, 2.95), (-0.6, -0.65, 3.3), (-6.3, -0.65, 3.3), "trim")  # awning
    gf2 = S(-6.5, -0.92, -0.4, -0.92); B.rect(gf2[0], gf2[1], 0.5, 0.8, 3.75, 4.45, mullions=0)  # gable window
    # ---- NE inset porch: cobblestone piers, battered columns, railing ----
    for u in (0.85, 3.6, 6.25):
        cobble_pier(u, 0.35, 1.15)
        walls(u-0.24, u+0.24, 0.11, 0.59, EAVE-0.05, "trim", 1.15)   # battered column (square)
        walls(u-0.34, u+0.34, 0.01, 0.69, 1.42, "trim", 1.15)        # column base flare
    # spindle railing between piers
    for (u0, u1) in [(1.35, 3.1), (4.1, 5.75)]:
        seg = S(u0, 0.35, u1, 0.35)
        B.strip(seg[0], seg[1], 0.95, 1.08, "trim", 0.03)
        n = int((u1-u0) / 0.22)
        for i in range(n+1):
            B.rect(seg[0], seg[1], i/n, 0.055, 0.35, 0.98, mat="trim", trim=False, mullions=0)
    cap(0.6, 6.5, -0.15, 2.5, 0.32, "trim")  # porch floor
    # porch recess back wall: cottage window flanked by pair + door
    pf = S(0.6, 2.4, 6.5, 2.4)
    B.door(pf[0], pf[1], 0.18, w=1.05, h0=0.32, h1=2.5, transom=False)
    B.rect(pf[0], pf[1], 0.58, 1.7, 0.95, 2.6, mullions=2)   # cottage window
    for t in (0.36, 0.80):
        B.rect(pf[0], pf[1], t, 0.8, 1.05, 2.6, mullions=0)
    B.steps(S(0.6, 0, 6.5, 0)[0], S(0.6, 0, 6.5, 0)[1], 0.18, w=1.7, top=0.32, n=2)
    # ---- cobblestone chimneys north + south exterior ----
    for u in (6.85, -6.85):
        cobble_pier(u, 5.5, 4.6, w0=1.25)
        walls(u-0.42, u+0.42, 5.08, 5.92, 6.55, "trim", 4.6)
        cap(u-0.52, u+0.52, 4.98, 6.02, 6.62, "trim")
    # side windows north/south
    for seg in [S(6.5, 2.4, 6.5, 11), S(-6.5, 11, -6.5, 0)]:
        for t in (0.3, 0.62, 0.88):
            B.rect(seg[0], seg[1], t, 0.95, 1.05, 2.65, mullions=1)
    # rear windows/door
    rf = S(2.5, 12.3, -2.5, 12.3)
    B.rect(rf[0], rf[1], 0.3, 1.0, 1.05, 2.6, mullions=0)
    B.door(rf[0], rf[1], 0.72, w=0.95, h0=0.2, h1=2.45, transom=False)
    # ---- flat-roof garage north, set back (photo right) ----
    walls(7.1, 10.4, 2.2, 8.6, 2.75)
    cap(6.9, 10.6, 2.0, 8.8, 2.92)
    gf = S(7.1, 2.2, 10.4, 2.2)
    B.rect(gf[0], gf[1], 0.5, 2.5, 0.12, 2.35, mat="trim", mullions=3)  # paneled garage door
    cobble_pier(10.45, 2.3, 1.5, w0=0.8)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Marcus, Dr. Carl, House", GERS, B,
        [0.78, 0.72, 0.62, 1], [0.40, 0.36, 0.32, 1], [0.18, 0.22, 0.26, 1], EAVE, RIDGE,
        "Manual bespoke from text + Photos p.1 viewed. Craftsman bungalow: front gable "
        "projection with band of six windows + awning, NE inset porch on battered cobblestone "
        "piers, cobblestone N/S chimneys, exposed rafters/brackets, flat-roof garage north. "
        "Eave 3.16m (ML) / ridge 5.45m (manifest total 7.6 rejected, flagged). ML footprint "
        "house+garage merged, rooted on east edge. No generator, no photo textures.",
        texture="clapboard")
