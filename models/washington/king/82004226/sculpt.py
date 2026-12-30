#!/usr/bin/env python3
"""Eddy, James G., House and Grounds (82004226), Medina — individual manual sculpt.
Evidence read/seen: S7: large 2-story wood-frame residence, cedar shingle siding, brick chimney, garden/lake facades, dining porch; Photo p1 viewed: long low white house, central portico, dormered roof.
Footprint: Overture 2026-12-16.0 GERS 004e3f16-5a40-4eea-8905-fe9405555a45, plan 26.4x20.8 m, fill 0.54, azimuth 36.7 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 6.5 m, total 9.5 m. 2 stories; Overture h4.7 low, eave 6.5 ridge 9.5.
Gaps: Grounds excluded; duplicate NRHP ref 86003139 same building/GERS."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'004e3f16-5a40-4eea-8905-fe9405555a45','version':2,
  'outline':[[-122.2408351,47.6195591],[-122.2408313,47.6196462],[-122.2407733,47.619715],[-122.2408249,47.6197338],[-122.2408163,47.6197478],[-122.2408704,47.6197685],[-122.240904,47.6197286],[-122.2409477,47.6196843],[-122.2410415,47.6196861],[-122.2410463,47.6195738],[-122.2410227,47.6195736],[-122.2410224,47.6195539],[-122.2408351,47.6195591]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '82004226', '004e3f16-5a40-4eea-8905-fe9405555a45', 'Eddy, James G., House and Grounds'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.44, 0.4, 0.34, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 6.5, 9.5

def build():
    f = Frame(GERS, 36.7)  # u along principal facade azimuth, v depth
    f.walls_rect(-11.26, 8.16, -8.77, 6.52, 6.5)  # main mass 19.4x15.3 m
    f.hip_roof(-11.26, 8.16, -8.77, 6.52, 6.5, 9.5, 4.89, over=0.35)
    f.gable_roof(-6.55, 3.45, -11.77, -8.77, 4.2, 5.6, axis="y", over=0.25)  # porch roof
    f.column(-6.25, -11.47, 0, 3.8, r=0.14)  # porch column
    f.column(-3.11, -11.47, 0, 3.8, r=0.14)  # porch column
    f.column(0.02, -11.47, 0, 3.8, r=0.14)  # porch column
    f.column(3.15, -11.47, 0, 3.8, r=0.14)  # porch column
    f.walls_rect(-9.53, -8.13, -6.82, -5.22, 8, h0=6.1)  # dormer
    f.gable_roof(-9.53, -8.13, -6.82, -5.22, 8, 8.8, axis="y", over=0.15)
    f.rect([-9.53, -6.82], [-8.13, -6.82], 0.5, 0.8, 6.6, 7.8)
    f.walls_rect(-4.67, -3.27, -6.82, -5.22, 8, h0=6.1)  # dormer
    f.gable_roof(-4.67, -3.27, -6.82, -5.22, 8, 8.8, axis="y", over=0.15)
    f.rect([-4.67, -6.82], [-3.27, -6.82], 0.5, 0.8, 6.6, 7.8)
    f.walls_rect(0.18, 1.58, -6.82, -5.22, 8, h0=6.1)  # dormer
    f.gable_roof(0.18, 1.58, -6.82, -5.22, 8, 8.8, axis="y", over=0.15)
    f.rect([0.18, -6.82], [1.58, -6.82], 0.5, 0.8, 6.6, 7.8)
    f.walls_rect(5.04, 6.44, -6.82, -5.22, 8, h0=6.1)  # dormer
    f.gable_roof(5.04, 6.44, -6.82, -5.22, 8, 8.8, axis="y", over=0.15)
    f.rect([5.04, -6.82], [6.44, -6.82], 0.5, 0.8, 6.6, 7.8)
    f.chimney(3.89, 0.4, 5, 10.4, w=0.85)
    f.rect([-11.26, -8.77], [8.16, -8.77], 0.05, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-11.26, -8.77], [8.16, -8.77], 0.14, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-11.26, -8.77], [8.16, -8.77], 0.23, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-11.26, -8.77], [8.16, -8.77], 0.32, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-11.26, -8.77], [8.16, -8.77], 0.41, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-11.26, -8.77], [8.16, -8.77], 0.59, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-11.26, -8.77], [8.16, -8.77], 0.68, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-11.26, -8.77], [8.16, -8.77], 0.77, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-11.26, -8.77], [8.16, -8.77], 0.86, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-11.26, -8.77], [8.16, -8.77], 0.95, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-11.26, -8.77], [8.16, -8.77], 0.05, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-11.26, -8.77], [8.16, -8.77], 0.14, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-11.26, -8.77], [8.16, -8.77], 0.23, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-11.26, -8.77], [8.16, -8.77], 0.32, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-11.26, -8.77], [8.16, -8.77], 0.41, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-11.26, -8.77], [8.16, -8.77], 0.5, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-11.26, -8.77], [8.16, -8.77], 0.59, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-11.26, -8.77], [8.16, -8.77], 0.68, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-11.26, -8.77], [8.16, -8.77], 0.77, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-11.26, -8.77], [8.16, -8.77], 0.86, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-11.26, -8.77], [8.16, -8.77], 0.95, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([8.16, -8.77], [8.16, 6.52], 0.12, 1.1, 0.95, 2.7, mullions=1)  # side floor 1
    f.rect([8.16, -8.77], [8.16, 6.52], 0.38, 1.1, 0.95, 2.7, mullions=1)  # side floor 1
    f.rect([8.16, -8.77], [8.16, 6.52], 0.62, 1.1, 0.95, 2.7, mullions=1)  # side floor 1
    f.rect([8.16, -8.77], [8.16, 6.52], 0.88, 1.1, 0.95, 2.7, mullions=1)  # side floor 1
    f.rect([8.16, -8.77], [8.16, 6.52], 0.12, 1.1, 4.2, 5.95, mullions=1)  # side floor 2
    f.rect([8.16, -8.77], [8.16, 6.52], 0.38, 1.1, 4.2, 5.95, mullions=1)  # side floor 2
    f.rect([8.16, -8.77], [8.16, 6.52], 0.62, 1.1, 4.2, 5.95, mullions=1)  # side floor 2
    f.rect([8.16, -8.77], [8.16, 6.52], 0.88, 1.1, 4.2, 5.95, mullions=1)  # side floor 2
    f.rect([8.16, 6.52], [-11.26, 6.52], 0.05, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([8.16, 6.52], [-11.26, 6.52], 0.15, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([8.16, 6.52], [-11.26, 6.52], 0.25, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([8.16, 6.52], [-11.26, 6.52], 0.35, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([8.16, 6.52], [-11.26, 6.52], 0.45, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([8.16, 6.52], [-11.26, 6.52], 0.55, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([8.16, 6.52], [-11.26, 6.52], 0.65, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([8.16, 6.52], [-11.26, 6.52], 0.75, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([8.16, 6.52], [-11.26, 6.52], 0.85, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([8.16, 6.52], [-11.26, 6.52], 0.95, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([8.16, 6.52], [-11.26, 6.52], 0.05, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([8.16, 6.52], [-11.26, 6.52], 0.15, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([8.16, 6.52], [-11.26, 6.52], 0.25, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([8.16, 6.52], [-11.26, 6.52], 0.35, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([8.16, 6.52], [-11.26, 6.52], 0.45, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([8.16, 6.52], [-11.26, 6.52], 0.55, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([8.16, 6.52], [-11.26, 6.52], 0.65, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([8.16, 6.52], [-11.26, 6.52], 0.75, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([8.16, 6.52], [-11.26, 6.52], 0.85, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([8.16, 6.52], [-11.26, 6.52], 0.95, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([-11.26, 6.52], [-11.26, -8.77], 0.12, 1.1, 0.95, 2.7, mullions=1)  # other floor 1
    f.rect([-11.26, 6.52], [-11.26, -8.77], 0.38, 1.1, 0.95, 2.7, mullions=1)  # other floor 1
    f.rect([-11.26, 6.52], [-11.26, -8.77], 0.62, 1.1, 0.95, 2.7, mullions=1)  # other floor 1
    f.rect([-11.26, 6.52], [-11.26, -8.77], 0.88, 1.1, 0.95, 2.7, mullions=1)  # other floor 1
    f.rect([-11.26, 6.52], [-11.26, -8.77], 0.12, 1.1, 4.2, 5.95, mullions=1)  # other floor 2
    f.rect([-11.26, 6.52], [-11.26, -8.77], 0.38, 1.1, 4.2, 5.95, mullions=1)  # other floor 2
    f.rect([-11.26, 6.52], [-11.26, -8.77], 0.62, 1.1, 4.2, 5.95, mullions=1)  # other floor 2
    f.rect([-11.26, 6.52], [-11.26, -8.77], 0.88, 1.1, 4.2, 5.95, mullions=1)  # other floor 2
    f.door([-11.26, -8.77], [8.16, -8.77], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-11.26, -8.77], [8.16, -8.77], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-11.26, 8.16, -8.77, 6.52, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2 stories; Overture h4.7 low, eave 6.5 ridge 9.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Grounds excluded; duplicate NRHP ref 86003139 same building/GERS.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
