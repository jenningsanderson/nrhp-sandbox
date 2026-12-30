#!/usr/bin/env python3
"""Keewaydin Clubhouse (05000923), Mercer Island — individual manual sculpt.
Evidence read/seen: S7: 1922 Colonial Revival 1-story wood-frame weatherboard clubhouse; Photo p1 viewed: hip-roof pavilion wings, entry porch.
Footprint: Overture 2026-12-16.0 GERS ae75d76c-92f3-405a-9232-12fc031b816e, plan 29.2x22.1 m, fill 0.75, azimuth 138.8 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 4.2 m, total 7.5 m. 1 story; Overture h6.3 eave 4.2 ridge 7.5.
Gaps: Match provisional dist 203m name matches."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'ae75d76c-92f3-405a-9232-12fc031b816e','version':2,
  'outline':[[-122.2429473,47.5937053],[-122.2429473,47.5936565],[-122.2429152,47.5936312],[-122.2429447,47.5936167],[-122.24295,47.5935642],[-122.2429044,47.5935299],[-122.2428293,47.5935208],[-122.2427891,47.5935425],[-122.2427596,47.5935154],[-122.2426818,47.5935154],[-122.2425772,47.5935769],[-122.2427784,47.5937343],[-122.242891,47.5937415],[-122.2429473,47.5937053]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '05000923', 'ae75d76c-92f3-405a-9232-12fc031b816e', 'Keewaydin Clubhouse'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 4.2, 7.5

def build():
    f = Frame(GERS, 138.8)  # u along principal facade azimuth, v depth
    f.walls_rect(-12.03, 13.27, -7.64, 11.48, 4.2)  # main mass 25.3x19.1 m
    f.hip_roof(-12.03, 13.27, -7.64, 11.48, 4.2, 7.5, 6.12, over=0.35)
    f.hip_roof(-8.44, -0.44, -10.24, -7.64, 3.8, 4.9, 0.78, over=0.25)  # porch roof
    f.column(-8.14, -9.94, 0, 3.4, r=0.14)  # porch column
    f.column(-5.67, -9.94, 0, 3.4, r=0.14)  # porch column
    f.column(-3.21, -9.94, 0, 3.4, r=0.14)  # porch column
    f.column(-0.74, -9.94, 0, 3.4, r=0.14)  # porch column
    f.chimney(8.21, 3.83, 2.7, 8.4, w=0.85)
    f.rect([-12.03, -7.64], [13.27, -7.64], 0.07, 1.5, 0.95, 3.65, mullions=1)  # front floor 1
    f.rect([-12.03, -7.64], [13.27, -7.64], 0.21, 1.5, 0.95, 3.65, mullions=1)  # front floor 1
    f.rect([-12.03, -7.64], [13.27, -7.64], 0.36, 1.5, 0.95, 3.65, mullions=1)  # front floor 1
    f.rect([-12.03, -7.64], [13.27, -7.64], 0.64, 1.5, 0.95, 3.65, mullions=1)  # front floor 1
    f.rect([-12.03, -7.64], [13.27, -7.64], 0.79, 1.5, 0.95, 3.65, mullions=1)  # front floor 1
    f.rect([-12.03, -7.64], [13.27, -7.64], 0.93, 1.5, 0.95, 3.65, mullions=1)  # front floor 1
    f.rect([13.27, -7.64], [13.27, 11.48], 0.1, 1.5, 0.95, 3.65, mullions=1)  # side floor 1
    f.rect([13.27, -7.64], [13.27, 11.48], 0.3, 1.5, 0.95, 3.65, mullions=1)  # side floor 1
    f.rect([13.27, -7.64], [13.27, 11.48], 0.5, 1.5, 0.95, 3.65, mullions=1)  # side floor 1
    f.rect([13.27, -7.64], [13.27, 11.48], 0.7, 1.5, 0.95, 3.65, mullions=1)  # side floor 1
    f.rect([13.27, -7.64], [13.27, 11.48], 0.9, 1.5, 0.95, 3.65, mullions=1)  # side floor 1
    f.rect([13.27, 11.48], [-12.03, 11.48], 0.08, 1.5, 0.95, 3.65, mullions=1)  # back floor 1
    f.rect([13.27, 11.48], [-12.03, 11.48], 0.25, 1.5, 0.95, 3.65, mullions=1)  # back floor 1
    f.rect([13.27, 11.48], [-12.03, 11.48], 0.42, 1.5, 0.95, 3.65, mullions=1)  # back floor 1
    f.rect([13.27, 11.48], [-12.03, 11.48], 0.58, 1.5, 0.95, 3.65, mullions=1)  # back floor 1
    f.rect([13.27, 11.48], [-12.03, 11.48], 0.75, 1.5, 0.95, 3.65, mullions=1)  # back floor 1
    f.rect([13.27, 11.48], [-12.03, 11.48], 0.92, 1.5, 0.95, 3.65, mullions=1)  # back floor 1
    f.rect([-12.03, 11.48], [-12.03, -7.64], 0.1, 1.5, 0.95, 3.65, mullions=1)  # other floor 1
    f.rect([-12.03, 11.48], [-12.03, -7.64], 0.3, 1.5, 0.95, 3.65, mullions=1)  # other floor 1
    f.rect([-12.03, 11.48], [-12.03, -7.64], 0.5, 1.5, 0.95, 3.65, mullions=1)  # other floor 1
    f.rect([-12.03, 11.48], [-12.03, -7.64], 0.7, 1.5, 0.95, 3.65, mullions=1)  # other floor 1
    f.rect([-12.03, 11.48], [-12.03, -7.64], 0.9, 1.5, 0.95, 3.65, mullions=1)  # other floor 1
    f.door([-12.03, -7.64], [13.27, -7.64], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-12.03, -7.64], [13.27, -7.64], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-12.03, 13.27, -7.64, 11.48, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1 story; Overture h6.3 eave 4.2 ridge 7.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Match provisional dist 203m name matches.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
