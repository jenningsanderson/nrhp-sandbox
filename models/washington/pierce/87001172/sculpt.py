#!/usr/bin/env python3
"""McMillin School — manual bespoke sculpt, pierce County WA.
Photo: brick school broad hip roof grouped windows cupola. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 9331becb-3a79-4955-9391-9959d72316ca): 25.1x26.7 m in frame az 95.8,
area 559 m2, fill 0.78; sculpt origin = footprint vertex-mean
anchor [-122.2359251, 47.1411296]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'9331becb-3a79-4955-9391-9959d72316ca','version':3,
  'outline':[[-122.2360751,47.1411097],[-122.2360907,47.1410059],[-122.235865,47.1409902],[-122.2358536,47.141066],[-122.2357793,47.1410609],[-122.2357704,47.1411205],[-122.2357823,47.1411213],[-122.2357675,47.1412202],[-122.2358213,47.1412239],[-122.2358204,47.1412298],[-122.2360546,47.141246],[-122.2360686,47.1411529],[-122.236098,47.1411549],[-122.2361044,47.1411118],[-122.2360751,47.1411097]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '87001172'; GERS = '9331becb-3a79-4955-9391-9959d72316ca'; NAME = 'McMillin School'
AZ = 95.8  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -13.33, 11.74, -14.89, 11.84  # footprint bounds in local frame, m
POLY = [[-11.12, -3.34], [-11.05, -14.89], [6.03, -14.87], [6.08, -6.42], [11.71, -6.45], [11.74, 0.19], [10.84, 0.2], [10.83, 11.15], [6.81, 11.15], [6.74, 11.84], [-11.05, 11.84], [-11.11, 1.48], [-13.32, 1.46], [-13.33, -3.37]]  # actual footprint ring in local frame (fill 0.78)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 4.2)
    f.hip_roof(-13.33, 11.74, -14.89, 11.84, 4.2, 7.8, inset=10.53, over=0.35)
    # openings: front 6 bays x 1 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 1.5, 1.26, 3.44, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 1.5, 1.26, 3.44, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 1.5, 1.26, 3.44, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 1.5, 1.26, 3.44, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.cylinder(-0.79, -1.53, 7.4, 8.57, r=0.85, mat="trim", seg=8)  # cupola
    f.cylinder(-0.79, -1.53, 8.57, 9.2, r=1.05, mat="roof", seg=8, r_top=0.08)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.62, 0.48, 0.4, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 4.2, "totalHeightM": 7.8,
             "heightNote": 'Eave 4.2m ridge 7.8m; Overture h 5.4m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.2359251, 47.1411296], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 4.2m ridge 7.8m; Overture h 5.4m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
