#!/usr/bin/env python3
"""MANUAL bespoke: Bowman Lake Patrol Cabin (86000340), 1934, Glacier NP.
Read nomination + 1995 addendum + Photos pp.1,3,5 (captions 2,4,6; p.1
exterior 1981, pp.3,5 interior stove/cupboard). Evidence: typical log
snowshoe/patrol cabin, gable roof extension creates front porch; logs
reverse saddle-notched w/ full sapling chinking, locally harvested;
nine log purlins supporting sheet-metal gable roof, vertical log supports
+ collar beam in gable end of extended porch; rock foundation. Addendum:
small multi-light windows significant, pair of six-light windows along
north wall, doors generally vertical-plank cross-braced, open ceiling
exposing purlins. Photo p.1: oblique front, log side wall at left, deep
open porch on heavy log posts, exposed purlin ends across front gable,
antlers mounted in gable, picnic table under porch (furnishing, not
modeled), steep sheet-metal roof.
FOOTPRINT FLAG (MAJOR): Overture/OSM rectangle 13.0x10.8m is far larger
than a patrol cabin (photo door/post proportions give ~5.2m width, ~8.8m
incl. porch). Evidence-sized cabin centred in footprint, oriented along
its E-W long axis, porch at E gable end (orientation inferred - no
direction caption; north wall windows placed on N long side per addendum).
Heights: manifest area-default 5.0/7.13 rejected; eave 2.7, ridge 4.65
by photo proportion.
Local: u W->E, v S->N. Origin footprint centre.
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
 {'gersId':'047b89eb-a3e0-4111-8624-8c9366c8964b','version':1,
  'outline':[[-114.1929494,48.8277169],[-114.1929432,48.8276194],[-114.1927659,48.8276243],[-114.1927721,48.8277219],[-114.1929494,48.8277169]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86000340", "047b89eb-a3e0-4111-8624-8c9366c8964b"
EU = (0.999, 0.042); EV = (-0.042, 0.999)
def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 2.7, 4.65
U0, U1, V0, V1 = -4.3, 1.7, -2.6, 2.6   # cabin box; porch U1..4.5
PU = 4.5
def build():
    pts, b = footprint(GERS); B = Builder(pts); B.c = T(0.1, 0); g = B.g
    def box_uv(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0 + u1) / 2, (v0 + v1) / 2)
        g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [u1 - u0, h1 - h0, v1 - v0],
              yaw=math.atan2(-EU[1], EU[0]))
    def tube(p1, p2, r, mat="wall", seg=9):
        a = [T(p1[0], p1[1])[0], p1[2], -T(p1[0], p1[1])[1]]
        bb = [T(p2[0], p2[1])[0], p2[2], -T(p2[0], p2[1])[1]]
        d = [bb[i] - a[i] for i in range(3)]; L = math.sqrt(sum(x * x for x in d))
        d = [x / L for x in d]
        ref = [0, 1, 0] if abs(d[1]) < 0.9 else [1, 0, 0]
        n1 = [d[1] * ref[2] - d[2] * ref[1], d[2] * ref[0] - d[0] * ref[2], d[0] * ref[1] - d[1] * ref[0]]
        l1 = math.sqrt(sum(x * x for x in n1)); n1 = [x / l1 for x in n1]
        n2 = [d[1] * n1[2] - d[2] * n1[1], d[2] * n1[0] - d[0] * n1[2], d[0] * n1[1] - d[1] * n1[0]]
        ring = []
        for base in (a, bb):
            ring.append([[base[i] + r * (math.cos(2 * math.pi * k / seg) * n1[i] +
                                         math.sin(2 * math.pi * k / seg) * n2[i]) for i in range(3)]
                         for k in range(seg)])
        for k in range(seg):
            g.quad(mat, ring[0][k], ring[0][(k + 1) % seg], ring[1][(k + 1) % seg], ring[1][k])
        for base, rr in [(a, ring[0]), (bb, ring[1])]:
            for k in range(seg):
                g.triangle(mat, base, rr[k], rr[(k + 1) % seg])
    def poly_uv(mat, lst):
        p3 = [P(T(u, v), h) for u, v, h in lst]
        for i in range(1, len(p3) - 1):
            g.triangle(mat, p3[0], p3[i], p3[i + 1])
    def rq(mat, a, b_, c, d):
        g.quad(mat, P(T(a[0], a[1]), a[2]), P(T(b_[0], b_[1]), b_[2]),
               P(T(c[0], c[1]), c[2]), P(T(d[0], d[1]), d[2]), u=5, v=2)
    # dark core + rock foundation
    box_uv("accent", U0, U1, V0, V1, 0.3, EAVE)
    box_uv("roof", U0 - 0.18, U1 + 0.18, V0 - 0.18, V1 + 0.18, 0, 0.38)
    box_uv("wall", U1, PU, V0 - 0.1, V1 + 0.1, 0, 0.22)  # porch stone/deck base
    # stacked log walls w/ protruding saddle-notch corner ends, sapling chink lines
    rows = [0.52 + 0.27 * i for i in range(9)]
    for i, h in enumerate(rows):
        ext = 0.34 if i % 2 == 0 else 0.12
        tube((U0 - ext, V0, h), (U1 + (0.12 if i % 2 == 0 else 0.34), V0, h), 0.145)
        tube((U0 - ext, V1, h), (U1 + (0.12 if i % 2 == 0 else 0.34), V1, h), 0.145)
        tube((U0, V0 - (0.12 if i % 2 == 0 else 0.34), h), (U0, V1 + (0.12 if i % 2 == 0 else 0.34), h), 0.145)
        tube((U1, V0 - (0.34 if i % 2 == 0 else 0.12), h), (U1, V1 + (0.34 if i % 2 == 0 else 0.12), h), 0.145)
    # gable triangles (log) rear + cabin front under porch
    for u in (U0, U1):
        poly_uv("wall", [(u, V0, EAVE), (u, V1, EAVE), (u, 0, RIDGE - 0.12)])
        for k in range(4):
            vv = 2.05 - k * 0.52; hh = EAVE + 0.3 + k * 0.42
            tube((u, -vv, hh), (u, vv, hh), 0.12)
    # sheet-metal gable roof extended over porch, big overhangs
    rq("roof", (U0 - 0.55, V0 - 0.55, EAVE + 0.12), (PU + 0.45, V0 - 0.55, EAVE + 0.12),
       (PU + 0.45, 0, RIDGE + 0.18), (U0 - 0.55, 0, RIDGE + 0.18))
    rq("roof", (PU + 0.45, V1 + 0.55, EAVE + 0.12), (U0 - 0.55, V1 + 0.55, EAVE + 0.12),
       (U0 - 0.55, 0, RIDGE + 0.18), (PU + 0.45, 0, RIDGE + 0.18))
    for u in (-3.6, -2.2, -0.8, 0.6, 2.0, 3.4):  # standing seams up the slopes
        tube((u, V0 - 0.52, EAVE + 0.16), (u, 0, RIDGE + 0.22), 0.032, mat="accent", seg=6)
        tube((u, V1 + 0.52, EAVE + 0.16), (u, 0, RIDGE + 0.22), 0.032, mat="accent", seg=6)
    # nine log purlins under roof, ends protruding at porch gable
    for k in range(9):
        v = -2.6 + k * 0.65
        hh = RIDGE - 0.08 - abs(v) / 2.6 * (RIDGE - EAVE - 0.05)
        tube((U0 - 0.35, v, hh), (PU + 0.38, v, hh), 0.105)
    # porch: heavy log posts, collar beam, vertical gable supports
    for v in (V0 + 0.25, V1 - 0.25):
        tube((PU - 0.25, v, 0.15), (PU - 0.25, v, EAVE + 0.25), 0.19)
    tube((PU - 0.25, V0 + 0.1, EAVE + 0.18), (PU - 0.25, V1 - 0.1, EAVE + 0.18), 0.16)  # collar/beam
    for v in (-1.3, 0, 1.3):
        hh = RIDGE - 0.15 - abs(v) / 2.6 * (RIDGE - EAVE)
        tube((PU - 0.25, v, EAVE + 0.18), (PU - 0.25, v, hh), 0.11)
    # side porch rails (log)
    for v in (V0 + 0.25, V1 - 0.25):
        tube((U1 + 0.2, v, 1.0), (PU - 0.25, v, 1.0), 0.07)
    poly_uv("accent", [(PU - 0.42, V0 + 0.15, EAVE + 0.1), (PU - 0.42, V1 - 0.15, EAVE + 0.1), (PU - 0.42, 0, RIDGE - 0.05)])  # shadowed open gable
    # antlers mounted in front gable (photo)
    for sgn in (-1, 1):
        tube((PU + 0.05, 0, 3.55), (PU + 0.05, sgn * 0.55, 4.15), 0.045, mat="trim", seg=6)
        tube((PU + 0.05, sgn * 0.3, 3.88), (PU + 0.05, sgn * 0.62, 4.02), 0.035, mat="trim", seg=6)
        tube((PU + 0.05, sgn * 0.48, 4.05), (PU + 0.05, sgn * 0.5, 4.42), 0.03, mat="trim", seg=6)
        tube((PU + 0.05, sgn * 0.16, 3.72), (PU + 0.05, sgn * 0.42, 3.68), 0.03, mat="trim", seg=6)
    # cabin front under porch: vertical-plank cross-braced door + window
    front = S(U1, V1, U1, V0)
    B.poly(front[0], front[1], (V1 - (-0.9)) / (V1 - V0), 1.02,
           [(-.5, 0.3), (.5, 0.3), (.5, 2.35), (-.5, 2.35)], "accent", 0.2)
    for v_off in (-0.32, 0, 0.32):
        B.poly(front[0], front[1], (V1 - (-0.9 + v_off)) / (V1 - V0), 0.05,
               [(-.5, 0.34), (.5, 0.34), (.5, 2.31), (-.5, 2.31)], "trim", 0.22)
    for h in (0.65, 1.95):
        B.poly(front[0], front[1], (V1 - (-0.9)) / (V1 - V0), 0.95,
               [(-.5, h), (.5, h), (.5, h + .16), (-.5, h + .16)], "wall", 0.23)
    B.rect(front[0], front[1], (V1 - 1.15) / (V1 - V0), 0.95, 1.15, 2.15, mullions=2)
    # north wall pair of six-light windows (addendum); south + rear small windows
    north = S(U1, V1, U0, V1); south = S(U0, V0, U1, V0); rear = S(U0, V0, U0, V1)
    for u in (-2.6, -1.35):
        B.rect(north[0], north[1], (U1 - u) / (U1 - U0), 0.95, 1.2, 2.2, mullions=2)
    B.rect(south[0], south[1], 0.42, 0.95, 1.2, 2.2, mullions=2)
    B.rect(rear[0], rear[1], 0.5, 0.8, 1.35, 2.2, mullions=1)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Bowman Lake Patrol Cabin", GERS, B,
      [0.50, 0.37, 0.25, 1], [0.40, 0.41, 0.40, 1], [0.16, 0.13, 0.10, 1], EAVE, RIDGE + 0.18,
      "Manual bespoke from nomination+addendum+Photos pp.1,3,5 viewed. Log snowshoe cabin: stacked saddle-notched logs, rock foundation, steep sheet-metal gable extended over deep front porch on heavy log posts, nine purlins w/ protruding ends, collar beam + vertical gable supports, antlers in gable, plank door, six-light north windows. Footprint 13.0x10.8m oversized: evidence-sized 8.8x5.2m cabin centred in it (major mismatch flagged); manifest heights rejected. No generator, no photo textures.",
      texture="clapboard")
