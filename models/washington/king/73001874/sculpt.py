#!/usr/bin/env python3
"""Clise, James W., House (73001874), Redmond — individual manual sculpt.
Evidence read/seen: S7: U-shaped 2-story house, two wings enclosing court, numerous gables, 3 brick fireplace chimneys, carriage porch, sun gallery; Photo p1 viewed: white gabled wings around court. Footprint is estate-scale merged polygon; S7/photo form centred on anchor.
Footprint: Overture 2026-12-16.0 GERS c81d8de3-b97d-495d-98d3-741778aef589, plan 62.5x43.1 m, fill 0.39, azimuth 1.2 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 6.2 m, total 9.2 m. 2 stories; Overture h6.0, eave 6.2 ridge 9.2.
Gaps: Footprint merged/estate-scale, fit low; sun gallery simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'c81d8de3-b97d-495d-98d3-741778aef589','version':2,
  'outline':[[-122.1212894,47.6618958],[-122.1213629,47.6620102],[-122.1217287,47.6619035],[-122.1214977,47.6615441],[-122.121544,47.6615306],[-122.121526,47.6615031],[-122.1215005,47.6614631],[-122.1214897,47.6614461],[-122.1213875,47.6614759],[-122.1214119,47.6615139],[-122.1212844,47.661551],[-122.1212871,47.6615552],[-122.1213291,47.6616206],[-122.1211606,47.6616696],[-122.1212107,47.6617476],[-122.1214116,47.6616891],[-122.1215204,47.6618586],[-122.121412,47.6618902],[-122.1213957,47.6618648],[-122.1212894,47.6618958]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '73001874', 'c81d8de3-b97d-495d-98d3-741778aef589', 'Clise, James W., House'
WALL, ROOF, ACCENT = (0.88, 0.85, 0.78, 1), (0.45, 0.42, 0.38, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 6.2, 9.2

def build():
    f = Frame(GERS, 1.2)  # u along principal facade azimuth, v depth
    f.walls_rect(-18, 18, 4.32, 12, 6.2)  # wing 0
    f.gable_roof(-18, 18, 4.32, 12, 6.2, 9.2, axis="x", over=0.35)
    f.walls_rect(-18, -7.92, -12, 12, 6.2)  # wing 1
    f.gable_roof(-18, -7.92, -12, 12, 6.2, 9, axis="y", over=0.35)
    f.walls_rect(7.92, 18, -12, 12, 6.2)  # wing 2
    f.gable_roof(7.92, 18, -12, 12, 6.2, 9, axis="y", over=0.35)
    f.chimney(-12.6, 7.2, 4.7, 10, w=0.85)
    f.chimney(0, 8.4, 4.7, 10.2, w=0.85)
    f.chimney(12.6, 7.2, 4.7, 10, w=0.85)
    f.shed_roof(-4, 4, -14.5, -12, 2.7, 3.2, low_side="y0", over=0.25)  # porch roof
    f.column(-3.7, -14.2, 0, 2.8, r=0.14)  # porch column
    f.column(-1.23, -14.2, 0, 2.8, r=0.14)  # porch column
    f.column(1.23, -14.2, 0, 2.8, r=0.14)  # porch column
    f.column(3.7, -14.2, 0, 2.8, r=0.14)  # porch column
    f.rect([-18, -12], [18, -12], 0.06, 1.1, 0.95, 2.55, mullions=1)  # front floor 1
    f.rect([-18, -12], [18, -12], 0.19, 1.1, 0.95, 2.55, mullions=1)  # front floor 1
    f.rect([-18, -12], [18, -12], 0.31, 1.1, 0.95, 2.55, mullions=1)  # front floor 1
    f.rect([-18, -12], [18, -12], 0.69, 1.1, 0.95, 2.55, mullions=1)  # front floor 1
    f.rect([-18, -12], [18, -12], 0.81, 1.1, 0.95, 2.55, mullions=1)  # front floor 1
    f.rect([-18, -12], [18, -12], 0.94, 1.1, 0.95, 2.55, mullions=1)  # front floor 1
    f.rect([-18, -12], [18, -12], 0.06, 1.1, 4.05, 5.65, mullions=1)  # front floor 2
    f.rect([-18, -12], [18, -12], 0.19, 1.1, 4.05, 5.65, mullions=1)  # front floor 2
    f.rect([-18, -12], [18, -12], 0.31, 1.1, 4.05, 5.65, mullions=1)  # front floor 2
    f.rect([-18, -12], [18, -12], 0.44, 1.1, 4.05, 5.65, mullions=1)  # front floor 2
    f.rect([-18, -12], [18, -12], 0.56, 1.1, 4.05, 5.65, mullions=1)  # front floor 2
    f.rect([-18, -12], [18, -12], 0.69, 1.1, 4.05, 5.65, mullions=1)  # front floor 2
    f.rect([-18, -12], [18, -12], 0.81, 1.1, 4.05, 5.65, mullions=1)  # front floor 2
    f.rect([-18, -12], [18, -12], 0.94, 1.1, 4.05, 5.65, mullions=1)  # front floor 2
    f.rect([18, -12], [18, 12], 0.12, 1.1, 0.95, 2.55, mullions=1)  # side floor 1
    f.rect([18, -12], [18, 12], 0.38, 1.1, 0.95, 2.55, mullions=1)  # side floor 1
    f.rect([18, -12], [18, 12], 0.62, 1.1, 0.95, 2.55, mullions=1)  # side floor 1
    f.rect([18, -12], [18, 12], 0.88, 1.1, 0.95, 2.55, mullions=1)  # side floor 1
    f.rect([18, -12], [18, 12], 0.12, 1.1, 4.05, 5.65, mullions=1)  # side floor 2
    f.rect([18, -12], [18, 12], 0.38, 1.1, 4.05, 5.65, mullions=1)  # side floor 2
    f.rect([18, -12], [18, 12], 0.62, 1.1, 4.05, 5.65, mullions=1)  # side floor 2
    f.rect([18, -12], [18, 12], 0.88, 1.1, 4.05, 5.65, mullions=1)  # side floor 2
    f.rect([18, 12], [-18, 12], 0.07, 1.1, 0.95, 2.55, mullions=1)  # back floor 1
    f.rect([18, 12], [-18, 12], 0.21, 1.1, 0.95, 2.55, mullions=1)  # back floor 1
    f.rect([18, 12], [-18, 12], 0.36, 1.1, 0.95, 2.55, mullions=1)  # back floor 1
    f.rect([18, 12], [-18, 12], 0.5, 1.1, 0.95, 2.55, mullions=1)  # back floor 1
    f.rect([18, 12], [-18, 12], 0.64, 1.1, 0.95, 2.55, mullions=1)  # back floor 1
    f.rect([18, 12], [-18, 12], 0.79, 1.1, 0.95, 2.55, mullions=1)  # back floor 1
    f.rect([18, 12], [-18, 12], 0.93, 1.1, 0.95, 2.55, mullions=1)  # back floor 1
    f.rect([18, 12], [-18, 12], 0.07, 1.1, 4.05, 5.65, mullions=1)  # back floor 2
    f.rect([18, 12], [-18, 12], 0.21, 1.1, 4.05, 5.65, mullions=1)  # back floor 2
    f.rect([18, 12], [-18, 12], 0.36, 1.1, 4.05, 5.65, mullions=1)  # back floor 2
    f.rect([18, 12], [-18, 12], 0.5, 1.1, 4.05, 5.65, mullions=1)  # back floor 2
    f.rect([18, 12], [-18, 12], 0.64, 1.1, 4.05, 5.65, mullions=1)  # back floor 2
    f.rect([18, 12], [-18, 12], 0.79, 1.1, 4.05, 5.65, mullions=1)  # back floor 2
    f.rect([18, 12], [-18, 12], 0.93, 1.1, 4.05, 5.65, mullions=1)  # back floor 2
    f.rect([-18, 12], [-18, -12], 0.12, 1.1, 0.95, 2.55, mullions=1)  # other floor 1
    f.rect([-18, 12], [-18, -12], 0.38, 1.1, 0.95, 2.55, mullions=1)  # other floor 1
    f.rect([-18, 12], [-18, -12], 0.62, 1.1, 0.95, 2.55, mullions=1)  # other floor 1
    f.rect([-18, 12], [-18, -12], 0.88, 1.1, 0.95, 2.55, mullions=1)  # other floor 1
    f.rect([-18, 12], [-18, -12], 0.12, 1.1, 4.05, 5.65, mullions=1)  # other floor 2
    f.rect([-18, 12], [-18, -12], 0.38, 1.1, 4.05, 5.65, mullions=1)  # other floor 2
    f.rect([-18, 12], [-18, -12], 0.62, 1.1, 4.05, 5.65, mullions=1)  # other floor 2
    f.rect([-18, 12], [-18, -12], 0.88, 1.1, 4.05, 5.65, mullions=1)  # other floor 2
    f.door([-18, -12], [18, -12], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-18, -12], [18, -12], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-18, 18, -12, 12, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2 stories; Overture h6.0, eave 6.2 ridge 9.2.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Footprint merged/estate-scale, fit low; sun gallery simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
