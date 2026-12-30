#!/usr/bin/env python3
"""MANUAL bespoke: St. Xavier Mission Church and Rectory (90001214), 1888.
Read Section 7 + Photos pp.1,3,5,7 (captions 2,4,6,8) viewed.
Evidence: one-story wood-frame rectangular church, steep gable roof asphalt
shingles, beveled lapped siding (white in photos), rubble stone foundation,
entry at EAST end: pair of flush doors, segmental-arch trim/header, pointed-
arch window each side of entry with small rectangular (balcony) window above
each, small rose window in gable, ornate exposed rafters + verge board/king
post at peak, five pointed-arch windows along each side, rear (west) plain
siding. Photo p.1: small open bell cupola with cross at front ridge, tall
thin chimney at north eave near front. Photo p.3: north side 5 pointed
windows, blank west gable, stone foundation, cupola near east end.
FOOTPRINT: Overture/OSM polygon is the church only, 24.3x13.43m, long axis
E-W, east gable front. The contributing rectory 38ft south (photos pp.5,7)
is NOT in the footprint and is not modeled (flagged). Heights: manifest
eave5.0/total8.2 is area-default, not measured; photo pitch (~45deg) over
13.43m width + footprint gives eave5.6/ridge11.3/cupola13.4 (flagged).
Local: u east along nave, v north; origin footprint centroid.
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
 {'gersId':'e9a533dd-86d1-4440-8fcc-5e496112ea85','version':1,
  'outline':[[-107.7276179,45.4633551],[-107.7279291,45.4633589],[-107.727932,45.4632374],[-107.7276209,45.4632336],[-107.7276179,45.4633551]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "90001214", "e9a533dd-86d1-4440-8fcc-5e496112ea85"
EU = (0.99985, -0.0173); EV = (0.0173, 0.99985); ORIGIN = (0.0, 0.0)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 5.6, 11.3
U0, U1, V0, V1 = -12.15, 12.15, -6.72, 6.72

def build():
    pts, b = footprint(GERS)
    main = Builder(pts); G = main.g
    def blk(u0, u1, v0, v1):
        B = Builder([T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)]); B.g = G
        faces = {"v0": seg(u0, v0, u1, v0), "v1": seg(u1, v1, u0, v1),
                 "u0": seg(u0, v1, u0, v0), "u1": seg(u1, v0, u1, v1)}
        return B, faces
    def box(u0, u1, v0, v1, h0, h1, mat="wall"):
        B, f = blk(u0, u1, v0, v1)
        for s in f.values(): B.wall(s[0], s[1], h1, mat, h0, 0)
        a, bb, c, d = T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)
        G.quad(mat, P(a, h1), P(bb, h1), P(c, h1), P(d, h1), u=2, v=2, normal=[0, 1, 0])
        return B, f
    B, f = blk(U0, U1, V0, V1)
    for name, s in f.items():
        B.wall(s[0], s[1], EAVE, "wall", 0, 0)
        B.strip(s[0], s[1], 0, 0.65, "trim", 0.07)        # rubble stone foundation (gray)
        B.strip(s[0], s[1], EAVE-0.28, EAVE, "trim", 0.09)  # eave/verge trim
        B.strip(s[0], s[1], 0.65, 0.82, "trim", 0.05)     # water table
    # steep gable roof, ridge E-W, generous overhang, exposed rafter tails
    ov = 0.45
    for vs, sgn in [(V0-ov, -1), (V1+ov, 1)]:
        G.quad("roof", P(T(U0-ov, vs), EAVE), P(T(U1+ov, vs), EAVE),
               P(T(U1+ov, 0), RIDGE), P(T(U0-ov, 0), RIDGE), u=8, v=3)
    for u in (U0, U1):  # gable triangles (wall)
        G.triangle("wall", P(T(u, V0), EAVE), P(T(u, V1), EAVE), P(T(u, 0), RIDGE))
    for side in (V0, V1):  # rafter tails under eaves
        s = seg(U0, side, U1, side)
        for i in range(17):
            B.rect(s[0], s[1], (i+0.5)/17, 0.14, EAVE-0.55, EAVE-0.28,
                   mat="trim", trim=False, mullions=0)
    # east front (u1 face): central double door, segmental arch header, steps
    e = f["u1"]  # from SE corner to NE corner; t=0.5 centre
    B.door(e[0], e[1], 0.5, w=1.9, h0=0.35, h1=3.15, double=True, transom=False)
    B.arch(e[0], e[1], 0.5, 2.3, 3.15, 3.75, mat="accent")  # segmental arch + enclosed transom
    B.poly(e[0], e[1], 0.5, 1.18, [(-.5, 2.3), (.5, 2.3), (.5, 2.97), (-.5, 2.97)], "accent", 0.095)
    B.steps(e[0], e[1], 0.5, w=2.6, top=0.35, n=2)
    for t in (0.22, 0.78):  # pointed windows flanking + small rect above each
        B.gothic(e[0], e[1], t, 1.15, 1.55, 4.35)
        B.rect(e[0], e[1], t, 1.25, 4.75, 5.35, mullions=1)
    B.disc(e[0], e[1], 0.5, 0.95, 8.35, "accent", ring=True)  # rose window in gable
    # king post / verge detail at peak
    B.rect(e[0], e[1], 0.5, 0.16, 9.7, RIDGE-0.15, mat="trim", trim=False, mullions=0)
    # five pointed-arch windows each side (text); north seen p.3, south mirrored
    for name in ("v0", "v1"):
        s = f[name]
        for i in range(5):
            B.gothic(s[0], s[1], 0.17 + i*0.165, 1.05, 1.7, 4.5)
    # west rear: plain (text) - one small window high, labeled inference
    w = f["u0"]
    B.rect(w[0], w[1], 0.5, 0.9, 3.4, 4.6, mullions=0)
    # open bell cupola at front (east) ridge: base, 4 posts, bell, pyramidal cap, cross
    cu, cv = 10.6, 0.0
    box(cu-0.55, cu+0.55, cv-0.55, cv+0.55, RIDGE-0.55, RIDGE+0.15, "trim")
    for du in (-0.45, 0.45):
        for dv in (-0.45, 0.45):
            p = T(cu+du, cv+dv); B.column(p[0], p[1], RIDGE+0.15, RIDGE+1.05, r=0.07, square=True)
    p = T(cu, cv)
    G.cylinder("accent", [p[0], RIDGE+0.35, -p[1]], 0.30, 0.55, segments=12, radius_top=0.16)  # bell
    G.cone("roof", [p[0], RIDGE+1.05, -p[1]], 0.85, 0.75, segments=4)  # cap
    box(cu-0.035, cu+0.035, cv-0.035, cv+0.035, RIDGE+1.75, RIDGE+2.1, "accent")  # cross stem
    box(cu-0.22, cu+0.22, cv-0.035, cv+0.035, RIDGE+1.92, RIDGE+1.99, "accent")  # cross arm
    # tall thin chimney at north eave near front (photo p.1 left)
    box(10.85, 11.25, V1-0.05, V1+0.35, 0, 8.9, "accent")
    box(10.78, 11.32, V1-0.12, V1+0.42, 8.9, 9.05, "trim")
    return main

if __name__ == "__main__":
    B = build()
    write_model(REF, "St. Xavier Mission Church and Rectory", GERS, B,
        [0.93, 0.92, 0.88, 1], [0.30, 0.28, 0.27, 1], [0.16, 0.18, 0.20, 1],
        EAVE, 13.4,
        "Manual bespoke from S7+Photos pp.1,3,5,7 viewed. White beveled-lap "
        "church only (rectory 38ft S not in footprint, flagged), steep gable "
        "ridge E-W, east entry double door+segmental arch, pointed windows "
        "(2 front + small rect above each, 5/side), rose window, open bell "
        "cupola+cross at front ridge, stone foundation, N chimney. Eave5.6/"
        "ridge11.3/cupola13.4 by photo pitch over 13.43m footprint width; "
        "manifest area-default total8.2 rejected, flagged. No generator, "
        "no photo textures.",
        texture="clapboard")
