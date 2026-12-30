#!/usr/bin/env python3
"""MANUAL bespoke: Bottler, Frederick and Josephine, House (100004940), Emigrant.
NPS Text/Photos PDFs are the not-digitized placeholder (1965-byte PNG, identical
for all refs checked 2026-12-17); sculpted from Montana SHPO/Historic Montana
nomination-derived text + nomination photo (Jessie Nunn, 2019-08-02, southeast
facade) viewed directly. Evidence: post-1904 rebuild, gable-front-and-wing
'Free Classic' Queen Anne, jumble of rooflines, boxed cornices, minimalist
Neoclassical detailing. Photo: white clapboard 2-story; tall gable-front wing
(left/south) with paired upper windows and 1-story bay window with hipped cap;
lower north wing with front cross-gable (paired windows), dark shingle roofs,
enclosed ground-floor porch/sunroom band of tall windows, glazed door between
wings. Footprint 11.9x12.6m rotated rectangle fits; principal facade = east
long edge (southeast facade in caption), u south->north, v inward west.
Heights by photo proportion vs 2 stories: eave 5.6m, ridge 8.6m (Overture ML
5.14/7.34m low for steep gables, flagged). Rear/side fenestration inferred.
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
 {'gersId':'eaae181f-0dd5-4b74-950e-befdc26fb700','version':5,
  'outline':[[-110.785323,45.328744],[-110.785172,45.328757],[-110.785192,45.32887],[-110.785343,45.328857],[-110.785323,45.328744]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100004940", "eaae181f-0dd5-4b74-950e-befdc26fb700"
EU = (-0.127, 0.992); EV = (-0.992, -0.127); ORIGIN = (5.9, 0.75)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def block(u0, u1, v0, v1, h, mat="wall", h0=0.0):
        for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(seg[0], seg[1], h, mat, h0, 0)
    def gable(u0, u1, v0, v1, eave, top, axis, over=0.35):
        # axis 'v': ridge front-back, gable faces front/rear; 'u': ridge along facade
        if axis == 'v':
            um = (u0+u1)/2
            B.roof_quad("roof", (T(u0-over, v0-over), eave), (T(u0-over, v1+over), eave), (T(um, v1+over), top), (T(um, v0-over), top))
            B.roof_quad("roof", (T(u1+over, v1+over), eave), (T(u1+over, v0-over), eave), (T(um, v0-over), top), (T(um, v1+over), top))
            for v in (v0, v1):
                g.triangle("wall", P(T(u0, v), eave), P(T(u1, v), eave), P(T(um, v), top))
        else:
            vm = (v0+v1)/2
            B.roof_quad("roof", (T(u0-over, v0-over), eave), (T(u1+over, v0-over), eave), (T(u1+over, vm), top), (T(u0-over, vm), top))
            B.roof_quad("roof", (T(u1+over, v1+over), eave), (T(u0-over, v1+over), eave), (T(u0-over, vm), top), (T(u1+over, vm), top))
            for u in (u0, u1):
                g.triangle("wall", P(T(u, v0), eave), P(T(u, v1), eave), P(T(u, vm), top))
    # south gable-front wing (taller), full depth
    block(-6.3, -0.9, 0, 11.9, 5.6)
    gable(-6.3, -0.9, 0, 11.9, 5.6, 8.6, 'v')
    # north wing (lower), main roof ridge along facade set back behind cross-gable
    block(-0.9, 6.3, 0, 11.9, 5.0)
    gable(-0.9, 6.3, 0, 11.9, 5.0, 7.7, 'u')
    # front cross-gable over north wing (photo paired windows), protrudes to facade
    block(1.4, 5.2, 0, 3.2, 5.0)
    gable(1.4, 5.2, 0, 3.4, 5.0, 7.3, 'v', over=0.3)
    # boxed cornices: trim strips at eaves front
    for (u0, u1, h) in [(-6.3, -0.9, 5.6), (-0.9, 6.3, 5.0)]:
        seg = S(u0, 0, u1, 0); B.strip(seg[0], seg[1], h-0.28, h, "trim", 0.12)
    # foundation strip all round front/sides
    for seg in [S(-6.3, 0, 6.3, 0), S(6.3, 0, 6.3, 11.9), S(-6.3, 11.9, -6.3, 0)]:
        B.strip(seg[0], seg[1], 0, 0.45, "trim", 0.05)
    front = S(-6.3, 0, 6.3, 0)
    def at(u): return (u + 6.3) / 12.6
    # south wing front: paired upper windows, bay window below
    for u in (-4.4, -2.9):
        B.rect(front[0], front[1], at(u), 0.95, 3.6, 5.15, mullions=0)
    # bay: protruding box u -5.2..-2.1, v -0.75..0, hipped cap
    block(-5.2, -2.1, -0.75, 0.1, 2.75)
    B.hip(0, 0, 0, 0, 0, 0, 0) if False else None
    # hip cap manually in local coords
    for (a, bb, c, d) in [(T(-5.45, -0.95), T(-1.85, -0.95), T(-2.6, 0.15), T(-4.7, 0.15)),
                          (T(-1.85, -0.95), T(-1.85, 0.15), T(-2.6, 0.15), T(-2.6, 0.15)),
                          (T(-5.45, 0.15), T(-5.45, -0.95), T(-4.7, 0.15), T(-4.7, 0.15))]:
        B.roof_quad("roof", (a, 2.75), (bb, 2.75), (c, 3.35), (d, 3.35))
    bayfront = S(-5.2, -0.75, -2.1, -0.75)
    B.rect(bayfront[0], bayfront[1], 0.5, 1.5, 0.75, 2.45, mullions=1)
    for seg, t in [(S(-5.2, -0.75, -5.2, 0.1), 0.5), (S(-2.1, 0.1, -2.1, -0.75), 0.5)]:
        B.rect(seg[0], seg[1], t, 0.55, 0.75, 2.45, mullions=0)
    # north cross-gable paired windows
    for u in (2.6, 4.1):
        B.rect(front[0], front[1], at(u), 0.9, 3.55, 4.95, mullions=0)
    # enclosed porch/sunroom across north wing ground floor + glazed door
    block(-0.7, 6.3, -0.55, 0.1, 2.9)
    seg = S(-0.7, -0.55, 6.3, -0.55); B.strip(seg[0], seg[1], 2.9, 3.15, "roof", 0.15)
    # shed porch roof slab
    B.roof_quad("roof", (T(-0.85, -0.8), 3.15), (T(6.45, -0.8), 3.15), (T(6.45, 0.3), 3.55), (T(-0.85, 0.3), 3.55))
    porch = S(-0.7, -0.55, 6.3, -0.55)
    def pat(u): return (u + 0.7) / 7.0
    B.door(porch[0], porch[1], pat(0.35), w=1.0, h0=0.12, h1=2.35, transom=False)
    for u in (1.9, 3.15, 4.4, 5.65):
        B.rect(porch[0], porch[1], pat(u), 1.0, 0.65, 2.55, mullions=0)
    B.steps(porch[0], porch[1], pat(0.35), w=1.6, top=0.36, n=2)
    # side elevations (inferred regular sash), rear door/windows
    south = S(-6.3, 0, -6.3, 11.9); north = S(6.3, 11.9, 6.3, 0); rear = S(6.3, 11.9, -6.3, 11.9)
    for v in (3.0, 6.5, 10.0):
        B.rect(south[0], south[1], v/11.9, 0.95, 1.0, 2.6, mullions=0)
        B.rect(south[0], south[1], v/11.9, 0.95, 3.6, 5.1, mullions=0)
    for v in (3.5, 7.5, 10.5):
        B.rect(north[0], north[1], 1-v/11.9, 0.95, 1.0, 2.6, mullions=0)
        B.rect(north[0], north[1], 1-v/11.9, 0.9, 3.5, 4.85, mullions=0)
    for u in (-4.5, -1.5, 2.0, 5.0):
        B.rect(rear[0], rear[1], (6.3-u)/12.6, 0.95, 1.0, 2.6, mullions=0)
        B.rect(rear[0], rear[1], (6.3-u)/12.6, 0.9, 3.6, 5.0, mullions=0)
    B.door(rear[0], rear[1], 0.5, w=1.0, h0=0.12, h1=2.3, transom=False)
    # chimney on north wing ridge (inferred, photo roofline)
    c = T(5.6, 6.5); yaw = math.atan2(-EU[1], EU[0])
    g.box("wall", [c[0], 7.6, -c[1]], [0.65, 1.8, 0.65], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Bottler, Frederick and Josephine, House", GERS, B,
      [0.93, 0.93, 0.90, 1], [0.16, 0.17, 0.18, 1], [0.14, 0.18, 0.20, 1], 5.6, 8.6,
      "Manual bespoke. NPS PDFs not-digitized placeholder; SHPO/Historic Montana text + 2019 nomination SE-facade photo viewed. White clapboard gable-front-and-wing Free Classic Queen Anne, bay window, cross-gable, enclosed porch. Footprint 11.9x12.6m fits; eave 5.6/ridge 8.6m by photo (Overture ML 5.14/7.34 low, flagged). No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/eaae181f-0dd5-4b74-950e-befdc26fb700/model.gltf",
        _here.parent / "models-by-gers/eaae181f-0dd5-4b74-950e-befdc26fb700.gltf",
        _repo / "public/models/montana/100004940.gltf",
        _here / "model.gltf",
        _here / "100004940.gltf",
        _here / "eaae181f-0dd5-4b74-950e-befdc26fb700.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 100004940 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 100004940 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
