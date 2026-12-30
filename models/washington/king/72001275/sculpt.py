#!/usr/bin/env python3
"""Park Department, Division of Playgrounds (72001275), Seattle — individual manual sculpt.
Evidence read/seen: S7: 2.5-story frame ex-fire station, purple/buff brick lower, stucco half-timber upper; Photo p1 viewed gabled Tudor block.
Footprint: Overture 2026-12-16.0 GERS 9bc9b59a-7c46-4359-bbae-04caacb59e32, plan 29.7x28.0 m, fill 0.53, azimuth 177.5 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 9 m, total 13 m. 2.5 stories; Overture h13.9 eave 9 ridge 13.
Gaps: Half-timber simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'9bc9b59a-7c46-4359-bbae-04caacb59e32','version':3,
  'outline':[[-122.3221807,47.6038219],[-122.3219952,47.6039038],[-122.3221472,47.6040612],[-122.3223724,47.6039617],[-122.3223105,47.6038976],[-122.3223239,47.6038916],[-122.3222354,47.6038001],[-122.3222265,47.6038041],[-122.3222128,47.6037899],[-122.3221686,47.6038094],[-122.3221807,47.6038219]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '72001275', '9bc9b59a-7c46-4359-bbae-04caacb59e32', 'Park Department, Division of Playgrounds'
WALL, ROOF, ACCENT = (0.72, 0.6, 0.5, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 9, 13

def build():
    f = Frame(GERS, 177.5)  # u along principal facade azimuth, v depth
    f.walls_rect(-16.38, 5.27, -7.4, 12.99, 9)  # main mass 21.7x20.4 m
    f.gable_roof(-16.38, 5.27, -7.4, 12.99, 9, 13, axis="x", over=0.35)
    f.walls_rect(-10.06, -1.06, -7.4, 12.99, 9)  # cross-gable wing
    f.gable_roof(-10.06, -1.06, -7.4, 12.99, 9, 13.5, axis="y", over=0.3)
    f.walls_rect(-16.22, -12.22, -5.32, -1.32, 15)  # tower
    f.hip_roof(-16.22, -12.22, -5.32, -1.32, 15, 17, 1.9, over=0.3)
    f.chimney(0.94, 6.87, 7.5, 14, w=0.85)
    f.arch([-16.38, -7.4], [5.27, -7.4], 0.08, 2.17, 0.1, 2.7)  # ground arch front
    f.arch([-16.38, -7.4], [5.27, -7.4], 0.25, 2.17, 0.1, 2.7)  # ground arch front
    f.arch([-16.38, -7.4], [5.27, -7.4], 0.42, 2.17, 0.1, 2.7)  # ground arch front
    f.arch([-16.38, -7.4], [5.27, -7.4], 0.58, 2.17, 0.1, 2.7)  # ground arch front
    f.arch([-16.38, -7.4], [5.27, -7.4], 0.75, 2.17, 0.1, 2.7)  # ground arch front
    f.arch([-16.38, -7.4], [5.27, -7.4], 0.92, 2.17, 0.1, 2.7)  # ground arch front
    f.rect([-16.38, -7.4], [5.27, -7.4], 0.08, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-16.38, -7.4], [5.27, -7.4], 0.25, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-16.38, -7.4], [5.27, -7.4], 0.42, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-16.38, -7.4], [5.27, -7.4], 0.58, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-16.38, -7.4], [5.27, -7.4], 0.75, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-16.38, -7.4], [5.27, -7.4], 0.92, 1.1, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-16.38, -7.4], [5.27, -7.4], 0.08, 1.1, 6.95, 8.45, mullions=1)  # front floor 3
    f.rect([-16.38, -7.4], [5.27, -7.4], 0.25, 1.1, 6.95, 8.45, mullions=1)  # front floor 3
    f.rect([-16.38, -7.4], [5.27, -7.4], 0.42, 1.1, 6.95, 8.45, mullions=1)  # front floor 3
    f.rect([-16.38, -7.4], [5.27, -7.4], 0.58, 1.1, 6.95, 8.45, mullions=1)  # front floor 3
    f.rect([-16.38, -7.4], [5.27, -7.4], 0.75, 1.1, 6.95, 8.45, mullions=1)  # front floor 3
    f.rect([-16.38, -7.4], [5.27, -7.4], 0.92, 1.1, 6.95, 8.45, mullions=1)  # front floor 3
    f.rect([5.27, -7.4], [5.27, 12.99], 0.1, 1.1, 0.95, 2.45, mullions=1)  # side floor 1
    f.rect([5.27, -7.4], [5.27, 12.99], 0.3, 1.1, 0.95, 2.45, mullions=1)  # side floor 1
    f.rect([5.27, -7.4], [5.27, 12.99], 0.5, 1.1, 0.95, 2.45, mullions=1)  # side floor 1
    f.rect([5.27, -7.4], [5.27, 12.99], 0.7, 1.1, 0.95, 2.45, mullions=1)  # side floor 1
    f.rect([5.27, -7.4], [5.27, 12.99], 0.9, 1.1, 0.95, 2.45, mullions=1)  # side floor 1
    f.rect([5.27, -7.4], [5.27, 12.99], 0.1, 1.1, 3.95, 5.45, mullions=1)  # side floor 2
    f.rect([5.27, -7.4], [5.27, 12.99], 0.3, 1.1, 3.95, 5.45, mullions=1)  # side floor 2
    f.rect([5.27, -7.4], [5.27, 12.99], 0.5, 1.1, 3.95, 5.45, mullions=1)  # side floor 2
    f.rect([5.27, -7.4], [5.27, 12.99], 0.7, 1.1, 3.95, 5.45, mullions=1)  # side floor 2
    f.rect([5.27, -7.4], [5.27, 12.99], 0.9, 1.1, 3.95, 5.45, mullions=1)  # side floor 2
    f.rect([5.27, -7.4], [5.27, 12.99], 0.1, 1.1, 6.95, 8.45, mullions=1)  # side floor 3
    f.rect([5.27, -7.4], [5.27, 12.99], 0.3, 1.1, 6.95, 8.45, mullions=1)  # side floor 3
    f.rect([5.27, -7.4], [5.27, 12.99], 0.5, 1.1, 6.95, 8.45, mullions=1)  # side floor 3
    f.rect([5.27, -7.4], [5.27, 12.99], 0.7, 1.1, 6.95, 8.45, mullions=1)  # side floor 3
    f.rect([5.27, -7.4], [5.27, 12.99], 0.9, 1.1, 6.95, 8.45, mullions=1)  # side floor 3
    f.rect([5.27, 12.99], [-16.38, 12.99], 0.1, 1.1, 0.95, 2.45, mullions=1)  # back floor 1
    f.rect([5.27, 12.99], [-16.38, 12.99], 0.3, 1.1, 0.95, 2.45, mullions=1)  # back floor 1
    f.rect([5.27, 12.99], [-16.38, 12.99], 0.5, 1.1, 0.95, 2.45, mullions=1)  # back floor 1
    f.rect([5.27, 12.99], [-16.38, 12.99], 0.7, 1.1, 0.95, 2.45, mullions=1)  # back floor 1
    f.rect([5.27, 12.99], [-16.38, 12.99], 0.9, 1.1, 0.95, 2.45, mullions=1)  # back floor 1
    f.rect([5.27, 12.99], [-16.38, 12.99], 0.1, 1.1, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([5.27, 12.99], [-16.38, 12.99], 0.3, 1.1, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([5.27, 12.99], [-16.38, 12.99], 0.5, 1.1, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([5.27, 12.99], [-16.38, 12.99], 0.7, 1.1, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([5.27, 12.99], [-16.38, 12.99], 0.9, 1.1, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([5.27, 12.99], [-16.38, 12.99], 0.1, 1.1, 6.95, 8.45, mullions=1)  # back floor 3
    f.rect([5.27, 12.99], [-16.38, 12.99], 0.3, 1.1, 6.95, 8.45, mullions=1)  # back floor 3
    f.rect([5.27, 12.99], [-16.38, 12.99], 0.5, 1.1, 6.95, 8.45, mullions=1)  # back floor 3
    f.rect([5.27, 12.99], [-16.38, 12.99], 0.7, 1.1, 6.95, 8.45, mullions=1)  # back floor 3
    f.rect([5.27, 12.99], [-16.38, 12.99], 0.9, 1.1, 6.95, 8.45, mullions=1)  # back floor 3
    f.rect([-16.38, 12.99], [-16.38, -7.4], 0.1, 1.1, 0.95, 2.45, mullions=1)  # other floor 1
    f.rect([-16.38, 12.99], [-16.38, -7.4], 0.3, 1.1, 0.95, 2.45, mullions=1)  # other floor 1
    f.rect([-16.38, 12.99], [-16.38, -7.4], 0.5, 1.1, 0.95, 2.45, mullions=1)  # other floor 1
    f.rect([-16.38, 12.99], [-16.38, -7.4], 0.7, 1.1, 0.95, 2.45, mullions=1)  # other floor 1
    f.rect([-16.38, 12.99], [-16.38, -7.4], 0.9, 1.1, 0.95, 2.45, mullions=1)  # other floor 1
    f.rect([-16.38, 12.99], [-16.38, -7.4], 0.1, 1.1, 3.95, 5.45, mullions=1)  # other floor 2
    f.rect([-16.38, 12.99], [-16.38, -7.4], 0.3, 1.1, 3.95, 5.45, mullions=1)  # other floor 2
    f.rect([-16.38, 12.99], [-16.38, -7.4], 0.5, 1.1, 3.95, 5.45, mullions=1)  # other floor 2
    f.rect([-16.38, 12.99], [-16.38, -7.4], 0.7, 1.1, 3.95, 5.45, mullions=1)  # other floor 2
    f.rect([-16.38, 12.99], [-16.38, -7.4], 0.9, 1.1, 3.95, 5.45, mullions=1)  # other floor 2
    f.rect([-16.38, 12.99], [-16.38, -7.4], 0.1, 1.1, 6.95, 8.45, mullions=1)  # other floor 3
    f.rect([-16.38, 12.99], [-16.38, -7.4], 0.3, 1.1, 6.95, 8.45, mullions=1)  # other floor 3
    f.rect([-16.38, 12.99], [-16.38, -7.4], 0.5, 1.1, 6.95, 8.45, mullions=1)  # other floor 3
    f.rect([-16.38, 12.99], [-16.38, -7.4], 0.7, 1.1, 6.95, 8.45, mullions=1)  # other floor 3
    f.rect([-16.38, 12.99], [-16.38, -7.4], 0.9, 1.1, 6.95, 8.45, mullions=1)  # other floor 3
    f.door([-16.38, -7.4], [5.27, -7.4], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-16.38, -7.4], [5.27, -7.4], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-16.38, 5.27, -7.4, 12.99, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2.5 stories; Overture h13.9 eave 9 ridge 13.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Half-timber simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
