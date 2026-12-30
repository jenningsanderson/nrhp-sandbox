#!/usr/bin/env python3
"""Engine House No. 4 — manual bespoke sculpt, pierce County WA.
Photo+S7 cached: fire station apparatus bays, form/materials from photo.
Footprint (Overture 2026-12-16.0, GERS f4beddce-d772-4f66-b389-fb001fb79101): 22.8x18.2 m in frame az 81.4,
area 366 m2, fill 0.77; sculpt origin = footprint vertex-mean
anchor [-122.4307972, 47.238291]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'f4beddce-d772-4f66-b389-fb001fb79101','version':1,
  'outline':[[-122.4307051,47.2384041],[-122.4310017,47.2383731],[-122.4309697,47.2382323],[-122.4307218,47.2382582],[-122.4307168,47.2382365],[-122.4306682,47.2382416],[-122.4307051,47.2384041]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '84002425'; GERS = 'f4beddce-d772-4f66-b389-fb001fb79101'; NAME = 'Engine House No. 4'
AZ = 81.4  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -13.97, 8.87, -6.9, 11.31  # footprint bounds in local frame, m
POLY = [[8.79, 11.31], [-13.97, 11.31], [-13.83, -4.48], [5.1, -4.41], [5.14, -6.84], [8.87, -6.9]]  # actual footprint ring in local frame (fill 0.77)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 8.4)
    f.flat_roof(-13.97, 8.87, -6.9, 11.31, 8.4)
    # openings: front 5 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 3.0, 0.35, 3.57, mullions=3)  # storefront bay
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 5.46, 7.64, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.35, 3.57, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 5.46, 7.64, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.35, 3.57, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 5.46, 7.64, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.35, 3.57, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 5.46, 7.64, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # tower/belfry (evidence): hose tower photo
    f.walls_rect(-14.88, -11.69, -8.72, -4.35, 15.0)
    f.flat_roof(-14.88, -11.69, -8.72, -4.35, 15.0)
    f.arch([-14.88,-8.72], [-11.69,-8.72], 0.5, 0.8, 12.8, 14.6)  # belfry opening
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.58, 0.4, 0.32, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 8.4, "totalHeightM": 8.4,
             "heightNote": 'Eave 8.4m ridge 8.4m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4307972, 47.238291], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 8.4m ridge 8.4m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
