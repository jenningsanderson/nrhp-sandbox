#!/usr/bin/env python3
"""MANUAL bespoke: Garden City Drug (90000660), 118 N. Higgins Ave, Missoula, ca.1902.
Read nomination S7 + Photos PDF p.1 (front, looking ESE) and p.3 (north alley
side + front corner, looking SE); captions pp.2,4.
Evidence: rectangular two-story stretcher-bond brick commercial building, two
front bays, four side bays, flat roof, large molded metal cornice with layered
frieze, dentilated. Second story: two bays set off by upper corbelling,
separated by centered and corner pilasters; Romanesque arched windows,
alternating header/stretcher arches, dentilated, rusticated granite blocks at
arch bases, fan-shaped upper part with small multi-pane leaded lights, paired
wood double-hung 1/2 units. Continuous rusticated belt course = upper sill,
separates floors. First floor: cast-iron band of small leaded-glass panels
between granite sill and entry, centered recessed double-door entry, flanking
plate-glass windows set off by vertical cast-iron pillars, polychrome brick
apron, large sloping retractable awning above banding. North (alley) side:
four bays separated by brick pilasters, cornice continues, sandstone/stretcher
belt courses, four second-floor double-hung windows. East side of Higgins,
north of Missoula Mercantile, alley to north.
FOOTPRINT FLAG (MAJOR): Overture GERS polygon is a 105x73m pentagon named
'Residence Inn Missoula Downtown' - the modern hotel/whole block, NOT this
2-bay drugstore; ML height 13.78m is the hotel's. Model is evidence form only:
9.0m wide (2 bays, photo proportion) x 22m deep (4 side bays) x 9.0m to
cornice top (2 tall stories), placed at the north end of the footprint's
Higgins Ave (west) frontage with north side to the alley, per text setting.
Rest of footprint left empty. Dimensions estimated from photo proportions -
no dims in nomination; flagged.
Local: u along Higgins frontage SSW->NNE (footprint west edge direction),
v inward ESE. Facade centre near north end of west edge.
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
 {'gersId':'513ab424-a9b3-4ae2-9c3a-6c38e8f3584c','version':2,
  'outline':[[-113.9948072,46.8705659],[-113.9950412,46.8701649],[-113.9938632,46.8699067],[-113.9936612,46.8702598],[-113.9943652,46.8704588],[-113.9948072,46.8705659]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "90000660", "513ab424-a9b3-4ae2-9c3a-6c38e8f3584c"
EU = (0.372, 0.928)    # NNE along Higgins
EV = (0.928, -0.372)   # ESE inward
ORIGIN = (-37.6, 29.2)  # facade centre, north end of footprint west edge
def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0], ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U0, U1, V1 = -4.5, 4.5, 22.0
PARAPET = 8.55   # wall top under cornice; cornice top 9.0

def build():
    pts, b = footprint(GERS)
    B = Builder(pts); g = B.g
    B.c = tuple(T(0, V1 / 2))   # outward reference = this building, not hotel centroid
    faces = {"front": S(U0, 0, U1, 0), "north": S(U1, 0, U1, V1),
             "rear": S(U1, V1, U0, V1), "south": S(U0, V1, U0, 0)}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], PARAPET, "wall")
        B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.06)          # concrete foundation
    # flat roof slab
    a, bb, c, d = T(U0, 0), T(U1, 0), T(U1, V1), T(U0, V1)
    g.quad("roof", P(a, PARAPET - 0.15), P(bb, PARAPET - 0.15),
           P(c, PARAPET - 0.15), P(d, PARAPET - 0.15), u=3, v=6, normal=[0, 1, 0])
    # molded metal cornice: layered strips + dentils, front + north (text), plain rear/south
    for name in ("front", "north"):
        seg = faces[name]
        B.strip(seg[0], seg[1], 7.85, 8.12, "trim", 0.16)
        n = 20 if name == "front" else 46
        for i in range(n):
            B.rect(seg[0], seg[1], (i + 0.5) / n, 0.20, 8.12, 8.34, mat="trim", trim=False, mullions=0)
        B.strip(seg[0], seg[1], 8.34, 8.72, "trim", 0.30)
        B.strip(seg[0], seg[1], 8.72, 9.0, "trim", 0.18)
    for name in ("rear", "south"):
        seg = faces[name]
        B.strip(seg[0], seg[1], 8.3, 8.62, "trim", 0.16)
    f = faces["front"]
    def at(u): return (u - U0) / (U1 - U0)
    # rusticated belt course at upper sill / floor separation
    B.strip(f[0], f[1], 4.42, 4.72, "trim", 0.14)
    B.strip(faces["north"][0], faces["north"][1], 4.42, 4.68, "trim", 0.10)
    # corner + centre pilasters with corbelling at top (front)
    for u in (U0 + 0.35, 0.0, U1 - 0.35):
        B.rect(f[0], f[1], at(u), 0.85, 4.72, 7.85, mat="wall", trim=False, mullions=0)
        for k, (h0, h1, w) in enumerate([(7.35, 7.55, 0.78), (7.55, 7.72, 0.92), (7.72, 7.88, 1.04)]):
            B.rect(f[0], f[1], at(u), w, h0, h1, mat="wall", trim=False, mullions=0)
    # upper: two Romanesque arched paired windows, fanlight, granite arch-base blocks
    for u in (-2.25, 2.25):
        B.arch(f[0], f[1], at(u), 2.15, 4.72, 7.55, mat="accent", keystone=True)
        for du in (-1.28, 1.28):   # rusticated blocks at springing/base of arch
            B.rect(f[0], f[1], at(u + du), 0.42, 6.15, 6.55, mat="trim", trim=False, mullions=0)
        # fanlight spokes approximated by short trim bars in arch head
        for du in (-0.55, 0.0, 0.55):
            B.rect(f[0], f[1], at(u + du), 0.07, 6.55, 7.35, mat="trim", trim=False, mullions=0)
        B.rect(f[0], f[1], at(u), 2.15, 6.48, 6.58, mat="trim", trim=False, mullions=0)
    # ---- storefront ----
    # cast-iron leaded-glass band above entry/windows
    B.rect(f[0], f[1], 0.5, 8.5, 3.72, 4.38, mat="accent", trim=False, mullions=7)
    B.strip(f[0], f[1], 3.58, 3.74, "trim", 0.20)   # protruding metal sill
    # plate glass flanking, polychrome apron below
    for u in (-2.7, 2.7):
        B.rect(f[0], f[1], at(u), 3.1, 0.85, 3.55, mullions=1)
        B.rect(f[0], f[1], at(u), 3.1, 0.28, 0.82, mat="wall", trim=False, mullions=0)
    # cast-iron pillars
    for u in (U0 + 0.28, -1.05, 1.05, U1 - 0.28):
        B.rect(f[0], f[1], at(u), 0.30, 0.25, 3.72, mat="accent", trim=False, mullions=0)
    # centered recessed double-door entry
    B.rect(f[0], f[1], 0.5, 1.95, 0.12, 3.62, mat="trim", trim=False, mullions=0)
    B.rect(f[0], f[1], 0.5, 1.75, 0.18, 3.05, mat="accent", trim=False, mullions=1)
    B.rect(f[0], f[1], 0.5, 1.75, 3.12, 3.55, mat="accent", trim=False, mullions=1)
    B.steps(f[0], f[1], 0.5, w=2.2, top=0.18, n=1)
    # large sloping awning above banding (photo: dark, deep shadow below)
    aw0, aw1 = T(U0 + 0.2, -1.85), T(U1 - 0.2, -1.85)
    bw0, bw1 = T(U0 + 0.2, 0), T(U1 - 0.2, 0)
    B.roof_quad("accent", (aw0, 3.62), (aw1, 3.62), (bw1, 4.42), (bw0, 4.42))
    # ---- north alley side: 4 bays, pilasters, 4 upper windows ----
    nseg = faces["north"]
    for i in range(5):
        t = i / 4
        if 0 < i < 4:
            B.rect(nseg[0], nseg[1], t, 0.8, 0.5, 7.85, mat="wall", trim=False, mullions=0)
            B.rect(nseg[0], nseg[1], t, 1.0, 7.55, 7.85, mat="trim", trim=False, mullions=0)
    for i in range(4):
        t = (i + 0.5) / 4
        B.rect(nseg[0], nseg[1], t, 1.25, 5.0, 7.3, mullions=0)       # upper 1/1
    B.door(nseg[0], nseg[1], 0.88, w=1.0, h0=0.18, h1=2.6, transom=False)
    # ---- south party wall + rear: plain, few windows ----
    sseg = faces["south"]
    for t in (0.3, 0.62):
        B.rect(sseg[0], sseg[1], t, 1.1, 5.0, 7.2, mullions=0)
    rseg = faces["rear"]
    for t in (0.28, 0.72):
        B.rect(rseg[0], rseg[1], t, 1.2, 5.0, 7.2, mullions=0)
        B.rect(rseg[0], rseg[1], t, 1.2, 1.4, 3.4, mullions=0)
    B.door(rseg[0], rseg[1], 0.5, w=1.1, h0=0.18, h1=2.7, transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Garden City Drug", GERS, B,
        [0.55, 0.36, 0.28, 1], [0.36, 0.34, 0.32, 1], [0.16, 0.20, 0.24, 1],
        PARAPET, 9.0,
        "Manual bespoke from S7+Photos pp.1,3 viewed. 2-story stretcher-bond brick, 2 front bays Romanesque arched paired windows w/ fanlights, pilasters+corbelling, rusticated belt course, molded dentilated metal cornice, cast-iron storefront band/pillars, recessed centre entry, sloping awning; north alley side 4 bays. MAJOR footprint mismatch: GERS polygon is 105x73m Residence Inn hotel block, ML height 13.78m rejected; evidence form 9x22x9.0m placed at north end of Higgins frontage, rest empty. No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/513ab424-a9b3-4ae2-9c3a-6c38e8f3584c/model.gltf",
        _here.parent / "models-by-gers/513ab424-a9b3-4ae2-9c3a-6c38e8f3584c.gltf",
        _repo / "public/models/montana/90000660.gltf",
        _here / "model.gltf",
        _here / "90000660.gltf",
        _here / "513ab424-a9b3-4ae2-9c3a-6c38e8f3584c.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 90000660 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 90000660 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
