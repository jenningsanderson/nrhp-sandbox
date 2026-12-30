#!/usr/bin/env python3
"""MANUAL bespoke: St. Peter's Catholic Church, Wibaux (90000356), 1895,
remodeled 1938. Read S7 + Photos pp.1,3,5,7 (p.1 front/side with ivy,
p.3 entry tower front detail, p.5 side + steeple, p.7 rear gable stained
glass). Evidence: rectangular wood-frame Gothic Revival church, front
projecting centered steeple, gable roof, scoria over beveled board siding,
concrete foundation, asphalt shingle roof with close-cropped eaves and
gable-end rake boards, projecting central entryway supports octagonal
steeple with octagonal pyramidal roof topped by crucifix, entry front has
arched window with narrow paired double-hung windows + circular light
between arches, main double wooden doors five horizontal panels each with
arched fanlight above, shed-roof side additions (1938) between entryway and
church sides covering original front side windows, side windows arched
wood double-hung, rear stained-glass window with ribbon windows above
(three circular lights) + rear double door, 1938 rear addition extended
length, ivy covers most side/rear walls (vegetation, not modeled).
Footprint 25.9x8.8m rectangle fits nave+entry+rear addition as one block;
projecting entry/shed additions modeled within the rectangle (footprint
does not step for them - flagged). Front placed at south end (W. Orgain
Ave side) - orientation interpretation, flagged. Heights by photo
proportion: nave eave 4.6m, ridge 8.6m, spire top 13.3m, cross 14.0m
(Overture ML 3.47m is wall-only/low; generator total 11.3m).
Local: u west->east across nave, v front(south)->rear(north).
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
 {'gersId':'431ce6d7-159c-4257-9632-197c50771b6e','version':4,
  'outline':[[-104.1915486,46.9875543],[-104.1916622,46.9875724],[-104.1917406,46.9873433],[-104.191627,46.9873253],[-104.1915486,46.9875543]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "90000356", "431ce6d7-159c-4257-9632-197c50771b6e"
EAVE, RIDGE, TOTAL = 4.6, 8.6, 14.0

def build():
    pts, b = footprint(GERS)
    sm = [(pts[2][i] + pts[3][i]) / 2 for i in range(2)]   # south (front) mid
    nm = [(pts[0][i] + pts[1][i]) / 2 for i in range(2)]   # north (rear) mid
    L = math.hypot(nm[0] - sm[0], nm[1] - sm[1])
    EV = ((nm[0] - sm[0]) / L, (nm[1] - sm[1]) / L)
    EU = (EV[1], -EV[0])  # east
    W = math.hypot(pts[3][0] - pts[2][0], pts[3][1] - pts[2][1])
    def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
    def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    rect = [T(-W/2, -L/2), T(W/2, -L/2), T(W/2, L/2), T(-W/2, L/2)]
    B = Builder(rect); g = B.g
    sides = {"east": S(W/2, -L/2, W/2, L/2), "west": S(-W/2, L/2, -W/2, -L/2),
             "front": S(-W/2, -L/2, W/2, -L/2), "rear": S(W/2, L/2, -W/2, L/2)}
    for seg in sides.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.45, "trim", 0.08)  # concrete foundation
    # steep gable roof, close-cropped eaves, ridge front->rear
    for sgn in (-1, 1):
        B.roof_quad("roof", (T(sgn*(W/2+0.28), -L/2-0.28), EAVE+0.08),
                    (T(sgn*(W/2+0.28), L/2+0.28), EAVE+0.08),
                    (T(0, L/2+0.28), RIDGE), (T(0, -L/2-0.28), RIDGE))
    for v in (-L/2, L/2):  # gable triangles (scoria)
        g.triangle("wall", P(T(-W/2, v), EAVE), P(T(W/2, v), EAVE), P(T(0, v), RIDGE))
    # side arched windows (5/side; ivy obscures count in photos - inferred)
    for name in ("east", "west"):
        seg = sides[name]
        for i in range(5):
            t = 0.30 + i * 0.155
            if name == "west":
                t = 1 - t
            B.arch(seg[0], seg[1], t, 1.05, 1.55, 3.95, mat="accent")
    # projecting central entry tower (front), within footprint rectangle
    tu, tv0, tv1 = 1.85, -L/2, -L/2 + 2.9
    tower = [S(-tu, tv0, tu, tv0), S(tu, tv0, tu, tv1), S(-tu, tv1, -tu, tv0)]
    for seg in tower:
        B.wall(seg[0], seg[1], 6.9, "wall")
        B.strip(seg[0], seg[1], 0, 0.45, "trim", 0.08)
    # tower front gable cap below steeple
    for sgn in (-1, 1):
        B.roof_quad("roof", (T(sgn*(tu+0.25), tv0-0.25), 6.95),
                    (T(sgn*(tu+0.25), tv1+0.5), 6.95),
                    (T(0, tv1+0.5), 8.35), (T(0, tv0-0.25), 8.35))
    g.triangle("wall", P(T(-tu, tv0), 6.9), P(T(tu, tv0), 6.9), P(T(0, tv0), 8.3))
    fseg = tower[0]
    # double doors + arched fanlight + steps
    B.arch(fseg[0], fseg[1], 0.5, 1.95, 0.45, 3.55, mat="accent")
    B.poly(fseg[0], fseg[1], 0.5, 0.09, [(-0.5, 0.45), (0.5, 0.45), (0.5, 3.2), (-0.5, 3.2)], "trim", 0.10)
    for hh in (1.0, 1.55, 2.1, 2.65):  # five horizontal door panels
        B.rect(fseg[0], fseg[1], 0.5, 1.8, hh, hh + 0.07, mat="trim", trim=False, mullions=0)
    B.steps(fseg[0], fseg[1], 0.5, w=2.5, top=0.45, n=3)
    # paired arched window + circular light above door (photo p.3)
    for t in (0.36, 0.64):
        B.arch(fseg[0], fseg[1], t, 0.72, 4.35, 6.35, mat="accent")
    B.disc(fseg[0], fseg[1], 0.5, 0.62, 6.05, "accent", 0.10, ring=True)
    # small cross on entry gable peak (photo p.3)
    c = T(0, tv0)
    g.box("trim", [c[0], 8.55, -c[1]], [0.10, 0.62, 0.10])
    g.box("trim", [c[0], 8.62, -c[1]], [0.42, 0.10, 0.10])
    # 1938 shed-roof side additions flanking entry
    for sgn in (-1, 1):
        u0, u1 = (tu, W/2) if sgn > 0 else (-W/2, -tu)
        seg = S(u0, tv0, u1, tv0)
        B.wall(seg[0], seg[1], 3.15, "wall")
        B.roof_quad("roof", (T(u0, tv0-0.2), 3.2), (T(u1, tv0-0.2), 3.2),
                    (T(u1, tv0+3.4), 4.35), (T(u0, tv0+3.4), 4.35))
        B.rect(seg[0], seg[1], 0.5, 0.9, 1.5, 2.8, mat="accent", mullions=0)
    # octagonal steeple + octagonal pyramidal spire + crucifix
    sc = T(0, tv0 + 1.45)
    g.cylinder("wall", [sc[0], 7.4, -sc[1]], 1.08, 2.55, segments=8)
    g.cylinder("trim", [sc[0], 9.9, -sc[1]], 1.28, 0.28, segments=8)   # cornice
    g.cylinder("roof", [sc[0], 10.16, -sc[1]], 1.22, 3.15, segments=8, radius_top=0.05)
    g.box("trim", [sc[0], 13.62, -sc[1]], [0.11, 0.76, 0.11])           # crucifix
    g.box("trim", [sc[0], 13.76, -sc[1]], [0.48, 0.11, 0.11])
    # rear: large stained-glass arch, 3 circular lights above, double door
    rseg = sides["rear"]
    B.arch(rseg[0], rseg[1], 0.42, 1.85, 1.7, 5.6, mat="accent")
    for t in (0.30, 0.42, 0.54):
        B.disc(rseg[0], rseg[1], t, 0.5, 5.95, "accent", 0.10, ring=True)
    B.door(rseg[0], rseg[1], 0.78, w=1.55, h0=0.45, h1=2.95, double=True, transom=False)
    B.steps(rseg[0], rseg[1], 0.78, w=2.1, top=0.45, n=3)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "St. Peter's Catholic Church", GERS, B,
        [0.52, 0.45, 0.38, 1], [0.22, 0.20, 0.19, 1], [0.16, 0.20, 0.26, 1],
        EAVE, TOTAL,
        "Manual bespoke from S7+Photos pp.1,3,5,7 viewed. Scoria-clad Gothic "
        "Revival nave eave 4.6m ridge 8.6m by photo proportion, projecting "
        "central entry with paired arched window + circular light, double doors "
        "with fanlight, 1938 shed side additions, octagonal steeple + pyramidal "
        "spire + crucifix to 14.0m, arched side windows, rear stained glass with "
        "3 circular lights. Ivy not modeled. Footprint rectangle does not step "
        "for entry/additions; front at south end interpreted. No generator, "
        "no photo textures.", texture="stone")
