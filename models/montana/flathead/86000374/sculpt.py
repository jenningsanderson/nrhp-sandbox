#!/usr/bin/env python3
"""MANUAL bespoke: Upper Kintla Lake Patrol Cabin (86000374), 1931, NPS plan G913.
Read nomination text (S7 + interior addendum) and Photos PDF pp.1,3,5,7
(captions 2,4,6,8). Evidence: one-story rectangular log cabin, saddle
notching, sapling chinking, square-cut crowns, raised concrete alignment
foundation with wire mesh between ground/foundation and sill logs,
wood-shingled gable roof extending to a porch, beam on two posts, vertical
posts beneath five of seven log purlins, nail-gridded animal-proof entry
door facing the lake, rear and side windows covered with metal mesh and
bars, heavy three-plank door with horizontal braces, small multi-light
windows. Photo p.1: front gable porch, 7 exposed purlin ends, king posts,
two massive porch posts, door left-of-centre under porch. Photo p.3:
rear/side three-quarter, steep wood-shingle roof, ~8 log courses, tall
barred side window, stovepipe through rear roof slope, raised foundation.
FOOTPRINT FLAG (MAJOR): Overture/OSM polygon is 2.5x3.9 m -- roughly 57%
linear scale of a patrol cabin, though its aspect ratio (0.64) matches a
4.4 m wide cabin + porch (7.4 m deep, ratio 0.59). Model is sculpted at
evidence size (standard-plan patrol cabin, cf. Upper Nyack 14x18 ft + 6 ft
porch) centred on the footprint centroid, long axis aligned to the
footprint long axis (N-S). Which end is the lake-facing front is not
recorded in the sources viewed; front placed at the south end and flagged.
Heights by photo proportion: eave 2.75 m, ridge 4.15 m, stovepipe 4.6 m.
Local: u across (east), v from porch front (south) to rear (north)."""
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
 {'gersId':'e0e83911-b82e-4cfd-a75d-4439b9bd5191','version':1,
  'outline':[[-114.2471918,48.9771967],[-114.2471895,48.9771612],[-114.2471552,48.9771622],[-114.2471575,48.9771976],[-114.2471918,48.9771967]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86000374", "e0e83911-b82e-4cfd-a75d-4439b9bd5191"
# footprint long axis ~N-S: north vector from polygon (south mid -> north mid)
EV = (0.022, 0.9998); EU = (0.9998, -0.022)
DEPTH = 7.4  # porch 1.9 + cabin 5.5
def T(u, v): return [(u * EU[0] + (v - DEPTH / 2) * EV[0]),
                     (u * EU[1] + (v - DEPTH / 2) * EV[1])]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
YAW = math.atan2(-EU[1], EU[0])
EAVE, RIDGE = 2.75, 4.15
W2 = 2.2          # cabin half-width (4.4 m)
PV, RV = 1.9, 7.4  # cabin front wall v, rear wall v

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def ubox(mat, u, v, w, d, h0, h1):
        c = T(u, v); g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [w, h1 - h0, d], yaw=YAW)
    faces = {"front": S(-W2, PV, W2, PV), "rear": S(W2, RV, -W2, RV),
             "west": S(-W2, RV, -W2, PV), "east": S(W2, PV, W2, RV)}
    # raised concrete alignment foundation + wire mesh band below sill
    for seg in faces.values():
        B.wall(seg[0], seg[1], 0.42, "roof", 0, 0.05)
        B.strip(seg[0], seg[1], 0.42, 0.58, "accent", 0.07)   # wire mesh
    ubox("roof", 0, (PV + RV) / 2, 2 * W2 + 0.1, RV - PV + 0.1, 0, 0.3)
    # log walls: 8 courses, protruding log face + pale sapling chinking line;
    # courses segmented around door/window openings (t-ranges per face)
    excl = {"front": [(0.27, 0.51), (0.68, 0.86)], "rear": [(0.38, 0.62)],
            "east": [(0.43, 0.61)], "west": [(0.39, 0.57)]}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], EAVE, "wall", 0.5, 0)
        cuts = [0.0] + [x for r in excl[name] for x in r] + [1.0]
        subs = [(cuts[i], cuts[i + 1]) for i in range(0, len(cuts), 2)]
        for i in range(8):
            h = 0.58 + i * 0.27
            for t0, t1 in subs:
                a = [seg[0][0] + (seg[1][0] - seg[0][0]) * t0,
                     seg[0][1] + (seg[1][1] - seg[0][1]) * t0]
                bb = [seg[0][0] + (seg[1][0] - seg[0][0]) * t1,
                      seg[0][1] + (seg[1][1] - seg[0][1]) * t1]
                if h < 2.35 or name == "front":
                    B.strip(a, bb, h, h + 0.20, "wall", 0.055)
                    B.strip(a, bb, h + 0.20, h + 0.27, "trim", 0.03)
                else:
                    B.strip(seg[0], seg[1], h, h + 0.20, "wall", 0.055)
                    B.strip(seg[0], seg[1], h + 0.20, h + 0.27, "trim", 0.03)
                    break
    # square-cut saddle crowns: alternating log ends at the four corners
    for cu, cv in [(-W2, PV), (W2, PV), (W2, RV), (-W2, RV)]:
        for i in range(8):
            h = 0.58 + i * 0.27
            if i % 2 == 0:
                ubox("wall", cu, cv, 0.62, 0.30, h, h + 0.20)
            else:
                ubox("wall", cu, cv, 0.30, 0.62, h, h + 0.20)
    # gable ends (front gable is open porch gable: purlins + king posts only;
    # cabin front gable triangle sits at PV, rear gable at RV)
    for v in (PV, RV):
        g.triangle("wall", P(T(-W2, v), EAVE), P(T(W2, v), EAVE), P(T(0, v), RIDGE))
        for i in range(4):  # log courses shrinking up the gable
            h = EAVE + 0.18 + i * 0.3; half = W2 * (RIDGE - h) / (RIDGE - EAVE)
            a, bb = S(-half, v, half, v)
            B.strip(a, bb, h, h + 0.16, "wall", 0.05)
    # wood-shingle roof extending over porch, wide eaves; shingle course bands
    for sgn in (-1, 1):
        eave_u, ridge_u = sgn * (W2 + 0.38), 0.0
        B.roof_quad("roof", (T(eave_u, -0.3), EAVE - 0.12), (T(eave_u, RV + 0.35), EAVE - 0.12),
                    (T(ridge_u, RV + 0.35), RIDGE + 0.06), (T(ridge_u, -0.3), RIDGE + 0.06)) \
            if sgn > 0 else \
        B.roof_quad("roof", (T(eave_u, RV + 0.35), EAVE - 0.12), (T(eave_u, -0.3), EAVE - 0.12),
                    (T(ridge_u, -0.3), RIDGE + 0.06), (T(ridge_u, RV + 0.35), RIDGE + 0.06))
        for i in range(1, 7):  # shingle course seams hugging the slope
            t = i / 7; u = eave_u + (ridge_u - eave_u) * t
            h = (EAVE - 0.12) + (RIDGE + 0.06 - EAVE + 0.12) * t + 0.02
            B.roof_quad("accent", (T(u, -0.28), h), (T(u, RV + 0.33), h),
                        (T(u + sgn * -0.05, RV + 0.33), h + 0.03), (T(u + sgn * -0.05, -0.28), h + 0.03))
    ubox("wall", 0, (RV + 0.05) / 2, 0.22, RV + 0.65, RIDGE + 0.02, RIDGE + 0.14)  # ridge log
    # porch: two massive posts, tie beam, 7 purlins, king posts under five
    for u in (-2.0, 2.0):
        c = T(u, 0.12); B.column(c[0], c[1], 0.1, 2.42, r=0.17, mat="wall", square=True)
        ubox("roof", u, 0.12, 0.55, 0.55, 0, 0.18)  # stone/concrete pad
    ubox("wall", 0, 0.12, 4.55, 0.34, 2.42, 2.72)   # tie beam
    front_seg = S(-2.3, -0.05, 2.3, -0.05)
    for i in range(7):
        u = -1.8 + i * 0.6
        h = RIDGE - abs(u) / W2 * (RIDGE - EAVE) - 0.18
        ubox("wall", u, PV / 2, 0.20, PV + 0.25, h - 0.20, h - 0.02)  # purlin
        B.disc(front_seg[0], front_seg[1], (u + 2.3) / 4.6, 0.24, h, "trim", 0.02, seg=10)
        if 1 <= i <= 5:  # vertical posts beneath five of seven purlins
            ubox("wall", u, 0.12, 0.17, 0.17, 2.72, h - 0.08)
    # small blank sign board on tie beam (photo p.1, lettering not modeled)
    ubox("trim", 0.35, -0.08, 0.55, 0.05, 2.48, 2.68)
    ubox("trim", -2.0, -0.12, 0.30, 0.05, 1.75, 2.0)  # notice on left post
    # porch floor planks + step
    ubox("wall", 0, PV / 2, 4.3, PV, 0.34, 0.48)
    ubox("wall", -0.5, -0.25, 1.3, 0.5, 0.05, 0.24)
    # nail-gridded three-plank entry door, left of centre (photo p.1)
    f = faces["front"]
    B.rect(f[0], f[1], 0.39, 0.92, 0.5, 2.42, mat="accent", mullions=0)  # plank door, no glazing
    for h in (0.85, 1.5, 2.15):  # horizontal braces
        a, bb = S(-0.98, PV, -0.02, PV); B.strip(a, bb, h, h + 0.17, "wall", 0.11)
    for i in range(4):           # animal-proof nail grid
        for j in range(5):
            ubox("trim", -0.82 + i * 0.22, PV - 0.13, 0.045, 0.04,
                 0.68 + j * 0.4, 0.73 + j * 0.4)
    # small multi-light front window right of door, mesh-covered
    B.rect(f[0], f[1], 0.76, 0.72, 1.25, 2.05, mullions=2)
    # side + rear windows: tall, metal mesh and vertical bars (photo p.3)
    for name, t in [("east", 0.52), ("west", 0.48), ("rear", 0.5)]:
        seg = faces[name]
        B.rect(seg[0], seg[1], t, 0.78, 0.95, 2.3, mullions=0)
        n, L = B.outward(seg[0], seg[1])
        for k in range(-2, 3):
            B.rect(seg[0], seg[1], t + k * 0.16 / L, 0.05, 0.95, 2.3,
                   mat="accent", trim=False, mullions=0)
    # stovepipe through rear roof slope (photo p.3)
    c = T(0.55, 6.55); g.cylinder("accent", [c[0], 3.6, -c[1]], 0.09, 1.0, segments=10)
    g.cone("accent", [c[0], 4.55, -c[1]], 0.17, 0.16, segments=10)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Upper Kintla Lake Patrol Cabin", GERS, B,
        [0.42, 0.30, 0.20, 1], [0.38, 0.33, 0.28, 1], [0.16, 0.13, 0.11, 1],
        EAVE, 4.71,
        "Manual bespoke from nomination text + Photos pp.1,3,5,7 viewed. Log cabin, saddle-notched square crowns, sapling chinking, raised concrete foundation with wire mesh, wood-shingle gable roof over porch on two posts, 7 purlins with king posts under five, nail-gridded plank door, barred mesh windows, stovepipe. Eave 2.75m ridge 4.15m by photo proportion. FOOTPRINT MAJOR MISMATCH: Overture/OSM polygon 2.5x3.9m is ~57% linear scale; model sculpted at evidence size 4.4x7.4m on footprint centroid/axis, front end (south) inferred, flagged. No generator, no photo textures.",
        texture="clapboard")
