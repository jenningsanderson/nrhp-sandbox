#!/usr/bin/env python3
"""Drum, Henry, House — manual bespoke sculpt, pierce County WA.
Photo: tall dark Victorian house steep front gable bay windows turret-like corner. S7 cached.
Footprint (Overture 2026-12-16.0, GERS d7a64ace-f292-4baa-b40b-320cb11c34dc): 14.0x12.0 m in frame az 90,
area 154 m2, fill 0.5; sculpt origin = footprint vertex-mean
anchor [-122.4464327, 47.2638431]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'d7a64ace-f292-4baa-b40b-320cb11c34dc','version':2,
  'outline':[[-122.4463343,47.2638952],[-122.4463535,47.2639175],[-122.4465428,47.2638425],[-122.4465304,47.2638281],[-122.4465478,47.2638212],[-122.4465111,47.2637785],[-122.446458,47.2637995],[-122.4464497,47.2637899],[-122.4462805,47.2638569],[-122.4463187,47.2639013],[-122.4463343,47.2638952]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '77001351'; GERS = 'd7a64ace-f292-4baa-b40b-320cb11c34dc'; NAME = 'Drum, Henry, House'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -7, 7, -6, 6  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 7.4)
    f.gable_roof(-7, 7, -6, 6, 7.4, 11.4, axis='y', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.11, 3.03, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.81, 6.73, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.11, 3.03, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.81, 6.73, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.11, 3.03, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.81, 6.73, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.11, 3.03, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.81, 6.73, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # tower/belfry (evidence): corner bay/turret photo
    f.walls_rect(3.08, 7.0, -7.44, -4.08, 9.5)
    f.hip_roof(3.08, 7.0, -7.44, -4.08, 9.5, 12.4, inset=1.61, over=0.3)
    f.arch([3.08,-7.44], [7.0,-7.44], 0.5, 0.8, 7.3, 9.1)  # belfry opening
    f.chimney(0.0, 0.0, 10.2, 12.0, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.55, 0.42, 0.34, 1], "roofColor": [0.36, 0.34, 0.32, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 7.4, "totalHeightM": 11.4,
             "heightNote": 'Eave 7.4m ridge 11.4m; Overture h 9.4m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4464327, 47.2638431], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 7.4m ridge 11.4m; Overture h 9.4m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
