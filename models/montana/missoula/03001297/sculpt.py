#!/usr/bin/env python3
"""MANUAL bespoke: Reid House / Reid Residence, Missoula (03001297).
Read Section 7 + continuation (pp.1-2) and viewed Photos pp.1,3,5,7
(cache-first, no NPS fetch). NOT generic generator, no photo textures.
Evidence: 2-story wood-frame Queen Anne, mortared river-stone foundation,
cross-gable roof, droplap siding + board-and-batten front gable, ca.1912
two-story square SW tower w/ steep pyramid asphalt roof + restored copper
steeple/finial, open front porch w/ turned columns + spindle frieze +
shallow shed roof, carved/glazed door at west end, large 2-light fixed
window front + east bay, paired 1/1 in front gable, single smaller in
tower, west tower/cross-gable bays, rear plain w/ door offset west under
shed hood + 2 windows east + 1 in modified gable, east 2-story structural
bay (center large fixed, side facets 1/1, shed cap) + 2 small high windows
north, blank south of bay, wide casing/cornice trim, boxed eaves.
TEXT/PHOTO DISAGREE: text 'full-length open front porch'; photos pp.1,3,7
show porch only east of the exposed SW tower. Sculpted per photo, flagged.
Footprint Overture/OSM w822685682 local u=east,v=north (rot -6.1deg):
u -4.16..4.63, v -7.68..7.07; front v=-7.68 u-4.16..3.07, east step at
v=-2.51 to u=4.63 (bay/rear-east volume merged in footprint, flagged).
Porch projects south beyond footprint (photo). Heights: eave 6.25
(Overture ML), front ridge 9.2, tower spire 11.62 (photo ratio)."""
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
 {'gersId':'ec404ced-520a-4f46-82f4-54ceeb704705','version':2,
  'outline':[[-113.9879938,46.8692181],[-113.988108,46.8692267],[-113.9881292,46.8690941],[-113.9880347,46.8690871],[-113.9880273,46.8691336],[-113.9880076,46.8691321],[-113.9879938,46.8692181]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "03001297", "ec404ced-520a-4f46-82f4-54ceeb704705"
ANG = math.radians(-6.1); U = (math.cos(ANG), math.sin(ANG)); V = (-math.sin(ANG), math.cos(ANG))
def T(u, v): return [u*U[0]+v*V[0], u*U[1]+v*V[1]]
EAVE = 6.25

def build():
    pts, _ = footprint(GERS); B = Builder(pts); g = B.g
    def C(u, v): B.c = tuple(T(u, v))
    def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    def box(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=-ANG)
    def quad(mat, a, b, c, d):
        g.quad(mat, P(T(a[0], a[1]), a[2]), P(T(b[0], b[1]), b[2]),
               P(T(c[0], c[1]), c[2]), P(T(d[0], d[1]), d[2]), u=3, v=2)
    def tri(mat, a, b, c):
        g.triangle(mat, P(T(a[0], a[1]), a[2]), P(T(b[0], b[1]), b[2]), P(T(c[0], c[1]), c[2]))
    def walls(u0, u1, v0, v1, h, mat="wall", h0=0.0, sides="SENW"):
        C((u0+u1)/2, (v0+v1)/2)
        E = {"S": seg(u0, v0, u1, v0), "E": seg(u1, v0, u1, v1),
             "N": seg(u1, v1, u0, v1), "W": seg(u0, v1, u0, v0)}
        for s in sides: B.wall(*E[s], h, mat, h0)
        return E
    def gable_v(u0, u1, v0, v1, eave, ridge, over=0.35):  # ridge along v
        uc = (u0+u1)/2
        quad("roof", (u0-over, v0-over, eave), (u0-over, v1+over, eave), (uc, v1+over, ridge), (uc, v0-over, ridge))
        quad("roof", (u1+over, v1+over, eave), (u1+over, v0-over, eave), (uc, v0-over, ridge), (uc, v1+over, ridge))
        tri("wall", (u0, v0, eave), (u1, v0, eave), (uc, v0, ridge))
        tri("wall", (u1, v1, eave), (u0, v1, eave), (uc, v1, ridge))
    def gable_u(u0, u1, v0, v1, eave, ridge, over=0.35):  # ridge along u
        vc = (v0+v1)/2
        quad("roof", (u0-over, v0-over, eave), (u1+over, v0-over, eave), (u1+over, vc, ridge), (u0-over, vc, ridge))
        quad("roof", (u1+over, v1+over, eave), (u0-over, v1+over, eave), (u0-over, vc, ridge), (u1+over, vc, ridge))
        tri("wall", (u0, v1, eave), (u0, v0, eave), (u0, vc, ridge))
        tri("wall", (u1, v0, eave), (u1, v1, eave), (u1, vc, ridge))
    def win(face, t, w=0.85, h0=1.7, h1=3.4, mull=0):
        B.rect(*face, t, w, h0, h1, "accent", True, mull)
    def twin(face, uc, u0, u1, **kw):  # window by u-coord on S/N face
        win(face, (uc-u0)/(u1-u0), **kw)
    def vwin(face, vc, v0, v1, **kw):  # window by v-coord on E/W face (face v0->v1 or reverse handled by caller t)
        win(face, (vc-v0)/(v1-v0), **kw)

    # --- volumes: front-east block, west/rear block, east bay, tower ---
    # rear/west main block (full width rear, west wall full depth)
    E = walls(-4.16, 4.63, -2.51, 7.07, EAVE, sides="EWN")
    C(0.2, 2.3)
    for s in "EWN": B.strip(*E[s], 0, 0.85, "trim", 0.09)  # river-stone foundation
    # front-east block
    F = walls(-1.70, 3.07, -7.68, -2.51, EAVE, sides="SE")
    C(0.68, -5.1); B.strip(*F["S"], 0, 0.85, "trim", 0.09); B.strip(*F["E"], 0, 0.85, "trim", 0.09)
    # west block south of cross-gable (between tower and rear block)
    W = walls(-4.16, -1.70, -5.05, -2.51, EAVE, sides="W")
    C(-2.93, -3.78); B.strip(*W["W"], 0, 0.85, "trim", 0.09)
    # tower SW square
    TW = walls(-4.16, -1.55, -7.68, -5.05, 7.55, sides="SW")
    C(-2.85, -6.36)
    B.strip(*TW["S"], 0, 0.85, "trim", 0.09); B.strip(*TW["W"], 0, 0.85, "trim", 0.09)
    B.strip(*TW["S"], 7.25, 7.55, "trim", 0.18); B.strip(*TW["W"], 7.25, 7.55, "trim", 0.18)
    # east structural bay (2-story, shed cap) on east wall
    BAY = walls(3.07, 4.78, -2.51, 2.60, 6.05, sides="SEN")
    C(3.92, 0.05)
    for s in "SEN": B.strip(*BAY[s], 0, 0.85, "trim", 0.09)
    quad("roof", (2.95, -2.75, 6.45), (5.02, -2.75, 6.05), (5.02, 2.85, 6.05), (2.95, 2.85, 6.45))  # shed cap

    # --- roofs: cross-gable (front gable + west/east cross + rear hip-ish gable) ---
    gable_v(-1.70, 3.07, -7.68, 1.20, EAVE, 9.20)          # front gable, ridge N-S
    gable_u(-4.16, 4.63, -5.05, 1.60, EAVE, 8.95)          # cross gable W-E
    gable_u(-4.16, 4.63, 1.20, 7.07, 6.05, 8.55)           # rear block (modified gable)
    # board-and-batten front gable: vertical trim battens on gable triangle
    C(0.68, -5.1)
    for u in (-1.2, -0.5, 0.2, 0.9, 1.6, 2.3):
        hh = 9.20 - abs(u-0.68)/2.385*(9.20-EAVE)
        B.poly(*F["S"], (u+1.70)/4.77, 0.09, [(-.5, EAVE), (.5, EAVE), (.5, hh-0.15), (-.5, hh-0.15)], "trim", 0.06)
    # tower pyramid spire + copper finial
    apex = (-2.85, -6.36, 11.42)
    for a, b in [((-4.34, -7.86), (-1.37, -7.86)), ((-1.37, -7.86), (-1.37, -4.87)),
                 ((-1.37, -4.87), (-4.34, -4.87)), ((-4.34, -4.87), (-4.34, -7.86))]:
        tri("roof", (a[0], a[1], 7.55), (b[0], b[1], 7.55), apex)
    p = T(-2.85, -6.36); g.cylinder("accent", [p[0], 11.25, -p[1]], 0.045, 0.37, segments=8)
    g.cylinder("accent", [p[0], 11.42, -p[1]], 0.11, 0.10, segments=8, radius_top=0.02)
    # chimney (inferred, rear slope; not described - small)
    box("roof", 1.8, 2.45, 3.4, 4.05, 7.6, 9.0)

    # --- porch east of tower (photo) ---
    box("trim", -2.05, 3.25, -9.45, -7.55, 0.62, 0.92)     # porch floor
    quad("roof", (-2.20, -9.65, 3.72), (3.40, -9.65, 3.72), (3.40, -7.45, 4.35), (-2.20, -7.45, 4.35))
    C(0.6, -8.5)
    pf = seg(-2.20, -9.62, 3.40, -9.62)
    B.strip(*pf, 3.28, 3.80, "trim", 0.03)                  # frieze band
    for i in range(28):                                     # spindlework
        B.poly(*pf, (i+0.5)/28, 0.07, [(-.5, 3.34), (.5, 3.34), (.5, 3.74), (-.5, 3.74)], "accent", 0.07)
    for u in (-1.95, -0.25, 1.45, 3.15):                    # turned columns
        p = T(u, -9.35); g.cylinder("trim", [p[0], 0.92, -p[1]], 0.09, 2.42, segments=10)
        box("trim", u-0.14, u+0.14, -9.49, -9.21, 0.92, 1.12); box("trim", u-0.14, u+0.14, -9.49, -9.21, 3.10, 3.34)
    for v in (-9.35,): pass
    for u in (3.15,):                                       # east return column row hint
        p = T(u, -8.45); g.cylinder("trim", [p[0], 0.92, -p[1]], 0.09, 2.42, segments=10)
    # porch steps (wide, photo p.1) + side rails
    C(0.6, -8.5); B.steps(*seg(-1.3, -9.45, 1.7, -9.45), 0.5, w=3.0, top=0.92, n=4)

    # --- fenestration ---
    C(0.68, -5.1)  # front
    B.door(*F["S"], (-1.15+1.70)/4.77, w=1.05, h0=0.92, h1=3.15, transom=False)
    twin(F["S"], 1.25, -1.70, 3.07, w=1.55, h0=1.45, h1=3.25, mull=1)   # large 2-light fixed
    twin(F["S"], 0.28, -1.70, 3.07, w=0.78, h0=4.55, h1=6.05)           # paired in gable
    twin(F["S"], 1.10, -1.70, 3.07, w=0.78, h0=4.55, h1=6.05)
    C(-2.85, -6.36)  # tower S/W
    twin(TW["S"], -2.85, -4.16, -1.55, w=0.72, h0=4.70, h1=6.15)
    twin(TW["S"], -2.85, -4.16, -1.55, w=0.80, h0=1.60, h1=3.20)
    vwin(TW["W"], -6.36, -5.05, -7.68, w=0.72, h0=4.70, h1=6.15)  # W face v1->v0: t via reversed range
    vwin(TW["W"], -6.36, -5.05, -7.68, w=0.80, h0=1.60, h1=3.20)
    C(-2.93, -3.78)  # west cross-gable bay
    vwin(W["W"], -3.78, -2.51, -5.05, w=0.62, h0=6.55, h1=7.65)  # gable attic window
    vwin(W["W"], -3.78, -2.51, -5.05, w=0.85, h0=4.45, h1=6.00)
    vwin(W["W"], -3.78, -2.51, -5.05, w=0.95, h0=1.55, h1=3.30)
    C(0.2, 2.3)  # west north bay: pair upper, single ground + small
    vwin(E["W"], 1.6, 7.07, -2.51, w=0.78, h0=4.45, h1=5.95)
    vwin(E["W"], 2.6, 7.07, -2.51, w=0.78, h0=4.45, h1=5.95)
    vwin(E["W"], 2.1, 7.07, -2.51, w=0.90, h0=1.55, h1=3.25)
    vwin(E["W"], 5.4, 7.07, -2.51, w=0.65, h0=2.10, h1=3.10)
    # east bay: center large both levels, side facets 1/1
    C(3.92, 0.05)
    vwin(BAY["E"], 0.05, -2.51, 2.60, w=1.60, h0=1.45, h1=3.25, mull=1)
    vwin(BAY["E"], 0.05, -2.51, 2.60, w=1.60, h0=4.05, h1=5.70, mull=1)
    twin(BAY["S"], 3.92, 3.07, 4.78, w=0.75, h0=1.60, h1=3.20)
    twin(BAY["S"], 3.92, 3.07, 4.78, w=0.75, h0=4.15, h1=5.65)
    twin(BAY["N"], 3.92, 4.78, 3.07, w=0.75, h0=1.60, h1=3.20)
    twin(BAY["N"], 3.92, 4.78, 3.07, w=0.75, h0=4.15, h1=5.65)
    # east wall north of bay: 2 small high closet windows; south blank (front block E)
    C(0.2, 2.3)
    vwin(E["E"], 4.3, -2.51, 7.07, w=0.60, h0=4.90, h1=5.70)
    vwin(E["E"], 5.9, -2.51, 7.07, w=0.60, h0=4.90, h1=5.70)
    # rear (north): door west w/ shed hood, 2 windows east, 1 in gable
    twin(E["N"], 0.4, 4.63, -4.16, w=0.85, h0=1.55, h1=3.25)
    twin(E["N"], 2.9, 4.63, -4.16, w=0.85, h0=1.55, h1=3.25)
    twin(E["N"], 0.2, 4.63, -4.16, w=0.80, h0=4.45, h1=5.90)  # gable window
    B.door(*E["N"], (-2.9-4.63)/(-8.79), w=0.95, h0=0.35, h1=2.45, transom=False)  # door offset west
    quad("roof", (-3.65, 7.85, 2.75), (-2.15, 7.85, 2.75), (-2.15, 7.02, 3.05), (-3.65, 7.02, 3.05))
    C(0.2, 2.3); B.steps(*E["N"], (-2.9-4.63)/(-8.79), w=1.4, top=0.35, n=2)
    return B

def main():
    B = build()
    write_model(REF, "Reid House", GERS, B,
                [0.93, 0.91, 0.85, 1], [0.34, 0.32, 0.30, 1], [0.16, 0.19, 0.20, 1],
                EAVE, 11.62,
                "Manual bespoke from NRHP Section 7+continuation and Photos pp.1,3,5,7 viewed; "
                "eave 6.25m Overture ML, ridge 9.2m, tower pyramid+finial 11.62m photo ratio. "
                "Porch east of tower per photo (text says full-length - flagged). No generic generator, no photo textures.",
                texture="clapboard")

if __name__ == "__main__":
    main()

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
        _repo / "models/montana/by-gers/ec404ced-520a-4f46-82f4-54ceeb704705/model.gltf",
        _here.parent / "models-by-gers/ec404ced-520a-4f46-82f4-54ceeb704705.gltf",
        _repo / "public/models/montana/03001297.gltf",
        _here / "model.gltf",
        _here / "03001297.gltf",
        _here / "ec404ced-520a-4f46-82f4-54ceeb704705.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 03001297 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 03001297 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
