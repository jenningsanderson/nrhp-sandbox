#!/usr/bin/env python3
"""Kirk, Peter, Building (73001873), Kirkland — individual manual sculpt.
Evidence read/seen: S7: late Victorian red brick 2-storey building, cream features, brick lugsills; Photo p1 viewed: corner turret conical roof, arched upper windows, storefront.
Footprint: Overture 2026-12-16.0 GERS 1a959fee-4c09-4741-9db7-8f2afa97c540, plan 18.3x17.0 m, fill 0.99, azimuth 88.8 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 8.5 m, total 10 m. 2 stories+turret; Overture h7.3 eave 8.5 turret 15.
Gaps: Match provisional dist 160m name matches."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'1a959fee-4c09-4741-9db7-8f2afa97c540','version':2,
  'outline':[[-122.209436,47.6801159],[-122.2091926,47.6801191],[-122.2091969,47.6802724],[-122.2094403,47.6802692],[-122.209436,47.6801159]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '73001873', '1a959fee-4c09-4741-9db7-8f2afa97c540', 'Kirk, Peter, Building'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 8.5, 10

def build():
    f = Frame(GERS, 88.8)  # u along principal facade azimuth, v depth
    f.walls_rect(-9.14, 9.14, -8.49, 8.49, 8.5)  # main mass 18.3x17.0 m
    f.flat_roof(-9.14, 9.14, -8.49, 8.49, 8.62)
    f.cylinder(8.23, -7.64, 0, 11, 2.6, seg=16)  # round tower
    f.cylinder(8.23, -7.64, 11, 15, 2.85, mat="roof", seg=16, r_top=0.12)  # conical cap
    f.rect([-9.14, -8.49], [9.14, -8.49], 0.08, 2.19, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-9.14, -8.49], [9.14, -8.49], 0.25, 2.19, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-9.14, -8.49], [9.14, -8.49], 0.42, 2.19, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-9.14, -8.49], [9.14, -8.49], 0.58, 2.19, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-9.14, -8.49], [9.14, -8.49], 0.75, 2.19, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-9.14, -8.49], [9.14, -8.49], 0.92, 2.19, 0.35, 3.6, mullions=2)  # storefront front
    f.arch([-9.14, -8.49], [9.14, -8.49], 0.08, 1.1, 5.2, 7.95)  # front floor 2
    f.arch([-9.14, -8.49], [9.14, -8.49], 0.25, 1.1, 5.2, 7.95)  # front floor 2
    f.arch([-9.14, -8.49], [9.14, -8.49], 0.42, 1.1, 5.2, 7.95)  # front floor 2
    f.arch([-9.14, -8.49], [9.14, -8.49], 0.58, 1.1, 5.2, 7.95)  # front floor 2
    f.arch([-9.14, -8.49], [9.14, -8.49], 0.75, 1.1, 5.2, 7.95)  # front floor 2
    f.arch([-9.14, -8.49], [9.14, -8.49], 0.92, 1.1, 5.2, 7.95)  # front floor 2
    f.rect([9.14, -8.49], [9.14, 8.49], 0.1, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([9.14, -8.49], [9.14, 8.49], 0.3, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([9.14, -8.49], [9.14, 8.49], 0.5, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([9.14, -8.49], [9.14, 8.49], 0.7, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([9.14, -8.49], [9.14, 8.49], 0.9, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.arch([9.14, -8.49], [9.14, 8.49], 0.1, 1.1, 5.2, 7.95)  # side floor 2
    f.arch([9.14, -8.49], [9.14, 8.49], 0.3, 1.1, 5.2, 7.95)  # side floor 2
    f.arch([9.14, -8.49], [9.14, 8.49], 0.5, 1.1, 5.2, 7.95)  # side floor 2
    f.arch([9.14, -8.49], [9.14, 8.49], 0.7, 1.1, 5.2, 7.95)  # side floor 2
    f.arch([9.14, -8.49], [9.14, 8.49], 0.9, 1.1, 5.2, 7.95)  # side floor 2
    f.arch([9.14, 8.49], [-9.14, 8.49], 0.1, 1.1, 0.95, 3.7)  # back floor 1
    f.arch([9.14, 8.49], [-9.14, 8.49], 0.3, 1.1, 0.95, 3.7)  # back floor 1
    f.arch([9.14, 8.49], [-9.14, 8.49], 0.5, 1.1, 0.95, 3.7)  # back floor 1
    f.arch([9.14, 8.49], [-9.14, 8.49], 0.7, 1.1, 0.95, 3.7)  # back floor 1
    f.arch([9.14, 8.49], [-9.14, 8.49], 0.9, 1.1, 0.95, 3.7)  # back floor 1
    f.arch([9.14, 8.49], [-9.14, 8.49], 0.1, 1.1, 5.2, 7.95)  # back floor 2
    f.arch([9.14, 8.49], [-9.14, 8.49], 0.3, 1.1, 5.2, 7.95)  # back floor 2
    f.arch([9.14, 8.49], [-9.14, 8.49], 0.5, 1.1, 5.2, 7.95)  # back floor 2
    f.arch([9.14, 8.49], [-9.14, 8.49], 0.7, 1.1, 5.2, 7.95)  # back floor 2
    f.arch([9.14, 8.49], [-9.14, 8.49], 0.9, 1.1, 5.2, 7.95)  # back floor 2
    f.arch([-9.14, 8.49], [-9.14, -8.49], 0.1, 1.1, 0.95, 3.7)  # other floor 1
    f.arch([-9.14, 8.49], [-9.14, -8.49], 0.3, 1.1, 0.95, 3.7)  # other floor 1
    f.arch([-9.14, 8.49], [-9.14, -8.49], 0.5, 1.1, 0.95, 3.7)  # other floor 1
    f.arch([-9.14, 8.49], [-9.14, -8.49], 0.7, 1.1, 0.95, 3.7)  # other floor 1
    f.arch([-9.14, 8.49], [-9.14, -8.49], 0.9, 1.1, 0.95, 3.7)  # other floor 1
    f.arch([-9.14, 8.49], [-9.14, -8.49], 0.1, 1.1, 5.2, 7.95)  # other floor 2
    f.arch([-9.14, 8.49], [-9.14, -8.49], 0.3, 1.1, 5.2, 7.95)  # other floor 2
    f.arch([-9.14, 8.49], [-9.14, -8.49], 0.5, 1.1, 5.2, 7.95)  # other floor 2
    f.arch([-9.14, 8.49], [-9.14, -8.49], 0.7, 1.1, 5.2, 7.95)  # other floor 2
    f.arch([-9.14, 8.49], [-9.14, -8.49], 0.9, 1.1, 5.2, 7.95)  # other floor 2
    f.door([-9.14, -8.49], [9.14, -8.49], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-9.14, -8.49], [9.14, -8.49], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-9.14, 9.14, -8.49, 8.49, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-9.32, 9.32, -8.67, 8.67, 8.5, mat="trim", h0=7.9)  # cornice band
    f.box("wall", -9.14, 9.14, -8.49, -8.19, 8.5, 10)  # parapet front
    f.box("wall", -9.14, 9.14, 8.19, 8.49, 8.5, 10)  # parapet back
    f.box("wall", -9.14, -8.84, -8.49, 8.49, 8.5, 10)  # parapet side
    f.box("wall", 8.84, 9.14, -8.49, 8.49, 8.5, 10)  # parapet side
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('brick')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '2 stories+turret; Overture h7.3 eave 8.5 turret 15.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Match provisional dist 160m name matches.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
