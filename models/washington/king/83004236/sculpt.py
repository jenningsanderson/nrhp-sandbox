#!/usr/bin/env python3
"""Volker, William, Building (83004236), Seattle — individual manual sculpt.
Evidence read/seen: S7: 5-story rectangular Lenora section reinforced concrete brick veneer cast stone large windows; Photo p1 viewed industrial loft block. Footprint provisional dist 464m campus.
Footprint: Overture 2026-12-16.0 GERS 325c14a3-941a-48dd-aae8-a4b3531038e1, plan 50.9x47.6 m, fill 0.61, azimuth 151.8 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 20 m, total 22 m. 5 stories eave 20 total 22.
Gaps: Provisional/wrong footprint fit low."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'325c14a3-941a-48dd-aae8-a4b3531038e1','version':3,
  'outline':[[-122.3358892,47.6182012],[-122.3362983,47.6184429],[-122.336335,47.6184177],[-122.3366108,47.6182029],[-122.3362087,47.6179534],[-122.3358892,47.6182012]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '83004236', '325c14a3-941a-48dd-aae8-a4b3531038e1', 'Volker, William, Building'
WALL, ROOF, ACCENT = (0.78, 0.7, 0.6, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 20, 22

def build():
    f = Frame(GERS, 151.8)  # u along principal facade azimuth, v depth
    f.walls_rect(-21, 21, -13, 13, 20)  # main mass 42.0x26.0 m
    f.flat_roof(-21, 21, -13, 13, 20.12)
    f.rect([-21, -13], [21, -13], 0.06, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21, -13], [21, -13], 0.19, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21, -13], [21, -13], 0.31, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21, -13], [21, -13], 0.44, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21, -13], [21, -13], 0.56, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21, -13], [21, -13], 0.69, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21, -13], [21, -13], 0.81, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21, -13], [21, -13], 0.94, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-21, -13], [21, -13], 0.06, 2.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-21, -13], [21, -13], 0.19, 2.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-21, -13], [21, -13], 0.31, 2.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-21, -13], [21, -13], 0.44, 2.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-21, -13], [21, -13], 0.56, 2.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-21, -13], [21, -13], 0.69, 2.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-21, -13], [21, -13], 0.81, 2.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-21, -13], [21, -13], 0.94, 2.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-21, -13], [21, -13], 0.06, 2.4, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-21, -13], [21, -13], 0.19, 2.4, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-21, -13], [21, -13], 0.31, 2.4, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-21, -13], [21, -13], 0.44, 2.4, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-21, -13], [21, -13], 0.56, 2.4, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-21, -13], [21, -13], 0.69, 2.4, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-21, -13], [21, -13], 0.81, 2.4, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-21, -13], [21, -13], 0.94, 2.4, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-21, -13], [21, -13], 0.06, 2.4, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-21, -13], [21, -13], 0.19, 2.4, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-21, -13], [21, -13], 0.31, 2.4, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-21, -13], [21, -13], 0.44, 2.4, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-21, -13], [21, -13], 0.56, 2.4, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-21, -13], [21, -13], 0.69, 2.4, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-21, -13], [21, -13], 0.81, 2.4, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-21, -13], [21, -13], 0.94, 2.4, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-21, -13], [21, -13], 0.06, 2.4, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-21, -13], [21, -13], 0.19, 2.4, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-21, -13], [21, -13], 0.31, 2.4, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-21, -13], [21, -13], 0.44, 2.4, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-21, -13], [21, -13], 0.56, 2.4, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-21, -13], [21, -13], 0.69, 2.4, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-21, -13], [21, -13], 0.81, 2.4, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([-21, -13], [21, -13], 0.94, 2.4, 16.95, 19.45, mullions=1)  # front floor 5
    f.rect([21, -13], [21, 13], 0.1, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([21, -13], [21, 13], 0.3, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([21, -13], [21, 13], 0.5, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([21, -13], [21, 13], 0.7, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([21, -13], [21, 13], 0.9, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([21, -13], [21, 13], 0.1, 2.4, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([21, -13], [21, 13], 0.3, 2.4, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([21, -13], [21, 13], 0.5, 2.4, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([21, -13], [21, 13], 0.7, 2.4, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([21, -13], [21, 13], 0.9, 2.4, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([21, -13], [21, 13], 0.1, 2.4, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([21, -13], [21, 13], 0.3, 2.4, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([21, -13], [21, 13], 0.5, 2.4, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([21, -13], [21, 13], 0.7, 2.4, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([21, -13], [21, 13], 0.9, 2.4, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([21, -13], [21, 13], 0.1, 2.4, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([21, -13], [21, 13], 0.3, 2.4, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([21, -13], [21, 13], 0.5, 2.4, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([21, -13], [21, 13], 0.7, 2.4, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([21, -13], [21, 13], 0.9, 2.4, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([21, -13], [21, 13], 0.1, 2.4, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([21, -13], [21, 13], 0.3, 2.4, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([21, -13], [21, 13], 0.5, 2.4, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([21, -13], [21, 13], 0.7, 2.4, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([21, -13], [21, 13], 0.9, 2.4, 16.95, 19.45, mullions=1)  # side floor 5
    f.rect([21, 13], [-21, 13], 0.07, 2.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([21, 13], [-21, 13], 0.21, 2.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([21, 13], [-21, 13], 0.36, 2.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([21, 13], [-21, 13], 0.5, 2.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([21, 13], [-21, 13], 0.64, 2.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([21, 13], [-21, 13], 0.79, 2.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([21, 13], [-21, 13], 0.93, 2.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([21, 13], [-21, 13], 0.07, 2.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([21, 13], [-21, 13], 0.21, 2.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([21, 13], [-21, 13], 0.36, 2.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([21, 13], [-21, 13], 0.5, 2.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([21, 13], [-21, 13], 0.64, 2.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([21, 13], [-21, 13], 0.79, 2.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([21, 13], [-21, 13], 0.93, 2.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([21, 13], [-21, 13], 0.07, 2.4, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([21, 13], [-21, 13], 0.21, 2.4, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([21, 13], [-21, 13], 0.36, 2.4, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([21, 13], [-21, 13], 0.5, 2.4, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([21, 13], [-21, 13], 0.64, 2.4, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([21, 13], [-21, 13], 0.79, 2.4, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([21, 13], [-21, 13], 0.93, 2.4, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([21, 13], [-21, 13], 0.07, 2.4, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([21, 13], [-21, 13], 0.21, 2.4, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([21, 13], [-21, 13], 0.36, 2.4, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([21, 13], [-21, 13], 0.5, 2.4, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([21, 13], [-21, 13], 0.64, 2.4, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([21, 13], [-21, 13], 0.79, 2.4, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([21, 13], [-21, 13], 0.93, 2.4, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([21, 13], [-21, 13], 0.07, 2.4, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([21, 13], [-21, 13], 0.21, 2.4, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([21, 13], [-21, 13], 0.36, 2.4, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([21, 13], [-21, 13], 0.5, 2.4, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([21, 13], [-21, 13], 0.64, 2.4, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([21, 13], [-21, 13], 0.79, 2.4, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([21, 13], [-21, 13], 0.93, 2.4, 16.95, 19.45, mullions=1)  # back floor 5
    f.rect([-21, 13], [-21, -13], 0.1, 2.4, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-21, 13], [-21, -13], 0.3, 2.4, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-21, 13], [-21, -13], 0.5, 2.4, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-21, 13], [-21, -13], 0.7, 2.4, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-21, 13], [-21, -13], 0.9, 2.4, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-21, 13], [-21, -13], 0.1, 2.4, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-21, 13], [-21, -13], 0.3, 2.4, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-21, 13], [-21, -13], 0.5, 2.4, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-21, 13], [-21, -13], 0.7, 2.4, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-21, 13], [-21, -13], 0.9, 2.4, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-21, 13], [-21, -13], 0.1, 2.4, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-21, 13], [-21, -13], 0.3, 2.4, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-21, 13], [-21, -13], 0.5, 2.4, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-21, 13], [-21, -13], 0.7, 2.4, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-21, 13], [-21, -13], 0.9, 2.4, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-21, 13], [-21, -13], 0.1, 2.4, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-21, 13], [-21, -13], 0.3, 2.4, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-21, 13], [-21, -13], 0.5, 2.4, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-21, 13], [-21, -13], 0.7, 2.4, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-21, 13], [-21, -13], 0.9, 2.4, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-21, 13], [-21, -13], 0.1, 2.4, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-21, 13], [-21, -13], 0.3, 2.4, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-21, 13], [-21, -13], 0.5, 2.4, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-21, 13], [-21, -13], 0.7, 2.4, 16.95, 19.45, mullions=1)  # other floor 5
    f.rect([-21, 13], [-21, -13], 0.9, 2.4, 16.95, 19.45, mullions=1)  # other floor 5
    f.door([-21, -13], [21, -13], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-21, -13], [21, -13], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-21, 21, -13, 13, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-21.18, 21.18, -13.18, 13.18, 20, mat="trim", h0=19.4)  # cornice band
    f.box("wall", -21, 21, -13, -12.7, 20, 22)  # parapet front
    f.box("wall", -21, 21, 12.7, 13, 20, 22)  # parapet back
    f.box("wall", -21, -20.7, -13, 13, 20, 22)  # parapet side
    f.box("wall", 20.7, 21, -13, 13, 20, 22)  # parapet side
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('concrete')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '5 stories eave 20 total 22.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Provisional/wrong footprint fit low.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
