#!/usr/bin/env python3
"""Point Defiance Streetcar Station — manual bespoke sculpt, pierce County WA.
NOT DIGITIZED. Streetcar station form inferred name labelled; footprint site fill 0.41.
Footprint (Overture 2026-12-16.0, GERS 28c213aa-f19c-48c4-bcfd-a9f2e7c92b2d): 28.0x14.0 m in frame az 90,
area 2555 m2, fill 0.41; sculpt origin = footprint vertex-mean
anchor [-122.517561, 47.3073915]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'28c213aa-f19c-48c4-bcfd-a9f2e7c92b2d','version':2,
  'outline':[[-122.5172361,47.307447],[-122.5173357,47.3074286],[-122.5174966,47.3074909],[-122.5174245,47.3075875],[-122.5174221,47.3075907],[-122.5177705,47.3077145],[-122.5182227,47.3071098],[-122.5178939,47.3069821],[-122.5176238,47.3073019],[-122.5175849,47.307348],[-122.517513,47.3073201],[-122.5172078,47.3073764],[-122.5172361,47.307447]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '13001060'; GERS = '28c213aa-f19c-48c4-bcfd-a9f2e7c92b2d'; NAME = 'Point Defiance Streetcar Station'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -14, 14, -7, 7  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 5.2)
    f.gable_roof(-14, 14, -7, 7, 5.2, 8.4, axis='x', over=0.35)
    # openings: front 7 bays x 1 floor(s), sides 2 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86]:
        f.arch([X0,Y0], [X1,Y0], t, 0.95, 1.56, 4.26)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 1.56, 4.26)
    for t in [0.14, 0.86]:
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 1.56, 4.26)
    for t in [0.14, 0.86]:
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 1.56, 4.26)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.62, 0.5, 0.42, 1], "roofColor": [0.42, 0.38, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 5.2, "totalHeightM": 8.4,
             "heightNote": 'Eave 5.2m inferred.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.517561, 47.3073915], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 5.2m inferred.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
