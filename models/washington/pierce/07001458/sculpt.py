#!/usr/bin/env python3
"""Auditorium Dance Hall, The — manual bespoke sculpt, pierce County WA.
S7: Sullivanesque stucco dance hall, central stepped parapet raked gable, subordinate wings vine motif cast stone, barrel vault bowstring roof behind parapet, blank side/rear. Photo small: arched facade.
Footprint (Overture 2026-12-16.0, GERS ea386a7e-1650-4238-8ce4-7288660fce90): 48.0x26.0 m in frame az 90,
area 2039 m2, fill 0.53; sculpt origin = footprint vertex-mean
anchor [-122.4438511, 47.2522487]. Front = e edge (see evidence/gaps)."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json, math
from pathlib import Path
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'ea386a7e-1650-4238-8ce4-7288660fce90','version':2,
  'outline':[[-122.4438686,47.2523965],[-122.4439327,47.2526651],[-122.4439704,47.252661],[-122.444215,47.2526341],[-122.4440521,47.2519514],[-122.4438705,47.2519714],[-122.4438966,47.2520809],[-122.4438301,47.2520882],[-122.443814,47.2520203],[-122.443575,47.2520465],[-122.4436017,47.2521585],[-122.4436875,47.252149],[-122.4437497,47.2524096],[-122.4438686,47.2523965]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '07001458'; GERS = 'ea386a7e-1650-4238-8ce4-7288660fce90'; NAME = 'Auditorium Dance Hall, The'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -24, 24, -13, 13  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 8.6)
    f.gable_roof(-24, 24, -13, 13, 8.6, 10.4, axis='x', over=0.35)
    # openings: front 3 bays x 1 floor(s), sides 6 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 2.58, 7.05, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 2.58, 7.05, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 2.58, 7.05, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 2.58, 7.05, mullions=2)
    f.door([X1,Y0], [X1,Y1], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.box("wall", X1-0.4, X1+0.4, -5.0, 5.0, 8.6, 11.2)  # stepped parapet raked gable centre
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('stucco')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.82, 0.78, 0.7, 1], "roofColor": [0.42, 0.4, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 8.6, "totalHeightM": 10.4,
             "heightNote": 'Eave 8.6m parapet 11.2m; Overture h 6.60m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4438511, 47.2522487], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 8.6m parapet 11.2m; Overture h 6.60m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
