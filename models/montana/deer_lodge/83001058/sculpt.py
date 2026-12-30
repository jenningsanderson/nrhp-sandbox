#!/usr/bin/env python3
"""MANUAL bespoke: Barich Block (83001058), Anaconda, 1893.
Read nomination text S7 + Photos p.1 (caption p.2, Oct 1982, straight-on front).
Evidence: 2-story brick/granite commercial, symmetrical tri-partite second-floor
facade, central bay 4 sections w/ brick segmental arch, granite imposts, granite
keystone inscribed 1893, brick centre column; flanking double-hung + narrow
side windows under segmental arches; rock-faced ashlar granite transom bars/
lintels/sills; bollard-shaped granite pinnacles on granite coping at vertical
divisions; small planar segmental pediment in blocking course of central bay
(photo: arched pediment inscribed BLOCK); ground floor altered storefronts,
entrances in original locations; CMU garage addition at rear.
Footprint: OSM rotated rectangle 30.7m long x 14.5m; facade is the 14.5m
SE short edge (photo width:height ~1.5), depth NW. SE long-side corner is
cut in footprint (rear/side notch) - modelled as main block + lower rear
CMU garage, flagged. Manifest height 5.0m (area-default) rejected: 2 tall
stories + parapet/pediment by photo proportion = parapet 8.6, pediment 9.6.
Local: u along facade SW->NE, v inward NW."""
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
 {'gersId':'472e103c-5ece-443b-b1db-cb030ff95815','version':1,
  'outline':[[-112.9522971,46.129647],[-112.9522517,46.1297751],[-112.9526393,46.1298411],[-112.9526847,46.129713],[-112.9523878,46.1296625],[-112.9522971,46.129647]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "83001058", "472e103c-5ece-443b-b1db-cb030ff95815"
EU = (0.241, 0.970); EV = (-0.970, 0.241); ORIGIN = (14.95, -3.65)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
PAR = 8.6
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    U0, U1, V1 = -7.25, 7.25, 25.0
    faces = {"front": S(U0,0,U1,0), "ne": S(U1,0,U1,V1),
             "rear": S(U1,V1,U0,V1), "sw": S(U0,V1,U0,0)}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], PAR if name == "front" else 8.2, "wall")
        B.strip(seg[0], seg[1], 0, 0.4, "trim", 0.05)
    a, bb, c, d = T(U0,0), T(U1,0), T(U1,V1), T(U0,V1)
    g.quad("roof", P(a,8.15), P(bb,8.15), P(c,8.15), P(d,8.15), u=6, v=8, normal=[0,1,0])
    f = faces["front"]; at = lambda u: (u-U0)/(U1-U0)
    # granite coping + blocking course, summer beam band
    B.strip(f[0], f[1], 8.28, PAR, "trim", 0.14)
    B.strip(f[0], f[1], 7.95, 8.12, "trim", 0.08)
    B.strip(f[0], f[1], 3.55, 3.85, "trim", 0.12)
    # pilasters at vertical divisions with granite impost blocks
    for u in (-7.0, -3.55, -1.55, 1.55, 3.55, 7.0):
        B.rect(f[0], f[1], at(u), 0.55, 3.85, 8.28, mat="wall", trim=False, mullions=0)
        B.rect(f[0], f[1], at(u), 0.62, 4.35, 4.72, mat="trim", trim=False, mullions=0)
        B.rect(f[0], f[1], at(u), 0.62, 7.55, 7.92, mat="trim", trim=False, mullions=0)
    # bollard granite pinnacles on coping (taller pair flanking pediment)
    yaw = math.atan2(-EU[1], EU[0])
    for u, h in [(-7.0,9.15),(-3.55,9.0),(-1.55,9.45),(1.55,9.45),(3.55,9.0),(7.0,9.15)]:
        cc = T(u, 0.1)
        g.box("trim", [cc[0], (PAR+h)/2, -cc[1]], [0.42, h-PAR, 0.42], yaw=yaw)
        g.cylinder("trim", [cc[0], h, -cc[1]], 0.20, 0.28, segments=10, radius_top=0.05)
    # central segmental pediment (arched panel above parapet, BLOCK inscription
    # as dark inset panel - lettering not geometry)
    B.arch(f[0], f[1], 0.5, 3.7, PAR-0.05, 9.75, mat="wall")
    B.rect(f[0], f[1], 0.5, 1.7, 8.8, 9.12, mat="accent", trim=False, mullions=0)
    # upper centre pair: tall arched windows under big segmental arch + keystone
    for u in (-0.78, 0.78):
        B.arch(f[0], f[1], at(u), 1.15, 4.95, 7.75)
    B.rect(f[0], f[1], 0.5, 0.34, 7.72, 8.18, mat="trim", trim=False, mullions=0)  # granite keystone 1893
    # inner narrow windows + small fixed transoms (granite transom bars)
    for u in (-2.55, 2.55):
        B.rect(f[0], f[1], at(u), 0.95, 4.95, 6.55, mullions=0)
        B.rect(f[0], f[1], at(u), 0.95, 6.85, 7.45, mullions=0)
        B.rect(f[0], f[1], at(u), 1.25, 6.58, 6.82, mat="trim", trim=False, mullions=0)
    # flanking bays: wide centre + narrow side windows, segmental-arch transom
    for cu in (-5.35, 5.35):
        B.rect(f[0], f[1], at(cu), 1.25, 4.95, 6.55, mullions=0)
        for du in (-1.05, 1.05):
            B.rect(f[0], f[1], at(cu+du), 0.55, 4.95, 6.55, mullions=0)
        B.rect(f[0], f[1], at(cu), 2.9, 6.72, 7.42, mullions=2)
        B.rect(f[0], f[1], at(cu), 3.15, 7.42, 7.68, mat="trim", trim=False, mullions=0)
        B.rect(f[0], f[1], at(cu), 3.1, 6.55, 6.78, mat="trim", trim=False, mullions=0)
    # ground floor: altered storefronts, dark transom band, centre pier,
    # boarded display windows (accent), doors at original locations
    B.rect(f[0], f[1], 0.5, 14.1, 3.02, 3.52, mat="accent", trim=False, mullions=0)
    B.rect(f[0], f[1], 0.5, 0.55, 0.0, 3.55, mat="trim", trim=False, mullions=0)
    for u, w in [(-3.55, 4.9), (5.25, 3.3)]:   # display/boarded storefront glass
        B.rect(f[0], f[1], at(u), w, 0.55, 2.95, mullions=2)
        B.rect(f[0], f[1], at(u), w, 0.12, 0.5, mat="trim", trim=False, mullions=0)
    B.door(f[0], f[1], at(-6.62), w=1.0, h0=0.1, h1=2.75, transom=True)   # 416
    B.door(f[0], f[1], at(0.85), w=1.05, h0=0.1, h1=2.75, transom=True)    # 418
    B.door(f[0], f[1], at(2.35), w=1.25, h0=0.1, h1=2.85, transom=False)
    # side/rear: plain brick, sparse inferred windows; rear CMU garage addition
    for name in ("ne", "sw"):
        seg = faces[name]
        for t in (0.22, 0.45, 0.68):
            B.rect(seg[0], seg[1], t, 1.05, 5.0, 6.9, mullions=0)
            B.rect(seg[0], seg[1], t, 1.05, 1.1, 2.9, mullions=0)
    r = faces["rear"]
    for t in (0.25, 0.5, 0.75):
        B.rect(r[0], r[1], t, 1.05, 5.0, 6.9, mullions=0)
    # lower rear garage (CMU, trim-grey) v 25..29.5, narrower
    for seg in [S(-5.5,25,-5.5,29.5), S(-5.5,29.5,5.5,29.5), S(5.5,29.5,5.5,25)]:
        B.wall(seg[0], seg[1], 3.4, "trim")
    a, bb, c, d = T(-5.5,25), T(5.5,25), T(5.5,29.5), T(-5.5,29.5)
    g.quad("roof", P(a,3.4), P(bb,3.4), P(c,3.4), P(d,3.4), u=4, v=2, normal=[0,1,0])
    B.rect(S(-5.5,29.5,5.5,29.5)[0], S(-5.5,29.5,5.5,29.5)[1], 0.5, 3.2, 0.1, 2.6,
           mat="accent", trim=False, mullions=0)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Barich Block", GERS, B,
        [0.52,0.30,0.24,1], [0.35,0.33,0.31,1], [0.16,0.18,0.20,1], PAR, 9.75,
        "Manual bespoke from nomination text S7 + Photos p.1 viewed. Tri-partite brick/granite facade on 14.5m SE short edge of OSM footprint, central segmental arch+keystone, bollard granite pinnacles, segmental pediment, altered storefronts, rear CMU garage. Parapet 8.6m/pediment 9.75m by photo proportion (manifest 5.0m area-default rejected, flagged). No generator, no photo textures.",
        texture="brick")
