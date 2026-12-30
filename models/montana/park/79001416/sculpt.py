#!/usr/bin/env python3
"""MANUAL bespoke: Krohne Spring House (79001416), Livingston, c.1890s.
Read S7 (Livingston MRA continuation) + Photos pp.1,3 (captions 2,4:
elevations looking east / looking west). Evidence: stone milk/spring
house, two-level, square in plan, mostly squared random-laid sandstone
blocks, joints smeared modern concrete; one small window faces west;
hip roof topped by square louvered ventilator; two floors entered
separately, neither from house; east wooden structure shelters stair to
cool basement; unprotected outside stair to upper level; chimney through
north side of roof (stove since removed, maybe addition). One-storey
clapboard house abuts at northwest corner (photo p.1 wing right) - house
is context, NOT modeled. Photo p.1: steep pyramidal hip, ventilator
cupola, small window on side wall, stone block left of clapboard wing.
FOOTPRINT FLAG (MAJOR): Overture polygon 26.7x17.1m irregular is the
whole house+spring-house complex merged. Only the ~5.6m square spring
house sculpted, placed NW portion of polygon (photo looking east puts
stone block north/west of wing); exact position/orientation within merged
polygon approximate, flagged. Eave 3.5/peak 6.45/ventilator 7.7 by photo
proportion; ML height 4.16 (whole complex) not used as total.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'756e0bbd-67ad-4da0-ab26-c3782a971351','version':2,
  'outline':[[-110.5484891,45.6630339],[-110.5485999,45.6631303],[-110.5486827,45.663084],[-110.5487253,45.6631213],[-110.5488319,45.6630627],[-110.548732,45.6629753],[-110.548634,45.6630312],[-110.5485793,45.6629839],[-110.5484891,45.6630339]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "79001416", "756e0bbd-67ad-4da0-ab26-c3782a971351"
EAVE = 3.5
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = (-8.7, 2.3)
    # square stone block x[-11.5,-5.9] y[-0.5,5.1]
    faces = {"west": ([-11.5,5.1],[-11.5,-0.5]), "south": ([-11.5,-0.5],[-5.9,-0.5]),
             "east": ([-5.9,-0.5],[-5.9,5.1]), "north": ([-5.9,5.1],[-11.5,5.1])}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.4, "wall", 0.1)            # plinth
        B.strip(seg[0], seg[1], EAVE-0.22, EAVE, "trim", 0.12)  # eave trim (photo)
    # steep pyramidal hip roof
    B.hip(-11.5, -5.9, -0.5, 5.1, EAVE, 6.45, 2.75, over=0.32)
    # square louvered ventilator + cap
    B.box("trim", -9.25, -8.15, 1.75, 2.85, 6.3, 7.15)
    for i in range(4):  # louver slats all sides (dark bands)
        h = 6.45 + i*0.19
        B.box("accent", -9.3, -8.1, 1.7, 2.9, h, h+0.09)
    B.hip(-9.35, -8.05, 1.65, 2.95, 7.15, 7.7, 0.62, mat="roof", over=0.08)
    # chimney through north roof slope
    B.chimney(-8.7, 4.35, 4.4, 6.5, 0.55)
    # small west window (text) + south window (photo p.1 side wall)
    B.rect(faces["west"][0], faces["west"][1], 0.5, 0.65, 1.9, 2.75, mullions=0)
    B.rect(faces["south"][0], faces["south"][1], 0.72, 0.7, 1.75, 2.7, mullions=0)
    B.rect(faces["north"][0], faces["north"][1], 0.5, 0.6, 2.0, 2.8, mullions=0)
    # east side: upper door (outside stair) + basement door (sheltered stair)
    e = faces["east"]
    B.door(e[0], e[1], 0.68, w=0.95, h0=1.55, h1=3.3, transom=False)
    B.door(e[0], e[1], 0.3, w=0.95, h0=0.05, h1=1.85, transom=False)
    # unprotected outside stair to upper level, descending south along east wall
    for i in range(7):
        y = 3.15 - i*0.34; h = 1.5 - i*0.21
        B.box("trim", -5.85, -4.95, y-0.36, y, h-0.12, h)
    B.box("accent", -5.05, -4.93, 0.9, 3.2, 1.55, 1.65)  # handrail approx
    # wooden structure sheltering basement stair (east, south portion):
    # posts + shed roof + lattice-ish side panel
    B.box("roof", -5.9, -4.55, -0.5, 2.0, 2.45, 2.62)
    for y in (-0.3, 1.8):
        B.column(-4.7, y, 0, 2.45, 0.09, square=True)
    B.box("trim", -4.78, -4.66, -0.45, 1.95, 0.15, 2.4)
    for i in range(5):  # slat gaps hint: dark thin strips on panel
        B.box("accent", -4.8, -4.64, -0.3+i*0.48, -0.18+i*0.48, 0.3, 2.25)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Krohne Spring House", GERS, B,
      [0.63,0.54,0.41,1], [0.36,0.33,0.30,1], [0.18,0.20,0.22,1], EAVE, 7.7,
      "Manual bespoke from S7+Photos pp.1,3 viewed. Square 2-level sandstone spring house: steep pyramidal hip roof, square louvered ventilator to 7.7m, eave 3.5m, north-slope chimney, small west window, east upper door with outside stair + wooden basement-stair shelter. Clapboard house (context) not modeled. MAJOR footprint mismatch: 26.7x17.1m polygon is whole merged complex; spring house placed NW portion, position approximate. No generator, no photo textures.",
      texture="stone")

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
        _repo / "models/montana/by-gers/756e0bbd-67ad-4da0-ab26-c3782a971351/model.gltf",
        _here.parent / "models-by-gers/756e0bbd-67ad-4da0-ab26-c3782a971351.gltf",
        _repo / "public/models/montana/79001416.gltf",
        _here / "model.gltf",
        _here / "79001416.gltf",
        _here / "756e0bbd-67ad-4da0-ab26-c3782a971351.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 79001416 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 79001416 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
