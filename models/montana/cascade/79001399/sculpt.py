#!/usr/bin/env python3
"""MANUAL bespoke: J.C. Adams Stone Barn (79001399), 1882-85, Sun River.
Read S7 + Photos pp.1,3,5,7 (captions 2,4,6,8; p.1 general view from NE
looking SW, p.7 inscription detail; pp.3,5 interiors).
Evidence: 130x40 ft (39.6x12.2m) two-story hand-cut sandstone barn, elongated
"E" plan with stubby legs projecting slightly; each leg large Romanesque
arched opening with voussoirs, rectangular hayloft door above with 3-pane
transom; central leg partial gable rising into weathervane tower, stallion
weathervane near normal size, stone plaque (name+1885) above central hayloft;
outer legs wider, steep gable roofs, single arched 4/4 windows flanking arch;
other windows flat stone lintels; steep hand-split shake roof, shingles
painted red; roof ventilators of wood slats with own gable roofs; end walls
rubble stone, rear wall wood. Photo p.1: 3 small flat-head windows in each
recessed long wall, large louvred ventilators on front roof slope, tower
louvred wood with gabled cap.
FOOTPRINT FLAG (MAJOR): Overture polygon is a merged farm complex
97x62m bbox (14 pts), not the 39.6x12.2m barn. Model is the evidence barn
only, long axis E-W (footprint edges ~2deg, principal facade north per
photo caption NE looking SW), centred on footprint centroid; rest of
polygon left empty. Heights: eave 6.4m (2 stories, photo proportion),
main ridge 10.8m steep shake roof, tower cap 13.1m, horse to 14.2m
(manifest total 14.22 kept as tower+weathervane height).
Local: u east along facade, v south (inward). Front wall v=-6.1, legs to -7.3.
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
 {'gersId':'b22561e9-6e57-4ab8-abe4-cdc0936a7c4d','version':4,
  'outline':[[-111.686444,47.540827],[-111.686591,47.540824],[-111.686583,47.540654],[-111.687031,47.540645],[-111.687027,47.540569],[-111.687578,47.540558],[-111.687566,47.540268],[-111.687406,47.540271],[-111.687414,47.540452],[-111.687014,47.54046],[-111.687017,47.540535],[-111.686284,47.540549],[-111.686289,47.54066],[-111.686436,47.540657],[-111.686444,47.540827]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "79001399", "b22561e9-6e57-4ab8-abe4-cdc0936a7c4d"
EU = (0.9994, 0.0349); EV = (0.0349, -0.9994)   # u ~east, v ~south
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 6.4, 10.8
U0, U1, VF, VR = -19.8, 19.8, -6.1, 6.1        # 39.6 x 12.2 m (130x40 ft)
LEGS = [(-19.8, -11.8), (-2.3, 2.3), (11.8, 19.8)]  # outer legs wider

def build():
    pts, b = footprint(GERS); B = Builder(pts); B.c = T(0, 0); g = B.g
    # main rectangular body walls (front recessed between legs)
    front = S(U0, VF, U1, VF); rear = S(U1, VR, U0, VR)
    B.wall(front[0], front[1], EAVE, "wall")
    B.wall(rear[0], rear[1], EAVE, "trim")            # rear wall wood (pale)
    for u in (U0, U1):                                # rubble-stone end walls
        seg = S(u, VF, u, VR) if u == U1 else S(u, VR, u, VF)
        B.wall(seg[0], seg[1], EAVE, "wall")
    # projecting E legs: front + side cheeks
    for a, bb in LEGS:
        seg = S(a, -7.3, bb, -7.3); B.wall(seg[0], seg[1], EAVE, "wall")
        for u in (a, bb):
            if u in (U0, U1): continue
            seg = S(u, -7.3, u, VF); B.wall(seg[0], seg[1], EAVE, "wall")
    # main steep gable roof, ridge along u at v=0
    for (a, bb, c, d) in [(T(U0-0.35, VF-0.4), T(U1+0.35, VF-0.4), T(U1+0.35, 0), T(U0-0.35, 0)),
                          (T(U1+0.35, VR+0.4), T(U0-0.35, VR+0.4), T(U0-0.35, 0), T(U1+0.35, 0))]:
        g.quad("roof", P(a, EAVE), P(bb, EAVE), P(c, RIDGE), P(d, RIDGE), u=10, v=3)
    for u in (U0, U1):  # gable triangles (end walls continue up)
        g.triangle("wall", P(T(u, VF), EAVE), P(T(u, VR), EAVE), P(T(u, 0), RIDGE))
    # cross-gables over each leg: gable triangle on leg front + roof cheeks
    for a, bb in LEGS:
        cu, hw = (a+bb)/2, (bb-a)/2
        peak = 9.3 if hw > 3 else 9.9
        g.triangle("wall", P(T(a, -7.3), EAVE), P(T(bb, -7.3), EAVE), P(T(cu, -7.3), peak))
        for sgn in (-1, 1):
            e0, e1 = T(cu+sgn*hw, -7.65), T(cu+sgn*hw, -1.2)
            r0, r1 = T(cu, -7.65), T(cu, -1.2)
            g.quad("roof", P(e0, EAVE-0.05), P(e1, EAVE+1.6), P(r1, peak+0.9), P(r0, peak),
                   u=2, v=2)
    # leg openings: large arch, hayloft door + 3-pane transom above
    for a, bb in LEGS:
        seg = S(a, -7.3, bb, -7.3); cu = (a+bb)/2; t = (cu-a)/(bb-a)
        B.arch(seg[0], seg[1], t, 3.0, 0.05, 3.85, mat="accent", keystone=True)
        B.rect(seg[0], seg[1], t, 1.7, 4.15, 6.05, mat="accent", mullions=1)
        B.rect(seg[0], seg[1], t, 1.7, 6.12, 6.55, mat="accent", mullions=2)  # transom
    # outer legs: arched 4/4 windows flanking arch + small upper window
    for a, bb in (LEGS[0], LEGS[2]):
        seg = S(a, -7.3, bb, -7.3)
        for du in (-2.7, 2.7):
            B.arch(seg[0], seg[1], ( (a+bb)/2+du-a)/(bb-a), 1.0, 0.75, 3.15, mat="accent")
        B.rect(seg[0], seg[1], 0.5+ (2.7 if a < 0 else -2.7)/(bb-a), 0.8, 4.5, 5.9, mullions=0)
    # stone plaque above central hayloft (no lettering)
    seg = S(-2.3, -7.3, 2.3, -7.3)
    B.rect(seg[0], seg[1], 0.5, 3.4, 6.7, 7.35, mat="trim", trim=False, mullions=0)
    # recessed long walls: 3 small flat-head windows each side (photo p.1)
    for us in [(-10.2, -7.2, -4.2), (4.2, 7.2, 10.2)]:
        for u in us:
            B.rect(front[0], front[1], (u-U0)/(U1-U0), 0.8, 1.7, 3.1, mullions=0)
    # rear wood wall: small windows + door (interior photo shows rear openings)
    for u in (-14, -7, 7, 14):
        B.rect(rear[0], rear[1], (U1-u)/(U1-U0), 1.0, 1.8, 3.2, mullions=1)
    B.door(rear[0], rear[1], 0.5, w=1.2, h0=0.05, h1=2.6, transom=False)
    # end walls: small upper window each
    for u, sgn in [(U0, -1), (U1, 1)]:
        seg = S(u, VR, u, VF) if sgn < 0 else S(u, VF, u, VR)
        B.rect(seg[0], seg[1], 0.5, 0.85, 4.3, 5.7, mullions=0)
    # louvred roof ventilators on front slope (photo: large, gabled)
    for cu in (-10.5, 10.5):
        # base box emerging from slope, louvre slats front, gable cap
        for (a, bb, c, d, mat) in []:
            pass
        base_v, top_h = -3.4, 10.15
        seg = S(cu-1.5, base_v, cu+1.5, base_v)
        B.wall(seg[0], seg[1], top_h, "trim", h0=7.6)
        for i in range(4):  # horizontal louvre slats
            B.strip(seg[0], seg[1], 8.0+i*0.5, 8.22+i*0.5, "accent", 0.06)
        for sgn in (-1, 1):
            seg2 = S(cu+sgn*1.5, base_v, cu+sgn*1.5, base_v+2.6)
            B.wall(seg2[0], seg2[1], top_h, "trim", h0=7.6)
        seg3 = S(cu+1.5, base_v+2.6, cu-1.5, base_v+2.6)
        B.wall(seg3[0], seg3[1], top_h+0.6, "trim", h0=7.6)
        g.triangle("trim", P(T(cu-1.5, base_v), top_h), P(T(cu+1.5, base_v), top_h),
                   P(T(cu, base_v), top_h+0.85))
        for sgn in (-1, 1):  # ventilator gable roof cheeks
            g.quad("roof", P(T(cu+sgn*1.75, base_v-0.25), top_h), P(T(cu+sgn*1.75, base_v+2.85), top_h+0.6),
                   P(T(cu, base_v+2.85), top_h+1.45), P(T(cu, base_v-0.25), top_h+0.85), u=2, v=1)
    # central weathervane tower: shingled flare, louvred wood shaft, gabled cap
    tw = 1.18
    for (a, bb) in [S(-tw-0.5, -7.0, tw+0.5, -7.0), S(tw+0.5, -7.0, tw+0.5, -3.4),
                    S(tw+0.5, -3.4, -tw-0.5, -3.4), S(-tw-0.5, -3.4, -tw-0.5, -7.0)]:
        B.wall(a, bb, 10.35, "roof", h0=9.55)          # flared shingle skirt
    for (a, bb) in [S(-tw, -6.6, tw, -6.6), S(tw, -6.6, tw, -3.9),
                    S(tw, -3.9, -tw, -3.9), S(-tw, -3.9, -tw, -6.6)]:
        B.wall(a, bb, 12.9, "trim", h0=10.35)         # weathered wood shaft
    seg = S(-tw, -6.6, tw, -6.6)
    for i in range(4):                                  # louvre slats, front
        B.strip(seg[0], seg[1], 11.45+i*0.34, 11.62+i*0.34, "accent", 0.06)
    for sgn in (-1, 1):                                 # gabled cap, ridge along v
        g.quad("roof", P(T(sgn*(tw+0.45), -7.05), 12.9), P(T(sgn*(tw+0.45), -3.45), 12.9),
               P(T(0, -3.45), 13.7), P(T(0, -7.05), 13.7), u=2, v=1)
    g.triangle("trim", P(T(-tw, -6.6), 12.9), P(T(tw, -6.6), 12.9), P(T(0, -6.6), 13.65))
    g.triangle("trim", P(T(tw, -3.9), 12.9), P(T(-tw, -3.9), 12.9), P(T(0, -3.9), 13.65))
    # stallion weathervane silhouette (flat boxes in u-h plane at v=-5.25)
    def hbox(u0, u1, h0, h1):
        c = T((u0+u1)/2, -5.25); yaw = math.atan2(-EU[1], EU[0])
        g.box("accent", [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, 0.07], yaw=yaw)
    hbox(-0.06, 0.06, 13.65, 13.97)          # rod
    hbox(-0.75, 0.55, 14.23, 14.53)         # body
    hbox(0.45, 0.85, 14.4, 14.77)          # neck/head (total ~14.4 trimmed below)
    hbox(-0.95, -0.72, 14.15, 14.5)         # tail
    for u in (-0.62, -0.38, 0.28, 0.48):    # legs
        hbox(u, u+0.11, 13.9, 14.25)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Adam's, J. C., Stone Barn", GERS, B,
        [0.72, 0.62, 0.48, 1], [0.48, 0.26, 0.20, 1], [0.14, 0.13, 0.12, 1],
        EAVE, 14.77,
        "Manual bespoke from S7+Photos pp.1,3,5,7 viewed. 130x40ft sandstone "
        "E-plan barn, Romanesque arches, hayloft doors+transoms, central "
        "weathervane tower with stallion, stone plaque (no lettering), "
        "louvred roof ventilators, red-painted shake roof, wood rear wall. "
        "Eave 6.4m, ridge 10.8m, tower cap 13.7m, horse 14.77m. MAJOR "
        "footprint mismatch: Overture polygon is merged 97x62m farm complex; "
        "evidence barn centred on centroid, long axis E-W, facade north. "
        "No generator, no photo textures.",
        texture="stone")
