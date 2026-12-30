#!/usr/bin/env python3
"""Hjertoos, Andrew and Bergette, Farm (02000248), Carnation — individual manual sculpt.
Evidence read/seen: S7: 1907 Queen Anne farmhouse 2-story wood frame 30x40ft, weatherboard, wood shingle roof, hipped dormers N/S; Photo p1 viewed is barn (farm complex), house form from text.
Footprint: Overture 2026-12-16.0 GERS f238f0d6-2c1f-4b42-b89e-110e1b5e5c82, plan 13.5x13.4 m, fill 0.87, azimuth 87.1 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 6.5 m, total 10 m. 2 stories; Overture h5.5 low, eave 6.5 ridge 10.
Gaps: Barn/outbuildings excluded; match provisional dist 106m."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'f238f0d6-2c1f-4b42-b89e-110e1b5e5c82','version':2,
  'outline':[[-121.9179302,47.6436364],[-121.9180975,47.6436392],[-121.9181019,47.6435265],[-121.9179345,47.6435236],[-121.9179302,47.6436364]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '02000248', 'f238f0d6-2c1f-4b42-b89e-110e1b5e5c82', 'Hjertoos, Andrew and Bergette, Farm'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.44, 0.4, 0.34, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 6.5, 10

def build():
    f = Frame(GERS, 87.1)  # u along principal facade azimuth, v depth
    f.walls_rect(-6.1, 6.1, -4.55, 4.55, 6.5)  # main mass 12.2x9.1 m
    f.hip_roof(-6.1, 6.1, -4.55, 4.55, 6.5, 10, 2.91, over=0.35)
    f.hip_roof(-5, 5, -6.75, -4.55, 3.4, 4.5, 0.66, over=0.25)  # porch roof
    f.column(-4.7, -6.45, 0, 3, r=0.14)  # porch column
    f.column(-1.57, -6.45, 0, 3, r=0.14)  # porch column
    f.column(1.56, -6.45, 0, 3, r=0.14)  # porch column
    f.column(4.7, -6.45, 0, 3, r=0.14)  # porch column
    f.walls_rect(-3.75, -2.35, -3.71, -2.11, 8, h0=6.1)  # dormer
    f.gable_roof(-3.75, -2.35, -3.71, -2.11, 8, 8.8, axis="y", over=0.15)
    f.rect([-3.75, -3.71], [-2.35, -3.71], 0.5, 0.8, 6.6, 7.8)
    f.walls_rect(2.35, 3.75, -3.71, -2.11, 8, h0=6.1)  # dormer
    f.gable_roof(2.35, 3.75, -3.71, -2.11, 8, 8.8, axis="y", over=0.15)
    f.rect([2.35, -3.71], [3.75, -3.71], 0.5, 0.8, 6.6, 7.8)
    f.walls_rect(6.1, 7.1, -2, 2, 6)  # projecting bay
    f.hip_roof(6.1, 7.1, -2, 2, 6, 6.8, 0.3, over=0.15)
    f.rect([7.1, -2], [7.1, 2], 0.5, 2.4, 1.0, 5.4, mullions=2)
    f.chimney(2.44, 1.36, 5, 10.8, w=0.85)
    f.rect([-6.1, -4.55], [6.1, -4.55], 0.12, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-6.1, -4.55], [6.1, -4.55], 0.88, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-6.1, -4.55], [6.1, -4.55], 0.12, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-6.1, -4.55], [6.1, -4.55], 0.38, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-6.1, -4.55], [6.1, -4.55], 0.62, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-6.1, -4.55], [6.1, -4.55], 0.88, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([6.1, -4.55], [6.1, 4.55], 0.17, 1.1, 0.95, 2.7, mullions=1)  # side floor 1
    f.rect([6.1, -4.55], [6.1, 4.55], 0.5, 1.1, 0.95, 2.7, mullions=1)  # side floor 1
    f.rect([6.1, -4.55], [6.1, 4.55], 0.83, 1.1, 0.95, 2.7, mullions=1)  # side floor 1
    f.rect([6.1, -4.55], [6.1, 4.55], 0.17, 1.1, 4.2, 5.95, mullions=1)  # side floor 2
    f.rect([6.1, -4.55], [6.1, 4.55], 0.5, 1.1, 4.2, 5.95, mullions=1)  # side floor 2
    f.rect([6.1, -4.55], [6.1, 4.55], 0.83, 1.1, 4.2, 5.95, mullions=1)  # side floor 2
    f.rect([6.1, 4.55], [-6.1, 4.55], 0.17, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([6.1, 4.55], [-6.1, 4.55], 0.5, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([6.1, 4.55], [-6.1, 4.55], 0.83, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([6.1, 4.55], [-6.1, 4.55], 0.17, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([6.1, 4.55], [-6.1, 4.55], 0.5, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([6.1, 4.55], [-6.1, 4.55], 0.83, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([-6.1, 4.55], [-6.1, -4.55], 0.17, 1.1, 0.95, 2.7, mullions=1)  # other floor 1
    f.rect([-6.1, 4.55], [-6.1, -4.55], 0.5, 1.1, 0.95, 2.7, mullions=1)  # other floor 1
    f.rect([-6.1, 4.55], [-6.1, -4.55], 0.83, 1.1, 0.95, 2.7, mullions=1)  # other floor 1
    f.rect([-6.1, 4.55], [-6.1, -4.55], 0.17, 1.1, 4.2, 5.95, mullions=1)  # other floor 2
    f.rect([-6.1, 4.55], [-6.1, -4.55], 0.5, 1.1, 4.2, 5.95, mullions=1)  # other floor 2
    f.rect([-6.1, 4.55], [-6.1, -4.55], 0.83, 1.1, 4.2, 5.95, mullions=1)  # other floor 2
    f.door([-6.1, -4.55], [6.1, -4.55], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-6.1, -4.55], [6.1, -4.55], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-6.1, 6.1, -4.55, 4.55, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2 stories; Overture h5.5 low, eave 6.5 ridge 10.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Barn/outbuildings excluded; match provisional dist 106m.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
