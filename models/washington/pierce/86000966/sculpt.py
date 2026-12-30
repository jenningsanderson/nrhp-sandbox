#!/usr/bin/env python3
"""Fire Station No. 10 — manual bespoke sculpt, pierce County WA.
Photo+S7 cached: fire station apparatus bays, form/materials from photo.
Footprint (Overture 2026-12-16.0, GERS d4803977-39b5-48a0-a8bc-91ae4d8efc91): 18.0x15.4 m in frame az 90.3,
area 235 m2, fill 0.84; sculpt origin = footprint vertex-mean
anchor [-122.4415651, 47.1903337]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'d4803977-39b5-48a0-a8bc-91ae4d8efc91','version':2,
  'outline':[[-122.4416402,47.1903337],[-122.4416416,47.1902644],[-122.4414578,47.1902617],[-122.4414552,47.1903364],[-122.4414719,47.1903364],[-122.4414686,47.1904007],[-122.4416925,47.190402],[-122.4416932,47.1903346],[-122.4416402,47.1903337]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '86000966'; GERS = 'd4803977-39b5-48a0-a8bc-91ae4d8efc91'; NAME = 'Fire Station No. 10'
AZ = 90.3  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -9.7, 8.3, -7.95, 7.44  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 3.8)
    f.gable_roof(-9.7, 8.3, -7.95, 7.44, 3.8, 6.6, axis='x', over=0.35)
    # openings: front 2 bays x 1 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 3.0, 0.35, 3.23, mullions=3)  # storefront bay
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.35, 3.23, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.35, 3.23, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.35, 3.23, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.cylinder(-0.7, -0.25, 6.2, 7.48, r=0.85, mat="trim", seg=8)  # cupola
    f.cylinder(-0.7, -0.25, 7.48, 8.2, r=1.05, mat="roof", seg=8, r_top=0.08)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.6, 0.46, 0.38, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 3.8, "totalHeightM": 6.6,
             "heightNote": 'Eave 3.8m ridge 6.6m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4415651, 47.1903337], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 3.8m ridge 6.6m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
