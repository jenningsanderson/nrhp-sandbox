#!/usr/bin/env python3
"""Longbranch School Gymnasium — manual bespoke sculpt, pierce County WA.
Photo: gymnasium huge steep gable roof low walls. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 8454aa0f-c7d1-416b-87e7-da7983a2b2a2): 33.4x18.8 m in frame az 91.0,
area 612 m2, fill 0.95; sculpt origin = footprint vertex-mean
anchor [-122.7597368, 47.2179108]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'8454aa0f-c7d1-416b-87e7-da7983a2b2a2','version':4,
  'outline':[[-122.7599537,47.2178285],[-122.7595138,47.2178231],[-122.7595286,47.2179925],[-122.759951,47.2179989],[-122.7599537,47.2178285]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '87001164'; GERS = '8454aa0f-c7d1-416b-87e7-da7983a2b2a2'; NAME = 'Longbranch School Gymnasium'
AZ = 91.0  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -16.37, 17.07, -9.39, 9.41  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 3.4)
    f.gable_roof(-16.37, 17.07, -9.39, 9.41, 3.4, 9.8, axis='x', over=0.35)
    # openings: front 7 bays x 1 floor(s), sides 2 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.8, 1.02, 2.79, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.8, 1.02, 2.79, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.8, 1.02, 2.79, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.8, 1.02, 2.79, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.5, 0.42, 0.34, 1], "roofColor": [0.36, 0.34, 0.32, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 3.4, "totalHeightM": 9.8,
             "heightNote": 'Eave 3.4m ridge 9.8m; Overture h 6.4m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.7597368, 47.2179108], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 3.4m ridge 9.8m; Overture h 6.4m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
