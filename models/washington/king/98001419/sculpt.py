#!/usr/bin/env python3
"""Issaquah Sportsmen's Club (98001419), Issaquah — individual manual sculpt.
Evidence read/seen: S7: 1-story vernacular rustic clubhouse, log siding salvaged/reused, side-gable hall phases, concrete slab; Photo p1 viewed: log cabin hall, stone chimney, gable roof.
Footprint: Overture 2026-12-16.0 GERS 035bd654-5bc1-43e0-af8a-fac0d9be075e, plan 14.0x13.1 m, fill 0.92, azimuth 90.6 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 3.4 m, total 6 m. 1 story; Overture h3.7 eave 3.4 ridge 6.
Gaps: Log detail as wood texture."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'035bd654-5bc1-43e0-af8a-fac0d9be075e','version':2,
  'outline':[[-122.0262184,47.5266319],[-122.0264026,47.5266351],[-122.0264065,47.5265339],[-122.0263667,47.5265332],[-122.0263673,47.5265171],[-122.0262639,47.5265153],[-122.0262633,47.5265314],[-122.0262223,47.5265306],[-122.0262184,47.5266319]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '98001419', '035bd654-5bc1-43e0-af8a-fac0d9be075e', "Issaquah Sportsmen's Club"
WALL, ROOF, ACCENT = (0.5, 0.4, 0.3, 1), (0.4, 0.38, 0.34, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 3.4, 6

def build():
    f = Frame(GERS, 90.6)  # u along principal facade azimuth, v depth
    f.walls_rect(-6.94, 7.09, -4.19, 8.94, 3.4)  # main mass 14.0x13.1 m
    f.gable_roof(-6.94, 7.09, -4.19, 8.94, 3.4, 6, axis="x", over=0.35)
    f.chimney(6.38, 2.38, 1.9, 7, w=1.3)
    f.gable_roof(-3.93, 4.07, -6.19, -4.19, 3, 4.4, axis="y", over=0.25)  # porch roof
    f.column(-3.63, -5.89, 0, 2.6, r=0.14)  # porch column
    f.column(3.77, -5.89, 0, 2.6, r=0.14)  # porch column
    f.rect([-6.94, -4.19], [7.09, -4.19], 0.12, 1.1, 0.95, 2.85, mullions=1)  # front floor 1
    f.rect([-6.94, -4.19], [7.09, -4.19], 0.88, 1.1, 0.95, 2.85, mullions=1)  # front floor 1
    f.rect([7.09, -4.19], [7.09, 8.94], 0.17, 1.1, 0.95, 2.85, mullions=1)  # side floor 1
    f.rect([7.09, -4.19], [7.09, 8.94], 0.5, 1.1, 0.95, 2.85, mullions=1)  # side floor 1
    f.rect([7.09, -4.19], [7.09, 8.94], 0.83, 1.1, 0.95, 2.85, mullions=1)  # side floor 1
    f.rect([7.09, 8.94], [-6.94, 8.94], 0.17, 1.1, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([7.09, 8.94], [-6.94, 8.94], 0.5, 1.1, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([7.09, 8.94], [-6.94, 8.94], 0.83, 1.1, 0.95, 2.85, mullions=1)  # back floor 1
    f.rect([-6.94, 8.94], [-6.94, -4.19], 0.17, 1.1, 0.95, 2.85, mullions=1)  # other floor 1
    f.rect([-6.94, 8.94], [-6.94, -4.19], 0.5, 1.1, 0.95, 2.85, mullions=1)  # other floor 1
    f.rect([-6.94, 8.94], [-6.94, -4.19], 0.83, 1.1, 0.95, 2.85, mullions=1)  # other floor 1
    f.door([-6.94, -4.19], [7.09, -4.19], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-6.94, -4.19], [7.09, -4.19], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-6.94, 7.09, -4.19, 8.94, 0.55, mat="trim", h0=0.0)  # base/foundation band
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('wood')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '1 story; Overture h3.7 eave 3.4 ridge 6.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Log detail as wood texture.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
