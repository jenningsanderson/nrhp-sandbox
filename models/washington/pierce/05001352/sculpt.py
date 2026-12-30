#!/usr/bin/env python3
"""Lynn, C.O., Co. Funeral Home — manual bespoke sculpt, pierce County WA.
S7 cached, photos not digitized; funeral home large hip-roof form inferred labelled.
Footprint (Overture 2026-12-16.0, GERS 8dab9e45-0a22-4ce9-81e1-98c1dcb77f09): 40.0x22.0 m in frame az 90,
area 1678 m2, fill 0.68; sculpt origin = footprint vertex-mean
anchor [-122.4448542, 47.2564186]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'8dab9e45-0a22-4ce9-81e1-98c1dcb77f09','version':2,
  'outline':[[-122.4446185,47.2566146],[-122.4448828,47.2565859],[-122.4448941,47.2566339],[-122.4451391,47.2566073],[-122.4450957,47.2564227],[-122.444822,47.2564524],[-122.4448045,47.2563781],[-122.4450575,47.2563507],[-122.4450108,47.2561521],[-122.4445489,47.2562022],[-122.444522,47.2562051],[-122.4446185,47.2566146]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '05001352'; GERS = '8dab9e45-0a22-4ce9-81e1-98c1dcb77f09'; NAME = 'Lynn, C.O., Co. Funeral Home'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -20, 20, -11, 11  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 7.2)
    f.hip_roof(-20, 20, -11, 11, 7.2, 10.4, inset=9.24, over=0.35)
    # openings: front 7 bays x 2 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.08, 2.95, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.68, 6.55, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.08, 2.95, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.68, 6.55, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.08, 2.95, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.68, 6.55, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.08, 2.95, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.68, 6.55, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -8.0, 8.0, -16.28, -11.0, 0, 0.4)
    f.shed_roof(-8.0, 8.0, -16.28, -11.0, 3.6, 4.3, low_side='y0', over=0.25)
    f.column(-8.0, -16.03, 0.4, 3.6, r=0.11)
    f.column(-2.67, -16.03, 0.4, 3.6, r=0.11)
    f.column(2.67, -16.03, 0.4, 3.6, r=0.11)
    f.column(8.0, -16.03, 0.4, 3.6, r=0.11)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.72, 0.64, 0.54, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 7.2, "totalHeightM": 10.4,
             "heightNote": 'Eave 7.2m inferred; Overture h 6.4m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4448542, 47.2564186], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 7.2m inferred; Overture h 6.4m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
