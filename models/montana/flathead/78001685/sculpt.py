#!/usr/bin/env python3
"""MANUAL bespoke: Belton Chalets (78001685), West Glacier - LARGER hotel.
Read nomination S7 + Photos pp.1,3,5,7 (captions 2,4,6,8). Complex of FOUR
structures: original ca.1907 smaller hotel (photo p.5, dining/tap, veranda
removed), two 1913 cottages (photo p.7), large 24-room 1913 hotel (photo
p.3 'North & West Sides of Larger Hotel'). Matched Overture footprint is a
35.8 x 17.9m rectangle, long axis NE parallel US-2/railroad - that size/
orientation is the larger hotel, so ONLY it is modeled; smaller hotel +
2 cottages flagged, not modeled. OSM name 'Belton Grill' may point at the
smaller building - identity uncertainty flagged.
Evidence (larger hotel): steep gable roof, heavy 6ft eaves on 8in square
beams, rough-sawn clapboard stained brown, native lumber+stone, large
stone columns supporting main-floor porch on north+west, ornate balcony
railings main+second floors, leaded casement windows, elevated main floor
(kitchen/dining below), stone fireplaces. Photo p.3: stone piers below
porch, long NW balcony, upper balconies at both ends, paired casements.
Heights: Overture ML 5.82m rejected (lower+main+second+eaves); eave 7.9m,
ridge 12.6m by photo proportion. Local: u NE long axis, v NW (front +v).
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
 {'gersId':'c5e2e11e-bdc9-4830-b662-30a2f5491c16','version':4,
  'outline':[[-113.9762733,48.496896],[-113.9764762,48.4969842],[-113.9767439,48.4967137],[-113.9765411,48.4966255],[-113.9762733,48.496896]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "78001685", "c5e2e11e-bdc9-4830-b662-30a2f5491c16"
EU = (0.5446, 0.8387); EV = (-0.8387, 0.5446)
def T(u, v): return [u*EU[0] + v*EV[0], u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U0, U1 = -17.4, 17.4          # gable ends SW / NE
VF, VB = 6.8, -8.2            # NW front wall / SE back wall (porch to v=9.2)
EAVE, RIDGE = 7.9, 12.6
YAW = math.atan2(-EU[1], EU[0])

def box_uv(B, u, v, w, d, h0, h1, mat="accent"):
    c = T(u, v)
    B.g.box(mat, [c[0], (h0+h1)/2, -c[1]], [w, h1-h0, d], yaw=YAW)

def build():
    pts, _ = footprint(GERS)
    B = Builder([T(U0, VB), T(U1, VB), T(U1, 9.2), T(U0, 9.2)])
    B.c = tuple(T(0, 0)); g = B.g
    front = S(U0, VF, U1, VF); back = S(U1, VB, U0, VB)
    sw = S(U0, VB, U0, VF); ne = S(U1, VF, U1, VB)
    for seg in (front, back, sw, ne):
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 2.3, "trim", 0.06)      # stone lower level
    # steep gable roof, ridge along u, 1.8m (6ft) eaves all round
    rv = (VF + VB) / 2
    B.roof_quad("roof", (T(U0-1.6, 9.4), EAVE), (T(U1+1.6, 9.4), EAVE),
                (T(U1+1.6, rv), RIDGE), (T(U0-1.6, rv), RIDGE))
    B.roof_quad("roof", (T(U1+1.6, VB-1.8), EAVE), (T(U0-1.6, VB-1.8), EAVE),
                (T(U0-1.6, rv), RIDGE), (T(U1+1.6, rv), RIDGE))
    for u in (U0, U1):  # gable triangles
        g.triangle("wall", P(T(u, VB), EAVE), P(T(u, VF), EAVE), P(T(u, rv), RIDGE))
        B.disc(S(u, VB, u, VF)[0], S(u, VB, u, VF)[1], (rv-VB)/(VF-VB), 0.8, 9.6, "accent", 0.08, ring=True)
    # eave support beams (8in square) under NW + SE eaves
    for u in [x*2.2 for x in range(-8, 9)]:
        box_uv(B, u, 8.2, 0.22, 1.7, EAVE-0.55, EAVE-0.3, "accent")
        box_uv(B, u, VB-1.0, 0.22, 2.2, EAVE-0.55, EAVE-0.3, "accent")
    # NW porch: deck, stone piers, timber posts, railing (main floor)
    box_uv(B, 0, 8.0, 35.6, 2.6, 2.15, 2.35, "wall")
    box_uv(B, 0, 8.95, 35.6, 0.35, 0, 2.15, "trim")
    box_uv(B, U0-1.55, 0, 0.35, 15.5, 0, 2.15, "trim")  # stone lower wall flush w/ piers
    for u in [x*2.9 for x in range(-6, 7)]:
        box_uv(B, u, 9.0, 0.85, 0.85, 0, 2.15, "trim")          # stone piers/columns
        box_uv(B, u, 9.0, 0.26, 0.26, 2.35, 5.3, "wall")      # porch posts
    box_uv(B, 0, 9.15, 35.6, 0.09, 3.25, 3.38, "trim")          # rail top
    box_uv(B, 0, 9.15, 35.6, 0.07, 2.55, 2.65, "trim")
    for u in [x*0.9 for x in range(-19, 20)]:
        box_uv(B, u, 9.15, 0.06, 0.06, 2.65, 3.25, "trim")      # balusters
    # second-floor balconies at both ends of NW front (photo p.3)
    for uc in (-13.5, 13.5):
        box_uv(B, uc, 7.8, 8.4, 2.1, 5.15, 5.32, "accent")
        box_uv(B, uc, 8.75, 8.4, 0.09, 6.15, 6.28, "trim")
        for du in (-3.6, -1.2, 1.2, 3.6):
            box_uv(B, uc+du, 8.6, 0.2, 0.2, 2.35, 5.15, "wall")
            box_uv(B, uc+du, 8.75, 0.06, 0.06, 5.32, 6.15, "trim")
    # SW gable-end porch+balcony wrapping west side (text: porch north+west)
    box_uv(B, U0-0.9, 0, 2.0, 15.5, 2.15, 2.35, "accent")
    box_uv(B, U0-0.9, 0, 2.0, 15.5, 5.15, 5.32, "accent")
    for v in (-6, -2, 2, 6):
        box_uv(B, U0-1.7, v, 0.8, 0.8, 0, 2.15, "trim")
        box_uv(B, U0-1.7, v, 0.24, 0.24, 2.35, 7.6, "wall")
    box_uv(B, U0-1.8, 0, 0.09, 15.5, 3.25, 3.38, "trim")
    box_uv(B, U0-1.8, 0, 0.09, 15.5, 6.15, 6.28, "trim")
    def atf(u): return (u - U0) / (U1 - U0)
    # NW windows: paired leaded casements, main + second; doors to balconies
    for u in (-15, -11, -7, -3.5, 0, 3.5, 7, 11, 15):
        B.rect(front[0], front[1], atf(u), 1.7, 3.0, 4.9, mullions=1)
    for u in (-7, -3.5, 0, 3.5, 7):
        B.rect(front[0], front[1], atf(u), 1.7, 5.9, 7.5, mullions=1)
    for u in (-13.5, 13.5):
        B.door(front[0], front[1], atf(u), w=1.3, h0=5.32, h1=7.5, double=True, transom=False)
        B.door(front[0], front[1], atf(u), w=1.3, h0=2.35, h1=4.7, double=True, transom=False)
    for u in (-12, -6, 0, 6, 12):   # lower-level windows in stone base
        B.rect(front[0], front[1], atf(u), 1.2, 0.8, 1.9, mullions=1)
    # SE back: regular casements, plain (unseen, inferred)
    for u in (-14, -9, -4.5, 0, 4.5, 9, 14):
        B.rect(back[0], back[1], (U1-u)/(U1-U0), 1.6, 3.0, 4.9, mullions=1)
        B.rect(back[0], back[1], (U1-u)/(U1-U0), 1.6, 5.9, 7.5, mullions=1)
    # gable ends: windows + SW doors to porches
    for seg, flip in ((sw, False), (ne, True)):
        for v in (-4.5, 0, 4.5):
            t = (v-VB)/(VF-VB) if not flip else (VF-v)/(VF-VB)
            B.rect(seg[0], seg[1], t, 1.4, 3.0, 4.9, mullions=1)
            B.rect(seg[0], seg[1], t, 1.4, 5.9, 7.5, mullions=1)
    # stone chimneys (fireplaces text; photo p.1 stack at NE)
    for u in (-13, 14.5):
        c = T(u, rv)
        g.box("wall", [c[0], 12.2, -c[1]], [1.1, 3.2, 1.1], yaw=YAW)
    # entry steps to NW porch centre
    B.steps(front[0], front[1], 0.5, w=2.6, top=2.3, n=6)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Belton Chalets", GERS, B,
        [0.34, 0.24, 0.16, 1], [0.26, 0.24, 0.22, 1], [0.18, 0.16, 0.13, 1],
        EAVE, RIDGE,
        "Manual bespoke from S7+Photos pp.1,3,5,7 viewed. Larger 24-room hotel only "
        "(footprint 35.8x17.9m = that building): brown clapboard, steep gable, 6ft "
        "eaves on beams, stone piers/columns, NW porch + end balconies, SW wrap "
        "porch, paired casements. Eave 7.9m ridge 12.6m by photo (Overture ML 5.82m "
        "rejected). Smaller hotel + 2 cottages of complex not modeled, flagged. "
        "No generator, no photo textures.",
        texture="clapboard")
