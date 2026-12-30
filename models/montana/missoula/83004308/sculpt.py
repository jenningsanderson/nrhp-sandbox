#!/usr/bin/env python3
"""MANUAL bespoke: Toole, John R., House (83004308), Missoula, Neo-Classical.
Read nomination S7 (.cache-nrhp-text/83004308.txt) + Photos PDF pp.1,3,5,7,9,11
(captions 2,4,6,8,10,12; interiors 13,15,17 not modeled).
Evidence: imposing 2.5-story wood-frame Neo-Classical residence; major two-story
portico on front (east) facade supported by Doric columns and fluted pilasters,
lunette in tympanum, fanlights over front/north doors, entry vestibule forms
second-story balcony with glassed French doors; covered colonnaded terrace on
north side, its roof a second-story balcony edged by classical balustrade;
raked cornice with dentils; Palladian window on front facade with triple 6/1
window above; narrow clapboard siding; hipped roof, asphalt shingles; first-floor
ceilings 12 ft. Alterations: ca.1920 west (rear) kitchen/pantry + sleeping
porches 36x22 ft, enclosed 1950; 1969 26-ft bay added to south end of main
facade centering portico, hip roof extended, front dormer removed; second
two-story south addition ~45x45 ft set back ~30 ft from main facade (dining/
sleeping), detailing not strictly in keeping.
Photos: p.1 1910 NE view - pedimented portico, dormers, arched front window;
p.3 1982 east view - portico centered, 3 gabled dormers on east hip slope,
south bay left, north terrace right; p.5 1931 SE view - portico + south side;
p.7 north side - 1-story colonnaded terrace, balcony balustrade, dormers;
p.9 west/south rear - enclosed sleeping porches, fire escape, low-roof south
addition; p.11 south side - two-story south addition under hip roof.
FOOTPRINT: OSM polygon axis-aligned, x east / y north, bbox 33.3x27.8 m.
East front wall x=13.4 (north part) / 11.7 (south bay), portico protrusion
x11.7-18.5, y-0.4..5.3; main block y-6..11.9; south addition x-8.8..6.2,
y-15.9..-6.1 (set back ~7 m from front, cf. text ~30 ft). Used as rooted.
Heights: Overture ML height 5.9 m rejected as eave (12-ft first floor +
second floor => eave 7.4 m); hip ridge 10.6 m, chimneys 11.2 m (flagged).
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
 {'gersId':'dbdfe18f-73f0-4783-81ca-18e14b035173','version':2,
  'outline':[[-113.9962246,46.8617518],[-113.9965956,46.86175],[-113.9965942,46.8616126],[-113.9965173,46.861613],[-113.9965161,46.8615002],[-113.9963189,46.8615011],[-113.9963198,46.8615892],[-113.9962461,46.8615896],[-113.9962466,46.8616406],[-113.9961575,46.861641],[-113.996158,46.8616925],[-113.9962239,46.8616922],[-113.9962246,46.8617518]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "83004308", "dbdfe18f-73f0-4783-81ca-18e14b035173"
EAVE, RIDGE = 7.4, 10.6

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # --- main block: x -14.7..13.4, y -6..11.9 (upper north wall set back for terrace)
    # ground+upper walls, east front in two planes (north x13.4, south bay x11.7)
    B.wall([13.4, 11.9], [13.4, -0.4], EAVE, "wall")          # east front, north of portico
    B.wall([11.7, -0.4], [11.7, -6.0], EAVE, "wall")          # east front, 1969 south bay
    B.wall([11.7, -6.0], [6.2, -6.0], EAVE, "wall")           # south face of main, east part
    B.wall([-14.7, -3.5], [-14.7, 11.9], EAVE, "wall")        # west rear (1920 addition face)
    B.wall([-14.7, -3.5], [-8.8, -3.5], 6.4, "wall")          # SW step
    B.wall([-8.8, -3.5], [-8.8, -6.0], 6.4, "wall")
    # north side: terrace columns at y11.9, upper wall at y9.7, ground wall y9.7
    B.wall([-14.7, 9.7], [13.4, 9.7], EAVE, "wall")
    # foundation / water table + floor band + dentil cornice on main faces
    faces = [([13.4, 11.9], [13.4, -0.4]), ([11.7, -0.4], [11.7, -6.0]),
             ([-14.7, 11.9], [13.4, 11.9]), ([-14.7, -3.5], [-14.7, 11.9])]
    for a, bb in faces:
        B.strip(a, bb, 0, 0.55, "trim", 0.06)
        B.strip(a, bb, EAVE - 0.42, EAVE - 0.18, "trim", 0.14)   # raked cornice
        B.strip(a, bb, EAVE - 0.62, EAVE - 0.42, "trim", 0.07)   # dentil band
    # dentils east front
    a, bb = [13.4, 11.9], [13.4, -6.0]
    for i in range(36):
        B.rect(a, bb, (i + .5) / 36, 0.18, EAVE - 0.60, EAVE - 0.44,
               mat="trim", trim=False, mullions=0)
    # hipped roof over original main block: ridge N-S parallel to east front,
    # so the east slope carries the dormers (photos p.1/p.3); west rear
    # addition (1920) under its own lower hip roof
    B.hip(-3.0, 13.4, -6.0, 11.9, EAVE, RIDGE, inset=5.2, over=0.45)
    B.hip(-14.7, -2.5, -3.5, 9.7, 6.6, 8.9, inset=3.8, over=0.35)
    # --- north colonnaded terrace: slab/balcony roof, columns, balustrade
    B.box("trim", -6.5, 12.6, 9.7, 12.15, 3.55, 3.78)            # terrace roof/balcony floor
    for x in range(-6, 13, 3):
        B.column(x + 0.5, 11.85, 0.55, 3.55, r=0.13)
    B.box("trim", -6.5, 12.6, 11.95, 12.12, 4.62, 4.78)          # balustrade top rail
    for i in range(38):                                           # balusters
        x = -6.2 + i * 0.5
        B.box("trim", x, x + 0.09, 11.98, 12.09, 3.78, 4.62)
    B.box("trim", -6.5, 12.6, 11.7, 12.2, 0, 0.55)               # terrace podium
    # north door with fanlight + windows (ground under terrace, upper to balcony)
    na, nb = [-14.7, 9.7], [13.4, 9.7]
    def nt(x): return (x + 14.7) / 28.1
    B.door(na, nb, nt(2.0), w=1.3, h0=0.55, h1=3.0, double=True, transom=True)
    for x in (-11, -7.5, -4, 6, 9.5):
        B.rect(na, nb, nt(x), 1.15, 1.1, 3.1, mullions=1)
    for x in (-11, -7.5, -4, 0, 4, 8, 11):
        B.rect(na, nb, nt(x), 1.15, 4.35, 6.55, mullions=1)
    # --- two-story east portico: x11.7..18.5, y-0.4..5.3, pediment, 4 Doric columns
    # vestibule block behind columns
    B.box("wall", 11.7, 14.6, 0.2, 4.7, 0, 6.9)
    for y in (0.15, 1.85, 3.55, 5.15):
        B.column(17.9, y, 0.85, 6.75, r=0.30)                     # tall Doric columns
    B.box("trim", 11.7, 18.55, -0.75, 5.65, 6.75, 7.25)           # entablature
    # pediment (gable facing east) with lunette
    g.triangle("wall", P([18.5, -0.75], 7.25), P([18.5, 5.65], 7.25), P([18.5, 2.45], 9.05))
    B.gable(11.7, 18.55, -0.75, 5.65, 7.25, 9.05, axis="x", over=0.12, gable_mat="wall")
    ea, eb = [18.5, -0.75], [18.5, 5.65]
    B.disc(ea, eb, 0.5, 1.05, 7.95, mat="accent", ring=True)      # lunette in tympanum
    # portico floor, steps, balcony balustrade between columns at 2nd floor
    B.box("trim", 11.7, 18.6, -0.8, 5.7, 0, 0.85)
    B.steps([18.6, -0.8], [18.6, 5.7], 0.5, w=3.4, top=0.85, n=4)
    B.box("trim", 17.55, 17.7, -0.2, 5.1, 4.55, 4.7)
    for i in range(11):
        y = -0.1 + i * 0.5
        B.box("trim", 17.58, 17.68, y, y + 0.09, 3.8, 4.55)
    # front door + fanlight on vestibule, French doors to balcony above
    va, vb = [14.6, 4.7], [14.6, 0.2]
    B.door(va, vb, 0.5, w=1.5, h0=0.85, h1=3.35, double=True, transom=True)
    B.rect(va, vb, 0.5, 1.7, 3.95, 6.35, mullions=2)              # glassed French doors
    # fluted pilasters flanking portico on front wall
    fa, fb = [13.4, 11.9], [13.4, -0.4]
    for y in (6.1, -1.2):
        B.rect(fa, fb, (11.9 - y) / 12.3, 0.55, 0.55, 6.75, mat="trim", trim=False, mullions=0)
    # --- east front fenestration: Palladian window south of portico, triple 6/1 above
    sa, sb = [11.7, -0.4], [11.7, -6.0]
    B.arch(sa, sb, 0.42, 1.5, 1.0, 3.55)                          # Palladian centre arch
    for t in (0.16, 0.68):
        B.rect(sa, sb, t, 0.75, 1.15, 3.15, mullions=0)           # Palladian side lights
    for t in (0.27, 0.42, 0.57):
        B.rect(sa, sb, t, 0.62, 4.5, 6.5, mullions=0)             # triple 6/1 above
    B.rect(sa, sb, 0.85, 1.1, 4.5, 6.5, mullions=1)
    B.rect(sa, sb, 0.85, 1.1, 1.15, 3.3, mullions=1)
    # north of portico: paired windows both floors (photo p.1/p.3)
    for y in (7.6, 10.2):
        t = (11.9 - y) / 12.3
        B.rect(fa, fb, t, 1.25, 1.1, 3.35, mullions=1)
        B.rect(fa, fb, t, 1.25, 4.45, 6.55, mullions=1)
    # --- gabled dormers: 3 on east hip slope, 2 on north slope (photos p.3/p.7)
    def dormer_east(y):
        # small gabled dormer projecting from east slope at x~12.6
        B.box("wall", 11.9, 13.55, y - 0.75, y + 0.75, 7.15, 8.75)
        B.gable(11.85, 13.7, y - 0.9, y + 0.9, 8.75, 9.55, axis="x", over=0.1, gable_mat="wall")
        B.rect([13.55, y + 0.75], [13.55, y - 0.75], 0.5, 0.85, 7.45, 8.55, mullions=1)
    for y in (-3.6, 8.6):  # centre front dormer removed 1969 (S7)
        dormer_east(y)
    def dormer_north(x):
        B.box("wall", x - 0.75, x + 0.75, 10.1, 11.75, 7.15, 8.75)
        B.gable(x - 0.9, x + 0.9, 10.0, 11.9, 8.75, 9.55, axis="y", over=0.1, gable_mat="wall")
        B.rect([x - 0.75, 11.75], [x + 0.75, 11.75], 0.5, 0.85, 7.45, 8.55, mullions=1)
    for x in (-6, 4):
        dormer_north(x)
    # chimneys (brick, photo p.1/p.7: at least two stacks)
    B.chimney(-2, 3.0, 9.2, 11.2, w=0.95, mat="accent")
    B.chimney(8.5, 3.0, 9.2, 11.0, w=0.85, mat="accent")
    # --- west rear / enclosed sleeping porches: regular windows, fire escape (p.9)
    wa, wb = [-14.7, -3.5], [-14.7, 11.9]
    for y in (-1, 2.2, 5.4, 8.6):
        t = (y + 3.5) / 15.4
        B.rect(wa, wb, t, 1.2, 1.1, 3.2, mullions=1)
        B.rect(wa, wb, t, 1.2, 4.4, 6.5, mullions=1)
    # --- south two-story addition: x-8.8..6.2, y-15.9..-6.1, lower hip roof
    SE = 6.3
    B.wall([6.2, -6.1], [6.2, -15.9], SE, "wall")                 # east face (set back)
    B.wall([6.2, -15.9], [-8.8, -15.9], SE, "wall")               # south face
    B.wall([-8.8, -15.9], [-8.8, -6.1], SE, "wall")               # west face
    for a, bb in [([6.2, -6.1], [6.2, -15.9]), ([6.2, -15.9], [-8.8, -15.9])]:
        B.strip(a, bb, 0, 0.5, "trim", 0.06)
        B.strip(a, bb, SE - 0.35, SE - 0.12, "trim", 0.12)
    B.hip(-8.8, 6.2, -15.9, -6.1, SE, 8.55, inset=4.2, over=0.4)
    ea2, eb2 = [6.2, -6.1], [6.2, -15.9]
    for y in (-8.2, -11.0, -13.8):
        t = (-6.1 - y) / 9.8
        B.rect(ea2, eb2, t, 1.25, 1.05, 3.0, mullions=1)
        B.rect(ea2, eb2, t, 1.25, 3.85, 5.75, mullions=1)
    soa, sob = [6.2, -15.9], [-8.8, -15.9]
    for x in (3.5, 0.5, -2.5, -5.5):
        t = (6.2 - x) / 15.0
        B.rect(soa, sob, t, 1.25, 1.05, 3.0, mullions=1)
        B.rect(soa, sob, t, 1.25, 3.85, 5.75, mullions=1)
    B.chimney(-4, -11, 7.4, 9.3, w=0.8, mat="accent")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Toole, John R., House", GERS, B,
        [0.93, 0.91, 0.86, 1], [0.23, 0.22, 0.21, 1], [0.16, 0.20, 0.24, 1],
        EAVE, 11.2,
        "Manual bespoke from S7+Photos pp.1,3,5,7,9,11 viewed. White narrow "
        "clapboard 2.5-story Neo-Classical, hipped asphalt roof eave 7.4m ridge "
        "10.6m (Overture ML 5.9m rejected as eave, 12-ft first floor; flagged), "
        "two-story Doric portico east with pediment lunette + balcony, north "
        "colonnaded terrace with balustraded balcony, Palladian window + triple "
        "6/1, gabled dormers, dentil cornice, set-back two-story south addition. "
        "Footprint OSM polygon used as rooted. No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/dbdfe18f-73f0-4783-81ca-18e14b035173/model.gltf",
        _here.parent / "models-by-gers/dbdfe18f-73f0-4783-81ca-18e14b035173.gltf",
        _repo / "public/models/montana/83004308.gltf",
        _here / "model.gltf",
        _here / "83004308.gltf",
        _here / "dbdfe18f-73f0-4783-81ca-18e14b035173.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 83004308 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 83004308 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
