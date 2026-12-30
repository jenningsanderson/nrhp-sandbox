#!/usr/bin/env python3
"""Summerland Trail Shelter — manual bespoke sculpt, pierce County WA.
S7 cached, photos not digitized; trail shelter inferred labelled.
Footprint (Overture 2026-12-16.0, GERS b0043afe-f5f3-4f5f-9783-0fbe30f4145e): 7.0x5.0 m in frame az 90,
area 33 m2, fill 0.55; sculpt origin = footprint vertex-mean
anchor [-121.6590168, 46.8652228]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'b0043afe-f5f3-4f5f-9783-0fbe30f4145e','version':2,
  'outline':[[-121.6590292,46.8652583],[-121.6590667,46.8652097],[-121.6590044,46.8651872],[-121.6589669,46.8652358],[-121.6590292,46.8652583]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '91000185'; GERS = 'b0043afe-f5f3-4f5f-9783-0fbe30f4145e'; NAME = 'Summerland Trail Shelter'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -3.5, 3.5, -2.5, 2.5  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 2.6)
    f.gable_roof(-3.5, 3.5, -2.5, 2.5, 2.6, 4.4, axis='x', over=0.35)
    # openings: front 3 bays x 1 floor(s), sides 2 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.78, 2.13, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.78, 2.13, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.78, 2.13, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.78, 2.13, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -3.36, 3.36, -4.2, -2.5, 0, 0.2)
    f.shed_roof(-3.36, 3.36, -4.2, -2.5, 2.5, 3.2, low_side='y0', over=0.25)
    f.column(-3.36, -3.95, 0.2, 2.5, r=0.11)
    f.column(-1.12, -3.95, 0.2, 2.5, r=0.11)
    f.column(1.12, -3.95, 0.2, 2.5, r=0.11)
    f.column(3.36, -3.95, 0.2, 2.5, r=0.11)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('stone')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.58, 0.48, 0.38, 1], "roofColor": [0.45, 0.42, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 2.6, "totalHeightM": 4.4,
             "heightNote": 'Eave 2.6m inferred.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-121.6590168, 46.8652228], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 2.6m inferred.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
