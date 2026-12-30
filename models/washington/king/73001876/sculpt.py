#!/usr/bin/env python3
"""Fire Station No. 18 (73001876), Seattle — individual manual sculpt.
Evidence read/seen: S7: red brick 2.5-story fire station, square hose tower with stone/brick railing, central stepped gables front+sides, 1-story watch office; Photo p1 viewed tower+stepped gable.
Footprint: Overture 2026-12-16.0 GERS 58e2128c-1fa6-45d6-871d-c683af91ccf2, plan 26.7x26.5 m, fill 0.61, azimuth 121.4 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 9 m, total 11 m. 2.5 stories+tower; Overture h11.8, eave 9 tower 15.
Gaps: Stepped gables simplified to cross gable."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'58e2128c-1fa6-45d6-871d-c683af91ccf2','version':2,
  'outline':[[-122.3832772,47.6683076],[-122.3831066,47.6681696],[-122.3828867,47.6682935],[-122.3830538,47.6684288],[-122.3831697,47.6683635],[-122.3831996,47.6683877],[-122.3832409,47.6683644],[-122.3832144,47.668343],[-122.3832772,47.6683076]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '73001876', '58e2128c-1fa6-45d6-871d-c683af91ccf2', 'Fire Station No. 18'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 9, 11

def build():
    f = Frame(GERS, 121.4)  # u along principal facade azimuth, v depth
    f.walls_rect(-5.15, 15.74, -11, 9.71, 9)  # main mass 20.9x20.7 m
    f.gable_roof(-5.15, 15.74, -11, 9.71, 9, 11, axis="x", over=0.35)
    f.walls_rect(10.11, 15.11, 3.07, 8.07, 15)  # tower
    f.flat_roof(10.11, 15.11, 3.07, 8.07, 15.12)
    f.walls_rect(1.8, 8.8, -11, 9.71, 9)  # cross-gable wing
    f.gable_roof(1.8, 8.8, -11, 9.71, 9, 11.5, axis="y", over=0.3)
    f.arch([-5.15, -11], [15.74, -11], 0.1, 2.2, 0.1, 2.7)  # ground arch front
    f.arch([-5.15, -11], [15.74, -11], 0.3, 2.2, 0.1, 2.7)  # ground arch front
    f.arch([-5.15, -11], [15.74, -11], 0.5, 2.2, 0.1, 2.7)  # ground arch front
    f.arch([-5.15, -11], [15.74, -11], 0.7, 2.2, 0.1, 2.7)  # ground arch front
    f.arch([-5.15, -11], [15.74, -11], 0.9, 2.2, 0.1, 2.7)  # ground arch front
    f.arch([-5.15, -11], [15.74, -11], 0.1, 1.1, 3.95, 5.45)  # front floor 2
    f.arch([-5.15, -11], [15.74, -11], 0.3, 1.1, 3.95, 5.45)  # front floor 2
    f.arch([-5.15, -11], [15.74, -11], 0.5, 1.1, 3.95, 5.45)  # front floor 2
    f.arch([-5.15, -11], [15.74, -11], 0.7, 1.1, 3.95, 5.45)  # front floor 2
    f.arch([-5.15, -11], [15.74, -11], 0.9, 1.1, 3.95, 5.45)  # front floor 2
    f.arch([-5.15, -11], [15.74, -11], 0.1, 1.1, 6.95, 8.45)  # front floor 3
    f.arch([-5.15, -11], [15.74, -11], 0.3, 1.1, 6.95, 8.45)  # front floor 3
    f.arch([-5.15, -11], [15.74, -11], 0.5, 1.1, 6.95, 8.45)  # front floor 3
    f.arch([-5.15, -11], [15.74, -11], 0.7, 1.1, 6.95, 8.45)  # front floor 3
    f.arch([-5.15, -11], [15.74, -11], 0.9, 1.1, 6.95, 8.45)  # front floor 3
    f.arch([15.74, -11], [15.74, 9.71], 0.1, 1.1, 0.95, 2.45)  # side floor 1
    f.arch([15.74, -11], [15.74, 9.71], 0.3, 1.1, 0.95, 2.45)  # side floor 1
    f.arch([15.74, -11], [15.74, 9.71], 0.5, 1.1, 0.95, 2.45)  # side floor 1
    f.arch([15.74, -11], [15.74, 9.71], 0.7, 1.1, 0.95, 2.45)  # side floor 1
    f.arch([15.74, -11], [15.74, 9.71], 0.9, 1.1, 0.95, 2.45)  # side floor 1
    f.arch([15.74, -11], [15.74, 9.71], 0.1, 1.1, 3.95, 5.45)  # side floor 2
    f.arch([15.74, -11], [15.74, 9.71], 0.3, 1.1, 3.95, 5.45)  # side floor 2
    f.arch([15.74, -11], [15.74, 9.71], 0.5, 1.1, 3.95, 5.45)  # side floor 2
    f.arch([15.74, -11], [15.74, 9.71], 0.7, 1.1, 3.95, 5.45)  # side floor 2
    f.arch([15.74, -11], [15.74, 9.71], 0.9, 1.1, 3.95, 5.45)  # side floor 2
    f.arch([15.74, -11], [15.74, 9.71], 0.1, 1.1, 6.95, 8.45)  # side floor 3
    f.arch([15.74, -11], [15.74, 9.71], 0.3, 1.1, 6.95, 8.45)  # side floor 3
    f.arch([15.74, -11], [15.74, 9.71], 0.5, 1.1, 6.95, 8.45)  # side floor 3
    f.arch([15.74, -11], [15.74, 9.71], 0.7, 1.1, 6.95, 8.45)  # side floor 3
    f.arch([15.74, -11], [15.74, 9.71], 0.9, 1.1, 6.95, 8.45)  # side floor 3
    f.arch([15.74, 9.71], [-5.15, 9.71], 0.12, 1.1, 0.95, 2.45)  # back floor 1
    f.arch([15.74, 9.71], [-5.15, 9.71], 0.38, 1.1, 0.95, 2.45)  # back floor 1
    f.arch([15.74, 9.71], [-5.15, 9.71], 0.62, 1.1, 0.95, 2.45)  # back floor 1
    f.arch([15.74, 9.71], [-5.15, 9.71], 0.88, 1.1, 0.95, 2.45)  # back floor 1
    f.arch([15.74, 9.71], [-5.15, 9.71], 0.12, 1.1, 3.95, 5.45)  # back floor 2
    f.arch([15.74, 9.71], [-5.15, 9.71], 0.38, 1.1, 3.95, 5.45)  # back floor 2
    f.arch([15.74, 9.71], [-5.15, 9.71], 0.62, 1.1, 3.95, 5.45)  # back floor 2
    f.arch([15.74, 9.71], [-5.15, 9.71], 0.88, 1.1, 3.95, 5.45)  # back floor 2
    f.arch([15.74, 9.71], [-5.15, 9.71], 0.12, 1.1, 6.95, 8.45)  # back floor 3
    f.arch([15.74, 9.71], [-5.15, 9.71], 0.38, 1.1, 6.95, 8.45)  # back floor 3
    f.arch([15.74, 9.71], [-5.15, 9.71], 0.62, 1.1, 6.95, 8.45)  # back floor 3
    f.arch([15.74, 9.71], [-5.15, 9.71], 0.88, 1.1, 6.95, 8.45)  # back floor 3
    f.arch([-5.15, 9.71], [-5.15, -11], 0.1, 1.1, 0.95, 2.45)  # other floor 1
    f.arch([-5.15, 9.71], [-5.15, -11], 0.3, 1.1, 0.95, 2.45)  # other floor 1
    f.arch([-5.15, 9.71], [-5.15, -11], 0.5, 1.1, 0.95, 2.45)  # other floor 1
    f.arch([-5.15, 9.71], [-5.15, -11], 0.7, 1.1, 0.95, 2.45)  # other floor 1
    f.arch([-5.15, 9.71], [-5.15, -11], 0.9, 1.1, 0.95, 2.45)  # other floor 1
    f.arch([-5.15, 9.71], [-5.15, -11], 0.1, 1.1, 3.95, 5.45)  # other floor 2
    f.arch([-5.15, 9.71], [-5.15, -11], 0.3, 1.1, 3.95, 5.45)  # other floor 2
    f.arch([-5.15, 9.71], [-5.15, -11], 0.5, 1.1, 3.95, 5.45)  # other floor 2
    f.arch([-5.15, 9.71], [-5.15, -11], 0.7, 1.1, 3.95, 5.45)  # other floor 2
    f.arch([-5.15, 9.71], [-5.15, -11], 0.9, 1.1, 3.95, 5.45)  # other floor 2
    f.arch([-5.15, 9.71], [-5.15, -11], 0.1, 1.1, 6.95, 8.45)  # other floor 3
    f.arch([-5.15, 9.71], [-5.15, -11], 0.3, 1.1, 6.95, 8.45)  # other floor 3
    f.arch([-5.15, 9.71], [-5.15, -11], 0.5, 1.1, 6.95, 8.45)  # other floor 3
    f.arch([-5.15, 9.71], [-5.15, -11], 0.7, 1.1, 6.95, 8.45)  # other floor 3
    f.arch([-5.15, 9.71], [-5.15, -11], 0.9, 1.1, 6.95, 8.45)  # other floor 3
    f.door([-5.15, -11], [15.74, -11], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-5.15, -11], [15.74, -11], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-5.15, 15.74, -11, 9.71, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2.5 stories+tower; Overture h11.8, eave 9 tower 15.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Stepped gables simplified to cross gable.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
