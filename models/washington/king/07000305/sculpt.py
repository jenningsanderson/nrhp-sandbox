#!/usr/bin/env python3
"""Sigma Kappa Mu Chapter House (07000305), Seattle — individual manual sculpt.
Evidence read/seen: S7: Tudor Revival brick chapter house concrete foundation; Photo p1 viewed steep gables round turret conical roof arched entry.
Footprint: Overture 2026-12-16.0 GERS a8369aa2-2bdc-4d1f-82bf-fc8c3c6e58c7, plan 47.1x42.4 m, fill 0.47, azimuth 58.2 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 10 m, total 14 m. 3 stories; Overture h6.9/floors2 eave 10 ridge 14.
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
 {'gersId':'a8369aa2-2bdc-4d1f-82bf-fc8c3c6e58c7','version':3,
  'outline':[[-122.3041009,47.6616838],[-122.3041013,47.6616971],[-122.3041986,47.6616996],[-122.3041983,47.6616882],[-122.3043365,47.6616864],[-122.3043388,47.6617179],[-122.304484,47.661718],[-122.3044808,47.6616056],[-122.3045034,47.6616053],[-122.3045091,47.6615575],[-122.3045244,47.6615516],[-122.3045354,47.6615391],[-122.3045377,47.6615219],[-122.3045231,47.6615059],[-122.304509,47.6615032],[-122.3045463,47.6614275],[-122.304403,47.6613969],[-122.3043568,47.6615061],[-122.3043089,47.6615086],[-122.3043044,47.6615001],[-122.3041986,47.6614977],[-122.3041944,47.6614482],[-122.3040436,47.661452],[-122.3040402,47.6616826],[-122.3041009,47.6616838]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '07000305', 'a8369aa2-2bdc-4d1f-82bf-fc8c3c6e58c7', 'Sigma Kappa Mu Chapter House'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 10, 14

def build():
    f = Frame(GERS, 58.2)  # u along principal facade azimuth, v depth
    f.walls_rect(-13.78, 18.52, -16.41, 12.65, 10)  # main mass 32.3x29.1 m
    f.gable_roof(-13.78, 18.52, -16.41, 12.65, 10, 14, axis="x", over=0.35)
    f.cylinder(11.41, -11.18, 0, 11, 1.6, seg=16)  # round tower
    f.cylinder(11.41, -11.18, 11, 15, 1.85, mat="roof", seg=16, r_top=0.12)  # conical cap
    f.walls_rect(-12.32, -2.32, -16.41, 12.65, 10)  # cross-gable wing
    f.gable_roof(-12.32, -2.32, -16.41, 12.65, 10, 14.5, axis="y", over=0.3)
    f.chimney(-0.86, 3.94, 8.5, 15, w=0.85)
    f.gable_roof(-5.47, 0.53, -18.81, -16.41, 4.5, 5.9, axis="y", over=0.25)  # porch roof
    f.column(-5.17, -18.51, 0, 4.1, r=0.14)  # porch column
    f.column(0.23, -18.51, 0, 4.1, r=0.14)  # porch column
    f.rect([-13.78, -16.41], [18.52, -16.41], 0.06, 1.1, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-13.78, -16.41], [18.52, -16.41], 0.19, 1.1, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-13.78, -16.41], [18.52, -16.41], 0.31, 1.1, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-13.78, -16.41], [18.52, -16.41], 0.69, 1.1, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-13.78, -16.41], [18.52, -16.41], 0.81, 1.1, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-13.78, -16.41], [18.52, -16.41], 0.94, 1.1, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-13.78, -16.41], [18.52, -16.41], 0.06, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-13.78, -16.41], [18.52, -16.41], 0.19, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-13.78, -16.41], [18.52, -16.41], 0.31, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-13.78, -16.41], [18.52, -16.41], 0.44, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-13.78, -16.41], [18.52, -16.41], 0.56, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-13.78, -16.41], [18.52, -16.41], 0.69, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-13.78, -16.41], [18.52, -16.41], 0.81, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-13.78, -16.41], [18.52, -16.41], 0.94, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-13.78, -16.41], [18.52, -16.41], 0.06, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-13.78, -16.41], [18.52, -16.41], 0.19, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-13.78, -16.41], [18.52, -16.41], 0.31, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-13.78, -16.41], [18.52, -16.41], 0.44, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-13.78, -16.41], [18.52, -16.41], 0.56, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-13.78, -16.41], [18.52, -16.41], 0.69, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-13.78, -16.41], [18.52, -16.41], 0.81, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-13.78, -16.41], [18.52, -16.41], 0.94, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([18.52, -16.41], [18.52, 12.65], 0.08, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([18.52, -16.41], [18.52, 12.65], 0.25, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([18.52, -16.41], [18.52, 12.65], 0.42, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([18.52, -16.41], [18.52, 12.65], 0.58, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([18.52, -16.41], [18.52, 12.65], 0.75, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([18.52, -16.41], [18.52, 12.65], 0.92, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([18.52, -16.41], [18.52, 12.65], 0.08, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([18.52, -16.41], [18.52, 12.65], 0.25, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([18.52, -16.41], [18.52, 12.65], 0.42, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([18.52, -16.41], [18.52, 12.65], 0.58, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([18.52, -16.41], [18.52, 12.65], 0.75, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([18.52, -16.41], [18.52, 12.65], 0.92, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([18.52, -16.41], [18.52, 12.65], 0.08, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([18.52, -16.41], [18.52, 12.65], 0.25, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([18.52, -16.41], [18.52, 12.65], 0.42, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([18.52, -16.41], [18.52, 12.65], 0.58, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([18.52, -16.41], [18.52, 12.65], 0.75, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([18.52, -16.41], [18.52, 12.65], 0.92, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([18.52, 12.65], [-13.78, 12.65], 0.07, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([18.52, 12.65], [-13.78, 12.65], 0.21, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([18.52, 12.65], [-13.78, 12.65], 0.36, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([18.52, 12.65], [-13.78, 12.65], 0.5, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([18.52, 12.65], [-13.78, 12.65], 0.64, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([18.52, 12.65], [-13.78, 12.65], 0.79, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([18.52, 12.65], [-13.78, 12.65], 0.93, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([18.52, 12.65], [-13.78, 12.65], 0.07, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([18.52, 12.65], [-13.78, 12.65], 0.21, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([18.52, 12.65], [-13.78, 12.65], 0.36, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([18.52, 12.65], [-13.78, 12.65], 0.5, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([18.52, 12.65], [-13.78, 12.65], 0.64, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([18.52, 12.65], [-13.78, 12.65], 0.79, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([18.52, 12.65], [-13.78, 12.65], 0.93, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([18.52, 12.65], [-13.78, 12.65], 0.07, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([18.52, 12.65], [-13.78, 12.65], 0.21, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([18.52, 12.65], [-13.78, 12.65], 0.36, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([18.52, 12.65], [-13.78, 12.65], 0.5, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([18.52, 12.65], [-13.78, 12.65], 0.64, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([18.52, 12.65], [-13.78, 12.65], 0.79, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([18.52, 12.65], [-13.78, 12.65], 0.93, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([-13.78, 12.65], [-13.78, -16.41], 0.08, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-13.78, 12.65], [-13.78, -16.41], 0.25, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-13.78, 12.65], [-13.78, -16.41], 0.42, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-13.78, 12.65], [-13.78, -16.41], 0.58, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-13.78, 12.65], [-13.78, -16.41], 0.75, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-13.78, 12.65], [-13.78, -16.41], 0.92, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-13.78, 12.65], [-13.78, -16.41], 0.08, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-13.78, 12.65], [-13.78, -16.41], 0.25, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-13.78, 12.65], [-13.78, -16.41], 0.42, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-13.78, 12.65], [-13.78, -16.41], 0.58, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-13.78, 12.65], [-13.78, -16.41], 0.75, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-13.78, 12.65], [-13.78, -16.41], 0.92, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-13.78, 12.65], [-13.78, -16.41], 0.08, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-13.78, 12.65], [-13.78, -16.41], 0.25, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-13.78, 12.65], [-13.78, -16.41], 0.42, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-13.78, 12.65], [-13.78, -16.41], 0.58, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-13.78, 12.65], [-13.78, -16.41], 0.75, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-13.78, 12.65], [-13.78, -16.41], 0.92, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.door([-13.78, -16.41], [18.52, -16.41], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-13.78, -16.41], [18.52, -16.41], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-13.78, 18.52, -16.41, 12.65, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '3 stories; Overture h6.9/floors2 eave 10 ridge 14.'}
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
