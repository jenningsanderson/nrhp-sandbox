#!/usr/bin/env python3
"""White River Patrol Cabin — manual bespoke sculpt, pierce County WA.
S7 cached, photos not digitized; NPS patrol cabin inferred labelled.
Footprint (Overture 2026-12-16.0, GERS 68d2b3dc-3326-4cce-8da1-a6fd5ce5137c): 9.0x7.0 m in frame az 90,
area 54 m2, fill 0.6; sculpt origin = footprint vertex-mean
anchor [-121.6388139, 46.9024402]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'68d2b3dc-3326-4cce-8da1-a6fd5ce5137c','version':1,
  'outline':[[-121.6387705,46.9024792],[-121.6388835,46.9024523],[-121.6388574,46.9024012],[-121.6387444,46.9024281],[-121.6387705,46.9024792]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '91000190'; GERS = '68d2b3dc-3326-4cce-8da1-a6fd5ce5137c'; NAME = 'White River Patrol Cabin'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -4.5, 4.5, -3.5, 3.5  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 2.8)
    f.gable_roof(-4.5, 4.5, -3.5, 3.5, 2.8, 4.8, axis='x', over=0.35)
    # openings: front 2 bays x 1 floor(s), sides 2 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.84, 2.3, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.84, 2.3, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.84, 2.3, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.84, 2.3, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -4.05, 4.05, -5.6, -3.5, 0, 0.3)
    f.shed_roof(-4.05, 4.05, -5.6, -3.5, 2.6, 3.3, low_side='y0', over=0.25)
    f.column(-4.05, -5.35, 0.3, 2.6, r=0.11)
    f.column(0.0, -5.35, 0.3, 2.6, r=0.11)
    f.column(4.05, -5.35, 0.3, 2.6, r=0.11)
    f.chimney(3.15, 0.0, 3.6, 5.6, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.58, 0.48, 0.38, 1], "roofColor": [0.45, 0.42, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 2.8, "totalHeightM": 4.8,
             "heightNote": 'Eave 2.8m inferred.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-121.6388139, 46.9024402], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 2.8m inferred.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
