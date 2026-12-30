#!/usr/bin/env python3
"""Snoqualmie School Campus (89000209), Snoqualmie — individual manual sculpt.
Evidence read/seen: S7: Classical Revival concrete/weatherboard campus earliest 1911 2-story hip roof school large square tower east facade; Photo p1 viewed tower arched belfry pyramid roof. Provisional low.
Footprint: Overture 2026-12-16.0 GERS ccabac0d-94bf-4666-98a9-6303c8538183, plan 26.8x22.0 m, fill 0.89, azimuth 178.0 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 9 m, total 12 m. 2 stories tower; Overture h8.2 eave 9 ridge 12.
Gaps: Campus other buildings excluded; provisional."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'ccabac0d-94bf-4666-98a9-6303c8538183','version':3,
  'outline':[[-121.8286087,47.5285187],[-121.8283525,47.528521],[-121.8283543,47.5286097],[-121.8283221,47.52861],[-121.8283232,47.5286661],[-121.8283527,47.5286659],[-121.8283545,47.5287593],[-121.8286134,47.528757],[-121.8286087,47.5285187]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '89000209', 'ccabac0d-94bf-4666-98a9-6303c8538183', 'Snoqualmie School Campus'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 9, 12

def build():
    f = Frame(GERS, 178.0)  # u along principal facade azimuth, v depth
    f.walls_rect(-13.63, 13.13, -15.38, 6.64, 9)  # main mass 26.8x22.0 m
    f.hip_roof(-13.63, 13.13, -15.38, 6.64, 9, 12, 7.04, over=0.35)
    f.walls_rect(6.92, 12.92, -12.87, -6.87, 14)  # tower
    f.hip_roof(6.92, 12.92, -12.87, -6.87, 14, 18, 2.9, over=0.3)
    f.hip_roof(-5.25, 4.75, -18.38, -15.38, 5, 6.1, 0.9, over=0.25)  # porch roof
    f.column(-4.95, -18.08, 0, 4.6, r=0.14)  # porch column
    f.column(-1.82, -18.08, 0, 4.6, r=0.14)  # porch column
    f.column(1.32, -18.08, 0, 4.6, r=0.14)  # porch column
    f.column(4.45, -18.08, 0, 4.6, r=0.14)  # porch column
    f.rect([-13.63, -15.38], [13.13, -15.38], 0.07, 1.6, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-13.63, -15.38], [13.13, -15.38], 0.21, 1.6, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-13.63, -15.38], [13.13, -15.38], 0.36, 1.6, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-13.63, -15.38], [13.13, -15.38], 0.64, 1.6, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-13.63, -15.38], [13.13, -15.38], 0.79, 1.6, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-13.63, -15.38], [13.13, -15.38], 0.93, 1.6, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-13.63, -15.38], [13.13, -15.38], 0.07, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-13.63, -15.38], [13.13, -15.38], 0.21, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-13.63, -15.38], [13.13, -15.38], 0.36, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-13.63, -15.38], [13.13, -15.38], 0.5, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-13.63, -15.38], [13.13, -15.38], 0.64, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-13.63, -15.38], [13.13, -15.38], 0.79, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-13.63, -15.38], [13.13, -15.38], 0.93, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([13.13, -15.38], [13.13, 6.64], 0.1, 1.6, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([13.13, -15.38], [13.13, 6.64], 0.3, 1.6, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([13.13, -15.38], [13.13, 6.64], 0.5, 1.6, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([13.13, -15.38], [13.13, 6.64], 0.7, 1.6, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([13.13, -15.38], [13.13, 6.64], 0.9, 1.6, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([13.13, -15.38], [13.13, 6.64], 0.1, 1.6, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([13.13, -15.38], [13.13, 6.64], 0.3, 1.6, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([13.13, -15.38], [13.13, 6.64], 0.5, 1.6, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([13.13, -15.38], [13.13, 6.64], 0.7, 1.6, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([13.13, -15.38], [13.13, 6.64], 0.9, 1.6, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([13.13, 6.64], [-13.63, 6.64], 0.08, 1.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([13.13, 6.64], [-13.63, 6.64], 0.25, 1.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([13.13, 6.64], [-13.63, 6.64], 0.42, 1.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([13.13, 6.64], [-13.63, 6.64], 0.58, 1.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([13.13, 6.64], [-13.63, 6.64], 0.75, 1.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([13.13, 6.64], [-13.63, 6.64], 0.92, 1.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([13.13, 6.64], [-13.63, 6.64], 0.08, 1.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([13.13, 6.64], [-13.63, 6.64], 0.25, 1.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([13.13, 6.64], [-13.63, 6.64], 0.42, 1.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([13.13, 6.64], [-13.63, 6.64], 0.58, 1.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([13.13, 6.64], [-13.63, 6.64], 0.75, 1.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([13.13, 6.64], [-13.63, 6.64], 0.92, 1.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([-13.63, 6.64], [-13.63, -15.38], 0.1, 1.6, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-13.63, 6.64], [-13.63, -15.38], 0.3, 1.6, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-13.63, 6.64], [-13.63, -15.38], 0.5, 1.6, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-13.63, 6.64], [-13.63, -15.38], 0.7, 1.6, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-13.63, 6.64], [-13.63, -15.38], 0.9, 1.6, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-13.63, 6.64], [-13.63, -15.38], 0.1, 1.6, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-13.63, 6.64], [-13.63, -15.38], 0.3, 1.6, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-13.63, 6.64], [-13.63, -15.38], 0.5, 1.6, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-13.63, 6.64], [-13.63, -15.38], 0.7, 1.6, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-13.63, 6.64], [-13.63, -15.38], 0.9, 1.6, 5.45, 8.45, mullions=1)  # other floor 2
    f.door([-13.63, -15.38], [13.13, -15.38], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-13.63, -15.38], [13.13, -15.38], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-13.63, 13.13, -15.38, 6.64, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2 stories tower; Overture h8.2 eave 9 ridge 12.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Campus other buildings excluded; provisional.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
