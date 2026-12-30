#!/usr/bin/env python3
"""Grant County Courthouse — manual bespoke sculpt, grant County WA.
S7: 1917 2-story flat brick/terra cotta daylight basement neoclassical symmetrical, pedimented portico 4 Corinthian columns full stairs, pilaster bays entablature parapet. Photo: courthouse portico + annex.
Footprint (Overture 2026-12-16.0, GERS 9577d1c9-175b-4ef0-8149-a68b1a67227d): 40.0x24.0 m in frame az 90,
area 1733 m2, fill 0.47; sculpt origin = footprint vertex-mean
anchor [-119.5534559, 47.3219108]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'9577d1c9-175b-4ef0-8149-a68b1a67227d','version':1,
  'outline':[[-119.5534805,47.3218576],[-119.5535524,47.3217577],[-119.5533244,47.3216823],[-119.5532409,47.3217985],[-119.5531389,47.3219403],[-119.5533654,47.3220188],[-119.5534431,47.321917],[-119.5535047,47.3219374],[-119.5532986,47.3222208],[-119.5535118,47.3222906],[-119.5538686,47.3218062],[-119.5536507,47.3217341],[-119.5535461,47.3218793],[-119.5534805,47.3218576]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '75001850'; GERS = '9577d1c9-175b-4ef0-8149-a68b1a67227d'; NAME = 'Grant County Courthouse'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -20, 20, -12, 12  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 11.8)
    f.walls_rect(X0, X1, Y0, Y1, 3.2, mat="accent")  # raised foundation/base (evidence)
    f.flat_roof(-20, 20, -12, 12, 11.8)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 11.25, 11.8, "trim", 0.14)  # cornice/parapet band
    # openings: front 9 bays x 2 floor(s), sides 5 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.23, 0.32, 0.41, 0.5, 0.59, 0.68, 0.77, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.77, 4.84, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 7.67, 10.74, mullions=2)
    for t in [0.14, 0.243, 0.346, 0.449, 0.551, 0.654, 0.757, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.77, 4.84, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 7.67, 10.74, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.77, 4.84, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 7.67, 10.74, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.77, 4.84, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 7.67, 10.74, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.box("trim", -5.0, 5.0, Y0-2.2, Y0+0.2, 10.9, 11.7)  # portico entablature/pediment read
    for cx in (-4.4,-1.5,1.5,4.4):
        f.column(cx, Y0-1.8, 3.2, 10.9, r=0.34)  # Corinthian columns
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 7.4, 7.62, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.6, 0.42, 0.34, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 11.8, "totalHeightM": 11.8,
             "heightNote": 'Parapet 11.8m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-119.5534559, 47.3219108], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 11.8m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
