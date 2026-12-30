#!/usr/bin/env python3
"""Neely, Aaron, Sr., Mansion (74001955), Auburn — individual manual sculpt.
Evidence read/seen: S7: large 2-story clapboard square mansion, corbel table/frieze, side porches turned spindles/posts sawn brackets; Photo p1 viewed hip roof, wraparound porch.
Footprint: Overture 2026-12-16.0 GERS f0b38f60-4497-4c08-ad64-7e6ab0701e19, plan 16.2x15.7 m, fill 0.69, azimuth 13.6 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 7 m, total 10.5 m. 2 stories; Overture h5.3 low eave 7 ridge 10.5.
Gaps: Spindle detail simplified columns."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'f0b38f60-4497-4c08-ad64-7e6ab0701e19','version':2,
  'outline':[[-122.1775096,47.3004388],[-122.1776829,47.3004388],[-122.1776852,47.3003174],[-122.1775117,47.3003174],[-122.1775096,47.3004388]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '74001955', 'f0b38f60-4497-4c08-ad64-7e6ab0701e19', 'Neely, Aaron, Sr., Mansion'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 7, 10.5

def build():
    f = Frame(GERS, 13.6)  # u along principal facade azimuth, v depth
    f.walls_rect(-6.71, 6.71, -6.53, 6.52, 7)  # main mass 13.4x13.1 m
    f.hip_roof(-6.71, 6.71, -6.53, 6.52, 7, 10.5, 4.18, over=0.35)
    f.hip_roof(-7, 7, -9.13, -6.53, 4, 5.1, 0.78, over=0.25)  # porch roof
    f.column(-6.7, -8.83, 0, 3.6, r=0.14)  # porch column
    f.column(-4.02, -8.83, 0, 3.6, r=0.14)  # porch column
    f.column(-1.34, -8.83, 0, 3.6, r=0.14)  # porch column
    f.column(1.34, -8.83, 0, 3.6, r=0.14)  # porch column
    f.column(4.02, -8.83, 0, 3.6, r=0.14)  # porch column
    f.column(6.7, -8.83, 0, 3.6, r=0.14)  # porch column
    f.hip_roof(6.71, 9.31, -6, 6, 4, 5.1, 0.78, over=0.25)  # porch roof
    f.column(9.01, -5.7, 0, 3.6, r=0.14)  # porch column
    f.column(9.01, -2.85, 0, 3.6, r=0.14)  # porch column
    f.column(9.01, -0, 0, 3.6, r=0.14)  # porch column
    f.column(9.01, 2.85, 0, 3.6, r=0.14)  # porch column
    f.column(9.01, 5.7, 0, 3.6, r=0.14)  # porch column
    f.chimney(2.68, 1.95, 5.5, 11.4, w=0.85)
    f.walls_rect(-0.7, 0.7, -4.98, -3.38, 8.5, h0=6.6)  # dormer
    f.gable_roof(-0.7, 0.7, -4.98, -3.38, 8.5, 9.3, axis="y", over=0.15)
    f.rect([-0.7, -4.98], [0.7, -4.98], 0.5, 0.8, 7.1, 8.3)
    f.rect([-6.71, -6.53], [6.71, -6.53], 0.1, 1.4, 0.95, 2.95, mullions=1)  # front floor 1
    f.rect([-6.71, -6.53], [6.71, -6.53], 0.3, 1.4, 0.95, 2.95, mullions=1)  # front floor 1
    f.rect([-6.71, -6.53], [6.71, -6.53], 0.7, 1.4, 0.95, 2.95, mullions=1)  # front floor 1
    f.rect([-6.71, -6.53], [6.71, -6.53], 0.9, 1.4, 0.95, 2.95, mullions=1)  # front floor 1
    f.rect([-6.71, -6.53], [6.71, -6.53], 0.1, 1.4, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-6.71, -6.53], [6.71, -6.53], 0.3, 1.4, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-6.71, -6.53], [6.71, -6.53], 0.5, 1.4, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-6.71, -6.53], [6.71, -6.53], 0.7, 1.4, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-6.71, -6.53], [6.71, -6.53], 0.9, 1.4, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([6.71, -6.53], [6.71, 6.52], 0.1, 1.4, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([6.71, -6.53], [6.71, 6.52], 0.3, 1.4, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([6.71, -6.53], [6.71, 6.52], 0.5, 1.4, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([6.71, -6.53], [6.71, 6.52], 0.7, 1.4, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([6.71, -6.53], [6.71, 6.52], 0.9, 1.4, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([6.71, -6.53], [6.71, 6.52], 0.1, 1.4, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([6.71, -6.53], [6.71, 6.52], 0.3, 1.4, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([6.71, -6.53], [6.71, 6.52], 0.5, 1.4, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([6.71, -6.53], [6.71, 6.52], 0.7, 1.4, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([6.71, -6.53], [6.71, 6.52], 0.9, 1.4, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([6.71, 6.52], [-6.71, 6.52], 0.12, 1.4, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([6.71, 6.52], [-6.71, 6.52], 0.38, 1.4, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([6.71, 6.52], [-6.71, 6.52], 0.62, 1.4, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([6.71, 6.52], [-6.71, 6.52], 0.88, 1.4, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([6.71, 6.52], [-6.71, 6.52], 0.12, 1.4, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([6.71, 6.52], [-6.71, 6.52], 0.38, 1.4, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([6.71, 6.52], [-6.71, 6.52], 0.62, 1.4, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([6.71, 6.52], [-6.71, 6.52], 0.88, 1.4, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([-6.71, 6.52], [-6.71, -6.53], 0.1, 1.4, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-6.71, 6.52], [-6.71, -6.53], 0.3, 1.4, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-6.71, 6.52], [-6.71, -6.53], 0.5, 1.4, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-6.71, 6.52], [-6.71, -6.53], 0.7, 1.4, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-6.71, 6.52], [-6.71, -6.53], 0.9, 1.4, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-6.71, 6.52], [-6.71, -6.53], 0.1, 1.4, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-6.71, 6.52], [-6.71, -6.53], 0.3, 1.4, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-6.71, 6.52], [-6.71, -6.53], 0.5, 1.4, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-6.71, 6.52], [-6.71, -6.53], 0.7, 1.4, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-6.71, 6.52], [-6.71, -6.53], 0.9, 1.4, 4.45, 6.45, mullions=1)  # other floor 2
    f.door([-6.71, -6.53], [6.71, -6.53], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-6.71, -6.53], [6.71, -6.53], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-6.71, 6.71, -6.53, 6.52, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2 stories; Overture h5.3 low eave 7 ridge 10.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Spindle detail simplified columns.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
