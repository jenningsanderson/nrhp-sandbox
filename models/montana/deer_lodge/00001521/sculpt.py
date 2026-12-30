#!/usr/bin/env python3
"""MANUAL bespoke: Collins, James V., House (00001521), Anaconda, 1896,
Queen Anne Free Classic. Read S7 + Photos p.1 (view NW: south front)
& p.3 (view SE: west/rear), captions pp.2,4. Cache-first, no fetch.
Local u=east(-12deg), v=north. ML footprint rectangle 11.2x15.4m
(low/provisional) vs modified-L plan: L/bays/tower/porch restored
inside/over it, porch+tower project S/W beyond ML edge (flagged).
1.5-story, hipped asphalt roof, stone/concrete-parge foundation,
clapboard+imbricated shingles, dentils/brackets/patterned panels;
S gabled wing W + 1-story circular tower SW conical roof cast-iron
ball/finial 4 windows; flat porch paired Tuscan+fluted Doric columns
brick base; leaded window; engaged bay E w/ circular window sun-ray;
flat dormer S 16/1; E flat+gabled dormers; W eyebrow dormer, stucco
chimney, cross gable pair 9/1, circular bay 3 windows, picture win;
rear gable pair 9/1, 28-light fixed, enclosed hipped porch.
Heights photo-ratio; ML 3.85 superseded. Palette from B/W photos."""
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
 {'gersId':'6b9629e1-572a-47b7-965a-40a07727aa05','version':4,
  'outline':[[-112.958691,46.129353],[-112.958649,46.129489],[-112.958791,46.129511],[-112.958833,46.129374],[-112.958691,46.129353]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "00001521", "6b9629e1-572a-47b7-965a-40a07727aa05"
ANG = math.radians(-12)
def T(u, v): return [u*math.cos(ANG)-v*math.sin(ANG), u*math.sin(ANG)+v*math.cos(ANG)]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def centre(u, v): B.c = tuple(T(u, v))
    def walls(u0, u1, v0, v1, h, mat="wall", h0=0.0):
        centre((u0+u1)/2, (v0+v1)/2)
        for a, bb in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(a, bb, h, mat, h0, 0)
    def hip(u0, u1, v0, v1, eave, top, inset, mat="roof", over=0.5):
        # ridge along v if longer, else u; inset = hip run at ends
        if (v1-v0) >= (u1-u0):
            um = (u0+u1)/2
            B.roof_quad(mat, (T(u1+over, v0-over), eave), (T(u1+over, v1+over), eave),
                        (T(um, v1-inset), top), (T(um, v0+inset), top))
            B.roof_quad(mat, (T(u0-over, v1+over), eave), (T(u0-over, v0-over), eave),
                        (T(um, v0+inset), top), (T(um, v1-inset), top))
            g.triangle(mat, P(T(u0-over, v1+over), eave), P(T(u1+over, v1+over), eave), P(T(um, v1-inset), top))
            g.triangle(mat, P(T(u1+over, v0-over), eave), P(T(u0-over, v0-over), eave), P(T(um, v0+inset), top))
        else:
            vm = (v0+v1)/2
            B.roof_quad(mat, (T(u0-over, v0-over), eave), (T(u1+over, v0-over), eave),
                        (T(u1-inset, vm), top), (T(u0+inset, vm), top))
            B.roof_quad(mat, (T(u1+over, v1+over), eave), (T(u0-over, v1+over), eave),
                        (T(u0+inset, vm), top), (T(u1-inset, vm), top))
            g.triangle(mat, P(T(u1+over, v0-over), eave), P(T(u1+over, v1+over), eave), P(T(u1-inset, vm), top))
            g.triangle(mat, P(T(u0-over, v1+over), eave), P(T(u0-over, v0-over), eave), P(T(u0+inset, vm), top))
    def gable_v(u0, u1, v0, v1, eave, ridge, tri="trim", over=0.45):
        um = (u0+u1)/2
        B.roof_quad("roof", (T(u1+over, v0-over), eave), (T(u1+over, v1+over), eave),
                    (T(um, v1+over), ridge), (T(um, v0-over), ridge))
        B.roof_quad("roof", (T(u0-over, v1+over), eave), (T(u0-over, v0-over), eave),
                    (T(um, v0-over), ridge), (T(um, v1+over), ridge))
        for v in (v0, v1):
            g.triangle(tri, P(T(u0, v), eave), P(T(u1, v), eave), P(T(um, v), ridge))
    def gable_u(u0, u1, v0, v1, eave, ridge, tri="trim", over=0.45):
        vm = (v0+v1)/2
        B.roof_quad("roof", (T(u0-over, v0-over), eave), (T(u1+over, v0-over), eave),
                    (T(u1+over, vm), ridge), (T(u0-over, vm), ridge))
        B.roof_quad("roof", (T(u1+over, v1+over), eave), (T(u0-over, v1+over), eave),
                    (T(u0-over, vm), ridge), (T(u1+over, vm), ridge))
        for u in (u0, u1):
            g.triangle(tri, P(T(u, v0), eave), P(T(u, v1), eave), P(T(u, vm), ridge))
    def dentils(seg, h, n=14):
        for i in range(n):
            B.poly(seg[0], seg[1], (i+0.5)/n, 0.13, [(-.5, h), (.5, h), (.5, h+0.16), (-.5, h+0.16)], "trim", 0.10)

    EAVE, RIDGE = 4.65, 8.25
    # main block (hipped) + foundation + eave/dentil band
    walls(-5.35, 5.35, -6.7, 7.35, EAVE, "wall")
    centre(0, 0.3)
    for a, bb in [S(-5.35, -6.7, 5.35, -6.7), S(5.35, -6.7, 5.35, 7.35),
                  S(5.35, 7.35, -5.35, 7.35), S(-5.35, 7.35, -5.35, -6.7)]:
        B.strip(a, bb, 0, 0.65, "roof", 0.07)
        B.strip(a, bb, EAVE-0.32, EAVE, "trim", 0.12)
    hip(-5.35, 5.35, -6.7, 7.35, EAVE, RIDGE, 3.4)
    # shingle band upper walls S/E/W (imbricated, trim material approx)
    centre(0, 0.3)
    for a, bb in [S(-5.35, -6.7, 5.35, -6.7), S(5.35, -6.7, 5.35, 7.35), S(-5.35, 7.35, -5.35, -6.7)]:
        B.strip(a, bb, 3.82, 4.32, "trim", 0.045)

    # SW gabled wing (south closed gable, 12/1 window, bracket/ledge)
    walls(-5.35, -1.7, -7.65, -2.2, EAVE, "wall")
    gable_v(-5.35, -1.7, -7.65, -2.2, EAVE, 7.45, tri="trim")
    centre(-3.5, -5)
    a, bb = S(-5.35, -7.65, -1.7, -7.65)
    B.rect(a, bb, 0.62, 1.05, 1.15, 3.35, mullions=2)       # 15-light-ish S wing win (text S wall)
    B.rect(a, bb, 0.5, 0.95, 5.15, 6.55, mullions=2)        # decorative 12/1 in gable
    dentils((a, bb), EAVE-0.05, 12)
    B.poly(a, bb, 0.5, 0.18, [(-.5, 6.75), (.5, 6.75), (.5, 7.25), (-.5, 7.25)], "accent", 0.10)  # bracket
    a, bb = S(-5.35, -2.2, -5.35, -7.65)                    # west wing wall
    B.rect(a, bb, 0.45, 1.0, 1.2, 3.3, mullions=1)

    # circular SW tower, conical roof, ball+finial, 4 windows
    tu, tv, tr = -4.95, -7.15, 1.62
    p = T(tu, tv)
    g.cylinder("wall", [p[0], 0, -p[1]], tr, 3.65, segments=18)
    g.cylinder("roof", [p[0], 0, -p[1]], tr+0.06, 0.65, segments=18)  # foundation ring
    g.cylinder("trim", [p[0], 3.45, -p[1]], tr+0.14, 0.22, segments=18)  # eave ring (cap hidden by cone)
    g.cone("roof", [p[0], 3.6, -p[1]], tr+0.42, 2.85, segments=18)
    g.sphere("accent", [p[0], 6.62, -p[1]], 0.17, segments=10, rings=6)
    g.cylinder("accent", [p[0], 6.72, -p[1]], 0.035, 0.75, segments=6)
    centre(tu, tv)
    for angd in (-90, -135, 180, -45):  # S, SW, W, SE tangent windows
        a_ = math.radians(angd)
        cu, cv = tu+tr*math.cos(a_), tv+tr*math.sin(a_)
        du, dv = -math.sin(a_), math.cos(a_)
        seg = S(cu-du*0.55, cv-dv*0.55, cu+du*0.55, cv+dv*0.55)
        B.rect(seg[0], seg[1], 0.5, 0.82, 1.25, 3.15, mullions=1)

    # front porch centre S: flat roof, brick base, paired columns, steps
    centre(0, -7.5)
    p = T(0, -7.55); g.box("wall", [p[0], 0.38, -p[1]], [3.6, 0.76, 1.9], yaw=-ANG)  # brick base
    p = T(0, -7.6); g.box("roof", [p[0], 3.72, -p[1]], [3.95, 0.2, 2.25], yaw=-ANG)  # flat roof
    a, bb = S(-1.95, -8.7, 1.95, -8.7); dentils((a, bb), 3.42, 14)
    B.strip(a, bb, 3.28, 3.62, "trim", 0.06)
    for cu in (-1.62, 1.62):
        for du, sq in [(-0.24, False), (0.24, True)]:  # Tuscan round + fluted square
            q = T(cu+du, -8.35); B.column(q[0], q[1], 0.76, 3.62, r=0.13, mat="trim", square=sq)
        q = T(cu, -8.35); g.box("trim", [q[0], 0.95, -q[1]], [0.85, 0.4, 0.55], yaw=-ANG)  # pedestal
    centre(0, -3); a, bb = S(-1.7, -6.7, 1.7, -6.7)
    B.door(a, bb, 0.42, w=1.0, h0=0.76, h1=2.95, transom=True)
    B.rect(a, bb, 0.82, 1.15, 1.25, 3.05, mullions=3)  # leaded glass E of door
    a, bb = S(-1.7, -8.55, 1.7, -8.55); B.steps(a, bb, 0.42, w=1.7, top=0.76, n=3)

    # engaged bay E end S facade: circular window, sun-ray panels, flanks
    walls(3.15, 5.35, -7.45, -6.55, 3.55, "wall")
    p = T(4.25, -7.0); g.box("roof", [p[0], 3.62, -p[1]], [2.45, 0.16, 1.15], yaw=-ANG)
    centre(4.25, -7.0); a, bb = S(3.15, -7.45, 5.35, -7.45)
    B.disc(a, bb, 0.5, 1.05, 2.45, "accent", 0.10, ring=True)
    for dt, hh in [(-0.32, 2.45), (0.32, 2.45), (-0.2, 3.15), (0.2, 3.15), (0, 3.3)]:
        B.poly(a, bb, 0.5+dt, 0.42, [(-.5, hh-0.07), (.5, hh-0.07), (.5, hh+0.07), (-.5, hh+0.07)], "trim", 0.09)
    B.rect(a, bb, 0.5, 1.3, 0.95, 1.75, mullions=2)
    for seg in [S(5.35, -7.45, 5.35, -6.55), S(3.15, -6.55, 3.15, -7.45)]:
        B.rect(seg[0], seg[1], 0.5, 0.68, 1.25, 3.05, mullions=1)

    # flat-roof dormer S centre (16/1) on hip slope
    walls(-0.75, 1.15, -6.15, -4.9, 6.55, "trim", h0=4.55)
    p = T(0.2, -5.5); g.box("roof", [p[0], 6.62, -p[1]], [2.25, 0.16, 1.55], yaw=-ANG)
    centre(0.2, -5.5); a, bb = S(-0.75, -6.15, 1.15, -6.15)
    B.rect(a, bb, 0.5, 1.25, 5.0, 6.35, mullions=3)
    # east dormers: flat S (2/2 + triangular S), gabled N (awning)
    walls(4.55, 5.75, -4.6, -2.7, 6.35, "trim", h0=4.55)
    p = T(5.15, -3.65); g.box("roof", [p[0], 6.42, -p[1]], [1.5, 0.16, 2.2], yaw=-ANG)
    centre(5.15, -3.65); a, bb = S(5.75, -4.6, 5.75, -2.7)
    B.rect(a, bb, 0.5, 1.05, 4.95, 6.1, mullions=1)
    a, bb = S(4.55, -4.6, 5.75, -4.6)
    B.poly(a, bb, 0.5, 1.0, [(-.5, 5.0), (.5, 5.0), (0, 6.15)], "accent", 0.09)  # triangular fixed
    walls(4.7, 5.7, 2.6, 4.3, 6.15, "trim", h0=4.55)
    gable_u(4.7, 5.7, 2.6, 4.3, 6.15, 6.95, tri="trim", over=0.25)
    centre(5.2, 3.45); a, bb = S(5.7, 2.6, 5.7, 4.3)
    B.rect(a, bb, 0.5, 0.9, 5.0, 6.0, mullions=0)
    # east elevation 2 windows
    centre(0, 0.3); a, bb = S(5.35, -6.7, 5.35, 7.35)
    for t in (0.42, 0.72): B.rect(a, bb, t, 1.0, 1.25, 3.3, mullions=1)

    # west: eyebrow dormer, chimney, cross gable + circular bay, picture
    walls(-5.75, -4.75, -3.4, -0.9, 5.55, "trim", h0=4.5)  # eyebrow (low wide)
    p = T(-5.25, -2.15); g.box("roof", [p[0], 5.62, -p[1]], [1.35, 0.15, 2.85], yaw=-ANG)
    centre(-5.25, -2.15); a, bb = S(-5.75, -0.9, -5.75, -3.4)
    B.rect(a, bb, 0.5, 1.7, 4.8, 5.4, mullions=3)  # 8-light fixed
    p = T(-5.55, 0.7)  # exterior stuccoed brick chimney, capped
    g.box("wall", [p[0], 4.1, -p[1]], [0.58, 8.2, 0.8], yaw=-ANG)
    g.box("roof", [p[0], 8.28, -p[1]], [0.92, 0.18, 1.15], yaw=-ANG)
    # cross gable N end west
    walls(-5.35, -1.9, 2.4, 7.35, EAVE, "wall")
    gable_u(-5.35, -1.9, 2.4, 7.35, EAVE, 7.3, tri="trim")
    centre(-3.6, 4.9); a, bb = S(-5.35, 7.35, -5.35, 2.4)
    for t in (0.38, 0.62): B.rect(a, bb, t, 0.85, 5.05, 6.35, mullions=2)  # pair 9/1 in gable
    B.poly(a, bb, 0.5, 0.18, [(-.5, 6.55), (.5, 6.55), (.5, 7.0), (-.5, 7.0)], "accent", 0.10)
    # circular bay below cross gable (3 windows), hip cap
    bu, bv, br = -5.35, 4.85, 1.45
    p = T(bu, bv)
    g.cylinder("wall", [p[0], 0, -p[1]], br, 3.5, segments=16)
    g.cone("roof", [p[0], 3.5, -p[1]], br+0.35, 0.85, segments=16)
    centre(bu, bv)
    for angd in (180, 140, 220):
        a_ = math.radians(angd)
        cu, cv = bu+br*math.cos(a_), bv+br*math.sin(a_)
        du, dv = -math.sin(a_), math.cos(a_)
        seg = S(cu-du*0.5, cv-dv*0.5, cu+du*0.5, cv+dv*0.5)
        B.rect(seg[0], seg[1], 0.5, 0.8, 1.25, 3.1, mullions=1)
    centre(0, 0.3); a, bb = S(-5.35, 7.35, -5.35, -6.7)
    B.rect(a, bb, 0.045, 1.5, 1.35, 3.15, mullions=0)  # picture window extreme N

    # rear (north): gable pair, 28-light E, enclosed hipped porch W
    centre(0, 3); a, bb = S(5.35, 7.35, -5.35, 7.35)
    for t in (0.42, 0.58): B.rect(a, bb, t, 0.9, 5.0, 6.3, mullions=2)
    B.rect(a, bb, 0.16, 1.7, 1.3, 3.25, mullions=3)   # 28-light fixed E end
    B.rect(a, bb, 0.5, 1.0, 1.3, 3.25, mullions=1)
    walls(-5.35, -2.3, 7.35, 8.75, 3.35, "trim")       # enclosed porch (projects N, flagged)
    hip(-5.35, -2.3, 7.35, 8.75, 3.35, 4.25, 0.75, over=0.3)
    centre(-3.8, 8.05); a, bb = S(-2.3, 8.75, -5.35, 8.75)
    for t in (0.25, 0.55): B.rect(a, bb, t, 1.05, 1.15, 2.85, mullions=2)
    B.door(a, bb, 0.85, w=0.9, h0=0.15, h1=2.35, transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Collins, James V., House", GERS, B,
        [0.78, 0.72, 0.60, 1], [0.35, 0.32, 0.30, 1], [0.16, 0.20, 0.18, 1],
        EAVE if False else 4.65, 8.45,
        "Manual bespoke S7+Photos pp.1,3: eave4.65 hip8.25 tower cone6.45+finial7.2 chimney8.37 photo-ratio (ML3.85 superseded); ML rectangle vs L-plan, porch/tower/rear porch project beyond. No generator/photo textures.",
        texture="clapboard")
