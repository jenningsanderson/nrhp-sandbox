#!/usr/bin/env python3
"""Trinity Parish Church (91001440), Seattle — individual manual sculpt.
Evidence read/seen: S7: Gothic Revival sandstone masonry church wood shingle roof enlarged 1902; Photo p1 viewed stone church steep spire tower arched entry.
Footprint: Overture 2026-12-16.0 GERS ceef27d9-5ac3-4233-b99e-018bbfb489a6, plan 63.6x57.7 m, fill 0.42, azimuth 112.0 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 11 m, total 16 m. Nave eave 11 ridge 16 spire 30; Overture h24.7.
Gaps: Parish wings simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'ceef27d9-5ac3-4233-b99e-018bbfb489a6','version':3,
  'outline':[[-122.3262187,47.6052936],[-122.3264285,47.605206],[-122.3265275,47.6053138],[-122.3263271,47.6053974],[-122.3264459,47.6055268],[-122.3268635,47.6053525],[-122.3267056,47.6051805],[-122.326603,47.6052234],[-122.3265773,47.6051955],[-122.3266453,47.6051671],[-122.3266369,47.6051569],[-122.3265944,47.6051094],[-122.3266391,47.6050908],[-122.3266306,47.6050815],[-122.3266349,47.6050797],[-122.3265706,47.6050096],[-122.3265231,47.6050295],[-122.3264666,47.6049694],[-122.3263917,47.6049997],[-122.3263789,47.6049858],[-122.3262743,47.6050294],[-122.3262854,47.605043],[-122.3263222,47.6050846],[-122.3261783,47.6051446],[-122.3261478,47.6051126],[-122.3261421,47.6051076],[-122.3260798,47.6051336],[-122.3260841,47.6051383],[-122.3260784,47.6051407],[-122.3262187,47.6052936]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '91001440', 'ceef27d9-5ac3-4233-b99e-018bbfb489a6', 'Trinity Parish Church'
WALL, ROOF, ACCENT = (0.66, 0.58, 0.5, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 11, 16

def build():
    f = Frame(GERS, 112.0)  # u along principal facade azimuth, v depth
    f.walls_rect(-19, 19, -10, 10, 11)  # main mass 38.0x20.0 m
    f.gable_roof(-19, 19, -10, 10, 11, 16, axis="x", over=0.35)
    f.walls_rect(-18.7, -11.7, -8.5, -1.5, 17)  # tower
    f.hip_roof(-18.7, -11.7, -8.5, -1.5, 17, 30, 3.4, over=0.3)
    f.walls_rect(2.1, 13.1, -10, 10, 11)  # cross-gable wing
    f.gable_roof(2.1, 13.1, -10, 10, 11, 16.5, axis="y", over=0.3)
    f.arch([-19, -10], [19, -10], 0.08, 1.5, 0.95, 4.95)  # front floor 1
    f.arch([-19, -10], [19, -10], 0.25, 1.5, 0.95, 4.95)  # front floor 1
    f.arch([-19, -10], [19, -10], 0.75, 1.5, 0.95, 4.95)  # front floor 1
    f.arch([-19, -10], [19, -10], 0.92, 1.5, 0.95, 4.95)  # front floor 1
    f.arch([-19, -10], [19, -10], 0.08, 1.5, 6.45, 10.45)  # front floor 2
    f.arch([-19, -10], [19, -10], 0.25, 1.5, 6.45, 10.45)  # front floor 2
    f.arch([-19, -10], [19, -10], 0.42, 1.5, 6.45, 10.45)  # front floor 2
    f.arch([-19, -10], [19, -10], 0.58, 1.5, 6.45, 10.45)  # front floor 2
    f.arch([-19, -10], [19, -10], 0.75, 1.5, 6.45, 10.45)  # front floor 2
    f.arch([-19, -10], [19, -10], 0.92, 1.5, 6.45, 10.45)  # front floor 2
    f.arch([19, -10], [19, 10], 0.07, 1.5, 0.95, 4.95)  # side floor 1
    f.arch([19, -10], [19, 10], 0.21, 1.5, 0.95, 4.95)  # side floor 1
    f.arch([19, -10], [19, 10], 0.36, 1.5, 0.95, 4.95)  # side floor 1
    f.arch([19, -10], [19, 10], 0.5, 1.5, 0.95, 4.95)  # side floor 1
    f.arch([19, -10], [19, 10], 0.64, 1.5, 0.95, 4.95)  # side floor 1
    f.arch([19, -10], [19, 10], 0.79, 1.5, 0.95, 4.95)  # side floor 1
    f.arch([19, -10], [19, 10], 0.93, 1.5, 0.95, 4.95)  # side floor 1
    f.arch([19, -10], [19, 10], 0.07, 1.5, 6.45, 10.45)  # side floor 2
    f.arch([19, -10], [19, 10], 0.21, 1.5, 6.45, 10.45)  # side floor 2
    f.arch([19, -10], [19, 10], 0.36, 1.5, 6.45, 10.45)  # side floor 2
    f.arch([19, -10], [19, 10], 0.5, 1.5, 6.45, 10.45)  # side floor 2
    f.arch([19, -10], [19, 10], 0.64, 1.5, 6.45, 10.45)  # side floor 2
    f.arch([19, -10], [19, 10], 0.79, 1.5, 6.45, 10.45)  # side floor 2
    f.arch([19, -10], [19, 10], 0.93, 1.5, 6.45, 10.45)  # side floor 2
    f.arch([19, 10], [-19, 10], 0.1, 1.5, 0.95, 4.95)  # back floor 1
    f.arch([19, 10], [-19, 10], 0.3, 1.5, 0.95, 4.95)  # back floor 1
    f.arch([19, 10], [-19, 10], 0.5, 1.5, 0.95, 4.95)  # back floor 1
    f.arch([19, 10], [-19, 10], 0.7, 1.5, 0.95, 4.95)  # back floor 1
    f.arch([19, 10], [-19, 10], 0.9, 1.5, 0.95, 4.95)  # back floor 1
    f.arch([19, 10], [-19, 10], 0.1, 1.5, 6.45, 10.45)  # back floor 2
    f.arch([19, 10], [-19, 10], 0.3, 1.5, 6.45, 10.45)  # back floor 2
    f.arch([19, 10], [-19, 10], 0.5, 1.5, 6.45, 10.45)  # back floor 2
    f.arch([19, 10], [-19, 10], 0.7, 1.5, 6.45, 10.45)  # back floor 2
    f.arch([19, 10], [-19, 10], 0.9, 1.5, 6.45, 10.45)  # back floor 2
    f.arch([-19, 10], [-19, -10], 0.07, 1.5, 0.95, 4.95)  # other floor 1
    f.arch([-19, 10], [-19, -10], 0.21, 1.5, 0.95, 4.95)  # other floor 1
    f.arch([-19, 10], [-19, -10], 0.36, 1.5, 0.95, 4.95)  # other floor 1
    f.arch([-19, 10], [-19, -10], 0.5, 1.5, 0.95, 4.95)  # other floor 1
    f.arch([-19, 10], [-19, -10], 0.64, 1.5, 0.95, 4.95)  # other floor 1
    f.arch([-19, 10], [-19, -10], 0.79, 1.5, 0.95, 4.95)  # other floor 1
    f.arch([-19, 10], [-19, -10], 0.93, 1.5, 0.95, 4.95)  # other floor 1
    f.arch([-19, 10], [-19, -10], 0.07, 1.5, 6.45, 10.45)  # other floor 2
    f.arch([-19, 10], [-19, -10], 0.21, 1.5, 6.45, 10.45)  # other floor 2
    f.arch([-19, 10], [-19, -10], 0.36, 1.5, 6.45, 10.45)  # other floor 2
    f.arch([-19, 10], [-19, -10], 0.5, 1.5, 6.45, 10.45)  # other floor 2
    f.arch([-19, 10], [-19, -10], 0.64, 1.5, 6.45, 10.45)  # other floor 2
    f.arch([-19, 10], [-19, -10], 0.79, 1.5, 6.45, 10.45)  # other floor 2
    f.arch([-19, 10], [-19, -10], 0.93, 1.5, 6.45, 10.45)  # other floor 2
    f.door([-19, -10], [19, -10], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-19, -10], [19, -10], 0.5, w=2.3, top=0.5, n=3)
    f.disc([-19, -10], [19, -10], 0.5, 2, 9.4, ring=True)  # rose/round window
    f.walls_rect(-19, 19, -10, 10, 0.55, mat="trim", h0=0.0)  # base/foundation band
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('stone')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": 'Nave eave 11 ridge 16 spire 30; Overture h24.7.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Parish wings simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
