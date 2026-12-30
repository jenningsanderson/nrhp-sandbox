#!/usr/bin/env python3
"""MANUAL bespoke: Rosebud County Deaconess Hospital (79001425), Forsyth, 1920-21.
Read S7 + Photos pp.1,3 (captions 2,4: SE corner, SW corner).
Evidence: two-story red brick (English bond, raked joints) over daylight
basement, wood-shingled hip roof, dentiled cornice, stone medallions inset
between main/second floor windows, classical entrance with finely detailed
wood pediment reached by exterior stairs, solarium with east/south/west
exposure (glazed two-story projection at SE end in both photos), ramp nosing
out of east elevation, aluminum fire exit on south elevation (not modeled
in detail), second floor 4,000 sq ft => footprint ~370 m2, ~27x13.5 m.
Photo p.3 (SW): long SW front, ~8 bays, portico offset NW of centre,
medallion row, raised basement, solarium at SE (right) end. Photo p.1 (SE):
NE long facade 5 bays/floor, two tall brick chimneys + round vent stack,
lower brick addition at NW (right) end, solarium at SE (left) end.
FOOTPRINT FLAG (MAJOR): Overture polygon is the whole merged modern hospital
complex, 74x76 m / 2,053 m2, three wings on the rotated Forsyth grid
(axes 31.5deg NE / -58.5deg NW-SE). Historic block modeled at evidence size
aligned NW-SE (front SW, solarium SE, addition NW) centred on footprint
centroid; which modern wing, if any, is the 1921 block is unverified from
nomination alone. Heights by photo proportion: eave 8.1 m (basement+2 tall
floors), hip ridge 10.3 m, chimneys 12.2 m; manifest area-default 6.5/9.7
superseded for eave. Local u=NE, v=NW.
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
 {'gersId':'00c2083f-d51f-412c-bda6-d8fb7ee00bfa','version':1,
  'outline':[[-106.6702655,46.2711451],[-106.6700993,46.2712155],[-106.6699013,46.2709956],[-106.669756,46.2710579],[-106.6699669,46.2712926],[-106.6700135,46.2712739],[-106.6700739,46.2713472],[-106.6699786,46.2713879],[-106.6700432,46.2714601],[-106.6698081,46.2715604],[-106.6699083,46.2716726],[-106.670196,46.2715499],[-106.6703158,46.271684],[-106.6705458,46.2715859],[-106.6705581,46.2715996],[-106.6707215,46.2715299],[-106.670627,46.2714241],[-106.6703695,46.2715339],[-106.6703028,46.2714592],[-106.6703396,46.2714435],[-106.6702836,46.2713807],[-106.6703242,46.2713634],[-106.6702897,46.2713247],[-106.6703498,46.2712991],[-106.6702912,46.2712335],[-106.6703297,46.271217],[-106.6702655,46.2711451]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "79001425", "00c2083f-d51f-412c-bda6-d8fb7ee00bfa"
EU = (math.cos(math.radians(31.5)), math.sin(math.radians(31.5)))   # NE
EV = (-EU[1], EU[0])                                                # NW
def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
EAVE, RIDGE = 8.1, 10.3
def build():
    pts, b = footprint(GERS)
    B = Builder([[-10, -10], [10, -10], [10, 10], [-10, 10]]); g = B.g
    # main block u -6.5..6.5, v -11..13 ; faces as (a,b) plan segments
    front = (T(-6.5, 13), T(-6.5, -11))    # SW front, NW->SE
    back  = (T(6.5, -11), T(6.5, 13))      # NE back, SE->NW
    nw    = (T(6.5, 13), T(-6.5, 13))      # NW end
    se    = (T(-6.5, -11), T(6.5, -11))    # SE end behind solarium
    for seg in (front, back, nw, se):
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 1.1, "trim", 0.07)          # stone basement
        B.strip(seg[0], seg[1], 7.42, 7.78, "trim", 0.20)       # cornice bed
        B.strip(seg[0], seg[1], 7.78, EAVE, "trim", 0.24)      # dentiled cornice cap
    # dentils front/back
    for seg in (front, back):
        for i in range(30):
            B.rect(seg[0], seg[1], (i + 0.5) / 30, 0.34, 7.52, 7.78,
                   mat="trim", trim=False, mullions=0)
    def tf(v): return (13 - v) / 24.0        # t along front (NW->SE)
    def tb(v): return (v + 11) / 24.0        # t along back (SE->NW)
    # front bays: 8, portico at v=5.1
    for v in (10.5, 7.8, 5.1, 2.4, -0.3, -3.0, -5.7, -8.4):
        B.rect(front[0], front[1], tf(v), 1.15, 5.45, 7.45, mullions=1)
        B.disc(front[0], front[1], tf(v), 0.62, 5.0, mat="trim", ring=False)
        if abs(v - 5.1) > 0.1:
            B.rect(front[0], front[1], tf(v), 1.15, 2.05, 4.55, mullions=1)
        B.rect(front[0], front[1], tf(v), 0.85, 0.25, 0.95, mullions=0)  # basement
    # back bays: 5 per photo p.1 + medallions
    for v in (9.5, 5.5, 1.5, -2.5, -6.5):
        B.rect(back[0], back[1], tb(v), 1.15, 5.45, 7.45, mullions=1)
        B.rect(back[0], back[1], tb(v), 1.15, 2.05, 4.55, mullions=1)
        B.disc(back[0], back[1], tb(v), 0.62, 5.0, mat="trim")
        B.rect(back[0], back[1], tb(v), 0.85, 0.25, 0.95, mullions=0)
    # NW end windows (partly behind lower addition)
    for u in (-3.8, 0.0):
        t = (6.5 - u) / 13.0
        B.rect(nw[0], nw[1], t, 1.1, 5.45, 7.45, mullions=1)
        B.rect(nw[0], nw[1], t, 1.1, 2.05, 4.55, mullions=1)
    # hip roof, ridge along v
    e = [T(-6.78, -11.3), T(6.78, -11.3), T(6.78, 13.3), T(-6.78, 13.3)]
    r0, r1 = T(0, -4.5), T(0, 6.5)
    B.roof_quad("roof", (e[0], EAVE), (e[3], EAVE), (r1, RIDGE), (r0, RIDGE))
    B.roof_quad("roof", (e[2], EAVE), (e[1], EAVE), (r0, RIDGE), (r1, RIDGE))
    g.triangle("roof", P(e[1], EAVE), P(e[0], EAVE), P(r0, RIDGE))
    g.triangle("roof", P(e[3], EAVE), P(e[2], EAVE), P(r1, RIDGE))
    # solarium: glazed two-story projection SE end v -14.2..-11, u -5.6..5.6
    sol = [(T(-5.6, -11), T(-5.6, -14.2)), (T(-5.6, -14.2), T(5.6, -14.2)),
           (T(5.6, -14.2), T(5.6, -11))]
    for seg in sol:
        B.wall(seg[0], seg[1], 1.1, "wall", 0, 0)
        B.wall(seg[0], seg[1], 7.55, "accent", 1.1, 0.02)      # glazing
        B.strip(seg[0], seg[1], 4.35, 4.75, "trim", 0.09)      # spandrel band
        B.strip(seg[0], seg[1], 7.55, 7.95, "trim", 0.16)      # cornice
        B.strip(seg[0], seg[1], 2.7, 2.82, "trim", 0.08)
        B.strip(seg[0], seg[1], 6.15, 6.27, "trim", 0.08)
        n = 6 if abs(seg[1][0] - seg[0][0]) + abs(seg[1][1] - seg[0][1]) > 8 else 3
        for i in range(n + 1):
            B.rect(seg[0], seg[1], i / n, 0.36, 1.1, 7.55, mat="wall",
                   trim=False, mullions=0)
    # solarium flat roof slab
    a, bb, c, d = T(-5.8, -10.9), T(5.8, -10.9), T(5.8, -14.4), T(-5.8, -14.4)
    g.quad("roof", P(a, 7.95), P(bb, 7.95), P(c, 7.95), P(d, 7.95), u=4, v=2, normal=[0, 1, 0])
    # lower NW addition (photo p.1 right), v 13..16.8, u -1..6.5, flat roof
    add = [(T(-1, 13), T(-1, 16.8)), (T(-1, 16.8), T(6.5, 16.8)), (T(6.5, 16.8), T(6.5, 13))]
    for seg in add:
        B.wall(seg[0], seg[1], 6.1, "wall", 0, 0)
        B.strip(seg[0], seg[1], 5.8, 6.1, "trim", 0.14)
    a, bb, c, d = T(-1, 13), T(6.5, 13), T(6.5, 16.8), T(-1, 16.8)
    g.quad("roof", P(a, 6.1), P(bb, 6.1), P(c, 6.1), P(d, 6.1), u=4, v=2, normal=[0, 1, 0])
    B.rect(add[1][0], add[1][1], 0.35, 1.0, 2.2, 4.2, mullions=1)
    B.rect(add[2][0], add[2][1], 0.5, 1.0, 2.2, 4.2, mullions=1)
    # classical entrance portico on front at v=5.1, raised main floor
    B.door(front[0], front[1], tf(5.1), w=1.7, h0=1.1, h1=4.35, double=True, transom=True)
    yaw = math.atan2(-EV[1], EV[0])
    for v in (3.75, 6.45):
        c = T(-8.55, v); B.column(c[0], c[1], 1.1, 4.85, r=0.17, mat="trim")
    c = T(-7.55, 5.1)
    g.box("trim", [c[0], 5.02, -c[1]], [4.1, 0.34, 2.5], yaw=yaw)      # entablature
    # pediment: front triangle + two roof slabs (ridge along u)
    pf = [T(-8.8, 3.55), T(-8.8, 6.65), T(-8.8, 5.1)]
    g.triangle("trim", P(pf[0], 5.19), P(pf[1], 5.19), P(pf[2], 6.05))
    B.roof_quad("roof", (T(-8.8, 3.55), 5.19), (T(-6.4, 3.55), 5.19),
                (T(-6.4, 5.1), 6.05), (T(-8.8, 5.1), 6.05))
    B.roof_quad("roof", (T(-6.4, 6.65), 5.19), (T(-8.8, 6.65), 5.19),
                (T(-8.8, 5.1), 6.05), (T(-6.4, 5.1), 6.05))
    c = T(-7.6, 5.1)
    g.box("trim", [c[0], 0.55, -c[1]], [3.6, 1.1, 2.4], yaw=yaw)       # platform
    B.steps(front[0], front[1], tf(5.1), w=2.6, top=1.1, n=5)
    # two tall brick chimneys NW/back + round vent stack near solarium
    for u, v in ((3.2, 9.0), (3.2, 12.0)):
        c = T(u, v); g.box("wall", [c[0], 10.4, -c[1]], [1.15, 3.7, 1.15], yaw=yaw)
        g.box("trim", [c[0], 12.28, -c[1]], [1.35, 0.18, 1.35], yaw=yaw)
    c = T(0, -7.5)
    g.cylinder("trim", [c[0], 9.2, -c[1]], 0.48, 1.25, segments=12)
    g.cylinder("roof", [c[0], 10.42, -c[1]], 0.62, 0.22, segments=12)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Rosebud County Deaconess Hospital", GERS, B,
        [0.58, 0.30, 0.24, 1], [0.32, 0.30, 0.28, 1], [0.16, 0.20, 0.24, 1],
        EAVE, RIDGE,
        "Manual bespoke from S7+Photos pp.1,3 viewed. Red brick 2-story+daylight basement, hip roof, dentil cornice, stone medallions, pedimented classical entrance, glazed solarium SE end, lower NW addition, tall chimneys. Eave 8.1/ridge 9.9 by photo proportion. MAJOR footprint mismatch: Overture polygon is merged modern hospital complex 74x76m; historic ~27x13m block centered, wing identity unverified. No generator, no photo textures.",
        texture="brick")
