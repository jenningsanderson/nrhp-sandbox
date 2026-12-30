#!/usr/bin/env python3
"""Fox Island School — manual bespoke sculpt, pierce County WA.
Photo: low white school long grouped windows central entry gable. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 4049bc6e-bee9-4950-9a4b-e3844eee8e76): 22.1x20.1 m in frame az 1.3,
area 441 m2, fill 0.96; sculpt origin = footprint vertex-mean
anchor [-122.6214569, 47.2540034]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'4049bc6e-bee9-4950-9a4b-e3844eee8e76','version':2,
  'outline':[[-122.6213212,47.254101],[-122.6215861,47.254105],[-122.6215926,47.2539059],[-122.6213277,47.2539019],[-122.6213212,47.254101]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '87001167'; GERS = '4049bc6e-bee9-4950-9a4b-e3844eee8e76'; NAME = 'Fox Island School'
AZ = 1.3  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -11.03, 11.03, -10.05, 10.05  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 3.8)
    f.gable_roof(-11.03, 11.03, -10.05, 10.05, 3.8, 5.8, axis='x', over=0.35)
    # openings: front 7 bays x 1 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 1.8, 1.14, 3.12, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 1.8, 1.14, 3.12, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 1.8, 1.14, 3.12, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 1.8, 1.14, 3.12, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -1.32, 1.32, -14.87, -10.05, 0, 0.3)
    f.shed_roof(-1.32, 1.32, -14.87, -10.05, 3.0, 3.7, low_side='y0', over=0.25)
    f.column(-1.32, -14.62, 0.3, 3.0, r=0.11)
    f.column(1.32, -14.62, 0.3, 3.0, r=0.11)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.86, 0.84, 0.78, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 3.8, "totalHeightM": 5.8,
             "heightNote": 'Eave 3.8m ridge 5.8m; Overture h 5.5m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.6214569, 47.2540034], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 3.8m ridge 5.8m; Overture h 5.5m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
