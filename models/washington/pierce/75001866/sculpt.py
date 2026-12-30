#!/usr/bin/env python3
"""Engine House No. 9 — manual bespoke sculpt, pierce County WA.
Photo+S7 cached: fire station apparatus bays, form/materials from photo.
Footprint (Overture 2026-12-16.0, GERS cc4b39f0-cfc4-439f-a453-4b194aaea230): 25.7x21.9 m in frame az 90.0,
area 466 m2, fill 0.83; sculpt origin = footprint vertex-mean
anchor [-122.4733469, 47.2559132]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'cc4b39f0-cfc4-439f-a453-4b194aaea230','version':3,
  'outline':[[-122.4731507,47.2558229],[-122.4731507,47.2560205],[-122.4733987,47.2560205],[-122.4733987,47.2558962],[-122.4734912,47.2558963],[-122.4734912,47.2558229],[-122.4731507,47.2558229]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '75001866'; GERS = 'cc4b39f0-cfc4-439f-a453-4b194aaea230'; NAME = 'Engine House No. 9'
AZ = 90.0  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -10.9, 14.8, -10.0, 11.9  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 7.6)
    f.hip_roof(-10.9, 14.8, -10.0, 11.9, 7.6, 10.4, inset=9.2, over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 3.0, 0.35, 3.23, mullions=3)  # storefront bay
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.94, 6.92, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.35, 3.23, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.94, 6.92, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.35, 3.23, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.94, 6.92, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.35, 3.23, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.94, 6.92, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('stone')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.6, 0.44, 0.36, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 7.6, "totalHeightM": 10.4,
             "heightNote": 'Eave 7.6m ridge 10.4m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4733469, 47.2559132], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 7.6m ridge 10.4m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
