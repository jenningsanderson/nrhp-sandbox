#!/usr/bin/env python3
"""Thorton, William Harper, House (97001408), Bothell — individual manual sculpt.
Evidence read/seen: S7: dwelling asphalt shingle brick/stucco south porch river view; Photo p1 viewed Craftsman bungalow porch gable dormer.
Footprint: Overture 2026-12-16.0 GERS 23c61451-28a2-4fb6-b5a3-8d6dd8253755, plan 23.0x16.3 m, fill 0.66, azimuth 102.8 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 4.5 m, total 8 m. 1.5 stories; Overture h4.6 eave 4.5 ridge 8.
Gaps: —"""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'23c61451-28a2-4fb6-b5a3-8d6dd8253755','version':1,
  'outline':[[-122.2134498,47.7549993],[-122.2134446,47.7551236],[-122.2135603,47.7551259],[-122.213561,47.755108],[-122.2136403,47.7551095],[-122.2136399,47.755119],[-122.2137038,47.7551203],[-122.2137048,47.7550968],[-122.2137322,47.7550973],[-122.2137348,47.7550364],[-122.2137058,47.7550358],[-122.2137067,47.755013],[-122.2135941,47.7550109],[-122.2136008,47.7550207],[-122.2135396,47.7550195],[-122.2135404,47.755001],[-122.2134498,47.7549993]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '97001408', '23c61451-28a2-4fb6-b5a3-8d6dd8253755', 'Thorton, William Harper, House'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 4.5, 8

def build():
    f = Frame(GERS, 102.8)  # u along principal facade azimuth, v depth
    f.walls_rect(-7.1, 11.59, -5.56, 7.66, 4.5)  # main mass 18.7x13.2 m
    f.gable_roof(-7.1, 11.59, -5.56, 7.66, 4.5, 8, axis="x", over=0.35)
    f.gable_roof(-3.76, 8.24, -8.56, -5.56, 3.8, 5.2, axis="y", over=0.25)  # porch roof
    f.column(-3.46, -8.26, 0, 3.4, r=0.14)  # porch column
    f.column(-0.61, -8.26, 0, 3.4, r=0.14)  # porch column
    f.column(2.24, -8.26, 0, 3.4, r=0.14)  # porch column
    f.column(5.09, -8.26, 0, 3.4, r=0.14)  # porch column
    f.column(7.94, -8.26, 0, 3.4, r=0.14)  # porch column
    f.walls_rect(-3.13, -1.73, -3.98, -2.38, 6, h0=4.1)  # dormer
    f.gable_roof(-3.13, -1.73, -3.98, -2.38, 6, 6.8, axis="y", over=0.15)
    f.rect([-3.13, -3.98], [-1.73, -3.98], 0.5, 0.8, 4.6, 5.8)
    f.walls_rect(6.22, 7.62, -3.98, -2.38, 6, h0=4.1)  # dormer
    f.gable_roof(6.22, 7.62, -3.98, -2.38, 6, 6.8, axis="y", over=0.15)
    f.rect([6.22, -3.98], [7.62, -3.98], 0.5, 0.8, 4.6, 5.8)
    f.chimney(8.78, 2.37, 3, 9, w=0.85)
    f.rect([-7.1, -5.56], [11.59, -5.56], 0.08, 1.1, 0.7, 1.7, mullions=1)  # front floor 1
    f.rect([-7.1, -5.56], [11.59, -5.56], 0.25, 1.1, 0.7, 1.7, mullions=1)  # front floor 1
    f.rect([-7.1, -5.56], [11.59, -5.56], 0.75, 1.1, 0.7, 1.7, mullions=1)  # front floor 1
    f.rect([-7.1, -5.56], [11.59, -5.56], 0.92, 1.1, 0.7, 1.7, mullions=1)  # front floor 1
    f.rect([-7.1, -5.56], [11.59, -5.56], 0.08, 1.1, 2.95, 3.95, mullions=1)  # front floor 2
    f.rect([-7.1, -5.56], [11.59, -5.56], 0.25, 1.1, 2.95, 3.95, mullions=1)  # front floor 2
    f.rect([-7.1, -5.56], [11.59, -5.56], 0.42, 1.1, 2.95, 3.95, mullions=1)  # front floor 2
    f.rect([-7.1, -5.56], [11.59, -5.56], 0.58, 1.1, 2.95, 3.95, mullions=1)  # front floor 2
    f.rect([-7.1, -5.56], [11.59, -5.56], 0.75, 1.1, 2.95, 3.95, mullions=1)  # front floor 2
    f.rect([-7.1, -5.56], [11.59, -5.56], 0.92, 1.1, 2.95, 3.95, mullions=1)  # front floor 2
    f.rect([11.59, -5.56], [11.59, 7.66], 0.12, 1.1, 0.7, 1.7, mullions=1)  # side floor 1
    f.rect([11.59, -5.56], [11.59, 7.66], 0.38, 1.1, 0.7, 1.7, mullions=1)  # side floor 1
    f.rect([11.59, -5.56], [11.59, 7.66], 0.62, 1.1, 0.7, 1.7, mullions=1)  # side floor 1
    f.rect([11.59, -5.56], [11.59, 7.66], 0.88, 1.1, 0.7, 1.7, mullions=1)  # side floor 1
    f.rect([11.59, -5.56], [11.59, 7.66], 0.12, 1.1, 2.95, 3.95, mullions=1)  # side floor 2
    f.rect([11.59, -5.56], [11.59, 7.66], 0.38, 1.1, 2.95, 3.95, mullions=1)  # side floor 2
    f.rect([11.59, -5.56], [11.59, 7.66], 0.62, 1.1, 2.95, 3.95, mullions=1)  # side floor 2
    f.rect([11.59, -5.56], [11.59, 7.66], 0.88, 1.1, 2.95, 3.95, mullions=1)  # side floor 2
    f.rect([11.59, 7.66], [-7.1, 7.66], 0.1, 1.1, 0.7, 1.7, mullions=1)  # back floor 1
    f.rect([11.59, 7.66], [-7.1, 7.66], 0.3, 1.1, 0.7, 1.7, mullions=1)  # back floor 1
    f.rect([11.59, 7.66], [-7.1, 7.66], 0.5, 1.1, 0.7, 1.7, mullions=1)  # back floor 1
    f.rect([11.59, 7.66], [-7.1, 7.66], 0.7, 1.1, 0.7, 1.7, mullions=1)  # back floor 1
    f.rect([11.59, 7.66], [-7.1, 7.66], 0.9, 1.1, 0.7, 1.7, mullions=1)  # back floor 1
    f.rect([11.59, 7.66], [-7.1, 7.66], 0.1, 1.1, 2.95, 3.95, mullions=1)  # back floor 2
    f.rect([11.59, 7.66], [-7.1, 7.66], 0.3, 1.1, 2.95, 3.95, mullions=1)  # back floor 2
    f.rect([11.59, 7.66], [-7.1, 7.66], 0.5, 1.1, 2.95, 3.95, mullions=1)  # back floor 2
    f.rect([11.59, 7.66], [-7.1, 7.66], 0.7, 1.1, 2.95, 3.95, mullions=1)  # back floor 2
    f.rect([11.59, 7.66], [-7.1, 7.66], 0.9, 1.1, 2.95, 3.95, mullions=1)  # back floor 2
    f.rect([-7.1, 7.66], [-7.1, -5.56], 0.12, 1.1, 0.7, 1.7, mullions=1)  # other floor 1
    f.rect([-7.1, 7.66], [-7.1, -5.56], 0.38, 1.1, 0.7, 1.7, mullions=1)  # other floor 1
    f.rect([-7.1, 7.66], [-7.1, -5.56], 0.62, 1.1, 0.7, 1.7, mullions=1)  # other floor 1
    f.rect([-7.1, 7.66], [-7.1, -5.56], 0.88, 1.1, 0.7, 1.7, mullions=1)  # other floor 1
    f.rect([-7.1, 7.66], [-7.1, -5.56], 0.12, 1.1, 2.95, 3.95, mullions=1)  # other floor 2
    f.rect([-7.1, 7.66], [-7.1, -5.56], 0.38, 1.1, 2.95, 3.95, mullions=1)  # other floor 2
    f.rect([-7.1, 7.66], [-7.1, -5.56], 0.62, 1.1, 2.95, 3.95, mullions=1)  # other floor 2
    f.rect([-7.1, 7.66], [-7.1, -5.56], 0.88, 1.1, 2.95, 3.95, mullions=1)  # other floor 2
    f.door([-7.1, -5.56], [11.59, -5.56], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-7.1, -5.56], [11.59, -5.56], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-7.1, 11.59, -5.56, 7.66, 0.55, mat="trim", h0=0.0)  # base/foundation band
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('wood')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '1.5 stories; Overture h4.6 eave 4.5 ridge 8.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": '—'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
