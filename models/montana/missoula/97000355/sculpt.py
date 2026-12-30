#!/usr/bin/env python3
"""MANUAL bespoke: Studebaker Building (97000355), Missoula, 216 W Main.
Read S7 + Photos p.1 rear alley, p.3 front (captions pp.2,4 'looking SE').
Evidence: rectangular 2-story masonry vernacular commercial, flat roof,
corner crenelated parapet, concrete foundation; front stretcher-bond
high-fire brick, 4 bays each floor, header cornice, corner parapet inset
polychrome panel; 2nd windows 4 sets three-part fixed industrial steel
12 lights/part, header belt sill + vertical stretcher lintel; stories
separated by inset stretcher polychrome panel full front length; vertical
stretcher belt above 1st bays; west side 2nd row wood double-hung w/ header
relief arches; street level garage door (text west-end; photo p.3 left/NE
end - flagged), two large paired plate-glass, centred wood entry double
swinging doors 3/4 windows, plywood inset panels above windows/door,
rounded canvas awning over entry; rear 3 upper bays, 4 lower incl masonry
aluminium garage door, metal 3x4 multilights, lower windows terminate above
3ft concrete base. Photo p.1 rear: concrete base, central garage opening,
large industrial upper windows, plain parapet; 1-story garage annex at
right in p.1 and white gabled wall behind are adjoining, NOT modeled.
Footprint 26.5m front (NW edge pts1-2, W Main frontage, camera looking SE)
x 39.2m deep; front width/height in p.3 gives parapet ~8.6m, crenelated
SW corner (photo right) ~9.9m. Provisional match in manifest - flagged.
Local: u NE->SW along front, v front->rear (SE).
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
 {'gersId':'68628902-af19-4c5c-b0de-429ed6e8f72c','version':1,
  'outline':[[-113.996243,46.8717785],[-113.9960404,46.8721036],[-113.9963601,46.8721979],[-113.9965671,46.8718734],[-113.996243,46.8717785]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "97000355", "68628902-af19-4c5c-b0de-429ed6e8f72c"
PARAPET, CREN = 8.6, 9.9

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # front edge pts1 (NE) -> pts2 (SW); depth toward pts0/pts3 (SE)
    O = pts[1]; U = [pts[2][0]-O[0], pts[2][1]-O[1]]; LU = math.hypot(*U); U = [c/LU for c in U]
    V = [pts[0][0]-O[0], pts[0][1]-O[1]]; LV = math.hypot(*V); V = [c/LV for c in V]
    def T(u, v): return [O[0]+u*U[0]+v*V[0], O[1]+u*U[1]+v*V[1]]
    def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    front = S(0, 0, LU, 0); rear = S(LU, LV, 0, LV)
    west = S(LU, 0, LU, LV); east = S(0, LV, 0, 0)  # SW side / NE party side
    for seg, h in [(front, PARAPET), (rear, 8.3), (west, 8.3), (east, 8.3)]:
        B.wall(seg[0], seg[1], h, "wall")
        B.strip(seg[0], seg[1], 0, 0.55, "trim", 0.06)  # concrete foundation
    # flat roof behind parapet
    a, bb, c, d = T(0.3, 0.3), T(LU-0.3, 0.3), T(LU-0.3, LV-0.3), T(0.3, LV-0.3)
    g.quad("roof", P(a, 8.15), P(bb, 8.15), P(c, 8.15), P(d, 8.15), u=6, v=8, normal=[0, 1, 0])
    # front cornice + parapet cap
    B.strip(front[0], front[1], 8.05, 8.32, "wall", 0.20)
    B.strip(front[0], front[1], 8.32, PARAPET, "wall", 0.10)
    for seg in (rear, west, east):
        B.strip(seg[0], seg[1], 7.95, 8.3, "wall", 0.14)
    # crenelated corner parapet at SW front corner (photo right): stepped blocks
    def cren_block(u, w, h):
        for seg in [S(u-w/2, -0.10, u+w/2, -0.10), S(u+w/2, -0.10, u+w/2, 0.8),
                    S(u+w/2, 0.8, u-w/2, 0.8)]:
            B.wall(seg[0], seg[1], h, "wall", PARAPET-0.15, 0)
        a, bb, c, d = T(u-w/2, -0.10), T(u+w/2, -0.10), T(u+w/2, 0.8), T(u-w/2, 0.8)
        g.quad("trim", P(a, h), P(bb, h), P(c, h), P(d, h), u=1, v=1, normal=[0, 1, 0])
    cren_block(LU-1.7, 3.4, CREN); cren_block(LU-4.6, 2.4, 9.35); cren_block(LU-6.9, 2.0, 8.95)
    # inset polychrome panel in corner parapet (trim) + story-separating panel band
    B.rect(front[0], front[1], (LU-1.5)/LU, 1.7, 8.75, 9.45, mat="trim", trim=False, mullions=0)
    B.strip(front[0], front[1], 3.90, 4.60, "trim", 0.10)   # polychrome panel between stories
    B.strip(front[0], front[1], 4.62, 4.80, "wall", 0.12)   # header belt sill course
    B.strip(front[0], front[1], 7.45, 7.65, "wall", 0.12)   # vertical stretcher lintel course
    B.strip(front[0], front[1], 3.62, 3.82, "wall", 0.12)   # belt above first bays
    # front pilasters dividing 4 bays
    for i in range(5):
        B.rect(front[0], front[1], i/4 if 0 < i < 4 else (0.015 if i == 0 else 0.985),
               0.7, 0.55, 8.05, mat="wall", trim=False, mullions=0)
    bays = [(i+0.5)/4 for i in range(4)]  # NE->SW
    # upper: 4 sets three-part industrial steel windows, 12 lights/part (mullions+rails)
    for t in bays:
        B.rect(front[0], front[1], t, 4.6, 4.85, 7.40, mullions=2)
        for hh in (5.48, 6.12, 6.76):
            B.rect(front[0], front[1], t, 4.6, hh, hh+0.07, mat="trim", trim=False, mullions=0)
        for k in range(-4, 5):
            if k: B.rect(front[0], front[1], t+k*0.38/LU, 0.06, 4.85, 7.40, mat="trim", trim=False, mullions=0)
    # ground NE bay: multipanel garage door (photo left; text says west-end, flagged)
    B.rect(front[0], front[1], bays[0], 4.4, 0.10, 3.45, mat="accent", trim=True, mullions=3)
    for hh in (0.95, 1.80, 2.65):
        B.rect(front[0], front[1], bays[0], 4.4, hh, hh+0.09, mat="trim", trim=False, mullions=0)
    # two paired plate-glass bays (bays 2 and 4 in photo order NE->SW: plate, entry, plate)
    for t in (bays[1], bays[3]):
        B.rect(front[0], front[1], t, 4.6, 0.55, 3.05, mullions=1)
        B.rect(front[0], front[1], t, 4.6, 0.10, 0.50, mat="wall", trim=False, mullions=0)
        # four-part inset plywood panel above
        B.rect(front[0], front[1], t, 4.2, 3.12, 3.58, mat="trim", trim=False, mullions=3)
    # centred entry (bay 3): double doors 3/4 windows, two-part panel, rounded awning
    B.door(front[0], front[1], bays[2], w=2.0, h0=0.10, h1=2.95, double=True, transom=False)
    B.rect(front[0], front[1], bays[2], 2.6, 3.12, 3.58, mat="trim", trim=False, mullions=1)
    # awning: sloped slab projecting NW from front at entry
    aw = [T(bays[2]*LU-2.0, -1.35), T(bays[2]*LU+2.0, -1.35), T(bays[2]*LU+2.0, 0), T(bays[2]*LU-2.0, 0)]
    B.roof_quad("accent", (aw[0], 3.02), (aw[1], 3.02), (aw[2], 3.55), (aw[3], 3.55))
    B.steps(front[0], front[1], bays[2], w=2.6, top=0.15, n=1)
    # west (SW) side: row of wood double-hung upper w/ header relief arches; plain lower
    for i in range(6):
        t = (i+0.5)/6
        B.arch(west[0], west[1], t, 1.15, 4.95, 7.35)
        B.rect(west[0], west[1], t, 1.15, 6.05, 6.14, mat="trim", trim=False, mullions=0)
    for i in range(4):
        B.rect(west[0], west[1], (i+0.5)/4, 1.3, 1.15, 3.1, mullions=0)
    # east (NE) party side: few upper windows only (adjoining 1-story buildings)
    for i in range(3):
        B.rect(east[0], east[1], (i+0.5)/3, 1.4, 5.0, 7.2, mullions=1)
    # rear (photo p.1): 3 upper industrial bays, 4 lower incl garage, 3ft concrete base
    B.strip(rear[0], rear[1], 0, 0.92, "trim", 0.09)
    for i in range(3):
        t = (i+0.5)/3
        B.rect(rear[0], rear[1], t, 5.2, 4.95, 7.55, mullions=2)
        for hh in (5.80, 6.65):
            B.rect(rear[0], rear[1], t, 5.2, hh, hh+0.07, mat="trim", trim=False, mullions=0)
    # lower rear: garage door bay 2 (photo centre), windows others above base
    for i in range(4):
        t = (i+0.5)/4
        if i == 1:
            B.rect(rear[0], rear[1], t, 3.6, 0.05, 3.55, mat="accent", trim=True, mullions=3)
            for hh in (0.9,1.8,2.7): B.rect(rear[0],rear[1],t,3.6,hh,hh+0.09,mat='trim',trim=False,mullions=0)
        else:
            B.rect(rear[0], rear[1], t, 3.4, 1.05, 3.45, mullions=2)
            B.rect(rear[0], rear[1], t, 3.4, 2.20, 2.28, mat="trim", trim=False, mullions=0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Studebaker Building", GERS, B,
        [0.50, 0.32, 0.26, 1], [0.34, 0.33, 0.32, 1], [0.17, 0.21, 0.25, 1], PARAPET, CREN,
        "Manual bespoke from S7+Photos p.1 rear, p.3 front (captions looking SE). 2-story high-fire brick, flat roof, crenelated SW corner parapet 9.9m / parapet 8.6m by photo proportion, 4 front bays industrial steel upper, garage+plate glass+centred entry+awning ground, polychrome bands, west double-hung row, rear 3 upper/4 lower bays over 3ft concrete base. Footprint 26.5x39.2m used; provisional match, garage-end text/photo conflict flagged. No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/68628902-af19-4c5c-b0de-429ed6e8f72c/model.gltf",
        _here.parent / "models-by-gers/68628902-af19-4c5c-b0de-429ed6e8f72c.gltf",
        _repo / "public/models/montana/97000355.gltf",
        _here / "model.gltf",
        _here / "97000355.gltf",
        _here / "68628902-af19-4c5c-b0de-429ed6e8f72c.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 97000355 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 97000355 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
