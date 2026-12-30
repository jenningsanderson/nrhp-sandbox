#!/usr/bin/env python3
"""Rhodes, Henry A. and Birdella, House — manual bespoke sculpt, pierce County WA.
Photo: hip-roof house dormer bay windows porch. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 0148cb9a-9115-472b-be9e-1c18eda85c97): 16.0x14.0 m in frame az 90,
area 304 m2, fill 0.53; sculpt origin = footprint vertex-mean
anchor [-122.4593211, 47.2640002]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'0148cb9a-9115-472b-be9e-1c18eda85c97','version':2,
  'outline':[[-122.4592431,47.2640999],[-122.4592728,47.2640592],[-122.4594013,47.2641023],[-122.4595146,47.2639426],[-122.4593858,47.2638995],[-122.4593564,47.2639399],[-122.4593213,47.2639277],[-122.4592822,47.2639817],[-122.4592544,47.263972],[-122.4591793,47.2640776],[-122.4592431,47.2640999]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '06000670'; GERS = '0148cb9a-9115-472b-be9e-1c18eda85c97'; NAME = 'Rhodes, Henry A. and Birdella, House'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -8, 8, -7, 7  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 6.6)
    f.hip_roof(-8, 8, -7, 7, 6.6, 10.4, inset=5.88, over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.99, 2.71, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.29, 6.01, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.99, 2.71, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.29, 6.01, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.99, 2.71, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.29, 6.01, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.99, 2.71, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.29, 6.01, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", 0.8, 7.68, -10.64, -7.0, 0, 0.5)
    f.shed_roof(0.8, 7.68, -10.64, -7.0, 3.2, 3.9, low_side='y0', over=0.25)
    f.column(0.8, -10.39, 0.5, 3.2, r=0.11)
    f.column(4.24, -10.39, 0.5, 3.2, r=0.11)
    f.column(7.68, -10.39, 0.5, 3.2, r=0.11)
    f.chimney(0.0, 0.0, 9.2, 11.2, w=0.75)
    f.box("wall", -0.55, 0.55, -5.08, -3.88, 6.4, 7.75)  # dormer
    f.gable_roof(-0.55, 0.55, -5.08, -3.88, 7.75, 8.35, axis="y", over=0.15)
    f.rect([-0.55,-5.08], [0.55,-5.08], 0.5, 0.65, 6.75, 7.6, mullions=1)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.8, 0.74, 0.64, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.6, "totalHeightM": 10.4,
             "heightNote": 'Eave 6.6m ridge 10.4m; Overture h 6.5m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4593211, 47.2640002], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 6.6m ridge 10.4m; Overture h 6.5m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
