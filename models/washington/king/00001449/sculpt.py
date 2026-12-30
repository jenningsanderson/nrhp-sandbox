#!/usr/bin/env python3
"""Shawnee House (00001449), Vashon — individual manual sculpt.
Evidence read/seen: S7: limestone foundation wood shingle walls brick, Tuscan columns Palladian windows; Photo p1 viewed shingled 2.5-story house dormers porches.
Footprint: Overture 2026-12-16.0 GERS 034565fd-a030-4e9c-813f-b0cca22d801b, plan 14.5x14.1 m, fill 0.84, azimuth 111.7 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 7.5 m, total 11 m. 2.5 stories; Overture h5.7 low eave 7.5 ridge 11.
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
 {'gersId':'034565fd-a030-4e9c-813f-b0cca22d801b','version':3,
  'outline':[[-122.4831144,47.3823633],[-122.4831616,47.3822606],[-122.4829889,47.3822242],[-122.4829433,47.3823236],[-122.4829824,47.3823318],[-122.4829751,47.3823476],[-122.4830646,47.3823665],[-122.4830704,47.382354],[-122.4831144,47.3823633]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '00001449', '034565fd-a030-4e9c-813f-b0cca22d801b', 'Shawnee House'
WALL, ROOF, ACCENT = (0.6, 0.52, 0.44, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 7.5, 11

def build():
    f = Frame(GERS, 111.7)  # u along principal facade azimuth, v depth
    f.walls_rect(-6.49, 6.78, -9.12, 3.84, 7.5)  # main mass 13.3x13.0 m
    f.gable_roof(-6.49, 6.78, -9.12, 3.84, 7.5, 11, axis="x", over=0.35)
    f.hip_roof(-4.85, 5.15, -11.72, -9.12, 4, 5.1, 0.78, over=0.25)  # porch roof
    f.column(-4.55, -11.42, 0, 3.6, r=0.14)  # porch column
    f.column(-1.42, -11.42, 0, 3.6, r=0.14)  # porch column
    f.column(1.71, -11.42, 0, 3.6, r=0.14)  # porch column
    f.column(4.85, -11.42, 0, 3.6, r=0.14)  # porch column
    f.walls_rect(-4.97, -3.57, -7.58, -5.98, 9, h0=7.1)  # dormer
    f.gable_roof(-4.97, -3.57, -7.58, -5.98, 9, 9.8, axis="y", over=0.15)
    f.rect([-4.97, -7.58], [-3.57, -7.58], 0.5, 0.8, 7.6, 8.8)
    f.walls_rect(-0.55, 0.85, -7.58, -5.98, 9, h0=7.1)  # dormer
    f.gable_roof(-0.55, 0.85, -7.58, -5.98, 9, 9.8, axis="y", over=0.15)
    f.rect([-0.55, -7.58], [0.85, -7.58], 0.5, 0.8, 7.6, 8.8)
    f.walls_rect(3.87, 5.27, -7.58, -5.98, 9, h0=7.1)  # dormer
    f.gable_roof(3.87, 5.27, -7.58, -5.98, 9, 9.8, axis="y", over=0.15)
    f.rect([3.87, -7.58], [5.27, -7.58], 0.5, 0.8, 7.6, 8.8)
    f.chimney(3.46, -0.7, 6, 12, w=0.85)
    f.walls_rect(2.13, 6.13, -10.22, -9.12, 6)  # projecting bay
    f.hip_roof(2.13, 6.13, -10.22, -9.12, 6, 6.8, 0.33, over=0.15)
    f.rect([2.13, -10.22], [6.13, -10.22], 0.5, 2.4, 1.0, 5.4, mullions=2)
    f.rect([-6.49, -9.12], [6.78, -9.12], 0.1, 1.1, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-6.49, -9.12], [6.78, -9.12], 0.3, 1.1, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-6.49, -9.12], [6.78, -9.12], 0.7, 1.1, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-6.49, -9.12], [6.78, -9.12], 0.9, 1.1, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-6.49, -9.12], [6.78, -9.12], 0.1, 1.1, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-6.49, -9.12], [6.78, -9.12], 0.3, 1.1, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-6.49, -9.12], [6.78, -9.12], 0.5, 1.1, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-6.49, -9.12], [6.78, -9.12], 0.7, 1.1, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-6.49, -9.12], [6.78, -9.12], 0.9, 1.1, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-6.49, -9.12], [6.78, -9.12], 0.1, 1.1, 5.7, 6.95, mullions=1)  # front floor 3
    f.rect([-6.49, -9.12], [6.78, -9.12], 0.3, 1.1, 5.7, 6.95, mullions=1)  # front floor 3
    f.rect([-6.49, -9.12], [6.78, -9.12], 0.5, 1.1, 5.7, 6.95, mullions=1)  # front floor 3
    f.rect([-6.49, -9.12], [6.78, -9.12], 0.7, 1.1, 5.7, 6.95, mullions=1)  # front floor 3
    f.rect([-6.49, -9.12], [6.78, -9.12], 0.9, 1.1, 5.7, 6.95, mullions=1)  # front floor 3
    f.rect([6.78, -9.12], [6.78, 3.84], 0.12, 1.1, 0.7, 1.95, mullions=1)  # side floor 1
    f.rect([6.78, -9.12], [6.78, 3.84], 0.38, 1.1, 0.7, 1.95, mullions=1)  # side floor 1
    f.rect([6.78, -9.12], [6.78, 3.84], 0.62, 1.1, 0.7, 1.95, mullions=1)  # side floor 1
    f.rect([6.78, -9.12], [6.78, 3.84], 0.88, 1.1, 0.7, 1.95, mullions=1)  # side floor 1
    f.rect([6.78, -9.12], [6.78, 3.84], 0.12, 1.1, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([6.78, -9.12], [6.78, 3.84], 0.38, 1.1, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([6.78, -9.12], [6.78, 3.84], 0.62, 1.1, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([6.78, -9.12], [6.78, 3.84], 0.88, 1.1, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([6.78, -9.12], [6.78, 3.84], 0.12, 1.1, 5.7, 6.95, mullions=1)  # side floor 3
    f.rect([6.78, -9.12], [6.78, 3.84], 0.38, 1.1, 5.7, 6.95, mullions=1)  # side floor 3
    f.rect([6.78, -9.12], [6.78, 3.84], 0.62, 1.1, 5.7, 6.95, mullions=1)  # side floor 3
    f.rect([6.78, -9.12], [6.78, 3.84], 0.88, 1.1, 5.7, 6.95, mullions=1)  # side floor 3
    f.rect([6.78, 3.84], [-6.49, 3.84], 0.12, 1.1, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([6.78, 3.84], [-6.49, 3.84], 0.38, 1.1, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([6.78, 3.84], [-6.49, 3.84], 0.62, 1.1, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([6.78, 3.84], [-6.49, 3.84], 0.88, 1.1, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([6.78, 3.84], [-6.49, 3.84], 0.12, 1.1, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([6.78, 3.84], [-6.49, 3.84], 0.38, 1.1, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([6.78, 3.84], [-6.49, 3.84], 0.62, 1.1, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([6.78, 3.84], [-6.49, 3.84], 0.88, 1.1, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([6.78, 3.84], [-6.49, 3.84], 0.12, 1.1, 5.7, 6.95, mullions=1)  # back floor 3
    f.rect([6.78, 3.84], [-6.49, 3.84], 0.38, 1.1, 5.7, 6.95, mullions=1)  # back floor 3
    f.rect([6.78, 3.84], [-6.49, 3.84], 0.62, 1.1, 5.7, 6.95, mullions=1)  # back floor 3
    f.rect([6.78, 3.84], [-6.49, 3.84], 0.88, 1.1, 5.7, 6.95, mullions=1)  # back floor 3
    f.rect([-6.49, 3.84], [-6.49, -9.12], 0.12, 1.1, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-6.49, 3.84], [-6.49, -9.12], 0.38, 1.1, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-6.49, 3.84], [-6.49, -9.12], 0.62, 1.1, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-6.49, 3.84], [-6.49, -9.12], 0.88, 1.1, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-6.49, 3.84], [-6.49, -9.12], 0.12, 1.1, 3.2, 4.45, mullions=1)  # other floor 2
    f.rect([-6.49, 3.84], [-6.49, -9.12], 0.38, 1.1, 3.2, 4.45, mullions=1)  # other floor 2
    f.rect([-6.49, 3.84], [-6.49, -9.12], 0.62, 1.1, 3.2, 4.45, mullions=1)  # other floor 2
    f.rect([-6.49, 3.84], [-6.49, -9.12], 0.88, 1.1, 3.2, 4.45, mullions=1)  # other floor 2
    f.rect([-6.49, 3.84], [-6.49, -9.12], 0.12, 1.1, 5.7, 6.95, mullions=1)  # other floor 3
    f.rect([-6.49, 3.84], [-6.49, -9.12], 0.38, 1.1, 5.7, 6.95, mullions=1)  # other floor 3
    f.rect([-6.49, 3.84], [-6.49, -9.12], 0.62, 1.1, 5.7, 6.95, mullions=1)  # other floor 3
    f.rect([-6.49, 3.84], [-6.49, -9.12], 0.88, 1.1, 5.7, 6.95, mullions=1)  # other floor 3
    f.door([-6.49, -9.12], [6.78, -9.12], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-6.49, -9.12], [6.78, -9.12], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-6.49, 6.78, -9.12, 3.84, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2.5 stories; Overture h5.7 low eave 7.5 ridge 11.'}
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
