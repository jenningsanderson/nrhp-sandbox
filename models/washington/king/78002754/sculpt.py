#!/usr/bin/env python3
"""Nippon Kan (78002754), Seattle — individual manual sculpt.
Evidence read/seen: S7: 3.5-story brick theatre/hotel, theatre 60x80ft 20ft ceiling hanamichi, large round-arched theatre windows, storefronts; Photo p1 viewed Astor Hotel brick block.
Footprint: Overture 2026-12-16.0 GERS 0b1a8561-c0f3-492c-8021-d5c07f9494f2, plan 37.7x21.8 m, fill 0.84, azimuth 85.0 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 16 m, total 18 m. 3.5 stories; Overture h22.7/floors4 slope eave 16 total 18.
Gaps: Theatre interior omitted."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'0b1a8561-c0f3-492c-8021-d5c07f9494f2','version':3,
  'outline':[[-122.3256779,47.6009662],[-122.3251937,47.6009673],[-122.3251946,47.6011215],[-122.3251946,47.6011284],[-122.3252822,47.6011282],[-122.3252823,47.6011554],[-122.3253196,47.6011553],[-122.3253499,47.6011553],[-122.3253498,47.6011417],[-122.3255914,47.6011412],[-122.3255914,47.6011285],[-122.3256788,47.6011283],[-122.3256779,47.6009662]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '78002754', '0b1a8561-c0f3-492c-8021-d5c07f9494f2', 'Nippon Kan'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 16, 18

def build():
    f = Frame(GERS, 85.0)  # u along principal facade azimuth, v depth
    f.walls_rect(-21.17, 13.38, -16.08, 3.86, 16)  # main mass 34.6x19.9 m
    f.flat_roof(-21.17, 13.38, -16.08, 3.86, 16.12)
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.06, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.19, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.31, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.44, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.56, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.69, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.81, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.94, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.06, 1.6, 4.95, 7.45)  # front floor 2
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.19, 1.6, 4.95, 7.45)  # front floor 2
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.31, 1.6, 4.95, 7.45)  # front floor 2
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.44, 1.6, 4.95, 7.45)  # front floor 2
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.56, 1.6, 4.95, 7.45)  # front floor 2
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.69, 1.6, 4.95, 7.45)  # front floor 2
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.81, 1.6, 4.95, 7.45)  # front floor 2
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.94, 1.6, 4.95, 7.45)  # front floor 2
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.06, 1.6, 8.95, 11.45)  # front floor 3
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.19, 1.6, 8.95, 11.45)  # front floor 3
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.31, 1.6, 8.95, 11.45)  # front floor 3
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.44, 1.6, 8.95, 11.45)  # front floor 3
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.56, 1.6, 8.95, 11.45)  # front floor 3
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.69, 1.6, 8.95, 11.45)  # front floor 3
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.81, 1.6, 8.95, 11.45)  # front floor 3
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.94, 1.6, 8.95, 11.45)  # front floor 3
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.06, 1.6, 12.95, 15.45)  # front floor 4
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.19, 1.6, 12.95, 15.45)  # front floor 4
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.31, 1.6, 12.95, 15.45)  # front floor 4
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.44, 1.6, 12.95, 15.45)  # front floor 4
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.56, 1.6, 12.95, 15.45)  # front floor 4
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.69, 1.6, 12.95, 15.45)  # front floor 4
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.81, 1.6, 12.95, 15.45)  # front floor 4
    f.arch([-21.17, -16.08], [13.38, -16.08], 0.94, 1.6, 12.95, 15.45)  # front floor 4
    f.arch([13.38, -16.08], [13.38, 3.86], 0.1, 1.6, 0.95, 3.45)  # side floor 1
    f.arch([13.38, -16.08], [13.38, 3.86], 0.3, 1.6, 0.95, 3.45)  # side floor 1
    f.arch([13.38, -16.08], [13.38, 3.86], 0.5, 1.6, 0.95, 3.45)  # side floor 1
    f.arch([13.38, -16.08], [13.38, 3.86], 0.7, 1.6, 0.95, 3.45)  # side floor 1
    f.arch([13.38, -16.08], [13.38, 3.86], 0.9, 1.6, 0.95, 3.45)  # side floor 1
    f.arch([13.38, -16.08], [13.38, 3.86], 0.1, 1.6, 4.95, 7.45)  # side floor 2
    f.arch([13.38, -16.08], [13.38, 3.86], 0.3, 1.6, 4.95, 7.45)  # side floor 2
    f.arch([13.38, -16.08], [13.38, 3.86], 0.5, 1.6, 4.95, 7.45)  # side floor 2
    f.arch([13.38, -16.08], [13.38, 3.86], 0.7, 1.6, 4.95, 7.45)  # side floor 2
    f.arch([13.38, -16.08], [13.38, 3.86], 0.9, 1.6, 4.95, 7.45)  # side floor 2
    f.arch([13.38, -16.08], [13.38, 3.86], 0.1, 1.6, 8.95, 11.45)  # side floor 3
    f.arch([13.38, -16.08], [13.38, 3.86], 0.3, 1.6, 8.95, 11.45)  # side floor 3
    f.arch([13.38, -16.08], [13.38, 3.86], 0.5, 1.6, 8.95, 11.45)  # side floor 3
    f.arch([13.38, -16.08], [13.38, 3.86], 0.7, 1.6, 8.95, 11.45)  # side floor 3
    f.arch([13.38, -16.08], [13.38, 3.86], 0.9, 1.6, 8.95, 11.45)  # side floor 3
    f.arch([13.38, -16.08], [13.38, 3.86], 0.1, 1.6, 12.95, 15.45)  # side floor 4
    f.arch([13.38, -16.08], [13.38, 3.86], 0.3, 1.6, 12.95, 15.45)  # side floor 4
    f.arch([13.38, -16.08], [13.38, 3.86], 0.5, 1.6, 12.95, 15.45)  # side floor 4
    f.arch([13.38, -16.08], [13.38, 3.86], 0.7, 1.6, 12.95, 15.45)  # side floor 4
    f.arch([13.38, -16.08], [13.38, 3.86], 0.9, 1.6, 12.95, 15.45)  # side floor 4
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.07, 1.6, 0.95, 3.45)  # back floor 1
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.21, 1.6, 0.95, 3.45)  # back floor 1
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.36, 1.6, 0.95, 3.45)  # back floor 1
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.5, 1.6, 0.95, 3.45)  # back floor 1
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.64, 1.6, 0.95, 3.45)  # back floor 1
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.79, 1.6, 0.95, 3.45)  # back floor 1
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.93, 1.6, 0.95, 3.45)  # back floor 1
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.07, 1.6, 4.95, 7.45)  # back floor 2
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.21, 1.6, 4.95, 7.45)  # back floor 2
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.36, 1.6, 4.95, 7.45)  # back floor 2
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.5, 1.6, 4.95, 7.45)  # back floor 2
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.64, 1.6, 4.95, 7.45)  # back floor 2
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.79, 1.6, 4.95, 7.45)  # back floor 2
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.93, 1.6, 4.95, 7.45)  # back floor 2
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.07, 1.6, 8.95, 11.45)  # back floor 3
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.21, 1.6, 8.95, 11.45)  # back floor 3
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.36, 1.6, 8.95, 11.45)  # back floor 3
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.5, 1.6, 8.95, 11.45)  # back floor 3
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.64, 1.6, 8.95, 11.45)  # back floor 3
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.79, 1.6, 8.95, 11.45)  # back floor 3
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.93, 1.6, 8.95, 11.45)  # back floor 3
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.07, 1.6, 12.95, 15.45)  # back floor 4
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.21, 1.6, 12.95, 15.45)  # back floor 4
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.36, 1.6, 12.95, 15.45)  # back floor 4
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.5, 1.6, 12.95, 15.45)  # back floor 4
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.64, 1.6, 12.95, 15.45)  # back floor 4
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.79, 1.6, 12.95, 15.45)  # back floor 4
    f.arch([13.38, 3.86], [-21.17, 3.86], 0.93, 1.6, 12.95, 15.45)  # back floor 4
    f.arch([-21.17, 3.86], [-21.17, -16.08], 0.1, 1.6, 0.95, 3.45)  # other floor 1
    f.arch([-21.17, 3.86], [-21.17, -16.08], 0.3, 1.6, 0.95, 3.45)  # other floor 1
    f.arch([-21.17, 3.86], [-21.17, -16.08], 0.5, 1.6, 0.95, 3.45)  # other floor 1
    f.arch([-21.17, 3.86], [-21.17, -16.08], 0.7, 1.6, 0.95, 3.45)  # other floor 1
    f.arch([-21.17, 3.86], [-21.17, -16.08], 0.9, 1.6, 0.95, 3.45)  # other floor 1
    f.arch([-21.17, 3.86], [-21.17, -16.08], 0.1, 1.6, 4.95, 7.45)  # other floor 2
    f.arch([-21.17, 3.86], [-21.17, -16.08], 0.3, 1.6, 4.95, 7.45)  # other floor 2
    f.arch([-21.17, 3.86], [-21.17, -16.08], 0.5, 1.6, 4.95, 7.45)  # other floor 2
    f.arch([-21.17, 3.86], [-21.17, -16.08], 0.7, 1.6, 4.95, 7.45)  # other floor 2
    f.arch([-21.17, 3.86], [-21.17, -16.08], 0.9, 1.6, 4.95, 7.45)  # other floor 2
    f.arch([-21.17, 3.86], [-21.17, -16.08], 0.1, 1.6, 8.95, 11.45)  # other floor 3
    f.arch([-21.17, 3.86], [-21.17, -16.08], 0.3, 1.6, 8.95, 11.45)  # other floor 3
    f.arch([-21.17, 3.86], [-21.17, -16.08], 0.5, 1.6, 8.95, 11.45)  # other floor 3
    f.arch([-21.17, 3.86], [-21.17, -16.08], 0.7, 1.6, 8.95, 11.45)  # other floor 3
    f.arch([-21.17, 3.86], [-21.17, -16.08], 0.9, 1.6, 8.95, 11.45)  # other floor 3
    f.arch([-21.17, 3.86], [-21.17, -16.08], 0.1, 1.6, 12.95, 15.45)  # other floor 4
    f.arch([-21.17, 3.86], [-21.17, -16.08], 0.3, 1.6, 12.95, 15.45)  # other floor 4
    f.arch([-21.17, 3.86], [-21.17, -16.08], 0.5, 1.6, 12.95, 15.45)  # other floor 4
    f.arch([-21.17, 3.86], [-21.17, -16.08], 0.7, 1.6, 12.95, 15.45)  # other floor 4
    f.arch([-21.17, 3.86], [-21.17, -16.08], 0.9, 1.6, 12.95, 15.45)  # other floor 4
    f.door([-21.17, -16.08], [13.38, -16.08], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-21.17, -16.08], [13.38, -16.08], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-21.17, 13.38, -16.08, 3.86, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-21.35, 13.56, -16.26, 4.04, 16, mat="trim", h0=15.4)  # cornice band
    f.box("wall", -21.17, 13.38, -16.08, -15.78, 16, 18)  # parapet front
    f.box("wall", -21.17, 13.38, 3.56, 3.86, 16, 18)  # parapet back
    f.box("wall", -21.17, -20.87, -16.08, 3.86, 16, 18)  # parapet side
    f.box("wall", 13.08, 13.38, -16.08, 3.86, 16, 18)  # parapet side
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
             "heightNote": '3.5 stories; Overture h22.7/floors4 slope eave 16 total 18.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Theatre interior omitted.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
