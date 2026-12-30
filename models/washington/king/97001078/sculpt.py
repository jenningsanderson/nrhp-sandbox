#!/usr/bin/env python3
"""Maloney's General Store (97001078), Skykomish — individual manual sculpt.
Evidence read/seen: S7: wooden Railroad Ave commercial, single gable/false front characteristics, weatherboard; Photo p1 viewed: false-front store, porch canopy on posts. Footprint is Skykomish School, store centred anchor.
Footprint: Overture 2026-12-16.0 GERS 74652256-ddd1-409f-8415-6e0f7115627e, plan 56.1x47.3 m, fill 0.49, azimuth 28.2 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 7 m, total 9 m. 2 stories false front; eave 7 total 9.
Gaps: Footprint wrong building fit low."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'74652256-ddd1-409f-8415-6e0f7115627e','version':3,
  'outline':[[-121.3625605,47.7091704],[-121.3621063,47.7092233],[-121.3621715,47.7094763],[-121.362194,47.7094737],[-121.3622043,47.7095135],[-121.3622341,47.70951],[-121.3622674,47.7096395],[-121.362516,47.7096105],[-121.3624758,47.7094545],[-121.3625233,47.709449],[-121.3625071,47.7093861],[-121.3626129,47.7093737],[-121.3625605,47.7091704]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '97001078', '74652256-ddd1-409f-8415-6e0f7115627e', "Maloney's General Store"
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 7, 9

def build():
    f = Frame(GERS, 28.2)  # u along principal facade azimuth, v depth
    f.walls_rect(-7, 7, -9, 9, 7)  # main mass 14.0x18.0 m
    f.gable_roof(-7, 7, -9, 9, 7, 9, axis="y", over=0.35)
    f.box("roof", -6.5, 6.5, -12, -9, 4.2, 4.45)  # canopy/marquee
    f.shed_roof(-6.5, 6.5, -12, -9, 3.7, 4.2, low_side="y0", over=0.25)  # porch roof
    f.column(-6.2, -11.7, 0, 3.8, r=0.14)  # porch column
    f.column(-3.1, -11.7, 0, 3.8, r=0.14)  # porch column
    f.column(0, -11.7, 0, 3.8, r=0.14)  # porch column
    f.column(3.1, -11.7, 0, 3.8, r=0.14)  # porch column
    f.column(6.2, -11.7, 0, 3.8, r=0.14)  # porch column
    f.rect([-7, -9], [7, -9], 0.12, 2.52, 0.35, 3.1, mullions=2)  # storefront front
    f.rect([-7, -9], [7, -9], 0.38, 2.52, 0.35, 3.1, mullions=2)  # storefront front
    f.rect([-7, -9], [7, -9], 0.62, 2.52, 0.35, 3.1, mullions=2)  # storefront front
    f.rect([-7, -9], [7, -9], 0.88, 2.52, 0.35, 3.1, mullions=2)  # storefront front
    f.rect([-7, -9], [7, -9], 0.12, 1.6, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-7, -9], [7, -9], 0.38, 1.6, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-7, -9], [7, -9], 0.62, 1.6, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-7, -9], [7, -9], 0.88, 1.6, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([7, -9], [7, 9], 0.1, 2.02, 0.35, 3.1, mullions=2)  # storefront side
    f.rect([7, -9], [7, 9], 0.3, 2.02, 0.35, 3.1, mullions=2)  # storefront side
    f.rect([7, -9], [7, 9], 0.5, 2.02, 0.35, 3.1, mullions=2)  # storefront side
    f.rect([7, -9], [7, 9], 0.7, 2.02, 0.35, 3.1, mullions=2)  # storefront side
    f.rect([7, -9], [7, 9], 0.9, 2.02, 0.35, 3.1, mullions=2)  # storefront side
    f.rect([7, -9], [7, 9], 0.1, 1.6, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([7, -9], [7, 9], 0.3, 1.6, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([7, -9], [7, 9], 0.5, 1.6, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([7, -9], [7, 9], 0.7, 1.6, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([7, -9], [7, 9], 0.9, 1.6, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([7, 9], [-7, 9], 0.17, 1.6, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([7, 9], [-7, 9], 0.5, 1.6, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([7, 9], [-7, 9], 0.83, 1.6, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([7, 9], [-7, 9], 0.17, 1.6, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([7, 9], [-7, 9], 0.5, 1.6, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([7, 9], [-7, 9], 0.83, 1.6, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([-7, 9], [-7, -9], 0.1, 1.6, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-7, 9], [-7, -9], 0.3, 1.6, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-7, 9], [-7, -9], 0.5, 1.6, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-7, 9], [-7, -9], 0.7, 1.6, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-7, 9], [-7, -9], 0.9, 1.6, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-7, 9], [-7, -9], 0.1, 1.6, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-7, 9], [-7, -9], 0.3, 1.6, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-7, 9], [-7, -9], 0.5, 1.6, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-7, 9], [-7, -9], 0.7, 1.6, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-7, 9], [-7, -9], 0.9, 1.6, 4.45, 6.45, mullions=1)  # other floor 2
    f.door([-7, -9], [7, -9], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-7, -9], [7, -9], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-7, 7, -9, 9, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2 stories false front; eave 7 total 9.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Footprint wrong building fit low.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
