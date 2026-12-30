#!/usr/bin/env python3
"""MANUAL bespoke: Furst, John, House (98001296), Anaconda, Craftsman bungalow.
Read nomination text + Photos PDF pp.1,3 (captions 2,4; views to SW and NW,
July 1998).
Evidence: 1.5-story side-gable bungalow, rectangular plan, parged concrete
foundation/full basement, original wood clapboard, asphalt shingles, engaged
front (north) porch enclosed late-1930s with multi-light fixed windows, wood
columns on large battered piers, French doors + sidelights/transom at west
end of porch, sheltered door + cottage window flanked by 1-over-1s, central
front-gabled dormer with three short 1-over-1s, exposed rafter tails,
brackets, knee braces, shed-roofed dining pop-out (east, four 1-over-1s),
exterior brick fireplace chimney (east, north end) + interior brick chimney,
pair of 1-over-1s in each gable, west enclosed hip-roofed porch addition
c.1930 sheltering side entrance, rear central shed dormer (2 windows) over
two sets of three 1-over-1s.
Heights Overture-rooted: eave 4.3 m (ML 4.26), ridge 8.3 m (ML total 8.34);
chimney to 8.7 m.
FOOTPRINT FLAG: OSM polygon 10.1 x 18.9 m, long axis NNW-SSE, so the long
'front' faces ENE and gable ends NNW/SSE -- rotated ~70 deg from the text's
north/east/west labels and larger than a typical bungalow plan. Model is
rooted in the polygon (front = long ENE side, chimney end = NNW gable =
text east) and the rotation/size discrepancy is flagged, not hidden.
Local: u along front (SSE->NNW is -u; u+ = SSE), v inward WSW. Origin =
front-edge centre. Porch engaged within footprint depth."""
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
 {'gersId':'b2067bf4-a04e-401c-89ab-1dd9e81859d7','version':3,
  'outline':[[-112.972334,46.131376],[-112.972406,46.131213],[-112.972281,46.131186],[-112.972209,46.131349],[-112.972334,46.131376]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "98001296", "b2067bf4-a04e-401c-89ab-1dd9e81859d7"
# front long edge (7.6,7.5)->(2.0,-10.5): centre (4.8,-1.5), dir SSE
EU = (-0.297, -0.955); EV = (-0.955, 0.297); ORIGIN = (4.8, -1.5)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
YAW = math.atan2(-EU[1], EU[0])
EAVE, RIDGE = 4.3, 8.3
U, D = 8.6, 9.6   # half front length (inside 18.9), depth (inside 10.1)
PORCH = 2.3       # engaged porch depth

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def box_uv(u0, u1, v0, v1, h0, h1, mat="wall"):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=YAW)
    def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    front = seg(-U, PORCH, U, PORCH)          # main wall behind porch
    porch_f = seg(-U, 0, U, 0)
    rear = seg(U, D, -U, D)
    gable_nnw = seg(-U, D, -U, 0)             # text-east end (chimney)
    gable_sse = seg(U, 0, U, D)               # text-west end (side porch)
    for s in (front, rear, gable_nnw, gable_sse):
        B.wall(s[0], s[1], EAVE, "wall", 0, 0)
        B.strip(s[0], s[1], 0, 0.6, "trim", 0.06)   # parged concrete foundation
    # main side-gable roof, ridge along u, wide eaves, gable triangles
    e = 0.55; vm = D/2
    B.roof_quad("roof", (T(-U-e, -e), 3.55), (T(U+e, -e), 3.55),
                (T(U+e, vm), RIDGE), (T(-U-e, vm), RIDGE))       # front slope over porch
    B.roof_quad("roof", (T(U+e, D+e), EAVE-0.75), (T(-U-e, D+e), EAVE-0.75),
                (T(-U-e, vm), RIDGE), (T(U+e, vm), RIDGE))       # rear slope
    for u in (-U, U):
        g.triangle("wall", P(T(u, 0), EAVE), P(T(u, D), EAVE), P(T(u, vm), RIDGE))
    box_uv(-U-e, U+e, vm-0.16, vm+0.16, RIDGE-0.04, RIDGE+0.12, "roof")
    # exposed rafter tails under front + rear eaves
    for i in range(15):
        u = -U + i*(2*U/14)
        box_uv(u-0.06, u+0.06, -e-0.15, 0.25, 3.32, 3.52, "trim")
        box_uv(u-0.06, u+0.06, D-0.25, D+e+0.15, 3.32, 3.52, "trim")
    # knee braces at gable eave corners
    for u in (-U-0.1, U+0.1):
        for v in (0.3, D-0.3):
            box_uv(u-0.09, u+0.09, v-0.09, v+0.09, 2.9, 3.55, "trim")
    # engaged enclosed porch: battered piers + columns + multi-light glazing
    pier_u = [-U+0.5, -4.6, -0.6, 3.4, U-0.5]
    for u in pier_u:  # battered pier: stacked shrinking boxes
        box_uv(u-0.42, u+0.42, -0.1, 0.55, 0, 0.75, "accent")
        box_uv(u-0.34, u+0.34, -0.05, 0.5, 0.75, 1.45, "accent")
        box_uv(u-0.20, u+0.20, 0.05, 0.42, 1.45, 3.5, "trim")   # wood column
    box_uv(-U, U, -0.05, 0.5, 3.42, 3.62, "trim")               # porch beam
    box_uv(-U, U, 0.0, 0.28, 0, 0.95, "wall")                   # porch skirt wall
    def at(u): return (u+U)/(2*U)
    for u0, u1 in [(-U+0.9, -5.0), (-4.2, -1.0), (-0.2, 3.0)]:  # glazed bays
        uc = (u0+u1)/2
        B.rect(porch_f[0], porch_f[1], at(uc), u1-u0, 1.05, 3.35, mullions=3)
    # door at SSE (right in photo p.1) + sidelights; French doors NNW end
    B.door(porch_f[0], porch_f[1], at(6.3), w=1.25, h0=0.15, h1=2.75, transom=True)
    for du in (-1.0, 1.0):
        B.rect(porch_f[0], porch_f[1], at(6.3+du), 0.45, 0.9, 2.75, mullions=0)
    B.door(porch_f[0], porch_f[1], at(-7.2), w=1.5, h0=0.15, h1=2.7, double=True, transom=True)
    B.steps(porch_f[0], porch_f[1], at(6.3), w=1.9, top=0.3, n=2)
    # central front-gabled dormer, three short windows
    box_uv(-2.6, 2.6, 0.55, 3.6, 4.35, 6.7, "wall")
    B.roof_quad("roof", (T(-3.0, 0.3), 6.7), (T(0, 0.3), 7.85), (T(0, 3.8), 7.85), (T(-3.0, 3.8), 6.7))
    B.roof_quad("roof", (T(0, 0.3), 7.85), (T(3.0, 0.3), 6.7), (T(3.0, 3.8), 6.7), (T(0, 3.8), 7.85))
    g.triangle("wall", P(T(-2.6, 0.55), 6.7), P(T(2.6, 0.55), 6.7), P(T(0, 0.55), 7.75))
    dorm = seg(-2.6, 0.55, 2.6, 0.55)
    for du in (-1.6, 0, 1.6):
        B.rect(dorm[0], dorm[1], (du+2.6)/5.2, 1.15, 4.85, 6.45, mullions=0)
    # rear shed dormer, two windows; rear wall two sets of three
    box_uv(-2.4, 2.4, D-3.2, D-0.5, 5.0, 6.7, "wall")
    B.roof_quad("roof", (T(-2.7, D-0.2), 6.55), (T(2.7, D-0.2), 6.55),
                (T(2.7, D-3.5), 7.25), (T(-2.7, D-3.5), 7.25))
    rdorm = seg(2.4, D-0.5, -2.4, D-0.5)
    for du in (-1.1, 1.1):
        B.rect(rdorm[0], rdorm[1], (2.4-du)/4.8, 0.9, 5.45, 6.5, mullions=0)
    for uc in (-3.6, 3.6):
        for du in (-1.15, 0, 1.15):
            B.rect(rear[0], rear[1], 1-at(uc+du), 0.95, 1.15, 2.95, mullions=0)
    # gable pairs (both ends)
    for s in (gable_nnw, gable_sse):
        for dv in (-0.75, 0.75):
            B.rect(s[0], s[1], 0.5+dv/D, 0.95, 5.3, 6.9, mullions=0)
    # NNW (text-east) end: exterior brick fireplace chimney + lattice + pop-out
    box_uv(-U-0.75, -U+0.15, 0.9, 2.1, 0, 8.55, "accent")          # chimney mass (brick tex)
    box_uv(-U-0.9, -U+0.3, 0.75, 2.25, 8.35, 8.7, "trim")        # cap
    for i in range(6):  # lattice trellis strips on chimney face
        v = 1.05 + i*0.18
        box_uv(-U-0.82, -U-0.72, v, v+0.07, 0.4, 3.4, "trim")
    for i in range(8):
        h = 0.6 + i*0.38
        box_uv(-U-0.82, -U-0.72, 1.0, 2.0, h, h+0.07, "trim")
    for v in (0.45, 2.55):  # fixed windows flanking chimney
        B.rect(gable_nnw[0], gable_nnw[1], 1-v/D, 0.7, 1.3, 2.8, mullions=0)
    # shed-roofed pop-out window, centre of chimney end: four 1-over-1s
    box_uv(-U-0.55, -U+0.05, 3.6, 6.6, 0.85, 3.05, "wall")
    B.roof_quad("roof", (T(-U-0.85, 3.35), 3.3), (T(-U-0.85, 6.85), 3.3),
                (T(-U+0.25, 6.85), 3.85), (T(-U+0.25, 3.35), 3.85))
    pop = seg(-U-0.55, 6.6, -U-0.55, 3.6)
    for i in range(4):
        B.rect(pop[0], pop[1], (i+0.5)/4, 0.62, 1.15, 2.85, mullions=0)
    # SSE (text-west) end: enclosed hip-roofed side porch + side entrance
    box_uv(U-0.05, U+1.15, 3.4, 6.8, 0, 2.95, "wall")
    B.hip(0, 0, 0, 0, 0, 0) if False else None
    # hip cap for side porch in uv
    c0, c1 = T(U+0.55, 4.3), T(U+0.55, 5.9)
    B.roof_quad("roof", (T(U+1.45, 3.1), 2.95), (T(U+1.45, 7.1), 2.95), (c1, 3.85), (c0, 3.85))
    B.roof_quad("roof", (T(U-0.3, 7.1), 2.95), (T(U-0.3, 3.1), 2.95), (c0, 3.85), (c1, 3.85))
    g.triangle("roof", P(T(U-0.3, 3.1), 2.95), P(T(U+1.45, 3.1), 2.95), P(c0, 3.85))
    g.triangle("roof", P(T(U+1.45, 7.1), 2.95), P(T(U-0.3, 7.1), 2.95), P(c1, 3.85))
    sp = seg(U+1.15, 3.4, U+1.15, 6.8)
    B.door(sp[0], sp[1], 0.5, w=1.05, h0=0.15, h1=2.55, transom=False)
    for t in (0.18, 0.82):
        B.rect(sp[0], sp[1], t, 0.8, 1.15, 2.6, mullions=0)
    B.rect(gable_sse[0], gable_sse[1], 1.6/D, 0.95, 1.2, 2.95, mullions=0)
    B.rect(gable_sse[0], gable_sse[1], 8.3/D, 0.95, 1.2, 2.95, mullions=0)
    # interior brick chimney near ridge, SSE of dormer (photo p.1 stack)
    c = T(-5.6, vm+0.6)
    g.box("accent", [c[0], 8.15, -c[1]], [0.85, 1.9, 0.85], yaw=YAW)
    g.box("trim", [c[0], 9.05, -c[1]], [1.05, 0.18, 1.05], yaw=YAW)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Furst, John, House", GERS, B,
        [0.78, 0.75, 0.68, 1], [0.32, 0.30, 0.29, 1], [0.35, 0.30, 0.26, 1],
        EAVE, 9.1,
        "Manual bespoke from nomination text + Photos pp.1,3. Side-gable Craftsman bungalow: "
        "engaged enclosed porch on battered piers, central front-gabled dormer (3 windows), rear "
        "shed dormer, exterior brick fireplace chimney with lattice, shed pop-out window bay, "
        "hip-roofed side porch, rafter tails/knee braces. Eave 4.3m/ridge 8.3m Overture-rooted. "
        "Footprint 10.1x18.9m rotated vs text cardinal labels (flagged). No generator, no photo textures.",
        texture="clapboard")
