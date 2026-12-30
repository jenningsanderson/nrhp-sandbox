#!/usr/bin/env python3
"""MANUAL bespoke: Preston House (86002784), 205 Ferry St, Thompson Falls, 1909.
Read S7 + Photo p.1. Evidence: one-story bungalow, dual gabled asbestos
roof (E-W main gable + N-S cross gable), single siding, diamond/scalloped
wood-tile imbrication in gable points with half window (clathri) nestled
in it, enclosed front porch (once open) with door+sidelights and
double-hung window with cames, south side: 2 screen windows off porch,
window bay of 3 double-hung (middle lead cames), 2 casements, half window
in gable; west rear hipped-roof addition, casement, entrance, basement
entry; north side 3 double-hung; interior brick stack north side of E-W
gable; stone/concrete foundation, house above street, retaining walls.
Photo p.1 (from SE): front (east) gable right with arched half window in
dark shingled gable, enclosed porch center with big screen windows, door
and steps with rail, south cross-gable left with bay window below,
clapboard walls, brick chimney at ridge.
Footprint 14.2x7.6m rotated rect fits house+porch; front = east short end
(Ferry St), long axis WNW-ESE per footprint. Heights: Overture eave
4.19/total 6.07 - eave taken 3.75 (raised foundation+1 story), ridge 6.07.
Local: u west->east (front +u), v south->north."""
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
 {'gersId':'9d9532b6-6b6f-4e00-be06-32d4bec0eb96','version':4,
  'outline':[[-115.3427248,47.5955801],[-115.3425433,47.5955442],[-115.3425143,47.5956108],[-115.3426958,47.5956467],[-115.3427248,47.5955801]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86002784", "9d9532b6-6b6f-4e00-be06-32d4bec0eb96"
EU = (0.96, -0.28); EV = (0.28, 0.96)
def T(u, v): return [u*EU[0] + v*EV[0], u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 3.75, 6.07
def build():
    pts, b = footprint(GERS)
    # main block u[-5.6,4.6], v[-3.4,3.4]; porch u[4.6,6.6] v[-2.2,1.6]; rear hip add u[-7.0,-5.6]
    B = Builder([T(-7,-3.4), T(6.6,-3.4), T(6.6,3.4), T(-7,3.4)]); g = B.g
    yaw = math.atan2(-EU[1], EU[0])
    def box_uv(u, v, w, d, h0, h1, mat="wall"):
        c = T(u, v); g.box(mat, [c[0], (h0+h1)/2, -c[1]], [w, h1-h0, d], yaw=yaw)
    faces = {"south": S(-5.6,-3.4,4.6,-3.4), "front": S(4.6,-3.4,4.6,3.4),
             "north": S(4.6,3.4,-5.6,3.4), "rear": S(-5.6,3.4,-5.6,-3.4)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.85, "trim", 0.06)  # stone/concrete foundation
    # main E-W gable roof (ridge along u)
    for sgn in (-1, 1):
        B.roof_quad("roof", (T(-5.95, sgn*3.75), EAVE), (T(4.95, sgn*3.75), EAVE),
                    (T(4.95, 0), RIDGE), (T(-5.95, 0), RIDGE))
    # front (east) gable triangle: dark imbricated shingles + arched half window
    f = faces["front"]
    B.poly(f[0], f[1], 0.5, 6.8, [(-.5,EAVE),(.5,EAVE),(0,RIDGE)], "accent", 0.0)
    for i in range(4):  # imbrication rows
        h = EAVE + 0.35 + i*0.42; w = 6.8*(RIDGE-h)/(RIDGE-EAVE)
        B.poly(f[0], f[1], 0.5, w, [(-.5,h),(.5,h),(.5,h+0.10),(-.5,h+0.10)], "trim", 0.045)
    B.arch(f[0], f[1], 0.5, 0.85, 4.55, 5.45)
    # rear gable triangle (plain siding)
    r = faces["rear"]
    B.poly(r[0], r[1], 0.5, 6.8, [(-.5,EAVE),(.5,EAVE),(0,RIDGE)], "wall", 0.0)
    # south cross gable (N-S ridge) over bay, u center -1.2
    cu, cw = -1.2, 2.1  # half width
    for sgn in (-1, 1):
        B.roof_quad("roof", (T(cu+sgn*(cw+0.3), -3.85), EAVE), (T(cu+sgn*(cw+0.3), 0.6), EAVE),
                    (T(cu, 0.6), RIDGE-0.25), (T(cu, -3.85), RIDGE-0.25))
    seg = S(cu-cw, -3.42, cu+cw, -3.42)
    B.poly(seg[0], seg[1], 0.5, 2*cw, [(-.5,EAVE),(.5,EAVE),(0,RIDGE-0.25)], "accent", 0.02)
    B.arch(seg[0], seg[1], 0.5, 0.7, 4.7, 5.45)
    # window bay below cross gable (south): projecting box, 3 double-hung
    box_uv(cu, -3.85, 3.4, 0.95, 0.85, 3.35, "wall")
    bay = S(cu-1.7, -4.33, cu+1.7, -4.33)
    for t in (0.2, 0.5, 0.8):
        B.rect(bay[0], bay[1], t, 0.85, 1.25, 3.05, mullions=1)
    box_uv(cu, -3.9, 3.7, 1.15, 3.35, 3.52, "roof")
    # enclosed front porch: box, flat/low roof, screen windows, door+sidelights, steps+rail
    box_uv(5.6, -0.3, 2.0, 3.8, 0.55, 3.15, "wall")
    box_uv(5.65, -0.3, 2.35, 4.15, 3.15, 3.38, "roof")
    pf = S(6.6, -2.2, 6.6, 1.6)   # porch front (east)
    B.door(pf[0], pf[1], 0.62, w=0.95, h0=0.62, h1=2.72, transom=True)
    for t in (0.38, 0.86):  # sidelights
        B.rect(pf[0], pf[1], t, 0.38, 0.85, 2.72, mullions=0)
    ps = S(4.6, -2.2, 6.6, -2.2)  # porch south screen windows (photo big panes)
    for t in (0.28, 0.72):
        B.rect(ps[0], ps[1], t, 0.85, 1.05, 2.95, mullions=0)
    pn = S(6.6, 1.6, 4.6, 1.6)
    B.rect(pn[0], pn[1], 0.5, 0.9, 1.05, 2.95, mullions=0)
    B.steps(pf[0], pf[1], 0.62, w=1.5, top=0.62, n=4)
    # step rails (accent posts+rail)
    for v in (-0.05, 1.05):
        for u, h in [(6.85, 1.15), (7.45, 0.75)]:
            c = T(u, v); g.cylinder("accent", [c[0], 0.1, -c[1]], 0.035, h, segments=6)
        box_uv(7.15, v, 0.95, 0.06, 1.02, 1.10, "accent")
    # south wall: casements west of bay, screen windows east (off porch)
    s = faces["south"]
    def ats(u): return (u+5.6)/10.2
    for u in (-4.6, -3.6):
        B.rect(s[0], s[1], ats(u), 0.8, 1.35, 2.85, mullions=1)
    B.rect(s[0], s[1], ats(2.2), 0.95, 1.25, 3.0, mullions=1)  # double-hung w/ cames
    B.rect(s[0], s[1], ats(3.7), 0.8, 1.35, 2.85, mullions=0)
    # front wall beside porch: double-hung north portion
    B.rect(f[0], f[1], 0.85, 0.95, 1.25, 3.0, mullions=1)
    # north wall: three double-hung
    n = faces["north"]
    for t in (0.25, 0.5, 0.75):
        B.rect(n[0], n[1], t, 0.9, 1.3, 2.95, mullions=1)
    # west rear hipped addition
    box_uv(-6.3, 0, 1.4, 6.4, 0, 3.1, "wall")
    # hip roof over addition
    a, bb, c, d = T(-7.25,-3.45), T(-5.35,-3.45), T(-5.35,3.45), T(-7.25,3.45)
    r0, r1 = T(-6.3,-1.6), T(-6.3,1.6)
    B.roof_quad("roof", (a,3.1), (bb,3.1), (r1,4.35), (r0,4.35))
    B.roof_quad("roof", (bb,3.1), (c,3.1), (r1,4.35), (r1,4.35))
    B.roof_quad("roof", (c,3.1), (d,3.1), (r0,4.35), (r1,4.35))
    g.triangle("roof", P(d,3.1), P(a,3.1), P(r0,4.35))
    seg = S(-7.0, 3.2, -7.0, -3.2)
    B.door(seg[0], seg[1], 0.35, w=0.9, h0=0.15, h1=2.35, transom=False)
    B.rect(seg[0], seg[1], 0.72, 0.8, 1.3, 2.6, mullions=1)
    # brick chimney, north side of E-W ridge near front (photo)
    box_uv(2.6, 0.75, 0.65, 0.65, 4.6, 6.55, "accent")
    box_uv(2.6, 0.75, 0.85, 0.85, 6.42, 6.6, "trim")
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Preston House", GERS, B,
      [0.88,0.86,0.80,1], [0.38,0.36,0.34,1], [0.30,0.24,0.20,1], EAVE, 6.6,
      "Manual bespoke from S7+Photo p.1 viewed. One-story bungalow, dual gables, imbricated shingle gable points with arched half windows, enclosed front porch with sidelights/screen windows/steps+rail, south 3-window bay under cross gable, west hipped rear addition, brick chimney. Ridge 6.07m Overture total, eave 3.75. No generator, no photo textures.",
      texture="clapboard")
