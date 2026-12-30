#!/usr/bin/env python3
"""MANUAL bespoke: University Apartments (Johnson Flats), Missoula (85000645).
Read S7 + Photos pp.1,3,5 (captions 2,4,6...). Evidence: two-story rowhouse
apartments, high parapet, flat built-up roof, six equal bays along Roosevelt
St, facade extended east side angling north 45deg following Higgins Ave,
north side repetitive bays less detailed, lighter-red common brick front /
darker north, decorative brickwork corners+under cornice, wood cornice front
+ both ends, front bay windows large fixed glass + beveled leaded transom,
other windows 9/1 & 12/1 double-hung (upper sash smaller), basement fixed
windows below water table, north windows brick arched top + stone sills,
entrances concrete steps + covered porches, simplified square Roman Doric
columns on stone plinth/brick pedestal, bracketed entablature w/ metopes+
triglyphs, balustrades missing above porches, 12 apartments (5+5 identical,
easternmost triangular larger). Photo p.1: canted upper bays over porches,
paired square white columns. P.3 rear: narrow arched windows, party-wall
piers. P.5: angled east end, deep cornice.
FOOTPRINT: Overture polygon fits: front 51.8 m, depth 14.8 m, east diagonal
end; rotated -43deg. Height Overture 9.63 m kept as parapet top.
Local: u NW->SE along Roosevelt front, v SW->NE inward. Front v=-7.0
u -23.7..28.1; rear v=7.8 u -23.6..16.6; east diagonal to (28.1,-4.6).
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
 {'gersId':'21256d34-a351-4f30-9a6b-4e90a8576646','version':2,
  'outline':[[-113.9979748,46.8624604],[-113.9981088,46.8623633],[-113.9976119,46.8620428],[-113.9975888,46.8620596],[-113.9975888,46.8622113],[-113.9979748,46.8624604]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "85000645", "21256d34-a351-4f30-9a6b-4e90a8576646"
A = math.radians(-43); EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
PARAPET = 9.63; YAW = math.atan2(-EU[1], EU[0])
POLY = [(-23.7, -7.0), (28.1, -7.0), (28.1, -4.6), (16.6, 7.8), (-23.6, 7.8)]
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = tuple(T(0, 0))
    for i in range(len(POLY)):
        u0, v0 = POLY[i]; u1, v1 = POLY[(i + 1) % len(POLY)]
        seg = S(u0, v0, u1, v1)
        B.wall(seg[0], seg[1], PARAPET, "wall")
        B.strip(seg[0], seg[1], 0, 1.05, "wall", 0.12)            # basement/water table
        B.strip(seg[0], seg[1], 1.05, 1.22, "trim", 0.16)
        B.strip(seg[0], seg[1], 8.55, 8.85, "trim", 0.30)         # wood cornice
        B.strip(seg[0], seg[1], 8.85, 9.15, "trim", 0.48)
        B.strip(seg[0], seg[1], 9.42, PARAPET, "trim", 0.14)      # parapet coping
    # flat roof slab behind parapet (fan over polygon, inset approx)
    roof = [T(u * 0.97, v * 0.92) for u, v in POLY]
    cen = T(0, 0)
    for i in range(len(roof)):
        g.triangle("roof", P(cen, 9.25), P(roof[i], 9.25), P(roof[(i + 1) % len(roof)], 9.25),
                   normal=[0, 1, 0])
    c = T(-14, 5.5); g.box("wall", [c[0], 9.85, -c[1]], [1.1, 1.3, 1.1], yaw=YAW)  # rear chimney
    front = S(-23.7, -7.0, 28.1, -7.0)
    def ft(u): return (u + 23.7) / 51.8
    bays = [-19.4, -10.8, -2.2, 6.4, 15.0, 23.6]
    for bu in bays:
        B.c = tuple(T(bu, 0))
        # canted upper bay window: front face + angled cheeks, 4.35..8.35
        bf = S(bu - 1.75, -8.5, bu + 1.75, -8.5)
        B.wall(bf[0], bf[1], 8.35, "wall", 4.35, 0)
        for seg in [S(bu - 2.7, -7.0, bu - 1.75, -8.5), S(bu + 1.75, -8.5, bu + 2.7, -7.0)]:
            B.wall(seg[0], seg[1], 8.35, "wall", 4.35, 0)
            B.rect(seg[0], seg[1], 0.5, 0.85, 5.15, 7.75, mullions=0)
        B.rect(bf[0], bf[1], 0.5, 2.5, 5.15, 7.35, mullions=2)    # large fixed glass
        B.rect(bf[0], bf[1], 0.5, 2.5, 7.45, 8.05, mat="trim", trim=False, mullions=3)  # leaded transom
        B.strip(bf[0], bf[1], 8.35, 8.55, "trim", 0.22)           # bay cap cornice
        B.strip(bf[0], bf[1], 4.15, 4.38, "trim", 0.18)
        # porch: entablature slab, paired square Doric columns on pedestals, steps
        c = T(bu, -8.0); g.box("trim", [c[0], 4.02, -c[1]], [5.8, 0.42, 2.2], yaw=YAW)
        for i in range(7):                                        # triglyphs
            seg = S(bu - 2.9, -9.12, bu + 2.9, -9.12)
            B.rect(seg[0], seg[1], (i + 0.5) / 7, 0.34, 3.86, 4.18, mat="wall", trim=False, mullions=0)
        for du in (-2.35, -1.55, 1.55, 2.35):
            cc = T(bu + du, -8.75)
            g.box("wall", [cc[0], 0.55, -cc[1]], [0.62, 1.1, 0.62], yaw=YAW)   # brick pedestal
            g.box("trim", [cc[0], 2.45, -cc[1]], [0.46, 2.7, 0.46], yaw=YAW)   # square column
            g.box("trim", [cc[0], 3.72, -cc[1]], [0.68, 0.22, 0.68], yaw=YAW)  # capital/bracket
        B.door(front[0], front[1], ft(bu - 1.15), w=1.15, h0=1.05, h1=3.55, transom=True)
        B.rect(front[0], front[1], ft(bu + 1.35), 1.35, 1.55, 3.55, mullions=1)
        B.steps(front[0], front[1], ft(bu - 1.15), w=2.0, top=1.05, n=4)
        # flat windows flanking bay, both floors + basement
        for du in (-3.55, 3.55):
            if bu + du > 27.4: continue
            B.rect(front[0], front[1], ft(bu + du), 1.15, 5.15, 7.85, mullions=1)
            B.rect(front[0], front[1], ft(bu + du), 1.15, 1.55, 3.75, mullions=1)
            B.rect(front[0], front[1], ft(bu + du), 1.0, 0.25, 0.85, mullions=1)
    # decorative brick piers between bays (front)
    B.c = tuple(T(0, 0))
    for u in (-23.3, -15.1, -6.5, 2.1, 10.7, 19.3, 27.7):
        B.rect(front[0], front[1], ft(u), 0.7, 1.22, 8.55, mat="wall", trim=False, mullions=0)
    # rear (north): narrow arched window pairs + party-wall piers
    rear = S(16.6, 7.8, -23.6, 7.8)
    for bu in bays[:-1]:
        for du in (-1.7, 1.7):
            t = (16.6 - (bu + du)) / 40.2
            B.arch(rear[0], rear[1], t, 0.85, 5.0, 7.9)
            B.arch(rear[0], rear[1], t, 0.85, 1.5, 4.1)
            B.rect(rear[0], rear[1], t, 0.7, 0.25, 0.85, mullions=0)
    for u in (-19.4, -10.8, -2.2, 6.4, 15.0):
        cc = T(u, 8.05); g.box("wall", [cc[0], 4.55, -cc[1]], [0.9, 9.1, 0.55], yaw=YAW)
    B.door(rear[0], rear[1], (16.6 - 11.5) / 40.2, w=1.1, h0=0.1, h1=2.6, transom=False)
    # east angled facade + chamfer + west end windows
    east = S(28.1, -4.6, 16.6, 7.8)
    for t in (0.22, 0.5, 0.78):
        B.rect(east[0], east[1], t, 1.2, 5.15, 7.85, mullions=1)
        B.rect(east[0], east[1], t, 1.2, 1.55, 3.75, mullions=1)
    cham = S(28.1, -7.0, 28.1, -4.6)
    B.rect(cham[0], cham[1], 0.5, 1.1, 5.15, 7.85, mullions=0)
    B.rect(cham[0], cham[1], 0.5, 1.1, 1.55, 3.75, mullions=0)
    west = S(-23.6, 7.8, -23.7, -7.0)
    for t in (0.3, 0.55, 0.8):
        B.rect(west[0], west[1], t, 1.2, 5.15, 7.85, mullions=1)
        B.rect(west[0], west[1], t, 1.2, 1.55, 3.75, mullions=1)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "University Apartments", GERS, B,
      [0.62, 0.38, 0.30, 1], [0.40, 0.38, 0.36, 1], [0.15, 0.19, 0.23, 1], 9.15, PARAPET,
      "Manual bespoke from S7+Photos pp.1,3,5 viewed. Six-bay 2-story brick rowhouse 51.8x14.8m, canted upper bays w/ leaded transoms over square-Doric-column porches, wood cornice, high parapet 9.63m (Overture height kept), flat roof, angled east end, arched rear windows. No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/21256d34-a351-4f30-9a6b-4e90a8576646/model.gltf",
        _here.parent / "models-by-gers/21256d34-a351-4f30-9a6b-4e90a8576646.gltf",
        _repo / "public/models/montana/85000645.gltf",
        _here / "model.gltf",
        _here / "85000645.gltf",
        _here / "21256d34-a351-4f30-9a6b-4e90a8576646.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 85000645 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 85000645 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
