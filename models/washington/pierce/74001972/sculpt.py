#!/usr/bin/env python3
"""Steilacoom Catholic Church — manual bespoke sculpt, pierce County WA.
Photo: small white church steep gable bell tower. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 365c0005-8279-4b8c-b378-7072829e803d): 14.0x8.0 m in frame az 90,
area 135 m2, fill 0.4; sculpt origin = footprint vertex-mean
anchor [-122.5948074, 47.1711376]. Front = w edge (see evidence/gaps)."""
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
 {'gersId':'365c0005-8279-4b8c-b378-7072829e803d','version':2,
  'outline':[[-122.5949078,47.171133],[-122.5947734,47.1710121],[-122.5946923,47.1710538],[-122.5948172,47.171166],[-122.5947913,47.1711794],[-122.5948118,47.1711978],[-122.5948382,47.1711842],[-122.5948273,47.1711744],[-122.5949078,47.171133]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '74001972'; GERS = '365c0005-8279-4b8c-b378-7072829e803d'; NAME = 'Steilacoom Catholic Church'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -7, 7, -4, 4  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 4.2)
    f.gable_roof(-7, 7, -4, 4, 4.2, 7.4, axis='x', over=0.35)
    # openings: front 1 bays x 1 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.5]:
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 1.26, 3.44)
    for t in [0.14, 0.86]:
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 1.26, 3.44)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.arch([X0,Y0], [X1,Y0], t, 0.95, 1.26, 3.44)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 1.26, 3.44)
    f.door([X0,Y1], [X0,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # tower/belfry (evidence): bell tower photo
    f.walls_rect(-8.12, -5.88, -1.44, 1.44, 8.0)
    f.hip_roof(-8.12, -5.88, -1.44, 1.44, 8.0, 10.4, inset=1.08, over=0.3)
    f.arch([-8.12,1.44], [-8.12,-1.44], 0.5, 0.8, 5.8, 7.6)  # belfry opening
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.88, 0.86, 0.8, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 4.2, "totalHeightM": 7.4,
             "heightNote": 'Eave 4.2m ridge 7.4m tower 10.4m; Overture h 5.0m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.5948074, 47.1711376], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 4.2m ridge 7.4m tower 10.4m; Overture h 5.0m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
