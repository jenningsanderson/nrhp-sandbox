#!/usr/bin/env python3
"""MANUAL bespoke: Bedard House (86002783), 207 Spruce St, Thompson Falls, 1912.
Read nomination text + Photos p.1 (caption p.2: looking west).
Evidence: 1.5-story rectangular Bungalow, narrow lap siding, concrete
foundation, shallow-gable porch spanning main (east) facade w/ wood railing,
brackets, exposed rafter ends, 3 square brick columns on cinder-block piers;
off-centre entrance flanked by 1/1 double-hung and large single-pane fixed
window; hip-roofed dormer above porch w/ exposed rafter ends, paired 2-light
casements w/ radiating cames + large fixed window; second hip dormer same
configuration above bay window (south side, photo left); west rear 2 paired
double-hung, half porch, basement entrance; north side 2 casements;
corbeled brick chimney centre of asphalt-shingled hip roof; 10ft ceilings.
Photo looking west: east porch facade, south side w/ bay + dormer, shrubs.
FOOTPRINT FLAG: ML rectangle 18.0x9.9m, front (east short edge) 9.9m fits
porch width, but 18m depth overstates house (likely merged shed/garage/
vegetation); sculpted house+porch 13.5m deep from east edge, west strip of
footprint left empty. Manifest eave 4.25/total 6.65 (ML height); eave 4.4,
hip ridge 7.6 by photo proportion (10ft ceilings + half story). Provisional
low-confidence join in manifest - flagged.
Local: u along front S->N, v inward W."""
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
 {'gersId':'e1f3d238-d657-49d5-8f26-b9232a35d748','version':4,
  'outline':[[-115.3464653,47.5966313],[-115.3466973,47.5966707],[-115.3467298,47.596584],[-115.3464977,47.5965445],[-115.3464653,47.5966313]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86002783", "e1f3d238-d657-49d5-8f26-b9232a35d748"
EU = (0.242, 0.970); EV = (-0.970, 0.242); ORIGIN = (8.7, -2.2)  # east edge centre
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 4.4, 7.6
YAW = math.atan2(-EU[1], EU[0])
def lbox(B, u, v, w, d, h0, h1, mat="wall"):
    c = T(u, v); B.g.box(mat, [c[0], (h0+h1)/2, -c[1]], [w, h1-h0, d], yaw=YAW)
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    U0, U1, V0, V1 = -4.8, 4.8, 2.3, 13.5   # main block behind porch
    faces = {"front": S(U0,V0,U1,V0), "north": S(U1,V0,U1,V1),
             "rear": S(U1,V1,U0,V1), "south": S(U0,V1,U0,V0)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.65, "trim", 0.06)   # concrete foundation
    # hip roof over main block (local rect via roof quads)
    ov = 0.45
    def rq(a, bb, c, d): B.roof_quad("roof", (T(*a), EAVE), (T(*bb), EAVE), (T(*c), RIDGE), (T(*d), RIDGE))
    rq((U0-ov,V0-ov),(U1+ov,V0-ov),(2.2,7.9),(-2.2,7.9))          # east slope
    rq((U1+ov,V1+ov),(U0-ov,V1+ov),(-2.2,7.9),(2.2,7.9))          # west slope
    g.triangle("roof", P(T(U1+ov,V0-ov),EAVE), P(T(U1+ov,V1+ov),EAVE), P(T(2.2,7.9),RIDGE))
    g.triangle("roof", P(T(U0-ov,V1+ov),EAVE), P(T(U0-ov,V0-ov),EAVE), P(T(-2.2,7.9),RIDGE))
    # exposed rafter tails on front eave
    for i in range(13):
        lbox(B, -4.6+i*0.77, V0-0.35, 0.13, 0.8, EAVE-0.22, EAVE-0.08, "trim")
    # full-width shallow-gable porch: brick columns on piers, railing, brackets
    for u in (-4.55, 0.0, 4.55):
        lbox(B, u, 0.35, 0.55, 0.55, 0, 0.95, "accent")        # cinder/brick pier
        lbox(B, u, 0.35, 0.42, 0.42, 0.95, 3.05, "accent")     # square brick column
        lbox(B, u, 0.35, 0.62, 0.62, 2.95, 3.18, "trim")       # capital/bracket
    for u0, u1 in ((-4.55, 0.0), (0.0, 4.55)):                  # porch railing + base
        seg = S(u0, 0.35, u1, 0.35)
        B.wall(seg[0], seg[1], 0.95, "trim", 0.25, 0)
        B.strip(seg[0], seg[1], 0.95, 1.08, "trim", 0.05)
    # porch gable roof (ridge E-W in local v), open gable front w/ siding triangle
    B.roof_quad("roof", (T(-5.25,0.0),3.18), (T(0,0.0),4.35), (T(0,2.6),4.55), (T(-5.25,2.6),3.55))
    B.roof_quad("roof", (T(0,0.0),4.35), (T(5.25,0.0),3.18), (T(5.25,2.6),3.55), (T(0,2.6),4.55))
    g.triangle("wall", P(T(-5.0,0.12),3.18), P(T(5.0,0.12),3.18), P(T(0,0.12),4.32))
    for i in range(11):  # porch rafter tails
        u = -4.8 + i * 0.96
        lbox(B, u, 0.05, 0.12, 0.55, 3.02-abs(u)*0.02, 3.14-abs(u)*0.02, "trim")
    # front wall behind porch: off-centre door, 1/1 window, large fixed window
    f = faces["front"]; at = lambda u: (u-U0)/(U1-U0)
    B.door(f[0], f[1], at(2.15), w=1.05, h0=0.65, h1=2.85, transom=False)
    B.rect(f[0], f[1], at(-2.7), 1.9, 1.05, 2.95, mullions=1)   # large fixed
    B.rect(f[0], f[1], at(3.75), 0.95, 1.05, 2.95, mullions=0)   # 1/1 double-hung
    B.steps(S(1.4,0.0,2.9,0.0)[0], S(1.4,0.0,2.9,0.0)[1], 0.5, w=1.6, top=0.65, n=3)
    # dormers: hip-roofed, paired casements + fixed window; front + south
    def dormer(face_seg, t, label):
        # dormer body as box proud of roof slope is approximated by face panel
        B.rect(face_seg[0], face_seg[1], t, 3.1, 4.55, 6.15, mat="wall", trim=False, mullions=0)
        n, L = B.outward(face_seg[0], face_seg[1])
        for dt, w in ((-0.85, 1.05), (0.75, 1.35)):
            B.rect(face_seg[0], face_seg[1], t + dt/L, w, 4.85, 5.95, mullions=1)
    # front dormer face plane at v=1.55 (above porch roof), south at u=-5.05
    dormer(S(-2.2,1.55,2.2,1.55), 0.5, "front")
    # dormer hip caps
    for (cu, cv, along_u) in ((0, 1.55, True),):
        B.roof_quad("roof", (T(cu-1.85,cv-0.25),6.15), (T(cu+1.85,cv-0.25),6.15),
                    (T(cu+0.9,cv+1.7),7.05), (T(cu-0.9,cv+1.7),7.05))
        g.triangle("roof", P(T(cu+1.85,cv-0.25),6.15), P(T(cu+1.85,cv+1.7),6.35), P(T(cu+0.9,cv+1.7),7.05))
        g.triangle("roof", P(T(cu-1.85,cv+1.7),6.35), P(T(cu-1.85,cv-0.25),6.15), P(T(cu-0.9,cv+1.7),7.05))
        for sgn in (-1, 1):  # dormer cheeks
            seg = S(cu+sgn*1.6, cv, cu+sgn*1.6, cv+1.9)
            B.wall(seg[0], seg[1], 6.15, "wall", 4.55, 0)
    # south bay window + dormer above it
    lbox(B, -5.05, 6.2, 0.75, 2.6, 0.65, 3.25, "wall")          # bay projection
    lbox(B, -5.15, 6.2, 0.95, 2.9, 3.25, 3.5, "roof")           # bay cap
    sf = S(-5.45, 7.5, -5.45, 4.9)
    B.rect(sf[0], sf[1], 0.5, 1.7, 1.15, 2.95, mullions=1)
    dormer(S(-5.0,8.4,-5.0,4.0), 0.5, "south")
    B.roof_quad("roof", (T(-5.25,4.35),6.15), (T(-5.25,8.05),6.15),
                (T(-3.55,7.15),7.05), (T(-3.55,5.25),7.05))
    # south side windows, north casements, rear paired windows + half porch
    sseg = faces["south"]
    for t in (0.18, 0.82):
        B.rect(sseg[0], sseg[1], t, 1.05, 1.15, 2.95, mullions=0)
    nseg = faces["north"]
    for t in (0.35, 0.65):
        B.rect(nseg[0], nseg[1], t, 1.15, 1.35, 2.95, mullions=1)
    r = faces["rear"]
    for t in (0.28, 0.42, 0.72):
        B.rect(r[0], r[1], t, 1.0, 1.15, 2.95, mullions=0)
    B.door(r[0], r[1], 0.58, w=1.0, h0=0.65, h1=2.8, transom=False)
    lbox(B, 1.2, V1+0.8, 3.4, 1.7, 2.95, 3.2, "roof")           # rear half-porch roof
    for u in (-0.3, 2.7):
        lbox(B, u, V1+1.45, 0.18, 0.18, 0.4, 2.95, "trim")
    # corbeled brick chimney centre of hip roof
    c = T(0.4, 7.9)
    g.box("accent", [c[0], 7.9, -c[1]], [0.75, 2.2, 0.75], yaw=YAW)
    g.box("accent", [c[0], 8.95, -c[1]], [0.95, 0.3, 0.95], yaw=YAW)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Bedard House", GERS, B,
        [0.88,0.84,0.76,1], [0.40,0.38,0.36,1], [0.36,0.27,0.22,1], EAVE, RIDGE,
        "Manual bespoke from nomination text + Photos p.1 viewed (looking west). 1.5-story lap-sided Bungalow, full-width shallow-gable porch on brick columns/piers, hip roof, front + south hip dormers, south bay window, corbeled brick chimney. ML footprint depth 18m overstates house - sculpted 13.5m deep from east edge, flagged; eave 4.4m/ridge 7.6m by photo proportion. No generator, no photo textures.",
        texture="clapboard")
