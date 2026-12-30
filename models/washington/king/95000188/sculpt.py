#!/usr/bin/env python3
"""Kirk, Lilly, House (95000188), Bothel — individual manual sculpt.
Evidence read/seen: S7: 1923 Craftsman 1.5-story wood shingle house, brick chimney; Photo p1 viewed: gable roof, deep porch, shingle siding.
Footprint: Overture 2026-12-16.0 GERS b3302ef7-693e-44b2-8150-c767e9f1bfa4, plan 17.3x12.7 m, fill 0.65, azimuth 165.3 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 4.4 m, total 7.6 m. 1.5 stories; Overture h4.6 low eave 4.4 ridge 7.6.
Gaps: Porch detail simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'b3302ef7-693e-44b2-8150-c767e9f1bfa4','version':1,
  'outline':[[-122.2092131,47.7706112],[-122.2092127,47.7706608],[-122.2092353,47.7706609],[-122.2092345,47.7707453],[-122.2093653,47.7707459],[-122.2093663,47.770633],[-122.209294,47.7706327],[-122.2092942,47.7706116],[-122.2092131,47.7706112]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '95000188', 'b3302ef7-693e-44b2-8150-c767e9f1bfa4', 'Kirk, Lilly, House'
WALL, ROOF, ACCENT = (0.66, 0.56, 0.44, 1), (0.42, 0.4, 0.36, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 4.4, 7.6

def build():
    f = Frame(GERS, 165.3)  # u along principal facade azimuth, v depth
    f.walls_rect(-8.9, 5.04, -6.07, 4.16, 4.4)  # main mass 13.9x10.2 m
    f.gable_roof(-8.9, 5.04, -6.07, 4.16, 4.4, 7.6, axis="x", over=0.35)
    f.gable_roof(-8.82, 2.18, -8.67, -6.07, 3.4, 4.8, axis="y", over=0.25)  # porch roof
    f.column(-8.52, -8.37, 0, 3, r=0.14)  # porch column
    f.column(-3.32, -8.37, 0, 3, r=0.14)  # porch column
    f.column(1.88, -8.37, 0, 3, r=0.14)  # porch column
    f.chimney(0.16, 0.07, 2.9, 8.4, w=0.85)
    f.walls_rect(-2.63, -1.23, -5.03, -3.43, 5.9, h0=4)  # dormer
    f.gable_roof(-2.63, -1.23, -5.03, -3.43, 5.9, 6.7, axis="y", over=0.15)
    f.rect([-2.63, -5.03], [-1.23, -5.03], 0.5, 0.8, 4.5, 5.7)
    f.rect([-8.9, -6.07], [5.04, -6.07], 0.12, 1.1, 0.7, 1.65, mullions=1)  # front floor 1
    f.rect([-8.9, -6.07], [5.04, -6.07], 0.88, 1.1, 0.7, 1.65, mullions=1)  # front floor 1
    f.rect([-8.9, -6.07], [5.04, -6.07], 0.12, 1.1, 2.9, 3.85, mullions=1)  # front floor 2
    f.rect([-8.9, -6.07], [5.04, -6.07], 0.38, 1.1, 2.9, 3.85, mullions=1)  # front floor 2
    f.rect([-8.9, -6.07], [5.04, -6.07], 0.62, 1.1, 2.9, 3.85, mullions=1)  # front floor 2
    f.rect([-8.9, -6.07], [5.04, -6.07], 0.88, 1.1, 2.9, 3.85, mullions=1)  # front floor 2
    f.rect([5.04, -6.07], [5.04, 4.16], 0.17, 1.1, 0.7, 1.65, mullions=1)  # side floor 1
    f.rect([5.04, -6.07], [5.04, 4.16], 0.5, 1.1, 0.7, 1.65, mullions=1)  # side floor 1
    f.rect([5.04, -6.07], [5.04, 4.16], 0.83, 1.1, 0.7, 1.65, mullions=1)  # side floor 1
    f.rect([5.04, -6.07], [5.04, 4.16], 0.17, 1.1, 2.9, 3.85, mullions=1)  # side floor 2
    f.rect([5.04, -6.07], [5.04, 4.16], 0.5, 1.1, 2.9, 3.85, mullions=1)  # side floor 2
    f.rect([5.04, -6.07], [5.04, 4.16], 0.83, 1.1, 2.9, 3.85, mullions=1)  # side floor 2
    f.rect([5.04, 4.16], [-8.9, 4.16], 0.17, 1.1, 0.7, 1.65, mullions=1)  # back floor 1
    f.rect([5.04, 4.16], [-8.9, 4.16], 0.5, 1.1, 0.7, 1.65, mullions=1)  # back floor 1
    f.rect([5.04, 4.16], [-8.9, 4.16], 0.83, 1.1, 0.7, 1.65, mullions=1)  # back floor 1
    f.rect([5.04, 4.16], [-8.9, 4.16], 0.17, 1.1, 2.9, 3.85, mullions=1)  # back floor 2
    f.rect([5.04, 4.16], [-8.9, 4.16], 0.5, 1.1, 2.9, 3.85, mullions=1)  # back floor 2
    f.rect([5.04, 4.16], [-8.9, 4.16], 0.83, 1.1, 2.9, 3.85, mullions=1)  # back floor 2
    f.rect([-8.9, 4.16], [-8.9, -6.07], 0.17, 1.1, 0.7, 1.65, mullions=1)  # other floor 1
    f.rect([-8.9, 4.16], [-8.9, -6.07], 0.5, 1.1, 0.7, 1.65, mullions=1)  # other floor 1
    f.rect([-8.9, 4.16], [-8.9, -6.07], 0.83, 1.1, 0.7, 1.65, mullions=1)  # other floor 1
    f.rect([-8.9, 4.16], [-8.9, -6.07], 0.17, 1.1, 2.9, 3.85, mullions=1)  # other floor 2
    f.rect([-8.9, 4.16], [-8.9, -6.07], 0.5, 1.1, 2.9, 3.85, mullions=1)  # other floor 2
    f.rect([-8.9, 4.16], [-8.9, -6.07], 0.83, 1.1, 2.9, 3.85, mullions=1)  # other floor 2
    f.door([-8.9, -6.07], [5.04, -6.07], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-8.9, -6.07], [5.04, -6.07], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-8.9, 5.04, -6.07, 4.16, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1.5 stories; Overture h4.6 low eave 4.4 ridge 7.6.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Porch detail simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
