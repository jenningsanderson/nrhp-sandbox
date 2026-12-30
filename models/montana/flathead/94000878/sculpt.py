#!/usr/bin/env python3
"""MANUAL bespoke: Continental Oil Company Warehouse and Garage
(94000878), Kalispell. Read S7 + Photos odd pp.1,3,5,7,9,11,13,15,
17,19,21 (even=captions, Dec 1992). Cache-first, no NPS fetch.
Local u=east(13deg), v=north. OSM footprint 34.4x12.6m = WAREHOUSE
only; garage (NE, 4 bays W, stucco panels/pilasters, shed roof
stepping E) is a separate OSM footprint ~33m NE, excluded+flagged.
Warehouse: W end 1903 gabled metal roof, arched windows, random
rubble foundation, bricked arched basement windows, multi-paned N
window, blank S wall w/ painted sign (p.1, panel only, no lettering);
E end 1910-27 flat roof parapeted cornice metal coping, concrete
basement, offices E, S door/windows+basement windows (p.11), N
loading platform + metal shed canopy (pp.15,19), E end window (p.21).
Heights: Overture 5.13 retained as parapet; W ridge photo-ratio."""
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
 {'gersId':'0b4243ff-3e60-4b0e-864d-1755ce1a9e5d','version':2,
  'outline':[[-114.3153328,48.2001197],[-114.3153808,48.2002377],[-114.3158292,48.2001594],[-114.3157885,48.2000495],[-114.3153328,48.2001197]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000878", "0b4243ff-3e60-4b0e-864d-1755ce1a9e5d"
ANG = math.radians(13)
def T(u, v): return [u*math.cos(ANG)-v*math.sin(ANG), u*math.sin(ANG)+v*math.cos(ANG)]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def centre(u, v): B.c = tuple(T(u, v))
    def walls(u0, u1, v0, v1, h, mat="wall", h0=0.0):
        centre((u0+u1)/2, (v0+v1)/2)
        for a, bb in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(a, bb, h, mat, h0, 0)

    V0, V1 = -6.25, 6.25
    # ---- west wing 1903: gabled metal roof, eave4.35 ridge6.85 ----
    walls(-17.2, -4.8, V0, V1, 4.35, "wall")
    centre(-11, 0)
    for a, bb in [S(-17.2, V0, -4.8, V0), S(-17.2, V1, -17.2, V0), S(-4.8, V1, -17.2, V1)]:
        B.strip(a, bb, 0, 0.85, "roof", 0.08)  # random rubble foundation
    vm = 0.0
    B.roof_quad("roof", (T(-17.55, V0-0.35), 4.35), (T(-4.55, V0-0.35), 4.35),
                (T(-4.55, vm), 6.85), (T(-17.55, vm), 6.85))
    B.roof_quad("roof", (T(-4.55, V1+0.35), 4.35), (T(-17.55, V1+0.35), 4.35),
                (T(-17.55, vm), 6.85), (T(-4.55, vm), 6.85))
    g.triangle("wall", P(T(-17.2, V0), 4.35), P(T(-17.2, V1), 4.35), P(T(-17.2, vm), 6.85))
    centre(-11, 0); a, bb = S(-17.2, V1, -17.2, V0)   # west gable (p.13)
    B.arch(a, bb, 0.42, 1.25, 3.35, 4.95)               # arched window high
    B.arch(a, bb, 0.42, 0.95, 0.25, 1.15)               # bricked basement arch (dark)
    centre(-11, 0); a, bb = S(-17.2, V0, -4.8, V0)     # south blank + sign panel
    B.poly(a, bb, 0.34, 3.9, [(-.5, 1.35), (.5, 1.35), (.5, 3.65), (-.5, 3.65)], "trim", 0.06)
    for i in range(7):  # sign panel slats, NO lettering fabricated
        B.poly(a, bb, 0.34+(i-3)*0.045, 0.05, [(-.5, 1.4), (.5, 1.4), (.5, 3.6), (-.5, 3.6)], "roof", 0.09)
    B.arch(a, bb, 0.78, 0.9, 0.25, 1.1)                 # bricked basement S
    centre(-11, 0); a, bb = S(-4.8, V1, -17.2, V1)     # north multi-paned window
    B.rect(a, bb, 0.38, 1.7, 2.1, 3.55, mullions=3)
    B.arch(a, bb, 0.72, 0.95, 1.7, 3.15)

    # ---- east wing: flat roof, parapet 5.13 (Overture), coping ----
    walls(-4.8, 17.2, V0, V1, 5.13, "wall")
    centre(6.2, 0)
    for a, bb in [S(-4.8, V0, 17.2, V0), S(17.2, V0, 17.2, V1), S(17.2, V1, -4.8, V1)]:
        B.strip(a, bb, 0, 0.8, "roof", 0.07)            # concrete basement
        B.strip(a, bb, 4.82, 5.13, "trim", 0.13)        # parapet coping
    p = T(6.2, 0); g.box("roof", [p[0], 4.78, -p[1]], [21.7, 0.14, 12.2], yaw=-ANG)  # flat roof
    # stepped/curved parapet raises S + E (pp.11,21 mission-ish caps)
    centre(6.2, 0); a, bb = S(-4.8, V0, 17.2, V0)
    for t, w in [(0.10, 3.2), (0.52, 4.4), (0.90, 3.4)]:
        B.poly(a, bb, t, w, [(-.5, 5.13), (.5, 5.13), (.34, 5.62), (-.34, 5.62)], "wall", 0.10)
        B.poly(a, bb, t, w*0.72, [(-.5, 5.58), (.5, 5.58), (.5, 5.72), (-.5, 5.72)], "trim", 0.13)
    centre(10, 0); a, bb = S(17.2, V0, 17.2, V1)
    B.poly(a, bb, 0.5, 4.2, [(-.5, 5.13), (.5, 5.13), (.34, 5.58), (-.34, 5.58)], "wall", 0.10)
    # south facade E wing (p.11): door, windows, basement windows
    centre(6.2, 0); a, bb = S(-4.8, V0, 17.2, V0)
    B.door(a, bb, 0.30, w=1.05, h0=0.8, h1=3.05, transom=False)
    B.steps(a, bb, 0.30, w=1.7, top=0.8, n=3)
    for t in (0.10, 0.19, 0.43, 0.52, 0.72):
        B.rect(a, bb, t, 1.15, 2.05, 3.55, mullions=2)
    for t in (0.24, 0.62, 0.84):
        B.rect(a, bb, t, 1.25, 0.22, 0.72, mullions=1)  # basement
    # brick pilasters S (subtle, photo piers at parapet breaks)
    for t in (0.02, 0.36, 0.66, 0.97):
        B.poly(a, bb, t, 0.55, [(-.5, 0), (.5, 0), (.5, 5.35), (-.5, 5.35)], "wall", 0.12)
    # east end (p.21): window + door in recess
    centre(10, 0); a, bb = S(17.2, V0, 17.2, V1)
    B.rect(a, bb, 0.62, 1.6, 2.0, 3.45, mullions=2)
    B.door(a, bb, 0.30, w=0.95, h0=0.25, h1=2.5, transom=False)
    # north: loading platform + metal shed canopy (pp.15,19)
    p = T(6.0, V1+1.15); g.box("roof", [p[0], 0.45, -p[1]], [17.5, 0.9, 2.3], yaw=-ANG)  # platform
    B.roof_quad("roof", (T(-3.2, V1+2.75), 3.35), (T(15.2, V1+2.75), 3.35),
                (T(15.2, V1-0.1), 4.35), (T(-3.2, V1-0.1), 4.35))  # shed canopy
    for u in (-2.6, 1.5, 5.6, 9.7, 14.6):
        q = T(u, V1+2.55); B.column(q[0], q[1], 0.9, 3.38, r=0.07, mat="accent", square=True)
    centre(6.2, 0); a, bb = S(17.2, V1, -4.8, V1)
    B.door(a, bb, 0.42, w=1.15, h0=0.9, h1=3.15, transom=False)   # platform door
    B.rect(a, bb, 0.62, 2.1, 1.95, 3.35, mullions=3)              # multi-paned
    B.rect(a, bb, 0.80, 1.15, 2.05, 3.4, mullions=1)
    B.door(a, bb, 0.22, w=1.0, h0=0.9, h1=3.0, transom=False)
    # small brick chimney near junction (p.11) + vent
    p = T(-2.6, 1.8)
    g.box("wall", [p[0], 5.55, -p[1]], [0.7, 1.5, 0.7], yaw=-ANG)
    g.box("trim", [p[0], 6.32, -p[1]], [0.88, 0.16, 0.88], yaw=-ANG)
    p = T(3.4, -1.5); g.cylinder("accent", [p[0], 4.85, -p[1]], 0.11, 1.15, segments=8)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Continental Oil Company Warehouse and Garage", GERS, B,
        [0.55, 0.36, 0.28, 1], [0.38, 0.36, 0.34, 1], [0.16, 0.17, 0.18, 1],
        5.13, 6.85,
        "Manual bespoke S7+Photos pp.1,11,13,15,19,21: warehouse only (garage separate footprint NE excluded); parapet5.13 Overture, W gable ridge6.85 photo-ratio, loading platform+canopy N. No generator/photo textures.",
        texture="brick")
