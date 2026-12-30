#!/usr/bin/env python3
"""St. Andrews Patrol Cabin — manual bespoke sculpt, pierce County WA.
S7 cached, photos not digitized; NPS patrol cabin inferred labelled.
Footprint (Overture 2026-12-16.0, GERS fa0ae474-49c7-486c-90fa-5756c4b64cf5): 10.0x8.0 m in frame az 90,
area 186 m2, fill 0.9; sculpt origin = footprint vertex-mean
anchor [-121.9043075, 46.8355278]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'fa0ae474-49c7-486c-90fa-5756c4b64cf5','version':1,
  'outline':[[-121.9042235,46.8355931],[-121.9044022,46.8355859],[-121.9043916,46.8354626],[-121.9042129,46.8354698],[-121.9042235,46.8355931]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '91000188'; GERS = 'fa0ae474-49c7-486c-90fa-5756c4b64cf5'; NAME = 'St. Andrews Patrol Cabin'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -5, 5, -4, 4  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 2.9)
    f.gable_roof(-5, 5, -4, 4, 2.9, 5.2, axis='x', over=0.35)
    # openings: front 3 bays x 1 floor(s), sides 2 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.87, 2.38, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.87, 2.38, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.87, 2.38, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.87, 2.38, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -4.8, 4.8, -6.56, -4.0, 0, 0.3)
    f.shed_roof(-4.8, 4.8, -6.56, -4.0, 2.7, 3.4, low_side='y0', over=0.25)
    f.column(-4.8, -6.31, 0.3, 2.7, r=0.11)
    f.column(-1.6, -6.31, 0.3, 2.7, r=0.11)
    f.column(1.6, -6.31, 0.3, 2.7, r=0.11)
    f.column(4.8, -6.31, 0.3, 2.7, r=0.11)
    f.chimney(0.0, 0.0, 4.0, 6.0, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('stone')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.58, 0.48, 0.38, 1], "roofColor": [0.45, 0.42, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 2.9, "totalHeightM": 5.2,
             "heightNote": 'Eave 2.9m inferred.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-121.9043075, 46.8355278], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 2.9m inferred.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
