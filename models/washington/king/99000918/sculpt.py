#!/usr/bin/env python3
"""Entwistles, David and Martha, House (99000918), Carnation — individual manual sculpt.
Evidence read/seen: S7: weatherboard house, cedar shingle roof, concrete foundation; Photo p1 viewed: Craftsman 1.5-story, wide hip roof, shed dormer, stone porch piers, diamond attic windows.
Footprint: Overture 2026-12-16.0 GERS dcd3fa83-210d-4ca6-9f79-3acdb83c48d4, plan 20.6x15.1 m, fill 0.61, azimuth 168.3 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 4.6 m, total 7.8 m. 1.5 stories; Overture h4.3 low, eave 4.6 ridge 7.8.
Gaps: Diamond windows simplified to dormer."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'dcd3fa83-210d-4ca6-9f79-3acdb83c48d4','version':2,
  'outline':[[-121.9098217,47.6475306],[-121.9097788,47.6475301],[-121.9097755,47.6476819],[-121.9098882,47.647683],[-121.9098888,47.6476541],[-121.9099505,47.6476547],[-121.909952,47.6475861],[-121.9098863,47.6475854],[-121.9098881,47.6475023],[-121.9098224,47.6475017],[-121.9098217,47.6475306]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '99000918', 'dcd3fa83-210d-4ca6-9f79-3acdb83c48d4', 'Entwistles, David and Martha, House'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.46, 0.4, 0.32, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 4.6, 7.8

def build():
    f = Frame(GERS, 168.3)  # u along principal facade azimuth, v depth
    f.walls_rect(-8.05, 8.06, -4.83, 6.97, 4.6)  # main mass 16.1x11.8 m
    f.hip_roof(-8.05, 8.06, -4.83, 6.97, 4.6, 7.8, 3.78, over=0.35)
    f.hip_roof(-6.5, 6.5, -7.43, -4.83, 3.4, 4.5, 0.78, over=0.25)  # porch roof
    f.column(-6.2, -7.13, 0, 3, r=0.14)  # porch column
    f.column(0, -7.13, 0, 3, r=0.14)  # porch column
    f.column(6.2, -7.13, 0, 3, r=0.14)  # porch column
    f.walls_rect(-0.7, 0.7, -3.5, -1.9, 6.1, h0=4.2)  # dormer
    f.gable_roof(-0.7, 0.7, -3.5, -1.9, 6.1, 6.9, axis="y", over=0.15)
    f.rect([-0.7, -3.5], [0.7, -3.5], 0.5, 0.8, 4.7, 5.9)
    f.chimney(4.84, 2.84, 3.1, 8.4, w=0.85)
    f.rect([-8.05, -4.83], [8.06, -4.83], 0.12, 1.1, 0.7, 1.75, mullions=1)  # front floor 1
    f.rect([-8.05, -4.83], [8.06, -4.83], 0.88, 1.1, 0.7, 1.75, mullions=1)  # front floor 1
    f.rect([-8.05, -4.83], [8.06, -4.83], 0.12, 1.1, 3, 4.05, mullions=1)  # front floor 2
    f.rect([-8.05, -4.83], [8.06, -4.83], 0.38, 1.1, 3, 4.05, mullions=1)  # front floor 2
    f.rect([-8.05, -4.83], [8.06, -4.83], 0.62, 1.1, 3, 4.05, mullions=1)  # front floor 2
    f.rect([-8.05, -4.83], [8.06, -4.83], 0.88, 1.1, 3, 4.05, mullions=1)  # front floor 2
    f.rect([8.06, -4.83], [8.06, 6.97], 0.17, 1.1, 0.7, 1.75, mullions=1)  # side floor 1
    f.rect([8.06, -4.83], [8.06, 6.97], 0.5, 1.1, 0.7, 1.75, mullions=1)  # side floor 1
    f.rect([8.06, -4.83], [8.06, 6.97], 0.83, 1.1, 0.7, 1.75, mullions=1)  # side floor 1
    f.rect([8.06, -4.83], [8.06, 6.97], 0.17, 1.1, 3, 4.05, mullions=1)  # side floor 2
    f.rect([8.06, -4.83], [8.06, 6.97], 0.5, 1.1, 3, 4.05, mullions=1)  # side floor 2
    f.rect([8.06, -4.83], [8.06, 6.97], 0.83, 1.1, 3, 4.05, mullions=1)  # side floor 2
    f.rect([8.06, 6.97], [-8.05, 6.97], 0.17, 1.1, 0.7, 1.75, mullions=1)  # back floor 1
    f.rect([8.06, 6.97], [-8.05, 6.97], 0.5, 1.1, 0.7, 1.75, mullions=1)  # back floor 1
    f.rect([8.06, 6.97], [-8.05, 6.97], 0.83, 1.1, 0.7, 1.75, mullions=1)  # back floor 1
    f.rect([8.06, 6.97], [-8.05, 6.97], 0.17, 1.1, 3, 4.05, mullions=1)  # back floor 2
    f.rect([8.06, 6.97], [-8.05, 6.97], 0.5, 1.1, 3, 4.05, mullions=1)  # back floor 2
    f.rect([8.06, 6.97], [-8.05, 6.97], 0.83, 1.1, 3, 4.05, mullions=1)  # back floor 2
    f.rect([-8.05, 6.97], [-8.05, -4.83], 0.17, 1.1, 0.7, 1.75, mullions=1)  # other floor 1
    f.rect([-8.05, 6.97], [-8.05, -4.83], 0.5, 1.1, 0.7, 1.75, mullions=1)  # other floor 1
    f.rect([-8.05, 6.97], [-8.05, -4.83], 0.83, 1.1, 0.7, 1.75, mullions=1)  # other floor 1
    f.rect([-8.05, 6.97], [-8.05, -4.83], 0.17, 1.1, 3, 4.05, mullions=1)  # other floor 2
    f.rect([-8.05, 6.97], [-8.05, -4.83], 0.5, 1.1, 3, 4.05, mullions=1)  # other floor 2
    f.rect([-8.05, 6.97], [-8.05, -4.83], 0.83, 1.1, 3, 4.05, mullions=1)  # other floor 2
    f.door([-8.05, -4.83], [8.06, -4.83], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-8.05, -4.83], [8.06, -4.83], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-8.05, 8.06, -4.83, 6.97, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1.5 stories; Overture h4.3 low, eave 4.6 ridge 7.8.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Diamond windows simplified to dormer.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
