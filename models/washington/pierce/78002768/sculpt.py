#!/usr/bin/env python3
"""Pacific Brewing and Malting Company — manual bespoke sculpt, pierce County WA.
Photo: brick brewery tall brewhouse block + lower long wing arched openings. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 363de942-6b8c-4388-bda0-d6e65b09f4d1): 64.0x22.0 m in frame az 90,
area 4284 m2, fill 0.61; sculpt origin = footprint vertex-mean
anchor [-122.4378744, 47.2379233]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'363de942-6b8c-4388-bda0-d6e65b09f4d1','version':1,
  'outline':[[-122.4376207,47.2379119],[-122.437623,47.2386083],[-122.4380153,47.2385782],[-122.4380246,47.2379537],[-122.4382661,47.2373826],[-122.4378729,47.2373041],[-122.4376985,47.2377245],[-122.4376207,47.2379119]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '78002768'; GERS = '363de942-6b8c-4388-bda0-d6e65b09f4d1'; NAME = 'Pacific Brewing and Malting Company'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -32, 32, -11, 11  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 10.4)
    f.flat_roof(-32, 32, -11, 11, 10.4)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 9.85, 10.4, "trim", 0.14)  # cornice/parapet band
    # openings: front 11 bays x 3 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.212, 0.284, 0.356, 0.428, 0.5, 0.572, 0.644, 0.716, 0.788, 0.86]:
        f.arch([X0,Y0], [X1,Y0], t, 0.95, 1.04, 2.84)
        f.arch([X0,Y0], [X1,Y0], t, 0.95, 4.51, 6.31)
        f.arch([X0,Y0], [X1,Y0], t, 0.95, 7.97, 9.78)
    for t in [0.14, 0.22, 0.3, 0.38, 0.46, 0.54, 0.62, 0.7, 0.78, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 1.04, 2.84)
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 4.51, 6.31)
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 7.97, 9.78)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 1.04, 2.84)
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 4.51, 6.31)
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 7.97, 9.78)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 1.04, 2.84)
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 4.51, 6.31)
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 7.97, 9.78)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.box("wall", 14.0, 30.0, -10.0, 10.0, 10.4, 24.0)  # tall brewhouse tower photo
    f.box("trim", 13.6, 30.4, -10.4, 10.4, 24.0, 24.7)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.0, 4.22, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 7.4, 7.62, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.58, 0.4, 0.32, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 10.4, "totalHeightM": 10.4,
             "heightNote": 'Wing 10.4m tower 24m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4378744, 47.2379233], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Wing 10.4m tower 24m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
