#!/usr/bin/env python3
"""Silver Creek Ranger Station — manual bespoke sculpt, pierce County WA.
Photo: small log ranger cabin steep roof. S7 cached.
Footprint (Overture 2026-12-16.0, GERS a0b54dbb-23e3-4911-8289-7d2154ace94b): 12.0x8.0 m in frame az 90,
area 177 m2, fill 0.79; sculpt origin = footprint vertex-mean
anchor [-121.5356028, 46.989401]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'a0b54dbb-23e3-4911-8289-7d2154ace94b','version':2,
  'outline':[[-121.5356433,46.9895037],[-121.5356675,46.9893043],[-121.5355623,46.9892984],[-121.5355381,46.9894978],[-121.5356433,46.9895037]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '91000707'; GERS = 'a0b54dbb-23e3-4911-8289-7d2154ace94b'; NAME = 'Silver Creek Ranger Station'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -6, 6, -4, 4  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 2.9)
    f.gable_roof(-6, 6, -4, 4, 2.9, 5.0, axis='x', over=0.35)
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
    f.box("trim", -5.4, 5.4, -6.4, -4.0, 0, 0.3)
    f.shed_roof(-5.4, 5.4, -6.4, -4.0, 2.7, 3.4, low_side='y0', over=0.25)
    f.column(-5.4, -6.15, 0.3, 2.7, r=0.11)
    f.column(0.0, -6.15, 0.3, 2.7, r=0.11)
    f.column(5.4, -6.15, 0.3, 2.7, r=0.11)
    f.chimney(4.2, 0.0, 3.8, 5.8, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.55, 0.45, 0.36, 1], "roofColor": [0.45, 0.42, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 2.9, "totalHeightM": 5.0,
             "heightNote": 'Eave 2.9m ridge 5.0m; Overture h 6.2m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-121.5356028, 46.989401], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 2.9m ridge 5.0m; Overture h 6.2m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
