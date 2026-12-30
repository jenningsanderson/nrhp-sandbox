#!/usr/bin/env python3
"""MANUAL bespoke: Beaman House (94000872), Kalispell, 1895 Queen Anne duplex.
Read S7 + Photos pp.1,3,5,7,9,11 (captions 2,4: east front, NE view).
Evidence: two-story, hipped roof, four intersecting gabled wings, brick
veneer first floor, wood shingles above, returned eaves, stone basement,
central brick chimney, 1/1 double-hung windows, leaded-glass transoms on
east first floor, SE entry with hipped roof + concrete steps/iron rail,
north exterior stair to third floor, rear one-story addition (stained
siding, sliding doors, deck); rear garage noncontributing, not modeled.
Photo p.1 (east): central shingled gable wing, 4 upper windows, small
attic window, 2 large lower windows, entry porch at south (left).
Photo p.3 (NE): north gable end, balcony door + exterior stair, chimney.
Footprint: OSM quad 11.4m E facade x 13.9m deep incl. rear addition;
main block 9.8m deep + low rear addition to footprint depth (split
inferred). Heights by photo proportion: eave 6.6, gable peak 9.85
(Overture ML 5.22 is below a 2-story eave; manifest total 9.09 close).
Local: s south(-)..north(+) along east facade, d westward depth.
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
 {'gersId':'4474906c-3f52-4353-a2f4-cd2426ae8290','version':2,
  'outline':[[-114.319227,48.195125],[-114.319202,48.195022],[-114.319017,48.195043],[-114.319042,48.195145],[-114.319227,48.195125]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000872", "4474906c-3f52-4353-a2f4-cd2426ae8290"
# east facade SE(7.80,-4.50)->NE(5.95,6.77); centre + north unit + west unit
O = (6.875, 1.135); US = (-0.162, 0.987); UD = (-0.987, -0.162)
def T(s, d): return [O[0] + s * US[0] + d * UD[0], O[1] + s * US[1] + d * UD[1]]
def S(s0, d0, s1, d1): return T(s0, d0), T(s1, d1)
EAVE, PEAK = 6.6, 9.85
def build():
    pts, b = footprint(GERS)
    S0, S1, D1 = -5.71, 5.71, 9.8
    B = Builder([T(S0, 0), T(S1, 0), T(S1, D1), T(S0, D1)]); g = B.g
    faces = {"east": S(S0, 0, S1, 0), "north": S(S1, 0, S1, D1),
             "west": S(S1, D1, S0, D1), "south": S(S0, D1, S0, 0)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], 0.7, "trim", 0, 0.05)          # stone basement
        B.wall(seg[0], seg[1], 3.6, "wall", 0.7, 0)           # brick 1st floor
        B.wall(seg[0], seg[1], EAVE, "trim", 3.6, 0)          # shingled upper
        B.strip(seg[0], seg[1], 3.5, 3.68, "accent", 0.07)    # belt line
        B.strip(seg[0], seg[1], EAVE - 0.22, EAVE, "accent", 0.14)  # returned eave
    # hipped main roof
    corners = [T(S0, 0), T(S1, 0), T(S1, D1), T(S0, D1)]
    # hip in local frame: ridge along d at s=0, inset from ends
    def rq(a, bb, c, d): g.quad("roof", P(a[0], a[1]), P(bb[0], bb[1]), P(c[0], c[1]), P(d[0], d[1]), u=4, v=2)
    e = 0.35
    rq((T(S0-e,-e),EAVE),(T(S1+e,-e),EAVE),(T(2.6,4.9),8.7),(T(-2.6,4.9),8.7))      # east slope (behind gable wing)
    rq((T(S1+e,D1+e),EAVE),(T(S0-e,D1+e),EAVE),(T(-2.6,4.9),8.7),(T(2.6,4.9),8.7)) # west slope
    g.triangle("roof", P(T(S1+e,-e),EAVE), P(T(S1+e,D1+e),EAVE), P(T(2.6,4.9),8.7))
    g.triangle("roof", P(T(S0-e,D1+e),EAVE), P(T(S0-e,-e),EAVE), P(T(-2.6,4.9),8.7))
    # intersecting gable wings E/N/S/W: gable wall triangle + two roof slopes to centre
    def gable_wing(face, half=2.95, peak=PEAK):
        if face == "east":
            a, bb, apex = T(-half, 0), T(half, 0), T(0, 0)
            g.triangle("trim", P(a, EAVE), P(bb, EAVE), P(apex, peak))
            rq((T(-half-e,-e),EAVE),(apex,peak),(T(0,4.9),8.9),(T(-half-e,4.9),EAVE+0.4))
            rq((apex,peak),(T(half+e,-e),EAVE),(T(half+e,4.9),EAVE+0.4),(T(0,4.9),8.9))
        elif face == "north":
            a, bb, apex = T(S1, 1.6), T(S1, 8.2), T(S1, 4.9)
            g.triangle("trim", P(a, EAVE), P(bb, EAVE), P(apex, 9.2))
            rq((T(S1+e,1.6-e),EAVE),(apex,9.2),(T(0,4.9),8.9),(T(0,1.6),EAVE+0.5))
            rq((apex,9.2),(T(S1+e,8.2+e),EAVE),(T(0,8.2),EAVE+0.5),(T(0,4.9),8.9))
        elif face == "south":
            a, bb, apex = T(S0, 8.2), T(S0, 1.6), T(S0, 4.9)
            g.triangle("trim", P(a, EAVE), P(bb, EAVE), P(apex, 9.2))
            rq((T(S0-e,8.2+e),EAVE),(apex,9.2),(T(0,4.9),8.9),(T(0,8.2),EAVE+0.5))
            rq((apex,9.2),(T(S0-e,1.6-e),EAVE),(T(0,1.6),EAVE+0.5),(T(0,4.9),8.9))
        else:  # west
            a, bb, apex = T(half, D1), T(-half, D1), T(0, D1)
            g.triangle("trim", P(a, EAVE), P(bb, EAVE), P(apex, 9.2))
            rq((T(half+e,D1+e),EAVE),(apex,9.2),(T(0,4.9),8.9),(T(half+e,4.9),EAVE+0.4))
            rq((apex,9.2),(T(-half-e,D1+e),EAVE),(T(-half-e,4.9),EAVE+0.4),(T(0,4.9),8.9))
    for f in ("east", "north", "south", "west"): gable_wing(f)
    B.chimney(*T(0.6, 5.6), 7.8, 9.7, w=0.75, mat="wall")
    e = faces["east"]
    def ate(s): return (s - S0) / (S1 - S0)
    # projecting central shingled bay (photo p.1: upper centre projects
    # forward of the recessed side wings, own gable above)
    bay = S(-3.1, -0.55, 3.1, -0.55)
    B.wall(bay[0], bay[1], EAVE, "trim", 3.6, 0)
    for seg in (S(-3.1, 0, -3.1, -0.55), S(3.1, -0.55, 3.1, 0)):
        B.wall(seg[0], seg[1], EAVE, "trim", 3.6, 0)
    g.triangle("trim", P(T(-2.95, -0.55), EAVE), P(T(2.95, -0.55), EAVE), P(T(0, -0.55), PEAK))
    B.strip(bay[0], bay[1], EAVE - 0.22, EAVE, "accent", 0.14)
    for s in (-2.45, -0.82, 0.82, 2.45):      # 4 upper windows, photo p.1
        B.rect(bay[0], bay[1], (s + 3.1) / 6.2, 0.95, 4.25, 6.05, mullions=0)
    B.rect(bay[0], bay[1], 0.5, 0.62, 7.9, 8.7, mullions=0)   # attic window
    for s in (-2.3, 2.3):                     # large lower + leaded transom
        B.rect(e[0], e[1], ate(s), 1.35, 1.15, 2.95, mullions=0)
        B.rect(e[0], e[1], ate(s), 1.35, 3.02, 3.38, mat="trim", trim=False, mullions=2)
    # SE entry: door, hipped porch roof on posts, concrete steps, iron rail
    B.door(e[0], e[1], ate(-4.55), w=1.05, h0=0.75, h1=2.95, transom=True)
    pc = T(-4.55, -0.85)
    g.box("roof", [pc[0], 3.5, -pc[1]], [2.6, 0.18, 2.1], yaw=math.atan2(-US[1], US[0]))
    g.box("roof", [pc[0], 3.82, -pc[1]], [1.6, 0.42, 1.25], yaw=math.atan2(-US[1], US[0]))
    for ds in (-0.95, 0.95):
        p = T(-4.55 + ds, -1.55); B.column(p[0], p[1], 0.75, 3.5, r=0.09, mat="accent")
    B.steps(e[0], e[1], ate(-4.55), w=1.7, top=0.75, n=4)
    # north face: windows + balcony door, exterior stair descending east
    n = faces["north"]
    for d in (2.2, 4.6):
        B.rect(n[0], n[1], d / D1, 0.95, 4.25, 6.05, mullions=0)
        B.rect(n[0], n[1], d / D1, 0.95, 1.15, 2.95, mullions=0)
    B.door(n[0], n[1], 7.6 / D1, w=0.95, h0=3.65, h1=5.75, transom=False)
    B.rect(n[0], n[1], 0.5, 0.6, 7.3, 8.05, mullions=0)
    # balcony + stair outside north face (s = S1 + offset)
    for i in range(11):
        p = T(S1 + 0.55, 7.9 - i * 0.62); h = 3.55 - i * 0.32
        g.box("trim", [p[0], h, -p[1]], [0.85, 0.09, 0.6], yaw=math.atan2(-US[1], US[0]))
    p = T(S1 + 0.55, 7.6)
    g.box("accent", [p[0], 3.6, -p[1]], [1.1, 0.1, 1.6], yaw=math.atan2(-US[1], US[0]))
    g.box("accent", [p[0] + US[0] * 0.5, 4.15, -(p[1] + US[1] * 0.5)], [0.07, 0.07, 1.6], yaw=math.atan2(-US[1], US[0]))
    # south face windows
    sf = faces["south"]  # from west to east along d decreasing
    for d in (2.4, 5.0, 7.6):
        B.rect(sf[0], sf[1], 1 - d / D1, 0.95, 4.25, 6.05, mullions=0)
        B.rect(sf[0], sf[1], 1 - d / D1, 0.95, 1.15, 2.95, mullions=0)
    B.rect(sf[0], sf[1], 0.5, 0.6, 7.3, 8.05, mullions=0)
    # west face windows (above rear addition)
    w = faces["west"]
    for s in (-3.6, 3.6):
        B.rect(w[0], w[1], (S1 - s) / (S1 - S0), 0.95, 4.25, 6.05, mullions=0)
    # rear one-story addition: stained siding, low hip roof, shed dormer, deck
    A0, A1, AD = -3.6, 3.2, 13.55
    af = {"west": S(A1, AD, A0, AD), "north": S(A1, D1, A1, AD), "south": S(A0, AD, A0, D1)}
    for seg in af.values():
        B.wall(seg[0], seg[1], 3.05, "accent", 0, 0)
    rq((T(A0-0.3,AD+0.3),3.05),(T(A1+0.3,AD+0.3),3.05),(T(A1-1.2,D1+0.4),4.15),(T(A0+1.2,D1+0.4),4.15))
    g.triangle("roof", P(T(A1+0.3,AD+0.3),3.05), P(T(A1+0.3,D1-0.2),3.05), P(T(A1-1.2,D1+0.4),4.15))
    g.triangle("roof", P(T(A0-0.3,D1-0.2),3.05), P(T(A0-0.3,AD+0.3),3.05), P(T(A0+1.2,D1+0.4),4.15))
    # shed dormer on addition west slope (photo p.9)
    dc = T(-0.2, AD - 0.55)
    g.box("accent", [dc[0], 3.55, -dc[1]], [2.2, 0.85, 1.1], yaw=math.atan2(-US[1], US[0]))
    B.rect(af["west"][0], af["west"][1], 0.53, 1.9, 3.25, 3.85, mullions=1)
    B.rect(af["west"][0], af["west"][1], 0.30, 2.4, 0.55, 2.6, mullions=1)  # sliding doors
    B.door(af["west"][0], af["west"][1], 0.78, w=0.95, h0=0.35, h1=2.5, transom=False)
    dp = T(-0.2, AD + 0.85)
    g.box("trim", [dp[0], 0.32, -dp[1]], [5.6, 0.14, 1.7], yaw=math.atan2(-US[1], US[0]))  # deck
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Beaman House", GERS, B,
      [0.57, 0.37, 0.29, 1], [0.34, 0.32, 0.30, 1], [0.17, 0.19, 0.21, 1], EAVE, PEAK,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9,11 viewed. Brick 1st floor, shingled upper (trim mat), hipped roof + 4 intersecting gable wings, central chimney, SE hipped entry porch, north exterior stair/balcony, rear 1-story addition; garage not modeled. Eave 6.6/peak 9.85 by photo proportion (ML 5.22 rejected as sub-eave). No generator, no photo textures.",
      texture="brick")
