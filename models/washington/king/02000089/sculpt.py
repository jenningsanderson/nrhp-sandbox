#!/usr/bin/env python3
"""McGrath Cafe and Hotel--The McGrath (02000089), North Bend — individual manual sculpt.
Evidence read/seen: S7: Spanish Colonial stucco 2-story concrete/wood frame 60x75ft; Photo p1 viewed: white stucco hotel/cafe, flat/parapet roof, big windows, balconies.
Footprint: Overture 2026-12-16.0 GERS b05c13e6-1204-4511-a343-dc048e4053ff, plan 35.8x27.2 m, fill 0.58, azimuth 18.9 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 8 m, total 9.5 m. 2 stories; eave 8 total 9.5.
Gaps: Balconies omitted."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'b05c13e6-1204-4511-a343-dc048e4053ff','version':1,
  'outline':[[-121.7861573,47.4946341],[-121.7859222,47.4948629],[-121.7861709,47.4949795],[-121.7863165,47.4948379],[-121.7861847,47.4947761],[-121.7862742,47.494689],[-121.7861573,47.4946341]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '02000089', 'b05c13e6-1204-4511-a343-dc048e4053ff', 'McGrath Cafe and Hotel--The McGrath'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.62, 0.36, 0.26, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 8, 9.5

def build():
    f = Frame(GERS, 18.9)  # u along principal facade azimuth, v depth
    f.walls_rect(-10.26, 12.74, -10.75, 7.25, 8)  # main mass 23.0x18.0 m
    f.flat_roof(-10.26, 12.74, -10.75, 7.25, 8.12)
    f.box("roof", -6.76, 9.24, -13.25, -10.75, 4.2, 4.45)  # canopy/marquee
    f.rect([-10.26, -10.75], [12.74, -10.75], 0.07, 2.37, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-10.26, -10.75], [12.74, -10.75], 0.21, 2.37, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-10.26, -10.75], [12.74, -10.75], 0.36, 2.37, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-10.26, -10.75], [12.74, -10.75], 0.5, 2.37, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-10.26, -10.75], [12.74, -10.75], 0.64, 2.37, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-10.26, -10.75], [12.74, -10.75], 0.79, 2.37, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-10.26, -10.75], [12.74, -10.75], 0.93, 2.37, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-10.26, -10.75], [12.74, -10.75], 0.07, 1.7, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-10.26, -10.75], [12.74, -10.75], 0.21, 1.7, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-10.26, -10.75], [12.74, -10.75], 0.36, 1.7, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-10.26, -10.75], [12.74, -10.75], 0.5, 1.7, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-10.26, -10.75], [12.74, -10.75], 0.64, 1.7, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-10.26, -10.75], [12.74, -10.75], 0.79, 1.7, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-10.26, -10.75], [12.74, -10.75], 0.93, 1.7, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([12.74, -10.75], [12.74, 7.25], 0.1, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([12.74, -10.75], [12.74, 7.25], 0.3, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([12.74, -10.75], [12.74, 7.25], 0.5, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([12.74, -10.75], [12.74, 7.25], 0.7, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([12.74, -10.75], [12.74, 7.25], 0.9, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([12.74, -10.75], [12.74, 7.25], 0.1, 1.7, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([12.74, -10.75], [12.74, 7.25], 0.3, 1.7, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([12.74, -10.75], [12.74, 7.25], 0.5, 1.7, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([12.74, -10.75], [12.74, 7.25], 0.7, 1.7, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([12.74, -10.75], [12.74, 7.25], 0.9, 1.7, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([12.74, 7.25], [-10.26, 7.25], 0.08, 1.7, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([12.74, 7.25], [-10.26, 7.25], 0.25, 1.7, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([12.74, 7.25], [-10.26, 7.25], 0.42, 1.7, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([12.74, 7.25], [-10.26, 7.25], 0.58, 1.7, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([12.74, 7.25], [-10.26, 7.25], 0.75, 1.7, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([12.74, 7.25], [-10.26, 7.25], 0.92, 1.7, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([12.74, 7.25], [-10.26, 7.25], 0.08, 1.7, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([12.74, 7.25], [-10.26, 7.25], 0.25, 1.7, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([12.74, 7.25], [-10.26, 7.25], 0.42, 1.7, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([12.74, 7.25], [-10.26, 7.25], 0.58, 1.7, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([12.74, 7.25], [-10.26, 7.25], 0.75, 1.7, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([12.74, 7.25], [-10.26, 7.25], 0.92, 1.7, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([-10.26, 7.25], [-10.26, -10.75], 0.1, 1.7, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-10.26, 7.25], [-10.26, -10.75], 0.3, 1.7, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-10.26, 7.25], [-10.26, -10.75], 0.5, 1.7, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-10.26, 7.25], [-10.26, -10.75], 0.7, 1.7, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-10.26, 7.25], [-10.26, -10.75], 0.9, 1.7, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-10.26, 7.25], [-10.26, -10.75], 0.1, 1.7, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-10.26, 7.25], [-10.26, -10.75], 0.3, 1.7, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-10.26, 7.25], [-10.26, -10.75], 0.5, 1.7, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-10.26, 7.25], [-10.26, -10.75], 0.7, 1.7, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-10.26, 7.25], [-10.26, -10.75], 0.9, 1.7, 4.95, 7.45, mullions=1)  # other floor 2
    f.door([-10.26, -10.75], [12.74, -10.75], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-10.26, -10.75], [12.74, -10.75], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-10.26, 12.74, -10.75, 7.25, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-10.44, 12.92, -10.93, 7.43, 8, mat="trim", h0=7.5)  # cornice band
    f.box("wall", -10.26, 12.74, -10.75, -10.45, 8, 9.5)  # parapet front
    f.box("wall", -10.26, 12.74, 6.95, 7.25, 8, 9.5)  # parapet back
    f.box("wall", -10.26, -9.96, -10.75, 7.25, 8, 9.5)  # parapet side
    f.box("wall", 12.44, 12.74, -10.75, 7.25, 8, 9.5)  # parapet side
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('stucco')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '2 stories; eave 8 total 9.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Balconies omitted.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
