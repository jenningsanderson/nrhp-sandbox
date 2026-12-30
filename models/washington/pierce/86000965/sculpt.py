#!/usr/bin/env python3
"""Engine House No. 11 — manual bespoke sculpt, pierce County WA.
Photo+S7 cached: fire station apparatus bays, form/materials from photo.
Footprint (Overture 2026-12-16.0, GERS e97521af-ea6e-47a6-aa99-8a747d3e442a): 22.4x16.6 m in frame az 89.7,
area 371 m2, fill 0.99; sculpt origin = footprint vertex-mean
anchor [-122.4211547, 47.2229668]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'e97521af-ea6e-47a6-aa99-8a747d3e442a','version':2,
  'outline':[[-122.4213239,47.2230286],[-122.4213227,47.2228782],[-122.4210278,47.2228792],[-122.421028,47.2229563],[-122.421029,47.2230297],[-122.4211965,47.2230291],[-122.4213239,47.2230286]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '86000965'; GERS = 'e97521af-ea6e-47a6-aa99-8a747d3e442a'; NAME = 'Engine House No. 11'
AZ = 89.7  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -12.77, 9.59, -9.74, 6.91  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 5.6)
    f.gable_roof(-12.77, 9.59, -9.74, 6.91, 5.6, 8.8, axis='x', over=0.35)
    # openings: front 2 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 3.0, 0.35, 2.38, mullions=3)  # storefront bay
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 3.64, 5.1, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.35, 2.38, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 3.64, 5.1, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.35, 2.38, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 3.64, 5.1, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.35, 2.38, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 3.64, 5.1, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.cylinder(-1.59, -1.42, 8.4, 9.68, r=0.85, mat="trim", seg=8)  # cupola
    f.cylinder(-1.59, -1.42, 9.68, 10.4, r=1.05, mat="roof", seg=8, r_top=0.08)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.6, 0.42, 0.34, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 5.6, "totalHeightM": 8.8,
             "heightNote": 'Eave 5.6m ridge 8.8m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4211547, 47.2229668], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 5.6m ridge 8.8m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
