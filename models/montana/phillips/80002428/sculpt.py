#!/usr/bin/env python3
"""MANUAL bespoke: Phillips County Carnegie Library (80002428), Malta, 1917.
Read S7 + Photos pp.1,3 (captions 2,4). Evidence: tan brick on stone
foundation, raised half-story, 34x62 ft (10.4x18.9m - matches Overture
footprint 10.4x19.0m), flat roof behind simply ornamented cornice (photo:
low shingled hip visible behind cornice/pediment), central entrance with
triangular dentiled pediment over double doors + fanlight, carved
sandstone name/date band (modeled as plain band, no lettering), round
medallions flanking fanlight, arched paired windows with fanlights
(3 on each short side per text/photo p.3; front pair flanking door),
basement paired 1/1 windows aligned below, wide entrance stair with
solid cheek walls. Front = long south facade (S. 1st St, photo viewpoint).
Heights: Overture 5.92m taken as cornice/eave; pediment top 7.0m by photo.
Local: u east along footprint long axis, v north."""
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
 {'gersId':'c03853a2-3122-4754-92be-0cb7ea97aa53','version':2,
  'outline':[[-107.8768572,48.3597955],[-107.8768674,48.3597016],[-107.8766074,48.3596891],[-107.8765972,48.3597831],[-107.8768572,48.3597955]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "80002428", "c03853a2-3122-4754-92be-0cb7ea97aa53"
EU = (0.997, -0.072); EV = (0.072, 0.997); ORIGIN = (0.0, 0.0)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE = 5.92
def build():
    pts, b = footprint(GERS)
    U, V = 9.45, 5.2  # half extents: 18.9 x 10.4 m (34x62 ft text)
    B = Builder([T(-U,-V), T(U,-V), T(U,V), T(-U,V)]); g = B.g
    faces = {"front": S(-U,-V,U,-V), "east": S(U,-V,U,V),
             "rear": S(U,V,-U,V), "west": S(-U,V,-U,-V)}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 1.55, "trim", 0.07)       # stone foundation / raised basement
        B.strip(seg[0], seg[1], 1.55, 1.72, "trim", 0.13)   # water table
        B.strip(seg[0], seg[1], EAVE-0.42, EAVE-0.16, "trim", 0.20)  # cornice
        B.strip(seg[0], seg[1], EAVE-0.16, EAVE, "wall", 0.13)
    # dentil row under cornice, front
    f = faces["front"]
    for i in range(44):
        B.rect(f[0], f[1], (i+0.5)/44, 0.20, EAVE-0.62, EAVE-0.44, mat="trim", trim=False, mullions=0)
    # low hip roof behind cornice (photo), inset
    def hip():
        a, bb, c, d = T(-U+0.3,-V+0.3), T(U-0.3,-V+0.3), T(U-0.3,V-0.3), T(-U+0.3,V-0.3)
        r0, r1 = T(-5.6,0), T(5.6,0)
        B.roof_quad("roof", (a,EAVE), (bb,EAVE), (r1,6.45), (r0,6.45))
        B.roof_quad("roof", (c,EAVE), (d,EAVE), (r0,6.45), (r1,6.45))
        g.triangle("roof", P(bb,EAVE), P(c,EAVE), P(r1,6.45))
        g.triangle("roof", P(d,EAVE), P(a,EAVE), P(r0,6.45))
    hip()
    def at(u): return (u+U)/(2*U)
    # front: arched paired windows flanking entrance + outer pair (trees hide in photo;
    # text: four sets on N/S facades -> 2 each side of door)
    for u in (-7.6, -4.3, 4.3, 7.6):
        B.arch(f[0], f[1], at(u), 1.7, 2.35, 5.15)
        B.rect(f[0], f[1], at(u), 1.45, 0.45, 1.35, mullions=1)  # basement pair
    # central entrance: double door, fanlight, medallions, name band, pediment
    B.door(f[0], f[1], 0.5, w=1.9, h0=1.62, h1=4.05, double=True, transom=False)
    # semicircular fanlight above door
    seg = S(-1.15, -V, 1.15, -V)
    B.arch(seg[0], seg[1], 0.5, 2.0, 4.12, 5.12)
    for u in (-1.85, 1.85):
        B.disc(f[0], f[1], at(u), 0.52, 4.85, "trim", 0.09, ring=True)
    # pilasters + plain carved band (no lettering) + triangular pediment
    for u in (-2.45, 2.45):
        B.rect(f[0], f[1], at(u), 0.55, 1.72, 5.55, mat="wall", trim=False, mullions=0)
    B.rect(f[0], f[1], 0.5, 5.6, 5.55, 5.92, mat="trim", trim=False, mullions=0)
    # pediment triangle proud of facade + raking cornice strips
    pf = S(-3.7, -V-0.32, 3.7, -V-0.32)
    B.poly(pf[0], pf[1], 0.5, 7.4, [(-.5,5.92),(.5,5.92),(0,7.35)], "wall", 0.0)
    B.poly(pf[0], pf[1], 0.5, 5.6, [(-.5,6.04),(.5,6.04),(0,7.08)], "trim", 0.04)
    B.disc(pf[0], pf[1], 0.5, 0.6, 6.45, "accent", 0.07, ring=True)  # pediment ornament
    # entrance stair with solid cheek walls (photo)
    B.steps(f[0], f[1], 0.5, w=3.4, top=1.62, n=7)
    yaw = math.atan2(-EU[1], EU[0])
    for u in (-2.05, 2.05):
        c = T(u, -V-1.35)
        g.box("trim", [c[0], 0.85, -c[1]], [0.55, 1.7, 3.1], yaw=yaw)
        c2 = T(u, -V-2.75)
        g.box("trim", [c2[0], 0.42, -c2[1]], [0.6, 0.84, 0.7], yaw=yaw)
    # short sides: three arched windows each (text + photo p.3), basement below
    for name in ("east", "west"):
        seg = faces[name]
        for t in (0.22, 0.5, 0.78):
            B.arch(seg[0], seg[1], t, 1.55, 2.35, 5.15)
            B.rect(seg[0], seg[1], t, 1.3, 0.45, 1.35, mullions=1)
    # rear: four arched sets + basement (text N facade), plain door
    r = faces["rear"]
    for u in (-7.6, -4.3, 4.3, 7.6):
        B.arch(r[0], r[1], at(-u), 1.7, 2.35, 5.15)
        B.rect(r[0], r[1], at(-u), 1.45, 0.45, 1.35, mullions=1)
    B.door(r[0], r[1], 0.5, w=1.2, h0=1.62, h1=4.0, transom=True)
    B.steps(r[0], r[1], 0.5, w=1.8, top=1.62, n=5)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Phillips County Carnegie Library", GERS, B,
      [0.76,0.64,0.47,1], [0.42,0.38,0.34,1], [0.16,0.20,0.24,1], EAVE, 7.35,
      "Manual bespoke from S7+Photos pp.1,3 viewed. Tan brick, stone raised basement, 34x62ft matching footprint, cornice 5.92m (Overture), low hip behind cornice, central dentiled pediment 7.35m, fanlight, medallions, plain name band (no lettering), arched paired windows 3/short side, entrance stair with cheek walls. No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/c03853a2-3122-4754-92be-0cb7ea97aa53/model.gltf",
        _here.parent / "models-by-gers/c03853a2-3122-4754-92be-0cb7ea97aa53.gltf",
        _repo / "public/models/montana/80002428.gltf",
        _here / "model.gltf",
        _here / "80002428.gltf",
        _here / "c03853a2-3122-4754-92be-0cb7ea97aa53.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 80002428 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 80002428 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
