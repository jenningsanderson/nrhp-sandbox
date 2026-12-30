#!/usr/bin/env python3
"""Pioneer Hall (70000645), Seattle — individual manual sculpt.
Evidence read/seen: S7: 2-story late Victorian brick masonry hall; Photo p1 viewed narrow brick facade arched ground openings, cornice. Footprint long thin 34.7x10.5.
Footprint: Overture 2026-12-16.0 GERS 3973aa0f-0493-4d85-960d-3143d7e6b28d, plan 34.7x10.5 m, fill 1.0, azimuth 90.2 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 10 m, total 12 m. 2 tall stories; Overture h14.6 eave 10 total 12.
Gaps: Hall interior omitted."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'3973aa0f-0493-4d85-960d-3143d7e6b28d','version':1,
  'outline':[[-122.2765437,47.6346483],[-122.2770068,47.6346496],[-122.2770074,47.6345549],[-122.2765443,47.6345535],[-122.2765437,47.6346483]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '70000645', '3973aa0f-0493-4d85-960d-3143d7e6b28d', 'Pioneer Hall'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 10, 12

def build():
    f = Frame(GERS, 90.2)  # u along principal facade azimuth, v depth
    f.walls_rect(-17.37, 17.37, -5.25, 5.25, 10)  # main mass 34.7x10.5 m
    f.gable_roof(-17.37, 17.37, -5.25, 5.25, 10, 12, axis="x", over=0.35)
    f.walls_rect(-5, 5, -5.85, -2.75, 10)  # front gable projection
    f.gable_roof(-5, 5, -5.85, -2.75, 10, 13, axis="y", over=0.3)
    f.arch([-17.37, -5.25], [17.37, -5.25], 0.06, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-17.37, -5.25], [17.37, -5.25], 0.17, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-17.37, -5.25], [17.37, -5.25], 0.28, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-17.37, -5.25], [17.37, -5.25], 0.39, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-17.37, -5.25], [17.37, -5.25], 0.5, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-17.37, -5.25], [17.37, -5.25], 0.61, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-17.37, -5.25], [17.37, -5.25], 0.72, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-17.37, -5.25], [17.37, -5.25], 0.83, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-17.37, -5.25], [17.37, -5.25], 0.94, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-17.37, -5.25], [17.37, -5.25], 0.06, 1.6, 5.95, 9.45)  # front floor 2
    f.arch([-17.37, -5.25], [17.37, -5.25], 0.17, 1.6, 5.95, 9.45)  # front floor 2
    f.arch([-17.37, -5.25], [17.37, -5.25], 0.28, 1.6, 5.95, 9.45)  # front floor 2
    f.arch([-17.37, -5.25], [17.37, -5.25], 0.39, 1.6, 5.95, 9.45)  # front floor 2
    f.arch([-17.37, -5.25], [17.37, -5.25], 0.5, 1.6, 5.95, 9.45)  # front floor 2
    f.arch([-17.37, -5.25], [17.37, -5.25], 0.61, 1.6, 5.95, 9.45)  # front floor 2
    f.arch([-17.37, -5.25], [17.37, -5.25], 0.72, 1.6, 5.95, 9.45)  # front floor 2
    f.arch([-17.37, -5.25], [17.37, -5.25], 0.83, 1.6, 5.95, 9.45)  # front floor 2
    f.arch([-17.37, -5.25], [17.37, -5.25], 0.94, 1.6, 5.95, 9.45)  # front floor 2
    f.arch([17.37, -5.25], [17.37, 5.25], 0.17, 1.6, 0.95, 4.45)  # side floor 1
    f.arch([17.37, -5.25], [17.37, 5.25], 0.5, 1.6, 0.95, 4.45)  # side floor 1
    f.arch([17.37, -5.25], [17.37, 5.25], 0.83, 1.6, 0.95, 4.45)  # side floor 1
    f.arch([17.37, -5.25], [17.37, 5.25], 0.17, 1.6, 5.95, 9.45)  # side floor 2
    f.arch([17.37, -5.25], [17.37, 5.25], 0.5, 1.6, 5.95, 9.45)  # side floor 2
    f.arch([17.37, -5.25], [17.37, 5.25], 0.83, 1.6, 5.95, 9.45)  # side floor 2
    f.arch([17.37, 5.25], [-17.37, 5.25], 0.06, 1.6, 0.95, 4.45)  # back floor 1
    f.arch([17.37, 5.25], [-17.37, 5.25], 0.19, 1.6, 0.95, 4.45)  # back floor 1
    f.arch([17.37, 5.25], [-17.37, 5.25], 0.31, 1.6, 0.95, 4.45)  # back floor 1
    f.arch([17.37, 5.25], [-17.37, 5.25], 0.44, 1.6, 0.95, 4.45)  # back floor 1
    f.arch([17.37, 5.25], [-17.37, 5.25], 0.56, 1.6, 0.95, 4.45)  # back floor 1
    f.arch([17.37, 5.25], [-17.37, 5.25], 0.69, 1.6, 0.95, 4.45)  # back floor 1
    f.arch([17.37, 5.25], [-17.37, 5.25], 0.81, 1.6, 0.95, 4.45)  # back floor 1
    f.arch([17.37, 5.25], [-17.37, 5.25], 0.94, 1.6, 0.95, 4.45)  # back floor 1
    f.arch([17.37, 5.25], [-17.37, 5.25], 0.06, 1.6, 5.95, 9.45)  # back floor 2
    f.arch([17.37, 5.25], [-17.37, 5.25], 0.19, 1.6, 5.95, 9.45)  # back floor 2
    f.arch([17.37, 5.25], [-17.37, 5.25], 0.31, 1.6, 5.95, 9.45)  # back floor 2
    f.arch([17.37, 5.25], [-17.37, 5.25], 0.44, 1.6, 5.95, 9.45)  # back floor 2
    f.arch([17.37, 5.25], [-17.37, 5.25], 0.56, 1.6, 5.95, 9.45)  # back floor 2
    f.arch([17.37, 5.25], [-17.37, 5.25], 0.69, 1.6, 5.95, 9.45)  # back floor 2
    f.arch([17.37, 5.25], [-17.37, 5.25], 0.81, 1.6, 5.95, 9.45)  # back floor 2
    f.arch([17.37, 5.25], [-17.37, 5.25], 0.94, 1.6, 5.95, 9.45)  # back floor 2
    f.arch([-17.37, 5.25], [-17.37, -5.25], 0.17, 1.6, 0.95, 4.45)  # other floor 1
    f.arch([-17.37, 5.25], [-17.37, -5.25], 0.5, 1.6, 0.95, 4.45)  # other floor 1
    f.arch([-17.37, 5.25], [-17.37, -5.25], 0.83, 1.6, 0.95, 4.45)  # other floor 1
    f.arch([-17.37, 5.25], [-17.37, -5.25], 0.17, 1.6, 5.95, 9.45)  # other floor 2
    f.arch([-17.37, 5.25], [-17.37, -5.25], 0.5, 1.6, 5.95, 9.45)  # other floor 2
    f.arch([-17.37, 5.25], [-17.37, -5.25], 0.83, 1.6, 5.95, 9.45)  # other floor 2
    f.door([-17.37, -5.25], [17.37, -5.25], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-17.37, -5.25], [17.37, -5.25], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-17.37, 17.37, -5.25, 5.25, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2 tall stories; Overture h14.6 eave 10 total 12.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Hall interior omitted.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
