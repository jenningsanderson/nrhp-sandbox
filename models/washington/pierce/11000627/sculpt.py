#!/usr/bin/env python3
"""Skansie, Andrew & Bertha, Net Shed and House — manual bespoke sculpt, pierce County WA.
S7 cached, photos not digitized; net shed + house form inferred labelled.
Footprint (Overture 2026-12-16.0, GERS f89e92ae-10d8-4119-8756-dfa378054f48): 24.0x12.0 m in frame az 90,
area 343 m2, fill 0.42; sculpt origin = footprint vertex-mean
anchor [-122.5826182, 47.3321171]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'f89e92ae-10d8-4119-8756-dfa378054f48','version':2,
  'outline':[[-122.5825613,47.3322546],[-122.5827985,47.3320433],[-122.582675,47.3319797],[-122.5824379,47.3321909],[-122.5825613,47.3322546]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '11000627'; GERS = 'f89e92ae-10d8-4119-8756-dfa378054f48'; NAME = 'Skansie, Andrew & Bertha, Net Shed and House'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -12, 12, -6, 6  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 4.6)
    f.walls_rect(3.6, 12.0, -7.2, 4.8, 5.8)  # house portion
    f.gable_roof(3.6, 12.0, -7.2, 4.8, 5.8, 8.6, axis='y', over=0.35)
    f.gable_roof(-12, 12, -6, 6, 4.6, 7.6, axis='x', over=0.35)
    # openings: front 5 bays x 2 floor(s), sides 2 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.69, 1.89, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 2.99, 4.19, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.69, 1.89, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 2.99, 4.19, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.69, 1.89, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 2.99, 4.19, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.69, 1.89, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 2.99, 4.19, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.72, 0.64, 0.54, 1], "roofColor": [0.42, 0.4, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 4.6, "totalHeightM": 7.6,
             "heightNote": 'Eave 4.6m; Overture h 4.2m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.5826182, 47.3321171], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 4.6m; Overture h 4.2m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
