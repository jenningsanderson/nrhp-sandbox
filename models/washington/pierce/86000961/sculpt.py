#!/usr/bin/env python3
"""Fire Station No. 15 — manual bespoke sculpt, pierce County WA.
Photo+S7 cached: fire station apparatus bays, form/materials from photo.
Footprint (Overture 2026-12-16.0, GERS a01a9a31-79b4-43fa-a0c6-8ce7a0101a14): 20.1x19.3 m in frame az 132.0,
area 343 m2, fill 0.51; sculpt origin = footprint vertex-mean
anchor [-122.396766, 47.275438]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'a01a9a31-79b4-43fa-a0c6-8ce7a0101a14','version':4,
  'outline':[[-122.3965916,47.2754658],[-122.3967755,47.2755787],[-122.3968621,47.2755133],[-122.3968522,47.2755072],[-122.3969363,47.2754438],[-122.3968643,47.2753996],[-122.3968617,47.2754016],[-122.3967691,47.2753448],[-122.396698,47.2753984],[-122.3966743,47.2753839],[-122.3966462,47.2754051],[-122.3966605,47.2754138],[-122.3965916,47.2754658]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '86000961'; GERS = 'a01a9a31-79b4-43fa-a0c6-8ce7a0101a14'; NAME = 'Fire Station No. 15'
AZ = 132.0  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -10.98, 9.14, -8.18, 11.13  # footprint bounds in local frame, m
POLY = [[7.74, 11.13], [-10.95, 11.13], [-10.98, 1.29], [-9.92, 1.3], [-9.99, -8.18], [-2.69, -8.07], [-2.68, -7.79], [6.74, -7.79], [6.73, 0.14], [9.14, 0.15], [9.1, 3.34], [7.75, 3.34]]  # actual footprint ring in local frame (fill 0.51)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 4.2)
    f.gable_roof(-10.98, 9.14, -8.18, 11.13, 4.2, 6.8, axis='x', over=0.35)
    # openings: front 3 bays x 1 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 3.0, 0.35, 3.57, mullions=3)  # storefront bay
    for t in [0.14, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 0.35, 3.57)
    for t in [0.14, 0.5, 0.86]:
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 0.35, 3.57)
    for t in [0.14, 0.5, 0.86]:
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 0.35, 3.57)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # tower/belfry (evidence): hose tower photo
    f.walls_rect(5.52, 8.34, -2.39, 3.79, 9.0)
    f.hip_roof(5.52, 8.34, -2.39, 3.79, 9.0, 10.2, inset=1.35, over=0.3)
    f.arch([5.52,-2.39], [8.34,-2.39], 0.5, 0.8, 6.8, 8.6)  # belfry opening
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('stucco')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.86, 0.82, 0.74, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 4.2, "totalHeightM": 6.8,
             "heightNote": 'Eave 4.2m ridge 6.8m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.396766, 47.275438], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 4.2m ridge 6.8m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
