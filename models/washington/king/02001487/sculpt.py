#!/usr/bin/env python3
"""Shuey, Henry Owen, House (02001487), Seattle — individual manual sculpt.
Evidence read/seen: S7: revival house concrete foundation composition shingles brick chimneys; Photo p1 viewed 2-story column porch house pediment.
Footprint: Overture 2026-12-16.0 GERS 29c4eb84-6595-462b-8eae-57be60f4852a, plan 16.8x11.1 m, fill 0.86, azimuth 92.4 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 7.5 m, total 10.5 m. 2 stories; Overture h6.3 eave 7.5 ridge 10.5.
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
 {'gersId':'29c4eb84-6595-462b-8eae-57be60f4852a','version':2,
  'outline':[[-122.3103654,47.667234],[-122.3103639,47.6673163],[-122.3105839,47.6673181],[-122.3105854,47.6672331],[-122.3105131,47.6672325],[-122.3105133,47.6672198],[-122.3104652,47.6672194],[-122.310465,47.6672312],[-122.3103979,47.6672307],[-122.3103978,47.6672342],[-122.3103654,47.667234]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '02001487', '29c4eb84-6595-462b-8eae-57be60f4852a', 'Shuey, Henry Owen, House'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 7.5, 10.5

def build():
    f = Frame(GERS, 92.4)  # u along principal facade azimuth, v depth
    f.walls_rect(-8.62, 6.92, -2.74, 7.57, 7.5)  # main mass 15.5x10.3 m
    f.hip_roof(-8.62, 6.92, -2.74, 7.57, 7.5, 10.5, 3.3, over=0.35)
    f.gable_roof(-6.35, 4.65, -5.74, -2.74, 7, 8.4, axis="y", over=0.25)  # porch roof
    f.column(-6.05, -5.44, 0, 6.6, r=0.14)  # porch column
    f.column(-3.45, -5.44, 0, 6.6, r=0.14)  # porch column
    f.column(-0.85, -5.44, 0, 6.6, r=0.14)  # porch column
    f.column(1.75, -5.44, 0, 6.6, r=0.14)  # porch column
    f.column(4.35, -5.44, 0, 6.6, r=0.14)  # porch column
    f.chimney(3.81, 3.96, 6, 11.5, w=0.85)
    f.walls_rect(-5.44, -4.04, -1.69, -0.09, 9, h0=7.1)  # dormer
    f.gable_roof(-5.44, -4.04, -1.69, -0.09, 9, 9.8, axis="y", over=0.15)
    f.rect([-5.44, -1.69], [-4.04, -1.69], 0.5, 0.8, 7.6, 8.8)
    f.walls_rect(2.33, 3.73, -1.69, -0.09, 9, h0=7.1)  # dormer
    f.gable_roof(2.33, 3.73, -1.69, -0.09, 9, 9.8, axis="y", over=0.15)
    f.rect([2.33, -1.69], [3.73, -1.69], 0.5, 0.8, 7.6, 8.8)
    f.rect([-8.62, -2.74], [6.92, -2.74], 0.1, 1.1, 0.95, 3.2, mullions=1)  # front floor 1
    f.rect([-8.62, -2.74], [6.92, -2.74], 0.3, 1.1, 0.95, 3.2, mullions=1)  # front floor 1
    f.rect([-8.62, -2.74], [6.92, -2.74], 0.7, 1.1, 0.95, 3.2, mullions=1)  # front floor 1
    f.rect([-8.62, -2.74], [6.92, -2.74], 0.9, 1.1, 0.95, 3.2, mullions=1)  # front floor 1
    f.rect([-8.62, -2.74], [6.92, -2.74], 0.1, 1.1, 4.7, 6.95, mullions=1)  # front floor 2
    f.rect([-8.62, -2.74], [6.92, -2.74], 0.3, 1.1, 4.7, 6.95, mullions=1)  # front floor 2
    f.rect([-8.62, -2.74], [6.92, -2.74], 0.5, 1.1, 4.7, 6.95, mullions=1)  # front floor 2
    f.rect([-8.62, -2.74], [6.92, -2.74], 0.7, 1.1, 4.7, 6.95, mullions=1)  # front floor 2
    f.rect([-8.62, -2.74], [6.92, -2.74], 0.9, 1.1, 4.7, 6.95, mullions=1)  # front floor 2
    f.rect([6.92, -2.74], [6.92, 7.57], 0.17, 1.1, 0.95, 3.2, mullions=1)  # side floor 1
    f.rect([6.92, -2.74], [6.92, 7.57], 0.5, 1.1, 0.95, 3.2, mullions=1)  # side floor 1
    f.rect([6.92, -2.74], [6.92, 7.57], 0.83, 1.1, 0.95, 3.2, mullions=1)  # side floor 1
    f.rect([6.92, -2.74], [6.92, 7.57], 0.17, 1.1, 4.7, 6.95, mullions=1)  # side floor 2
    f.rect([6.92, -2.74], [6.92, 7.57], 0.5, 1.1, 4.7, 6.95, mullions=1)  # side floor 2
    f.rect([6.92, -2.74], [6.92, 7.57], 0.83, 1.1, 4.7, 6.95, mullions=1)  # side floor 2
    f.rect([6.92, 7.57], [-8.62, 7.57], 0.12, 1.1, 0.95, 3.2, mullions=1)  # back floor 1
    f.rect([6.92, 7.57], [-8.62, 7.57], 0.38, 1.1, 0.95, 3.2, mullions=1)  # back floor 1
    f.rect([6.92, 7.57], [-8.62, 7.57], 0.62, 1.1, 0.95, 3.2, mullions=1)  # back floor 1
    f.rect([6.92, 7.57], [-8.62, 7.57], 0.88, 1.1, 0.95, 3.2, mullions=1)  # back floor 1
    f.rect([6.92, 7.57], [-8.62, 7.57], 0.12, 1.1, 4.7, 6.95, mullions=1)  # back floor 2
    f.rect([6.92, 7.57], [-8.62, 7.57], 0.38, 1.1, 4.7, 6.95, mullions=1)  # back floor 2
    f.rect([6.92, 7.57], [-8.62, 7.57], 0.62, 1.1, 4.7, 6.95, mullions=1)  # back floor 2
    f.rect([6.92, 7.57], [-8.62, 7.57], 0.88, 1.1, 4.7, 6.95, mullions=1)  # back floor 2
    f.rect([-8.62, 7.57], [-8.62, -2.74], 0.17, 1.1, 0.95, 3.2, mullions=1)  # other floor 1
    f.rect([-8.62, 7.57], [-8.62, -2.74], 0.5, 1.1, 0.95, 3.2, mullions=1)  # other floor 1
    f.rect([-8.62, 7.57], [-8.62, -2.74], 0.83, 1.1, 0.95, 3.2, mullions=1)  # other floor 1
    f.rect([-8.62, 7.57], [-8.62, -2.74], 0.17, 1.1, 4.7, 6.95, mullions=1)  # other floor 2
    f.rect([-8.62, 7.57], [-8.62, -2.74], 0.5, 1.1, 4.7, 6.95, mullions=1)  # other floor 2
    f.rect([-8.62, 7.57], [-8.62, -2.74], 0.83, 1.1, 4.7, 6.95, mullions=1)  # other floor 2
    f.door([-8.62, -2.74], [6.92, -2.74], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-8.62, -2.74], [6.92, -2.74], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-8.62, 6.92, -2.74, 7.57, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2 stories; Overture h6.3 eave 7.5 ridge 10.5.'}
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
