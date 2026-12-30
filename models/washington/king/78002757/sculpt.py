#!/usr/bin/env python3
"""Hollywood Farm (78002757), Woodinville — individual manual sculpt.
Evidence read/seen: S7: Hollywood Farm manor house, dairy farm complex with silos/barns excluded; Photo p1 viewed: 2-story white house, low hip/gable roof, central porch/stairs.
Footprint: Overture 2026-12-16.0 GERS 802eaa8a-6a3b-4241-a998-d2e9c534f991, plan 35.1x26.9 m, fill 0.49, azimuth 87.6 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 6.5 m, total 9 m. 2 stories; Overture h5.5 low eave 6.5 ridge 9.
Gaps: Farm outbuildings/silos excluded."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'802eaa8a-6a3b-4241-a998-d2e9c534f991','version':2,
  'outline':[[-122.15117,47.7298615],[-122.1514057,47.729695],[-122.1513222,47.7296415],[-122.151169,47.7297497],[-122.1511143,47.7297147],[-122.1511265,47.7297061],[-122.1511122,47.729697],[-122.1511343,47.7296814],[-122.1510586,47.7296328],[-122.1510419,47.7296446],[-122.1510282,47.7296358],[-122.1509446,47.7296949],[-122.1509608,47.7297053],[-122.1509385,47.729721],[-122.1509748,47.7297443],[-122.1509462,47.7297645],[-122.1510082,47.7298042],[-122.1511189,47.729875],[-122.1511532,47.7298508],[-122.15117,47.7298615]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '78002757', '802eaa8a-6a3b-4241-a998-d2e9c534f991', 'Hollywood Farm'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.44, 0.4, 0.34, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 6.5, 9

def build():
    f = Frame(GERS, 87.6)  # u along principal facade azimuth, v depth
    f.walls_rect(-18.44, 6.11, -6.51, 12.35, 6.5)  # main mass 24.6x18.9 m
    f.hip_roof(-18.44, 6.11, -6.51, 12.35, 6.5, 9, 6.03, over=0.35)
    f.hip_roof(-11.16, -1.16, -9.11, -6.51, 3.8, 4.9, 0.78, over=0.25)  # porch roof
    f.column(-10.86, -8.81, 0, 3.4, r=0.14)  # porch column
    f.column(-7.73, -8.81, 0, 3.4, r=0.14)  # porch column
    f.column(-4.59, -8.81, 0, 3.4, r=0.14)  # porch column
    f.column(-1.46, -8.81, 0, 3.4, r=0.14)  # porch column
    f.chimney(-13.53, 4.81, 5, 9.8, w=0.85)
    f.chimney(1.2, 4.81, 5, 9.8, w=0.85)
    f.rect([-18.44, -6.51], [6.11, -6.51], 0.07, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-18.44, -6.51], [6.11, -6.51], 0.21, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-18.44, -6.51], [6.11, -6.51], 0.36, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-18.44, -6.51], [6.11, -6.51], 0.64, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-18.44, -6.51], [6.11, -6.51], 0.79, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-18.44, -6.51], [6.11, -6.51], 0.93, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-18.44, -6.51], [6.11, -6.51], 0.07, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-18.44, -6.51], [6.11, -6.51], 0.21, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-18.44, -6.51], [6.11, -6.51], 0.36, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-18.44, -6.51], [6.11, -6.51], 0.5, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-18.44, -6.51], [6.11, -6.51], 0.64, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-18.44, -6.51], [6.11, -6.51], 0.79, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-18.44, -6.51], [6.11, -6.51], 0.93, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([6.11, -6.51], [6.11, 12.35], 0.12, 1.1, 0.95, 2.7, mullions=1)  # side floor 1
    f.rect([6.11, -6.51], [6.11, 12.35], 0.38, 1.1, 0.95, 2.7, mullions=1)  # side floor 1
    f.rect([6.11, -6.51], [6.11, 12.35], 0.62, 1.1, 0.95, 2.7, mullions=1)  # side floor 1
    f.rect([6.11, -6.51], [6.11, 12.35], 0.88, 1.1, 0.95, 2.7, mullions=1)  # side floor 1
    f.rect([6.11, -6.51], [6.11, 12.35], 0.12, 1.1, 4.2, 5.95, mullions=1)  # side floor 2
    f.rect([6.11, -6.51], [6.11, 12.35], 0.38, 1.1, 4.2, 5.95, mullions=1)  # side floor 2
    f.rect([6.11, -6.51], [6.11, 12.35], 0.62, 1.1, 4.2, 5.95, mullions=1)  # side floor 2
    f.rect([6.11, -6.51], [6.11, 12.35], 0.88, 1.1, 4.2, 5.95, mullions=1)  # side floor 2
    f.rect([6.11, 12.35], [-18.44, 12.35], 0.08, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([6.11, 12.35], [-18.44, 12.35], 0.25, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([6.11, 12.35], [-18.44, 12.35], 0.42, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([6.11, 12.35], [-18.44, 12.35], 0.58, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([6.11, 12.35], [-18.44, 12.35], 0.75, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([6.11, 12.35], [-18.44, 12.35], 0.92, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([6.11, 12.35], [-18.44, 12.35], 0.08, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([6.11, 12.35], [-18.44, 12.35], 0.25, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([6.11, 12.35], [-18.44, 12.35], 0.42, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([6.11, 12.35], [-18.44, 12.35], 0.58, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([6.11, 12.35], [-18.44, 12.35], 0.75, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([6.11, 12.35], [-18.44, 12.35], 0.92, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([-18.44, 12.35], [-18.44, -6.51], 0.12, 1.1, 0.95, 2.7, mullions=1)  # other floor 1
    f.rect([-18.44, 12.35], [-18.44, -6.51], 0.38, 1.1, 0.95, 2.7, mullions=1)  # other floor 1
    f.rect([-18.44, 12.35], [-18.44, -6.51], 0.62, 1.1, 0.95, 2.7, mullions=1)  # other floor 1
    f.rect([-18.44, 12.35], [-18.44, -6.51], 0.88, 1.1, 0.95, 2.7, mullions=1)  # other floor 1
    f.rect([-18.44, 12.35], [-18.44, -6.51], 0.12, 1.1, 4.2, 5.95, mullions=1)  # other floor 2
    f.rect([-18.44, 12.35], [-18.44, -6.51], 0.38, 1.1, 4.2, 5.95, mullions=1)  # other floor 2
    f.rect([-18.44, 12.35], [-18.44, -6.51], 0.62, 1.1, 4.2, 5.95, mullions=1)  # other floor 2
    f.rect([-18.44, 12.35], [-18.44, -6.51], 0.88, 1.1, 4.2, 5.95, mullions=1)  # other floor 2
    f.door([-18.44, -6.51], [6.11, -6.51], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-18.44, -6.51], [6.11, -6.51], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-18.44, 6.11, -6.51, 12.35, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2 stories; Overture h5.5 low eave 6.5 ridge 9.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Farm outbuildings/silos excluded.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
