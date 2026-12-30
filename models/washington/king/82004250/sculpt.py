#!/usr/bin/env python3
"""Seattle Public Library (82004250), Seattle — individual manual sculpt.
Evidence read/seen: S7: Carnegie Queen Anne rectangular gable slate roof brick parapet gable ends broad stair; Photo p1 viewed steep gable brick library.
Footprint: Overture 2026-12-16.0 GERS f25ebcff-cd0d-4f23-8246-b0270daccf30, plan 28.9x22.9 m, fill 0.7, azimuth 103.8 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 6 m, total 11 m. 1 story+basement; Overture h13.4 eave 6 ridge 11.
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
 {'gersId':'f25ebcff-cd0d-4f23-8246-b0270daccf30','version':2,
  'outline':[[-122.362837,47.6338922],[-122.362921,47.6338927],[-122.3629215,47.6338565],[-122.362923,47.6337372],[-122.362751,47.6337362],[-122.3625818,47.6337351],[-122.3625806,47.6337694],[-122.3625797,47.6338937],[-122.3626615,47.6338942],[-122.3626614,47.633906],[-122.3628368,47.633907],[-122.362837,47.6338922]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '82004250', 'f25ebcff-cd0d-4f23-8246-b0270daccf30', 'Seattle Public Library'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.3, 0.33, 0.36, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 6, 11

def build():
    f = Frame(GERS, 103.8)  # u along principal facade azimuth, v depth
    f.walls_rect(-11.5, 12.65, -12.06, 7.14, 6)  # main mass 24.2x19.2 m
    f.gable_roof(-11.5, 12.65, -12.06, 7.14, 6, 11, axis="x", over=0.35)
    f.walls_rect(-2.43, 3.57, -12.66, -9.56, 6)  # front gable projection
    f.gable_roof(-2.43, 3.57, -12.66, -9.56, 6, 11.5, axis="y", over=0.3)
    f.gable_roof(-3.43, 4.57, -15.06, -12.06, 5, 6.4, axis="y", over=0.25)  # porch roof
    f.column(-3.13, -14.76, 0, 4.6, r=0.14)  # porch column
    f.column(0.57, -14.76, 0, 4.6, r=0.14)  # porch column
    f.column(4.27, -14.76, 0, 4.6, r=0.14)  # porch column
    f.arch([-11.5, -12.06], [12.65, -12.06], 0.07, 1.5, 0.95, 2.45)  # front floor 1
    f.arch([-11.5, -12.06], [12.65, -12.06], 0.21, 1.5, 0.95, 2.45)  # front floor 1
    f.arch([-11.5, -12.06], [12.65, -12.06], 0.36, 1.5, 0.95, 2.45)  # front floor 1
    f.arch([-11.5, -12.06], [12.65, -12.06], 0.64, 1.5, 0.95, 2.45)  # front floor 1
    f.arch([-11.5, -12.06], [12.65, -12.06], 0.79, 1.5, 0.95, 2.45)  # front floor 1
    f.arch([-11.5, -12.06], [12.65, -12.06], 0.93, 1.5, 0.95, 2.45)  # front floor 1
    f.arch([-11.5, -12.06], [12.65, -12.06], 0.07, 1.5, 3.95, 5.45)  # front floor 2
    f.arch([-11.5, -12.06], [12.65, -12.06], 0.21, 1.5, 3.95, 5.45)  # front floor 2
    f.arch([-11.5, -12.06], [12.65, -12.06], 0.36, 1.5, 3.95, 5.45)  # front floor 2
    f.arch([-11.5, -12.06], [12.65, -12.06], 0.5, 1.5, 3.95, 5.45)  # front floor 2
    f.arch([-11.5, -12.06], [12.65, -12.06], 0.64, 1.5, 3.95, 5.45)  # front floor 2
    f.arch([-11.5, -12.06], [12.65, -12.06], 0.79, 1.5, 3.95, 5.45)  # front floor 2
    f.arch([-11.5, -12.06], [12.65, -12.06], 0.93, 1.5, 3.95, 5.45)  # front floor 2
    f.arch([12.65, -12.06], [12.65, 7.14], 0.1, 1.5, 0.95, 2.45)  # side floor 1
    f.arch([12.65, -12.06], [12.65, 7.14], 0.3, 1.5, 0.95, 2.45)  # side floor 1
    f.arch([12.65, -12.06], [12.65, 7.14], 0.5, 1.5, 0.95, 2.45)  # side floor 1
    f.arch([12.65, -12.06], [12.65, 7.14], 0.7, 1.5, 0.95, 2.45)  # side floor 1
    f.arch([12.65, -12.06], [12.65, 7.14], 0.9, 1.5, 0.95, 2.45)  # side floor 1
    f.arch([12.65, -12.06], [12.65, 7.14], 0.1, 1.5, 3.95, 5.45)  # side floor 2
    f.arch([12.65, -12.06], [12.65, 7.14], 0.3, 1.5, 3.95, 5.45)  # side floor 2
    f.arch([12.65, -12.06], [12.65, 7.14], 0.5, 1.5, 3.95, 5.45)  # side floor 2
    f.arch([12.65, -12.06], [12.65, 7.14], 0.7, 1.5, 3.95, 5.45)  # side floor 2
    f.arch([12.65, -12.06], [12.65, 7.14], 0.9, 1.5, 3.95, 5.45)  # side floor 2
    f.arch([12.65, 7.14], [-11.5, 7.14], 0.08, 1.5, 0.95, 2.45)  # back floor 1
    f.arch([12.65, 7.14], [-11.5, 7.14], 0.25, 1.5, 0.95, 2.45)  # back floor 1
    f.arch([12.65, 7.14], [-11.5, 7.14], 0.42, 1.5, 0.95, 2.45)  # back floor 1
    f.arch([12.65, 7.14], [-11.5, 7.14], 0.58, 1.5, 0.95, 2.45)  # back floor 1
    f.arch([12.65, 7.14], [-11.5, 7.14], 0.75, 1.5, 0.95, 2.45)  # back floor 1
    f.arch([12.65, 7.14], [-11.5, 7.14], 0.92, 1.5, 0.95, 2.45)  # back floor 1
    f.arch([12.65, 7.14], [-11.5, 7.14], 0.08, 1.5, 3.95, 5.45)  # back floor 2
    f.arch([12.65, 7.14], [-11.5, 7.14], 0.25, 1.5, 3.95, 5.45)  # back floor 2
    f.arch([12.65, 7.14], [-11.5, 7.14], 0.42, 1.5, 3.95, 5.45)  # back floor 2
    f.arch([12.65, 7.14], [-11.5, 7.14], 0.58, 1.5, 3.95, 5.45)  # back floor 2
    f.arch([12.65, 7.14], [-11.5, 7.14], 0.75, 1.5, 3.95, 5.45)  # back floor 2
    f.arch([12.65, 7.14], [-11.5, 7.14], 0.92, 1.5, 3.95, 5.45)  # back floor 2
    f.arch([-11.5, 7.14], [-11.5, -12.06], 0.1, 1.5, 0.95, 2.45)  # other floor 1
    f.arch([-11.5, 7.14], [-11.5, -12.06], 0.3, 1.5, 0.95, 2.45)  # other floor 1
    f.arch([-11.5, 7.14], [-11.5, -12.06], 0.5, 1.5, 0.95, 2.45)  # other floor 1
    f.arch([-11.5, 7.14], [-11.5, -12.06], 0.7, 1.5, 0.95, 2.45)  # other floor 1
    f.arch([-11.5, 7.14], [-11.5, -12.06], 0.9, 1.5, 0.95, 2.45)  # other floor 1
    f.arch([-11.5, 7.14], [-11.5, -12.06], 0.1, 1.5, 3.95, 5.45)  # other floor 2
    f.arch([-11.5, 7.14], [-11.5, -12.06], 0.3, 1.5, 3.95, 5.45)  # other floor 2
    f.arch([-11.5, 7.14], [-11.5, -12.06], 0.5, 1.5, 3.95, 5.45)  # other floor 2
    f.arch([-11.5, 7.14], [-11.5, -12.06], 0.7, 1.5, 3.95, 5.45)  # other floor 2
    f.arch([-11.5, 7.14], [-11.5, -12.06], 0.9, 1.5, 3.95, 5.45)  # other floor 2
    f.door([-11.5, -12.06], [12.65, -12.06], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-11.5, -12.06], [12.65, -12.06], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-11.5, 12.65, -12.06, 7.14, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1 story+basement; Overture h13.4 eave 6 ridge 11.'}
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
