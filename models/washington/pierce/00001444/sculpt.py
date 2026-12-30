#!/usr/bin/env python3
"""Perkins Building — manual bespoke sculpt, pierce County WA.
S7 cached, photos not digitized; Perkins office block form inferred labelled.
Footprint (Overture 2026-12-16.0, GERS e7c474c7-d11b-4033-aa5b-f9f0924198cc): 48.0x30.0 m in frame az 90,
area 2874 m2, fill 0.66; sculpt origin = footprint vertex-mean
anchor [-122.4366945, 47.2531318]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'e7c474c7-d11b-4033-aa5b-f9f0924198cc','version':2,
  'outline':[[-122.436906,47.2531746],[-122.4367858,47.2526343],[-122.4363857,47.2526765],[-122.4365112,47.2532172],[-122.4364937,47.2532217],[-122.4365595,47.2534985],[-122.4369885,47.2534566],[-122.4369256,47.2531751],[-122.436906,47.2531746]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '00001444'; GERS = 'e7c474c7-d11b-4033-aa5b-f9f0924198cc'; NAME = 'Perkins Building'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -24, 24, -15, 15  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 18.4)
    f.flat_roof(-24, 24, -15, 15, 18.4)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 17.85, 18.4, "trim", 0.14)  # cornice/parapet band
    # openings: front 11 bays x 5 floor(s), sides 6 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.212, 0.284, 0.356, 0.428, 0.5, 0.572, 0.644, 0.716, 0.788, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 2.6, 0.35, 3.13, mullions=3)  # storefront bay
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.78, 6.7, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 8.46, 10.38, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 12.14, 14.06, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 15.82, 17.74, mullions=2)
    for t in [0.14, 0.22, 0.3, 0.38, 0.46, 0.54, 0.62, 0.7, 0.78, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.35, 3.13, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.78, 6.7, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 8.46, 10.38, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 12.14, 14.06, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 15.82, 17.74, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.35, 3.13, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.78, 6.7, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 8.46, 10.38, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 12.14, 14.06, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 15.82, 17.74, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.35, 3.13, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.78, 6.7, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 8.46, 10.38, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 12.14, 14.06, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 15.82, 17.74, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.6, 4.82, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 8.2, 8.42, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 11.8, 12.02, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 15.2, 15.42, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('ashlar')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.72, 0.62, 0.52, 1], "roofColor": [0.42, 0.4, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 18.4, "totalHeightM": 18.4,
             "heightNote": 'Parapet 18.4m; Overture h 16.9m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4366945, 47.2531318], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 18.4m; Overture h 16.9m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
