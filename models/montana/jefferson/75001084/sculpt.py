#!/usr/bin/env python3
"""MANUAL bespoke: Fraternity Hall (75001084), Elkhorn, c.1893.
Read nomination text + Photos PDF pp.1-4: p.1 HABS measured elevations/
section, p.3 photograph looking east (front + south side), captions pp.2,4.
Evidence: two-story frame, false front, ornate neo-classical cantilevered
balcony, simulated pilaster/arch treatment above eaves, vertical siding
band between floors, hip roof of hand-split wood shakes concealed behind
false front, lapped horizontal siding, native stone rubble foundation,
paneled doors with transoms front/rear/balcony, ~28x72 ft, faces northwest.
HABS section dims ~12'5" + 11'2" floors, ~9'7" roof: eave 7.4 m, ridge
10.0 m, raised central false-front bay 10.4 m. Overture ML height 4.01 m
rejected as incompatible with two tall floors (flagged).
FOOTPRINT: OSM polygon 10.2 x 23.0 m vs nominated 8.5 x 21.9 m; model uses
evidence width 8.6 m centred on footprint front edge, length 22.0 m inward,
so side walls sit inside the polygon (flagged in result.json).
Local: u along NW front (NE+), v inward SE. Origin = front-edge centre."""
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
 {'gersId':'4872116e-28b0-40b0-9ff9-e69b3c832f15','version':2,
  'outline':[[-111.9461964,46.2752001],[-111.9463118,46.2751543],[-111.9461415,46.2749827],[-111.9460319,46.2750366],[-111.9461964,46.2752001]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "75001084", "4872116e-28b0-40b0-9ff9-e69b3c832f15"
EU = (0.872, 0.490); EV = (0.490, -0.872); ORIGIN = (-6.45, 9.3)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
YAW = math.atan2(-EU[1], EU[0])
EAVE, RIDGE, TOP = 7.4, 10.0, 10.4
W, L = 4.3, 22.0  # half-width, length inward

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def box_uv(u0, u1, v0, v1, h0, h1, mat="wall"):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=YAW)
    def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    front = seg(-W, 0, W, 0); rear = seg(W, L, -W, L)
    side_ne = seg(W, 0, W, L); side_sw = seg(-W, L, -W, 0)
    # main walls + stone foundation + vertical-siding band between floors
    for s in (front, side_ne, rear, side_sw):
        B.wall(s[0], s[1], EAVE, "wall", 0, 0)
        B.strip(s[0], s[1], 0, 0.55, "accent", 0.07)       # rubble stone base
    B.strip(front[0], front[1], 3.65, 4.35, "trim", 0.06)  # vertical siding band
    for i in range(25):  # battens on the band
        B.rect(front[0], front[1], (i+0.5)/25, 0.07, 3.68, 4.32, mat="wall", trim=False, mullions=0)
    # hip roof behind false front, ridge along v, shakes
    e = 0.35
    ridge_a, ridge_b = T(0, 4.6), T(0, L-4.2)
    B.roof_quad("roof", (T(-W-e, 0.4), EAVE), (T(-W-e, L+e), EAVE), (ridge_b, RIDGE), (ridge_a, RIDGE))
    B.roof_quad("roof", (T(W+e, L+e), EAVE), (T(W+e, 0.4), EAVE), (ridge_a, RIDGE), (ridge_b, RIDGE))
    g.triangle("roof", P(T(-W-e, L+e), EAVE), P(T(W+e, L+e), EAVE), P(ridge_b, RIDGE))
    g.triangle("roof", P(T(W+e, 0.4), EAVE), P(T(-W-e, 0.4), EAVE), P(ridge_a, RIDGE))
    box_uv(-0.18, 0.18, 4.4, L-4.0, RIDGE-0.05, RIDGE+0.12, "roof")  # ridge cap
    # false front: side parapet panels to 8.7, raised central bay to TOP
    box_uv(-W-0.12, W+0.12, -0.28, 0.05, EAVE-0.1, 8.7, "wall")
    box_uv(-1.55, 1.55, -0.34, 0.05, EAVE-0.1, 10.05, "wall")
    box_uv(-W-0.3, W+0.3, -0.42, 0.02, 8.7, 8.92, "trim")            # cornice
    box_uv(-1.85, 1.85, -0.5, 0.02, 10.05, 10.28, "trim")            # central cornice
    box_uv(-0.9, 0.9, -0.42, 0.0, 10.28, TOP, "trim")                # centre crest
    for u in (-W+0.15, W-0.15, -1.62, 1.62):                         # corner piers
        box_uv(u-0.22, u+0.22, -0.45, 0.0, EAVE-0.1, 9.05, "trim")
    # simulated pilaster/arch arcade above eaves (HABS front elevation)
    ff = seg(-W, -0.30, W, -0.30)
    for i in range(9):
        u = -W + (i+0.5)*(2*W/9)
        if abs(u) < 1.7: continue
        B.arch(ff[0], ff[1], (u+W)/(2*W), 0.62, 7.55, 8.55, mat="wall")
    cf = seg(-1.55, -0.36, 1.55, -0.36)
    for u in (-0.95, 0, 0.95):
        B.arch(cf[0], cf[1], (u+1.55)/3.1, 0.62, 8.0, 9.85, mat="wall")
    # front fenestration: 3 bays both floors, central doors + transoms
    def at(u): return (u+W)/(2*W)
    for u in (-2.85, 2.85):
        B.rect(front[0], front[1], at(u), 1.05, 0.95, 3.35, mullions=0)
        B.rect(front[0], front[1], at(u), 1.05, 4.95, 7.0, mullions=0)
    B.door(front[0], front[1], 0.5, w=1.5, h0=0.35, h1=3.15, double=True, transom=True)
    B.poly(front[0], front[1], 0.5, 0.95, [(-.5,2.35),(.5,2.35),(.5,3.0),(-.5,3.0)], 'accent', 0.11)
    B.steps(front[0], front[1], 0.5, w=2.2, top=0.35, n=2)
    B.door(front[0], front[1], 0.5, w=1.15, h0=4.55, h1=6.95, transom=True)  # balcony door
    # cantilevered balcony: platform, brackets, railing, posts to arcade
    box_uv(-1.5, 1.5, -1.25, 0.0, 4.32, 4.52, "trim")
    for u in (-1.25, -0.45, 0.45, 1.25):  # diagonal-look brackets (stepped)
        box_uv(u-0.09, u+0.09, -1.05, -0.55, 3.95, 4.32, "trim")
        box_uv(u-0.09, u+0.09, -0.6, -0.05, 3.6, 3.98, "trim")
    box_uv(-1.5, 1.5, -1.28, -1.16, 5.42, 5.56, "trim")              # top rail
    box_uv(-1.5, -1.38, -1.25, 0.0, 5.42, 5.56, "trim")
    box_uv(1.38, 1.5, -1.25, 0.0, 5.42, 5.56, "trim")
    for i in range(13):  # balusters
        u = -1.38 + i*0.23
        box_uv(u-0.035, u+0.035, -1.26, -1.18, 4.52, 5.42, "trim")
    for u in (-1.42, 1.42):  # tall posts carrying false-front centre
        box_uv(u-0.09, u+0.09, -1.24, -1.06, 4.52, 8.0, "trim")
    # sides (HABS: 2 windows/floor, small recent vents between floors)
    for s, flip in ((side_ne, False), (side_sw, True)):
        for v in (6.0, 13.5):
            t = v/L if not flip else 1-v/L
            B.rect(s[0], s[1], t, 1.0, 1.0, 3.3, mullions=0)
            B.rect(s[0], s[1], t, 1.0, 5.0, 6.9, mullions=0)
        for v in (3.2, 9.8, 16.5):
            t = v/L if not flip else 1-v/L
            B.rect(s[0], s[1], t, 0.34, 3.85, 4.25, mat="accent", trim=False, mullions=0)
    # rear (east elevation drawing): two tall door/window openings
    B.door(rear[0], rear[1], at(2.6), w=1.15, h0=0.35, h1=3.1, transom=True)
    B.rect(rear[0], rear[1], at(-2.6), 1.05, 0.9, 3.3, mullions=0)
    B.rect(rear[0], rear[1], 0.5, 0.9, 5.1, 6.8, mullions=0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Fraternity Hall", GERS, B,
        [0.52, 0.45, 0.36, 1], [0.38, 0.33, 0.27, 1], [0.16, 0.15, 0.14, 1],
        EAVE, TOP,
        "Manual bespoke from nomination text + Photos pp.1,3 (HABS elevations/section + 1973 photo). "
        "Weathered lapped siding, stone foundation, vertical-siding band, cantilevered balcony, "
        "arched false front with raised centre, hip shake roof behind. Eave 7.4m/ridge 10.0m/false "
        "front 10.4m from HABS section dims; Overture ML 4.01m rejected. Evidence 8.6x22.0m inside "
        "10.2x23.0m OSM footprint (flagged). No generator, no photo textures.",
        texture="clapboard")
