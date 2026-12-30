#!/usr/bin/env python3
"""MANUAL bespoke: Landram, John A., House (91000749), Stevensville, by 1899.
Read Section 7 + Photos p.1 (east+south elevations, caption p.2).
Evidence: rectangular 1.5-story gambrel Dutch Colonial Revival, wood-shingle
siding, water table, cornerboards with entablatures, full-width east front
porch on four square posts with stick balustrade, brick chimney centered in
main gambrel, second chimney in one-story gambrel rear (west) addition,
1/1 double-hung windows singly/in pairs with slip sills + molded entablatures,
square bay on south elevation, small shed additions + screened rear porch,
boxed cornice, return gambrel ends, wide frieze, concrete foundation.
Photo p.1: gambrel end to east with single upper window, door north part of
east wall under porch, paired windows south of door, hip-roofed porch,
lattice/stick railing, chimney near ridge east-of-center, south bay behind
shrub at west part of south wall, lower rear addition to west.
Footprint (OSM, u=east-ish -9deg, v=north): u -7.53..7.07, v -4.27..3.57;
interpreted main u-2.8..5.2, porch u5.2..7.07, rear addition u-7.53..-2.8
(narrower south wall v-2.5). Heights: Overture ML 4.74m / manifest total
8.17m rejected as too tall vs photo door proportion; eave (gambrel break)
3.35m, ridge 6.7m estimated from photo, flagged.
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
 {'gersId':'c78de2ca-9b1e-4576-a3c3-254a046015b4','version':2,
  'outline':[[-114.0905583,46.5116207],[-114.0907463,46.5116414],[-114.0907589,46.5115872],[-114.0906983,46.5115806],[-114.090702,46.5115648],[-114.09062,46.5115558],[-114.0906182,46.5115635],[-114.0905728,46.5115585],[-114.0905583,46.5116207]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "91000749", "c78de2ca-9b1e-4576-a3c3-254a046015b4"
A = math.radians(-9.0); EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
YAW = math.atan2(-EU[1], EU[0])
EAVE, RIDGE = 3.35, 6.7

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def W(a, bb, h, mat="wall", h0=0.0, off=0.0): B.wall(T(*a), T(*bb), h, mat, h0, off)
    def R(a, bb, t, w, h0, h1, mat="accent", trim=True, mull=0):
        B.rect(T(*a), T(*bb), t, w, h0, h1, mat=mat, trim=trim, mullions=mull)
    def Q(p4, mat="roof"):  # [(u,v,h)x4]
        g.quad(mat, *[P(T(u, v), h) for u, v, h in p4], u=3, v=2)
    def TRI(p3, mat="wall"): g.triangle(mat, *[P(T(u, v), h) for u, v, h in p3])
    def BOX(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=YAW)
    # ---- main block u-2.8..5.2, v-4.27..3.57
    faces = {"E": ((5.2,-4.27),(5.2,3.57)), "S": ((5.2,-4.27),(-2.8,-4.27)),
             "N": ((-2.8,3.57),(5.2,3.57)), "W": ((-2.8,3.57),(-2.8,-4.27))}
    for a, bb in faces.values():
        W(a, bb, EAVE); W(a, bb, 0.5, "trim", 0, 0.06)          # concrete foundation
        W(a, bb, 0.85, "trim", 0.5, 0.09)                        # water table
        W(a, bb, EAVE, "trim", EAVE-0.42, 0.10)                  # wide frieze / boxed cornice
    # cornerboards with entablature caps
    for (cu, cv) in [(5.2,-4.27),(5.2,3.57),(-2.8,-4.27),(-2.8,3.57)]:
        BOX("trim", cu-0.11, cu+0.11, cv-0.11, cv+0.11, 0.5, EAVE-0.42)
        BOX("trim", cu-0.17, cu+0.17, cv-0.17, cv+0.17, EAVE-0.62, EAVE-0.42)
    # gambrel roof: break v-3.35/2.65 h5.3, ridge v-0.35
    for sgn, ve, vb in [(-1,-4.55,-3.35),(1,3.85,2.65)]:
        Q([(-3.05,ve,EAVE),(5.48,ve,EAVE),(5.48,vb,5.3),(-3.05,vb,5.3)])
        Q([(-3.05,vb,5.3),(5.48,vb,5.3),(5.48,-0.35,RIDGE),(-3.05,-0.35,RIDGE)])
    # gambrel end walls (return ends) east + west
    prof = [(-4.27,EAVE),(3.57,EAVE),(2.65,5.3),(-0.35,RIDGE),(-3.35,5.3)]
    for u in (5.2,-2.8):
        for i in range(1, len(prof)-1):
            TRI([(u,prof[0][0],prof[0][1]),(u,prof[i][0],prof[i][1]),(u,prof[i+1][0],prof[i+1][1])])
        # return cornice strips along profile edges (thin boxes approx via quads offset in u)
        s = 0.14 if u > 0 else -0.14
        for i in range(len(prof)):
            v0,h0 = prof[i]; v1,h1 = prof[(i+1)%len(prof)]
            if h0 == EAVE and h1 == EAVE: continue
            Q([(u,v0,h0),(u,v1,h1),(u+s,v1,h1-0.12),(u+s,v0,h0-0.12)], "trim")
    # east upper window (photo, centered in gambrel) + east wall door/windows under porch
    E = faces["E"]
    R(E[0], E[1], 0.50, 0.85, 4.15, 5.65)
    B.door(T(*E[0]), T(*E[1]), 0.34, w=1.0, h0=0.5, h1=2.6, transom=False)   # door south part (photo left)
    R(E[0], E[1], 0.62, 0.9, 1.05, 2.65); R(E[0], E[1], 0.78, 0.9, 1.05, 2.65)  # paired north
    # south elevation: paired windows east, square bay west-of-center
    S = faces["S"]  # t: u 5.2 -> -2.8
    def ts(u): return (5.2-u)/8.0
    R(S[0], S[1], ts(3.9), 0.9, 1.05, 2.65); R(S[0], S[1], ts(2.7), 0.9, 1.05, 2.65)
    # square bay protruding south u-1.9..-0.1, to v-4.85, hip cap
    BOX("wall", -1.9, -0.1, -4.85, -4.2, 0.5, 2.95)
    BOX("trim", -1.95, -0.05, -4.9, -4.2, 0, 0.5)
    Q([(-2.05,-5.0,2.95),(0.05,-5.0,2.95),(-0.35,-4.25,3.5),(-1.65,-4.25,3.5)])
    TRI([(-2.05,-5.0,2.95),(-2.05,-4.25,2.95),(-1.65,-4.25,3.5)])
    TRI([(0.05,-4.25,2.95),(0.05,-5.0,2.95),(-0.35,-4.25,3.5)])
    R((-0.1,-4.85),(-1.9,-4.85), 0.5, 1.1, 1.05, 2.6)
    R((-1.9,-4.85),(-1.9,-4.27), 0.5, 0.55, 1.05, 2.6)
    R((-0.1,-4.27),(-0.1,-4.85), 0.5, 0.55, 1.05, 2.6)
    # north elevation windows (inferred rhythm, unseen in photo)
    N = faces["N"]
    for u in (-1.2, 1.2, 3.8): R(N[0], N[1], (u+2.8)/8.0, 0.9, 1.05, 2.65)
    # main brick chimney centered in gambrel (roof mat = dark brick tone)
    BOX("roof", 2.45, 3.15, -0.72, -0.0, 5.6, 7.55); BOX("trim", 2.38, 3.22, -0.79, 0.07, 7.42, 7.58)
    # ---- east porch u5.2..7.07, v-3.4..3.56, four square posts, stick balustrade
    BOX("trim", 5.2, 7.07, -3.4, 3.56, 0.18, 0.5)                # deck
    BOX("wall", 5.2, 7.07, -3.4, 3.56, 0, 0.18)                  # skirt
    for v in (-3.18, -1.05, 1.05, 3.34):
        c = T(6.82, v); B.column(c[0], c[1], 0.5, 2.78, r=0.10, square=True)
        BOX("trim", 6.66, 6.98, v-0.16, v+0.16, 2.58, 2.78)
    # porch hip roof
    Q([(5.05,3.8,3.32),(5.05,-3.65,3.32),(6.35,-2.45,3.58),(6.35,2.6,3.58)])  # back slope
    Q([(7.28,-3.65,2.82),(7.28,3.8,2.82),(6.35,2.6,3.58),(6.35,-2.45,3.58)])
    TRI([(5.05,-3.65,3.32),(7.28,-3.65,2.82),(6.35,-2.45,3.58)], "roof")
    TRI([(7.28,3.8,2.82),(5.05,3.8,3.32),(6.35,2.6,3.58)], "roof")
    BOX("trim", 7.18, 7.3, -3.65, 3.8, 2.62, 2.84)               # fascia
    # stick balustrade: front (gap at door v1.2..2.4) + sides
    def rail(u0, u1, v0, v1):
        BOX("trim", min(u0,u1), max(u0,u1) if u0!=u1 else u0+0.07,
            min(v0,v1), max(v0,v1) if v0!=v1 else v0+0.07, 1.28, 1.38)
        n = max(2, int(math.hypot(u1-u0, v1-v0)/0.22))
        for i in range(n+1):
            u = u0+(u1-u0)*i/n; v = v0+(v1-v0)*i/n
            BOX("trim", u-0.025, u+0.025, v-0.025, v+0.025, 0.5, 1.3)
    rail(6.82, 6.82, -3.18, -2.35); rail(6.82, 6.82, -0.95, 3.34)
    rail(5.25, 6.82, -3.18, -3.18); rail(5.25, 6.82, 3.34, 3.34)
    B.steps(T(5.2,-4.27), T(5.2,3.57), 0.34, w=1.5, top=0.5, n=3)
    # ---- rear west addition u-7.53..-2.8, v-2.5..3.57, 1-story gambrel
    af = [((-2.8,-2.5),(-7.53,-2.5)), ((-7.53,-2.5),(-7.53,3.57)), ((-7.53,3.57),(-2.8,3.57))]
    for a, bb in af:
        W(a, bb, 2.7); W(a, bb, 0.45, "trim", 0, 0.06); W(a, bb, 2.7, "trim", 2.38, 0.09)
    for ve, vb in [(-2.72,-1.75),(3.79,2.82)]:
        Q([(-7.75,ve,2.7),(-2.62,ve,2.7),(-2.62,vb,4.05),(-7.75,vb,4.05)])
        Q([(-7.75,vb,4.05),(-2.62,vb,4.05),(-2.62,0.53,4.95),(-7.75,0.53,4.95)])
    prof2 = [(-2.5,2.7),(3.57,2.7),(2.82,4.05),(0.53,4.95),(-1.75,4.05)]
    for i in range(1, len(prof2)-1):
        TRI([(-7.53,prof2[0][0],prof2[0][1]),(-7.53,prof2[i][0],prof2[i][1]),(-7.53,prof2[i+1][0],prof2[i+1][1])])
    R((-7.53,-2.5),(-7.53,3.57), 0.5, 0.8, 3.1, 4.25)           # west gambrel window
    R((-2.8,-2.5),(-7.53,-2.5), 0.35, 0.85, 0.95, 2.35)         # south screened porch window band
    R((-2.8,-2.5),(-7.53,-2.5), 0.72, 0.85, 0.95, 2.35)
    B.door(T(-7.53,-2.5), T(-7.53,3.57), 0.22, w=0.95, h0=0.45, h1=2.45, transom=False)
    BOX("roof", -5.55, -4.9, 0.18, 0.88, 4.2, 5.75); BOX("trim", -5.62, -4.83, 0.11, 0.95, 5.62, 5.78)
    # small shed-roofed addition south of rear block
    BOX("wall", -7.2, -5.4, -3.55, -2.5, 0, 2.15)
    Q([(-7.35,-3.7,2.15),(-5.25,-3.7,2.15),(-5.25,-2.42,2.75),(-7.35,-2.42,2.75)])
    R((-5.4,-3.55),(-7.2,-3.55), 0.5, 0.8, 0.9, 2.0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Landram, John A., House", GERS, B,
        [0.74,0.67,0.58,1],[0.38,0.34,0.30,1],[0.20,0.24,0.27,1], EAVE, RIDGE,
        "Manual bespoke from S7+Photos p.1 viewed (east+south). 1.5-story gambrel Dutch Colonial, wood-shingle siding, full-width east porch on 4 square posts w/ stick balustrade, south square bay, rear 1-story gambrel addition + shed addition, 2 brick chimneys, cornerboards/frieze. Eave 3.35m ridge 6.7m by photo proportion; Overture ML 4.74m/manifest 8.17m rejected as too tall (flagged). No generator, no photo textures.",
        texture="clapboard")
