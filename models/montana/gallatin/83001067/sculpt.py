#!/usr/bin/env python3
"""MANUAL bespoke: Madison Hotel and Cafe (83001067), West Yellowstone, built 1912.
Read inventory/nomination text + Photos PDF p.1 (south elevation, July 1981),
p.3 (north/rear), captions pp.2,4.
Evidence: two-story rectangular log building, saddle-notch corner timbering neatly
trimmed, 6/1 paired windows second floor, log-framed windows original, east/west/north
elevations wood shingle, second-story porch removed but porch canopy + support columns
set in concrete remain, cinder-block rear addition cedar siding c.1970, cut stone
fireplace interior. Photo p.1: front (south) log facade, broad gable roof ridge E-W
with central shed dormer (3 windows), tall narrow chimney at east/right near ridge,
full-width canopy on tall log posts, stone piers at canopy ends, ground storefront
multi-light windows left+right of central door, signs (not modeled as text),
one-story wings/annexes both ends under canopy extensions. Photo p.3 rear: vertical
board siding upper rear, wide shed dormer, flat-roof rear addition, OFFICE door.
FOOTPRINT FLAG (MAJOR): Overture/OSM polygon named 'Museum of the Yellowstone' is a
merged complex 75x32m bbox (whole block incl. later wings/motel), NOT the 1912 hotel.
Model is evidence form only: main log block 17x11m + 1-story side wings to 26m,
front on footprint south edge (y=-13.7), centred on manifest lon/lat; rest of
footprint left empty. Heights manifest area-default eave 6.5/total 9.7 retained
approx: eave 6.4, ridge 9.2 by photo proportion.
Local: u west->east along south facade, v north inward. Origin front centre.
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
 {'gersId':'2f1183f1-4217-4cd9-8546-6c17c95731e2','version':1,
  'outline':[[-111.1008325,44.658239],[-111.1009515,44.658294],[-111.1010515,44.6581851],[-111.1008589,44.6581027],[-111.1008528,44.6580887],[-111.1003409,44.6580883],[-111.1003415,44.6581036],[-111.1000975,44.658201],[-111.1001875,44.6583148],[-111.1003665,44.6582429],[-111.1003676,44.6583232],[-111.1005155,44.6583198],[-111.1005135,44.6583776],[-111.1006795,44.6583806],[-111.1006825,44.6583215],[-111.1008295,44.6583242],[-111.1008325,44.658239]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "83001067", "2f1183f1-4217-4cd9-8546-6c17c95731e2"
EU = (1.0, 0.0); EV = (0.0, 1.0); ORIGIN = (0.0, -12.2)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 6.4, 9.2

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = T(0, 6)
    def walls(u0, u1, v0, v1, h, mat="wall", h0=0.0):
        for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(seg[0], seg[1], h, mat, h0, 0)
    def cap(u0, u1, v0, v1, h, mat="roof"):
        a, bb, c, d = T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)
        g.quad(mat, P(a, h), P(bb, h), P(c, h), P(d, h), u=4, v=2, normal=[0, 1, 0])
    def tri(p1, p2, p3, mat="wall"):
        g.triangle(mat, P(T(*p1[:2]), p1[2]), P(T(*p2[:2]), p2[2]), P(T(*p3[:2]), p3[2]))
    def quad(p1, p2, p3, p4, mat="roof"):
        B.roof_quad(mat, (T(*p1[:2]), p1[2]), (T(*p2[:2]), p2[2]), (T(*p3[:2]), p3[2]), (T(*p4[:2]), p4[2]))

    # ---- main two-story log block ----
    walls(-8.5, 8.5, 0, 11, EAVE)
    # horizontal log courses on south front (geometry strips, alternating relief)
    f = S(-8.5, 0, 8.5, 0)
    for i in range(20):
        h = 0.32 + i * 0.31
        B.strip(f[0], f[1], h, h + 0.07, "accent", 0.045)
    # saddle-notch corner log ends: stacked short blocks at front corners
    for cu in (-8.55, 8.55):
        for i in range(10):
            h = 0.35 + i * 0.62
            walls(cu-0.22, cu+0.22, -0.22, 0.22, h+0.3, "trim", h)
    # shingle side/rear elevations: vertical strip relief
    for seg in [S(8.5, 0, 8.5, 11), S(-8.5, 11, -8.5, 0), S(8.5, 11, -8.5, 11)]:
        B.strip(seg[0], seg[1], 0, 0.6, "trim", 0.06)
        B.strip(seg[0], seg[1], EAVE-0.3, EAVE, "trim", 0.1)
    # ---- gable roof ridge E-W + central shed dormer + east chimney ----
    quad((-9.0, -0.55, EAVE), (9.0, -0.55, EAVE), (9.0, 5.5, RIDGE), (-9.0, 5.5, RIDGE))
    quad((9.0, 11.55, EAVE), (-9.0, 11.55, EAVE), (-9.0, 5.5, RIDGE), (9.0, 5.5, RIDGE))
    tri((8.5, 0, EAVE), (8.5, 11, EAVE), (8.5, 5.5, RIDGE))
    tri((-8.5, 11, EAVE), (-8.5, 0, EAVE), (-8.5, 5.5, RIDGE))
    # shed dormer front centre
    walls(-2.7, 2.7, 0.55, 3.4, 8.35, "wall", 6.0)
    quad((-2.95, 0.3, 8.5), (2.95, 0.3, 8.5), (2.95, 3.6, 8.9), (-2.95, 3.6, 8.9))
    df = S(-2.7, 0.55, 2.7, 0.55)
    for t in (0.22, 0.5, 0.78):
        B.rect(df[0], df[1], t, 1.25, 6.55, 8.1, mullions=0)
    # wide rear shed dormer (photo p.3)
    walls(-3.6, 3.6, 7.6, 10.1, 8.0, "wall", 6.2)
    quad((3.85, 10.35, 8.15), (-3.85, 10.35, 8.15), (-3.85, 7.4, 8.6), (3.85, 7.4, 8.6))
    rf = S(3.6, 10.1, -3.6, 10.1)
    B.rect(rf[0], rf[1], 0.5, 4.6, 6.9, 7.8, mullions=3)
    # tall narrow chimney east near ridge (photo p.1 right)
    walls(6.9, 7.7, 4.9, 5.7, 11.0, "wall", 7.5)
    cap(6.8, 7.8, 4.8, 5.8, 11.0, "trim")
    walls(7.05, 7.55, 5.05, 5.55, 11.45, "accent", 11.0)
    # ---- front fenestration ----
    def at(u): return (u + 8.5) / 17
    for u in (-6.3, -3.4, 3.4, 6.3):  # paired 6/1 upper windows
        for du in (-0.42, 0.42):
            B.rect(f[0], f[1], at(u+du), 0.72, 4.15, 5.95, mullions=0)
    B.rect(f[0], f[1], at(0), 1.0, 4.15, 5.95, mullions=0)  # centre upper (behind canopy post in photo)
    for u in (-5.2, 5.2):  # ground storefront multi-light
        B.rect(f[0], f[1], at(u), 4.6, 0.75, 2.95, mullions=5)
    B.door(f[0], f[1], at(0), w=1.5, h0=0.15, h1=2.9, double=True, transom=True)
    B.strip(f[0], f[1], 3.35, 4.0, "trim", 0.09)  # sign band (lettering not modeled)
    # side windows
    for seg, ts in [(S(8.5, 0, 8.5, 11), (0.25, 0.55, 0.85)), (S(-8.5, 11, -8.5, 0), (0.2, 0.5, 0.8))]:
        for t in ts:
            B.rect(seg[0], seg[1], t, 0.95, 4.15, 5.9, mullions=0)
            B.rect(seg[0], seg[1], t, 0.95, 1.0, 2.8, mullions=0)
    # ---- full-width canopy on log posts, stone piers at ends ----
    quad((-13.2, -2.6, 3.75), (13.2, -2.6, 3.75), (13.2, 0.25, 4.15), (-13.2, 0.25, 4.15))
    cf = S(-13.2, -2.6, 13.2, -2.6)
    B.strip(cf[0], cf[1], 3.45, 3.78, "trim", 0.05)
    for u in (-8.2, -2.8, 2.8, 8.2):  # tall log posts (photo: 4 prominent)
        p = T(u, -2.35); B.column(p[0], p[1], 0, 3.75, r=0.17, mat="trim", square=False)
    for u in (-12.6, 12.6):  # stone piers + posts at canopy ends
        walls(u-0.55, u+0.55, -2.95, -1.85, 1.25, "trim")
        p = T(u, -2.4); B.column(p[0], p[1], 1.25, 3.75, r=0.16, mat="trim")
    for u in (-10.6, 10.6):
        p = T(u, -2.35); B.column(p[0], p[1], 0, 3.75, r=0.14, mat="trim")
    # ---- one-story side wings under canopy extensions ----
    for (u0, u1) in [(-13.0, -8.5), (8.5, 13.0)]:
        walls(u0, u1, -0.4, 7.5, 3.45)
        cap(u0-0.2, u1+0.2, -0.6, 7.7, 3.55)
        wf = S(u0, -0.4, u1, -0.4)
        B.rect(wf[0], wf[1], 0.32, 2.2, 0.7, 2.8, mullions=2)
        B.door(wf[0], wf[1], 0.78, w=1.1, h0=0.15, h1=2.75, transom=False)
    # ---- rear cinder-block/cedar addition (c.1970) ----
    walls(-6.5, 6.5, 11, 15.5, 3.6)
    cap(-6.7, 6.7, 10.9, 15.7, 3.75)
    bf = S(6.5, 15.5, -6.5, 15.5)
    for t in (0.2, 0.5, 0.8):
        B.rect(bf[0], bf[1], t, 1.3, 1.1, 2.7, mullions=0)
    B.door(bf[0], bf[1], 0.92, w=1.0, h0=0.15, h1=2.6, transom=False)  # OFFICE (photo p.3)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Madison Hotel and Cafe", GERS, B,
        [0.42, 0.30, 0.20, 1], [0.38, 0.34, 0.30, 1], [0.16, 0.20, 0.24, 1], EAVE, RIDGE,
        "Manual bespoke from text + Photos pp.1,3 viewed. Two-story log block, saddle-notch "
        "corners, shed dormers, tall east chimney, full-width canopy on log posts/stone piers, "
        "1-story side wings, rear addition. MAJOR footprint mismatch: Overture polygon is merged "
        "Museum-of-the-Yellowstone complex 75x32m; model is 1912 hotel evidence form on south "
        "edge only. Eave 6.4/ridge 9.2m. No generator, no photo textures.",
        texture="clapboard")
