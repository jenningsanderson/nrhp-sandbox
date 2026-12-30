#!/usr/bin/env python3
"""MANUAL bespoke: Cross Ranch Headquarters (96000118) - Biddle Lodge.
Read S7 (all 3 buildings described in detail) + Photos pp.1,3,5,7,9,11,13,15,
17,19,23,25,27,31,33,35 (captions even pp.; lodge SE p.11, south p.13,
N gable p.15, west p.17; cookhouse west p.23; bunkhouse west p.25/east p.27).
Evidence (lodge): two-story log home 18x46ft, 8ft porch wraps entire structure,
gable roof extends over porch = gable-on-hip / dual-pitched, 12in pine logs
flat 3 sides round outside, notched, piece-sur-piece vertical supports ~8ft
o.c., 18ft walls; one 3ft8in entry door midway east side; all windows 5x3ft
sliding 4 panes/sider: east 2 windows 8ft from door sill 3.5ft, each end 1
centred first floor, west 3 evenly spaced, upstairs each gable end 1 centred;
porch posts 6ft o.c.; asphalt shingles (orig wood), concrete foundation.
FOOTPRINT FLAG: single ML polygon 8.0x19.4m matches lodge length incl porch
(62ft=18.9m) but is narrower than porch-inclusive width (34ft=10.4m) and
covers none of cookhouse (18x50ft) / bunkhouse (18x40ft), which have no
joined GERS footprint - they are NOT modeled (placement would be fabricated);
model is Biddle Lodge only, centred on footprint, long axis N-S as polygon,
evidence dimensions override ML width. Heights: wall/eave 5.49m (18ft text),
ridge 8.7m photo proportion; Overture default 5.0m superseded.
Local: u S->N along lodge, v W->E across. Origin = centre.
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
 {'gersId':'59d8f92a-f730-4867-8244-103ac14f91b7','version':4,
  'outline':[[-105.320182,45.0951362],[-105.3202838,45.0951387],[-105.3202921,45.0949637],[-105.3201903,45.0949613],[-105.320182,45.0951362]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "96000118", "59d8f92a-f730-4867-8244-103ac14f91b7"
EU = (0.031, 0.999); EV = (0.999, -0.031); ORIGIN = (0.0, 0.0)
def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0], ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
CU, CV = 7.01, 2.745          # core half-length / half-width (46x18ft)
PU, PV = 9.45, 5.18           # porch-inclusive half extents (+8ft)
EAVE, RIDGE = 5.49, 8.7
YAW = math.atan2(-EU[1], EU[0])
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = (0.0, 0.0)
    faces = {"east": S(-CU, CV, CU, CV), "north": S(CU, CV, CU, -CV),
             "west": S(CU, -CV, -CU, -CV), "south": S(-CU, -CV, -CU, CV)}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)                 # log walls
        B.strip(seg[0], seg[1], 0, 0.4, "trim", 0.06)              # concrete foundation
    # piece-sur-piece vertical supports ~8ft o.c. on long walls + corners
    for name in ("east", "west"):
        seg = faces[name]
        for u in (-6.7, -4.27, -1.83, 0.61, 3.05, 5.49, 6.7):
            t = (u + CU) / (2 * CU) if name == "east" else (CU - u) / (2 * CU)
            B.rect(seg[0], seg[1], t, 0.24, 0.4, EAVE, mat="accent", trim=False, mullions=0)
    def win(seg, t):  # 5x3ft sliding window, sill 3.5ft
        B.rect(seg[0], seg[1], t, 1.52, 1.07, 1.98, mullions=3)
    e, w = faces["east"], faces["west"]
    B.door(e[0], e[1], 0.5, w=1.12, h0=0.35, h1=2.5, transom=False)
    for u in (-2.44, 2.44): win(e, (u + CU) / (2 * CU))
    for u in (-4.6, 0, 4.6): win(w, (CU - u) / (2 * CU))
    for name in ("north", "south"):
        seg = faces[name]
        win(seg, 0.5)                                              # end first-floor
        B.rect(seg[0], seg[1], 0.5, 1.52, 4.35, 5.26, mullions=3)  # gable-end upstairs
        # log gable triangle above end wall
        sgn = 1 if name == "north" else -1
        a, bb, apex = T(sgn * CU, -CV), T(sgn * CU, CV), T(sgn * CU, 0)
        if sgn > 0: g.triangle("wall", P(a, EAVE), P(bb, EAVE), P(apex, RIDGE))
        else: g.triangle("wall", P(bb, EAVE), P(a, EAVE), P(apex, RIDGE))
    # porch deck + posts 6ft o.c. around entire structure
    c = T(0, 0)
    g.box("accent", [c[0], 0.17, -c[1]], [2 * PU, 0.35, 2 * PV], yaw=YAW)
    posts = []
    u = -PU + 0.25
    while u <= PU - 0.2:
        posts += [(u, PV - 0.25), (u, -PV + 0.25)]; u += 1.83
    v = -PV + 0.25 + 1.83
    while v <= PV - 0.2:
        posts += [(PU - 0.25, v), (-PU + 0.25, v)]; v += 1.83
    for (pu, pv) in posts:
        c = T(pu, pv)
        g.box("trim", [c[0], 1.72, -c[1]], [0.16, 2.75, 0.16], yaw=YAW)
    # porch roof: dual-pitch ring, outer eave 3.05m -> core wall 4.4m
    outer = [T(-PU - 0.15, PV + 0.15), T(PU + 0.15, PV + 0.15),
             T(PU + 0.15, -PV - 0.15), T(-PU - 0.15, -PV - 0.15)]
    inner = [T(-CU - 0.1, CV + 0.1), T(CU + 0.1, CV + 0.1),
             T(CU + 0.1, -CV - 0.1), T(-CU - 0.1, -CV - 0.1)]
    for i in range(4):
        j = (i + 1) % 4
        B.roof_quad("roof", (outer[i], 2.95), (outer[j], 2.95),
                    (inner[j], 4.55), (inner[i], 4.55))
    # main gable roof, ridge along u, eaves over core walls
    B.roof_quad("roof", (T(-CU - 0.35, CV + 0.35), EAVE + 0.05),
                (T(CU + 0.35, CV + 0.35), EAVE + 0.05),
                (T(CU + 0.35, 0), RIDGE), (T(-CU - 0.35, 0), RIDGE))
    B.roof_quad("roof", (T(CU + 0.35, -CV - 0.35), EAVE + 0.05),
                (T(-CU - 0.35, -CV - 0.35), EAVE + 0.05),
                (T(-CU - 0.35, 0), RIDGE), (T(CU + 0.35, 0), RIDGE))
    # porch steps at east door
    seg = S(-CU, PV, CU, PV); B.steps(seg[0], seg[1], 0.5, w=1.8, top=0.35, n=2)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Cross Ranch Headquarters", GERS, B,
      [0.42, 0.30, 0.19, 1], [0.32, 0.29, 0.26, 1], [0.20, 0.16, 0.12, 1], EAVE, RIDGE,
      "Manual bespoke Biddle Lodge from S7+Photos pp.11,13,15,17 viewed. 18x46ft piece-sur-piece log core, 18ft walls, 8ft wraparound porch on posts, dual-pitch gable-on-hip roof ridge 8.7m, 5x3ft sliding windows per text. Footprint 8x19.4m narrower than porch-inclusive 10.4x18.9m and excludes cookhouse/bunkhouse (not modeled, flagged). No generator, no photo textures.",
      texture="clapboard")
