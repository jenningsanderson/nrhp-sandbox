#!/usr/bin/env python3
"""Summit School (79002540), Seattle — individual manual sculpt.
Evidence read/seen: S7: 2-story school unfinished attic, concrete/dark red brick basement, hip roof exposed rafters asphalt; Photo p1 viewed stucco/brick school round turret arched entry.
Footprint: Overture 2026-12-16.0 GERS f7d8c791-fbd1-45ab-9b8c-d40195387920, plan 58.8x34.8 m, fill 0.72, azimuth 1.5 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 12 m, total 16 m. 2+attic+basement; Overture h22.1/floors3 eave 12 ridge 16.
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
 {'gersId':'f7d8c791-fbd1-45ab-9b8c-d40195387920','version':2,
  'outline':[[-122.3257195,47.6135478],[-122.3256967,47.6135479],[-122.3256969,47.6136475],[-122.3261395,47.6136454],[-122.3261385,47.6135451],[-122.3260808,47.613545],[-122.3260805,47.6132366],[-122.3261386,47.6132365],[-122.3261353,47.6131372],[-122.325995,47.6131385],[-122.3259956,47.6131207],[-122.3258376,47.6131207],[-122.3258376,47.6131405],[-122.3256952,47.6131412],[-122.3256953,47.6131659],[-122.325696,47.6132156],[-122.3256961,47.613241],[-122.3258614,47.6132393],[-122.3258648,47.6133296],[-122.3258295,47.6133298],[-122.3258094,47.6133427],[-122.3258097,47.6133661],[-122.3258319,47.6133814],[-122.3258477,47.6133814],[-122.3258481,47.613407],[-122.3258299,47.6134072],[-122.3258099,47.6134209],[-122.3258091,47.6134431],[-122.3258241,47.6134524],[-122.3257205,47.6134524],[-122.3257195,47.6135478]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '79002540', 'f7d8c791-fbd1-45ab-9b8c-d40195387920', 'Summit School'
WALL, ROOF, ACCENT = (0.88, 0.82, 0.7, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 12, 16

def build():
    f = Frame(GERS, 1.5)  # u along principal facade azimuth, v depth
    f.walls_rect(-20.5, 29.39, -10.74, 18.78, 12)  # main mass 49.9x29.5 m
    f.hip_roof(-20.5, 29.39, -10.74, 18.78, 12, 16, 9.45, over=0.35)
    f.cylinder(25.4, -4.84, 0, 13, 2, seg=16)  # round tower
    f.cylinder(25.4, -4.84, 13, 17, 2.25, mat="roof", seg=16, r_top=0.12)  # conical cap
    f.hip_roof(-0.55, 9.45, -14.14, -10.74, 6, 7.1, 1.02, over=0.25)  # porch roof
    f.column(-0.25, -13.84, 0, 5.6, r=0.14)  # porch column
    f.column(2.88, -13.84, 0, 5.6, r=0.14)  # porch column
    f.column(6.01, -13.84, 0, 5.6, r=0.14)  # porch column
    f.column(9.15, -13.84, 0, 5.6, r=0.14)  # porch column
    f.walls_rect(-14.96, -13.56, -6.23, -4.63, 13.5, h0=11.6)  # dormer
    f.gable_roof(-14.96, -13.56, -6.23, -4.63, 13.5, 14.3, axis="y", over=0.15)
    f.rect([-14.96, -6.23], [-13.56, -6.23], 0.5, 0.8, 12.1, 13.3)
    f.walls_rect(-2.49, -1.09, -6.23, -4.63, 13.5, h0=11.6)  # dormer
    f.gable_roof(-2.49, -1.09, -6.23, -4.63, 13.5, 14.3, axis="y", over=0.15)
    f.rect([-2.49, -6.23], [-1.09, -6.23], 0.5, 0.8, 12.1, 13.3)
    f.walls_rect(9.98, 11.38, -6.23, -4.63, 13.5, h0=11.6)  # dormer
    f.gable_roof(9.98, 11.38, -6.23, -4.63, 13.5, 14.3, axis="y", over=0.15)
    f.rect([9.98, -6.23], [11.38, -6.23], 0.5, 0.8, 12.1, 13.3)
    f.walls_rect(22.46, 23.86, -6.23, -4.63, 13.5, h0=11.6)  # dormer
    f.gable_roof(22.46, 23.86, -6.23, -4.63, 13.5, 14.3, axis="y", over=0.15)
    f.rect([22.46, -6.23], [23.86, -6.23], 0.5, 0.8, 12.1, 13.3)
    f.chimney(-10.52, 8.45, 10.5, 17, w=0.85)
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.05, 1.5, 0.95, 3.45)  # front floor 1
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.14, 1.5, 0.95, 3.45)  # front floor 1
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.23, 1.5, 0.95, 3.45)  # front floor 1
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.32, 1.5, 0.95, 3.45)  # front floor 1
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.41, 1.5, 0.95, 3.45)  # front floor 1
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.59, 1.5, 0.95, 3.45)  # front floor 1
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.68, 1.5, 0.95, 3.45)  # front floor 1
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.77, 1.5, 0.95, 3.45)  # front floor 1
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.86, 1.5, 0.95, 3.45)  # front floor 1
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.95, 1.5, 0.95, 3.45)  # front floor 1
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.05, 1.5, 4.95, 7.45)  # front floor 2
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.14, 1.5, 4.95, 7.45)  # front floor 2
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.23, 1.5, 4.95, 7.45)  # front floor 2
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.32, 1.5, 4.95, 7.45)  # front floor 2
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.41, 1.5, 4.95, 7.45)  # front floor 2
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.5, 1.5, 4.95, 7.45)  # front floor 2
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.59, 1.5, 4.95, 7.45)  # front floor 2
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.68, 1.5, 4.95, 7.45)  # front floor 2
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.77, 1.5, 4.95, 7.45)  # front floor 2
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.86, 1.5, 4.95, 7.45)  # front floor 2
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.95, 1.5, 4.95, 7.45)  # front floor 2
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.05, 1.5, 8.95, 11.45)  # front floor 3
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.14, 1.5, 8.95, 11.45)  # front floor 3
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.23, 1.5, 8.95, 11.45)  # front floor 3
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.32, 1.5, 8.95, 11.45)  # front floor 3
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.41, 1.5, 8.95, 11.45)  # front floor 3
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.5, 1.5, 8.95, 11.45)  # front floor 3
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.59, 1.5, 8.95, 11.45)  # front floor 3
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.68, 1.5, 8.95, 11.45)  # front floor 3
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.77, 1.5, 8.95, 11.45)  # front floor 3
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.86, 1.5, 8.95, 11.45)  # front floor 3
    f.arch([-20.5, -10.74], [29.39, -10.74], 0.95, 1.5, 8.95, 11.45)  # front floor 3
    f.arch([29.39, -10.74], [29.39, 18.78], 0.08, 1.5, 0.95, 3.45)  # side floor 1
    f.arch([29.39, -10.74], [29.39, 18.78], 0.25, 1.5, 0.95, 3.45)  # side floor 1
    f.arch([29.39, -10.74], [29.39, 18.78], 0.42, 1.5, 0.95, 3.45)  # side floor 1
    f.arch([29.39, -10.74], [29.39, 18.78], 0.58, 1.5, 0.95, 3.45)  # side floor 1
    f.arch([29.39, -10.74], [29.39, 18.78], 0.75, 1.5, 0.95, 3.45)  # side floor 1
    f.arch([29.39, -10.74], [29.39, 18.78], 0.92, 1.5, 0.95, 3.45)  # side floor 1
    f.arch([29.39, -10.74], [29.39, 18.78], 0.08, 1.5, 4.95, 7.45)  # side floor 2
    f.arch([29.39, -10.74], [29.39, 18.78], 0.25, 1.5, 4.95, 7.45)  # side floor 2
    f.arch([29.39, -10.74], [29.39, 18.78], 0.42, 1.5, 4.95, 7.45)  # side floor 2
    f.arch([29.39, -10.74], [29.39, 18.78], 0.58, 1.5, 4.95, 7.45)  # side floor 2
    f.arch([29.39, -10.74], [29.39, 18.78], 0.75, 1.5, 4.95, 7.45)  # side floor 2
    f.arch([29.39, -10.74], [29.39, 18.78], 0.92, 1.5, 4.95, 7.45)  # side floor 2
    f.arch([29.39, -10.74], [29.39, 18.78], 0.08, 1.5, 8.95, 11.45)  # side floor 3
    f.arch([29.39, -10.74], [29.39, 18.78], 0.25, 1.5, 8.95, 11.45)  # side floor 3
    f.arch([29.39, -10.74], [29.39, 18.78], 0.42, 1.5, 8.95, 11.45)  # side floor 3
    f.arch([29.39, -10.74], [29.39, 18.78], 0.58, 1.5, 8.95, 11.45)  # side floor 3
    f.arch([29.39, -10.74], [29.39, 18.78], 0.75, 1.5, 8.95, 11.45)  # side floor 3
    f.arch([29.39, -10.74], [29.39, 18.78], 0.92, 1.5, 8.95, 11.45)  # side floor 3
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.05, 1.5, 0.95, 3.45)  # back floor 1
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.15, 1.5, 0.95, 3.45)  # back floor 1
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.25, 1.5, 0.95, 3.45)  # back floor 1
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.35, 1.5, 0.95, 3.45)  # back floor 1
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.45, 1.5, 0.95, 3.45)  # back floor 1
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.55, 1.5, 0.95, 3.45)  # back floor 1
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.65, 1.5, 0.95, 3.45)  # back floor 1
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.75, 1.5, 0.95, 3.45)  # back floor 1
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.85, 1.5, 0.95, 3.45)  # back floor 1
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.95, 1.5, 0.95, 3.45)  # back floor 1
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.05, 1.5, 4.95, 7.45)  # back floor 2
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.15, 1.5, 4.95, 7.45)  # back floor 2
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.25, 1.5, 4.95, 7.45)  # back floor 2
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.35, 1.5, 4.95, 7.45)  # back floor 2
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.45, 1.5, 4.95, 7.45)  # back floor 2
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.55, 1.5, 4.95, 7.45)  # back floor 2
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.65, 1.5, 4.95, 7.45)  # back floor 2
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.75, 1.5, 4.95, 7.45)  # back floor 2
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.85, 1.5, 4.95, 7.45)  # back floor 2
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.95, 1.5, 4.95, 7.45)  # back floor 2
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.05, 1.5, 8.95, 11.45)  # back floor 3
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.15, 1.5, 8.95, 11.45)  # back floor 3
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.25, 1.5, 8.95, 11.45)  # back floor 3
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.35, 1.5, 8.95, 11.45)  # back floor 3
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.45, 1.5, 8.95, 11.45)  # back floor 3
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.55, 1.5, 8.95, 11.45)  # back floor 3
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.65, 1.5, 8.95, 11.45)  # back floor 3
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.75, 1.5, 8.95, 11.45)  # back floor 3
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.85, 1.5, 8.95, 11.45)  # back floor 3
    f.arch([29.39, 18.78], [-20.5, 18.78], 0.95, 1.5, 8.95, 11.45)  # back floor 3
    f.arch([-20.5, 18.78], [-20.5, -10.74], 0.08, 1.5, 0.95, 3.45)  # other floor 1
    f.arch([-20.5, 18.78], [-20.5, -10.74], 0.25, 1.5, 0.95, 3.45)  # other floor 1
    f.arch([-20.5, 18.78], [-20.5, -10.74], 0.42, 1.5, 0.95, 3.45)  # other floor 1
    f.arch([-20.5, 18.78], [-20.5, -10.74], 0.58, 1.5, 0.95, 3.45)  # other floor 1
    f.arch([-20.5, 18.78], [-20.5, -10.74], 0.75, 1.5, 0.95, 3.45)  # other floor 1
    f.arch([-20.5, 18.78], [-20.5, -10.74], 0.92, 1.5, 0.95, 3.45)  # other floor 1
    f.arch([-20.5, 18.78], [-20.5, -10.74], 0.08, 1.5, 4.95, 7.45)  # other floor 2
    f.arch([-20.5, 18.78], [-20.5, -10.74], 0.25, 1.5, 4.95, 7.45)  # other floor 2
    f.arch([-20.5, 18.78], [-20.5, -10.74], 0.42, 1.5, 4.95, 7.45)  # other floor 2
    f.arch([-20.5, 18.78], [-20.5, -10.74], 0.58, 1.5, 4.95, 7.45)  # other floor 2
    f.arch([-20.5, 18.78], [-20.5, -10.74], 0.75, 1.5, 4.95, 7.45)  # other floor 2
    f.arch([-20.5, 18.78], [-20.5, -10.74], 0.92, 1.5, 4.95, 7.45)  # other floor 2
    f.arch([-20.5, 18.78], [-20.5, -10.74], 0.08, 1.5, 8.95, 11.45)  # other floor 3
    f.arch([-20.5, 18.78], [-20.5, -10.74], 0.25, 1.5, 8.95, 11.45)  # other floor 3
    f.arch([-20.5, 18.78], [-20.5, -10.74], 0.42, 1.5, 8.95, 11.45)  # other floor 3
    f.arch([-20.5, 18.78], [-20.5, -10.74], 0.58, 1.5, 8.95, 11.45)  # other floor 3
    f.arch([-20.5, 18.78], [-20.5, -10.74], 0.75, 1.5, 8.95, 11.45)  # other floor 3
    f.arch([-20.5, 18.78], [-20.5, -10.74], 0.92, 1.5, 8.95, 11.45)  # other floor 3
    f.door([-20.5, -10.74], [29.39, -10.74], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-20.5, -10.74], [29.39, -10.74], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-20.5, 29.39, -10.74, 18.78, 0.55, mat="trim", h0=0.0)  # base/foundation band
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('stucco')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '2+attic+basement; Overture h22.1/floors3 eave 12 ridge 16.'}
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
