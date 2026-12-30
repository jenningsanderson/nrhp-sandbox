#!/usr/bin/env python3
"""Whitman Elementary School — manual bespoke sculpt, pierce County WA.
S7 cached, photos not digitized; elementary school brick form inferred labelled (footprint partial).
Footprint (Overture 2026-12-16.0, GERS f712d02e-c18c-45cd-8560-4c1d1ba1044c): 28.0x16.0 m in frame az 90,
area 92 m2, fill 0.81; sculpt origin = footprint vertex-mean
anchor [-122.4363823, 47.2128994]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'f712d02e-c18c-45cd-8560-4c1d1ba1044c','version':2,
  'outline':[[-122.4364398,47.2128409],[-122.4363281,47.2128426],[-122.4363294,47.2128821],[-122.4363195,47.2128823],[-122.4363211,47.2129305],[-122.4363352,47.2129302],[-122.4363356,47.2129408],[-122.4363554,47.2129405],[-122.4363551,47.2129328],[-122.4364414,47.2129315],[-122.4364402,47.2128949],[-122.4364558,47.2128947],[-122.4364551,47.2128735],[-122.4364409,47.2128737],[-122.4364398,47.2128409]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '12001100'; GERS = 'f712d02e-c18c-45cd-8560-4c1d1ba1044c'; NAME = 'Whitman Elementary School'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -14, 14, -8, 8  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 7.6)
    f.gable_roof(-14, 14, -8, 8, 7.6, 10.6, axis='x', over=0.35)
    # openings: front 7 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 1.4, 1.14, 3.12, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.4, 4.94, 6.92, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 1.4, 1.14, 3.12, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.4, 4.94, 6.92, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 1.4, 1.14, 3.12, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.4, 4.94, 6.92, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 1.4, 1.14, 3.12, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.4, 4.94, 6.92, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.2, 4.42, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.62, 0.48, 0.4, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 7.6, "totalHeightM": 10.6,
             "heightNote": 'Eave 7.6m inferred.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4363823, 47.2128994], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 7.6m inferred.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
