#!/usr/bin/env python3
"""MANUAL bespoke: Stark School (95001165), 1916, Craftsman.
Read Section 7 + Photos pp.1,3,5,7,9,11 (captions 2,4,6,8,10,12) viewed.
Evidence: 1.5-story frame/clapboard, NE-SW orientation, main facade SW with
central entrance (double door, pedimented entry projection, photo p.1),
stone foundation forms first 4ft of walls, gentle-pitch hipped roof with
projecting eaves, enclosed bell tower with dome cap (unique; arched louver
openings each face, photos pp.1,3,9), brick chimney ~5ft in from east (NE
back) wall, secondary basement entrance centre of NE elevation with concrete
stoop under lower/secondary roof (hip porch, photo p.7), bands of tall
classroom windows: SE side 6 (p.5), NW side 5 (p.3), SW wings 2+2 flanking
central bay (p.1), NE back mostly blank (p.7), basement windows in stone
foundation on SE/NW sides. Two contributing outhouses (p.11) not in
footprint, not modeled (flagged).
FOOTPRINT: 16.3m SW facade x ~15.1m depth, rotated; SW edge stepped in
1.45m SE of centre in OSM polygon, but photos show symmetric central
projecting entry bay with both wings recessed. Modeled symmetric evidence
form within footprint extremes: main block depth 13.65m + central bay
projecting 1.5m to footprint SW extreme; step asymmetry flagged.
Heights: eave5.1 (4ft stone + tall main floor; Overture ML 4.94 close),
hip ridge7.5, tower dome top10.7 by photo proportion; manifest total12.56
(formula) rejected, flagged.
Local: u NW->SE along SW facade, v SW->NE depth; origin footprint centroid.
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
 {'gersId':'b205ea17-177e-4d03-a560-d255f29319f0','version':2,
  'outline':[[-114.4918541,47.1186501],[-114.4917408,47.1187464],[-114.4919092,47.1188381],[-114.4920342,47.1187318],[-114.4919165,47.1186677],[-114.4919048,47.1186777],[-114.4918541,47.1186501]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "95001165", "b205ea17-177e-4d03-a560-d255f29319f0"
EU = (0.779, -0.627); EV = (0.627, 0.779); ORIGIN = (0.0, 0.0)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 5.1, 7.5
# main block u -8.15..8.15, v -6.3..7.35; central bay u -2.3..2.3 to v -7.8
U0, U1, V0, V1 = -8.15, 8.15, -6.3, 7.35

def build():
    pts, b = footprint(GERS)
    main = Builder(pts); G = main.g
    def blk(u0, u1, v0, v1):
        B = Builder([T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)]); B.g = G
        faces = {"v0": seg(u0, v0, u1, v0), "v1": seg(u1, v1, u0, v1),
                 "u0": seg(u0, v1, u0, v0), "u1": seg(u1, v0, u1, v1)}
        return B, faces
    def box(u0, u1, v0, v1, h0, h1, mat="wall"):
        B, f = blk(u0, u1, v0, v1)
        for s in f.values(): B.wall(s[0], s[1], h1, mat, h0, 0)
        a, bb, c, d = T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)
        G.quad(mat, P(a, h1), P(bb, h1), P(c, h1), P(d, h1), u=2, v=2, normal=[0, 1, 0])
        return B, f
    def hip(u0, u1, v0, v1, eave, top, inset_u, mat="roof"):
        # ridge along u at v centre, inset from u ends
        vm = (v0 + v1) / 2
        G.quad(mat, P(T(u0, v0), eave), P(T(u1, v0), eave),
               P(T(u1-inset_u, vm), top), P(T(u0+inset_u, vm), top), u=6, v=3)
        G.quad(mat, P(T(u1, v1), eave), P(T(u0, v1), eave),
               P(T(u0+inset_u, vm), top), P(T(u1-inset_u, vm), top), u=6, v=3)
        G.triangle(mat, P(T(u1, v0), eave), P(T(u1, v1), eave), P(T(u1-inset_u, vm), top))
        G.triangle(mat, P(T(u0, v1), eave), P(T(u0, v0), eave), P(T(u0+inset_u, vm), top))
    B, f = blk(U0, U1, V0, V1)
    for name, s in f.items():
        B.wall(s[0], s[1], EAVE, "wall", 0, 0)
        B.strip(s[0], s[1], 0, 1.22, "trim", 0.08)          # stone foundation, first 4ft
        B.strip(s[0], s[1], 1.22, 1.38, "trim", 0.06)       # water table
        B.strip(s[0], s[1], EAVE-0.32, EAVE, "trim", 0.14)  # projecting eave/frieze
    hip(U0-0.55, U1+0.55, V0-0.55, V1+0.55, EAVE, RIDGE, 4.6)
    # central projecting entry bay (SW), full height, own low hip roof
    Bb, fb = blk(-2.3, 2.3, -7.8, V0+0.1)
    for name, s in fb.items():
        if name == "v1": continue
        Bb.wall(s[0], s[1], EAVE+0.25, "wall", 0, 0)
        Bb.strip(s[0], s[1], 0, 1.22, "trim", 0.08)
        Bb.strip(s[0], s[1], EAVE-0.05, EAVE+0.25, "trim", 0.16)
    hip(-2.85, 2.85, -8.35, V0+0.6, EAVE+0.25, EAVE+1.15, 1.9)
    # pedimented double-door entry on bay front (Neo-Classical, photo p.1)
    e = fb["v0"]
    Bb.door(e[0], e[1], 0.5, w=1.9, h0=0.55, h1=2.95, double=True, transom=False)
    Bb.poly(e[0], e[1], 0.5, 1.18, [(-.5, 2.1), (.5, 2.1), (.5, 2.77), (-.5, 2.77)], "accent", 0.095)
    Bb.steps(e[0], e[1], 0.5, w=2.7, top=0.55, n=3)
    for du in (-1.35, 1.35):  # entry pilasters
        Bb.rect(e[0], e[1], 0.5+du/4.6, 0.32, 0.55, 3.55, mat="trim", trim=False, mullions=0)
    # pediment triangle over door
    a, bb, c = T(-1.95, -7.92), T(1.95, -7.92), T(0, -7.92)
    G.triangle("trim", P(a, 3.5), P(bb, 3.5), P(c, 4.65))
    G.triangle("wall", P(T(-1.6, -7.95), 3.58), P(T(1.6, -7.95), 3.58), P(T(0, -7.95), 4.45))
    # SW wings: 2 tall windows each (p.1), on main facade v0
    s = f["v0"]
    for u in (-6.3, -4.1, 4.1, 6.3):
        B.rect(s[0], s[1], (u-U0)/(U1-U0), 1.15, 2.0, 4.45, mullions=1)
    # SE side (u1): 6 tall classroom windows (p.5) + 3 basement windows
    s = f["u1"]  # v0 -> v1
    for i in range(6):
        B.rect(s[0], s[1], 0.10+i*0.16, 1.15, 2.0, 4.45, mullions=1)
    for i in range(3):
        B.rect(s[0], s[1], 0.22+i*0.28, 1.0, 0.35, 1.05, mullions=0)
    # NW side (u0): 5 tall windows (p.3) + basement windows; segment v1->v0
    s = f["u0"]
    for i in range(5):
        B.rect(s[0], s[1], 0.16+i*0.17, 1.15, 2.0, 4.45, mullions=1)
    for i in range(4):
        B.rect(s[0], s[1], 0.18+i*0.22, 1.0, 0.35, 1.05, mullions=0)
    # NE back (v1): mostly blank (p.7), 2 small windows, basement entry + hip porch
    s = f["v1"]  # u1 -> u0
    for u in (-5.5, 5.5):
        B.rect(s[0], s[1], (U1-u)/(U1-U0), 1.0, 2.4, 4.2, mullions=0)
    B.door(s[0], s[1], 0.5, w=1.05, h0=0.25, h1=2.35, double=False, transom=False)
    # porch: posts + hip roof projecting NE from back centre
    for du in (-1.5, 1.5):
        p = T(du, V1+1.7); B.column(p[0], p[1], 0, 2.75, r=0.09, square=True)
    hip(-2.0, 2.0, V1-0.1, V1+2.1, 2.75, 3.85, 1.1)
    box(-1.6, 1.6, V1, V1+1.9, 0, 0.25, "trim")  # concrete stoop
    # enclosed bell tower over entry bay: square stage, arched louvers, dome cap
    tu, tv = 0.0, -5.4
    box(tu-1.55, tu+1.55, tv-1.55, tv+1.55, EAVE+0.7, EAVE+1.05, "accent")  # dark base band (p.1)
    Bt, ft = box(tu-1.45, tu+1.45, tv-1.45, tv+1.45, EAVE+1.05, EAVE+3.35, "wall")
    for name, s2 in ft.items():
        Bt.arch(s2[0], s2[1], 0.5, 1.25, EAVE+1.75, EAVE+3.05, mat="accent")
        Bt.strip(s2[0], s2[1], EAVE+3.35, EAVE+3.62, "trim", 0.18)  # cornice
    p = T(tu, tv)
    # domed cap: stacked shrinking cylinders (Queen Anne flavour) + finial
    G.cylinder("roof", [p[0], EAVE+3.62, -p[1]], 2.05, 0.45, segments=4, radius_top=1.75)
    G.cylinder("trim", [p[0], EAVE+4.07, -p[1]], 1.75, 0.65, segments=16, radius_top=1.25)
    G.cylinder("trim", [p[0], EAVE+4.72, -p[1]], 1.25, 0.60, segments=16, radius_top=0.45)
    G.cylinder("trim", [p[0], EAVE+5.32, -p[1]], 0.45, 0.35, segments=16, radius_top=0.10)
    box(tu-0.05, tu+0.05, tv-0.05, tv+0.05, EAVE+5.6, EAVE+5.95, "accent")
    # brick chimney near NE back wall, centre (text 5ft from east wall; p.7,9)
    box(-0.45, 0.45, V1-2.0, V1-1.1, RIDGE-1.2, RIDGE+1.55, "accent")
    box(-0.58, 0.58, V1-2.13, V1-0.97, RIDGE+1.55, RIDGE+1.72, "trim")
    return main

if __name__ == "__main__":
    B = build()
    write_model(REF, "Stark School", GERS, B,
        [0.92, 0.90, 0.84, 1], [0.32, 0.30, 0.29, 1], [0.20, 0.22, 0.24, 1],
        EAVE, 11.05,
        "Manual bespoke from S7+Photos pp.1,3,5,7,9,11 viewed. White "
        "clapboard Craftsman school, stone foundation first 4ft, gentle hip "
        "roof, symmetric central SW entry bay with pedimented double door, "
        "enclosed bell tower with arched louvers + dome cap over bay, tall "
        "classroom window bands SE6/NW5/SW2+2, NE basement entry hip porch, "
        "brick chimney. Footprint SW step asymmetry vs symmetric photo form "
        "flagged; outhouses not in footprint. Eave5.1/ridge7.5/tower11.05 "
        "photo proportion (manifest total12.56 rejected). No generator, "
        "no photo textures.",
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
        _repo / "models/montana/by-gers/b205ea17-177e-4d03-a560-d255f29319f0/model.gltf",
        _here.parent / "models-by-gers/b205ea17-177e-4d03-a560-d255f29319f0.gltf",
        _repo / "public/models/montana/95001165.gltf",
        _here / "model.gltf",
        _here / "95001165.gltf",
        _here / "b205ea17-177e-4d03-a560-d255f29319f0.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 95001165 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 95001165 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
