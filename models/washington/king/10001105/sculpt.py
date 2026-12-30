#!/usr/bin/env python3
"""First Methodist Episcopal Church (10001105), Seattle — individual manual sculpt.
Evidence read/seen: S7: Beaux Arts Classicism brick/terra-cotta church (First Methodist, now in F5 Tower site); Photos not digitized. Matched footprint is F5 Tower h201, church form from text identity centred on anchor, footprint fit low.
Footprint: Overture 2026-12-16.0 GERS 20305455-758c-4cf8-8e13-96b0ea742f8d, plan 52.8x53.5 m, fill 0.52, azimuth 3.0 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 16 m, total 26 m. Church eave 16 dome 26 assumed; Overture h201 rejected.
Gaps: Text-only; footprint is modern tower, fit low; dome/columns inferred Beaux Arts."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'20305455-758c-4cf8-8e13-96b0ea742f8d','version':2,
  'outline':[[-122.3312812,47.6053214],[-122.3314185,47.6052651],[-122.3313763,47.6052183],[-122.331158,47.6049765],[-122.3311511,47.6049793],[-122.3307122,47.6051593],[-122.3309728,47.605448],[-122.3310803,47.6054039],[-122.3312812,47.6053214]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '10001105', '20305455-758c-4cf8-8e13-96b0ea742f8d', 'First Methodist Episcopal Church'
WALL, ROOF, ACCENT = (0.86, 0.79, 0.67, 1), (0.4, 0.46, 0.44, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 16, 26

def build():
    f = Frame(GERS, 3.0)  # u along principal facade azimuth, v depth
    f.walls_rect(-17, 17, -15, 15, 16)  # main mass 34.0x30.0 m
    f.hip_roof(-17, 17, -15, 15, 16, 26, 9.6, over=0.35)
    f.walls_rect(-1.1, 1.1, -1.1, 1.1, 20.95, h0=16)  # cupola
    f.hip_roof(-1.1, 1.1, -1.1, 1.1, 20.95, 25, 0.9, over=0.2)
    f.gable_roof(-8, 8, -18, -15, 13, 14.4, axis="y", over=0.25)  # porch roof
    f.column(-7.7, -17.7, 0, 12.6, r=0.14)  # porch column
    f.column(-4.62, -17.7, 0, 12.6, r=0.14)  # porch column
    f.column(-1.54, -17.7, 0, 12.6, r=0.14)  # porch column
    f.column(1.54, -17.7, 0, 12.6, r=0.14)  # porch column
    f.column(4.62, -17.7, 0, 12.6, r=0.14)  # porch column
    f.column(7.7, -17.7, 0, 12.6, r=0.14)  # porch column
    f.arch([-17, -15], [17, -15], 0.1, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-17, -15], [17, -15], 0.3, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-17, -15], [17, -15], 0.5, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-17, -15], [17, -15], 0.7, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-17, -15], [17, -15], 0.9, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-17, -15], [17, -15], 0.1, 1.8, 8.95, 15.45)  # front floor 2
    f.arch([-17, -15], [17, -15], 0.3, 1.8, 8.95, 15.45)  # front floor 2
    f.arch([-17, -15], [17, -15], 0.5, 1.8, 8.95, 15.45)  # front floor 2
    f.arch([-17, -15], [17, -15], 0.7, 1.8, 8.95, 15.45)  # front floor 2
    f.arch([-17, -15], [17, -15], 0.9, 1.8, 8.95, 15.45)  # front floor 2
    f.arch([17, -15], [17, 15], 0.1, 1.8, 0.95, 7.45)  # side floor 1
    f.arch([17, -15], [17, 15], 0.3, 1.8, 0.95, 7.45)  # side floor 1
    f.arch([17, -15], [17, 15], 0.5, 1.8, 0.95, 7.45)  # side floor 1
    f.arch([17, -15], [17, 15], 0.7, 1.8, 0.95, 7.45)  # side floor 1
    f.arch([17, -15], [17, 15], 0.9, 1.8, 0.95, 7.45)  # side floor 1
    f.arch([17, -15], [17, 15], 0.1, 1.8, 8.95, 15.45)  # side floor 2
    f.arch([17, -15], [17, 15], 0.3, 1.8, 8.95, 15.45)  # side floor 2
    f.arch([17, -15], [17, 15], 0.5, 1.8, 8.95, 15.45)  # side floor 2
    f.arch([17, -15], [17, 15], 0.7, 1.8, 8.95, 15.45)  # side floor 2
    f.arch([17, -15], [17, 15], 0.9, 1.8, 8.95, 15.45)  # side floor 2
    f.arch([17, 15], [-17, 15], 0.12, 1.8, 0.95, 7.45)  # back floor 1
    f.arch([17, 15], [-17, 15], 0.38, 1.8, 0.95, 7.45)  # back floor 1
    f.arch([17, 15], [-17, 15], 0.62, 1.8, 0.95, 7.45)  # back floor 1
    f.arch([17, 15], [-17, 15], 0.88, 1.8, 0.95, 7.45)  # back floor 1
    f.arch([17, 15], [-17, 15], 0.12, 1.8, 8.95, 15.45)  # back floor 2
    f.arch([17, 15], [-17, 15], 0.38, 1.8, 8.95, 15.45)  # back floor 2
    f.arch([17, 15], [-17, 15], 0.62, 1.8, 8.95, 15.45)  # back floor 2
    f.arch([17, 15], [-17, 15], 0.88, 1.8, 8.95, 15.45)  # back floor 2
    f.arch([-17, 15], [-17, -15], 0.1, 1.8, 0.95, 7.45)  # other floor 1
    f.arch([-17, 15], [-17, -15], 0.3, 1.8, 0.95, 7.45)  # other floor 1
    f.arch([-17, 15], [-17, -15], 0.5, 1.8, 0.95, 7.45)  # other floor 1
    f.arch([-17, 15], [-17, -15], 0.7, 1.8, 0.95, 7.45)  # other floor 1
    f.arch([-17, 15], [-17, -15], 0.9, 1.8, 0.95, 7.45)  # other floor 1
    f.arch([-17, 15], [-17, -15], 0.1, 1.8, 8.95, 15.45)  # other floor 2
    f.arch([-17, 15], [-17, -15], 0.3, 1.8, 8.95, 15.45)  # other floor 2
    f.arch([-17, 15], [-17, -15], 0.5, 1.8, 8.95, 15.45)  # other floor 2
    f.arch([-17, 15], [-17, -15], 0.7, 1.8, 8.95, 15.45)  # other floor 2
    f.arch([-17, 15], [-17, -15], 0.9, 1.8, 8.95, 15.45)  # other floor 2
    f.door([-17, -15], [17, -15], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-17, -15], [17, -15], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-17, 17, -15, 15, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": 'Church eave 16 dome 26 assumed; Overture h201 rejected.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; footprint is modern tower, fit low; dome/columns inferred Beaux Arts.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
