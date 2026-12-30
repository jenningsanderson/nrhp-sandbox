#!/usr/bin/env python3
"""Sears, Joshua, Building (82004225), Kirkland — individual manual sculpt.
Evidence read/seen: S7: 2 full stories+basement red brick stretcher, cast ornamental concrete belt/frieze stone imitation, segmental arches; Photo p1 viewed triangular brick block.
Footprint: Overture 2026-12-16.0 GERS 9073a84c-b615-4832-a8fa-f99f4088bcd1, plan 30.1x20.6 m, fill 0.58, azimuth 158.1 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 10 m, total 12.1 m. 2+basement; Overture h12.1 eave 10 total 12.1.
Gaps: Triangular plan simplified to footprint."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'9073a84c-b615-4832-a8fa-f99f4088bcd1','version':1,
  'outline':[[-122.2098117,47.6806144],[-122.2097667,47.6806374],[-122.2097742,47.6808605],[-122.2099992,47.6808571],[-122.209995,47.6807324],[-122.2098117,47.6806144]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '82004225', '9073a84c-b615-4832-a8fa-f99f4088bcd1', 'Sears, Joshua, Building'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 10, 12.1

def build():
    f = Frame(GERS, 158.1)  # u along principal facade azimuth, v depth
    f.walls_rect(-12.01, 10.94, -6.61, 9.11, 10)  # main mass 22.9x15.7 m
    f.flat_roof(-12.01, 10.94, -6.61, 9.11, 10.12)
    f.arch([-12.01, -6.61], [10.94, -6.61], 0.07, 1.97, 0.1, 3.03)  # ground arch front
    f.arch([-12.01, -6.61], [10.94, -6.61], 0.21, 1.97, 0.1, 3.03)  # ground arch front
    f.arch([-12.01, -6.61], [10.94, -6.61], 0.36, 1.97, 0.1, 3.03)  # ground arch front
    f.arch([-12.01, -6.61], [10.94, -6.61], 0.5, 1.97, 0.1, 3.03)  # ground arch front
    f.arch([-12.01, -6.61], [10.94, -6.61], 0.64, 1.97, 0.1, 3.03)  # ground arch front
    f.arch([-12.01, -6.61], [10.94, -6.61], 0.79, 1.97, 0.1, 3.03)  # ground arch front
    f.arch([-12.01, -6.61], [10.94, -6.61], 0.93, 1.97, 0.1, 3.03)  # ground arch front
    f.arch([-12.01, -6.61], [10.94, -6.61], 0.07, 1.1, 4.28, 6.12)  # front floor 2
    f.arch([-12.01, -6.61], [10.94, -6.61], 0.21, 1.1, 4.28, 6.12)  # front floor 2
    f.arch([-12.01, -6.61], [10.94, -6.61], 0.36, 1.1, 4.28, 6.12)  # front floor 2
    f.arch([-12.01, -6.61], [10.94, -6.61], 0.5, 1.1, 4.28, 6.12)  # front floor 2
    f.arch([-12.01, -6.61], [10.94, -6.61], 0.64, 1.1, 4.28, 6.12)  # front floor 2
    f.arch([-12.01, -6.61], [10.94, -6.61], 0.79, 1.1, 4.28, 6.12)  # front floor 2
    f.arch([-12.01, -6.61], [10.94, -6.61], 0.93, 1.1, 4.28, 6.12)  # front floor 2
    f.arch([-12.01, -6.61], [10.94, -6.61], 0.07, 1.1, 7.62, 9.45)  # front floor 3
    f.arch([-12.01, -6.61], [10.94, -6.61], 0.21, 1.1, 7.62, 9.45)  # front floor 3
    f.arch([-12.01, -6.61], [10.94, -6.61], 0.36, 1.1, 7.62, 9.45)  # front floor 3
    f.arch([-12.01, -6.61], [10.94, -6.61], 0.5, 1.1, 7.62, 9.45)  # front floor 3
    f.arch([-12.01, -6.61], [10.94, -6.61], 0.64, 1.1, 7.62, 9.45)  # front floor 3
    f.arch([-12.01, -6.61], [10.94, -6.61], 0.79, 1.1, 7.62, 9.45)  # front floor 3
    f.arch([-12.01, -6.61], [10.94, -6.61], 0.93, 1.1, 7.62, 9.45)  # front floor 3
    f.arch([10.94, -6.61], [10.94, 9.11], 0.1, 1.1, 0.95, 2.78)  # side floor 1
    f.arch([10.94, -6.61], [10.94, 9.11], 0.3, 1.1, 0.95, 2.78)  # side floor 1
    f.arch([10.94, -6.61], [10.94, 9.11], 0.5, 1.1, 0.95, 2.78)  # side floor 1
    f.arch([10.94, -6.61], [10.94, 9.11], 0.7, 1.1, 0.95, 2.78)  # side floor 1
    f.arch([10.94, -6.61], [10.94, 9.11], 0.9, 1.1, 0.95, 2.78)  # side floor 1
    f.arch([10.94, -6.61], [10.94, 9.11], 0.1, 1.1, 4.28, 6.12)  # side floor 2
    f.arch([10.94, -6.61], [10.94, 9.11], 0.3, 1.1, 4.28, 6.12)  # side floor 2
    f.arch([10.94, -6.61], [10.94, 9.11], 0.5, 1.1, 4.28, 6.12)  # side floor 2
    f.arch([10.94, -6.61], [10.94, 9.11], 0.7, 1.1, 4.28, 6.12)  # side floor 2
    f.arch([10.94, -6.61], [10.94, 9.11], 0.9, 1.1, 4.28, 6.12)  # side floor 2
    f.arch([10.94, -6.61], [10.94, 9.11], 0.1, 1.1, 7.62, 9.45)  # side floor 3
    f.arch([10.94, -6.61], [10.94, 9.11], 0.3, 1.1, 7.62, 9.45)  # side floor 3
    f.arch([10.94, -6.61], [10.94, 9.11], 0.5, 1.1, 7.62, 9.45)  # side floor 3
    f.arch([10.94, -6.61], [10.94, 9.11], 0.7, 1.1, 7.62, 9.45)  # side floor 3
    f.arch([10.94, -6.61], [10.94, 9.11], 0.9, 1.1, 7.62, 9.45)  # side floor 3
    f.arch([10.94, 9.11], [-12.01, 9.11], 0.08, 1.1, 0.95, 2.78)  # back floor 1
    f.arch([10.94, 9.11], [-12.01, 9.11], 0.25, 1.1, 0.95, 2.78)  # back floor 1
    f.arch([10.94, 9.11], [-12.01, 9.11], 0.42, 1.1, 0.95, 2.78)  # back floor 1
    f.arch([10.94, 9.11], [-12.01, 9.11], 0.58, 1.1, 0.95, 2.78)  # back floor 1
    f.arch([10.94, 9.11], [-12.01, 9.11], 0.75, 1.1, 0.95, 2.78)  # back floor 1
    f.arch([10.94, 9.11], [-12.01, 9.11], 0.92, 1.1, 0.95, 2.78)  # back floor 1
    f.arch([10.94, 9.11], [-12.01, 9.11], 0.08, 1.1, 4.28, 6.12)  # back floor 2
    f.arch([10.94, 9.11], [-12.01, 9.11], 0.25, 1.1, 4.28, 6.12)  # back floor 2
    f.arch([10.94, 9.11], [-12.01, 9.11], 0.42, 1.1, 4.28, 6.12)  # back floor 2
    f.arch([10.94, 9.11], [-12.01, 9.11], 0.58, 1.1, 4.28, 6.12)  # back floor 2
    f.arch([10.94, 9.11], [-12.01, 9.11], 0.75, 1.1, 4.28, 6.12)  # back floor 2
    f.arch([10.94, 9.11], [-12.01, 9.11], 0.92, 1.1, 4.28, 6.12)  # back floor 2
    f.arch([10.94, 9.11], [-12.01, 9.11], 0.08, 1.1, 7.62, 9.45)  # back floor 3
    f.arch([10.94, 9.11], [-12.01, 9.11], 0.25, 1.1, 7.62, 9.45)  # back floor 3
    f.arch([10.94, 9.11], [-12.01, 9.11], 0.42, 1.1, 7.62, 9.45)  # back floor 3
    f.arch([10.94, 9.11], [-12.01, 9.11], 0.58, 1.1, 7.62, 9.45)  # back floor 3
    f.arch([10.94, 9.11], [-12.01, 9.11], 0.75, 1.1, 7.62, 9.45)  # back floor 3
    f.arch([10.94, 9.11], [-12.01, 9.11], 0.92, 1.1, 7.62, 9.45)  # back floor 3
    f.arch([-12.01, 9.11], [-12.01, -6.61], 0.1, 1.1, 0.95, 2.78)  # other floor 1
    f.arch([-12.01, 9.11], [-12.01, -6.61], 0.3, 1.1, 0.95, 2.78)  # other floor 1
    f.arch([-12.01, 9.11], [-12.01, -6.61], 0.5, 1.1, 0.95, 2.78)  # other floor 1
    f.arch([-12.01, 9.11], [-12.01, -6.61], 0.7, 1.1, 0.95, 2.78)  # other floor 1
    f.arch([-12.01, 9.11], [-12.01, -6.61], 0.9, 1.1, 0.95, 2.78)  # other floor 1
    f.arch([-12.01, 9.11], [-12.01, -6.61], 0.1, 1.1, 4.28, 6.12)  # other floor 2
    f.arch([-12.01, 9.11], [-12.01, -6.61], 0.3, 1.1, 4.28, 6.12)  # other floor 2
    f.arch([-12.01, 9.11], [-12.01, -6.61], 0.5, 1.1, 4.28, 6.12)  # other floor 2
    f.arch([-12.01, 9.11], [-12.01, -6.61], 0.7, 1.1, 4.28, 6.12)  # other floor 2
    f.arch([-12.01, 9.11], [-12.01, -6.61], 0.9, 1.1, 4.28, 6.12)  # other floor 2
    f.arch([-12.01, 9.11], [-12.01, -6.61], 0.1, 1.1, 7.62, 9.45)  # other floor 3
    f.arch([-12.01, 9.11], [-12.01, -6.61], 0.3, 1.1, 7.62, 9.45)  # other floor 3
    f.arch([-12.01, 9.11], [-12.01, -6.61], 0.5, 1.1, 7.62, 9.45)  # other floor 3
    f.arch([-12.01, 9.11], [-12.01, -6.61], 0.7, 1.1, 7.62, 9.45)  # other floor 3
    f.arch([-12.01, 9.11], [-12.01, -6.61], 0.9, 1.1, 7.62, 9.45)  # other floor 3
    f.door([-12.01, -6.61], [10.94, -6.61], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-12.01, -6.61], [10.94, -6.61], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-12.01, 10.94, -6.61, 9.11, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-12.19, 11.12, -6.79, 9.29, 10, mat="trim", h0=9.3)  # cornice band
    f.box("wall", -12.01, 10.94, -6.61, -6.31, 10, 12.1)  # parapet front
    f.box("wall", -12.01, 10.94, 8.81, 9.11, 10, 12.1)  # parapet back
    f.box("wall", -12.01, -11.71, -6.61, 9.11, 10, 12.1)  # parapet side
    f.box("wall", 10.64, 10.94, -6.61, 9.11, 10, 12.1)  # parapet side
    f.walls_rect(-12.11, 11.04, -6.71, 9.21, 4.18, mat="trim", h0=4)  # belt course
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
             "heightNote": '2+basement; Overture h12.1 eave 10 total 12.1.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Triangular plan simplified to footprint.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
