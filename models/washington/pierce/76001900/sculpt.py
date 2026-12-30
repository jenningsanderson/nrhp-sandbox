#!/usr/bin/env python3
"""Ryan House — manual bespoke sculpt, pierce County WA.
Photo: Ryan House front gable porch side wing. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 2e25980e-ff26-49bc-a865-0021bd9a0c6f): 16.0x12.0 m in frame az 90,
area 285 m2, fill 0.64; sculpt origin = footprint vertex-mean
anchor [-122.2386055, 47.2030612]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'2e25980e-ff26-49bc-a865-0021bd9a0c6f','version':4,
  'outline':[[-122.2385586,47.2030404],[-122.2384816,47.2030456],[-122.2384951,47.2031368],[-122.238604,47.2031293],[-122.2386077,47.2031546],[-122.2387352,47.2031458],[-122.2387178,47.2030286],[-122.2386609,47.2030325],[-122.2386481,47.2029459],[-122.2385456,47.2029529],[-122.2385586,47.2030404]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '76001900'; GERS = '2e25980e-ff26-49bc-a865-0021bd9a0c6f'; NAME = 'Ryan House'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -8, 8, -6, 6  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 5.8)
    f.walls_rect(-8.0, -1.6, -2.4, 5.4, 3.8)  # side wing photo
    f.gable_roof(-8.0, -1.6, -2.4, 5.4, 3.8, 6.0, axis='x', over=0.35)
    f.gable_roof(-8, 8, -6, 6, 5.8, 9.0, axis='y', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.87, 2.38, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 3.77, 5.28, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.87, 2.38, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 3.77, 5.28, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.87, 2.38, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 3.77, 5.28, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.87, 2.38, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 3.77, 5.28, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -7.68, 7.68, -9.6, -6.0, 0, 0.5)
    f.shed_roof(-7.68, 7.68, -9.6, -6.0, 3.2, 3.9, low_side='y0', over=0.25)
    f.column(-7.68, -9.35, 0.5, 3.2, r=0.11)
    f.column(-4.61, -9.35, 0.5, 3.2, r=0.11)
    f.column(-1.54, -9.35, 0.5, 3.2, r=0.11)
    f.column(1.54, -9.35, 0.5, 3.2, r=0.11)
    f.column(4.61, -9.35, 0.5, 3.2, r=0.11)
    f.column(7.68, -9.35, 0.5, 3.2, r=0.11)
    f.chimney(-4.8, 0.0, 7.8, 9.8, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.86, 0.82, 0.74, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 5.8, "totalHeightM": 9.0,
             "heightNote": 'Eave 5.8m ridge 9.0m; Overture h 5.6m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.2386055, 47.2030612], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 5.8m ridge 9.0m; Overture h 5.6m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
