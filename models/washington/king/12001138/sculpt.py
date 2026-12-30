#!/usr/bin/env python3
"""Fourth Church of Christ, Scientist (12001138), Seattle — individual manual sculpt.
Evidence read/seen: S7: white glazed terra-cotta church, reinforced concrete, cross-gable roof steel framing, central dome; Photos not digitized — text-only. Footprint named Town Hall Seattle.
Footprint: Overture 2026-12-16.0 GERS c3b325a7-1714-4e2b-94a8-a5d1495c4ffe, plan 43.3x45.4 m, fill 0.54, azimuth 97.9 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 16 m, total 23 m. Overture h22.7/floors3, eave 16 dome 23.
Gaps: Text-only; dome simplified cupola."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'c3b325a7-1714-4e2b-94a8-a5d1495c4ffe','version':3,
  'outline':[[-122.3301714,47.6090787],[-122.330223,47.609058],[-122.3301821,47.6090116],[-122.3301197,47.6089409],[-122.3300642,47.6088779],[-122.3300094,47.6088158],[-122.329729,47.6089282],[-122.3297466,47.6089481],[-122.3296561,47.6089844],[-122.3296934,47.6090266],[-122.3297562,47.6090978],[-122.3298113,47.6091603],[-122.3298611,47.6092168],[-122.3299517,47.6091804],[-122.329963,47.6091932],[-122.3299793,47.6091867],[-122.3301728,47.6091091],[-122.3301916,47.6091016],[-122.3301714,47.6090787]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '12001138', 'c3b325a7-1714-4e2b-94a8-a5d1495c4ffe', 'Fourth Church of Christ, Scientist'
WALL, ROOF, ACCENT = (0.92, 0.9, 0.85, 1), (0.42, 0.46, 0.44, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 16, 23

def build():
    f = Frame(GERS, 97.9)  # u along principal facade azimuth, v depth
    f.walls_rect(-13.92, 17.87, -20.23, 13.16, 16)  # main mass 31.8x33.4 m
    f.gable_roof(-13.92, 17.87, -20.23, 13.16, 16, 23, axis="x", over=0.35)
    f.walls_rect(-5.02, 8.98, -20.23, 13.16, 16)  # cross-gable wing
    f.gable_roof(-5.02, 8.98, -20.23, 13.16, 16, 19, axis="y", over=0.3)
    f.walls_rect(0.88, 3.08, -4.63, -2.43, 19.3, h0=16)  # cupola
    f.hip_roof(0.88, 3.08, -4.63, -2.43, 19.3, 22, 0.9, over=0.2)
    f.gable_roof(-5.02, 8.98, -23.23, -20.23, 12, 13.4, axis="y", over=0.25)  # porch roof
    f.column(-4.72, -22.93, 0, 11.6, r=0.14)  # porch column
    f.column(-2.04, -22.93, 0, 11.6, r=0.14)  # porch column
    f.column(0.64, -22.93, 0, 11.6, r=0.14)  # porch column
    f.column(3.32, -22.93, 0, 11.6, r=0.14)  # porch column
    f.column(6, -22.93, 0, 11.6, r=0.14)  # porch column
    f.column(8.68, -22.93, 0, 11.6, r=0.14)  # porch column
    f.arch([-13.92, -20.23], [17.87, -20.23], 0.1, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-13.92, -20.23], [17.87, -20.23], 0.3, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-13.92, -20.23], [17.87, -20.23], 0.5, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-13.92, -20.23], [17.87, -20.23], 0.7, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-13.92, -20.23], [17.87, -20.23], 0.9, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-13.92, -20.23], [17.87, -20.23], 0.1, 1.8, 8.95, 15.45)  # front floor 2
    f.arch([-13.92, -20.23], [17.87, -20.23], 0.3, 1.8, 8.95, 15.45)  # front floor 2
    f.arch([-13.92, -20.23], [17.87, -20.23], 0.5, 1.8, 8.95, 15.45)  # front floor 2
    f.arch([-13.92, -20.23], [17.87, -20.23], 0.7, 1.8, 8.95, 15.45)  # front floor 2
    f.arch([-13.92, -20.23], [17.87, -20.23], 0.9, 1.8, 8.95, 15.45)  # front floor 2
    f.arch([17.87, -20.23], [17.87, 13.16], 0.1, 1.8, 0.95, 7.45)  # side floor 1
    f.arch([17.87, -20.23], [17.87, 13.16], 0.3, 1.8, 0.95, 7.45)  # side floor 1
    f.arch([17.87, -20.23], [17.87, 13.16], 0.5, 1.8, 0.95, 7.45)  # side floor 1
    f.arch([17.87, -20.23], [17.87, 13.16], 0.7, 1.8, 0.95, 7.45)  # side floor 1
    f.arch([17.87, -20.23], [17.87, 13.16], 0.9, 1.8, 0.95, 7.45)  # side floor 1
    f.arch([17.87, -20.23], [17.87, 13.16], 0.1, 1.8, 8.95, 15.45)  # side floor 2
    f.arch([17.87, -20.23], [17.87, 13.16], 0.3, 1.8, 8.95, 15.45)  # side floor 2
    f.arch([17.87, -20.23], [17.87, 13.16], 0.5, 1.8, 8.95, 15.45)  # side floor 2
    f.arch([17.87, -20.23], [17.87, 13.16], 0.7, 1.8, 8.95, 15.45)  # side floor 2
    f.arch([17.87, -20.23], [17.87, 13.16], 0.9, 1.8, 8.95, 15.45)  # side floor 2
    f.arch([17.87, 13.16], [-13.92, 13.16], 0.12, 1.8, 0.95, 7.45)  # back floor 1
    f.arch([17.87, 13.16], [-13.92, 13.16], 0.38, 1.8, 0.95, 7.45)  # back floor 1
    f.arch([17.87, 13.16], [-13.92, 13.16], 0.62, 1.8, 0.95, 7.45)  # back floor 1
    f.arch([17.87, 13.16], [-13.92, 13.16], 0.88, 1.8, 0.95, 7.45)  # back floor 1
    f.arch([17.87, 13.16], [-13.92, 13.16], 0.12, 1.8, 8.95, 15.45)  # back floor 2
    f.arch([17.87, 13.16], [-13.92, 13.16], 0.38, 1.8, 8.95, 15.45)  # back floor 2
    f.arch([17.87, 13.16], [-13.92, 13.16], 0.62, 1.8, 8.95, 15.45)  # back floor 2
    f.arch([17.87, 13.16], [-13.92, 13.16], 0.88, 1.8, 8.95, 15.45)  # back floor 2
    f.arch([-13.92, 13.16], [-13.92, -20.23], 0.1, 1.8, 0.95, 7.45)  # other floor 1
    f.arch([-13.92, 13.16], [-13.92, -20.23], 0.3, 1.8, 0.95, 7.45)  # other floor 1
    f.arch([-13.92, 13.16], [-13.92, -20.23], 0.5, 1.8, 0.95, 7.45)  # other floor 1
    f.arch([-13.92, 13.16], [-13.92, -20.23], 0.7, 1.8, 0.95, 7.45)  # other floor 1
    f.arch([-13.92, 13.16], [-13.92, -20.23], 0.9, 1.8, 0.95, 7.45)  # other floor 1
    f.arch([-13.92, 13.16], [-13.92, -20.23], 0.1, 1.8, 8.95, 15.45)  # other floor 2
    f.arch([-13.92, 13.16], [-13.92, -20.23], 0.3, 1.8, 8.95, 15.45)  # other floor 2
    f.arch([-13.92, 13.16], [-13.92, -20.23], 0.5, 1.8, 8.95, 15.45)  # other floor 2
    f.arch([-13.92, 13.16], [-13.92, -20.23], 0.7, 1.8, 8.95, 15.45)  # other floor 2
    f.arch([-13.92, 13.16], [-13.92, -20.23], 0.9, 1.8, 8.95, 15.45)  # other floor 2
    f.door([-13.92, -20.23], [17.87, -20.23], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-13.92, -20.23], [17.87, -20.23], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-13.92, 17.87, -20.23, 13.16, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": 'Overture h22.7/floors3, eave 16 dome 23.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; dome simplified cupola.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
