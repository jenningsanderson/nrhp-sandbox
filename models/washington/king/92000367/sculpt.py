#!/usr/bin/env python3
"""Winters, Frederick W., House (92000367), Bellevue — individual manual sculpt.
Evidence read/seen: S7: Spanish Revival stucco 2-story wood frame daylight basement central hall, 1-story conservatory south, garage; Photo p1 viewed stucco tile house arched porch.
Footprint: Overture 2026-12-16.0 GERS d0f3fde5-b5a8-48f9-b362-c0ab1f95d2f9, plan 19.6x8.6 m, fill 0.99, azimuth 154.0 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 7.5 m, total 10 m. 2+basement; Overture h5.3 eave 7.5 ridge 10.
Gaps: Garage excluded."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'d0f3fde5-b5a8-48f9-b362-c0ab1f95d2f9','version':2,
  'outline':[[-122.1931978,47.5916791],[-122.1933013,47.5916455],[-122.1931879,47.5914867],[-122.1930844,47.5915203],[-122.1931978,47.5916791]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '92000367', 'd0f3fde5-b5a8-48f9-b362-c0ab1f95d2f9', 'Winters, Frederick W., House'
WALL, ROOF, ACCENT = (0.88, 0.82, 0.7, 1), (0.62, 0.36, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 7.5, 10

def build():
    f = Frame(GERS, 154.0)  # u along principal facade azimuth, v depth
    f.walls_rect(-9.79, 9.79, -4.33, 4.33, 7.5)  # main mass 19.6x8.7 m
    f.hip_roof(-9.79, 9.79, -4.33, 4.33, 7.5, 10, 2.77, over=0.35)
    f.hip_roof(-7.44, 1.56, -7.33, -4.33, 4.5, 5.6, 0.9, over=0.25)  # porch roof
    f.column(-7.14, -7.03, 0, 4.1, r=0.14)  # porch column
    f.column(-4.34, -7.03, 0, 4.1, r=0.14)  # porch column
    f.column(-1.54, -7.03, 0, 4.1, r=0.14)  # porch column
    f.column(1.26, -7.03, 0, 4.1, r=0.14)  # porch column
    f.walls_rect(4.35, 9.35, -4.23, 0.77, 9)  # tower
    f.hip_roof(4.35, 9.35, -4.23, 0.77, 9, 12, 2.4, over=0.3)
    f.chimney(1.96, 1.3, 6, 11, w=0.85)
    f.arch([-9.79, -4.33], [9.79, -4.33], 0.07, 1.1, 0.95, 3.2)  # front floor 1
    f.arch([-9.79, -4.33], [9.79, -4.33], 0.21, 1.1, 0.95, 3.2)  # front floor 1
    f.arch([-9.79, -4.33], [9.79, -4.33], 0.36, 1.1, 0.95, 3.2)  # front floor 1
    f.arch([-9.79, -4.33], [9.79, -4.33], 0.64, 1.1, 0.95, 3.2)  # front floor 1
    f.arch([-9.79, -4.33], [9.79, -4.33], 0.79, 1.1, 0.95, 3.2)  # front floor 1
    f.arch([-9.79, -4.33], [9.79, -4.33], 0.93, 1.1, 0.95, 3.2)  # front floor 1
    f.arch([-9.79, -4.33], [9.79, -4.33], 0.07, 1.1, 4.7, 6.95)  # front floor 2
    f.arch([-9.79, -4.33], [9.79, -4.33], 0.21, 1.1, 4.7, 6.95)  # front floor 2
    f.arch([-9.79, -4.33], [9.79, -4.33], 0.36, 1.1, 4.7, 6.95)  # front floor 2
    f.arch([-9.79, -4.33], [9.79, -4.33], 0.5, 1.1, 4.7, 6.95)  # front floor 2
    f.arch([-9.79, -4.33], [9.79, -4.33], 0.64, 1.1, 4.7, 6.95)  # front floor 2
    f.arch([-9.79, -4.33], [9.79, -4.33], 0.79, 1.1, 4.7, 6.95)  # front floor 2
    f.arch([-9.79, -4.33], [9.79, -4.33], 0.93, 1.1, 4.7, 6.95)  # front floor 2
    f.arch([9.79, -4.33], [9.79, 4.33], 0.17, 1.1, 0.95, 3.2)  # side floor 1
    f.arch([9.79, -4.33], [9.79, 4.33], 0.5, 1.1, 0.95, 3.2)  # side floor 1
    f.arch([9.79, -4.33], [9.79, 4.33], 0.83, 1.1, 0.95, 3.2)  # side floor 1
    f.arch([9.79, -4.33], [9.79, 4.33], 0.17, 1.1, 4.7, 6.95)  # side floor 2
    f.arch([9.79, -4.33], [9.79, 4.33], 0.5, 1.1, 4.7, 6.95)  # side floor 2
    f.arch([9.79, -4.33], [9.79, 4.33], 0.83, 1.1, 4.7, 6.95)  # side floor 2
    f.arch([9.79, 4.33], [-9.79, 4.33], 0.08, 1.1, 0.95, 3.2)  # back floor 1
    f.arch([9.79, 4.33], [-9.79, 4.33], 0.25, 1.1, 0.95, 3.2)  # back floor 1
    f.arch([9.79, 4.33], [-9.79, 4.33], 0.42, 1.1, 0.95, 3.2)  # back floor 1
    f.arch([9.79, 4.33], [-9.79, 4.33], 0.58, 1.1, 0.95, 3.2)  # back floor 1
    f.arch([9.79, 4.33], [-9.79, 4.33], 0.75, 1.1, 0.95, 3.2)  # back floor 1
    f.arch([9.79, 4.33], [-9.79, 4.33], 0.92, 1.1, 0.95, 3.2)  # back floor 1
    f.arch([9.79, 4.33], [-9.79, 4.33], 0.08, 1.1, 4.7, 6.95)  # back floor 2
    f.arch([9.79, 4.33], [-9.79, 4.33], 0.25, 1.1, 4.7, 6.95)  # back floor 2
    f.arch([9.79, 4.33], [-9.79, 4.33], 0.42, 1.1, 4.7, 6.95)  # back floor 2
    f.arch([9.79, 4.33], [-9.79, 4.33], 0.58, 1.1, 4.7, 6.95)  # back floor 2
    f.arch([9.79, 4.33], [-9.79, 4.33], 0.75, 1.1, 4.7, 6.95)  # back floor 2
    f.arch([9.79, 4.33], [-9.79, 4.33], 0.92, 1.1, 4.7, 6.95)  # back floor 2
    f.arch([-9.79, 4.33], [-9.79, -4.33], 0.17, 1.1, 0.95, 3.2)  # other floor 1
    f.arch([-9.79, 4.33], [-9.79, -4.33], 0.5, 1.1, 0.95, 3.2)  # other floor 1
    f.arch([-9.79, 4.33], [-9.79, -4.33], 0.83, 1.1, 0.95, 3.2)  # other floor 1
    f.arch([-9.79, 4.33], [-9.79, -4.33], 0.17, 1.1, 4.7, 6.95)  # other floor 2
    f.arch([-9.79, 4.33], [-9.79, -4.33], 0.5, 1.1, 4.7, 6.95)  # other floor 2
    f.arch([-9.79, 4.33], [-9.79, -4.33], 0.83, 1.1, 4.7, 6.95)  # other floor 2
    f.door([-9.79, -4.33], [9.79, -4.33], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-9.79, -4.33], [9.79, -4.33], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-9.79, 9.79, -4.33, 4.33, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2+basement; Overture h5.3 eave 7.5 ridge 10.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Garage excluded.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
