#!/usr/bin/env python3
"""Old City Hall — manual bespoke sculpt, pierce County WA.
Photo: Old City Hall brick block tall clock tower. S7 cached.
Footprint (Overture 2026-12-16.0, GERS cfac1076-1df7-4a45-9cfd-a10d255190bb): 40.0x22.0 m in frame az 90,
area 1123 m2, fill 0.63; sculpt origin = footprint vertex-mean
anchor [-122.4399715, 47.2575149]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'cfac1076-1df7-4a45-9cfd-a10d255190bb','version':2,
  'outline':[[-122.4398074,47.2574934],[-122.4399814,47.2577759],[-122.4402456,47.2576988],[-122.4401543,47.2573401],[-122.4398837,47.2573734],[-122.4397569,47.2574079],[-122.4398074,47.2574934]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '74001973'; GERS = 'cfac1076-1df7-4a45-9cfd-a10d255190bb'; NAME = 'Old City Hall'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -20, 20, -11, 11  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 15.4)
    f.hip_roof(-20, 20, -11, 11, 15.4, 17.8, inset=9.24, over=0.35)
    # openings: front 9 bays x 4 floor(s), sides 5 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.23, 0.32, 0.41, 0.5, 0.59, 0.68, 0.77, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 1.2, 1.16, 3.16, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.2, 5.0, 7.01, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.2, 8.86, 10.86, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.2, 12.71, 14.71, mullions=2)
    for t in [0.14, 0.243, 0.346, 0.449, 0.551, 0.654, 0.757, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 1.2, 1.16, 3.16, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.2, 5.0, 7.01, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.2, 8.86, 10.86, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.2, 12.71, 14.71, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 1.2, 1.16, 3.16, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.2, 5.0, 7.01, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.2, 8.86, 10.86, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.2, 12.71, 14.71, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 1.2, 1.16, 3.16, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.2, 5.0, 7.01, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.2, 8.86, 10.86, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.2, 12.71, 14.71, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # tower/belfry (evidence): clock tower photo
    f.walls_rect(-3.2, 3.2, -3.96, 3.96, 30.0)
    f.hip_roof(-3.2, 3.2, -3.96, 3.96, 30.0, 34.5, inset=3.07, over=0.3)
    f.arch([-3.2,-3.96], [3.2,-3.96], 0.5, 0.8, 27.8, 29.6)  # belfry opening
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.6, 4.82, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 8.4, 8.62, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 12.2, 12.42, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.62, 0.48, 0.4, 1], "roofColor": [0.4, 0.36, 0.32, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 15.4, "totalHeightM": 17.8,
             "heightNote": 'Eave 15.4m tower 34.5m; Overture h 16.4m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4399715, 47.2575149], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 15.4m tower 34.5m; Overture h 16.4m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
