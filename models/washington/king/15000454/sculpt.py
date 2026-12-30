#!/usr/bin/env python3
"""Masonic Temple-Auburn (15000454), Auburn — individual manual sculpt.
Evidence read/seen: S7: 2-story Italian Renaissance Masonic temple, white glazed terra cotta street facades, brick masonry, flat roof, full basement; Photos not digitized — text-only.
Footprint: Overture 2026-12-16.0 GERS 0b02af6e-c0b3-4b7d-8a24-43dd52bd5564, plan 32.0x22.1 m, fill 0.95, azimuth 178.9 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 9 m, total 10.5 m. 2 tall stories; Overture h7.5 eave 9 total 10.5.
Gaps: Text-only."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'0b02af6e-c0b3-4b7d-8a24-43dd52bd5564','version':2,
  'outline':[[-122.2255514,47.3071633],[-122.2252671,47.3071753],[-122.2252828,47.307456],[-122.2255676,47.3074444],[-122.2255514,47.3071633]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '15000454', '0b02af6e-c0b3-4b7d-8a24-43dd52bd5564', 'Masonic Temple-Auburn'
WALL, ROOF, ACCENT = (0.92, 0.9, 0.85, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 9, 10.5

def build():
    f = Frame(GERS, 178.9)  # u along principal facade azimuth, v depth
    f.walls_rect(-15.97, 15.99, -11.06, 11.04, 9)  # main mass 32.0x22.1 m
    f.flat_roof(-15.97, 15.99, -11.06, 11.04, 9.12)
    f.gable_roof(-4.99, 5.01, -13.56, -11.06, 7, 8.4, axis="y", over=0.25)  # porch roof
    f.column(-4.69, -13.26, 0, 6.6, r=0.14)  # porch column
    f.column(-1.56, -13.26, 0, 6.6, r=0.14)  # porch column
    f.column(1.58, -13.26, 0, 6.6, r=0.14)  # porch column
    f.column(4.71, -13.26, 0, 6.6, r=0.14)  # porch column
    f.arch([-15.97, -11.06], [15.99, -11.06], 0.07, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-15.97, -11.06], [15.99, -11.06], 0.21, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-15.97, -11.06], [15.99, -11.06], 0.36, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-15.97, -11.06], [15.99, -11.06], 0.5, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-15.97, -11.06], [15.99, -11.06], 0.64, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-15.97, -11.06], [15.99, -11.06], 0.79, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-15.97, -11.06], [15.99, -11.06], 0.93, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-15.97, -11.06], [15.99, -11.06], 0.07, 1.7, 5.45, 8.45)  # front floor 2
    f.arch([-15.97, -11.06], [15.99, -11.06], 0.21, 1.7, 5.45, 8.45)  # front floor 2
    f.arch([-15.97, -11.06], [15.99, -11.06], 0.36, 1.7, 5.45, 8.45)  # front floor 2
    f.arch([-15.97, -11.06], [15.99, -11.06], 0.5, 1.7, 5.45, 8.45)  # front floor 2
    f.arch([-15.97, -11.06], [15.99, -11.06], 0.64, 1.7, 5.45, 8.45)  # front floor 2
    f.arch([-15.97, -11.06], [15.99, -11.06], 0.79, 1.7, 5.45, 8.45)  # front floor 2
    f.arch([-15.97, -11.06], [15.99, -11.06], 0.93, 1.7, 5.45, 8.45)  # front floor 2
    f.arch([15.99, -11.06], [15.99, 11.04], 0.1, 1.7, 0.95, 3.95)  # side floor 1
    f.arch([15.99, -11.06], [15.99, 11.04], 0.3, 1.7, 0.95, 3.95)  # side floor 1
    f.arch([15.99, -11.06], [15.99, 11.04], 0.5, 1.7, 0.95, 3.95)  # side floor 1
    f.arch([15.99, -11.06], [15.99, 11.04], 0.7, 1.7, 0.95, 3.95)  # side floor 1
    f.arch([15.99, -11.06], [15.99, 11.04], 0.9, 1.7, 0.95, 3.95)  # side floor 1
    f.arch([15.99, -11.06], [15.99, 11.04], 0.1, 1.7, 5.45, 8.45)  # side floor 2
    f.arch([15.99, -11.06], [15.99, 11.04], 0.3, 1.7, 5.45, 8.45)  # side floor 2
    f.arch([15.99, -11.06], [15.99, 11.04], 0.5, 1.7, 5.45, 8.45)  # side floor 2
    f.arch([15.99, -11.06], [15.99, 11.04], 0.7, 1.7, 5.45, 8.45)  # side floor 2
    f.arch([15.99, -11.06], [15.99, 11.04], 0.9, 1.7, 5.45, 8.45)  # side floor 2
    f.arch([15.99, 11.04], [-15.97, 11.04], 0.08, 1.7, 0.95, 3.95)  # back floor 1
    f.arch([15.99, 11.04], [-15.97, 11.04], 0.25, 1.7, 0.95, 3.95)  # back floor 1
    f.arch([15.99, 11.04], [-15.97, 11.04], 0.42, 1.7, 0.95, 3.95)  # back floor 1
    f.arch([15.99, 11.04], [-15.97, 11.04], 0.58, 1.7, 0.95, 3.95)  # back floor 1
    f.arch([15.99, 11.04], [-15.97, 11.04], 0.75, 1.7, 0.95, 3.95)  # back floor 1
    f.arch([15.99, 11.04], [-15.97, 11.04], 0.92, 1.7, 0.95, 3.95)  # back floor 1
    f.arch([15.99, 11.04], [-15.97, 11.04], 0.08, 1.7, 5.45, 8.45)  # back floor 2
    f.arch([15.99, 11.04], [-15.97, 11.04], 0.25, 1.7, 5.45, 8.45)  # back floor 2
    f.arch([15.99, 11.04], [-15.97, 11.04], 0.42, 1.7, 5.45, 8.45)  # back floor 2
    f.arch([15.99, 11.04], [-15.97, 11.04], 0.58, 1.7, 5.45, 8.45)  # back floor 2
    f.arch([15.99, 11.04], [-15.97, 11.04], 0.75, 1.7, 5.45, 8.45)  # back floor 2
    f.arch([15.99, 11.04], [-15.97, 11.04], 0.92, 1.7, 5.45, 8.45)  # back floor 2
    f.arch([-15.97, 11.04], [-15.97, -11.06], 0.1, 1.7, 0.95, 3.95)  # other floor 1
    f.arch([-15.97, 11.04], [-15.97, -11.06], 0.3, 1.7, 0.95, 3.95)  # other floor 1
    f.arch([-15.97, 11.04], [-15.97, -11.06], 0.5, 1.7, 0.95, 3.95)  # other floor 1
    f.arch([-15.97, 11.04], [-15.97, -11.06], 0.7, 1.7, 0.95, 3.95)  # other floor 1
    f.arch([-15.97, 11.04], [-15.97, -11.06], 0.9, 1.7, 0.95, 3.95)  # other floor 1
    f.arch([-15.97, 11.04], [-15.97, -11.06], 0.1, 1.7, 5.45, 8.45)  # other floor 2
    f.arch([-15.97, 11.04], [-15.97, -11.06], 0.3, 1.7, 5.45, 8.45)  # other floor 2
    f.arch([-15.97, 11.04], [-15.97, -11.06], 0.5, 1.7, 5.45, 8.45)  # other floor 2
    f.arch([-15.97, 11.04], [-15.97, -11.06], 0.7, 1.7, 5.45, 8.45)  # other floor 2
    f.arch([-15.97, 11.04], [-15.97, -11.06], 0.9, 1.7, 5.45, 8.45)  # other floor 2
    f.door([-15.97, -11.06], [15.99, -11.06], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-15.97, -11.06], [15.99, -11.06], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-15.97, 15.99, -11.06, 11.04, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-16.15, 16.17, -11.24, 11.22, 9, mat="trim", h0=8.3)  # cornice band
    f.box("wall", -15.97, 15.99, -11.06, -10.76, 9, 10.5)  # parapet front
    f.box("wall", -15.97, 15.99, 10.74, 11.04, 9, 10.5)  # parapet back
    f.box("wall", -15.97, -15.67, -11.06, 11.04, 9, 10.5)  # parapet side
    f.box("wall", 15.69, 15.99, -11.06, 11.04, 9, 10.5)  # parapet side
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('stone')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '2 tall stories; Overture h7.5 eave 9 total 10.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
