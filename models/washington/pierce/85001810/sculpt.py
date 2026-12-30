#!/usr/bin/env python3
"""Murray, Frederick H., House — manual bespoke sculpt, pierce County WA.
Photo: Shingle house very steep gables stone base dormers porch. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 6beb0cb1-2448-403d-a3cc-79498d8995d4): 18.0x14.0 m in frame az 90,
area 252 m2, fill 0.6; sculpt origin = footprint vertex-mean
anchor [-122.4584291, 47.2587043]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'6beb0cb1-2448-403d-a3cc-79498d8995d4','version':2,
  'outline':[[-122.4584918,47.2587617],[-122.4585329,47.258699],[-122.4585049,47.2586905],[-122.4585338,47.2586463],[-122.4584737,47.2586281],[-122.4584675,47.2586376],[-122.4583875,47.2586135],[-122.4583433,47.258681],[-122.4583032,47.2586689],[-122.4582504,47.2587496],[-122.4583827,47.2587895],[-122.4584018,47.2587604],[-122.4584602,47.258778],[-122.4584743,47.2587565],[-122.4584918,47.2587617]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '85001810'; GERS = '6beb0cb1-2448-403d-a3cc-79498d8995d4'; NAME = 'Murray, Frederick H., House'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -9, 9, -7, 7  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 5.2)
    f.walls_rect(X0, X1, Y0, Y1, 2.2, mat="accent")  # raised foundation/base (evidence)
    f.walls_rect(2.16, 9.0, -4.9, 3.5, 5.2)  # cross gable photo
    f.gable_roof(2.16, 9.0, -4.9, 3.5, 5.2, 10.2, axis='y', over=0.35)
    f.gable_roof(-9, 9, -7, 7, 5.2, 11.6, axis='y', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.78, 2.13, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 3.38, 4.73, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.78, 2.13, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 3.38, 4.73, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.78, 2.13, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 3.38, 4.73, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.78, 2.13, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 3.38, 4.73, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -2.7, 8.64, -10.92, -7.0, 0, 0.6)
    f.shed_roof(-2.7, 8.64, -10.92, -7.0, 3.4, 4.1, low_side='y0', over=0.25)
    f.column(-2.7, -10.67, 0.6, 3.4, r=0.11)
    f.column(1.08, -10.67, 0.6, 3.4, r=0.11)
    f.column(4.86, -10.67, 0.6, 3.4, r=0.11)
    f.column(8.64, -10.67, 0.6, 3.4, r=0.11)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.62, 0.52, 0.42, 1], "roofColor": [0.36, 0.34, 0.32, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 5.2, "totalHeightM": 11.6,
             "heightNote": 'Eave 5.2m ridge 11.6m; Overture h 6.5m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4584291, 47.2587043], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 5.2m ridge 11.6m; Overture h 6.5m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
