#!/usr/bin/env python3
"""MANUAL bespoke: Northside School (79001417), 1907, 118 W. Chinook St,
Livingston. TEXT-ONLY: Photos PDF is NPS not-digitized placeholder (p.1
viewed); short nomination description read in full. No building photo seen.
Evidence: tall rectangular-plan 2-story on daylight basement, concrete
block simulating rusticated stone, low hip roof, eaves on curved wooden
brackets, symmetrical front facade, tall windows (some partially blocked),
broad door with sidelights+transom flanked by two massive rusticated
piers supporting slightly projecting cornice and 'attic', centrally located
hip dormer in roof above entry, belt course between basement and first
floor, deeper molding + frieze with raised round ornaments between first
and second levels. Simplified Renaissance Revival.
FOOTPRINT: Overture rectangle 28.2x13.8m, long axis 38deg (NE-SW). Used
as-is; principal facade = NW long facade (north/street side for W. Chinook
address; inferred, no photo - flagged). Window count not stated: 5 tall
windows each side of entry per floor on front is an interpretation of
'symmetrical / between tall windows' for a 28m school facade, flagged.
Heights: Overture 7.88m kept as eave (daylight basement ~1.1 exposed +
2 tall classroom floors); low hip ridge 10.55m, dormer cap 9.7m.
Local: u NE along facade, v SE (front = -v side).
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
 {'gersId':'a5fb727e-bede-4bbc-b896-b012440f2222','version':2,
  'outline':[[-110.564096,45.6641076],[-110.5642048,45.6642026],[-110.564486,45.6640453],[-110.5643772,45.6639503],[-110.564096,45.6641076]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "79001417", "a5fb727e-bede-4bbc-b896-b012440f2222"
A = math.radians(38); EU = (math.cos(A), math.sin(A)); EV = (math.sin(A), -math.cos(A))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
EAVE, RIDGE = 7.88, 10.55
U, V = 14.1, 6.9

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g; B.c = (0, 0)
    front = (T(-U, -V), T(U, -V)); rear = (T(U, V), T(-U, V))
    ne = (T(U, -V), T(U, V)); sw = (T(-U, V), T(-U, -V))
    faces = [front, rear, ne, sw]
    for seg in faces:
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 1.05, "wall", 0.10)          # daylight basement, rusticated
        B.strip(seg[0], seg[1], 1.05, 1.32, "trim", 0.16)       # belt course
        B.strip(seg[0], seg[1], 4.42, 4.62, "trim", 0.14)       # deeper molding
        B.strip(seg[0], seg[1], 4.62, 5.02, "wall", 0.08)       # frieze band
        B.strip(seg[0], seg[1], 7.45, EAVE, "trim", 0.22)       # eave cornice
        # raised round ornaments in frieze
        L = math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1])
        n = max(3, int(L / 1.55))
        for i in range(n):
            B.disc(seg[0], seg[1], (i+0.5)/n, 0.30, 4.82, mat="trim", off=0.13, seg=10)
        # curved wooden eave brackets (modeled as stepped corbels)
        nb = max(4, int(L / 1.4))
        for i in range(nb):
            t = (i+0.5)/nb
            B.rect(seg[0], seg[1], t, 0.30, 6.80, 7.45, mat="accent", trim=False, mullions=0)
            B.rect(seg[0], seg[1], t, 0.20, 7.18, 7.45, mat="accent", trim=False, mullions=0)
    # low hip roof, ridge along u, wide eaves
    ru, rv, inset = U+0.55, V+0.55, 5.2
    corners = [T(-ru, -rv), T(ru, -rv), T(ru, rv), T(-ru, rv)]
    ridge = [T(-ru+inset, 0), T(ru-inset, 0)]
    g.quad("roof", P(corners[0], EAVE), P(corners[1], EAVE), P(ridge[1], RIDGE), P(ridge[0], RIDGE), u=10, v=3)
    g.quad("roof", P(corners[2], EAVE), P(corners[3], EAVE), P(ridge[0], RIDGE), P(ridge[1], RIDGE), u=10, v=3)
    g.triangle("roof", P(corners[1], EAVE), P(corners[2], EAVE), P(ridge[1], RIDGE))
    g.triangle("roof", P(corners[3], EAVE), P(corners[0], EAVE), P(ridge[0], RIDGE))
    # central hip dormer on front slope above entry
    du, dv0, dv1, dh0, dh1 = 2.4, -6.15, -2.4, 7.85, 9.25
    dfront = (T(-du, dv0), T(du, dv0)); B.c = T(0, -4.5)
    B.wall(dfront[0], dfront[1], dh1, "wall", dh0, 0)
    for su in (-1, 1):
        seg = (T(su*du, dv0), T(su*du, dv1)); B.wall(seg[0], seg[1], dh1, "wall", dh0, 0)
    B.rect(dfront[0], dfront[1], 0.5, 2.6, 8.0, 9.05, mullions=2)
    dc = [T(-du-0.3, dv0-0.25), T(du+0.3, dv0-0.25), T(du+0.3, dv1), T(-du-0.3, dv1)]
    dr = [T(-1.2, -4.6), T(1.2, -4.6)]
    g.quad("roof", P(dc[0], dh1), P(dc[1], dh1), P(dr[1], 9.95), P(dr[0], 9.95), u=3, v=2)
    g.quad("roof", P(dc[2], dh1), P(dc[3], dh1), P(dr[0], 9.95), P(dr[1], 9.95), u=3, v=2)
    g.triangle("roof", P(dc[1], dh1), P(dc[2], dh1), P(dr[1], 9.95))
    g.triangle("roof", P(dc[3], dh1), P(dc[0], dh1), P(dr[0], 9.95))
    B.c = (0, 0)
    # principal facade: massive rusticated piers + projecting cornice/attic
    for su in (-1, 1):
        seg = (T(su*1.7-0.55, -V-0.62), T(su*1.7+0.55, -V-0.62))
        B.wall(seg[0], seg[1], 4.55, "wall", 0, 0)
        for sv_seg in [(T(su*1.7+0.55, -V-0.62), T(su*1.7+0.55, -V)),
                       (T(su*1.7-0.55, -V), T(su*1.7-0.55, -V-0.62))]:
            B.wall(sv_seg[0], sv_seg[1], 4.55, "wall", 0, 0)
        for i in range(6):  # rustication joints
            B.strip(seg[0], seg[1], 0.65+i*0.65, 0.72+i*0.65, "trim", 0.02)
    attic = (T(-2.6, -V-0.75), T(2.6, -V-0.75))
    B.wall(attic[0], attic[1], 5.95, "wall", 4.55, 0)
    B.strip(attic[0], attic[1], 4.55, 4.85, "trim", 0.14)   # projecting cornice
    B.strip(attic[0], attic[1], 5.6, 5.95, "trim", 0.12)
    B.disc(attic[0], attic[1], 0.5, 0.65, 5.25, mat="trim", off=0.06, ring=True)
    # broad door, sidelights, transom; steps (basement raised entry)
    B.door(front[0], front[1], 0.5, w=1.7, h0=1.05, h1=3.55, double=True, transom=True)
    for su in (-1, 1):
        B.rect(front[0], front[1], 0.5+su*1.35/(2*U), 0.55, 1.25, 3.55, mullions=0)
    B.steps(front[0], front[1], 0.5, w=3.4, top=1.05, n=5)
    # tall windows: front 5+5 per floor (interpretation, flagged), some blocked
    def at(u): return (u+U)/(2*U)
    for u in (-11.8, -9.2, -6.6, -4.2, 4.2, 6.6, 9.2, 11.8):
        B.rect(front[0], front[1], at(u), 1.25, 1.75, 4.25, mullions=1)
        mat = "wall" if u in (-9.2, 6.6) else "accent"   # partially blocked
        B.rect(front[0], front[1], at(u), 1.25, 5.35, 7.25, mat=mat, mullions=1)
    for u in (-2.9, 2.9):  # narrow windows flanking attic, upper floor
        B.rect(front[0], front[1], at(u), 1.0, 5.35, 7.25, mullions=1)
    # basement windows front
    for u in (-10.5, -7.5, -4.5, 4.5, 7.5, 10.5):
        B.rect(front[0], front[1], at(u), 1.1, 0.35, 0.9, mullions=1)
    # rear + ends: regular tall windows, rear door
    for u in (-11.8, -8.8, -5.8, -2.9, 0, 2.9, 5.8, 8.8, 11.8):
        B.rect(rear[0], rear[1], 1-at(u), 1.25, 1.75, 4.25, mullions=1)
        B.rect(rear[0], rear[1], 1-at(u), 1.25, 5.35, 7.25, mullions=1)
    B.door(rear[0], rear[1], 0.5, w=1.3, h0=1.05, h1=3.3, double=True, transom=False)
    for seg in (ne, sw):
        for t in (0.28, 0.5, 0.72):
            B.rect(seg[0], seg[1], t, 1.2, 1.75, 4.25, mullions=1)
            B.rect(seg[0], seg[1], t, 1.2, 5.35, 7.25, mullions=1)
    # chimney (not described; small stack inferred for 1907 school - flagged)
    cc = T(8.5, 0); yaw = math.atan2(-EU[1], EU[0])
    g.box("wall", [cc[0], 10.35, -cc[1]], [0.9, 1.9, 0.9], yaw=yaw)
    g.box("trim", [cc[0], 11.32, -cc[1]], [1.06, 0.14, 1.06], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Northside School", GERS, B,
      [0.62, 0.58, 0.52, 1], [0.34, 0.32, 0.30, 1], [0.18, 0.22, 0.26, 1], EAVE, 11.39,
      "Manual bespoke TEXT-ONLY (Photos PDF NPS not-digitized placeholder). 1907 "
      "2-story on daylight basement, rusticated concrete block (ashlar texture), low hip "
      "roof on curved brackets, central hip dormer, symmetrical NW front with massive "
      "rusticated entry piers + projecting cornice/attic, belt course, frieze with raised "
      "round ornaments. Footprint 28.2x13.8m Overture as-is; eave 7.88 Overture, ridge "
      "10.55, chimney 11.39. Window counts/front orientation interpreted (no photo) - "
      "flagged. No generator, no photo textures.", texture="ashlar")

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
        _repo / "models/montana/by-gers/a5fb727e-bede-4bbc-b896-b012440f2222/model.gltf",
        _here.parent / "models-by-gers/a5fb727e-bede-4bbc-b896-b012440f2222.gltf",
        _repo / "public/models/montana/79001417.gltf",
        _here / "model.gltf",
        _here / "79001417.gltf",
        _here / "a5fb727e-bede-4bbc-b896-b012440f2222.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 79001417 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 79001417 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
