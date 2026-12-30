#!/usr/bin/env python3
"""US Post Office--Prosser Main — manual bespoke sculpt, benton County WA.
S7: 1-story raised basement brick Starved Classicism, five bays entry east end, pedimented architrave, water table/belt course, 12-over-12 sash, six bays sides, square brick chimney east corner, loading rear. Photo: brick post office chimney entry arch.
Footprint (Overture 2026-12-16.0, GERS 31b1c5c4-a5db-40bb-add3-09cf5861a5ef): 22.0x16.0 m in frame az 90,
area 285 m2, fill 0.5; sculpt origin = footprint vertex-mean
anchor [-119.7703941, 46.2042088]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'31b1c5c4-a5db-40bb-add3-09cf5861a5ef','version':3,
  'outline':[[-119.7702384,46.2042088],[-119.7704048,46.2043164],[-119.7705499,46.2042088],[-119.7703834,46.2041013],[-119.7702384,46.2042088]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '91000653'; GERS = '31b1c5c4-a5db-40bb-add3-09cf5861a5ef'; NAME = 'US Post Office--Prosser Main'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -11, 11, -8, 8  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 5.8)
    f.walls_rect(X0, X1, Y0, Y1, 1.2, mat="accent")  # raised foundation/base (evidence)
    f.flat_roof(-11, 11, -8, 8, 5.8)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 5.25, 5.8, "trim", 0.14)  # cornice/parapet band
    # openings: front 5 bays x 1 floor(s), sides 6 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 1.3, 1.74, 4.76, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 1.3, 1.74, 4.76, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 1.3, 1.74, 4.76, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 1.3, 1.74, 4.76, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.86, w=1.15, h0=1.2, h1=3.8, double=False, transom=True)
    f.steps([X0,Y0], [X1,Y0], 0.86, w=2.0, top=1.2, n=3)
    f.chimney(9.9, 5.6, 4.6, 8.4, w=0.75)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 5.0, 5.22, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.58, 0.36, 0.28, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 5.8, "totalHeightM": 5.8,
             "heightNote": 'Parapet 5.8m chimney 8.4m; Overture h 6.22m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-119.7703941, 46.2042088], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 5.8m chimney 8.4m; Overture h 6.22m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
