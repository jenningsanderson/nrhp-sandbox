#!/usr/bin/env python3
"""Seattle Public Library (82004909), Seattle — individual manual sculpt.
Evidence read/seen: S7: Carnegie Columbia 1-story brick terra-cotta trim dentilled cornice frieze quoins keystones, gable slate roof; Photo p1 viewed small.
Footprint: Overture 2026-12-16.0 GERS bb2b17e1-ae5a-4950-b425-5569b1f2589c, plan 38.6x36.0 m, fill 0.5, azimuth 4.4 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 6 m, total 9.5 m. 1+basement; Overture h8.3 eave 6 ridge 9.5.
Gaps: —"""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'bb2b17e1-ae5a-4950-b425-5569b1f2589c','version':3,
  'outline':[[-122.2868078,47.5599818],[-122.286882,47.5600746],[-122.2870294,47.5600201],[-122.2869911,47.5599727],[-122.2870293,47.5599586],[-122.2870697,47.5600085],[-122.2871846,47.559966],[-122.2871736,47.5599524],[-122.2872039,47.5599412],[-122.2871737,47.5599039],[-122.287183,47.5599005],[-122.2871055,47.5598045],[-122.2871544,47.5597864],[-122.2871138,47.5597361],[-122.2870227,47.5597698],[-122.2870283,47.5597768],[-122.2869892,47.5597912],[-122.2869841,47.5597849],[-122.286909,47.5598127],[-122.2869289,47.5598373],[-122.286911,47.5598439],[-122.28689,47.5598517],[-122.2868748,47.5598327],[-122.2867299,47.5598863],[-122.2868078,47.5599818]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '82004909', 'bb2b17e1-ae5a-4950-b425-5569b1f2589c', 'Seattle Public Library'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.3, 0.33, 0.36, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 6, 9.5

def build():
    f = Frame(GERS, 4.4)  # u along principal facade azimuth, v depth
    f.walls_rect(-11.11, 16.21, -16.09, 9.34, 6)  # main mass 27.3x25.4 m
    f.gable_roof(-11.11, 16.21, -16.09, 9.34, 6, 9.5, axis="x", over=0.35)
    f.walls_rect(-0.45, 5.55, -16.69, -13.59, 6)  # front gable projection
    f.gable_roof(-0.45, 5.55, -16.69, -13.59, 6, 10, axis="y", over=0.3)
    f.gable_roof(-1.45, 6.55, -18.69, -16.09, 5, 6.4, axis="y", over=0.25)  # porch roof
    f.column(-1.15, -18.39, 0, 4.6, r=0.14)  # porch column
    f.column(2.55, -18.39, 0, 4.6, r=0.14)  # porch column
    f.column(6.25, -18.39, 0, 4.6, r=0.14)  # porch column
    f.arch([-11.11, -16.09], [16.21, -16.09], 0.06, 1.5, 0.95, 2.45)  # front floor 1
    f.arch([-11.11, -16.09], [16.21, -16.09], 0.17, 1.5, 0.95, 2.45)  # front floor 1
    f.arch([-11.11, -16.09], [16.21, -16.09], 0.28, 1.5, 0.95, 2.45)  # front floor 1
    f.arch([-11.11, -16.09], [16.21, -16.09], 0.39, 1.5, 0.95, 2.45)  # front floor 1
    f.arch([-11.11, -16.09], [16.21, -16.09], 0.61, 1.5, 0.95, 2.45)  # front floor 1
    f.arch([-11.11, -16.09], [16.21, -16.09], 0.72, 1.5, 0.95, 2.45)  # front floor 1
    f.arch([-11.11, -16.09], [16.21, -16.09], 0.83, 1.5, 0.95, 2.45)  # front floor 1
    f.arch([-11.11, -16.09], [16.21, -16.09], 0.94, 1.5, 0.95, 2.45)  # front floor 1
    f.arch([-11.11, -16.09], [16.21, -16.09], 0.06, 1.5, 3.95, 5.45)  # front floor 2
    f.arch([-11.11, -16.09], [16.21, -16.09], 0.17, 1.5, 3.95, 5.45)  # front floor 2
    f.arch([-11.11, -16.09], [16.21, -16.09], 0.28, 1.5, 3.95, 5.45)  # front floor 2
    f.arch([-11.11, -16.09], [16.21, -16.09], 0.39, 1.5, 3.95, 5.45)  # front floor 2
    f.arch([-11.11, -16.09], [16.21, -16.09], 0.5, 1.5, 3.95, 5.45)  # front floor 2
    f.arch([-11.11, -16.09], [16.21, -16.09], 0.61, 1.5, 3.95, 5.45)  # front floor 2
    f.arch([-11.11, -16.09], [16.21, -16.09], 0.72, 1.5, 3.95, 5.45)  # front floor 2
    f.arch([-11.11, -16.09], [16.21, -16.09], 0.83, 1.5, 3.95, 5.45)  # front floor 2
    f.arch([-11.11, -16.09], [16.21, -16.09], 0.94, 1.5, 3.95, 5.45)  # front floor 2
    f.arch([16.21, -16.09], [16.21, 9.34], 0.07, 1.5, 0.95, 2.45)  # side floor 1
    f.arch([16.21, -16.09], [16.21, 9.34], 0.21, 1.5, 0.95, 2.45)  # side floor 1
    f.arch([16.21, -16.09], [16.21, 9.34], 0.36, 1.5, 0.95, 2.45)  # side floor 1
    f.arch([16.21, -16.09], [16.21, 9.34], 0.5, 1.5, 0.95, 2.45)  # side floor 1
    f.arch([16.21, -16.09], [16.21, 9.34], 0.64, 1.5, 0.95, 2.45)  # side floor 1
    f.arch([16.21, -16.09], [16.21, 9.34], 0.79, 1.5, 0.95, 2.45)  # side floor 1
    f.arch([16.21, -16.09], [16.21, 9.34], 0.93, 1.5, 0.95, 2.45)  # side floor 1
    f.arch([16.21, -16.09], [16.21, 9.34], 0.07, 1.5, 3.95, 5.45)  # side floor 2
    f.arch([16.21, -16.09], [16.21, 9.34], 0.21, 1.5, 3.95, 5.45)  # side floor 2
    f.arch([16.21, -16.09], [16.21, 9.34], 0.36, 1.5, 3.95, 5.45)  # side floor 2
    f.arch([16.21, -16.09], [16.21, 9.34], 0.5, 1.5, 3.95, 5.45)  # side floor 2
    f.arch([16.21, -16.09], [16.21, 9.34], 0.64, 1.5, 3.95, 5.45)  # side floor 2
    f.arch([16.21, -16.09], [16.21, 9.34], 0.79, 1.5, 3.95, 5.45)  # side floor 2
    f.arch([16.21, -16.09], [16.21, 9.34], 0.93, 1.5, 3.95, 5.45)  # side floor 2
    f.arch([16.21, 9.34], [-11.11, 9.34], 0.06, 1.5, 0.95, 2.45)  # back floor 1
    f.arch([16.21, 9.34], [-11.11, 9.34], 0.19, 1.5, 0.95, 2.45)  # back floor 1
    f.arch([16.21, 9.34], [-11.11, 9.34], 0.31, 1.5, 0.95, 2.45)  # back floor 1
    f.arch([16.21, 9.34], [-11.11, 9.34], 0.44, 1.5, 0.95, 2.45)  # back floor 1
    f.arch([16.21, 9.34], [-11.11, 9.34], 0.56, 1.5, 0.95, 2.45)  # back floor 1
    f.arch([16.21, 9.34], [-11.11, 9.34], 0.69, 1.5, 0.95, 2.45)  # back floor 1
    f.arch([16.21, 9.34], [-11.11, 9.34], 0.81, 1.5, 0.95, 2.45)  # back floor 1
    f.arch([16.21, 9.34], [-11.11, 9.34], 0.94, 1.5, 0.95, 2.45)  # back floor 1
    f.arch([16.21, 9.34], [-11.11, 9.34], 0.06, 1.5, 3.95, 5.45)  # back floor 2
    f.arch([16.21, 9.34], [-11.11, 9.34], 0.19, 1.5, 3.95, 5.45)  # back floor 2
    f.arch([16.21, 9.34], [-11.11, 9.34], 0.31, 1.5, 3.95, 5.45)  # back floor 2
    f.arch([16.21, 9.34], [-11.11, 9.34], 0.44, 1.5, 3.95, 5.45)  # back floor 2
    f.arch([16.21, 9.34], [-11.11, 9.34], 0.56, 1.5, 3.95, 5.45)  # back floor 2
    f.arch([16.21, 9.34], [-11.11, 9.34], 0.69, 1.5, 3.95, 5.45)  # back floor 2
    f.arch([16.21, 9.34], [-11.11, 9.34], 0.81, 1.5, 3.95, 5.45)  # back floor 2
    f.arch([16.21, 9.34], [-11.11, 9.34], 0.94, 1.5, 3.95, 5.45)  # back floor 2
    f.arch([-11.11, 9.34], [-11.11, -16.09], 0.07, 1.5, 0.95, 2.45)  # other floor 1
    f.arch([-11.11, 9.34], [-11.11, -16.09], 0.21, 1.5, 0.95, 2.45)  # other floor 1
    f.arch([-11.11, 9.34], [-11.11, -16.09], 0.36, 1.5, 0.95, 2.45)  # other floor 1
    f.arch([-11.11, 9.34], [-11.11, -16.09], 0.5, 1.5, 0.95, 2.45)  # other floor 1
    f.arch([-11.11, 9.34], [-11.11, -16.09], 0.64, 1.5, 0.95, 2.45)  # other floor 1
    f.arch([-11.11, 9.34], [-11.11, -16.09], 0.79, 1.5, 0.95, 2.45)  # other floor 1
    f.arch([-11.11, 9.34], [-11.11, -16.09], 0.93, 1.5, 0.95, 2.45)  # other floor 1
    f.arch([-11.11, 9.34], [-11.11, -16.09], 0.07, 1.5, 3.95, 5.45)  # other floor 2
    f.arch([-11.11, 9.34], [-11.11, -16.09], 0.21, 1.5, 3.95, 5.45)  # other floor 2
    f.arch([-11.11, 9.34], [-11.11, -16.09], 0.36, 1.5, 3.95, 5.45)  # other floor 2
    f.arch([-11.11, 9.34], [-11.11, -16.09], 0.5, 1.5, 3.95, 5.45)  # other floor 2
    f.arch([-11.11, 9.34], [-11.11, -16.09], 0.64, 1.5, 3.95, 5.45)  # other floor 2
    f.arch([-11.11, 9.34], [-11.11, -16.09], 0.79, 1.5, 3.95, 5.45)  # other floor 2
    f.arch([-11.11, 9.34], [-11.11, -16.09], 0.93, 1.5, 3.95, 5.45)  # other floor 2
    f.door([-11.11, -16.09], [16.21, -16.09], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-11.11, -16.09], [16.21, -16.09], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-11.11, 16.21, -16.09, 9.34, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1+basement; Overture h8.3 eave 6 ridge 9.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": '—'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
