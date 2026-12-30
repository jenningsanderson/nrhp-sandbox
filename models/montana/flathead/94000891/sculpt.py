#!/usr/bin/env python3
"""MANUAL bespoke model: Hodgson House (94000891), Kalispell.

Sculpted from nomination Section 7 (.cache-nrhp-text/94000891.txt) and
Photos PDF pp.1,3,5,7 viewed from cache (p.1 front+south, p.3
front+north, p.5 rear/west with turret+stairs, p.7 rear+south),
NOT the generic generator. No photo textures.
Evidence: c.1907, 1-1/2-story transitional Colonial Revival pattern-book
residence, full-width engaged front porch, cross-gabled form, random
native rock foundation (blue-gray argillite), symmetrical front facade,
late Queen Anne elements: turreted off-center rear dormer (converted
to two-story turret/stair to upstairs apartment, photo pp.5,7 with
external stair+landing), clapboard siding with decorative shingle work
and stick work in gable ends, bay windows on north and south, wood
1/1 double-hung windows single and paired, composition shingle roof
(originally wood), Tuscan porch supports + turned-spindle rail,
wide front steps, modern casement in porch hip roof, casements+dormer
added rear west roof, small hipped-roof entry at north end of west
elevation. Front gable with small horizontal window (photo p.1),
side cross-gable with paired attic windows + stickwork (p.3),
south bay + tall chimney (p.1).
FOOTPRINT MISMATCH FLAGGED (major): Overture/OSM w879048764 is a
23.5 x 7.9 m rectangle merging the house (east ~12.5 m, front = east
short edge, rear west per text) with a western neighbour/garage;
only the house is sculpted, western footprint area left empty.
Heights: Overture ML 5.31 m is below ridge; eave 3.5 m, ridge 7.3 m
by photo proportion against 7.9 m front width. Local frame
u = east-ish along footprint, v = north-ish.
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
 {'gersId':'095ab33c-fe19-432f-ab29-cf9945c28a62','version':2,
  'outline':[[-114.326143,48.194799],[-114.325831,48.194835],[-114.325849,48.194905],[-114.326161,48.194868],[-114.326143,48.194799]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "94000891", "095ab33c-fe19-432f-ab29-cf9945c28a62"
U = (0.985, 0.170); V = (-0.170, 0.985)
YAW = -math.atan2(U[1], U[0])
def T(u, v): return [u * U[0] + v * V[0], u * U[1] + v * V[1]]
EAVE, RIDGE = 3.5, 7.3
U0, U1, V0, V1 = -0.8, 10.2, -3.95, 3.95  # house walls (east part of footprint)

def build():
    pts, _ = footprint(GERS)
    corners = [T(U0, V0), T(U1, V0), T(U1, V1), T(U0, V1)]
    B = Builder(corners); g = B.g
    def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    def box(mat, uc, vc, du, dv, h0, h1):
        c = T(uc, vc)
        g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [du, h1 - h0, dv], yaw=YAW)
    def quad(mat, a, b, c, d):
        g.quad(mat, P(T(a[0], a[1]), a[2]), P(T(b[0], b[1]), b[2]),
               P(T(c[0], c[1]), c[2]), P(T(d[0], d[1]), d[2]), u=4, v=2)
    def tri(mat, a, b, c):
        g.triangle(mat, P(T(a[0], a[1]), a[2]), P(T(b[0], b[1]), b[2]), P(T(c[0], c[1]), c[2]))

    edges = {"front": seg(U1, V0, U1, V1), "rear": seg(U0, V1, U0, V0),
             "south": seg(U1, V0, U0, V0), "north": seg(U0, V1, U1, V1)}
    for a, b in edges.values():
        B.wall(a, b, EAVE, "wall", 0.0)
        B.strip(a, b, 0.0, 0.75, "roof", 0.08)       # argillite rock foundation
        B.strip(a, b, EAVE - 0.18, EAVE, "trim", 0.12)  # eave frieze
    # main gable roof, ridge E-W (u), steep; rear gable triangle
    quad("roof", (U0 - 0.4, V0 - 0.45, EAVE), (U1 + 0.3, V0 - 0.45, EAVE),
         (U1 + 0.3, 0, RIDGE), (U0 - 0.4, 0, RIDGE))
    quad("roof", (U1 + 0.3, V1 + 0.45, EAVE), (U0 - 0.4, V1 + 0.45, EAVE),
         (U0 - 0.4, 0, RIDGE), (U1 + 0.3, 0, RIDGE))
    tri("wall", (U0, V0, EAVE), (U0, V1, EAVE), (U0, 0, RIDGE - 0.15))
    tri("wall", (U1, V1, EAVE), (U1, V0, EAVE), (U1, 0, RIDGE - 0.15))
    # cross gable near front, ridge N-S at u=8.2, gable ends N+S
    quad("roof", (10.7, V0 - 0.4, EAVE + 0.4), (10.7, V1 + 0.4, EAVE + 0.4),
         (8.2, V1 + 0.4, 7.0), (8.2, V0 - 0.4, 7.0))
    quad("roof", (5.7, V1 + 0.4, EAVE + 0.4), (5.7, V0 - 0.4, EAVE + 0.4),
         (8.2, V0 - 0.4, 7.0), (8.2, V1 + 0.4, 7.0))
    for v, sgn in ((V0, -1), (V1, 1)):  # cross-gable end triangles + stickwork
        tri("wall", (5.9, v, EAVE), (10.5, v, EAVE), (8.2, v, 6.9))
        a, b = seg(5.9, v + sgn * 0.06, 10.5, v + sgn * 0.06)
        # paired attic windows in gable (photo p.3 north)
        B.rect(a, b, 0.42, 0.55, 4.6, 5.9, "accent")
        B.rect(a, b, 0.58, 0.55, 4.6, 5.9, "accent")
        B.rect(a, b, 0.5, 0.14, 5.9, 6.75, "trim")     # stickwork king post
        B.rect(a, b, 0.5, 1.7, 6.05, 6.18, "trim")
    # front gable dormer face above porch + small horizontal window
    tri("wall", (10.55, -1.9, 4.35), (10.55, 1.9, 4.35), (10.55, 0, 6.85))
    quad("roof", (10.55, -2.15, 4.3), (8.6, -2.15, 5.6), (8.6, 0, 7.05), (10.55, 0, 6.9))
    quad("roof", (8.6, 2.15, 5.6), (10.55, 2.15, 4.3), (10.55, 0, 6.9), (8.6, 0, 7.05))
    fa, fb = seg(10.62, -1.9, 10.62, 1.9)
    B.rect(fa, fb, 0.5, 1.45, 5.05, 5.8, "accent", mullions=1)

    # ---- full-width engaged front porch: Tuscan columns, rail, steps ----
    box("roof", 11.25, 0, 2.3, 8.1, 0.0, 0.62)          # porch deck/foundation
    quad("roof", (10.1, -4.35, 3.85), (12.55, -4.35, 3.05),
         (12.55, 4.35, 3.05), (10.1, 4.35, 3.85))        # engaged porch hip/shed roof
    for v in (-3.65, -1.25, 1.25, 3.65):
        c = T(12.25, v)
        B.column(c[0], c[1], 0.62, 3.08, r=0.14, mat="trim")
    for v0, v1 in ((-3.65, -2.15), (-0.35, 1.25), (1.25, 3.65)):  # spindle rail (simplified)
        box("trim", 12.25, (v0 + v1) / 2, 0.08, abs(v1 - v0), 1.42, 1.52)
        box("trim", 12.25, (v0 + v1) / 2, 0.05, abs(v1 - v0), 0.78, 0.86)
    a, b = edges["front"]
    B.door(a, b, 0.42, w=1.05, h0=0.62, h1=2.85, transom=False)
    B.rect(a, b, 0.72, 1.55, 1.05, 2.8, "accent", mullions=1)   # large front window
    B.rect(a, b, 0.14, 1.15, 1.05, 2.8, "accent", mullions=1)
    for i in range(4):                                   # wide steps, south-center
        box("trim", 12.75 + i * 0.34, -1.25, 0.36, 2.2, 0.0, 0.62 * (4 - i) / 4)
    # modern casement in porch roof (text) as small skylight box
    box("accent", 11.3, 0.9, 1.1, 0.8, 3.42, 3.58)

    # ---- north & south bay windows (text) ----
    for sgn, name in ((-1, "south"), (1, "north")):
        box("wall", 6.4, sgn * 4.28, 2.7, 0.8, 0.0, 3.0)
        box("roof", 6.4, sgn * 4.28, 2.85, 0.95, 0.0, 0.75)
        quad("roof", (4.9, sgn * 4.85, 3.0), (7.9, sgn * 4.85, 3.0),
             (6.4, sgn * 3.9, 3.72), (6.4, sgn * 3.9, 3.72))
        ba, bb = seg(5.15, sgn * 4.7, 7.65, sgn * 4.7)
        if sgn < 0: ba, bb = bb, ba
        B.rect(ba, bb, 0.32, 0.85, 1.05, 2.75, "accent")
        B.rect(ba, bb, 0.68, 0.85, 1.05, 2.75, "accent")
    # side windows
    for name, ts in (("south", (0.16, 0.82)), ("north", (0.16, 0.5, 0.84))):
        a, b = edges[name]
        for t in ts:
            B.rect(a, b, t, 0.95, 1.05, 2.75, "accent", mullions=1)
    # tall chimney on south slope (photo p.1)
    box("roof", 3.2, -3.55, 0.62, 0.62, 4.2, 7.9)
    box("trim", 3.2, -3.55, 0.78, 0.78, 7.72, 7.9)

    # ---- rear: two-story turret (ex turreted dormer) + external stair ----
    c = T(-1.15, 1.75)
    g.cylinder("wall", [c[0], 0.0, -c[1]], 1.38, 5.15, segments=10)
    g.cylinder("roof", [c[0], 0.0, -c[1]], 1.45, 0.75, segments=10)
    g.cone("roof", [c[0], 5.15, -c[1]], 1.62, 1.75, segments=10)
    ta, tb = seg(-2.56, 1.05, -2.56, 2.45)               # turret rear face approx
    B.door(ta, tb, 0.5, w=0.95, h0=2.95, h1=5.0, transom=False)  # upper apartment door
    B.disc(ta, tb, 0.5, 0.62, 5.55, "accent", ring=False)        # round window (photo p.5)
    B.door(ta, tb, 0.5, w=0.9, h0=0.15, h1=2.3, transom=False)   # basement door below
    # landing + external stair descending south along rear face
    box("trim", -2.15, 1.75, 1.5, 1.9, 2.82, 2.98)
    for i in range(9):
        box("trim", -2.15, 0.55 - i * 0.34, 1.0, 0.36, max(0.0, 2.82 * (9 - i) / 9 - 0.14), 2.82 * (9 - i) / 9)
    for i in range(6):                                   # stair rail posts
        cc = T(-2.72, 0.4 - i * 0.55)
        B.column(cc[0], cc[1], 2.5 - i * 0.42, 3.45 - i * 0.42, r=0.045, mat="trim")
    # small hipped entry, north end of west elevation (text)
    box("wall", -1.35, 3.45, 1.15, 1.15, 0.0, 2.65)
    quad("roof", (-2.1, 2.75, 2.65), (-0.6, 2.75, 2.65), (-1.35, 3.45, 3.35), (-1.35, 3.45, 3.35))
    quad("roof", (-0.6, 4.15, 2.65), (-2.1, 4.15, 2.65), (-1.35, 3.45, 3.35), (-1.35, 3.45, 3.35))
    ea, eb = seg(-1.95, 3.95, -1.95, 2.95)
    B.door(ea, eb, 0.5, w=0.9, h0=0.3, h1=2.4, transom=False)
    # rear windows + added rear dormer/casements (text)
    a, b = edges["rear"]
    B.rect(a, b, 0.22, 0.95, 1.05, 2.7, "accent")
    B.rect(a, b, 0.55, 0.95, 1.05, 2.7, "accent")
    box("wall", 0.6, -1.7, 1.7, 1.5, 4.35, 5.55)         # rear roof dormer
    da, db = seg(-0.28, -1.0, -0.28, -2.4)
    B.rect(da, db, 0.5, 0.95, 4.6, 5.4, "accent", mullions=1)
    quad("roof", (-0.45, -2.6, 5.55), (1.65, -2.6, 5.55), (1.65, -0.8, 6.05), (-0.45, -0.8, 6.05))
    return B

def main():
    B = build()
    write_model(REF, "Hodgson House", GERS, B,
                [0.93, 0.90, 0.83, 1],   # light clapboard (B&W photos)
                [0.34, 0.32, 0.30, 1],   # composition shingle / argillite
                [0.18, 0.22, 0.26, 1],   # dark glass / doors
                EAVE, RIDGE,
                "Manual model from nomination Section 7 + Photos PDF pp.1,3,5,7; "
                "1.5-story cross-gabled Colonial Revival, eave 3.5m, ridge 7.3m "
                "by photo proportion, Overture ML 5.31m below ridge. "
                "FOOTPRINT MISMATCH: 23.5x7.9m polygon merges house (east 12.5m) "
                "with western neighbour; only house sculpted. No generic "
                "generator, no photo textures.",
                texture="clapboard")

if __name__ == "__main__":
    main()
