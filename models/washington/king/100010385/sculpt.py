#!/usr/bin/env python3
"""Wenberg, Dr. Johan and Louise, House (100010385), Issaquah — individual manual sculpt.
Evidence read/seen: Nomination Text/Photos NOT digitized (1965B). House footprint only.
Footprint: Overture 2026-12-16.0 GERS ad576c25-3f9f-40e1-856f-39a4b9c2a807, plan 20.6x11.3 m, fill 0.99, azimuth 158.8 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 5 m, total 8 m. Overture h2.3 spurious eave 5 ridge 8.
Gaps: Not digitized."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'ad576c25-3f9f-40e1-856f-39a4b9c2a807','version':3,
  'outline':[[-122.03013,47.5529954],[-122.0299896,47.5530316],[-122.0300876,47.5532046],[-122.030228,47.5531683],[-122.03013,47.5529954]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '100010385', 'ad576c25-3f9f-40e1-856f-39a4b9c2a807', 'Wenberg, Dr. Johan and Louise, House'
WALL, ROOF, ACCENT = (0.8, 0.74, 0.66, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 5, 8

def build():
    f = Frame(GERS, 158.8)  # u along principal facade azimuth, v depth
    f.walls_rect(-10.28, 10.29, -5.67, 5.67, 5)  # main mass 20.6x11.3 m
    f.gable_roof(-10.28, 10.29, -5.67, 5.67, 5, 8, axis="x", over=0.35)
    f.gable_roof(-5, 5, -8.07, -5.67, 3.6, 5, axis="y", over=0.25)  # porch roof
    f.column(-4.7, -7.77, 0, 3.2, r=0.14)  # porch column
    f.column(-1.56, -7.77, 0, 3.2, r=0.14)  # porch column
    f.column(1.57, -7.77, 0, 3.2, r=0.14)  # porch column
    f.column(4.7, -7.77, 0, 3.2, r=0.14)  # porch column
    f.chimney(6.17, 1.13, 3.5, 9, w=0.85)
    f.rect([-10.28, -5.67], [10.29, -5.67], 0.08, 1.1, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-10.28, -5.67], [10.29, -5.67], 0.25, 1.1, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-10.28, -5.67], [10.29, -5.67], 0.75, 1.1, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-10.28, -5.67], [10.29, -5.67], 0.92, 1.1, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-10.28, -5.67], [10.29, -5.67], 0.08, 1.1, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-10.28, -5.67], [10.29, -5.67], 0.25, 1.1, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-10.28, -5.67], [10.29, -5.67], 0.42, 1.1, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-10.28, -5.67], [10.29, -5.67], 0.58, 1.1, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-10.28, -5.67], [10.29, -5.67], 0.75, 1.1, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-10.28, -5.67], [10.29, -5.67], 0.92, 1.1, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([10.29, -5.67], [10.29, 5.67], 0.17, 1.1, 0.7, 1.95, mullions=1)  # side floor 1
    f.rect([10.29, -5.67], [10.29, 5.67], 0.5, 1.1, 0.7, 1.95, mullions=1)  # side floor 1
    f.rect([10.29, -5.67], [10.29, 5.67], 0.83, 1.1, 0.7, 1.95, mullions=1)  # side floor 1
    f.rect([10.29, -5.67], [10.29, 5.67], 0.17, 1.1, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([10.29, -5.67], [10.29, 5.67], 0.5, 1.1, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([10.29, -5.67], [10.29, 5.67], 0.83, 1.1, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([10.29, 5.67], [-10.28, 5.67], 0.1, 1.1, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([10.29, 5.67], [-10.28, 5.67], 0.3, 1.1, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([10.29, 5.67], [-10.28, 5.67], 0.5, 1.1, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([10.29, 5.67], [-10.28, 5.67], 0.7, 1.1, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([10.29, 5.67], [-10.28, 5.67], 0.9, 1.1, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([10.29, 5.67], [-10.28, 5.67], 0.1, 1.1, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([10.29, 5.67], [-10.28, 5.67], 0.3, 1.1, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([10.29, 5.67], [-10.28, 5.67], 0.5, 1.1, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([10.29, 5.67], [-10.28, 5.67], 0.7, 1.1, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([10.29, 5.67], [-10.28, 5.67], 0.9, 1.1, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([-10.28, 5.67], [-10.28, -5.67], 0.17, 1.1, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-10.28, 5.67], [-10.28, -5.67], 0.5, 1.1, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-10.28, 5.67], [-10.28, -5.67], 0.83, 1.1, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-10.28, 5.67], [-10.28, -5.67], 0.17, 1.1, 3.2, 4.45, mullions=1)  # other floor 2
    f.rect([-10.28, 5.67], [-10.28, -5.67], 0.5, 1.1, 3.2, 4.45, mullions=1)  # other floor 2
    f.rect([-10.28, 5.67], [-10.28, -5.67], 0.83, 1.1, 3.2, 4.45, mullions=1)  # other floor 2
    f.door([-10.28, -5.67], [10.29, -5.67], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-10.28, -5.67], [10.29, -5.67], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-10.28, 10.29, -5.67, 5.67, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": 'Overture h2.3 spurious eave 5 ridge 8.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Not digitized.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
