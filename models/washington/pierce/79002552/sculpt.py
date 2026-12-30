#!/usr/bin/env python3
"""Red Shield Inn — manual bespoke sculpt, pierce County WA.
Photo: Red Shield Inn long rustic lodge steep gables porch. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 4538adef-50e9-44ca-becf-9b5201586f20): 52.0x18.0 m in frame az 90,
area 388 m2, fill 0.42; sculpt origin = footprint vertex-mean
anchor [-122.6015746, 47.0970672]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'4538adef-50e9-44ca-becf-9b5201586f20','version':4,
  'outline':[[-122.6016986,47.0971594],[-122.6017845,47.09718],[-122.6018433,47.0970663],[-122.6015379,47.096993],[-122.6015404,47.0969882],[-122.6014044,47.0969555],[-122.6013506,47.0970595],[-122.6014317,47.0970789],[-122.6014401,47.0970627],[-122.6017145,47.0971285],[-122.6016986,47.0971594]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '79002552'; GERS = '4538adef-50e9-44ca-becf-9b5201586f20'; NAME = 'Red Shield Inn'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -26, 26, -9, 9  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 7.2)
    f.walls_rect(-26.0, -16.64, -11.16, 4.5, 7.2)  # end gable
    f.gable_roof(-26.0, -16.64, -11.16, 4.5, 7.2, 11.0, axis='y', over=0.35)
    f.walls_rect(16.64, 26.0, -11.16, 4.5, 7.2)  # end gable
    f.gable_roof(16.64, 26.0, -11.16, 4.5, 7.2, 11.0, axis='y', over=0.35)
    f.gable_roof(-26, 26, -9, 9, 7.2, 11.6, axis='x', over=0.35)
    # openings: front 11 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.212, 0.284, 0.356, 0.428, 0.5, 0.572, 0.644, 0.716, 0.788, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.08, 2.95, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.68, 6.55, mullions=2)
    for t in [0.14, 0.22, 0.3, 0.38, 0.46, 0.54, 0.62, 0.7, 0.78, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.08, 2.95, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.68, 6.55, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.08, 2.95, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.68, 6.55, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.08, 2.95, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.68, 6.55, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -24.96, 24.96, -13.32, -9.0, 0, 0.5)
    f.shed_roof(-24.96, 24.96, -13.32, -9.0, 3.4, 4.1, low_side='y0', over=0.25)
    f.column(-24.96, -13.07, 0.5, 3.4, r=0.11)
    f.column(-18.72, -13.07, 0.5, 3.4, r=0.11)
    f.column(-12.48, -13.07, 0.5, 3.4, r=0.11)
    f.column(-6.24, -13.07, 0.5, 3.4, r=0.11)
    f.column(0.0, -13.07, 0.5, 3.4, r=0.11)
    f.column(6.24, -13.07, 0.5, 3.4, r=0.11)
    f.column(12.48, -13.07, 0.5, 3.4, r=0.11)
    f.column(18.72, -13.07, 0.5, 3.4, r=0.11)
    f.column(24.96, -13.07, 0.5, 3.4, r=0.11)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.66, 0.54, 0.42, 1], "roofColor": [0.4, 0.36, 0.32, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 7.2, "totalHeightM": 11.6,
             "heightNote": 'Eave 7.2m ridge 11.6m; Overture h 3.9m rejected.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.6015746, 47.0970672], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 7.2m ridge 11.6m; Overture h 3.9m rejected.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
