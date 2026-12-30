#!/usr/bin/env python3
"""MANUAL bespoke: Milwaukee Railroad Depot, Alberton (96001603), 1908.
Read nomination S7 + Photos pp.1,3,5,7 (captions p.2 'looking northeast',
p.4 'looking southeast'). Evidence: single-story rectangular depot, three
entry bays to the north with central bay gabled, projecting bay on south
wall beneath eave extension, clapboard + board-and-batten gable ends,
vertical beaded tongue-and-groove lower one-third wall panel, half-light
panelled doors with three-light transoms, freight door east-south wall and
east gable end with four-light transom, concrete foundation, gable roof
black asphalt shingles, decorative knee braces beneath eaves, three
interior brick chimneys, painted light grey / dark grey trim / bright
red-orange lower panels, 2-over-2 hung windows, broad projecting eaves.
Photos: p.1 south+west gable (2 windows, projecting bay, platform),
p.3 north+east gable, p.5/p.7 north elevation with central gabled entry.
Footprint 39.0x10.7m rotated NW-SE rectangle fits the depot; north facade
is the NE long edge (Railroad Ave side), south is trackside. Heights by
photo proportion: eave 3.8m, ridge 6.9m (Overture ML height 4.37m is
between eave and ridge; generator total 9.17m rejected as too tall).
Local: u west->east along depot, v south->north.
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
 {'gersId':'0cbc9038-483b-4c81-b503-a0d76c00ea49','version':2,
  'outline':[[-114.4760663,47.0022941],[-114.4760153,47.002385],[-114.4764957,47.0025101],[-114.4765467,47.0024192],[-114.4760663,47.0022941]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "96001603", "0cbc9038-483b-4c81-b503-a0d76c00ea49"
EAVE, RIDGE = 3.8, 6.9

def build():
    pts, b = footprint(GERS)
    wm = [(pts[2][i] + pts[3][i]) / 2 for i in range(2)]
    em = [(pts[0][i] + pts[1][i]) / 2 for i in range(2)]
    L = math.hypot(em[0] - wm[0], em[1] - wm[1])
    EU = ((em[0] - wm[0]) / L, (em[1] - wm[1]) / L)
    EV = (-EU[1], EU[0])  # toward north facade
    W = math.hypot(pts[1][0] - pts[0][0], pts[1][1] - pts[0][1])
    def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
    def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    rect = [T(-L/2, -W/2), T(L/2, -W/2), T(L/2, W/2), T(-L/2, W/2)]
    B = Builder(rect); g = B.g
    faces = {"south": S(-L/2, -W/2, L/2, -W/2), "north": S(L/2, W/2, -L/2, W/2),
             "west": S(-L/2, W/2, -L/2, -W/2), "east": S(L/2, -W/2, L/2, W/2)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 1.15, "accent", 0.06)      # red-orange lower panel
        B.strip(seg[0], seg[1], 1.15, 1.32, "roof", 0.09)     # dark grey trim rail
        B.strip(seg[0], seg[1], 3.32, EAVE, "wall", 0.05)     # frieze band
        B.strip(seg[0], seg[1], 0, 0.28, "trim", 0.10)        # concrete foundation
    # gable roof, broad projecting eaves
    ov, eov = 0.95, 0.95
    for sgn in (-1, 1):
        B.roof_quad("roof", (T(-L/2-eov, sgn*(W/2+ov)), EAVE+0.12),
                    (T(L/2+eov, sgn*(W/2+ov)), EAVE+0.12),
                    (T(L/2+eov, 0), RIDGE), (T(-L/2-eov, 0), RIDGE))
    for u in (-L/2, L/2):  # board-and-batten gable ends (dark)
        g.triangle("roof", P(T(u, -W/2), EAVE), P(T(u, W/2), EAVE), P(T(u, 0), RIDGE))
        seg = faces["west" if u < 0 else "east"]
        for t in (0.2, 0.35, 0.5, 0.65, 0.8):  # batten strips
            B.rect(seg[0], seg[1], t, 0.09, EAVE, EAVE + 1.5, mat="wall", trim=False, mullions=0)
    # knee braces beneath eaves, both long sides
    for name in ("north", "south"):
        seg = faces[name]
        for i in range(13):
            t = (i + 0.5) / 13
            B.poly(seg[0], seg[1], t, 1.05,
                   [(-0.5, 3.18), (-0.28, 3.18), (0.5, 3.92), (0.28, 3.92)], "roof", 0.16)
    def at(u): return (u + L/2) / L
    def atn(u): return (L/2 - u) / L  # north segment runs east->west
    # north facade: three entry bays, central gabled vestibule
    n = faces["north"]
    for u in (-13.0, 13.0):
        B.door(n[0], n[1], atn(u), w=1.15, h0=0.28, h1=2.75)
        B.rect(n[0], n[1], atn(u), 1.05, 0.32, 2.7, mat="roof", trim=False, mullions=0)
        B.steps(n[0], n[1], atn(u), w=1.8, top=0.28, n=2)
    for u in (-17.2, -15.6, -9.6, -6.2, -3.0, 3.0, 6.2, 9.6, 15.6, 17.2):
        B.rect(n[0], n[1], atn(u), 1.05, 1.5, 3.15, mat="roof", mullions=0)
    # central gabled entry vestibule (north)
    vu0, vu1, vv = -1.5, 1.5, W/2 + 1.25
    for seg in [S(vu0, vv, vu1, vv), S(vu1, vv, vu1, W/2), S(vu0, W/2, vu0, vv)]:
        B.wall(seg[0], seg[1], 3.15, "wall")
        B.strip(seg[0], seg[1], 0, 1.15, "accent", 0.06)
    for sgn in (-1, 1):
        B.roof_quad("roof", (T(sgn*1.85, vv+0.3), 3.25), (T(sgn*1.85, W/2-0.4), 3.25),
                    (T(0, W/2-0.4), 4.55), (T(0, vv+0.3), 4.55))
    g.triangle("roof", P(T(vu0, vv), 3.15), P(T(vu1, vv), 3.15), P(T(0, vv), 4.5))
    seg = S(vu0, vv, vu1, vv)
    B.door(seg[0], seg[1], 0.5, w=1.2, h0=0.28, h1=2.75)
    B.rect(seg[0], seg[1], 0.5, 1.1, 0.32, 2.7, mat="roof", trim=False, mullions=0)
    B.steps(seg[0], seg[1], 0.5, w=2.0, top=0.28, n=2)
    # south (trackside) facade: projecting bay, doors, freight door east
    s = faces["south"]
    for u in (-14.0, -4.5, 13.5):
        B.door(s[0], s[1], at(u), w=1.15, h0=0.35, h1=2.8)
        B.rect(s[0], s[1], at(u), 1.05, 0.4, 2.75, mat="roof", trim=False, mullions=0)
    for u in (-17.4, -10.2, -7.2, -1.2, 9.2, 11.2):
        B.rect(s[0], s[1], at(u), 1.05, 1.5, 3.15, mat="roof", mullions=0)
    B.rect(s[0], s[1], at(16.8), 1.9, 0.35, 3.05, mat="roof", mullions=1)  # freight door
    # projecting bay beneath eave (u=4.2)
    bu, bw, bv = 4.2, 1.9, -W/2 - 0.95
    bay = [S(bu-bw, bv, bu+bw, bv), S(bu+bw, bv, bu+bw+0.7, -W/2), S(bu-bw-0.7, -W/2, bu-bw, bv)]
    for seg in bay:
        B.wall(seg[0], seg[1], 3.3, "wall")
        B.strip(seg[0], seg[1], 0, 1.15, "accent", 0.06)
    B.rect(bay[0][0], bay[0][1], 0.5, 2.4, 1.45, 3.1, mat="roof", mullions=2)
    for seg in bay[1:]:
        B.rect(seg[0], seg[1], 0.5, 0.85, 1.45, 3.1, mat="roof", mullions=0)
    B.roof_quad("roof", (T(bu-bw-0.8, -W/2), 3.85), (T(bu+bw+0.8, -W/2), 3.85),
                (T(bu+bw+0.25, bv-0.25), 3.32), (T(bu-bw-0.25, bv-0.25), 3.32))
    # raised trackside platform
    plat = [T(-L/2+0.5, -W/2-2.3), T(L/2-0.5, -W/2-2.3), T(L/2-0.5, -W/2), T(-L/2+0.5, -W/2)]
    for i in range(4):
        B.wall(plat[i], plat[(i+1) % 4], 0.35, "trim")
    g.quad("trim", P(plat[0], 0.35), P(plat[1], 0.35), P(plat[2], 0.35), P(plat[3], 0.35),
           u=8, v=1, normal=[0, 1, 0])
    # gable ends: west 2 windows (photo p.1), east freight door + window
    wseg, eseg = faces["west"], faces["east"]
    for t in (0.32, 0.68):
        B.rect(wseg[0], wseg[1], t, 1.05, 1.5, 3.15, mat="roof", mullions=0)
    B.rect(eseg[0], eseg[1], 0.5, 1.9, 0.3, 3.05, mat="roof", mullions=1)
    B.rect(eseg[0], eseg[1], 0.82, 0.95, 1.5, 3.0, mat="roof", mullions=0)
    # three interior brick chimneys on ridge
    yaw = math.atan2(-EU[1], EU[0])
    for u in (-11.0, 1.0, 12.0):
        c = T(u, 0)
        g.box("accent", [c[0], 7.05, -c[1]], [0.85, 1.9, 0.85], yaw=yaw)
        g.box("trim", [c[0], 7.95, -c[1]], [1.02, 0.16, 1.02], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Railroad Depot", GERS, B,
        [0.80, 0.80, 0.76, 1], [0.16, 0.16, 0.17, 1], [0.58, 0.25, 0.14, 1],
        EAVE, 8.03,
        "Manual bespoke from S7+Photos pp.1,3,5,7 viewed. Light-grey clapboard, "
        "red-orange lower panels, dark board-and-batten gables, black gable roof "
        "eave 3.8m ridge 6.9m by photo proportion (Overture ML 4.37m; generator "
        "9.17m rejected), knee braces, 3 brick chimneys, north 3 entry bays with "
        "central gabled vestibule, south projecting bay + trackside platform, "
        "freight doors east. Footprint 39x10.7m fits. No generator, no photo textures.",
        texture="clapboard")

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
        _repo / "models/montana/by-gers/0cbc9038-483b-4c81-b503-a0d76c00ea49/model.gltf",
        _here.parent / "models-by-gers/0cbc9038-483b-4c81-b503-a0d76c00ea49.gltf",
        _repo / "public/models/montana/96001603.gltf",
        _here / "model.gltf",
        _here / "96001603.gltf",
        _here / "0cbc9038-483b-4c81-b503-a0d76c00ea49.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 96001603 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 96001603 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
