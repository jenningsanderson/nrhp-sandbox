#!/usr/bin/env python3
"""Parsons, William, House (91000782), Seattle — individual manual sculpt.
Evidence read/seen: S7: Neoclassical 3-story wood weatherboard mansion stone foundation daylight basement; Photo p1 viewed tall column portico, balconies, pediment.
Footprint: Overture 2026-12-16.0 GERS 17eafe0a-af0d-426c-97f1-ef6f62ffa69d, plan 20.1x21.1 m, fill 0.62, azimuth 67.0 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 11 m, total 14 m. 3 stories; Overture h8.1 low eave 11 ridge 14.
Gaps: Balustrade simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'17eafe0a-af0d-426c-97f1-ef6f62ffa69d','version':2,
  'outline':[[-122.3218067,47.6446484],[-122.3217854,47.6446448],[-122.3216155,47.6446463],[-122.3216171,47.6447023],[-122.3216049,47.6447026],[-122.3216083,47.6447913],[-122.3216899,47.6447912],[-122.3218371,47.6447897],[-122.3218344,47.6446959],[-122.3218203,47.6446965],[-122.3218187,47.6446622],[-122.3218067,47.6446484]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '91000782', '17eafe0a-af0d-426c-97f1-ef6f62ffa69d', 'Parsons, William, House'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 11, 14

def build():
    f = Frame(GERS, 67.0)  # u along principal facade azimuth, v depth
    f.walls_rect(-5.85, 9.98, -7.26, 9.34, 11)  # main mass 15.8x16.6 m
    f.hip_roof(-5.85, 9.98, -7.26, 9.34, 11, 14, 5.06, over=0.35)
    f.gable_roof(-4.43, 8.57, -10.66, -7.26, 10.5, 11.9, axis="y", over=0.25)  # porch roof
    f.column(-4.13, -10.36, 0, 10.1, r=0.14)  # porch column
    f.column(-1.65, -10.36, 0, 10.1, r=0.14)  # porch column
    f.column(0.83, -10.36, 0, 10.1, r=0.14)  # porch column
    f.column(3.31, -10.36, 0, 10.1, r=0.14)  # porch column
    f.column(5.79, -10.36, 0, 10.1, r=0.14)  # porch column
    f.column(8.27, -10.36, 0, 10.1, r=0.14)  # porch column
    f.chimney(6.82, 4.36, 9.5, 15, w=0.85)
    f.walls_rect(-2.59, -1.19, -5.07, -3.47, 12.5, h0=10.6)  # dormer
    f.gable_roof(-2.59, -1.19, -5.07, -3.47, 12.5, 13.3, axis="y", over=0.15)
    f.rect([-2.59, -5.07], [-1.19, -5.07], 0.5, 0.8, 11.1, 12.3)
    f.walls_rect(5.32, 6.72, -5.07, -3.47, 12.5, h0=10.6)  # dormer
    f.gable_roof(5.32, 6.72, -5.07, -3.47, 12.5, 13.3, axis="y", over=0.15)
    f.rect([5.32, -5.07], [6.72, -5.07], 0.5, 0.8, 11.1, 12.3)
    f.rect([-5.85, -7.26], [9.98, -7.26], 0.1, 1.4, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-5.85, -7.26], [9.98, -7.26], 0.3, 1.4, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-5.85, -7.26], [9.98, -7.26], 0.7, 1.4, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-5.85, -7.26], [9.98, -7.26], 0.9, 1.4, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-5.85, -7.26], [9.98, -7.26], 0.1, 1.4, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-5.85, -7.26], [9.98, -7.26], 0.3, 1.4, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-5.85, -7.26], [9.98, -7.26], 0.5, 1.4, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-5.85, -7.26], [9.98, -7.26], 0.7, 1.4, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-5.85, -7.26], [9.98, -7.26], 0.9, 1.4, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-5.85, -7.26], [9.98, -7.26], 0.1, 1.4, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-5.85, -7.26], [9.98, -7.26], 0.3, 1.4, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-5.85, -7.26], [9.98, -7.26], 0.5, 1.4, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-5.85, -7.26], [9.98, -7.26], 0.7, 1.4, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-5.85, -7.26], [9.98, -7.26], 0.9, 1.4, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([9.98, -7.26], [9.98, 9.34], 0.1, 1.4, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([9.98, -7.26], [9.98, 9.34], 0.3, 1.4, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([9.98, -7.26], [9.98, 9.34], 0.5, 1.4, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([9.98, -7.26], [9.98, 9.34], 0.7, 1.4, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([9.98, -7.26], [9.98, 9.34], 0.9, 1.4, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([9.98, -7.26], [9.98, 9.34], 0.1, 1.4, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([9.98, -7.26], [9.98, 9.34], 0.3, 1.4, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([9.98, -7.26], [9.98, 9.34], 0.5, 1.4, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([9.98, -7.26], [9.98, 9.34], 0.7, 1.4, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([9.98, -7.26], [9.98, 9.34], 0.9, 1.4, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([9.98, -7.26], [9.98, 9.34], 0.1, 1.4, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([9.98, -7.26], [9.98, 9.34], 0.3, 1.4, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([9.98, -7.26], [9.98, 9.34], 0.5, 1.4, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([9.98, -7.26], [9.98, 9.34], 0.7, 1.4, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([9.98, -7.26], [9.98, 9.34], 0.9, 1.4, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([9.98, 9.34], [-5.85, 9.34], 0.12, 1.4, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([9.98, 9.34], [-5.85, 9.34], 0.38, 1.4, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([9.98, 9.34], [-5.85, 9.34], 0.62, 1.4, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([9.98, 9.34], [-5.85, 9.34], 0.88, 1.4, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([9.98, 9.34], [-5.85, 9.34], 0.12, 1.4, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([9.98, 9.34], [-5.85, 9.34], 0.38, 1.4, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([9.98, 9.34], [-5.85, 9.34], 0.62, 1.4, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([9.98, 9.34], [-5.85, 9.34], 0.88, 1.4, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([9.98, 9.34], [-5.85, 9.34], 0.12, 1.4, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([9.98, 9.34], [-5.85, 9.34], 0.38, 1.4, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([9.98, 9.34], [-5.85, 9.34], 0.62, 1.4, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([9.98, 9.34], [-5.85, 9.34], 0.88, 1.4, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([-5.85, 9.34], [-5.85, -7.26], 0.1, 1.4, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-5.85, 9.34], [-5.85, -7.26], 0.3, 1.4, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-5.85, 9.34], [-5.85, -7.26], 0.5, 1.4, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-5.85, 9.34], [-5.85, -7.26], 0.7, 1.4, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-5.85, 9.34], [-5.85, -7.26], 0.9, 1.4, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-5.85, 9.34], [-5.85, -7.26], 0.1, 1.4, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-5.85, 9.34], [-5.85, -7.26], 0.3, 1.4, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-5.85, 9.34], [-5.85, -7.26], 0.5, 1.4, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-5.85, 9.34], [-5.85, -7.26], 0.7, 1.4, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-5.85, 9.34], [-5.85, -7.26], 0.9, 1.4, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-5.85, 9.34], [-5.85, -7.26], 0.1, 1.4, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-5.85, 9.34], [-5.85, -7.26], 0.3, 1.4, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-5.85, 9.34], [-5.85, -7.26], 0.5, 1.4, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-5.85, 9.34], [-5.85, -7.26], 0.7, 1.4, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-5.85, 9.34], [-5.85, -7.26], 0.9, 1.4, 8.28, 10.45, mullions=1)  # other floor 3
    f.door([-5.85, -7.26], [9.98, -7.26], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-5.85, -7.26], [9.98, -7.26], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-5.85, 9.98, -7.26, 9.34, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '3 stories; Overture h8.1 low eave 11 ridge 14.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Balustrade simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
