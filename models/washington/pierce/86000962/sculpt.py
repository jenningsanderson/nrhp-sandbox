#!/usr/bin/env python3
"""Fire Station No. 14 — manual bespoke sculpt, pierce County WA.
Photo+S7 cached: fire station apparatus bays, form/materials from photo.
Footprint (Overture 2026-12-16.0, GERS 54c28053-1161-4a96-b86c-5a470ec362bf): 18.1x15.3 m in frame az 0.7,
area 232 m2, fill 0.83; sculpt origin = footprint vertex-mean
anchor [-122.5001283, 47.2860713]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'54c28053-1161-4a96-b86c-5a470ec362bf','version':2,
  'outline':[[-122.500223,47.2861253],[-122.5002248,47.2859713],[-122.5001264,47.2859713],[-122.5001255,47.2860098],[-122.5000209,47.2860098],[-122.5000191,47.286132],[-122.5001175,47.2861335],[-122.5001175,47.2861174],[-122.5001546,47.2861174],[-122.5001541,47.2861253],[-122.500223,47.2861253]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '86000962'; GERS = '54c28053-1161-4a96-b86c-5a470ec362bf'; NAME = 'Fire Station No. 14'
AZ = 0.7  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -11.18, 6.91, -8.18, 7.17  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 3.8)
    f.gable_roof(-11.18, 6.91, -8.18, 7.17, 3.8, 6.6, axis='x', over=0.35)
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
    f.cylinder(-2.13, -0.5, 6.2, 7.48, r=0.85, mat="trim", seg=8)  # cupola
    f.cylinder(-2.13, -0.5, 7.48, 8.2, r=1.05, mat="roof", seg=8, r_top=0.08)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('stone')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.72, 0.64, 0.54, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 3.8, "totalHeightM": 6.6,
             "heightNote": 'Eave 3.8m ridge 6.6m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.5001283, 47.2860713], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 3.8m ridge 6.6m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
