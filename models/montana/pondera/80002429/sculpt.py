#!/usr/bin/env python3
"""MANUAL bespoke: Conrad City Hall (80002429), 1916.
Read S7 + Photos pp.1,3,5 (captions pp.2,4,6: front south, side east,
rear looking southeast).
Evidence: frame w/ brick veneer, light tan fired brick, darker brick ornament
(pilaster bases/capitals, window arch keystones, cornice, decorative insets
between windows, dark sills), raised pilasters ~12ft o.c. separating facade
into bays, first-floor wood sash double-hung w/ mullions, second-story arched
wood sash w/ mullions (auditorium), front doors flat dark-brick arch + keystone,
police lean-to at back, aluminum front doors + signage (photo era).
Photos: 3-bay south front, 3 huge arched auditorium windows, stepped/raised
central parapet panel, flat roof behind parapet, long east side w/ tall narrow
upper windows, plain rear w/ cinderblock lean-to.
FOOTPRINT FLAG (MAJOR): Overture ML polygon 53x41m bbox is a merged block of
several downtown buildings, not city hall. Model = evidence form only:
11.5m front (3 bays at 12ft pilaster spacing + corners) x 23m deep (photo
side/front ratio ~2), centred on footprint centroid, front parallel to the
polygon's long SSW street edge, facing SSW (caption: south), east side to ESE.
Heights: front parapet 8.6m, central panel 9.05m by photo proportion (two tall
stories, auditorium arches); Overture ML 5.65m rejected as merged-block value.
Local: u W->E along front, v inward NNE. Origin = front centre.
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
 {'gersId':'cdbbaac3-ddc5-4d6b-ad9a-d8b80de806f2','version':4,
  'outline':[[-111.9480929,48.1696197],[-111.9481791,48.1694435],[-111.9475973,48.1693168],[-111.9474613,48.1695949],[-111.9476188,48.1696292],[-111.9476679,48.169529],[-111.9477454,48.1695458],[-111.9476909,48.1696574],[-111.9478242,48.1696864],[-111.9478796,48.1695732],[-111.9480929,48.1696197]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "80002429", "cdbbaac3-ddc5-4d6b-ad9a-d8b80de806f2"
EU = (0.955, -0.297); EV = (0.297, 0.955); ORIGIN = (-3.4, -11.0)
def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0], ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U, D, PARAPET, TOTAL = 5.75, 23.0, 8.6, 9.05
YAW = math.atan2(-EU[1], EU[0])
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = tuple(T(0, D / 2))
    faces = {"front": S(-U, 0, U, 0), "east": S(U, 0, U, D),
             "rear": S(U, D, -U, D), "west": S(-U, D, -U, 0)}
    for name, seg in faces.items():
        h = PARAPET if name == "front" else 8.25
        B.wall(seg[0], seg[1], h, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.5, "accent", 0.06)            # dark base
        B.strip(seg[0], seg[1], 3.85, 4.1, "accent", 0.08)         # floor band
        B.strip(seg[0], seg[1], 7.85, 8.25, "accent", 0.14)        # dark cornice
    # flat roof slab behind parapet
    c = [T(-U, 0), T(U, 0), T(U, D), T(-U, D)]
    g.quad("roof", P(c[0], 8.05), P(c[1], 8.05), P(c[2], 8.05), P(c[3], 8.05),
           u=4, v=8, normal=[0, 1, 0])
    f = faces["front"]
    def at(u): return (u + U) / (2 * U)
    # raised pilasters at 12ft o.c.: corners + bay dividers, dark base/capital
    for u in (-5.45, -1.83, 1.83, 5.45):
        B.rect(f[0], f[1], at(u), 0.72, 0.5, 7.85, mat="wall", trim=False, mullions=0)
        B.rect(f[0], f[1], at(u), 0.85, 0.5, 1.05, mat="accent", trim=False, mullions=0)
        B.rect(f[0], f[1], at(u), 0.85, 7.3, 7.85, mat="accent", trim=False, mullions=0)
    # 3 huge arched auditorium windows + dark keystones + insets between
    for u in (-3.66, 0, 3.66):
        B.arch(f[0], f[1], at(u), 2.45, 4.35, 7.65, keystone=True)
        B.rect(f[0], f[1], at(u), 0.08, 4.35, 7.2, mat="trim", trim=False, mullions=0)
        B.rect(f[0], f[1], at(u), 2.25, 5.9, 5.98, mat="trim", trim=False, mullions=0)
    for u in (-1.83, 1.83):
        B.rect(f[0], f[1], at(u), 0.5, 5.2, 6.9, mat="accent", trim=False, mullions=0)
    # ground floor: paired sash windows in flank bays, centre doors+sign
    for u in (-3.66, 3.66):
        B.rect(f[0], f[1], at(u), 2.3, 0.95, 3.45, mullions=3)
        B.rect(f[0], f[1], at(u), 2.5, 0.78, 0.92, mat="accent", trim=False, mullions=0)
    B.door(f[0], f[1], 0.5, w=1.9, h0=0.15, h1=3.0, double=True, transom=True)
    B.rect(f[0], f[1], 0.5, 2.2, 3.62, 3.95, mat="trim", trim=False, mullions=0)  # sign panel
    B.rect(f[0], f[1], 0.5, 0.3, 3.45, 3.85, mat="accent", trim=False, mullions=0)  # keystone
    B.steps(f[0], f[1], 0.5, w=2.6, top=0.3, n=2)
    # raised central parapet panel + stepped shoulders (photo p.1)
    for u, w, h in ((0, 4.6, TOTAL), (-4.4, 2.2, 8.85), (4.4, 2.2, 8.85)):
        seg = S(u - w / 2, -0.1, u + w / 2, -0.1)
        B.wall(seg[0], seg[1], h, "wall", PARAPET - 0.05, 0)
        B.strip(seg[0], seg[1], h - 0.22, h, "accent", 0.07)
    B.rect(f[0], f[1], 0.5, 2.6, 8.68, 8.95, mat="accent", trim=False, mullions=0)
    # east side (photo p.5): tall narrow upper arches, ground sash, pilaster strips
    e = faces["east"]
    for v in (3.2, 6.6, 10.0, 13.4, 16.8, 20.2):
        B.arch(e[0], e[1], v / D, 1.05, 4.5, 7.45)
        B.rect(e[0], e[1], v / D, 1.15, 1.0, 3.3, mullions=1)
    for v in (1.4, 8.3, 15.1, 21.9):
        B.rect(e[0], e[1], v / D, 0.55, 0.5, 7.85, mat="wall", trim=False, mullions=0)
    # west side: plainer, fewer windows (adjacent building in photo p.1)
    w = faces["west"]
    for v in (5.0, 11.5, 18.0):
        t = 1 - v / D
        B.arch(w[0], w[1], t, 1.05, 4.5, 7.3)
        B.rect(w[0], w[1], t, 1.1, 1.0, 3.2, mullions=1)
    # rear: plain windows + door; police lean-to (cinderblock, photo p.3)
    r = faces["rear"]
    for u in (-3.8, 0, 3.8):
        B.rect(r[0], r[1], (U - u) / (2 * U), 1.1, 4.8, 7.2, mullions=1)
        B.rect(r[0], r[1], (U - u) / (2 * U), 1.1, 1.0, 3.1, mullions=1)
    B.door(r[0], r[1], 0.72, w=1.05, h0=0.15, h1=2.6, transom=False)
    # lean-to box against rear-east, shed roof
    c = T(2.6, D + 1.7)
    g.box("trim", [c[0], 1.5, -c[1]], [5.6, 3.0, 3.4], yaw=YAW)
    a, bb = T(-0.2, D + 3.55), T(5.4, D + 3.55)
    a2, b2 = T(-0.2, D - 0.1), T(5.4, D - 0.1)
    B.roof_quad("roof", (a, 3.05), (bb, 3.05), (b2, 3.65), (a2, 3.65))
    seg = S(0.6, D + 3.42, 4.6, D + 3.42)
    B.rect(seg[0], seg[1], 0.3, 1.0, 1.1, 2.4, mullions=1)
    B.door(seg[0], seg[1], 0.78, w=0.95, h0=0.1, h1=2.3, transom=False)
    # small chimney behind parapet (photo p.3)
    c = T(-3.8, D - 3.0)
    g.box("wall", [c[0], 8.7, -c[1]], [0.8, 1.5, 0.8], yaw=YAW)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Conrad City Hall", GERS, B,
      [0.74, 0.58, 0.40, 1], [0.36, 0.34, 0.32, 1], [0.38, 0.24, 0.16, 1], PARAPET, TOTAL,
      "Manual bespoke from S7+Photos pp.1,3,5 viewed. Light tan brick, dark-brick pilasters/insets/keystones, 3 arched auditorium windows, flat roof, parapet 8.6m central panel 9.05m photo proportion. MAJOR footprint mismatch: ML polygon is merged downtown block; model is evidence form 11.5x23m centred on centroid, front SSW. No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/cdbbaac3-ddc5-4d6b-ad9a-d8b80de806f2/model.gltf",
        _here.parent / "models-by-gers/cdbbaac3-ddc5-4d6b-ad9a-d8b80de806f2.gltf",
        _repo / "public/models/montana/80002429.gltf",
        _here / "model.gltf",
        _here / "80002429.gltf",
        _here / "cdbbaac3-ddc5-4d6b-ad9a-d8b80de806f2.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 80002429 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 80002429 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
