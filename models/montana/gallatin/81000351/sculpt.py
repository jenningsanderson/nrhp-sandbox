#!/usr/bin/env python3
"""Pine Butte School, Bozeman (81000351) — manual bespoke model.
Evidence (nomination): "varies from the basic gable ended school house format by
the addition of an enclosed entry vestibule on the north wall"; "originally three
windows located on both the east and west walls. Two of the west windows were
in-filled between the three east windows, forming a distinctive window band";
"white clapboard"; "gable ended, frame schoolhouse type with a band of windows on
one side only (E)"; "To the west of the building is a frame shed, to the south are
two privies" (contributing 3; matched building only modeled).
Photo #10 (from east, snow) viewed: white 1-story gable school, 5-window band on
east long wall, lower gabled entry vestibule at north gable end, chimney at ridge,
dark shingle roof. Overture height 0.62m is bogus; height from 1-story form/photo."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, json
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from _batch2_builder import B, record
import footprints
FOOTPRINTS=[
 {'gersId':'f06d2eb2-994d-4d7a-89f4-e798bc6a1bc6','version':4,
  'outline':[[-111.2493703,45.670439],[-111.2493664,45.6703716],[-111.2492968,45.6703736],[-111.2493007,45.6704409],[-111.2493703,45.670439]]},
]
footprints.use(FOOTPRINTS, name='Pine Butte School')
ROOT = _REPO
REF = "81000351"; rec = record(REF)
b = B(REF, wall=(0.90,0.88,0.82), roof=(0.32,0.30,0.28), trim=(0.94,0.92,0.88), accent=(0.3,0.3,0.3))
WEST, SOUTH, EAST, NORTH = 0, 1, 2, 3
b.walls(3.4)
b.colors["brick"]=(0.52,0.32,0.24)
b.gable_roof(3.4, 4.95)                       # gable-ended, ridge N-S
b.face_openings(EAST, 5, 1.05, 2.8, w=0.62)   # distinctive east window band (photo)
b.face_openings(WEST, 1, 1.1, 2.9, w=0.85)   # west windows infilled, one remains
b.face_openings(SOUTH, 1, 2.2, 3.1, w=0.7)   # gable-end window
# enclosed entry vestibule on north wall: lower box + own gable cap + door
a, c = b.edges()[NORTH]; n, L = b.outward(a, c)
mid = [(a[0]+c[0])/2, (a[1]+c[1])/2]
vx, vy = mid[0]+n[0]*0.65, mid[1]+n[1]*0.65
b.box("wall", vx, vy, 0, 2.35, 1.7, 1.35)  # was 2.2x1.8 blank block dominating north end
b.tower(vx-b.cx, vy-b.cy, 1.85, 2.35, roof_h=0.75)  # vestibule gable cap (pyramid approx)
_d=[(c[0]-a[0])/L,(c[1]-a[1])/L]; _fc=[mid[0]+n[0]*1.36,mid[1]+n[1]*1.36]
b.quad("door",b.P([_fc[0]-_d[0]*0.45,_fc[1]-_d[1]*0.45],0.05),b.P([_fc[0]+_d[0]*0.45,_fc[1]+_d[1]*0.45],0.05),b.P([_fc[0]+_d[0]*0.45,_fc[1]+_d[1]*0.45],2.05),b.P([_fc[0]-_d[0]*0.45,_fc[1]-_d[1]*0.45],2.05))  # door quad on vestibule face
b.chimney(0, 1.8, h=5.55)
out = ROOT/"models/montana/by-gers"/rec["match"]["gers"]/"model.gltf"
stats = b.write(out)
meta = {"gersId": rec["match"]["gers"],
 "nrhp": {"ref": REF, "name": rec["name"], "address": rec["address"], "city": rec["city"], "county": rec["county"], "url": rec["nrhpUrl"]},
 "match": {"distanceM": rec["match"]["distanceM"], "evidence": rec["match"]["evidence"], "road": None, "sources": rec["match"]["sources"]},
 "bestModel": {"manual": True, "method": "manual-bespoke-sculpted", "script": f"models/montana/gallatin/81000351/sculpt.py", "iterations": 3,
   "gaps": ["complex: frame shed (west) and two privies (south) are contributing but not the matched footprint, not modeled",
            "vestibule cap is pyramid approx of small gable", "footprint 5.4x7.5m is small for schoolhouse; taken as Overture truth"],
   "footprintMismatch": False},
 "materials": {"text": rec["nominationTextUrl"], "photos": rec["nominationPhotosUrl"], "asset": rec["nrhpUrl"],
   "evidence": ["enclosed entry vestibule on the north wall", "forming a distinctive window band",
     "band of windows on one side only (E)", "The white clapboard has been replaced"]},
 "form": {"stories": 1, "roof": "gable, dark shingle", "material": "white clapboard frame"},
 "heights": {"eaveM": 3.4, "totalM": 5.55, "overtureHeightM": rec["match"]["heightM"], "heightSource": "nomination form/photo (Overture 0.62m bogus)"},
 **stats}
meta["independentReview"] = {"verdict": "fixed", "held": False, "footprintMismatch": False, "footprintAssessment": "No mismatch flag warranted on available evidence: 5.4x7.5m 1-story gable school, east band + north vestibule match photo; shed/privies are separate contributing resources.", "fixes": ["vestibule shrunk 2.2x1.8->1.7x1.35m (was blank block dominating north end)", "door moved onto vestibule face (was hidden on north wall behind vestibule)", "brick chimney colored (was white/invisible)", "ridge lowered 5.3->4.95m, east band windows taller/narrower"], "remaining": ["vestibule cap pyramid approx", "shed+privies unmodeled", "west window count inferred (1 remains after infill)"]}
(out.parent/"metadata.json").write_text(json.dumps(meta, indent=1))
print(REF, stats)

# --- county-package candidate (2026-12-29 redo, 81000351 Pine Butte School): this bespoke
# script's legacy finish writes models/montana/by-gers/f06d2eb2-994d-4d7a-89f4-e798bc6a1bc6/model.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/by-gers/f06d2eb2-994d-4d7a-89f4-e798bc6a1bc6/model.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
