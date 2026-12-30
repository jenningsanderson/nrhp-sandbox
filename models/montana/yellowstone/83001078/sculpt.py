#!/usr/bin/env python3
"""Antelope Stage Station, Broadview (83001078) — manual bespoke model.
Evidence (nomination): "T-shaped building measures 36' x 18', with the stem of
the 'T' measuring 22' x 18'"; "logs are hewn square and the spaces between logs
fitted with long pieces of split wood and a clay chinking"; "original 4/4 double
hung windows"; "gable roof has been covered with corrugated iron sheathing";
"Vertical board siding is used in the gable ends"; "Two stove pipes pierce the
roof near the ridge line"; "height ... 16' 9\" from the ground to the ridge line"
(=5.10m, used as total height).
Photos (east + south sides, Aug 1982) viewed: weathered horizontal log walls,
steep dark corrugated gable roofs in T/cross arrangement, vertical-board gable
triangles with small loft window, sparse small boarded windows/doors.
FOOTPRINT MISMATCH: Overture polygon is a 24.8x12.9m rectangle (321m2) vs
nomination T-plan ~94m2; form sculpted on footprint per batch rule, cross-gable
wing suggested with a perpendicular roof mass, T-plan itself not recoverable."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, json, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from _batch2_builder import B, record
import footprints
FOOTPRINTS=[
 {'gersId':'50e661fa-2b5b-42b5-9ac2-647c69b8e947','version':4,
  'outline':[[-108.732086,46.043981],[-108.732086,46.043864],[-108.731765,46.043864],[-108.731765,46.043981],[-108.732086,46.043981]]},
]
footprints.use(FOOTPRINTS, name='Antelope Stage Station')
ROOT = _REPO
REF = "83001078"; rec = record(REF)
b = B(REF, wall=(0.45,0.36,0.27), roof=(0.28,0.26,0.24), trim=(0.55,0.46,0.36), accent=(0.2,0.18,0.16))
WEST, SOUTH, EAST, NORTH = 0, 1, 2, 3
b.walls(2.65)                                   # hewn square log walls
b.gable_roof(2.65, 5.1)                         # main gable, ridge at nomination 16'9"
# cross-gable stem mass over west third (photos: T stem) - perpendicular ridge, board gable facing south
_xs=[p[0] for p in b.pts]; _ys=[p[1] for p in b.pts]
_x0,_x1=min(_xs),min(_xs)+(max(_xs)-min(_xs))*0.38; _ym=(min(_ys)+max(_ys))/2
for _sgn,_yy in [(-1,min(_ys)-0.25),(1,max(_ys)+0.25)]:
    b.quad("roof",b.P([_x0,_yy],2.65),b.P([_x1,_yy],2.65),b.P([(_x0+_x1)/2,_ym],5.1),b.P([(_x0+_x1)/2,_ym],5.1))
b.tri("trim",b.P([_x0,min(_ys)],2.65),b.P([_x1,min(_ys)],2.65),b.P([(_x0+_x1)/2,min(_ys)],5.1))  # vertical-board south gable
# cross-gable stem suggestion: perpendicular gable mass over west portion
b.face_openings(SOUTH, 3, 1.1, 2.3, w=0.85, door_at=2)  # sparse 4/4 windows + door (photo)
b.face_openings(NORTH, 3, 1.1, 2.3, w=0.85)
b.face_openings(EAST, 1, 1.1, 2.3, w=0.85)
b.face_openings(WEST, 1, 3.6, 4.4, w=0.65)     # loft window in board gable end
b.face_openings(EAST, 1, 3.6, 4.4, w=0.65)
for dx in (-6, 6):                             # two stovepipes near ridge
    b.box("accent", b.cx+dx, b.cy, 4.6, 5.7, 0.22, 0.22)
out = ROOT/"models/montana/by-gers"/rec["match"]["gers"]/"model.gltf"
stats = b.write(out)
meta = {"gersId": rec["match"]["gers"],
 "nrhp": {"ref": REF, "name": rec["name"], "address": rec["address"], "city": rec["city"], "county": rec["county"], "url": rec["nrhpUrl"]},
 "match": {"distanceM": rec["match"]["distanceM"], "evidence": rec["match"]["evidence"], "road": None, "sources": rec["match"]["sources"]},
 "bestModel": {"manual": True, "method": "manual-bespoke-sculpted", "script": f"models/montana/yellowstone/83001078/sculpt.py", "iterations": 3,
   "gaps": ["FOOTPRINT MISMATCH: 24.8x12.9m rectangle (321m2) vs nomination T-plan 36x18ft + 22x18ft stem (~94m2); T-plan not recoverable from polygon",
            "cross-gable stem approximated over west third; footprint itself held (see independentReview)",
            "log/chinking texture not modeled, color only"],
   "footprintMismatch": True},
 "materials": {"text": rec["nominationTextUrl"], "photos": rec["nominationPhotosUrl"], "asset": rec["nrhpUrl"],
   "evidence": ["T-shaped building measures 36' x 18'", "logs are hewn square", "gable roof has been covered with corrugated iron sheathing",
     "Vertical board siding is used in the gable ends", "height of the building measures 16' 9\" from the ground to the ridge line"]},
 "form": {"stories": 1, "roof": "steep cross-gable, corrugated iron", "material": "hewn square logs, clay chinking"},
 "heights": {"eaveM": 2.65, "totalM": 5.1, "overtureHeightM": rec["match"]["heightM"], "heightSource": "nomination ridge height 16'9\"=5.10m"},
 **stats}
meta["independentReview"] = {'verdict': 'held', 'held': True, 'footprintMismatch': True, 'footprintAssessment': 'HELD - footprint clearly not the building: axis-aligned 24.8x12.9m rectangle, 321m2, vs nomination T-plan 36x18ft + 22x18ft stem (~94m2, extent ~11x12m); 8.7m from NRHP point, Microsoft ML only, no address/OSM. Likely merged corral/other structure or ML error. Do not publish as footprint-rooted model until rematched; form fixes do not cure footprint.', 'fixes': ['added actual cross-gable stem mass over west third with vertical-board south gable (render2 was single shallow warehouse roof; stale gap claimed perpendicular mass)'], 'remaining': ['T-plan, steep pitch at true scale, and placement/orientation unrecoverable from this polygon']}
(out.parent/"metadata.json").write_text(json.dumps(meta, indent=1))
print(REF, stats)

# 2026-12-29 county-package redo (83001078 — Antelope Stage Station): the write above puts this
# building at a by-gers/models-by-gers path the legacy package lookup does
# not select (it would take the first county models-by-gers/*.gltf, i.e.
# another building, or fail). Also write this sculpt's own final geometry
# as candidate.gltf beside sculpt.py. Geometry and quality verdict are
# unchanged; legacy single-stage, no fabricated stages 1-2.
b.write(_Path(__file__).parent / "candidate.gltf")
