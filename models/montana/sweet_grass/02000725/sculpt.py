#!/usr/bin/env python3
"""MANUAL bespoke: Carnegie Public Library (02000725), 314 McLeod St, Big Timber, 1913.
Read Section 7 + Photos pp.1,3,5,7,9 (captions 2,4,6,8,10).
Evidence: one-story rectangular Neoclassical brick (rose-colored) on split
river-rock daylight-basement foundation, sandstone water table, hipped wood-
shingle roof, elaborate boxed eave with dentils, brick interior chimney north
side of west slope, capped vent pipe at ridge center; three-bay facade (east,
here NE in footprint frame) with centered pedimented entry on single Roman
Tuscan columns either side of paired one-light/one-panel doors with five-light
transom, sandstone frieze, river-rock knee walls flanking four sandstone
steps; tripled windows with transoms in facade side bays at main + basement
levels, narrow basement window north of entry; north/south elevations two
evenly spaced window pairs at main + basement; rear three single main windows,
four basement hoppers; main windows 2-light double-hung with 1-light transoms.
FOOTPRINT FLAG (MAJOR): Overture/OSM polygon is a 27.0x19.1m rotated
rectangle - ~1.6x linear the evidence building (~17.5 deep x 15.0 facade by
door/triple-window proportion in photos). Model is evidence-scaled, centered
on footprint centroid in footprint orientation (facade NE); polygon likely
includes grounds or is a wrong/oversized join. Heights: eave 6.15, ridge 9.4,
chimney 9.9 (manifest eave 6.48/total 9.68 from ML height, close, superseded
by photo proportion).
Local: u along facade (NW+), v toward facade (NE+); T() = footprint frame.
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
 {'gersId':'d3d10693-cbbb-4aa3-ab95-d5ac365931e3','version':2,
  'outline':[[-109.9529188,45.8325217],[-109.9530814,45.8326509],[-109.9533442,45.8324904],[-109.9531815,45.8323611],[-109.9529188,45.8325217]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "02000725", "d3d10693-cbbb-4aa3-ab95-d5ac365931e3"
EV = (0.754, 0.657); EU = (-0.657, 0.754)   # v to facade NE, u NW along facade
def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U, V = 7.5, 8.75
EAVE, RIDGE, TOTAL = 6.15, 9.4, 9.9
YAW = math.atan2(-EU[1], EU[0])

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def lbox(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0 + u1) / 2, (v0 + v1) / 2)
        g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [u1 - u0, h1 - h0, v1 - v0], yaw=YAW)
    faces = {"facade": S(-U, V, U, V), "rear": S(U, -V, -U, -V),
             "north": S(U, V, U, -V), "south": S(-U, -V, -U, V)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 1.55, "trim", 0.07)        # river-rock basement
        B.strip(seg[0], seg[1], 1.55, 1.82, "trim", 0.11)     # sandstone water table
        B.strip(seg[0], seg[1], 5.72, 5.92, "trim", 0.14)     # boxed eave band
        B.strip(seg[0], seg[1], 5.92, EAVE, "trim", 0.30)     # eave soffit projection
        # dentil row under eave
        a, c = seg; L = math.hypot(c[0] - a[0], c[1] - a[1]); cnt = int(L / 0.42)
        for i in range(cnt):
            B.rect(a, c, (i + 0.5) / cnt, 0.18, 5.48, 5.72, mat="trim", trim=False, mullions=0)
    # hipped roof, ridge along v, moderate overhang
    ov = 0.55
    ra, rb = T(0, -4.6), T(0, 4.6)
    cn = [T(-U - ov, V + ov), T(U + ov, V + ov), T(U + ov, -V - ov), T(-U - ov, -V - ov)]
    B.roof_quad("roof", (cn[0], EAVE), (cn[1], EAVE), (rb, RIDGE), (ra, RIDGE))
    B.roof_quad("roof", (cn[2], EAVE), (cn[3], EAVE), (ra, RIDGE), (rb, RIDGE))
    g.triangle("roof", P(cn[1], EAVE), P(cn[2], EAVE), P(rb, RIDGE))
    g.triangle("roof", P(cn[3], EAVE), P(cn[0], EAVE), P(ra, RIDGE))
    f = faces["facade"]
    def tf(u): return (u + U) / (2 * U)
    # facade triple windows main + basement, narrow basement window N of entry
    for u in (-4.9, 4.9):
        B.rect(f[0], f[1], tf(u), 2.7, 2.55, 5.35, mullions=2)
        B.rect(f[0], f[1], tf(u), 2.7, 5.02, 5.35, mat="trim", trim=False, mullions=2)
        B.rect(f[0], f[1], tf(u), 2.4, 0.35, 1.28, mullions=2)
    B.rect(f[0], f[1], tf(3.05), 0.55, 0.4, 1.2, mullions=0)
    # pedimented entry portico: frieze, pediment, Tuscan columns, doors, steps,
    # river-rock knee walls
    lbox("trim", -2.75, 2.75, V, V + 1.5, 5.92, 6.48)                    # frieze/entablature
    g.triangle("trim", P(T(-2.9, V + 1.55), 6.48), P(T(2.9, V + 1.55), 6.48),
               P(T(0, V + 1.55), 8.35))                                   # pediment
    B.roof_quad("roof", (T(-2.9, V + 1.55), 6.48), (T(0, V + 1.55), 8.35),
                (T(0, V - 0.4), 8.35), (T(-2.9, V - 0.4), 6.48))
    B.roof_quad("roof", (T(0, V + 1.55), 8.35), (T(2.9, V + 1.55), 6.48),
                (T(2.9, V - 0.4), 6.48), (T(0, V - 0.4), 8.35))
    for u in (-1.9, 1.9):
        c = T(u, V + 1.05); B.column(c[0], c[1], 1.82, 5.92, r=0.33)
        lbox("trim", u - 0.42, u + 0.42, V + 0.55, V + 1.5, 0.9, 1.82)    # stone half-wall
    B.door(f[0], f[1], tf(0), w=1.7, h0=1.82, h1=4.35, double=True, transom=True)
    for sgn in (1, -1):  # knee walls flanking steps
        lbox("trim", sgn * 1.55 - 0.35, sgn * 1.55 + 0.35, V + 1.2, V + 2.75, 0, 1.35)
        lbox("trim", sgn * 1.55 - 0.45, sgn * 1.55 + 0.45, V + 1.15, V + 2.8, 1.35, 1.5)
    for i in range(4):   # four sandstone steps
        lbox("trim", -1.25, 1.25, V + 1.35 + i * 0.34, V + 1.69 + i * 0.34, 0, 1.82 - (i + 1) * 0.42)
    # side elevations: two window pairs main + basement
    for name in ("north", "south"):
        seg = faces[name]
        for v in (-4.2, 4.2):
            t = (V - v) / (2 * V) if name == "north" else (v + V) / (2 * V)
            B.rect(seg[0], seg[1], t, 1.95, 2.55, 5.35, mullions=1)
            B.rect(seg[0], seg[1], t, 1.95, 5.02, 5.35, mat="trim", trim=False, mullions=1)
            B.rect(seg[0], seg[1], t, 1.8, 0.35, 1.28, mullions=1)
    # rear: three single main windows, four basement hoppers
    r = faces["rear"]
    for u in (-4.5, 0, 4.5):
        B.rect(r[0], r[1], (U - u) / (2 * U), 1.0, 2.7, 5.3, mullions=0)
    for u in (-5.4, -1.8, 1.8, 5.4):
        B.rect(r[0], r[1], (U - u) / (2 * U), 0.95, 0.4, 1.25, mullions=0)
    # brick chimney north side of west (rear) slope + ridge vent pipe
    c = T(4.7, -5.6)
    g.box("wall", [c[0], (7.2 + TOTAL) / 2, -c[1]], [0.85, TOTAL - 7.2, 0.85], yaw=YAW)
    g.box("trim", [c[0], TOTAL - 0.08, -c[1]], [1.02, 0.16, 1.02], yaw=YAW)
    vc = T(0, 0)
    g.cylinder("accent", [vc[0], RIDGE, -vc[1]], 0.16, 0.55, segments=10)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Carnegie Public Library", GERS, B,
        [0.62, 0.38, 0.32, 1], [0.36, 0.32, 0.29, 1], [0.17, 0.20, 0.24, 1],
        EAVE, TOTAL,
        "Manual bespoke from Section 7 + Photos pp.1,3,5,7,9 viewed. Neoclassical rose-brick Carnegie library on split river-rock daylight basement with sandstone water table, hipped shingle roof (eave 6.15, ridge 9.4, chimney 9.9), boxed eave with dentils, pedimented entry on Roman Tuscan columns with frieze, paired doors/five-light transom, stone knee walls and steps, tripled facade windows, paired side windows, rear singles/hoppers. MAJOR footprint mismatch: Overture polygon 27.0x19.1m is ~1.6x linear the evidence building (17.5x15.0m); model evidence-scaled at footprint centroid/orientation, flagged. No generator, no photo textures.",
        texture="brick")
