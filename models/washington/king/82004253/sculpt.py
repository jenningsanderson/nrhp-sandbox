#!/usr/bin/env python3
"""Seattle Public Library (82004253), Seattle — individual manual sculpt.
Evidence read/seen: S7: Carnegie Green Lake 1 story daylight basement hip tile roof skylight, smooth stucco cast bas-relief, metal-glass porch canopy; Photo p1 viewed classical facade.
Footprint: Overture 2026-12-16.0 GERS d50601bd-6f0b-45a9-a6b8-c92915499ac7, plan 27.3x25.3 m, fill 0.8, azimuth 125.4 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 6.5 m, total 9.5 m. 1+basement; Overture h6.7 eave 6.5 ridge 9.5.
Gaps: Skylight simplified clerestory."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'d50601bd-6f0b-45a9-a6b8-c92915499ac7','version':3,
  'outline':[[-122.3267738,47.6815916],[-122.3268782,47.6815147],[-122.3267571,47.6814408],[-122.3266238,47.6813592],[-122.3264931,47.6814567],[-122.3264992,47.6814606],[-122.3264524,47.6814953],[-122.3265024,47.6815259],[-122.3264732,47.6815478],[-122.3266213,47.6816384],[-122.3266525,47.6816146],[-122.3267025,47.6816451],[-122.3267738,47.6815916]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '82004253', 'd50601bd-6f0b-45a9-a6b8-c92915499ac7', 'Seattle Public Library'
WALL, ROOF, ACCENT = (0.88, 0.82, 0.7, 1), (0.55, 0.36, 0.3, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 6.5, 9.5

def build():
    f = Frame(GERS, 125.4)  # u along principal facade azimuth, v depth
    f.walls_rect(-13.78, 10.6, -13.74, 8.86, 6.5)  # main mass 24.4x22.6 m
    f.hip_roof(-13.78, 10.6, -13.74, 8.86, 6.5, 9.5, 7.23, over=0.35)
    f.gable_roof(-6.59, 3.41, -16.74, -13.74, 5.5, 6.9, axis="y", over=0.25)  # porch roof
    f.column(-6.29, -16.44, 0, 5.1, r=0.14)  # porch column
    f.column(-3.16, -16.44, 0, 5.1, r=0.14)  # porch column
    f.column(-0.02, -16.44, 0, 5.1, r=0.14)  # porch column
    f.column(3.11, -16.44, 0, 5.1, r=0.14)  # porch column
    f.walls_rect(-7.68, 4.5, -12.61, -11.03, 6, mat="accent", h0=3)  # clerestory/glass band
    f.flat_roof(-7.68, 4.5, -12.61, -11.03, 6.12)
    f.arch([-13.78, -13.74], [10.6, -13.74], 0.06, 1.5, 0.95, 2.7)  # front floor 1
    f.arch([-13.78, -13.74], [10.6, -13.74], 0.19, 1.5, 0.95, 2.7)  # front floor 1
    f.arch([-13.78, -13.74], [10.6, -13.74], 0.31, 1.5, 0.95, 2.7)  # front floor 1
    f.arch([-13.78, -13.74], [10.6, -13.74], 0.69, 1.5, 0.95, 2.7)  # front floor 1
    f.arch([-13.78, -13.74], [10.6, -13.74], 0.81, 1.5, 0.95, 2.7)  # front floor 1
    f.arch([-13.78, -13.74], [10.6, -13.74], 0.94, 1.5, 0.95, 2.7)  # front floor 1
    f.arch([-13.78, -13.74], [10.6, -13.74], 0.06, 1.5, 4.2, 5.95)  # front floor 2
    f.arch([-13.78, -13.74], [10.6, -13.74], 0.19, 1.5, 4.2, 5.95)  # front floor 2
    f.arch([-13.78, -13.74], [10.6, -13.74], 0.31, 1.5, 4.2, 5.95)  # front floor 2
    f.arch([-13.78, -13.74], [10.6, -13.74], 0.44, 1.5, 4.2, 5.95)  # front floor 2
    f.arch([-13.78, -13.74], [10.6, -13.74], 0.56, 1.5, 4.2, 5.95)  # front floor 2
    f.arch([-13.78, -13.74], [10.6, -13.74], 0.69, 1.5, 4.2, 5.95)  # front floor 2
    f.arch([-13.78, -13.74], [10.6, -13.74], 0.81, 1.5, 4.2, 5.95)  # front floor 2
    f.arch([-13.78, -13.74], [10.6, -13.74], 0.94, 1.5, 4.2, 5.95)  # front floor 2
    f.arch([10.6, -13.74], [10.6, 8.86], 0.08, 1.5, 0.95, 2.7)  # side floor 1
    f.arch([10.6, -13.74], [10.6, 8.86], 0.25, 1.5, 0.95, 2.7)  # side floor 1
    f.arch([10.6, -13.74], [10.6, 8.86], 0.42, 1.5, 0.95, 2.7)  # side floor 1
    f.arch([10.6, -13.74], [10.6, 8.86], 0.58, 1.5, 0.95, 2.7)  # side floor 1
    f.arch([10.6, -13.74], [10.6, 8.86], 0.75, 1.5, 0.95, 2.7)  # side floor 1
    f.arch([10.6, -13.74], [10.6, 8.86], 0.92, 1.5, 0.95, 2.7)  # side floor 1
    f.arch([10.6, -13.74], [10.6, 8.86], 0.08, 1.5, 4.2, 5.95)  # side floor 2
    f.arch([10.6, -13.74], [10.6, 8.86], 0.25, 1.5, 4.2, 5.95)  # side floor 2
    f.arch([10.6, -13.74], [10.6, 8.86], 0.42, 1.5, 4.2, 5.95)  # side floor 2
    f.arch([10.6, -13.74], [10.6, 8.86], 0.58, 1.5, 4.2, 5.95)  # side floor 2
    f.arch([10.6, -13.74], [10.6, 8.86], 0.75, 1.5, 4.2, 5.95)  # side floor 2
    f.arch([10.6, -13.74], [10.6, 8.86], 0.92, 1.5, 4.2, 5.95)  # side floor 2
    f.arch([10.6, 8.86], [-13.78, 8.86], 0.07, 1.5, 0.95, 2.7)  # back floor 1
    f.arch([10.6, 8.86], [-13.78, 8.86], 0.21, 1.5, 0.95, 2.7)  # back floor 1
    f.arch([10.6, 8.86], [-13.78, 8.86], 0.36, 1.5, 0.95, 2.7)  # back floor 1
    f.arch([10.6, 8.86], [-13.78, 8.86], 0.5, 1.5, 0.95, 2.7)  # back floor 1
    f.arch([10.6, 8.86], [-13.78, 8.86], 0.64, 1.5, 0.95, 2.7)  # back floor 1
    f.arch([10.6, 8.86], [-13.78, 8.86], 0.79, 1.5, 0.95, 2.7)  # back floor 1
    f.arch([10.6, 8.86], [-13.78, 8.86], 0.93, 1.5, 0.95, 2.7)  # back floor 1
    f.arch([10.6, 8.86], [-13.78, 8.86], 0.07, 1.5, 4.2, 5.95)  # back floor 2
    f.arch([10.6, 8.86], [-13.78, 8.86], 0.21, 1.5, 4.2, 5.95)  # back floor 2
    f.arch([10.6, 8.86], [-13.78, 8.86], 0.36, 1.5, 4.2, 5.95)  # back floor 2
    f.arch([10.6, 8.86], [-13.78, 8.86], 0.5, 1.5, 4.2, 5.95)  # back floor 2
    f.arch([10.6, 8.86], [-13.78, 8.86], 0.64, 1.5, 4.2, 5.95)  # back floor 2
    f.arch([10.6, 8.86], [-13.78, 8.86], 0.79, 1.5, 4.2, 5.95)  # back floor 2
    f.arch([10.6, 8.86], [-13.78, 8.86], 0.93, 1.5, 4.2, 5.95)  # back floor 2
    f.arch([-13.78, 8.86], [-13.78, -13.74], 0.08, 1.5, 0.95, 2.7)  # other floor 1
    f.arch([-13.78, 8.86], [-13.78, -13.74], 0.25, 1.5, 0.95, 2.7)  # other floor 1
    f.arch([-13.78, 8.86], [-13.78, -13.74], 0.42, 1.5, 0.95, 2.7)  # other floor 1
    f.arch([-13.78, 8.86], [-13.78, -13.74], 0.58, 1.5, 0.95, 2.7)  # other floor 1
    f.arch([-13.78, 8.86], [-13.78, -13.74], 0.75, 1.5, 0.95, 2.7)  # other floor 1
    f.arch([-13.78, 8.86], [-13.78, -13.74], 0.92, 1.5, 0.95, 2.7)  # other floor 1
    f.arch([-13.78, 8.86], [-13.78, -13.74], 0.08, 1.5, 4.2, 5.95)  # other floor 2
    f.arch([-13.78, 8.86], [-13.78, -13.74], 0.25, 1.5, 4.2, 5.95)  # other floor 2
    f.arch([-13.78, 8.86], [-13.78, -13.74], 0.42, 1.5, 4.2, 5.95)  # other floor 2
    f.arch([-13.78, 8.86], [-13.78, -13.74], 0.58, 1.5, 4.2, 5.95)  # other floor 2
    f.arch([-13.78, 8.86], [-13.78, -13.74], 0.75, 1.5, 4.2, 5.95)  # other floor 2
    f.arch([-13.78, 8.86], [-13.78, -13.74], 0.92, 1.5, 4.2, 5.95)  # other floor 2
    f.door([-13.78, -13.74], [10.6, -13.74], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-13.78, -13.74], [10.6, -13.74], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-13.78, 10.6, -13.74, 8.86, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1+basement; Overture h6.7 eave 6.5 ridge 9.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Skylight simplified clerestory.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
