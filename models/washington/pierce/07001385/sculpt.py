#!/usr/bin/env python3
"""Lord--Heuston House — manual bespoke sculpt, pierce County WA.
Photo+S7 cached house form.
Footprint (Overture 2026-12-16.0, GERS 4e90a193-c804-4543-8384-62671de7b066): 16.6x12.4 m in frame az 179.6,
area 195 m2, fill 0.94; sculpt origin = footprint vertex-mean
anchor [-122.4764781, 47.2740347]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'4e90a193-c804-4543-8384-62671de7b066','version':2,
  'outline':[[-122.4765598,47.273958],[-122.4764197,47.2739587],[-122.47642,47.273986],[-122.4763964,47.2739861],[-122.4763976,47.2741085],[-122.4765354,47.2741079],[-122.4765352,47.2740862],[-122.476561,47.2740861],[-122.4765598,47.273958]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '07001385'; GERS = '4e90a193-c804-4543-8384-62671de7b066'; NAME = 'Lord--Heuston House'
AZ = 179.6  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -8.16, 8.46, -6.26, 6.16  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 6.2)
    f.hip_roof(-8.16, 8.46, -6.26, 6.16, 6.2, 8.6, inset=5.22, over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.93, 2.54, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.03, 5.64, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.93, 2.54, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.03, 5.64, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.93, 2.54, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.03, 5.64, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.93, 2.54, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.03, 5.64, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -7.33, 7.63, -9.74, -6.26, 0, 0.5)
    f.shed_roof(-7.33, 7.63, -9.74, -6.26, 3.2, 3.9, low_side='y0', over=0.25)
    f.column(-7.33, -9.49, 0.5, 3.2, r=0.11)
    f.column(-3.59, -9.49, 0.5, 3.2, r=0.11)
    f.column(0.15, -9.49, 0.5, 3.2, r=0.11)
    f.column(3.89, -9.49, 0.5, 3.2, r=0.11)
    f.column(7.63, -9.49, 0.5, 3.2, r=0.11)
    f.chimney(0.15, -0.05, 7.4, 9.4, w=0.75)
    f.box("wall", -0.4, 0.7, -4.62, -3.42, 6.0, 7.35)  # dormer
    f.gable_roof(-0.4, 0.7, -4.62, -3.42, 7.35, 7.95, axis="y", over=0.15)
    f.rect([-0.4,-4.62], [0.7,-4.62], 0.5, 0.65, 6.35, 7.2, mullions=1)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.55, 0.5, 0.44, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.2, "totalHeightM": 8.6,
             "heightNote": 'Eave 6.2m ridge 8.6m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4764781, 47.2740347], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 6.2m ridge 8.6m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
