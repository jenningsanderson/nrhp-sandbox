#!/usr/bin/env python3
"""Dieringer School — manual bespoke sculpt, pierce County WA.
Photo: low brick school long block tall chimney stack, smaller gable building. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 6ccfe381-b0dc-49ab-9cf4-d123a58fd4ab): 50.0x22.0 m in frame az 90,
area 1484 m2, fill 0.75; sculpt origin = footprint vertex-mean
anchor [-122.2267345, 47.2407654]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'6ccfe381-b0dc-49ab-9cf4-d123a58fd4ab','version':2,
  'outline':[[-122.227072,47.2407449],[-122.2270702,47.2405919],[-122.2264292,47.2405954],[-122.2264301,47.2406727],[-122.2265363,47.2406721],[-122.2265365,47.2406913],[-122.2267039,47.2406904],[-122.2267056,47.2408394],[-122.2265294,47.2408403],[-122.2265296,47.2408607],[-122.2264312,47.2408612],[-122.2264321,47.2409413],[-122.2270704,47.2409379],[-122.2270686,47.2407813],[-122.2271035,47.2407812],[-122.2271031,47.2407447],[-122.227072,47.2407449]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '97000324'; GERS = '6ccfe381-b0dc-49ab-9cf4-d123a58fd4ab'; NAME = 'Dieringer School'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -25, 25, -11, 11  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 4.4)
    f.gable_roof(-25, 25, -11, 11, 4.4, 7.0, axis='x', over=0.35)
    # openings: front 9 bays x 1 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.23, 0.32, 0.41, 0.5, 0.59, 0.68, 0.77, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 1.4, 1.32, 3.61, mullions=2)
    for t in [0.14, 0.243, 0.346, 0.449, 0.551, 0.654, 0.757, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 1.4, 1.32, 3.61, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 1.4, 1.32, 3.61, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 1.4, 1.32, 3.61, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.chimney(20.0, 0.0, 5.8, 14.0, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.62, 0.46, 0.38, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 4.4, "totalHeightM": 7.0,
             "heightNote": 'Eave 4.4m ridge 7.0m stack 14m; Overture h 5.3m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.2267345, 47.2407654], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 4.4m ridge 7.0m stack 14m; Overture h 5.3m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
