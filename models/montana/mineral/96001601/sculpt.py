#!/usr/bin/env python3
"""MANUAL bespoke: Brinks House (96001601), Alberton, 1912.
Read S7 + Photos pp.1,3 (captions 2,4; p.1 'view looking northwest').
Evidence: vernacular gable-front, 1.5-story gabled main mass, 1-story shed
addition along full east side, offset primary entrance under main gable
(9-light panelled door, concrete stoop), large fixed cottage window beside
door, 1/1 double-hung windows, bevelled clapboard, wood-shingle main roof,
rolled asphalt shed roof, concrete foundation. Photo p.1: steep front gable
w/ single attic window, paired cottage window left, door right, shed
addition set back from front with small + tall windows and a panelled
section; detached clapboard garage at right is the 2nd contributing
building and is NOT modeled (matched building only).
Footprint: Overture/OSM parallelogram 8.05 x 15.87m, long axis NNE-SSW;
front (SSW short edge) faces Railroad St, ESE long side = 'east side' shed
addition, matching photo looking NW. Main mass 5.3m wide x 12.5m deep,
shed 2.75m wide set back 1.0m, running to rear of footprint; footprint
depth is long vs photo foreshortening - flagged in review.
Heights by photo proportion: main eave 3.5m, ridge 6.4m (steep ~47deg);
Overture ML height 4.06m is a mean, not ridge. Local u=WNW->ESE along
front, v=SSW->NNE depth, origin front-west footprint corner.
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
 {'gersId':'dd57ebf7-b01d-4841-9999-9bd5ca88adf7','version':2,
  'outline':[[-114.4790491,47.0036723],[-114.4791484,47.0036979],[-114.4792228,47.0035637],[-114.4791236,47.0035381],[-114.4790491,47.0036723]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "96001601", "dd57ebf7-b01d-4841-9999-9bd5ca88adf7"
EU = (0.936, -0.352); EV = (0.356, 0.934); ORIGIN = (-6.59, -6.0)
def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0], ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 3.5, 6.4
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    MW, MD = 5.3, 12.5          # main mass width/depth
    SW, SV0, SV1 = 8.05, 1.0, 15.5   # shed addition outer u, v range
    # main walls
    faces = {"front": S(0, 0, MW, 0), "west": S(0, MD, 0, 0),
             "rear": S(MW, MD, 0, MD), "east": S(MW, 0, MW, MD)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.45, "trim", 0.05)       # concrete foundation
    # gable triangles front/rear + steep wood-shingle roof w/ overhang
    for v in (0, MD):
        g.triangle("wall", P(T(0, v), EAVE), P(T(MW, v), EAVE), P(T(MW / 2, v), RIDGE))
    ov = 0.35
    B.roof_quad("roof", (T(-ov, -ov), EAVE - 0.12), (T(MW / 2, -ov), RIDGE + 0.05),
                (T(MW / 2, MD + ov), RIDGE + 0.05), (T(-ov, MD + ov), EAVE - 0.12))
    B.roof_quad("roof", (T(MW + ov, MD + ov), EAVE - 0.12), (T(MW / 2, MD + ov), RIDGE + 0.05),
                (T(MW / 2, -ov), RIDGE + 0.05), (T(MW + ov, -ov), EAVE - 0.12))
    # shed addition: outer (east) wall, front + rear walls, sloping rolled roof
    shed_e = S(SW, SV0, SW, SV1); shed_f = S(MW, SV0, SW, SV0); shed_r = S(SW, SV1, MW, SV1)
    B.wall(shed_e[0], shed_e[1], 2.7, "wall"); B.strip(shed_e[0], shed_e[1], 0, 0.4, "trim", 0.05)
    B.wall(shed_f[0], shed_f[1], 3.15, "wall"); B.wall(shed_r[0], shed_r[1], 3.15, "wall")
    B.roof_quad("roof", (T(SW + 0.25, SV0 - 0.2), 2.62), (T(SW + 0.25, SV1 + 0.2), 2.62),
                (T(MW - 0.1, SV1 + 0.2), 3.62), (T(MW - 0.1, SV0 - 0.2), 3.62))
    # front facade: paired cottage window left, offset 9-light door right, attic window
    f = faces["front"]
    B.rect(f[0], f[1], 1.45 / MW, 1.7, 0.95, 2.55, mullions=1)
    B.door(f[0], f[1], 4.25 / MW, w=1.0, h0=0.45, h1=2.6, transom=False)
    for i in range(3):  # 9-light upper panel suggestion (3x3 trim grid)
        B.rect(f[0], f[1], (4.25 + (i - 1) * 0.26) / MW, 0.05, 1.85, 2.5,
               mat="trim", trim=False, mullions=0)
    B.steps(f[0], f[1], 4.25 / MW, w=1.7, top=0.45, n=3)    # concrete stoop
    B.rect(f[0], f[1], 0.42, 0.75, 4.15, 5.35, mullions=0)   # attic window in gable
    # shed east side (photo): small window, tall 1/1, panelled section, rear window
    def atv(v): return (v - SV0) / (SV1 - SV0)
    B.rect(shed_e[0], shed_e[1], atv(3.2), 0.8, 1.35, 2.15, mullions=0)
    B.rect(shed_e[0], shed_e[1], atv(6.4), 0.85, 0.85, 2.3, mullions=0)
    B.rect(shed_e[0], shed_e[1], atv(9.6), 1.15, 0.35, 2.35, mat="wall", mullions=0)
    B.rect(shed_e[0], shed_e[1], atv(13.2), 0.85, 0.95, 2.25, mullions=0)
    B.rect(shed_f[0], shed_f[1], 0.5, 0.8, 1.1, 2.2, mullions=0)
    # west side main: 1/1 windows; rear: door + windows + attic
    w = faces["west"]
    for v in (3.0, 6.5, 10.0):
        B.rect(w[0], w[1], 1 - v / MD, 0.9, 0.95, 2.5, mullions=0)
    r = faces["rear"]
    B.door(r[0], r[1], 0.68, w=0.95, h0=0.4, h1=2.5, transom=False)
    B.rect(r[0], r[1], 0.28, 0.9, 0.95, 2.5, mullions=0)
    B.rect(r[0], r[1], 0.5, 0.7, 4.15, 5.3, mullions=0)
    # main east wall is largely covered by shed roof (photo); no windows there
    # stovepipe on shed roof near rear (photo p.3)
    c = T(6.6, 13.8); g.cylinder("accent", [c[0], 3.1, -c[1]], 0.09, 1.1, segments=8)
    # no chimney in photos p.1/p.3 - none modeled
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Brinks House", GERS, B,
        [0.72, 0.68, 0.60, 1], [0.34, 0.31, 0.29, 1], [0.16, 0.18, 0.20, 1],
        EAVE, RIDGE,
        "Manual bespoke from S7+Photos pp.1,3 viewed. Gable-front 1.5-story clapboard, steep wood-shingle roof ridge 6.4m/eave 3.5m by photo proportion (Overture ML 4.06m mean), east shed addition rolled-asphalt, offset 9-light door+cottage window. Detached contributing garage not modeled. No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/dd57ebf7-b01d-4841-9999-9bd5ca88adf7/model.gltf",
        _here.parent / "models-by-gers/dd57ebf7-b01d-4841-9999-9bd5ca88adf7.gltf",
        _repo / "public/models/montana/96001601.gltf",
        _here / "model.gltf",
        _here / "96001601.gltf",
        _here / "dd57ebf7-b01d-4841-9999-9bd5ca88adf7.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 96001601 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 96001601 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
