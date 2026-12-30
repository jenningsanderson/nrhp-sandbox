#!/usr/bin/env python3
"""Redelsheimer--Ostrander House (89002298), Seattle — individual manual sculpt.
Evidence read/seen: S7: Georgian Revival brick glazed terra-cotta, flat-arch keystone windows, hip entry porch Tuscan column clusters dentil; Photo p1 viewed long brick house.
Footprint: Overture 2026-12-16.0 GERS a2d14eeb-36c1-40ae-8159-d16ac9dab2a2, plan 38.4x26.8 m, fill 0.47, azimuth 166.3 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 10 m, total 13 m. 2-3 stories; Overture h25 spurious eave 10 ridge 13.
Gaps: Estate wings simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'a2d14eeb-36c1-40ae-8159-d16ac9dab2a2','version':1,
  'outline':[[-122.2810319,47.6204652],[-122.280842,47.620464],[-122.2808414,47.6205078],[-122.2808948,47.6205081],[-122.2808939,47.6205802],[-122.2808762,47.6205801],[-122.2808756,47.6206273],[-122.2808932,47.6206275],[-122.2808922,47.6206989],[-122.2808403,47.6206986],[-122.2808397,47.6207418],[-122.2809006,47.6207422],[-122.2809005,47.6207458],[-122.281016,47.6207465],[-122.2810157,47.6207638],[-122.2811856,47.6207648],[-122.2811867,47.6206853],[-122.2810769,47.6206846],[-122.2810766,47.6207055],[-122.2810391,47.6207052],[-122.2810398,47.6206514],[-122.2810475,47.6206514],[-122.2810488,47.6205563],[-122.2810396,47.6205562],[-122.2810403,47.6205005],[-122.2810314,47.6205004],[-122.2810319,47.6204652]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '89002298', 'a2d14eeb-36c1-40ae-8159-d16ac9dab2a2', 'Redelsheimer--Ostrander House'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 10, 13

def build():
    f = Frame(GERS, 166.3)  # u along principal facade azimuth, v depth
    f.walls_rect(-11.84, 14.49, -9.81, 8.55, 10)  # main mass 26.3x18.4 m
    f.hip_roof(-11.84, 14.49, -9.81, 8.55, 10, 13, 5.87, over=0.35)
    f.hip_roof(-2.18, 4.82, -12.41, -9.81, 5, 6.1, 0.78, over=0.25)  # porch roof
    f.column(-1.88, -12.11, 0, 4.6, r=0.14)  # porch column
    f.column(0.26, -12.11, 0, 4.6, r=0.14)  # porch column
    f.column(2.39, -12.11, 0, 4.6, r=0.14)  # porch column
    f.column(4.52, -12.11, 0, 4.6, r=0.14)  # porch column
    f.walls_rect(-8.15, -6.75, -7.31, -5.71, 11.5, h0=9.6)  # dormer
    f.gable_roof(-8.15, -6.75, -7.31, -5.71, 11.5, 12.3, axis="y", over=0.15)
    f.rect([-8.15, -7.31], [-6.75, -7.31], 0.5, 0.8, 10.1, 11.3)
    f.walls_rect(0.62, 2.02, -7.31, -5.71, 11.5, h0=9.6)  # dormer
    f.gable_roof(0.62, 2.02, -7.31, -5.71, 11.5, 12.3, axis="y", over=0.15)
    f.rect([0.62, -7.31], [2.02, -7.31], 0.5, 0.8, 10.1, 11.3)
    f.walls_rect(9.4, 10.8, -7.31, -5.71, 11.5, h0=9.6)  # dormer
    f.gable_roof(9.4, 10.8, -7.31, -5.71, 11.5, 12.3, axis="y", over=0.15)
    f.rect([9.4, -7.31], [10.8, -7.31], 0.5, 0.8, 10.1, 11.3)
    f.chimney(-6.57, 1.2, 8.5, 14, w=0.85)
    f.chimney(9.22, 1.2, 8.5, 14, w=0.85)
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.06, 1.1, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.17, 1.1, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.28, 1.1, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.39, 1.1, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.61, 1.1, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.72, 1.1, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.83, 1.1, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.94, 1.1, 0.95, 2.78, mullions=1)  # front floor 1
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.06, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.17, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.28, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.39, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.5, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.61, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.72, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.83, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.94, 1.1, 4.28, 6.12, mullions=1)  # front floor 2
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.06, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.17, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.28, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.39, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.5, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.61, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.72, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.83, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([-11.84, -9.81], [14.49, -9.81], 0.94, 1.1, 7.62, 9.45, mullions=1)  # front floor 3
    f.rect([14.49, -9.81], [14.49, 8.55], 0.1, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([14.49, -9.81], [14.49, 8.55], 0.3, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([14.49, -9.81], [14.49, 8.55], 0.5, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([14.49, -9.81], [14.49, 8.55], 0.7, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([14.49, -9.81], [14.49, 8.55], 0.9, 1.1, 0.95, 2.78, mullions=1)  # side floor 1
    f.rect([14.49, -9.81], [14.49, 8.55], 0.1, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([14.49, -9.81], [14.49, 8.55], 0.3, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([14.49, -9.81], [14.49, 8.55], 0.5, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([14.49, -9.81], [14.49, 8.55], 0.7, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([14.49, -9.81], [14.49, 8.55], 0.9, 1.1, 4.28, 6.12, mullions=1)  # side floor 2
    f.rect([14.49, -9.81], [14.49, 8.55], 0.1, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([14.49, -9.81], [14.49, 8.55], 0.3, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([14.49, -9.81], [14.49, 8.55], 0.5, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([14.49, -9.81], [14.49, 8.55], 0.7, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([14.49, -9.81], [14.49, 8.55], 0.9, 1.1, 7.62, 9.45, mullions=1)  # side floor 3
    f.rect([14.49, 8.55], [-11.84, 8.55], 0.06, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([14.49, 8.55], [-11.84, 8.55], 0.19, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([14.49, 8.55], [-11.84, 8.55], 0.31, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([14.49, 8.55], [-11.84, 8.55], 0.44, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([14.49, 8.55], [-11.84, 8.55], 0.56, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([14.49, 8.55], [-11.84, 8.55], 0.69, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([14.49, 8.55], [-11.84, 8.55], 0.81, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([14.49, 8.55], [-11.84, 8.55], 0.94, 1.1, 0.95, 2.78, mullions=1)  # back floor 1
    f.rect([14.49, 8.55], [-11.84, 8.55], 0.06, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([14.49, 8.55], [-11.84, 8.55], 0.19, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([14.49, 8.55], [-11.84, 8.55], 0.31, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([14.49, 8.55], [-11.84, 8.55], 0.44, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([14.49, 8.55], [-11.84, 8.55], 0.56, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([14.49, 8.55], [-11.84, 8.55], 0.69, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([14.49, 8.55], [-11.84, 8.55], 0.81, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([14.49, 8.55], [-11.84, 8.55], 0.94, 1.1, 4.28, 6.12, mullions=1)  # back floor 2
    f.rect([14.49, 8.55], [-11.84, 8.55], 0.06, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([14.49, 8.55], [-11.84, 8.55], 0.19, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([14.49, 8.55], [-11.84, 8.55], 0.31, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([14.49, 8.55], [-11.84, 8.55], 0.44, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([14.49, 8.55], [-11.84, 8.55], 0.56, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([14.49, 8.55], [-11.84, 8.55], 0.69, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([14.49, 8.55], [-11.84, 8.55], 0.81, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([14.49, 8.55], [-11.84, 8.55], 0.94, 1.1, 7.62, 9.45, mullions=1)  # back floor 3
    f.rect([-11.84, 8.55], [-11.84, -9.81], 0.1, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-11.84, 8.55], [-11.84, -9.81], 0.3, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-11.84, 8.55], [-11.84, -9.81], 0.5, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-11.84, 8.55], [-11.84, -9.81], 0.7, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-11.84, 8.55], [-11.84, -9.81], 0.9, 1.1, 0.95, 2.78, mullions=1)  # other floor 1
    f.rect([-11.84, 8.55], [-11.84, -9.81], 0.1, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-11.84, 8.55], [-11.84, -9.81], 0.3, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-11.84, 8.55], [-11.84, -9.81], 0.5, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-11.84, 8.55], [-11.84, -9.81], 0.7, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-11.84, 8.55], [-11.84, -9.81], 0.9, 1.1, 4.28, 6.12, mullions=1)  # other floor 2
    f.rect([-11.84, 8.55], [-11.84, -9.81], 0.1, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-11.84, 8.55], [-11.84, -9.81], 0.3, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-11.84, 8.55], [-11.84, -9.81], 0.5, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-11.84, 8.55], [-11.84, -9.81], 0.7, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.rect([-11.84, 8.55], [-11.84, -9.81], 0.9, 1.1, 7.62, 9.45, mullions=1)  # other floor 3
    f.door([-11.84, -9.81], [14.49, -9.81], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-11.84, -9.81], [14.49, -9.81], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-11.84, 14.49, -9.81, 8.55, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2-3 stories; Overture h25 spurious eave 10 ridge 13.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Estate wings simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
