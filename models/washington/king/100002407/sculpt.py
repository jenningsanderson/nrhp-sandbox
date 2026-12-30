#!/usr/bin/env python3
"""Mount Zion Baptist Church (100002407), Seattle — individual manual sculpt.
Evidence read/seen: S7: Modern Movement church brick/plywood, free-standing bell tower 1999, adobe brick wall; Photos not digitized — text-only. Footprint large campus fill 0.49.
Footprint: Overture 2026-12-16.0 GERS 90da4f8d-03b6-45dd-85fe-790e421d673f, plan 79.3x54.1 m, fill 0.49, azimuth 140.6 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 8 m, total 11 m. Church eave 8 ridge 11; Overture h7.7.
Gaps: Text-only; campus simplified, bell tower included."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'90da4f8d-03b6-45dd-85fe-790e421d673f','version':2,
  'outline':[[-122.3065507,47.616133],[-122.3064135,47.6161305],[-122.3064037,47.6163726],[-122.3064715,47.6163738],[-122.306472,47.6163626],[-122.3066699,47.6163663],[-122.3066724,47.6163045],[-122.3068435,47.6163076],[-122.306842,47.6163454],[-122.3068078,47.6163448],[-122.3067995,47.6165503],[-122.3069125,47.6165524],[-122.3069114,47.6165792],[-122.3069466,47.6165799],[-122.3069439,47.6166441],[-122.3071501,47.616648],[-122.3071537,47.6165583],[-122.3072006,47.6165592],[-122.3072089,47.6163534],[-122.3071585,47.6163525],[-122.3071619,47.616269],[-122.3070056,47.6162661],[-122.3070038,47.6163094],[-122.306939,47.6163082],[-122.3069406,47.6162695],[-122.3069904,47.6162705],[-122.3069942,47.6161773],[-122.3069168,47.6161759],[-122.3069227,47.6160303],[-122.3067037,47.6160262],[-122.3066984,47.6161562],[-122.3065498,47.6161534],[-122.3065507,47.616133]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '100002407', '90da4f8d-03b6-45dd-85fe-790e421d673f', 'Mount Zion Baptist Church'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 8, 11

def build():
    f = Frame(GERS, 140.6)  # u along principal facade azimuth, v depth
    f.walls_rect(-28.6, 26.9, -17.43, 20.45, 8)  # main mass 55.5x37.9 m
    f.gable_roof(-28.6, 26.9, -17.43, 20.45, 8, 11, axis="x", over=0.35)
    f.walls_rect(20.46, 24.46, -13.75, -9.75, 18)  # tower
    f.hip_roof(20.46, 24.46, -13.75, -9.75, 18, 21, 1.9, over=0.3)
    f.shed_roof(-7.85, 6.15, -20.43, -17.43, 4.5, 5, low_side="y0", over=0.25)  # porch roof
    f.column(-7.55, -20.13, 0, 4.6, r=0.14)  # porch column
    f.column(-3.09, -20.13, 0, 4.6, r=0.14)  # porch column
    f.column(1.38, -20.13, 0, 4.6, r=0.14)  # porch column
    f.column(5.85, -20.13, 0, 4.6, r=0.14)  # porch column
    f.arch([-28.6, -17.43], [26.9, -17.43], 0.06, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-28.6, -17.43], [26.9, -17.43], 0.17, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-28.6, -17.43], [26.9, -17.43], 0.28, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-28.6, -17.43], [26.9, -17.43], 0.39, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-28.6, -17.43], [26.9, -17.43], 0.5, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-28.6, -17.43], [26.9, -17.43], 0.61, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-28.6, -17.43], [26.9, -17.43], 0.72, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-28.6, -17.43], [26.9, -17.43], 0.83, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-28.6, -17.43], [26.9, -17.43], 0.94, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-28.6, -17.43], [26.9, -17.43], 0.06, 1.7, 4.95, 7.45)  # front floor 2
    f.arch([-28.6, -17.43], [26.9, -17.43], 0.17, 1.7, 4.95, 7.45)  # front floor 2
    f.arch([-28.6, -17.43], [26.9, -17.43], 0.28, 1.7, 4.95, 7.45)  # front floor 2
    f.arch([-28.6, -17.43], [26.9, -17.43], 0.39, 1.7, 4.95, 7.45)  # front floor 2
    f.arch([-28.6, -17.43], [26.9, -17.43], 0.5, 1.7, 4.95, 7.45)  # front floor 2
    f.arch([-28.6, -17.43], [26.9, -17.43], 0.61, 1.7, 4.95, 7.45)  # front floor 2
    f.arch([-28.6, -17.43], [26.9, -17.43], 0.72, 1.7, 4.95, 7.45)  # front floor 2
    f.arch([-28.6, -17.43], [26.9, -17.43], 0.83, 1.7, 4.95, 7.45)  # front floor 2
    f.arch([-28.6, -17.43], [26.9, -17.43], 0.94, 1.7, 4.95, 7.45)  # front floor 2
    f.arch([26.9, -17.43], [26.9, 20.45], 0.08, 1.7, 0.95, 3.45)  # side floor 1
    f.arch([26.9, -17.43], [26.9, 20.45], 0.25, 1.7, 0.95, 3.45)  # side floor 1
    f.arch([26.9, -17.43], [26.9, 20.45], 0.42, 1.7, 0.95, 3.45)  # side floor 1
    f.arch([26.9, -17.43], [26.9, 20.45], 0.58, 1.7, 0.95, 3.45)  # side floor 1
    f.arch([26.9, -17.43], [26.9, 20.45], 0.75, 1.7, 0.95, 3.45)  # side floor 1
    f.arch([26.9, -17.43], [26.9, 20.45], 0.92, 1.7, 0.95, 3.45)  # side floor 1
    f.arch([26.9, -17.43], [26.9, 20.45], 0.08, 1.7, 4.95, 7.45)  # side floor 2
    f.arch([26.9, -17.43], [26.9, 20.45], 0.25, 1.7, 4.95, 7.45)  # side floor 2
    f.arch([26.9, -17.43], [26.9, 20.45], 0.42, 1.7, 4.95, 7.45)  # side floor 2
    f.arch([26.9, -17.43], [26.9, 20.45], 0.58, 1.7, 4.95, 7.45)  # side floor 2
    f.arch([26.9, -17.43], [26.9, 20.45], 0.75, 1.7, 4.95, 7.45)  # side floor 2
    f.arch([26.9, -17.43], [26.9, 20.45], 0.92, 1.7, 4.95, 7.45)  # side floor 2
    f.arch([26.9, 20.45], [-28.6, 20.45], 0.06, 1.7, 0.95, 3.45)  # back floor 1
    f.arch([26.9, 20.45], [-28.6, 20.45], 0.19, 1.7, 0.95, 3.45)  # back floor 1
    f.arch([26.9, 20.45], [-28.6, 20.45], 0.31, 1.7, 0.95, 3.45)  # back floor 1
    f.arch([26.9, 20.45], [-28.6, 20.45], 0.44, 1.7, 0.95, 3.45)  # back floor 1
    f.arch([26.9, 20.45], [-28.6, 20.45], 0.56, 1.7, 0.95, 3.45)  # back floor 1
    f.arch([26.9, 20.45], [-28.6, 20.45], 0.69, 1.7, 0.95, 3.45)  # back floor 1
    f.arch([26.9, 20.45], [-28.6, 20.45], 0.81, 1.7, 0.95, 3.45)  # back floor 1
    f.arch([26.9, 20.45], [-28.6, 20.45], 0.94, 1.7, 0.95, 3.45)  # back floor 1
    f.arch([26.9, 20.45], [-28.6, 20.45], 0.06, 1.7, 4.95, 7.45)  # back floor 2
    f.arch([26.9, 20.45], [-28.6, 20.45], 0.19, 1.7, 4.95, 7.45)  # back floor 2
    f.arch([26.9, 20.45], [-28.6, 20.45], 0.31, 1.7, 4.95, 7.45)  # back floor 2
    f.arch([26.9, 20.45], [-28.6, 20.45], 0.44, 1.7, 4.95, 7.45)  # back floor 2
    f.arch([26.9, 20.45], [-28.6, 20.45], 0.56, 1.7, 4.95, 7.45)  # back floor 2
    f.arch([26.9, 20.45], [-28.6, 20.45], 0.69, 1.7, 4.95, 7.45)  # back floor 2
    f.arch([26.9, 20.45], [-28.6, 20.45], 0.81, 1.7, 4.95, 7.45)  # back floor 2
    f.arch([26.9, 20.45], [-28.6, 20.45], 0.94, 1.7, 4.95, 7.45)  # back floor 2
    f.arch([-28.6, 20.45], [-28.6, -17.43], 0.08, 1.7, 0.95, 3.45)  # other floor 1
    f.arch([-28.6, 20.45], [-28.6, -17.43], 0.25, 1.7, 0.95, 3.45)  # other floor 1
    f.arch([-28.6, 20.45], [-28.6, -17.43], 0.42, 1.7, 0.95, 3.45)  # other floor 1
    f.arch([-28.6, 20.45], [-28.6, -17.43], 0.58, 1.7, 0.95, 3.45)  # other floor 1
    f.arch([-28.6, 20.45], [-28.6, -17.43], 0.75, 1.7, 0.95, 3.45)  # other floor 1
    f.arch([-28.6, 20.45], [-28.6, -17.43], 0.92, 1.7, 0.95, 3.45)  # other floor 1
    f.arch([-28.6, 20.45], [-28.6, -17.43], 0.08, 1.7, 4.95, 7.45)  # other floor 2
    f.arch([-28.6, 20.45], [-28.6, -17.43], 0.25, 1.7, 4.95, 7.45)  # other floor 2
    f.arch([-28.6, 20.45], [-28.6, -17.43], 0.42, 1.7, 4.95, 7.45)  # other floor 2
    f.arch([-28.6, 20.45], [-28.6, -17.43], 0.58, 1.7, 4.95, 7.45)  # other floor 2
    f.arch([-28.6, 20.45], [-28.6, -17.43], 0.75, 1.7, 4.95, 7.45)  # other floor 2
    f.arch([-28.6, 20.45], [-28.6, -17.43], 0.92, 1.7, 4.95, 7.45)  # other floor 2
    f.door([-28.6, -17.43], [26.9, -17.43], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-28.6, -17.43], [26.9, -17.43], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-28.6, 26.9, -17.43, 20.45, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": 'Church eave 8 ridge 11; Overture h7.7.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; campus simplified, bell tower included.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
