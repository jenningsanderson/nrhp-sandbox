#!/usr/bin/env python3
"""MANUAL bespoke: Flaming Arrow Lodge (94000784), 1934-35, Western Rustic.
Read Section 7 (form + continuation pp.1-2) + Photos pp.1,3,5 viewed
(captions pp.2,4,6: view NE / NW / N, Jan 1994 snow).
Evidence: low one-story linear log lodge 65x110 ft, long axis E-W, log
walls/gable ends/beams, saddle-notched corners, large overhang exposed
rafter ends, forest-green standing-seam metal roof (orig. roll roofing),
central gable with cross-gables at east/west ends infilled with lower
sloped hipped corners, reduced east gable, west dormer omitted for large
stone chimney above center of west wall, smaller stone chimney east end
near south wall, open-sided veranda wrapping western end, two small eave
dormers west elevation, larger single wall dormers centered north+south
with entries, very large divided-light windows (4x3, central 8x3, pairs),
hand-hewn log frames, board doors diagonal brace, concrete foundation
faced random native stone at west, small basement windows west.
Photos confirm: stone foundation + basement windows west/southwest,
veranda log posts west, chimney mass, cross-gable ends, south wall
dormer + ranked windows, low broad roof.
FOOTPRINT FLAG: Overture polygon 37x25m irregular/rotated (ML) vs text
33.5x19.8m; width inflated (terrace/veranda merged). Model is text-size
lodge in frame rotated 13deg to footprint long axis + west veranda;
extends slightly beyond polygon west/south. Heights: Overture 4.93m is
below ridge in photos; eave 4.4, ridge 8.2, west chimney 9.6 by photo
proportion (flagged).
Local: u east along lodge, v north.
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
 {'gersId':'30a6c11d-8ea6-4d92-8582-813aec24f6e4','version':4,
  'outline':[[-110.8849754,45.8095896],[-110.8849817,45.8096131],[-110.8851358,45.8095929],[-110.8851084,45.8094912],[-110.8851046,45.8094917],[-110.8850803,45.8094014],[-110.8849235,45.8094219],[-110.8849327,45.8094562],[-110.8846581,45.8094921],[-110.8846942,45.8096264],[-110.8849754,45.8095896]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000784", "30a6c11d-8ea6-4d92-8582-813aec24f6e4"
ANG = math.radians(13)
EU = (math.cos(ANG), math.sin(ANG)); EV = (-math.sin(ANG), math.cos(ANG))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
EAVE, RIDGE = 5.0, 8.1

def faces(B, u0, u1, v0, v1, h, mat="wall", base=1.2):
    B.c = T((u0+u1)/2, (v0+v1)/2)
    f = {"S": (T(u0,v0),T(u1,v0)), "E": (T(u1,v0),T(u1,v1)),
         "N": (T(u1,v1),T(u0,v1)), "W": (T(u0,v1),T(u0,v0))}
    for a, b in f.values():
        B.wall(a, b, h, mat); B.strip(a, b, 0, base, "trim", 0.08)
    return f

def gable_uv(B, u0, u1, v0, v1, eave, top, axis, over=0.9):
    g = B.g; u0-=over; u1+=over; v0-=over; v1+=over
    if axis == "u":   # ridge along u, gables E/W
        vm = (v0+v1)/2
        B.roof_quad("roof", (T(u0,v0),eave),(T(u1,v0),eave),(T(u1,vm),top),(T(u0,vm),top))
        B.roof_quad("roof", (T(u1,v1),eave),(T(u0,v1),eave),(T(u0,vm),top),(T(u1,vm),top))
        for u in (u0+over, u1-over):
            g.triangle("wall", P(T(u,v0+over),eave), P(T(u,v1-over),eave), P(T(u,vm),top))
    else:             # ridge along v, gables N/S
        um = (u0+u1)/2
        B.roof_quad("roof", (T(u1,v0),eave),(T(u1,v1),eave),(T(um,v1),top),(T(um,v0),top))
        B.roof_quad("roof", (T(u0,v1),eave),(T(u0,v0),eave),(T(um,v0),top),(T(um,v1),top))
        for v in (v0+over, v1-over):
            g.triangle("wall", P(T(u0+over,v),eave), P(T(u1-over,v),eave), P(T(um,v),top))

def box_uv(B, u0, u1, v0, v1, h0, h1, mat):
    c = T((u0+u1)/2, (v0+v1)/2); yaw = math.atan2(-EU[1], EU[0])
    B.g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=yaw)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    U0, U1, V0, V1 = -16.7, 16.7, -9.9, 9.9
    f = faces(B, U0, U1, V0, V1, EAVE)
    # central gable + cross-gables at both ends (lower hipped corners approx
    # by the intersecting lower cross-gable eaves)
    gable_uv(B, -13.5, 13.5, V0, V1, EAVE, RIDGE, "u", over=1.0)
    gable_uv(B, U0, -10.5, V0, V1, EAVE-0.15, 7.4, "v", over=1.0)
    gable_uv(B, 10.5, U1, V0, V1, EAVE-0.15, 7.0, "v", over=1.0)  # reduced east gable
    # exposed rafter tails under south/north eaves
    for v, sgn in [(V0-0.55,-1),(V1+0.55,1)]:
        for i in range(14):
            u = -15.5 + i*2.38
            box_uv(B, u-0.09, u+0.09, v-0.5, v+0.5, EAVE-0.28, EAVE-0.08, "wall")
    # corner log wings: stacked projecting log ends at main corners
    for u, v in [(U0,V0),(U0,V1),(U1,V0),(U1,V1)]:
        for i in range(5):
            h = 1.5 + i*0.62
            box_uv(B, u-0.55, u+0.55, v-0.16, v+0.16, h, h+0.3, "wall")
            box_uv(B, u-0.16, u+0.16, v-0.55, v+0.55, h+0.24, h+0.54, "wall")
    # --- west veranda wrapping western end: posts + low hip-ish roof ---
    B.c = T(-18, 0)
    for v in (-8.6, -4.3, 0, 4.3, 8.6):
        p = T(-19.6, v); B.column(p[0], p[1], 0.9, 4.2, r=0.17, mat="wall")
    for u in (-19.6,):
        for v in (-8.6, 8.6):
            pass
    for v in (-8.6, 8.6):  # side posts wrapping corners
        for u in (-18.2,):
            p = T(u, v); B.column(p[0], p[1], 0.9, 4.2, r=0.17, mat="wall")
    box_uv(B, -20.1, -16.4, -9.4, 9.4, 0, 0.9, "trim")       # stone terrace base
    B.roof_quad("roof", (T(-20.3,-9.8),4.25),(T(-20.3,9.8),4.25),(T(-16.2,9.8),5.05),(T(-16.2,-9.8),5.05))
    for sgn in (-1, 1):  # veranda side roof returns
        B.roof_quad("roof", (T(-20.3,sgn*9.8),4.25),(T(-13.5,sgn*10.9),4.8),
                    (T(-13.5,sgn*9.9),4.95),(T(-16.2,sgn*9.8),5.05))
    # --- wall dormers centered north + south, with entries ---
    for sgn, name in [(-1,"S"),(1,"N")]:
        v_out = sgn*(9.9+1.1)
        fd = faces(B, -2.6, 2.6, min(sgn*9.9, v_out), max(sgn*9.9, v_out), 5.4)
        gable_uv(B, -2.6, 2.6, min(sgn*9.9, v_out), max(sgn*9.9, v_out), 5.4, 6.7, "v", over=0.45)
        B.c = T(0, sgn*10)
        seg = fd["S"] if sgn < 0 else fd["N"]
        B.door(seg[0], seg[1], 0.5, w=1.2, h0=0.9, h1=3.1, transom=False)
        B.rect(seg[0], seg[1], 0.22, 1.3, 1.7, 3.6, mullions=2)
        B.rect(seg[0], seg[1], 0.78, 1.3, 1.7, 3.6, mullions=2)
        B.steps(seg[0], seg[1], 0.5, w=2.0, top=0.9, n=4)
    # two small eave dormers, west elevation roof slope
    for v in (-4.5, 4.5):
        box_uv(B, -17.4, -16.0, v-0.65, v+0.65, 5.2, 6.2, "wall")
        B.roof_quad("roof", (T(-17.7,v-0.85),6.2),(T(-17.7,v+0.85),6.2),(T(-15.8,v),6.9),(T(-15.8,v),6.9))
        B.c = T(-18, v)
        B.rect(T(-17.4,v+0.65), T(-17.4,v-0.65), 0.5, 0.8, 5.4, 6.1, mullions=1)
    # --- fenestration: large divided-light, pairs; central 8x3 wider ---
    B.c = T(0, 0)
    for name in ("S", "N"):
        seg = f[name]
        for t, w in [(0.10,2.6),(0.24,2.6),(0.38,3.6),(0.62,3.6),(0.76,2.6),(0.90,2.6)]:
            B.rect(seg[0], seg[1], t, w, 1.5, 4.35, mullions=3)
        # small basement windows in stone base
        for t in (0.16, 0.5, 0.84):
            B.rect(seg[0], seg[1], t, 1.0, 0.35, 1.0, mullions=1)
    # west end: big windows either side of chimney + basement windows (photo p.1)
    seg = f["W"]
    for t in (0.22, 0.78):
        B.rect(seg[0], seg[1], t, 3.0, 1.5, 4.35, mullions=3)
        B.rect(seg[0], seg[1], t, 0.95, 0.3, 0.95, mullions=1)
    B.door(seg[0], seg[1], 0.5, w=1.2, h0=0.9, h1=3.1, transom=False)
    # east end: smaller 2x3 casements (residential end)
    seg = f["E"]
    for t in (0.25, 0.5, 0.75):
        B.rect(seg[0], seg[1], t, 1.5, 1.7, 3.6, mullions=1)
    # --- stone chimneys: large west-center, smaller east near south ---
    box_uv(B, -17.5, -15.9, -1.1, 1.1, 0, 9.3, "trim")
    box_uv(B, -17.7, -15.7, -1.3, 1.3, 9.3, 9.6, "trim")
    box_uv(B, 13.6, 14.8, -7.2, -6.0, 4.0, 8.5, "trim")
    box_uv(B, 13.45, 14.95, -7.35, -5.85, 8.5, 8.75, "wall")  # brick-altered cap
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Flaming Arrow Lodge", GERS, B,
        [0.42,0.30,0.19,1], [0.16,0.30,0.22,1], [0.55,0.65,0.70,1],
        EAVE, 9.6,
        "Manual bespoke from S7 + Photos pp.1,3,5 viewed. One-story log lodge 33.5x19.8m (text 110x65ft) rotated 13deg to footprint axis, central gable + cross-gable ends, forest-green metal roof eave 5.0m ridge 8.1m, west wraparound veranda on log posts, N/S wall dormers with entries, west eave dormers, large divided-light windows, stone foundation/basement windows, large west stone chimney 9.6m + smaller east chimney. Footprint polygon irregular/inflated - flagged. No generator, no photo textures.",
        texture="clapboard")
