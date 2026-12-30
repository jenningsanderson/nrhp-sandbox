#!/usr/bin/env python3
"""Fire Station No. 5 — manual bespoke sculpt, pierce County WA.
Photo+S7 cached: fire station apparatus bays, form/materials from photo.
Footprint (Overture 2026-12-16.0, GERS 8a36fd0c-5eae-4083-ab86-8abb6beeb607): 19.1x20.2 m in frame az 170.8,
area 344 m2, fill 0.78; sculpt origin = footprint vertex-mean
anchor [-122.45692, 47.2506283]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'8a36fd0c-5eae-4083-ab86-8abb6beeb607','version':2,
  'outline':[[-122.4570921,47.2507099],[-122.4570554,47.2505533],[-122.4569217,47.2505673],[-122.4569186,47.2505561],[-122.4568489,47.2505629],[-122.4567894,47.2505688],[-122.4568207,47.2507087],[-122.4569137,47.250699],[-122.4569191,47.2507284],[-122.4570921,47.2507099]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '86000971'; GERS = '8a36fd0c-5eae-4083-ab86-8abb6beeb607'; NAME = 'Fire Station No. 5'
AZ = 170.8  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -10.96, 8.1, -11.4, 8.83  # footprint bounds in local frame, m
POLY = [[-10.96, -11.4], [6.56, -11.4], [6.6, -1.17], [7.91, -1.18], [7.97, 4.18], [8.1, 8.72], [-7.59, 8.83], [-7.62, 1.74], [-10.94, 1.87]]  # actual footprint ring in local frame (fill 0.78)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 4.8)
    f.flat_roof(-10.96, 8.1, -11.4, 8.83, 4.8)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.25, 4.8, "trim", 0.14)  # cornice/parapet band
    # openings: front 6 bays x 1 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 3.0, 0.35, 4.08, mullions=3)  # storefront bay
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.35, 4.08, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.35, 4.08, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.35, 4.08, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # tower/belfry (evidence): Moderne tower photo
    f.walls_rect(-2.95, 0.09, -5.33, 2.76, 9.5)
    f.flat_roof(-2.95, 0.09, -5.33, 2.76, 9.5)
    f.arch([-2.95,-5.33], [0.09,-5.33], 0.5, 0.8, 7.3, 9.1)  # belfry opening
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 3.4, 3.62, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('stucco')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.86, 0.84, 0.78, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 4.8, "totalHeightM": 4.8,
             "heightNote": 'Eave 4.8m ridge 4.8m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.45692, 47.2506283], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 4.8m ridge 4.8m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
