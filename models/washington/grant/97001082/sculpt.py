#!/usr/bin/env python3
"""Bell Hotel — manual bespoke sculpt, grant County WA.
S7: 3-story U-plan brick hotel low hip shingle roof, wings courtyard arcade entry, 1947 1-story stucco commercial additions parapet. Photo: two hip wings additions street.
Footprint (Overture 2026-12-16.0, GERS 1822c129-d5bb-4401-b189-e3ddfdb4a7bf): 30.0x20.0 m in frame az 90,
area 461 m2, fill 0.51; sculpt origin = footprint vertex-mean
anchor [-119.5521776, 47.3205667]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'1822c129-d5bb-4401-b189-e3ddfdb4a7bf','version':1,
  'outline':[[-119.5523994,47.3205176],[-119.5520782,47.3204178],[-119.5519706,47.320569],[-119.5521183,47.3206173],[-119.5521683,47.3205471],[-119.5522205,47.3205642],[-119.552173,47.3206308],[-119.5522923,47.32067],[-119.5523994,47.3205176]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '97001082'; GERS = '1822c129-d5bb-4401-b189-e3ddfdb4a7bf'; NAME = 'Bell Hotel'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -15, 15, -10, 10  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 10.2)
    f.walls_rect(-16.5, -6.0, -16.4, -9.6, 3.6)  # 1947 commercial addition
    f.flat_roof(-16.5, -6.0, -16.4, -9.6, 3.6)
    f.walls_rect(6.0, 16.5, -16.4, -9.6, 3.6)  # 1947 commercial addition
    f.flat_roof(6.0, 16.5, -16.4, -9.6, 3.6)
    f.hip_roof(-15, 15, -10, 10, 10.2, 12.4, inset=8.4, over=0.35)
    # openings: front 7 bays x 3 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.02, 2.79, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.42, 6.19, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 7.82, 9.59, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.02, 2.79, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.42, 6.19, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 7.82, 9.59, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.02, 2.79, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.42, 6.19, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 7.82, 9.59, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.02, 2.79, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.42, 6.19, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 7.82, 9.59, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 3.6, 3.82, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 7.0, 7.22, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.52, 0.36, 0.3, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 10.2, "totalHeightM": 12.4,
             "heightNote": 'Eave 10.2m ridge 12.4m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-119.5521776, 47.3205667], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 10.2m ridge 12.4m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
