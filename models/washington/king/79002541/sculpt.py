#!/usr/bin/env python3
"""Thompson, Will H., House (79002541), Seattle — individual manual sculpt.
Evidence read/seen: S7: 2.5-story cedar frame clapboard brick foundation full basement high hip roof tall chimneys dormers, west gable east 3-story octagonal tower; Photo p1 viewed turret house.
Footprint: Overture 2026-12-16.0 GERS 960011a8-1c62-4b2b-bbf3-859355ff7ced, plan 18.1x14.4 m, fill 0.79, azimuth 85.1 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 9 m, total 13 m. 2.5 stories; Overture h6.3 eave 9 ridge 13.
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
 {'gersId':'960011a8-1c62-4b2b-bbf3-859355ff7ced','version':2,
  'outline':[[-122.291738,47.5900472],[-122.2915711,47.5900466],[-122.291571,47.590059],[-122.2915402,47.5900788],[-122.2915396,47.5901452],[-122.2915466,47.590154],[-122.291559,47.5901608],[-122.2915731,47.5901635],[-122.2916052,47.5901637],[-122.2916053,47.5901572],[-122.2916712,47.5901574],[-122.2916712,47.5901642],[-122.2916816,47.5901642],[-122.291687,47.5901685],[-122.2917199,47.5901686],[-122.2917285,47.5901633],[-122.2917386,47.5901633],[-122.2917388,47.5901415],[-122.2917698,47.5901416],[-122.2917705,47.5900572],[-122.2917379,47.5900571],[-122.291738,47.5900472]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '79002541', '960011a8-1c62-4b2b-bbf3-859355ff7ced', 'Thompson, Will H., House'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 9, 13

def build():
    f = Frame(GERS, 85.1)  # u along principal facade azimuth, v depth
    f.walls_rect(-8.29, 7.81, -8.89, 3.9, 9)  # main mass 16.1x12.8 m
    f.hip_roof(-8.29, 7.81, -8.89, 3.9, 9, 13, 4.09, over=0.35)
    f.cylinder(-7, -5.69, 0, 11, 2.1, seg=16)  # round tower
    f.cylinder(-7, -5.69, 11, 15, 2.35, mat="roof", seg=16, r_top=0.12)  # conical cap
    f.walls_rect(-0.72, 8.28, -8.89, 3.9, 9)  # cross-gable wing
    f.gable_roof(-0.72, 8.28, -8.89, 3.9, 9, 13.5, axis="y", over=0.3)
    f.hip_roof(-8.46, 1.54, -11.49, -8.89, 4, 5.1, 0.78, over=0.25)  # porch roof
    f.column(-8.16, -11.19, 0, 3.6, r=0.14)  # porch column
    f.column(-5.02, -11.19, 0, 3.6, r=0.14)  # porch column
    f.column(-1.89, -11.19, 0, 3.6, r=0.14)  # porch column
    f.column(1.24, -11.19, 0, 3.6, r=0.14)  # porch column
    f.walls_rect(-4.96, -3.56, -7.39, -5.79, 10.5, h0=8.6)  # dormer
    f.gable_roof(-4.96, -3.56, -7.39, -5.79, 10.5, 11.3, axis="y", over=0.15)
    f.rect([-4.96, -7.39], [-3.56, -7.39], 0.5, 0.8, 9.1, 10.3)
    f.walls_rect(3.08, 4.48, -7.39, -5.79, 10.5, h0=8.6)  # dormer
    f.gable_roof(3.08, 4.48, -7.39, -5.79, 10.5, 11.3, axis="y", over=0.15)
    f.rect([3.08, -7.39], [4.48, -7.39], 0.5, 0.8, 9.1, 10.3)
    f.chimney(1.37, 0.06, 7.5, 14, w=0.85)
    f.rect([-8.29, -8.89], [7.81, -8.89], 0.1, 1.1, 0.95, 2.45, mullions=1)  # front floor 1
    f.rect([-8.29, -8.89], [7.81, -8.89], 0.3, 1.1, 0.95, 2.45, mullions=1)  # front floor 1
    f.rect([-8.29, -8.89], [7.81, -8.89], 0.7, 1.1, 0.95, 2.45, mullions=1)  # front floor 1
    f.rect([-8.29, -8.89], [7.81, -8.89], 0.9, 1.1, 0.95, 2.45, mullions=1)  # front floor 1
    f.rect([-8.29, -8.89], [7.81, -8.89], 0.1, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-8.29, -8.89], [7.81, -8.89], 0.3, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-8.29, -8.89], [7.81, -8.89], 0.5, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-8.29, -8.89], [7.81, -8.89], 0.7, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-8.29, -8.89], [7.81, -8.89], 0.9, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-8.29, -8.89], [7.81, -8.89], 0.1, 1.1, 6.95, 8.45, mullions=1)  # front floor 3
    f.rect([-8.29, -8.89], [7.81, -8.89], 0.3, 1.1, 6.95, 8.45, mullions=1)  # front floor 3
    f.rect([-8.29, -8.89], [7.81, -8.89], 0.5, 1.1, 6.95, 8.45, mullions=1)  # front floor 3
    f.rect([-8.29, -8.89], [7.81, -8.89], 0.7, 1.1, 6.95, 8.45, mullions=1)  # front floor 3
    f.rect([-8.29, -8.89], [7.81, -8.89], 0.9, 1.1, 6.95, 8.45, mullions=1)  # front floor 3
    f.rect([7.81, -8.89], [7.81, 3.9], 0.12, 1.1, 0.95, 2.45, mullions=1)  # side floor 1
    f.rect([7.81, -8.89], [7.81, 3.9], 0.38, 1.1, 0.95, 2.45, mullions=1)  # side floor 1
    f.rect([7.81, -8.89], [7.81, 3.9], 0.62, 1.1, 0.95, 2.45, mullions=1)  # side floor 1
    f.rect([7.81, -8.89], [7.81, 3.9], 0.88, 1.1, 0.95, 2.45, mullions=1)  # side floor 1
    f.rect([7.81, -8.89], [7.81, 3.9], 0.12, 1.1, 3.95, 5.45, mullions=1)  # side floor 2
    f.rect([7.81, -8.89], [7.81, 3.9], 0.38, 1.1, 3.95, 5.45, mullions=1)  # side floor 2
    f.rect([7.81, -8.89], [7.81, 3.9], 0.62, 1.1, 3.95, 5.45, mullions=1)  # side floor 2
    f.rect([7.81, -8.89], [7.81, 3.9], 0.88, 1.1, 3.95, 5.45, mullions=1)  # side floor 2
    f.rect([7.81, -8.89], [7.81, 3.9], 0.12, 1.1, 6.95, 8.45, mullions=1)  # side floor 3
    f.rect([7.81, -8.89], [7.81, 3.9], 0.38, 1.1, 6.95, 8.45, mullions=1)  # side floor 3
    f.rect([7.81, -8.89], [7.81, 3.9], 0.62, 1.1, 6.95, 8.45, mullions=1)  # side floor 3
    f.rect([7.81, -8.89], [7.81, 3.9], 0.88, 1.1, 6.95, 8.45, mullions=1)  # side floor 3
    f.rect([7.81, 3.9], [-8.29, 3.9], 0.12, 1.1, 0.95, 2.45, mullions=1)  # back floor 1
    f.rect([7.81, 3.9], [-8.29, 3.9], 0.38, 1.1, 0.95, 2.45, mullions=1)  # back floor 1
    f.rect([7.81, 3.9], [-8.29, 3.9], 0.62, 1.1, 0.95, 2.45, mullions=1)  # back floor 1
    f.rect([7.81, 3.9], [-8.29, 3.9], 0.88, 1.1, 0.95, 2.45, mullions=1)  # back floor 1
    f.rect([7.81, 3.9], [-8.29, 3.9], 0.12, 1.1, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([7.81, 3.9], [-8.29, 3.9], 0.38, 1.1, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([7.81, 3.9], [-8.29, 3.9], 0.62, 1.1, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([7.81, 3.9], [-8.29, 3.9], 0.88, 1.1, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([7.81, 3.9], [-8.29, 3.9], 0.12, 1.1, 6.95, 8.45, mullions=1)  # back floor 3
    f.rect([7.81, 3.9], [-8.29, 3.9], 0.38, 1.1, 6.95, 8.45, mullions=1)  # back floor 3
    f.rect([7.81, 3.9], [-8.29, 3.9], 0.62, 1.1, 6.95, 8.45, mullions=1)  # back floor 3
    f.rect([7.81, 3.9], [-8.29, 3.9], 0.88, 1.1, 6.95, 8.45, mullions=1)  # back floor 3
    f.rect([-8.29, 3.9], [-8.29, -8.89], 0.12, 1.1, 0.95, 2.45, mullions=1)  # other floor 1
    f.rect([-8.29, 3.9], [-8.29, -8.89], 0.38, 1.1, 0.95, 2.45, mullions=1)  # other floor 1
    f.rect([-8.29, 3.9], [-8.29, -8.89], 0.62, 1.1, 0.95, 2.45, mullions=1)  # other floor 1
    f.rect([-8.29, 3.9], [-8.29, -8.89], 0.88, 1.1, 0.95, 2.45, mullions=1)  # other floor 1
    f.rect([-8.29, 3.9], [-8.29, -8.89], 0.12, 1.1, 3.95, 5.45, mullions=1)  # other floor 2
    f.rect([-8.29, 3.9], [-8.29, -8.89], 0.38, 1.1, 3.95, 5.45, mullions=1)  # other floor 2
    f.rect([-8.29, 3.9], [-8.29, -8.89], 0.62, 1.1, 3.95, 5.45, mullions=1)  # other floor 2
    f.rect([-8.29, 3.9], [-8.29, -8.89], 0.88, 1.1, 3.95, 5.45, mullions=1)  # other floor 2
    f.rect([-8.29, 3.9], [-8.29, -8.89], 0.12, 1.1, 6.95, 8.45, mullions=1)  # other floor 3
    f.rect([-8.29, 3.9], [-8.29, -8.89], 0.38, 1.1, 6.95, 8.45, mullions=1)  # other floor 3
    f.rect([-8.29, 3.9], [-8.29, -8.89], 0.62, 1.1, 6.95, 8.45, mullions=1)  # other floor 3
    f.rect([-8.29, 3.9], [-8.29, -8.89], 0.88, 1.1, 6.95, 8.45, mullions=1)  # other floor 3
    f.door([-8.29, -8.89], [7.81, -8.89], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-8.29, -8.89], [7.81, -8.89], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-8.29, 7.81, -8.89, 3.9, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2.5 stories; Overture h6.3 eave 9 ridge 13.'}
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
