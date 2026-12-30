#!/usr/bin/env python3
"""Faust--Ryan House (94000405), Bothell — individual manual sculpt.
Evidence read/seen: S7: stucco/brick/stone Craftsman, pitched gable wide open eaves, exposed rafters, knee-brace porch, arches; Photo p1 viewed: front gable, arched entry porch, arched windows.
Footprint: Overture 2026-12-16.0 GERS ab015ddf-ad47-4649-af95-266eacf18e43, plan 26.4x16.9 m, fill 0.58, azimuth 13.2 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 4.6 m, total 7.8 m. 1.5 stories; Overture h4.6 low, eave 4.6 ridge 7.8.
Gaps: Match provisional low score; rafter detail omitted."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'ab015ddf-ad47-4649-af95-266eacf18e43','version':1,
  'outline':[[-122.2000238,47.7635206],[-122.2000269,47.7635946],[-122.199985,47.7635954],[-122.1999886,47.7636783],[-122.2001396,47.7636753],[-122.2001329,47.7635171],[-122.2001712,47.7635164],[-122.2001688,47.7634616],[-122.1999803,47.7634653],[-122.1999827,47.7635214],[-122.2000238,47.7635206]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '94000405', 'ab015ddf-ad47-4649-af95-266eacf18e43', 'Faust--Ryan House'
WALL, ROOF, ACCENT = (0.88, 0.82, 0.7, 1), (0.44, 0.4, 0.34, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 4.6, 7.8

def build():
    f = Frame(GERS, 13.2)  # u along principal facade azimuth, v depth
    f.walls_rect(-8.72, 11.38, -6.04, 6.83, 4.6)  # main mass 20.1x12.9 m
    f.gable_roof(-8.72, 11.38, -6.04, 6.83, 4.6, 7.8, axis="y", over=0.35)
    f.gable_roof(-3.17, 5.83, -8.44, -6.04, 3.8, 5.2, axis="y", over=0.25)  # porch roof
    f.column(-2.87, -8.14, 0, 3.4, r=0.14)  # porch column
    f.column(5.53, -8.14, 0, 3.4, r=0.14)  # porch column
    f.chimney(7.36, 2.97, 3.1, 8.4, w=0.85)
    f.walls_rect(0.63, 2.03, -4.53, -2.93, 6.1, h0=4.2)  # dormer
    f.gable_roof(0.63, 2.03, -4.53, -2.93, 6.1, 6.9, axis="y", over=0.15)
    f.rect([0.63, -4.53], [2.03, -4.53], 0.5, 0.8, 4.7, 5.9)
    f.arch([-8.72, -6.04], [11.38, -6.04], 0.12, 1.1, 0.7, 1.75)  # front floor 1
    f.arch([-8.72, -6.04], [11.38, -6.04], 0.88, 1.1, 0.7, 1.75)  # front floor 1
    f.arch([-8.72, -6.04], [11.38, -6.04], 0.12, 1.1, 3, 4.05)  # front floor 2
    f.arch([-8.72, -6.04], [11.38, -6.04], 0.38, 1.1, 3, 4.05)  # front floor 2
    f.arch([-8.72, -6.04], [11.38, -6.04], 0.62, 1.1, 3, 4.05)  # front floor 2
    f.arch([-8.72, -6.04], [11.38, -6.04], 0.88, 1.1, 3, 4.05)  # front floor 2
    f.arch([11.38, -6.04], [11.38, 6.83], 0.12, 1.1, 0.7, 1.75)  # side floor 1
    f.arch([11.38, -6.04], [11.38, 6.83], 0.38, 1.1, 0.7, 1.75)  # side floor 1
    f.arch([11.38, -6.04], [11.38, 6.83], 0.62, 1.1, 0.7, 1.75)  # side floor 1
    f.arch([11.38, -6.04], [11.38, 6.83], 0.88, 1.1, 0.7, 1.75)  # side floor 1
    f.arch([11.38, -6.04], [11.38, 6.83], 0.12, 1.1, 3, 4.05)  # side floor 2
    f.arch([11.38, -6.04], [11.38, 6.83], 0.38, 1.1, 3, 4.05)  # side floor 2
    f.arch([11.38, -6.04], [11.38, 6.83], 0.62, 1.1, 3, 4.05)  # side floor 2
    f.arch([11.38, -6.04], [11.38, 6.83], 0.88, 1.1, 3, 4.05)  # side floor 2
    f.arch([11.38, 6.83], [-8.72, 6.83], 0.17, 1.1, 0.7, 1.75)  # back floor 1
    f.arch([11.38, 6.83], [-8.72, 6.83], 0.5, 1.1, 0.7, 1.75)  # back floor 1
    f.arch([11.38, 6.83], [-8.72, 6.83], 0.83, 1.1, 0.7, 1.75)  # back floor 1
    f.arch([11.38, 6.83], [-8.72, 6.83], 0.17, 1.1, 3, 4.05)  # back floor 2
    f.arch([11.38, 6.83], [-8.72, 6.83], 0.5, 1.1, 3, 4.05)  # back floor 2
    f.arch([11.38, 6.83], [-8.72, 6.83], 0.83, 1.1, 3, 4.05)  # back floor 2
    f.arch([-8.72, 6.83], [-8.72, -6.04], 0.12, 1.1, 0.7, 1.75)  # other floor 1
    f.arch([-8.72, 6.83], [-8.72, -6.04], 0.38, 1.1, 0.7, 1.75)  # other floor 1
    f.arch([-8.72, 6.83], [-8.72, -6.04], 0.62, 1.1, 0.7, 1.75)  # other floor 1
    f.arch([-8.72, 6.83], [-8.72, -6.04], 0.88, 1.1, 0.7, 1.75)  # other floor 1
    f.arch([-8.72, 6.83], [-8.72, -6.04], 0.12, 1.1, 3, 4.05)  # other floor 2
    f.arch([-8.72, 6.83], [-8.72, -6.04], 0.38, 1.1, 3, 4.05)  # other floor 2
    f.arch([-8.72, 6.83], [-8.72, -6.04], 0.62, 1.1, 3, 4.05)  # other floor 2
    f.arch([-8.72, 6.83], [-8.72, -6.04], 0.88, 1.1, 3, 4.05)  # other floor 2
    f.door([-8.72, -6.04], [11.38, -6.04], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-8.72, -6.04], [11.38, -6.04], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-8.72, 11.38, -6.04, 6.83, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1.5 stories; Overture h4.6 low, eave 4.6 ridge 7.8.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Match provisional low score; rafter detail omitted.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
