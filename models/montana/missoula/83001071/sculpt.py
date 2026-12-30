#!/usr/bin/env python3
"""MANUAL bespoke: Belmont Hotel (83001071), Missoula, ca.1913.
Read nomination S7 + Photos pp.1,3,5 (captions 2,4,6). Evidence: 3-story
masonry/wood-frame, flat roof, west front facade two-bay arrangement with
thickened central division / narrow stair entry, upper bays of paired
windows with masonry divisions + inset spandrel panels, blind-arcade
corbelled brick cornice, salmon face brick front (running bond), side/rear
segmental-arch windows in redder common brick, ground storefronts altered.
Photo p.3 (west front): 4 paired window groups (2 per bay), central stair
door, raised corner piers; Victoria Hotel (1917, NOT nominated) is the
extra paired bay at right/south. Photo p.1: NW corner, north side 1 window
per upper floor near front then blank wall, half-timber ground-floor
remodel wrapping north bay. Photo p.5 ca.1915 night view, pre-Victoria.
FOOTPRINT FLAG (MAJOR): Overture polygon front edge 17.7m matches photo,
but depth is 41m ENE - merged block/rear buildings; north photo shows a
short side elevation. Model = Belmont only, 17.7 x 16m from front edge,
rest of polygon left empty. Height: Overture ML 6.31m rejected (cannot
hold 3 tall stories); parapet 10.6m / piers 11.1m by photo proportion.
Local: u ENE (depth, front u=-20.6), v NNE (front width, south -8.8).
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
 {'gersId':'c6ce9672-b73f-4a20-bef4-2e6747706a05','version':2,
  'outline':[[-113.9922861,46.8736184],[-113.9927819,46.8737637],[-113.9928012,46.8737331],[-113.9928426,46.8736679],[-113.9928732,46.8736197],[-113.9923801,46.8734726],[-113.9923391,46.8735362],[-113.9922861,46.8736184]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "83001071", "c6ce9672-b73f-4a20-bef4-2e6747706a05"
EU = (0.9205, -0.3907); EV = (0.3907, 0.9205)
def T(u, v): return [u*EU[0] + v*EV[0], u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U0, U1, V0, V1 = -20.6, -4.6, -8.8, 8.8
PARAPET = 10.6

def build():
    pts, _ = footprint(GERS)
    B = Builder([T(U0, V0), T(U1, V0), T(U1, V1), T(U0, V1)])
    B.c = tuple(T((U0+U1)/2, 0)); g = B.g
    faces = {"front": S(U0, V0, U0, V1), "north": S(U0, V1, U1, V1),
             "rear": S(U1, V1, U1, V0), "south": S(U1, V0, U0, V0)}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], PARAPET, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.05)
        B.strip(seg[0], seg[1], 3.95, 4.2, "wall", 0.12)   # storefront string course
    # flat roof slab + stair skylight (text: large skylight over stair)
    a, b, c, d = T(U0, V0), T(U0, V1), T(U1, V1), T(U1, V0)
    g.quad("roof", P(a, 10.15), P(b, 10.15), P(c, 10.15), P(d, 10.15), u=5, v=5, normal=[0, 1, 0])
    ctr = T(-14, 0); yaw = math.atan2(-EU[1], EU[0])
    g.box("accent", [ctr[0], 10.55, -ctr[1]], [4.5, 0.45, 2.2], yaw=yaw)
    # blind-arcade corbelled cornice: stepped strips + small arch row, front+north
    for name in ("front", "north"):
        seg = faces[name]
        for h0, h1, off in [(9.55, 9.8, 0.14), (9.8, 10.25, 0.26), (10.25, PARAPET, 0.18)]:
            B.strip(seg[0], seg[1], h0, h1, "wall", off)
        n = 30 if name == "front" else 26
        for i in range(n):
            B.arch(seg[0], seg[1], (i+0.5)/n, 0.42, 9.72, 10.3, mat="accent")
    for name in ("rear", "south"):
        B.strip(faces[name][0], faces[name][1], 9.9, 10.25, "wall", 0.16)
    # raised corner piers (photo p.1/p.3)
    for (u, v) in [(U0, V0), (U0, V1), (U1, V1)]:
        c = T(u, v)
        g.box("wall", [c[0], (PARAPET+11.1)/2, -c[1]], [0.85, 11.1-PARAPET+0.3, 0.85], yaw=yaw)
        g.box("trim", [c[0], 11.12, -c[1]], [1.0, 0.14, 1.0], yaw=yaw)
    f = faces["front"]
    def at(v): return (v - V0) / (V1 - V0)
    # front pilasters: corners + thickened central division
    for v, w in [(-8.35, 0.9), (0, 1.5), (8.35, 0.9)]:
        B.rect(f[0], f[1], at(v), w, 0.5, 9.55, mat="wall", trim=False, mullions=0)
    # upper floors: 4 paired groups, masonry division, spandrel panel between floors
    for v in (-6.3, -3.1, 3.1, 6.3):
        for h0, h1 in [(4.75, 6.85), (7.55, 9.35)]:
            for dv in (-0.55, 0.55):
                B.rect(f[0], f[1], at(v+dv), 0.85, h0, h1, mullions=0)
            B.rect(f[0], f[1], at(v), 0.34, h0, h1, mat="wall", trim=False, mullions=0)
        B.rect(f[0], f[1], at(v), 2.3, 6.95, 7.45, mat="wall", trim=True, mullions=0)  # spandrel
    # ground: altered storefronts, central narrow stair entry
    for v in (-4.7, 4.7):
        B.rect(f[0], f[1], at(v), 6.4, 0.55, 3.15, mullions=3)
        B.rect(f[0], f[1], at(v), 6.4, 3.25, 3.9, mat="trim", trim=False, mullions=4)
    B.door(f[0], f[1], at(0), w=1.25, h0=0.15, h1=2.95, double=False, transom=True)
    B.steps(f[0], f[1], at(0), w=1.8, top=0.28, n=2)
    # half-timber remodel panel, north ground bay (photo p.1) - diagonal braces
    B.rect(f[0], f[1], at(4.7), 6.4, 2.35, 3.9, mat="trim", trim=False, mullions=0)
    for v0, v1 in [(2.2, 4.7), (4.7, 7.2)]:
        B.poly(f[0], f[1], at((v0+v1)/2), v1-v0, [(-.5, 2.35), (.5, 3.9), (.42, 3.9), (-.5, 2.7)], "accent", 0.10)
        B.poly(f[0], f[1], at((v0+v1)/2), v1-v0, [(-.5, 3.9), (.5, 2.35), (.5, 2.7), (-.42, 3.9)], "accent", 0.10)
    # north side: one segmental window/floor near front, blank to rear (photo p.1)
    nn = faces["north"]
    def atu(u): return (u - U0) / (U1 - U0)
    for h0, h1 in [(4.75, 6.9), (7.55, 9.4)]:
        B.arch(nn[0], nn[1], atu(-18.2), 1.1, h0, h1)
    B.rect(nn[0], nn[1], atu(-17.6), 5.2, 0.55, 3.15, mullions=2)  # half-timber storefront wrap
    B.rect(nn[0], nn[1], atu(-17.6), 5.2, 3.25, 3.9, mat="trim", trim=False, mullions=3)
    # rear: segmental-arch windows (text), inferred regular grid
    r = faces["rear"]
    for v in (-6.3, -3.1, 3.1, 6.3):
        for h0, h1 in [(1.0, 3.2), (4.75, 6.9), (7.55, 9.4)]:
            B.arch(r[0], r[1], (V1-v)/(V1-V0), 1.1, h0, h1)
    B.door(r[0], r[1], 0.5, w=1.1, h0=0.15, h1=2.7, transom=False)
    # south party wall (Victoria against front portion): windows only to rear
    s = faces["south"]
    for u in (-10.5, -7.5):
        for h0, h1 in [(4.75, 6.9), (7.55, 9.4)]:
            B.arch(s[0], s[1], 1-atu(u), 1.1, h0, h1)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Belmont Hotel", GERS, B,
        [0.72, 0.45, 0.35, 1], [0.30, 0.28, 0.26, 1], [0.16, 0.20, 0.22, 1],
        PARAPET, 11.1,
        "Manual bespoke from S7+Photos pp.1,3,5 viewed. Salmon brick, flat roof, "
        "blind-arcade corbel cornice, 2-bay paired-window west front, central stair "
        "entry, half-timber ground remodel, corner piers 11.1m, parapet 10.6m by "
        "photo proportion (Overture ML 6.31m rejected, flagged). Footprint 41m deep "
        "merged block - model is 17.7x16m Belmont only at front edge (major mismatch "
        "flagged); Victoria Hotel south not modeled. No generator, no photo textures.",
        texture="brick")

# --- county-package candidate tail (Montana redo group D, 2026-12-29) ---
# Legacy bespoke script above writes its final model to a legacy path
# (by-gers/<GERS>/model.gltf, county models-by-gers/<GERS>.gltf, or
# public/models/montana/<REF>.gltf). pipeline.county_package's legacy
# adapter looks for candidate.gltf beside sculpt.py first; without it, it
# either fails or silently packages the alphabetically-first county
# models-by-gers/*.gltf (another building's model -- observed in Madison:
# 86002933 packaged 85003380's geometry). Copy THIS building's freshest
# just-written model to candidate.gltf. Geometry/evidence unchanged;
# stages remain honestly legacy single-stage (builder labels 3/4/5).
def _county_package_candidate():
    import shutil as _sh, time as _time
    from pathlib import Path as _P
    _here = _P(__file__).resolve().parent
    _repo = next(q for q in _here.parents if (q / "pipeline/sculpt_lib.py").exists())
    _cands = [
        _repo / "models/montana/by-gers/c6ce9672-b73f-4a20-bef4-2e6747706a05/model.gltf",
        _here.parent / "models-by-gers/c6ce9672-b73f-4a20-bef4-2e6747706a05.gltf",
        _repo / "public/models/montana/83001071.gltf",
        _here / "model.gltf",
        _here / "83001071.gltf",
        _here / "c6ce9672-b73f-4a20-bef4-2e6747706a05.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 83001071 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 83001071 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
