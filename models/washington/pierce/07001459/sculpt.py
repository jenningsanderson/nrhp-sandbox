#!/usr/bin/env python3
"""Beutel, Conrad F. & Annie K., House — manual bespoke sculpt, pierce County WA.
S7: 2.5-story Craftsman front gable cross gables, wide eaves exposed rafter tails braces, shingle siding, large brick chimney main facade, corner bay, wrap porch. Photos not digitized.
Footprint (Overture 2026-12-16.0, GERS 416c11bb-e171-48a7-a18e-0bca338dff09): 14.0x12.0 m in frame az 90,
area 205 m2, fill 0.5; sculpt origin = footprint vertex-mean
anchor [-122.4620154, 47.26762]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'416c11bb-e171-48a7-a18e-0bca338dff09','version':2,
  'outline':[[-122.4619426,47.2676807],[-122.4620005,47.2676987],[-122.4620584,47.2676126],[-122.4621217,47.2676323],[-122.4621476,47.2675938],[-122.4620811,47.2675731],[-122.4620723,47.2675863],[-122.462061,47.2675828],[-122.4620509,47.2675978],[-122.4618888,47.2675474],[-122.4618206,47.2676489],[-122.4619392,47.2676858],[-122.4619426,47.2676807]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '07001459'; GERS = '416c11bb-e171-48a7-a18e-0bca338dff09'; NAME = 'Beutel, Conrad F. & Annie K., House'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -7, 7, -6, 6  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 7.2)
    f.walls_rect(-7.0, -2.8, -3.0, 4.2, 6.0)  # cross gable
    f.gable_roof(-7.0, -2.8, -3.0, 4.2, 6.0, 8.6, axis='x', over=0.35)
    f.walls_rect(2.8, 7.0, -3.0, 4.2, 6.0)  # cross gable
    f.gable_roof(2.8, 7.0, -3.0, 4.2, 6.0, 8.6, axis='x', over=0.35)
    f.gable_roof(-7, 7, -6, 6, 7.2, 10.8, axis='y', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.08, 2.95, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.68, 6.55, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.08, 2.95, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.68, 6.55, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.08, 2.95, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.68, 6.55, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.08, 2.95, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.68, 6.55, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -6.3, 6.3, -9.36, -6.0, 0, 0.5)
    f.shed_roof(-6.3, 6.3, -9.36, -6.0, 3.2, 3.9, low_side='y0', over=0.25)
    f.column(-6.3, -9.11, 0.5, 3.2, r=0.11)
    f.column(-3.15, -9.11, 0.5, 3.2, r=0.11)
    f.column(0.0, -9.11, 0.5, 3.2, r=0.11)
    f.column(3.15, -9.11, 0.5, 3.2, r=0.11)
    f.column(6.3, -9.11, 0.5, 3.2, r=0.11)
    f.chimney(0.0, -5.04, 9.6, 11.4, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.58, 0.5, 0.42, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 7.2, "totalHeightM": 10.8,
             "heightNote": 'Eave 7.2m ridge 10.8m; Overture h 6.72m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4620154, 47.26762], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 7.2m ridge 10.8m; Overture h 6.72m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
